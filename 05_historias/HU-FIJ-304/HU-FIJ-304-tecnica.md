---
id: "HU-FIJ-304"
title: "Especificación Técnica: Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-VAL-04"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-304 — Especificación Técnica: Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/valCoti/evidencias` (Permiso DB `115`, Padre `230`, controlador `cf_cotizacion/C_validar_cotizacion::evidencias`, `makeHTMLTablaEvidencias` / `zipTempFiles`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-304.md](HU-FIJ-304.md) | [HU-FIJ-304-funcional.md](HU-FIJ-304-funcional.md)

---

## 1. Alcance General Técnico

Implementar el servicio documental de validación previa en Amazon S3 y empaquetado streaming en formato **`application/zip`** para la descarga de evidencias remitidas por la Empresa Colaboradora (EECC) desde la Columna 1 (`EVIDENCIA`) de `VALIDAR COTIZACION`, cumpliendo estrictamente:

1. **Seguridad Exclusiva TDP vía OAuth2 + ABAC (`RN-GLO-001`):** El API Gateway y Spring Security (`@PreAuthorize` + guard ABAC) exigen `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y uno de los scopes `SCOPE_fija:validar_cotizacion_red:write`, `SCOPE_fija:admin:soporte` o `SCOPE_fija:sod_validar_cotizacion:audit`. Cualquier cuenta con `custom:tipo_actor == "EECC"` es bloqueada con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Validación Previa de Disponibilidad Documental en Amazon S3 (`RN-VAL-04`):** Antes de abrir el flujo binario de respuesta HTTP `200`, el backend consulta los metadatos en Aurora PostgreSQL Reader (`fija.cotizacion_red` y `fija.cotizacion_red_evidencia`) y ejecuta `HeadObject` en Amazon S3 para cada clave activa. Si el expediente no cuenta con archivos registrados o ningún objeto existe físicamente en S3 (`NoSuchKeyException`), retorna HTTP `404 Not Found` en formato RFC 7807 con código `MSG-FIJ-078` para que Angular lo presente en `tstNotificacionAlerta` sin provocar una página `404` rota en el navegador.
3. **Empaquetado ZIP Streaming Sin Buffering Total en Heap:** Mediante `StreamingResponseBody` + `ZipOutputStream` (Java 21 + AWS SDK v2 `S3Client.getObject`), transmite cada binario directamente desde S3 hacia el flujo HTTP `application/zip` (buffer de lectura de `8 KB` por chunk), evitando picos de memoria (`OutOfMemoryError`) ante archivos de hasta `40 MB`.
4. **Sanitización Anti *Path Traversal* y *Zip Slip*:** Valida el formato del parámetro `itemplan` (`^[0-9]{2}-[0-9]{6,15}$`) y normaliza cada nombre de entrada dentro del `.zip` (`Paths.get(nombre).getFileName().toString()`) deduplicando nombres repetidos.
5. **Auditoría Pasiva No Destructiva + Outbox:** Registra el evento de descarga en `fija.log_descarga_evidencia_cotizacion` y `fija.outbox_eventos` sin alterar `fija.cotizacion_red.situacion`, `etapa` ni el estado del `ItemPlan`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS con Virtual Threads habilitados), streaming HTTP activado (`spring.mvc.async.request-timeout=60s`). |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), soporte de *binary media types* (`application/zip`) y rate limiting por usuario. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-cotizaciones-{env}-us-east-1`) | Block Public Access activado, cifrado en reposo `SSE-S3` (`AES256`), acceso exclusivo mediante IAM Role (IRSA) con permisos mínimos `s3:HeadObject` y `s3:GetObject` sobre el prefijo `cotizaciones-red/*`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader + Writer) | Consulta de metadatos de expediente y adjuntos en *Reader Endpoint* (`@Transactional(readOnly = true)`); inserción pasiva de auditoría de descarga y outbox en *Writer Endpoint*. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Publicación vía *Transactional Outbox* (`fija.outbox_eventos`) del evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.evidencia_descargada` al tópico `telecom.fija.cotizacion-red.evidencia-descargada.v1` (particionado por `itemplan`), con DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, métricas `fija.validar_cotizacion.evidencia_zip.duracion`, `fija.validar_cotizacion.evidencia_zip.bytes`, `fija.validar_cotizacion.evidencia_zip.not_found.total` y logs estructurados JSON. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader/Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Storage (Amazon S3)** | `GET /actuator/health/s3` | Conectividad IAM Role (`HeadBucket`) sobre `telecom-fija-cotizaciones-*` | `503 Service Unavailable` | Alerta a Operaciones Cloud; detiene ruteo de descargas hacia nodos degradados. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers Kafka / Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos de auditoría permanecen seguros en `fija.outbox_eventos` hasta reconexión de MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y excepciones bajo `{Servicio}: code--> {code}:message->{message}` encapsulado en RFC 7807 (`application/problem+json`):

1. **Validación de Seguridad OAuth2 y Exclusividad TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha expirado, ingrese nuevamente!!` (`HTTP 401 Unauthorized`)
   * `TdpOnlySecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.` (`HTTP 403 Forbidden`)
   * Verifica `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"` además del scope autorizado en el JWT.
2. **Validación de Entrada y Estado Elegible del Expediente:**
   * Valida formato de `itemplan` (`^[0-9]{2}-[0-9]{6,15}$`). Ante formato malicioso o inválido retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Verifica en Aurora Reader que el `itemplan` exista en `fija.cotizacion_red` y no corresponda a proyecto `MAYORISTA` (`flg_mayorista = FALSE`). Si el expediente no pertenece a la bandeja de validación retorna `HTTP 409 Conflict` (`ERR-FIJ-409`).
3. **Verificación Previa en Amazon S3 y Empaquetado Streaming (`RN-VAL-04`):**
   * Obtiene los registros activos en `fija.cotizacion_red_evidencia` (con fallback al campo maestro `fija.cotizacion_red.s3_evidencia_key` para compatibilidad con cargas unitarias de `HU-FIJ-300`).
   * Ejecuta `S3Client.headObject(...)` para confirmar existencia física antes de emitir headers `200 OK`.
   * Si la lista está vacía o ningún objeto existe físicamente en S3:
     `EvidenciaZipService: code--> MSG-FIJ-078:message->El archivo de evidencia de cotización no se encuentra disponible en el servidor.` (`HTTP 404 Not Found` en JSON RFC 7807).
   * Si existen objetos válidos, responde `HTTP 200 OK` con `Content-Type: application/zip`, `Content-Disposition: attachment; filename="evidencias_{itemplan}.zip"`, `X-Content-Type-Options: nosniff` y `Cache-Control: no-store`, empaquetando en streaming mediante `ZipOutputStream`.
4. **Error Interno Controlado:**
   * `EvidenciaZipService: code--> ERR-FIJ-500:message->No fue posible generar el paquete ZIP de evidencias en este momento.` (`HTTP 500 Internal Server Error`, registrando `traceId` en CloudWatch sin exponer rutas S3 ni stack traces).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Path / Headers | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencia-zip` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | Path: `itemplan` (`String`, patrón `^[0-9]{2}-[0-9]{6,15}$`) \| Header: `Authorization: Bearer <JWT>`, `X-Correlation-Id` | `200 OK` (`application/zip`, `Content-Disposition: attachment; filename="evidencias_{itemplan}.zip"`) |
| `GET` | `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencias/metadata` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | Path: `itemplan` (`String`) \| Header: `Authorization: Bearer <JWT>` | `200 OK` (`EvidenciasCotizacionMetadataResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Respuesta `200 OK` — Descarga Binaria ZIP (`GET /evidencia-zip`) y Metadatos (`GET /evidencias/metadata`)

Cabeceras HTTP de `GET /api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip`:

```http
HTTP/1.1 200 OK
Content-Type: application/zip
Content-Disposition: attachment; filename="evidencias_25-1112420249.zip"
X-Content-Type-Options: nosniff
Cache-Control: no-store, no-cache, must-revalidate
X-Correlation-Id: 8c2e1f40-6b73-4f91-a210-91a3bc04e712
X-Evidence-File-Count: 2
```

Payload JSON de `GET /api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencias/metadata`:

```json
{
  "itemplan": "25-1112420249",
  "disponible": true,
  "cantidadArchivos": 2,
  "tamanoTotalBytes": 4218880,
  "nombrePaqueteZip": "evidencias_25-1112420249.zip",
  "archivos": [
    {
      "idEvidencia": 50120,
      "nombreArchivo": "memoria_calculo_25_1112420249.pdf",
      "contentType": "application/pdf",
      "tamanoBytes": 3145728,
      "fechaRegistro": "2026-01-06T14:22:10Z",
      "usuarioRegistro": "cgutierrez3"
    },
    {
      "idEvidencia": 50121,
      "nombreArchivo": "metrados_partidas_25_1112420249.xlsx",
      "contentType": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      "tamanoBytes": 1073152,
      "fechaRegistro": "2026-01-06T14:23:05Z",
      "usuarioRegistro": "cgutierrez3"
    }
  ]
}
```

### 6.2 Respuesta `400 Bad Request` — Identificador `itemplan` Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-parameter",
  "title": "Parámetro inválido",
  "status": 400,
  "detail": "El parámetro 'itemplan' no cumple el formato corporativo permitido.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/..%2Fsecret/evidencia-zip",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Expirada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha expirado, ingrese nuevamente!!",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip",
  "code": "MSG-FIJ-841",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Bloqueo a Perfil EECC o Sin Permisos TDP (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip",
  "code": "MSG-FIJ-842",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.5 Respuesta `404 Not Found` — Evidencia No Disponible en S3 (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/evidence-not-found",
  "title": "Evidencia no disponible",
  "status": 404,
  "detail": "El archivo de evidencia de cotización no se encuentra disponible en el servidor.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip",
  "code": "MSG-FIJ-078",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.6 Respuesta `409 Conflict` — Expediente Fuera del Alcance de Validación (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-state",
  "title": "Expediente fuera de alcance",
  "status": 409,
  "detail": "El ItemPlan indicado no corresponde a una cotización activa en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip",
  "code": "ERR-FIJ-409",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.7 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible generar el paquete ZIP de evidencias en este momento.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Registro de Cotización (`HU-FIJ-300`) → S3 + Aurora** | Entrada previa | `S3Client.putObject` (`SSE-S3`) + Insert en `fija.cotizacion_red_evidencia` / `fija.cotizacion_red` | Persiste los binarios subidos por la EECC bajo `cotizaciones-red/{yyyy}/{MM}/{itemplan}/{uuid}_{nombre}` y sus metadatos (`sha256_checksum`, `tamano_bytes`). |
| **Aurora Reader + Amazon S3 → `ms-fija-cotizacion`** | Lectura y Empaquetado | Query Reader + `S3Client.headObject` + `S3Client.getObject` → `ZipOutputStream` | Verifica existencia física de cada archivo antes de emitir `200 OK`; ante ausencia dispara `404` controlado (`MSG-FIJ-078`). |
| **`ms-fija-cotizacion` → Aurora Writer + Amazon MSK** | Auditoría asíncrona | Insert en `fija.log_descarga_evidencia_cotizacion` + `fija.outbox_eventos` → `telecom.fija.cotizacion-red.evidencia-descargada.v1` | Registra auditoría pasiva de la descarga TDP (usuario, perfil, archivos empaquetados, `traceId`) sin modificar el estado del `ItemPlan`. |
| **`ms-fija-cotizacion` → Angular 18 SPA** | Salida streaming | `HttpClient.get(..., { responseType: 'blob', observe: 'response' })` | Angular convierte el `Blob` en descarga directa `evidencias_{itemplan}.zip` si es `200 OK`; si recibe `404`/`403`/`401` parsea el JSON RFC 7807 del `Blob` y muestra `tstNotificacionAlerta` preservando la grilla. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_red_evidencia (
    id_evidencia             BIGSERIAL PRIMARY KEY,
    id_cotizacion_red        BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    s3_bucket                VARCHAR(120) NOT NULL,
    s3_object_key            VARCHAR(512) NOT NULL UNIQUE,
    nombre_archivo_original  VARCHAR(255) NOT NULL,
    content_type             VARCHAR(120) NOT NULL,
    tamano_bytes             BIGINT NOT NULL CHECK (tamano_bytes > 0),
    sha256_checksum          CHAR(64) NOT NULL,
    flg_activo               BOOLEAN NOT NULL DEFAULT TRUE,
    usuario_registro         VARCHAR(80) NOT NULL,
    fecha_registro           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.log_descarga_evidencia_cotizacion (
    id_descarga              BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    usuario_tdp              VARCHAR(80) NOT NULL,
    perfil_tdp               VARCHAR(80) NOT NULL,
    cantidad_archivos        INTEGER NOT NULL DEFAULT 0,
    tamano_zip_bytes         BIGINT NOT NULL DEFAULT 0,
    resultado_http           SMALLINT NOT NULL,
    codigo_mensaje           VARCHAR(30) NULL,
    trace_id                 VARCHAR(64) NOT NULL,
    fecha_descarga           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_eventos (
    id_evento                UUID PRIMARY KEY,
    aggregate_type           VARCHAR(80) NOT NULL,
    aggregate_id             VARCHAR(80) NOT NULL,
    event_type               VARCHAR(120) NOT NULL,
    topic_name               VARCHAR(140) NOT NULL,
    payload                  JSONB NOT NULL,
    estado_publicacion       VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE'
        CHECK (estado_publicacion IN ('PENDIENTE', 'PUBLICADO', 'FALLIDO')),
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    fecha_publicacion        TIMESTAMP WITHOUT TIME ZONE NULL
);

CREATE INDEX IF NOT EXISTS idx_cot_red_evid_itemplan_activo
    ON fija.cotizacion_red_evidencia (itemplan, flg_activo)
    WHERE flg_activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_log_descarga_evid_itemplan
    ON fija.log_descarga_evidencia_cotizacion (itemplan, fecha_descarga DESC);
```

### 8.2 Consulta SQL Base de Recuperación de Adjuntos Activos

```sql
SELECT
    e.id_evidencia,
    e.itemplan,
    e.s3_bucket,
    e.s3_object_key,
    e.nombre_archivo_original,
    e.content_type,
    e.tamano_bytes,
    e.usuario_registro,
    e.fecha_registro
FROM fija.cotizacion_red_evidencia e
INNER JOIN fija.cotizacion_red c ON c.id_cotizacion_red = e.id_cotizacion_red
INNER JOIN fija.planobra p ON p.itemplan = c.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
WHERE e.itemplan = :itemplan
  AND e.flg_activo = TRUE
  AND pr.flg_mayorista = FALSE
  AND c.situacion = 'PENDIENTE DE APROBACIÓN'
ORDER BY e.fecha_registro ASC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ PLANOBRA : "clasifica"
    PLANOBRA ||--|| COTIZACION_RED : "posee cotizacion"
    COTIZACION_RED ||--o{ COTIZACION_RED_EVIDENCIA : "adjunta sustentos"
    PLANOBRA ||--o{ LOG_DESCARGA_EVIDENCIA_COTIZACION : "audita descargas"

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
        boolean flg_mayorista
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        smallint id_estado_plan
        varchar estado_plan_desc
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        varchar situacion
        smallint etapa
        varchar s3_evidencia_key
        varchar usuario_envio_eecc
    }

    COTIZACION_RED_EVIDENCIA {
        bigint id_evidencia PK
        bigint id_cotizacion_red FK
        varchar itemplan FK
        varchar s3_bucket
        varchar s3_object_key UK
        varchar nombre_archivo_original
        varchar content_type
        bigint tamano_bytes
        char sha256_checksum
        boolean flg_activo
        varchar usuario_registro
        timestamp fecha_registro
    }

    LOG_DESCARGA_EVIDENCIA_COTIZACION {
        bigint id_descarga PK
        varchar itemplan FK
        varchar usuario_tdp
        varchar perfil_tdp
        int cantidad_archivos
        bigint tamano_zip_bytes
        smallint resultado_http
        varchar codigo_mensaje
        varchar trace_id
        timestamp fecha_descarga
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP)
    participant UI as Angular 18 SPA (/valCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader / Writer)
    participant S3 as Amazon S3 (SSE-S3)
    participant MSK as Amazon MSK (Kafka)

    TDP->>UI: Pulsa btnVerEvidencia en columna EVIDENCIA (ItemPlan 25-1112420249)
    UI->>UI: Activa spnDescargaEvidencia en la fila y bloquea clics duplicados
    UI->>GW: GET /api/v1/fija/cotizaciones-red/validacion/25-1112420249/evidencia-zip (Bearer JWT)
    GW->>MS: Forward con X-Correlation-Id y claims JWT
    MS->>MS: Valida JWT, Scope TDP y custom:tipo_actor == TDP (RN-GLO-001)
    alt Sesión expirada (401) o actor EECC / sin scope (403)
        MS-->>GW: 401 (MSG-FIJ-841) o 403 (MSG-FIJ-842) RFC 7807
        GW-->>UI: Error JSON controlado
        UI-->>TDP: Oculta spinner y muestra MSG-FIJ-841 / MSG-FIJ-842 en tstNotificacionAlerta
    else Autorizado TDP
        MS->>DB: Consulta fija.cotizacion_red + fija.cotizacion_red_evidencia (Reader)
        DB-->>MS: Lista de claves S3 activas del expediente
        MS->>S3: HeadObject por cada objeto S3 para verificar disponibilidad física
        alt Sin archivos registrados o NoSuchKeyException en S3
            S3-->>MS: 404 NoSuchKey
            MS->>DB: Registra auditoría 404 (MSG-FIJ-078) en log_descarga_evidencia_cotizacion
            MS-->>GW: 404 Not Found (MSG-FIJ-078) RFC 7807
            GW-->>UI: 404 JSON controlado
            UI-->>TDP: Oculta spinner, muestra MSG-FIJ-078 en tstNotificacionAlerta y conserva grilla
        else Objetos disponibles en S3
            S3-->>MS: 200 OK (HeadObject confirmado)
            MS->>DB: Inserta auditoría + evento Outbox (Writer, sin mutar ItemPlan)
            DB-->>MSK: Outbox Relay publica com.telecom.fija.cotizacion_red.evidencia_descargada
            MS-->>UI: 200 OK (Content-Type: application/zip, StreamingResponseBody)
            loop Por cada archivo verificado en S3
                MS->>S3: GetObject streaming (chunks 8 KB)
                S3-->>MS: Flujo binario
                MS-->>UI: Escribe ZipEntry sanitizado en ZipOutputStream
            end
            UI->>UI: Dispara descarga local evidencias_25-1112420249.zip y oculta spnDescargaEvidencia
            UI-->>TDP: Archivo .zip descargado; filtros y paginación intactos
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Streaming ZIP y Enforcing TDP (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red/validacion")
@RequiredArgsConstructor
public class ValidarCotizacionEvidenciaController {

    private static final Pattern ITEMPLAN_PATTERN = Pattern.compile("^[0-9]{2}-[0-9]{6,15}$");
    private final EvidenciaZipService evidenciaZipService;

    @GetMapping(value = "/{itemplan}/evidencia-zip", produces = "application/zip")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:validar_cotizacion_red:write', 'SCOPE_fija:admin:soporte', 'SCOPE_fija:sod_validar_cotizacion:audit')")
    public ResponseEntity<StreamingResponseBody> descargarEvidenciasZip(
            @PathVariable String itemplan,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @AuthenticationPrincipal Jwt jwt) {

        if (!"TDP".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"))
                || !"FIJA".equalsIgnoreCase(jwt.getClaimAsString("custom:segmento"))) {
            throw new AccessDeniedTdpException("MSG-FIJ-842");
        }
        if (!ITEMPLAN_PATTERN.matcher(itemplan).matches()) {
            throw new InvalidParameterException("ERR-FIJ-400");
        }

        List<VerifiedS3Object> verifiedFiles = evidenciaZipService.verifyAndAuditAvailability(
                itemplan, jwt.getSubject(), jwt.getClaimAsString("custom:perfil"), correlationId);

        StreamingResponseBody body = outputStream ->
                evidenciaZipService.streamZipFromS3(verifiedFiles, outputStream);

        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_TYPE, "application/zip")
                .header(HttpHeaders.CONTENT_DISPOSITION,
                        ContentDisposition.attachment().filename("evidencias_" + itemplan + ".zip").build().toString())
                .header("X-Content-Type-Options", "nosniff")
                .header(HttpHeaders.CACHE_CONTROL, "no-store, no-cache, must-revalidate")
                .header("X-Evidence-File-Count", String.valueOf(verifiedFiles.size()))
                .body(body);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC exclusivo TDP en servidor (`custom:tipo_actor == "TDP"`), acceso a Amazon S3 únicamente vía IAM Role (IRSA) sin credenciales estáticas, sanitización de nombres de entrada ZIP contra *Zip Slip* / *Path Traversal*, cabeceras de endurecimiento `X-Content-Type-Options: nosniff` y `Cache-Control: no-store`.
* **Gobierno de API:** Recurso versionado `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencia-zip`, especificación OpenAPI 3.0 con respuesta `application/zip` (`type: string, format: binary`) y errores normalizados RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Propagación de `X-Correlation-Id` / `traceId` (OpenTelemetry), métricas Micrometer de duración, volumen en bytes y conteo de respuestas `MSG-FIJ-078`, y logs JSON estructurados libres de datos sensibles.

---

## 11. Quality Gates Técnicos

- [x] Prueba de seguridad ABAC verificando rechazo HTTP `403 Forbidden` (`MSG-FIJ-842`) ante cualquier JWT con `custom:tipo_actor == "EECC"` o sin scope autorizado.
- [x] Prueba de resiliencia S3 verificando que `NoSuchKeyException` o ausencia de adjuntos retorne HTTP `404` RFC 7807 con código `MSG-FIJ-078` sin página rota.
- [x] Validación de empaquetado streaming (`ZipOutputStream` + `StreamingResponseBody`) verificando lectura íntegra con `ZipInputStream` y protección contra *Zip Slip*.
- [x] Validación de no mutación: descargar evidencias mantiene intactos `situacion`, `etapa` y `estado_plan` en Aurora PostgreSQL.
- [x] Cobertura unitaria e integración $\ge 85\%$ y 0 vulnerabilidades críticas o altas en SonarQube / SAST.
