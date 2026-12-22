---
id: "HU-FIJ-039"
title: "Especificación Técnica: Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-039 — Especificación Técnica: Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/bandejaCotizacionRed` (alias `/getBandejaCotizacionRed`, Permiso DB `432`, Padre `230`, controlador `cf_cotizacion/C_bandeja_consulta_cotizacion_red::index`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-039.md](HU-FIJ-039.md) | [HU-FIJ-039-funcional.md](HU-FIJ-039-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos iniciales, cascada dependiente `PROYECTO` → `SUBPROYECTO`, consulta paginada de 15 columnas (con carga inicial automática sobre rango de fechas predeterminado) y exportación streaming (`XLSX` / `CSV`) para la consola de solo lectura **`BANDEJA CONSULTA COTIZACION DE RED`**, garantizando:

1. **Operación Estrictamente No Mutacional (`@Transactional(readOnly = true)`, `RN-FIJ-017`):** Todas las consultas se ejecutan contra el *Reader Endpoint* de Amazon Aurora PostgreSQL; no se exponen endpoints de escritura (`POST`/`PUT`/`PATCH`/`DELETE`) en este módulo.
2. **Aislamiento ABAC de Empresa Colaboradora (`RN-FIJ-018`):** Cuando `custom:tipo_actor == "EECC"`, el controlador impone `effectiveEeccId = jwt.getClaim("custom:eecc_id")` ignorando cualquier valor `eeccId` enviado por el cliente (mitigación IDOR).
3. **Corrección TO-BE de `usuarioCotizacion` y `fechaCotizacion` (`RN-FIJ-018`):** El query resuelve la autoría exclusivamente a partir de columnas dedicadas de envío EECC (`usuario_cotizacion_eecc`, `fecha_cotizacion_eecc`) o mediante `LEFT JOIN LATERAL` al último evento `ENVIO_DE_COTIZACION` ejecutado por `tipo_actor = 'EECC'` en `fija.log_cotizacion_red`, devolviendo `null` cuando `situacion IN ('PDT. COTIZAR', 'COTIZADO')` y evitando que eventos TDP (`APROBACION`, `DEVOLUCION`, `RECHAZO`, `ENVIO_A_EECC`) contaminen el campo.
4. **Validación Cronológica y Cascada Resiliente (`RN-FIJ-020`):** Validación en servidor de `fechaInicio <= fechaFin` (`MSG-FIJ-066`) y rechazo de fechas posteriores a `LocalDate.now(ZoneId.of("America/Lima"))` (`MSG-FIJ-065`), además de endpoint desacoplado de subproyectos con mapeo de error `MSG-FIJ-070`.
5. **Sumatoria Presupuestal y Banderas de Acción Derivadas (`RN-FIJ-019`, `RN-FIJ-001`):** El DTO calcula `montoTotal = montoMo.add(montoMat)` con escala fija de 2 decimales (`BigDecimal`) y expone `tieneEvidencia = (situacion != PDT_COTIZAR)` junto a `puedeVerHistorial = true` para delegar acciones de fila a `HU-FIJ-299`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` sobre Eclipse Temurin 21 distroless, autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 / OIDC (Cognito / IdP corporativo), rate limiting por cliente. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Consultas paginadas, cascada de catálogos y exportaciones sobre *Read Replica* (`@Transactional(readOnly = true)`), migraciones con Flyway/Liquibase. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consulta proyecciones actualizadas por `telecom.fija.cotizacion-red.enviada-validacion.v1` (puebla `usuario_cotizacion_eecc` y `fecha_cotizacion_eecc` desde *Registro Cotización Red*) y `telecom.fija.cotizacion-red.dictaminada.v1` (actualiza `situacion` desde *Validar Cotización Red* sin sobrescribir autoría EECC), con DLT `.dlt`. |
| **Almacenamiento S3** | Amazon S3 (SSE-S3) | No manipulado directamente en `HU-FIJ-039`; la descarga controlada `.zip` referenciada desde `btnVerEvidencia` se implementa en `HU-FIJ-299`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Correlación vía `X-Correlation-Id`, métricas (`fija.consulta_cotizacion_red.latencia`, `fija.consulta_cotizacion_red.export.total`, `fija.catalogos.subproyectos.errores`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot 3 | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y ABAC:**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403`)
2. **Validación Cronológica de Rango de Fechas (`RN-FIJ-020`):**
   * Si `fechaInicio > hoy` o `fechaFin > hoy`: `ConsultaCotizacionRedValidator: code--> MSG-FIJ-065:message->No se permiten fechas futuras.` (`HTTP 400`)
   * Si `fechaInicio > fechaFin`: `ConsultaCotizacionRedValidator: code--> MSG-FIJ-066:message->La fecha inicio no puede ser mayor a la fecha fin.` (`HTTP 400`)
