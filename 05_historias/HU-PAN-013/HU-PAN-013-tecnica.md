---
id: HU-PAN-013
title: "Especificación Técnica (SDD): Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre"
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-007
  - RN-PAN-019
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-013 -- Especificación Técnica (SDD): Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura + Amazon S3 Pre-signed GET URLs)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define los endpoints REST OpenAPI 3.0.3 de consulta paginada server-side, exportación y descarga directa segura de pruebas de estación y actas de obra para la **Bandeja de Validación de Obras** en `ms-pangeaco-query`, su modelo de lectura sobre Amazon Aurora PostgreSQL 16 (Read Replica), la integración con Amazon S3 vía **Pre-signed GET URLs** y el módulo microfrontend Angular 17+ (`BandejaValidacionObraComponent`).

### 1.1 Responsabilidades Principales
1. **Consulta Paginada Server-Side (`GET /api/v1/pangeaco/validaciones-obra`):**
   - Filtra obligatoriamente obras hijas en estado operativo `PRE_LIQUIDADO` (`estado_plan.codigo = 'PRE_LIQUIDADO'`).
   - Aplica segregación multitenant obligatoria (`RN-GLO-002`): si el token JWT incluye `ROLE_EECC`, inyecta el predicado `i.id_empresa_colab = :jwtEmpresaColabId` ignorando cualquier filtro externo de otra contrata.
   - Expone trazabilidad hacia la Obra Madre (`itemplanMadre`, `nombrePlanMadre`) mediante `LEFT JOIN pangeaco.itemplan_madre` (`RN-PAN-001`).
   - Calcula `montoTotalConsolidado` en `BigDecimal` (escala 2, `RoundingMode.HALF_UP`) sumando `op.monto_total` de todas las órdenes `MAT` y `MO` cuyo estado excluya `CANCELADO` y `ANULADO` (`RN-PAN-006`).
   - Proyecta el nivel técnico (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`) y el último quiebre activo (`tieneQuiebre`, `motivoQuiebre`, `usuarioQuiebre`, `fechaQuiebre`) conforme a `RN-PAN-007`.
   - Expone indicadores booleanos `tieneEvidenciaPruebas` y `tieneActa` derivados de la existencia de `s3_object_key` no nulo en `pangeaco.itemplan_validacion`, sin exponer nunca rutas internas del bucket S3 en la grilla.
   - Si no existen registros coincidentes $\rightarrow$ `HTTP 200 OK` con `content: []`, `totalElements: 0` y `metadata.noticeCode = "MSG-PAN-019"`.
2. **Descarga Directa Segura S3 (`GET /api/v1/pangeaco/validaciones-obra/{itemplan}/documentos/{tipoDocumento}/descarga`):**
   - Admite `tipoDocumento ∈ {PRUEBAS_ESTACION, ACTA_OBRA}`.
   - Valida máscara `^\d{2}-\d{10}$` (`400 / MSG-PAN-009`), existencia del Itemplan en validación (`404`) y pertenencia multitenant EECC (`403 / MSG-ERR-001`).
   - Verifica presencia física del objeto en Amazon S3 con `HeadObject` (timeout 5 s). Ante `NoSuchKeyException` o ausencia de `s3_object_key` $\rightarrow$ `HTTP 404 Not Found` con código `MSG-PAN-020`.
   - Emite `Pre-signed GET URL` (TTL **300 segundos**, `Content-Disposition: attachment; filename="<nombreSanitizado>"`) vía IRSA de solo lectura.
3. **Exportación de Bandeja (`GET /api/v1/pangeaco/validaciones-obra/exportar`):**
   - Soporta `format ∈ {XLSX, CSV, PDF}` reutilizando exactamente los mismos predicados de filtrado, segregación EECC (`RN-GLO-002`) y cálculo consolidado (`RN-PAN-006`) mediante streaming en memoria acotada (SXSSFWorkbook / OpenCSV / OpenPDF) con límite de seguridad de filas.
4. **Orquestación Modular en Frontend Angular 17+ (`BandejaValidacionObraComponent`):**
   - Reutiliza los componentes modales de solo lectura de `HU-PAN-010` (`EvidenciasItemplanModalComponent`), `HU-PAN-012` (`BitacoraSituacionesModalComponent`) y `HU-PAN-014` (`DetallePartidasValidacionModalComponent` y `ObservacionValidacionModalComponent`).
   - Suprime por diseño cualquier servicio, ruta o control de escritura (`POST`/`PUT`/`PATCH`/`DELETE`) en cumplimiento de `RN-PAN-005`.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── ValidacionObraQueryController.java
├── service/
│   ├── ValidacionObraQueryService.java
│   ├── ValidacionObraExportService.java
│   └── S3PresignedDownloadService.java
├── repository/
│   └── ValidacionObraReadRepository.java
├── model/
│   ├── ItemplanValidacionReadEntity.java
│   ├── EstadoNivelValidacionReadEntity.java
│   └── ItemplanQuiebreReadEntity.java
├── dto/
│   ├── request/
│   │   └── ValidacionObraFilterDTO.java
│   └── response/
│       ├── ValidacionObraPageResponseDTO.java
│       ├── ValidacionObraItemDTO.java
│       ├── QuiebreDetalleDTO.java
│       └── DocumentoDescargaResponseDTO.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, Spring Cloud AWS v3 (`software.amazon.awssdk:s3`), imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Bucket `telecom-pangeaco-evidencias-<env>-us-east-1` | Amazon S3 con **Block Public Access**, cifrado **SSE-S3**, acceso exclusivo vía **IRSA** (`s3:GetObject`, `s3:HeadObject`). Prefijos `/pruebas-estacion/` y `/actas-obra/`. |
| **Frontend Microfrontend** | Angular 17+ (`BandejaValidacionObraComponent`) | Standalone Component con Signals, debounce 350 ms en buscador rápido, paginación server-side y cero controles mutativos. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E cubriendo Aurora y AWS SDK S3, métricas de latencia `p95` y contador `MSG-PAN-020`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Estado vital del contenedor JVM.
* `GET /actuator/health/readiness` — Verifica pool HikariCP contra Aurora Read Replica y `S3BucketHealthIndicator`.
* `GET /actuator/prometheus` — Expone métricas de latencia de `/validaciones-obra`, `/exportar` y `/descarga`, así como tasas de error `MSG-PAN-020` y `MSG-PAN-005`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scopes `pangeaco:validaciones:read` / `pangeaco:evidencias:read` o acceso EECC a obra de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + evento de auditoría de seguridad. |
| **`PAN-PARAM-400`** | `400` | `itemplan` incumple `^\d{2}-\d{10}$`, `size > 100`, `idEstadoNivel` fuera de catálogo o `tipoDocumento`/`format` inválido | `MSG-PAN-009` / Parámetro inválido | Validación Jakarta Bean Validation en Controller antes de consultar Aurora/S3. |
| **`PAN-S3-404`** | `404` | Archivo de pruebas de estación o acta no existe en S3 (`NoSuchKeyException`) o referencia vacía | `MSG-PAN-020` | UI muestra alerta controlada preservando filtros y paginación activos. |
| **`PAN-TIMEOUT-504`** | `504` | Excede `statement_timeout` (9s), SDK S3 (5s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de consulta y sugerencia de acotar filtros. |
| **`PAN-INT-500`** | `500` | Error no controlado de infraestructura o conectividad | Error interno controlado | Registro con `correlationId` y respuesta JSON sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '22-2130' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso multitenant denegado en descarga ACTA_OBRA del Itemplan 22-3211100075 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-020: Objeto S3 no encontrado para tipo=PRUEBAS_ESTACION itemplan=22-2130726983.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar Bandeja de Validación de Obras.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Fallo inesperado al generar flujo de exportación XLSX de Bandeja de Validación.`

### 4.2 Flujo Técnico de Ejecución
1. **Consulta Server-Side con Agregación Consolidada (`RN-PAN-006`):**
   - `ValidacionObraQueryService` ejecuta la consulta dentro de `@Transactional(readOnly = true)` contra el Reader Endpoint de Aurora PostgreSQL.
   - Filtra `ep.codigo = 'PRE_LIQUIDADO'` y aplica el filtro de `id_empresa_colab` para usuarios `ROLE_EECC` (`RN-GLO-002`).
   - El monto `montoTotalConsolidado` se agrega vía subconsulta lateral o vista indexada sobre `pangeaco.orden_pedido` donde `tipo_area IN ('MAT', 'MO')` y `estado_po.codigo NOT IN ('CANCELADO', 'ANULADO')`.
   - El último quiebre activo (`activo = TRUE`) se resuelve mediante `LEFT JOIN LATERAL (... ORDER BY fecha_registro DESC LIMIT 1)` para garantizar exactamente una fila por Itemplan sin duplicación cartesiana.
2. **Descarga Directa Segura S3 (`S3PresignedDownloadService`):**
   - Valida JWT, scope `pangeaco:evidencias:read`, pertenencia EECC y existencia del `s3_object_key` correspondiente a `PRUEBAS_ESTACION` o `ACTA_OBRA`.
   - Ejecuta `s3Client.headObject(...)` (timeout 5 s). Si retorna `NoSuchKeyException` $\rightarrow$ `404 (MSG-PAN-020)`.
   - Sanitiza el nombre de archivo contra CRLF/path traversal y genera `Pre-signed GET URL` (TTL 300 s, `Content-Disposition: attachment`). El navegador descarga el binario directamente desde S3 sobre HTTPS TLS 1.3 sin atravesar la JVM de EKS.
3. **Exportación Controlada (`ValidacionObraExportService`):**
   - Reutiliza el mismo `Specification`/consulta paginada por lotes (cursor streaming) para construir archivos `XLSX`, `CSV` o `PDF` sin cargar listas completas en memoria heap.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/validaciones-obra` | `pangeaco:validaciones:read` | Listado paginado server-side de obras en `Pre-Liquidado` con nivel, total vigente y quiebre (`MSG-PAN-019` si vacío). |
| `GET` | `/api/v1/pangeaco/validaciones-obra/{itemplan}/documentos/{tipoDocumento}/descarga` | `pangeaco:evidencias:read` | Verifica `HeadObject` en S3 (`MSG-PAN-020` si ausente) y genera Pre-signed GET URL (TTL 300 s) para pruebas o acta. |
| `GET` | `/api/v1/pangeaco/validaciones-obra/exportar` | `pangeaco:validaciones:read` | Exporta la vista filtrada de la bandeja en `XLSX`, `CSV` o `PDF`. |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Todos | `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| Todos | `X-Correlation-Id` | Header | `UUID` | No | Identificador de trazabilidad distribuida E2E. |
| `/validaciones-obra` | `itemplan` | Query | `string` | No | Filtro exacto o prefijo por código de obra hija (máx. 13 caracteres). |
| `/validaciones-obra` | `idSubProyecto` | Query | `integer` | No | `@Positive` — Filtro opcional por subproyecto. |
| `/validaciones-obra` | `idEstadoNivel` | Query | `integer` | No | Catálogo de nivel (`0=PENDIENTE`, `1=VALIDADO NIVEL 1`, `2=VALIDADO NIVEL 2`, `3=RECHAZADO`). |
| `/validaciones-obra` | `search` | Query | `string` | No | Búsqueda libre sanitizada sobre Itemplan, Obra Madre, Nombre Plan, Subproyecto y EECC (`max=100`). |
| `/validaciones-obra` | `page` / `size` | Query | `integer` | No | `page >= 0` (default `0`), `size ∈ {10, 20, 25, 50, 100}` (default `20`). |
| `/validaciones-obra` | `sort` | Query | `string` | No | Lista blanca de campos ordenables (`itemplan`, `nombrePlan`, `subproyecto`, `empresaColab`, `estadoNivel`, `montoTotalConsolidado`). |
| `/descarga` | `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`. |
| `/descarga` | `tipoDocumento` | Path | `enum` | **Sí** | `PRUEBAS_ESTACION \| ACTA_OBRA`. |
| `/exportar` | `format` | Query | `enum` | **Sí** | `XLSX \| CSV \| PDF` (más los mismos query params de filtrado). |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta Paginada de Bandeja (`/validaciones-obra`)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `content[].itemplan` | `string` | `"22-2130726983"` | Código de 13 caracteres de la obra hija. |
| `content[].itemplanMadre` | `string` | `"M-EXT-22-04-001"` / `null` | Código de Obra Madre rectora (`RN-PAN-001`); UI muestra `"-"` si `null`. |
| `content[].nombrePlan` | `string` | `"LONDRES 166"` | Nombre de la obra hija. |
| `content[].nombrePlanMadre` | `string` | `"FTTH RESIDENCIAL LIMA SUR"` / `null` | Denominación de la Obra Madre (`IPM Nombre`). |
| `content[].proyecto` | `string` | `"PANGEA FTTH"` | Proyecto asociado. |
| `content[].subproyecto` | `string` | `"PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL"` | Subproyecto técnico. |
| `content[].empresaColab` | `string` | `"HF TELECOM"` | Empresa Colaboradora responsable (`EECC`). |
| `content[].estadoObra` | `string` | `"Pre-Liquidado"` | Estado operativo del plan. |
| `content[].idEstadoNivel` | `integer` | `1` | Código numérico del nivel de validación. |
| `content[].estadoNivel` | `string` | `"VALIDADO NIVEL 1"` | `PENDIENTE \| VALIDADO NIVEL 1 \| VALIDADO NIVEL 2 \| RECHAZADO` (`RN-PAN-007`). |
| `content[].fechaValidaNivel` | `string` | `"2025-04-12T15:30:00Z"` / `null` | Fecha ISO-8601 UTC de última validación de nivel. |
| `content[].usuarioValidaNivel` | `string` | `"CARLOS MENDOZA"` / `null` | Usuario validador del nivel alcanzado. |
| `content[].montoTotalConsolidado` | `number` | `2939.43` | Sumatoria `MAT + MO` excluyendo POs canceladas (`RN-PAN-006`, `BigDecimal` escala 2). |
| `content[].moneda` | `string` | `"PEN"` | Moneda corporativa (UI formatea `"S/. 2,939.43"`). |
| `content[].tieneQuiebre` | `boolean` | `true` | Activa el indicador de alerta de quiebre en la columna `Acción`. |
| `content[].quiebre.motivoQuiebre` | `string` | `"El monto no coincide con la cantidad acordada, corregir"` | Motivo detallado del rechazo histórico (`null` si `tieneQuiebre = false`). |
| `content[].quiebre.usuarioQuiebre` | `string` | `"MARIA LOPEZ"` | Usuario responsable del registro de quiebre. |
| `content[].quiebre.fechaQuiebre` | `string` | `"2025-04-10T18:45:00Z"` | Estampa temporal ISO-8601 UTC del quiebre. |
| `content[].tieneEvidenciaPruebas` | `boolean` | `true` | Habilita el botón de descarga directa de pruebas de estación. |
| `content[].tieneActa` | `boolean` | `true` | Habilita el botón de descarga directa de acta oficial de obra. |
| `page` / `size` / `totalElements` / `totalPages` | `integer` | `0` / `20` / `14` / `1` | Metadatos estándar de paginación server-side. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-019"` / `null` | Código de aviso para estado vacío. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Consulta Exitosa de Bandeja de Validación (`HTTP 200 OK`)

```json
{
  "content": [
    {
      "itemplan": "22-2130726983",
      "itemplanMadre": "M-EXT-22-04-001",
      "nombrePlan": "LONDRES 166",
      "nombrePlanMadre": "FTTH RESIDENCIAL LIMA SUR",
      "proyecto": "PANGEA FTTH",
      "subproyecto": "PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL",
      "empresaColab": "HF TELECOM",
      "estadoObra": "Pre-Liquidado",
      "idEstadoNivel": 1,
      "estadoNivel": "VALIDADO NIVEL 1",
      "fechaValidaNivel": "2025-04-12T15:30:00Z",
      "usuarioValidaNivel": "CARLOS MENDOZA",
      "montoTotalConsolidado": 2939.43,
      "moneda": "PEN",
      "tieneQuiebre": false,
      "quiebre": null,
      "tieneEvidenciaPruebas": true,
      "tieneActa": true
    },
    {
      "itemplan": "22-2132851309",
      "itemplanMadre": null,
      "nombrePlan": "AVELLANAS 194",
      "nombrePlanMadre": null,
      "proyecto": "PANGEA FTTH",
      "subproyecto": "PANGEA C.E RESIDENCIAL OVERLAY - INTEGRAL",
      "empresaColab": "HF TELECOM",
      "estadoObra": "Pre-Liquidado",
      "idEstadoNivel": 3,
      "estadoNivel": "RECHAZADO",
      "fechaValidaNivel": "2025-04-10T18:45:00Z",
      "usuarioValidaNivel": "MARIA LOPEZ",
      "montoTotalConsolidado": 2084.31,
      "moneda": "PEN",
      "tieneQuiebre": true,
      "quiebre": {
        "motivoQuiebre": "El monto no coincide con la cantidad acordada, corregir",
        "usuarioQuiebre": "MARIA LOPEZ",
        "fechaQuiebre": "2025-04-10T18:45:00Z"
      },
      "tieneEvidenciaPruebas": true,
      "tieneActa": false
    }
  ],
  "page": 0,
  "size": 10,
  "totalElements": 14,
  "totalPages": 2,
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Estado Vacío de Bandeja (`HTTP 200 OK` — `MSG-PAN-019`)

```json
{
  "content": [],
  "page": 0,
  "size": 10,
  "totalElements": 0,
  "totalPages": 0,
  "metadata": {
    "noticeCode": "MSG-PAN-019",
    "noticeMessage": "No se registran obras en proceso de validación técnica en el repositorio histórico."
  }
}
```

### 7.3 Emisión de Pre-signed URL de Pruebas / Acta (`HTTP 200 OK`)

```json
{
  "tipoDocumento": "PRUEBAS_ESTACION",
  "itemplan": "22-2130726983",
  "nombreArchivo": "pruebas_reflectometria_22-2130726983.pdf",
  "contentType": "application/pdf",
  "downloadUrl": "https://telecom-pangeaco-evidencias-prod.s3.us-east-1.amazonaws.com/pruebas-estacion/2025/04/22-2130726983/pruebas_reflectometria_22-2130726983.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Expires=300&X-Amz-Signature=...",
  "expiresInSeconds": 300
}
```

### 7.4 Archivo de Prueba o Acta Ausente en Amazon S3 (`HTTP 404 Not Found` — `MSG-PAN-020`)

```json
{
  "timestamp": "2026-12-07T06:00:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-020",
  "message": "El archivo de prueba técnica o acta de obra solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud.",
  "correlationId": "a1b2c3d4-1234-5678-9abc-def012345678",
  "path": "/api/v1/pangeaco/validaciones-obra/22-2130726983/documentos/ACTA_OBRA/descarga"
}
```

### 7.5 Acceso Multitenant Denegado (`HTTP 403 Forbidden` — `MSG-ERR-001`) y Timeout (`HTTP 504` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T06:00:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar el detalle de esta obra.",
  "correlationId": "b2c3d4e5-2345-6789-abcd-ef0123456789",
  "path": "/api/v1/pangeaco/validaciones-obra/22-3211100075/documentos/ACTA_OBRA/descarga"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bandeja de Validación y Cálculo Total** | Aurora PG Read Replica (`itemplan`, `itemplan_madre`, `itemplan_validacion`, `itemplan_quiebre`, `orden_pedido`) | REST JSON hacia Angular | `READ-ONLY` | Exclusión de POs canceladas/anuladas (`RN-PAN-006`) y filtro `id_empresa_colab` (`RN-GLO-002`) sobre rol `pangea_readonly`. |
| **Descarga de Pruebas de Estación y Actas** | Amazon S3 (`telecom-pangeaco-evidencias-<env>-us-east-1`) | Navegador directo vía Pre-signed GET URL | `READ-ONLY` | `HeadObject` previo (`MSG-PAN-020` si ausente), TTL 300 s, `Content-Disposition: attachment`; cero proxy de binarios en JVM. |
| **Exportación Excel / CSV / PDF** | Aurora PG Read Replica | Descarga streaming desde `ms-pangeaco-query` | `READ-ONLY` | Mismos criterios de seguridad y cálculo consolidado que la grilla visible. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Consulta histórica 100% pasiva sin emisión de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.estado_nivel_validacion (
    id_estado_nivel          INTEGER PRIMARY KEY,
    codigo                   VARCHAR(30) NOT NULL UNIQUE,
    descripcion              VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_validacion (
    itemplan                 VARCHAR(13) PRIMARY KEY REFERENCES pangeaco.itemplan(itemplan),
    id_estado_nivel          INTEGER NOT NULL REFERENCES pangeaco.estado_nivel_validacion(id_estado_nivel),
    fecha_valida_nivel       TIMESTAMPTZ,
    usuario_valida_nivel     VARCHAR(150),
    nombre_archivo_pruebas   VARCHAR(255),
    s3_key_pruebas           VARCHAR(600),
    content_type_pruebas     VARCHAR(100),
    nombre_archivo_acta      VARCHAR(255),
    s3_key_acta              VARCHAR(600),
    content_type_acta        VARCHAR(100)
);

-- Índices para filtrado de bandeja, segregación EECC y agregación de POs vigentes
CREATE INDEX IF NOT EXISTS idx_itemplan_validacion_nivel
    ON pangeaco.itemplan_validacion (id_estado_nivel, fecha_valida_nivel DESC);

CREATE INDEX IF NOT EXISTS idx_itemplan_estado_eecc
    ON pangeaco.itemplan (id_estado_plan, id_empresa_colab, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_orden_pedido_itemplan_estado_area
    ON pangeaco.orden_pedido (itemplan, id_estado_po, tipo_area)
    INCLUDE (monto_total);

CREATE INDEX IF NOT EXISTS idx_itemplan_quiebre_activo_reciente
    ON pangeaco.itemplan_quiebre (itemplan, fecha_registro DESC)
    WHERE activo = TRUE;
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    SUBPROYECTO ||--o{ ITEMPLAN : "clasifica"
    EMPRESA_COLAB ||--o{ ITEMPLAN : "ejecuta (RN-GLO-002)"
    ESTADO_PLAN ||--o{ ITEMPLAN : "define_estado"
    ITEMPLAN ||--|| ITEMPLAN_VALIDACION : "audita_nivel"
    ESTADO_NIVEL_VALIDACION ||--o{ ITEMPLAN_VALIDACION : "clasifica_nivel (RN-PAN-007)"
    ITEMPLAN ||--o{ ITEMPLAN_QUIEBRE : "registra_quiebre (RN-PAN-007)"
    ITEMPLAN ||--o{ ORDEN_PEDIDO : "consolida_total (RN-PAN-006)"
    ESTADO_PO ||--o{ ORDEN_PEDIDO : "filtra_vigentes"

    ITEMPLAN_VALIDACION {
        varchar itemplan PK
        int id_estado_nivel FK
        timestamptz fecha_valida_nivel
        varchar usuario_valida_nivel
        varchar s3_key_pruebas
        varchar s3_key_acta
    }
    ESTADO_NIVEL_VALIDACION {
        int id_estado_nivel PK
        varchar codigo
        varchar descripcion
    }
    ITEMPLAN_QUIEBRE {
        bigint id_quiebre PK
        varchar itemplan FK
        varchar motivo_quiebre
        varchar usuario_registro
        timestamptz fecha_registro
        boolean activo
    }
    ORDEN_PEDIDO {
        varchar codigo_po PK
        varchar itemplan FK
        varchar tipo_area
        int id_estado_po FK
        numeric monto_total
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Validador / EECC / Auditor)
    participant UI as Angular 17+ (BandejaValidacionObra)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as ValidacionObraQueryService / S3Service
    participant DB as Aurora PG (Read Replica)
    participant S3 as Amazon S3 (Bucket Privado SSE-S3)

    Note over Usuario, DB: 1. Carga Paginada de Bandeja de Validación
    Usuario->>UI: Accede a Gestión de Obra > Bandeja Validación de Obras
    UI->>GW: GET /api/v1/pangeaco/validaciones-obra?page=0&size=20
    GW->>Auth: Valida JWT y scope pangeaco:validaciones:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: SELECT obras Pre-Liquidado + filtro EECC + SUM(PO vigentes) + quiebre activo
    alt Sin registros coincidentes
        DB-->>Svc: Lista vacía
        Svc-->>UI: HTTP 200 OK (content: [], noticeCode: MSG-PAN-019)
    else Con registros
        DB-->>Svc: Página consolidada con estadoNivel, total y quiebre
        Svc-->>UI: HTTP 200 OK
    end

    Note over Usuario, S3: 2. Descarga Directa de Pruebas de Estación o Acta de Obra
    Usuario->>UI: Pulsa "Descargar Evidencia de Pruebas" (22-2130726983)
    UI->>GW: GET /api/v1/pangeaco/validaciones-obra/22-2130726983/documentos/PRUEBAS_ESTACION/descarga
    GW->>Svc: Revalida scope pangeaco:evidencias:read y pertenencia EECC (RN-GLO-002)
    Svc->>DB: Obtiene s3_key_pruebas y nombre_archivo_pruebas
    Svc->>S3: HeadObject(bucket, s3KeyPruebas)
    alt Objeto no existe en S3
        S3-->>Svc: NoSuchKeyException
        Svc-->>UI: HTTP 404 Not Found (MSG-PAN-020)
    else Objeto disponible
        S3-->>Svc: 200 OK
        Svc->>S3: PresignGetObject (TTL 300s, Content-Disposition attachment)
        S3-->>Svc: Pre-signed GET URL
        Svc-->>UI: HTTP 200 OK (downloadUrl)
        UI->>S3: Descarga directa HTTPS TLS 1.3
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad (`CoE Seguridad` / `Seguridad Corporativa`):** Segregación multitenant obligatoria por `empresaColabId` del JWT en grilla, exportación y descargas (`RN-GLO-002`); acceso a S3 exclusivo vía **IRSA** con mínimos privilegios (`s3:GetObject`, `s3:HeadObject`), **Block Public Access** + **SSE-S3**, Pre-signed GET URLs efímeras (TTL 300 s), sanitización de `Content-Disposition` y rol Aurora `pangea_readonly` exclusivo `SELECT`.
* **Gobierno de API (`Gobierno de API`):** Rutas plurales en `kebab-case` (`/api/v1/pangeaco/validaciones-obra`), JSON `camelCase`, fechas ISO-8601 UTC, paginación server-side con lista blanca de columnas ordenables y reutilización modular de endpoints `HU-PAN-010`, `HU-PAN-012` y `HU-PAN-014`.
* **CoE FinOps / Arquitectura (`CoE FinOps` / `CoE Arquitectura`):** Índices covering (`INCLUDE (monto_total)`) y `LEFT JOIN LATERAL` evitan escaneos completos en Aurora Read Replica; descarga directa navegador $\leftrightarrow$ S3 evita consumo de CPU/RAM/egress en pods EKS.
* **CoE Observabilidad (`CoE Observabilidad`):** Trazas OpenTelemetry cubriendo Aurora y AWS SDK S3, propagación `X-Correlation-Id` y logs estructurados bajo patrón `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (`/validaciones-obra`, `/documentos/{tipoDocumento}/descarga`, `/exportar`), DDL e índices y mensajes `MSG-PAN-019`, `MSG-PAN-020`, `MSG-PAN-005`, `MSG-ERR-001` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + LocalStack S3) validando cálculo `RN-PAN-006` con POs canceladas, `RN-PAN-007` (4 niveles + quiebre), descargas exitosas, `NoSuchKeyException` (`MSG-PAN-020`), estado vacío (`MSG-PAN-019`) y segregación EECC (`RN-GLO-002`) con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP` para Aurora + S3) y latencia $p95 < 300\text{ ms}$.
