---
id: "HU-FIJ-306"
title: "Especificación Técnica: Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
  - "HU-FIJ-304"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-01"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-306 — Especificación Técnica: Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/validarCotizacion` (`accion = 3`, Permiso DB `115`, Padre `230`, controlador `controllers/cf_cotizacion/C_validar_cotizacion.php::validarCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-306.md](HU-FIJ-306.md) | [HU-FIJ-306-funcional.md](HU-FIJ-306-funcional.md)

---

## 1. Alcance General Técnico

Implementar la operación transaccional atómica de **devolución de cotización como rollback controlado hacia `REGISTRAR COTIZACIÓN`** con registro obligatorio de motivo en el microservicio `ms-fija-cotizacion`, garantizando:

1. **Seguridad Exclusiva TDP con Scope de Escritura (`RN-GLO-001`):** El endpoint `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/devolver` valida mediante Spring Security (`@PreAuthorize`) y verificación ABAC que el JWT porte `SCOPE_fija:validar_cotizacion_red:write`, `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Toda petición de perfiles EECC o de auditoría de solo lectura (`SEGOPE_SOD_ANALISTA`) se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Validación y Sanitización Estricta de Motivo (`RN-VAL-01`):** Valida mediante Bean Validation (`@NotBlank(message = "MSG-FIJ-845")` y `@Size(max = 500)`) que `motivoDevolucion` (previo `trim`) contenga texto efectivo entre 1 y 500 caracteres, aplicando sanitización UTF-8 para neutralizar caracteres de control o secuencias HTML/XSS antes de persistir.
3. **Transacción ACID con Bloqueo Pesimista e Idempotencia (`RN-FIJ-001`):** Ejecuta bajo `@Transactional` sobre Amazon Aurora PostgreSQL Writer adquiriendo bloqueo de fila (`SELECT ... FOR UPDATE`) en `fija.cotizacion_red`. Verifica pertenencia a la bandeja activa (`situacion = 'PENDIENTE DE APROBACIÓN'`, `flg_mayorista = FALSE`), conmuta `situacion = 'DEVUELTO'` (habilitando la edición/subsanación de la EECC en `REGISTRAR COTIZACIÓN`) y mantiene `fija.planobra` en estado `Pre Registro` (sin cancelar la obra). Soporta cabecera opcional `Idempotency-Key`.
4. **Auditoría Inmutable sin Contaminar Autoría EECC (`RN-GLO-002`):** Inserta el asiento `DEVOLUCION DE COTIZACION` con `estado_resultante = 'DEVUELTO'`, `motivo_observacion`, `usuario_gestor_tdp` (`jwt.getSubject()`) y `trace_id` en `fija.log_cotizacion_red`, preservando los campos de autoría EECC para que al reenviar la contrata (`HU-FIJ-302`) `USUARIO COTIZACION` refleje exclusivamente al usuario EECC remitente.
5. **Patrón *Transactional Outbox* hacia Amazon MSK (Kafka):** Persiste en la misma transacción el evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.devuelta` en `fija.outbox_eventos` para publicación confiable al tópico `telecom.fija.cotizacion-red.devuelta.v1`, sincronizando `REGISTRAR COTIZACIÓN` y `Consulta Cotización Red`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS, Spring Boot 3.3+, HPA por CPU y latencia $p95$, graceful shutdown). |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), propagación de `X-Correlation-Id` e `Idempotency-Key`, rate limiting y reglas WAF anti-XSS/SQLi. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Writer Endpoint) | Transacción ACID con `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red`, migraciones Flyway 10.x y tabla `fija.outbox_eventos`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Publicación vía *Transactional Outbox* del evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.devuelta` particionado por `itemplan` hacia el tópico `telecom.fija.cotizacion-red.devuelta.v1`. Tópico DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas (`traceId`), métricas Micrometer (`fija.validar_cotizacion.devolucion.duracion`, `fija.validar_cotizacion.devolucion.resultado.total`) y logs JSON estructurados con enmascaramiento de datos sensibles. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora Writer)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad con la base de datos. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers MSK y Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos de devolución permanecen durables en `fija.outbox_eventos` hasta reconexión con MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza todas las trazas y errores bajo `{Servicio}: code--> {code}:message->{message}` encapsulado en RFC 7807 (`application/problem+json`):

1. **Validación de Seguridad OAuth2 y ABAC Exclusivo TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha expirado, ingrese nuevamente!!` (`HTTP 401 Unauthorized`).
   * `TdpWriteSecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.` (`HTTP 403 Forbidden`).
