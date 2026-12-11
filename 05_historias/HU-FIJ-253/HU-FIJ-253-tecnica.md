---
id: "HU-FIJ-253"
title: "Especificación Técnica: Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-252"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Material)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: "2026-11-11"
---

# HU-FIJ-253 -- Especificación Técnica: Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN

> **Microservicio:** `ms-planta-interna-fija`  
> **Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md))  
> **Controlador Legacy:** `controllers/cf_plantaInterna/C_bandeja_validacion.php::getDetallePartidasVal`  
> **Permiso Oficial RBAC:** Permiso DB ID `99` (`Bandeja Validación PIN`)  
> **Estado de Entrega:** `Generated`  
> **Última Actualización:** 2026-11-09  

---

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica define la arquitectura cloud-native, contratos REST, modelo de datos relacional y mecanismos de seguridad para la capacidad de auditoría técnica y consulta documental de la Bandeja de Validación PIN (`HU-FIJ-253`).

Esta microhistoria provee soporte a los dos botones de inspección pasiva en la columna ACCIÓN de la grilla principal:
1. **Botón de Ícono "$" (`btnAuditarPartidas`):** Servicio de consulta del resumen de PTR y recuperación del detalle analítico de 9 columnas de la tabla `PTRs Asociadas`, garantizando comportamiento 100% de solo lectura (`@Transactional(readOnly = true)`) y erradicación total del término "EDITAR".
2. **Botón de Ícono de Carpeta (`btnVerEvidencias`):** Servicio de consulta del catálogo de entregables técnicos asociados a la estación `PIN` y generación de URLs prefirmadas seguras en Amazon S3 con tiempo de vida limitado para la descarga local de archivos de prueba (OTDR) y registros fotográficos.

---

## 2. Stack Tecnológico y Matriz de Componentes Cloud Target

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ (LTS) / TypeScript 5.4+ / Angular Material | Interfaz reactiva mediante Signals, diálogos modales `MatDialog` bloqueantes, pipes monetarios y directivas de control de permisos `*hasPermission`. |
| **API Gateway** | AWS API Gateway / Kong Ingress Controller | Terminación TLS 1.3, validación de firma JWT, rate limiting y enrutamiento hacia la VPC privada de EKS. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Arquitectura hexagonal / DDD, Spring Security 6, Spring Data JPA, Hibernate 6, Bean Validation (JSR 380). |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia relacional ACID, alta disponibilidad Multi-AZ, índices B-Tree compuestos y partición de auditoría. |
| **Almacenamiento Objeto** | Amazon Simple Storage Service (AWS S3) | Almacenamiento seguro de entregables y evidencias técnicas, con acceso restringido mediante URLs prefirmadas (SigV4). |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro asíncrono de eventos de auditoría y trazabilidad pasiva de consultas. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Prometheus | Trazabilidad distribuida W3C (`traceparent`), métricas con Micrometer y logging estructurado en formato JSON. |

---

## 3. Seguridad, RBAC y Scopes OAuth2 / JWT (ABAC)

El acceso a los endpoints del microservicio se valida en cada solicitud HTTP mediante la cabecera estándar `Authorization: Bearer <token_jwt>`.

### 3.1 Especificación de Permisos y Scopes

* **Scope OAuth2 Requerido:** `fija:validacion_pin:read`
* **Permiso DB Mapeado:** Permiso DB ID `99` (`Bandeja Validación PIN`)
* **Perfiles Técnicos Autorizados (10 perfiles oficiales TDP):**
  * `DESPLIEGUE_REDES_GESTOR` (ID 110)
  * `DESPLIEGUE_REDES_JEFE` (ID 119)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID 145)
  * `CALIDAD_BUCLE_GESTOR` (ID 154)
  * `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID 156)
  * `CALIDAD_SBEFLM_GESTOR` (ID 155)
  * `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID 157)
  * `CALIDAD_JEFE` (ID 158)
  * `DESPLIEGUE_SOPORTE` (ID 106)
  * `TI_SOPORTE` (ID 149)

### 3.2 Política de Aislamiento y Segregación SoD (ABAC)

