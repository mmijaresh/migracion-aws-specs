---
id: "HU-FIJ-033"
title: "Especificación Técnica: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-033 — Especificación Técnica: Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getBandejaCotizacionIndividual` (Permiso DB `182`, Padre `230`, controlador `cf_cotizacion/C_bandeja_cotizacion_individual`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-033.md](HU-FIJ-033.md) | [HU-FIJ-033-funcional.md](HU-FIJ-033-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos, consulta paginada de 19 columnas, inspección rápida de identificadores (`CODIGO` / `SISEGO`) y exportación tabular (`XLSX` / `CSV`) para la **Bandeja Cotización Individual (Sisegos)** (`COTIZACIÓN INDIVIDUAL`), respetando estrictamente:

1. **Operación de Solo Lectura en Consulta (`@Transactional(readOnly = true)`):** Enrutamiento hacia Aurora PostgreSQL Reader Endpoint; la carga inicial de pantalla solo invoca `/catalogos` (sin consulta pesada inicial hasta accionar `CONSULTAR`).
2. **Aislamiento ABAC de Contrata (`RN-FIJ-017`):** Cuando `custom:tipo_actor == "EECC"`, el servicio impone `effectiveEeccId = jwt.getClaim("custom:eecc_id")` sobrescribiendo cualquier parámetro `eeccId` enviado en query string (mitigación IDOR).
3. **Banderas Derivadas de Acción y Rechazo (`RN-FIJ-001`, `RN-FIJ-026`):** El DTO calcula en servidor `puedeEditar = (estado == PDT_COTIZACION && actor == EECC)` y adjunta el objeto `ultimoRechazo` (`usuario`, `fecha`, `observacion`) desde el log de validación cuando `statusBandejaConfirmacion == RECHAZADO_EN_BANDEJA_CONFIRMACION`.
4. **Filtros Enumerados Cerrados:** Validación estricta vía Bean Validation para `subProyecto` $\in$ `{EMPRESAS, NEGOCIO, MAYORISTA}` y `situacion` $\in$ `{PDT_COTIZACION, PDT_APROBACION, PDT_CONFIRMACION}`.
5. **Exportación Streaming UTF-8 Segura:** Generación en streaming (`SXSSFWorkbook` para `.xlsx` y CSV UTF-8 con neutralización contra *Formula Injection* ante `=`, `+`, `-`, `@`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion`, autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ (Reader Endpoint) | Consultas paginadas y exportaciones sobre *Read Replica* (`@Transactional(readOnly = true)`). |
| **Mensajería Kafka** | Amazon MSK | Esta historia **no publica eventos de mutación**; consulta el estado actualizado por eventos previos `fija.cotizacion.sisego-enviada.v1` (`HU-FIJ-034`), `fija.cotizacion.sisego-validada.v1` (`HU-FIJ-298`) y `fija.websmart.sisego-respuesta.v1`. |
| **Observabilidad** | OpenTelemetry + CloudWatch / Prometheus | Trazas distribuidas (`traceId`), métricas Micrometer (`fija.cotizacion_individual.consulta.duracion`, `fija.cotizacion_individual.export.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conexiones DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y errores bajo `{Servicio}: code--> {code}:message->{message}` encapsulado en RFC 7807 (`application/problem+json`):

1. **Validación de Seguridad OAuth2 y ABAC:**
   * `AuthFilter: code--> MSG-FIJ-761:message->Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-FIJ-762:message->Acceso denegado: No cuenta con permisos para acceder a la Bandeja Cotización Individual (Sisegos).` (`HTTP 403`)
2. **Validación de Filtros y Consulta Paginada (19 Columnas):**
   * Valida enums cerrados (`subProyecto`, `situacion`, `statusBandejaConfirmacion`). Si recibe valores fuera de catálogo retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Si `custom:tipo_actor == "EECC"`, sobreescribe `eeccId` con `custom:eecc_id`.
   * Cuando la consulta no arroja filas: `CotizacionIndividualQueryService: code--> MSG-FIJ-763:message->No se encontraron cotizaciones individuales que coincidan con los filtros ingresados.` (`HTTP 200 OK` con `content: []`, `totalElements: 0` y `messageCode: "MSG-FIJ-763"`).
3. **Exportación Tabular (`.xlsx` / `.csv`):**
   * Reutiliza la misma `Specification<CotizacionSisegoEntity>` que la grilla para garantizar paridad exacta (excluyendo la columna interactiva `ACCIÓN`, incorporando la observación de rechazo como columna informativa si aplica).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Query / Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/individual/catalogos` | `fija:cotizacion_sisego:write` o `read` | Ninguno (fija EECC única si el actor es `EECC`) | `200 OK` (`CatalogosCotizacionIndividualResponse`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/individual` | `fija:cotizacion_sisego:write` o `read` | `subProyecto` (`EMPRESAS`\|`NEGOCIO`\|`MAYORISTA`), `situacion` (`PDT_COTIZACION`\|`PDT_APROBACION`\|`PDT_CONFIRMACION`), `eeccId` (`Long`), `jefatura` (`String`), `statusBandejaConfirmacion` (`APROBADO`\|`RECHAZADO`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`) | `200 OK` (`PageResponse<CotizacionIndividualItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/resumen` | `fija:cotizacion_sisego:write` o `read` | Path `codigoCl` (ej. `CL-480672`) | `200 OK` (`ResumenIdentificadorSisegoDto`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/individual/export` | `fija:cotizacion_sisego:write` o `read` | Mismos filtros + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 500)

### 6.1 Respuesta `200 OK` — Consulta Paginada (Casos Reales: `PDT COTIZACIÓN`, `Rechazado en Bandeja de Confirmación` y `PDT APROBACIÓN` / `BANDEJA ROBOT`)

```json
{
  "content": [
    {
      "codigo": "CL-480672",
      "subproyecto": "EMPRESAS",
      "sisego": "2025-05-359071",
      "eecc": "COBRA",
      "mdf": "MOU1",
      "distrito": "SANTIAGO DE SURCO",
      "jefatura": "LIMA",
      "tipoSisego": "PRINCIPAL",
      "costoMat": 0,
      "costoMo": 0,
      "clasificacion": "Estudio Especial Gris",
      "fechaCreacion": "2025-05-07 00:27:21",
      "bandeja": "BANDEJA EECC",
      "bandConfirmacion": null,
      "fechaEnvioCotizacion": null,
      "usuarioEnvioCotizacion": null,
      "estado": "PDT COTIZACIÓN",
      "paquetizado": "NO",
      "puedeEditar": true,
      "ultimoRechazo": null
    },
    {
      "codigo": "CL-441180",
      "subproyecto": "EMPRESAS",
      "sisego": "2024-12-383707",
      "eecc": "DOMINION",
      "mdf": "ARAR",
      "distrito": "AREQUIPA",
      "jefatura": "AREQUIPA",
      "tipoSisego": "PRINCIPAL",
      "costoMat": 4800,
      "costoMo": 5063,
      "clasificacion": "Estudio Especial Gris",
      "fechaCreacion": "2025-11-17 16:27:49",
      "bandeja": "BANDEJA EECC",
      "bandConfirmacion": "Rechazado en Bandeja de Confirmación",
      "fechaEnvioCotizacion": null,
      "usuarioEnvioCotizacion": null,
      "estado": "PDT COTIZACIÓN",
      "paquetizado": "NO",
      "puedeEditar": true,
      "ultimoRechazo": {
        "usuario": "GESTOR_TDP_01",
        "fecha": "2025-11-18 09:15:20",
        "observacion": "Revisar metrado de canalización y adjuntar KMZ actualizado."
      }
    },
    {
      "codigo": "CL-320145",
      "subproyecto": "EMPRESAS",
      "sisego": "2020-11-198234",
      "eecc": "LARI",
      "mdf": "CRU0",
      "distrito": "CHORRILLOS",
      "jefatura": "LIMA",
      "tipoSisego": "RESPALDO",
      "costoMat": 1897,
      "costoMo": 6837,
      "clasificacion": "NAP Express",
      "fechaCreacion": "2020-11-29 14:10:02",
      "bandeja": "BANDEJA ROBOT",
      "bandConfirmacion": null,
      "fechaEnvioCotizacion": "2020-12-01 18:07:50",
      "usuarioEnvioCotizacion": "ROBOT COTIZACION",
      "estado": "PDT APROBACIÓN",
      "paquetizado": "NO",
      "puedeEditar": false,
      "ultimoRechazo": null
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 3,
  "totalPages": 1,
  "messageCode": null
}
```

### 6.2 Respuesta `400 Bad Request` — Filtro Fuera de Catálogo (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-filter",
  "title": "Parámetro de filtro inválido",
  "status": 400,
  "detail": "El parámetro 'subProyecto' solo admite los valores: EMPRESAS, NEGOCIO, MAYORISTA.",
  "instance": "/api/v1/fija/cotizaciones-sisego/individual",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T16:00:00Z"
}
```

### 6.3 Respuesta `403 Forbidden` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: No cuenta con permisos para acceder a la Bandeja Cotización Individual (Sisegos).",
  "code": "MSG-FIJ-762",
  "timestamp": "2026-12-21T16:00:00Z"
}
```

