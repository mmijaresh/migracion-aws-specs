---
id: "HU-FIJ-300"
title: "Especificación Técnica: Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-01"
  - "RN-COT-03"
  - "RN-COT-04"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-300 — Especificación Técnica: Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/reCoti` — `controllers/cf_cotizacion/C_registrar_cotizacion.php::insertEviCoti` (Permiso DB `114`, Padre `230`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-300.md](HU-FIJ-300.md) | [HU-FIJ-300-funcional.md](HU-FIJ-300-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints transaccionales y de lectura de partidas para el **Registro de Cotización Obligatoria por Partidas (TO-BE)**, carga de evidencia documental (`<= 40 MB`) hacia **Amazon S3** y asiento inmutable del evento **`COTIZADO`** en `fija.log_cotizacion_red` + patrón *Transactional Outbox* hacia **Amazon MSK**, respetando las invariantes de seguridad y consistencia:

1. **Recálculo Autoritativo de Montos en Servidor (`RN-COT-03`):** El endpoint `POST /api/v1/fija/cotizaciones-red/{itemplan}/cotizar` NO acepta montos `montoMo` ni `montoMat` desde el cuerpo de la petición (los ignora/rechaza si se inyectan). Recalcula en servidor la sumatoria de partidas valorizadas activas de Mano de Obra (`TIPO_AREA = MO`) y Materiales (`TIPO_AREA = MAT`) asociadas al `itemplan` en `fija.itemplan_partida_valorizada` con precisión `NUMERIC(14,2)` (`BigDecimal`, `RoundingMode.HALF_UP`). Si el total es `<= 0.00`, retorna `409 Conflict` (`MSG-FIJ-096`).
2. **Enforcing ABAC de Custodia por Etapa y Contrata (`RN-GLO-001`):**
   * Verifica que el `itemplan` se encuentre en estado `PRE_REGISTRO` (`RN-FIJ-001`).
   * Si `custom:tipo_actor == "EECC"`, valida que la custodia actual sea `EECC` (`etapa IN (2, 3)`) y que `cotizacion.id_empresa_colab == jwt.getClaim("custom:eecc_id")` (mitigación IDOR).
   * Si `custom:tipo_actor == "TDP"`, valida que la custodia siga siendo `TDP` (`etapa == 1`, aún no derivado a EECC). Cualquier incumplimiento retorna `403 Forbidden` (`MSG-GLO-002`).
3. **Validación Documental y Streaming hacia Amazon S3 (`RN-COT-04`):**
   * Valida en cliente y servidor el nombre original del archivo contra el patrón estricto `^[a-zA-Z0-9._-]+$` (`400 Bad Request`, `MSG-FIJ-087`) y su tamaño exacto `<= 41,943,040 bytes` (`40 MB`, `413 Payload Too Large` / `400`, `MSG-FIJ-088`).
   * Verifica extensión/MIME permitido (`.pdf`, `.zip`, `.rar`, `.xlsx`, `.xls`, `.docx`, `.doc`, `.pptx`, `.ppt`) mediante detección de *magic bytes* (Apache Tika) y sube el binario vía AWS SDK v2 (`S3Client.putObject`) en modo streaming con cifrado `SSE-S3` (`AES256`).
4. **Atomicidad Transaccional y Compensación S3 (`RN-GLO-002`):** En una única transacción `@Transactional` sobre Aurora Writer actualiza `fija.cotizacion_red` (`monto_mo`, `monto_mat`, `monto_total`, `situacion = 'CON_EVIDENCIA'`, `etapa_actual = 3`, `s3_key_evidencia`, `nombre_archivo_evidencia`, `tamano_bytes`), inserta el registro **`COTIZADO`** en `fija.log_cotizacion_red` y persiste el evento CloudEvents v1.0 en `fija.outbox_eventos`. Si el `commit` en Aurora falla tras la carga S3, ejecuta una compensación asíncrona de borrado del objeto huérfano (`deleteObject`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Spring Boot 3.3+ / Java 21 LTS, Virtual Threads habilitados). `spring.servlet.multipart.max-file-size=40MB` y `max-request-size=42MB`. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), límite de payload multipart ajustado o enrutamiento vía ALB interno para adjuntos hasta `40 MB`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16+ (Writer / Reader) | `GET /resumen-partidas` sobre *Reader Endpoint* (`@Transactional(readOnly = true)`); `POST /cotizar` sobre *Writer Endpoint* con bloqueo pesimista optimizado (`SELECT ... FOR UPDATE`) sobre el registro del `itemplan`. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-cotizaciones-{env}-us-east-1`) | Block Public Access activado, cifrado en reposo `SSE-S3` (`AES256`), versionamiento habilitado y política de ciclo de vida hacia S3 Standard-IA tras 180 días. S3 Key: `cotizaciones-red/{yyyy}/{MM}/{itemplan}/{uuid}_{nombre_sanitizado}`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Patrón *Transactional Outbox* (`fija.outbox_eventos` → Debezium / Outbox Relay) hacia tópico `telecom.fija.cotizacion-red.eventos.v1`, evento `com.telecom.fija.cotizacion_red.cotizado` (CloudEvents v1.0) y DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + CloudWatch / Prometheus | Trazas distribuidas (`X-Correlation-Id`, `traceId`), métricas Micrometer (`fija.cotizacion_red.cotizar.duracion`, `fija.cotizacion_red.s3_upload.bytes`, `fija.cotizacion_red.cotizar.errores`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer/Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conexiones DB. |
| **Storage (Amazon S3)** | `GET /actuator/health/s3` | Conectividad IAM Role / HeadBucket sobre `telecom-fija-cotizaciones-*` | `503 Service Unavailable` | Alerta inmediata a Operaciones Cloud; detiene recepción de nuevas cargas. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers Kafka / Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos permanecen seguros en `fija.outbox_eventos` hasta reconexión de MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y Enforcing de Custodia (ABAC):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401`)
   * `CustodyGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403`)
2. **Validación Documental Dropzone (`RN-COT-04`):**
   * `EvidenceValidator: code--> MSG-FIJ-087:message->Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales.` (`HTTP 400`)
   * `EvidenceValidator: code--> MSG-FIJ-088:message->El archivo supera el tamaño máximo permitido de 40 MB.` (`HTTP 413` / `HTTP 400`)
3. **Validación de Partidas y Estado Operativo (`RN-FIJ-001`, `RN-COT-01`, `RN-COT-03`):**
   * Si el `itemplan` no existe en `fija.cotizacion_red`: `CotizacionRedService: code--> MSG-FIJ-001:message->El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` (`HTTP 404`)
   * Si las partidas suman `0.00` o falta archivo adjunto o `estado_plan != 'PRE_REGISTRO'`: `CotizacionRedService: code--> MSG-FIJ-096:message->La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada.` (`HTTP 409`)
4. **Fallo Técnico Transaccional o S3:**
   * `CotizacionRedService: code--> MSG-FIJ-097:message->Error Interno` (`HTTP 500`, disparando rollback en PostgreSQL y limpieza del objeto en S3 si fue subido).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros / Content-Type | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/{itemplan}/resumen-partidas` | `fija:eecc_registro_cotizacion_red:write` o `fija:registro_cotizacion_red:write` | Path: `itemplan` (ej. `26-6127361412`) | `200 OK` (`ResumenPartidasCotizacionResponse`) |
| `POST` | `/api/v1/fija/cotizaciones-red/{itemplan}/cotizar` | `fija:eecc_registro_cotizacion_red:write` o `fija:registro_cotizacion_red:write` | Path: `itemplan` \| `multipart/form-data`: `archivoEvidencia` (`MultipartFile`, obligatorio, `<= 40 MB`, nombre `^[a-zA-Z0-9._-]+$`) | `200 OK` (`RegistrarCotizacionResponse`) |
| `GET` | `/api/v1/fija/cotizaciones-red/{itemplan}/evidencia/descarga` | `fija:eecc_registro_cotizacion_red:write`, `fija:registro_cotizacion_red:write` o `fija:admin:soporte` | Path: `itemplan` | `200 OK` (`EvidenciaPresignedUrlResponse`, TTL 300 s) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 404, 409, 500)

