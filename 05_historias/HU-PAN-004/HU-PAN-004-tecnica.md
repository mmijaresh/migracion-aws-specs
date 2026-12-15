---
id: HU-PAN-004
title: "Especificación Técnica (SDD): Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra"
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
  - RN-PAN-003
  - RN-PAN-005
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-007
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-004 -- Especificación Técnica (SDD): Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la consulta paginada, ordenable y filtrable de la bitácora de firmas digitales de actas de Obra Madre en Amazon Aurora PostgreSQL (Read Replica), la exportación multiformato en streaming y los controles de seguridad RBAC/multitenant para el modal **LOG APROBACIÓN DE ACTA** en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Auditoría de Aprobación de Actas (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta`):**
   - Validar existencia de la Obra Madre en `pangeaco.itemplan_madre` y aplicar segregación multitenant obligatoria (`RN-GLO-002`) cuando el usuario posee rol `ROLE_EECC` comparando `itemplan_madre.id_empresa_colab` con el claim `empresaColabId` del token JWT.
   - Recuperar el historial de firmas desde `pangeaco.firma_digital_madre` unido a `pangeaco.solicitud_orden_compra` y al catálogo `pangeaco.estado_firma` (`RN-PAN-002`, `RN-PAN-003`, `RN-GLO-005`, `RN-GLO-007`).
   - Soportar búsqueda textual case-insensitive (`search`), paginación (`page`, `size`) y ordenamiento dinámico por lista blanca de columnas (`itemplanMadre`, `codigoSolicitud`, `nombreFirmante`, `estadoFirma`, `fechaFirma`). Por defecto ordenar cronológicamente con desempate determinístico `(fecha_firma ASC, id_estado_firma ASC, id_firma_log ASC)` para preservar la jerarquía incluso cuando un mismo aprobador registra dos niveles en el mismo segundo.
   - Normalizar `nombreFirmante` en mayúsculas (`UPPER`) y exponer `fechaFirma` en formato ISO-8601 UTC (el cliente Angular formatea en `AAAA-MM-DD HH:mm:ss` bajo zona horaria `America/Lima`).
   - Si la Obra Madre existe pero carece de registros de aprobación, retornar `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-027"`.
2. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta/export`):**
   - Soportar descarga directa en formatos `xlsx` (Apache POI SXSSF streaming), `csv` (UTF-8 con BOM) y `pdf` (OpenPDF) respetando los parámetros `search`, `sort` y la lista de columnas visibles (`columns`) seleccionadas por el usuario en el modal.
   - Las acciones **Copiar** (Clipboard API) e **Imprimir** (`window.print()` con hoja de estilo `@media print`) se ejecutan en el microfrontend Angular sobre la grilla filtrada visible.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Transacciones ejecutadas con `@Transactional(readOnly = true)` contra Aurora Read Replica (`READ COMMITTED`) con usuario PostgreSQL limitado exclusivamente a privilegio `SELECT`.

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC, timeout 10s (`MSG-PAN-005`), inyección de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads habilitados), Spring Boot 3.3.x, contenedor distroless Eclipse Temurin 21. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x Reader Endpoint, HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalLogAprobacionActaComponent`) | Standalone Component con Signals, búsqueda reactiva (debounce 250ms), selector de visibilidad de columnas, exportación multiformato y paginación. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas, logs JSON estructurados y métricas de latencia p95 y exportaciones. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad de contenedor EKS.
* `GET /actuator/health/readiness` — Valida pool HikariCP contra Aurora PostgreSQL Read Replica (`SELECT 1`).

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige a flujo de autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario `ROLE_EECC` intenta auditar Obra Madre de otra contrata o carece del scope `pangeaco:obras-madre:read` | `MSG-ERR-001` | Validación en capa Service + evento de auditoría de seguridad en CloudWatch. |
| **`PAN-VAL-400`** | `400` | Parámetro inválido (`page < 0`, `size > 100`, `sort` fuera de lista blanca, `format` o `columns` no soportados) | Error de validación | `@Validated` en Controller y allowlist estricta contra SQL Injection. |
| **`PAN-IPM-404`** | `404` | Código `itemplanMadre` inexistente en `pangeaco.itemplan_madre` | Recurso no encontrado | `GlobalExceptionHandler` emite respuesta estructurada 404 sin stacktrace. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta o exportación excede `statement_timeout` (9s) o timeout de API Gateway (10s) | `MSG-PAN-005` | Cancelación controlada de consulta y notificación amigable al usuario. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada en BD o motor de generación de PDF/Excel | Error interno controlado | Log estructurado con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado al log de aprobación de acta de M-EXT-24-12-001 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->PAN-IPM-404: Obra Madre M-EXT-99-99-999 no encontrada en pangeaco.itemplan_madre.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Campo de ordenamiento o formato de exportación no permitido.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar log de aprobación de acta de M-EXT-24-12-001.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al generar reporte de aprobación de acta.`

### 4.2 Flujo Técnico de Ejecución
1. **Verificación de Identidad y Propiedad Tenant (`RN-GLO-002`):** El `AprobacionActaQueryService` recupera la proyección liviana de `itemplan_madre` (`itemplan_madre`, `id_empresa_colab`). Si no existe retorna `404`. Si el principal autenticado posee `ROLE_EECC` y `id_empresa_colab != jwt.empresaColabId`, lanza `AccessDeniedException` (`403 / MSG-ERR-001`).
2. **Consulta Paginada, Filtrada y Ordenable:** Ejecuta consulta `SELECT` sobre `pangeaco.firma_digital_madre` con `JOIN` a `pangeaco.estado_firma` y `LEFT JOIN` a `pangeaco.solicitud_orden_compra` usando índice compuesto `(itemplan_madre, fecha_firma ASC, id_estado_firma ASC, id_firma_log ASC)`. Si `search` está presente, aplica coincidencia case-insensitive (`ILIKE`) sobre `codigo_solicitud`, `nombre_firmante`, `estado_firma.descripcion` y representación textual de `fecha_firma`.
3. **Mapeo DTO y Manejo de Estado Vacío:** Mapea los registros a `LogAprobacionActaItemDTO` con `nombreFirmante` en mayúsculas y `fechaFirma` en ISO-8601 UTC. Cuando `totalElements == 0` sin filtro `search`, pobla `metadata.noticeCode = "MSG-PAN-027"`.
4. **Exportación Multiformato Concurrente:** Para `GET .../export`, valida la lista blanca de `columns` y genera el archivo en streaming (`StreamingResponseBody`) sin bloqueos de tabla (`READ COMMITTED`) con cabecera `Content-Disposition: attachment; filename="Log_Aprobacion_Acta_{itemplanMadre}.{ext}"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta` | `pangeaco:obras-madre:read` | Obtiene la bitácora histórica paginada, filtrable y ordenable del circuito de aprobación de actas. |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta/export` | `pangeaco:obras-madre:read` | Descarga en streaming (`xlsx`, `csv` o `pdf`) el log de aprobación respetando búsqueda, ordenamiento y columnas visibles. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad distribuida E2E. |
| `itemplanMadre` | Path | `string` | **Sí** | — | Código único de Obra Madre (`@NotBlank @Size(max=30)`). |
| `search` | Query | `string` | No | `null` | Texto libre de búsqueda rápida (`@Size(max=100)`). |
| `page` | Query | `integer` | No | `0` | Índice de página base 0 (`@Min(0)`). Solo endpoint JSON. |
| `size` | Query | `integer` | No | `10` | Cantidad de filas por página (`@Min(1) @Max(100)`). Solo endpoint JSON. |
| `sort` | Query | `string` | No | `fechaFirma,asc` | Campo y dirección permitidos (`itemplanMadre`, `codigoSolicitud`, `nombreFirmante`, `estadoFirma`, `fechaFirma` + `asc|desc`). |
| `format` | Query | `string` | **Sí** *(export)* | — | Formato de salida (`xlsx`, `csv`, `pdf`). Solo endpoint `/export`. |
| `columns` | Query | `string` | No *(export)* | Todas | Lista CSV de columnas visibles seleccionadas por el usuario (`itemplanMadre,codigoSolicitud,nombreFirmante,estadoFirma,fechaFirma`). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código rector de la Obra Madre consultada (subtítulo del modal). |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código de Obra Madre exhibido en la columna `ITEMPLAN`. |
| `content[].codigoSolicitud` | `string` | `"OP-2024-12-00005"` | Código de solicitud de certificación / OC exhibido en la columna `CÓDIGO`. |
| `content[].nombreFirmante` | `string` | `"HAROLD LOPEZ"` | Nombre completo en mayúsculas del firmante (columna `NOMBRE`). |
| `content[].idEstadoFirma` | `integer` | `2` | Código numérico oficial de la etapa de firma (`1` a `6`, `RN-GLO-007`). |
| `content[].estadoFirma` | `string` | `"ATENDIDO EECC"` | Denominación oficial del estado de firma (columna `ESTADO`). |
| `content[].fechaFirma` | `string` | `"2024-12-24T18:24:04Z"` | Marca temporal en ISO-8601 UTC (UI convierte a `AAAA-MM-DD HH:mm:ss` hora `America/Lima`). |
| `page.number` | `integer` | `0` | Número de página actual (base 0). |
| `page.size` | `integer` | `10` | Tamaño de página configurado. |
| `page.totalElements` | `long` | `4` | Total de registros que satisfacen la consulta actual. |
| `page.totalPages` | `integer` | `1` | Total de páginas resultantes. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-027"` | Código informativo cuando la obra no registra eventos de aprobación. |
| `metadata.noticeMessage` | `string` | `"La Obra Madre seleccionada..."` | Mensaje oficial asociado a `noticeCode` (nulo cuando existen registros). |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa con Circuito Multinivel Completo (`HTTP 200 OK`)