2. **Validación de Entrada y Motivo Obligatorio (`RN-VAL-01`):**
   * Motivo nulo, vacío o solo espacios: `DevolucionCotizacionController: code--> MSG-FIJ-845:message->Debe ingresar un motivo.` (`HTTP 400 Bad Request`).
   * Motivo mayor a 500 caracteres o `itemplan` con formato inválido (`^[0-9]{2}-[0-9]{6,15}$`): `DevolucionCotizacionController: code--> ERR-FIJ-400:message->El motivo no debe exceder 500 caracteres y el itemplan debe cumplir el formato corporativo.` (`HTTP 400 Bad Request`).
3. **Existencia y Estado del Expediente (`RN-FIJ-001`):**
   * Expediente inexistente: `DevolucionCotizacionService: code--> ERR-FIJ-404:message->No se encontró la cotización para el ItemPlan indicado.` (`HTTP 404 Not Found`).
   * Expediente fuera de bandeja (ya devuelto, aprobado, rechazado o proyecto `MAYORISTA`): `DevolucionCotizacionService: code--> ERR-FIJ-409:message->El ItemPlan no se encuentra pendiente de validación en Validar Cotización Red.` (`HTTP 409 Conflict`).
4. **Rollback Exitoso y Error Interno Controlado:**
   * Éxito: `DevolucionCotizacionService: code--> MSG-FIJ-848:message->Operación Exitosa: Cotización del ItemPlan {itemplan} devuelta correctamente a REGISTRAR COTIZACIÓN.` (`HTTP 200 OK`).
   * Fallo técnico interno: `DevolucionCotizacionService: code--> MSG-FIJ-086:message->Hubo un error al procesar la devolución de la cotización.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Path / Headers / Body | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `POST` | `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/devolver` | `fija:validar_cotizacion_red:write` | Path: `itemplan` (`String`, `^[0-9]{2}-[0-9]{6,15}$`) \| Headers: `Authorization: Bearer <JWT>`, `X-Correlation-Id`, `Idempotency-Key` (opcional) \| Body JSON: `{ "motivoDevolucion": "string (1..500)" }` | `200 OK` (`DevolverCotizacionResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Request `POST /api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver`

```json
{
  "motivoDevolucion": "Ajustar metrado de partida MO y adjuntar sustento fotográfico legible antes de reenviar."
}
```

### 6.2 Respuesta `200 OK` — Rollback Exitoso hacia `REGISTRAR COTIZACIÓN` (Caso Corroborado `25-1112420249`)

```json
{
  "itemplan": "25-1112420249",
  "estadoCotizacion": "DEVUELTO",
  "estadoPlan": "Pre Registro",
  "bandejaDestino": "REGISTRAR COTIZACIÓN",
  "motivoDevolucion": "Ajustar metrado de partida MO y adjuntar sustento fotográfico legible antes de reenviar.",
  "auditoria": {
    "accion": "DEVOLUCION DE COTIZACION",
    "usuarioGestorTdp": "gestor_tdp_01",
    "fechaDevolucion": "2026-12-21T17:10:05Z",
    "usuarioEnvioEeccPrevio": "cgutierrez3",
    "fechaEnvioEeccPrevia": "2026-01-06"
  },
  "messageCode": "MSG-FIJ-848",
  "title": "Operación Exitosa",
  "message": "Cotización del ItemPlan 25-1112420249 devuelta correctamente a REGISTRAR COTIZACIÓN para subsanación de la EECC."
}
```

### 6.3 Respuesta `400 Bad Request` — Motivo Vacío (`MSG-FIJ-845`, RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/validation-required-reason",
  "title": "Motivo obligatorio",
  "status": 400,
  "detail": "Debe ingresar un motivo.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver",
  "code": "MSG-FIJ-845",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

### 6.4 Respuesta `401 Unauthorized` — Sesión Expirada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha expirado, ingrese nuevamente!!",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver",
  "code": "MSG-FIJ-841",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

### 6.5 Respuesta `403 Forbidden` — Bloqueo a Perfil EECC o Sin Scope `write` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver",
  "code": "MSG-FIJ-842",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

