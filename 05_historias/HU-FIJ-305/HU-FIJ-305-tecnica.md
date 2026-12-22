---
id: "HU-FIJ-305"
title: "Especificación Técnica: Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO"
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
  - "RN-FIJ-002"
  - "RN-VAL-02"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-305 — Especificación Técnica: Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/validarCotizacion` (`accion = 1`, Permiso DB `115`, Padre `230`, controlador `controllers/cf_cotizacion/C_validar_cotizacion.php::validarCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-305.md](HU-FIJ-305.md) | [HU-FIJ-305-funcional.md](HU-FIJ-305-funcional.md)

---

## 1. Alcance General Técnico

Implementar la operación transaccional atómica de **aprobación irreversible de cotización**, **validación presupuestal CAPEX/OPEX para la fase actual** y **generación automática de Solicitud de Creación de Orden de Compra (`CREACION OC`) exclusivamente por `MONTO MO`** en el microservicio `ms-fija-cotizacion`, cumpliendo estrictamente:

1. **Seguridad Exclusiva TDP con Scope de Escritura (`RN-GLO-001`):** El endpoint `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/aprobar` valida mediante Spring Security (`@PreAuthorize`) y guard ABAC que el JWT porte `SCOPE_fija:validar_cotizacion_red:write`, `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Toda invocación de cuentas EECC o de perfiles TDP de solo lectura (`SEGOPE_SOD_ANALISTA`) se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Transacción ACID con Bloqueo Pesimista e Idempotencia Financiera:** Ejecuta bajo `@Transactional` contra Amazon Aurora PostgreSQL Writer adquiriendo bloqueo de fila (`SELECT ... FOR UPDATE`) sobre `fija.cotizacion_red` y sobre el registro presupuestal correspondiente (`fija.bolsa_pep` o `fija.cuenta_opex_pex`) para eliminar condiciones de carrera (*race conditions*), doble descuento presupuestal y doble emisión de OC. Soporta cabecera opcional `Idempotency-Key`.
3. **Precondiciones de Negocio y Bifurcación Presupuestal CAPEX vs. OPEX (`RN-FIJ-001`, `RN-FIJ-002`):**
   * Valida formato de `itemplan`, pertenencia a bandeja activa (`situacion = 'PENDIENTE DE APROBACIÓN'`, `flg_mayorista = FALSE`), `monto_mo > 0.00` (`MSG-FIJ-843`) y ausencia de solicitud `CREACION OC` previa (`MSG-FIJ-844`).
   * **Rama CAPEX (`flg_opex = 1` / `CAPEX`):** Consulta configuración vigente (`id_proyecto`, `id_subproyecto`, `fase_actual`, `id_estacion`, `tipo_presupuesto = 'MO'`) en `fija.config_presupuesto_capex_pep` + `fija.bolsa_pep`. Si no existe PEP configurada retorna `409 Conflict` (`MSG-FIJ-847`); si `monto_disponible < monto_mo` retorna `409 Conflict` (`MSG-FIJ-846`).
   * **Rama OPEX (`flg_opex = 2` / `OPEX`):** Consulta línea activa (`id_proyecto`, `id_subproyecto`, `ceco`, `cuenta_contable`, `area_funcional`, `linea_opex`, `fase_actual`, `id_estacion`, `tipo_presupuesto = 'MO'`) en `fija.cuenta_opex_pex`. Si no existe configuración o `monto_disponible < monto_mo` retorna `409 Conflict` (`MSG-FIJ-846`: `"Cuenta OPEX sin MONTO DISPONIBLE"`).
4. **Invariante Financiera de Exclusividad `MONTO MO` (`RN-VAL-02`):** La solicitud generada en `fija.solicitud_orden_compra` (`tipo_solicitud = 'CREACION OC'`, `estado = 'PENDIENTE'`) establece obligatoriamente `costo_solicitud = cotizacion.monto_mo`, excluyendo totalmente `monto_mat` tanto en la capa de dominio Java como mediante restricción `CHECK` y auditoría de consistencia.
5. **Auditoría Inmutable y Patrón *Transactional Outbox* (`RN-GLO-002`):** Persiste `APROBACIÓN DE COTIZACIÓN` en `fija.log_cotizacion_red` preservando intactos `usuario_envio_eecc` y `fecha_envio_eecc`, actualiza `fija.cotizacion_red` y `fija.planobra`, y registra eventos CloudEvents v1.0 en `fija.outbox_eventos` para publicación confiable hacia Amazon MSK (Kafka) y SAP ERP / GETEC / ROBOTOC.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS, Spring Boot 3.3+, HPA por CPU/latencia $p95$, shutdown graceful para completar transacciones en vuelo). |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), propagación de `X-Correlation-Id` e `Idempotency-Key`, rate limiting por usuario. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Writer Endpoint) | Transacción ACID con `SELECT ... FOR UPDATE`, secuencias correlativas mensuales para `codigo_solicitud` (`YYYY-MM-NNNNN`), migraciones versionadas con Flyway 10.x. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Publicación vía *Transactional Outbox* (`fija.outbox_eventos`) de dos eventos CloudEvents v1.0 particionados por `itemplan`: `com.telecom.fija.cotizacion_red.aprobada` → tópico `telecom.fija.cotizacion-red.aprobada.v1` y `com.telecom.fija.solicitud_oc.creada` → tópico `telecom.fija.solicitud-oc.creada.v1`. Tópico DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Integración SAP / GETEC** | Consumidor Asíncrono (`ms-fija-sap-oc-bridge`) | Consume `telecom.fija.solicitud-oc.creada.v1` para encolar la solicitud `CREACION OC` hacia GETEC / ROBOTOC / SAP ERP (conforme a `RN-GLO-004`). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas (`traceId`), métricas `fija.validar_cotizacion.aprobacion.duracion`, `fija.validar_cotizacion.aprobacion.resultado.total` (etiquetada por `modalidad=CAPEX|OPEX` y `outcome=OK|MSG-FIJ-846|MSG-FIJ-847`) y logs JSON estructurados. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness (Aurora Writer)** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB para evitar transacciones fallidas. |
| **Broker (Amazon MSK)** | `GET /actuator/health/kafka` | Disponibilidad de brokers MSK y Outbox Relay | `200 OK` (DEGRADED en Outbox) / `503` si falla DB | Los eventos de aprobación y solicitud OC permanecen durables en `fija.outbox_eventos` hasta reconexión de MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza todas las trazas y respuestas de error bajo `{Servicio}: code--> {code}:message->{message}` encapsulado en RFC 7807 (`application/problem+json`):

1. **Validación de Seguridad OAuth2 y ABAC Exclusivo TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha expirado, ingrese nuevamente!!` (`HTTP 401 Unauthorized`)
   * `TdpWriteSecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.` (`HTTP 403 Forbidden`)
