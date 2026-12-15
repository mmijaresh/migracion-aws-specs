---
id: HU-PAN-015
title: "Especificación Técnica (SDD): Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX"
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

# HU-PAN-015 -- Especificación Técnica (SDD): Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la consulta paginada y exportable de las 28 columnas contables **OPEX** sobre Amazon Aurora PostgreSQL 16 (Read Replica), la lógica de equivalencia financiera (`P`, `Q`, `P*Q`) y la arquitectura del microfrontend Angular 17+ (`BandejaSolicitudOcOpexComponent`) en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Bandeja Paginada de Solicitudes OC OPEX (`GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=OPEX`):**
   - Exige token JWT OIDC válido con scope `pangeaco:solicitudes-oc-opex:read` (`RN-GLO-002`).
   - Filtra estrictamente subproyectos de presupuesto `OPEX` (`sp.tipo_presupuesto = 'OPEX'`, `RN-PAN-010`) proyectando `ceco`, `cuenta`, `areaFuncional` y `lineaOpex` mediante `LEFT JOIN` sobre `pangeaco.linea_opex` para no excluir registros históricos sin línea asignada.
   - Aplica la compuerta de gobernanza `RN-PAN-008`: toda solicitud de tipo `CERTIFICACION OC` únicamente se proyecta cuando `id_estado_firma = 5` (`FIRMA_COMPLETADA`).
   - Sanitiza el parámetro opcional `itemplanMadre` eliminando guiones bajos residuales (`replace("_", "").trim()`) antes de ejecutar la consulta.
   - Calcula `costoTotal` (`montoTotalPQ`) como la sumatoria de `costo_mo` en `pangeaco.solicitud_orden_compra_posicion` y determina `cantidadEquivalenteQ` en `BigDecimal` (`costoTotal.divide(precioUnitarioP, 2, RoundingMode.HALF_UP)`) con protección contra división por cero (`precioUnitarioP == null || precioUnitarioP.compareTo(BigDecimal.ZERO) == 0` $\rightarrow$ `0.00`, `RN-PAN-009`).
   - Corrige el defecto legacy de formato de minutos serializando `fechaCreacion`, `fechaValida` y `fechaCancelacion` en ISO-8601 UTC (`yyyy-MM-dd'T'HH:mm:ss'Z'`) para su formateo exacto en `America/Lima` (`DD-MM-AAAA HH:mm:ss`) desde Angular.
   - Expone el booleano `tieneActa` y habilita en UI las acciones contextuales (`HU-PAN-017`, `HU-PAN-002`, `HU-PAN-006`) según `RN-PAN-021`.
   - Si no existen coincidencias $\rightarrow$ `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-023"`.
2. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/solicitudes-oc-madre/export?tipoPresupuesto=OPEX`):**
   - Genera descargas en streaming (`xlsx` vía Apache POI SXSSF, `csv` UTF-8 con BOM y `pdf` vía OpenPDF) respetando `itemplanMadre`, `search`, `sort` y la lista blanca de columnas seleccionadas (`columns`).
   - Las acciones `Copiar` (Clipboard API) e `Imprimir` (`window.print()` con `@media print`) operan en Angular sobre la proyección activa.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Exclusivo `GET`, `@Transactional(readOnly = true)`, Reader Endpoint de Aurora PostgreSQL con rol `pangea_readonly` (`SELECT-only`). Sin endpoints mutativos de validación, atención, reversión ni carga Excel.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── SolicitudOcMadreController.java
├── service/
│   ├── SolicitudOcMadreQueryService.java
│   └── SolicitudOcMadreExportService.java
├── repository/
│   └── SolicitudOcMadreReadRepository.java
├── model/
│   ├── SolicitudOrdenCompraReadEntity.java
│   └── SolicitudOcPosicionReadEntity.java
├── dto/
│   └── response/
│       ├── SolicitudOcMadrePageResponseDTO.java
│       └── SolicitudOcOpexItemDTO.java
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
| **Almacenamiento de Objetos** | Amazon S3 (`telecom-pangeaco-actas-prod`) | Consumo delegado exclusivamente a `HU-PAN-006` cuando el usuario pulsa `Descargar acta` en filas `CERTIFICACION OC`. |
| **Frontend Microfrontend** | Angular 17+ (`BandejaSolicitudOcOpexComponent`) | Standalone Component con Signals, tabla de 28 columnas con expansor responsivo, selector de columnas, modal `FILTRAR` con sanitización de guion bajo y exportación multiformato. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E y métricas de latencia p95 y volumen de exportaciones OPEX. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad del contenedor JVM.
* `GET /actuator/health/readiness` — Verifica pool HikariCP contra Aurora Read Replica (`SELECT 1`).
* `GET /actuator/prometheus` — Expone métricas de latencia p95, conteos de `MSG-PAN-023` y exportaciones OPEX.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:solicitudes-oc-opex:read` o rol no autorizado | `MSG-ERR-001` | `@PreAuthorize` en Controller + registro de auditoría en CloudWatch. |
| **`PAN-VAL-400`** | `400` | `tipoPresupuesto` inválido, `page < 0`, `size > 100`, `sort`/`columns` fuera de allowlist o `format` inválido | Error de validación | `@Validated` + allowlist estricta en capa Controller contra SQL Injection. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta o exportación excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de query en Aurora y aviso amigable al usuario. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada en BD o motor de exportación | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Token JWT expirado o ausente en consulta de bandeja Solicitudes OC OPEX.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Usuario sin scope pangeaco:solicitudes-oc-opex:read al acceder a bandeja OPEX.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Parámetro sort o columns fuera de lista blanca en exportación OPEX.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar solicitudes OC OPEX para itemplanMadre=M-EXT-24-06-001.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al generar exportación streaming de solicitudes OC OPEX.`

### 4.2 Flujo Técnico de Ejecución
1. **Autorización y Sanitización de Entrada:**
   - Spring Security valida firma JWKS, vigencia y scope `pangeaco:solicitudes-oc-opex:read`.
   - `SolicitudOcMadreQueryService` normaliza `itemplanMadre` removiendo guiones bajos residuales (`_`) y espacios extremos. Si queda vacío, se omite el filtro de Obra Madre.
2. **Consulta SQL Read-Only sobre Aurora (`RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`):**
   - Ejecuta `SELECT` sobre `pangeaco.solicitud_orden_compra soc` unido a `itemplan_madre ipm`, `subproyecto sp`, `proyecto pr`, `empresa_colaboradora ec`, `LEFT JOIN linea_opex lo` y subconsulta/agregación de `solicitud_orden_compra_posicion pos`.
   - Predicados obligatorios: `sp.tipo_presupuesto = 'OPEX'` y `(soc.tipo_solicitud <> 'CERTIFICACION OC' OR soc.id_estado_firma = 5)`.
   - Cálculo seguro en SQL/Java: `costo_total = COALESCE(SUM(pos.costo_mo), 0.00)` y `cantidad_q = CASE WHEN COALESCE(ipm.preciario, 0) = 0 THEN 0.00 ELSE ROUND(costo_total / NULLIF(ipm.preciario, 0), 2) END`, validado nuevamente en Java con `BigDecimal` (`RoundingMode.HALF_UP`).
3. **Transformación DTO y Corrección Temporal:**
   - Serializa `fechaCreacion` desde `TIMESTAMPTZ` puro a ISO-8601 UTC, erradicando el error legacy donde los minutos repetían el número de mes.
   - Si `totalElements == 0`, retorna `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-023"`.
