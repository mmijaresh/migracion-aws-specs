---
id: "HU-FIJ-302"
title: "Especificación Técnica: Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
  - "HU-FIJ-300"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-05"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-302 — Especificación Técnica: Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/reCoti` — `controllers/cf_cotizacion/C_registrar_cotizacion.php::sendCoti` (Permiso DB `114`, Padre `230`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-302.md](HU-FIJ-302.md) | [HU-FIJ-302-funcional.md](HU-FIJ-302-funcional.md)

---

## 1. Alcance General Técnico

Implementar el endpoint transaccional **`POST /api/v1/fija/cotizaciones-red/{itemplan}/enviar-validacion`** y el diálogo confirmatorio reactivo en Angular 18+ (`dlgConfirmarEnvioValidacion`) para formalizar el despacho de la cotización de Etapa 3 (`CON EVIDENCIA`) hacia Etapa 4 (`PDT. VALIDAR`), asegurando atomicidad ACID, aislamiento ABAC por EECC, enrutamiento dinámico de bandeja destino y propagación determinística de autoría hacia **Consulta Cotización Red** y **Validar Cotización Red / Mayorista**:

1. **Seguridad OAuth2 y Enforcing ABAC de Custodia (`RN-GLO-001`):**
   * Protegido con `@PreAuthorize("(hasAuthority('SCOPE_fija:eecc_registro_cotizacion_red:write') or hasAuthority('SCOPE_fija:registro_cotizacion_red:write') or hasAuthority('SCOPE_fija:admin:soporte')) and authentication.token.claims['custom:segmento'] == 'FIJA'")`.
   * Si `custom:tipo_actor == "EECC"`, valida que `cotizacion.custodia_actual == "EECC"` y que `cotizacion.id_empresa_colab == jwt.getClaim("custom:eecc_id")` (mitigación IDOR). Ante discrepancia retorna `403 Forbidden` (`MSG-GLO-002`).
   * Si `custom:tipo_actor == "TDP"`, permite el envío **únicamente** en la excepción de Etapa 1 sin derivación (`flg_derivado_eecc == FALSE` y `custodia_actual == "TDP"`). Si el expediente ya fue derivado a EECC, rechaza con `403 Forbidden` (`MSG-GLO-002`).
2. **Validación Bloqueante de Etapa 3 y Bloqueo Pesimista (`RN-COT-05`, `RN-FIJ-001`):**
   * Dentro de una transacción `@Transactional` sobre **Amazon Aurora PostgreSQL Writer**, adquiere bloqueo pesimista `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red` unida a `fija.planobra` y `fija.proyecto`.
   * Verifica existencia del `itemplan` (`404 Not Found`, `MSG-FIJ-001` si no existe).
   * Valida estrictamente que `estado_plan == 'PRE_REGISTRO'`, `etapa_actual == 3`, `situacion == 'CON_EVIDENCIA'`, `s3_key_evidencia IS NOT NULL` y `monto_total > 0.00`. Ante cualquier incumplimiento (ej. `SIN_EVIDENCIA`, `monto_total == 0.00`, o ya enviado en Etapa 4) retorna `409 Conflict` (`MSG-FIJ-096`).
3. **Enrutamiento Determinístico de Bandeja Destino (`RN-FIJ-002`):**
   * Evalúa el tipo/nombre de proyecto asociado en `fija.proyecto`: si corresponde a `MAYORISTA`, asigna `bandeja_validacion_destino = 'VALIDAR_COTIZACION_MAYORISTA'`; en caso contrario asigna `bandeja_validacion_destino = 'VALIDAR_COTIZACION_RED'`.
