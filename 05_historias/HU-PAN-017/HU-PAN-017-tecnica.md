---
id: HU-PAN-017
title: "Especificación Técnica (SDD): Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación"
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-015
  - HU-PAN-016
  - HU-PAN-002
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-012
  - RN-PAN-021
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-017 -- Especificación Técnica (SDD): Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3 para el desglose tabular y exportación streaming de las 7 columnas de posiciones SAP de una Solicitud de Orden de Compra (`DETALLE SOLICITUD`), la validación de seguridad presupuestaria contra acceso cruzado OPEX/CAPEX (IDOR) y la arquitectura modular compartida (DRY) en Angular 17+ para invocar los contratos reutilizables de Obras Hijas (`HU-PAN-002`), Evidencias (`HU-PAN-010`) y Descarga de Acta Oficial (`HU-PAN-006`) en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Consulta de Posiciones SAP por Solicitud OC (`GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones`):**
   - Recupera la cabecera de `pangeaco.solicitud_orden_compra` unida a `pangeaco.itemplan_madre` y `pangeaco.subproyecto` para verificar:
     * Existencia de la solicitud (`HTTP 404 Not Found` / `PAN-SOL-404` si no existe).
     * Compuerta de gobernanza `RN-PAN-008`: si `tipo_solicitud = 'CERTIFICACION OC'` y `id_estado_firma <> 5`, se rechaza la proyección (`404` consistente con bandejas OPEX/CAPEX).
     * Autorización presupuestaria contextual (`RN-GLO-002` / `RN-PAN-010`): valida mediante `SolicitudOcPosicionAuthorizer` que si `sp.tipo_presupuesto == 'CAPEX'` el JWT posea el scope `pangeaco:solicitudes-oc-capex:read`, y si `sp.tipo_presupuesto == 'OPEX'` posea `pangeaco:solicitudes-oc-opex:read`; ante incumplimiento retorna `HTTP 403 Forbidden` con `MSG-ERR-001`.
   - Proyecta las 7 columnas oficiales (`RN-PAN-021`): `itemplanMadre`, `subproyecto`, `nombrePlan`, `costoMo` (`BigDecimal` escala 2 `HALF_UP`), `solpedCesta`, `ordenCompra` y `posicion`, sanitizando caracteres de control/espacios ocultos en `solpedCesta` y `ordenCompra`.
   - Calcula `resumen.costoTotalPosiciones` como la sumatoria exacta en `BigDecimal` de todas las posiciones de la solicitud (`RN-PAN-009`), permitiendo auditoría directa contra el `Costo Total` (`P*Q`) de las bandejas OPEX/CAPEX.
   - Soporta búsqueda libre (`search`), paginación (`page`, `size`) y ordenamiento por lista blanca (`sort`).
   - Si la solicitud existe pero no registra posiciones en `pangeaco.solicitud_orden_compra_posicion` $\rightarrow$ retorna `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-024"`.
2. **Exportación Multiformato en Streaming del Modal (`GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones/export`):**
   - Revalida la autorización presupuestaria (`OPEX`/`CAPEX`) y genera descargas streaming (`xlsx` Apache POI SXSSF, `csv` UTF-8 con BOM, `pdf` OpenPDF) validando `columns` contra la lista blanca de las 7 columnas oficiales.
   - Las acciones `Copiar` (Clipboard API) e `Imprimir` (`window.print()`) operan en el cliente Angular sobre la grilla activa del modal.
3. **Orquestación Reutilizable DRY en Filas `CERTIFICACION OC` (Angular 17+):**
   - El componente compartido `AccionesSolicitudOcCellComponent` renderizado en `HU-PAN-015` y `HU-PAN-016` habilita:
     * `Ver Detalle` en el 100% de filas $\rightarrow$ abre `ModalDetalleSolicitudOcComponent`.
     * `Ver itemplans hijos` únicamente cuando `tipoSolicitudDesc === 'CERTIFICACION OC'` $\rightarrow$ reutiliza `ModalItemplansHijasComponent` (`HU-PAN-002` $\rightarrow$ `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas`) con navegación secundaria hacia `ModalEvidenciasItemplanComponent` (`HU-PAN-010`).
     * `Descargar acta` únicamente cuando `tipoSolicitudDesc === 'CERTIFICACION OC' && tieneActa === true` (`RN-PAN-012`) $\rightarrow$ reutiliza `DocumentoActaDownloadService` (`HU-PAN-006` $\rightarrow$ `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta`), notificando `MSG-PAN-007` al iniciar o `MSG-PAN-008` ante HTTP 404 de S3.
4. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Exclusivo `GET`, `@Transactional(readOnly = true)` contra Aurora Read Replica con rol `pangea_readonly` (`SELECT-only`). Sin endpoints mutativos de atención de solicitud ni generadores dinámicos de acta sin firma.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── SolicitudOcPosicionController.java
├── security/
│   └── SolicitudOcPosicionAuthorizer.java
├── service/
│   ├── SolicitudOcPosicionQueryService.java
│   └── SolicitudOcPosicionExportService.java
├── repository/
│   └── SolicitudOcPosicionReadRepository.java
├── dto/
│   └── response/
│       ├── SolicitudOcPosicionPageResponseDTO.java
│       └── SolicitudOcPosicionItemDTO.java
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
| **Almacenamiento de Objetos** | Amazon S3 (`telecom-pangeaco-actas-prod`, `telecom-pangeaco-evidencias-prod`) | Delegado vía `HU-PAN-006` (Pre-signed URL TTL 300 s para Actas) y `HU-PAN-010` (Evidencias de Obras Hijas). |
| **Frontend Microfrontend** | Angular 17+ (`ModalDetalleSolicitudOcComponent`, `AccionesSolicitudOcCellComponent`) | Standalone Components compartidos entre bandejas OPEX y CAPEX con Signals, buscador reactivo, visibilidad de columnas, exportación y apertura limpia de modales transversales. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas E2E, métricas de latencia p95, auditoría de bloqueos cross-budget `403` y conteo de `MSG-PAN-024`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad del contenedor JVM.
* `GET /actuator/health/readiness` — Verifica conectividad del pool HikariCP contra Aurora Read Replica (`SELECT 1`).
* `GET /actuator/prometheus` — Métricas de latencia p95 de detalle de posiciones, exportaciones y conteos de `MSG-PAN-024`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario sin scope presupuestario correspondiente (`OPEX` o `CAPEX`) para la solicitud consultada | `MSG-ERR-001` | `SolicitudOcPosicionAuthorizer` bloquea acceso cruzado (IDOR) y registra alerta en CloudWatch. |
| **`PAN-VAL-400`** | `400` | `codigoSolicitud` inválido, `page < 0`, `size > 100`, `sort`/`columns` fuera de allowlist o `format` inválido | Error de validación | `@Validated` + lista blanca estricta contra SQL Injection. |
| **`PAN-SOL-404`** | `404` | `codigoSolicitud` inexistente o `CERTIFICACION OC` sin firma completa (`RN-PAN-008`) | Recurso no encontrado | Respuesta controlada 404 sin fuga de metadatos internos. |
| **`PAN-S3-404`** *(delegado)* | `404` | Archivo de acta ausente en S3 o enlace caducado (`HU-PAN-006`) | `MSG-PAN-008` | Aviso no bloqueante en interfaz preservando la bandeja activa. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de consulta en Aurora y notificación al usuario. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada en BD o motor de exportación | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Token JWT expirado o ausente al consultar posiciones de solicitud OC.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso cruzado denegado a posiciones de solicitud CAPEX OP-2025-03-00002 sin scope pangeaco:solicitudes-oc-capex:read.`
* `ms-pangeaco-query: code--> 404:message->PAN-SOL-404: Solicitud OC OP-2099-01-00001 no encontrada o no elegible según RN-PAN-008.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Parámetro columns o sort fuera de lista blanca en exportación de posiciones SAP.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar posiciones SAP de solicitud OP-2024-06-00002.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación de Solicitud y Autorización Contextual (`RN-GLO-002`, `RN-PAN-008`, `RN-PAN-010`):**
   - `SolicitudOcPosicionQueryService` consulta la proyección de cabecera `(codigo_solicitud, tipo_solicitud, id_estado_firma, sp.tipo_presupuesto)` desde `pangeaco.solicitud_orden_compra` unida a `itemplan_madre` y `subproyecto`.
   - Si no existe o corresponde a `CERTIFICACION OC` con `id_estado_firma <> 5`, lanza `ResourceNotFoundException` (`404`).
   - `SolicitudOcPosicionAuthorizer` verifica que el token JWT contenga `pangeaco:solicitudes-oc-opex:read` (para `OPEX`) o `pangeaco:solicitudes-oc-capex:read` (para `CAPEX`).
