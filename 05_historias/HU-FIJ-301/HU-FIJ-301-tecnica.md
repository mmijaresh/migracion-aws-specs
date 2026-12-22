---
id: "HU-FIJ-301"
title: "Especificación Técnica: Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización"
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
  - "RN-COT-02"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-301 — Especificación Técnica: Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/reCoti` — `controllers/cf_cotizacion/C_registrar_cotizacion.php::sendToEC` (Permiso DB `114`, Padre `230`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-301.md](HU-FIJ-301.md) | [HU-FIJ-301-funcional.md](HU-FIJ-301-funcional.md)

---

## 1. Alcance General Técnico

Implementar el endpoint transaccional de **Derivación Manual de Custodia a EECC** (`POST /api/v1/fija/cotizaciones-red/{itemplan}/derivar-eecc`) y la integración reactiva de confirmación doble en Angular 18+, asegurando atomicidad ACID, exclusividad TDP (OAuth2 + ABAC), control de concurrencia y trazabilidad hacia Amazon MSK:

1. **Seguridad Exclusiva TDP (OAuth2 + ABAC — `RN-GLO-001`):** El endpoint se protege con `@PreAuthorize("(hasAuthority('SCOPE_fija:registro_cotizacion_red:write') or hasAuthority('SCOPE_fija:admin:soporte')) and authentication.token.claims['custom:tipo_actor'] == 'TDP' and authentication.token.claims['custom:segmento'] == 'FIJA'")`. Toda invocación con token expirado retorna `401 Unauthorized` (`MSG-GLO-001`) y toda petición proveniente de una Empresa Colaboradora (`custom:tipo_actor == "EECC"`) o sin privilegio retorna `403 Forbidden` (`MSG-GLO-002`).
2. **Precondición Estricta de Etapa 1 y Bloqueo Pesimista (`RN-FIJ-001`, `RN-COT-02`):** Dentro de una transacción `@Transactional` sobre **Amazon Aurora PostgreSQL Writer**, el servicio bloquea la fila del expediente mediante `SELECT ... FOR UPDATE` en `fija.cotizacion_red` (cruzada con `fija.planobra`). Valida estrictamente que:
   * El `itemplan` exista (`404 Not Found`, `MSG-FIJ-001` si no existe).
   * `estado_plan == 'PRE_REGISTRO'` (`id_estado_plan = 1`), `situacion == 'SIN_EVIDENCIA'`, `etapa_actual == 1`, `custodia_actual == 'TDP'` y `flg_derivado_eecc == FALSE`.
   * Si ya fue derivado previamente a EECC, se encuentra en `APROBADO` o fuera de `Pre Registro`, rechaza de forma atómica con `409 Conflict` (`MSG-FIJ-001`) evitando duplicidad en historial.
3. **Mutación Atómica, Historial `ENVIO A EECC` y Transactional Outbox (`RN-GLO-002`, `RN-COT-02`):**
   * Actualiza `fija.cotizacion_red`: `etapa_actual = 2`, `custodia_actual = 'EECC'`, `flg_derivado_eecc = TRUE`, `usuario_derivacion = actor.sub`, `fecha_derivacion = NOW()`, `usuario_modificacion = actor.sub`, `fecha_modificacion = NOW()`, `version_lock = version_lock + 1`.
   * Inserta en `fija.log_cotizacion_red`: `accion = 'ENVIO A EECC'`, `usuario_actor = actor.nombreCompleto`, `tipo_actor = 'TDP'`, `comentario = 'Se cambio la cotizacion a EECC.'`, `fecha_accion = NOW()`.
   * Inserta en `fija.outbox_eventos` el evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.derivada_eecc` para su publicación garantizada en Amazon MSK.
4. **Respuesta Estandarizada TO-BE y Refresco Reactivo en Angular 18+:** El backend retorna el estado actualizado de la fila (`enviarMode: "TEXT_EECC"`, `accionMode: "TEXT_EECC"`, `puedeEnviarEecc: false`) junto con `mensajeConfirmacion` (`"Se actualizó correctamente el ItemPlan [itemplan]."` — `MSG-FIJ-095`), permitiendo al frontend actualizar la fila in-place vía Angular Signals sin perder filtros ni paginación.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Spring Boot 3.3+ / Java 21 LTS, Virtual Threads habilitados), autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting y protección contra replay/doble clic. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16+ (Writer Endpoint) | Transacción ACID (`@Transactional`) con `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red` y control optimista `version_lock`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Patrón *Transactional Outbox* (`fija.outbox_eventos` → Outbox Relay / Debezium) hacia tópico `telecom.fija.cotizacion-red.eventos.v1` (evento `com.telecom.fija.cotizacion_red.derivada_eecc`, CloudEvents v1.0) y DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` y `traceId`, métricas `fija.cotizacion_red.derivar_eecc.duracion`, `fija.cotizacion_red.derivar_eecc.total` y `fija.cotizacion_red.derivar_eecc.conflictos`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conexiones DB. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers Kafka / Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos `derivada_eecc` permanecen seguros en `fija.outbox_eventos` hasta reconexión de MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta inmediata a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza todas las trazas y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y Exclusividad TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401 Unauthorized`)
   * `TdpOnlyCustodyGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403 Forbidden`)
