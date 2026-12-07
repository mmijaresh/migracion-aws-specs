---
id: HU-PAN-016
title: "Especificación Técnica (SDD): Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX"
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-005
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-010
  - RN-PAN-021
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-016 -- Especificación Técnica (SDD): Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define la autorización específica CAPEX en doble barrera (Angular Route Guard + Spring Security), el contrato REST OpenAPI 3.0.3 para las 26 columnas **CAPEX** (`pep1`, `pep2`) sobre Amazon Aurora PostgreSQL 16 (Read Replica), el saneamiento de códigos SAP (`solpedCesta`, `ordenCompra`), el cálculo de equivalencia `P`, `Q`, `P*Q` y la exportación streaming en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Autorización Específica CAPEX (`RN-PAN-010` / `RN-GLO-002`):**
   - El controlador `SolicitudOcMadreController` evalúa explícitamente `tipoPresupuesto == CAPEX` y exige el scope `pangeaco:solicitudes-oc-capex:read` (vía `PresupuestoAccessAuthorizer` / `@PreAuthorize`). Un usuario autenticado con permiso OPEX pero sin permiso CAPEX recibe `HTTP 403 Forbidden` con `MSG-ERR-001` y genera evento de auditoría de seguridad en CloudWatch.
   - En Angular 17+, la ruta `/dashboard/capex/solicitudes-oc-madre` incorpora `capexPermissionGuard` para bloquear la carga de la vista antes de emitir peticiones API.
2. **Bandeja Paginada de Solicitudes OC CAPEX (`GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX`):**
   - Filtra estrictamente subproyectos CAPEX (`sp.tipo_presupuesto = 'CAPEX'`, `RN-PAN-010`) proyectando `pep1` y `pep2` (omitiendo las columnas OPEX `ceco`, `cuenta`, `areaFuncional`, `lineaOpex`).
   - Aplica la compuerta `RN-PAN-008`: toda transacción `CERTIFICACION OC` requiere `id_estado_firma = 5` (`FIRMA_COMPLETADA`).
   - Sanitiza `itemplanMadre` (eliminando guiones bajos residuales) y limpia caracteres ocultos/de control (`[\r\n\t\u0000-\u001F\u007F]`) en `solpedCesta` y `ordenCompra` mediante `REGEXP_REPLACE(..., '[[:cntrl:]\s]+', '', 'g')` o normalización equivalente en capa Service.
   - Calcula `costoTotal` (`montoTotalPQ`) como `SUM(pos.costo_mo)` y `cantidadEquivalenteQ` en `BigDecimal` (`HALF_UP`) con protección contra división por cero (`NULLIF(ipm.preciario, 0)` $\rightarrow$ `0.00`, `RN-PAN-009`).
   - Serializa `fechaCreacion`, `fechaValida` y `fechaCancelacion` en ISO-8601 UTC (corrigiendo el bug legacy de minutos).
   - Si no existen registros coincidentes $\rightarrow$ `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-023"`.
3. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/solicitudes-oc-madre/export?tipoPresupuesto=CAPEX`):**
   - Revalida el scope `pangeaco:solicitudes-oc-capex:read` y genera `xlsx` (Apache POI SXSSF), `csv` (UTF-8 con BOM) o `pdf` (OpenPDF) validando `columns` contra la lista blanca de las 25 columnas CAPEX exportables (excluyendo `Acción`).
4. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Exclusivo `GET`, `@Transactional(readOnly = true)` contra Aurora Read Replica con rol `pangea_readonly` (`SELECT-only`).

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── SolicitudOcMadreController.java
├── security/
│   └── PresupuestoAccessAuthorizer.java
├── service/
│   ├── SolicitudOcMadreQueryService.java
│   └── SolicitudOcMadreExportService.java
├── repository/
│   └── SolicitudOcMadreReadRepository.java
├── dto/
│   └── response/
│       ├── SolicitudOcMadrePageResponseDTO.java
│       └── SolicitudOcCapexItemDTO.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x (Framework GENESIS), imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Amazon S3 (`telecom-pangeaco-actas-prod`) | Delegado exclusivamente a `HU-PAN-006` cuando el usuario pulsa `Descargar acta` en `CERTIFICACION OC`. |
| **Frontend Microfrontend** | Angular 17+ (`BandejaSolicitudOcCapexComponent`) | Standalone Component protegido por `capexPermissionGuard`, tabla de 26 columnas (`PEP1`, `PEP2`), buscador rápido, modal `FILTRAR` y exportación multiformato. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, auditoría de intentos `403` sobre CAPEX y métricas de latencia p95. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Estado vital del contenedor JVM.
* `GET /actuator/health/readiness` — Valida pool HikariCP contra Aurora Read Replica (`SELECT 1`).
* `GET /actuator/prometheus` — Métricas de latencia CAPEX, contadores de denegaciones `403` (`PAN-CAPEX-403`) y estados vacíos `MSG-PAN-023`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-CAPEX-403`** | `403` | Usuario autenticado sin scope `pangeaco:solicitudes-oc-capex:read` | `MSG-ERR-001` | `PresupuestoAccessAuthorizer` + `capexPermissionGuard` + auditoría de seguridad en CloudWatch. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`page < 0`, `size > 100`, `sort`/`columns` fuera de allowlist, `format` inválido) | Error de validación | `@Validated` + allowlist estricta en Controller contra SQL Injection. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta o exportación excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de query y aviso controlado en interfaz. |
| **`PAN-INT-500`** | `500` | Fallo inesperado de BD o motor de exportación streaming | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Token JWT expirado o ausente en consulta de bandeja Solicitudes OC CAPEX.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado a bandeja CAPEX; falta scope pangeaco:solicitudes-oc-capex:read.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Columna o criterio de ordenamiento no permitido en consulta CAPEX.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar solicitudes OC CAPEX.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al generar exportación streaming de solicitudes OC CAPEX.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación de Seguridad CAPEX (`PresupuestoAccessAuthorizer`):**
   - Verifica antes de cualquier consulta a BD que el JWT contenga `SCOPE_pangeaco:solicitudes-oc-capex:read`. Ante fallo, registra el evento con `userId`, `correlationId` y ruta, respondiendo `HTTP 403 Forbidden` (`MSG-ERR-001`).
2. **Consulta SQL Read-Only CAPEX (`RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`):**
   - Ejecuta `SELECT` sobre `pangeaco.solicitud_orden_compra soc` unido a `itemplan_madre ipm`, `subproyecto sp`, `proyecto pr`, `empresa_colaboradora ec` y agregación de `solicitud_orden_compra_posicion pos`.
   - Predicados obligatorios: `sp.tipo_presupuesto = 'CAPEX'` y `(soc.tipo_solicitud <> 'CERTIFICACION OC' OR soc.id_estado_firma = 5)`.
   - Proyecta `soc.pep1` y `soc.pep2` (excluyendo `ceco`, `cuenta`, `area_funcional`, `linea_opex`).
   - Saneamiento de códigos SAP: elimina caracteres de control, saltos de línea o espacios ocultos en `solped_cesta` y `orden_compra`.
   - Calcula `costoTotal` (`montoTotalPQ`) y `cantidadEquivalenteQ` en `BigDecimal` (`HALF_UP`) retornando `0.00` si `preciario` es `0` o `NULL`.