2. **Consulta de Posiciones SAP Read-Only (`RN-PAN-009`, `RN-PAN-021`):**
   - Ejecuta `SELECT` sobre `pangeaco.solicitud_orden_compra_posicion pos` unido a `itemplan_madre ipm` y `subproyecto sp`, filtrado por `pos.codigo_solicitud = :codigoSolicitud` y término opcional `search` (`ILIKE`).
   - Sanitiza `solped_cesta` y `orden_compra` removiendo caracteres de control (`[\r\n\t\u0000-\u001F\u007F]`).
   - Calcula `resumen.costoTotalPosiciones` mediante `SUM(pos.costo_mo)` sobre el total de posiciones de la solicitud en `BigDecimal` escala 2 (`HALF_UP`).
   - Si el total de posiciones de la solicitud es `0` (sin filtro `search`), pobla `metadata.noticeCode = "MSG-PAN-024"`.
3. **Exportación Streaming del Modal:**
   - `SolicitudOcPosicionExportService` escribe el detalle de las 7 columnas en streaming (`StreamingResponseBody`) con cabecera `Content-Disposition: attachment; filename="Detalle_Solicitud_{codigoSolicitud}.{ext}"`.
4. **Vínculos de Certificación (DRY):**
   - En Angular, al pulsar `Ver itemplans hijos` o `Descargar acta` en una fila `CERTIFICACION OC`, no se duplica lógica ni endpoints: se invocan directamente los componentes y servicios oficiales de `HU-PAN-002` y `HU-PAN-006`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones` | `pangeaco:solicitudes-oc-opex:read` *(OPEX)* o `pangeaco:solicitudes-oc-capex:read` *(CAPEX)* | Desglose paginado de las 7 columnas de posiciones SAP de la solicitud (`MSG-PAN-024` si vacío). |
| `GET` | `/api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones/export` | Mismo scope presupuestario de la solicitud | Exportación streaming (`xlsx`, `csv`, `pdf`) de las posiciones SAP respetando búsqueda y columnas visibles. |
| `GET` *(reutilizado)* | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` | `pangeaco:obras-madre:read` | Modal transversal de Obras Hijas (`HU-PAN-002`) invocado desde filas `CERTIFICACION OC`. |
| `GET` *(reutilizado)* | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` | `pangeaco:actas:read` / `pangeaco:obras-madre:read` | Generación de Pre-signed GET URL en S3 (`HU-PAN-006`) invocado desde `Descargar acta` en `CERTIFICACION OC`. |

### 5.2 Parámetros de Entrada (`/posiciones` y `/posiciones/export`)

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad distribuida E2E. |
| `codigoSolicitud` | Path | `string` | **Sí** | — | Código único de solicitud OC (`@NotBlank @Size(max=40)`, ej. `OP-2024-06-00002`). |
| `search` | Query | `string` | No | `null` | Búsqueda libre rápida sobre columnas del modal (`@Size(max=100)`). |
| `page` / `size` | Query | `integer` | No | `0` / `10` | `page >= 0`, `size` entre `1` y `100` (solo endpoint JSON). |
| `sort` | Query | `string` | No | `posicion,asc` | Allowlist: `itemplanMadre`, `subproyecto`, `nombrePlan`, `costoMo`, `solpedCesta`, `ordenCompra`, `posicion`. |
| `format` | Query | `enum` | **Sí** *(export)* | — | `xlsx`, `csv` o `pdf` (solo `/export`). |
| `columns` | Query | `string` | No *(export)* | Todas (7) | Lista CSV validada de columnas visibles del modal. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `codigoSolicitud` | `string` | `"OP-2024-06-00002"` | Código de la solicitud OC consultada. |
| `tipoPresupuesto` | `string` | `"OPEX"` | Presupuesto al que pertenece la solicitud (`OPEX` o `CAPEX`). |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-06-001"` | Columna 01: `ITEMPLAN`. |
| `content[].subproyecto` | `string` | `"LIMPIEZA"` | Columna 02: `SUBPROYECTO`. |
| `content[].nombrePlan` | `string` | `"LIMPIEZA JUNIO"` | Columna 03: `NOMBRE PROYECTO`. |
| `content[].costoMo` | `number` | `196517.07` | Columna 04: `COSTO MO` (`BigDecimal` escala 2). |
| `content[].solpedCesta` | `string` | `"8956798"` / `null` | Columna 05: `SOLPED` (sanitizado). |
| `content[].ordenCompra` | `string` | `"9405409490"` / `null` | Columna 06: `OC` (sanitizado). |
| `content[].posicion` | `string` | `"1"` | Columna 07: `POSICION`. |
| `resumen.cantidadPosiciones` | `integer` | `1` | Total de posiciones asociadas a la solicitud. |
| `resumen.costoTotalPosiciones` | `number` | `196517.07` | Sumatoria consolidada de `costoMo` (`RN-PAN-009`). |
| `page` | `object` | `{number:0, size:10, totalElements:1, totalPages:1}` | Metadatos de paginación del modal. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-024"` / `null` | Código oficial cuando la solicitud no registra posiciones. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Detalle de Posiciones SAP (`HTTP 200 OK`)

