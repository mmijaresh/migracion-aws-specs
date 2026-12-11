---
id: HU-PAN-012
title: "Especificación Técnica (SDD): Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-011
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-018
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-012 -- Especificación Técnica (SDD): Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura + Amazon S3 Pre-signed GET URLs)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define los endpoints REST OpenAPI 3.0.3 de carga diferida por pestaña, las consultas sobre Amazon Aurora PostgreSQL 16 (Read Replica), la emisión de **Pre-signed GET URLs** de Amazon S3 para sustentos de licencias, comprobantes y bitácoras, y el módulo Angular 17+ (`CicloVidaObraTabsComponent`) incrustado dentro del host `DetalleConsultaObraComponent` (`HU-PAN-011`).

### 1.1 Responsabilidades Principales
1. **Pestaña `Licencia` (`GET /api/v1/pangeaco/itemplans/{itemplan}/licencias`):**
   - Valida máscara `^\d{2}-\d{10}$` (`400 / MSG-PAN-009`), existencia del Itemplan (`404 / MSG-PAN-001`) y segregación multitenant EECC (`403 / MSG-ERR-001`).
   - Agrupa los expedientes municipales por estación técnica (`estaciones[]`), asignando correlativo secuencial (`nro`), conteo de comprobantes asociados (`cantidadComprobantes`) y bandera `tieneArchivo`. Si no existen expedientes $\rightarrow$ `HTTP 200 OK` con `estaciones: []` y `metadata.noticeCode = "MSG-PAN-016"`.
2. **Sub-modal `Comprobantes de Pago` (`GET /api/v1/pangeaco/itemplans/{itemplan}/licencias/{expedienteId}/comprobantes`):**
   - Valida pertenencia estricta `(expedienteId, itemplan)` (anti-IDOR) y segregación EECC (`RN-GLO-002`).
   - Retorna lista de comprobantes con `monto` en `BigDecimal` (escala 2, `HALF_UP`), indicadores de solo lectura `validado` y `preliquidadoAdmin`, y `tieneArchivo`. Si no existen comprobantes $\rightarrow$ `HTTP 200 OK` con `items: []` y `metadata.noticeCode = "MSG-PAN-018"`.
3. **Pestaña `En Obra` — Modal `Bitácora de Situaciones` (`GET /api/v1/pangeaco/itemplans/{itemplan}/bitacora-situaciones`):**
   - Consulta `pangeaco.itemplan_bitacora_situacion` unido a `catalogo_situacion` ordenado determinísticamente por `fecha_registro ASC, id_bitacora ASC`, asignando `nro = 1..N`.
   - Expone `tieneEvidencia` y `nombreArchivo` (o `null` cuando no exista adjunto). Si no existen registros $\rightarrow$ `HTTP 200 OK` con `items: []` y `metadata.noticeCode = "MSG-PAN-017"`.
4. **Pestaña `Liquidado` (Reutilización Modular):**
   - Presenta el resumen del Itemplan recibido del host `HU-PAN-011` e invoca el componente/endpoint reutilizable de `HU-PAN-010` (`GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias`) en modo solo lectura.
5. **Pestaña `Terminado` (`GET /api/v1/pangeaco/itemplans/{itemplan}/cierre-partidas`):**
   - Consolida por estación ancla las partidas ejecutadas y valorizadas de órdenes de pedido vigentes (excluyendo estados `CANCELADO`/`ANULADO`), calculando `costoTotalActualPo` con `BigDecimal` (`RoundingMode.HALF_UP`).
