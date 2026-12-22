---
id: "HU-FIJ-299"
title: "Especificación Técnica: Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-039"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-299 — Especificación Técnica: Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/bandejaCotizacionRed` (Permiso DB `432`, Padre `230`, controlador `controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php::getLogCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-299.md](HU-FIJ-299.md) | [HU-FIJ-299-funcional.md](HU-FIJ-299-funcional.md)

---

## 1. Alcance General Técnico

Implementar dentro de `ms-fija-cotizacion` los dos endpoints de solo lectura asociados a la columna `ACCIONES` de **`BANDEJA CONSULTA COTIZACION DE RED`** (`HU-FIJ-039`), cumpliendo estrictamente:

1. **Empaquetado Streaming `.zip` desde Amazon S3 (`RN-FIJ-015`):** El endpoint `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip` verifica primero la existencia y estado de la cotización (`situacion <> 'PDT. COTIZAR'`), valida pertenencia ABAC de la EECC (`RN-FIJ-018`), comprueba la existencia real de al menos un objeto en el bucket S3 (por registros en `fija.cotizacion_red_evidencia` y/o listado de `s3_evidencia_prefix` vía `S3Client.listObjectsV2` / `headObject`), y transmite un flujo binario `application/zip` mediante `StreamingResponseBody` + `ZipOutputStream` sin cargar los archivos completos en memoria JVM. Ante ausencia excepcional de objetos retorna HTTP `404 Not Found` controlado en RFC 7807 con código `MSG-FIJ-078` (erradicando cualquier página `404` sin manejo).
2. **Consulta Cronológica Descendente del Historial (`RN-GLO-002`, `RN-FIJ-016`):** El endpoint `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` consulta `fija.log_cotizacion_red` sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`) ordenando estrictamente por `fecha_accion DESC, id_log DESC`, devolviendo las 4 columnas exactas (`fecha`, `usuario`, `accion`, `comentario`) disponibles en **todos los estados** (incluido `PDT. COTIZAR`) con el texto completo e íntegro de comentarios de devolución (`DEVOLUCION DE COTIZACION`) y rechazo (`RECHAZO DE COTIZACION`).
3. **Aislamiento ABAC Anti-IDOR en Servidor (`RN-FIJ-018`):** En ambos endpoints, si el claim `custom:tipo_actor` del JWT es `"EECC"`, el servicio contrasta `cotizacion.id_empresa_colab == jwt.getClaim("custom:eecc_id")`. Si no coincide, rechaza de inmediato con `HTTP 403 Forbidden` y código `MSG-GLO-002`, evitando lectura cruzada de evidencias o bitácoras mediante manipulación del parámetro `{itemplan}`.
4. **Inmutabilidad y Solo Lectura (`RN-FIJ-017`):** Ninguno de los endpoints ejecuta escrituras en Aurora DB ni mutaciones sobre S3; se exponen exclusivamente métodos `GET`.
5. **Seguridad Documental (Prevención *Zip Slip* y *Path Traversal*):** Sanitización estricta de `nombre_archivo` antes de crear cada `ZipEntry` (eliminación de rutas relativas `../`, prefijos `/` o `\` y colisiones de nombre).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` sobre Eclipse Temurin 21 distroless, Virtual Threads habilitados para I/O streaming con Amazon S3. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 / OIDC (Cognito / IdP corporativo), soporte de respuesta binaria `application/zip`, rate limiting por cliente. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Lecturas `@Transactional(readOnly = true)` sobre *Read Replica* para `fija.cotizacion_red`, `fija.log_cotizacion_red` y `fija.cotizacion_red_evidencia`. |
| **Almacenamiento S3** | Amazon S3 (AWS SDK v2 `S3Client`) | Bucket privado `telecom-fija-cotizaciones-{env}-us-east-1`, cifrado SSE-S3, *Block Public Access* activo. Prefijo por ItemPlan: `evidencias/{anio}/{itemplan}/`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación de estado**; lee las proyecciones alimentadas por `telecom.fija.cotizacion-red.evidencia-cargada.v1` (registra metadatos en `cotizacion_red_evidencia`), `telecom.fija.cotizacion-red.enviada-validacion.v1` y `telecom.fija.cotizacion-red.dictaminada.v1` (alimentan `log_cotizacion_red`), con tópicos `.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Correlación vía `X-Correlation-Id`, métricas (`fija.cotizacion_red.historial.latencia`, `fija.cotizacion_red.evidencia_zip.descargas`, `fija.cotizacion_red.evidencia_zip.not_found`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot 3 | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Storage S3** | `GET /actuator/health/s3` | Conectividad IAM Role (IRSA) y acceso `HeadBucket` a S3 | `503 Service Unavailable` | Alerta inmediata a CoE Cloud/Seguridad; historial permanece operativo en degradación parcial. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza todas las trazas y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y Aislamiento ABAC (`RN-GLO-001`, `RN-FIJ-018`):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403` — aplica tanto por ausencia de scope como por intento cruzado de `custom:eecc_id` sobre otro ItemPlan).
2. **Descarga Streaming `.zip` de Evidencias (`RN-FIJ-015`):**
   * Valida formato de `itemplan` (regex `^[0-9]{2}-[0-9]{10}$`). Si el formato es inválido retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Si `situacion == "PDT. COTIZAR"` o no existen objetos físicos válidos en S3 (metadatos vacíos o `NoSuchKeyException` en S3):
     `EvidenciaCotizacionService: code--> MSG-FIJ-078:message->El archivo de evidencia de cotización no se encuentra disponible en el servidor.` (`HTTP 404 Not Found` controlado; el frontend Angular intercepta el JSON RFC 7807 al solicitar `responseType: 'blob'` y despliega `tstNotificacionAlerta` sin cambiar de ruta).
   * Si existen 1 o más archivos válidos en S3: escribe `Content-Type: application/zip`, `Content-Disposition: attachment; filename="evidencias-cotizacion-{itemplan}.zip"`, `X-Content-Type-Options: nosniff` y transmite cada objeto S3 directamente hacia el `ZipOutputStream`.