2. **Validación de Formato, Existencia y Precondiciones (`RN-FIJ-001`, `RN-VAL-02`):**
   * Formato inválido de `itemplan` (`^[0-9]{2}-[0-9]{6,15}$`): `AprobacionCotizacionController: code--> ERR-FIJ-400:message->El parámetro itemplan no cumple el formato corporativo.` (`HTTP 400 Bad Request`).
   * Expediente inexistente: `AprobacionCotizacionService: code--> ERR-FIJ-404:message->No se encontró la cotización para el ItemPlan indicado.` (`HTTP 404 Not Found`).
   * `MONTO MO <= 0`: `AprobacionCotizacionService: code--> MSG-FIJ-843:message->El monto de la Mano de Obra no puede Ser 0.` (`HTTP 409 Conflict`).
   * Solicitud OC ya existente: `AprobacionCotizacionService: code--> MSG-FIJ-844:message->El ItemPlan ya cuenta con una solicitud de creación de OC.` (`HTTP 409 Conflict`).
   * Expediente fuera de bandeja o proyecto `MAYORISTA`: `AprobacionCotizacionService: code--> ERR-FIJ-409:message->El ItemPlan no se encuentra pendiente de validación en Validar Cotización Red.` (`HTTP 409 Conflict`).
3. **Validación Presupuestal CAPEX / OPEX en Fase Actual (`RN-FIJ-002`):**
   * CAPEX sin PEP configurada: `PresupuestoValidatorService: code--> MSG-FIJ-847:message->No se encontró una pep configurada, verificar.` (`HTTP 409 Conflict`, `title: "No se pudo aprobar la cotizacion!"`).
   * CAPEX sin saldo disponible: `PresupuestoValidatorService: code--> MSG-FIJ-846:message->No tiene presupuesto, verificar.` (`HTTP 409 Conflict`, `title: "No se pudo aprobar la cotizacion!"`).
   * OPEX sin saldo o sin cuenta activa: `PresupuestoValidatorService: code--> MSG-FIJ-846:message->Cuenta OPEX sin MONTO DISPONIBLE` (`HTTP 409 Conflict`, `title: "No se pudo aprobar la cotizacion!"`).
