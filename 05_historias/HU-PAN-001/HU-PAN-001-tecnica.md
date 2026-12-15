---
id: HU-PAN-001
title: "Especificación Técnica (SDD): Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-001 -- Especificación Técnica (SDD): Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define la arquitectura de consulta, contratos REST OpenAPI 3.0.3, consultas optimizadas sobre Amazon Aurora PostgreSQL (Read Replica), exportación en streaming y controles de seguridad RBAC/multitenant para la bandeja principal de Obras Madre (`Itemplan Madre`) en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Consulta Paginada Server-Side (`GET /api/v1/pangeaco/obras-madre`):**
   - Soportar paginación en servidor (`page=0`, `size=25` por defecto; valores permitidos `10`, `25`, `50`, `100`), ordenamiento cronológico descendente por `fecha_registro` y búsqueda rápida libre (`search`).
   - Evaluar filtros multicriterio opcionales: coincidencia parcial case-insensitive por `itemplanMadre` (`ILIKE`), filtro exacto por `idProyecto`, `idSubProyecto` y lista múltiple `estados`.
   - Calcular y exponer de manera consolidada las 16 columnas funcionales, incluyendo el conteo de hijas (`cantidadHijos`) y el indicador booleano `tieneActa` para controlar la habilitación del disparador de `HU-PAN-006`.
2. **Catálogos Dependientes de Filtrado:**
   - Exponer `GET /api/v1/pangeaco/catalogos/proyectos` y `GET /api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` con caché en memoria / Redis de corta duración (TTL 15 min) para respuesta sub-50ms.
3. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/obras-madre/export`):**
   - Generar descargas en formato `XLSX` (Apache POI SXSSF streaming), `CSV` (RFC 4180 UTF-8 con BOM) y `PDF` (OpenPDF/Jasper) reutilizando exactamente el mismo `Specification` de filtrado y segregación RBAC de la bandeja, sin bloqueos de tabla (`READ COMMITTED`).
4. **Segregación Multitenant Inalterable (`RN-GLO-002`) e Inmutabilidad (`RN-PAN-005`):**
   - Interceptar los claims JWT (`roles`, `empresaColabId`, `sub`). Cuando el usuario posee `ROLE_EECC` (sin roles globales), inyectar obligatoriamente el predicado `im.id_empresa_colab = :empresaColabId` a nivel de servicio/repositorio, ignorando cualquier parámetro externo que intente suplantarlo.
   - Ejecutar todas las consultas bajo `@Transactional(readOnly = true)` apuntando al Reader Endpoint de Aurora PostgreSQL con usuario de base de datos que solo cuenta con privilegio `SELECT`.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   ├── ObraMadreQueryController.java
│   └── CatalogoPangeaController.java
├── service/
│   ├── ObraMadreQueryService.java
│   ├── ObraMadreExportService.java
│   └── CatalogoPangeaService.java
├── repository/
│   ├── ObraMadreReadRepository.java
│   ├── ObraMadreSpecification.java
│   └── CatalogoReadRepository.java
├── model/
│   ├── ItemplanMadreReadEntity.java
│   ├── ProyectoReadEntity.java
│   └── SubproyectoReadEntity.java
├── dto/
│   ├── request/ObraMadreFilterRequestDTO.java
│   └── response/
│       ├── ObraMadreRowResponseDTO.java
│       ├── PagedObraMadreResponseDTO.java
│       └── CatalogoItemResponseDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
├── event/
│   └── ConsultaAuditoriaPublisher.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación de firma JWT (OIDC/JWKS), timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (`Virtual Threads` habilitados), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless, réplicas 2..6 (HPA CPU 70%). |
| **Frontend Microfrontend** | Angular 17+ (Native Federation en S3 + CloudFront) | Standalone Components, Angular Signals, paginación server-side, exportación y gestión de columnas en `localStorage`. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**. Rol BD `pangea_readonly` con privilegio exclusivo `SELECT`. |
| **Pool de Conexiones** | HikariCP | `read-only: true`, `maximum-pool-size: 30`, `minimum-idle: 5`, `connection-timeout: 5000ms`, `statement_timeout: 9000ms`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.7+) | Tópico opcional de auditoría de exportaciones: `telecom.pangeaco.auditoria.v1` y DLT `telecom.pangeaco.auditoria.v1.dlt`. |
| **Gestor de Secretos** | AWS Secrets Manager | Credenciales de conexión de solo lectura rotadas automáticamente, inyectadas vía External Secrets Operator (ESO). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados con `correlationId`, trazas distribuidas y métricas HTTP p50/p95/p99. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica disponibilidad del proceso JVM.
* `GET /actuator/health/readiness` — Valida pool HikariCP contra Aurora Reader Endpoint y disponibilidad de configuración OIDC.
* `GET /actuator/prometheus` — Expone métricas de latencia `http_server_requests_seconds` y contadores de exportación.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial Retornado | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de re-autenticación `HU-USR-001`. |
| **`PAN-RBAC-403`** | `403` | Token válido sin scope `pangeaco:obras-madre:read` o `ROLE_EECC` sin `empresaColabId` | `MSG-ERR-001` | Spring Security `@PreAuthorize` bloquea en capa Controller y registra alerta de seguridad. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`size > 100`, `page < 0`, `format` no soportado, `idProyecto` no numérico) | Detalle de validación controlada | `@Validated` con `jakarta.validation` rechaza antes de abrir conexión a BD. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta histórica excede `statement_timeout` (9s) o timeout de API Gateway (10s) | `MSG-PAN-005` | Cancelación de sentencia PostgreSQL (`QueryTimeoutException`), liberación de hilo y aviso amigable en UI. |
| **`PAN-DB-503`** | `503` | Pérdida temporal de conectividad con Aurora Read Replica | Error temporal de disponibilidad | Circuit Breaker Resilience4j (slidingWindow 20, failureRate 50%) + reporte en `/actuator/health`. |
| **`PAN-INT-500`** | `500` | Excepción inesperada en ensamblado de DTO o streaming de exportación | Error interno controlado | `GlobalExceptionHandler` captura, registra stack trace interno con `correlationId` y retorna respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Todas las excepciones controladas y logs de error siguen estrictamente el formato corporativo:
`{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado por falta de scope pangeaco:obras-madre:read o claim empresaColabId ausente.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: El parámetro size debe estar comprendido entre 1 y 100.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error técnico no controlado al consultar la bandeja de Obras Madre.`

### 4.2 Flujo Técnico de Orquestación
1. **Validación de Seguridad y Contexto Tenant:** `JwtAuthenticationFilter` verifica la firma RS256 del token y extrae `sub`, `roles`, `scope` y `empresaColabId`. `TenantSecurityContextExtractor` determina si el usuario opera en modo `GLOBAL` (`ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_AUDITOR_PANGEA`) o `TENANT_EECC` (`ROLE_EECC`).
2. **Construcción Dinámica de Criterios (`ObraMadreSpecification`):**
   - Si modo es `TENANT_EECC`, fuerza `WHERE id_empresa_colab = :empresaColabId`.
   - Si `itemplanMadre` está presente, aplica `LOWER(itemplan_madre) LIKE LOWER(CONCAT('%', :codigo, '%'))` respaldado por índice trigram `pg_trgm`.
   - Si `idProyecto`, `idSubProyecto` o `estados` están presentes, añade predicados indexados.
   - Si `search` (búsqueda rápida) está presente, aplica predicado acotado sobre `itemplan_madre`, `nombre_obra`, `orden_compra`, `solicitud_oc`, `nombre_cliente` y `proveedor`.
3. **Ejecución de Consulta Paginada Read-Only:**
   - Ejecuta `SELECT` paginado con `Pageable` (`default size=25`, `sort=fechaRegistro,DESC`) sobre la vista/tabla optimizada en Aurora Read Replica con `statement_timeout = 9000ms`.
   - Si no hay criterios activos, adjunta en los metadatos de respuesta la bandera `hasActiveFilters: false` y el aviso informativo `MSG-PAN-028`.
   - Si la lista resultante está vacía, responde `HTTP 200 OK` con `content: []` y `messageCode: "MSG-PAN-001"`.
4. **Exportación en Streaming:**
   - Recibe los mismos filtros en `GET /api/v1/pangeaco/obras-madre/export?format=XLSX|CSV|PDF`.
   - Utiliza cursor/streaming (`Stream<ObraMadreProjection>`) para escribir directamente al `StreamingResponseBody` evitando picos de memoria heap en el pod.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3 Resumido

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre` | `pangeaco:obras-madre:read` | Consulta paginada server-side con filtros multicriterio y búsqueda rápida. |
| `GET` | `/api/v1/pangeaco/catalogos/proyectos` | `pangeaco:obras-madre:read` | Listado maestro de proyectos para filtro modal. |
| `GET` | `/api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` | `pangeaco:obras-madre:read` | Listado dependiente de subproyectos del proyecto seleccionado. |
| `GET` | `/api/v1/pangeaco/obras-madre/export` | `pangeaco:obras-madre:export` | Descarga en streaming (`XLSX`, `CSV`, `PDF`) con mismos filtros y RBAC. |

### 5.2 Parámetros de Entrada — `GET /api/v1/pangeaco/obras-madre`

| Parámetro | Ubicación | Tipo | Obligatorio | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` válido. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad E2E distribuida. |
| `itemplanMadre` | Query | `string` | No | `null` | Búsqueda parcial case-insensitive (máx. 30 chars, saneado contra SQLi). |
| `idProyecto` | Query | `integer` | No | `null` | Identificador positivo de proyecto (`@Positive`). |
| `idSubProyecto` | Query | `integer` | No | `null` | Identificador positivo de subproyecto (`@Positive`). |
| `estados` | Query | `List<string>` | No | `null` | Códigos o nombres de estado separados por coma (ej. `TERMINADO,CERTIFICADO`). |
| `search` | Query | `string` | No | `null` | Texto libre de búsqueda rápida en tabla (máx. 100 chars). |
| `page` | Query | `integer` | No | `0` | Índice de página base 0 (`@Min(0)`). |
| `size` | Query | `integer` | No | `25` | Registros por página (`10`, `25`, `50`, `100`; `@Min(1) @Max(100)`). |
| `sort` | Query | `string` | No | `fechaRegistro,desc` | Campo y dirección de ordenamiento (lista blanca de columnas permitidas). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción Funcional |
| :--- | :---: | :--- | :--- |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código único oficial de la Obra Madre. |
| `content[].cantidadHijos` | `integer` | `5` | Conteo total de Itemplans Hijos vinculados (`RN-PAN-001`). |
| `content[].ordenCompra` | `string` | `"9405698036"` | Número de Orden de Compra SAP asociada (o `null`). |
| `content[].estadoOc` | `string` | `"OC CERTIFICADA"` | Estado operativo de la Orden de Compra. |
| `content[].nombreObra` | `string` | `"LIMPIEZA NOVIEMBRE"` | Denominación funcional de la Obra Madre. |
| `content[].proyecto` | `string` | `"PLAN 2024"` | Nombre del proyecto. |
| `content[].subproyecto` | `string` | `"LIMPIEZA"` | Nombre del subproyecto. |
| `content[].tipoPresupuesto` | `string` | `"OPEX"` | Clasificación presupuestaria (`OPEX` o `CAPEX`). |
| `content[].cantidadTotal` | `integer` | `167` | Cantidad consolidada de unidades de obra terminadas. |
| `content[].montoTotal` | `number` | `5686.71` | Importe consolidado en Soles (`BigDecimal` 2 decimales). |
| `content[].solicitudOc` | `string` | `"OP-2024-12-00001"` | Código de solicitud de orden de compra asociada. |
| `content[].proveedor` | `string` | `"PANGEA"` | Razón social de la Empresa Colaboradora (EECC). |
| `content[].nombreCliente` | `string` | `"LIMPIEZA NOVIEMBRE V1-1"` | Nombre comercial del cliente asociado. |
| `content[].estadoPlan` | `string` | `"CERTIFICADO"` | Estado observable actual de la Obra Madre (`RN-GLO-001`). |
| `content[].fechaRecepcion` | `string` | `"2024-12-15"` | Fecha administrativa de recepción (`YYYY-MM-DD`). |
| `content[].fechaRegistro` | `string` | `"2024-12-11T15:47:44Z"` | Fecha/hora de alta en ISO-8601 UTC. |
| `content[].tieneActa` | `boolean` | `true` | Habilita o deshabilita el botón de descarga de acta (`HU-PAN-006`). |
| `page.number` | `integer` | `0` | Página actual (base 0). |
| `page.size` | `integer` | `25` | Tamaño de página aplicado. |
| `page.totalElements` | `long` | `1240` | Total de registros que cumplen el filtro. |
| `page.totalPages` | `integer` | `50` | Total de páginas disponibles. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-028"` | Código informativo opcional (`MSG-PAN-001` si vacío, `MSG-PAN-028` si sin filtros). |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa con Datos (`HTTP 200 OK`)

```json
{
  "content": [
    {
      "itemplanMadre": "M-EXT-24-12-001",
      "cantidadHijos": 5,
      "ordenCompra": "9405698036",
      "estadoOc": "OC CERTIFICADA",
      "nombreObra": "LIMPIEZA NOVIEMBRE",
      "proyecto": "PLAN 2024",
      "subproyecto": "LIMPIEZA",
      "tipoPresupuesto": "OPEX",
      "cantidadTotal": 167,
      "montoTotal": 5686.71,
      "solicitudOc": "OP-2024-12-00001",
      "proveedor": "PANGEA",
      "nombreCliente": "LIMPIEZA NOVIEMBRE V1-1",
      "estadoPlan": "CERTIFICADO",
      "fechaRecepcion": "2024-12-15",
      "fechaRegistro": "2024-12-11T15:47:44Z",
      "tieneActa": true
    }
  ],
  "page": {
    "number": 0,
    "size": 25,
    "totalElements": 1,
    "totalPages": 1
  },
  "metadata": {
    "hasActiveFilters": true,
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Respuesta Exitosa Sin Resultados (`HTTP 200 OK` — `MSG-PAN-001`)

```json
{
  "content": [],
  "page": {
    "number": 0,
    "size": 25,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "hasActiveFilters": true,
    "noticeCode": "MSG-PAN-001",
    "noticeMessage": "No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."
  }
}
```

### 7.3 Error de Validación de Parámetros (`HTTP 400 Bad Request`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 400,
  "error": "Bad Request",
  "code": "PAN-VAL-400",
  "message": "El parámetro 'size' debe ser un valor permitido entre 1 y 100.",
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "path": "/api/v1/pangeaco/obras-madre"
}
```

### 7.4 Error de Autenticación / Permisos (`HTTP 401 Unauthorized` / `403 Forbidden`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente.",
  "correlationId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
  "path": "/api/v1/pangeaco/obras-madre"
}
```

### 7.5 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "c3d4e5f6-a7b8-9012-cdef-123456789012",
  "path": "/api/v1/pangeaco/obras-madre"
}
```