El microservicio implementa una política estricta de segregación de funciones: si el token JWT contiene claims correspondientes a una empresa colaboradora (EECC), la petición se rechaza de inmediato.

```java
@Component
public class ValidacionPinSecurityEvaluator {

    public boolean canAudit(Jwt jwt) {
        String segmento = jwt.getClaimAsString("custom:segmento");
        String modulo = jwt.getClaimAsString("custom:modulo");
        String tipoUsuario = jwt.getClaimAsString("custom:tipo_usuario");

        if (!"FIJA".equalsIgnoreCase(segmento) || !"PLANTA_INTERNA".equalsIgnoreCase(modulo)) {
            return false;
        }

        // Regla SoD estricta: contratas EECC bloqueadas
        if ("EECC".equalsIgnoreCase(tipoUsuario)) {
            return false;
        }

        return "INTERNO_TDP".equalsIgnoreCase(tipoUsuario);
    }
}
```

A nivel de servicio, los métodos de consulta están asegurados con anotaciones declarativas:

```java
@PreAuthorize("hasAuthority('fija:validacion_pin:read') and @validacionPinSecurityEvaluator.canAudit(authentication.principal)")
@Transactional(readOnly = true)
public ConsultaPartidasPtrResponseDTO obtenerPartidasParaAuditoria(String itemplan) {
    // Lógica de consulta de solo lectura
}
```

---

## 4. Parámetros de Salud y Observabilidad

El microservicio expone endpoints de diagnóstico bajo Spring Boot Actuator:

| Endpoint | Protocolo | Tipo de Verificación | Umbral de Operatividad |
| :--- | :--- | :--- | :--- |
| `/actuator/health/liveness` | HTTP GET | Comprueba que el proceso JVM se encuentra en ejecución activa. | HTTP 200 `{"status": "UP"}` |
| `/actuator/health/readiness` | HTTP GET | Verifica conectividad contra Aurora PostgreSQL y disponibilidad de credenciales AWS S3. | HTTP 200 `{"status": "UP", "components": {"db": {"status": "UP"}, "s3": {"status": "UP"}}}` |
| `/actuator/metrics` | HTTP GET | Métricas de latencia de consulta, tiempo de generación de Presigned URLs y pool de conexiones HikariCP. | Latencia $p95 < 300\text{ ms}$, pool activo $< 70\%$ |

---

## 5. Contratos REST OpenAPI 3.0

### 5.1 Endpoint 1: Consulta de Partidas de PTR para Auditoría

Recupera el resumen de la orden y el detalle analítico de actividades preliquidadas asociadas a la obra.

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas
```

#### Cabeceras HTTP:
* `Authorization: Bearer <JWT>` *(obligatorio)*
* `Accept: application/json`
* `X-Correlation-ID: <UUID>` *(opcional)*

#### Parámetros de Ruta (Path Parameters):
* `itemplan` *(String, obligatorio)*: Código canónico de la obra en formato `YYYY-NNNNNNNN` (ej: `2026-01004523`).

#### Códigos de Respuesta:
* `200 OK`: Consulta exitosa. Retorna el resumen y detalle de partidas.
* `400 Bad Request`: Formato de Itemplan no válido.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-691`).
* `403 Forbidden`: Usuario sin permiso DB 99 o perteneciente a EECC (`MSG-FIJ-754`).
* `404 Not Found`: Itemplan no existe o no se encuentra en estado `Pre Liquidado`.
* `500 Internal Server Error`: Fallo interno no controlado.

---

### 5.2 Endpoint 2: Consulta de Evidencias Técnicas

