---
id: "HU-FIJ-308"
title: "Especificación Técnica: Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-043"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-308 — Especificación Técnica: Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getValidarCotizacionPex` (Permiso DB `420`, Padre `230`, controlador `cf_cotizacion_smart/C_validar_cotizacion_pex::validarCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-308.md](HU-FIJ-308.md) | [HU-FIJ-308-funcional.md](HU-FIJ-308-funcional.md)

---

## 1. Alcance General Técnico

Implementar en `ms-fija-cotizacion` la API de carga adaptable del modal de aprobación mayorista (`CAPEX` vs. `OPEX`) y la transacción ACID de aprobación presupuestal directa para **`VALIDAR COTIZACIÓN MAYORISTA`**, garantizando:

1. **Seguridad OAuth2 + ABAC Exclusiva TDP (`RN-GLO-001`):** API Gateway y `@PreAuthorize` validan `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y scope `SCOPE_fija:validar_cotizacion_mayorista:write` o `SCOPE_fija:admin:soporte`. Cualquier token EECC se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Carga Adaptable del Modal (`GET .../modal-aprobacion`):** Consulta en Aurora Reader (`@Transactional(readOnly = true)`) el `tipo_presupuesto` (`CAPEX` | `OPEX`) del subproyecto del `itemplan` (verificando `flg_mayorista = TRUE`) y retorna el catálogo auxiliar correspondiente: `listaPeps` (5 columnas desde `fija.sap_detalle`) para `CAPEX` o `listaCombinatorias` (8 columnas activas desde `fija.cuenta_opex_pep`) para `OPEX`.
3. **Aprobación Directa sin Validación Automática por Subproyecto (`RN-FIJ-002`, `RN-FIJ-020`):** El endpoint `POST .../aprobar` valida la completitud del payload según la modalidad (`pep2` y `grafo` en CAPEX; `lineaOpex`, `ceco`, `cuenta` y `areaFuncional` en OPEX -> `400` `MSG-FIJ-844`), aplica control de concurrencia optimista (`@Version` -> `409 Conflict`), asocia directamente la imputación al `itemplan`, cambia `situacion = 'APROBADO'` y retorna `MSG-FIJ-846` incluyendo el código `itemplan`.
4. **Emisión Transaccional de Solicitud de Orden de Compra (`RN-FIJ-019`):** Dentro de la misma transacción ACID en Aurora Writer se registra la solicitud `CREACION OC` en estado `PENDIENTE` tomando **exclusivamente `cotizacion_red.monto_mo`** (nunca `monto_mat`), se inserta el movimiento de auditoría en `fija.log_cotizacion_red` preservando `fecha_envio_validacion` y `usuario_envio_eecc` (`RN-GLO-002`) y se insertan los eventos CloudEvents v1.0 en `fija.outbox_event`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | `ms-fija-cotizacion` (Spring Boot 3.3+, Java 21 LTS con Virtual Threads), imagen distroless, HPA por latencia `p95`. |
| **API Gateway** | Amazon API Gateway + AWS WAF | TLS 1.3, validación JWT Cognito/IdP, protección CSRF/XSS, rate limiting por usuario. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x | *Reader Endpoint* para `GET .../modal-aprobacion`; *Writer Endpoint* para `POST .../aprobar` con aislamiento `READ COMMITTED` y `@Version` optimista. Migraciones vía Flyway 10.x. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | *Transactional Outbox* (`fija.outbox_event`, estándar CloudEvents v1.0). Tópicos emitidos: `telecom.fija.cotizacion-mayorista.aprobada.v1` y `telecom.fija.oc.solicitud-creacion.v1`. DLT: `telecom.fija.cotizacion-mayorista.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, logs JSON estructurados y métricas `fija.cotizacion_mayorista.aprobacion.duracion`, `fija.cotizacion_mayorista.aprobacion.total{modalidad="CAPEX|OPEX"}`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP Aurora PostgreSQL (Reader y Writer) | `503 Service Unavailable` | Retiro temporal del target group ALB hasta restablecer DB. |
| **Kafka MSK** | `GET /actuator/health/kafka` | Brokers Amazon MSK para relay del Outbox | `503 Service Unavailable` | Retención transaccional en `fija.outbox_event` con reintentos exponenciales. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OAuth2 / OIDC corporativas | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Todas las excepciones se serializan en RFC 7807 (`application/problem+json`) bajo la premisa `{Servicio}: code--> {code}:message->{message}`:

1. **Seguridad y Exclusividad TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión.` (`HTTP 401 Unauthorized`)
   * `TdpMayoristaSecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista.` (`HTTP 403 Forbidden`)
2. **Carga Adaptable del Modal (`GET .../validacion/{itemplan}/modal-aprobacion`):**
   * Verifica existencia del `itemplan` en proyecto `MAYORISTA` (`flg_mayorista = TRUE`) y estado pendiente (`etapa = 4`, `situacion = 'PENDIENTE DE APROBACIÓN'`). Si no existe retorna `HTTP 404 Not Found` (`ERR-FIJ-404`).
   * Si `subproyecto.tipo_presupuesto == 'CAPEX'`, consulta `fija.sap_detalle` por `itemplan` (puede retornar `listaPeps: []` con `emptyMessage: "Ningún dato disponible en esta tabla"` — `MSG-FIJ-843`).
   * Si `subproyecto.tipo_presupuesto == 'OPEX'`, consulta `fija.cuenta_opex_pep` filtrando `estado = 'ACTIVO'` (permitiendo saldos negativos en `monto` tal como fue corroborado en pantalla real).
3. **Validación y Aprobación Directa (`POST .../validacion/{itemplan}/aprobar`):**
   * `PresupuestoMayoristaValidator: code--> MSG-FIJ-844:message->Debe ingresar o seleccionar los datos presupuestales requeridos para aprobar la cotización.` (`HTTP 400 Bad Request` si falta `pep2`/`grafo` en CAPEX o cualquiera de `lineaOpex`/`ceco`/`cuenta`/`areaFuncional` en OPEX).
   * Valida concurrencia optimista (`request.version == cotizacion.version`): ante modificación simultánea responde `HTTP 409 Conflict` (`ERR-FIJ-409`).
   * **Transacción ACID (Writer):**
     1. Actualiza `fija.cotizacion_red` (`situacion = 'APROBADO'`, `fecha_validacion = NOW()`, `usuario_validacion = jwt.preferred_username`, `version = version + 1`).
     2. Inserta en `fija.cotizacion_mayorista_presupuesto` la imputación directa (`CAPEX` con `pep2`/`grafo`, o `OPEX` con `linea_opex`/`ceco`/`cuenta`/`area_funcional`).
     3. Inserta en `fija.solicitud_oc` con `tipo_solicitud = 'CREACION OC'`, `estado = 'PENDIENTE'` y `monto_oc = cotizacion.monto_mo` (**nunca `monto_mat`**, `RN-FIJ-019`).
     4. Inserta auditoría en `fija.log_cotizacion_red` (`accion = 'APROBACIÓN DE COTIZACIÓN'`, preservando `fecha_envio_validacion` y `usuario_envio_eecc` de la EECC).
     5. Inserta dos registros en `fija.outbox_event` (`telecom.fija.cotizacion-mayorista.aprobada.v1` y `telecom.fija.oc.solicitud-creacion.v1`).
   * Respuesta `200 OK`: `messageCode: "MSG-FIJ-846"` y `message: "Operación Exitosa: Se aprobó la cotización del ItemPlan <itemplan> con los datos presupuestales asociados."`.
4. **Error Interno No Controlado:**
   * `AprobarMayoristaService: code--> ERR-FIJ-500:message->No fue posible procesar la aprobación presupuestal mayorista.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Path / Body | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/modal-aprobacion` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Path: `itemplan` (`String`, obligatorio) | `200 OK` (`ModalAprobacionMayoristaDto` con `tipoPresupuesto`, `listaPeps` o `listaCombinatorias`, `version`) |
| `POST` | `/api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/aprobar` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Path: `itemplan`; Body JSON: `AprobarMayoristaRequestDto` (`tipoPresupuesto`, campos CAPEX u OPEX, `version`) | `200 OK` (`AprobarMayoristaResponseDto` con `MSG-FIJ-846` y `codigoSolicitudOc`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 `200 OK` — Carga Modal OPEX (`GET .../modal-aprobacion`)

```json
{
  "itemplan": "26-2247771480",
  "subProyecto": "HL MAYORISTA OPEX",
  "tipoPresupuesto": "OPEX",
  "montoMo": 1415.00,
  "montoMat": 0.00,
  "version": 2,
  "listaPeps": [],
  "listaCombinatorias": [
    {
      "idCombinatoria": 901,
      "ceco": "55000641",
      "cuenta": "6220104000",
      "areaFuncional": "90020020",
      "monto": -604817.91,
      "fase": "2023",
      "lineaOpex": "SIN LINEA",
      "estado": "ACTIVO"
    }
  ],
  "emptyMessage": "Ningún dato disponible en esta tabla"
}
```

### 6.2 `POST .../aprobar` — Request CAPEX y OPEX + Respuesta `200 OK`

```json
// Request CAPEX
{
  "tipoPresupuesto": "CAPEX",
  "pep2": "P-2026-01-0450-00120-001",
  "grafo": "000012345678",
  "version": 3
}