3. **Carga Dependiente en Cascada (`PROYECTO` → `SUBPROYECTO`):**
   * Ante fallo de lectura o proyecto no disponible: `CatalogoSubproyectoService: code--> MSG-FIJ-070:message->No se pudo obtener los subproyectos.` (`HTTP 500` / `404`)
4. **Consulta Paginada de 15 Columnas y Corrección TO-BE:**
   * Si `custom:tipo_actor == "EECC"`, fuerza `eeccId = custom:eecc_id`.
   * Cuando la consulta devuelve filas: retorna `HTTP 200 OK` con `messageCode: "MSG-FIJ-068"`.
   * Cuando la consulta no arroja filas: `ConsultaCotizacionRedQueryService: code--> MSG-FIJ-077:message->No se encontraron cotizaciones de red que coincidan con los filtros seleccionados.` (`HTTP 200 OK` con `content: []`, `totalElements: 0` y `messageCode: "MSG-FIJ-077"`).
5. **Exportación Streaming Segura (`XLSX` / `CSV`):**
   * Reutiliza el mismo predicado dinámico (`Specification`) que la consulta paginada, garantizando paridad exacta entre grilla y exportación. Neutraliza celdas que inicien con `=`, `+`, `-`, `@` anteponiendo apóstrofe (`'`) contra *CSV/Excel Formula Injection*.

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Query / Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/consulta/catalogos` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | Ninguno (devuelve 6 situaciones, proyectos, EECC [solo propia si actor es `EECC`] y rango `fechaInicio`/`fechaFin` predeterminado) | `200 OK` (`CatalogosConsultaCotizacionRedResponse`) |
| `GET` | `/api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | Path `proyectoId` (`Long`) | `200 OK` (`List<SubProyectoOptionDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-red/consulta` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | `situacion` (`PDT_COTIZAR`\|`COTIZADO`\|`PDT_VALIDAR`\|`APROBADO`\|`DEVUELTO`\|`CANCELAR_COTIZACION`), `itemplan` (`String`), `eeccId` (`Long`), `proyectoId` (`Long`), `subProyectoId` (`Long`), `fechaInicio` (`YYYY-MM-DD`, default inicio año), `fechaFin` (`YYYY-MM-DD`, default hoy), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`) | `200 OK` (`PageResponse<ConsultaCotizacionRedItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-red/consulta/export` | `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read` o `fija:admin:soporte` | Mismos filtros + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Consulta Paginada (Con Corrección TO-BE de `usuarioCotizacion`)

```json
{
  "content": [
    {
      "itemplan": "26-9999699704",
      "situacion": "COTIZADO",
      "montoMo": 73802.80,
      "montoMat": 0.00,
      "montoTotal": 73802.80,
      "proyecto": "OPEX DESPLIEGUE",
      "subproyecto": "RUTA APAGADO COBRE - 26",
      "eecc": "COBRA",
      "jefatura": "LIMA",
      "region": "LIMA",
      "estadoPlan": "CANCELADO",
      "fechaCreacion": "30/01/2026",
      "usuarioCotizacion": null,
      "fechaCotizacion": null,
      "puedeVerHistorial": true,
      "tieneEvidencia": true
    },
    {
      "itemplan": "26-9995679546",
      "situacion": "PDT. VALIDAR",
      "montoMo": 55.20,
      "montoMat": 13895.59,
      "montoTotal": 13950.79,
      "proyecto": "EMERGENCIAS DANO - STC",
      "subproyecto": "DANO EN RED HFC DESCONOCIDO - STC",
      "eecc": "TECHTRONIC",
      "jefatura": "PIURA",
      "region": "NOR ORIENTE",
      "estadoPlan": "PRE REGISTRO",
      "fechaCreacion": "18/12/2026",
      "usuarioCotizacion": "BRIGITTE ANELY SOTO MEZA",
      "fechaCotizacion": "19/12/2026",
      "puedeVerHistorial": true,
      "tieneEvidencia": true
    },
    {
      "itemplan": "26-9998694805",
      "situacion": "APROBADO",
      "montoMo": 1293.39,
      "montoMat": 0.00,
      "montoTotal": 1293.39,
      "proyecto": "EMERGENCIA ROBO",
      "subproyecto": "CAMARA SIN TAPA",
      "eecc": "COMFICA",
      "jefatura": "PIURA",
      "region": "NOR ORIENTE",
      "estadoPlan": "CANCELADO",
      "fechaCreacion": "18/06/2026",
      "usuarioCotizacion": "BRIGITTE ANELY SOTO MEZA",
      "fechaCotizacion": "25/07/2026",
      "puedeVerHistorial": true,
      "tieneEvidencia": true
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 3,
  "totalPages": 1,
  "messageCode": "MSG-FIJ-068"
}
```

### 6.2 Respuesta `400 Bad Request` — Rango de Fechas Inválido o Fecha Futura (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-date-range",
  "title": "Rango de fechas inválido",
  "status": 400,
  "detail": "La fecha inicio no puede ser mayor a la fecha fin.",
  "instance": "/api/v1/fija/cotizaciones-red/consulta",
  "code": "MSG-FIJ-066",
  "timestamp": "2026-12-21T16:35:00Z"
}
```

### 6.3 Respuesta `403 Forbidden` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/consulta",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T16:35:00Z"
}
```

### 6.4 Respuesta `404 Not Found` — Proyecto Inexistente en Cascada de Subproyectos

```json
{
  "type": "https://api.integratel.pe/errors/subproyectos-not-found",
  "title": "Subproyectos no disponibles",
  "status": 404,
  "detail": "No se pudo obtener los subproyectos.",
  "instance": "/api/v1/fija/catalogos/proyectos/999999/subproyectos",
  "code": "MSG-FIJ-070",
  "timestamp": "2026-12-21T16:35:00Z"
}
```

### 6.5 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la consulta o exportación en este momento.",
  "instance": "/api/v1/fija/cotizaciones-red/consulta",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:35:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Registro Cotización Red (`HU-FIJ-040`) → Aurora DB / Kafka** | Entrada previa | Transacción / Kafka `telecom.fija.cotizacion-red.enviada-validacion.v1` | Al enviar formalmente la EECC a validación (`PDT. VALIDAR`), actualiza atómicamente `situacion = 'PDT. VALIDAR'`, `usuario_cotizacion_eecc = <usuario_eecc>` y `fecha_cotizacion_eecc = CURRENT_TIMESTAMP`, e inserta evento `ENVIO_DE_COTIZACION` (`tipo_actor = 'EECC'`) en `fija.log_cotizacion_red`. |
| **Validar Cotización Red (`HU-FIJ-042`) → Aurora DB / Kafka** | Entrada previa | Transacción / Kafka `telecom.fija.cotizacion-red.dictaminada.v1` | Actualiza `situacion` a `APROBADO`, `DEVUELTO` o `CANCELAR COTIZACION` y registra bitácora TDP en `fija.log_cotizacion_red`, **sin modificar jamás** `usuario_cotizacion_eecc` ni `fecha_cotizacion_eecc`. |
| **Aurora PostgreSQL Reader → Angular SPA** | Lectura síncrona | `GET /api/v1/fija/cotizaciones-red/consulta` | Retorna las 15 columnas con paginación y `tieneEvidencia = (situacion != 'PDT. COTIZAR')`. |
| **Aurora PostgreSQL Reader → Browser (Exportación)** | Salida streaming | `GET /api/v1/fija/cotizaciones-red/consulta/export?format=XLSX\|CSV` | Genera binario streaming UTF-8 sanitizado sin persistencia temporal en S3. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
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
    -- Columnas dedicadas TO-BE para erradicar contaminación por Gestores TDP (RN-FIJ-018)
    usuario_cotizacion_eecc VARCHAR(120) NULL,
    fecha_cotizacion_eecc   TIMESTAMP WITHOUT TIME ZONE NULL,
    s3_evidencia_prefix     VARCHAR(500) NULL,
    fecha_modificacion      TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                  BIGSERIAL PRIMARY KEY,
    id_cotizacion_red       BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                VARCHAR(20) NOT NULL,
    accion                  VARCHAR(40) NOT NULL,   -- 'ENVIO_A_EECC', 'ACTUALIZACION_MONTO', 'ENVIO_DE_COTIZACION', 'APROBACION_DE_COTIZACION', 'DEVOLUCION_DE_COTIZACION', 'RECHAZO_DE_COTIZACION'
    tipo_actor              VARCHAR(10) NOT NULL CHECK (tipo_actor IN ('TDP', 'EECC')),
    usuario_nombre          VARCHAR(120) NOT NULL,
    comentario              TEXT NULL,
    fecha_accion            TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_cot_red_filtros_fecha
    ON fija.cotizacion_red (fecha_creacion DESC, situacion, id_empresa_colab);

CREATE INDEX IF NOT EXISTS idx_log_cot_red_ultimo_envio_eecc
    ON fija.log_cotizacion_red (id_cotizacion_red, fecha_accion DESC)
    WHERE accion = 'ENVIO_DE_COTIZACION' AND tipo_actor = 'EECC';
```

### 8.2 Consulta SQL Base con Resolución TO-BE de Autoría EECC (`LATERAL JOIN` Fallback)

```sql
SELECT
    cr.itemplan,
    cr.situacion,
    cr.monto_mo AS montoMo,
    cr.monto_mat AS montoMat,
    (cr.monto_mo + cr.monto_mat) AS montoTotal,
    p.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subproyecto,
    ec.empresa_colab_desc AS eecc,
    po.jefatura,
    po.region,
    po.estado_plan AS estadoPlan,
    TO_CHAR(cr.fecha_creacion, 'DD/MM/YYYY') AS fechaCreacion,
    CASE
        WHEN cr.situacion IN ('PDT. COTIZAR', 'COTIZADO') THEN NULL
        ELSE COALESCE(cr.usuario_cotizacion_eecc, eecc_envio.usuario_nombre)
    END AS usuarioCotizacion,
    CASE
        WHEN cr.situacion IN ('PDT. COTIZAR', 'COTIZADO') THEN NULL
        ELSE TO_CHAR(COALESCE(cr.fecha_cotizacion_eecc, eecc_envio.fecha_accion), 'DD/MM/YYYY')
    END AS fechaCotizacion,
    (cr.situacion <> 'PDT. COTIZAR') AS tieneEvidencia
FROM fija.cotizacion_red cr
INNER JOIN fija.planobra po ON po.itemplan = cr.itemplan
INNER JOIN fija.proyecto p ON p.id_proyecto = po.id_proyecto
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = po.id_subproyecto
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = cr.id_empresa_colab
LEFT JOIN LATERAL (
    SELECT l.usuario_nombre, l.fecha_accion
    FROM fija.log_cotizacion_red l
    WHERE l.id_cotizacion_red = cr.id_cotizacion_red
      AND l.accion = 'ENVIO_DE_COTIZACION'
      AND l.tipo_actor = 'EECC'
    ORDER BY l.fecha_accion DESC
    LIMIT 1
) eecc_envio ON cr.situacion NOT IN ('PDT. COTIZAR', 'COTIZADO')
WHERE cr.fecha_creacion >= :fechaInicio::timestamp
  AND cr.fecha_creacion < (:fechaFin::date + INTERVAL '1 day')
  AND (:situacion IS NULL OR cr.situacion = :situacion)
  AND (:itemplan IS NULL OR cr.itemplan ILIKE '%' || :itemplan || '%')
  AND (:eeccId IS NULL OR cr.id_empresa_colab = :eeccId)
  AND (:proyectoId IS NULL OR po.id_proyecto = :proyectoId)
  AND (:subProyectoId IS NULL OR po.id_subproyecto = :subProyectoId)
ORDER BY cr.fecha_creacion DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    PROYECTO ||--o{ PLANOBRA : "clasifica"
    SUBPROYECTO ||--o{ PLANOBRA : "parametriza"
    EMPRESACOLAB ||--o{ COTIZACION_RED : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "tiene cotizacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "audita movimientos"

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        varchar situacion
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        int id_empresa_colab FK
        timestamp fecha_creacion
        varchar usuario_cotizacion_eecc
        timestamp fecha_cotizacion_eecc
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

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto FK
        varchar jefatura
        varchar region
        varchar estado_plan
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
    actor User as Gestor TDP / Usuario EECC
    participant UI as Angular 18 SPA (/bandejaCotizacionRed)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    Note over User,DB: 1. Ingreso y Carga Inicial Automática sin pulsar CONSULTAR
    User->>UI: Ingresa a BANDEJA CONSULTA COTIZACION DE RED
    UI->>GW: GET /api/v1/fija/cotizaciones-red/consulta/catalogos (JWT)
    GW->>MS: Valida JWT y Scope (TDP read / EECC read / admin soporte)
    alt Sesión caducada o sin scope
        MS-->>GW: 401 (MSG-GLO-001) / 403 (MSG-GLO-002)
        GW-->>UI: Error RFC 7807
        UI-->>User: Bloqueo de acceso y notificación oficial
    else Autorizado
        MS->>DB: Consulta catálogos iniciales (readOnly = true)
        DB-->>MS: 6 situaciones, proyectos, EECC y fechas por defecto
        MS-->>UI: 200 OK (Fija cboEmpresaColaboradora si actor == EECC)
        UI->>GW: GET /api/v1/fija/cotizaciones-red/consulta?fechaInicio=2026-01-01&fechaFin=2026-12-21&page=0&size=15
        GW->>MS: Forward con claims ABAC (custom:tipo_actor, custom:eecc_id)
        MS->>MS: Valida fechas (MSG-FIJ-065/066) e impone eeccId si actor == EECC
        MS->>DB: SELECT 15 columnas resolviendo usuarioCotizacion EECC (TO-BE)
        DB-->>MS: PageResponse (15 registros + tieneEvidencia)
        MS-->>UI: 200 OK (MSG-FIJ-068)
        UI-->>User: Despliega grilla de 15 columnas y pie Showing X to Y of Z entries

        opt 2. Selección en Cascada PROYECTO -> SUBPROYECTO y Consulta Filtrada
            User->>UI: Selecciona PROYECTO en cboProyecto
            UI->>GW: GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos
            GW->>MS: Forward autenticado
            MS->>DB: Consulta subproyectos dependientes
            DB-->>MS: Lista de subproyectos (o error -> MSG-FIJ-070)
            MS-->>UI: 200 OK (Puebla cboSubProyecto)
            User->>UI: Selecciona filtros y pulsa CONSULTAR (btnConsultar)
            UI->>GW: GET /api/v1/fija/cotizaciones-red/consulta?situacion=PDT_VALIDAR&proyectoId=...&subProyectoId=...
            GW->>MS: Forward con ABAC
            MS->>DB: Consulta filtrada paginada
            DB-->>MS: Registros coincidentes (o vacío -> MSG-FIJ-077)
            MS-->>UI: 200 OK
        end

        opt 3. Exportación Streaming Excel (.xlsx) o CSV (.csv)
            User->>UI: Acciona btnExportExcel o btnExportCsv
            UI->>GW: GET /api/v1/fija/cotizaciones-red/consulta/export?format=XLSX
            GW->>MS: Forward con mismos filtros y ABAC
            MS->>DB: Stream cursor readOnly
            MS-->>UI: 200 OK (Binario UTF-8 sanitizado)
            UI-->>User: Descarga directa de archivo
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing ABAC y Validación de Fechas (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija")
@RequiredArgsConstructor
public class ConsultaCotizacionRedController {

    private static final ZoneId LIMA_ZONE = ZoneId.of("America/Lima");

    private final ConsultaCotizacionRedQueryService queryService;
    private final CatalogoProyectoQueryService catalogoService;

    @GetMapping("/cotizaciones-red/consulta")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_cotizacion_red:read', 'SCOPE_fija:eecc_consulta_cotizacion_red:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<PageResponse<ConsultaCotizacionRedItemDto>> consultar(
            @RequestParam(required = false) SituacionCotizacionRedEnum situacion,
            @RequestParam(required = false) String itemplan,
            @RequestParam(required = false) Long eeccId,
            @RequestParam(required = false) Long proyectoId,
            @RequestParam(required = false) Long subProyectoId,
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate fechaInicio,
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate fechaFin,
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        LocalDate today = LocalDate.now(LIMA_ZONE);
        if (fechaInicio.isAfter(today) || fechaFin.isAfter(today)) {
            throw new BusinessValidationException("MSG-FIJ-065", "No se permiten fechas futuras.");
        }
        if (fechaInicio.isAfter(fechaFin)) {
            throw new BusinessValidationException("MSG-FIJ-066", "La fecha inicio no puede ser mayor a la fecha fin.");
        }

        boolean isEecc = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"));
        Long effectiveEeccId = isEecc ? jwt.getClaim("custom:eecc_id") : eeccId;

        return ResponseEntity.ok(queryService.consultar(
                situacion, itemplan, effectiveEeccId, proyectoId, subProyectoId,
                fechaInicio, fechaFin, search, page, size));
    }

    @GetMapping("/catalogos/proyectos/{proyectoId}/subproyectos")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_cotizacion_red:read', 'SCOPE_fija:eecc_consulta_cotizacion_red:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<List<SubProyectoOptionDto>> listarSubproyectos(@PathVariable Long proyectoId) {
        return ResponseEntity.ok(catalogoService.listarSubproyectosActivos(proyectoId));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC de `effectiveEeccId` en servidor impidiendo ataques IDOR por manipulación de query params; ausencia total de endpoints mutacionales en esta consola (`RN-FIJ-017`); neutralización anti *Formula Injection* en exportaciones `.xlsx`/`.csv`; secretos y credenciales gestionados en AWS Secrets Manager sin texto plano.
* **Gobierno API / Genesis:** Rutas REST versionadas `/api/v1/...`, contratos JSON en `camelCase`, errores estandarizados en RFC 7807 (`application/problem+json`), validación estricta de `LocalDate` en zona horaria `America/Lima`.
* **CoE Observabilidad:** Logs estructurados JSON con `traceId`, `X-Correlation-Id`, `actorType`, `effectiveEeccId`, `totalElements` y `messageCode`, excluyendo datos sensibles y exponiendo métricas Micrometer hacia CloudWatch/Prometheus.
* **CoE Frontend (Angular 18+):** `PermissionGuard` + directiva `*hasPermission`, `FormGroup` con `valueChanges` + `switchMap` para la cascada `PROYECTO` → `SUBPROYECTO`, Signals para carga inicial automática y debounce de 300 ms en `txtBuscarRegistros`.

---

## 11. Quality Gates Técnicos

- [x] Consultas, cascada de subproyectos y exportaciones enrutadas a Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Prueba de seguridad ABAC verificando que un usuario EECC no puede leer ni exportar registros de otra contrata alterando `eeccId`.
- [x] Prueba de regresión TO-BE validando que `usuarioCotizacion` y `fechaCotizacion` muestran exclusivamente al usuario EECC del envío a validación (`PDT. VALIDAR`), permanecen `null` en `PDT. COTIZAR`/`COTIZADO` y no se sobrescriben tras `APROBADO`, `DEVUELTO` o `CANCELAR COTIZACION`.
- [x] Pruebas de validación de fechas (`MSG-FIJ-065`, `MSG-FIJ-066`), cascada fallida (`MSG-FIJ-070`), consulta vacía (`MSG-FIJ-077`) y exportación UTF-8 sin *Formula Injection*.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
