---
id: HU-PAN-002
title: "Especificación Técnica (SDD): Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-002 -- Especificación Técnica (SDD): Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura + AWS S3 Pre-signed URLs)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica detalla los contratos REST OpenAPI 3.0.3, la lógica de agregación del acumulador económico dinámico (`RN-PAN-002`), la paginación interna de 10 registros por página en Aurora PostgreSQL Read Replica y la generación segura de URLs prefirmadas de Amazon S3 para la descarga unitaria de evidencias de campo en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Desglose Jerárquico Paginado (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas`):**
   - Verificar existencia de la Obra Madre y validar segregación multitenant (`RN-GLO-002`) antes de retornar datos.
   - Retornar los Itemplans Hijos paginados (`page=0`, `size=10` por defecto, máximo `50`) ordenados por `fecha_registro DESC`.
   - Ejecutar una consulta de agregación global sobre **todas** las hijas de la Obra Madre (independiente de la página solicitada) para resolver el acumulador dinámico `RN-PAN-002`:
     * Si `count(estado == 'TERMINADO') > 0` $\rightarrow$ `montoTotal = SUM(monto_final WHERE TERMINADO)`, `tipoAcumulador = "TERMINADOS"`, `leyenda = "Sumatoria de terminados"`.
     * Sino, si `totalHijas > 0 && count(estado == 'CERTIFICADO') == totalHijas` $\rightarrow$ `montoTotal = SUM(monto_final WHERE CERTIFICADO)`, `tipoAcumulador = "CERTIFICADOS"`, `leyenda = "Sumatoria de certificados"`.
     * Sino $\rightarrow$ `montoTotal = 0.00`, `tipoAcumulador = "NINGUNO"`, `leyenda = "Sumatoria de terminados"`.
2. **Listado de Evidencias de Campo (`GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias`):**
   - Validar pertenencia del Itemplan Hijo a una Obra Madre autorizada para el tenant del usuario (`RN-GLO-002`).
   - Retornar la lista de evidencias con metadatos de auditoría (correlativo, fechas de registro/actualización, usuario cargador, usuario validador y fecha de validación). Si no existen registros, retornar lista vacía con `noticeCode = "MSG-PAN-014"`.