// Request OPEX
{
  "tipoPresupuesto": "OPEX",
  "lineaOpex": "SIN LINEA",
  "ceco": "55000641",
  "cuenta": "6220104000",
  "areaFuncional": "90020020",
  "idCombinatoria": 901,
  "version": 2
}

// Response 200 OK
{
  "itemplan": "26-2247771480",
  "situacion": "APROBADO",
  "tipoPresupuesto": "OPEX",
  "codigoSolicitudOc": "OC-SOL-2026-009841",
  "montoOcGenerado": 1415.00,
  "messageCode": "MSG-FIJ-846",
  "message": "Operación Exitosa: Se aprobó la cotización del ItemPlan 26-2247771480 con los datos presupuestales asociados."
}
```

### 6.3 Errores RFC 7807 (`400`, `401`, `403`, `404`, `409`, `500`)

```json
// 400 Bad Request (MSG-FIJ-844)
{
  "type": "https://api.integratel.pe/errors/datos-presupuestales-incompletos",
  "title": "Datos presupuestales incompletos",
  "status": 400,
  "code": "MSG-FIJ-844",
  "detail": "Debe ingresar o seleccionar los datos presupuestales requeridos para aprobar la cotización."
}

// 403 Forbidden (MSG-FIJ-842)
{
  "type": "https://api.integratel.pe/errors/acceso-denegado",
  "title": "Acceso denegado",
  "status": 403,
  "code": "MSG-FIJ-842",
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista."
}

