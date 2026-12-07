---
id: HU-PAN-009
title: "Especificación Técnica (SDD): Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-015
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-009 -- Especificación Técnica (SDD): Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define los contratos REST OpenAPI 3.0.3, las consultas de lectura optimizadas en Amazon Aurora PostgreSQL 16 (Read Replica), las reglas de cálculo de precisión monetaria `BigDecimal` (`RN-PAN-004`) y los controles RBAC/multitenant (`RN-GLO-002`) que soportan el modal **"ESTACIONES"** y el modal secundario **"DETALLE PO"** en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Consulta de Estaciones y Agrupación de POs (`GET /api/v1/pangeaco/itemplans/{itemplan}/estaciones`):**
   - Validar el formato estricto de `itemplan` (`^\d{2}-\d{10}$`, 13 caracteres) retornando `HTTP 400 Bad Request` con `MSG-PAN-009` ante formato inválido.
   - Verificar existencia de la obra hija en `pangeaco.itemplan` (`404 Not Found` si no existe) y validar pertenencia multitenant (`RN-GLO-002`) sobre `itemplan.id_empresa_colab` para usuarios `ROLE_EECC`.
   - Consultar las estaciones técnicas asociadas al Itemplan (marcando `FO` como estación activa por defecto cuando exista) y clasificar sus órdenes de pedido en dos listas explícitas: `ordenesMat` (`tipo_area = 'MAT'`) y `ordenesMo` (`tipo_area = 'MO'`) (`RN-PAN-015`).
   - En usuarios `ROLE_EECC`, reforzar el filtro de seguridad garantizando que solo se expongan órdenes de pedido cuya contrata coincida con `jwt.empresaColabId`.
   - Cuando una estación no registre POs en ninguna área, informar `noticeCode = "MSG-PAN-011"` manteniendo `HTTP 200 OK`.
2. **Consulta de Detalle Técnico-Económico y Bitácora de PO (`GET /api/v1/pangeaco/ordenes-pedido/{codigoPo}`):**
   - Validar `codigoPo` (`@NotBlank`, patrón `^[A-Za-z0-9-]{6,30}$`) y verificar existencia en `pangeaco.orden_pedido` (`404 Not Found` si no existe).
   - Validar segregación multitenant (`RN-GLO-002`) comparando `orden_pedido.id_empresa_colab` e `itemplan.id_empresa_colab` contra el claim `empresaColabId` del token JWT (`403 Forbidden / MSG-ERR-001` ante acceso no autorizado).
   - Recuperar la bitácora `logEstados` ordenada cronológicamente de forma ascendente (`ORDER BY fecha_registro ASC, id_log_po ASC`); si está vacía, informar `logNoticeCode = "MSG-PAN-012"`.
   - Recuperar el desglose `itemsDetalle` discriminando por `tipoArea`:
     * **`MO`:** Consulta `pangeaco.orden_pedido_detalle_mo`, calcula `montoTotal = baremo.multiply(precio).multiply(cantidadFinal).setScale(2, RoundingMode.HALF_UP)`.
     * **`MAT`:** Consulta `pangeaco.orden_pedido_detalle_mat`, calcula `montoTotal = precio.multiply(cantidadFinal).setScale(2, RoundingMode.HALF_UP)` incluyendo `unidadMedida`.
   - Calcular `costoTotalGeneral` como la suma exacta (`BigDecimal`) de `montoTotal` de los ítems; si no hay ítems, informar `detalleNoticeCode = "MSG-PAN-013"` y `costoTotalGeneral = 0.00`.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Ambos endpoints se ejecutan con `@Transactional(readOnly = true)` contra el Aurora Reader Endpoint mediante el rol de base de datos `pangea_readonly` (exclusivo `SELECT`), sin disparar recálculos ni escrituras persistentes.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   ├── EstacionItemplanController.java
