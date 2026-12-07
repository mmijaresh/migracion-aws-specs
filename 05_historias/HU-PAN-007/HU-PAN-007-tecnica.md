---
id: HU-PAN-007
title: "Especificación Técnica (SDD): Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-007
  - RN-PAN-013
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-007 -- Especificación Técnica (SDD): Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define la arquitectura de consulta *Server-Side*, los contratos REST OpenAPI 3.0.3, las estrategias de indexación sobre Amazon Aurora PostgreSQL 16 (Read Replica), la proyección del vínculo jerárquico con la Obra Madre (`RN-PAN-001`) y las alertas de quiebre activo (`RN-PAN-007`), así como los controles de seguridad RBAC/multitenant (`RN-GLO-002`) para la bandeja de **Consulta de Itemplan** en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Consulta Paginada Server-Side (`GET /api/v1/pangeaco/itemplans`):**
   - Soportar paginación estricta en servidor (`page=0`, `size=10` por defecto; opciones permitidas en UI `10`, `25`, `50`, `100`, `@Min(1) @Max(100)`), ordenamiento parametrizado por lista blanca (por defecto `fechaRegistro,desc`) y búsqueda rápida libre (`search`).
   - Validar el formato estricto del parámetro opcional `itemplan` mediante expresión regular `^\d{2}-\d{10}$` (13 caracteres, ej. `24-0000000001`), retornando `HTTP 400 Bad Request` con código `MSG-PAN-009` cuando no cumpla la máscara.
   - Evaluar filtros multicriterio combinados: `itemplan`, `idProyecto`, `idSubProyecto`, lista múltiple `estados` (`idEstadoPlan` o códigos de estado oficiales `RN-GLO-001`) y `search`.
   - Retornar en cada respuesta paginada tanto `recordsTotal` (total accesible por el tenant del usuario sin filtros de búsqueda) como `recordsFiltered` (total coincidente con los criterios aplicados), además de `data[]` con `itemplan`, `itemplanMadre`, `nombrePlanMadre`, `nombrePlan`, `subproyecto`, `cantidadFactorPlanificado`, `proveedor`, `idEstadoPlan`, `estadoPlan`, `fechaRegistro`, `hasQuiebre`, `quiebreDetalle` (`motivo`, `observacion`, `usuario`, `fechaRegistro`) y la bandera derivada `permiteConsultarEvidencias` (`true` en estados posteriores a `DISEÑO`).
2. **Catálogos de Filtrado en Cascada:**
   - Exponer `GET /api/v1/pangeaco/catalogos/proyectos`, `GET /api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` y `GET /api/v1/pangeaco/catalogos/estados-plan` con caché de lectura de baja latencia (TTL 15 min) para alimentar el autocompletado y la dependencia Proyecto $\rightarrow$ Subproyecto del modal.
3. **Segregación Multitenant Inalterable (`RN-GLO-002`) e Inmutabilidad (`RN-PAN-005`):**
   - Extraer `roles`, `scope` y `empresaColabId` exclusivamente desde el token JWT verificado. Para usuarios con `ROLE_EECC` (sin roles globales), inyectar obligatoriamente `WHERE i.id_empresa_colab = :empresaColabId` tanto en `recordsTotal` como en `recordsFiltered` y `data`. Si un cliente intenta forzar un parámetro `idEmpresaColab` distinto al de su token, rechazar con `HTTP 403 Forbidden` y `MSG-ERR-001`.
   - Ejecutar todas las operaciones bajo `@Transactional(readOnly = true)` contra Amazon Aurora PostgreSQL Reader Endpoint con usuario de base de datos limitado a `SELECT`.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   ├── ItemplanQueryController.java