3. **Descarga Unitaria Segura vía Amazon S3 (`GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga`):**
   - Validar permisos RBAC/EECC y existencia del metadato en base de datos.
   - Ejecutar verificación `HeadObject` en Amazon S3 (`S3Client`); si el objeto no existe (`NoSuchKeyException`), responder `HTTP 404 Not Found` con `MSG-PAN-004`.
   - Emitir una `Pre-signed GET URL` mediante `S3Presigner` con expiración de **300 segundos (5 minutos)** y cabecera `ResponseContentDisposition: attachment; filename="<nombreOriginal>"`.

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC, timeout 10s (`MSG-PAN-005`), `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, Spring Cloud AWS v3 (`software.amazon.awssdk:s3`). |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x Reader Endpoint (`@Transactional(readOnly = true)`, rol `SELECT`). |
| **Almacenamiento de Objetos** | Bucket `telecom-pangeaco-evidencias-<env>-us-east-1` | Amazon S3 con **Block Public Access**, cifrado **SSE-S3**, acceso vía IAM Role for Service Accounts (IRSA) con permisos estrictos `s3:GetObject` y `s3:HeadObject` (sin `PutObject`/`DeleteObject`). |
| **Frontend Microfrontend** | Angular 17+ (Modales anidados Standalone) | `ModalItemplansHijasComponent` (paginación 10/pág.) + `ModalEvidenciasHijaComponent` (descarga unitaria). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Métricas de latencia de `HeadObject`/presigning y tasa de 404 S3 (`MSG-PAN-004`). |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud (Spring Boot Actuator)
* `GET /actuator/health/readiness` — Incluye `DataSourceHealthIndicator` (Aurora Read Replica) y `S3BucketHealthIndicator` (verificación liviana de permisos IAM hacia el bucket de evidencias).

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT expirado o ausente | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario `ROLE_EECC` intenta consultar Obra Madre o Hija de otra contrata | `MSG-ERR-001` | Validación previa de `id_empresa_colab` en capa Service + log de auditoría de seguridad. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`page < 0`, `size > 50`, formato de `itemplanMadre` vacío) | Error de validación | `@Validated` rechaza la petición antes de acceder a Aurora o S3. |
| **`PAN-IPM-404`** | `404` | Obra Madre o Itemplan Hijo inexistente en repositorio | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta estructurada 404. |
| **`PAN-S3-404`** | `404` | Objeto de evidencia ausente en Amazon S3 (`NoSuchKeyException`) | `MSG-PAN-004` | Frontend despliega alerta contextual sin cerrar ni romper el visor secundario. |
| **`PAN-TIMEOUT-504`** | `504` | Exceso de tiempo en consulta BD o S3 (> 9s/10s) | `MSG-PAN-005` | `statement_timeout = 9000ms` y timeout SDK AWS S3 en `5000ms`. |
| **`PAN-INT-500`** | `500` | Error no controlado al firmar URL o consultar BD | Error interno controlado | Registro completo con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado para EECC sobre Obra Madre M-EXT-24-12-001.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-004: Objeto S3 no encontrado para evidenciaId=8821 (key=evidencias/2024/12/24-5521390639/acta_campo.pdf).`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera agotado al consultar Itemplans Hijas de M-EXT-24-10-002.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Fallo inesperado al generar URL prefirmada S3.`

### 4.2 Orquestación Técnica Detallada
1. **Consulta de Hijas y Acumulador (`ObraHijaQueryService`):**
   - Busca la Obra Madre por `itemplanMadre`. Si no existe $\rightarrow$ `404`.
   - Evalúa `RN-GLO-002`: si el usuario es `ROLE_EECC` y `obraMadre.idEmpresaColab != jwt.empresaColabId` $\rightarrow$ `403 (MSG-ERR-001)`.
   - Ejecuta en paralelo (Virtual Threads / `@Transactional(readOnly = true)`) o en secuencia rápida:
     a) Consulta paginada de hijas (`page=0`, `size=10`).
     b) Consulta agregada SQL (`SUM` condicional por estado y conteo total de hijas) para calcular el acumulador dinámico `RN-PAN-002`.
   - Si `totalElements == 0`, retorna `HTTP 200 OK` con `content: []`, `acumulador.montoTotal = 0.00` y `metadata.noticeCode = "MSG-PAN-002"`.
2. **Consulta y Descarga Unitaria de Evidencias (`EvidenciaQueryService`):**
   - Resuelve el `itemplan` hijo con `JOIN` hacia `itemplan_madre` para verificar `id_empresa_colab` (`RN-GLO-002`).
   - En listado: retorna las evidencias ordenadas por `fecha_registro ASC` asignando correlativo secuencial (`1..N`). Si no hay registros, adjunta `noticeCode = "MSG-PAN-014"`.
   - En descarga unitaria: sanitiza el `nombre_archivo` contra header injection, invoca `s3Client.headObject(...)` y si existe, usa `s3Presigner.presignGetObject(...)` con TTL 300 s, devolviendo la URL temporal y metadatos de expiración para que Angular dispare la descarga directa desde S3 sin saturar el ancho de banda del microservicio.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` | `pangeaco:obras-madre:read` | Retorna hijas paginadas (default 10/pág.) y el acumulador dinámico global (`RN-PAN-002`). |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/evidencias` | `pangeaco:evidencias:read` | Retorna tabla de auditoría de evidencias del Itemplan Hijo. |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga` | `pangeaco:evidencias:read` | Genera URL prefirmada S3 (TTL 300s) para descarga unitaria de evidencia. |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Default | Validación |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `/hijas` | `itemplanMadre` | Path | `string` | **Sí** | — | `@NotBlank @Size(max=30)` |
