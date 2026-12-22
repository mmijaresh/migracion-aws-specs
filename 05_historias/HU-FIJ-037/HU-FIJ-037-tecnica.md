---
id: "HU-FIJ-037"
title: "Especificación Técnica: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-034"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-037 — Especificación Técnica: Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getBandejaValidCotizacion` (Permiso DB `187`, Padre `230`, controlador `cf_cotizacion/C_bandeja_validacion_cotizacion::index`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-037.md](HU-FIJ-037.md) | [HU-FIJ-037-funcional.md](HU-FIJ-037-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos de filtros, consulta inicial automática y filtrada paginada de 12 columnas, y exportación tabular (`XLSX` / `CSV`) para la consola **Bandeja Validación Cotización Sisegos** (`CONFIRMAR COTIZACIÓN`), garantizando:

1. **Seguridad OAuth2 + ABAC SoD Exclusivo TDP (`RN-GLO-001`, `RN-GLO-002` / `SOD-FIJ-001`):** Autorización estricta en backend y API Gateway exigiendo scope `fija:cotizacion_sisego:validate` (o `fija:admin:soporte`), `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Toda petición con `custom:tipo_actor == "EECC"` se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-792`).
2. **Carga Inicial Automática de `PDT CONFIRMACIÓN` (`RN-FIJ-001`):** Al montar el componente Angular 18+, el frontend invoca en paralelo `/catalogos` y `GET /validacion?page=0&size=15` (sin filtros opcionales), devolviendo exclusivamente registros con `estado = 'PDT CONFIRMACIÓN'` ordenados por `fecha_creacion DESC` sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
3. **Integridad Aritmética Económica (`RN-FIJ-019`):** El modelo relacional y el DTO garantizan la consistencia exacta `total = costoMat + costoMo` mediante columna generada en base de datos (`GENERATED ALWAYS AS (costo_mat + costo_mo) STORED`) y validación en proyección, exponiendo los montos sin pérdida de precisión.
4. **Filtros Validados y Búsqueda Rápida:** Enum cerrado para `subProyecto` (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`), validación de `eeccId` y `jefatura`, y soporte de búsqueda rápida textual `search` (código `CL`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`) además de filtrado reactivo local en cliente.
5. **Exportación Streaming UTF-8 Segura:** Generación en streaming (`SXSSFWorkbook` para `.xlsx` y CSV UTF-8 con BOM opcional) neutralizando *Formula Injection* (`=`, `+`, `-`, `@`, `\t`, `\r`) y reutilizando el mismo `Specification<CotizacionSisegoEntity>` de la consulta paginada.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (imagen Eclipse Temurin 21 distroless), autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (IdP corporativo), rate limiting y Security Headers CoE (`HSTS`, `CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: sameorigin`). |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Consultas paginadas y exportaciones bajo `@Transactional(readOnly = true)` con índice parcial sobre `estado = 'PDT CONFIRMACIÓN'`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consulta la proyección alimentada por `telecom.fija.cotizacion-sisego-enviada.v1` (`HU-FIJ-034`) y depurada por `telecom.fija.cotizacion-sisego-validada.v1` (`HU-FIJ-298`) bajo CloudEvents v1.0. |
| **Almacenamiento S3** | Amazon S3 (No accedido directamente en consulta) | Los 3 adjuntos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS KMZ`) referenciados por la acción `btnDescargarZip` se resuelven en `HU-FIJ-297`. |
| **Observabilidad** | OpenTelemetry + New Relic / CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, Golden Signals (latencia, tráfico, errores, saturación) y métricas Micrometer (`fija.validacion_cotizacion.consulta.duracion`, `fija.validacion_cotizacion.sod_denegado.total`, `fija.validacion_cotizacion.export.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/contenedor en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader Endpoint | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC para validar claims SoD | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta P2 a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza los logs estructurados y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}`, serializadas en RFC 7807 (`application/problem+json`) alineado al catálogo de errores del CoE Gobierno de API (`SEC1001`, `SVC1013`, `SVC0003`, `SVR1000`):

1. **Validación de Sesión OAuth2 y Bloqueo SoD (`SOD-FIJ-001`):**
   * `AuthFilter: code--> MSG-FIJ-791:message->Su sesión ha caducado. Ingrese nuevamente para continuar.` (`HTTP 401`, `exceptionId: SEC1001`).
   * `SodSecurityGuard: code--> MSG-FIJ-792:message->Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.` (`HTTP 403`, `exceptionId: SVC1013`). Se registra evento de auditoría de seguridad con `sub`, `tipoActor` y `traceId`.
2. **Validación de Filtros y Consulta Paginada (12 Columnas):**
   * Impone invariante en servidor `estado = 'PDT CONFIRMACIÓN'` (nunca aceptado como parámetro modificable por cliente para evitar fuga de expedientes en otros estados).
   * Valida `subProyecto` contra el enum cerrado `{EMPRESAS, NEGOCIO, MAYORISTA}` y `size` $\in \{15, 30, 45, -1\}$ (tope de seguridad en `-1`: máximo `5000` filas). Valores inválidos retornan `HTTP 400 Bad Request` (`SVC0003`).
   * Si no existen coincidencias: `ValidacionCotizacionQueryService: code--> MSG-FIJ-793:message->No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados.` (`HTTP 200 OK` con `content: []`, `totalElements: 0` y `messageCode: "MSG-FIJ-793"`).
3. **Exportación Tabular Streaming (`XLSX` / `CSV`):**
   * Ejecuta la misma `Specification` que la grilla, omitiendo la columna de controles `ACCIÓN` y exportando las 11 columnas informativas (`CÓDIGO`, `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `FECHA CREACIÓN`, `ESTADO`) con sanitización de celdas potencialmente ejecutables.

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope / Política ABAC | Parámetros Query / Headers | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/validacion/catalogos` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` | Header `Authorization: Bearer <JWT>`, `X-Correlation-Id` | `200 OK` (`CatalogosValidacionCotizacionResponse`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/validacion` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` | `subProyecto` (`EMPRESAS`\|`NEGOCIO`\|`MAYORISTA`), `eeccId` (`Integer`), `jefatura` (`String`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, default `15`; valores `15`\|`30`\|`45`\|`-1`), `sort` (`String`, default `fechaCreacion,desc`) | `200 OK` (`PageResponse<ValidacionCotizacionItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/validacion/export` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` | Mismos filtros (`subProyecto`, `eeccId`, `jefatura`, `search`) + `format` (`XLSX`\|`CSV`, obligatorio) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 500)

### 6.1 Respuesta `200 OK` — Carga Inicial Automática / Consulta Paginada (Datos Corroborados)

```json
{
  "content": [
    {
      "codigo": "CL-487642",
      "subproyecto": "EMPRESAS",
      "sisego": "2026-12-385651",
      "eecc": "DOMINION",
      "mdf": "ARAR",
      "jefatura": "AREQUIPA",
      "costoMat": 5053,
      "costoMo": 14338,
      "total": 19391,
      "fechaCreacion": "2026-12-18 10:16:43",
      "estado": "PDT CONFIRMACIÓN",
      "accionesDisponibles": {
        "puedeConfirmar": true,
        "puedeRechazar": true,
        "puedeDescargarZip": true,
        "puedeVerDetalle": true
      }
    },
    {
      "codigo": "CL-587632",
      "subproyecto": "EMPRESAS",
      "sisego": "2026-12-385696",
      "eecc": "TECHTRONIC",
      "mdf": "LACH",
      "jefatura": "CHICLAYO",
      "costoMat": 23426,
      "costoMo": 36821,
      "total": 60247,
      "fechaCreacion": "2026-12-17 11:57:58",
      "estado": "PDT CONFIRMACIÓN",
      "accionesDisponibles": {
        "puedeConfirmar": true,
        "puedeRechazar": true,
        "puedeDescargarZip": true,
        "puedeVerDetalle": true
      }
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 2,
  "totalPages": 1,
  "messageCode": null
}
```

### 6.2 Respuesta `400 Bad Request` — Filtro Fuera de Catálogo (RFC 7807 + CoE API)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-filter",
  "title": "Parámetro de filtro inválido",
  "status": 400,
  "detail": "El parámetro 'subProyecto' solo admite los valores: EMPRESAS, NEGOCIO, MAYORISTA.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion",
  "exceptionId": "SVC0003",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Expirada (`MSG-FIJ-791`)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Ingrese nuevamente para continuar.",
  "exceptionId": "SEC1001",
  "code": "MSG-FIJ-791",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Bloqueo SoD EECC / Sin Permiso (`MSG-FIJ-792`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-sod",
  "title": "Acceso Denegado (SOD-FIJ-001)",
  "status": 403,
  "detail": "Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.",
  "exceptionId": "SVC1013",
  "code": "MSG-FIJ-792",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.5 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la consulta o exportación en este momento.",
  "exceptionId": "SVR1000",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Formulario Cotización (`HU-FIJ-034`) → Aurora DB** | Entrada previa | Transacción / Kafka `telecom.fija.cotizacion-sisego-enviada.v1` | Persiste `costo_mat`, `costo_mo`, actualiza `costo_total` generado y sitúa `estado = 'PDT CONFIRMACIÓN'`, haciendo visible la fila en la carga inicial de `HU-FIJ-037`. |
| **Dictamen Validación (`HU-FIJ-298`) → Aurora DB** | Depuración posterior | Transacción / Kafka `telecom.fija.cotizacion-sisego-validada.v1` | Al confirmar (envío a Web Smart) cambia `estado` a `PDT APROBACIÓN`; al rechazar hace rollback a `PDT COTIZACIÓN`. En ambos casos el registro sale automáticamente de la cola de `HU-FIJ-037`. |
| **Aurora Reader → Angular 18 SPA** | Lectura síncrona | `GET /api/v1/fija/cotizaciones-sisego/validacion` | Carga inicial automática al montar la vista + re-consultas filtradas por `SUB PROYECTO`, `EECC` y `JEFATURA`. |
| **ms-fija-cotizacion → Browser (Exportación)** | Salida streaming | `GET /api/v1/fija/cotizaciones-sisego/validacion/export?format=XLSX\|CSV` | Streaming en memoria acotada sin persistir archivos temporales en S3, con sanitización anti *Formula Injection*. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway Migration)

```sql
CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab         INTEGER PRIMARY KEY,
    empresa_colab_desc       VARCHAR(120) NOT NULL,
    estado_registro          VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.central_mdf (
    codigo_mdf               VARCHAR(20) PRIMARY KEY,
    descripcion_mdf          VARCHAR(150) NOT NULL,
    jefatura                 VARCHAR(60) NOT NULL,
    estado_registro          VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego (
    id_cotizacion            BIGSERIAL PRIMARY KEY,
    codigo_cl                VARCHAR(20) NOT NULL UNIQUE,   -- Formato: CL-XXXXXX
    codigo_sisego            VARCHAR(40) NOT NULL,          -- No único: un Sisego puede tener múltiples CL
    segmento_subproyecto     VARCHAR(20) NOT NULL
        CHECK (segmento_subproyecto IN ('EMPRESAS', 'NEGOCIO', 'MAYORISTA')),
    id_empresa_colab         INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    codigo_mdf               VARCHAR(20) NOT NULL REFERENCES fija.central_mdf(codigo_mdf),
    jefatura                 VARCHAR(60) NOT NULL,
    costo_mat                NUMERIC(14,2) NOT NULL DEFAULT 0 CHECK (costo_mat >= 0),
    costo_mo                 NUMERIC(14,2) NOT NULL DEFAULT 0 CHECK (costo_mo >= 0),
    costo_total              NUMERIC(14,2) GENERATED ALWAYS AS (costo_mat + costo_mo) STORED,
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    estado                   VARCHAR(30) NOT NULL
        CHECK (estado IN ('PDT COTIZACIÓN', 'PDT CONFIRMACIÓN', 'PDT APROBACIÓN', 'APROBADO', 'RECHAZADO')),
    usuario_creacion         VARCHAR(100) NOT NULL,
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_modificacion     VARCHAR(100) NULL
);

-- Índice parcial optimizado para carga inicial automática y filtros de CONFIRMAR COTIZACIÓN
CREATE INDEX IF NOT EXISTS idx_cot_sisego_pdt_confirmacion
    ON fija.cotizacion_sisego (segmento_subproyecto, id_empresa_colab, jefatura, fecha_creacion DESC)
    WHERE estado = 'PDT CONFIRMACIÓN';

CREATE INDEX IF NOT EXISTS idx_cot_sisego_busqueda_rapida
    ON fija.cotizacion_sisego (codigo_cl, codigo_sisego, codigo_mdf)
    WHERE estado = 'PDT CONFIRMACIÓN';
```

### 8.2 Consulta SQL Base de Cola `PDT CONFIRMACIÓN`

```sql
SELECT
    c.codigo_cl AS codigo,
    c.segmento_subproyecto AS subproyecto,
    c.codigo_sisego AS sisego,
    ec.empresa_colab_desc AS eecc,
    c.codigo_mdf AS mdf,
    c.jefatura,
    ROUND(c.costo_mat, 0) AS costoMat,
    ROUND(c.costo_mo, 0) AS costoMo,
    ROUND(c.costo_total, 0) AS total,
    TO_CHAR(c.fecha_creacion, 'YYYY-MM-DD HH24:MI:SS') AS fechaCreacion,
    c.estado
FROM fija.cotizacion_sisego c
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = c.id_empresa_colab
WHERE c.estado = 'PDT CONFIRMACIÓN'
  AND (:subProyecto IS NULL OR c.segmento_subproyecto = :subProyecto)
  AND (:eeccId IS NULL OR c.id_empresa_colab = :eeccId)
  AND (:jefatura IS NULL OR c.jefatura = :jefatura)
  AND (
      :search IS NULL
      OR c.codigo_cl ILIKE '%' || :search || '%'
      OR c.codigo_sisego ILIKE '%' || :search || '%'
      OR ec.empresa_colab_desc ILIKE '%' || :search || '%'
      OR c.codigo_mdf ILIKE '%' || :search || '%'
      OR c.jefatura ILIKE '%' || :search || '%'
  )
ORDER BY c.fecha_creacion DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "formula cotizacion"
    CENTRAL_MDF ||--o{ COTIZACION_SISEGO : "asocia central"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        varchar segmento_subproyecto
        int id_empresa_colab FK
        varchar codigo_mdf FK
        varchar jefatura
        numeric costo_mat
        numeric costo_mo
        numeric costo_total
        timestamp fecha_creacion
        varchar estado
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
        varchar estado_registro
    }

    CENTRAL_MDF {
        varchar codigo_mdf PK
        varchar descripcion_mdf
        varchar jefatura
        varchar estado_registro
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
    participant DB as Aurora PostgreSQL (Reader)

    Gestor->>UI: Navega a CONFIRMAR COTIZACIÓN
    UI->>UI: Evalúa PermissionGuard (scope validate + tipo_actor == TDP)
    par Carga Inicial Paralela (Sin pulsar CONSULTAR)
        UI->>GW: GET /api/v1/fija/cotizaciones-sisego/validacion/catalogos (JWT)
        UI->>GW: GET /api/v1/fija/cotizaciones-sisego/validacion?page=0&size=15 (JWT)
    end
    GW->>MS: Valida firma JWT, expiración y claims ABAC
    alt Token expirado
        MS-->>GW: 401 Unauthorized (MSG-FIJ-791)
        GW-->>UI: 401 Unauthorized
        UI-->>Gestor: Muestra MSG-FIJ-791 y redirige a Login
    else Usuario EECC o sin scope autorizado (SOD-FIJ-001)
        MS-->>GW: 403 Forbidden (MSG-FIJ-792)
        GW-->>UI: 403 Forbidden
        UI-->>Gestor: Despliega bloqueo SoD (MSG-FIJ-792)
    else Gestor TDP Autorizado
        MS->>DB: Consulta catálogos (SUB PROYECTO, EECC, JEFATURA) (readOnly = true)
        MS->>DB: SELECT cotizacion_sisego WHERE estado = 'PDT CONFIRMACIÓN' LIMIT 15
        DB-->>MS: Catálogos + dataset inicial (12 columnas, costo_total calculado)
        MS-->>UI: 200 OK (PageResponse)
        UI->>UI: Renderiza tblConfirmarCotizacion (12 columnas, 15 Registros) y 4 botones en ACCIÓN
        opt Filtrado Multicriterio con CONSULTAR
            Gestor->>UI: Selecciona SUB PROYECTO / EECC / JEFATURA y pulsa btnConsultar
            UI->>GW: GET /validacion?subProyecto=EMPRESAS&eeccId=5&jefatura=AREQUIPA&page=0&size=15
            GW->>MS: Forward validado
            MS->>DB: Consulta filtrada sobre índice parcial PDT CONFIRMACIÓN
            DB-->>MS: Registros coincidentes (o lista vacía -> MSG-FIJ-793)
            MS-->>UI: 200 OK
        end
        opt Exportación Excel o CSV
            Gestor->>UI: Clic en btnExportExcel o btnExportCsv
            UI->>GW: GET /validacion/export?format=XLSX (mismos filtros)
            GW->>MS: Forward validado con SoD TDP
            MS->>DB: Stream de resultados filtrados
            MS-->>UI: 200 OK (Binario UTF-8 sanitizado)
            UI-->>Gestor: Descarga archivo .xlsx / .csv
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Enforcing SoD Exclusivo TDP (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-sisego/validacion")
@RequiredArgsConstructor
public class ValidacionCotizacionController {

    private final ValidacionCotizacionQueryService queryService;
    private final ValidacionCotizacionExportService exportService;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<PageResponse<ValidacionCotizacionItemDto>> consultarColaConfirmacion(
            @RequestParam(required = false) SubProyectoSisegoEnum subProyecto,
            @RequestParam(required = false) Integer eeccId,
            @RequestParam(required = false) String jefatura,
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") @Min(0) int page,
            @RequestParam(defaultValue = "15") int size,
            @RequestParam(defaultValue = "fechaCreacion,desc") String sort) {

        return ResponseEntity.ok(
                queryService.consultarPendientesConfirmacion(subProyecto, eeccId, jefatura, search, page, size, sort));
    }

    @GetMapping("/export")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<StreamingResponseBody> exportar(
            @RequestParam ExportFormatEnum format,
            @RequestParam(required = false) SubProyectoSisegoEnum subProyecto,
            @RequestParam(required = false) Integer eeccId,
            @RequestParam(required = false) String jefatura,
            @RequestParam(required = false) String search) {

        return exportService.streamExport(format, subProyecto, eeccId, jefatura, search);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing SoD (`SOD-FIJ-001`) en doble capa (Angular `PermissionGuard` + Spring Security `@PreAuthorize` verificando `custom:tipo_actor == 'TDP'` y `custom:segmento == 'FIJA'`); cabeceras de seguridad HTTP obligatorias (`Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: sameorigin`, `Referrer-Policy: no-referrer`); neutralización contra *Formula Injection* en exportaciones `.xlsx`/`.csv`.
* **Gobierno de API:** Rutas RESTful versionadas `/api/v1/...` sin verbos en URI, atributos estrictamente en `camelCase`, errores homogéneos con RFC 7807 y taxonomía CoE (`SEC1001`, `SVC1013`, `SVC0003`, `SVR1000`).
* **CoE Observabilidad:** Clasificación como aplicación crítica/importante con trazabilidad distribuida OpenTelemetry (`X-Correlation-Id`), métricas Golden Signals y logs JSON estructurados con `traceId`, `userId`, `actorType`, `filtersHash` y `totalElements`, excluyendo datos personales sensibles.

---

## 11. Quality Gates Técnicos

- [x] Carga inicial automática y consultas filtradas ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`) apoyadas en índice parcial `WHERE estado = 'PDT CONFIRMACIÓN'`.
- [x] Prueba de seguridad SoD (`SOD-FIJ-001`) verificando que cualquier token con `custom:tipo_actor == "EECC"` recibe HTTP `403 Forbidden` (`MSG-FIJ-792`) en `/catalogos`, `/validacion` y `/validacion/export`.
- [x] Validación de integridad económica garantizando `total == costoMat + costoMo` mediante columna generada en PostgreSQL (`RN-FIJ-019`).
- [x] Pruebas de contrato OpenAPI 3.0 y exportación streaming `.xlsx`/`.csv` UTF-8 sin corrupción de tildes ni *Formula Injection*.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