│   └── CatalogoPangeaController.java
├── service/
│   ├── ItemplanQueryService.java
│   └── CatalogoPangeaService.java
├── repository/
│   ├── ItemplanReadRepository.java
│   ├── ItemplanSpecification.java
│   └── CatalogoReadRepository.java
├── model/
│   ├── ItemplanReadEntity.java
│   ├── ItemplanMadreReadEntity.java
│   ├── ItemplanQuiebreReadEntity.java
│   ├── ProyectoReadEntity.java
│   ├── SubproyectoReadEntity.java
│   ├── EmpresaColabReadEntity.java
│   └── EstadoPlanReadEntity.java
├── dto/
│   ├── request/ItemplanFilterRequestDTO.java
│   └── response/
│       ├── ItemplanRowResponseDTO.java
│       ├── QuiebreDetalleResponseDTO.java
│       ├── PagedItemplanResponseDTO.java
│       └── CatalogoItemResponseDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT (OIDC/JWKS), timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless, HPA 2..6 réplicas (CPU 70%). |
| **Frontend Microfrontend** | Angular 17+ (Native Federation en S3 + CloudFront) | Standalone Components (`BandejaItemplanHijoComponent`, `ModalFiltroItemplanComponent`), Angular Signals, paginación server-side con estado persistente ante apertura de modales (`HU-PAN-008`..`010`). |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**. Rol BD `pangea_readonly` con privilegio exclusivo `SELECT`. |
| **Pool de Conexiones** | HikariCP | `read-only: true`, `maximum-pool-size: 30`, `minimum-idle: 5`, `connection-timeout: 5000ms`, `statement_timeout: 9000ms`. |
| **Caché de Catálogos** | Amazon ElastiCache (Redis) / Caffeine | TTL 15 minutos para proyectos, subproyectos y estados del plan; invalidación automática por expiración. |
| **Gestor de Secretos** | AWS Secrets Manager | Credenciales de conexión de solo lectura rotadas automáticamente e inyectadas vía External Secrets Operator (ESO). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados con `correlationId`, trazas distribuidas y métricas RED (Rate, Errors, Duration) p50/p95/p99. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica disponibilidad del proceso JVM.
* `GET /actuator/health/readiness` — Valida pool HikariCP contra Aurora Reader Endpoint y conectividad de caché de catálogos.
* `GET /actuator/prometheus` — Expone métricas `http_server_requests_seconds` y tiempos de ejecución de `ItemplanSpecification`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial Retornado | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de re-autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:itemplans:read`, `ROLE_EECC` sin claim `empresaColabId` o intento forzado de consultar otra EECC | `MSG-ERR-001` | `@PreAuthorize` + verificación de tenant en `TenantSecurityContextExtractor` + alerta en CloudWatch. |
| **`PAN-MASK-400`** | `400` | Parámetro `itemplan` no cumple patrón `^\d{2}-\d{10}$` (13 caracteres) | `MSG-PAN-009` | Validación `@Pattern` en `ItemplanFilterRequestDTO` rechaza antes de consultar Aurora. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`page < 0`, `size` fuera de `1..100`, `sort` fuera de lista blanca, `idProyecto` no positivo) | Error de validación controlada | `@Validated` con `jakarta.validation` + lista blanca estricta de campos ordenables. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta paginada o búsqueda libre excede `statement_timeout` (9s) o timeout de API Gateway (10s) | `MSG-PAN-005` | Cancelación de sentencia PostgreSQL (`QueryTimeoutException`) y notificación amigable en UI. |
| **`PAN-DB-503`** | `503` | Pérdida temporal de conectividad con Aurora Read Replica | Error temporal de disponibilidad | Circuit Breaker Resilience4j (`slidingWindowSize: 20`, `failureRateThreshold: 50%`) + reporte en `/actuator/health`. |
| **`PAN-INT-500`** | `500` | Excepción inesperada en ensamblado de DTO o mapeo | Error interno controlado | `GlobalExceptionHandler` registra stack trace completo con `correlationId` y retorna respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Todas las excepciones controladas y logs de error siguen estrictamente el formato corporativo:
`{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '24-00012' no cumple el patrón de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Token JWT expirado o ausente al consultar bandeja de Itemplans Hijos.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: No cuenta con los permisos necesarios para consultar obras de la empresa colaboradora seleccionada.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido en consulta paginada de Itemplans Hijos.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error técnico no controlado al consultar Itemplans Hijos.`

### 4.2 Flujo Técnico de Orquestación
1. **Validación de Seguridad y Contexto Multitenant (`RN-GLO-002`):**
   - `JwtAuthenticationFilter` valida la firma RS256, expiración y scope `pangeaco:itemplans:read`.
   - `TenantSecurityContextExtractor` determina si el usuario opera en modo `GLOBAL` (`ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_AUDITOR_PANGEA`) o `TENANT_EECC` (`ROLE_EECC`). Si `ROLE_EECC` intenta enviar un filtro de contrata distinto al claim `empresaColabId` del JWT, lanza `ForbiddenTenantAccessException` (`403 / MSG-ERR-001`).
2. **Validación de Entrada y Lista Blanca de Ordenamiento (`RN-PAN-013`):**
   - Valida `itemplan` contra `^\d{2}-\d{10}$` cuando está presente (`400 / MSG-PAN-009`).
   - Mapea el parámetro `sort` contra una lista blanca cerrada (`fechaRegistro`, `itemplan`, `itemplanMadre`, `nombrePlan`, `estadoPlan`) evitando inyección SQL en cláusulas `ORDER BY`. Por defecto ordena por `fechaRegistro DESC, itemplan DESC`.
3. **Ejecución Paginada Server-Side en Aurora Read Replica (`RN-PAN-005`):**
   - Ejecuta la consulta base `SELECT` con `JOIN` a `itemplan_madre`, `subproyecto`, `empresa_colab`, `estado_plan` y `LEFT JOIN` al quiebre activo más reciente en `itemplan_quiebre` (`activo = true`).
   - Calcula `recordsTotal` (conteo cacheado o indexado acotado al tenant del usuario) y `recordsFiltered` (conteo con los predicados activos). Cuando `recordsFiltered == 0`, omite la consulta de filas y retorna `HTTP 200 OK` con `data: []` y `metadata.noticeCode = "MSG-PAN-001"`.
   - Evalúa `permiteConsultarEvidencias = idEstadoPlan NOT IN (ESTADO_REGISTRADO, ESTADO_DISENO)` para controlar la visibilidad del disparador `Evidencia` (`HU-PAN-010`) en la grilla.
4. **Cascada de Catálogos para Modal de Filtros:**
   - Al abrir el modal, Angular invoca `GET /catalogos/proyectos` y `GET /catalogos/estados-plan` (si no están en estado local). Al seleccionar un proyecto, invoca `GET /catalogos/proyectos/{idProyecto}/subproyectos` y resetea el control dependiente.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3 Resumido

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans` | `pangeaco:itemplans:read` | Consulta paginada server-side de Itemplans Hijos con filtros multicriterio, búsqueda rápida y alerta de quiebre. |
| `GET` | `/api/v1/pangeaco/catalogos/proyectos` | `pangeaco:itemplans:read` | Listado maestro de proyectos para selector con autocompletado. |
| `GET` | `/api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` | `pangeaco:itemplans:read` | Listado dependiente en cascada de subproyectos del proyecto seleccionado. |
| `GET` | `/api/v1/pangeaco/catalogos/estados-plan` | `pangeaco:itemplans:read` | Catálogo oficial de estados del ciclo de vida para selección múltiple. |

### 5.2 Parámetros de Entrada — `GET /api/v1/pangeaco/itemplans`

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` válido. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad E2E distribuida. |
| `itemplan` | Query | `string` | No | `null` | Código exacto de 13 caracteres (`@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`). |
| `idProyecto` | Query | `integer` | No | `null` | Identificador positivo de proyecto (`@Positive`). |
| `idSubProyecto` | Query | `integer` | No | `null` | Identificador positivo de subproyecto dependiente (`@Positive`). |
| `estados` | Query | `List<string>` | No | `null` | Lista separada por comas de estados del plan (ej. `EN OBRA,TERMINADO` o IDs oficiales). |
| `search` | Query | `string` | No | `null` | Texto libre de buscador rápido global (máx. 100 caracteres, saneado contra SQLi). |
| `page` | Query | `integer` | No | `0` | Índice de página base 0 (`@Min(0)`). |
| `size` | Query | `integer` | No | `10` | Tamaño de bloque (`10`, `25`, `50`, `100`; `@Min(1) @Max(100)`). |
| `sort` | Query | `string` | No | `fechaRegistro,desc` | Campo y dirección en lista blanca (`fechaRegistro`, `itemplan`, `itemplanMadre`, `nombrePlan`, `estadoPlan`). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción Funcional |
| :--- | :---: | :--- | :--- |
| `recordsTotal` | `long` | `48520` | Total general de obras hijas visibles para el tenant del usuario (sin filtros). |
| `recordsFiltered` | `long` | `142` | Total de obras hijas que cumplen los filtros y búsqueda rápida aplicados. |
| `page.number` | `integer` | `0` | Página actual (base 0). |
| `page.size` | `integer` | `10` | Tamaño de bloque aplicado (`10`, `25`, `50`, `100`). |
| `page.totalPages` | `integer` | `15` | Total de páginas resultantes (`ceil(recordsFiltered / size)`). |
| `data[].itemplan` | `string` | `"24-0000000001"` | Código único de 13 caracteres del Itemplan Hijo. |
| `data[].itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código de la Obra Madre asociada (`RN-PAN-001`). |
| `data[].nombrePlanMadre` | `string` | `"cableado edificios 2024"` | Denominación de la Obra Madre rectora (`RN-PAN-001`). |
| `data[].nombrePlan` | `string` | `"EDIFICIO RESIDENCIAL LOS ALMENDROS - BLOCK B"` | Denominación descriptiva de la Obra Hija. |
| `data[].subproyecto` | `string` | `"FTTH EDIFICIOS"` | Nombre descriptivo del subproyecto. |
| `data[].cantidadFactorPlanificado` | `integer` | `48` | Factor planificado de unidades/accesos (o `null`; UI renderiza `"-"`). |
| `data[].proveedor` | `string` | `"COBRA PERU S.A."` | Razón social de la Empresa Colaboradora (EECC). |
| `data[].idEstadoPlan` | `integer` | `3` | Identificador numérico del estado del plan. |
| `data[].estadoPlan` | `string` | `"EN OBRA"` | Nombre oficial del estado operativo actual (`RN-GLO-001`). |
| `data[].fechaRegistro` | `string` | `"2024-11-18T14:22:10Z"` | Estampa temporal de alta en ISO-8601 UTC (UI formatea `YYYY-MM-DD HH:mm:ss` en `America/Lima`). |
| `data[].hasQuiebre` | `boolean` | `true` | Indica si existe un quiebre técnico activo para mostrar el indicador en `ITEM PLAN` (`RN-PAN-007`). |
| `data[].quiebreDetalle` | `object` | `{ motivo, observacion, usuario, fechaRegistro }` | Detalle para tooltip contextual cuando `hasQuiebre = true` (o `null`). |
| `data[].permiteConsultarEvidencias` | `boolean` | `true` | `true` si la obra se encuentra en estado posterior a `DISEÑO`; controla visibilidad del botón `Evidencia` (`HU-PAN-010`). |
| `metadata.noticeCode` | `string` | `"MSG-PAN-001"` | Presente cuando `recordsFiltered == 0`; `null` en consultas con datos. |
| `metadata.noticeMessage` | `string` | `"No se encontraron obras..."` | Texto oficial del mensaje cuando `noticeCode` está presente. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Paginada con Alerta de Quiebre (`HTTP 200 OK`)

```json
{
  "recordsTotal": 48520,
  "recordsFiltered": 2,
  "page": {
    "number": 0,
    "size": 10,
    "totalPages": 1
  },
  "data": [
    {
      "itemplan": "24-0000000001",
      "itemplanMadre": "M-EXT-24-12-001",
      "nombrePlanMadre": "cableado edificios 2024",
      "nombrePlan": "EDIFICIO RESIDENCIAL LOS ALMENDROS - BLOCK B",
      "subproyecto": "FTTH EDIFICIOS",
      "cantidadFactorPlanificado": 48,
      "proveedor": "COBRA PERU S.A.",
      "idEstadoPlan": 3,
      "estadoPlan": "EN OBRA",
      "fechaRegistro": "2024-11-18T14:22:10Z",
      "hasQuiebre": true,
      "quiebreDetalle": {
        "motivo": "INCONSISTENCIA EN EVIDENCIAS DE POTENCIA",
        "observacion": "Pendiente subsanar medición OTDR en caja terminal piso 4.",
        "usuario": "FERNANDO LOZADA",
        "fechaRegistro": "2025-01-14T16:40:00Z"
      },
      "permiteConsultarEvidencias": true
    },
    {
      "itemplan": "24-0000000002",
      "itemplanMadre": "M-EXT-24-12-001",
      "nombrePlanMadre": "cableado edificios 2024",
      "nombrePlan": "EDIFICIO RESIDENCIAL SAN BORJA NORTE",
      "subproyecto": "FTTH EDIFICIOS",
      "cantidadFactorPlanificado": null,
      "proveedor": "COBRA PERU S.A.",
      "idEstadoPlan": 2,
      "estadoPlan": "DISEÑO",
      "fechaRegistro": "2024-11-15T09:10:05Z",
      "hasQuiebre": false,
      "quiebreDetalle": null,
      "permiteConsultarEvidencias": false
    }
  ],
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Respuesta Exitosa Sin Resultados (`HTTP 200 OK` — `MSG-PAN-001`)

```json
{
  "recordsTotal": 48520,
  "recordsFiltered": 0,
  "page": {
    "number": 0,
    "size": 10,
    "totalPages": 0
  },
  "data": [],
  "metadata": {
    "noticeCode": "MSG-PAN-001",
    "noticeMessage": "No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."
  }
}
```

### 7.3 Error de Validación de Máscara de Código Itemplan (`HTTP 400 Bad Request` — `MSG-PAN-009`)

```json
{
  "timestamp": "2026-12-06T23:55:19Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-PAN-009",
  "message": "El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001).",
  "correlationId": "f1a2b3c4-d5e6-7890-abcd-1234567890ab",
  "path": "/api/v1/pangeaco/itemplans"
}
```

### 7.4 Error de Acceso Multitenant / Permisos (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-06T23:55:19Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar obras de la empresa colaboradora seleccionada.",
  "correlationId": "a2b3c4d5-e6f7-8901-bcde-2345678901bc",
  "path": "/api/v1/pangeaco/itemplans"
}
```

### 7.5 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`) y Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:55:19Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "b3c4d5e6-f7a8-9012-cdef-3456789012cd",
  "path": "/api/v1/pangeaco/itemplans"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Operación / Flujo | Origen de Datos | Destino / Canal | Modo de Acceso | Observaciones de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bandeja Server-Side de Itemplans Hijos** | Aurora PostgreSQL Read Replica (`itemplan`, `itemplan_madre`, `itemplan_quiebre`, catálogos) | REST JSON hacia Angular | `READ-ONLY` | Sin bloqueos (`READ COMMITTED`); `statement_timeout = 9000ms`; índice compuesto multitenant y trigram para `search`. |
| **Catálogos Proyecto / Subproyecto / Estados** | Aurora PostgreSQL Read Replica | Caché Redis/Caffeine + REST JSON | `READ-ONLY` | TTL 15 min para acelerar apertura del modal de filtros y cascada Proyecto $\rightarrow$ Subproyecto. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | La descarga de evidencias se delega a la historia subordinada `HU-PAN-010`. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación pura de solo lectura (`RN-PAN-005`); no emite eventos de dominio. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices Server-Side

```sql
-- Extensión para búsqueda rápida global eficiente sobre nombres y códigos
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE IF NOT EXISTS pangeaco.itemplan (
    itemplan                    VARCHAR(13) PRIMARY KEY,
    itemplan_madre              VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    nombre_plan                 VARCHAR(255) NOT NULL,
    id_proyecto                 INTEGER NOT NULL REFERENCES pangeaco.proyecto(id_proyecto),
    id_subproyecto              INTEGER NOT NULL REFERENCES pangeaco.subproyecto(id_subproyecto),
    id_empresa_colab            INTEGER NOT NULL REFERENCES pangeaco.empresa_colab(id_empresa_colab),
    id_estado_plan              INTEGER NOT NULL REFERENCES pangeaco.estado_plan(id_estado_plan),
    cantidad_factor_planificado INTEGER,
    fecha_registro              TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_quiebre (
    id_quiebre                  BIGSERIAL PRIMARY KEY,
    itemplan                    VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    motivo_quiebre              VARCHAR(200) NOT NULL,
    observacion                 TEXT,
    usuario_registro            VARCHAR(150) NOT NULL,
    fecha_registro              TIMESTAMPTZ NOT NULL,
    activo                      BOOLEAN NOT NULL DEFAULT TRUE
);

-- Índices compuestos para paginación server-side, segregación EECC y filtros multicriterio
CREATE INDEX IF NOT EXISTS idx_itemplan_eecc_fecha_desc
    ON pangeaco.itemplan (id_empresa_colab, fecha_registro DESC, itemplan DESC);

CREATE INDEX IF NOT EXISTS idx_itemplan_filtros_compuesto
    ON pangeaco.itemplan (id_proyecto, id_subproyecto, id_estado_plan, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_itemplan_madre_fk
    ON pangeaco.itemplan (itemplan_madre);

CREATE INDEX IF NOT EXISTS idx_itemplan_nombre_trgm
    ON pangeaco.itemplan USING gin (LOWER(nombre_plan) gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_itemplan_quiebre_activo
    ON pangeaco.itemplan_quiebre (itemplan, fecha_registro DESC)
    WHERE activo = TRUE;
```

### 9.2 Diagrama Entidad-Relación de Consulta (Mermaid Nativo)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    PROYECTO ||--o{ ITEMPLAN : "clasifica"
    SUBPROYECTO ||--o{ ITEMPLAN : "especifica"
    EMPRESA_COLAB ||--o{ ITEMPLAN : "ejecuta (RN-GLO-002)"
    ESTADO_PLAN ||--o{ ITEMPLAN : "define_estado"
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    ITEMPLAN ||--o{ ITEMPLAN_QUIEBRE : "registra_quiebre (RN-PAN-007)"

    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        varchar nombre_plan
        int id_proyecto FK
        int id_subproyecto FK
        int id_empresa_colab FK
        int id_estado_plan FK
        int cantidad_factor_planificado
        timestamptz fecha_registro
    }
    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        varchar nombre_obra
        int id_empresa_colab FK
    }
    ITEMPLAN_QUIEBRE {
        bigint id_quiebre PK
        varchar itemplan FK
        varchar motivo_quiebre
        text observacion
        varchar usuario_registro
        timestamptz fecha_registro
        boolean activo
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
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Supervisor / Auditor)
    participant UI as Angular 17+ (BandejaItemplanHijoComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as ItemplanQueryController
    participant Svc as ItemplanQueryService
    participant Repo as ItemplanReadRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Usuario, DB: 1. Carga Inicial / Aplicación de Filtros Multicriterio Server-Side
    Usuario->>UI: Accede a Consulta de Itemplan o confirma filtros en Modal (Aceptar)
    UI->>UI: Valida máscara 13 chars (si código presente -> MSG-PAN-009)
    UI->>GW: GET /api/v1/pangeaco/itemplans?page=0&size=10&idProyecto=...&estados=... (Bearer JWT)
    GW->>Auth: Valida firma RS256, expiración y scope pangeaco:itemplans:read

    alt Token expirado o sin permiso
        Auth-->>GW: HTTP 401/403 (MSG-ERR-001)
        GW-->>UI: HTTP 401/403
        UI-->>Usuario: Muestra MSG-ERR-001 y bloquea acceso
    else Token autorizado
        Auth->>Ctrl: Contexto autenticado (roles, empresaColabId)
        Ctrl->>Ctrl: Valida patrón itemplan (^\d{2}-\d{10}$), page, size y sort whitelist
        alt Parámetro itemplan inválido
            Ctrl-->>UI: HTTP 400 Bad Request (MSG-PAN-009)
            UI-->>Usuario: Muestra alerta de formato MSG-PAN-009
        else Parámetros válidos
            Ctrl->>Svc: consultarItemplans(filterDTO, securityContext)
            Svc->>Svc: Aplica RN-GLO-002 (inyecta idEmpresaColab si ROLE_EECC)
            Svc->>Repo: countTotal(tenant) + findAll(ItemplanSpecification, Pageable)
            Repo->>DB: SELECT ... JOIN itemplan_madre LEFT JOIN itemplan_quiebre (statement_timeout=9s)

            alt Tiempo excede 9s / 10s
                DB-->>Repo: QueryTimeoutException
                Repo-->>Svc: Timeout
                Svc-->>Ctrl: Lanza QueryTimeoutApiException (MSG-PAN-005)
                Ctrl-->>UI: HTTP 504 Gateway Timeout (MSG-PAN-005)
                UI-->>Usuario: Muestra advertencia MSG-PAN-005
            else Consulta exitosa
                DB-->>Repo: Page<ItemplanRowProjection> + recordsTotal + recordsFiltered
                Repo-->>Svc: Resultados paginados
                Svc->>Svc: Mapea DTO camelCase, quiebreDetalle, permiteConsultarEvidencias y MSG-PAN-001 si vacío
                Svc-->>Ctrl: PagedItemplanResponseDTO
                Ctrl-->>UI: HTTP 200 OK + JSON
                UI-->>Usuario: Renderiza grilla, alertas de quiebre, resumen y botones solo lectura
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API (`Gobierno de API`):** Versionamiento en URI (`/api/v1/`), recursos en plural `kebab-case` (`/itemplans`, `/catalogos/estados-plan`), atributos JSON estrictamente `camelCase`, fechas ISO-8601 UTC con formateo visual `America/Lima` en Angular y contrato OpenAPI 3.0.3 completo.
* **CoE Seguridad (`CoE Seguridad` / `Lineamiento DevSecOps`):** Principio de mínimo privilegio (usuario Aurora exclusivo `SELECT`), aislamiento multitenant derivado exclusivamente de claims JWT (`RN-GLO-002`), prevención de SQL Injection mediante JPA Specifications/parámetros vinculados y lista blanca de campos `sort`, gestión de credenciales en AWS Secrets Manager vía ESO.
* **CoE Observabilidad (`CoE Observabilidad`):** Propagación de `X-Correlation-Id`, logs JSON estructurados bajo el patrón `{Servicio}: code--> {code}:message->{message}`, trazas OpenTelemetry y métricas Prometheus p95.
* **CoE FrontEnd (`FrontEnd`):** Microfrontend Angular 17+ con Native Federation, Standalone Components, Angular Signals para preservar filtros, paginación y ordenamiento durante la apertura/cierre de los modales subordinados (`HU-PAN-008`, `HU-PAN-009`, `HU-PAN-010`).
* **CoE Arquitectura / FinOps:** Descarga de tráfico analítico/consulta exclusivamente sobre Aurora PostgreSQL Reader Endpoint y caché de catálogos para minimizar IOPS y consumo de cómputo en EKS.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3, validación de máscara `^\d{2}-\d{10}$` (`MSG-PAN-009`), índices compuestos/trigram/parcial de quiebre y segregación RBAC definidos.
- [ ] Cobertura de pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + Jasmine/Jest) $\ge 85\%$ validando paginación server-side, cascada Proyecto $\rightarrow$ Subproyecto, quiebres activos, estado vacío `MSG-PAN-001` y bloqueo multitenant EECC.
- [ ] Pruebas de carga validando $p95 < 300\text{ ms}$ con 100,000+ Itemplans Hijos históricos y timeout preventivo en 10 s (`MSG-PAN-005`).
- [ ] Análisis SAST/DAST y SonarQube en verde (0 vulnerabilidades críticas/altas, Quality Gate Passed).
- [ ] Documentación OpenAPI publicada y microservicio desplegado en Staging con `/actuator/health` en estado `UP`.