2. **Validación de Formato, Existencia y Estado de Etapa 1 (`RN-FIJ-001`):**
   * Si `itemplan` no cumple formato alfanumérico/guiones (`^[A-Za-z0-9-]{5,30}$`): `DerivarEeccController: code--> ERR-FIJ-400:message->El identificador de ItemPlan posee un formato inválido.` (`HTTP 400 Bad Request`)
   * Si `itemplan` no existe en `fija.cotizacion_red`: `DerivarEeccService: code--> MSG-FIJ-001:message->El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` (`HTTP 404 Not Found`)
   * Si el expediente ya fue derivado (`flg_derivado_eecc == TRUE` / `etapa_actual >= 2`), se encuentra en `APROBADO` o `estado_plan != 'PRE_REGISTRO'`: `DerivarEeccService: code--> MSG-FIJ-001:message->El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` (`HTTP 409 Conflict`)
3. **Transferencia Exitosa (`RN-COT-02`, `RN-GLO-002`):**
   * `DerivarEeccService: code--> MSG-FIJ-095:message->Se actualizó correctamente el ItemPlan {itemplan}.` (`HTTP 200 OK`)
4. **Fallo Transaccional No Controlado:**
   * `DerivarEeccService: code--> MSG-FIJ-097:message->Error Interno` (`HTTP 500 Internal Server Error`, ejecutando rollback completo en Aurora PostgreSQL y registrando `traceId` sin exponer stack traces).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope y Claim ABAC Requeridos | Parámetros / Cabeceras | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `POST` | `/api/v1/fija/cotizaciones-red/{itemplan}/derivar-eecc` | `SCOPE_fija:registro_cotizacion_red:write` (o `SCOPE_fija:admin:soporte`) + `custom:tipo_actor == "TDP"` + `custom:segmento == "FIJA"` | Path: `itemplan` (`String`, ej. `26-1384871482`) \| Header: `Authorization: Bearer <JWT>`, `X-Correlation-Id` (`UUID`), `Idempotency-Key` (`UUID`, opcional recomendado) | `200 OK` (`DerivarCotizacionEeccResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Respuesta `200 OK` — Derivación Exitosa con Mensaje Estandarizado TO-BE (`MSG-FIJ-095`)

```json
{
  "itemplan": "26-1384871482",
  "estadoPlan": "Pre Registro",
  "situacion": "SIN EVIDENCIA",
  "etapaActual": 2,
  "custodiaActual": "EECC",
  "derivadoEecc": true,
  "eeccAsignada": {
    "idEmpresaColab": 5,
    "nombre": "DOMINION"
  },
  "uiFlagsTdp": {
    "enviarMode": "TEXT_EECC",
    "accionMode": "TEXT_EECC",
    "puedeEnviarEecc": false,
    "puedeVerHistorial": true
  },
  "codigoMensaje": "MSG-FIJ-095",
  "tituloConfirmacion": "Operación Exitosa",
  "mensajeConfirmacion": "Se actualizó correctamente el ItemPlan 26-1384871482.",
  "eventoHistorial": {
    "idLog": 984205,
    "accion": "ENVIO A EECC",
    "usuario": "JUAN PEREZ (TDP)",
    "tipoActor": "TDP",
    "comentario": "Se cambio la cotizacion a EECC.",
    "fechaAccion": "2026-12-21T17:30:12Z"
  }
}
```

### 6.2 Respuesta `400 Bad Request` — Identificador `itemplan` Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-itemplan",
  "title": "Identificador de ItemPlan inválido",
  "status": 400,
  "detail": "El parámetro 'itemplan' debe contener entre 5 y 30 caracteres alfanuméricos o guiones.",
  "instance": "/api/v1/fija/cotizaciones-red/$$$/derivar-eecc",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:30:15Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Caducada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/derivar-eecc",
  "code": "MSG-GLO-001",
  "timestamp": "2026-12-21T17:30:18Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Invocación desde EECC o Sin Scope TDP (`RN-GLO-001`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-tdp-only",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/derivar-eecc",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T17:30:20Z"
}
```

### 6.5 Respuesta `404 Not Found` — ItemPlan Inexistente (`RN-FIJ-001`)

```json
{
  "type": "https://api.integratel.pe/errors/itemplan-not-found",
  "title": "ItemPlan No Encontrado",
  "status": 404,
  "detail": "El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9999999999/derivar-eecc",
  "code": "MSG-FIJ-001",
  "timestamp": "2026-12-21T17:30:22Z"
}
```

### 6.6 Respuesta `409 Conflict` — ItemPlan Ya Derivado a EECC o Estado Incompatible (`RN-FIJ-001`)

```json
{
  "type": "https://api.integratel.pe/errors/already-derived-eecc",
  "title": "Conflicto de Estado Operativo",
  "status": 409,
  "detail": "El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/derivar-eecc",
  "code": "MSG-FIJ-001",
  "timestamp": "2026-12-21T17:30:25Z"
}
```

### 6.7 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Error Interno",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/derivar-eecc",
  "code": "MSG-FIJ-097",
  "timestamp": "2026-12-21T17:30:30Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas (Aurora / Kafka / Módulos Consumidores)

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización y Resiliencia |
| :--- | :---: | :--- | :--- |
| **Aurora PostgreSQL Writer** | Escritura Atómica | `@Transactional` + `SELECT ... FOR UPDATE` | Actualiza `fija.cotizacion_red` (`etapa_actual = 2`, `custodia_actual = 'EECC'`, `flg_derivado_eecc = TRUE`, `version_lock + 1`), inserta asiento `ENVIO A EECC` en `fija.log_cotizacion_red` y escribe registro en `fija.outbox_eventos`. |
| **Amazon MSK (Kafka)** | Publicación Asíncrona | *Transactional Outbox* → Tópico `telecom.fija.cotizacion-red.eventos.v1` | Publica evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.derivada_eecc` con `itemplan`, `idEmpresaColab`, `usuarioDerivacion`, `fechaDerivacion`, `etapaActual: 2`. Mensajes irrecuperables derivan a `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Bandeja Vista Dual (`HU-FIJ-040`) y Registro (`HU-FIJ-300`)** | Consumidor / Lectura | Aurora Reader + Eventos MSK | La vista EECC refleja de inmediato el ItemPlan habilitado (`flg_derivado_eecc = TRUE`, `etapa_actual = 2`) y la vista TDP exhibe `enviarMode = TEXT_EECC`, `accionMode = TEXT_EECC` y `puedeEnviarEecc = FALSE`. |
| **Consulta Cotización Red (`HU-FIJ-039` / `HU-FIJ-299`) y Modal Historial (`HU-FIJ-303`)** | Consumidor / Lectura | `fija.log_cotizacion_red` + Eventos MSK | Expone el asiento inmutable `ENVIO A EECC` (`"Se cambio la cotizacion a EECC."`) en orden cronológico. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab          INTEGER PRIMARY KEY,
    empresa_colab_desc        VARCHAR(120) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan                  VARCHAR(30) PRIMARY KEY,
    id_proyecto               INTEGER NOT NULL,
    id_subproyecto            INTEGER NOT NULL,
    id_empresa_colab          INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    jefatura                  VARCHAR(60) NOT NULL,
    region                    VARCHAR(60) NOT NULL,
    id_estado_plan            SMALLINT NOT NULL,               -- 1 = 'Pre Registro'
    estado_plan_desc          VARCHAR(40) NOT NULL DEFAULT 'Pre Registro',
    fecha_creacion            TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    usuario_creacion          VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red         BIGSERIAL PRIMARY KEY,
    itemplan                  VARCHAR(30) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    id_empresa_colab          INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    estado_plan               VARCHAR(30) NOT NULL DEFAULT 'PRE_REGISTRO',
    etapa_actual              SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa_actual IN (1, 2, 3, 4)),
    custodia_actual           VARCHAR(10) NOT NULL DEFAULT 'TDP'
        CHECK (custodia_actual IN ('TDP', 'EECC')),
    flg_derivado_eecc         BOOLEAN NOT NULL DEFAULT FALSE,
    situacion                 VARCHAR(30) NOT NULL DEFAULT 'SIN_EVIDENCIA'
        CHECK (situacion IN ('SIN_EVIDENCIA', 'CON_EVIDENCIA', 'PENDIENTE_APROBACION', 'APROBADO')),
    monto_mo                  NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat                 NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total               NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    usuario_derivacion        VARCHAR(120) NULL,
    fecha_derivacion          TIMESTAMPTZ NULL,
    usuario_modificacion      VARCHAR(120) NULL,
    fecha_modificacion        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    version_lock              INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                    BIGSERIAL PRIMARY KEY,
    id_cotizacion_red         BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                  VARCHAR(30) NOT NULL,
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