3. **Respuesta Vacía y Exportación Streaming:**
   - Si `totalElements == 0`, retorna `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-023"`.
   - `/export` revalida el permiso CAPEX y escribe en streaming validando `columns` contra la lista blanca de las 25 columnas CAPEX exportables.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre` | `pangeaco:solicitudes-oc-capex:read` *(cuando `tipoPresupuesto=CAPEX`)* | Consulta paginada de las 26 columnas de Solicitudes OC de Obra Madre CAPEX (`MSG-PAN-023` si vacío). |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre/export` | `pangeaco:solicitudes-oc-capex:read` *(cuando `tipoPresupuesto=CAPEX`)* | Exportación streaming (`xlsx`, `csv`, `pdf`) de la bandeja CAPEX respetando filtros y columnas visibles. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` vigente con scope `pangeaco:solicitudes-oc-capex:read`. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Trazabilidad distribuida E2E. |
| `tipoPresupuesto` | Query | `enum` | **Sí** | — | Valor `CAPEX` para esta historia (`RN-PAN-010`). |
| `itemplanMadre` | Query | `string` | No | `null` | Código de Obra Madre (`@Size(max=30)`). Sanitiza guiones bajos residuales. |
| `codigoSolicitud` | Query | `string` | No | `null` | Código puntual de solicitud (`@Size(max=40)`). |
| `search` | Query | `string` | No | `null` | Búsqueda rápida en grilla CAPEX (incluye `pep1`, `pep2`, `solpedCesta`, `ordenCompra`). |
| `page` / `size` | Query | `integer` | No | `0` / `20` | `page >= 0`, `size` entre `10` y `100` (solo endpoint JSON). |
| `sort` | Query | `string` | No | `fechaCreacion,desc` | Campo en lista blanca CAPEX + `asc|desc`. |
| `format` | Query | `enum` | **Sí** *(export)* | — | `xlsx`, `csv` o `pdf` (solo `/export`). |
| `columns` | Query | `string` | No *(export)* | Todas (25) | Lista CSV validada de columnas CAPEX exportables. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `tipoPresupuesto` | `string` | `"CAPEX"` | Presupuesto consultado (`RN-PAN-010`). |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-10-002"` | Columna 02: `Item plan Madre`. |
| `content[].codigoSolicitud` | `string` | `"OP-2024-10-00002"` | Columna 03: `Solicitud`. |
| `content[].tipoSolicitudId` | `integer` | `1` | Identificador numérico de transacción (`1` Creación, `2` Edición, `3` Certificación, `4` Anulación). |
| `content[].tipoSolicitudDesc` | `string` | `"CREACION OC"` | Columna 04: `Transaccion`. |
| `content[].proyecto` | `string` | `"PLAN 2024"` | Columna 05: `Proyecto`. |
| `content[].estadoSolicitud` | `string` | `"ATENDIDO"` | Columna 06: `Estado`. |
| `content[].subproyecto` | `string` | `"CABLEADO DE EDIFICIOS (CV)"` | Columna 07: `Subproyecto`. |
| `content[].empresaColab` | `string` | `"PANGEA"` | Columna 08: `EECC`. |
| `content[].costoTotal` | `number` | `991367.32` | Columna 09: `Costo Total` (`BigDecimal` escala 2). |
| `content[].costoSap` | `number` | `991.00` | Columna 10: `Costo Sap` (`BigDecimal` escala 2). |
| `content[].plan` | `string` | `"PLAN"` | Columna 11: `Plan`. |
| `content[].fechaCreacion` | `string` | `"2024-10-29T15:14:11Z"` | Columna 12: `Fecha creacion` ISO-8601 UTC (minutos reales). |
| `content[].usuarioValida` | `string` | `"Jorge Soto"` | Columna 13: `Usua Valida`. |
| `content[].fechaValida` | `string` | `"2024-11-04T15:38:59Z"` | Columna 14: `Fecha Valida` ISO-8601 UTC. |
| `content[].pep1` | `string` | `"P-0055-24-1460-00001"` | Columna 15 *(CAPEX)*: `PEP1`. |
| `content[].pep2` | `string` | `null` | Columna 16 *(CAPEX)*: `PEP2`. |
| `content[].solpedCesta` | `string` | `"9216351"` | Columna 17: `SolPed` limpio de caracteres ocultos. |
| `content[].ordenCompra` | `string` | `"9405619703"` | Columna 18: `Orden Compra` limpio de caracteres ocultos. |
| `content[].codigoCertificacion` | `string` | `"5045501636"` / `null` | Columna 19: `Cod. Certificacion`. |
| `content[].fechaCancelacion` | `string` | `null` | Columna 20: `Fecha Cancelado`. |
| `content[].situacionEstatus` | `string` | `null` | Columna 21: `Situacion`. |
| `content[].contratoMarco` | `string` | `"3300275213"` | Columna 22: `Contrato Marco`. |
| `content[].codigoMaterial` | `string` | `"5000025716"` | Columna 23: `Código de material`. |
| `content[].precioUnitarioP` | `number` | `240.74` | Columna 24: `P` (Preciario unitario CAPEX). |
| `content[].cantidadEquivalenteQ` | `number` | `4118.00` | Columna 25: `Q = ROUND(costoTotal / P, 2)` (`0.00` si `P = 0`). |
| `content[].montoTotalPQ` | `number` | `991367.32` | Columna 26: `P*Q` consolidado. |
| `content[].tieneActa` | `boolean` | `true` | Controla visibilidad de `Descargar acta` en `CERTIFICACION OC` (`RN-PAN-021`). |
| `page` | `object` | `{number:0, size:20, totalElements:5, totalPages:1}` | Metadatos de paginación. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-023"` / `null` | Código de estado vacío cuando `content` está vacío. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Bandeja CAPEX (`HTTP 200 OK`)