4. **Exportación Streaming:**
   - `SolicitudOcMadreExportService` escribe los registros filtrados en streaming (`StreamingResponseBody`) validando `columns` contra la lista blanca de las 27 columnas exportables (excluyendo la columna `Acción`).

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre` | `pangeaco:solicitudes-oc-opex:read` *(cuando `tipoPresupuesto=OPEX`)* | Consulta paginada de las 28 columnas de Solicitudes OC de Obra Madre OPEX (`MSG-PAN-023` si vacío). |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre/export` | `pangeaco:solicitudes-oc-opex:read` *(cuando `tipoPresupuesto=OPEX`)* | Exportación streaming (`xlsx`, `csv`, `pdf`) de la bandeja OPEX respetando filtros y columnas visibles. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Trazabilidad distribuida E2E. |
| `tipoPresupuesto` | Query | `enum` | **Sí** | — | Valor `OPEX` para esta historia (`RN-PAN-010`). |
| `itemplanMadre` | Query | `string` | No | `null` | Código de Obra Madre (`@Size(max=30)`). Sanitiza guiones bajos residuales. |
| `codigoSolicitud` | Query | `string` | No | `null` | Código puntual de solicitud (`@Size(max=40)`). |
| `search` | Query | `string` | No | `null` | Búsqueda libre rápida sobre columnas de la grilla (`@Size(max=100)`). |
| `page` / `size` | Query | `integer` | No | `0` / `20` | `page >= 0`, `size` entre `10` y `100` (solo endpoint JSON). |
| `sort` | Query | `string` | No | `fechaCreacion,desc` | Campo permitido en allowlist + `asc|desc`. |
| `format` | Query | `enum` | **Sí** *(export)* | — | `xlsx`, `csv` o `pdf` (solo `/export`). |
| `columns` | Query | `string` | No *(export)* | Todas (27) | Lista CSV validada de columnas exportables visibles. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `tipoPresupuesto` | `string` | `"OPEX"` | Presupuesto consultado (`RN-PAN-010`). |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-06-001"` | Columna 02: `Item plan Madre`. |
| `content[].codigoSolicitud` | `string` | `"OP-2024-06-00002"` | Columna 03: `Solicitud`. |
| `content[].tipoSolicitudId` | `integer` | `1` | Identificador numérico de transacción (`1` Creación, `2` Edición, `3` Certificación, `4` Anulación). |
| `content[].tipoSolicitudDesc` | `string` | `"CREACION OC"` | Columna 04: `Transaccion`. |
| `content[].proyecto` | `string` | `"PLAN 2024"` | Columna 05: `Proyecto`. |
| `content[].estadoSolicitud` | `string` | `"ATENDIDO"` | Columna 06: `Estado`. |
| `content[].subproyecto` | `string` | `"LIMPIEZA"` | Columna 07: `Subproyecto`. |
| `content[].empresaColab` | `string` | `"PANGEA"` | Columna 08: `EECC`. |
| `content[].ceco` | `string` | `"55005151"` | Columna 09 *(OPEX)*: `Ceco`. |
| `content[].cuenta` | `string` | `"6220104000"` | Columna 10 *(OPEX)*: `Cuenta`. |
| `content[].areaFuncional` | `string` | `"90030030"` | Columna 11 *(OPEX)*: `Área funcional`. |
| `content[].lineaOpex` | `string` | `"Opex03587"` / `null` | Columna 12 *(OPEX)*: `Linea opex`. |
| `content[].costoTotal` | `number` | `196517.07` | Columna 13: `Costo Total` (`BigDecimal` escala 2). |
| `content[].costoSap` | `number` | `196517.07` | Columna 14: `Costo Sap` (`BigDecimal` escala 2). |
| `content[].plan` | `string` | `"PLAN"` | Columna 15: `Plan`. |
| `content[].fechaCreacion` | `string` | `"2024-06-28T17:18:57Z"` | Columna 16: `Fecha creacion` ISO-8601 UTC (minutos reales). |
| `content[].usuarioValida` | `string` | `"Percy Josias Ramos"` | Columna 17: `Usua Valida`. |
| `content[].fechaValida` | `string` | `"2024-07-02T15:30:10Z"` | Columna 18: `Fecha Valida` ISO-8601 UTC. |
| `content[].solpedCesta` | `string` | `"8956798"` | Columna 19: `SolPed`. |
| `content[].ordenCompra` | `string` | `"9405409490"` | Columna 20: `Orden Compra`. |
| `content[].codigoCertificacion` | `string` | `"5044762651"` / `null` | Columna 21: `Cod. Certificacion`. |
| `content[].fechaCancelacion` | `string` | `null` | Columna 22: `Fecha Cancelado`. |
| `content[].situacionEstatus` | `string` | `null` | Columna 23: `Situacion`. |
| `content[].contratoMarco` | `string` | `"3300275213"` | Columna 24: `Contrato Marco`. |
| `content[].codigoMaterial` | `string` | `"5000025716"` | Columna 25: `Código de material`. |
| `content[].precioUnitarioP` | `number` | `43.41` | Columna 26: `P` (Preciario unitario). |
| `content[].cantidadEquivalenteQ` | `number` | `4527.00` | Columna 27: `Q = ROUND(costoTotal / P, 2)` (`0.00` si `P = 0`). |
| `content[].montoTotalPQ` | `number` | `196517.07` | Columna 28: `P*Q` consolidado. |
| `content[].tieneActa` | `boolean` | `true` | Controla visibilidad del botón `Descargar acta` en `CERTIFICACION OC` (`RN-PAN-021`). |
| `page` | `object` | `{number:0, size:20, totalElements:15, totalPages:1}` | Metadatos de paginación. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-023"` / `null` | Código de estado vacío cuando `content` está vacío. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Bandeja OPEX (`HTTP 200 OK`)