Lista los entregables y respaldos documentales adjuntados por la empresa colaboradora para la estación PIN.

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias
```

#### Cabeceras HTTP:
* `Authorization: Bearer <JWT>` *(obligatorio)*
* `Accept: application/json`

#### Parámetros de Ruta:
* `itemplan` *(String, obligatorio)*: Código canónico de la obra.

#### Códigos de Respuesta:
* `200 OK`: Lista de entregables asociados a la estación técnica PIN.
* `403 Forbidden`: Acceso no autorizado (`MSG-FIJ-754`).
* `404 Not Found`: Obra sin evidencias técnicas registradas.

---

### 5.3 Endpoint 3: Generación de URL Prefirmada Segura para Descarga (AWS S3)

Genera una URL temporal firmada criptográficamente (AWS SigV4) para la descarga directa del archivo técnico desde el bucket S3 institucional.

```http
GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias/{idEvidencia}/url-descarga
```

#### Parámetros de Ruta:
* `itemplan` *(String, obligatorio)*: Código canónico de la obra.
* `idEvidencia` *(Long, obligatorio)*: Identificador unívoco del registro de evidencia documental.

#### Códigos de Respuesta:
* `200 OK`: Retorna objeto JSON con URL prefirmada temporal y tiempo de expiración.
* `404 Not Found`: Archivo físico no localizado en el bucket S3 (`MSG-FIJ-725`).

---

## 6. Payloads JSON y Ejemplos de Respuesta

### 6.1 Respuesta Exitosa 200 OK -- Consulta de Partidas (`/partidas`)

```json
{
  "itemplan": "2026-01004523",
  "estado": "Pre Liquidado",
  "ptrs": [
    {
      "codigoPtr": "2026-2131300004",
      "totalLiquidado": 2112.30,
      "moneda": "PEN",
      "partidasAsociadas": [
        {
          "idPartida": 10452,
          "actividad": "TECHNICAL SITE SURVEY (TSS) ACCESO SALAS DE TRANSMISION",
          "precio": 46.94,
          "baremo": 5.0,
          "cantidadInicial": 1.0,
          "cantidadFinal": 1.0,
          "costoMo": 234.70,
          "precioKit": 0.00,
          "costoMat": 0.00,
          "total": 234.70
        },
        {
          "idPartida": 10488,
          "actividad": "Migración de cableado coaxial x SITE",
          "precio": 46.94,
          "baremo": 10.0,
          "cantidadInicial": 4.0,
          "cantidadFinal": 4.0,
          "costoMo": 1877.60,
          "precioKit": 0.00,
          "costoMat": 0.00,
          "total": 1877.60
        }
      ]
    }
  ]
}
```

### 6.2 Respuesta Exitosa 200 OK -- Consulta de Evidencias (`/evidencias`)

```json
{
  "itemplan": "2026-01004523",
  "estacion": "PIN",
  "evidencias": [
    {
      "idEvidencia": 8801,
      "numero": 1,
      "estacion": "PIN",
      "tipoEvidencia": "INFORME_REFLECTOMETRIA",
      "descripcion": "Informe de Reflectometría y Enlaces Ópticos OTDR",
      "nombreArchivo": "INFORME_OTDR_PIN_2026_01004523.pdf",
      "tamanoBytes": 4518204,
      "mimeType": "application/pdf"
    },
    {
      "idEvidencia": 8802,
      "numero": 2,
      "estacion": "PIN",
      "tipoEvidencia": "PANEL_FOTOGRAFICO",
      "descripcion": "Panel Fotográfico de Instalación Física en Sala",
      "nombreArchivo": "PANEL_FOTOS_PIN_2026_01004523.zip",
      "tamanoBytes": 18451200,
      "mimeType": "application/zip"
    }
  ]
}
```

### 6.3 Respuesta Exitosa 200 OK -- URL Prefirmada S3 (`/url-descarga`)

```json
{
  "idEvidencia": 8801,
  "nombreArchivo": "INFORME_OTDR_PIN_2026_01004523.pdf",
  "presignedUrl": "https://integratel-fija-evidencias-prod.s3.amazonaws.com/planta-interna/2026-01004523/INFORME_OTDR_PIN_2026_01004523.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE%2F20261109%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261109T180000Z&X-Amz-Expires=900&X-Amz-SignedHeaders=host&X-Amz-Signature=d4e5f6...",
  "expiracionSegundos": 900
}
```

### 6.4 Respuestas de Error Oficiales (Problem Details RFC 7807)

#### Error 403 Forbidden -- Acceso Denegado / Perfil EECC (`MSG-FIJ-754`):
```json
{
  "timestamp": "2026-11-09T18:05:00Z",
  "status": 403,
  "error": "Forbidden",
  "errorCode": "MSG-FIJ-754",
  "message": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "path": "/api/v1/fija/planta-interna/validaciones/2026-01004523/partidas"
}
```

#### Error 404 Not Found -- Archivo No Disponible en S3 (`MSG-FIJ-725`):
```json
{
  "timestamp": "2026-11-09T18:05:30Z",
  "status": 404,
  "error": "Not Found",
  "errorCode": "MSG-FIJ-725",
  "message": "El archivo de evidencia técnica no se encuentra disponible para descarga.",
  "path": "/api/v1/fija/planta-interna/validaciones/2026-01004523/evidencias/9999/url-descarga"
}
```

---

## 7. Matriz de Integración y Almacenamiento

### 7.1 Arquitectura de Almacenamiento en AWS S3

* **Bucket Estructurado:** `integratel-fija-evidencias-prod`
* **Estructura de Claves (S3 Key):** `planta-interna/{itemplan}/evidencias/{id_evidencia}_{nombre_archivo}`
* **Política de Seguridad:** Bucket cerrado a acceso público (`Block Public Access` activado). Cifrado en reposo del lado del servidor SSE-KMS (`aws:kms`).
* **Generación de Presigned URLs:** El microservicio utiliza el cliente `S3Presigner` de AWS SDK v2 para Java con expiración forzosa en 15 minutos (900 segundos).

```java
@Service
public class S3DocumentStorageService {