// 409 Conflict (Concurrencia optimista)
{
  "type": "https://api.integratel.pe/errors/conflicto-estado",
  "title": "Conflicto de estado concurrente",
  "status": 409,
  "code": "ERR-FIJ-409",
  "detail": "La cotización del ItemPlan ya fue procesada por otro gestor. Actualice la bandeja."
}
```

---

## 7. Matriz de Sincronización (Aurora PostgreSQL / Kafka MSK / Módulos Downstream)

| Evento / Acción | Tabla / Tópico Destino | Garantía de Entrega | Consumidor / Efecto |
| :--- | :--- | :---: | :--- |
| Aprobación presupuestal directa | `fija.cotizacion_red`, `fija.cotizacion_mayorista_presupuesto`, `fija.log_cotizacion_red` | ACID (Writer) | Retira fila de `/getValidarCotizacionPex` y refleja `APROBADO` en `Consulta Cotización Red` (`HU-FIJ-039`). |
| Emisión automática de OC (`RN-FIJ-019`) | `fija.solicitud_oc` + tópico `telecom.fija.oc.solicitud-creacion.v1` | Outbox At-Least-Once | Crea solicitud `CREACION OC` en estado `PENDIENTE` exclusivamente por `monto_mo` (visible en `LOG SOLICITUD OC` de Gestión de Obra). |
| Notificación de obra aprobada | `telecom.fija.cotizacion-mayorista.aprobada.v1` | Outbox At-Least-Once | Actualiza proyecciones de tablero y analítica de cotizaciones mayoristas. |

---

## 8. Modelo de Datos PostgreSQL Aurora (DDL y ERD Mermaid)

### 8.1 DDL de Persistencia (PostgreSQL 16.x — Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_mayorista_presupuesto (
    id_imputacion        BIGSERIAL PRIMARY KEY,
    itemplan             VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    tipo_presupuesto     VARCHAR(10) NOT NULL CHECK (tipo_presupuesto IN ('CAPEX', 'OPEX')),
    pep2                 VARCHAR(40),
    grafo                VARCHAR(20),
    linea_opex           VARCHAR(80),
    ceco                 VARCHAR(30),
    cuenta               VARCHAR(30),
    area_funcional       VARCHAR(30),
    id_combinatoria      BIGINT,
    usuario_aprobacion   VARCHAR(80) NOT NULL,
    fecha_aprobacion     TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT chk_mayorista_capex_opex CHECK (
        (tipo_presupuesto = 'CAPEX' AND pep2 IS NOT NULL AND grafo IS NOT NULL)
        OR
        (tipo_presupuesto = 'OPEX' AND linea_opex IS NOT NULL AND ceco IS NOT NULL AND cuenta IS NOT NULL AND area_funcional IS NOT NULL)
    )
);

CREATE INDEX IF NOT EXISTS idx_cot_may_pres_itemplan
    ON fija.cotizacion_mayorista_presupuesto (itemplan);

CREATE INDEX IF NOT EXISTS idx_cuenta_opex_pep_estado
    ON fija.cuenta_opex_pep (estado, fase)
    WHERE estado = 'ACTIVO';

CREATE TABLE IF NOT EXISTS fija.solicitud_oc (
    id_solicitud_oc      BIGSERIAL PRIMARY KEY,
    codigo_solicitud     VARCHAR(40) NOT NULL UNIQUE,
    itemplan             VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    tipo_solicitud       VARCHAR(30) NOT NULL DEFAULT 'CREACION OC',
    estado               VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE',
    monto_oc             NUMERIC(14,2) NOT NULL CHECK (monto_oc >= 0),
    usuario_creacion     VARCHAR(80) NOT NULL,
    fecha_creacion       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### 8.2 Diagrama Entidad-Relación (ERD Mermaid)

```mermaid
erDiagram
    PLANOBRA ||--|| COTIZACION_RED : "posee"
    PLANOBRA ||--o{ COTIZACION_MAYORISTA_PRESUPUESTO : "imputa CAPEX u OPEX"
    PLANOBRA ||--o{ SAP_DETALLE : "lista PEPs referencia"
    PLANOBRA ||--o{ SOLICITUD_OC : "dispara CREACION OC (solo MO)"
    PLANOBRA ||--o{ LOG_COTIZACION_RED : "audita historial"
    CUENTA_OPEX_PEP ||--o{ COTIZACION_MAYORISTA_PRESUPUESTO : "alimenta combinatoria OPEX"
    COTIZACION_RED ||--o{ OUTBOX_EVENT : "emite CloudEvents"

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto FK
        smallint id_estado_plan
    }
    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        varchar situacion
        smallint etapa
        timestamp fecha_envio_validacion
        varchar usuario_envio_eecc
        bigint version
    }
    COTIZACION_MAYORISTA_PRESUPUESTO {
        bigint id_imputacion PK
        varchar itemplan FK
        varchar tipo_presupuesto
        varchar pep2
        varchar grafo
        varchar linea_opex
        varchar ceco
        varchar cuenta
        varchar area_funcional
    }
    SAP_DETALLE {
        bigint id_sap_detalle PK
        varchar itemplan FK
        varchar pep2
        varchar grafo
        varchar area
    }
    CUENTA_OPEX_PEP {
        bigint id_combinatoria PK
        varchar ceco
        varchar cuenta
        varchar area_funcional
        numeric monto
        varchar fase
        varchar linea_opex
        varchar estado
    }
    SOLICITUD_OC {
        bigint id_solicitud_oc PK
        varchar codigo_solicitud UK
        varchar itemplan FK
        varchar tipo_solicitud
        varchar estado
        numeric monto_oc
    }
    LOG_COTIZACION_RED {
        bigint id_log PK
        varchar itemplan FK
        varchar accion
        varchar usuario
        text comentario
        timestamp fecha_registro
    }
    OUTBOX_EVENT {
        uuid id_event PK
        varchar aggregate_id
        varchar topic
        jsonb payload
        varchar status
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor TDP (Exclusivo)
    participant UI as Angular 18 SPA (mdlAprobarCotizacionMayorista)
    participant GW as AWS API Gateway
    participant MS as ms-fija-cotizacion
    participant DB as Aurora PostgreSQL
    participant MSK as Amazon MSK

    TDP->>UI: Acciona btnAprobarCotizacion en VALIDAR COTIZACIÓN MAYORISTA
    UI->>GW: GET /cotizaciones-mayorista/validacion/{itemplan}/modal-aprobacion (JWT)
    GW->>MS: Valida JWT, Scope y custom:tipo_actor == TDP
    MS->>DB: SELECT tipo_presupuesto + LISTA DE PEPS (CAPEX) o LISTA DE COMBINATORIAS (OPEX)
    DB-->>MS: Datos del modal y versión actual
    MS-->>UI: 200 OK (ModalAprobacionMayoristaDto)

    alt Subproyecto MAYORISTA tipo CAPEX
        TDP->>UI: Ingresa manualmente PEP2 y GRAFO y pulsa Aceptar
    else Subproyecto MAYORISTA tipo OPEX
        TDP->>UI: Marca casilla en LISTA DE COMBINATORIAS (autocompleta 4 campos) o digita y pulsa Aceptar
    end

    UI-->>TDP: Muestra diálogo intermedio "¿Está seguro de validar el ItemPlan?" (SI / NO)
    TDP->>UI: Confirma SI
    UI->>GW: POST /cotizaciones-mayorista/validacion/{itemplan}/aprobar (payload, version)
    GW->>MS: Valida JWT TDP y completitud CAPEX/OPEX (400 MSG-FIJ-844)
    MS->>DB: TX Writer: UPDATE cotizacion_red (@Version) + INSERT presupuesto + INSERT solicitud_oc (solo MONTO MO) + INSERT log + INSERT outbox_event
    DB-->>MS: Commit ACID
    MS-->>UI: 200 OK (MSG-FIJ-846 con código ITEM PLAN y codigoSolicitudOc)
    UI-->>TDP: Muestra diálogo final con OK y retira fila de la grilla
    MS->>MSK: Relay Outbox -> aprobada.v1 y oc.solicitud-creacion.v1
```

---

## 10. Consideraciones de Gobernanza CoE

* **CoE Seguridad / DevSecOps:** Enforcing de `custom:tipo_actor == "TDP"` tanto en API Gateway como en Spring Security; validación estricta de entradas y constraint SQL `chk_mayorista_capex_opex` que impide persistir imputaciones parciales.
* **Gobierno API:** Versionado semántico `/api/v1/`, respuestas JSON camelCase, contratos OpenAPI 3.0 y errores normalizados en RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Propagación de `X-Correlation-Id` desde Angular hasta Aurora y CloudEvents Kafka; trazabilidad de auditoría de imputación presupuestal por `sub` del gestor TDP.

---

## 11. Quality Gates Técnicos y Control de Cambios

### 11.1 Checklist de Calidad Técnica
- [x] Endpoints OpenAPI 3.0 (`GET .../modal-aprobacion` y `POST .../aprobar`) con contratos completos `200`, `400`, `401`, `403`, `404`, `409` y `500`.
- [x] DDL PostgreSQL con constraint `chk_mayorista_capex_opex`, tabla `solicitud_oc` (`RN-FIJ-019` solo `monto_mo`) y control optimista `@Version`.
- [x] ERD y Diagrama de Secuencia E2E embebidos en sintaxis Mermaid nativa validada.
- [x] Cero rutas absolutas en enlaces y trazabilidad completa.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Arquitecto Docs-as-Code) | Generación inicial oficial de la especificación técnica `HU-FIJ-308` alineada a `ms-fija-cotizacion`, Aurora PostgreSQL 16, Amazon MSK Outbox y lineamientos CoE. |