```json
{
  "itemplanMadre": "M-EXT-24-12-001",
  "content": [
    {
      "itemplanMadre": "M-EXT-24-12-001",
      "codigoSolicitud": "OP-2024-12-00005",
      "nombreFirmante": "SAMUEL MARTEL",
      "idEstadoFirma": 1,
      "estadoFirma": "PENDIENTE EECC",
      "fechaFirma": "2024-12-24T18:23:20Z"
    },
    {
      "itemplanMadre": "M-EXT-24-12-001",
      "codigoSolicitud": "OP-2024-12-00005",
      "nombreFirmante": "HAROLD LOPEZ",
      "idEstadoFirma": 2,
      "estadoFirma": "ATENDIDO EECC",
      "fechaFirma": "2024-12-24T18:24:04Z"
    },
    {
      "itemplanMadre": "M-EXT-24-12-001",
      "codigoSolicitud": "OP-2024-12-00005",
      "nombreFirmante": "LUIS TACZA",
      "idEstadoFirma": 4,
      "estadoFirma": "ATENDIDO JEFE OBRA",
      "fechaFirma": "2024-12-26T16:14:57Z"
    },
    {
      "itemplanMadre": "M-EXT-24-12-001",
      "codigoSolicitud": "OP-2024-12-00005",
      "nombreFirmante": "LUIS TACZA",
      "idEstadoFirma": 5,
      "estadoFirma": "ATENDIDO GERENTE",
      "fechaFirma": "2024-12-26T16:14:57Z"
    }
  ],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 4,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Obra Madre Sin Eventos de Aprobación (`HTTP 200 OK` — `MSG-PAN-027`)

```json
{
  "itemplanMadre": "M-EXT-24-01-000",
  "content": [],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "noticeCode": "MSG-PAN-027",
    "noticeMessage": "La Obra Madre seleccionada no registra solicitudes de certificación ni eventos en el circuito de aprobación de actas."
  }
}
```

### 7.3 Error de Validación (`HTTP 400 Bad Request`)

```json
{
  "timestamp": "2026-12-06T23:40:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "PAN-VAL-400",
  "message": "El campo de ordenamiento o formato de exportación solicitado no es válido.",
  "correlationId": "11a2b3c4-d5e6-47f8-90ab-1234567890ab",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-aprobacion-acta/export"
}
```

### 7.4 Acceso Denegado Multitenant (`HTTP 403 Forbidden` — `MSG-ERR-001`) / Obra Inexistente (`HTTP 404 Not Found`)

```json
{
  "timestamp": "2026-12-06T23:40:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar la trazabilidad de actas de esta obra.",
  "correlationId": "22b3c4d5-e6f7-48a9-01bc-2345678901bc",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-aprobacion-acta"
}
```

### 7.5 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`) / Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:40:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "33c4d5e6-f7a8-49b0-12cd-3456789012cd",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-aprobacion-acta"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Consulta Log Aprobación Acta** | Aurora PG Read Replica (`firma_digital_madre`, `solicitud_orden_compra`, `estado_firma`, `itemplan_madre`) | REST JSON hacia Angular | `READ-ONLY` | Índice compuesto cronológico con desempate por `id_estado_firma`. |
| **Exportación XLSX / CSV / PDF** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming HTTP binario hacia navegador | `READ-ONLY` | Generación en streaming sin escritura en disco ni bloqueos transaccionales. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | La descarga del documento PDF oficial firmado del acta se gestiona en `HU-PAN-006`. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% de consulta histórica sin publicación de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS pangeaco.estado_firma (
    id_estado_firma   INTEGER PRIMARY KEY,
    descripcion       VARCHAR(60) NOT NULL UNIQUE
    -- Valores oficiales RN-GLO-007:
    -- 1: PENDIENTE EECC, 2: ATENDIDO EECC, 3: ATENDIDO SUPERVISOR,
    -- 4: ATENDIDO JEFE OBRA, 5: ATENDIDO GERENTE, 6: RECHAZADO
);