3. **Consulta de Modal `Historial de acciones` (`RN-GLO-002`, `RN-FIJ-016`):**
   * Consulta `fija.log_cotizacion_red` por `itemplan` ordenado por `fecha_accion DESC, id_log DESC`, formateando `fecha` en zona `America/Lima` como `dd/MM/yyyy HH:mm:ss` (ej. `19/08/2026 10:54:05`).
   * Ante fallo de lectura DB o timeout: `HistorialCotizacionService: code--> MSG-FIJ-076:message->No se pudo obtener el historial.` (`HTTP 500 Internal Server Error` RFC 7807).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Path / Headers | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | Path `itemplan` (`String`, ej. `26-9963196766`); Header `Authorization: Bearer <jwt>`, `X-Correlation-Id` | `200 OK` (`application/zip`, `Content-Disposition: attachment; filename="evidencias-cotizacion-{itemplan}.zip"`) |
| `GET` | `/api/v1/fija/cotizaciones-red/{itemplan}/historial` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | Path `itemplan` (`String`, ej. `26-9963196766`); Header `Authorization: Bearer <jwt>`, `X-Correlation-Id` | `200 OK` (`HistorialCotizacionRedResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 404, 500)

### 6.1 Respuesta `200 OK` — `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` (Valores Reales Corroborados)

```json
{
  "itemplan": "26-9963196766",
  "situacionActual": "APROBADO",
  "totalMovimientos": 4,
  "movimientos": [
    {
      "fecha": "19/08/2026 10:54:05",
      "usuario": "JEANCARLO RODRIGUEZ OTINIANO",
      "accion": "APROBACION DE COTIZACION",
      "comentario": "Aprobado"
    },
    {
      "fecha": "19/08/2026 10:34:32",
      "usuario": "GREGORIO RODRIGUEZ ZORRILLA",
      "accion": "ENVIO DE COTIZACION",
      "comentario": "Se envio la cotizacion para revision."
    },
    {
      "fecha": "04/08/2026 22:06:44",
      "usuario": "JEANCARLO RODRIGUEZ OTINIANO",
      "accion": "ENVIO A EECC",
      "comentario": "Se cambio la cotizacion a EECC."
    },
    {
      "fecha": "04/08/2026 22:06:44",
      "usuario": "JEANCARLO RODRIGUEZ OTINIANO",
      "accion": "ACTUALIZACION DE MONTO",
      "comentario": "Actualizacion de monto MO/MAT y duracion."
    }
  ]
}
```

### 6.2 Respuesta `200 OK` — `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip` (Cabeceras Binarias)

```http
HTTP/1.1 200 OK
Content-Type: application/zip
Content-Disposition: attachment; filename="evidencias-cotizacion-26-9963196766.zip"
X-Content-Type-Options: nosniff
Cache-Control: no-store, max-age=0
X-Correlation-Id: 9a7f3c1e-2b84-4e92-b1a0-7f5e1a8b42c1
```

### 6.3 Respuesta `400 Bad Request` — Identificador `itemplan` Malformado (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-itemplan",
  "title": "Identificador de ItemPlan inválido",
  "status": 400,
  "detail": "El parámetro 'itemplan' no cumple el formato corporativo esperado (XX-XXXXXXXXXX).",
  "instance": "/api/v1/fija/cotizaciones-red/INVALIDO/evidencia-zip",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:20:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Sin Scope o Acceso Cruzado entre EECC (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9963196766/evidencia-zip",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T17:20:00Z"
}
```

### 6.5 Respuesta `404 Not Found` — Evidencia No Disponible en S3 / Remediación Controlada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/evidence-not-found",
  "title": "Evidencia documental no disponible",
  "status": 404,
  "detail": "El archivo de evidencia de cotización no se encuentra disponible en el servidor.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9963196766/evidencia-zip",
  "code": "MSG-FIJ-078",
  "timestamp": "2026-12-21T17:20:00Z"
}
```

### 6.6 Respuesta `500 Internal Server Error` — Error al Recuperar Historial (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/history-fetch-error",
  "title": "Error al obtener el historial de acciones",
  "status": 500,
  "detail": "No se pudo obtener el historial.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9963196766/historial",
  "code": "MSG-FIJ-076",
  "timestamp": "2026-12-21T17:20:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Registro Cotización Red (`HU-FIJ-300`) → S3 + Aurora DB + Kafka** | Entrada previa | Carga S3 + Kafka `telecom.fija.cotizacion-red.evidencia-cargada.v1` | Al subir sustentos de cotización, almacena los objetos bajo `evidencias/{anio}/{itemplan}/` en S3 (SSE-S3), actualiza `s3_evidencia_prefix` en `fija.cotizacion_red` e inserta los metadatos en `fija.cotizacion_red_evidencia`. |
| **Registro / Validar Cotización Red → Aurora DB + Kafka** | Entrada previa | Kafka `telecom.fija.cotizacion-red.enviada-validacion.v1` y `telecom.fija.cotizacion-red.dictaminada.v1` | Registran cada transición inmutable (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `ENVIO DE COTIZACION`, `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `RECHAZO DE COTIZACION`) en `fija.log_cotizacion_red` con su `comentario` completo. |
| **Amazon S3 → `ms-fija-cotizacion` → Angular SPA** | Lectura streaming | `GET /evidencia-zip` (`S3Client.getObject` + `ZipOutputStream`) | Verifica existencia previa (`headObject`), empaqueta en streaming sin disco temporal y entrega `application/zip`; ante ausencia emite `404` RFC 7807 (`MSG-FIJ-078`). |
| **Aurora PostgreSQL Reader → Angular SPA** | Lectura síncrona | `GET /historial` (`@Transactional(readOnly = true)`) | Retorna los movimientos ordenados por `fecha_accion DESC, id_log DESC` para renderizado en `mdlHistorialAcciones`. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Alineado con `HU-FIJ-039`)