4. **Propagación Exacta de Autoría TO-BE, Bitácora y Transactional Outbox (`RN-GLO-002`):**
   * Toma el usuario remitente (`sub` y nombre completo) exclusivamente desde el JWT validado y genera una única marca temporal `Instant ahora = Instant.now()` (UTC) aplicada de forma consistente en todas las escrituras:
     - Actualiza `fija.cotizacion_red`: `etapa_actual = 4`, `situacion = 'PDT_VALIDAR'`, `custodia_actual = 'TDP_VALIDACION'`, `bandeja_validacion_destino`, `visible_en_recoti = FALSE`, **`usuario_envio_validacion = actor.nombreCompleto`**, **`usuario_envio_sub = actor.sub`**, **`fecha_envio_validacion = ahora`**, **`usuario_cotizacion_visible = actor.nombreCompleto`**, **`fecha_cotizacion_visible = ahora`** (garantizando la propagación exacta hacia `USUARIO COTIZACION` / `FECHA COTIZACION` en `Consulta Cotización Red` incluso tras reenvíos por devolución), `version_lock = version_lock + 1`.
     - Inserta en `fija.log_cotizacion_red`: `accion = 'ENVIO DE COTIZACION'`, `usuario_actor = actor.nombreCompleto`, `tipo_actor = actor.tipoActor`, `comentario = 'Se envio la cotizacion para revision.'`, `fecha_accion = ahora`.
     - Inserta en `fija.outbox_eventos` el evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.enviada_validacion` para publicación asíncrona en **Amazon MSK**.
5. **Retiro Inmediato en `/reCoti` y Confirmación TO-BE (`MSG-FIJ-098`):**
   * Retorna `200 OK` con `retirarDeBandejaRecoti: true`, `bandejaDestino`, `usuarioCotizacion`, `fechaCotizacion` y `mensajeConfirmacion` incluyendo el código `itemplan`, permitiendo a Angular 18+ retirar la fila in-place mediante Signals y mostrar `tstNotificacionAlerta`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Spring Boot 3.3+ / Java 21 LTS, Virtual Threads habilitados), autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting y cabecera `Idempotency-Key` contra envíos duplicados. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16+ (Writer Endpoint) | Transacción ACID (`@Transactional`) con bloqueo pesimista `SELECT ... FOR UPDATE` en `fija.cotizacion_red` y control optimista `version_lock`. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-cotizaciones-{env}-us-east-1`) | Verifica existencia del metadato `s3_key_evidencia` persistido en `HU-FIJ-300` (no altera el binario almacenado). |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Patrón *Transactional Outbox* (`fija.outbox_eventos` → Outbox Relay / Debezium) hacia tópico `telecom.fija.cotizacion-red.eventos.v1` | Evento `com.telecom.fija.cotizacion_red.enviada_validacion` (CloudEvents v1.0) | DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` y `traceId`; métricas `fija.cotizacion_red.enviar_validacion.duracion`, `fija.cotizacion_red.enviar_validacion.total{bandejaDestino}` y `fija.cotizacion_red.enviar_validacion.rechazos`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conexiones DB. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers Kafka / Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos `enviada_validacion` permanecen en `fija.outbox_eventos` hasta reconexión de MSK sin pérdida de datos. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y Pertenencia EECC (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401 Unauthorized`)
   * `EeccOwnershipGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403 Forbidden`)
2. **Validación de Formato, Existencia y Precondiciones Etapa 3 (`RN-COT-05`, `RN-FIJ-001`):**
   * Si `itemplan` no cumple `^[A-Za-z0-9-]{5,30}$`: `EnviarValidacionController: code--> ERR-FIJ-400:message->El identificador de ItemPlan posee un formato inválido.` (`HTTP 400 Bad Request`)
   * Si `itemplan` no existe en `fija.cotizacion_red`: `EnviarValidacionService: code--> MSG-FIJ-001:message->El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` (`HTTP 404 Not Found`)
   * Si `situacion != 'CON_EVIDENCIA'`, `s3_key_evidencia IS NULL`, `monto_total <= 0.00` o `etapa_actual != 3`: `EnviarValidacionService: code--> MSG-FIJ-096:message->La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada.` (`HTTP 409 Conflict`)
3. **Despacho Exitoso (`RN-FIJ-001`, `RN-FIJ-002`, `RN-GLO-002`):**
   * `EnviarValidacionService: code--> MSG-FIJ-098:message->La cotización del ItemPlan {itemplan} fue enviada exitosamente a la bandeja de validación de Integratel.` (`HTTP 200 OK`)