```json
{
  "codigoSolicitud": "OP-2024-06-00002",
  "tipoPresupuesto": "OPEX",
  "content": [
    {
      "itemplanMadre": "M-EXT-24-06-001",
      "subproyecto": "LIMPIEZA",
      "nombrePlan": "LIMPIEZA JUNIO",
      "costoMo": 196517.07,
      "solpedCesta": "8956798",
      "ordenCompra": "9405409490",
      "posicion": "1"
    }
  ],
  "resumen": {
    "cantidadPosiciones": 1,
    "costoTotalPosiciones": 196517.07
  },
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 1,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Solicitud sin Posiciones Registradas (`HTTP 200 OK` — `MSG-PAN-024`)

```json
{
  "codigoSolicitud": "OP-2023-01-00099",
  "tipoPresupuesto": "OPEX",
  "content": [],
  "resumen": {
    "cantidadPosiciones": 0,
    "costoTotalPosiciones": 0.00
  },
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "noticeCode": "MSG-PAN-024",
    "noticeMessage": "La solicitud de orden de compra seleccionada no registra posiciones detalladas en el repositorio histórico."
  }
}
```

### 7.3 Error de Acceso Cruzado Presupuestario (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T06:20:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente.",
  "correlationId": "c3d4e5f6-3333-4444-8555-666677778888",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre/OP-2025-03-00002/posiciones"
}
```

### 7.4 Solicitud Inexistente (`HTTP 404 Not Found`) y Timeout (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T06:20:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "d4e5f6a7-4444-4555-8666-777788889999",
  "path": "/api/v1/pangeaco/solicitudes-oc-madre/OP-2024-06-00002/posiciones"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Detalle de Posiciones SAP** | Aurora PG Read Replica (`solicitud_orden_compra_posicion`, `solicitud_orden_compra`, `itemplan_madre`, `subproyecto`) | REST JSON hacia Angular (`ModalDetalleSolicitudOcComponent`) | `READ-ONLY` | Autorización presupuestaria contextual (`OPEX`/`CAPEX`) + paridad `SUM(costo_mo)` (`RN-PAN-009`). |