CREATE TABLE IF NOT EXISTS pangeaco.firma_digital_madre (
    id_firma_log      BIGSERIAL PRIMARY KEY,
    itemplan_madre    VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    codigo_solicitud  VARCHAR(40) NOT NULL REFERENCES pangeaco.solicitud_orden_compra(codigo_solicitud),
    id_estado_firma   INTEGER NOT NULL REFERENCES pangeaco.estado_firma(id_estado_firma),
    nombre_firmante   VARCHAR(180) NOT NULL,
    fecha_firma       TIMESTAMPTZ NOT NULL
);

-- Índice optimizado para recuperación cronológica con desempate determinístico por etapa
CREATE INDEX IF NOT EXISTS idx_firma_digital_madre_ipm_fecha
    ON pangeaco.firma_digital_madre (itemplan_madre, fecha_firma ASC, id_estado_firma ASC, id_firma_log ASC);

CREATE INDEX IF NOT EXISTS idx_firma_digital_madre_solicitud
    ON pangeaco.firma_digital_madre (codigo_solicitud);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "consolida_certificacion"
    ITEMPLAN_MADRE ||--o{ FIRMA_DIGITAL_MADRE : "registra_aprobaciones"
    SOLICITUD_ORDEN_COMPRA ||--o{ FIRMA_DIGITAL_MADRE : "vincula_solicitud"
    ESTADO_FIRMA ||--o{ FIRMA_DIGITAL_MADRE : "clasifica_etapa"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
        int id_estado_plan FK
    }
    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        varchar estado_solicitud
    }
    FIRMA_DIGITAL_MADRE {
        bigint id_firma_log PK
        varchar itemplan_madre FK
        varchar codigo_solicitud FK
        int id_estado_firma FK
        varchar nombre_firmante
        timestamptz fecha_firma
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
    actor Usuario as Usuario (Gestor / Jefatura / EECC / Auditor)
    participant UI as Angular 17+ (ModalLogAprobacionActaComponent)
    participant GW as AWS API Gateway
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as AprobacionActaQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Clic en botón Ver log Aprobación de acta (M-EXT-24-12-001)
    UI->>GW: GET /api/v1/pangeaco/obras-madre/M-EXT-24-12-001/log-aprobacion-acta?page=0&size=10
    GW->>Auth: Valida JWT Bearer y scope pangeaco:obras-madre:read

    alt Token inválido o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Token válido
        Auth->>Svc: Contexto de seguridad (roles, empresaColabId)
        Svc->>DB: Valida existencia de Obra Madre y propiedad EECC (RN-GLO-002)
        alt Obra no existe o EECC no autorizada
            Svc-->>UI: HTTP 404 o HTTP 403 Forbidden (MSG-ERR-001)
        else Autorizado
            Svc->>DB: SELECT firmas JOIN estado_firma ORDER BY fecha_firma ASC, id_estado_firma ASC
            DB-->>Svc: Page de registros de aprobación
            Svc-->>UI: HTTP 200 OK (con MSG-PAN-027 si totalElements = 0)
            UI-->>Usuario: Renderiza modal LOG APROBACIÓN DE ACTA con barra de herramientas y grilla

            opt Usuario solicita exportación (Excel / CSV / PDF)
                Usuario->>UI: Clic en botón exportar (con filtro y columnas visibles)
                UI->>GW: GET .../log-aprobacion-acta/export?format=xlsx&search=...&columns=...
                GW->>Svc: Revalida JWT + RN-GLO-002 y ejecuta streaming READ-ONLY
                Svc->>DB: SELECT stream de firmas filtradas
                DB-->>Svc: Cursor de filas
                Svc-->>UI: HTTP 200 OK (application/octet-stream)
                UI-->>Usuario: Descarga directa del reporte consolidado
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE
* **Gobierno de API:** Recurso REST semántico en `kebab-case` (`/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta`), atributos JSON en estricto `camelCase`, marcas temporales en ISO-8601 UTC con conversión visual `America/Lima` en Frontend, códigos HTTP estándar y contrato OpenAPI 3.0.3 validado.
* **CoE Seguridad:** Validación JWT OIDC en API Gateway y Resource Server, control de propiedad multitenant `RN-GLO-002` en capa de servicio, lista blanca estricta para parámetros `sort` y `columns` (prevención de inyección), usuario de BD `SELECT-only` y respuestas de error sanitizadas.
* **CoE Observabilidad:** Propagación obligatoria de `X-Correlation-Id`, registro de trazas con el formato `{Servicio}: code--> {code}:message->{message}`, métricas de latencia p95 en Micrometer/OpenTelemetry y monitoreo de salud en `/actuator/health`.
* **CoE FrontEnd:** Standalone Component en Angular 17+ con accesibilidad de foco modal (`aria-modal="true"`, restauración de foco al cerrar), búsqueda con debounce, gestión de visibilidad de columnas en estado reactivo y hojas de estilo de impresión dedicadas.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI 3.0.3 (consulta JSON + exportación streaming), DDL e índice compuesto `(itemplan_madre, fecha_firma ASC, id_estado_firma ASC, id_firma_log ASC)` y payloads de respuesta definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) validando circuito multinivel, desempate determinístico de marcas temporales iguales, filtro `search`, allowlist de `sort`/`columns`, estado vacío `MSG-PAN-027` y bloqueo multitenant `MSG-ERR-001` con cobertura $\ge 85\%$.
- [ ] Pruebas de componente Angular verificando visibilidad de columnas, búsqueda reactiva, exportación y retorno limpio sin pérdida de filtros de `HU-PAN-001`.
- [ ] SonarQube Quality Gate Passed y despliegue verificado en Staging.