    private final S3Presigner s3Presigner;
    private final String bucketName;

    public String generarUrlDescarga(String s3Key, Duration duracion) {
        GetObjectRequest getObjectRequest = GetObjectRequest.builder()
                .bucket(bucketName)
                .key(s3Key)
                .build();

        GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
                .signatureDuration(duracion)
                .getObjectRequest(getObjectRequest)
                .build();

        return s3Presigner.presignGetObject(presignRequest).url().toString();
    }
}
```

### 7.2 Integración Asíncrona con Apache Kafka (AWS MSK)

Para dar cumplimiento a la directiva de trazabilidad `RN-GLO-002`, cada consulta de auditoría y descarga genera un evento asíncrono en Kafka:

* **Tópico Kafka:** `telecom.fija.auditoria.validacion.v1`
* **Esquema Avro / JSON:** `com.telecom.fija.validacion.AuditoriaConsultaEvent`
* **Estructura del Payload del Evento:**

```json
{
  "eventId": "c7a8b9d0-1234-5678-9abc-def012345678",
  "timestamp": "2026-11-09T18:00:00Z",
  "usuarioId": 110,
  "usuarioNombre": "GESTOR_REDES_TDP",
  "perfilId": 110,
  "itemplan": "2026-01004523",
  "tipoAccion": "AUDITORIA_CONSULTA_PARTIDAS",
  "codigoPtr": "2026-2131300004",
  "ipOrigen": "10.240.12.45"
}
```

---

## 8. Modelo de Persistencia Relacional (PostgreSQL Aurora Serverless v2)

El esquema relacional garantiza consistencia estricta, integridad referencial y alto rendimiento en lecturas analíticas:

```sql
-- 1. Tabla de cabecera de obras
CREATE TABLE IF NOT EXISTS planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto BIGINT NOT NULL,
    id_estado_plan INTEGER NOT NULL, -- 9 = PRE-LIQUIDADO, 4 = TERMINADO
    id_tipo_planta INTEGER NOT NULL DEFAULT 2, -- 2 = Planta Interna (PIN)
    fecha_pre_liquidacion TIMESTAMP WITH TIME ZONE,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_estado_plan CHECK (id_estado_plan IN (1, 2, 3, 4, 9, 22, 23))
);

-- 2. Tabla de Órdenes de Trabajo / Peticiones de Trabajo (PTR / PO)
CREATE TABLE IF NOT EXISTS po (
    codigo_po VARCHAR(25) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES planobra(itemplan) ON DELETE RESTRICT,
    estado_po VARCHAR(20) NOT NULL DEFAULT 'Pre-Liquidado',
    costo_total NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_liquidacion TIMESTAMP WITH TIME ZONE
);