│   └── OrdenPedidoController.java
├── service/
│   ├── EstacionItemplanQueryService.java
│   └── OrdenPedidoQueryService.java
├── repository/
│   ├── ItemplanReadRepository.java
│   ├── OrdenPedidoReadRepository.java
│   ├── OrdenPedidoLogReadRepository.java
│   ├── OrdenPedidoDetalleMoReadRepository.java
│   └── OrdenPedidoDetalleMatReadRepository.java
├── model/
│   ├── OrdenPedidoReadEntity.java
│   ├── EstacionReadEntity.java
│   ├── EstadoPoReadEntity.java
│   ├── OrdenPedidoLogReadEntity.java
│   ├── OrdenPedidoDetalleMoReadEntity.java
│   └── OrdenPedidoDetalleMatReadEntity.java
├── dto/
│   └── response/
│       ├── EstacionesItemplanResponseDTO.java
│       ├── EstacionResumenDTO.java
│       ├── OrdenPedidoResumenCardDTO.java
│       ├── DetalleOrdenPedidoResponseDTO.java
│       ├── LogOrdenPedidoItemDTO.java
│       └── DetalleOrdenPedidoItemDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless, HPA 2..6 réplicas. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalEstacionesComponent`, `ModalDetallePoComponent`) | Standalone Components con Angular Signals, paneles paralelos MAT/MO con tarjetas colapsables y pestañas `LOG PO`/`DETALLE` 100% solo lectura. |
| **Gestor de Secretos** | AWS Secrets Manager | Credenciales de solo lectura inyectadas vía External Secrets Operator (ESO). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas distribuidas E2E y métricas de latencia `p50`/`p95`/`p99`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica salud de la JVM del contenedor.
* `GET /actuator/health/readiness` — Valida disponibilidad del pool HikariCP hacia Aurora PostgreSQL Read Replica.
* `GET /actuator/prometheus` — Expone métricas de latencia y tasa de error para `/estaciones` y `/ordenes-pedido/{codigoPo}`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT expirado, malformado o ausente | `MSG-ERR-001` | Interceptor Angular redirige al inicio de sesión (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope requerido o usuario `ROLE_EECC` consulta obra/PO de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + alerta de auditoría en CloudWatch. |
| **`PAN-MASK-400`** | `400` | Path param `itemplan` incumple `^\d{2}-\d{10}$` o `codigoPo` tiene formato inválido | `MSG-PAN-009` | `@Pattern` en Controller rechaza la solicitud antes de consultar Aurora. |
| **`PAN-IP-404`** | `404` | Itemplan Hijo o `codigoPo` inexistente en repositorio histórico | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta 404 sanitizada. |
| **`PAN-TIMEOUT-504`** | `504` | Query excede `statement_timeout` (9s) o timeout de API Gateway (10s) | `MSG-PAN-005` | Cancelación segura (`QueryTimeoutException`) y aviso amigable en UI. |
| **`PAN-DB-503`** | `503` | Indisponibilidad transitoria de Aurora Read Replica | Error temporal de disponibilidad | Circuit Breaker Resilience4j (`slidingWindowSize: 20`, `failureRateThreshold: 50%`). |
| **`PAN-INT-500`** | `500` | Error no controlado al proyectar estaciones o detalle de PO | Error interno controlado | Registro con `correlationId` sin exponer stack traces al cliente. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '25-5592' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado sobre la orden de pedido 2025-551300061 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->PAN-IP-404: Orden de pedido 2025-999999999 no encontrada en el repositorio histórico.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar estaciones del Itemplan 25-5592500061.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al proyectar desglose de partidas de la PO.`

### 4.2 Flujo Técnico de Ejecución
1. **Apertura de Modal Estaciones (`EstacionItemplanQueryService`):**
   - Valida JWT, scope `pangeaco:itemplans:read` y formato de `itemplan` (`^\d{2}-\d{10}$`).
   - Verifica existencia del Itemplan Hijo y valida `RN-GLO-002` (`itemplan.idEmpresaColab == jwt.empresaColabId` para `ROLE_EECC`).
   - Recupera las estaciones configuradas del Itemplan y sus POs ordenadas por `codigo_po ASC`, particionándolas en memoria en `ordenesMat` (`MAT`) y `ordenesMo` (`MO`).
   - Marca la estación `FO` como `esEstacionDefecto = true` (o la primera estación disponible si `FO` no estuviera configurada). Si la estación no posee POs, establece `noticeCode = "MSG-PAN-011"`.
