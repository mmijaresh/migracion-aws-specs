---
id: "HU-FIJ-040"
title: "Especificación Técnica: Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-040 — Especificación Técnica: Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/reCoti` (Permiso DB `114`, Padre `230`, controlador `cf_cotizacion/C_registrar_cotizacion::index`, AJAX `/Cotizacion/buscar`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-040.md](HU-FIJ-040.md) | [HU-FIJ-040-funcional.md](HU-FIJ-040-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos en cascada, consulta paginada de vista dual (16 columnas), emisión de URL prefirmada para evidencias documentales y exportación tabular streaming (`XLSX` / `CSV`) para el módulo **`REGISTRAR COTIZACIÓN`** (`/reCoti`), cumpliendo estrictamente:

1. **Operación de Solo Lectura en Consulta (`@Transactional(readOnly = true)`):** Enrutamiento hacia Amazon Aurora PostgreSQL Reader Endpoint; todas las consultas filtran invariablemente expedientes con `id_estado_plan = 1` (`Pre Registro`).
2. **Motor de Visibilidad Dual y Aislamiento ABAC (`RN-GLO-001`, `RN-FIJ-001`, `RN-COT-02`):**
   * **Actor `TDP` (`custom:tipo_actor == "TDP"`):** Visualiza Etapa 1 (`SIN EVIDENCIA`, `flg_derivado_eecc = FALSE`), Etapa 2 (`SIN EVIDENCIA`, `flg_derivado_eecc = TRUE`), Etapa 3 (`CON EVIDENCIA`) y registros `APROBADO` aún en `Pre Registro`. Excluye automáticamente Etapa 4 (`PENDIENTE DE APROBACIÓN`), la cual viaja a *Validar Cotización Red*.
   * **Actor `EECC` (`custom:tipo_actor == "EECC"`):** El backend impone `effectiveEeccId = jwt.getClaim("custom:eecc_id")` ignorando cualquier parámetro `eeccId` manipulado en query string (mitigación IDOR), restringe a `flg_derivado_eecc = TRUE` (Etapa 1 invisible) y expone Etapas 2, 3 y 4 (`SIN EVIDENCIA`, `CON EVIDENCIA`, `PENDIENTE DE APROBACIÓN`) más `APROBADO` en `Pre Registro`.
3. **Cálculo Servidor de Banderas de UI por Columna (`ENVIAR`, `ACCIÓN`, `ENVIAR EECC`):** El DTO calcula determinísticamente en backend `enviarMode` (`EMPTY` | `TEXT_EECC` | `ACTION_SEND` | `EVIDENCE_LINK`), `accionMode` (`EDIT` | `TEXT_EECC` | `EMPTY`), `puedeEnviarEecc` (`true` únicamente para `TDP` en Etapa 1) y `puedeVerEvidencia`, impidiendo que el frontend asuma decisiones de autorización (`RN-FIJ-002`).
4. **Exportación Streaming UTF-8 Segura:** Generación en streaming (`SXSSFWorkbook` para `.xlsx` y CSV UTF-8 con BOM opcional) reutilizando la misma `Specification<CotizacionRedEntity>` de la grilla y aplicando neutralización contra *Formula Injection* (`=`, `+`, `-`, `@`).
5. **Normalización To-Be de Fechas e Importes:** Las fechas se serializan en ISO-8601 (`YYYY-MM-DD`) más campo formateado `fechaCreacionDisplay` (`dd/MM/yyyy`), reemplazando el formato legacy en inglés (`21st/August/2026`). Los importes usan `BigDecimal` con escala 2 (`MONTO MO`, `MONTO MAT`, `TOTAL`), tolerando `null` o `0.00` y montos MO referenciales previos a la cotización formal (`RN-COT-01`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS, Virtual Threads habilitados), autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting por usuario/IP. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ (Reader Endpoint) | Consultas paginadas, cascada de catálogos y exportaciones sobre *Read Replica* (`@Transactional(readOnly = true)`). |
| **Almacenamiento Documental** | Amazon S3 (SSE-S3, Block Public Access) | Bucket `telecom-fija-cotizaciones-evidencias-<env>`. Descarga segura vía Presigned URL GET con TTL de `300 s`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consulta el estado alimentado por eventos CloudEvents v1.0 de las historias hermanas: `telecom.fija.cotizacion-red.derivada-eecc.v1` (`HU-FIJ-301`), `telecom.fija.cotizacion-red.registrada.v1` (`HU-FIJ-300`), `telecom.fija.cotizacion-red.enviada-validacion.v1` (`HU-FIJ-302`) y `telecom.fija.cotizacion-red.validada.v1` (`HU-FIJ-042`). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, métricas `fija.registro_cotizacion.consulta.duracion`, `fija.registro_cotizacion.export.total` y logs JSON estructurados. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conexiones DB. |
| **Storage S3** | `GET /actuator/health/s3` | Conectividad STS / AWS S3 para emisión de Presigned URLs | `503 Service Unavailable` | Degradación controlada en descargas de evidencia y alerta a SRE. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en respuestas RFC 7807 (`application/problem+json`):