-- 3. Catálogo maestro de partidas de Red Fija
CREATE TABLE IF NOT EXISTS partida (
    codigo_partida VARCHAR(20) PRIMARY KEY,
    descripcion VARCHAR(255) NOT NULL,
    precio_base NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    baremo NUMERIC(10,2) NOT NULL DEFAULT 1.00,
    precio_kit NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    id_tipo_planta INTEGER NOT NULL DEFAULT 2,
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- 4. Detalle de partidas asociadas a la orden (Desglose Analítico de 9 columnas)
CREATE TABLE IF NOT EXISTS detalle_po (
    id_detalle_po BIGSERIAL PRIMARY KEY,
    codigo_po VARCHAR(25) NOT NULL REFERENCES po(codigo_po) ON DELETE CASCADE,
    codigo_partida VARCHAR(20) NOT NULL REFERENCES partida(codigo_partida),
    cantidad_inicial NUMERIC(12,4) NOT NULL DEFAULT 0.0000, -- Cotizado original (Resaltado Amarillo)
    cantidad_final NUMERIC(12,4) NOT NULL DEFAULT 0.0000,   -- Preliquidado en campo (Resaltado Amarillo)
    costo_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,          -- Computado: precio * baremo * cantidad_final
    precio_kit NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    costo_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,         -- Computado: precio_kit * cantidad_final
    total NUMERIC(14,2) NOT NULL DEFAULT 0.00,             -- Computado: costo_mo + costo_mat
    CONSTRAINT chk_cantidades_positivas CHECK (cantidad_inicial >= 0 AND cantidad_final >= 0)
);

-- 5. Tabla de evidencias técnicas documentales y fotográficas
CREATE TABLE IF NOT EXISTS evidencia_obra (
    id_evidencia BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES planobra(itemplan) ON DELETE RESTRICT,
    estacion VARCHAR(10) NOT NULL DEFAULT 'PIN',
    tipo_evidencia VARCHAR(50) NOT NULL, -- INFORME_REFLECTOMETRIA, PANEL_FOTOGRAFICO
    descripcion VARCHAR(255) NOT NULL,
    nombre_archivo VARCHAR(255) NOT NULL,
    s3_key VARCHAR(500) NOT NULL,
    tamano_bytes BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    fecha_carga TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices B-Tree optimizados para consultas concurrentes de solo lectura
CREATE INDEX IF NOT EXISTS idx_po_itemplan ON po(itemplan);
CREATE INDEX IF NOT EXISTS idx_detalle_po_codigo_po ON detalle_po(codigo_po);
CREATE INDEX IF NOT EXISTS idx_evidencia_obra_itemplan ON evidencia_obra(itemplan);
```

---

## 9. Diagrama de Secuencia E2E de Auditoría y Descarga

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Bandeja Validación PIN (Angular 18+)
    participant Gateway as AWS API Gateway
    participant Core as ms-planta-interna-fija (Spring Boot 3)
    participant DB as PostgreSQL Aurora Serverless
    participant S3 as Amazon S3 Bucket
    participant Kafka as Amazon MSK Broker

    Note over Gestor,UI: Flujo 1: Auditoría de Partidas PTR (Ícono "$")
    Gestor->>UI: Clic en ícono "$" en grilla principal
    UI->>Gateway: GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas
    Gateway->>Gateway: Valida JWT y evalúa scope "fija:validacion_pin:read"
    Gateway->>Core: Reenvía petición con X-User-Id y claims
    Core->>Core: Verifica RN-GLO-001 (SoD: usuario TDP autorizado)
    Core->>DB: SELECT po, detalle_po, partida WHERE itemplan = :itemplan
    DB-->>Core: Retorna lista de PTRs y partidas asociadas
    Core->>Kafka: Produce AuditoriaConsultaEvent (Tópico auditoria.validacion)
    Core-->>Gateway: HTTP 200 OK con ConsultaPartidasPtrResponseDTO
    Gateway-->>UI: Devuelve JSON de partidas
    UI-->>Gestor: Abre modal "AUDITORÍA DE PARTIDAS PTR" y muestra botón "Ver Partidas"
    Gestor->>UI: Pulsa botón "Ver Partidas"
    UI-->>Gestor: Despliega tabla "PTRs Asociadas" con CANTIDAD INICIAL y FINAL en amarillo

    Note over Gestor,UI: Flujo 2: Consulta y Descarga de Evidencias (Ícono Carpeta)
    Gestor->>UI: Clic en ícono de carpeta en grilla principal
    UI->>Gateway: GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias
    Gateway->>Core: Enruta con validación de seguridad
    Core->>DB: SELECT * FROM evidencia_obra WHERE itemplan = :itemplan
    DB-->>Core: Retorna registros de informe OTDR y panel fotográfico
    Core-->>Gateway: HTTP 200 OK con lista de evidencias
    Gateway-->>UI: Devuelve metadatos de evidencias
    UI-->>Gestor: Abre modal "Evidencias" con enlaces "Descargar Evidencia N"

    Note over Gestor,S3: Flujo 3: Descarga Segura de Archivo
    Gestor->>UI: Pulsa enlace "Descargar Evidencia 1"
    UI->>Gateway: GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias/8801/url-descarga
    Gateway->>Core: Solicita enlace de descarga temporal
    Core->>DB: Obtiene s3_key del archivo 8801
    Core->>S3: Invoca S3Presigner (SigV4, duración 15 minutos)
    S3-->>Core: Retorna Presigned URL temporal
    Core-->>Gateway: HTTP 200 OK con URL prefirmada
    Gateway-->>UI: Devuelve JSON con Presigned URL
    UI->>S3: Descarga directa vía HTTPS GET usando Presigned URL
    S3-->>UI: Stream de bytes del archivo (PDF / ZIP)
    UI-->>Gestor: Archivo descargado en equipo local
```

---

## 10. Arquitectura de Frontend (Angular 18+)

### 10.1 Gestión Reactiva con Signals
* La vista implementa señales reactivas (`signal`, `computed`) para el almacenamiento en memoria de las partidas consultadas y la lista de evidencias técnicas:
  * `ptrResumenSignal = signal<PtrResumenModel | null>(null);`
  * `partidasDetalleSignal = signal<PartidaAsociadaModel[]>([]);`
  * `evidenciasSignal = signal<EvidenciaModel[]>([]);`
  * `isLoadingSignal = signal<boolean>(false);`

### 10.2 Erradicación Poka-Yoke de "EDITAR" en Plantillas de Interfaz
* En la plantilla Angular Material `mdl-consulta-ptr.component.html`:
  * El encabezado del diálogo (`mat-dialog-title`) define estrictamente el texto: `"AUDITORÍA DE PARTIDAS PTR"`.
  * El botón de acción está configurado como botón primario (`mat-flat-button`) con la acción `verPartidas()` y etiqueta `"Ver Partidas"`.
  * La tabla aplica estilos condicionales para pintar las columnas con la directiva:
    `[ngClass]="{'bg-yellow-highlight': col === 'cantidadInicial' || col === 'cantidadFinal'}"`.

---

## 11. Quality Gates Técnicos, Resiliencia y Criterios DoD

* **Cobertura de Pruebas Automatizadas:** Mínimo de 85% en pruebas unitarias backend (JUnit 5 + Mockito) y frontend (Karma + Jasmine).
* **Pruebas de Integración con Testcontainers:** Verificación de consultas sobre instancia de PostgreSQL en contenedor Docker.
* **Control de Excepciones y Resiliencia:** Manejo centralizado mediante `@RestControllerAdvice` retornando respuestas Problem Details (RFC 7807) con códigos SSOT.
* **Trazabilidad SonarQube:** Cero vulnerabilidades críticas o bloqueantes, deuda técnica menor a 5%.
* **Revisión de Seguridad:** Cumplimiento con lineamientos CoE de Seguridad: cabeceras HSTS, CSP y verificación de expiración de token JWT.