```sql
-- Tabla maestra de cotización de red (compartida con HU-FIJ-039)
CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red       BIGSERIAL PRIMARY KEY,
    itemplan                VARCHAR(20) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    situacion               VARCHAR(30) NOT NULL
        CHECK (situacion IN (
            'PDT. COTIZAR', 'COTIZADO', 'PDT. VALIDAR',
            'APROBADO', 'DEVUELTO', 'CANCELAR COTIZACION'
        )),
    monto_mo                NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat               NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total             NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    id_empresa_colab        INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    fecha_creacion          TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_cotizacion_eecc VARCHAR(120) NULL,
    fecha_cotizacion_eecc   TIMESTAMP WITHOUT TIME ZONE NULL,
    s3_evidencia_prefix     VARCHAR(500) NULL,
    fecha_modificacion      TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Bitácora cronológica inmutable de movimientos (Modal Historial de acciones)
CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                  BIGSERIAL PRIMARY KEY,
    id_cotizacion_red       BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                VARCHAR(20) NOT NULL,
    accion                  VARCHAR(40) NOT NULL
        CHECK (accion IN (
            'ACTUALIZACION DE MONTO', 'ENVIO A EECC', 'ENVIO DE COTIZACION',
            'DEVOLUCION DE COTIZACION', 'APROBACION DE COTIZACION', 'RECHAZO DE COTIZACION'
        )),
    tipo_actor              VARCHAR(10) NOT NULL CHECK (tipo_actor IN ('TDP', 'EECC')),
    usuario_nombre          VARCHAR(120) NOT NULL,
    comentario              TEXT NULL,
    fecha_accion            TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Catálogo de archivos de evidencia cargados por la EECC en Amazon S3 para empaquetado ZIP
CREATE TABLE IF NOT EXISTS fija.cotizacion_red_evidencia (
    id_evidencia            BIGSERIAL PRIMARY KEY,
    id_cotizacion_red       BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                VARCHAR(20) NOT NULL,
    nombre_archivo          VARCHAR(255) NOT NULL,
    s3_bucket               VARCHAR(120) NOT NULL,
    s3_key                  VARCHAR(600) NOT NULL UNIQUE,
    content_type            VARCHAR(120) NOT NULL,
    tamano_bytes            BIGINT NOT NULL CHECK (tamano_bytes > 0 AND tamano_bytes <= 10485760),
    usuario_carga           VARCHAR(120) NOT NULL,
    fecha_carga             TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    flg_activo              BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE INDEX IF NOT EXISTS idx_log_cot_red_itemplan_fecha_desc
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC, id_log DESC);

CREATE INDEX IF NOT EXISTS idx_cot_red_evidencia_itemplan_activo
    ON fija.cotizacion_red_evidencia (itemplan, flg_activo)
    WHERE flg_activo = TRUE;
```