### 7.6 Error Interno de Infraestructura (`HTTP 500 Internal Server Error`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 500,
  "error": "Internal Server Error",
  "code": "PAN-INT-500",
  "message": "Ocurrió un error inesperado al consultar la bandeja de Obras Madre. Intente nuevamente.",
  "correlationId": "d4e5f6a7-b8c9-0123-defa-234567890123",
  "path": "/api/v1/pangeaco/obras-madre"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Operación / Flujo | Origen de Datos | Destino / Canal | Modo de Acceso | Observaciones de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Consulta Bandeja Obras Madre** | Aurora PostgreSQL Read Replica (`pangea_db`) | REST JSON hacia Angular | `READ-ONLY` | Sin bloqueos (`READ COMMITTED`); índice trigram en `itemplan_madre`. |
| **Catálogos Proyecto / Subproyecto** | Aurora PostgreSQL Read Replica | Caché distribuida + REST JSON | `READ-ONLY` | TTL 15 min para catálogos históricos casi estáticos. |
| **Exportación Excel / CSV / PDF** | Aurora PostgreSQL Read Replica (Cursor Streaming) | Stream HTTP binario al navegador | `READ-ONLY` | Sin persistencia temporal en S3 salvo reportes > 50,000 filas (fuera de alcance actual). |
| **Auditoría de Exportaciones** | `ms-pangeaco-query` | Kafka `telecom.pangeaco.auditoria.v1` | `ASYNC` (Opcional) | Evento CloudEvents `com.telecom.pangeaco.consulta.exportada` con usuario, filtros y cantidad exportada (sin impacto en latencia de descarga). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Vista / Esquema de Lectura Optimizado (DDL Referencial)

