---
id: HU-PAN-005
title: "Especificación Técnica (SDD): Historial de Solicitudes y Certificaciones de Órdenes de Compra"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-010
  - RN-GLO-002
  - RN-GLO-004
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-005 -- Especificación Técnica (SDD): Historial de Solicitudes y Certificaciones de Órdenes de Compra

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la consulta paginada, filtrable y ordenable del historial financiero de solicitudes de Orden de Compra sobre Amazon Aurora PostgreSQL (Read Replica), la exportación multiformato en streaming y los controles RBAC/multitenant para el modal **LOG SOLICITUD OC** en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Historial de Solicitudes OC (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc`):**
   - Verificar existencia de la Obra Madre en `pangeaco.itemplan_madre` y aplicar segregación multitenant obligatoria (`RN-GLO-002`) cuando el token JWT contiene `ROLE_EECC` validando `itemplan_madre.id_empresa_colab == jwt.empresaColabId`.
   - Consultar las solicitudes de OC asociadas en `pangeaco.solicitud_orden_compra` unidas a `pangeaco.subproyecto` para determinar el tipo de presupuesto (`OPEX` vs. `CAPEX`, `RN-PAN-010`).
   - Aplicar el filtro de gobernanza `RN-PAN-008`: toda solicitud de tipo `CERTIFICACION` únicamente se incluye en el resultado si ha completado el circuito de firmas digitales (`id_estado_firma = 5` / `firma_completada = TRUE`).
   - Soportar búsqueda textual case-insensitive (`search`), paginación (`page`, `size`) y ordenamiento dinámico con allowlist estricta sobre los 10 campos (`codigoSolicitud`, `tipoSolicitud`, `estado`, `fechaRegistro`, `fechaValidacion`, `ceco`, `cuenta`, `areaFuncional`, `monto`, `codigoCertificacion`). Orden por defecto: `fechaRegistro DESC, codigoSolicitud DESC`.
   - Exponer fechas en formato ISO-8601 UTC (el microfrontend Angular formatea en `AAAA-MM-DD HH:mm:ss` bajo zona horaria `America/Lima`) y montos como `BigDecimal` serializados con escala de 2 decimales (`HALF_UP`).
   - Si la Obra Madre existe pero no registra solicitudes elegibles (sin filtro `search`), retornar `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-006"`.
2. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc/export`):**
   - Generar descargas en streaming en formatos `xlsx` (Apache POI SXSSF), `csv` (UTF-8 con BOM) y `pdf` (OpenPDF) respetando `search`, `sort` y el subconjunto de columnas visibles (`columns`) seleccionadas en el modal.
   - Las acciones **Copiar** (Clipboard API) e **Imprimir** (`window.print()` con `@media print`) se ejecutan en Angular sobre los datos visibles en pantalla.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Todas las operaciones corren bajo `@Transactional(readOnly = true)` contra Aurora Read Replica (`READ COMMITTED`) con credencial PostgreSQL restringida a `SELECT`.

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC, timeout 10s (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, contenedor distroless Eclipse Temurin 21. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x Reader Endpoint, HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalLogSolicitudOcComponent`) | Standalone Component con Signals, búsqueda reactiva (debounce 250ms), selector de visibilidad de 10 columnas, exportación multiformato y paginación interna. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas, logs JSON estructurados y métricas de latencia p95 y volumen de exportaciones. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad del pod en EKS.
* `GET /actuator/health/readiness` — Valida conectividad HikariCP contra Aurora PostgreSQL Read Replica (`SELECT 1`).

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario `ROLE_EECC` intenta consultar Obra Madre de otra contrata o carece de `pangeaco:obras-madre:read` | `MSG-ERR-001` | Validación en capa Service + evento de auditoría de seguridad en CloudWatch. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`page < 0`, `size > 100`, `sort` o `columns` fuera de lista blanca, `format` inválido) | Error de validación | `@Validated` en Controller y allowlist estricta contra SQL Injection. |
| **`PAN-IPM-404`** | `404` | Código `itemplanMadre` inexistente en `pangeaco.itemplan_madre` | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta estructurada 404 sin stacktrace. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta o exportación excede `statement_timeout` (9s) o timeout de API Gateway (10s) | `MSG-PAN-005` | Cancelación controlada de consulta y notificación amigable al usuario. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada en BD o motor de exportación PDF/Excel | Error interno controlado | Log estructurado con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado al log de solicitudes OC de M-EXT-24-12-001 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->PAN-IPM-404: Obra Madre M-EXT-99-99-999 no encontrada en pangeaco.itemplan_madre.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Parámetro sort o formato de exportación no permitido.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar solicitudes OC de M-EXT-24-12-001.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al exportar historial de solicitudes OC.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación de Existencia y Propiedad Tenant (`RN-GLO-002`):** `SolicitudOcLogQueryService` consulta la proyección de `pangeaco.itemplan_madre` (`itemplan_madre`, `id_empresa_colab`, `id_subproyecto`). Si no existe responde `404`. Si el usuario tiene rol `ROLE_EECC` y `id_empresa_colab != jwt.empresaColabId`, lanza `AccessDeniedException` (`403 / MSG-ERR-001`).
2. **Consulta Paginada con Filtro `RN-PAN-008` y Segregación `RN-PAN-010`:** Ejecuta `SELECT` sobre `pangeaco.solicitud_orden_compra` filtrado por `itemplan_madre = :itemplanMadre` y `(tipo_solicitud <> 'CERTIFICACION' OR id_estado_firma = 5)`, aprovechando el índice compuesto `(itemplan_madre, fecha_registro DESC, codigo_solicitud DESC)`. Cuando `search` está presente, aplica coincidencia case-insensitive (`ILIKE`) sobre `codigo_solicitud`, `tipo_solicitud`, `estado_solicitud`, `ceco`, `cuenta`, `area_funcional`, `codigo_certificacion` y representación textual de `monto`.
3. **Transformación DTO y Estado Vacío (`MSG-PAN-006`):** Mapea las filas a `LogSolicitudOcItemDTO` preservando precisión decimal de `monto`, campos `ceco`, `cuenta`, `areaFuncional`, `fechaValidacion` y `codigoCertificacion` como `null` cuando no correspondan (Angular renderiza `-`). Si `totalElements == 0` sin `search`, establece `metadata.noticeCode = "MSG-PAN-006"`.
4. **Exportación Multiformato en Streaming:** `GET .../export` valida la lista blanca de `columns` y escribe el flujo binario directamente sobre `StreamingResponseBody` con cabecera `Content-Disposition: attachment; filename="Log_Solicitudes_OC_{itemplanMadre}.{ext}"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc` | `pangeaco:obras-madre:read` | Obtiene el historial paginado, filtrable y ordenable de solicitudes y certificaciones OC de la Obra Madre. |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc/export` | `pangeaco:obras-madre:read` | Descarga en streaming (`xlsx`, `csv` o `pdf`) el historial de solicitudes OC respetando `search`, `sort` y `columns`. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad distribuida E2E. |
| `itemplanMadre` | Path | `string` | **Sí** | — | Código único de Obra Madre (`@NotBlank @Size(max=30)`). |
| `search` | Query | `string` | No | `null` | Texto libre de búsqueda rápida (`@Size(max=100)`). |
| `page` | Query | `integer` | No | `0` | Número de página base 0 (`@Min(0)`). Solo endpoint JSON. |
| `size` | Query | `integer` | No | `10` | Cantidad de registros por página (`@Min(1) @Max(100)`). Solo endpoint JSON. |
| `sort` | Query | `string` | No | `fechaRegistro,desc` | Campo permitido (`codigoSolicitud`, `tipoSolicitud`, `estado`, `fechaRegistro`, `fechaValidacion`, `ceco`, `cuenta`, `areaFuncional`, `monto`, `codigoCertificacion`) + `asc|desc`. |
| `format` | Query | `string` | **Sí** *(export)* | — | Formato de salida (`xlsx`, `csv`, `pdf`). Solo endpoint `/export`. |
| `columns` | Query | `string` | No *(export)* | Todas (10) | Lista CSV de columnas visibles seleccionadas por el usuario en el modal. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código rector de la Obra Madre consultada (subtítulo del modal). |
| `tipoPresupuesto` | `string` | `"OPEX"` | Clasificación presupuestaria del subproyecto (`OPEX` / `CAPEX`, `RN-PAN-010`). |
| `content[].codigoSolicitud` | `string` | `"OP-2024-12-00005"` | Código identificador de la solicitud OC (columna `CÓDIGO`). |
| `content[].tipoSolicitud` | `string` | `"CERTIFICACION"` | Tipo de transacción: `CREACION`, `EDICION`, `CERTIFICACION`, `ANULACION`. |
| `content[].estado` | `string` | `"ATENDIDO"` | Estado de atención: `ATENDIDO`, `PENDIENTE`, `RECHAZADO`. |
| `content[].fechaRegistro` | `string` | `"2024-12-26T16:14:57Z"` | Fecha/hora de creación ISO-8601 UTC (UI convierte a `America/Lima`). |
| `content[].fechaValidacion` | `string` | `"2024-12-30T23:20:13Z"` | Fecha/hora de atención/validación ISO-8601 UTC (`null` si en trámite $\rightarrow$ `-`). |
| `content[].ceco` | `string` | `"55005151"` | Centro de Costos OPEX (`null` si no aplica $\rightarrow$ `-`). |
| `content[].cuenta` | `string` | `"6220104000"` | Cuenta contable de gasto (`null` si no aplica $\rightarrow$ `-`). |
| `content[].areaFuncional` | `string` | `"90030030"` | Área Funcional presupuestaria (`null` si no aplica $\rightarrow$ `-`). |
| `content[].monto` | `number` | `5686.71` | Importe valorizado con precisión de 2 decimales. |
| `content[].codigoCertificacion` | `string` | `"5044767364"` | Código de certificación económica (`null` si no corresponde $\rightarrow$ `-`). |
| `page` | `object` | `{number:0, size:10, totalElements:3, totalPages:1}` | Metadatos estándar de paginación. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-006"` | Código informativo cuando la obra no registra solicitudes OC. |
| `metadata.noticeMessage` | `string` | `"La Obra Madre seleccionada..."` | Mensaje oficial asociado a `noticeCode` (`null` si existen registros). |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa con Historial Completo (`HTTP 200 OK`)