### 8.2 Consultas SQL Base (Aurora Reader)

```sql
-- 1. Recuperación ordenada descendentemente para Modal "Historial de acciones"
SELECT
    TO_CHAR(l.fecha_accion AT TIME ZONE 'America/Lima', 'DD/MM/YYYY HH24:MI:SS') AS fecha,
    l.usuario_nombre AS usuario,
    l.accion,
    COALESCE(l.comentario, '') AS comentario
FROM fija.log_cotizacion_red l
INNER JOIN fija.cotizacion_red cr ON cr.id_cotizacion_red = l.id_cotizacion_red
WHERE cr.itemplan = :itemplan
  AND (:eeccId IS NULL OR cr.id_empresa_colab = :eeccId)
ORDER BY l.fecha_accion DESC, l.id_log DESC;

-- 2. Recuperación de evidencias activas en S3 para empaquetado ZIP (excluye PDT. COTIZAR)
SELECT
    e.nombre_archivo,
    e.s3_bucket,
    e.s3_key,
    e.tamano_bytes
FROM fija.cotizacion_red_evidencia e
INNER JOIN fija.cotizacion_red cr ON cr.id_cotizacion_red = e.id_cotizacion_red
WHERE cr.itemplan = :itemplan
  AND cr.situacion <> 'PDT. COTIZAR'
  AND e.flg_activo = TRUE
  AND (:eeccId IS NULL OR cr.id_empresa_colab = :eeccId)
ORDER BY e.fecha_carga ASC, e.id_evidencia ASC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_RED : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "tiene cotizacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "audita movimientos"
    COTIZACION_RED ||--o{ COTIZACION_RED_EVIDENCIA : "almacena sustentos S3"

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        varchar situacion
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        int id_empresa_colab FK
        varchar s3_evidencia_prefix
        timestamp fecha_creacion
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        bigint id_cotizacion_red FK
        varchar itemplan
        varchar accion
        varchar tipo_actor
        varchar usuario_nombre
        text comentario
        timestamp fecha_accion
    }

    COTIZACION_RED_EVIDENCIA {
        bigint id_evidencia PK
        bigint id_cotizacion_red FK
        varchar itemplan
        varchar nombre_archivo
        varchar s3_bucket
        varchar s3_key UK
        varchar content_type
        bigint tamano_bytes
        boolean flg_activo
    }

    PLANOBRA {
        varchar itemplan PK
        varchar estado_plan
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP / Usuario EECC
    participant UI as Angular 18 SPA (/bandejaCotizacionRed)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)
    participant S3 as Amazon S3 (SSE-S3)

    Note over User,DB: Flujo A — Auditoría en Modal Historial de acciones (Todos los estados)
    User->>UI: Pulsa btnVerHistorial en fila del ItemPlan
    UI->>UI: Activa spnCargaAccion
    UI->>GW: GET /api/v1/fija/cotizaciones-red/{itemplan}/historial (JWT)
    GW->>MS: Valida JWT, Scope y propaga claims ABAC (custom:tipo_actor, custom:eecc_id)
    MS->>DB: Verifica existencia de cotizacion_red y pertenencia ABAC EECC
    alt Usuario EECC intenta ver ItemPlan de otra contrata
        MS-->>GW: 403 Forbidden (MSG-GLO-002)
        GW-->>UI: Error RFC 7807
        UI-->>User: Toast MSG-GLO-002
    else Autorizado
        MS->>DB: SELECT log_cotizacion_red ORDER BY fecha_accion DESC, id_log DESC
        DB-->>MS: Lista cronológica descendente (FECHA, USUARIO, ACCION, COMENTARIO)
        MS-->>UI: 200 OK (HistorialCotizacionRedResponse)
        UI-->>User: Abre mdlHistorialAcciones (4 columnas + cierre X)
        User->>UI: Pulsa btnCerrarHistorial (X)
        UI-->>User: Cierra modal preservando filtros y paginación de HU-FIJ-039
    end

    Note over User,S3: Flujo B — Descarga de Evidencias en ZIP (Solo desde COTIZADO en adelante)
    User->>UI: Pulsa btnVerEvidencia en fila con SITUACIÓN != PDT. COTIZAR
    UI->>UI: Activa spnCargaAccion
    UI->>GW: GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip (JWT)
    GW->>MS: Valida JWT, Scope y claims ABAC
    MS->>DB: Valida situacion != PDT. COTIZAR, ABAC EECC y lista fija.cotizacion_red_evidencia
    MS->>S3: HeadObject / ListObjectsV2 sobre objetos activos
    alt Sin objetos físicos en S3 o estado PDT. COTIZAR
        MS-->>GW: 404 Not Found RFC 7807 (MSG-FIJ-078)
        GW-->>UI: Error RFC 7807 (interceptado en Blob)
        UI-->>User: Toast controlado MSG-FIJ-078 (sin página 404 sin manejo)
    else Evidencias disponibles en S3
        MS->>S3: GetObject streaming de cada archivo sanitizado
        S3-->>MS: Flujo de bytes cifrado en tránsito TLS 1.3
        MS-->>UI: 200 OK (application/zip via ZipOutputStream)
        UI-->>User: Descarga evidencias-cotizacion-{itemplan}.zip y oculta spinner
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing ABAC y Streaming ZIP (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red")
@RequiredArgsConstructor
public class CotizacionRedAccionesController {

    private final HistorialCotizacionRedQueryService historialService;
    private final EvidenciaCotizacionZipService evidenciaZipService;

    @GetMapping("/{itemplan}/historial")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_cotizacion_red:read', 'SCOPE_fija:eecc_consulta_cotizacion_red:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<HistorialCotizacionRedResponse> obtenerHistorial(
            @PathVariable @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$") String itemplan,
            @AuthenticationPrincipal Jwt jwt) {

        Long effectiveEeccId = resolveEeccScope(jwt);
        return ResponseEntity.ok(historialService.obtenerHistorialDescendente(itemplan, effectiveEeccId));
    }

    @GetMapping(value = "/{itemplan}/evidencia-zip", produces = "application/zip")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_cotizacion_red:read', 'SCOPE_fija:eecc_consulta_cotizacion_red:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<StreamingResponseBody> descargarEvidenciaZip(
            @PathVariable @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$") String itemplan,
            @AuthenticationPrincipal Jwt jwt) {

        Long effectiveEeccId = resolveEeccScope(jwt);
        List<EvidenciaS3Descriptor> archivos = evidenciaZipService.validarYResolverArchivos(itemplan, effectiveEeccId);

        StreamingResponseBody stream = outputStream ->
                evidenciaZipService.escribirZipStreaming(archivos, outputStream);

        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_DISPOSITION,
                        "attachment; filename=\"evidencias-cotizacion-" + itemplan + ".zip\"")
                .header("X-Content-Type-Options", "nosniff")
                .header(HttpHeaders.CACHE_CONTROL, "no-store, max-age=0")
                .contentType(MediaType.parseMediaType("application/zip"))
                .body(stream);
    }

    private Long resolveEeccScope(Jwt jwt) {
        boolean isEecc = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"));
        return isEecc ? jwt.getClaim("custom:eecc_id") : null;
    }
}
```

