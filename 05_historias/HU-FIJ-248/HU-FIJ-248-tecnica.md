---
id: HU-FIJ-248
title: "Especificación Técnica: Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-248 — Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional PostgreSQL Aurora Serverless v2, eventos asíncronos Apache Kafka sobre Amazon MSK y diagramas de secuencia para el componente de ejecución interna y validación de Solicitudes de Exceso con Salvaguarda Anti-Orfandad, correspondiente al submódulo de mantenimiento correctivo de Órdenes Rechazadas de Planta Interna (`/bandejaRechazados`) bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica transaccional legacy alojada en `controllers/cf_plantaInterna/C_bandeja_rechazadas.php::guardarConExceso`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, con frontend reactivo en **Angular 18+ (LTS)** y custodia binaria en **Amazon S3**. Implementa de manera inmutable la regla Poka-Yoke arquitectural `RN-FIJ-017`, bloqueando con `HTTP 409 Conflict` cualquier intento de tramitar excesos sobre obras con ciclo de vida cerrado (`Terminado`, `En Certificación`, `Certificado`), protegiendo la consistencia contable y contractual con SAP ERP.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Broker de Mensajería y Eventos:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Almacenamiento de Objetos Binarios:** Amazon S3 (`bucket-fija-documental-prod`).
* **Caché de Validación:** Amazon ElastiCache for Redis (estados de Itemplan y catálogos).
* **Trazabilidad y Observabilidad:** AWS CloudWatch, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    excesos:
      id-tipo-planta: 2
      estacion-default: "PIN"
      tipo-solicitud-default: "EDIC. PIN"
      origen-default: "MANTENIMIENTO_RECHAZADAS"
      correlativo-prefijo: "2026-EXC-"
      s3:
        bucket: "bucket-fija-documental-prod"
        prefix: "sustentos-excesos/pin/"
        max-file-size: 15MB
    salvaguarda-anti-orfandad:
      estados-bloqueados:
        - "Terminado"
        - "En Certificación"
        - "Certificado"
  kafka:
    topics:
      exceso-solicitado: "telecom.fija.planta_interna.exceso.v1"
spring:
  servlet:
    multipart:
      max-file-size: 15MB
      max-request-size: 20MB
  datasource:
    hikari:
      maximum-pool-size: 25
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
  jpa:
    open-in-view: false
    properties:
      hibernate.jdbc.batch_size: 50
      hibernate.order_inserts: true
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.write` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia de escritura > 1000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica secundaria con failover automático. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación JWKS con AWS Cognito. (Severidad: Alta). | Reintentar sincronización JWKS con backoff exponencial. |
| `storage.s3` | `S3HealthIndicator` | `UP` | Falla de conexión con Bucket S3 de sustentos. (Severidad: Alta). | Reintentar conexión con credenciales IAM de rol ECS Task. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Broker MSK no confirma ACK en timeout de 3000 ms. (Severidad: Media). | Almacenar evento en Dead Letter Queue (DLQ) transaccional en Aurora y reintentar. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El endpoint de guardado con exceso opera bajo aislamiento transaccional estricto `Isolation.READ_COMMITTED` combinando validaciones sincronizadas en base de datos con publicación desacoplada de eventos:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST .../ptr/{ptr}/guardar-con-exceso (Multipart)}} \text{Spring Security (Write Scope)}$$
$$\implies \text{CommandService} \xrightarrow{\text{Pessimistic Lock: SELECT FOR UPDATE planobra}} \text{Validar Estado Anti-Orfandad}$$
$$\implies \text{SI Estado IN ('Terminado', 'En Certificación', 'Certificado') Aborta Con 409 Conflict (MSG-FIJ-737)}$$
$$\implies \text{SINO} \xrightarrow{\text{Calcular Delta + Upload S3 + Insert solicitud\_exceso + Update ptr + Log}} \text{Aurora Master}$$
$$\implies \text{Commit Transaccional} \xrightarrow{\text{Kafka Producer}} \text{ExcesoSolicitadoEvent} \longrightarrow \text{HTTP 200 OK}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-731: Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.`
* `Validación Payload`: code--> `400`:message->`MSG-FIJ-734: Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo.`
* `Salvaguarda Anti-Orfandad`: code--> `409`:message->`MSG-FIJ-737: Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado.`
* `Guardado Conforme`: code--> `200`:message->`MSG-FIJ-736: PTR modificada exitosamente. Se generó la Solicitud de Exceso: {cod_exceso}.`
* `Recurso No Encontrado`: code--> `404`:message->`La orden de trabajo o el Itemplan especificado no existe en el sistema.`
* `Falla Interna`: code--> `500`:message->`Error interno al procesar la transacción de exceso en Planta Interna.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso` | `POST` | `fija:po_rechazadas:write` | Invocación multiparte para validar estado anti-orfandad, recálculo de costos, actualización de partidas, registro de exceso y auditoría. |