### 6.1 Respuesta `200 OK` — Consulta de Resumen de Partidas al Abrir el Modal (`GET /resumen-partidas`)

```json
{
  "itemplan": "26-6127361412",
  "tituloModal": "Itemplan 26-6127361412",
  "estadoPlan": "Pre Registro",
  "situacionActual": "SIN EVIDENCIA",
  "etapaActual": 2,
  "custodiaActual": "EECC",
  "montoMo": 123.00,
  "montoMat": 321.00,
  "total": 444.00,
  "camposBloqueados": true,
  "cantidadPartidasActivas": 6,
  "puedeGuardar": true,
  "evidenciaActual": null
}
```

### 6.2 Respuesta `200 OK` — Registro Exitoso de Cotización y Evento `COTIZADO` (`POST /cotizar`)

```json
{
  "itemplan": "26-6127361412",
  "montoMo": 123.00,
  "montoMat": 321.00,
  "total": 444.00,
  "situacion": "CON EVIDENCIA",
  "etapaActual": 3,
  "habilitarEnviar": true,
  "habilitarEdicion": true,
  "evidencia": {
    "nombreArchivo": "cotizacion_26_6127361412.pdf",
    "tamanoBytes": 3774873,
    "tamanoLegible": "3.6 MB",
    "sha256": "8a4f2c19e0b14d56c2a0f9e81b44c9e0c1a5f4d8e2b3a1c0d9e8f7a6b5c4d3e2"
  },
  "eventoHistorial": {
    "idLog": 984120,
    "accion": "COTIZADO",
    "usuario": "CARLOS MENDOZA (TECHTRONIC)",
    "fecha": "2026-12-21T17:15:32Z",
    "comentario": "Cotización registrada por partidas (MO: 123.00, MAT: 321.00, TOTAL: 444.00) con evidencia adjunta."
  }
}
```