```json
{
  "itemplanMadre": "M-EXT-24-12-001",
  "tipoPresupuesto": "OPEX",
  "content": [
    {
      "codigoSolicitud": "OP-2024-12-00005",
      "tipoSolicitud": "CERTIFICACION",
      "estado": "ATENDIDO",
      "fechaRegistro": "2024-12-26T16:14:57Z",
      "fechaValidacion": "2024-12-30T23:20:13Z",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "monto": 5686.71,
      "codigoCertificacion": "5044767364"
    },
    {
      "codigoSolicitud": "OP-2024-12-00004",
      "tipoSolicitud": "EDICION",
      "estado": "ATENDIDO",
      "fechaRegistro": "2024-12-24T23:23:20Z",
      "fechaValidacion": "2024-12-27T17:08:59Z",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "monto": 5686.71,
      "codigoCertificacion": null
    },
    {
      "codigoSolicitud": "OP-2024-12-00001",
      "tipoSolicitud": "CREACION",
      "estado": "ATENDIDO",
      "fechaRegistro": "2024-12-10T22:53:01Z",
      "fechaValidacion": "2024-12-17T03:13:27Z",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "monto": 7249.47,
      "codigoCertificacion": null
    }
  ],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 3,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Obra Madre Sin Solicitudes OC (`HTTP 200 OK` — `MSG-PAN-006`)

```json
{
  "itemplanMadre": "M-EXT-24-01-000",
  "tipoPresupuesto": "OPEX",
  "content": [],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "noticeCode": "MSG-PAN-006",
    "noticeMessage": "La Obra Madre seleccionada no registra solicitudes de orden de compra ni certificaciones en el repositorio histórico."
  }
}
```

### 7.3 Error de Validación (`HTTP 400 Bad Request`)

```json
{
  "timestamp": "2026-12-06T23:45:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "PAN-VAL-400",
  "message": "El campo de ordenamiento o formato de exportación solicitado no es válido.",
  "correlationId": "44d5e6f7-a8b9-40c1-23de-4567890123de",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-solicitudes-oc/export"
}
```

### 7.4 Acceso Denegado Multitenant (`HTTP 403 Forbidden` — `MSG-ERR-001`) / Obra Inexistente (`HTTP 404 Not Found`)

```json
{
  "timestamp": "2026-12-06T23:45:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar el historial de órdenes de compra de esta obra.",
  "correlationId": "55e6f7a8-b9c0-41d2-34ef-5678901234ef",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-solicitudes-oc"
}
```

### 7.5 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`) / Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:45:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "66f7a8b9-c0d1-42e3-45fa-6789012345fa",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-solicitudes-oc"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Consulta Log Solicitudes OC** | Aurora PG Read Replica (`solicitud_orden_compra`, `itemplan_madre`, `subproyecto`) | REST JSON hacia Angular | `READ-ONLY` | Filtro `RN-PAN-008` y proyección presupuestaria `RN-PAN-010` con índice compuesto. |
| **Exportación XLSX / CSV / PDF** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming HTTP binario hacia navegador | `READ-ONLY` | Generación en streaming sin escritura temporal en disco ni bloqueos transaccionales. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | La descarga del documento oficial del acta se gestiona exclusivamente en `HU-PAN-006`. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% de lectura histórica (`RN-PAN-005`); no emite eventos de dominio. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS pangeaco.solicitud_orden_compra (
    codigo_solicitud      VARCHAR(40) PRIMARY KEY,
    itemplan_madre        VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    tipo_solicitud        VARCHAR(20) NOT NULL CHECK (tipo_solicitud IN ('CREACION', 'EDICION', 'CERTIFICACION', 'ANULACION')),
    estado_solicitud      VARCHAR(20) NOT NULL CHECK (estado_solicitud IN ('ATENDIDO', 'PENDIENTE', 'RECHAZADO')),
    fecha_registro        TIMESTAMPTZ NOT NULL,
    fecha_validacion      TIMESTAMPTZ,
    ceco                  VARCHAR(30),
    cuenta                VARCHAR(30),
    area_funcional        VARCHAR(30),
    monto                 NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    codigo_certificacion  VARCHAR(40),
    id_estado_firma       INTEGER REFERENCES pangeaco.estado_firma(id_estado_firma)
);