### Parámetros de Ruta y Consumo Multipart
* `ptr` (Path, String, Obligatorio): Código de la orden de trabajo (regex: `^[0-9]{4}-[0-9]{8,10}$`).
* `data` (Part, application/json, Obligatorio): Objeto `GuardarConExcesoRequestDto` con desglose de partidas reconfiguradas y comentario técnico.
* `file` (Part, multipart/form-data, Obligatorio): Archivo binario de sustento técnico probatorio (PDF, XLSX, PNG, JPG hasta 15 MB).

---

## 6. Esquema de Payloads JSON

### 6.1 Request Body: Part "data" (application/json)

```json
{
  "itemplan": "26-2124649727",
  "costoActual": 129.57,
  "comentario": "Se reconfiguran partidas técnicas por necesidad de ampliación de MDF y adecuación en sala técnica según informe de campo.",
  "partidas": [
    {
      "idActividad": 101,
      "descripcion": "TECHNICAL SITE SURVEY RESIDENCIAL",
      "precio": 45.77,
      "baremo": 3.00,
      "cantidad": 1,
      "precioKit": 0.00,
      "costoMo": 129.57,
      "costoMat": 0.00,
      "total": 129.57
    },
    {
      "idActividad": 204,
      "descripcion": "AMPLIACION MDF",
      "precio": 45.77,
      "baremo": 11.00,
      "cantidad": 4,
      "precioKit": 2828.57,
      "costoMo": 2013.88,
      "costoMat": 11314.28,
      "total": 13328.16
    }
  ]
}
```

### 6.2 Response 200 OK: Exceso Generado Conforme (`MSG-FIJ-736`)

```json
{
  "timestamp": "2026-11-09T17:40:00Z",
  "status": 200,
  "codigoPtr": "2026-1681300147",
  "itemplan": "26-2124649727",
  "codigoExceso": "2026-EXC-004812",
  "tipoSolicitud": "EDIC. PIN",
  "estacion": "PIN",
  "tipoArea": "MO",
  "costoActual": 129.57,
  "costoSolicitado": 13457.73,
  "montoExcedente": 13328.16,
  "estadoExceso": "PENDIENTE",
  "mensaje": "PTR modificada exitosamente. Se generó la Solicitud de Exceso: 2026-EXC-004812."
}
```

### 6.3 Response 409 Conflict: Activación Salvaguarda Anti-Orfandad (`MSG-FIJ-737`)

```json
{
  "timestamp": "2026-11-09T17:40:15Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-FIJ-737",
  "message": "Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado.",
  "path": "/api/v1/fija/planta-interna/ptr/2026-1681300147/guardar-con-exceso",
  "details": {
    "itemplan": "26-2124649727",
    "estadoActualObra": "Certificado",
    "reglaActivada": "RN-FIJ-017",
    "impacto": "Prevención de orfandad administrativa e inconsistencia financiera con SAP ERP."
  }
}
```

### 6.4 Response 400 Bad Request: Omisión de Sustento o Comentario (`MSG-FIJ-734`)

```json
{
  "timestamp": "2026-11-09T17:40:30Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-734",
  "message": "Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo.",
  "path": "/api/v1/fija/planta-interna/ptr/2026-1681300147/guardar-con-exceso"
}
```

### 6.5 Response 403 Forbidden: Sin Scope Autorizado (`MSG-FIJ-731`)