```sql
-- Esquema de consulta histórica Read-Only en Amazon Aurora PostgreSQL 16
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_madre (
    itemplan_madre        VARCHAR(30) PRIMARY KEY,
    nombre_obra           VARCHAR(255) NOT NULL,
    id_proyecto           INTEGER NOT NULL,
    id_subproyecto        INTEGER NOT NULL,
    id_estado_plan        INTEGER NOT NULL,
    id_empresa_colab      INTEGER NOT NULL,
    tipo_presupuesto      VARCHAR(10) NOT NULL CHECK (tipo_presupuesto IN ('OPEX', 'CAPEX')),
    orden_compra          VARCHAR(40),
    estado_oc             VARCHAR(60),
    codigo_solicitud_oc   VARCHAR(40),
    nombre_cliente        VARCHAR(200),
    cantidad_total        INTEGER DEFAULT 0,
    monto_total           NUMERIC(14,2) DEFAULT 0.00,
    fecha_recepcion       DATE,
    fecha_registro        TIMESTAMPTZ NOT NULL,
    ruta_acta_s3          VARCHAR(500)
);

-- Índices para garantizar p95 < 300ms en búsqueda parcial, multitenant y ordenamiento
CREATE INDEX IF NOT EXISTS idx_ipm_codigo_trgm
    ON pangeaco.itemplan_madre USING gin (LOWER(itemplan_madre) gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_ipm_eecc_fecha
    ON pangeaco.itemplan_madre (id_empresa_colab, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_ipm_filtros_compuesto
    ON pangeaco.itemplan_madre (id_proyecto, id_subproyecto, id_estado_plan, fecha_registro DESC);
```