4. **Fallo Transaccional No Controlado:**
   * `EnviarValidacionService: code--> MSG-FIJ-097:message->Error Interno` (`HTTP 500 Internal Server Error`, rollback completo en Aurora PostgreSQL y registro de `traceId`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope y Claims ABAC Requeridos | Parámetros / Cabeceras | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `POST` | `/api/v1/fija/cotizaciones-red/{itemplan}/enviar-validacion` | `SCOPE_fija:eecc_registro_cotizacion_red:write` (EECC con `custom:eecc_id` coincidente) o `SCOPE_fija:registro_cotizacion_red:write` (TDP solo Etapa 1 sin derivar) + `custom:segmento == "FIJA"` | Path: `itemplan` (`String`, ej. `26-1111313275`) \| Headers: `Authorization: Bearer <JWT>`, `X-Correlation-Id` (`UUID`), `Idempotency-Key` (`UUID`, recomendado) | `200 OK` (`EnviarCotizacionValidacionResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Respuesta `200 OK` — Envío Formal Exitoso con Propagación Exacta de Autoría (`MSG-FIJ-098`)

```json
{
  "itemplan": "26-1111313275",
  "estadoPlan": "Pre Registro",
  "etapaActual": 4,
  "situacion": "PDT. VALIDAR",
  "retirarDeBandejaRecoti": true,
  "bandejaDestino": "VALIDAR_COTIZACION_RED",
  "bandejaDestinoNombre": "Validar Cotización Red",
  "montos": {
    "montoMo": 123.00,
    "montoMat": 321.00,
    "total": 444.00
  },
  "autoriaPropagada": {
    "usuarioCotizacion": "CARLOS MENDOZA (TECHTRONIC)",
    "usuarioCotizacionSub": "cmendoza_techtronic",
    "fechaCotizacion": "2026-12-21T17:45:10Z",
    "usuarioEnvio": "CARLOS MENDOZA (TECHTRONIC)",
    "fechaEnvio": "2026-12-21T17:45:10Z"
  },
  "codigoMensaje": "MSG-FIJ-098",
  "mensajeConfirmacion": "La cotización del ItemPlan 26-1111313275 fue enviada exitosamente a la bandeja de validación de Integratel.",
  "eventoHistorial": {
    "idLog": 984312,
    "accion": "ENVIO DE COTIZACION",
    "usuario": "CARLOS MENDOZA (TECHTRONIC)",
    "tipoActor": "EECC",
    "comentario": "Se envio la cotizacion para revision.",
    "fechaAccion": "2026-12-21T17:45:10Z"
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
  "instance": "/api/v1/fija/cotizaciones-red/$$$/enviar-validacion",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:45:15Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Caducada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1111313275/enviar-validacion",
  "code": "MSG-GLO-001",
  "timestamp": "2026-12-21T17:45:18Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Envío Cruzado de Otra EECC o Sin Permisos (`RN-GLO-001`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-eecc-ownership",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1111313275/enviar-validacion",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T17:45:20Z"
}
```

### 6.5 Respuesta `404 Not Found` — ItemPlan Inexistente

```json
{
  "type": "https://api.integratel.pe/errors/itemplan-not-found",
  "title": "ItemPlan No Encontrado",
  "status": 404,
  "detail": "El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9999999999/enviar-validacion",
  "code": "MSG-FIJ-001",
  "timestamp": "2026-12-21T17:45:22Z"
}
```

### 6.6 Respuesta `409 Conflict` — Sin Evidencia, Total en Cero o Ya Enviado (`RN-COT-05`)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-dispatch-precondition",
  "title": "Precondición de Envío No Cumplida",
  "status": 409,
  "detail": "La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1111313275/enviar-validacion",
  "code": "MSG-FIJ-096",
  "timestamp": "2026-12-21T17:45:25Z"
}
```

### 6.7 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Error Interno",
  "instance": "/api/v1/fija/cotizaciones-red/26-1111313275/enviar-validacion",
  "code": "MSG-FIJ-097",
  "timestamp": "2026-12-21T17:45:30Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas (Aurora / Kafka / Módulos Consumidores)

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización y Resiliencia |
| :--- | :---: | :--- | :--- |
| **Aurora PostgreSQL Writer** | Escritura Atómica | `@Transactional` + `SELECT ... FOR UPDATE` | Actualiza `fija.cotizacion_red` (`etapa_actual = 4`, `situacion = 'PDT_VALIDAR'`, `visible_en_recoti = FALSE`, `bandeja_validacion_destino`, `usuario_envio_validacion`, `fecha_envio_validacion`, `usuario_cotizacion_visible`, `fecha_cotizacion_visible`, `version_lock + 1`), inserta `ENVIO DE COTIZACION` en `fija.log_cotizacion_red` y escribe en `fija.outbox_eventos`. |
| **Amazon MSK (Kafka)** | Publicación Asíncrona | *Transactional Outbox* → Tópico `telecom.fija.cotizacion-red.eventos.v1` | Publica CloudEvents v1.0 `com.telecom.fija.cotizacion_red.enviada_validacion` con `itemplan`, `bandejaDestino`, `usuarioCotizacion`, `fechaCotizacion`, `montoMo`, `montoMat`, `total`. Fallos irrecuperables derivan a `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Bandeja `/reCoti` (`HU-FIJ-040`)** | Consumidor / UI | Respuesta `200 OK` + Aurora Reader | Al fijarse `visible_en_recoti = FALSE` (`etapa_actual = 4`), el ItemPlan desaparece de la grilla de `/reCoti` para evitar ediciones posteriores. |
| **Validar Cotización Red (`HU-FIJ-042`) / Mayorista (`HU-FIJ-043`)** | Consumidor Downstream | Aurora Reader + Eventos MSK | Recibe el expediente en estado `PDT. VALIDAR` enrutado según `bandeja_validacion_destino`, exponiendo `USUARIO ENVIO` y `FECHA ENVIO` idénticos al usuario EECC remitente. |
| **Consulta Cotización Red (`HU-FIJ-039` / `HU-FIJ-299`)** | Consumidor / Auditoría | `fija.cotizacion_red` + `fija.log_cotizacion_red` + Eventos MSK | Exhibe `PDT. VALIDAR`, `USUARIO COTIZACION` = usuario EECC exacto, `FECHA COTIZACION` = marca temporal del envío (actualizada en cada reenvío tras devolución) y el asiento `ENVIO DE COTIZACION` en `Historial de acciones`. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.proyecto (
    id_proyecto                INTEGER PRIMARY KEY,
    proyecto_desc              VARCHAR(120) NOT NULL,
    flg_mayorista              BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab           INTEGER PRIMARY KEY,
    empresa_colab_desc         VARCHAR(120) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan                   VARCHAR(30) PRIMARY KEY,
    id_proyecto                INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    id_subproyecto             INTEGER NOT NULL,
    id_empresa_colab           INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    jefatura                   VARCHAR(60) NOT NULL,
    region                     VARCHAR(60) NOT NULL,
    id_estado_plan             SMALLINT NOT NULL,               -- 1 = 'Pre Registro'
    estado_plan_desc           VARCHAR(40) NOT NULL DEFAULT 'Pre Registro',
    fecha_creacion             TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    usuario_creacion           VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red          BIGSERIAL PRIMARY KEY,
    itemplan                   VARCHAR(30) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    id_empresa_colab           INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    estado_plan                VARCHAR(30) NOT NULL DEFAULT 'PRE_REGISTRO',
    etapa_actual               SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa_actual IN (1, 2, 3, 4)),
    custodia_actual            VARCHAR(20) NOT NULL DEFAULT 'TDP'
        CHECK (custodia_actual IN ('TDP', 'EECC', 'TDP_VALIDACION')),
    flg_derivado_eecc          BOOLEAN NOT NULL DEFAULT FALSE,
    visible_en_recoti          BOOLEAN NOT NULL DEFAULT TRUE,
    situacion                  VARCHAR(30) NOT NULL DEFAULT 'SIN_EVIDENCIA'
        CHECK (situacion IN ('SIN_EVIDENCIA', 'CON_EVIDENCIA', 'PDT_VALIDAR', 'APROBADO', 'DEVUELTO', 'RECHAZADO')),
    bandeja_validacion_destino VARCHAR(40) NULL
        CHECK (bandeja_validacion_destino IS NULL OR bandeja_validacion_destino IN ('VALIDAR_COTIZACION_RED', 'VALIDAR_COTIZACION_MAYORISTA')),
    monto_mo                   NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat                  NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total                NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    s3_key_evidencia           VARCHAR(512) NULL,
    usuario_envio_validacion   VARCHAR(120) NULL,               -- Propagado a USUARIO ENVIO (Validación)
    usuario_envio_sub          VARCHAR(100) NULL,
    fecha_envio_validacion     TIMESTAMPTZ NULL,                -- Propagado a FECHA ENVIO (Validación)
    usuario_cotizacion_visible VARCHAR(120) NULL,               -- Propagado a USUARIO COTIZACION (Consulta)
    fecha_cotizacion_visible   TIMESTAMPTZ NULL,                -- Propagado a FECHA COTIZACION (Consulta)
    usuario_modificacion       VARCHAR(120) NULL,
    fecha_modificacion         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    version_lock               INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                     BIGSERIAL PRIMARY KEY,
    id_cotizacion_red          BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                   VARCHAR(30) NOT NULL,
    accion                     VARCHAR(40) NOT NULL
        CHECK (accion IN ('ENVIO A EECC', 'ACTUALIZACIÓN DE MONTO', 'COTIZADO', 'ENVIO DE COTIZACION')),
    usuario_actor              VARCHAR(120) NOT NULL,
    tipo_actor                 VARCHAR(10) NOT NULL CHECK (tipo_actor IN ('TDP', 'EECC')),
    comentario                 VARCHAR(500) NOT NULL,
    fecha_accion               TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_eventos (
    id_evento                  UUID PRIMARY KEY,
    aggregate_type             VARCHAR(60) NOT NULL,
    aggregate_id               VARCHAR(40) NOT NULL,
    event_type                 VARCHAR(120) NOT NULL,
    payload_json               JSONB NOT NULL,
    estado_publicacion         VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    fecha_creacion             TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    fecha_publicacion          TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS idx_cot_red_validacion_destino
    ON fija.cotizacion_red (bandeja_validacion_destino, situacion, fecha_envio_validacion DESC);

CREATE INDEX IF NOT EXISTS idx_cot_red_recoti_visible
    ON fija.cotizacion_red (visible_en_recoti, id_empresa_colab, etapa_actual);

CREATE INDEX IF NOT EXISTS idx_log_cotizacion_red_itemplan
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes
    ON fija.outbox_eventos (estado_publicacion, fecha_creacion) WHERE estado_publicacion = 'PENDIENTE';
```

### 8.2 Sentencia Transaccional de Bloqueo, Enrutamiento y Propagación (`RN-COT-05`, `RN-FIJ-001`, `RN-GLO-002`)

```sql
-- 1. Bloqueo pesimista sobre el expediente y resolución de proyecto MAYORISTA
SELECT c.id_cotizacion_red, c.itemplan, c.id_empresa_colab, c.estado_plan,
       c.etapa_actual, c.custodia_actual, c.flg_derivado_eecc, c.situacion,
       c.monto_total, c.s3_key_evidencia, c.version_lock, pr.flg_mayorista
FROM fija.cotizacion_red c
INNER JOIN fija.planobra p ON p.itemplan = c.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
WHERE c.itemplan = :itemplan
FOR UPDATE OF c;

-- 2. Actualización atómica hacia Etapa 4 (PDT. VALIDAR), retiro de /reCoti y propagación exacta de autoría
UPDATE fija.cotizacion_red
SET etapa_actual               = 4,
    situacion                  = 'PDT_VALIDAR',
    custodia_actual            = 'TDP_VALIDACION',
    visible_en_recoti          = FALSE,
    bandeja_validacion_destino = :bandejaDestino,
    usuario_envio_validacion   = :actorNombreCompleto,
    usuario_envio_sub          = :actorSub,
    fecha_envio_validacion     = :ahoraUtc,
    usuario_cotizacion_visible = :actorNombreCompleto,
    fecha_cotizacion_visible   = :ahoraUtc,
    usuario_modificacion       = :actorSub,
    fecha_modificacion         = :ahoraUtc,
    version_lock               = version_lock + 1
WHERE id_cotizacion_red        = :idCotizacionRed
  AND version_lock             = :expectedVersion;

-- 3. Asiento inmutable en bitácora (RN-GLO-002)
INSERT INTO fija.log_cotizacion_red
    (id_cotizacion_red, itemplan, accion, usuario_actor, tipo_actor, comentario, fecha_accion)
VALUES
    (:idCotizacionRed, :itemplan, 'ENVIO DE COTIZACION', :actorNombreCompleto, :actorTipo,
     'Se envio la cotizacion para revision.', :ahoraUtc);
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ PLANOBRA : "clasifica proyecto"
    EMPRESACOLAB ||--o{ PLANOBRA : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "controla cotizacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "registra historial"
    COTIZACION_RED ||--o{ OUTBOX_EVENTOS : "publica eventos"

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
        boolean flg_mayorista
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_empresa_colab FK
        smallint id_estado_plan
        varchar estado_plan_desc
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan UK
        int id_empresa_colab FK
        smallint etapa_actual
        varchar custodia_actual
        boolean visible_en_recoti
        varchar situacion
        varchar bandeja_validacion_destino
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        varchar s3_key_evidencia
        varchar usuario_envio_validacion
        timestamptz fecha_envio_validacion
        varchar usuario_cotizacion_visible
        timestamptz fecha_cotizacion_visible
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
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Angular 18 SPA (/reCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Writer)
    participant MSK as Amazon MSK (Kafka)

    EECC->>UI: Pulsa btnEnviarValidacion en columna ENVIAR (ItemPlan 26-1111313275, CON EVIDENCIA)
    UI-->>EECC: Abre dlgConfirmarEnvioValidacion ("Sí, enviar" / "Cancel")
    alt Usuario cancela
        EECC->>UI: Pulsa btnCancelarEnvioVal ("Cancel")
        UI-->>EECC: Cierra diálogo manteniendo Etapa 3 (CON EVIDENCIA)
    else Usuario confirma envío
        EECC->>UI: Pulsa btnConfirmarEnvioVal ("Sí, enviar")
        UI->>UI: Activa spnEnviandoValidacion y bloquea doble clic
        UI->>GW: POST /api/v1/fija/cotizaciones-red/26-1111313275/enviar-validacion (JWT, X-Correlation-Id)
        GW->>MS: Valida firma JWT, scope write y claims ABAC (custom:eecc_id, custom:segmento)
        alt Otra EECC o sin permisos
            MS-->>GW: 403 Forbidden (MSG-GLO-002)
            GW-->>UI: 403 Forbidden
            UI-->>EECC: Muestra tstNotificacionAlerta (MSG-GLO-002)
        else Autorizado
            MS->>DB: BEGIN TX + SELECT cotizacion_red JOIN proyecto FOR UPDATE
            alt Sin evidencia o TOTAL <= 0.00 o etapa != 3
                DB-->>MS: Precondición incumplida (RN-COT-05)
                MS-->>UI: 409 Conflict (MSG-FIJ-096)
                UI-->>EECC: Muestra tstNotificacionAlerta (MSG-FIJ-096)
            else Etapa 3 válida (CON EVIDENCIA y TOTAL > 0.00)
                MS->>MS: Resuelve bandejaDestino (VALIDAR_COTIZACION_RED o MAYORISTA) y timestamp UTC único
                MS->>DB: UPDATE cotizacion_red (etapa=4, PDT_VALIDAR, visible_en_recoti=FALSE, autoría EECC propagada)
                MS->>DB: INSERT log_cotizacion_red (ENVIO DE COTIZACION: "Se envio la cotizacion para revision.")
                MS->>DB: INSERT outbox_eventos (com.telecom.fija.cotizacion_red.enviada_validacion)
                DB-->>MS: COMMIT OK
                MS-->>UI: 200 OK (MSG-FIJ-098 con código 26-1111313275, retirarDeBandejaRecoti=true)
                UI->>UI: Retira fila de /reCoti vía Angular Signals y muestra tstNotificacionAlerta (MSG-FIJ-098)
                DB--)MSK: Outbox Relay publica com.telecom.fija.cotizacion_red.enviada_validacion
            end
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Seguridad OAuth2 + ABAC (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red")
@RequiredArgsConstructor
public class EnviarCotizacionValidacionController {

    private final EnviarCotizacionValidacionService enviarValidacionService;

    @PostMapping("/{itemplan}/enviar-validacion")
    @PreAuthorize("(hasAuthority('SCOPE_fija:eecc_registro_cotizacion_red:write') "
            + "or hasAuthority('SCOPE_fija:registro_cotizacion_red:write') "
            + "or hasAuthority('SCOPE_fija:admin:soporte')) "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA'")
    public ResponseEntity<EnviarCotizacionValidacionResponse> enviarAValidacion(
            @PathVariable @Pattern(regexp = "^[A-Za-z0-9-]{5,30}$") String itemplan,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @RequestHeader(value = "Idempotency-Key", required = false) String idempotencyKey,
            @AuthenticationPrincipal Jwt jwt) {

        ActorCotizacionContext actor = ActorCotizacionContext.fromJwt(jwt);
        EnviarCotizacionValidacionResponse response =
                enviarValidacionService.enviarAValidacion(itemplan, actor, correlationId, idempotencyKey);
        return ResponseEntity.ok(response);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing estricto en servidor de `custom:eecc_id == cotizacion.id_empresa_colab` para usuarios EECC (previniendo vulnerabilidades IDOR / BOLA) y validación de custodia por etapa; prohibición absoluta de aceptar `usuarioCotizacion`, `fechaCotizacion` o `bandejaDestino` desde el cliente (todos se resuelven determinísticamente en servidor desde el JWT y el maestro de proyectos).
* **Gobierno de API:** Contrato REST versionado `/api/v1/...`, DTOs estrictamente en `camelCase`, timestamps en ISO-8601 UTC, trazabilidad por `X-Correlation-Id`, soporte de `Idempotency-Key` y respuestas de error RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `X-Correlation-Id`, `traceId`, `itemplan`, `actorSub`, `idEmpresaColab`, `bandejaDestino` y resultado (`ENVIADO` / `CONFLICTO` / `DENEGADO`), excluyendo tokens y PII innecesaria.
* **CoE Arquitectura (Genesis):** Concurrencia protegida mediante bloqueo pesimista `SELECT ... FOR UPDATE` + `version_lock` e integración desacoplada vía *Transactional Outbox* hacia Amazon MSK garantizando entrega *at-least-once* a *Validar Cotización Red*, *Validar Cotización Mayorista* y *Consulta Cotización Red*.

---

## 11. Quality Gates Técnicos

- [x] Prueba de seguridad ABAC verificando que una EECC no puede despachar un `itemplan` perteneciente a otra empresa colaboradora (`HTTP 403 Forbidden`, `MSG-GLO-002`).
- [x] Prueba negativa verificando rechazo `HTTP 409 Conflict` (`MSG-FIJ-096`) cuando `situacion != CON_EVIDENCIA`, falta `s3_key_evidencia` o `monto_total <= 0.00`.
- [x] Prueba de propagación exacta de autoría confirmando que `usuario_cotizacion_visible`, `fecha_cotizacion_visible`, `usuario_envio_validacion`, `fecha_envio_validacion` y el asiento `ENVIO DE COTIZACION` comparten exactamente el mismo usuario EECC y timestamp UTC (incluso en reenvíos tras devoluciones).
- [x] Prueba de enrutamiento dual confirmando `VALIDAR_COTIZACION_RED` para proyectos estándar y `VALIDAR_COTIZACION_MAYORISTA` cuando `flg_mayorista = TRUE`.
- [x] Prueba de concurrencia (doble clic simultáneo) asegurando una única transición a Etapa 4 (`200 OK`) y rechazo `409 Conflict` en la petición concurrente sin duplicar bitácora ni eventos Outbox.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