```json
{
  "tipoPresupuesto": "OPEX",
  "content": [
    {
      "itemplanMadre": "M-EXT-24-06-001",
      "codigoSolicitud": "OP-2024-06-00002",
      "tipoSolicitudId": 1,
      "tipoSolicitudDesc": "CREACION OC",
      "proyecto": "PLAN 2024",
      "estadoSolicitud": "ATENDIDO",
      "subproyecto": "LIMPIEZA",
      "empresaColab": "PANGEA",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "lineaOpex": "Opex03587",
      "costoTotal": 196517.07,
      "costoSap": 196517.07,
      "plan": "PLAN",
      "fechaCreacion": "2024-06-28T17:18:57Z",
      "usuarioValida": "Percy Josias Ramos",
      "fechaValida": "2024-07-02T15:30:10Z",
      "solpedCesta": "8956798",
      "ordenCompra": "9405409490",
      "codigoCertificacion": null,
      "fechaCancelacion": null,
      "situacionEstatus": null,
      "contratoMarco": "3300275213",
      "codigoMaterial": "5000025716",
      "precioUnitarioP": 43.41,
      "cantidadEquivalenteQ": 4527.00,
      "montoTotalPQ": 196517.07,
      "tieneActa": false
    },
    {
      "itemplanMadre": "M-EXT-24-06-001",
      "codigoSolicitud": "OP-2024-11-00010",
      "tipoSolicitudId": 3,
      "tipoSolicitudDesc": "CERTIFICACION OC",
      "proyecto": "PLAN 2024",
      "estadoSolicitud": "ATENDIDO",
      "subproyecto": "LIMPIEZA",
      "empresaColab": "PANGEA",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "lineaOpex": "Opex03587",
      "costoTotal": 72581.52,
      "costoSap": 0.00,
      "plan": "PLAN",
      "fechaCreacion": "2024-12-19T09:15:26Z",
      "usuarioValida": "JAVIER BERNEDO",
      "fechaValida": "2024-12-20T14:40:00Z",
      "solpedCesta": "9142041",
      "ordenCompra": "9405560832",
      "codigoCertificacion": "5044762651",
      "fechaCancelacion": null,
      "situacionEstatus": null,
      "contratoMarco": "3300275213",
      "codigoMaterial": "5000025716",
      "precioUnitarioP": 43.41,
      "cantidadEquivalenteQ": 1672.00,
      "montoTotalPQ": 72581.52,
      "tieneActa": true
    }
  ],
  "page": {
    "number": 0,
    "size": 20,
    "totalElements": 15,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Sin Coincidencias para Criterios OPEX (`HTTP 200 OK` — `MSG-PAN-023`)

```json
{
  "tipoPresupuesto": "OPEX",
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

### 7.3 Error de Validación (`HTTP 400 Bad Request`) y Seguridad (`HTTP 403 Forbidden`)

```json
{
  "timestamp": "2026-12-07T06:10:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente.",
  "correlationId": "a1b2c3d4-1111-4222-8333-444455556666",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre"
}
```

### 7.4 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T06:10:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "b2c3d4e5-2222-4333-8444-555566667777",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bandeja Solicitudes OC OPEX** | Aurora PG Read Replica (`solicitud_orden_compra`, `solicitud_orden_compra_posicion`, `itemplan_madre`, `subproyecto`, `linea_opex`) | REST JSON hacia Angular | `READ-ONLY` | Segregación `tipo_presupuesto = 'OPEX'` (`RN-PAN-010`), `LEFT JOIN linea_opex`, compuerta `RN-PAN-008` y cálculo seguro `RN-PAN-009`. |
| **Exportación XLSX / CSV / PDF** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming binario HTTP | `READ-ONLY` | `StreamingResponseBody` con allowlist de columnas visibles. |
| **Almacenamiento S3 (Actas)** | AWS S3 vía `HU-PAN-006` | Descarga navegador | `DELEGATED` | Invocado exclusivamente desde acción `Descargar acta` cuando `tieneActa = true`. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Bandeja 100% pasiva de solo lectura (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices Optimizados

```sql
-- Extensión de atributos administrativos y SAP sobre pangeaco.solicitud_orden_compra (creada en HU-PAN-005)
ALTER TABLE pangeaco.solicitud_orden_compra
    ADD COLUMN IF NOT EXISTS id_linea_opex        INTEGER REFERENCES pangeaco.linea_opex(id_linea_opex),
    ADD COLUMN IF NOT EXISTS costo_sap            NUMERIC(14,2) DEFAULT 0.00,
    ADD COLUMN IF NOT EXISTS plan                 VARCHAR(30) DEFAULT 'PLAN',
    ADD COLUMN IF NOT EXISTS usuario_valida       VARCHAR(150),
    ADD COLUMN IF NOT EXISTS solped_cesta         VARCHAR(40),
    ADD COLUMN IF NOT EXISTS orden_compra         VARCHAR(40),
    ADD COLUMN IF NOT EXISTS fecha_cancelacion    TIMESTAMPTZ,
    ADD COLUMN IF NOT EXISTS situacion_estatus    VARCHAR(120);

CREATE TABLE IF NOT EXISTS pangeaco.linea_opex (
    id_linea_opex     SERIAL PRIMARY KEY,
    descripcion       VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.solicitud_orden_compra_posicion (
    id_posicion       BIGSERIAL PRIMARY KEY,
    codigo_solicitud  VARCHAR(40) NOT NULL REFERENCES pangeaco.solicitud_orden_compra(codigo_solicitud),
    itemplan_madre    VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    costo_mo          NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    solped_cesta      VARCHAR(40),
    orden_compra      VARCHAR(40),
    numero_posicion   VARCHAR(20)
);

-- Columnas contractuales en itemplan_madre para fórmula P, Q, P*Q
ALTER TABLE pangeaco.itemplan_madre
    ADD COLUMN IF NOT EXISTS contrato_marco       VARCHAR(40),
    ADD COLUMN IF NOT EXISTS codigo_material      VARCHAR(40),
    ADD COLUMN IF NOT EXISTS preciario            NUMERIC(12,2) DEFAULT 0.00;

CREATE INDEX IF NOT EXISTS idx_soc_tipo_firma_fecha
    ON pangeaco.solicitud_orden_compra (tipo_solicitud, id_estado_firma, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_soc_posicion_codigo_solicitud
    ON pangeaco.solicitud_orden_compra_posicion (codigo_solicitud);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "agrupa"
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "define_presupuesto_opex"
    EMPRESA_COLABORADORA ||--o{ ITEMPLAN_MADRE : "ejecuta"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "centraliza_oc"
    LINEA_OPEX ||--o{ SOLICITUD_ORDEN_COMPRA : "imputa_left_join"
    ESTADO_FIRMA ||--o{ SOLICITUD_ORDEN_COMPRA : "filtra_rn_pan_008"
    SOLICITUD_ORDEN_COMPRA ||--o{ SOLICITUD_ORDEN_COMPRA_POSICION : "suma_costo_mo_rn_pan_009"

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
        varchar ceco
        varchar cuenta
        varchar area_funcional
        int id_linea_opex FK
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
    actor Usuario as Analista Finanzas OPEX / Auditor
    participant UI as Angular 17+ (BandejaSolicitudOcOpex)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as SolicitudOcMadreQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Accede a Solicitud OC Item Madre (o aplica filtro M-EXT-24-06-001_)
    UI->>GW: GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=OPEX&itemplanMadre=M-EXT-24-06-001_
    GW->>Auth: Valida JWT Bearer y scope pangeaco:solicitudes-oc-opex:read
    alt Token expirado o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Autorizado
        Auth->>Svc: Contexto autenticado
        Svc->>Svc: Sanitiza itemplanMadre (elimina guiones bajos residuales)
        Svc->>DB: SELECT OPEX + LEFT JOIN linea_opex + RN-PAN-008 + SUM(costo_mo)
        alt Sin resultados OPEX
            DB-->>Svc: Lista vacía
            Svc-->>UI: HTTP 200 OK (content: [], noticeCode: MSG-PAN-023)
        else Con resultados
            DB-->>Svc: Filas OPEX con preciario P y suma de posiciones
            Svc->>Svc: Calcula Q = ROUND(CostoTotal / P, 2) en BigDecimal (0.00 si P = 0)
            Svc-->>UI: HTTP 200 OK (28 columnas + tieneActa + ISO-8601 UTC)
            UI-->>Usuario: Renderiza grilla OPEX y acciones contextuales (HU-PAN-017 / HU-PAN-002 / HU-PAN-006)
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API:** Recurso REST consolidado `/api/v1/pangeaco/solicitudes-oc-madre` parametrizado por `tipoPresupuesto=OPEX`, JSON `camelCase`, fechas ISO-8601 UTC corrigiendo el formato legacy de minutos, y exportación streaming `/export`.
* **CoE Seguridad / Seguridad Corporativa:** Validación OIDC/JWT con scope dedicado `pangeaco:solicitudes-oc-opex:read`, allowlist estricta en `sort` y `columns`, rol Aurora `pangea_readonly` exclusivo `SELECT`, y eliminación total de endpoints de mutación (`RN-PAN-005`).
* **CoE FinOps / Arquitectura:** Índices dedicados sobre `(tipo_solicitud, id_estado_firma, fecha_registro DESC)` y `solicitud_orden_compra_posicion(codigo_solicitud)` sobre Aurora Read Replica para mantener latencia sub-300 ms sin impactar el clúster primario.
* **CoE Observabilidad:** Propagación de `X-Correlation-Id`, trazas OpenTelemetry y logs con patrón obligatorio `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (consulta OPEX + exportación streaming), DDL, índices, fórmula `BigDecimal` con `NULLIF` (`RN-PAN-009`), compuerta `RN-PAN-008` y payloads JSON (200, 200 vacío `MSG-PAN-023`, 400/403 `MSG-ERR-001`, 504 `MSG-PAN-005`) definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando segregación `OPEX`, `LEFT JOIN linea_opex`, sanitización de `_` en `itemplanMadre`, exclusión de certificaciones sin firma (`RN-PAN-008`), división segura por cero (`RN-PAN-009`) y formato real de minutos con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 300\text{ ms}$.
