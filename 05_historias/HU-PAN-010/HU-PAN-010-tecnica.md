---
id: HU-PAN-010
title: "Especificación Técnica (SDD): Consulta y Descarga de Evidencias de Campo del Itemplan Hijo"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-016
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-010 -- Especificación Técnica (SDD): Consulta y Descarga de Evidencias de Campo del Itemplan Hijo

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura + Amazon S3 Pre-signed GET URLs)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define los contratos REST OpenAPI 3.0.3, la lectura de metadatos de evidencias de campo en Amazon Aurora PostgreSQL 16 (Read Replica) y el flujo de descarga unitaria directa mediante **Pre-signed GET URLs** de Amazon S3 en `ms-pangeaco-query`, reutilizando los endpoints canónicos del dominio `pangeaco` definidos en `FLUJO-PAN-002` y `HU-PAN-002`.

### 1.1 Responsabilidades Principales
1. **Listado de Evidencias de Campo (`GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias`):**
   - Validar el formato estricto de `itemplan` mediante expresión regular `^\d{2}-\d{10}$` (13 caracteres, `400 Bad Request / MSG-PAN-009` si incumple).
   - Verificar existencia en `pangeaco.itemplan` (`404 Not Found` si no existe), verificar pertenencia multitenant (`RN-GLO-002`) comparando `itemplan.id_empresa_colab` contra el claim `empresaColabId` del JWT para usuarios `ROLE_EECC` (`403 Forbidden / MSG-ERR-001`), y validar que la obra no se encuentre en estado `CANCELADO` (`409 Conflict` si se invoca indebidamente sobre una obra cancelada, `RN-PAN-016`).
   - Consultar `pangeaco.evidencia_itemplan` ordenado por `fecha_registro ASC, id_evidencia ASC`, asignar correlativo secuencial (`1..N`), normalizar `usuarioRegistro` y `usuarioValidado` (cuando exista) en mayúsculas, y preservar valores opcionales ausentes como `null` (renderizados en Frontend como `"-"`).
   - Si el Itemplan Hijo no posee registros, responder `HTTP 200 OK` con `items: []` y `metadata.noticeCode = "MSG-PAN-014"`.
