---
id: HU-PAN-006
title: "Especificación Técnica (SDD): Descarga y Visualización de Documentos de Actas Oficiales de Obra"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-012
  - RN-GLO-002
  - RN-GLO-005
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-006 -- Especificación Técnica (SDD): Descarga y Visualización de Documentos de Actas Oficiales de Obra

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura + Amazon S3 Pre-signed URLs)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la validación de existencia y permisos sobre Amazon Aurora PostgreSQL (Read Replica), la verificación física en Amazon S3 (`HeadObject`) y la emisión segura de URLs prefirmadas (`Pre-signed GET URL`) para la descarga directa sin modal intermedio del Acta Oficial de Obra Madre en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Descarga Segura de Acta (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta`):**
   - Validar existencia de la Obra Madre en `pangeaco.itemplan_madre` y aplicar segregación multitenant obligatoria (`RN-GLO-002`) cuando el usuario posee rol `ROLE_EECC` comparando `itemplan_madre.id_empresa_colab == jwt.empresaColabId`.
   - Verificar la existencia del registro documental vigente en `pangeaco.documento_acta_madre` (y cumplimiento de firma completa `RN-PAN-003` / `RN-GLO-005` / `RN-PAN-012`). Si la obra carece de acta emitida, responder `HTTP 404 Not Found` con código oficial `MSG-PAN-003` (defensa en profundidad si se invoca directamente el endpoint evitando el botón deshabilitado en UI).
   - Validar la extensión registrada contra la lista blanca autorizada (`pdf`, `zip`, `rar`) y sanitizar el nombre de salida normalizado `Acta_{itemplanMadre}.{ext}` para prevenir ataques de CRLF / Header Injection.
   - Ejecutar `s3Client.headObject(...)` contra el bucket de actas en Amazon S3; si el objeto no existe (`NoSuchKeyException`) o no es accesible, responder `HTTP 404 Not Found` con código oficial `MSG-PAN-008`.
   - Generar una `Pre-signed GET URL` mediante `S3Presigner` con expiración estricta de **300 segundos (5 minutos)** y parámetros firmados `ResponseContentDisposition = attachment; filename="Acta_{itemplanMadre}.{ext}"` y `ResponseContentType` acorde al archivo (`application/pdf`, `application/zip`, `application/vnd.rar`).
2. **Descarga Directa en Microfrontend Angular (`ActaDownloadService`):**
   - Utilizar el campo booleano `tieneActa` expuesto por `HU-PAN-001` (`GET /api/v1/pangeaco/obras-madre`) para renderizar el botón habilitado o el estado deshabilitado `"Sin Acta"` con tooltip `MSG-PAN-003`.
   - Al pulsar el botón habilitado, invocar `GET .../documento-acta`, mostrar el toast `MSG-PAN-007` y disparar inmediatamente la descarga forzada directa al navegador mediante enlace oculto (`<a href="downloadUrl" rel="noopener">`), sin abrir modal de previsualización ni salir de la bandeja principal.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Transacción BD `@Transactional(readOnly = true)` contra Aurora Read Replica (`SELECT-only`) e IAM Role for Service Accounts (IRSA) limitado estrictamente a `s3:GetObject` y `s3:HeadObject` (sin `PutObject` ni `DeleteObject`).

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC, timeout 10s (`MSG-PAN-005`), inyección de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, Spring Cloud AWS v3 (`software.amazon.awssdk:s3`), distroless Temurin 21. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x Reader Endpoint, HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Bucket `telecom-pangeaco-actas-<env>-us-east-1` | Amazon S3 con **Block Public Access**, cifrado **SSE-S3**, acceso vía IRSA limitado a `s3:GetObject` y `s3:HeadObject`, timeout SDK `5000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ActaDownloadService` en `BandejaObrasMadreComponent`) | Botón reactivo dependiente de `tieneActa`, tooltip `MSG-PAN-003`, toasts `MSG-PAN-007` / `MSG-PAN-008` y descarga directa sin modal. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Métricas de latencia de `HeadObject`/presigning, tasa de 404 S3 (`MSG-PAN-008`) y auditoría de descargas por usuario/EECC. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad del contenedor en EKS.
* `GET /actuator/health/readiness` — Valida `DataSourceHealthIndicator` (Aurora Read Replica) y `S3ActasBucketHealthIndicator` (verificación liviana de permisos IAM hacia el bucket de actas).

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario `ROLE_EECC` intenta descargar acta de Obra Madre de otra contrata o carece de scope `pangeaco:actas:read` | `MSG-ERR-001` | Validación en capa Service + evento de auditoría de seguridad en CloudWatch. |
| **`PAN-VAL-400`** | `400` | Código `itemplanMadre` malformado o parámetro inválido | Error de validación | `@Validated` en Controller rechaza la petición antes de acceder a BD o S3. |
| **`PAN-IPM-404`** | `404` | Obra Madre inexistente en `pangeaco.itemplan_madre` | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta estructurada 404. |
| **`PAN-ACTA-404`** | `404` | Obra Madre existe pero no registra acta oficial emitida (`RN-PAN-012`) | `MSG-PAN-003` | Defensa en profundidad si se elude el botón deshabilitado en UI. |
| **`PAN-S3-404`** | `404` | Objeto ausente en Amazon S3 (`NoSuchKeyException`) o enlace temporal expirado | `MSG-PAN-008` | Frontend despliega toast de advertencia sin perder estado de la bandeja. |
| **`PAN-TIMEOUT-504`** | `504` | Timeout de BD (`9s`), AWS SDK S3 (`5s`) o API Gateway (`10s`) | `MSG-PAN-005` | Cancelación controlada y notificación amigable para reintento. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada al firmar URL S3 o consultar metadatos | Error interno controlado | Log estructurado con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado al documento de acta de M-EXT-24-12-001 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-003: La Obra Madre M-EXT-24-11-020 no cuenta con acta oficial emitida.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-008: Objeto S3 no encontrado para acta de M-EXT-24-12-001 (key=actas/2024/12/M-EXT-24-12-001/Acta_M-EXT-24-12-001.pdf).`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera agotado al resolver documento de acta de M-EXT-24-12-001.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Fallo inesperado al generar URL prefirmada S3 de acta oficial.`

### 4.2 Orquestación Técnica Detallada
1. **Control de Acceso y Existencia (`DocumentoActaQueryService`):**
   - Consulta `pangeaco.itemplan_madre` por `itemplanMadre`. Si no existe $\rightarrow$ `404 (PAN-IPM-404)`.
   - Valida `RN-GLO-002`: si el usuario posee `ROLE_EECC` y `obraMadre.idEmpresaColab != jwt.empresaColabId` $\rightarrow$ `403 (MSG-ERR-001)`.
2. **Resolución de Metadato Documental (`RN-PAN-012` / `RN-PAN-003`):**
   - Consulta el registro vigente en `pangeaco.documento_acta_madre` (`es_vigente = TRUE`). Si no existe o `s3_object_key` es nulo $\rightarrow$ `404 (MSG-PAN-003)`.
   - Valida que `extension` pertenezca a `{pdf, zip, rar}` y construye el nombre sanitizado `Acta_{itemplanMadre}.{extension}` (permitiendo únicamente `[A-Za-z0-9._-]`).
3. **Verificación Física y Firma Temporal S3:**
   - Ejecuta `s3Client.headObject(bucket, s3ObjectKey)`. Ante `NoSuchKeyException` o error `404` de S3, retorna `404 (MSG-PAN-008)`.
   - Invoca `s3Presigner.presignGetObject(...)` con `signatureDuration = Duration.ofSeconds(300)`, `responseContentDisposition = "attachment; filename=\"Acta_" + safeCode + "." + ext + "\""` y `responseContentType = contentType`.
   - Retorna `HTTP 200 OK` con el contrato JSON conteniendo `downloadUrl`, `nombreArchivo`, `extension`, `contentType`, `tamanoBytes` y `expiresInSeconds: 300`, registrando una línea de auditoría de solo lectura en CloudWatch (`actor`, `itemplanMadre`, `correlationId`).
   - En modo opcional (`?redirect=true`), el endpoint puede responder `HTTP 302 Found` con cabecera `Location: <downloadUrl>` y `Cache-Control: no-store`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` | `pangeaco:actas:read` | Valida permisos y disponibilidad S3 y genera URL prefirmada (TTL 300s) para descarga directa del acta oficial. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad distribuida E2E. |
| `itemplanMadre` | Path | `string` | **Sí** | — | Código único de Obra Madre (`@NotBlank @Pattern("^[A-Za-z0-9-]+$") @Size(max=30)`). |
| `redirect` | Query | `boolean` | No | `false` | `false` retorna JSON con URL prefirmada (default Angular para toast `MSG-PAN-007`); `true` retorna `302 Found`. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código rector de la Obra Madre. |
| `nombreArchivo` | `string` | `"Acta_M-EXT-24-12-001.pdf"` | Nombre normalizado forzado en `Content-Disposition: attachment`. |
| `extension` | `string` | `"pdf"` | Extensión original validada (`pdf`, `zip`, `rar`). |
| `contentType` | `string` | `"application/pdf"` | MIME Type oficial (`application/pdf`, `application/zip`, `application/vnd.rar`). |
| `tamanoBytes` | `long` | `1458290` | Tamaño exacto reportado por S3 `HeadObject`. |
| `fechaEmision` | `string` | `"2024-12-26T16:15:05Z"` | Marca temporal de emisión/archivo del acta oficial (ISO-8601 UTC). |
| `downloadUrl` | `string` | `"https://telecom-pangeaco-actas-prod.s3...&X-Amz-Expires=300"` | URL prefirmada S3 de lectura temporal para descarga directa. |
| `expiresInSeconds` | `integer` | `300` | Vigencia máxima en segundos del enlace temporal. |
| `noticeCode` | `string` | `"MSG-PAN-007"` | Código informativo oficial para toast de inicio de descarga. |
| `noticeMessage` | `string` | `"Iniciando descarga segura del documento de acta oficial..."` | Mensaje oficial asociado a `MSG-PAN-007`. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa con URL Prefirmada S3 (`HTTP 200 OK`)

```json
{
  "itemplanMadre": "M-EXT-24-12-001",
  "nombreArchivo": "Acta_M-EXT-24-12-001.pdf",
  "extension": "pdf",
  "contentType": "application/pdf",
  "tamanoBytes": 1458290,
  "fechaEmision": "2024-12-26T16:15:05Z",
  "downloadUrl": "https://telecom-pangeaco-actas-prod.s3.us-east-1.amazonaws.com/actas/2024/12/M-EXT-24-12-001/Acta_M-EXT-24-12-001.pdf?response-content-disposition=attachment%3B%20filename%3D%22Acta_M-EXT-24-12-001.pdf%22&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Expires=300&X-Amz-Signature=...",
  "expiresInSeconds": 300,
  "noticeCode": "MSG-PAN-007",
  "noticeMessage": "Iniciando descarga segura del documento de acta oficial..."
}
```

### 7.2 Obra Madre Sin Acta Emitida (`HTTP 404 Not Found` — `MSG-PAN-003`)

```json
{
  "timestamp": "2026-12-06T23:50:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-003",
  "message": "El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación.",
  "correlationId": "77a8b9c0-d1e2-43f4-56ab-7890123456ab",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-11-020/documento-acta"
}
```

### 7.3 Archivo No Disponible en S3 (`HTTP 404 Not Found` — `MSG-PAN-008`)

```json
{
  "timestamp": "2026-12-06T23:50:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-008",
  "message": "El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado.",
  "correlationId": "88b9c0d1-e2f3-44a5-67bc-8901234567bc",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/documento-acta"
}
```

### 7.4 Acceso Denegado Multitenant (`HTTP 403 Forbidden` — `MSG-ERR-001`) / Validación (`HTTP 400`)

```json
{
  "timestamp": "2026-12-06T23:50:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar o descargar el documento de acta de esta obra.",
  "correlationId": "99c0d1e2-f3a4-45b6-78cd-9012345678cd",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/documento-acta"
}
```

### 7.5 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`) / Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:50:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente.",
  "correlationId": "aa1b2c3d-4e5f-46a7-89de-0123456789de",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/documento-acta"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Metadatos de Acta Oficial** | Aurora PG Read Replica (`itemplan_madre`, `documento_acta_madre`) | `ms-pangeaco-query` | `READ-ONLY` | Índice único parcial sobre `(itemplan_madre) WHERE es_vigente = TRUE`. |
| **Descarga Directa de Acta** | Amazon S3 (`telecom-pangeaco-actas-<env>-us-east-1`) | Navegador directo vía Pre-signed GET URL | `READ-ONLY` | `HeadObject` previo, TTL 300s, `Content-Disposition: attachment`, cero proxy de binarios en JVM. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación pura de lectura documental (`RN-PAN-005`); no emite eventos de dominio. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS pangeaco.documento_acta_madre (
    id_documento_acta     BIGSERIAL PRIMARY KEY,
    itemplan_madre        VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    codigo_solicitud      VARCHAR(40) REFERENCES pangeaco.solicitud_orden_compra(codigo_solicitud),
    s3_bucket             VARCHAR(120) NOT NULL,
    s3_object_key         VARCHAR(600) NOT NULL,
    nombre_original       VARCHAR(255) NOT NULL,
    extension             VARCHAR(10) NOT NULL CHECK (extension IN ('pdf', 'zip', 'rar')),
    content_type          VARCHAR(100) NOT NULL,
    tamano_bytes          BIGINT,
    es_vigente            BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_emision         TIMESTAMPTZ NOT NULL
);

-- Índice único parcial para resolución O(1) del acta oficial vigente por Obra Madre
CREATE UNIQUE INDEX IF NOT EXISTS uq_documento_acta_madre_vigente
    ON pangeaco.documento_acta_madre (itemplan_madre)
    WHERE es_vigente = TRUE;
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ DOCUMENTO_ACTA_MADRE : "custodia_acta_oficial"
    SOLICITUD_ORDEN_COMPRA ||--o| DOCUMENTO_ACTA_MADRE : "respalda_certificacion"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
        int id_estado_plan FK
        boolean tiene_acta
    }
    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        int id_estado_firma FK
    }
    DOCUMENTO_ACTA_MADRE {
        bigint id_documento_acta PK
        varchar itemplan_madre FK
        varchar codigo_solicitud FK
        varchar s3_bucket
        varchar s3_object_key
        varchar extension
        varchar content_type
        bigint tamano_bytes
        boolean es_vigente
        timestamptz fecha_emision
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Jefatura / Auditor)
    participant UI as Angular 17+ (BandejaObrasMadreComponent)
    participant GW as AWS API Gateway
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as DocumentoActaQueryService
    participant DB as Aurora PG (Read Replica)
    participant S3 as Amazon S3 (Bucket Actas Privado)

    Usuario->>UI: Clic en botón activo Descargar Acta (M-EXT-24-12-001)
    UI->>GW: GET /api/v1/pangeaco/obras-madre/M-EXT-24-12-001/documento-acta
    GW->>Auth: Valida JWT Bearer y scope pangeaco:actas:read

    alt Token inválido o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Token válido
        Auth->>Svc: Contexto de seguridad (roles, empresaColabId)
        Svc->>DB: Valida existencia de Obra Madre, propiedad EECC (RN-GLO-002) y documento_acta_madre
        alt EECC no autorizada
            Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
        else Obra sin acta registrada (RN-PAN-012)
            Svc-->>UI: HTTP 404 Not Found (MSG-PAN-003)
        else Metadato de acta vigente encontrado
            Svc->>S3: HeadObject(bucket, s3_object_key)
            alt Objeto ausente en S3 (NoSuchKey)
                S3-->>Svc: 404 NoSuchKey
                Svc-->>UI: HTTP 404 Not Found (MSG-PAN-008)
                UI-->>Usuario: Muestra toast de advertencia MSG-PAN-008
            else Objeto disponible en S3
                S3-->>Svc: 200 OK (ContentLength, ETag)
                Svc->>S3: Presign GetObject (TTL 300s, Content-Disposition: attachment; filename="Acta_M-EXT-24-12-001.pdf")
                S3-->>Svc: Pre-signed GET URL
                Svc-->>UI: HTTP 200 OK (downloadUrl, nombreArchivo, MSG-PAN-007)
                UI-->>Usuario: Muestra toast MSG-PAN-007 e inicia descarga directa desde S3
                UI->>S3: GET Pre-signed URL (descarga directa sin modal)
                S3-->>Usuario: Stream binario Acta_M-EXT-24-12-001.pdf
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE
* **Gobierno de API:** Recurso REST semántico `/api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta`, atributos en estricto `camelCase`, cabeceras `Cache-Control: no-store` y `X-Content-Type-Options: nosniff`, contrato OpenAPI 3.0.3 validado.
* **CoE Seguridad:** Validación JWT OIDC en API Gateway y Resource Server, control multitenant `RN-GLO-002` antes de tocar S3, bucket S3 con Block Public Access y SSE-S3, IRSA mínimo privilegio (`s3:GetObject`, `s3:HeadObject`), URL prefirmada de vida corta (300s), allowlist de extensiones (`.pdf`, `.zip`, `.rar`) y sanitización de nombre de archivo contra Header Injection.
* **CoE Observabilidad:** Propagación de `X-Correlation-Id`, trazas `{Servicio}: code--> {code}:message->{message}`, auditoría estructurada de descargas exitosas y bloqueadas en CloudWatch, métricas de latencia S3 y tasa de `MSG-PAN-008`, health checks `/actuator/health`.
* **CoE FrontEnd:** Control accesible (`aria-disabled="true"`, `title`/`matTooltip` con `MSG-PAN-003` cuando `tieneActa === false`), descarga directa sin ventanas emergentes ni pérdida de estado de la grilla `HU-PAN-001`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI 3.0.3, DDL con índice único parcial `uq_documento_acta_madre_vigente`, política IAM IRSA de solo lectura y payloads (200, 403, 404-MSG-PAN-003, 404-MSG-PAN-008, 504/500) definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + LocalStack S3) validando presigning `.pdf`/`.zip`/`.rar`, `NoSuchKeyException` (`MSG-PAN-008`), obra sin acta (`MSG-PAN-003`), bloqueo multitenant (`MSG-ERR-001`) y sanitización de cabeceras con cobertura $\ge 85\%$.
- [ ] Pruebas de componente Angular verificando botón activo vs. deshabilitado `"Sin Acta"`, tooltip `MSG-PAN-003`, toast `MSG-PAN-007` y descarga directa sin modal.
- [ ] SonarQube Quality Gate Passed y despliegue verificado en Staging.
