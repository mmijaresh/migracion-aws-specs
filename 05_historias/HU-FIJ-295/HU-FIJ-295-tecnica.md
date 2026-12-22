---
id: "HU-FIJ-295"
title: "Especificación Técnica: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-16"
---

# HU-FIJ-295 — Especificación Técnica: Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-planta-interna` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getCotizacionPinSisego` (Permiso DB `329`, Padre `54`, modelo `mf_plantaInterna/m_cotizacion_pin_sisego`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-16  
> **Documentos Relacionados:** [HU-FIJ-295.md](HU-FIJ-295.md) | [HU-FIJ-295-funcional.md](HU-FIJ-295-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de consulta paginada, carga de catálogos y exportación tabular (`XLSX` / `CSV`) para el módulo de solo lectura **Bandeja Cotización PIN - SISEGO**, respetando estrictamente:

1. **Aislamiento de Solo Lectura (`@Transactional(readOnly = true)`):** Ningún endpoint del controlador ejecuta escrituras ni mutaciones sobre `cotizacion_pin_sisego` o `planobra`.
2. **Soporte Nativo a `ITEMPLAN` Nulo (`LEFT JOIN`):** Los registros en estado `PDT COTIZACIÓN` procedentes de **Web Smart** carecen de `itemplan`; la consulta relacional utiliza obligatoriamente `LEFT JOIN` hacia `planobra` para nunca descartar solicitudes pendientes.
3. **Aislamiento ABAC de Contrata (`RN-FIJ-017`):** Cuando el JWT indica `custom:tipo_actor == "EECC"`, el servicio sobrescribe cualquier parámetro `eeccId` enviado por el cliente con el claim `custom:eecc_id`, mitigando vulnerabilidades IDOR.
4. **Filtro Cerrado de Subproyecto Comercial (`RN-FIJ-011`):** Validación estricta por enum (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`) tanto en OpenAPI/Bean Validation como en el query builder.
5. **Exportación Segura y Streaming UTF-8:** Generación en streaming (`SXSSFWorkbook` para `.xlsx` y writer UTF-8 con BOM opcional para `.csv`) aplicando neutralización contra *CSV/Excel Formula Injection* (prefijo seguro ante `=`, `+`, `-`, `@`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-planta-interna`, autoscaling HPA por CPU/latencia. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ (Reader Endpoint) | Consultas enrutadas al endpoint *Read Replica* (`@Transactional(readOnly = true)`). |
| **Mensajería Kafka** | Amazon MSK | **No publica eventos de mutación** (operación 100% de lectura). Consume eventos previos de ingesta de trama Web Smart desde tópico `fija.websmart.cotizacion-pin-recibida.v1`. |
| **Observabilidad** | OpenTelemetry + CloudWatch / Prometheus | Trazas distribuidas (`traceId`), métricas Micrometer (`fija.pin_sisego.consulta.duracion`, `fija.pin_sisego.export.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer pool DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de claves públicas OAuth2 / OIDC | `503 Service Unavailable` | Fallback a caché local de JWKS; alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El flujo técnico sigue el contrato estándar de respuestas `{Servicio}: code--> {code}:message->{message}` encapsulado bajo RFC 7807 (`ProblemDetail`) para errores:

1. **Validación de Seguridad y ABAC:**
   * `AuthFilter: code--> MSG-FIJ-9210:message->Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-FIJ-9211:message->Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO.` (`HTTP 403`)
2. **Validación de Parámetros y Consulta Paginada:**
   * Valida enums permitidos (`subProyecto` $\in$ `{EMPRESAS, NEGOCIO, MAYORISTA}`, `situacion` $\in$ `{PDT_COTIZACION, PDT_APROBACION}`).
   * Si el actor es `EECC`, inyecta obligatoriamente `eeccId = jwt.getClaim("custom:eecc_id")`.
   * Si la consulta retorna 0 filas: `CotizacionPinSisegoService: code--> MSG-FIJ-9212:message->No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados.` (`HTTP 200 OK` con `content: []` y `totalElements: 0`).
3. **Exportación Tabular (`XLSX` / `CSV`):**
   * Reutiliza exactamente la misma `Specification<CotizacionPinSisegoEntity>` de la consulta para garantizar paridad entre grilla y archivo descargado.
   * Ante falla de I/O o generación: `ExportService: code--> MSG-FIJ-9214:message->Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente.` (`HTTP 500`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Query / Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/planta-interna/cotizaciones-sisego/catalogos` | `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` | Ninguno (filtra EECC según claim si es contrata) | `200 OK` (`CatalogosCotizacionPinResponse`) |
| `GET` | `/api/v1/fija/planta-interna/cotizaciones-sisego` | `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` | `subProyecto` (`EMPRESAS`\|`NEGOCIO`\|`MAYORISTA`), `situacion` (`PDT_COTIZACION`\|`PDT_APROBACION`), `eeccId` (`Long`), `jefatura` (`String`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`) | `200 OK` (`PageResponse<CotizacionPinSisegoItemDto>`) |
| `GET` | `/api/v1/fija/planta-interna/cotizaciones-sisego/export` | `fija:pin_sisego:read` o `fija:eecc_pin_sisego:read` | Mismos filtros + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 500)

### 6.1 Respuesta `200 OK` — Consulta Paginada (Incluyendo Casos Reales: `PDT COTIZACIÓN`, `PDT APROBACION` y `RECHAZADO`)

```json
{
  "content": [
    {
      "codigo": "CL-214265",
      "itemplan": null,
      "subproyecto": "JUMPER OPTICOS EMPRESAS PIN",
      "sisego": "2023-06-290505-1",
      "mdf": "LN02",
      "distrito": "LINCE",
      "tipoSisego": "ESTUDIO DE PLANTA INTERNA",
      "clasificacion": "Estudio Especial One",
      "fechaCreacion": "2023-06-15 10:22:04",
      "fechaEnvioCotizacion": null,
      "usuarioEnvioCotizacion": null,
      "estado": "PDT COTIZACIÓN"
    },
    {
      "codigo": "CL-341582",
      "itemplan": "22-8199060263",
      "subproyecto": "JUMPER OPTICOS EMPRESAS PIN",
      "sisego": "2022-08-254396-1",
      "mdf": "ARAR",
      "distrito": "AREQUIPA",
      "tipoSisego": "RESPALDO",
      "clasificacion": "Estudio Especial Gris",
      "fechaCreacion": "2022-08-11 11:48:11",
      "fechaEnvioCotizacion": "2022-08-16 09:18:09",
      "usuarioEnvioCotizacion": "LUIS ROJAS",
      "estado": "PDT APROBACION"
    },
    {
      "codigo": "CL-444677",
      "itemplan": "22-7758348846",
      "subproyecto": "JUMPER OPTICOS EMPRESAS PIN",
      "sisego": "2022-09-261411-1",
      "mdf": "ARAR",
      "distrito": "AREQUIPA",
      "tipoSisego": "RESPALDO",
      "clasificacion": "Estudio Especial Gris",
      "fechaCreacion": "2022-09-22 18:44:57",
      "fechaEnvioCotizacion": null,
      "usuarioEnvioCotizacion": null,
      "estado": "RECHAZADO"
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 3,
  "totalPages": 1,
  "messageCode": null
}
```

### 6.2 Respuesta `400 Bad Request` — Parámetro Fuera de Catálogo (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-filter",
  "title": "Parámetro de filtro inválido",
  "status": 400,
  "detail": "El parámetro 'subProyecto' solo admite los valores: EMPRESAS, NEGOCIO, MAYORISTA.",
  "instance": "/api/v1/fija/planta-interna/cotizaciones-sisego",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-16T17:20:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` y `403 Forbidden`

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO.",
  "code": "MSG-FIJ-9211",
  "timestamp": "2026-12-16T17:20:00Z"
}
```

### 6.4 Respuesta `500 Internal Server Error` (Fallo de Exportación)

```json
{
  "type": "https://api.integratel.pe/errors/export-failed",
  "title": "Error de Exportación",
  "status": 500,
  "detail": "Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente.",
  "code": "MSG-FIJ-9214",
  "timestamp": "2026-12-16T17:20:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Web Smart → HubLean** | Entrada (previa) | API / Tópico Kafka `fija.websmart.cotizacion-pin-recibida.v1` | Inserta registro en `cotizacion_pin_sisego` con `codigo_cl`, `codigo_sisego`, `estado = 'PDT COTIZACIÓN'`, `itemplan = NULL` y los 14 atributos técnicos. |
| **Detalle PlanObra (`/detalleIP`) → HubLean** | Actualización externa | Transacción del módulo de cotización PIN | Vincula `itemplan`, registra `fecha_envio_cotizacion`, `usuario_envio_cotizacion` (o `ROBOT COTIZACION`) y actualiza `estado` (`PDT APROBACION` / `APROBADO` / `RECHAZADO`). |
| **HubLean → Browser (Exportación)** | Salida (Streaming) | `GET /export?format=XLSX\|CSV` | Genera stream en memoria acotada sin persistencia en S3; sanitiza fórmulas y garantiza UTF-8. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_pin_sisego (
    id_cotizacion_pin        BIGSERIAL PRIMARY KEY,
    codigo_cl                VARCHAR(20) NOT NULL UNIQUE,   -- Formato: CL-XXXXXX (Origen Web Smart)
    codigo_sisego            VARCHAR(40) NOT NULL,          -- Ej: 2022-08-254396-1
    itemplan                 VARCHAR(20) NULL,              -- NULL mientras estado = 'PDT COTIZACIÓN'
    segmento_subproyecto     VARCHAR(20) NOT NULL           -- 'EMPRESAS' | 'NEGOCIO' | 'MAYORISTA'
        CHECK (segmento_subproyecto IN ('EMPRESAS', 'NEGOCIO', 'MAYORISTA')),
    id_subproyecto           INTEGER NOT NULL,
    codigo_mdf               VARCHAR(20) NOT NULL,
    distrito                 VARCHAR(100) NOT NULL,
    jefatura                 VARCHAR(60) NOT NULL,
    id_empresa_colab         INTEGER NOT NULL,
    tipo_sisego              VARCHAR(80) NULL,              -- Puede llegar vacío desde Web Smart
    clasificacion            VARCHAR(100) NULL,
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    fecha_envio_cotizacion   TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_envio_cotizacion VARCHAR(100) NULL,             -- Operador o 'ROBOT COTIZACION'
    estado                   VARCHAR(30) NOT NULL
        CHECK (estado IN ('PDT COTIZACIÓN', 'PDT APROBACION', 'APROBADO', 'RECHAZADO'))
);

CREATE INDEX IF NOT EXISTS idx_cot_pin_sisego_filtros
    ON fija.cotizacion_pin_sisego (segmento_subproyecto, estado, id_empresa_colab, jefatura);

CREATE INDEX IF NOT EXISTS idx_cot_pin_sisego_itemplan
    ON fija.cotizacion_pin_sisego (itemplan)
    WHERE itemplan IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_cot_pin_sisego_fecha_creacion
    ON fija.cotizacion_pin_sisego (fecha_creacion DESC);
```

### 8.2 Consulta SQL Base con `LEFT JOIN` (Preserva Registros sin `ITEMPLAN`)

```sql
SELECT
    c.codigo_cl AS codigo,
    c.itemplan,
    sp.subproyecto_desc AS subproyecto,
    c.codigo_sisego AS sisego,
    c.codigo_mdf AS mdf,
    c.distrito,
    c.tipo_sisego AS tipoSisego,
    c.clasificacion,
    TO_CHAR(c.fecha_creacion, 'YYYY-MM-DD HH24:MI:SS') AS fechaCreacion,
    TO_CHAR(c.fecha_envio_cotizacion, 'YYYY-MM-DD HH24:MI:SS') AS fechaEnvioCotizacion,
    c.usuario_envio_cotizacion AS usuarioEnvioCotizacion,
    c.estado
FROM fija.cotizacion_pin_sisego c
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = c.id_subproyecto
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = c.id_empresa_colab
LEFT JOIN fija.planobra p ON p.itemplan = c.itemplan
WHERE (:subProyecto IS NULL OR c.segmento_subproyecto = :subProyecto)
  AND (:situacion IS NULL OR c.estado = :situacion)
  AND (:eeccId IS NULL OR c.id_empresa_colab = :eeccId)
  AND (:jefatura IS NULL OR c.jefatura = :jefatura)
  AND (:search IS NULL OR (
        c.codigo_cl ILIKE CONCAT('%', :search, '%') OR
        COALESCE(c.itemplan, '') ILIKE CONCAT('%', :search, '%') OR
        c.codigo_sisego ILIKE CONCAT('%', :search, '%') OR
        c.codigo_mdf ILIKE CONCAT('%', :search, '%') OR
        c.distrito ILIKE CONCAT('%', :search, '%') OR
        COALESCE(c.usuario_envio_cotizacion, '') ILIKE CONCAT('%', :search, '%')
  ))
ORDER BY c.fecha_creacion DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_PIN_SISEGO ||--o| PLANOBRA : "asocia opcionalmente (0..1)"
    SUBPROYECTO ||--o{ COTIZACION_PIN_SISEGO : "clasifica"
    EMPRESACOLAB ||--o{ COTIZACION_PIN_SISEGO : "asigna contrata"

    COTIZACION_PIN_SISEGO {
        bigint id_cotizacion_pin PK
        varchar codigo_cl UK
        varchar codigo_sisego
        varchar itemplan FK
        varchar segmento_subproyecto
        int id_subproyecto FK
        int id_empresa_colab FK
        varchar codigo_mdf
        varchar distrito
        varchar jefatura
        varchar tipo_sisego
        varchar clasificacion
        timestamp fecha_creacion
        timestamp fecha_envio_cotizacion
        varchar usuario_envio_cotizacion
        varchar estado
    }

    PLANOBRA {
        varchar itemplan PK
        int id_estado_plan
    }

    SUBPROYECTO {
        int id_subproyecto PK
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
    participant UI as Angular 18 SPA (/getCotizacionPinSisego)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-planta-interna (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Ingresa a la Bandeja Cotización PIN - SISEGO
    UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones-sisego/catalogos (JWT)
    GW->>MS: Valida firma JWT y Scope (fija:pin_sisego:read o fija:eecc_pin_sisego:read)
    alt Sin scope autorizado
        MS-->>GW: 403 Forbidden (MSG-FIJ-9211)
        GW-->>UI: 403 Forbidden
        UI-->>User: Alerta de acceso denegado (MSG-FIJ-9211)
    else Autorizado
        MS->>DB: Consulta catálogos activos (3 Subproyectos, 2 Situaciones, EECC, Jefaturas)
        DB-->>MS: Catálogos maestros
        MS-->>UI: 200 OK (Si actor=EECC fija su empresa en cboEecc)
        User->>UI: Selecciona filtros y acciona CONSULTAR (btnConsultar)
        UI->>UI: Activa spnCargaConsulta y deshabilita btnConsultar
        UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones-sisego?subProyecto=EMPRESAS&page=0&size=15
        GW->>MS: Forward con claims ABAC (custom:tipo_actor, custom:eecc_id)
        MS->>MS: Si actor=EECC impone eeccId = custom:eecc_id (RN-FIJ-017)
        MS->>DB: SELECT cotizacion_pin_sisego LEFT JOIN planobra (readOnly = true)
        DB-->>MS: Registros paginados (incluyendo PDT COTIZACIÓN con itemplan NULL)
        MS-->>UI: 200 OK (PageResponse)
        UI->>UI: Renderiza tblCotizacionPinSisego (13 columnas) y oculta spinner
        opt Exportación Excel o CSV
            User->>UI: Clic en btnExportExcel o btnExportCsv
            UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones-sisego/export?format=XLSX
            GW->>MS: Forward con mismos filtros y ABAC
            MS->>DB: Stream de resultados filtrados
            MS-->>UI: 200 OK (Archivo binario UTF-8 sanitizado)
            UI-->>User: Descarga directa del archivo
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3 y Angular 18+)

### 10.1 Controlador y DTOs (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/planta-interna/cotizaciones-sisego")
@RequiredArgsConstructor
public class CotizacionPinSisegoController {

    private final CotizacionPinSisegoQueryService queryService;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:pin_sisego:read', 'SCOPE_fija:eecc_pin_sisego:read')")
    public ResponseEntity<PageResponse<CotizacionPinSisegoItemDto>> consultar(
            @RequestParam(required = false) SubProyectoComercialEnum subProyecto,
            @RequestParam(required = false) SituacionCotizacionPinEnum situacion,
            @RequestParam(required = false) Long eeccId,
            @RequestParam(required = false) String jefatura,
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        Long effectiveEeccId = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"))
                ? jwt.getClaim("custom:eecc_id")
                : eeccId;

        return ResponseEntity.ok(queryService.consultar(
                subProyecto, situacion, effectiveEeccId, jefatura, search, page, size));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Enforcing ABAC en servidor (`effectiveEeccId`), zero-trust frente a parámetros manipulados en query string y neutralización de celdas peligrosas en exportación Excel/CSV.
* **Gobierno API:** Versionamiento semántico en URI (`/api/v1/...`), DTOs `camelCase`, errores estandarizados en RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Registro estructurado en JSON con `correlationId`, `actorType`, `eeccId` y `resultCount` sin volcar datos personales sensibles en logs.

---

## 11. Quality Gates Técnicos

- [x] Consultas de solo lectura enrutadas a réplica de lectura (`@Transactional(readOnly = true)`).
- [x] `LEFT JOIN` hacia `planobra` validado con pruebas unitarias e integración para registros `PDT COTIZACIÓN` (`itemplan = null`).
- [x] Prueba de seguridad ABAC verificando que una EECC no puede consultar datos de otra contrata manipulando `eeccId`.
- [x] Pruebas de contrato OpenAPI y exportación `.xlsx`/`.csv` UTF-8 sin corrupción de caracteres ni *Formula Injection*.
- [x] Cobertura de código $\ge$ 80% y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