### 6.6 Respuesta `404 Not Found` — Cotización Inexistente (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/not-found",
  "title": "Cotización no encontrada",
  "status": 404,
  "detail": "No se encontró la cotización para el ItemPlan indicado.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-0000000000/devolver",
  "code": "ERR-FIJ-404",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

### 6.7 Respuesta `409 Conflict` — Expediente No Disponible para Devolución (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-state-transition",
  "title": "Estado de cotización incompatible",
  "status": 409,
  "detail": "El ItemPlan no se encuentra pendiente de validación en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver",
  "code": "ERR-FIJ-409",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

### 6.8 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Hubo un error al procesar la devolución de la cotización.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver",
  "code": "MSG-FIJ-086",
  "timestamp": "2026-12-21T17:10:05Z"
}
```

---

## 7. Matriz de Sincronización Kafka, S3 y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Angular 18 SPA → `ms-fija-cotizacion`** | Entrada síncrona | `POST /devolver` con JWT + `Idempotency-Key` | Muestra `spnEsperePorFavor` (`ESPERE POR FAVOR...`); ante `200 OK` presenta `dlgDevolucionExitosa` (TO-BE con `ITEM PLAN`) y elimina la fila de la señal reactiva de la grilla. |
| **`ms-fija-cotizacion` → Aurora PostgreSQL Writer** | Persistencia ACID | `@Transactional` + `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red` | Actualiza `situacion = 'DEVUELTO'`, `bandeja_custodia = 'REGISTRAR_COTIZACION'` (sin cancelar `fija.planobra`), registra `DEVOLUCION DE COTIZACION` en `fija.log_cotizacion_red` y encola en `fija.outbox_eventos`. |
| **Amazon S3 (Evidencias Adjuntas)** | Sin mutación destructiva | Preservación de objetos existentes | Las evidencias previamente cargadas por la EECC permanecen íntegras e inmutables en S3 para auditoría histórica hasta que la EECC cargue una nueva versión en `HU-FIJ-300`. |
| **Aurora Outbox → Amazon MSK (Kafka)** | Publicación asíncrona | Outbox Relay → `telecom.fija.cotizacion-red.devuelta.v1` | Emite evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.devuelta`; fallos persistentes derivan al DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Amazon MSK → `REGISTRAR COTIZACIÓN` y `Consulta Cotización Red`** | Consumo downstream | Consumidores idempotentes por `eventId` / `itemplan` | Habilita el expediente para subsanación EECC en `REGISTRAR COTIZACIÓN` (`HU-FIJ-040`) y refleja estado `DEVUELTO` + motivo en `Historial de acciones` (`HU-FIJ-303` / `HU-FIJ-299`). |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red        BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    monto_mo                 NUMERIC(14,2) NOT NULL DEFAULT 0,
    monto_mat                NUMERIC(14,2) NOT NULL DEFAULT 0,
    situacion                VARCHAR(40) NOT NULL
        CHECK (situacion IN ('PENDIENTE DE COTIZACIÓN', 'PENDIENTE DE APROBACIÓN', 'APROBADO', 'DEVUELTO', 'RECHAZADO')),
    bandeja_custodia         VARCHAR(30) NOT NULL
        CHECK (bandeja_custodia IN ('REGISTRAR_COTIZACION', 'VALIDAR_COTIZACION', 'CERRADA')),
    usuario_envio_eecc       VARCHAR(80) NULL,
    fecha_envio_eecc         TIMESTAMP WITHOUT TIME ZONE NULL,
    ultimo_motivo_devolucion VARCHAR(500) NULL,
    usua_devuelve_cotizacion VARCHAR(80) NULL,
    fecha_devuelve_cotizacion TIMESTAMP WITHOUT TIME ZONE NULL,
    version_lock             INTEGER NOT NULL DEFAULT 0,
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                   BIGSERIAL PRIMARY KEY,
    id_cotizacion_red        BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    accion                   VARCHAR(40) NOT NULL
        CHECK (accion IN ('ENVIO DE COTIZACION', 'APROBACIÓN DE COTIZACIÓN', 'DEVOLUCION DE COTIZACION', 'CANCELAR COTIZACION')),
    estado_resultante        VARCHAR(40) NOT NULL,           -- 'DEVUELTO' en HU-FIJ-306
    usuario_envio_eecc       VARCHAR(80) NULL,               -- Preservado sin contaminar (RN-GLO-002)
    fecha_envio_eecc         TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_gestor_tdp       VARCHAR(80) NOT NULL,           -- Gestor TDP que ejecuta la devolución
    motivo_observacion       VARCHAR(500) NOT NULL,          -- Motivo obligatorio (RN-VAL-01)
    idempotency_key          VARCHAR(100) NULL UNIQUE,
    trace_id                 VARCHAR(64) NOT NULL,
    fecha_accion             TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_eventos (
    id_evento                UUID PRIMARY KEY,
    aggregate_type           VARCHAR(60) NOT NULL,           -- 'COTIZACION_RED'
    aggregate_id             VARCHAR(60) NOT NULL,           -- itemplan
    event_type               VARCHAR(100) NOT NULL,          -- 'com.telecom.fija.cotizacion_red.devuelta'
    topic_name               VARCHAR(120) NOT NULL,          -- 'telecom.fija.cotizacion-red.devuelta.v1'
    payload                  JSONB NOT NULL,
    estado_publicacion       VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE'
        CHECK (estado_publicacion IN ('PENDIENTE', 'PUBLICADO', 'ERROR')),
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cot_red_bandeja_situacion
    ON fija.cotizacion_red (bandeja_custodia, situacion, itemplan);

CREATE INDEX IF NOT EXISTS idx_log_cot_red_itemplan_fecha
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes
    ON fija.outbox_eventos (estado_publicacion, fecha_creacion)
    WHERE estado_publicacion = 'PENDIENTE';
```

### 8.2 Consultas SQL Críticas con Bloqueo Pesimista (`FOR UPDATE`)

```sql
-- 1. Bloqueo pesimista del expediente pendiente en VALIDAR COTIZACION
SELECT c.id_cotizacion_red, c.itemplan, c.situacion, c.bandeja_custodia,
       c.usuario_envio_eecc, c.fecha_envio_eecc,
       p.id_estado_plan, pr.flg_mayorista
FROM fija.cotizacion_red c
INNER JOIN fija.planobra p ON p.itemplan = c.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
WHERE c.itemplan = :itemplan
  AND c.situacion = 'PENDIENTE DE APROBACIÓN'
  AND c.bandeja_custodia = 'VALIDAR_COTIZACION'
FOR UPDATE OF c;

-- 2. Rollback controlado a custodia EECC en REGISTRAR COTIZACIÓN (sin cancelar planobra)
UPDATE fija.cotizacion_red
SET situacion = 'DEVUELTO',
    bandeja_custodia = 'REGISTRAR_COTIZACION',
    ultimo_motivo_devolucion = :motivoDevolucion,
    usua_devuelve_cotizacion = :usuarioGestorTdp,
    fecha_devuelve_cotizacion = NOW(),
    version_lock = version_lock + 1,
    fecha_modificacion = NOW()
WHERE id_cotizacion_red = :idCotizacionRed;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ PLANOBRA : "clasifica"
    PLANOBRA ||--|| COTIZACION_RED : "posee cotizacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "registra devoluciones"
    COTIZACION_RED ||--o{ OUTBOX_EVENTOS : "emite evento rollback"

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
        boolean flg_mayorista
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto
        smallint id_estado_plan
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        varchar situacion
        varchar bandeja_custodia
        varchar usuario_envio_eecc
        timestamp fecha_envio_eecc
        varchar ultimo_motivo_devolucion
        varchar usua_devuelve_cotizacion
        timestamp fecha_devuelve_cotizacion
        int version_lock
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        bigint id_cotizacion_red FK
        varchar itemplan FK
        varchar accion
        varchar estado_resultante
        varchar usuario_envio_eecc
        timestamp fecha_envio_eecc
        varchar usuario_gestor_tdp
        varchar motivo_observacion
        varchar idempotency_key UK
        varchar trace_id
        timestamp fecha_accion
    }

    OUTBOX_EVENTOS {
        uuid id_evento PK
        varchar aggregate_type
        varchar aggregate_id
        varchar event_type
        varchar topic_name
        jsonb payload
        varchar estado_publicacion
        timestamp fecha_creacion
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
    participant DB as Aurora PostgreSQL (Writer)
    participant MSK as Amazon MSK (Kafka)
    participant RECOTI as Proyecciones /reCoti y Consulta Red

    TDP->>UI: Pulsa btnDevolverCotizacion en fila (25-1112420249)
    UI->>TDP: Abre mdlMotivoDevolucion ("Motivo de devolución")
    TDP->>UI: Ingresa motivo en txtMotivoDevolucion y pulsa "Sí, devolver!"
    alt Motivo vacío o solo espacios
        UI-->>TDP: Bloquea envío y muestra MSG-FIJ-845 ("Debe ingresar un motivo.")
    else Motivo válido (1..500 caracteres)
        UI->>UI: Activa spnEsperePorFavor ("ESPERE POR FAVOR...") y bloquea doble clic
        UI->>GW: POST /api/v1/fija/cotizaciones-red/validacion/25-1112420249/devolver (JWT + Idempotency-Key)
        GW->>MS: Forward con X-Correlation-Id y claims JWT
        MS->>MS: Valida JWT, SCOPE_fija:validar_cotizacion_red:write y custom:tipo_actor == TDP (RN-GLO-001)
        alt Sesión expirada (401) o EECC / sin scope write (403)
            MS-->>UI: 401 (MSG-FIJ-841) o 403 (MSG-FIJ-842) RFC 7807
            UI-->>TDP: Oculta spinner y muestra tstNotificacionAlerta
        else Autorizado TDP
            MS->>MS: Valida y sanitiza motivoDevolucion (@NotBlank, max 500, RN-VAL-01)
            MS->>DB: BEGIN TX + SELECT cotizacion_red FOR UPDATE
            alt Expediente inexistente (404) o fuera de bandeja / Mayorista (409)
                MS-->>UI: ROLLBACK + 404 (ERR-FIJ-404) o 409 (ERR-FIJ-409) RFC 7807
                UI-->>TDP: Oculta spinner y muestra alerta controlada
            else Expediente pendiente válido
                MS->>DB: UPDATE cotizacion_red (situacion='DEVUELTO', bandeja_custodia='REGISTRAR_COTIZACION')
                MS->>DB: INSERT log_cotizacion_red (DEVOLUCION DE COTIZACION, estado='DEVUELTO', motivo, Gestor TDP)
                MS->>DB: INSERT outbox_eventos (com.telecom.fija.cotizacion_red.devuelta) + COMMIT TX
                DB-->>MSK: Outbox Relay publica CloudEvents v1.0 en telecom.fija.cotizacion-red.devuelta.v1
                MSK-->>RECOTI: Sincroniza devolución hacia REGISTRAR COTIZACIÓN y Consulta Cotización Red
                MS-->>UI: 200 OK (DevolverCotizacionResponse + MSG-FIJ-848 TO-BE)
                UI->>UI: Oculta spinner, muestra dlgDevolucionExitosa (con ITEM PLAN) y retira fila de la grilla
            end
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST y Servicio Transaccional de Rollback (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red/validacion")
@RequiredArgsConstructor
public class ValidarCotizacionDevolucionController {

    private static final Pattern ITEMPLAN_PATTERN = Pattern.compile("^[0-9]{2}-[0-9]{6,15}$");
    private final DevolucionCotizacionService devolucionService;

    @PostMapping("/{itemplan}/devolver")
    @PreAuthorize("hasAuthority('SCOPE_fija:validar_cotizacion_red:write')")
    public ResponseEntity<DevolverCotizacionResponse> devolverCotizacion(
            @PathVariable String itemplan,
            @Valid @RequestBody DevolverCotizacionRequest request,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @RequestHeader(value = "Idempotency-Key", required = false) String idempotencyKey,
            @AuthenticationPrincipal Jwt jwt) {

        if (!"TDP".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"))
                || !"FIJA".equalsIgnoreCase(jwt.getClaimAsString("custom:segmento"))) {
            throw new AccessDeniedTdpException("MSG-FIJ-842");
        }
        if (!ITEMPLAN_PATTERN.matcher(itemplan).matches()) {
            throw new InvalidRequestException("ERR-FIJ-400");
        }

        String motivoSanitizado = request.motivoDevolucion() == null ? "" : request.motivoDevolucion().trim();
        if (motivoSanitizado.isEmpty()) {
            throw new RequiredReasonException("MSG-FIJ-845");
        }

        DevolverCotizacionResponse response = devolucionService.devolverARegistrarCotizacion(
                itemplan, motivoSanitizado, jwt.getSubject(), correlationId, idempotencyKey);
        return ResponseEntity.ok(response);
    }
}
```

```java
@Service
@RequiredArgsConstructor
public class DevolucionCotizacionService {

    private final CotizacionRedRepository cotizacionRepo;
    private final LogCotizacionRedRepository logRepo;
    private final OutboxEventRepository outboxRepo;

    @Transactional(isolation = Isolation.READ_COMMITTED)
    public DevolverCotizacionResponse devolverARegistrarCotizacion(
            String itemplan, String motivoDevolucion, String usuarioTdp, String traceId, String idempotencyKey) {

        if (idempotencyKey != null) {
            var existente = logRepo.findByIdempotencyKey(idempotencyKey);
            if (existente.isPresent()) {
                return DevolverCotizacionResponse.fromExisting(existente.get());
            }
        }

        CotizacionPendienteProjection cot = cotizacionRepo.findPendienteValidacionForUpdate(itemplan)
                .orElseThrow(() -> cotizacionRepo.existsByItemplan(itemplan)
                        ? new BusinessConflictException("ERR-FIJ-409", "El ItemPlan no se encuentra pendiente de validación.")
                        : new NotFoundException("ERR-FIJ-404"));

        if (cot.flgMayorista()) {
            throw new BusinessConflictException("ERR-FIJ-409", "Expediente Mayorista fuera de alcance.");
        }

        // Rollback controlado hacia REGISTRAR COTIZACIÓN manteniendo planobra en Pre Registro (RN-FIJ-001)
        cotizacionRepo.marcarDevueltaParaSubsanacion(cot.idCotizacionRed(), motivoDevolucion, usuarioTdp);

        // Asiento inmutable preservando trazabilidad dual sin contaminar USUARIO COTIZACION en reenvío (RN-GLO-002)
        logRepo.registrarDevolucion(cot, motivoDevolucion, usuarioTdp, traceId, idempotencyKey);

        // Publicación confiable CloudEvents v1.0 vía Transactional Outbox
        outboxRepo.encolarEventoDevolucion(cot, motivoDevolucion, usuarioTdp, traceId);

        return DevolverCotizacionResponse.exitoToBe(cot, motivoDevolucion, usuarioTdp);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing estricto de `SCOPE_fija:validar_cotizacion_red:write`, `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"` en backend (bloqueando EECC y `SEGOPE_SOD_ANALISTA`); sanitización del motivo contra XSS/HTML injection; cero credenciales embebidas (IAM Roles / Secrets Manager); pipeline SAST/SCA con Quality Gate obligatorio.
* **Gobierno de API:** Contrato REST versionado `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/devolver`, atributos estrictamente `camelCase`, soporte de `Idempotency-Key` y respuestas de error estandarizadas RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Propagación de `X-Correlation-Id` / `traceId` OpenTelemetry, métricas Micrometer de latencia y resultados (`MSG-FIJ-848`, `MSG-FIJ-845`, `MSG-FIJ-842`, `ERR-FIJ-409`) y logs JSON estructurados con trazabilidad forense de `itemplan` y `usuarioGestorTdp`.

---

## 11. Quality Gates Técnicos

- [x] Prueba de seguridad ABAC verificando HTTP `403 Forbidden` (`MSG-FIJ-842`) para perfiles EECC y para `SEGOPE_SOD_ANALISTA` (sin scope `write`).
- [x] Pruebas unitarias y de contrato validando HTTP `400 Bad Request` (`MSG-FIJ-845`) ante motivo nulo, vacío o solo espacios, y límite de 500 caracteres.
- [x] Pruebas de integración con Testcontainers (PostgreSQL 16) verificando rollback atómico (`situacion = 'DEVUELTO'`, `bandeja_custodia = 'REGISTRAR_COTIZACION'`), preservación del `planobra` en `Pre Registro`, registro `DEVOLUCION DE COTIZACION` en `fija.log_cotizacion_red` y encolamiento Outbox hacia Amazon MSK.
- [x] Prueba de concurrencia (dos devoluciones simultáneas o devolución vs. aprobación concurrente sobre el mismo `ItemPlan`) comprobando bloqueo pesimista `FOR UPDATE` y respuesta `409 Conflict` para la segunda transacción.
- [x] Verificación de que la devolución no contamina `USUARIO COTIZACION` cuando la EECC reenvía la cotización subsanada en `HU-FIJ-302`.
- [x] Cobertura unitaria e integración $\ge 85\%$ y 0 vulnerabilidades críticas o altas en SonarQube / SAST.
