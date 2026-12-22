---
id: "HU-FIJ-042"
title: "Especificación Técnica: Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-04"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-042 — Especificación Técnica: Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/valCoti` (Permiso DB `115`, Padre `230`, controlador `cf_cotizacion/C_validar_cotizacion::index`, AJAX `filtrarTabla`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-042.md](HU-FIJ-042.md) | [HU-FIJ-042-funcional.md](HU-FIJ-042-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos iniciales, cascada dependiente `Proyecto` → `SubProyecto`, consulta paginada de carga inicial y filtrada (14 columnas) y exportación tabular streaming (`XLSX` / `CSV`) para la bandeja **`VALIDAR COTIZACION`** (`/valCoti`), cumpliendo estrictamente:

1. **Exclusividad TDP vía OAuth2 + ABAC (`RN-GLO-001`):** El gateway y Spring Security exigen `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y al menos uno de los scopes `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit`. Cualquier token con `custom:tipo_actor == "EECC"` es rechazado de inmediato con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Operación de Solo Lectura sobre Aurora Reader (`@Transactional(readOnly = true)`):** Todas las consultas de la bandeja, catálogos en cascada y exportaciones se enrutan al *Read Replica* de Amazon Aurora PostgreSQL, filtrando exclusivamente expedientes de Red Fija (no mayoristas) con `p.id_estado_plan = 1` (`Pre Registro`) y `c.situacion = 'PENDIENTE DE APROBACIÓN'` (`c.etapa = 4`).
3. **Trazabilidad Exacta de Remitente EECC (`RN-GLO-002`):** Se expone `usuarioEnvio` (`c.usuario_envio_eecc`, poblado atómicamente en `HU-FIJ-302` y respaldado por `fija.log_cotizacion_red`) y `fechaEnvio` (`ISO-8601` + `fechaEnvioDisplay` en `DD/MM/YYYY`), asegurando consistencia SSOT con `Historial de acciones` y `Consulta Cotización Red`.
4. **Cálculo Servidor de Banderas SoD y Normalización TO-BE (`RN-VAL-04`):** El DTO retorna `tieneEvidencia` (habilita Columna 1 `EVIDENCIA` → `HU-FIJ-304`) y `puedeDictaminar` (`true` solo si posee scope `write` o `admin:soporte`; `false` para `SEGOPE_SOD_ANALISTA`, ocultando controles de Columna 14 `ACCIONES`). Los montos usan `BigDecimal` escala 2 validando `montoTotal = montoMo + montoMat`.
5. **Exportación Streaming UTF-8 Segura:** Generación en streaming (`SXSSFWorkbook` para `.xlsx` y CSV UTF-8) reutilizando la misma `Specification` de la grilla, omitiendo las columnas interactivas (`EVIDENCIA` y `ACCIONES`) y neutralizando celdas contra *Formula Injection* (`=`, `+`, `-`, `@`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS con Virtual Threads habilitados), escalado HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting por usuario/IP y bloqueo perimetral WAF. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Consultas paginadas, cascada de subproyectos y exportaciones sobre *Read Replica* (`@Transactional(readOnly = true)`). |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consulta la proyección alimentada por `telecom.fija.cotizacion-red.enviada-validacion.v1` (`HU-FIJ-302`) y actualizada al retiro de fila por `telecom.fija.cotizacion-red.validada.v1` (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`), con DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Almacenamiento S3** | Amazon S3 (SSE-S3) | Referenciado indirectamente por `s3_evidencia_key` para informar `tieneEvidencia = true` en Columna 1 (la emisión de Presigned URL corresponde a `HU-FIJ-304`). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación `X-Correlation-Id` / `traceId`, métricas `fija.validar_cotizacion.consulta.duracion`, `fija.validar_cotizacion.cascada.duracion`, `fija.validar_cotizacion.export.total` y logs JSON estructurados. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y excepciones bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en respuestas RFC 7807 (`application/problem+json`):

1. **Validación de Sesión, RBAC y Exclusividad TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha expirado, ingrese nuevamente!!` (`HTTP 401 Unauthorized`)
   * `TdpOnlySecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.` (`HTTP 403 Forbidden`)
   * El filtro evalúa explícitamente `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"` además del scope JWT, impidiendo cualquier bypass por parte de cuentas EECC.
2. **Carga Inicial Automática y Consulta Filtrada (`GET /api/v1/fija/cotizaciones-red/validacion`):**
   * Valida formato de `itemplan` (máx. 30 caracteres alfanuméricos/guiones) y `size` $\in \{15, 30, 45, -1\}$ (`-1` representa `Todo` acotado por `MAX_UNPAGED_ROWS = 5000`).
   * Si `subProyectoId` se envía acompañado de `proyectoId`, valida coherencia jerárquica; de ser inválido retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Filtra `p.id_estado_plan = 1`, `pr.flg_mayorista = FALSE`, `c.situacion = 'PENDIENTE DE APROBACIÓN'` y `c.etapa = 4`.
   * Cuando no existen coincidencias retorna `HTTP 200 OK` con `content: []`, `totalElements: 0` y `emptyMessage: "Ningún dato disponible en esta tabla"`.
3. **Cascada Dependiente `Proyecto` → `SubProyecto` (`GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos`):**
   * Consulta subproyectos activos (`estado = 'ACTIVO'`) pertenecientes a `proyectoId`. Si el proyecto no existe o corresponde a `MAYORISTA`, retorna `HTTP 404 Not Found` (`ERR-FIJ-404`).
4. **Error Interno Controlado:**
   * `ValidarCotizacionQueryService: code--> ERR-FIJ-500:message->No fue posible procesar la consulta o exportación en este momento.` (`HTTP 500 Internal Server Error`, registrando `traceId` en CloudWatch sin exponer stack traces).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Query / Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/validacion/catalogos` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | Ninguno (retorna listas activas de `eecc` y `proyectos` no mayoristas) | `200 OK` (`CatalogosValidarCotizacionResponse`) |
| `GET` | `/api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | Path `proyectoId` (`Long`, obligatorio) | `200 OK` (`List<SubProyectoOptionDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-red/validacion` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | `itemplan` (`String`), `eeccId` (`Long`), `proyectoId` (`Long`), `subProyectoId` (`Long`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`, default `fechaEnvioValidacion,desc`) | `200 OK` (`PageResponse<ValidarCotizacionItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-red/validacion/export` | `fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit` | Mismos filtros de consulta + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Consulta Paginada de 14 Columnas (Ejemplos Corroborados)

```json
{
  "content": [
    {
      "itemplan": "25-1112420249",
      "montoMo": 1006.87,
      "montoMat": 56.40,
      "montoTotal": 1063.27,
      "proyecto": "PLAN MONETIZACION 2025",
      "subProyecto": "MONETIZACION - PRECOMPACTACION",
      "eecc": "DOMINION",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "Pre Registro",
      "fechaEnvio": "2026-01-06",
      "fechaEnvioDisplay": "06/01/2026",
      "usuarioEnvio": "cgutierrez3",
      "tieneEvidencia": true,
      "puedeDictaminar": true
    },
    {
      "itemplan": "25-2217611772",
      "montoMo": 21969.59,
      "montoMat": 0.00,
      "montoTotal": 21969.59,
      "proyecto": "PLAN MONETIZACION 2025",
      "subProyecto": "MONETIZACION - COMPACTACION",
      "eecc": "DOMINION",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "Pre Registro",
      "fechaEnvio": "2026-01-07",
      "fechaEnvioDisplay": "07/01/2026",
      "usuarioEnvio": "cgutierrez3",
      "tieneEvidencia": true,
      "puedeDictaminar": true
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 2,
  "totalPages": 1,
  "emptyMessage": null
}
```

### 6.2 Respuesta `400 Bad Request` — Parámetro de Filtro o Paginación Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-parameter",
  "title": "Parámetro de consulta inválido",
  "status": 400,
  "detail": "El parámetro 'size' solo admite los valores: 15, 30, 45 o -1 (Todo).",
  "instance": "/api/v1/fija/cotizaciones-red/validacion",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T16:50:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Expirada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha expirado, ingrese nuevamente!!",
  "instance": "/api/v1/fija/cotizaciones-red/validacion",
  "code": "MSG-FIJ-841",
  "timestamp": "2026-12-21T16:50:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Acceso Bloqueado a EECC o Sin Permisos TDP (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion",
  "code": "MSG-FIJ-842",
  "timestamp": "2026-12-21T16:50:00Z"
}
```

### 6.5 Respuesta `404 Not Found` — Proyecto Inexistente en Cascada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/not-found",
  "title": "Proyecto No Encontrado",
  "status": 404,
  "detail": "El proyecto especificado no existe o no aplica a Validar Cotización Red.",
  "instance": "/api/v1/fija/catalogos/proyectos/99999/subproyectos",
  "code": "ERR-FIJ-404",
  "timestamp": "2026-12-21T16:50:00Z"
}
```

### 6.6 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la consulta o exportación en este momento.",
  "instance": "/api/v1/fija/cotizaciones-red/validacion",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:50:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Envío a Validación (`HU-FIJ-302`) → HubLean** | Entrada previa | Aurora Write + Kafka `telecom.fija.cotizacion-red.enviada-validacion.v1` | Actualiza `fija.cotizacion_red` con `situacion = 'PENDIENTE DE APROBACIÓN'`, `etapa = 4`, `usuario_envio_eecc`, `fecha_envio_validacion` y asienta `ENVIO DE COTIZACION` en `fija.log_cotizacion_red`; el expediente aparece automáticamente en `/valCoti`. |
| **Dictamen de Validación (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`) → HubLean** | Salida posterior | Aurora Write + Kafka `telecom.fija.cotizacion-red.validada.v1` | Cambia `situacion` (`APROBADO`, `DEVUELTO` o `RECHAZADO`), retira de inmediato la fila de `VALIDAR COTIZACION` y preserva `usuario_envio_eecc` / `fecha_envio_validacion` para `Consulta Cotización Red`. |
| **HubLean → Browser (Exportación)** | Salida streaming | `GET /api/v1/fija/cotizaciones-red/validacion/export?format=XLSX\|CSV` | Genera binario en memoria acotada sin persistir en S3; exporta las 12 columnas de datos (excluyendo `EVIDENCIA` y `ACCIONES`) aplicando sanitización anti *Formula Injection*. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.proyecto (
    id_proyecto              INTEGER PRIMARY KEY,
    proyecto_desc            VARCHAR(150) NOT NULL,
    flg_mayorista            BOOLEAN NOT NULL DEFAULT FALSE,
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.subproyecto (
    id_subproyecto           INTEGER PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    subproyecto_desc         VARCHAR(180) NOT NULL,
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab         INTEGER PRIMARY KEY,
    empresa_colab_desc       VARCHAR(120) NOT NULL,
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan                 VARCHAR(30) PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    id_subproyecto           INTEGER NOT NULL REFERENCES fija.subproyecto(id_subproyecto),
    id_empresa_colab         INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    jefatura                 VARCHAR(60) NOT NULL,
    region                   VARCHAR(60) NOT NULL,
    id_estado_plan           SMALLINT NOT NULL,               -- 1 = 'Pre Registro'
    estado_plan_desc         VARCHAR(40) NOT NULL DEFAULT 'Pre Registro',
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_creacion         VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red        BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    monto_mo                 NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat                NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total              NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    situacion                VARCHAR(35) NOT NULL DEFAULT 'SIN EVIDENCIA'
        CHECK (situacion IN ('SIN EVIDENCIA', 'CON EVIDENCIA', 'PENDIENTE DE APROBACIÓN', 'APROBADO', 'DEVUELTO', 'RECHAZADO')),
    etapa                    SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa BETWEEN 1 AND 4),
    flg_derivado_eecc        BOOLEAN NOT NULL DEFAULT FALSE,
    s3_evidencia_key         VARCHAR(512) NULL,
    evidencia_nombre         VARCHAR(255) NULL,
    fecha_envio_validacion   TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_envio_eecc       VARCHAR(80) NULL,                -- Autoría exacta EECC (ej. cgutierrez3, BMESA3)
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_modificacion     VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                   BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    accion                   VARCHAR(40) NOT NULL,            -- 'ENVIO DE COTIZACION', 'DEVUELTO', 'APROBADO', 'RECHAZADO'
    usuario                  VARCHAR(120) NOT NULL,
    comentario               TEXT NULL,
    fecha_registro           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cot_red_validacion_pendiente
    ON fija.cotizacion_red (situacion, etapa, fecha_envio_validacion DESC)
    WHERE situacion = 'PENDIENTE DE APROBACIÓN' AND etapa = 4;

CREATE INDEX IF NOT EXISTS idx_planobra_validacion_filtros
    ON fija.planobra (id_estado_plan, id_empresa_colab, id_proyecto, id_subproyecto);

CREATE INDEX IF NOT EXISTS idx_subproyecto_proyecto_activo
    ON fija.subproyecto (id_proyecto, estado);
```

### 8.2 Consulta SQL Base de la Bandeja `VALIDAR COTIZACION`

```sql
SELECT
    p.itemplan,
    c.monto_mo AS montoMo,
    c.monto_mat AS montoMat,
    c.monto_total AS montoTotal,
    pr.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subProyecto,
    ec.empresa_colab_desc AS eecc,
    p.jefatura,
    p.region,
    p.estado_plan_desc AS estadoPlan,
    c.fecha_envio_validacion::date AS fechaEnvio,
    TO_CHAR(c.fecha_envio_validacion, 'DD/MM/YYYY') AS fechaEnvioDisplay,
    COALESCE(c.usuario_envio_eecc, le.usuario) AS usuarioEnvio,
    (c.s3_evidencia_key IS NOT NULL) AS tieneEvidencia
FROM fija.planobra p
INNER JOIN fija.cotizacion_red c ON c.itemplan = p.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = p.id_subproyecto
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = p.id_empresa_colab
LEFT JOIN LATERAL (
    SELECT l.usuario
    FROM fija.log_cotizacion_red l
    WHERE l.itemplan = p.itemplan
      AND l.accion = 'ENVIO DE COTIZACION'
    ORDER BY l.fecha_registro DESC
    LIMIT 1
) le ON c.usuario_envio_eecc IS NULL
WHERE p.id_estado_plan = 1
  AND pr.flg_mayorista = FALSE
  AND c.situacion = 'PENDIENTE DE APROBACIÓN'
  AND c.etapa = 4
  AND (:itemplan IS NULL OR p.itemplan ILIKE '%' || :itemplan || '%')
  AND (:eeccId IS NULL OR p.id_empresa_colab = :eeccId)
  AND (:proyectoId IS NULL OR p.id_proyecto = :proyectoId)
  AND (:subProyectoId IS NULL OR p.id_subproyecto = :subProyectoId)
  AND (:search IS NULL OR (
        p.itemplan ILIKE '%' || :search || '%'
     OR pr.proyecto_desc ILIKE '%' || :search || '%'
     OR sp.subproyecto_desc ILIKE '%' || :search || '%'
     OR ec.empresa_colab_desc ILIKE '%' || :search || '%'
     OR p.jefatura ILIKE '%' || :search || '%'
     OR p.region ILIKE '%' || :search || '%'
     OR COALESCE(c.usuario_envio_eecc, le.usuario) ILIKE '%' || :search || '%'
  ))
ORDER BY c.fecha_envio_validacion DESC, p.itemplan ASC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    PROYECTO ||--o{ PLANOBRA : "agrupa"
    SUBPROYECTO ||--o{ PLANOBRA : "clasifica"
    EMPRESACOLAB ||--o{ PLANOBRA : "ejecuta"
    PLANOBRA ||--|| COTIZACION_RED : "posee cotizacion"
    PLANOBRA ||--o{ LOG_COTIZACION_RED : "registra historial"

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
        boolean flg_mayorista
        varchar estado
    }

    SUBPROYECTO {
        int id_subproyecto PK
        int id_proyecto FK
        varchar subproyecto_desc
        varchar estado
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
        varchar estado
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto FK
        int id_empresa_colab FK
        varchar jefatura
        varchar region
        smallint id_estado_plan
        varchar estado_plan_desc
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        varchar situacion
        smallint etapa
        varchar s3_evidencia_key
        timestamp fecha_envio_validacion
        varchar usuario_envio_eecc
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        varchar itemplan FK
        varchar accion
        varchar usuario
        text comentario
        timestamp fecha_registro
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP - Exclusivo)
    participant UI as Angular 18 SPA (/valCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    TDP->>UI: Ingresa a VALIDAR COTIZACION
    UI->>GW: GET /validacion/catalogos + GET /validacion?page=0&size=15 (JWT)
    GW->>MS: Valida firma JWT, custom:segmento == FIJA y custom:tipo_actor == TDP
    alt Usuario EECC o sin scope autorizado
        MS-->>GW: 403 Forbidden (MSG-FIJ-842)
        GW-->>UI: 403 Forbidden
        UI-->>TDP: Alerta de acceso denegado (MSG-FIJ-842)
    else Autorizado TDP
        MS->>DB: Consulta catálogos EECC/Proyectos y pendientes Pre Registro (readOnly = true)
        DB-->>MS: Catálogos + expedientes pendientes (14 columnas + usuarioEnvio EECC)
        MS-->>UI: 200 OK (Carga inicial automática, puedeDictaminar según scope)
        UI-->>TDP: Renderiza 4 filtros y grilla (TO-BE: EVIDENCIA y ACCIONES, 15 Registros)

        opt Cascada Proyecto -> SubProyecto y Búsqueda
            TDP->>UI: Selecciona Proyecto en cboProyecto
            UI->>GW: GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos
            GW->>MS: Valida JWT TDP
            MS->>DB: SELECT subproyectos activos por proyectoId
            DB-->>MS: Lista dependiente de SubProyectos
            MS-->>UI: 200 OK (Puebla cboSubProyecto)
            TDP->>UI: Selecciona SubProyecto / EECC / ItemPlan y pulsa Buscar
            UI->>GW: GET /api/v1/fija/cotizaciones-red/validacion?proyectoId=...&subProyectoId=...&page=0&size=15
            GW->>MS: Forward con claims ABAC TDP
            MS->>DB: SELECT planobra + cotizacion_red filtrada (readOnly = true)
            DB-->>MS: Resultados paginados (o vacío)
            MS-->>UI: 200 OK (PageResponse)
            UI-->>TDP: Actualiza grilla o muestra "Ningún dato disponible en esta tabla"
        end

        opt Exportación Excel o CSV
            TDP->>UI: Acciona btnExportExcel o btnExportCsv
            UI->>GW: GET /api/v1/fija/cotizaciones-red/validacion/export?format=XLSX
            GW->>MS: Valida JWT TDP y mismos filtros activos
            MS->>DB: Stream de resultados filtrados
            MS-->>UI: 200 OK (Binario UTF-8 sanitizado, sin columnas interactivas)
            UI-->>TDP: Descarga archivo .xlsx o .csv
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing Exclusivo TDP y Bandera SoD (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija")
@RequiredArgsConstructor
public class ValidarCotizacionRedController {

    private final ValidarCotizacionQueryService queryService;

    @GetMapping("/cotizaciones-red/validacion")
    @PreAuthorize(
        "hasAnyAuthority('SCOPE_fija:validar_cotizacion_red:write', 'SCOPE_fija:admin:soporte', 'SCOPE_fija:sod_validar_cotizacion:audit') " +
        "and authentication.token.claims['custom:tipo_actor'] == 'TDP' " +
        "and authentication.token.claims['custom:segmento'] == 'FIJA'"
    )
    public ResponseEntity<PageResponse<ValidarCotizacionItemDto>> consultarPendientes(
            @RequestParam(required = false) @Size(max = 30) String itemplan,
            @RequestParam(required = false) Long eeccId,
            @RequestParam(required = false) Long proyectoId,
            @RequestParam(required = false) Long subProyectoId,
            @RequestParam(required = false) @Size(max = 100) String search,
            @RequestParam(defaultValue = "0") @Min(0) int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        boolean puedeDictaminar = hasWriteOrAdminScope(jwt);
        return ResponseEntity.ok(queryService.consultarPendientes(
                itemplan, eeccId, proyectoId, subProyectoId, search, page, size, puedeDictaminar));
    }

    @GetMapping("/catalogos/proyectos/{proyectoId}/subproyectos")
    @PreAuthorize(
        "hasAnyAuthority('SCOPE_fija:validar_cotizacion_red:write', 'SCOPE_fija:admin:soporte', 'SCOPE_fija:sod_validar_cotizacion:audit') " +
        "and authentication.token.claims['custom:tipo_actor'] == 'TDP'"
    )
    public ResponseEntity<List<SubProyectoOptionDto>> listarSubProyectosPorProyecto(
            @PathVariable @Positive Long proyectoId) {
        return ResponseEntity.ok(queryService.listarSubProyectosPorProyecto(proyectoId));
    }

    private boolean hasWriteOrAdminScope(Jwt jwt) {
        List<String> scopes = Optional.ofNullable(jwt.getClaimAsStringList("scope")).orElse(List.of());
        return scopes.contains("fija:validar_cotizacion_red:write") || scopes.contains("fija:admin:soporte");
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing dual de exclusividad TDP (`custom:tipo_actor == "TDP"` + `custom:segmento == "FIJA"`) en API Gateway y `@PreAuthorize`, rechazando determinísticamente a cualquier EECC con `MSG-FIJ-842`; segregación SoD en servidor vía `puedeDictaminar`; sanitización obligatoria anti *Formula Injection* (`=`, `+`, `-`, `@`) en `.xlsx` y `.csv`.
* **Gobierno de API:** Rutas RESTful versionadas `/api/v1/fija/...` en `kebab-case`, DTOs estrictamente `camelCase`, paginación estándar con tope de seguridad (`MAX_UNPAGED_ROWS = 5000`), y errores estructurados bajo RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `X-Correlation-Id` / `traceId`, `actorType`, `proyectoId`, `subProyectoId` y `totalElements`, excluyendo credenciales o datos sensibles; métricas Micrometer de latencia $p95$ y tasa de rechazos HTTP `403`.
* **CoE Arquitectura / Frontend (Genesis):** Componente standalone Angular 18+ con `ReactiveFormsModule` para la cascada reactiva `cboProyecto` → `cboSubProyecto` (usando `switchMap` para cancelar peticiones obsoletas), Signals para carga inicial, buscador local con `debounceTime(300)` y directiva `*hasPermission`.

---

## 11. Quality Gates Técnicos

- [x] Consultas iniciales, cascada `Proyecto` → `SubProyecto` y exportaciones ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Pruebas de seguridad ABAC verificando rechazo `HTTP 403` (`MSG-FIJ-842`) para cualquier token con `custom:tipo_actor == "EECC"` y `HTTP 401` (`MSG-FIJ-841`) ante token expirado.
- [x] Verificación de segregación SoD: `SEGOPE_SOD_ANALISTA` recibe `puedeDictaminar = false` y visualiza la grilla sin controles mutacionales en `ACCIONES`.
- [x] Validación de integridad de `usuarioEnvio` (EECC), `fechaEnvioDisplay` (`DD/MM/YYYY`), columna calculada `monto_total = monto_mo + monto_mat` y exclusión de proyectos `MAYORISTA`.
- [x] Pruebas de contrato OpenAPI, exportación `.xlsx`/`.csv` UTF-8 anti *Formula Injection*, cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