| `/hijas` | `page` | Query | `integer` | No | `0` | `@Min(0)` |
| `/hijas` | `size` | Query | `integer` | No | `10` | `@Min(1) @Max(50)` (Default UI: `10`) |
| `/evidencias` | `itemplan` | Path | `string` | **Sí** | — | `@NotBlank @Size(max=20)` |
| `/descarga` | `evidenciaId` | Path | `long` | **Sí** | — | `@Positive` |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de `/hijas`

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplanMadre` | `string` | `"M-EXT-24-12-001"` | Código de Obra Madre consultada (cabecera modal). |
| `content[].itemplan` | `string` | `"24-5521390639"` | Código único de la obra hija. |
| `content[].fechaRegistro` | `string` | `"2024-12-11T15:47:44Z"` | Fecha/hora de creación ISO-8601 UTC. |
| `content[].estadoPlan` | `string` | `"CERTIFICADO"` | Estado operativo de la obra hija. |
| `content[].cantidadFinal` | `number` | `8.00` | Cantidad/metrado ejecutado (2 decimales). |
| `content[].precioUnitario` | `number` | `43.41` | Tarifa unitaria contractual (2 decimales). |
| `content[].montoFinal` | `number` | `347.28` | Importe calculado (`cantidadFinal * precioUnitario`). |
| `content[].tieneEvidencia` | `boolean` | `true` | Indica si registra evidencias para consulta. |
| `acumulador.montoTotal` | `number` | `5686.71` | Sumatoria dinámica global sobre todas las hijas (`RN-PAN-002`). |
| `acumulador.moneda` | `string` | `"PEN"` | Moneda oficial (`S/.`). |
| `acumulador.tipoAcumulador` | `string` | `"CERTIFICADOS"` | Valores: `"TERMINADOS"`, `"CERTIFICADOS"`, `"NINGUNO"`. |
| `acumulador.leyenda` | `string` | `"Sumatoria de certificados"` | Microtexto oficial a renderizar junto al total. |
| `page` | `object` | `{number:0, size:10, totalElements:5, totalPages:1}` | Metadatos de paginación interna. |

### 6.2 Respuesta de `/evidencias` y `/descarga`

| Endpoint | Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `/evidencias` | `items[].correlativo` | `integer` | `1` | Número secuencial de fila (`#`). |
| `/evidencias` | `items[].evidenciaId` | `long` | `8821` | ID interno para solicitar descarga unitaria. |
| `/evidencias` | `items[].nombreArchivo` | `string` | `"evidencia_campo_01.pdf"` | Nombre original del archivo. |
| `/evidencias` | `items[].fechaRegistro` | `string` | `"2024-12-12T10:15:00Z"` | Fecha/hora de carga. |
| `/evidencias` | `items[].fechaActualizacion` | `string` | `"2024-12-12T11:00:00Z"` | Fecha/hora de última actualización. |
| `/evidencias` | `items[].usuarioRegistro` | `string` | `"JORGE VASQUEZ"` | Usuario que cargó el archivo. |
| `/evidencias` | `items[].usuarioValidado` | `string` | `"FERNANDO LOZADA"` | Supervisor validador (o `null`). |
| `/evidencias` | `items[].fechaValidado` | `string` | `"2024-12-13T09:30:00Z"` | Marca temporal de validación (o `null`). |
| `/descarga` | `downloadUrl` | `string` | `"https://telecom-pangeaco-evidencias...&X-Amz-Expires=300"` | Pre-signed URL S3 de un solo propósito (TTL 300s). |
| `/descarga` | `expiresInSeconds` | `integer` | `300` | Vigencia del enlace temporal. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Hijas con Acumulador Dinámico `CERTIFICADOS` (`HTTP 200 OK`)

```json
{
  "itemplanMadre": "M-EXT-24-12-001",
  "content": [
    {
      "itemplan": "24-5521390639",
      "fechaRegistro": "2024-12-11T15:47:44Z",
      "estadoPlan": "CERTIFICADO",
      "cantidadFinal": 8.00,
      "precioUnitario": 43.41,
      "montoFinal": 347.28,
      "tieneEvidencia": true
    },
    {
      "itemplan": "24-5561791023",
      "fechaRegistro": "2024-12-11T15:48:10Z",
      "estadoPlan": "CERTIFICADO",
      "cantidadFinal": 66.00,
      "precioUnitario": 43.41,
      "montoFinal": 2865.06,
      "tieneEvidencia": true
    }
  ],
  "acumulador": {
    "montoTotal": 5686.71,
    "moneda": "PEN",
    "tipoAcumulador": "CERTIFICADOS",
    "leyenda": "Sumatoria de certificados"
  },
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 5,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Obra Madre sin Hijas (`HTTP 200 OK` — `MSG-PAN-002`)

```json
{
  "itemplanMadre": "M-EXT-24-12-099",
  "content": [],
  "acumulador": {
    "montoTotal": 0.00,
    "moneda": "PEN",
    "tipoAcumulador": "NINGUNO",
    "leyenda": "Sumatoria de terminados"
  },
  "page": { "number": 0, "size": 10, "totalElements": 0, "totalPages": 0 },
  "metadata": {
    "noticeCode": "MSG-PAN-002",
    "noticeMessage": "La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."
  }
}
```

### 7.3 Descarga Unitaria de Evidencia (`HTTP 200 OK`)

```json
{
  "evidenciaId": 8821,
  "itemplan": "24-5521390639",
  "nombreArchivo": "evidencia_fotografica_24-5521390639.pdf",
  "contentType": "application/pdf",
  "downloadUrl": "https://telecom-pangeaco-evidencias-prod.s3.us-east-1.amazonaws.com/evidencias/2024/12/24-5521390639/evidencia_fotografica.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Expires=300&X-Amz-Signature=...",
  "expiresInSeconds": 300
}
```

### 7.4 Evidencia No Disponible en S3 (`HTTP 404 Not Found` — `MSG-PAN-004`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-004",
  "message": "El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud.",
  "correlationId": "e5f6a7b8-c9d0-1234-efab-345678901234",
  "path": "/api/v1/pangeaco/itemplans/24-5521390639/evidencias/8821/descarga"
}
```