| **Exportación Modal (`xlsx`/`csv`/`pdf`)** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming binario HTTP | `READ-ONLY` | `StreamingResponseBody` con allowlist de las 7 columnas oficiales. |
| **Modal Obras Hijas y Evidencias** | Contratos `HU-PAN-002` y `HU-PAN-010` | UI Angular + Amazon S3 | `DELEGATED` | Reutilización DRY exclusiva en filas `CERTIFICACION OC` (`RN-PAN-021`). |
| **Descarga Acta Oficial PDF** | Contrato `HU-PAN-006` (Amazon S3 Pre-signed URL) | Descarga navegador | `DELEGATED` | Exclusivo en `CERTIFICACION OC` cuando `tieneActa = true` (`RN-PAN-012`). |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% pasiva de solo lectura (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índice Compuesto de Posiciones

```sql
-- Tabla de posiciones SAP por solicitud OC (definida en HU-PAN-015, consultada en modo READ-ONLY)
CREATE TABLE IF NOT EXISTS pangeaco.solicitud_orden_compra_posicion (
    id_posicion       BIGSERIAL PRIMARY KEY,
    codigo_solicitud  VARCHAR(40) NOT NULL REFERENCES pangeaco.solicitud_orden_compra(codigo_solicitud),
    itemplan_madre    VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    costo_mo          NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    solped_cesta      VARCHAR(40),
    orden_compra      VARCHAR(40),
    numero_posicion   VARCHAR(20) NOT NULL DEFAULT '1'
);

-- Índice compuesto para consulta ordenada por solicitud y posición SAP
CREATE INDEX IF NOT EXISTS idx_soc_posicion_codigo_solicitud_num
    ON pangeaco.solicitud_orden_compra_posicion (codigo_solicitud, numero_posicion);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "determina_opex_o_capex"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "centraliza_oc"
    SOLICITUD_ORDEN_COMPRA ||--o{ SOLICITUD_ORDEN_COMPRA_POSICION : "desglosa_7_columnas_sap"
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas_hu_pan_002"
    ITEMPLAN_MADRE ||--o| DOCUMENTO_ACTA_MADRE : "custodia_acta_hu_pan_006"

    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        int id_estado_firma FK
    }
    SOLICITUD_ORDEN_COMPRA_POSICION {
        bigint id_posicion PK
        varchar codigo_solicitud FK
        varchar itemplan_madre FK
        numeric costo_mo
        varchar solped_cesta
        varchar orden_compra
        varchar numero_posicion
    }
    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_subproyecto FK
        varchar nombre_plan
        varchar ruta_acta_s3
    }
    SUBPROYECTO {
        int id_subproyecto PK
        varchar descripcion
        varchar tipo_presupuesto
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista Finanzas / Auditor SAP
    participant UI as Angular 17+ (Bandeja OPEX/CAPEX + ModalDetalle)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as SolicitudOcPosicionAuthorizer
    participant Svc as SolicitudOcPosicionQueryService
    participant DB as Aurora PG (Read Replica)
    participant S3 as AWS S3 (vía HU-PAN-006)

    Usuario->>UI: Clic en "Ver Detalle" de fila OP-2024-06-00002
    UI->>GW: GET /api/v1/pangeaco/solicitudes-oc-madre/OP-2024-06-00002/posiciones
    GW->>Svc: Token JWT validado + X-Correlation-Id
    Svc->>DB: SELECT cabecera solicitud + subproyecto.tipo_presupuesto + id_estado_firma
    Svc->>Auth: Verifica scope OPEX o CAPEX acorde a tipo_presupuesto (RN-GLO-002)
    alt Sin permiso para ese presupuesto
        Auth-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        Svc->>DB: SELECT 7 columnas SAP de solicitud_orden_compra_posicion + SUM(costo_mo)
        alt Sin posiciones registradas
            DB-->>Svc: Lista vacía
            Svc-->>UI: HTTP 200 OK (content: [], noticeCode: MSG-PAN-024)
        else Con posiciones SAP
            DB-->>Svc: Filas sanitizadas + resumen costoTotalPosiciones
            Svc-->>UI: HTTP 200 OK (7 columnas SAP)
            UI-->>Usuario: Renderiza modal DETALLE SOLICITUD
        end
    end

    opt Acciones Contextuales en fila CERTIFICACION OC (RN-PAN-021)
        Usuario->>UI: Clic en "Descargar acta"
        UI->>GW: GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta (HU-PAN-006)
        GW->>S3: HeadObject + Pre-signed GET URL (TTL 300s)
        S3-->>UI: URL prefirmada segura (MSG-PAN-007) o 404 (MSG-PAN-008)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API:** Subrecurso REST jerárquico `/api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones` y `/export`, JSON `camelCase`, reutilización explícita de contratos existentes (`HU-PAN-002` y `HU-PAN-006`) sin duplicación de APIs.
* **CoE Seguridad / Prevención IDOR:** Validación dinámica en backend del tipo de presupuesto (`OPEX` vs `CAPEX`) asociado a `{codigoSolicitud}` contra los scopes del token JWT, allowlist en `sort` y `columns`, rol Aurora `pangea_readonly` exclusivo `SELECT`, y supresión total de endpoints mutativos (`RN-PAN-005`).
* **CoE FinOps / Arquitectura:** Índice compuesto `(codigo_solicitud, numero_posicion)` sobre Aurora Read Replica y exportación en streaming para mantener consumo constante de memoria y latencia $< 250\text{ ms}$ p95.
* **CoE Observabilidad:** Propagación de `X-Correlation-Id`, métricas Prometheus para `MSG-PAN-024` y bloqueos `403`, y logs estructurados `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (posiciones SAP + exportación streaming + contratos delegados `HU-PAN-002` y `HU-PAN-006`), DDL, índice compuesto, autorización anti-IDOR y payloads JSON (200, 200 vacío `MSG-PAN-024`, 403 `MSG-ERR-001`, 404, 504 `MSG-PAN-005`) definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando 7 columnas SAP, paridad `SUM(costo_mo)` (`RN-PAN-009`), compuerta `RN-PAN-008`, bloqueo cruzado OPEX/CAPEX (`403`) y estado vacío `MSG-PAN-024` con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 250\text{ ms}$.
