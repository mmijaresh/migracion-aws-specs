---
id: "HU-FIJ-298"
title: "Especificación Técnica: Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
  - "HU-FIJ-297"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-018"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-298 — Especificación Técnica: Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getBandejaValidCotizacion` (Permiso DB `187`, Padre `230`, controlador `cf_cotizacion/C_bandeja_validacion_cotizacion::confirmarRechazarCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-298.md](HU-FIJ-298.md) | [HU-FIJ-298-funcional.md](HU-FIJ-298-funcional.md)

---

## 1. Alcance General Técnico

Implementar los dos endpoints transaccionales excluyentes de dictamen dentro de `ms-fija-cotizacion` sobre Amazon Aurora PostgreSQL (Writer Endpoint) y la integración síncrona hacia la plataforma externa **Web Smart** (`sisego web`), garantizando:

1. **Seguridad OAuth2 + ABAC SoD Exclusivo TDP (`RN-GLO-001`, `RN-GLO-002` / `SOD-FIJ-001`):** Autorización estricta exigiendo `SCOPE_fija:cotizacion_sisego:validate` (o `SCOPE_fija:admin:soporte`), `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Todo intento con `custom:tipo_actor == "EECC"` se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-792`). La identidad del Gestor TDP (`sub` / `preferred_username`) se toma exclusivamente del JWT verificado (nunca del cuerpo de la solicitud).
2. **Integridad de Estado y Bloqueo de Concurrencia (`RN-FIJ-001`):** Adquisición de bloqueo pesimista a nivel de fila (`SELECT ... FOR UPDATE`) sobre `fija.cotizacion_sisego` verificando `estado == 'PDT CONFIRMACIÓN'`. Si el expediente ya fue dictaminado por otro Gestor TDP o migró de estado, responde `HTTP 409 Conflict` (`ERR-FIJ-409`). Protección adicional contra dobles envíos mediante cabecera `Idempotency-Key`.
3. **Confirmación Atómica con Integración Síncrona hacia Web Smart (`RN-FIJ-002`, `RN-FIJ-013`, `RN-FIJ-018`):** Al confirmar (`POST .../confirmar`), ensambla la trama presupuestal y técnica consolidada (`cotizacion_sisego` + `ficha_tecnica` + `detalle` + metadatos de adjuntos), transmite de forma síncrona hacia **Web Smart** (`sisego web`) con `RestClient`/`WebClient` protegido por Resilience4j (`timeout = 10s`, *Circuit Breaker*). Ante error `4xx`/`5xx` o *timeout* de Web Smart, revierte la transacción local (preservando intacto `PDT CONFIRMACIÓN`), persiste el fallo en bitácora aislada (`REQUIRES_NEW` en `fija.cotizacion_sisego_websmart_log`) y responde HTTP `502 Bad Gateway` / `504 Gateway Timeout` con `MSG-FIJ-795`.
4. **Rechazo Controlado como Rollback a `PDT COTIZACIÓN` (`RN-FIJ-001`, `RN-FIJ-026`):** Al rechazar (`POST .../rechazar`), valida `@NotBlank` y saneamiento de `observacion` (`trim`, longitud `1..1000`, rechazo de texto vacío con HTTP `400` y `MSG-FIJ-794`), actualiza `estado = 'PDT COTIZACIÓN'` y `band_confirmacion = 'Rechazado en Bandeja de Confirmación'` (sin cancelar la obra), inserta auditoría inmutable en `fija.cotizacion_sisego_validacion_log` y emite el evento correspondiente.
5. **Publicación Confiable vía *Transactional Outbox* (Amazon MSK):** Tanto la confirmación exitosa como el rechazo registran el evento CloudEvents v1.0 dentro de la misma transacción ACID en `fija.outbox_eventos` para publicación asíncrona garantizada en `telecom.fija.cotizacion-sisego-validada.v1`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Eclipse Temurin 21 distroless, Virtual Threads habilitados para llamadas síncronas I/O a Web Smart). |
| **API Gateway / Ingress** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2, rate limiting y Security Headers CoE (`HSTS`, `CSP`, `X-Content-Type-Options: nosniff`). |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Writer Endpoint) | Transacciones ACID de escritura con bloqueo `FOR UPDATE` y soporte *Transactional Outbox*. |
| **Integración Externa** | Web Smart (`sisego web`) vía VPC Link / PrivateLink / NAT | Cliente HTTP TLS 1.3 con credenciales M2M en AWS Secrets Manager, `connectTimeout = 3s`, `readTimeout = 10s`, *Circuit Breaker* Resilience4j. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Publicación vía *Outbox Relay* al tópico `telecom.fija.cotizacion-sisego-validada.v1` (DLT: `telecom.fija.cotizacion-sisego-validada.v1.dlt`) bajo **CloudEvents v1.0**. |
| **Observabilidad** | OpenTelemetry + CloudWatch / New Relic | Propagación `X-Correlation-Id` / `traceId` hacia Web Smart y Kafka; métricas Micrometer (`fija.validacion_cotizacion.confirmar.total`, `fija.validacion_cotizacion.rechazar.total`, `fija.validacion_cotizacion.websmart.duracion`, `fija.validacion_cotizacion.websmart.errores.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer Endpoint | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB Writer. |
| **Web Smart Integration** | `GET /actuator/health/webSmart` | Conectividad y estado del *Circuit Breaker* hacia Web Smart (`sisego web`) | `503 Service Unavailable` (degradado en componente) | Alerta P1/P2 a NOC/Integraciones; rechazos locales (`PDT COTIZACIÓN`) siguen operativos mientras las confirmaciones devuelven `MSG-FIJ-795`. |
| **Kafka Outbox / MSK** | `GET /actuator/health/kafka` | Disponibilidad de brokers Amazon MSK y lag de `fija.outbox_eventos` | `503 Service Unavailable` | Retención segura de eventos en tabla `outbox_eventos` y reintento exponencial al recuperar MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OAuth2 / OIDC para validar claims SoD | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza los logs estructurados y errores bajo la premisa `{Servicio}: code--> {code}:message->{message}`, serializados en RFC 7807 (`application/problem+json`) alineado a la taxonomía CoE Gobierno de API (`SEC1001`, `SVC1013`, `SVC0003`, `SVC1006`, `SVC1009`, `SVR1002`, `SVR1000`):

1. **Validación de Sesión OAuth2 y Bloqueo SoD (`SOD-FIJ-001`):**
   * `AuthFilter: code--> MSG-FIJ-791:message->Su sesión ha caducado. Ingrese nuevamente para continuar.` (`HTTP 401`, `exceptionId: SEC1001`).
   * `SodSecurityGuard: code--> MSG-FIJ-792:message->Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.` (`HTTP 403`, `exceptionId: SVC1013`).
2. **Validación de Precondiciones y Concurrencia:**
   * Formato de `codigoCl` (`^CL-\d{4,10}$`): en error retorna `HTTP 400` (`SVC0003`).
   * Cotización inexistente: `ValidacionDictamenService: code--> ERR-FIJ-404:message->No se encontró la cotización solicitada.` (`HTTP 404`, `exceptionId: SVC1006`).
   * Estado actual distinto a `PDT CONFIRMACIÓN`: `ValidacionDictamenService: code--> ERR-FIJ-409:message->La cotización ya fue procesada o no se encuentra en estado PDT CONFIRMACIÓN.` (`HTTP 409`, `exceptionId: SVC1009`).
3. **Confirmación y Envío Síncrono a Web Smart (`RN-FIJ-013`, `RN-FIJ-018`):**
   * Ante fallo de red, timeout o código no exitoso de Web Smart: revierte transacción local, registra auditoría de error en `REQUIRES_NEW` y emite `WebSmartClient: code--> MSG-FIJ-795:message->Error al enviar la cotización a sisego web (Web Smart). La operación no se completó.` (`HTTP 502` o `504`, `exceptionId: SVR1002`).
   * Ante recepción exitosa de Web Smart: persiste `PDT APROBACIÓN`, `Aprobado en Bandeja de Confirmación`, fecha/usuario de envío, log de validación y evento outbox, respondiendo `200 OK` con `messageCode: "MSG-FIJ-796"`.
4. **Rechazo con Observación Obligatoria (`RN-FIJ-026`):**
   * Si `observacion` es nula, vacía o solo espacios: `ValidacionDictamenService: code--> MSG-FIJ-794:message->Debe ingresar una observación obligatoria para rechazar y devolver la cotización a PDT COTIZACIÓN.` (`HTTP 400`, `exceptionId: SVC0003`).
   * Ante texto válido: realiza rollback de estado a `PDT COTIZACIÓN`, actualiza `band_confirmacion = 'Rechazado en Bandeja de Confirmación'`, asienta `cotizacion_sisego_validacion_log` y evento outbox, respondiendo `200 OK` con `messageCode: "MSG-FIJ-797"`.

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope / Política ABAC | Path / Headers / Body | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `POST` | `/api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/confirmar` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` + `segmento=FIJA` | Path `codigoCl` (`^CL-\d{4,10}$`), Headers `Authorization: Bearer <JWT>`, `X-Correlation-Id`, `Idempotency-Key` (UUID) | `200 OK` (`DictamenCotizacionResponse` con `MSG-FIJ-796`) |
| `POST` | `/api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/rechazar` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` + `segmento=FIJA` | Path `codigoCl` (`^CL-\d{4,10}$`), Headers `Authorization`, `X-Correlation-Id`, `Idempotency-Key`, Body JSON `{"observacion": "..."}` (`@NotBlank`, `max=1000`) | `200 OK` (`DictamenCotizacionResponse` con `MSG-FIJ-797`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 409, 502, 500)

### 6.1 Respuesta `200 OK` — Confirmación Exitosa hacia Web Smart (`MSG-FIJ-796`)

```json
{
  "codigoCl": "CL-441180",
  "codigoSisego": "2024-12-383707",
  "estadoAnterior": "PDT CONFIRMACIÓN",
  "estadoActual": "PDT APROBACIÓN",
  "bandConfirmacion": "Aprobado en Bandeja de Confirmación",
  "fechaEnvioCotizacion": "2026-12-21T17:15:30Z",
  "usuarioEnvioCotizacion": "gestor.sisegos.tdp",
  "webSmartReferenciaId": "WS-20261221-984512",
  "observacion": null,
  "messageCode": "MSG-FIJ-796",
  "message": "Cotización confirmada y enviada exitosamente a sisego web."
}
```

### 6.2 Request y Respuesta `200 OK` — Rechazo Exitoso como Rollback (`MSG-FIJ-797`)

**Request (`POST /api/v1/fija/cotizaciones-sisego/validacion/CL-441180/rechazar`):**

```json
{
  "observacion": "Ajustar metrado de tendido aéreo y adjuntar archivo KMZ actualizado."
}
```

**Response (`200 OK`):**

```json
{
  "codigoCl": "CL-441180",
  "codigoSisego": "2024-12-383707",
  "estadoAnterior": "PDT CONFIRMACIÓN",
  "estadoActual": "PDT COTIZACIÓN",
  "bandConfirmacion": "Rechazado en Bandeja de Confirmación",
  "fechaEnvioCotizacion": null,
  "usuarioEnvioCotizacion": null,
  "webSmartReferenciaId": null,
  "usuarioDictamen": "gestor.sisegos.tdp",
  "fechaDictamen": "2026-12-21T17:18:10Z",
  "observacion": "Ajustar metrado de tendido aéreo y adjuntar archivo KMZ actualizado.",
  "messageCode": "MSG-FIJ-797",
  "message": "Cotización rechazada: el registro retornó al estado PDT COTIZACIÓN con la observación registrada."
}
```

### 6.3 Respuesta `400 Bad Request` — Observación Vacía en Rechazo (`MSG-FIJ-794`)

```json
{
  "type": "https://api.integratel.pe/errors/validation-error",
  "title": "Observación obligatoria requerida",
  "status": 400,
  "detail": "Debe ingresar una observación obligatoria para rechazar y devolver la cotización a PDT COTIZACIÓN.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion/CL-441180/rechazar",
  "exceptionId": "SVC0003",
  "code": "MSG-FIJ-794",
  "timestamp": "2026-12-21T17:18:10Z"
}
```

### 6.4 Respuesta `401 Unauthorized` y `403 Forbidden` (`MSG-FIJ-791` / `MSG-FIJ-792`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-sod",
  "title": "Acceso Denegado (SOD-FIJ-001)",
  "status": 403,
  "detail": "Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.",
  "exceptionId": "SVC1013",
  "code": "MSG-FIJ-792",
  "timestamp": "2026-12-21T17:18:10Z"
}
```

### 6.5 Respuesta `409 Conflict` — Estado No Elegible / Dictamen Concurrente

```json
{
  "type": "https://api.integratel.pe/errors/invalid-state-transition",
  "title": "Conflicto de estado operativo",
  "status": 409,
  "detail": "La cotización CL-441180 ya fue procesada y no se encuentra en estado PDT CONFIRMACIÓN.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion/CL-441180/confirmar",
  "exceptionId": "SVC1009",
  "code": "ERR-FIJ-409",
  "timestamp": "2026-12-21T17:18:10Z"
}
```

### 6.6 Respuesta `502 Bad Gateway` — Fallo de Comunicación con Web Smart con Rollback (`MSG-FIJ-795`)

```json
{
  "type": "https://api.integratel.pe/errors/external-gateway-error",
  "title": "Fallo de integración con Web Smart",
  "status": 502,
  "detail": "Error al enviar la cotización a sisego web (Web Smart). La operación no se completó.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion/CL-441180/confirmar",
  "exceptionId": "SVR1002",
  "code": "MSG-FIJ-795",
  "timestamp": "2026-12-21T17:18:15Z"
}
```

### 6.7 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible completar el dictamen en este momento.",
  "exceptionId": "SVR1000",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T17:18:15Z"
}
```

---

## 7. Matriz de Sincronización Web Smart, Kafka y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **`ms-fija-cotizacion` → Web Smart (`sisego web`)** | Salida síncrona | HTTPS POST TLS 1.3 (Resilience4j `timeout=10s`) | Envía trama consolidada de cotización (`codigoCl`, `codigoSisego`, costos, metrados y ficha técnica). Solo tras `200 OK` se confirma la transacción local; en fallo se ejecuta rollback preservando `PDT CONFIRMACIÓN` (`RN-FIJ-018`). |
| **`ms-fija-cotizacion` → Aurora PostgreSQL (Writer)** | Escritura ACID | `@Transactional` + `FOR UPDATE` | Actualiza `fija.cotizacion_sisego`, inserta trazabilidad inmutable en `fija.cotizacion_sisego_validacion_log` e inserta evento en `fija.outbox_eventos`. Fallos Web Smart se auditan en `fija.cotizacion_sisego_websmart_log` (`REQUIRES_NEW`). |
| **Aurora Outbox → Amazon MSK (Kafka)** | Publicación asíncrona | Tópico `telecom.fija.cotizacion-sisego-validada.v1` (CloudEvents v1.0) | Notifica a consumidores downstream (`HU-FIJ-033` proyección seguimiento, analítica/tableros, notificaciones EECC ante rechazo). Errores persistentes derivan a `telecom.fija.cotizacion-sisego-validada.v1.dlt`. |
| **Angular 18 SPA (`CONFIRMAR COTIZACIÓN`)** | Actualización reactiva | Signals + remoción de fila en grilla `HU-FIJ-037` | Tras `200 OK`, abre `mdlResultadoDictamen` (`MSG-FIJ-796`/`MSG-FIJ-797`) y remueve el código `CL` de la vista sin reiniciar filtros ni paginación. |

### 7.1 Contrato de Evento Kafka (CloudEvents v1.0 — `telecom.fija.cotizacion-sisego-validada.v1`)

```json
{
  "specversion": "1.0",
  "id": "b61a4470-8d91-4d2b-b3d1-98a4a6e310c4",
  "source": "/ms-fija-cotizacion/validacion",
  "type": "com.telecom.fija.cotizacion.sisego.confirmada",
  "subject": "CL-441180",
  "time": "2026-12-21T17:15:30Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoCl": "CL-441180",
    "codigoSisego": "2024-12-383707",
    "accion": "APROBADO",
    "estadoAnterior": "PDT CONFIRMACIÓN",
    "estadoActual": "PDT APROBACIÓN",
    "bandConfirmacion": "Aprobado en Bandeja de Confirmación",
    "usuarioGestorTdp": "gestor.sisegos.tdp",
    "fechaAccion": "2026-12-21T17:15:30Z",
    "webSmartReferenciaId": "WS-20261221-984512",
    "observacion": null
  }
}
```

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway Migration)

```sql
-- Columnas de control de confirmación y concurrencia optimista en fija.cotizacion_sisego
ALTER TABLE fija.cotizacion_sisego
    ADD COLUMN IF NOT EXISTS band_confirmacion VARCHAR(60) NULL,
    ADD COLUMN IF NOT EXISTS fecha_envio_cotizacion TIMESTAMP WITH TIME ZONE NULL,
    ADD COLUMN IF NOT EXISTS usuario_envio_cotizacion VARCHAR(100) NULL,
    ADD COLUMN IF NOT EXISTS websmart_referencia_id VARCHAR(80) NULL,
    ADD COLUMN IF NOT EXISTS version BIGINT NOT NULL DEFAULT 0;

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_validacion_log (
    id_log                   BIGSERIAL PRIMARY KEY,
    id_cotizacion            BIGINT NOT NULL REFERENCES fija.cotizacion_sisego(id_cotizacion),
    accion                   VARCHAR(30) NOT NULL
        CHECK (accion IN ('APROBADO', 'RECHAZADO')),
    estado_anterior          VARCHAR(30) NOT NULL,
    estado_nuevo             VARCHAR(30) NOT NULL,
    usuario_gestor           VARCHAR(100) NOT NULL,
    fecha_accion             TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    observacion              TEXT NULL,
    correlation_id           VARCHAR(64) NOT NULL,
    CONSTRAINT chk_obs_obligatoria_rechazo
        CHECK (accion <> 'RECHAZADO' OR (observacion IS NOT NULL AND LENGTH(TRIM(observacion)) > 0))
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_websmart_log (
    id_envio                 BIGSERIAL PRIMARY KEY,
    id_cotizacion            BIGINT NOT NULL REFERENCES fija.cotizacion_sisego(id_cotizacion),
    codigo_cl                VARCHAR(20) NOT NULL,
    correlation_id           VARCHAR(64) NOT NULL,
    idempotency_key          VARCHAR(64) NULL,
    estado_envio             VARCHAR(20) NOT NULL
        CHECK (estado_envio IN ('EXITOSO', 'ERROR_HTTP', 'TIMEOUT')),
    http_status              INTEGER NULL,
    referencia_externa       VARCHAR(80) NULL,
    detalle_error            TEXT NULL,
    usuario_gestor           VARCHAR(100) NOT NULL,
    fecha_intento            TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_eventos (
    id_evento                UUID PRIMARY KEY,
    aggregate_type           VARCHAR(60) NOT NULL,
    aggregate_id             VARCHAR(40) NOT NULL,
    event_type               VARCHAR(120) NOT NULL,
    topic                    VARCHAR(120) NOT NULL,
    payload                  JSONB NOT NULL,
    estado_publicacion       VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE'
        CHECK (estado_publicacion IN ('PENDIENTE', 'PUBLICADO', 'FALLIDO')),
    fecha_creacion           TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    fecha_publicacion        TIMESTAMP WITH TIME ZONE NULL
);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_valid_log_cot
    ON fija.cotizacion_sisego_validacion_log (id_cotizacion, fecha_accion DESC);

CREATE INDEX IF NOT EXISTS idx_websmart_log_cl_fecha
    ON fija.cotizacion_sisego_websmart_log (codigo_cl, fecha_intento DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes
    ON fija.outbox_eventos (fecha_creacion ASC)
    WHERE estado_publicacion = 'PENDIENTE';
```

### 8.2 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_VALIDACION_LOG : "registra dictamenes inmutables"
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_WEBSMART_LOG : "audita envios a Web Smart"
    COTIZACION_SISEGO ||--o{ OUTBOX_EVENTOS : "emite eventos CloudEvents"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        varchar estado
        varchar band_confirmacion
        timestamptz fecha_envio_cotizacion
        varchar usuario_envio_cotizacion
        varchar websmart_referencia_id
        bigint version
    }

    COTIZACION_SISEGO_VALIDACION_LOG {
        bigint id_log PK
        bigint id_cotizacion FK
        varchar accion
        varchar estado_anterior
        varchar estado_nuevo
        varchar usuario_gestor
        timestamptz fecha_accion
        text observacion
        varchar correlation_id
    }

    COTIZACION_SISEGO_WEBSMART_LOG {
        bigint id_envio PK
        bigint id_cotizacion FK
        varchar codigo_cl
        varchar correlation_id
        varchar estado_envio
        int http_status
        varchar referencia_externa
        text detalle_error
        varchar usuario_gestor
        timestamptz fecha_intento
    }

    OUTBOX_EVENTOS {
        uuid id_evento PK
        varchar aggregate_type
        varchar aggregate_id
        varchar event_type
        varchar topic
        jsonb payload
        varchar estado_publicacion
        timestamptz fecha_creacion
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular 18 SPA (/getBandejaValidCotizacion)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Writer)
    participant WS as Plataforma Externa Web Smart
    participant MSK as Amazon MSK (Kafka)

    alt A. Confirmar / Aprobar (Envío Síncrono a Web Smart)
        Gestor->>UI: Clic en btnConfirmarAprobar -> Modal "¿Está seguro?" -> Pulsa Aceptar
        UI->>UI: Activa spnProcesandoDictamen y bloquea botones
        UI->>GW: POST /api/v1/fija/cotizaciones-sisego/validacion/CL-441180/confirmar (JWT + Idempotency-Key)
        GW->>MS: Valida JWT, Scope validate y claims ABAC (tipo_actor == TDP)
        MS->>DB: BEGIN + SELECT ... FOR UPDATE WHERE codigo_cl = 'CL-441180'
        alt Estado != PDT CONFIRMACIÓN
            MS-->>UI: 409 Conflict (ERR-FIJ-409)
        else Estado == PDT CONFIRMACIÓN
            MS->>WS: POST trama cotización consolidada (timeout 10s + X-Correlation-Id)
            alt Web Smart responde Error / Timeout
                WS-->>MS: 5xx / Timeout
                MS->>DB: INSERT cotizacion_sisego_websmart_log (REQUIRES_NEW) + ROLLBACK transacción principal
                MS-->>UI: 502 Bad Gateway (MSG-FIJ-795)
                UI-->>Gestor: Muestra tstNotificacionAlerta (MSG-FIJ-795) y mantiene fila en PDT CONFIRMACIÓN
            else Web Smart confirma 200 OK
                WS-->>MS: 200 OK (webSmartReferenciaId)
                MS->>DB: UPDATE estado='PDT APROBACIÓN', band_confirmacion='Aprobado...', fecha/usuario + INSERT log + INSERT outbox + COMMIT
                MS-->>UI: 200 OK (MSG-FIJ-796)
                UI-->>Gestor: Abre mdlResultadoDictamen (MSG-FIJ-796 + OK) y remueve fila de la grilla
                MS->>MSK: Publica evento confirmada (telecom.fija.cotizacion-sisego-validada.v1)
            end
        end
    else B. Rechazar (Rollback a PDT COTIZACIÓN con Observación Obligatoria)
        Gestor->>UI: Clic en btnRechazar -> Ingresa Observación -> Pulsa Aceptar
        UI->>UI: Valida txtObservacionRechazo no vacío (si vacío -> MSG-FIJ-794)
        UI->>GW: POST /api/v1/fija/cotizaciones-sisego/validacion/CL-441180/rechazar (JWT + observacion)
        GW->>MS: Valida JWT, Scope validate y SoD TDP (SOD-FIJ-001)
        MS->>DB: BEGIN + SELECT ... FOR UPDATE (valida PDT CONFIRMACIÓN)
        MS->>DB: UPDATE estado='PDT COTIZACIÓN', band_confirmacion='Rechazado...' + INSERT validacion_log (observacion) + INSERT outbox + COMMIT
        MS-->>UI: 200 OK (MSG-FIJ-797)
        UI-->>Gestor: Abre mdlResultadoDictamen (MSG-FIJ-797 + OK) y remueve fila de CONFIRMAR COTIZACIÓN
        MS->>MSK: Publica evento rechazada (telecom.fija.cotizacion-sisego-validada.v1)
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST y Servicio Transaccional con Atomicidad Web Smart (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-sisego/validacion")
@RequiredArgsConstructor
@Validated
public class ValidacionDictamenController {

    private final ValidacionDictamenService dictamenService;

    @PostMapping("/{codigoCl}/confirmar")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<DictamenCotizacionResponse> confirmar(
            @PathVariable @Pattern(regexp = "^CL-\\d{4,10}$") String codigoCl,
            @RequestHeader(value = "Idempotency-Key", required = false) String idempotencyKey,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @AuthenticationPrincipal Jwt jwt) {

        String usuarioTdp = jwt.getSubject();
        return ResponseEntity.ok(
                dictamenService.confirmarYEnviarWebSmart(codigoCl, usuarioTdp, idempotencyKey, correlationId));
    }

    @PostMapping("/{codigoCl}/rechazar")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<DictamenCotizacionResponse> rechazar(
            @PathVariable @Pattern(regexp = "^CL-\\d{4,10}$") String codigoCl,
            @Valid @RequestBody RechazarCotizacionRequest request,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @AuthenticationPrincipal Jwt jwt) {

        String usuarioTdp = jwt.getSubject();
        return ResponseEntity.ok(
                dictamenService.rechazarConRollback(codigoCl, request.observacion().trim(), usuarioTdp, correlationId));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE

* **CoE Seguridad / OWASP API Top 10:** Doble barrera SoD (`SOD-FIJ-001`) en Angular (`*hasPermission`) y Spring Security (`@PreAuthorize` + claims `custom:tipo_actor == 'TDP'` y `custom:segmento == 'FIJA'`); identidad del aprobador extraída exclusivamente de `Jwt.getSubject()`; sanitización de `observacion` previniendo XSS al renderizarse en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`); credenciales M2M hacia Web Smart gestionadas en AWS Secrets Manager con rotación periódica.
* **CoE Integración / Resiliencia:** Aislamiento de fallos de Web Smart mediante Resilience4j (`TimeLimiter = 10s`, `CircuitBreaker`), bitácora forense en transacción independiente `REQUIRES_NEW` y restricción SQL `CHECK` en `cotizacion_sisego_validacion_log` que garantiza observación no vacía a nivel de motor de base de datos.
* **Gobierno de API:** Contratos REST versionados `/api/v1/...`, DTOs estrictamente `camelCase`, soporte a `Idempotency-Key` y respuestas de error homogéneas en RFC 7807 con taxonomía CoE (`SEC1001`, `SVC1013`, `SVC0003`, `SVC1006`, `SVC1009`, `SVR1002`, `SVR1000`).
* **CoE Observabilidad:** Trazabilidad distribuida OpenTelemetry (`X-Correlation-Id` propagado a Web Smart y encabezados CloudEvents Kafka), métricas Golden Signals y logs JSON estructurados con `traceId`, `codigoCl`, `accion`, `usuarioGestor`, `webSmartStatus` y `durationMs`, sin exponer secretos ni tokens.

---

## 11. Quality Gates Técnicos

- [x] Transacciones de confirmación y rechazo ejecutadas sobre Aurora PostgreSQL Writer con bloqueo `FOR UPDATE` validando `estado == 'PDT CONFIRMACIÓN'` (HTTP `409` en concurrencia).
- [x] Prueba de integración (WireMock) verificando que ante HTTP `500` o *timeout* de Web Smart se ejecuta rollback completo manteniendo `PDT CONFIRMACIÓN`, se registra `cotizacion_sisego_websmart_log` y se devuelve HTTP `502`/`504` con `MSG-FIJ-795`.
- [x] Prueba de seguridad SoD (`SOD-FIJ-001`) verificando que cualquier token con `custom:tipo_actor == "EECC"` recibe HTTP `403 Forbidden` (`MSG-FIJ-792`) en `/confirmar` y `/rechazar`.
- [x] Prueba de rechazo validando bloqueo HTTP `400` (`MSG-FIJ-794`) con `observacion` vacía/espacios, transición a `PDT COTIZACIÓN`, persistencia de log y publicación CloudEvents v1.0 en `fija.outbox_eventos`.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