### 7.5 Validación Inválida (`HTTP 400 Bad Request`) / Acceso Denegado (`HTTP 403 Forbidden`) / Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente.",
  "correlationId": "f6a7b8c9-d0e1-2345-fabc-456789012345",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-12-001/hijas"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Desglose de Hijas + Acumulador** | Aurora PG Read Replica (`itemplan`, `estado_plan`) | REST JSON hacia Angular | `READ-ONLY` | Índice en `(itemplan_madre, fecha_registro DESC)` evita full scan. |
| **Metadatos de Evidencias** | Aurora PG Read Replica (`evidencia_itemplan`, `usuario`) | REST JSON hacia Angular | `READ-ONLY` | Orden cronológico ascendente con correlativo calculado. |
| **Descarga Unitaria de Archivo** | Amazon S3 (`telecom-pangeaco-evidencias-<env>`) | Navegador directo vía Pre-signed GET URL | `READ-ONLY` | TTL 300s, `HeadObject` previo, cero proxy de binarios en JVM. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación pura de lectura (`RN-PAN-005`); no publica eventos de dominio. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.itemplan (
    itemplan              VARCHAR(20) PRIMARY KEY,
    itemplan_madre        VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    id_estado_plan        INTEGER NOT NULL REFERENCES pangeaco.estado_plan(id_estado_plan),
    cantidad_final        NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    precio_unitario       NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    monto_final           NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_registro        TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.evidencia_itemplan (
    id_evidencia          BIGINT PRIMARY KEY,
    itemplan              VARCHAR(20) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    nombre_archivo        VARCHAR(255) NOT NULL,
    s3_object_key         VARCHAR(600) NOT NULL,
    content_type          VARCHAR(100),
    fecha_registro        TIMESTAMPTZ NOT NULL,
    fecha_actualizacion   TIMESTAMPTZ,
    usuario_registro      VARCHAR(150) NOT NULL,
    usuario_validado      VARCHAR(150),
    fecha_validado        TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_itemplan_madre_fecha
    ON pangeaco.itemplan (itemplan_madre, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_evidencia_itemplan_fecha
    ON pangeaco.evidencia_itemplan (itemplan, fecha_registro ASC);
```

### 9.2 Query SQL de Agregación para Acumulador Dinámico (`RN-PAN-002`)

```sql
SELECT
    COUNT(*) AS total_hijas,
    COUNT(*) FILTER (WHERE ep.descripcion = 'TERMINADO') AS count_terminados,
    COALESCE(SUM(i.monto_final) FILTER (WHERE ep.descripcion = 'TERMINADO'), 0.00) AS suma_terminados,
    COUNT(*) FILTER (WHERE ep.descripcion = 'CERTIFICADO') AS count_certificados,
    COALESCE(SUM(i.monto_final) FILTER (WHERE ep.descripcion = 'CERTIFICADO'), 0.00) AS suma_certificados
FROM pangeaco.itemplan i
JOIN pangeaco.estado_plan ep ON ep.id_estado_plan = i.id_estado_plan
WHERE i.itemplan_madre = :itemplanMadre;
```

### 9.3 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa (RN-PAN-001)"
    ESTADO_PLAN ||--o{ ITEMPLAN : "clasifica"
    ITEMPLAN ||--o{ EVIDENCIA_ITEMPLAN : "sustenta"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
        varchar nombre_obra
    }
    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        int id_estado_plan FK
        numeric cantidad_final
        numeric precio_unitario
        numeric monto_final
        timestamptz fecha_registro
    }
    ESTADO_PLAN {
        int id_estado_plan PK
        varchar descripcion
    }
    EVIDENCIA_ITEMPLAN {
        bigint id_evidencia PK
        varchar itemplan FK
        varchar nombre_archivo
        varchar s3_object_key
        timestamptz fecha_registro
        varchar usuario_registro
        varchar usuario_validado
        timestamptz fecha_validado
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Auditor)
    participant UI as Angular 17+ (Modales Hijas y Evidencias)
    participant GW as AWS API Gateway
    participant Svc as ObraHijaQueryService / EvidenciaQueryService
    participant DB as Aurora PG (Read Replica)
    participant S3 as Amazon S3 (Bucket Privado)

    Note over Usuario, DB: 1. Apertura del Modal de Itemplans Hijas (Paginado 10/pág. + Acumulador)
    Usuario->>UI: Clic en botón Ver Itemplans Hijas de M-EXT-24-12-001
    UI->>GW: GET /api/v1/pangeaco/obras-madre/M-EXT-24-12-001/hijas?page=0&size=10
    GW->>Svc: JWT validado (roles, empresaColabId)
    Svc->>DB: Valida Obra Madre y pertenencia EECC (RN-GLO-002)
    alt EECC no autorizada
        Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        Svc->>DB: SELECT paginado (LIMIT 10) + Query agregada acumulador RN-PAN-002
        DB-->>Svc: Hijas + Totales (5 de 5 CERTIFICADO = 5686.71)
        Svc-->>UI: HTTP 200 OK (leyenda: "Sumatoria de certificados")
        UI-->>Usuario: Renderiza modal ITEMPLANS HIJAS (10/pág.) y total dinámico
    end

    Note over Usuario, S3: 2. Visor Secundario y Descarga Unitaria desde S3
    Usuario->>UI: Clic en botón Evidencia de hija 24-5521390639
    UI->>GW: GET /api/v1/pangeaco/itemplans/24-5521390639/evidencias
    GW->>Svc: Consulta metadatos de evidencias (valida RN-GLO-002)
    Svc->>DB: SELECT * FROM evidencia_itemplan WHERE itemplan = '24-5521390639'
    DB-->>Svc: Lista de evidencias
    Svc-->>UI: HTTP 200 OK
    UI-->>Usuario: Despliega modal secundario Evidencia

    Usuario->>UI: Clic en Descarga unitaria (evidenciaId=8821)
    UI->>GW: GET /api/v1/pangeaco/itemplans/24-5521390639/evidencias/8821/descarga
    GW->>Svc: Solicita enlace seguro
    Svc->>S3: HeadObject(bucket, s3ObjectKey)
    alt Archivo no existe en S3
        S3-->>Svc: NoSuchKeyException
        Svc-->>UI: HTTP 404 Not Found (MSG-PAN-004)
        UI-->>Usuario: Muestra alerta MSG-PAN-004 sin cerrar el modal
    else Archivo disponible
        S3-->>Svc: 200 OK (Metadata)
        Svc->>S3: PresignGetObject (TTL 300s, Content-Disposition attachment)
        S3-->>Svc: Pre-signed URL
        Svc-->>UI: HTTP 200 OK + downloadUrl
        UI->>S3: Descarga directa HTTPS TLS 1.3 del archivo individual
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE
* **CoE Seguridad (`CoE Seguridad` / `DevSecOps`):** Acceso a S3 estrictamente vía IRSA con permisos `s3:GetObject` y `s3:HeadObject` únicamente; prohibido credenciales estáticas AWS; Pre-signed URLs con TTL corto (300s) emitidas solo tras validar `RN-GLO-002`; sanitización de nombres de archivo en `Content-Disposition`.
* **Gobierno de API:** Subrecursos REST jerárquicos (`/obras-madre/{itemplanMadre}/hijas`, `/itemplans/{itemplan}/evidencias`), respuestas `camelCase` y contrato OpenAPI 3.0.3.
* **CoE Observabilidad:** Trazas OpenTelemetry cubriendo Aurora y llamadas AWS SDK S3, logs estructurados `{Servicio}: code--> {code}:message->{message}`, `X-Correlation-Id`.
* **CoE FinOps / Arquitectura:** Descarga directa cliente $\leftrightarrow$ S3 mediante Pre-signed URL elimina transferencia redundante de archivos pesados a través de los pods EKS.

### 11.2 Checklist DoR / DoD Técnico
- [x] Query agregada del acumulador dinámico (`RN-PAN-002`), paginación 10/pág. y arquitectura S3 Pre-signed URL definidos.
- [ ] Pruebas unitarias cubriendo las 4 ramas del acumulador dinámico (terminados, 100% certificados, mixto, 0 hijas) con cobertura $\ge 85\%$.
- [ ] Pruebas de integración con LocalStack/S3 verificando descarga exitosa y manejo de `NoSuchKeyException` (`MSG-PAN-004`).
- [ ] SonarQube Quality Gate Passed y despliegue en Staging verificado.