```json
{
  "tipoPresupuesto": "CAPEX",
  "content": [
    {
      "itemplanMadre": "M-EXT-24-10-002",
      "codigoSolicitud": "OP-2024-10-00002",
      "tipoSolicitudId": 1,
      "tipoSolicitudDesc": "CREACION OC",
      "proyecto": "PLAN 2024",
      "estadoSolicitud": "ATENDIDO",
      "subproyecto": "CABLEADO DE EDIFICIOS (CV)",
      "empresaColab": "PANGEA",
      "costoTotal": 991367.32,
      "costoSap": 991.00,
      "plan": "PLAN",
      "fechaCreacion": "2024-10-29T15:14:11Z",
      "usuarioValida": "Jorge Soto",
      "fechaValida": "2024-11-04T15:38:59Z",
      "pep1": "P-0055-24-1460-00001",
      "pep2": null,
      "solpedCesta": "9216351",
      "ordenCompra": "9405619703",
      "codigoCertificacion": null,
      "fechaCancelacion": null,
      "situacionEstatus": null,
      "contratoMarco": "3300275213",
      "codigoMaterial": "5000025716",
      "precioUnitarioP": 240.74,
      "cantidadEquivalenteQ": 4118.00,
      "montoTotalPQ": 991367.32,
      "tieneActa": false
    },
    {
      "itemplanMadre": "M-EXT-24-10-002",
      "codigoSolicitud": "OP-2025-03-00002",
      "tipoSolicitudId": 3,
      "tipoSolicitudDesc": "CERTIFICACION OC",
      "proyecto": "PLAN 2024",
      "estadoSolicitud": "ATENDIDO",
      "subproyecto": "CABLEADO DE EDIFICIOS (CV)",
      "empresaColab": "PANGEA",
      "costoTotal": 954534.10,
      "costoSap": 954534.10,
      "plan": "PLAN",
      "fechaCreacion": "2025-03-31T07:22:11Z",
      "usuarioValida": "JORGE VASQUEZ",
      "fechaValida": "2025-04-01T21:53:55Z",
      "pep1": "P-0055-24-1460-00001",
      "pep2": null,
      "solpedCesta": "9216351",
      "ordenCompra": "9405619703",
      "codigoCertificacion": "5045501636",
      "fechaCancelacion": null,
      "situacionEstatus": null,
      "contratoMarco": "3300275213",
      "codigoMaterial": "5000025716",
      "precioUnitarioP": 240.74,
      "cantidadEquivalenteQ": 3965.00,
      "montoTotalPQ": 954534.10,
      "tieneActa": true
    }
  ],
  "page": {
    "number": 0,
    "size": 20,
    "totalElements": 5,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Sin Coincidencias CAPEX (`HTTP 200 OK` — `MSG-PAN-023`)

```json
{
  "tipoPresupuesto": "CAPEX",
  "content": [],
  "page": {
    "number": 0,
    "size": 20,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "noticeCode": "MSG-PAN-023",
    "noticeMessage": "No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."
  }
}
```

### 7.3 Acceso Denegado sin Permiso CAPEX (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T06:15:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente.",
  "correlationId": "c3d4e5f6-3333-4444-8555-666677778888",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre"
}
```