2. **Apertura de Modal Detalle PO (`OrdenPedidoQueryService`):**
   - Valida JWT, scope `pangeaco:ordenes-pedido:read` y formato de `codigoPo`.
   - Recupera la cabecera de `pangeaco.orden_pedido` junto con su `itemplan` y valida `RN-GLO-002`.
   - En ejecución coordinada de solo lectura (`@Transactional(readOnly = true)`):
     * Lee `pangeaco.orden_pedido_log_estado` ordenado por `fecha_registro ASC, id_log_po ASC` y normaliza `usuarioRegistro` en mayúsculas.
     * Según `tipoArea`, lee `pangeaco.orden_pedido_detalle_mo` (calculando `baremo * precio * cantidadFinal`) o `pangeaco.orden_pedido_detalle_mat` (calculando `precio * cantidadFinal` con `unidadMedida`).
   - Acumula `costoTotalGeneral` en `BigDecimal` con escala 2 (`RoundingMode.HALF_UP`) y asigna `logNoticeCode = "MSG-PAN-012"` o `detalleNoticeCode = "MSG-PAN-013"` si alguna de las dos colecciones resulta vacía.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/estaciones` | `pangeaco:itemplans:read` | Obtiene las estaciones técnicas de la obra hija y sus Órdenes de Pedido agrupadas en `MAT` y `MO`. |
| `GET` | `/api/v1/pangeaco/ordenes-pedido/{codigoPo}` | `pangeaco:ordenes-pedido:read` | Obtiene la bitácora ascendente (`LOG PO`) y el desglose técnico-económico (`DETALLE`) de una PO específica. |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Ambos | `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| Ambos | `X-Correlation-Id` | Header | `UUID` | No | Identificador de trazabilidad distribuida (autogenerado si se omite). |
| `/estaciones` | `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`. |
| `/ordenes-pedido/{codigoPo}` | `codigoPo` | Path | `string` | **Sí** | `@Pattern(regexp = "^[A-Za-z0-9-]{6,30}$")` — Código único de la PO (ej. `2025-551300061`). |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de `/itemplans/{itemplan}/estaciones`

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplan` | `string` | `"25-5592500061"` | Código del Itemplan Hijo consultado (subtítulo `ItemPlan: ...`). |
| `estaciones[].codigoEstacion` | `string` | `"FO"` | Código de la estación técnica. |
| `estaciones[].nombreEstacion` | `string` | `"Fibra Óptica"` | Nombre descriptivo de la estación técnica. |
| `estaciones[].esEstacionDefecto` | `boolean` | `true` | Indica la estación seleccionada por defecto en el modal. |
| `estaciones[].ordenesMat[]` | `array` | `[]` | Lista de tarjetas PO de naturaleza Materiales (`MAT`). |
| `estaciones[].ordenesMo[]` | `array` | `[...]` | Lista de tarjetas PO de naturaleza Mano de Obra (`MO`). |
| `ordenes*[] .codigoPo` | `string` | `"2025-551300061"` | Identificador único de la Orden de Pedido. |
| `ordenes*[] .tipoArea` | `string` | `"MO"` | Naturaleza de la PO (`"MAT"` o `"MO"`). |
| `ordenes*[] .estadoPo` | `string` | `"CERTIFICADO"` | Estado operativo actual de la PO. |
| `ordenes*[] .empresaColab` | `string` | `"PANGEA"` | Razón social de la EECC asignada. |
| `ordenes*[] .montoTotal` | `number` | `3611.10` | Importe total valorizado en Soles (`PEN`, 2 decimales). |
| `estaciones[].noticeCode` | `string` | `"MSG-PAN-011"` | Presente cuando la estación no registra POs (`null` si existen órdenes). |

### 6.2 Respuesta de `/ordenes-pedido/{codigoPo}`

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `codigoPo` | `string` | `"2025-551300061"` | Código de la Orden de Pedido (subtítulo `PO: ...`). |
| `itemplan` | `string` | `"25-5592500061"` | Obra hija propietaria de la PO. |
| `tipoArea` | `string` | `"MO"` | Discriminador de presentación (`"MO"` o `"MAT"`, `RN-PAN-004`). |
| `estadoPo` | `string` | `"CERTIFICADO"` | Estado actual de la PO. |
| `empresaColab` | `string` | `"PANGEA"` | Empresa colaboradora responsable. |
| `moneda` | `string` | `"PEN"` | Moneda oficial (`S/.`). |
| `logEstados[].estadoPo` | `string` | `"REGISTRADO"` | Estado alcanzado en la transición histórica. |
| `logEstados[].fechaRegistro` | `string` | `"2025-03-26T21:00:14Z"` | Estampa temporal ISO-8601 UTC (UI formatea `YYYY-MM-DD HH:mm:ss` en `America/Lima`). |
| `logEstados[].usuarioRegistro` | `string` | `"LUCAS PARODI"` | Usuario responsable normalizado en mayúsculas. |
| `itemsDetalle[].codigo` | `string` | `"PANG-CABLEADO-1"` | Código de partida (`MO`) o código de material (`MAT`). |
| `itemsDetalle[].descripcion` | `string` | `"Cableado Edificios Timbrado"` | Denominación de la partida (`MO`) o descripción del material (`MAT`). |
| `itemsDetalle[].unidadMedida` | `string` | `"MTR"` / `null` | Unidad de medida (`UDM`) solo poblada para `MAT` (`null` en `MO`). |
| `itemsDetalle[].baremo` | `number` | `1.00` / `null` | Factor de baremo solo poblado para `MO` (`null` en `MAT`). |
| `itemsDetalle[].precio` | `number` | `240.74` | Preciario unitario contractual en Soles. |
| `itemsDetalle[].cantidadInicial` | `number` | `15.00` | Cantidad proyectada inicialmente. |
| `itemsDetalle[].cantidadFinal` | `number` | `15.00` | Cantidad final ejecutada/consumida usada para la valorización. |
| `itemsDetalle[].montoTotal` | `number` | `3611.10` | Subtotal calculado conforme a `RN-PAN-004`. |
| `costoTotalGeneral` | `number` | `3611.10` | Sumatoria exacta de todos los subtotales de la PO. |
| `metadata.logNoticeCode` | `string` | `"MSG-PAN-012"` / `null` | Aviso oficial cuando `logEstados` está vacío. |
| `metadata.detalleNoticeCode` | `string` | `"MSG-PAN-013"` / `null` | Aviso oficial cuando `itemsDetalle` está vacío. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa de Estaciones (`HTTP 200 OK`)

```json
{
  "itemplan": "25-5592500061",
  "estaciones": [
    {
      "codigoEstacion": "FO",
      "nombreEstacion": "Fibra Óptica",
      "esEstacionDefecto": true,
      "ordenesMat": [],
      "ordenesMo": [
        {
          "codigoPo": "2025-551300061",
          "tipoArea": "MO",
          "estadoPo": "CERTIFICADO",
          "empresaColab": "PANGEA",
          "moneda": "PEN",
          "montoTotal": 3611.10
        }
      ],
      "noticeCode": null,
      "noticeMessage": null
    }
  ]
}
```

### 7.2 Respuesta Exitosa de Detalle PO — Mano de Obra (`HTTP 200 OK`)

```json
{
  "codigoPo": "2025-551300061",
  "itemplan": "25-5592500061",
  "tipoArea": "MO",
  "estadoPo": "CERTIFICADO",
  "empresaColab": "PANGEA",
  "moneda": "PEN",
  "logEstados": [
    {
      "estadoPo": "REGISTRADO",
      "fechaRegistro": "2025-03-26T21:00:14Z",
      "usuarioRegistro": "LUCAS PARODI"
    },
    {
      "estadoPo": "VALIDADO",
      "fechaRegistro": "2025-03-29T02:29:27Z",
      "usuarioRegistro": "SOLANGE GRANDE SANDOVAL"
    },
    {
      "estadoPo": "CERTIFICADO",
      "fechaRegistro": "2025-04-02T02:53:55Z",
      "usuarioRegistro": "JORGE VASQUEZ"
    }
  ],
  "itemsDetalle": [
    {
      "codigo": "PANG-CABLEADO-1",
      "descripcion": "Cableado Edificios Timbrado",
      "unidadMedida": null,
      "baremo": 1.00,
      "precio": 240.74,
      "cantidadInicial": 15.00,
      "cantidadFinal": 15.00,
      "montoTotal": 3611.10
    }
  ],
  "costoTotalGeneral": 3611.10,
  "metadata": {
    "orderDirection": "ASC",
    "logNoticeCode": null,
    "logNoticeMessage": null,
    "detalleNoticeCode": null,
    "detalleNoticeMessage": null
  }
}
```

### 7.3 Respuesta Exitosa de Detalle PO — Materiales (`HTTP 200 OK`)

```json
{
  "codigoPo": "2025-551300099",
  "itemplan": "25-5592500061",
  "tipoArea": "MAT",
  "estadoPo": "APROBADO",
  "empresaColab": "PANGEA",
  "moneda": "PEN",
  "logEstados": [
    {
      "estadoPo": "REGISTRADO",
      "fechaRegistro": "2025-03-26T21:05:00Z",
      "usuarioRegistro": "LUCAS PARODI"
    }
  ],
  "itemsDetalle": [
    {
      "codigo": "00010715",
      "descripcion": "Cable Drop Fibra Optica 1 Hilo",
      "unidadMedida": "MTR",
      "baremo": null,
      "precio": 2.77,
      "cantidadInicial": 40.00,
      "cantidadFinal": 30.00,
      "montoTotal": 83.10
    }
  ],
  "costoTotalGeneral": 83.10,
  "metadata": {
    "orderDirection": "ASC",
    "logNoticeCode": null,
    "logNoticeMessage": null,
    "detalleNoticeCode": null,
    "detalleNoticeMessage": null
  }
}
```

### 7.4 Estación sin POs (`HTTP 200 OK` — `MSG-PAN-011`) y Errores Controlados (`400`, `403`, `404`, `504`)

```json
{
  "timestamp": "2026-12-07T05:15:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente.",
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-1234567890ef",
  "path": "/api/v1/pangeaco/ordenes-pedido/2025-551300061"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Estaciones y Tarjetas PO (`MAT`/`MO`)** | Aurora PG Read Replica (`itemplan`, `estacion`, `orden_pedido`, `estado_po`, `empresa_colab`) | REST JSON hacia Angular | `READ-ONLY` | Índice compuesto `(itemplan, id_estacion, tipo_area)` garantiza recuperación sub-250ms. |
| **Detalle de PO y Bitácora (`LOG PO`)** | Aurora PG Read Replica (`orden_pedido_log_estado`, `orden_pedido_detalle_mo`, `orden_pedido_detalle_mat`) | REST JSON hacia Angular | `READ-ONLY` | Cálculo monetario exacto en `BigDecimal` (`RN-PAN-004`) sin escritura en BD. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | No involucra carga ni descarga de archivos binarios. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Consulta inmutable sin publicación de eventos de dominio (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.estacion (
    id_estacion        INTEGER PRIMARY KEY,
    codigo_estacion    VARCHAR(10) NOT NULL UNIQUE,
    descripcion        VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.estado_po (
    id_estado_po       INTEGER PRIMARY KEY,
    descripcion        VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS pangeaco.orden_pedido (
    codigo_po          VARCHAR(30) PRIMARY KEY,
    itemplan           VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    id_estacion        INTEGER NOT NULL REFERENCES pangeaco.estacion(id_estacion),
    tipo_area          VARCHAR(3) NOT NULL CHECK (tipo_area IN ('MAT', 'MO')),
    id_estado_po       INTEGER NOT NULL REFERENCES pangeaco.estado_po(id_estado_po),
    id_empresa_colab   INTEGER NOT NULL REFERENCES pangeaco.empresa_colab(id_empresa_colab),
    monto_total        NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_registro     TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.orden_pedido_log_estado (
    id_log_po          BIGSERIAL PRIMARY KEY,
    codigo_po          VARCHAR(30) NOT NULL REFERENCES pangeaco.orden_pedido(codigo_po),
    id_estado_po       INTEGER NOT NULL REFERENCES pangeaco.estado_po(id_estado_po),
    fecha_registro     TIMESTAMPTZ NOT NULL,
    usuario_registro   VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.orden_pedido_detalle_mo (
    id_detalle_mo      BIGSERIAL PRIMARY KEY,
    codigo_po          VARCHAR(30) NOT NULL REFERENCES pangeaco.orden_pedido(codigo_po),
    codigo_partida     VARCHAR(40) NOT NULL,
    descripcion        VARCHAR(255) NOT NULL,
    baremo             NUMERIC(10,2) NOT NULL,
    precio             NUMERIC(12,2) NOT NULL,
    cantidad_inicial   NUMERIC(12,2) NOT NULL,
    cantidad_final     NUMERIC(12,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.orden_pedido_detalle_mat (
    id_detalle_mat     BIGSERIAL PRIMARY KEY,
    codigo_po          VARCHAR(30) NOT NULL REFERENCES pangeaco.orden_pedido(codigo_po),
    codigo_material    VARCHAR(40) NOT NULL,
    descripcion        VARCHAR(255) NOT NULL,
    unidad_medida      VARCHAR(15) NOT NULL,
    precio             NUMERIC(12,2) NOT NULL,
    cantidad_inicial   NUMERIC(12,2) NOT NULL,
    cantidad_final     NUMERIC(12,2) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_orden_pedido_ip_est_area
    ON pangeaco.orden_pedido (itemplan, id_estacion, tipo_area, codigo_po);

CREATE INDEX IF NOT EXISTS idx_orden_pedido_log_po_fecha_asc
    ON pangeaco.orden_pedido_log_estado (codigo_po, fecha_registro ASC, id_log_po ASC);

CREATE INDEX IF NOT EXISTS idx_orden_pedido_det_mo_po
    ON pangeaco.orden_pedido_detalle_mo (codigo_po);

CREATE INDEX IF NOT EXISTS idx_orden_pedido_det_mat_po
    ON pangeaco.orden_pedido_detalle_mat (codigo_po);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN ||--o{ ORDEN_PEDIDO : "genera_po"
    ESTACION ||--o{ ORDEN_PEDIDO : "agrupa_estacion"
    ESTADO_PO ||--o{ ORDEN_PEDIDO : "estado_actual"
    EMPRESA_COLAB ||--o{ ORDEN_PEDIDO : "ejecuta_eecc"
    ORDEN_PEDIDO ||--o{ ORDEN_PEDIDO_LOG_ESTADO : "registra_log_po"
    ESTADO_PO ||--o{ ORDEN_PEDIDO_LOG_ESTADO : "estado_historico"
    ORDEN_PEDIDO ||--o{ ORDEN_PEDIDO_DETALLE_MO : "detalla_partidas_mo"
    ORDEN_PEDIDO ||--o{ ORDEN_PEDIDO_DETALLE_MAT : "detalla_materiales_mat"

    ITEMPLAN {
        varchar itemplan PK
        int id_empresa_colab FK
    }
    ESTACION {
        int id_estacion PK
        varchar codigo_estacion
        varchar descripcion
    }
    ORDEN_PEDIDO {
        varchar codigo_po PK
        varchar itemplan FK
        int id_estacion FK
        varchar tipo_area
        int id_estado_po FK
        int id_empresa_colab FK
        numeric monto_total
    }
    ORDEN_PEDIDO_LOG_ESTADO {
        bigint id_log_po PK
        varchar codigo_po FK
        int id_estado_po FK
        timestamptz fecha_registro
        varchar usuario_registro
    }
    ORDEN_PEDIDO_DETALLE_MO {
        bigint id_detalle_mo PK
        varchar codigo_po FK
        varchar codigo_partida
        numeric baremo
        numeric precio
        numeric cantidad_inicial
        numeric cantidad_final
    }
    ORDEN_PEDIDO_DETALLE_MAT {
        bigint id_detalle_mat PK
        varchar codigo_po FK
        varchar codigo_material
        varchar unidad_medida
        numeric precio
        numeric cantidad_inicial
        numeric cantidad_final
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Auditor)
    participant UI as Angular 17+ (Estaciones & Detalle PO)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as Estacion / OrdenPedidoQueryService
    participant DB as Aurora PG (Read Replica)

    Note over Usuario, DB: 1. Consulta de Estaciones y Paneles Paralelos MAT / MO
    Usuario->>UI: Clic en Ver Estaciones de Itemplan 25-5592500061
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500061/estaciones
    GW->>Auth: Valida JWT y scope pangeaco:itemplans:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: Valida Itemplan y pertenencia EECC (RN-GLO-002)
    alt EECC no autorizada
        Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        Svc->>DB: SELECT estaciones y POs agrupadas por tipo_area (MAT/MO)
        DB-->>Svc: Estación FO + Tarjetas MAT y MO
        Svc-->>UI: HTTP 200 OK (con MSG-PAN-011 si estación sin POs)
        UI-->>Usuario: Renderiza modal ESTACIONES (MAT izquierda, MO derecha)
    end

    Note over Usuario, DB: 2. Consulta de Modal Secundario DETALLE PO (LOG PO y DETALLE)
    Usuario->>UI: Clic en Ver Detalle de PO 2025-551300061
    UI->>GW: GET /api/v1/pangeaco/ordenes-pedido/2025-551300061
    GW->>Auth: Valida JWT y scope pangeaco:ordenes-pedido:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: Verifica cabecera PO y pertenencia EECC (RN-GLO-002)
    alt PO de otra EECC
        Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        Svc->>DB: SELECT log_estado ORDER BY fecha_registro ASC, id_log_po ASC
        Svc->>DB: SELECT detalle_mo (o detalle_mat según tipo_area)
        DB-->>Svc: Bitácora ascendente + Partidas/Materiales
        Svc->>Svc: Calcula subtotales y costoTotalGeneral en BigDecimal (RN-PAN-004)
        Svc-->>UI: HTTP 200 OK (con MSG-PAN-012 / MSG-PAN-013 si vacíos)
        UI-->>Usuario: Renderiza modal DETALLE PO (Pestañas LOG PO y DETALLE)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API (`Gobierno API.md`):** Subrecursos REST semánticos (`/itemplans/{itemplan}/estaciones` y `/ordenes-pedido/{codigoPo}`), atributos JSON estrictamente `camelCase`, fechas ISO-8601 UTC y especificación OpenAPI 3.0.3.
* **CoE Seguridad (`CoE Seguridad.md` / `Lineamiento DevSecOps.md`):** Mínimo privilegio en Aurora (`pangea_readonly` exclusivo `SELECT`), validación multitenant obligatoria en **ambos** endpoints para evitar ataques IDOR sobre `codigoPo` (`RN-GLO-002`), secretos vía AWS Secrets Manager + ESO y errores sanitizados.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Propagación de `X-Correlation-Id`, patrón `{Servicio}: code--> {code}:message->{message}`, trazas OpenTelemetry y métricas Prometheus.
* **CoE FrontEnd (`FrontEnd.md`):** Modales anidados accesibles en Angular 17+ (Standalone Components + Signals), formato monetario `PEN` (`S/.`) con 2 decimales, adaptación dinámica de columnas `MAT`/`MO` y restauración limpia del foco al cerrar cada modal.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 para `/estaciones` y `/ordenes-pedido/{codigoPo}`, fórmulas `BigDecimal` (`RN-PAN-004`), índices DDL de lectura y avisos `MSG-PAN-011`, `MSG-PAN-012`, `MSG-PAN-013` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + Jest/Jasmine) validando fórmulas `MO`/`MAT`, prevención IDOR EECC en `/ordenes-pedido/{codigoPo}`, orden ascendente en `LOG PO` y casos vacíos con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health` en estado `UP` y latencia $p95 < 250\text{ ms}$.