4. **Aprobación Exitosa y Error Interno Controlado:**
   * Éxito: `AprobacionCotizacionService: code--> MSG-FIJ-848:message->Operación Exitosa: Cotización del ItemPlan {itemplan} aprobada. Solicitud CREACION OC {codigoSolicitudOc} generada por MONTO MO {montoMo}.` (`HTTP 200 OK`).
   * Fallo interno: `AprobacionCotizacionService: code--> ERR-FIJ-500:message->No fue posible procesar la aprobación de la cotización en este momento.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Path / Headers / Body | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `POST` | `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/aprobar` | `fija:validar_cotizacion_red:write` | Path: `itemplan` (`String`, `^[0-9]{2}-[0-9]{6,15}$`) \| Headers: `Authorization: Bearer <JWT>`, `X-Correlation-Id`, `Idempotency-Key` (opcional) \| Body JSON: `{ "confirmacionIrreversible": true }` | `200 OK` (`AprobarCotizacionResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Request `POST /api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar`

```json
{
  "confirmacionIrreversible": true
}
```

### 6.2 Respuesta `200 OK` — Aprobación Exitosa CAPEX (Caso Real Corroborado `26-9995679546`)

```json
{
  "itemplan": "26-9995679546",
  "estadoCotizacion": "APROBADO",
  "estadoPlanDestino": "PDT. OC",
  "modalidadPresupuestal": "CAPEX",
  "solicitudOc": {
    "codigoSolicitud": "2026-12-02141",
    "tipoSolicitud": "CREACION OC",
    "estado": "PENDIENTE",
    "costoMontoMo": 55.20,
    "montoMatExcluido": 13895.59,
    "pep1": "P-0055-26-2011-00006",
    "cuentaOpex": null,
    "fechaRegistro": "2026-12-21T14:45:22Z"
  },
  "auditoria": {
    "usuarioEnvioEecc": "CGUTIERREZ4",
    "fechaEnvioEecc": "2026-12-19",
    "usuarioApruebaTdp": "gestor_tdp_01",
    "fechaAprobacion": "2026-12-21T14:45:22Z"
  },
  "messageCode": "MSG-FIJ-848",
  "title": "Operación Exitosa",
  "message": "Cotización del ItemPlan 26-9995679546 aprobada correctamente. Se generó la solicitud CREACION OC 2026-12-02141 por MONTO MO S/ 55.20."
}
```

### 6.3 Respuesta `400 Bad Request` — Parámetro o Confirmación Inválida (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-request",
  "title": "Solicitud inválida",
  "status": 400,
  "detail": "El campo 'confirmacionIrreversible' debe ser true y 'itemplan' debe cumplir el formato corporativo.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

### 6.4 Respuesta `401 Unauthorized` — Sesión Expirada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha expirado, ingrese nuevamente!!",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "MSG-FIJ-841",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

### 6.5 Respuesta `403 Forbidden` — Bloqueo a Perfil EECC o Sin Scope `write` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "MSG-FIJ-842",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

### 6.6 Respuesta `404 Not Found` — Cotización Inexistente (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/not-found",
  "title": "Cotización no encontrada",
  "status": 404,
  "detail": "No existe una cotización registrada para el ItemPlan indicado.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-0000000000/aprobar",
  "code": "ERR-FIJ-404",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

### 6.7 Respuestas `409 Conflict` — Bloqueos Presupuestales y de Regla de Negocio (RFC 7807)

Bloqueo CAPEX sin PEP configurada (`MSG-FIJ-847`):