### 10.2 Consideraciones de Gobierno CoE

* **CoE Seguridad / DevSecOps:** Enforcing ABAC de `custom:eecc_id` en servidor en ambos endpoints previniendo IDOR sobre `{itemplan}`; sanitización de nombres de entrada ZIP contra *Zip Slip* (`Paths.get(name).getFileName().toString()`); acceso a Amazon S3 únicamente mediante IAM Role (IRSA) sin credenciales estáticas, *Block Public Access* y cifrado SSE-S3.
* **Gobierno API / Genesis:** Rutas REST versionadas `/api/v1/...`, DTOs estrictamente `camelCase`, errores uniformes en RFC 7807 (`application/problem+json`), cabeceras de seguridad binaria (`X-Content-Type-Options: nosniff`, `Cache-Control: no-store`).
* **CoE Observabilidad:** Logs estructurados JSON con `traceId`, `X-Correlation-Id`, `itemplan`, `actorType`, `archivosEmpaquetados` y `code`, sin volcar contenido binario ni PII.
* **CoE Frontend (Angular 18+):** Consumo de `/evidencia-zip` mediante `HttpClient.get(..., { responseType: 'blob', observe: 'response' })` con interceptor capaz de parsear respuestas de error `404`/`403` tipo `Blob` JSON para mostrar `MSG-FIJ-078` o `MSG-GLO-002` en `tstNotificacionAlerta` sin perder el estado de la grilla `HU-FIJ-039`; modal `MatDialog` de solo lectura gestionado con Angular Signals.

---

## 11. Quality Gates Técnicos

- [x] Consultas de bitácora y metadatos ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Prueba de seguridad ABAC validando HTTP `403` (`MSG-GLO-002`) cuando una EECC intenta consultar `/historial` o descargar `/evidencia-zip` de un ItemPlan de otra contrata.
- [x] Prueba de remediación documental validando HTTP `404` controlado RFC 7807 (`MSG-FIJ-078`) cuando un registro en `COTIZADO` no tiene objetos físicos en S3 o cuando se invoca sobre `PDT. COTIZAR`.
- [x] Prueba de streaming `ZipOutputStream` verificando integridad de archivos empaquetados, prevención de *Zip Slip* y consumo acotado de memoria heap.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