### 9.2 Diagrama Entidad-Relación de Consulta (Mermaid Nativo)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    PROYECTO ||--o{ ITEMPLAN_MADRE : "clasifica"
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "especifica"
    EMPRESA_COLAB ||--o{ ITEMPLAN_MADRE : "ejecuta (RN-GLO-002)"
    ESTADO_PLAN ||--o{ ITEMPLAN_MADRE : "define_estado"
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "consolida_oc (RN-PAN-002)"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        varchar nombre_obra
        int id_proyecto FK
        int id_subproyecto FK
        int id_estado_plan FK
        int id_empresa_colab FK
        varchar tipo_presupuesto
        varchar orden_compra
        varchar estado_oc
        numeric monto_total
        int cantidad_total
        timestamptz fecha_registro
        varchar ruta_acta_s3
    }
    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        int id_estado_plan FK
        numeric monto_final
    }
    PROYECTO {
        int id_proyecto PK
        varchar nombre_proyecto
    }
    SUBPROYECTO {
        int id_subproyecto PK
        int id_proyecto FK
        varchar nombre_subproyecto
    }
    EMPRESA_COLAB {
        int id_empresa_colab PK
        varchar razon_social
    }
    ESTADO_PLAN {
        int id_estado_plan PK
        varchar descripcion
    }
    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar estado
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Auditor)
    participant UI as Angular 17+ (BandejaObraMadreComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as ObraMadreQueryController
    participant Svc as ObraMadreQueryService
    participant Repo as ObraMadreReadRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Usuario, DB: 1. Precarga Inicial / Aplicación de Filtros Multicriterio
    Usuario->>UI: Accede a Consulta Itemplan Madre o confirma filtros en Modal
    UI->>GW: GET /api/v1/pangeaco/obras-madre?page=0&size=25&itemplanMadre=... (Bearer JWT)
    GW->>Auth: Valida firma JWT, expiración y scope pangeaco:obras-madre:read

    alt Token expirado o sin permisos
        Auth-->>GW: HTTP 401/403 (MSG-ERR-001)
        GW-->>UI: HTTP 401/403
        UI-->>Usuario: Muestra MSG-ERR-001 y redirige a autenticación
    else Token autorizado
        Auth->>Ctrl: Contexto autenticado (roles, empresaColabId)
        Ctrl->>Svc: consultarObrasMadre(filterRequest, securityContext)
        Svc->>Svc: Evalúa RN-GLO-002 (inyecta empresaColabId si ROLE_EECC)
        Svc->>Repo: findAll(ObraMadreSpecification, Pageable[0,25])
        Repo->>DB: SELECT ... FROM pangeaco.itemplan_madre (statement_timeout=9s)

        alt Tiempo excede 9s / 10s
            DB-->>Repo: QueryTimeoutException
            Repo-->>Svc: Timeout
            Svc-->>Ctrl: Lanza QueryTimeoutApiException (MSG-PAN-005)
            Ctrl-->>GW: HTTP 504 Gateway Timeout
            GW-->>UI: HTTP 504 (MSG-PAN-005)
            UI-->>Usuario: Muestra aviso MSG-PAN-005 sugiriendo acotar filtros
        else Consulta exitosa
            DB-->>Repo: Page<ObraMadreProjection>
            Repo-->>Svc: Resultados paginados
            Svc->>Svc: Mapea DTO camelCase y agrega MSG-PAN-001 si lista vacía
            Svc-->>Ctrl: PagedObraMadreResponseDTO
            Ctrl-->>GW: HTTP 200 OK
            GW-->>UI: HTTP 200 OK + JSON
            UI-->>Usuario: Renderiza grilla de 16 columnas, paginación y acciones de solo lectura
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API (`Gobierno de API`):** Versionamiento en URI (`/api/v1/`), recursos en plural kebab-case (`/obras-madre`), payloads estrictamente en `camelCase`, contrato OpenAPI 3.0.3 documentado y códigos HTTP semánticos (`200`, `400`, `401`, `403`, `504`, `500`).
* **CoE Seguridad (`CoE Seguridad` / `Lineamiento DevSecOps`):** Principio de mínimo privilegio (usuario de base de datos exclusivamente `SELECT`), segregación multitenant obligatoria en servidor extraída exclusivamente del JWT (`RN-GLO-002`), prevención de SQL Injection mediante JPA Criteria/parámetros vinculados y lista blanca para `sort`. Secretos gestionados en AWS Secrets Manager sin credenciales en código.
* **CoE Observabilidad (`CoE Observabilidad`):** Trazabilidad distribuida mediante `X-Correlation-Id`, logs estructurados JSON con patrón `{Servicio}: code--> {code}:message->{message}`, exportación de métricas RED (Rate, Errors, Duration) hacia Prometheus/CloudWatch.
* **CoE FrontEnd (`FrontEnd`):** Arquitectura de Microfrontends en Angular 17+ con Native Federation, Standalone Components, Signals reactivos para el estado de filtros/columnas y lazy loading de módulos de exportación.
* **CoE Arquitectura / FinOps:** Uso de Amazon Aurora Reader Endpoint para evitar carga sobre nodos transaccionales y exportación en streaming para minimizar memoria asignada a los contenedores EKS.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3, DTOs `camelCase`, índices PostgreSQL (`pg_trgm` + compuesto) y segregación RBAC definidos.
- [ ] Cobertura de pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + Jasmine/Jest) $\ge 85\%$.
- [ ] Pruebas de carga validando $p95 < 300\text{ ms}$ con 100,000+ obras madre históricas y timeout preventivo en 10s.
- [ ] Análisis SAST/DAST y SonarQube en verde (0 vulnerabilidades críticas/altas, Quality Gate Passed).
- [ ] Documentación OpenAPI publicada y desplegada en Staging con `/actuator/health` en estado `UP`.