-- Índice principal para consulta ordenada del log OC por Obra Madre
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_ipm_fecha
    ON pangeaco.solicitud_orden_compra (itemplan_madre, fecha_registro DESC, codigo_solicitud DESC);

-- Índice parcial para acelerar el filtro de gobernanza RN-PAN-008
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_cert_firma
    ON pangeaco.solicitud_orden_compra (itemplan_madre, tipo_solicitud, id_estado_firma);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "define_presupuesto_opex_capex"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "centraliza_solicitudes_oc"
    ESTADO_FIRMA ||--o{ SOLICITUD_ORDEN_COMPRA : "valida_certificacion_rn_pan_008"

    SUBPROYECTO {
        int id_subproyecto PK
        varchar nombre_subproyecto
        varchar tipo_presupuesto
    }
    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_subproyecto FK
        int id_empresa_colab FK
        int id_estado_plan FK
    }
    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        varchar estado_solicitud
        timestamptz fecha_registro
        timestamptz fecha_validacion
        varchar ceco
        varchar cuenta
        varchar area_funcional
        numeric monto
        varchar codigo_certificacion
        int id_estado_firma FK
    }
    ESTADO_FIRMA {
        int id_estado_firma PK
        varchar descripcion
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Finanzas / Jefatura / EECC / Auditor)
    participant UI as Angular 17+ (ModalLogSolicitudOcComponent)
    participant GW as AWS API Gateway
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as SolicitudOcLogQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Clic en botón Ver log OC (M-EXT-24-12-001)
    UI->>GW: GET /api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-solicitudes-oc?page=0&size=10
    GW->>Auth: Valida JWT Bearer y scope pangeaco:obras-madre:read

    alt Token inválido o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Token válido
        Auth->>Svc: Contexto de seguridad (roles, empresaColabId)
        Svc->>DB: Valida existencia de Obra Madre, tipoPresupuesto y propiedad EECC (RN-GLO-002)
        alt Obra no existe o EECC no autorizada
            Svc-->>UI: HTTP 404 o HTTP 403 Forbidden (MSG-ERR-001)
        else Autorizado
            Svc->>DB: SELECT solicitud_orden_compra WHERE RN-PAN-008 ORDER BY fecha_registro DESC
            DB-->>Svc: Page de solicitudes OC con imputaciones y certificaciones
            Svc-->>UI: HTTP 200 OK (con MSG-PAN-006 si totalElements = 0)
            UI-->>Usuario: Renderiza modal LOG SOLICITUD OC con 10 columnas y barra de herramientas

            opt Usuario solicita exportación (Excel / CSV / PDF)
                Usuario->>UI: Clic en botón exportar (con búsqueda y columnas visibles)
                UI->>GW: GET .../log-solicitudes-oc/export?format=xlsx&search=...&columns=...
                GW->>Svc: Revalida JWT + RN-GLO-002 y ejecuta streaming READ-ONLY
                Svc->>DB: SELECT stream de solicitudes OC filtradas
                DB-->>Svc: Cursor de filas
                Svc-->>UI: HTTP 200 OK (application/octet-stream)
                UI-->>Usuario: Descarga directa del reporte financiero consolidado
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE
* **Gobierno de API:** Recurso REST semántico en `kebab-case` (`/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc`), atributos JSON en estricto `camelCase`, fechas en ISO-8601 UTC con conversión visual `America/Lima`, montos `BigDecimal` de 2 decimales y contrato OpenAPI 3.0.3 validado.
* **CoE Seguridad:** Validación JWT OIDC en API Gateway y Resource Server, control de propiedad multitenant `RN-GLO-002` en capa Service, lista blanca estricta para `sort` y `columns` (prevención SQL Injection), rol BD `SELECT-only` y manejo de excepciones sanitizado.
* **CoE Observabilidad:** Propagación obligatoria de `X-Correlation-Id`, registro de trazas con el patrón `{Servicio}: code--> {code}:message->{message}`, métricas p95 en Micrometer/OpenTelemetry y health checks en `/actuator/health`.
* **CoE FrontEnd:** Standalone Component en Angular 17+ con `aria-modal="true"`, restauración de foco al cerrar, búsqueda reactiva con debounce, persistencia en memoria de columnas visibles, formateo monetario locale `es-PE` / `en-US` a 2 decimales y hojas de estilo `@media print`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI 3.0.3 (consulta JSON + exportación streaming), DDL e índices compuestos y payloads JSON (200, 200 vacío, 400, 403/404, 504/500) definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando filtro `RN-PAN-008`, segregación `RN-PAN-010`, búsqueda `search`, allowlist de `sort`/`columns`, estado vacío `MSG-PAN-006` y bloqueo multitenant `MSG-ERR-001` con cobertura $\ge 85\%$.
- [ ] Pruebas de componente Angular verificando las 10 columnas, selector de visibilidad, exportación multiformato y retorno limpio sin pérdida de filtros de `HU-PAN-001`.
- [ ] SonarQube Quality Gate Passed y despliegue verificado en Staging.