```json
{
  "type": "https://api.integratel.pe/errors/budget-pep-not-configured",
  "title": "No se pudo aprobar la cotizacion!",
  "status": 409,
  "detail": "No se encontró una pep configurada, verificar.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/25-1112420249/aprobar",
  "code": "MSG-FIJ-847",
  "modalidadPresupuestal": "CAPEX",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

Bloqueo OPEX sin monto disponible (`MSG-FIJ-846`):

```json
{
  "type": "https://api.integratel.pe/errors/budget-insufficient-opex",
  "title": "No se pudo aprobar la cotizacion!",
  "status": 409,
  "detail": "Cuenta OPEX sin MONTO DISPONIBLE",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "MSG-FIJ-846",
  "modalidadPresupuestal": "OPEX",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

Bloqueos por `MONTO MO = 0` (`MSG-FIJ-843`) o OC duplicada (`MSG-FIJ-844`):

```json
{
  "type": "https://api.integratel.pe/errors/business-rule-violation",
  "title": "Validación de cotización rechazada",
  "status": 409,
  "detail": "El monto de la Mano de Obra no puede Ser 0.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "MSG-FIJ-843",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

### 6.8 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la aprobación de la cotización en este momento.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T14:45:22Z"
}
```

---

## 7. Matriz de Sincronización SAP, Kafka y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Angular 18 SPA → `ms-fija-cotizacion`** | Entrada síncrona | `POST /aprobar` con JWT + `Idempotency-Key` | Ejecuta validación atómica; ante `200 OK` muestra `dlgOperacionExitosa` (TO-BE) y remueve la fila de la señal reactiva de la grilla. |
| **`ms-fija-cotizacion` → Aurora PostgreSQL Writer** | Persistencia ACID | `@Transactional` + `FOR UPDATE` sobre `cotizacion_red` y bolsa `bolsa_pep` / `cuenta_opex_pex` | Descuenta `monto_mo` del saldo disponible, inserta `solicitud_orden_compra` (`costo_solicitud = monto_mo`), actualiza `cotizacion_red` (`APROBADO`), actualiza `planobra`, inserta `log_cotizacion_red` (preservando autoría EECC) y registra `outbox_eventos`. |
| **Aurora Outbox → Amazon MSK (Kafka)** | Publicación asíncrona | Outbox Relay → `telecom.fija.cotizacion-red.aprobada.v1` y `telecom.fija.solicitud-oc.creada.v1` | Emite eventos CloudEvents v1.0 garantizando entrega *at-least-once*; fallos reiterados derivan al DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Amazon MSK → Consulta Cotización Red / `ms-fija-sap-oc-bridge`** | Consumo downstream | Consumidores idempotentes por `itemplan` / `codigoSolicitud` | Actualiza proyección de `Consulta Cotización Red` (`APROBADO`) y encola `CREACION OC` hacia GETEC / SAP ERP / ROBOTOC (`RN-GLO-004`). |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.config_presupuesto_capex_pep (
    id_config_capex          BIGSERIAL PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    id_subproyecto           INTEGER NOT NULL,
    fase_anio                SMALLINT NOT NULL,
    id_estacion              SMALLINT NOT NULL,
    tipo_presupuesto         VARCHAR(10) NOT NULL CHECK (tipo_presupuesto IN ('MO', 'MAT')),
    pep1                     VARCHAR(40) NOT NULL,
    flg_activo               BOOLEAN NOT NULL DEFAULT TRUE,
    UNIQUE (id_proyecto, id_subproyecto, fase_anio, id_estacion, tipo_presupuesto, pep1)
);

CREATE TABLE IF NOT EXISTS fija.bolsa_pep (
    pep1                     VARCHAR(40) PRIMARY KEY,
    fase_anio                SMALLINT NOT NULL,
    monto_inicial            NUMERIC(14,2) NOT NULL CHECK (monto_inicial >= 0),
    monto_disponible         NUMERIC(14,2) NOT NULL CHECK (monto_disponible >= 0),
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.cuenta_opex_pex (
    id_cuenta_opex           BIGSERIAL PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    id_subproyecto           INTEGER NOT NULL,
    ceco                     VARCHAR(30) NOT NULL,
    cuenta_contable          VARCHAR(30) NOT NULL,
    area_funcional           VARCHAR(30) NOT NULL,
    linea_opex               VARCHAR(60) NOT NULL,
    fase_anio                SMALLINT NOT NULL,
    id_estacion              SMALLINT NOT NULL,
    tipo_presupuesto         VARCHAR(10) NOT NULL CHECK (tipo_presupuesto IN ('MO', 'MAT')),
    monto_inicial            NUMERIC(14,2) NOT NULL CHECK (monto_inicial >= 0),
    monto_disponible         NUMERIC(14,2) NOT NULL CHECK (monto_disponible >= 0),
    flg_activo               BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.solicitud_orden_compra (
    id_solicitud_oc          BIGSERIAL PRIMARY KEY,
    codigo_solicitud         VARCHAR(30) NOT NULL UNIQUE,    -- Ej: 2026-12-02141
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    tipo_solicitud           VARCHAR(30) NOT NULL
        CHECK (tipo_solicitud IN ('CREACION OC', 'EDICION OC', 'ANULACION OC', 'CERTIFICACION OC')),
    estado                   VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE'
        CHECK (estado IN ('PENDIENTE', 'ATENDIDA', 'CANCELADA', 'QUIEBRE')),
    costo_solicitud          NUMERIC(14,2) NOT NULL CHECK (costo_solicitud > 0), -- Exclusivamente MONTO MO (RN-VAL-02)
    modalidad_presupuestal   VARCHAR(10) NOT NULL CHECK (modalidad_presupuestal IN ('CAPEX', 'OPEX')),
    pep1                     VARCHAR(40) NULL REFERENCES fija.bolsa_pep(pep1),
    id_cuenta_opex           BIGINT NULL REFERENCES fija.cuenta_opex_pex(id_cuenta_opex),
    usuario_registro         VARCHAR(80) NOT NULL,
    fecha_registro           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    idempotency_key          VARCHAR(100) NULL UNIQUE,
    CHECK (
        (modalidad_presupuestal = 'CAPEX' AND pep1 IS NOT NULL AND id_cuenta_opex IS NULL) OR
        (modalidad_presupuestal = 'OPEX'  AND id_cuenta_opex IS NOT NULL AND pep1 IS NULL)
    )
);

-- Garantiza unicidad de solicitud de creación de OC activa por ItemPlan (MSG-FIJ-844)
CREATE UNIQUE INDEX IF NOT EXISTS uq_solicitud_creacion_oc_itemplan
    ON fija.solicitud_orden_compra (itemplan)
    WHERE tipo_solicitud = 'CREACION OC' AND estado <> 'CANCELADA';

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                   BIGSERIAL PRIMARY KEY,
    id_cotizacion_red        BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    accion                   VARCHAR(40) NOT NULL,           -- 'APROBACIÓN DE COTIZACIÓN'
    usuario_envio_eecc       VARCHAR(80) NOT NULL,           -- Preservado intacto (RN-GLO-002)
    fecha_envio_eecc         TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    usuario_gestor_tdp       VARCHAR(80) NOT NULL,
    codigo_solicitud_oc      VARCHAR(30) NULL,
    monto_mo_aprobado        NUMERIC(14,2) NOT NULL,
    monto_mat_cotizado       NUMERIC(14,2) NOT NULL,
    trace_id                 VARCHAR(64) NOT NULL,
    fecha_accion             TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_config_capex_lookup
    ON fija.config_presupuesto_capex_pep (id_proyecto, id_subproyecto, fase_anio, id_estacion, tipo_presupuesto)
    WHERE flg_activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_cuenta_opex_lookup
    ON fija.cuenta_opex_pex (id_proyecto, id_subproyecto, fase_anio, id_estacion, tipo_presupuesto)
    WHERE flg_activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_log_cot_red_itemplan
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC);
```

### 8.2 Consultas SQL Críticas con Bloqueo Pesimista (`FOR UPDATE`)

```sql
-- 1. Bloqueo pesimista del expediente pendiente de validación
SELECT c.id_cotizacion_red, c.itemplan, c.monto_mo, c.monto_mat,
       c.usuario_envio_eecc, c.fecha_envio_eecc,
       p.id_proyecto, p.id_subproyecto, p.fase_anio, p.id_estacion_principal,
       sp.modalidad_presupuestal, pr.flg_mayorista
FROM fija.cotizacion_red c
INNER JOIN fija.planobra p ON p.itemplan = c.itemplan
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = p.id_subproyecto
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
WHERE c.itemplan = :itemplan
  AND c.situacion = 'PENDIENTE DE APROBACIÓN'
FOR UPDATE OF c;

-- 2A. Validación y bloqueo de bolsa PEP (CAPEX)
SELECT bp.pep1, bp.monto_disponible
FROM fija.config_presupuesto_capex_pep cfg
INNER JOIN fija.bolsa_pep bp ON bp.pep1 = cfg.pep1 AND bp.fase_anio = cfg.fase_anio
WHERE cfg.id_proyecto = :idProyecto
  AND cfg.id_subproyecto = :idSubproyecto
  AND cfg.fase_anio = :faseAnio
  AND cfg.id_estacion = :idEstacion
  AND cfg.tipo_presupuesto = 'MO'
  AND cfg.flg_activo = TRUE
ORDER BY bp.monto_disponible DESC
LIMIT 1
FOR UPDATE OF bp;

-- 2B. Validación y bloqueo de cuenta OPEX
SELECT co.id_cuenta_opex, co.ceco, co.cuenta_contable, co.area_funcional,
       co.linea_opex, co.monto_disponible
FROM fija.cuenta_opex_pex co
WHERE co.id_proyecto = :idProyecto
  AND co.id_subproyecto = :idSubproyecto
  AND co.fase_anio = :faseAnio
  AND co.id_estacion = :idEstacion
  AND co.tipo_presupuesto = 'MO'
  AND co.flg_activo = TRUE
ORDER BY co.monto_disponible DESC
LIMIT 1
FOR UPDATE OF co;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ PLANOBRA : "clasifica"
    PLANOBRA ||--|| COTIZACION_RED : "posee cotizacion"
    PLANOBRA ||--o{ SOLICITUD_ORDEN_COMPRA : "genera CREACION OC"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "registra aprobacion"
    BOLSA_PEP ||--o{ CONFIG_PRESUPUESTO_CAPEX_PEP : "asigna PEP fase"
    BOLSA_PEP ||--o{ SOLICITUD_ORDEN_COMPRA : "respalda CAPEX"
    CUENTA_OPEX_PEX ||--o{ SOLICITUD_ORDEN_COMPRA : "respalda OPEX"

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto
        smallint fase_anio
        smallint id_estado_plan
        numeric costo_unitario_mo
        numeric costo_unitario_mat
        varchar codigo_solicitud_oc
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        varchar situacion
        varchar usuario_envio_eecc
        timestamp fecha_envio_eecc
        varchar usua_aprueba_cotizacion
        timestamp fecha_aprueba_cotizacion
    }

    BOLSA_PEP {
        varchar pep1 PK
        smallint fase_anio
        numeric monto_inicial
        numeric monto_disponible
    }

    CONFIG_PRESUPUESTO_CAPEX_PEP {
        bigint id_config_capex PK
        int id_proyecto FK
        int id_subproyecto
        smallint fase_anio
        smallint id_estacion
        varchar tipo_presupuesto
        varchar pep1 FK
    }

    CUENTA_OPEX_PEX {
        bigint id_cuenta_opex PK
        int id_proyecto FK
        int id_subproyecto
        varchar ceco
        varchar cuenta_contable
        varchar area_funcional
        varchar linea_opex
        smallint fase_anio
        smallint id_estacion
        varchar tipo_presupuesto
        numeric monto_disponible
    }

    SOLICITUD_ORDEN_COMPRA {
        bigint id_solicitud_oc PK
        varchar codigo_solicitud UK
        varchar itemplan FK
        varchar tipo_solicitud
        varchar estado
        numeric costo_solicitud
        varchar modalidad_presupuestal
        varchar pep1 FK
        bigint id_cuenta_opex FK
        timestamp fecha_registro
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        bigint id_cotizacion_red FK
        varchar itemplan FK
        varchar accion
        varchar usuario_envio_eecc
        timestamp fecha_envio_eecc
        varchar usuario_gestor_tdp
        varchar codigo_solicitud_oc
        numeric monto_mo_aprobado
        timestamp fecha_accion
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
    participant SAP as SAP ERP / GETEC Bridge

    TDP->>UI: Pulsa btnAceptarCotizacion en fila (ItemPlan 26-9995679546)
    UI->>TDP: Despliega dlgConfirmarAprobacion (advertencia irreversible)
    TDP->>UI: Pulsa btnConfirmarAceptar ("Sí, aceptar!")
    UI->>UI: Activa spnProcesandoAprobacion y deshabilita doble clic
    UI->>GW: POST /api/v1/fija/cotizaciones-red/validacion/26-9995679546/aprobar (JWT + Idempotency-Key)
    GW->>MS: Forward con X-Correlation-Id y claims JWT
    MS->>MS: Valida JWT, SCOPE_fija:validar_cotizacion_red:write y custom:tipo_actor == TDP (RN-GLO-001)
    alt Sesión expirada (401) o EECC / sin scope write (403)
        MS-->>UI: 401 (MSG-FIJ-841) o 403 (MSG-FIJ-842) RFC 7807
        UI-->>TDP: Muestra alerta en tstNotificacionAlerta
    else Autorizado TDP
        MS->>DB: BEGIN TX + SELECT cotizacion_red FOR UPDATE
        MS->>MS: Valida flg_mayorista == false, monto_mo > 0 (MSG-FIJ-843) y ausencia de OC previa (MSG-FIJ-844)
        alt Modalidad CAPEX (Fase Actual)
            MS->>DB: SELECT config_presupuesto_capex_pep JOIN bolsa_pep FOR UPDATE
            alt Sin PEP configurada
                MS-->>UI: ROLLBACK + 409 Conflict (MSG-FIJ-847)
                UI-->>TDP: Muestra dlgErrorPresupuesto y conserva fila en grilla
            else PEP sin saldo suficiente (< monto_mo)
                MS-->>UI: ROLLBACK + 409 Conflict (MSG-FIJ-846)
                UI-->>TDP: Muestra dlgErrorPresupuesto y conserva fila en grilla
            else Saldo CAPEX suficiente
                MS->>DB: UPDATE bolsa_pep SET monto_disponible = monto_disponible - monto_mo
            end
        else Modalidad OPEX (Fase Actual)
            MS->>DB: SELECT cuenta_opex_pex FOR UPDATE (CECO, cuenta, área, línea OPEX, fase, estación)
            alt Sin cuenta OPEX o monto_disponible < monto_mo
                MS-->>UI: ROLLBACK + 409 Conflict (MSG-FIJ-846 Cuenta OPEX sin MONTO DISPONIBLE)
                UI-->>TDP: Muestra dlgErrorPresupuesto y conserva fila en grilla
            else Saldo OPEX suficiente
                MS->>DB: UPDATE cuenta_opex_pex SET monto_disponible = monto_disponible - monto_mo
            end
        end
        MS->>DB: INSERT solicitud_orden_compra (CREACION OC, PENDIENTE, costo_solicitud = monto_mo, MAT excluido)
        MS->>DB: UPDATE cotizacion_red (APROBADO) + UPDATE planobra + INSERT log_cotizacion_red (preserva EECC)
        MS->>DB: INSERT outbox_eventos (cotizacion_red.aprobada + solicitud_oc.creada) + COMMIT TX
        DB-->>MSK: Outbox Relay publica CloudEvents v1.0
        MSK-->>SAP: Entrega solicitud CREACION OC (solo MONTO MO) a GETEC / ROBOTOC
        MS-->>UI: 200 OK (AprobarCotizacionResponse + MSG-FIJ-848 TO-BE)
        UI->>UI: Muestra dlgOperacionExitosa con ITEM PLAN y código OC, y remueve fila de grilla
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST y Servicio Transaccional con Invariante `MONTO MO` (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red/validacion")
@RequiredArgsConstructor
public class ValidarCotizacionAprobacionController {

    private static final Pattern ITEMPLAN_PATTERN = Pattern.compile("^[0-9]{2}-[0-9]{6,15}$");
    private final AprobacionCotizacionService aprobacionService;

    @PostMapping("/{itemplan}/aprobar")
    @PreAuthorize("hasAuthority('SCOPE_fija:validar_cotizacion_red:write')")
    public ResponseEntity<AprobarCotizacionResponse> aprobarCotizacion(
            @PathVariable String itemplan,
            @Valid @RequestBody AprobarCotizacionRequest request,
            @RequestHeader(value = "X-Correlation-Id", required = false) String correlationId,
            @RequestHeader(value = "Idempotency-Key", required = false) String idempotencyKey,
            @AuthenticationPrincipal Jwt jwt) {

        if (!"TDP".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"))
                || !"FIJA".equalsIgnoreCase(jwt.getClaimAsString("custom:segmento"))) {
            throw new AccessDeniedTdpException("MSG-FIJ-842");
        }
        if (!ITEMPLAN_PATTERN.matcher(itemplan).matches() || !Boolean.TRUE.equals(request.confirmacionIrreversible())) {
            throw new InvalidRequestException("ERR-FIJ-400");
        }

        AprobarCotizacionResponse response = aprobacionService.aprobarYEmitirSolicitudOc(
                itemplan, jwt.getSubject(), correlationId, idempotencyKey);
        return ResponseEntity.ok(response);
    }
}
```

```java
@Service
@RequiredArgsConstructor
public class AprobacionCotizacionService {

    private final CotizacionRedRepository cotizacionRepo;
    private final SolicitudOcRepository solicitudOcRepo;
    private final PresupuestoValidatorService presupuestoValidator;
    private final LogCotizacionRedRepository logRepo;
    private final OutboxEventRepository outboxRepo;

    @Transactional(isolation = Isolation.READ_COMMITTED)
    public AprobarCotizacionResponse aprobarYEmitirSolicitudOc(
            String itemplan, String usuarioTdp, String traceId, String idempotencyKey) {

        if (idempotencyKey != null) {
            var existente = solicitudOcRepo.findByIdempotencyKey(idempotencyKey);
            if (existente.isPresent()) {
                return AprobarCotizacionResponse.fromExisting(existente.get());
            }
        }

        CotizacionPendienteProjection cot = cotizacionRepo.findPendienteForUpdate(itemplan)
                .orElseThrow(() -> new NotFoundException("ERR-FIJ-404"));

        if (cot.flgMayorista()) {
            throw new BusinessConflictException("ERR-FIJ-409", "Expediente Mayorista fuera de alcance.");
        }
        if (cot.montoMo() == null || cot.montoMo().compareTo(BigDecimal.ZERO) <= 0) {
            throw new BusinessConflictException("MSG-FIJ-843", "El monto de la Mano de Obra no puede Ser 0.");
        }
        if (solicitudOcRepo.existsActiveCreacionOcByItemplan(itemplan)) {
            throw new BusinessConflictException("MSG-FIJ-844", "El ItemPlan ya cuenta con una solicitud de creación de OC.");
        }

        // Validación y reserva presupuestal atómica exclusivamente por MONTO MO (RN-FIJ-002 / RN-VAL-02)
        ReservaPresupuestoResult reserva = presupuestoValidator.validarYReservarSoloMo(cot, cot.montoMo());

        // Emisión de solicitud CREACION OC tomando EXCLUSIVAMENTE MONTO MO (MAT excluido por contrato)
        SolicitudOrdenCompraEntity solicitud = solicitudOcRepo.save(
                SolicitudOrdenCompraEntity.crearSoloMo(
                        solicitudOcRepo.nextCorrelativoMensual(),
                        itemplan,
                        cot.montoMo(),
                        reserva.modalidad(),
                        reserva.pep1(),
                        reserva.idCuentaOpex(),
                        usuarioTdp,
                        idempotencyKey));

        cotizacionRepo.marcarAprobadaPreservandoEnvioEecc(cot.idCotizacionRed(), usuarioTdp);
        logRepo.registrarAprobacion(cot, solicitud, usuarioTdp, traceId);
        outboxRepo.encolarEventosAprobacionYCreacionOc(cot, solicitud, traceId);

        return AprobarCotizacionResponse.exitoToBe(cot, solicitud, usuarioTdp);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing estricto de `SCOPE_fija:validar_cotizacion_red:write` + `custom:tipo_actor == "TDP"` + `custom:segmento == "FIJA"` en servidor (bloqueando EECC y perfiles `audit`); ausencia total de credenciales estáticas (IAM Roles / Secrets Manager); integridad de transacción con bloqueo pesimista e índice único parcial contra emisiones duplicadas.
* **Gobierno de API:** Contrato REST versionado `/api/v1/fija/cotizaciones-red/validacion/{itemplan}/aprobar`, atributos estrictamente `camelCase`, soporte de `Idempotency-Key` y respuestas de error normalizadas RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Propagación de `X-Correlation-Id` / `traceId` OpenTelemetry, métricas Micrometer diferenciadas por modalidad (`CAPEX`/`OPEX`) y código de resultado (`MSG-FIJ-848`, `MSG-FIJ-847`, `MSG-FIJ-846`, `MSG-FIJ-843`, `MSG-FIJ-844`) y logs JSON estructurados.

---

## 11. Quality Gates Técnicos

- [x] Prueba de seguridad ABAC verificando HTTP `403 Forbidden` (`MSG-FIJ-842`) para perfiles EECC y para `SEGOPE_SOD_ANALISTA` (sin scope `write`).
- [x] Pruebas de invariante financiera verificando que `solicitud_orden_compra.costo_solicitud` sea siempre exactamente igual a `monto_mo` con exclusión total de `monto_mat` (ej. `MO = 55.20`, `MAT = 13,895.59` → `costo_solicitud = 55.20`).
- [x] Pruebas de integración en Testcontainers (PostgreSQL 16) verificando bloqueo `MSG-FIJ-847` (sin PEP), `MSG-FIJ-846` (CAPEX sin saldo y OPEX `"Cuenta OPEX sin MONTO DISPONIBLE"`), `MSG-FIJ-843` (`MO = 0`) y `MSG-FIJ-844` (OC duplicada).
- [x] Prueba de concurrencia (dos solicitudes paralelas sobre el mismo `ItemPlan` o misma bolsa PEP) comprobando atomicidad vía `FOR UPDATE` y cero sobregiros o solicitudes duplicadas.
- [x] Verificación de preservación exacta de `usuario_envio_eecc` y `fecha_envio_eecc` en `fija.log_cotizacion_red` y publicación Outbox hacia Amazon MSK.
- [x] Cobertura unitaria e integración $\ge 85\%$ y 0 vulnerabilidades críticas o altas en SonarQube / SAST.