2. **Descarga Directa Segura vía Amazon S3 (`GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga`):**
   - Revalidar JWT, scope `pangeaco:evidencias:read`, pertenencia multitenant (`RN-GLO-002`), estado activo de la obra y vínculo estricto `evidencia.itemplan == path.itemplan` (prevención de IDOR).
   - Ejecutar verificación liviana `HeadObject` vía `S3Client` sobre el bucket privado `telecom-pangeaco-evidencias-<env>-us-east-1`. Ante `NoSuchKeyException`, retornar `HTTP 404 Not Found` con código `MSG-PAN-004` sin filtrar detalles internos ni XML de AWS.
   - Sanitizar `nombreArchivo` (removiendo caracteres de control/CRLF y path traversal) y generar una `Pre-signed GET URL` mediante `S3Presigner` con expiración de **300 segundos (5 minutos)** y cabecera `ResponseContentDisposition: attachment; filename="<nombreSanitizado>"`.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Consultas anotadas con `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint (`pangea_readonly`, exclusivo `SELECT`) y acceso a S3 mediante IRSA limitado exclusivamente a `s3:GetObject` y `s3:HeadObject`.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── EvidenciaItemplanController.java
├── service/
│   ├── EvidenciaQueryService.java
│   └── S3PresignedDownloadService.java
├── repository/
│   ├── ItemplanReadRepository.java
│   └── EvidenciaItemplanReadRepository.java
├── model/
│   ├── ItemplanReadEntity.java
│   ├── EstadoPlanReadEntity.java
│   └── EvidenciaItemplanReadEntity.java
├── dto/
│   └── response/
│       ├── EvidenciasItemplanResponseDTO.java
│       ├── EvidenciaItemDTO.java
│       └── EvidenciaDescargaResponseDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, Spring Cloud AWS v3 (`software.amazon.awssdk:s3`), imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Bucket `telecom-pangeaco-evidencias-<env>-us-east-1` | Amazon S3 con **Block Public Access**, cifrado **SSE-S3**, acceso vía **IRSA** únicamente con permisos `s3:GetObject` y `s3:HeadObject`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalEvidenciasItemplanComponent`) | Standalone Component con Angular Signals, tabla de 7 columnas de solo lectura, normalización `null -> "-"`, toast `MSG-PAN-007` y descarga directa HTTPS contra S3. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E cubriendo Aurora y AWS SDK S3, y métricas de tasa `MSG-PAN-004`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica disponibilidad del runtime JVM.
* `GET /actuator/health/readiness` — Valida pool HikariCP (Aurora Read Replica) y `S3BucketHealthIndicator` (verificación liviana de acceso IAM al bucket de evidencias).
* `GET /actuator/prometheus` — Expone latencias de `/evidencias`, `/descarga`, `HeadObject` y conteo de respuestas `MSG-PAN-004`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:evidencias:read` o usuario `ROLE_EECC` intenta consultar/descargar obra de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + log de auditoría de seguridad. |
| **`PAN-MASK-400`** | `400` | Path param `itemplan` incumple `^\d{2}-\d{10}$` o `evidenciaId <= 0` | `MSG-PAN-009` | `@Pattern` / `@Positive` rechaza la solicitud antes de acceder a Aurora o S3. |
| **`PAN-IP-404`** | `404` | Itemplan Hijo o `evidenciaId` inexistente o no asociado al `itemplan` de ruta | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta 404 sanitizada (anti-IDOR). |
| **`PAN-S3-404`** | `404` | Objeto de evidencia no encontrado en Amazon S3 (`NoSuchKeyException`) | `MSG-PAN-004` | Frontend despliega notificación de advertencia sin cerrar el modal. |
| **`PAN-EST-409`** | `409` | Invocación directa sobre un Itemplan Hijo en estado `CANCELADO` (`RN-PAN-016`) | Operación no habilitada | Bloqueo defensivo en backend coherente con deshabilitación en UI. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta excede `statement_timeout` (9s), timeout SDK S3 (5s) o API GW (10s) | `MSG-PAN-005` | Cancelación segura de query/llamada S3 y aviso amigable al usuario. |
| **`PAN-INT-500`** | `500` | Error no controlado al consultar Aurora o firmar URL S3 | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '25-5592' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado a evidencias del Itemplan 25-5592500052 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-004: Objeto S3 no encontrado para evidenciaId=9102 (key=evidencias/2025/03/25-5592500052/sustento_campo.pdf).`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al generar enlace seguro S3 para evidenciaId=9102.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Fallo inesperado al generar URL prefirmada S3.`

### 4.2 Flujo Técnico de Ejecución
1. **Consulta del Listado de Evidencias (`EvidenciaQueryService`):**
   - Valida JWT, scope `pangeaco:evidencias:read` y máscara `^\d{2}-\d{10}$`.
   - Carga `pangeaco.itemplan` junto con `estado_plan`: verifica existencia (`404`), pertenencia EECC (`403 / MSG-ERR-001`) y que `estado_plan.descripcion != 'CANCELADO'` (`409`).
   - Lee `pangeaco.evidencia_itemplan` ordenado por `fecha_registro ASC, id_evidencia ASC`, asignando `correlativo = 1..N` y normalizando `usuarioRegistro` y `usuarioValidado` (cuando no nulo) a mayúsculas.
   - Si no hay filas, retorna `items: []` con `metadata.noticeCode = "MSG-PAN-014"`.
2. **Descarga Unitaria Segura (`S3PresignedDownloadService`):**
   - Valida nuevamente existencia, pertenencia EECC y vínculo exacto `(evidenciaId, itemplan)`.
   - Invoca `s3Client.headObject(...)` (timeout 5 s). Si S3 responde `NoSuchKeyException` $\rightarrow$ `404 (MSG-PAN-004)`.
   - Sanitiza `nombreArchivo` y firma `GetObjectPresignRequest` con `signatureDuration = Duration.ofSeconds(300)` y `responseContentDisposition = "attachment; filename=\"...\""`.
   - El cliente Angular recibe `downloadUrl`, muestra toast `MSG-PAN-007` y dispara la descarga directa navegador $\leftrightarrow$ Amazon S3 vía HTTPS TLS 1.3, evitando saturar memoria o ancho de banda de los pods EKS.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/evidencias` | `pangeaco:evidencias:read` | Obtiene la relación cronológica de evidencias de campo y metadatos de carga/validación de un Itemplan Hijo. |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga` | `pangeaco:evidencias:read` | Verifica disponibilidad del archivo en S3 y emite una Pre-signed GET URL (TTL 300s) para descarga unitaria directa. |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Ambos | `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| Ambos | `X-Correlation-Id` | Header | `UUID` | No | Traza distribuida E2E. |