### 7.4 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T06:15:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "d4e5f6a7-4444-4555-8666-777788889999",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bandeja Solicitudes OC CAPEX** | Aurora PG Read Replica (`solicitud_orden_compra`, `solicitud_orden_compra_posicion`, `itemplan_madre`, `subproyecto`) | REST JSON hacia Angular | `READ-ONLY` | Permiso CAPEX (`RN-PAN-010`), `tipo_presupuesto = 'CAPEX'`, proyección `pep1`/`pep2`, saneamiento `SolPed`/`OC`, `RN-PAN-008` y `RN-PAN-009`. |
| **Exportación XLSX / CSV / PDF** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming binario HTTP | `READ-ONLY` | Revalidación de scope CAPEX + `StreamingResponseBody` con allowlist de 25 columnas. |
| **Almacenamiento S3 (Actas)** | AWS S3 vía `HU-PAN-006` | Descarga navegador | `DELEGATED` | Invocado exclusivamente desde acción `Descargar acta` cuando `tieneActa = true`. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Bandeja 100% pasiva de solo lectura (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices CAPEX

```sql
-- Extensión de elementos PEP sobre pangeaco.solicitud_orden_compra (complementando HU-PAN-005 y HU-PAN-015)
ALTER TABLE pangeaco.solicitud_orden_compra
    ADD COLUMN IF NOT EXISTS pep1                 VARCHAR(40),
    ADD COLUMN IF NOT EXISTS pep2                 VARCHAR(40);

-- Índice para aceleración de búsqueda CAPEX por elementos PEP
CREATE INDEX IF NOT EXISTS idx_soc_pep1_pep2
    ON pangeaco.solicitud_orden_compra (pep1, pep2)
    WHERE pep1 IS NOT NULL;
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "agrupa"
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "define_presupuesto_capex"
    EMPRESA_COLABORADORA ||--o{ ITEMPLAN_MADRE : "ejecuta"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "centraliza_oc_capex"
    ESTADO_FIRMA ||--o{ SOLICITUD_ORDEN_COMPRA : "filtra_rn_pan_008"
    SOLICITUD_ORDEN_COMPRA ||--o{ SOLICITUD_ORDEN_COMPRA_POSICION : "suma_costo_mo_rn_pan_009"

    SUBPROYECTO {
        int id_subproyecto PK
        varchar nombre_subproyecto
        varchar tipo_presupuesto
    }
    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_subproyecto FK
        int id_empresa_colab FK
        varchar contrato_marco
        varchar codigo_material
        numeric preciario
        varchar ruta_acta_s3
    }
    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        varchar estado_solicitud
        varchar pep1
        varchar pep2
        numeric costo_sap
        varchar solped_cesta
        varchar orden_compra
        varchar codigo_certificacion
        int id_estado_firma FK
        timestamptz fecha_registro
    }
    SOLICITUD_ORDEN_COMPRA_POSICION {
        bigint id_posicion PK
        varchar codigo_solicitud FK
        numeric costo_mo
        varchar numero_posicion
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista Inversión CAPEX / Auditor
    participant UI as Angular 17+ (capexPermissionGuard + Bandeja CAPEX)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (PresupuestoAccessAuthorizer)
    participant Svc as SolicitudOcMadreQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Navega a Solicitud OC Item Madre CAPEX
    UI->>UI: Evalúa capexPermissionGuard (RN-PAN-010)
    alt Sin permiso CAPEX en cliente
        UI-->>Usuario: Bloquea navegación y muestra MSG-ERR-001
    else Permitido en UI
        UI->>GW: GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX
        GW->>Auth: Valida JWT y exige scope pangeaco:solicitudes-oc-capex:read
        alt Token inválido o sin scope CAPEX
            Auth-->>UI: HTTP 401/403 (MSG-ERR-001) + Log de seguridad CloudWatch
        else Autorizado CAPEX
            Auth->>Svc: Contexto autenticado CAPEX
            Svc->>DB: SELECT CAPEX (pep1, pep2) + RN-PAN-008 + SUM(costo_mo)
            alt Sin resultados CAPEX
                DB-->>Svc: Lista vacía
                Svc-->>UI: HTTP 200 OK (content: [], noticeCode: MSG-PAN-023)
            else Con resultados
                DB-->>Svc: Filas CAPEX con preciario P y posiciones
                Svc->>Svc: Limpia caracteres ocultos en SolPed/OC y calcula Q en BigDecimal
                Svc-->>UI: HTTP 200 OK (26 columnas + tieneActa + ISO-8601 UTC)
                UI-->>Usuario: Renderiza grilla CAPEX y acciones contextuales (HU-PAN-017 / HU-PAN-002 / HU-PAN-006)
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad / Seguridad Corporativa:** Doble barrera de autorización (`capexPermissionGuard` en Angular + `SCOPE_pangeaco:solicitudes-oc-capex:read` en Spring Security), registro auditable de accesos denegados `403`, allowlist en `sort`/`columns`, rol Aurora `pangea_readonly` exclusivo `SELECT` y cero endpoints mutativos (`RN-PAN-005`).
* **Gobierno de API:** Reutilización limpia del recurso `/api/v1/pangeaco/solicitudes-oc-madre` con `tipoPresupuesto=CAPEX`, JSON `camelCase`, saneamiento de caracteres ocultos en `solpedCesta`/`ordenCompra` y fechas ISO-8601 UTC.
* **CoE FinOps / Arquitectura:** Índice parcial `idx_soc_pep1_pep2` sobre Aurora Read Replica garantizando tiempos sub-300 ms sin sobrecargar escritura ni índices innecesarios sobre filas OPEX.
* **CoE Observabilidad:** `X-Correlation-Id`, trazas OpenTelemetry y logs con patrón obligatorio `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (consulta CAPEX + exportación streaming), extensión DDL (`pep1`, `pep2`) e índice parcial, autorización específica CAPEX (`RN-PAN-010`), cálculo `BigDecimal` con `NULLIF` (`RN-PAN-009`), saneamiento de `SolPed`/`OC` y payloads JSON definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando bloqueo `403 / MSG-ERR-001` sin scope CAPEX, segregación `CAPEX`, exclusión de certificaciones sin firma (`RN-PAN-008`), limpieza de caracteres de control en `SolPed`/`OC` y protección de división por cero (`RN-PAN-009`) con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 300\text{ ms}$.