CREATE INDEX IF NOT EXISTS idx_cotizacion_red_custodia_etapa
    ON fija.cotizacion_red (flg_derivado_eecc, etapa_actual, situacion, id_empresa_colab);

CREATE INDEX IF NOT EXISTS idx_log_cotizacion_red_itemplan
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes
    ON fija.outbox_eventos (estado_publicacion, fecha_creacion) WHERE estado_publicacion = 'PENDIENTE';
```

### 8.2 Sentencia Transaccional de Bloqueo y Derivación (`RN-FIJ-001` / `RN-COT-02`)

```sql
-- 1. Bloqueo pesimista sobre el expediente en Etapa 1
SELECT c.id_cotizacion_red, c.itemplan, c.id_empresa_colab, c.estado_plan,
       c.etapa_actual, c.custodia_actual, c.flg_derivado_eecc, c.situacion, c.version_lock
FROM fija.cotizacion_red c
INNER JOIN fija.planobra p ON p.itemplan = c.itemplan
WHERE c.itemplan = :itemplan
FOR UPDATE OF c;

-- 2. Actualización atómica (solo si estado_plan = 'PRE_REGISTRO', situacion = 'SIN_EVIDENCIA', etapa_actual = 1 y flg_derivado_eecc = FALSE)
UPDATE fija.cotizacion_red
SET etapa_actual         = 2,
    custodia_actual      = 'EECC',
    flg_derivado_eecc    = TRUE,
    usuario_derivacion   = :usuarioTdp,
    fecha_derivacion     = NOW(),
    usuario_modificacion = :usuarioTdp,
    fecha_modificacion   = NOW(),
    version_lock         = version_lock + 1