6. **Descarga Directa Segura S3 (`GET /api/v1/pangeaco/itemplans/{itemplan}/documentos/{tipoDocumento}/{documentoId}/descarga`):**
   - Admite `tipoDocumento ∈ {LICENCIA_EXPEDIENTE, LICENCIA_COMPROBANTE, BITACORA_SITUACION}`.
   - Revalida JWT, scope `pangeaco:evidencias:read`, pertenencia EECC y vínculo `(documentoId, itemplan)`.
   - Ejecuta `HeadObject` en Amazon S3 (`404 / MSG-PAN-004` ante `NoSuchKeyException`) y firma `Pre-signed GET URL` (TTL **300 segundos**, `Content-Disposition: attachment; filename="<nombreSanitizado>"`, `noticeCode: "MSG-PAN-007"`).

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   ├── CicloVidaItemplanController.java
│   └── DocumentoCicloVidaDescargaController.java
├── service/
│   ├── LicenciaQueryService.java
│   ├── BitacoraSituacionQueryService.java
│   ├── CierrePartidasQueryService.java
│   └── S3PresignedDownloadService.java
├── repository/
│   ├── LicenciaExpedienteReadRepository.java
│   ├── LicenciaComprobanteReadRepository.java
│   ├── BitacoraSituacionReadRepository.java
│   └── CierrePartidasReadRepository.java
├── model/
│   ├── LicenciaEntidadReadEntity.java
│   ├── LicenciaExpedienteReadEntity.java
│   ├── LicenciaComprobanteReadEntity.java
│   └── BitacoraSituacionReadEntity.java
├── dto/
│   └── response/
│       ├── LicenciasItemplanResponseDTO.java
│       ├── ComprobantesLicenciaResponseDTO.java
│       ├── BitacoraSituacionesResponseDTO.java
│       ├── CierrePartidasResponseDTO.java
│       └── DocumentoDescargaResponseDTO.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, Spring Cloud AWS v3 (`software.amazon.awssdk:s3`), imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Bucket `telecom-pangeaco-evidencias-<env>-us-east-1` | Amazon S3 con **Block Public Access**, cifrado **SSE-S3**, acceso exclusivo vía **IRSA** (`s3:GetObject`, `s3:HeadObject`). Prefijos `/licencias/`, `/comprobantes/` y `/bitacoras/`. |
| **Frontend Microfrontend** | Angular 17+ (`CicloVidaObraTabsComponent`) | Standalone Component con carga diferida (lazy tab fetch + cache en memoria por pestaña mediante Angular Signals), cero formularios de mutación. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E cubriendo Aurora y AWS SDK S3, métricas de tasa `MSG-PAN-004` por tipo de documento. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Estado vital del contenedor JVM.
* `GET /actuator/health/readiness` — Valida pool HikariCP (Aurora Read Replica) y `S3BucketHealthIndicator`.
* `GET /actuator/prometheus` — Expone latencias por endpoint (`/licencias`, `/comprobantes`, `/bitacora-situaciones`, `/cierre-partidas`, `/descarga`) y tasa de errores `MSG-PAN-004`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scopes requeridos o usuario `ROLE_EECC` consulta obra de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + auditoría de seguridad. |
| **`PAN-MASK-400`** | `400` | `itemplan` incumple `^\d{2}-\d{10}$`, `tipoDocumento` inválido o ID `<= 0` | `MSG-PAN-009` | Validación Bean Validation en Controller antes de consultar Aurora/S3. |
| **`PAN-DOC-404`** | `404` | Itemplan, `expedienteId` o `documentoId` inexistente o sin pertenencia al `itemplan` | Recurso no encontrado | Respuesta 404 sanitizada (prevención IDOR). |
| **`PAN-S3-404`** | `404` | Archivo de licencia, comprobante o bitácora inexistente en S3 (`NoSuchKeyException`) | `MSG-PAN-004` | UI presenta alerta controlada manteniendo abierto el modal o pestaña. |
| **`PAN-TIMEOUT-504`** | `504` | Excede `statement_timeout` (9s), SDK S3 (5s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura y aviso amigable al usuario. |
| **`PAN-INT-500`** | `500` | Error no controlado de infraestructura o conectividad | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '25-5592' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso multitenant denegado en pestaña Licencia del Itemplan 25-5592500056 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-004: Objeto S3 no encontrado para tipo=BITACORA_SITUACION documentoId=4412.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar cierre de partidas del Itemplan 25-5592500056.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Fallo inesperado al generar URL prefirmada S3 para comprobante de licencia.`

### 4.2 Flujo Técnico de Ejecución
1. **Carga Diferida por Pestaña (FinOps + Rendimiento):**
   - Al montarse `CicloVidaObraTabsComponent` dentro de `HU-PAN-011`, recibe `pestanaActivaPorDefecto` e invoca únicamente el endpoint correspondiente a la pestaña activa (evitando ejecutar 4 consultas SQL pesadas innecesariamente al abrir la pantalla).
   - Al alternar a otra pestaña, realiza el `GET` correspondiente bajo demanda y almacena temporalmente el resultado en estado Angular Signal durante la sesión de la vista.
2. **Consultas Read-Only en Aurora PostgreSQL (`@Transactional(readOnly = true)`):**
   - Cada servicio valida existencia del Itemplan y pertenencia EECC (`RN-GLO-002`) sobre el Reader Endpoint con rol `pangea_readonly`.
   - En `Terminado`, suma los montos con `BigDecimal` excluyendo estrictamente órdenes de pedido canceladas o anuladas.
3. **Descarga Segura Unificada vía Amazon S3 (`S3PresignedDownloadService`):**
   - Resuelve `s3_object_key` y `nombre_archivo` según `tipoDocumento` verificando pertenencia al `itemplan` de ruta.
   - Ejecuta `s3Client.headObject(...)` (timeout 5 s). Ante `NoSuchKeyException` $\rightarrow$ `404 (MSG-PAN-004)`.
   - Sanitiza `nombreArchivo` contra CRLF/path traversal y emite `Pre-signed GET URL` (TTL 300 s, `Content-Disposition: attachment`). El navegador descarga directamente desde S3 vía HTTPS TLS 1.3 tras notificar `MSG-PAN-007`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/licencias` | `pangeaco:itemplans:read` | Lista estaciones técnicas y expedientes municipales asociados (`MSG-PAN-016` si vacío). |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/licencias/{expedienteId}/comprobantes` | `pangeaco:itemplans:read` | Lista comprobantes de pago de un expediente de licencia (`MSG-PAN-018` si vacío). |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/bitacora-situaciones` | `pangeaco:itemplans:read` | Retorna la cronología completa de la Bitácora de Situaciones (`MSG-PAN-017` si vacío). |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/cierre-partidas` | `pangeaco:itemplans:read` | Retorna consolidado de partidas ejecutadas por estación ancla y costo total actual de PO. |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/documentos/{tipoDocumento}/{documentoId}/descarga` | `pangeaco:evidencias:read` | Verifica existencia en S3 (`HeadObject`) y genera Pre-signed GET URL (TTL 300s) para licencias, comprobantes o bitácoras. |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Todos | `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| Todos | `X-Correlation-Id` | Header | `UUID` | No | Traza distribuida E2E. |
| Todos | `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`. |
| `/comprobantes` | `expedienteId` | Path | `long` | **Sí** | `@Positive` — ID del expediente municipal vinculado al `itemplan`. |
| `/descarga` | `tipoDocumento` | Path | `enum` | **Sí** | `LICENCIA_EXPEDIENTE \| LICENCIA_COMPROBANTE \| BITACORA_SITUACION`. |
| `/descarga` | `documentoId` | Path | `long` | **Sí** | `@Positive` — Identificador del expediente, comprobante o registro de bitácora. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Pestaña `Licencia` (`/licencias`) y Sub-modal (`/comprobantes`)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `estaciones[].estacionNombre` | `string` | `"Fibra Óptica FO"` | Nombre de la estación técnica (sub-pestaña). |
| `estaciones[].expedientes[].expedienteId` | `long` | `721` | ID interno para abrir comprobantes o descargar sustento. |
| `estaciones[].expedientes[].nro` | `integer` | `1` | Correlativo de expediente en la estación. |
| `estaciones[].expedientes[].entidad` | `string` | `"MD - Municipalidad Distrital"` | Entidad municipal o reguladora. |
| `estaciones[].expedientes[].nroExpediente` | `string` | `"608-2022"` | Código formal del expediente. |
| `estaciones[].expedientes[].tipo` | `string` | `"Licencia Local / Municipal"` / `null` | Tipo de trámite (UI muestra `"-"` si `null`). |
| `estaciones[].expedientes[].distrito` | `string` | `"SURQUILLO"` / `null` | Jurisdicción distrital. |
| `estaciones[].expedientes[].fechaInicio` / `fechaFin` | `string` | `"2025-03-10"` / `"2025-04-10"` | Vigencia del permiso (`YYYY-MM-DD`). |
| `estaciones[].expedientes[].tieneArchivo` | `boolean` | `true` | Habilita enlace de descarga del sustento del expediente. |
| `estaciones[].expedientes[].cantidadComprobantes` | `integer` | `1` | Habilita botón `"Abrir Comprobante"` cuando `> 0`. |
| `comprobantes[].numeroComprobante` | `string` | `"003-0338526"` | Número del recibo de pago. |
| `comprobantes[].fechaEmision` | `string` | `"2025-03-11"` | Fecha de emisión (`YYYY-MM-DD`). |
| `comprobantes[].monto` | `number` | `5.50` | Monto en Soles (`BigDecimal` 2 decimales). |
| `comprobantes[].validado` / `preliquidadoAdmin` | `boolean` | `true` / `true` | Indicadores de estado de solo lectura. |

### 6.2 Modal `Bitácora de Situaciones` (`/bitacora-situaciones`) y `Terminado` (`/cierre-partidas`)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `items[].nro` | `integer` | `1` | Secuencia cronológica (`NRO`). |
| `items[].bitacoraId` | `long` | `4412` | ID del evento para descarga de evidencia. |
| `items[].itemplan` | `string` | `"25-5592500056"` | Código de obra hija. |
| `items[].descripcion` | `string` | `"Terminado con Potencia"` | Situación estandarizada del catálogo. |
| `items[].comentario` | `string` | `"Despeje coordinado"` / `null` | Comentario de campo (UI muestra `"-"` si `null`). |
| `items[].tieneEvidencia` | `boolean` | `true` | Habilita `"Descargar Evidencia"`; si `false` UI muestra `"Sin archivo"`. |
| `items[].fechaRegistro` | `string` | `"2025-03-28T16:20:15Z"` | Marca temporal ISO-8601 UTC. |
| `items[].usuarioRegistro` | `string` | `"CARLOS MENDOZA"` | Usuario que registró el evento. |
| `cierre.estaciones[].partidas[]` | `array` | `[...]` | Partidas ejecutadas y valorizadas por estación ancla. |
| `cierre.costoTotalActualPo` | `number` | `14580.50` | Costo total acumulado de POs vigentes en Soles. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Bitácora de Situaciones Exitosa (`HTTP 200 OK`)

```json
{
  "itemplan": "25-5592500056",
  "estadoPlan": "CERTIFICADO",
  "items": [
    {
      "nro": 1,
      "bitacoraId": 4412,
      "itemplan": "25-5592500056",
      "descripcion": "Ductos internos del edificio Obstruidos",
      "comentario": "Se coordinó despeje con administración del edificio",
      "tieneEvidencia": true,
      "nombreArchivo": "evidencia_bitacora_4412.zip",
      "fechaRegistro": "2025-03-28T16:20:15Z",
      "usuarioRegistro": "CARLOS MENDOZA"
    },
    {
      "nro": 2,
      "bitacoraId": 4450,
      "itemplan": "25-5592500056",
      "descripcion": "Terminado con Potencia",
      "comentario": null,
      "tieneEvidencia": false,
      "nombreArchivo": null,
      "fechaRegistro": "2025-03-31T19:10:00Z",
      "usuarioRegistro": "IVONNE NOELINA"
    }
  ],
  "metadata": {
    "totalRegistros": 2,
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Estado Vacío de Licencias (`HTTP 200 OK` — `MSG-PAN-016`)

```json
{
  "itemplan": "25-5592500099",
  "estaciones": [],
  "metadata": {
    "totalExpedientes": 0,
    "noticeCode": "MSG-PAN-016",
    "noticeMessage": "La obra seleccionada no registra expedientes de licencias municipales en el repositorio histórico."
  }
}
```

### 7.3 Emisión de Pre-signed URL de Descarga (`HTTP 200 OK`)

```json
{
  "tipoDocumento": "BITACORA_SITUACION",
  "documentoId": 4412,
  "itemplan": "25-5592500056",
  "nombreArchivo": "evidencia_bitacora_4412.zip",
  "contentType": "application/zip",
  "downloadUrl": "https://telecom-pangeaco-evidencias-prod.s3.us-east-1.amazonaws.com/bitacoras/2025/03/25-5592500056/evidencia_bitacora_4412.zip?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Expires=300&X-Amz-Signature=...",
  "expiresInSeconds": 300,
  "noticeCode": "MSG-PAN-007"
}
```

### 7.4 Archivo Ausente en Amazon S3 (`HTTP 404 Not Found` — `MSG-PAN-004`)

```json
{
  "timestamp": "2026-12-07T05:45:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-004",
  "message": "El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud.",
  "correlationId": "f1a2b3c4-d5e6-7890-abcd-ef1234567890",
  "path": "/api/v1/pangeaco/itemplans/25-5592500056/documentos/BITACORA_SITUACION/4412/descarga"
}
```

### 7.5 Acceso Multitenant Denegado (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T05:45:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar el detalle de esta obra.",
  "correlationId": "e9d8c7b6-a5f4-3210-fedc-ba9876543210",
  "path": "/api/v1/pangeaco/itemplans/25-5592500056/licencias"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Pestañas Licencia / Bitácora / Cierre** | Aurora PG Read Replica (`licencia_expediente`, `licencia_comprobante`, `itemplan_bitacora_situacion`, `orden_pedido_detalle_mo`) | REST JSON hacia Angular (carga diferida por pestaña) | `READ-ONLY` | Índices compuestos por `(itemplan, ...)` y rol `pangea_readonly` exclusivo `SELECT`. |
| **Descarga de Expedientes, Comprobantes y Evidencias** | Amazon S3 (`telecom-pangeaco-evidencias-<env>-us-east-1`) | Navegador directo vía Pre-signed GET URL | `READ-ONLY` | `HeadObject` previo + TTL 300s + `Content-Disposition: attachment`; cero proxy de binarios en JVM. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Consulta histórica 100% pasiva sin emisión de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.licencia_entidad (
    id_entidad            INTEGER PRIMARY KEY,
    descripcion           VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.licencia_expediente (
    id_expediente         BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    id_estacion           INTEGER NOT NULL REFERENCES pangeaco.estacion(id_estacion),
    id_entidad            INTEGER NOT NULL REFERENCES pangeaco.licencia_entidad(id_entidad),
    nro_expediente        VARCHAR(80) NOT NULL,
    tipo_tramite          VARCHAR(150),
    distrito              VARCHAR(120),
    fecha_inicio          DATE,
    fecha_fin             DATE,
    nombre_archivo        VARCHAR(255),
    s3_object_key         VARCHAR(600),
    content_type          VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS pangeaco.licencia_comprobante (
    id_comprobante        BIGSERIAL PRIMARY KEY,
    id_expediente         BIGINT NOT NULL REFERENCES pangeaco.licencia_expediente(id_expediente),
    numero_comprobante    VARCHAR(80) NOT NULL,
    fecha_emision         DATE NOT NULL,
    monto                 NUMERIC(12,2) NOT NULL,
    validado              BOOLEAN NOT NULL DEFAULT FALSE,
    preliquidado_admin    BOOLEAN NOT NULL DEFAULT FALSE,
    nombre_archivo        VARCHAR(255),
    s3_object_key         VARCHAR(600),
    content_type          VARCHAR(100)
);

CREATE INDEX IF NOT EXISTS idx_licencia_exp_itemplan_estacion
    ON pangeaco.licencia_expediente (itemplan, id_estacion, id_expediente ASC);

CREATE INDEX IF NOT EXISTS idx_licencia_comp_expediente
    ON pangeaco.licencia_comprobante (id_expediente, fecha_emision ASC, id_comprobante ASC);

CREATE INDEX IF NOT EXISTS idx_bitacora_itemplan_fecha_asc
    ON pangeaco.itemplan_bitacora_situacion (itemplan, fecha_registro ASC, id_bitacora ASC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN ||--o{ LICENCIA_EXPEDIENTE : "tramita_licencias"
    ESTACION ||--o{ LICENCIA_EXPEDIENTE : "agrupa_por_estacion"
    LICENCIA_ENTIDAD ||--o{ LICENCIA_EXPEDIENTE : "atiende"
    LICENCIA_EXPEDIENTE ||--o{ LICENCIA_COMPROBANTE : "respalda_pagos"
    ITEMPLAN ||--o{ ITEMPLAN_BITACORA_SITUACION : "registra_bitacora"
    CATALOGO_SITUACION ||--o{ ITEMPLAN_BITACORA_SITUACION : "tipifica"
    ITEMPLAN ||--o{ ORDEN_PEDIDO : "consolida_cierre"
    ORDEN_PEDIDO ||--o{ ORDEN_PEDIDO_DETALLE_MO : "detalla_partidas"

    LICENCIA_EXPEDIENTE {
        bigint id_expediente PK
        varchar itemplan FK
        int id_estacion FK
        int id_entidad FK
        varchar nro_expediente
        varchar distrito
        date fecha_inicio
        date fecha_fin
        varchar s3_object_key
    }
    LICENCIA_COMPROBANTE {
        bigint id_comprobante PK
        bigint id_expediente FK
        varchar numero_comprobante
        date fecha_emision
        numeric monto
        boolean validado
        boolean preliquidado_admin
        varchar s3_object_key
    }
    ITEMPLAN_BITACORA_SITUACION {
        bigint id_bitacora PK
        varchar itemplan FK
        int id_situacion FK
        text comentario
        varchar s3_object_key
        timestamptz fecha_registro
        varchar usuario_registro
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / Licencias / EECC / Auditor)
    participant UI as Angular 17+ (CicloVidaObraTabsComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as CicloVidaQueryService / S3PresignedService
    participant DB as Aurora PG (Read Replica)
    participant S3 as Amazon S3 (Bucket Privado SSE-S3)

    Note over Usuario, DB: 1. Navegación Lazy a Pestaña Licencia y Comprobantes
    Usuario->>UI: Selecciona pestaña "Licencia"
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500056/licencias
    GW->>Auth: Valida JWT y scope pangeaco:itemplans:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: Valida EECC (RN-GLO-002) y consulta licencia_expediente por estación
    DB-->>Svc: Expedientes agrupados (o vacío -> MSG-PAN-016)
    Svc-->>UI: HTTP 200 OK
    Usuario->>UI: Clic en "Abrir Comprobante" (expedienteId=721)
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500056/licencias/721/comprobantes
    GW->>Svc: Valida vínculo (expedienteId, itemplan) y consulta licencia_comprobante
    Svc-->>UI: HTTP 200 OK (o MSG-PAN-018 si vacío)

    Note over Usuario, S3: 2. Modal Bitácora de Situaciones y Descarga Segura S3
    Usuario->>UI: Selecciona "En Obra" y pulsa "Bitácora de Situaciones"
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500056/bitacora-situaciones
    GW->>Svc: Consulta itemplan_bitacora_situacion ORDER BY fecha_registro ASC
    Svc-->>UI: HTTP 200 OK (o MSG-PAN-017 si vacío)
    Usuario->>UI: Pulsa "Descargar Evidencia" (bitacoraId=4412)
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500056/documentos/BITACORA_SITUACION/4412/descarga
    GW->>Svc: Revalida EECC + scope pangeaco:evidencias:read + vínculo (4412, itemplan)
    Svc->>S3: HeadObject(bucket, s3ObjectKey)
    alt Objeto no existe en S3
        S3-->>Svc: NoSuchKeyException
        Svc-->>UI: HTTP 404 Not Found (MSG-PAN-004)
    else Objeto disponible
        S3-->>Svc: 200 OK
        Svc->>S3: PresignGetObject (TTL 300s, Content-Disposition attachment)
        S3-->>Svc: Pre-signed URL
        Svc-->>UI: HTTP 200 OK (downloadUrl + MSG-PAN-007)
        UI-->>Usuario: Notifica MSG-PAN-007 y descarga directa desde S3 (TLS 1.3)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad (`CoE Seguridad.md` / `Lineamiento DevSecOps.md`):** Acceso a S3 exclusivo vía **IRSA** con mínimos privilegios (`s3:GetObject`, `s3:HeadObject`), **Block Public Access** + **SSE-S3**, Pre-signed GET URLs efímeras (TTL 300 s), verificación anti-IDOR `(documentoId/expedienteId, itemplan)` + `RN-GLO-002`, sanitización de `Content-Disposition` y rol Aurora exclusivo `SELECT`.
* **Gobierno de API (`Gobierno API.md`):** Subrecursos RESTful cohesivos por etapa (`/licencias`, `/comprobantes`, `/bitacora-situaciones`, `/cierre-partidas`, `/documentos/{tipo}/{id}/descarga`), JSON `camelCase`, ISO-8601 UTC y reutilización de `HU-PAN-010`.
* **CoE FinOps / Arquitectura (`CoE FinOps.md` / `CoE Arquitectura.md`):** Carga diferida (lazy fetch) por pestaña reduce consultas redundantes en Aurora Read Replica; descarga directa navegador $\leftrightarrow$ S3 evita consumo de CPU/RAM/egress en pods EKS.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Trazas OpenTelemetry cubriendo Aurora y AWS SDK S3, propagación `X-Correlation-Id` y patrón `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 por pestaña, descarga unificada S3 Pre-signed URL (TTL 300 s + `HeadObject`), DDL e índices y mensajes `MSG-PAN-016`, `MSG-PAN-017`, `MSG-PAN-018`, `MSG-PAN-004`, `MSG-PAN-007`, `MSG-ERR-001` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + LocalStack S3) validando las 4 pestañas, comprobantes, bitácora, descargas exitosas, `NoSuchKeyException` (`MSG-PAN-004`), estados vacíos y prevención IDOR EECC con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP` para Aurora + S3) y latencia $p95 < 300\text{ ms}$.