| Ambos | `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`. |
| `/descarga` | `evidenciaId` | Path | `long` | **Sí** | `@Positive` — Identificador único de la evidencia vinculada al `itemplan`. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de `/itemplans/{itemplan}/evidencias`

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplan` | `string` | `"25-5592500052"` | Código del Itemplan Hijo consultado (subtítulo del modal). |
| `items[].correlativo` | `integer` | `1` | Número secuencial de fila (`#`). |
| `items[].evidenciaId` | `long` | `9102` | Identificador interno para solicitar descarga unitaria. |
| `items[].nombreArchivo` | `string` | `"evidencia_campo_25-5592500052.pdf"` | Nombre original del archivo custodiado. |
| `items[].contentType` | `string` | `"application/pdf"` | Tipo MIME del archivo (`.pdf`, `.zip`, `.rar`, `image/*`). |
| `items[].fechaRegistro` | `string` | `"2025-03-27T17:41:25Z"` | Fecha/hora de carga inicial ISO-8601 UTC (UI formatea `YYYY-MM-DD HH:mm:ss` en `America/Lima`). |
| `items[].fechaActualizacion` | `string` | `"2025-03-28T18:57:59Z"` / `null` | Fecha/hora de última actualización o `null` (UI muestra `"-"`). |
| `items[].usuarioRegistro` | `string` | `"IVONNE NOELINA"` | Nombre completo del usuario emisor en mayúsculas. |
| `items[].usuarioValidado` | `string` | `"FERNANDO LOZADA"` / `null` | Nombre completo del supervisor validador en mayúsculas o `null` (UI muestra `"-"`). |
| `items[].fechaValidado` | `string` | `"2025-03-30T21:40:00Z"` / `null` | Fecha/hora de validación técnica o `null` (UI muestra `"-"`). |
| `metadata.totalEvidencias` | `integer` | `1` | Conteo total de evidencias del Itemplan. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-014"` / `null` | Presente únicamente cuando `items` está vacío. |
| `metadata.noticeMessage` | `string` | `"El Itemplan seleccionado..."` / `null` | Texto oficial de `MSG-PAN-014` cuando no existen evidencias. |

### 6.2 Respuesta de `/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga`

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `evidenciaId` | `long` | `9102` | Identificador de la evidencia solicitada. |
| `itemplan` | `string` | `"25-5592500052"` | Código del Itemplan Hijo propietario. |
| `nombreArchivo` | `string` | `"evidencia_campo_25-5592500052.pdf"` | Nombre sanitizado con extensión original. |
| `contentType` | `string` | `"application/pdf"` | Tipo MIME detectado. |
| `downloadUrl` | `string` | `"https://telecom-pangeaco-evidencias...&X-Amz-Expires=300"` | Pre-signed GET URL temporal hacia Amazon S3. |
| `expiresInSeconds` | `integer` | `300` | Tiempo de vigencia del enlace (5 minutos). |
| `noticeCode` | `string` | `"MSG-PAN-007"` | Código informativo para toast de inicio de descarga. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Listado de Evidencias Exitoso (`HTTP 200 OK`)

