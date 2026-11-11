---
id: HU-FIJ-256
title: "Especificación Técnica: Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-256 — Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN

## 1. Alcance General y Propósito del Componente

La presente especificación técnica formaliza la arquitectura backend, los contratos REST OpenAPI 3.0, el modelo de datos relacional para **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, la orquestación de servicios en **Spring Boot 3 (Java 21 LTS)**, la generación segura de URLs firmadas para **Amazon S3 (Presigned URLs)** y el enlace reactivo en **Angular 18+** para la captura de parámetros técnicos, proyección de cronogramas por SLA y gestión de adjuntos probatorios en el modal "AGREGAR PLAN OBRA" (`/regindPI`).

Este microservicio desacopla y moderniza la lógica procedimental legacy alojada en `controllers/cf_plan_obra/C_planobra_pi.php` y la vista `views/vf_plan_obra/v_registro_individual_pi.php`. Provee:
1. Control estricto de seguridad OAuth2/JWT y RBAC (`RN-GLO-001`), validando que el usuario pertenezca a los perfiles oficiales autorizados de Telefónica / Integratel (TDP) con Permiso DB ID 92 (`fija:pin:gestor`) o REF-604 (`fija:pin:nacional`), denegando el acceso a empresas contratistas EECC por directiva de Segregación de Funciones (SoD).
2. Mecanismo reactivo para concatenación determinística del Nombre del Plan (`RN-FIJ-036`) a nivel de interfaz y validación de integridad en backend: $\text{Nombre del Plan} = \text{[Central]} + \text{" - "} + \text{[Lugar]}$.
3. Consulta de servicio para obtención del plazo normativo en días calendario del subproyecto (`RN-FIJ-038`), permitiendo proyectar automáticamente la fecha límite de ejecución ($\text{Fecha Prevista} = \text{Fecha Inicio} + 30\text{ días}$ o según SLA de subproyecto).
4. Emisión de URLs presignadas de Amazon S3 (`HTTP PUT`) para la subida directa y segura de archivos de sustento técnico probatorio ($\le 10\text{ MB}$, `RN-GLO-006`), evitando la saturación del heap en contenedores Spring Boot y persistiendo la metadata de auditoría en la tabla `archivo_adjunto_obra` (`RN-GLO-002`).
5. Endpoint de prevalidación técnica integral de parámetros para preparar el payload que será consolidado y persistido transaccionalmente en `HU-FIJ-257`.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`) en VPC privada multizona (Multi-AZ).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con autoescalado de 0.5 a 16 ACUs.
* **Almacenamiento de Objetos:** Amazon S3 (`s3://telecom-fija-expedientes-prod/staging/pin/`) con cifrado SSE-S3 / SSE-KMS y ciclo de vida de transición y expiración para archivos temporales (Lifecycle Rule: 24 horas en staging).
* **Gestor de Identidad:** AWS Cognito / Keycloak corporativo con tokens Bearer JWT validados en Spring Security Resource Server mediante JWKS.
* **Broker de Eventos:** Amazon MSK (Apache Kafka) para notificación de eventos de subida documental.
* **Observabilidad y Métricas:** AWS CloudWatch Logs, AWS X-Ray Tracer y OpenTelemetry.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    registro:
      id-tipo-planta-pin: 2
      sla-default-dias: 30
      max-dias-pasado-inicio: 30
      storage:
        s3-bucket: telecom-fija-expedientes-prod
        s3-prefix-staging: staging/pin
        presigned-url-expiration-minutes: 15
        max-file-size-bytes: 10485760 # 10 MB
        allowed-mime-types:
          - application/pdf
          - application/zip
          - application/x-zip-compressed
          - application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
          - application/acad
          - image/vnd.dwg