### 6.3 Respuesta `400 Bad Request` — Nombre de Archivo con Caracteres Especiales (`RN-COT-04`)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-evidence-filename",
  "title": "Nombre de archivo inválido",
  "status": 400,
  "detail": "Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales.",
  "instance": "/api/v1/fija/cotizaciones-red/26-6127361412/cotizar",
  "code": "MSG-FIJ-087",
  "timestamp": "2026-12-21T17:15:40Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Sin Permiso o Sin Custodia Activa (`RN-GLO-001`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-custody",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/26-6127361412/cotizar",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T17:15:45Z"
}
```

### 6.5 Respuesta `409 Conflict` — ItemPlan sin Partidas Valorizadas (`RN-COT-01` / `RN-COT-03`)

```json
{
  "type": "https://api.integratel.pe/errors/missing-partidas-amounts",
  "title": "Montos de partidas inválidos",
  "status": 409,
  "detail": "La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada.",
  "instance": "/api/v1/fija/cotizaciones-red/26-6127361412/cotizar",
  "code": "MSG-FIJ-096",
  "timestamp": "2026-12-21T17:15:50Z"
}
```

### 6.6 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Error Interno",
  "instance": "/api/v1/fija/cotizaciones-red/26-6127361412/cotizar",
  "code": "MSG-FIJ-097",
  "timestamp": "2026-12-21T17:15:55Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas (S3 / Kafka / BD)

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización y Resiliencia |
| :--- | :---: | :--- | :--- |
| **Amazon S3 (`telecom-fija-cotizaciones-*`)** | Escritura / Lectura | AWS SDK v2 (`PutObject` streaming + `GetObjectPresignRequest`) | Almacena la evidencia con cifrado `SSE-S3` y hash `SHA-256`. Si la transacción en Aurora falla posteriormente, se invoca eliminación compensatoria del objeto subido. |
| **Aurora PostgreSQL Writer** | Escritura Atómica | `@Transactional` (`SELECT ... FOR UPDATE`) | Actualiza `fija.cotizacion_red` (montos calculados desde `fija.itemplan_partida_valorizada`, `situacion = 'CON_EVIDENCIA'`, `etapa_actual = 3`, metadatos S3), inserta evento `COTIZADO` en `fija.log_cotizacion_red` y escribe registro en `fija.outbox_eventos`. |
| **Amazon MSK (Kafka)** | Publicación Asíncrona | *Transactional Outbox* → Tópico `telecom.fija.cotizacion-red.eventos.v1` | Publica evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.cotizado` con `itemplan`, `montoMo`, `montoMat`, `total`, `usuarioActor`, `fechaEvento` para actualizar proyecciones de *Consulta Cotización Red* (`HU-FIJ-299`). Errores irrecuperables derivan a `telecom.fija.cotizacion-red.eventos.v1.dlt`. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red         BIGSERIAL PRIMARY KEY,
    itemplan                  VARCHAR(20) NOT NULL UNIQUE,
    id_empresa_colab          INTEGER NOT NULL,
    estado_plan               VARCHAR(30) NOT NULL DEFAULT 'PRE_REGISTRO',
    etapa_actual              SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa_actual IN (1, 2, 3, 4)),
    custodia_actual           VARCHAR(10) NOT NULL DEFAULT 'TDP'
        CHECK (custodia_actual IN ('TDP', 'EECC')),
    situacion                 VARCHAR(30) NOT NULL DEFAULT 'SIN_EVIDENCIA'
        CHECK (situacion IN ('SIN_EVIDENCIA', 'CON_EVIDENCIA', 'PENDIENTE_APROBACION', 'APROBADO')),
    monto_mo                  NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat                 NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total               NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    s3_bucket_evidencia       VARCHAR(120) NULL,
    s3_key_evidencia          VARCHAR(512) NULL,
    nombre_archivo_evidencia  VARCHAR(255) NULL,
    tamano_bytes_evidencia    BIGINT NULL CHECK (tamano_bytes_evidencia IS NULL OR tamano_bytes_evidencia <= 41943040),
    sha256_evidencia          VARCHAR(64) NULL,
    usuario_modificacion      VARCHAR(100) NULL,
    fecha_modificacion        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    version_lock              INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS fija.itemplan_partida_valorizada (
    id_partida_valorizada     BIGSERIAL PRIMARY KEY,
    itemplan                  VARCHAR(20) NOT NULL REFERENCES fija.cotizacion_red(itemplan),
    codigo_partida            VARCHAR(30) NOT NULL,
    tipo_area                 VARCHAR(10) NOT NULL CHECK (tipo_area IN ('MO', 'MAT')),
    cantidad                  NUMERIC(12,4) NOT NULL CHECK (cantidad > 0),
    precio_unitario           NUMERIC(14,2) NOT NULL CHECK (precio_unitario >= 0),
    subtotal                  NUMERIC(14,2) GENERATED ALWAYS AS (ROUND(cantidad * precio_unitario, 2)) STORED,
    activo                    BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_registro            TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                    BIGSERIAL PRIMARY KEY,
    id_cotizacion_red         BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                  VARCHAR(20) NOT NULL,
    accion                    VARCHAR(40) NOT NULL
        CHECK (accion IN ('ENVIO A EECC', 'ACTUALIZACIÓN DE MONTO', 'COTIZADO', 'ENVIO DE COTIZACION')),
    usuario_actor             VARCHAR(120) NOT NULL,
    tipo_actor                VARCHAR(10) NOT NULL CHECK (tipo_actor IN ('TDP', 'EECC')),
    comentario                VARCHAR(500) NOT NULL,
    fecha_accion              TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_eventos (
    id_evento                 UUID PRIMARY KEY,
    aggregate_type            VARCHAR(60) NOT NULL,
    aggregate_id              VARCHAR(40) NOT NULL,
    event_type                VARCHAR(120) NOT NULL,
    payload_json              JSONB NOT NULL,
    estado_publicacion        VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    fecha_creacion            TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    fecha_publicacion         TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS idx_partidas_val_itemplan_activo
    ON fija.itemplan_partida_valorizada (itemplan, tipo_area) WHERE activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_log_cotizacion_red_itemplan
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes
    ON fija.outbox_eventos (estado_publicacion, fecha_creacion) WHERE estado_publicacion = 'PENDIENTE';
```

### 8.2 Consulta SQL Autoritativa de Recálculo de Partidas (`RN-COT-03`)

```sql
SELECT
    COALESCE(SUM(CASE WHEN tipo_area = 'MO'  THEN subtotal ELSE 0 END), 0.00) AS monto_mo,
    COALESCE(SUM(CASE WHEN tipo_area = 'MAT' THEN subtotal ELSE 0 END), 0.00) AS monto_mat,
    COUNT(*) AS cantidad_partidas
FROM fija.itemplan_partida_valorizada
WHERE itemplan = :itemplan
  AND activo = TRUE;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_RED ||--o{ ITEMPLAN_PARTIDA_VALORIZADA : "valoriza partidas"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "registra historial"
    COTIZACION_RED ||--o{ OUTBOX_EVENTOS : "emite eventos"

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan UK
        int id_empresa_colab
        varchar estado_plan
        smallint etapa_actual
        varchar custodia_actual
        varchar situacion
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        varchar s3_key_evidencia
        varchar nombre_archivo_evidencia
        bigint tamano_bytes_evidencia
        timestamptz fecha_modificacion
    }

    ITEMPLAN_PARTIDA_VALORIZADA {
        bigint id_partida_valorizada PK
        varchar itemplan FK
        varchar codigo_partida
        varchar tipo_area
        numeric cantidad
        numeric precio_unitario
        numeric subtotal
        boolean activo
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        bigint id_cotizacion_red FK
        varchar itemplan
        varchar accion
        varchar usuario_actor
        varchar tipo_actor
        varchar comentario
        timestamptz fecha_accion
    }

    OUTBOX_EVENTOS {
        uuid id_evento PK
        varchar aggregate_type
        varchar aggregate_id
        varchar event_type
        jsonb payload_json
        varchar estado_publicacion
        timestamptz fecha_creacion
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as EECC (Etapa 2/3) / Gestor TDP (Etapa 1)
    participant UI as Angular 18 SPA (/reCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant S3 as Amazon S3 (SSE-S3)
    participant DB as Aurora PostgreSQL
    participant MSK as Amazon MSK (Kafka)

    User->>UI: Pulsa edición en columna ACCIÓN (ItemPlan 26-6127361412)
    UI->>GW: GET /api/v1/fija/cotizaciones-red/26-6127361412/resumen-partidas (JWT)
    GW->>MS: Valida JWT, Scope y claims ABAC
    MS->>DB: Consulta custodia vigente y SUM(subtotal) MO/MAT desde partidas activas
    DB-->>MS: montoMo, montoMat, total, custodiaActiva
    MS-->>UI: 200 OK (Renderiza modal con MONTO MO y MONTO MAT bloqueados)

    User->>UI: Carga archivo en Dropzone (<= 40 MB, nombre sanitizado)
    UI->>UI: Valida regex ^[a-zA-Z0-9._-]+$ (MSG-FIJ-087) y tamaño <= 40 MB (MSG-FIJ-088)
    User->>UI: Pulsa Guardar (btnGuardarCotizacion)
    UI->>GW: POST /api/v1/fija/cotizaciones-red/26-6127361412/cotizar (multipart/form-data)
    GW->>MS: Forward autenticado con X-Correlation-Id

    MS->>MS: Valida custodia ABAC (RN-GLO-001), regex nombre y tamaño <= 40 MB (RN-COT-04)
    MS->>DB: BEGIN TX + SELECT cotizacion_red FOR UPDATE + recálculo MO/MAT desde partidas (RN-COT-03)
    alt Montos == 0.00 o estado inválido
        DB-->>MS: total <= 0.00
        MS-->>UI: 409 Conflict (MSG-FIJ-096)
    else Partidas válidas y custodia conforme
        MS->>S3: PutObject streaming (SSE-S3 AES256, SHA-256)
        S3-->>MS: 200 OK (ETag, s3Key)
        MS->>DB: UPDATE cotizacion_red (CON_EVIDENCIA, etapa=3, montos, s3Key)
        MS->>DB: INSERT log_cotizacion_red (accion='COTIZADO') + INSERT outbox_eventos
        DB-->>MS: COMMIT OK
        MS-->>UI: 200 OK (montos 2 decimales, CON EVIDENCIA, habilitarEnviar=true)
        UI-->>User: Cierra modal, refresca fila Etapa 3 y habilita botón ENVIAR
        DB--)MSK: Outbox Relay publica com.telecom.fija.cotizacion_red.cotizado
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Seguridad OAuth2/ABAC y Recálculo Autoritativo (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red")
@RequiredArgsConstructor
public class RegistrarCotizacionController {

    private final RegistrarCotizacionService cotizacionService;

    @GetMapping("/{itemplan}/resumen-partidas")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:eecc_registro_cotizacion_red:write', 'SCOPE_fija:registro_cotizacion_red:write', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<ResumenPartidasCotizacionResponse> obtenerResumenPartidas(
            @PathVariable String itemplan,
            @AuthenticationPrincipal Jwt jwt) {
        ActorContext actor = ActorContext.fromJwt(jwt);
        return ResponseEntity.ok(cotizacionService.obtenerResumenPartidas(itemplan, actor));
    }

    @PostMapping(value = "/{itemplan}/cotizar", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:eecc_registro_cotizacion_red:write', 'SCOPE_fija:registro_cotizacion_red:write')")
    public ResponseEntity<RegistrarCotizacionResponse> registrarCotizacion(
            @PathVariable String itemplan,
            @RequestPart("archivoEvidencia") MultipartFile archivoEvidencia,
            @AuthenticationPrincipal Jwt jwt) {
        ActorContext actor = ActorContext.fromJwt(jwt);
        return ResponseEntity.ok(cotizacionService.registrarCotizacionPorPartidas(itemplan, archivoEvidencia, actor));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC de `custom:eecc_id` y custodia por etapa (`ETAPA_1` TDP vs. `ETAPA_2/3` EECC) en servidor; prohibición de recibir montos editables desde el cliente (`RN-COT-03`); validación estricta de nombre de archivo (`^[a-zA-Z0-9._-]+$`), límite duro de `40 MB` (`41,943,040 bytes`), verificación de *magic bytes* anti-spoofing y cifrado en reposo `SSE-S3` con Block Public Access.
* **Gobierno de API:** Contratos REST versionados `/api/v1/...`, DTOs estrictamente `camelCase`, timestamps ISO-8601 UTC y errores estandarizados RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `X-Correlation-Id`, `traceId`, `itemplan`, `tipoActor`, `eeccId`, `tamanoBytes` y resultado de transición, sin exponer contenido binario ni PII innecesaria.
* **CoE Arquitectura (Genesis):** Uso de patrón *Transactional Outbox* para garantizar consistencia eventual sin pérdida de eventos entre Aurora PostgreSQL y Amazon MSK (`Consulta Cotización Red`), más compensación de limpieza en S3 ante fallos de commit.

---

## 11. Quality Gates Técnicos

- [x] Recálculo de `MONTO MO` y `MONTO MAT` ejecutado exclusivamente desde `fija.itemplan_partida_valorizada` en servidor (prueba de penetración verificando rechazo/ignorancia de montos inyectados).
- [x] Prueba de seguridad ABAC validando que una EECC no puede cotizar un ItemPlan de otra contrata ni un Gestor TDP puede sobrescribir una obra ya derivada en Etapa 2/3 (`HTTP 403`, `MSG-GLO-002`).
- [x] Pruebas de límites Dropzone y backend: rechazo de nombres con tildes/espacios/símbolos (`MSG-FIJ-087`) y rechazo de archivos `> 40 MB` (`MSG-FIJ-088`).
- [x] Verificación transaccional de asiento obligatorio del evento `COTIZADO` en `fija.log_cotizacion_red` y publicación Outbox hacia `telecom.fija.cotizacion-red.eventos.v1`.
- [x] Prueba de compensación: si falla el commit en Aurora tras el `PutObject`, el objeto huérfano en Amazon S3 es eliminado y la transacción retorna `MSG-FIJ-097`.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