1. **Validación de Sesión, RBAC y ABAC (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401 Unauthorized`)
   * `SecurityGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403 Forbidden`)
   * Si `custom:tipo_actor == "EECC"` y el token carece de `custom:eecc_id` válido, el filtro rechaza de inmediato con `HTTP 403 Forbidden` (`MSG-GLO-002`).
2. **Consulta Dual Paginada (`GET /api/v1/fija/cotizaciones-red/registro`):**
   * Valida formato de `itemplan` (máx. 30 caracteres alfanuméricos/guiones) y `size` $\in \{15, 30, 45, -1\}$ (`-1` mapea a `Todo` con tope de seguridad `MAX_UNPAGED_ROWS = 5000`).
   * Aplica los predicados de visibilidad por actor:
     * `TDP`: `p.id_estado_plan = 1 AND c.situacion <> 'PENDIENTE DE APROBACIÓN'`
     * `EECC`: `p.id_estado_plan = 1 AND c.flg_derivado_eecc = TRUE AND p.id_empresa_colab = :effectiveEeccId`
   * Calcula las banderas `enviarMode`, `accionMode`, `puedeEnviarEecc` y `puedeVerEvidencia` por fila.
   * Si no existen coincidencias retorna `HTTP 200 OK` con `content: []` y `totalElements: 0` manteniendo operativos los 4 filtros en frontend.
3. **Descarga Segura de Evidencia (`GET /api/v1/fija/cotizaciones-red/registro/{itemplan}/evidencia`):**
   * Verifica que el `itemplan` pertenezca al universo visible del actor autenticado (previniendo fuga cross-EECC) y que exista `s3_evidencia_key` (situaciones `CON EVIDENCIA`, `PENDIENTE DE APROBACIÓN` o `APROBADO`).
   * Emite una Presigned URL S3 válida por 300 segundos. Si no existe evidencia retorna `HTTP 404 Not Found`.
4. **Error Interno Controlado:**
   * `RegistroCotizacionService: code--> MSG-FIJ-097:message->Error Interno` (`HTTP 500 Internal Server Error`, registrando `traceId` en logs sin filtrar stack traces al cliente).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Query / Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/registro/catalogos` | `fija:registro_cotizacion_red:write`, `fija:eecc_registro_cotizacion_red:write` o `fija:admin:soporte` | `proyectoId` (`Long`, opcional para cascada de `subproyectos`; fija lista única de EECC si el actor es `EECC`) | `200 OK` (`CatalogosRegistroCotizacionResponse`) |
| `GET` | `/api/v1/fija/cotizaciones-red/registro` | `fija:registro_cotizacion_red:write`, `fija:eecc_registro_cotizacion_red:write` o `fija:admin:soporte` | `itemplan` (`String`), `eeccId` (`Long`), `proyectoId` (`Long`), `subProyectoId` (`Long`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`) | `200 OK` (`PageResponse<RegistroCotizacionItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-red/registro/{itemplan}/evidencia` | `fija:registro_cotizacion_red:write`, `fija:eecc_registro_cotizacion_red:write` o `fija:admin:soporte` | Path `itemplan` (ej. `26-1291952527`) | `200 OK` (`EvidenciaPresignedUrlDto`) |
| `GET` | `/api/v1/fija/cotizaciones-red/registro/export` | `fija:registro_cotizacion_red:write`, `fija:eecc_registro_cotizacion_red:write` o `fija:admin:soporte` | Mismos filtros de consulta + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Consulta Paginada Vista Dual (Ejemplos Reales: Etapa 1 TDP, Etapa 2 Derivado `EECC` y `APROBADO`)

```json
{
  "actorView": "TDP",
  "content": [
    {
      "itemplan": "26-1094571650",
      "montoMo": null,
      "montoMat": null,
      "total": null,
      "proyecto": "ORDINARIO - OPEX",
      "subProyecto": "CAMARA DESOLDADA OPEX",
      "eecc": "DOMINION",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "Pre Registro",
      "fechaCreacion": "2026-08-21",
      "fechaCreacionDisplay": "21/08/2026",
      "situacion": "SIN EVIDENCIA",
      "etapa": 1,
      "derivadoEecc": false,
      "tieneEvidencia": false,
      "enviarMode": "EMPTY",
      "accionMode": "EDIT",
      "puedeVerHistorial": true,
      "puedeEnviarEecc": true
    },
    {
      "itemplan": "20-4311100023",
      "montoMo": 0.00,
      "montoMat": 0.00,
      "total": 0.00,
      "proyecto": "PROYECTOS VARIOS",
      "subProyecto": "PROYECTO FITEL",
      "eecc": "COBRA",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "Pre Registro",
      "fechaCreacion": "2020-08-28",
      "fechaCreacionDisplay": "28/08/2020",
      "situacion": "SIN EVIDENCIA",
      "etapa": 2,
      "derivadoEecc": true,
      "tieneEvidencia": false,
      "enviarMode": "TEXT_EECC",
      "accionMode": "TEXT_EECC",
      "puedeVerHistorial": true,
      "puedeEnviarEecc": false
    },
    {
      "itemplan": "26-1291952527",
      "montoMo": 3250.00,
      "montoMat": 0.00,
      "total": 3250.00,
      "proyecto": "OPEX DESPLIEGUE",
      "subProyecto": "APAGADO HFC - 26",
      "eecc": "DOMINION",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "Pre Registro",
      "fechaCreacion": "2026-12-17",
      "fechaCreacionDisplay": "17/12/2026",
      "situacion": "APROBADO",
      "etapa": 4,
      "derivadoEecc": false,
      "tieneEvidencia": true,
      "enviarMode": "EVIDENCE_LINK",
      "accionMode": "EMPTY",
      "puedeVerHistorial": true,
      "puedeEnviarEecc": false
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 3,
  "totalPages": 1
}
```

### 6.2 Respuesta `400 Bad Request` — Parámetro Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-parameter",
  "title": "Parámetro de consulta inválido",
  "status": 400,
  "detail": "El parámetro 'size' solo admite los valores: 15, 30, 45 o -1 (Todo).",
  "instance": "/api/v1/fija/cotizaciones-red/registro",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T16:45:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Caducada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.",
  "instance": "/api/v1/fija/cotizaciones-red/registro",
  "code": "MSG-GLO-001",
  "timestamp": "2026-12-21T16:45:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Sin Privilegios o Violación ABAC (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/registro",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T16:45:00Z"
}
```

### 6.5 Respuesta `404 Not Found` — Evidencia Inexistente (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/not-found",
  "title": "Evidencia No Encontrada",
  "status": 404,
  "detail": "El ItemPlan solicitado no cuenta con un archivo de evidencia disponible para descarga.",
  "instance": "/api/v1/fija/cotizaciones-red/registro/26-1094571650/evidencia",
  "code": "ERR-FIJ-404",
  "timestamp": "2026-12-21T16:45:00Z"
}
```

### 6.6 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Error Interno",
  "instance": "/api/v1/fija/cotizaciones-red/registro",
  "code": "MSG-FIJ-097",
  "timestamp": "2026-12-21T16:45:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Alta de ItemPlan (`HU-FIJ-014`) → HubLean** | Entrada previa | Aurora Write / Kafka | Crea registro en `fija.planobra` (`id_estado_plan = 1`, `Pre Registro`) e inicializa `fija.cotizacion_red` en `SIN EVIDENCIA` (`flg_derivado_eecc = FALSE`, montos nulos, `0.00` o MO referencial). |
| **Derivación a EECC (`HU-FIJ-301`) → HubLean** | Actualización previa | Kafka `telecom.fija.cotizacion-red.derivada-eecc.v1` | Marca `flg_derivado_eecc = TRUE`, `etapa = 2` y escribe `ENVIO A EECC` en `fija.log_cotizacion_red`; habilita visibilidad en vista EECC y fija `TEXT_EECC` para TDP. |
| **Registro de Cotización (`HU-FIJ-300`) → HubLean + S3** | Actualización previa | AWS S3 + Kafka `telecom.fija.cotizacion-red.registrada.v1` | Actualiza `monto_mo`, `monto_mat`, `monto_total`, `s3_evidencia_key`, `situacion = 'CON EVIDENCIA'`, `etapa = 3` y asienta evento `COTIZADO` en historial. |
| **Envío a Validación (`HU-FIJ-302`) → HubLean** | Actualización previa | Kafka `telecom.fija.cotizacion-red.enviada-validacion.v1` | Cambia `situacion = 'PENDIENTE DE APROBACIÓN'`, `etapa = 4`; retira la fila de vista TDP hacia *Validar Cotización Red* (`/valCoti`) manteniendo lectura en vista EECC. |
| **Validación Red (`HU-FIJ-042`) → HubLean** | Actualización previa | Kafka `telecom.fija.cotizacion-red.validada.v1` | Si aprueba manteniendo `Pre Registro`, actualiza `situacion = 'APROBADO'`; expone evidencia en `ENVIAR` y deshabilita edición/derivación. |
| **HubLean → Browser (Exportación)** | Salida streaming | `GET /export?format=XLSX\|CSV` | Genera binario en memoria acotada sin persistir en S3; aplica los mismos filtros duales y sanitiza celdas contra Formula Injection. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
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
    monto_mo                 NUMERIC(14,2) NULL,              -- NULL, 0.00 o monto referencial heredado
    monto_mat                NUMERIC(14,2) NULL,
    monto_total              NUMERIC(14,2) NULL,
    situacion                VARCHAR(35) NOT NULL DEFAULT 'SIN EVIDENCIA'
        CHECK (situacion IN ('SIN EVIDENCIA', 'CON EVIDENCIA', 'PENDIENTE DE APROBACIÓN', 'APROBADO')),
    etapa                    SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa BETWEEN 1 AND 4),
    flg_derivado_eecc        BOOLEAN NOT NULL DEFAULT FALSE,
    s3_evidencia_key         VARCHAR(512) NULL,
    evidencia_nombre         VARCHAR(255) NULL,
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_modificacion     VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                   BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    accion                   VARCHAR(40) NOT NULL,            -- 'ENVIO A EECC', 'ACTUALIZACIÓN DE MONTO', 'COTIZADO', 'ENVIO DE COTIZACION'
    usuario                  VARCHAR(120) NOT NULL,
    comentario               TEXT NULL,
    fecha_registro           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_planobra_preregistro_filtros
    ON fija.planobra (id_estado_plan, id_empresa_colab, id_proyecto, id_subproyecto, fecha_creacion DESC);

CREATE INDEX IF NOT EXISTS idx_cotizacion_red_dual_visibilidad
    ON fija.cotizacion_red (flg_derivado_eecc, situacion, etapa);

CREATE INDEX IF NOT EXISTS idx_log_cotizacion_red_itemplan
    ON fija.log_cotizacion_red (itemplan, fecha_registro DESC);
```

### 8.2 Consulta SQL Base de Vista Dual (TDP vs. EECC)

```sql
SELECT
    p.itemplan,
    c.monto_mo AS montoMo,
    c.monto_mat AS montoMat,
    c.monto_total AS total,
    pr.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subProyecto,
    ec.empresa_colab_desc AS eecc,
    p.jefatura,
    p.region,
    p.estado_plan_desc AS estadoPlan,
    p.fecha_creacion::date AS fechaCreacion,
    TO_CHAR(p.fecha_creacion, 'DD/MM/YYYY') AS fechaCreacionDisplay,
    c.situacion,
    c.etapa,
    c.flg_derivado_eecc AS derivadoEecc,
    (c.s3_evidencia_key IS NOT NULL) AS tieneEvidencia
FROM fija.planobra p
INNER JOIN fija.cotizacion_red c ON c.itemplan = p.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = p.id_subproyecto
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = p.id_empresa_colab
WHERE p.id_estado_plan = 1
  AND (:itemplan IS NULL OR p.itemplan ILIKE '%' || :itemplan || '%')
  AND (:eeccId IS NULL OR p.id_empresa_colab = :eeccId)
  AND (:proyectoId IS NULL OR p.id_proyecto = :proyectoId)
  AND (:subProyectoId IS NULL OR p.id_subproyecto = :subProyectoId)
  AND (
      (:actorType = 'TDP' AND c.situacion <> 'PENDIENTE DE APROBACIÓN')
      OR
      (:actorType = 'EECC' AND c.flg_derivado_eecc = TRUE AND p.id_empresa_colab = :effectiveEeccId)
  )
ORDER BY p.fecha_creacion DESC, p.itemplan ASC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "agrupa"
    PROYECTO ||--o{ PLANOBRA : "clasifica"
    SUBPROYECTO ||--o{ PLANOBRA : "define alcance"
    EMPRESACOLAB ||--o{ PLANOBRA : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "gestiona cotizacion"
    PLANOBRA ||--o{ LOG_COTIZACION_RED : "audita movimientos"

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto FK
        int id_empresa_colab FK
        varchar jefatura
        varchar region
        smallint id_estado_plan
        varchar estado_plan_desc
        timestamp fecha_creacion
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        varchar situacion
        smallint etapa
        boolean flg_derivado_eecc
        varchar s3_evidencia_key
        timestamp fecha_modificacion
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        varchar itemplan FK
        varchar accion
        varchar usuario
        text comentario
        timestamp fecha_registro
    }

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
    }

    SUBPROYECTO {
        int id_subproyecto PK
        int id_proyecto FK
        varchar subproyecto_desc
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
    actor User as Gestor TDP / Contrata EECC
    participant UI as Angular 18 SPA (/reCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)
    participant S3 as Amazon S3 (Evidencias)

    User->>UI: Ingresa a REGISTRAR COTIZACIÓN (/reCoti)
    UI->>GW: GET /api/v1/fija/cotizaciones-red/registro/catalogos (JWT)
    GW->>MS: Valida firma JWT, expiración y Scopes
    alt Sesión caducada
        MS-->>GW: 401 Unauthorized (MSG-GLO-001)
        GW-->>UI: 401 Unauthorized
        UI-->>User: Redirige a login (MSG-GLO-001)
    else Sin permiso autorizado
        MS-->>GW: 403 Forbidden (MSG-GLO-002)
        GW-->>UI: 403 Forbidden
        UI-->>User: Bloqueo de acceso (MSG-GLO-002)
    else Autorizado (TDP o EECC)
        MS->>DB: Carga EECC, Proyectos y SubProyectos (readOnly = true)
        DB-->>MS: Catálogos (EECC restringida si actor == EECC)
        MS-->>UI: 200 OK (Renderiza 4 filtros superiores)
        User->>UI: Selecciona filtros y pulsa Buscar (btnBuscar)
        UI->>UI: Activa spnCargaGrilla y bloquea envíos duplicados
        UI->>GW: GET /api/v1/fija/cotizaciones-red/registro?proyectoId=12&page=0&size=15
        GW->>MS: Forward con claims ABAC (custom:tipo_actor, custom:eecc_id)
        MS->>MS: Aplica política dual (TDP excluye Etapa 4; EECC impone eecc_id y flg_derivado_eecc = TRUE)
        MS->>DB: SELECT planobra + cotizacion_red (id_estado_plan = 1, readOnly = true)
        DB-->>MS: Filas paginadas (16 columnas)
        MS->>MS: Calcula enviarMode, accionMode y puedeEnviarEecc por fila
        MS-->>UI: 200 OK (PageResponse)
        UI->>UI: Renderiza tblRegistroCotizacionRed (16 columnas, 15 Registros) y oculta spinner
        opt Descarga de evidencia (CON EVIDENCIA / APROBADO)
            User->>UI: Acciona descarga de evidencia en ENVIAR o SITUACIÓN
            UI->>GW: GET /api/v1/fija/cotizaciones-red/registro/{itemplan}/evidencia
            GW->>MS: Valida pertenencia ABAC al actor
            MS->>S3: Genera Presigned URL GET (TTL 300s)
            S3-->>MS: URL prefirmada temporal
            MS-->>UI: 200 OK (url)
            UI-->>User: Descarga directa del archivo de evidencia
        end
        opt Exportación Excel o CSV
            User->>UI: Clic en btnExportExcel o btnExportCsv
            UI->>GW: GET /api/v1/fija/cotizaciones-red/registro/export?format=XLSX
            GW->>MS: Forward con mismos filtros y reglas duales
            MS->>DB: Stream de registros filtrados
            MS-->>UI: 200 OK (Binario UTF-8 sanitizado)
            UI-->>User: Descarga directa del reporte
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing de Vista Dual y ABAC (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red/registro")
@RequiredArgsConstructor
public class RegistroCotizacionRedController {

    private final RegistroCotizacionQueryService queryService;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:registro_cotizacion_red:write', 'SCOPE_fija:eecc_registro_cotizacion_red:write', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<PageResponse<RegistroCotizacionItemDto>> consultar(
            @RequestParam(required = false) String itemplan,
            @RequestParam(required = false) Long eeccId,
            @RequestParam(required = false) Long proyectoId,
            @RequestParam(required = false) Long subProyectoId,
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        String actorType = jwt.getClaimAsString("custom:tipo_actor");
        boolean isEecc = "EECC".equalsIgnoreCase(actorType);
        Long effectiveEeccId = isEecc ? jwt.getClaim("custom:eecc_id") : eeccId;

        if (isEecc && effectiveEeccId == null) {
            throw new ForbiddenBusinessException("MSG-GLO-002",
                    "Acceso denegado. No dispone de los privilegios requeridos para esta operación.");
        }

        return ResponseEntity.ok(queryService.consultarVistaDual(
                actorType, itemplan, effectiveEeccId, proyectoId, subProyectoId, search, page, size));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC de `custom:tipo_actor` y `custom:eecc_id` en servidor impidiendo acceso de EECC a Etapa 1 o a expedientes de otras contratas (mitigación IDOR); autorización estricta antes de firmar Presigned URLs en S3 (TTL $\le 5\text{ min}$); neutralización contra *CSV/Excel Formula Injection* en exportaciones `.xlsx`/`.csv`.
* **Gobierno API:** Contratos versionados `/api/v1/...`, DTOs estrictamente `camelCase`, paginación controlada (`15`, `30`, `45`, `-1` con tope defensivo) y errores RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `X-Correlation-Id`, `traceId`, `actorType`, `effectiveEeccId` y `totalElements`, más métricas Micrometer de latencia $p95$ y volumen exportado, sin registrar credenciales ni PII.

---

## 11. Quality Gates Técnicos

- [x] Consultas paginadas, cascada de catálogos y exportaciones ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Pruebas de seguridad ABAC validando que una EECC no puede leer Etapa 1 (`flg_derivado_eecc = FALSE`), ni consultar/exportar registros de otra contrata manipulando `eeccId`, ni obtener evidencia S3 ajena.
- [x] Pruebas unitarias de matriz de banderas derivadas (`enviarMode`, `accionMode`, `puedeEnviarEecc`) cubriendo las 4 etapas + `APROBADO` tanto para TDP como para EECC.
- [x] Pruebas de contrato OpenAPI 3.0, RFC 7807 (`MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-097`) y exportación `.xlsx`/`.csv` UTF-8 sin corrupción de tildes ni *Formula Injection*.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