spring:
  datasource:
    url: jdbc:postgresql://${DB_AURORA_HOST:localhost}:5432/db_fija_redes?currentSchema=fija
    username: ${DB_AURORA_USER:fija_app}
    password: ${DB_AURORA_PASSWORD:fija_secret}
    hikari:
      pool-name: HikariPool-FijaParametrosPin
      maximum-pool-size: 20
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
  jpa:
    open-in-view: false
    show-sql: false
    properties:
      hibernate:
        default_schema: fija
        jdbc.batch_size: 25
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: https://cognito-idp.${AWS_REGION:us-east-1}.amazonaws.com/${COGNITO_USER_POOL_ID:us-east-1_example}
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Conexión rechazada a réplica Aurora o latencia > 400 ms. (Severidad: Alta). | Reconexión en pool HikariCP y conmutación a réplica de lectura secundaria. |
| `storage.s3` | `S3HealthIndicator` | `UP` | Error de conexión al bucket S3 o fallas en generación de Presigned URLs. (Severidad: Crítica). | Reintentos con SDK v2 y alerta en CloudWatch para inspección de permisos IAM. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Endpoint JWKS inalcanzable. (Severidad: Alta). | Backoff exponencial y uso de claves JWKS cacheadas en memoria local. |
| `diskSpace` | `DiskSpaceHealthIndicator` | `UP` | Espacio libre en contenedor < 15%. (Severidad: Media). | Auto-escalado y reciclaje de tareas ECS Fargate. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El microservicio desacopla las operaciones de consulta técnica y gestión de adjuntos en tres flujos altamente optimizados:

$$\text{Angular 18 Form} \xrightarrow{\text{GET /subproyectos/\{id\}/sla-normativo}} \text{Spring Boot Cache/DB} \implies \text{Retorna SLA Días (Default: 30)}$$
$$\text{Angular 18 Upload} \xrightarrow{\text{POST /archivos/presigned-upload}} \text{Genera S3 URL firmada} \implies \text{Retorna uploadUrl + tempFileId}$$
$$\text{Angular 18 Client} \xrightarrow{\text{HTTP PUT (Directo al Bucket)}} \text{Amazon S3 Multi-AZ (Carga de archivo probatorio $\le 10\text{ MB}$)}$$
$$\text{Angular 18 Form} \xrightarrow{\text{POST /planta-interna/validar-parametros-tecnicos}} \text{Prevalidación antes de Save Changes (HU-FIJ-257)}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-GLO-002: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-GLO-001: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`
* `Parámetros Inválidos`: code--> `400`:message->`El formato del archivo es inválido o se superó el límite de 10 MB.`
* `Recurso No Encontrado`: code--> `404`:message->`El subproyecto especificado no existe o no cuenta con SLA normativo.`
* `Validación Fallida`: code--> `422`:message->`MSG-FIJ-9202: Debe ingresar la fecha prevista de ejecución o la fecha es incoherente.`
* `Operación Conforme`: code--> `200`:message->`Parámetros técnicos y archivo probatorio validados exitosamente.`
* `Falla Interna`: code--> `500`:message->`MSG-FIJ-9204: Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/subproyectos/{idSubproyecto}/sla-normativo` | `GET` | `fija:pin:gestor`, `fija:pin:nacional` | Consulta el plazo normativo en días calendario configurado para el subproyecto (`RN-FIJ-038`). |
| `/api/v1/fija/archivos/presigned-upload` | `POST` | `fija:pin:gestor`, `fija:pin:nacional` | Genera una URL presignada de Amazon S3 (`HTTP PUT`) para subida directa de sustento probatorio ($\le 10\text{ MB}$, `RN-GLO-006`). |
| `/api/v1/fija/planta-interna/validar-parametros-tecnicos` | `POST` | `fija:pin:gestor`, `fija:pin:nacional` | Prevalida la coherencia de fechas, concatenación de nombre y existencia de archivos en staging previo a `HU-FIJ-257`. |

### Parámetros de Consulta y Ruta
* `idSubproyecto` (Path, Integer, Requerido): Identificador numérico único del subproyecto dependiente.
* `Authorization` (Header, String, Requerido): Cabecera HTTP `Bearer <token_jwt>`.

---

## 6. Payloads JSON Canónicos

### 6.1 Endpoint: `GET /api/v1/fija/subproyectos/{idSubproyecto}/sla-normativo`

#### Payload de Éxito (Response 200 OK)
```json
{
  "idSubproyecto": 305,
  "nombreSubproyecto": "FO CABECERAS CENTRAL",
  "diasSlaNormativo": 30,
  "permiteAjusteManual": true,
  "requiereArchivoProbatorio": false,
  "tipologia": "PLANTA_INTERNA"
}
```

---

### 6.2 Endpoint: `POST /api/v1/fija/archivos/presigned-upload`

#### Payload de Solicitud (Request Body)
```json
{
  "nombreOriginal": "Memoria_Tecnica_Central.pdf",
  "mimeType": "application/pdf",
  "fileSizeBytes": 4518290,
  "moduloOrigen": "PLANTA_INTERNA_REGISTRO"
}
```

#### Payload de Éxito (Response 200 OK)
```json
{
  "tempFileId": "tmp-pin-8f43c21a-45b0-482a-9ef1-3d7f90c8a14e",
  "uploadUrl": "https://telecom-fija-expedientes-prod.s3.amazonaws.com/staging/pin/2026/11/tmp-pin-8f43c21a.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE...",
  "s3Key": "staging/pin/2026/11/tmp-pin-8f43c21a.pdf",
  "expiresInSeconds": 900,
  "maxSizeBytes": 10485760
}
```

---

### 6.3 Endpoint: `POST /api/v1/fija/planta-interna/validar-parametros-tecnicos`

#### Payload de Solicitud (Request Body)
```json
{
  "idCentral": 142,
  "nombreCentral": "15 DE ENERO",
  "idSubproyecto": 305,
  "fasePresupuestal": 2026,
  "mesPrevisto": 11,
  "lugar": "SALA DE TRANSMISIÓN PISO 2",
  "nombrePlan": "15 DE ENERO - SALA DE TRANSMISIÓN PISO 2",
  "fechaInicio": "2026-11-10",
  "fechaPrevistaEjec": "2026-12-10",
  "itemplanPe": "26-0000000452",
  "tempFileId": "tmp-pin-8f43c21a-45b0-482a-9ef1-3d7f90c8a14e"
}
```

#### Payload de Éxito (Response 200 OK)
```json
{
  "valido": true,
  "nombrePlanVerificado": "15 DE ENERO - SALA DE TRANSMISIÓN PISO 2",
  "diasCalculados": 30,
  "archivoAdjuntoVerificado": true,
  "mensaje": "Parámetros técnicos verificados y conformes para formalización de obra."
}
```

---

### 6.4 Payloads de Error Canónicos (RFC 7807 Problem Details)

#### Archivo Supera Límite de Tamaño o Formato No Autorizado (Response 400 Bad Request)
```json
{
  "type": "https://api.telecom.pe/errors/archivo-invalido",
  "title": "Archivo No Permitido",
  "status": 400,
  "detail": "El archivo 'Plano_Central.dwg' pesa 14.5 MB, superando el límite máximo autorizado de 10 MB.",
  "instance": "/api/v1/fija/archivos/presigned-upload",
  "errorCode": "MSG-FIJ-9205",
  "timestamp": "2026-11-09T18:25:00Z"
}
```

#### Fecha Prevista Incoherente o Ausente (Response 422 Unprocessable Entity)
```json
{
  "type": "https://api.telecom.pe/errors/fechas-incoherentes",
  "title": "Error de Validación de Cronograma",
  "status": 422,
  "detail": "La fecha prevista de ejecución (2026-11-05) no puede ser anterior a la fecha de inicio (2026-11-10).",
  "instance": "/api/v1/fija/planta-interna/validar-parametros-tecnicos",
  "errorCode": "MSG-FIJ-9202",
  "timestamp": "2026-11-09T18:25:00Z"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Destino / Canal | Tipo de Operación | Entidad / Artefacto | Mecanismo de Sincronización | Garantía de Entrega |
|---|---|---|---|---|
| **Amazon S3** | `PUT` | Objeto binario (PDF, ZIP, XLSX, DWG) | Carga directa HTTPS vía Presigned URL desde cliente Angular. | Consistencia de lectura tras escritura inmediata de S3. |
| **Aurora PostgreSQL** | `INSERT` / `SELECT` | Tablas `subproyecto_sla`, `archivo_adjunto_obra` | Transacción JDBC en pool Hikari con aislamiento Read Committed. | Atomicidad local inmediata. |
| **Amazon MSK (Kafka)** | `PUBLISH` | Evento `com.telecom.fija.adjunto_probatorio_cargado` | Kafka Producer asíncrono con clave particionada por `temp_file_id`. | At-least-once con idempotencia habilitada. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- =============================================================================
-- ESQUEMA: fija (Red Fija - Planta Interna)
-- PARÁMETROS TÉCNICOS Y GESTIÓN DE ADJUNTOS (HU-FIJ-256)
-- =============================================================================

SET search_path TO fija, public;

-- 1. Tabla de Configuración de SLA Normativo por Subproyecto
CREATE TABLE IF NOT EXISTS fija.subproyecto_sla (
    id_subproyecto INTEGER PRIMARY KEY,
    nombre_subproyecto VARCHAR(100) NOT NULL,
    dias_sla_normativo INTEGER NOT NULL DEFAULT 30,
    permite_ajuste_manual BOOLEAN NOT NULL DEFAULT TRUE,
    requiere_archivo_probatorio BOOLEAN NOT NULL DEFAULT FALSE,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_subproyecto_sla_activo ON fija.subproyecto_sla(id_subproyecto, activo);

-- 2. Tabla de Registro Temporal de Archivos Adjuntos Probatorios (Staging S3)
CREATE TABLE IF NOT EXISTS fija.archivo_adjunto_obra (
    id_archivo BIGSERIAL PRIMARY KEY,
    temp_file_id VARCHAR(64) UNIQUE NOT NULL,
    s3_bucket VARCHAR(100) NOT NULL,
    s3_key VARCHAR(500) NOT NULL,
    nombre_original VARCHAR(255) NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    file_size_bytes BIGINT NOT NULL,
    sha256_hash VARCHAR(64),
    estado_archivo VARCHAR(30) NOT NULL DEFAULT 'STAGING', -- 'STAGING', 'VINCULADO', 'EXPIRADO'
    itemplan_vinculado VARCHAR(20),
    usuario_creacion VARCHAR(50) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_archivo_temp_id ON fija.archivo_adjunto_obra(temp_file_id);
CREATE INDEX IF NOT EXISTS idx_archivo_itemplan ON fija.archivo_adjunto_obra(itemplan_vinculado);

-- 3. Inserción de Datos Iniciales de Configuración SLA (SLA estándar 30 días)
INSERT INTO fija.subproyecto_sla (id_subproyecto, nombre_subproyecto, dias_sla_normativo, permite_ajuste_manual, requiere_archivo_probatorio)
VALUES 
    (305, 'FO CABECERAS CENTRAL', 30, TRUE, FALSE),
    (306, 'EQUIPAMIENTO DE SALAS MDF', 30, TRUE, FALSE),
    (307, 'AMPLIACION TRANSMISION PIN', 35, TRUE, FALSE),
    (308, 'DESMONTAJE EQUIPOS OBSOLETOS PIN', 45, TRUE, FALSE)
ON CONFLICT (id_subproyecto) DO UPDATE 
SET dias_sla_normativo = EXCLUDED.dias_sla_normativo,
    updated_at = CURRENT_TIMESTAMP;
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular 18 (Modal Agregar Obra)
    participant GW as AWS API Gateway
    participant Backend as Spring Boot Core (Genesis)
    participant S3 as Amazon S3 Bucket
    participant DB as Amazon Aurora PostgreSQL

    Note over Gestor,UI: 1. Carga de Formulario y Consulta de SLA Normativo
    Gestor->>UI: Completa datos territoriales (HU-FIJ-255)
    UI->>GW: GET /api/v1/fija/subproyectos/{idSubproyecto}/sla-normativo
    GW->>Backend: Enruta petición con Bearer JWT
    Backend->>DB: SELECT dias_sla_normativo FROM subproyecto_sla WHERE id = ?
    DB-->>Backend: Retorna 30 días normativos
    Backend-->>UI: 200 OK con diasSlaNormativo = 30
    
    Note over Gestor,UI: 2. Concatenación de Lugar y Cálculo de Fechas
    Gestor->>UI: Escribe en txtLugar ("SALA DE TRANSMISION PISO 2")
    UI-->>UI: RN-FIJ-036: Concatena en tiempo real en txtNombrePlan ("15 DE ENERO - SALA DE TRANSMISION PISO 2")
    Gestor->>UI: Selecciona en dtpFechaInicio ("2026-11-10")
    UI-->>UI: RN-FIJ-038: Proyecta dtpFechaPrevistaFin ("2026-12-10") y muestra MSG-FIJ-038B

    Note over Gestor,S3: 3. Gestión y Carga de Archivo Probatorio (Opcional)
    alt Gestor selecciona archivo probatorio (<= 10 MB)
        Gestor->>UI: Selecciona archivo "Sustento_Sala.pdf" (4.5 MB)
        UI-->>UI: RN-GLO-006: Valida extensión permitida y peso <= 10 MB
        UI->>GW: POST /api/v1/fija/archivos/presigned-upload
        GW->>Backend: Valida cuota y genera URL firmada
        Backend->>DB: INSERT INTO archivo_adjunto_obra (temp_file_id, estado='STAGING')
        Backend-->>UI: 200 OK con uploadUrl y tempFileId
        UI->>S3: HTTP PUT directo a Presigned URL (Binary Stream)
        S3-->>UI: HTTP 200 OK (Carga exitosa en bucket)
        UI-->>Gestor: Muestra archivo adjunto con check verde
    end

    Note over Gestor,DB: 4. Prevalidación de Parámetros y Preparación para Guardado
    Gestor->>UI: Clic en botón "Save changes" (#btnSavePlanobra)
    UI->>GW: POST /api/v1/fija/planta-interna/validar-parametros-tecnicos
    GW->>Backend: Evalúa coherencia de cronograma y concatenación
    Backend-->>UI: 200 OK (valido = true)
    UI-->>Gestor: Deriva transacción a HU-FIJ-257 (Reserva de Cupo y Persistencia Final)
```

---

## 10. Lineamientos CoE y Consideraciones de Arquitectura Cloud

* **CoE Gobierno de APIs:**
  * Uso de sustantivos en plural y nomenclatura kebab-case en URLs REST.
  * Formato unificado de manejo de excepciones bajo RFC 7807 `application/problem+json`.
  * Verificación de cabeceras de seguridad HTTP (HSTS, Content-Security-Policy, X-Content-Type-Options).
* **CoE Seguridad y DevSecOps:**
  * Implementación del patrón **S3 Presigned URLs** con caducidad corta (15 minutos) para evitar la exposición de credenciales permanentes de AWS IAM en el frontend.
  * Inspección de tipos MIME reales mediante Apache Tika en backend para evitar inyección de archivos ejecutables enmascarados como PDFs.
  * Control de acceso basado en roles con `@PreAuthorize("hasAnyAuthority('fija:pin:gestor', 'fija:pin:nacional')")`.
* **CoE FinOps y Eficiencia Cloud:**
  * Carga directa a S3 reduciendo el consumo de ancho de banda y la memoria de cómputo en Fargate.
  * Ciclo de vida S3 Lifecycle configurado para purgar objetos en `/staging/` que no hayan sido vinculados a una obra formal en un lapso de 24 horas.
* **CoE Observabilidad:**
  * Logs estructurados en formato JSON con inyección automática de `traceId`, `spanId` y `userId`.
  * Métricas de CloudWatch: `fija.archivos.subidos.count`, `fija.sla.calculado.latency`.

---

## 11. Quality Gates Técnicos

* **Cobertura de Pruebas Unitarias:** Cobertura de código $\ge 85\%$ evaluada con JaCoCo en backend Spring Boot (servicios y controladores) y Jasmine/Karma en componentes y validadores reactivos de Angular.
* **Pruebas de Integración con Mock S3:** Validación de generación de Presigned URLs y validaciones con Testcontainers LocalStack y PostgreSQL.
* **Análisis Estático SonarQube:** Cero vulnerabilidades críticas, cero bugs y deuda técnica inferior al $5\%$.
* **Validación Poka-Yoke:** Cero tags HTML en especificaciones Markdown, cero caracteres tabulador (`\t`) y diagramas Mermaid con sintaxis estricta y nodos validados.