### 6.4 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la consulta o exportación en este momento.",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:00:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Web Smart → HubLean** | Entrada previa | API / Kafka `fija.websmart.sisego-solicitado.v1` | Crea solicitud en `fija.cotizacion_sisego` con `estado = 'PDT COTIZACIÓN'`, `costo_mat = 0`, `costo_mo = 0`, `bandeja = 'BANDEJA EECC'`. |
| **Formulario Cotización (`HU-FIJ-034`) → HubLean** | Actualización previa | Kafka `fija.cotizacion.sisego-enviada.v1` | Actualiza `costo_mat`, `costo_mo` y cambia `estado` a `PDT CONFIRMACIÓN` (dejando `band_confirmacion`, `fecha_envio_cotizacion` y `usuario_envio_cotizacion` en `NULL`). |
| **Validación Sisegos (`HU-FIJ-298`) → HubLean** | Actualización previa | Kafka `fija.cotizacion.sisego-validada.v1` | Al confirmar: marca `band_confirmacion = 'Aprobado en Bandeja de Confirmación'`, puebla fecha/usuario envío y pasa a `PDT APROBACIÓN`. Al rechazar: registra `cotizacion_sisego_validacion_log` y retorna a `PDT COTIZACIÓN` con `Rechazado en Bandeja de Confirmación`. |
| **HubLean → Browser (Exportación)** | Salida streaming | `GET /export?format=XLSX\|CSV` | Genera binario en memoria acotada sin persistir en S3; neutraliza fórmulas peligrosas. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego (
    id_cotizacion            BIGSERIAL PRIMARY KEY,
    codigo_cl                VARCHAR(20) NOT NULL UNIQUE,   -- Formato: CL-XXXXXX
    codigo_sisego            VARCHAR(40) NOT NULL,          -- Ej: 2025-05-359071
    segmento_subproyecto     VARCHAR(20) NOT NULL
        CHECK (segmento_subproyecto IN ('EMPRESAS', 'NEGOCIO', 'MAYORISTA')),
    id_empresa_colab         INTEGER NOT NULL,
    codigo_mdf               VARCHAR(20) NOT NULL,
    distrito                 VARCHAR(100) NOT NULL,
    jefatura                 VARCHAR(60) NOT NULL,
    tipo_sisego              VARCHAR(30) NOT NULL,          -- 'PRINCIPAL' | 'RESPALDO'
    costo_mat                NUMERIC(14,2) NOT NULL DEFAULT 0,
    costo_mo                 NUMERIC(14,2) NOT NULL DEFAULT 0,
    clasificacion            VARCHAR(120) NULL,
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    bandeja                  VARCHAR(30) NOT NULL DEFAULT 'BANDEJA EECC',
    band_confirmacion        VARCHAR(60) NULL,              -- 'Aprobado en Bandeja de Confirmación' | 'Rechazado en Bandeja de Confirmación'
    fecha_envio_cotizacion   TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_envio_cotizacion VARCHAR(100) NULL,             -- Operador o 'ROBOT COTIZACION'
    estado                   VARCHAR(30) NOT NULL
        CHECK (estado IN ('PDT COTIZACIÓN', 'PDT CONFIRMACIÓN', 'PDT APROBACIÓN', 'APROBADO', 'RECHAZADO')),
    flg_paquetizado          BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_validacion_log (
    id_log                   BIGSERIAL PRIMARY KEY,
    id_cotizacion            BIGINT NOT NULL REFERENCES fija.cotizacion_sisego(id_cotizacion),
    accion                   VARCHAR(30) NOT NULL,          -- 'APROBADO' | 'RECHAZADO'
    usuario_gestor           VARCHAR(100) NOT NULL,
    fecha_accion             TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    observacion              TEXT NULL
);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_filtros
    ON fija.cotizacion_sisego (segmento_subproyecto, estado, id_empresa_colab, jefatura, band_confirmacion);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_valid_log_cot
    ON fija.cotizacion_sisego_validacion_log (id_cotizacion, fecha_accion DESC);
```

### 8.2 Consulta SQL Base con Último Rechazo (`LATERAL JOIN`)

```sql
SELECT
    c.codigo_cl AS codigo,
    c.segmento_subproyecto AS subproyecto,
    c.codigo_sisego AS sisego,
    ec.empresa_colab_desc AS eecc,
    c.codigo_mdf AS mdf,
    c.distrito,
    c.jefatura,
    c.tipo_sisego AS tipoSisego,
    c.costo_mat AS costoMat,
    c.costo_mo AS costoMo,
    c.clasificacion,
    TO_CHAR(c.fecha_creacion, 'YYYY-MM-DD HH24:MI:SS') AS fechaCreacion,
    c.bandeja,
    c.band_confirmacion AS bandConfirmacion,
    TO_CHAR(c.fecha_envio_cotizacion, 'YYYY-MM-DD HH24:MI:SS') AS fechaEnvioCotizacion,
    c.usuario_envio_cotizacion AS usuarioEnvioCotizacion,
    c.estado,
    CASE WHEN c.flg_paquetizado THEN 'SI' ELSE 'NO' END AS paquetizado,
    lr.usuario_gestor AS rechazoUsuario,
    TO_CHAR(lr.fecha_accion, 'YYYY-MM-DD HH24:MI:SS') AS rechazoFecha,
    lr.observacion AS rechazoObservacion
FROM fija.cotizacion_sisego c
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = c.id_empresa_colab
LEFT JOIN LATERAL (
    SELECT l.usuario_gestor, l.fecha_accion, l.observacion
    FROM fija.cotizacion_sisego_validacion_log l
    WHERE l.id_cotizacion = c.id_cotizacion
      AND l.accion = 'RECHAZADO'
    ORDER BY l.fecha_accion DESC
    LIMIT 1
) lr ON c.band_confirmacion = 'Rechazado en Bandeja de Confirmación'
WHERE (:subProyecto IS NULL OR c.segmento_subproyecto = :subProyecto)
  AND (:situacion IS NULL OR c.estado = :situacion)
  AND (:eeccId IS NULL OR c.id_empresa_colab = :eeccId)
  AND (:jefatura IS NULL OR c.jefatura = :jefatura)
  AND (:statusConfirmacion IS NULL OR c.band_confirmacion = :statusConfirmacion)
ORDER BY c.fecha_creacion DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "asigna contrata"
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_VALIDACION_LOG : "registra dictamenes"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        varchar segmento_subproyecto
        int id_empresa_colab FK
        varchar codigo_mdf
        varchar distrito
        varchar jefatura
        varchar tipo_sisego
        numeric costo_mat
        numeric costo_mo
        varchar clasificacion
        timestamp fecha_creacion
        varchar bandeja
        varchar band_confirmacion
        timestamp fecha_envio_cotizacion
        varchar usuario_envio_cotizacion
        varchar estado
        boolean flg_paquetizado
    }

    COTIZACION_SISEGO_VALIDACION_LOG {
        bigint id_log PK
        bigint id_cotizacion FK
        varchar accion
        varchar usuario_gestor
        timestamp fecha_accion
        text observacion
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
    actor User as EECC (Principal) / Gestor TDP
    participant UI as Angular 18 SPA (/getBandejaCotizacionIndividual)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Ingresa a COTIZACIÓN INDIVIDUAL
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/individual/catalogos (JWT)
    GW->>MS: Valida firma JWT y Scope (write o read)
    alt Sin scope autorizado
        MS-->>GW: 403 Forbidden (MSG-FIJ-762)
        GW-->>UI: 403 Forbidden
        UI-->>User: Alerta de acceso denegado (MSG-FIJ-762)
    else Autorizado
        MS->>DB: Carga catálogos de 5 filtros (readOnly = true)
        DB-->>MS: 3 Subproyectos, 3 Situaciones, EECC, Jefaturas, Status Confirmación
        MS-->>UI: 200 OK (Renderiza solo los 5 filtros sin grilla precargada)
        User->>UI: Selecciona filtros y acciona CONSULTAR (btnConsultar)
        UI->>UI: Activa spnCargaConsulta y deshabilita btnConsultar
        UI->>GW: GET /api/v1/fija/cotizaciones-sisego/individual?subProyecto=EMPRESAS&situacion=PDT_COTIZACION&page=0&size=15
        GW->>MS: Forward con claims ABAC (custom:tipo_actor, custom:eecc_id)
        MS->>MS: Si actor == EECC impone eeccId = custom:eecc_id (RN-FIJ-017)
        MS->>DB: SELECT cotizacion_sisego + LATERAL JOIN ultimo rechazo (readOnly = true)
        DB-->>MS: Registros paginados (19 columnas + bandera puedeEditar)
        MS-->>UI: 200 OK (PageResponse)
        UI->>UI: Renderiza tblCotizacionIndividual (19 columnas, 15 Filas) y oculta spinner
        opt Exportación Excel o CSV
            User->>UI: Clic en btnExportExcel o btnExportCsv
            UI->>GW: GET /api/v1/fija/cotizaciones-sisego/individual/export?format=XLSX
            GW->>MS: Forward con mismos filtros y ABAC
            MS->>DB: Stream de resultados filtrados
            MS-->>UI: 200 OK (Binario UTF-8 sanitizado)
            UI-->>User: Descarga directa del archivo
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing ABAC (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-sisego/individual")
@RequiredArgsConstructor
public class CotizacionIndividualController {

    private final CotizacionIndividualQueryService queryService;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:write', 'SCOPE_fija:cotizacion_sisego:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<PageResponse<CotizacionIndividualItemDto>> consultar(
            @RequestParam(required = false) SubProyectoSisegoEnum subProyecto,
            @RequestParam(required = false) SituacionCotizacionEnum situacion,
            @RequestParam(required = false) Long eeccId,
            @RequestParam(required = false) String jefatura,
            @RequestParam(required = false) StatusConfirmacionEnum statusBandejaConfirmacion,
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        boolean isEecc = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"));
        Long effectiveEeccId = isEecc ? jwt.getClaim("custom:eecc_id") : eeccId;
        boolean canEditScope = jwt.getClaimAsStringList("scope").contains("fija:cotizacion_sisego:write");

        return ResponseEntity.ok(queryService.consultar(
                subProyecto, situacion, effectiveEeccId, jefatura,
                statusBandejaConfirmacion, search, page, size, isEecc && canEditScope));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC en servidor (`effectiveEeccId`) impidiendo lectura cruzada de otras contratas; validación de bandera `puedeEditar` tanto en UI como en backend (`HU-FIJ-034`); sanitización anti *Formula Injection* en exportaciones `.xlsx`/`.csv`.
* **Gobierno API:** Contratos versionados `/api/v1/...`, DTOs estrictamente `camelCase`, errores RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON con `traceId`, `actorType`, `eeccId` y `totalElements`, excluyendo datos personales sensibles.

---

## 11. Quality Gates Técnicos

- [x] Consultas y exportaciones ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Prueba de seguridad ABAC validando que una EECC no puede leer ni exportar registros de otra contrata manipulando `eeccId`.
- [x] Verificación de cálculo de `puedeEditar` (`true` solo para EECC en `PDT COTIZACIÓN`) y `ultimoRechazo` vía `LATERAL JOIN`.
- [x] Pruebas de contrato OpenAPI y exportación `.xlsx`/`.csv` UTF-8 sin corrupción de tildes ni *Formula Injection*.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