```json
{
  "itemplan": "25-5592500052",
  "items": [
    {
      "correlativo": 1,
      "evidenciaId": 9102,
      "nombreArchivo": "evidencia_campo_25-5592500052.pdf",
      "contentType": "application/pdf",
      "fechaRegistro": "2025-03-27T17:41:25Z",
      "fechaActualizacion": "2025-03-28T18:57:59Z",
      "usuarioRegistro": "IVONNE NOELINA",
      "usuarioValidado": null,
      "fechaValidado": null
    }
  ],
  "metadata": {
    "totalEvidencias": 1,
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Obra Hija sin Evidencias (`HTTP 200 OK` — `MSG-PAN-014`)

```json
{
  "itemplan": "25-5592500099",
  "items": [],
  "metadata": {
    "totalEvidencias": 0,
    "noticeCode": "MSG-PAN-014",
    "noticeMessage": "El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."
  }
}
```

### 7.3 Emisión de Pre-signed URL de Descarga (`HTTP 200 OK`)

```json
{
  "evidenciaId": 9102,
  "itemplan": "25-5592500052",
  "nombreArchivo": "evidencia_campo_25-5592500052.pdf",
  "contentType": "application/pdf",
  "downloadUrl": "https://telecom-pangeaco-evidencias-prod.s3.us-east-1.amazonaws.com/evidencias/2025/03/25-5592500052/evidencia_campo_25-5592500052.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Expires=300&X-Amz-Signature=...",
  "expiresInSeconds": 300,
  "noticeCode": "MSG-PAN-007"
}
```

### 7.4 Archivo Ausente en Amazon S3 (`HTTP 404 Not Found` — `MSG-PAN-004`)

```json
{
  "timestamp": "2026-12-07T05:20:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-004",
  "message": "El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud.",
  "correlationId": "b2c3d4e5-f6a7-8901-bcde-2345678901fa",
  "path": "/api/v1/pangeaco/itemplans/25-5592500052/evidencias/9102/descarga"
}
```

### 7.5 Acceso Multitenant Denegado (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T05:20:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar o descargar las evidencias de esta obra.",
  "correlationId": "c3d4e5f6-a7b8-9012-cdef-3456789012ab",
  "path": "/api/v1/pangeaco/itemplans/25-5592500052/evidencias"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Metadatos de Evidencias** | Aurora PG Read Replica (`itemplan`, `estado_plan`, `evidencia_itemplan`) | REST JSON hacia Angular | `READ-ONLY` | Índice `(itemplan, fecha_registro ASC, id_evidencia ASC)` evita sort en disco. |
| **Descarga Unitaria de Evidencia** | Amazon S3 (`telecom-pangeaco-evidencias-<env>-us-east-1`) | Navegador directo vía Pre-signed GET URL | `READ-ONLY` | `HeadObject` previo + TTL 300s + `Content-Disposition: attachment`; cero proxy de binarios en JVM. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% de consulta y descarga sin publicación de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.evidencia_itemplan (
    id_evidencia          BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    nombre_archivo        VARCHAR(255) NOT NULL,
    s3_object_key         VARCHAR(600) NOT NULL,
    content_type          VARCHAR(100),
    fecha_registro        TIMESTAMPTZ NOT NULL,
    fecha_actualizacion   TIMESTAMPTZ,
    usuario_registro      VARCHAR(150) NOT NULL,
    usuario_validado      VARCHAR(150),
    fecha_validado        TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_evidencia_itemplan_fecha_asc
    ON pangeaco.evidencia_itemplan (itemplan, fecha_registro ASC, id_evidencia ASC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    ESTADO_PLAN ||--o{ ITEMPLAN : "estado_actual"
    ITEMPLAN ||--o{ EVIDENCIA_ITEMPLAN : "custodia_evidencias (RN-PAN-016)"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
    }
    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        int id_empresa_colab FK
        int id_estado_plan FK
    }
    ESTADO_PLAN {
        int id_estado_plan PK
        varchar descripcion
    }
    EVIDENCIA_ITEMPLAN {
        bigint id_evidencia PK
        varchar itemplan FK
        varchar nombre_archivo
        varchar s3_object_key
        varchar content_type
        timestamptz fecha_registro
        timestamptz fecha_actualizacion
        varchar usuario_registro
        varchar usuario_validado
        timestamptz fecha_validado
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Auditor)
    participant UI as Angular 17+ (ModalEvidenciasItemplanComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as EvidenciaQueryService / S3PresignedService
    participant DB as Aurora PG (Read Replica)
    participant S3 as Amazon S3 (Bucket Privado SSE-S3)

    Note over Usuario, DB: 1. Apertura del Modal y Listado de Evidencias
    Usuario->>UI: Clic en Evidencia de Itemplan 25-5592500052
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500052/evidencias
    GW->>Auth: Valida JWT y scope pangeaco:evidencias:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: Valida Itemplan activo y pertenencia EECC (RN-GLO-002)
    alt EECC no autorizada
        Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        Svc->>DB: SELECT evidencia_itemplan ORDER BY fecha_registro ASC, id_evidencia ASC
        DB-->>Svc: Lista de evidencias
        Svc-->>UI: HTTP 200 OK (con MSG-PAN-014 si items vacío)
        UI-->>Usuario: Renderiza tabla de 7 columnas (guiones "-" en nulls)
    end

    Note over Usuario, S3: 2. Descarga Unitaria Segura vía Pre-signed GET URL
    Usuario->>UI: Clic en Descargar Evidencia (evidenciaId=9102)
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500052/evidencias/9102/descarga
    GW->>Svc: Revalida JWT, EECC y pertenencia (evidenciaId, itemplan)
    Svc->>S3: HeadObject(bucket, s3ObjectKey)
    alt Objeto no existe en S3
        S3-->>Svc: NoSuchKeyException
        Svc-->>UI: HTTP 404 Not Found (MSG-PAN-004)
        UI-->>Usuario: Muestra alerta MSG-PAN-004 sin cerrar el modal
    else Objeto disponible
        S3-->>Svc: 200 OK (Metadata)
        Svc->>S3: PresignGetObject (TTL 300s, Content-Disposition attachment)
        S3-->>Svc: Pre-signed URL temporal
        Svc-->>UI: HTTP 200 OK (downloadUrl + MSG-PAN-007)
        UI-->>Usuario: Notifica MSG-PAN-007 y descarga directa desde S3 (TLS 1.3)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad (`CoE Seguridad.md` / `Lineamiento DevSecOps.md`):** Acceso a Amazon S3 exclusivo vía **IRSA** con permisos `s3:GetObject` y `s3:HeadObject` (cero credenciales estáticas); **Block Public Access** + cifrado **SSE-S3**; Pre-signed URLs efímeras (TTL 300 s) emitidas solo tras validar `RN-GLO-002` y vínculo `(evidenciaId, itemplan)`; sanitización contra header injection en `Content-Disposition`; rol Aurora exclusivo `SELECT`.
* **Gobierno de API (`Gobierno API.md`):** Contratos canónicos reutilizados (`/itemplans/{itemplan}/evidencias` y `/descarga`), JSON `camelCase`, ISO-8601 UTC y especificación OpenAPI 3.0.3.
* **CoE FinOps / Arquitectura (`CoE FinOps.md` / `CoE Arquitectura.md`):** Descarga directa cliente $\leftrightarrow$ S3 mediante Pre-signed GET URL elimina consumo innecesario de CPU/RAM y tráfico de salida en los pods EKS de `ms-pangeaco-query`.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Trazas OpenTelemetry cubriendo Aurora y llamadas AWS SDK S3, propagación de `X-Correlation-Id` y patrón `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Endpoints OpenAPI 3.0.3, arquitectura S3 Pre-signed URL (TTL 300 s + `HeadObject`), índice DDL ascendente y mensajes `MSG-PAN-007`, `MSG-PAN-004`, `MSG-PAN-014`, `MSG-ERR-001` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + LocalStack S3) validando listado, normalización de campos opcionales, descarga exitosa, manejo de `NoSuchKeyException` (`MSG-PAN-004`), bloqueo sobre obras canceladas y prevención IDOR EECC con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP` para Aurora + S3) y latencia $p95 < 300\text{ ms}$.