```json
{
  "timestamp": "2026-11-09T17:40:45Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-731",
  "message": "Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.",
  "path": "/api/v1/fija/planta-interna/ptr/2026-1681300147/guardar-con-exceso"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Maestro de Obras | Aurora PostgreSQL Master | Síncrono | `SELECT FOR UPDATE FROM fija.planobra` | Bloqueo pesimista para inspección atómica de estado |
| Cabecera PTR | Aurora PostgreSQL Master | Síncrono | `UPDATE fija.ptr_planta_interna` | Actualización de importes MO, MAT y TOTAL |
| Partidas de la Orden | Aurora PostgreSQL Master | Síncrono | `DELETE + BATCH INSERT fija.ptr_x_actividades` | Reemplazo atómico de metrados en misma transacción |
| Solicitud de Exceso | Aurora PostgreSQL Master | Síncrono | `INSERT INTO fija.solicitud_exceso` | Registro formal en cola con estado PENDIENTE |
| Archivo de Sustento | Amazon S3 | Síncrono | `PutObject` con metadatos y hash SHA-256 | Almacenamiento seguro previo al commit de BD |
| Bitácora Plan Obra | Aurora PostgreSQL Master | Síncrono | `INSERT INTO fija.log_planobra` | Auditoría inmutable con usuario, montos y sustento |
| Evento de Dominio | Apache Kafka (Amazon MSK) | Asíncrono | `Producer.send()` con confirmación `acks=all` | Tópico `telecom.fija.planta_interna.exceso.v1` (`ExcesoSolicitadoEvent`) |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla general de Obras de Red Fija (Inspección de Estado Anti-Orfandad)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INT NOT NULL,
    id_central INT NOT NULL,
    id_zonal INT NOT NULL,
    id_empresa_colab INT NOT NULL,
    id_tipo_planta INT NOT NULL DEFAULT 2,
    estado_plan VARCHAR(50) NOT NULL DEFAULT 'Pre-Diseño',
    id_estado_plan INT NOT NULL DEFAULT 1,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_registro VARCHAR(50) NOT NULL
);

-- Tabla de Peticiones de Trabajo (PTR) de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    id_area VARCHAR(10) NOT NULL DEFAULT 'MO_PIN',
    valor_material NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    estado_ptr VARCHAR(5) NOT NULL DEFAULT '01', -- '01': Rechazada (estado de PTR, no de Itemplan)
    fecha_modificacion TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50)
);

-- Tabla de Detalle de Actividades / Partidas de la PTR
CREATE TABLE IF NOT EXISTS fija.ptr_x_actividades (
    id_detalle BIGSERIAL PRIMARY KEY,
    codigo_ptr VARCHAR(20) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr) ON DELETE CASCADE,
    id_actividad INT NOT NULL,
    descripcion_actividad VARCHAR(255) NOT NULL,
    precio NUMERIC(12,2) NOT NULL,
    baremo NUMERIC(8,2) NOT NULL DEFAULT 1.00,
    cantidad INT NOT NULL,
    precio_kit NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    costo_mo NUMERIC(14,2) NOT NULL,
    costo_mat NUMERIC(14,2) NOT NULL,
    total NUMERIC(14,2) NOT NULL,
    CONSTRAINT chk_cantidad_valida CHECK (cantidad > 0)
);

-- Tabla de Registro y Encolamiento de Solicitudes de Exceso
CREATE TABLE IF NOT EXISTS fija.solicitud_exceso (
    id_solicitud BIGSERIAL PRIMARY KEY,
    codigo_exceso VARCHAR(30) UNIQUE NOT NULL,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    ptr VARCHAR(20) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr),
    tipo_solicitud VARCHAR(30) NOT NULL DEFAULT 'EDIC. PIN',
    estacion VARCHAR(10) NOT NULL DEFAULT 'PIN',
    tipo_area VARCHAR(10) NOT NULL DEFAULT 'MO',
    costo_actual NUMERIC(14,2) NOT NULL,
    costo_solicitado NUMERIC(14,2) NOT NULL,
    monto_excedente NUMERIC(14,2) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    origen VARCHAR(50) NOT NULL DEFAULT 'MANTENIMIENTO_RECHAZADAS',
    s3_key_sustento VARCHAR(255) NOT NULL,
    nombre_archivo_sustento VARCHAR(255) NOT NULL,
    comentario_justificativo TEXT NOT NULL,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_monto_excedente_positivo CHECK (monto_excedente >= 0)
);

-- Bitácora Inmutable de Auditoría del Plan de Obra
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL,
    ptr VARCHAR(20),
    actividad VARCHAR(100) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    id_usuario VARCHAR(50) NOT NULL,
    monto_previo NUMERIC(14,2),
    monto_nuevo NUMERIC(14,2),
    monto_exceso NUMERIC(14,2),
    observacion TEXT
);

-- Índices de optimización de consultas
CREATE INDEX IF NOT EXISTS idx_planobra_estado_orfandad ON fija.planobra (itemplan, estado_plan);
CREATE INDEX IF NOT EXISTS idx_solicitud_exceso_estado ON fija.solicitud_exceso (estado, estacion, tipo_solicitud);
CREATE INDEX IF NOT EXISTS idx_solicitud_exceso_itemplan ON fija.solicitud_exceso (itemplan);
CREATE INDEX IF NOT EXISTS idx_ptr_actividades_codigo ON fija.ptr_x_actividades (codigo_ptr);
CREATE INDEX IF NOT EXISTS idx_log_planobra_ptr ON fija.log_planobra (ptr, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora (PostgreSQL)
    participant S3 as Amazon S3 (Documental)
    participant Kafka as Amazon MSK (Kafka)

    Note over Gestor,Kafka: 1. Confirmación de Guardado con Exceso desde Modal
    Gestor->>UI: Pulsa "Si, generar Solicitud!" en modal de edición
    UI->>UI: Activa spnProcesandoExceso y bloquea formulario
    UI->>GW: POST /api/v1/fija/planta-interna/ptr/2026-1681300147/guardar-con-exceso (Multipart data + file)
    GW->>GW: Validar JWT, rol TDP y scope fija:po_rechazadas:write
    GW->>Core: Enruta petición autenticada

    Note over Core,DB: 2. Inspección Atómica de Estado (Salvaguarda Anti-Orfandad RN-FIJ-017)
    Core->>DB: BEGIN TRANSACTION
    Core->>DB: SELECT estado_plan FROM fija.planobra WHERE itemplan = '26-2124649727' FOR UPDATE
    DB-->>Core: Retorna estado actual de la obra

    alt Obra en fase cerrada (Terminado / En Certificación / Certificado)
        Core->>DB: ROLLBACK TRANSACTION
        Core-->>GW: HTTP 409 Conflict (MSG-FIJ-737)
        GW-->>UI: HTTP 409 Conflict
        UI->>UI: Despliega diálogo modal mdlBloqueoAntiOrfandad
        UI-->>Gestor: Muestra alerta bloqueante de salvaguarda anti-orfandad
    else Obra en fase operativa viable (Pre-Diseño / Diseño / En Obra / Pre Liquidado)
        Note over Core,S3: 3. Cómputo del Exceso y Custodia Documental S3
        Core->>Core: Calcular CostoSolicitado (S/ 13457.73) y Delta (S/ 13328.16)
        Core->>Core: Generar código correlativo "2026-EXC-004812"
        Core->>S3: PutObject(bucket-fija-documental-prod, key, fileBytes)
        S3-->>Core: S3 Key confirmada

        Note over Core,DB: 4. Persistencia Atómica en Aurora PostgreSQL
        Core->>DB: UPDATE fija.ptr_planta_interna SET valor_mo, valor_material, total_ptr
        Core->>DB: DELETE FROM fija.ptr_x_actividades WHERE codigo_ptr = '2026-1681300147'
        Core->>DB: BATCH INSERT INTO fija.ptr_x_actividades (...)
        Core->>DB: INSERT INTO fija.solicitud_exceso (2026-EXC-004812, PENDIENTE, ...)
        Core->>DB: INSERT INTO fija.log_planobra (SOLICITUD_EXCESO_DISPARADA, ...)
        Core->>DB: COMMIT TRANSACTION

        Note over Core,Kafka: 5. Publicación Asíncrona de Evento y Notificación al Cliente
        Core->>Kafka: Emitir ExcesoSolicitadoEvent (telecom.fija.planta_interna.exceso.v1)
        Core-->>GW: HTTP 200 OK (codigoExceso: "2026-EXC-004812", MSG-FIJ-736)
        GW-->>UI: HTTP 200 OK
        UI->>UI: Cierra modal de edición y refresca grilla de la bandeja
        UI-->>Gestor: Despliega toast tstConfirmacionExceso con código de solicitud
    end
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Unitarias e Integración:** $\ge 85\%$ en Spring Boot 3 (`@WebMvcTest`, `@DataJpaTest`, `@SpringBootTest`) simulando tanto el camino conforme con generación de exceso como la activación de la salvaguarda anti-orfandad (HTTP 409).
* **Análisis de Vulnerabilidades y Código Limpio:** 0 vulnerabilidades críticas o bloqueantes en SonarQube (Quality Gate A Passed). Dependencias analizadas con OWASP Dependency-Check.
* **SLA de Rendimiento:** Latencia $p95 < 500\text{ ms}$ en la transacción completa `POST .../guardar-con-exceso` incluyendo la subida de evidencia a S3. Confirmación de publicación Kafka en $< 150\text{ ms}$.
* **Idempotencia y Aislamiento:** Bloqueo pesimista `SELECT FOR UPDATE` sobre la obra en evaluación para prevenir condiciones de carrera concurrentes entre dos gestores o procesos batch de certificación.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno API (`Gobierno API.md`):** Respuestas de error estandarizadas según RFC 7807 (`ProblemDetail`). Respuestas con metadata de trazabilidad (`timestamp`, `code`, `details`).
* **Seguridad y SoD (`CoE Seguridad.md`):** Principio de menor privilegio y segregación estricta de funciones. Prohibición tajante a contratas para invocar endpoints transaccionales de exceso mediante evaluación obligatoria de scope `fija:po_rechazadas:write` y claim `custom:tipo_usuario == "INTERNO_TDP"`.
* **Observabilidad (`CoE Observabilidad.md`):** Métricas de micrometer expuestas en `/actuator/prometheus` monitorizando tasa de solicitudes de exceso generadas (`fija_excesos_generados_total`) y conteo de activaciones de salvaguarda anti-orfandad (`fija_anti_orfandad_bloqueos_total`).
* **DevSecOps (`Lineamiento DevSecOps.md`):** Pipeline CI/CD automatizado con escaneo estático SonarQube, análisis de contenedor Trivy y despliegue inmutable sobre AWS ECS Fargate.