WHERE id_cotizacion_red  = :idCotizacionRed
  AND version_lock       = :expectedVersion;

-- 3. Asiento inmutable en bitácora (RN-GLO-002)
INSERT INTO fija.log_cotizacion_red
    (id_cotizacion_red, itemplan, accion, usuario_actor, tipo_actor, comentario, fecha_accion)
VALUES
    (:idCotizacionRed, :itemplan, 'ENVIO A EECC', :usuarioNombreTdp, 'TDP', 'Se cambio la cotizacion a EECC.', NOW());
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ PLANOBRA : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "gestiona custodia"
    EMPRESACOLAB ||--o{ COTIZACION_RED : "recibe derivacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "registra historial"
    COTIZACION_RED ||--o{ OUTBOX_EVENTOS : "emite eventos"

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto
        int id_subproyecto
        int id_empresa_colab FK
        smallint id_estado_plan
        varchar estado_plan_desc
        timestamptz fecha_creacion
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan UK
        int id_empresa_colab FK
        varchar estado_plan
        smallint etapa_actual
        varchar custodia_actual
        boolean flg_derivado_eecc
        varchar situacion
        varchar usuario_derivacion
        timestamptz fecha_derivacion
        int version_lock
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
    actor TDP as Gestor Integratel (TDP)
    participant UI as Angular 18 SPA (/reCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Writer)
    participant MSK as Amazon MSK (Kafka)

    TDP->>UI: Pulsa btnEnviarEecc ("Enviar a EECC") sobre ItemPlan 26-1384871482
    UI-->>TDP: Abre dlgConfirmarDerivacionEecc (MSG-FIJ-094: "Si, enviar!" / "Cancel")
    alt Gestor cancela
        TDP->>UI: Pulsa btnCancelarDerivacion ("Cancel")
        UI-->>TDP: Cierra modal manteniendo Etapa 1 intacta
    else Gestor confirma
        TDP->>UI: Pulsa btnConfirmarEnviarEecc ("Si, enviar!")
        UI->>UI: Activa spnDerivandoEecc y deshabilita botones del modal
        UI->>GW: POST /api/v1/fija/cotizaciones-red/26-1384871482/derivar-eecc (JWT, X-Correlation-Id)
        GW->>MS: Valida firma JWT, scope write/soporte y custom:tipo_actor == TDP
        alt Actor EECC o sin scope autorizado
            MS-->>GW: 403 Forbidden (MSG-GLO-002)
            GW-->>UI: 403 Forbidden
            UI-->>TDP: Muestra tstNotificacionAlerta (MSG-GLO-002)
        else Autorizado TDP
            MS->>DB: BEGIN TX + SELECT cotizacion_red FOR UPDATE (itemplan = 26-1384871482)
            alt Ya derivado / APROBADO / estado != Pre Registro
                DB-->>MS: etapa_actual != 1 o flg_derivado_eecc == TRUE
                MS-->>UI: 409 Conflict (MSG-FIJ-001) sin duplicar historial
                UI-->>TDP: Muestra tstNotificacionAlerta (MSG-FIJ-001)
            else Vigente en Etapa 1
                MS->>DB: UPDATE cotizacion_red (etapa=2, custodia='EECC', flg_derivado_eecc=TRUE)
                MS->>DB: INSERT log_cotizacion_red (ENVIO A EECC: "Se cambio la cotizacion a EECC.")
                MS->>DB: INSERT outbox_eventos (com.telecom.fija.cotizacion_red.derivada_eecc)
                DB-->>MS: COMMIT OK
                MS-->>UI: 200 OK (MSG-FIJ-095 TO-BE + uiFlagsTdp TEXT_EECC)
                UI-->>TDP: Muestra dlgDerivacionExitosa ("Operación Exitosa" con código 26-1384871482)
                TDP->>UI: Pulsa btnOkDerivacion ("OK")
                UI->>UI: Refresca fila in-place vía Angular Signals (ENVIAR/ACCIÓN = EECC; oculta btnEnviarEecc)
                DB--)MSK: Outbox Relay publica com.telecom.fija.cotizacion_red.derivada_eecc
            end
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Exclusividad TDP (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red")
@RequiredArgsConstructor
public class DerivarCotizacionEeccController {

    private final DerivarCotizacionEeccService derivarService;

    @PostMapping("/{itemplan}/derivar-eecc")
    @PreAuthorize("(hasAuthority('SCOPE_fija:registro_cotizacion_red:write') or hasAuthority('SCOPE_fija:admin:soporte')) "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP' "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA'")
    public ResponseEntity<DerivarCotizacionEeccResponse> derivarAEecc(
            @PathVariable @Pattern(regexp = "^[A-Za-z0-9-]{5,30}$") String itemplan,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @AuthenticationPrincipal Jwt jwt) {

        ActorTdpContext actor = ActorTdpContext.fromJwt(jwt);
        DerivarCotizacionEeccResponse response = derivarService.derivarCustodiaAEecc(itemplan, actor, correlationId);
        return ResponseEntity.ok(response);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing estricto en servidor de `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"` para bloquear cualquier intento de escalación o invocación directa por parte de perfiles EECC (`HTTP 403`, `MSG-GLO-002`); prohibición de aceptar el `usuario` o la `etapa` destino desde el payload del cliente (la identidad se toma exclusivamente del JWT `sub` y los valores destino son determinísticos en servidor).
* **Gobierno de API:** Contrato versionado `/api/v1/...`, atributos estrictamente en `camelCase`, timestamps ISO-8601 UTC, trazabilidad por `X-Correlation-Id`, soporte de cabecera `Idempotency-Key` y manejo de errores en RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `X-Correlation-Id`, `traceId`, `itemplan`, `actorSub`, `idEmpresaColab` y resultado (`DERIVADO` / `CONFLICTO` / `DENEGADO`), sin exponer tokens ni PII sensible.
* **CoE Arquitectura (Genesis):** Bloqueo pesimista `SELECT ... FOR UPDATE` combinado con `version_lock` para garantizar consistencia ante clics concurrentes, y patrón *Transactional Outbox* hacia Amazon MSK garantizando entrega *at-least-once* hacia las vistas consumidoras.

---

## 11. Quality Gates Técnicos

- [x] Prueba de seguridad OAuth2 + ABAC verificando que cualquier usuario con `custom:tipo_actor == "EECC"` o sin scope TDP recibe `HTTP 403 Forbidden` (`MSG-GLO-002`).
- [x] Prueba de concurrencia (dos peticiones simultáneas sobre el mismo `itemplan`) verificando que solo la primera transiciona a Etapa 2 (`200 OK`) y la segunda recibe `409 Conflict` (`MSG-FIJ-001`) sin duplicar el asiento `ENVIO A EECC` en `fija.log_cotizacion_red`.
- [x] Verificación de contrato `200 OK` confirmando el mensaje estandarizado TO-BE `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."` (`MSG-FIJ-095`) y banderas `enviarMode = TEXT_EECC`, `accionMode = TEXT_EECC`, `puedeEnviarEecc = false`.
- [x] Verificación transaccional del registro en `fija.outbox_eventos` y publicación CloudEvents v1.0 en `telecom.fija.cotizacion-red.eventos.v1`.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
