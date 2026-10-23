---
id: HU-SIT-014
title: "Especificación Técnica: Motor Transaccional y Asistente Base de Importación Masiva Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-014 -- Especificación Técnica: Motor Transaccional y Asistente Base de Importación Masiva Celdas

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-23  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica formaliza la arquitectura backend y frontend para la ingestión, validación en memoria y persistencia parcial atómica del Asistente de Carga Masiva de Celdas Móviles dentro del microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Pipeline de Ingesta Multipart y Validación Estructural (`RN-SIT-092`):** Validar en el endpoint de subida que el archivo no supere 10 MB, posea codificación UTF-8, delimitación estándar por comas (CSV) y contenga la fila de encabezados requerida según el catálogo de la operación elegida.
2. **Motor de Validación Transaccional en Memoria (Paso 2, `RN-SIT-095`):** Parsear el archivo utilizando streaming con Commons CSV / FastCSV, evaluando cada registro contra las reglas de integridad referencial (`RN-SIT-094`), rangos numéricos y longitudes (`RN-SIT-096`) y dependencias tecnológicas (`RN-SIT-097`) sin modificar el estado persistente de la base de datos.
3. **Autocálculo de Derivados de Radiofrecuencia (`RN-SIT-098`, `RN-SIT-100`):** Computar en memoria los valores de PIRE ($\text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$), ganancia y apertura de haz de antena para enriquecer la previsualización del usuario y preparar la persistencia.
4. **Persistencia Parcial Atómica con Tolerancia a Fallos (Paso 3, `RN-SIT-095`):** Al recibir la confirmación de ejecución del lote, filtrar exclusivamente las filas con estado `OK`, insertando o actualizando las entidades de celdas mediante JDBC Batching (`batch_size = 100`) bajo una transacción única aislada (`@Transactional`), garantizando que las filas con `ERROR` sean omitidas sin abortar el lote.
5. **Auditoría y Metadato de Origen (`RN-SIT-099`):** Grabar en cada entidad afectada el atributo inmutable `origen = "carga masiva"` junto con identificador de usuario y timestamp UTC.
6. **Integración Event-Driven (Apache Kafka MSK):** Publicar eventos de negocio en el tópico `telecom.sites.cellinventory.batch.processed.v1` tras la consolidación exitosa del lote.
7. **Streaming de Reportes de Rechazos:** Proveer endpoint para la descarga en streaming del archivo CSV con el detalle de errores observados por fila.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Protocolo HTTP/2, TLS 1.3, validación de JWT OAuth2 con Cognito/Keycloak, timeout de carga multipart 120s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, perfil `cloud-aws`, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para persistencia de lotes y celdas. |
| **Almacenamiento de Objetos** | Amazon S3 | Bucket `s3://telecom-sites-inventory-batches/cells/` con cifrado SSE-KMS y retención de 30 días para archivos de lote. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Monitoreo y Métricas** | AWS CloudWatch & Prometheus | `/actuator/prometheus` y `/actuator/health` con probes de Kubernetes/ECS para liveness y readiness. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`BATCH-FILE-MAX-SIZE`** | Archivo CSV supera los 10,485,760 bytes | Rechazo inmediato HTTP 400 Bad Request | Validación en filtro multipart de Spring Boot (`MaxUploadSizeExceededException`) emitiendo `MSG-SIT-ERR-073`. |
| **`BATCH-HEADER-INVALID`** | CSV carece de cabeceras oficiales | Rechazo inmediato HTTP 400 Bad Request | Validación léxica previa al parseo emitiendo `MSG-SIT-ERR-074`. |
| **`BATCH-RBAC-FORBIDDEN`** | Token carece de scope `sites:cells:batch:write` | Rechazo inmediato HTTP 403 Forbidden | Interceptor Spring Security con mensaje `MSG-SIT-ERR-069`. |
| **`BATCH-S3-UNAVAILABLE`** | Fallo de conexión o timeout hacia S3 | Reintento automático con Backoff Exponencial | Resilience4j Retry (3 intentos, factor 2x). Si agota reintentos, almacena temporalmente en volumen ephemeral ECS. |
| **`BATCH-KAFKA-TIMEOUT`** | MSK no responde al emitir evento de lote | Degradación no bloqueante | Publicación asíncrona mediante KafkaTemplate con callback de error en Dead Letter Queue (DLQ) sin abortar la transacción en base de datos. |
| **`BATCH-DB-LOCK-TIMEOUT`** | Bloqueo por concurrencia sobre celdas existentes | Reintento transaccional | Timeout de transacción de 30s y reintentos optimistas con `@Retryable(PessimisticLockingFailureException.class)`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Ante fallos en la orquestación del microservicio, se implementa el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-073: El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-074: El formato es inválido o carece de fila de encabezados. Asegúrese de cargar un CSV separado por comas.`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-069: No cuenta con permisos suficientes para acceder al inventario de celdas.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-077: El identificador base (Código Único / Código de Celda) no existe en la base de datos.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-095: Ocurrió un fallo transaccional durante la consolidación parcial del lote masivo.`

### 4.2 Orquestación Paso 1: Ingesta y Validación Estructural
1. El cliente envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y el parámetro `tipoOperacion`.
2. El filtro de seguridad extrae el token JWT y valida que el usuario posea los scopes correspondientes para el `tipoOperacion` solicitado (`RN-SIT-093`).
3. El controlador delega a `CellBatchValidationService`, el cual valida tamaño $< 10\text{ MB}$ y analiza la primera línea del flujo de bytes para contrastar las cabeceras contra el diccionario de columnas de la operación seleccionada (`RN-SIT-092`).
4. Si las cabeceras no coinciden, se aborta la ejecución con HTTP 400 y código `MSG-SIT-ERR-074`.

### 4.3 Orquestación Paso 2: Evaluación en Memoria y Enriquecimiento de Derivados
1. Se genera un identificador único de lote en formato UUID (`batchId`).
2. Se procesa el stream del archivo utilizando `CommonsCSVParser` con buffer de 8 KB.
3. Para cada fila:
   - Se valida la existencia del identificador raíz en cache L2 / base de datos (`codigo_unico` para altas; `codigo_celda` para ediciones/bajas) (`RN-SIT-094`).
   - Se validan rangos y tipos numéricos (`RN-SIT-096`).
   - Se aplican las reglas condicionales de tecnología (LTE exige `sectorLogico` y `eutran`; UMTS exige `portadora`) (`RN-SIT-097`).
   - Si la fila cumple todas las reglas, se invoca `RfCalculationService` para calcular `pire = potencia + ganancia - perdidaConector`, asignando estado `OK`.
   - Si la fila presenta alguna inconsistencia, se asigna estado `ERROR` junto con el detalle de la columna observada y el mensaje específico del catálogo (`MSG-SIT-ERR-075` a `084`).
4. Se almacena el resumen temporal del lote en la tabla `lotes_carga_masiva` y el desglose de filas en `detalle_lote_celdas` (o Redis con TTL de 2 horas) para permitir su confirmación posterior.
5. Se retorna el DTO de respuesta con la lista de filas previsualizadas y contadores globales (`totalRecords`, `okCount`, `errorCount`).

### 4.4 Orquestación Paso 3: Confirmación y Persistencia Parcial Atómica
1. El cliente invoca `POST /api/v1/celdas/importacion/ejecutar` enviando el `batchId`.
2. `CellBatchExecutionService` recupera el lote y verifica que su estado sea `VALIDADO`.
3. Se abre una transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)`.
4. Se filtran estrictamente los registros con estado `OK`:
   - Para altas: Se genera el identificador correlativo de celda (`C00000000X` según `RN-SIT-222`), se inicializa en estado `"En servicio"` (`RN-SIT-223`), se asigna `origen = "carga masiva"` (`RN-SIT-099`) y se ejecuta `batchInsert`.
   - Para ediciones: Se actualizan los atributos específicos manteniendo los valores no modificados y registrando `origen = "carga masiva"`.
5. Los registros con estado `ERROR` permanecen en la tabla de detalle como registros omitidos, marcando su condición como `OMITIDO_POR_ERROR`.
6. Se actualiza el registro maestro del lote a estado `PROCESADO_PARCIAL` (o `PROCESADO_COMPLETO` si no hubo errores).
7. Se emite de manera asíncrona el evento Kafka `CellInventoryBatchProcessedEvent`.
8. Se retorna el resumen final de ejecución con status HTTP 200.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `POST /api/v1/celdas/importacion/validar`
* **Descripción:** Carga el archivo CSV en memoria, realiza la validación sintáctica y de reglas de negocio, y devuelve la grilla de previsualización sin persistir en BD.
* **Content-Type:** `multipart/form-data`
* **Parámetros:**

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Descripción / Formato |
| :--- | :--- | :--- | :---: | :--- |
| **`file`** | `MultipartFile` | `FormData` | **Sí** | Archivo CSV con cabeceras requeridas, codificación UTF-8, máximo 10 MB. |
| **`tipoOperacion`** | `String` | `FormData` | **Sí** | Código de operación (ej: `CREAR_CELDAS`, `EDITAR_SECTORES`, `EDITAR_TILTS`, `ELIMINAR_CELDAS`). |

### 5.2 `POST /api/v1/celdas/importacion/ejecutar`
* **Descripción:** Confirma la ejecución del lote previamente validado, persistiendo de forma atómica únicamente los registros en estado `OK`.
* **Content-Type:** `application/json`
* **Body:**

| Campo | Tipo | ¿Obligatorio? | Descripción |
| :--- | :--- | :---: | :--- |
| **`batchId`** | `UUID` | **Sí** | Identificador único del lote generado durante la fase de validación en memoria. |

### 5.3 `GET /api/v1/celdas/importacion/plantillas/{tipoOperacion}`
* **Descripción:** Descarga el archivo CSV base formateado con las cabeceras oficiales para la operación solicitada.
* **Parámetros de Ruta:** `tipoOperacion` (`String`, obligatorio).
* **Respuesta:** `Content-Type: text/csv; charset=UTF-8`.

### 5.4 `GET /api/v1/celdas/importacion/errores/{batchId}`
* **Descripción:** Genera la descarga en streaming del reporte CSV con las filas observadas del lote y sus motivos de rechazo.
* **Parámetros de Ruta:** `batchId` (`UUID`, obligatorio).
* **Respuesta:** `Content-Type: text/csv; charset=UTF-8`.

---

## 6. Matriz de Parámetros de Salida (Response)

### DTO: `CellBatchValidationResponseDto` (Salida de `/validar`)

| Atributo | Tipo Java | Formato JSON | Descripción |
| :--- | :--- | :--- | :--- |
| **`batchId`** | `UUID` | `String (UUID)` | Identificador unívoco del lote de importación. |
| **`tipoOperacion`** | `String` | `String` | Operación masiva ejecutada. |
| **`totalRegistros`** | `Integer` | `Number` | Cantidad total de filas leídas del archivo. |
| **`registrosOk`** | `Integer` | `Number` | Cantidad de filas válidas listas para persistencia. |
| **`registrosError`** | `Integer` | `Number` | Cantidad de filas observadas que serán omitidas. |
| **`filasPrevisualizacion`** | `List<CellBatchRowDto>` | `Array` | Lista de registros evaluados para la grilla de verificación. |

### DTO: `CellBatchRowDto` (Elemento de previsualización)

| Atributo | Tipo Java | Formato JSON | Descripción |
| :--- | :--- | :--- | :--- |
| **`numeroFila`** | `Integer` | `Number` | Número de fila ordinal dentro del archivo CSV. |
| **`estadoVerificacion`** | `String` | `String` | Estado de la fila: `"OK"` o `"ERROR"`. |
| **`identificadorBase`** | `String` | `String` | `codigo_unico` o `codigo_celda` informado. |
| **`detalleError`** | `String` | `String` | Mensaje descriptivo del error en caso de fallo (nulo si es OK). |
| **`columnaError`** | `String` | `String` | Nombre de la columna que originó el rechazo. |
| **`pireCalculado`** | `BigDecimal` | `Number` | Potencia Efectiva Irradiada deducida automáticamente. |
| **`gananciaAntena`** | `BigDecimal` | `Number` | Ganancia deducida del modelo de antena. |
| **`datosFila`** | `Map<String, String>` | `Object` | Mapa llave-valor con el contenido de las columnas de la fila. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Respuesta Exitosa de Validación (HTTP 200 OK - `/validar`)
```json
{
  "batchId": "a7b3c8e2-9d41-4e7a-8b12-98e5f2a1b3c4",
  "tipoOperacion": "CREAR_CELDAS",
  "totalRegistros": 3,
  "registrosOk": 2,
  "registrosError": 1,
  "filasPrevisualizacion": [
    {
      "numeroFila": 1,
      "estadoVerificacion": "OK",
      "identificadorBase": "LI07185",
      "detalleError": null,
      "columnaError": null,
      "pireCalculado": 58.50,
      "gananciaAntena": 17.50,
      "datosFila": {
        "codigoUnico": "LI07185",
        "tecnologia": "LTE",
        "bandaFrecuencia": "700",
        "sectorFisico": "1",
        "sectorLogico": "1",
        "potencia": "43.00",
        "perdidaConector": "2.00"
      }
    },
    {
      "numeroFila": 2,
      "estadoVerificacion": "ERROR",
      "identificadorBase": "LI99999",
      "detalleError": "MSG-SIT-ERR-077: El identificador base (Código Único / Código de Celda) no existe en la base de datos.",
      "columnaError": "codigoUnico",
      "pireCalculado": null,
      "gananciaAntena": null,
      "datosFila": {
        "codigoUnico": "LI99999",
        "tecnologia": "LTE",
        "bandaFrecuencia": "700",
        "sectorFisico": "2"
      }
    },
    {
      "numeroFila": 3,
      "estadoVerificacion": "OK",
      "identificadorBase": "LI07185",
      "detalleError": null,
      "columnaError": null,
      "pireCalculado": 60.00,
      "gananciaAntena": 18.00,
      "datosFila": {
        "codigoUnico": "LI07185",
        "tecnologia": "UMTS",
        "bandaFrecuencia": "850",
        "sectorFisico": "1",
        "portadora": "10562",
        "potencia": "44.00",
        "perdidaConector": "2.00"
      }
    }
  ]
}
```

### 7.2 Request de Ejecución de Lote (`POST /ejecutar`)
```json
{
  "batchId": "a7b3c8e2-9d41-4e7a-8b12-98e5f2a1b3c4"
}
```

### 7.3 Respuesta Exitosa de Ejecución (HTTP 200 OK - `/ejecutar`)
```json
{
  "batchId": "a7b3c8e2-9d41-4e7a-8b12-98e5f2a1b3c4",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 3,
  "registrosExitosos": 2,
  "registrosOmitidos": 1,
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/a7b3c8e2-9d41-4e7a-8b12-98e5f2a1b3c4",
  "ejecutadoPor": "ivan.araujo@telecom.com",
  "fechaEjecucion": "2026-10-22T19:15:30Z"
}
```

### 7.4 Respuesta de Error Estructural (HTTP 400 Bad Request)
```json
{
  "codigoError": "MSG-SIT-ERR-073",
  "mensaje": "El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto.",
  "timestamp": "2026-10-22T19:10:00Z",
  "traza": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-073: El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto."
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

Al consumar la persistencia de un lote en el Paso 3, el servicio publica el evento de auditoría en Apache Kafka MSK.

### Configuración del Productor Kafka
* **Tópico:** `telecom.sites.cellinventory.batch.processed.v1`
* **Partición Clave (Key):** `batchId` (UUID en formato String).
* **Garantía de Entrega:** `acks = all`, `enable.idempotence = true`, retención de 7 días.

### Esquema del Evento (Avro / JSON Schema)
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "CellInventoryBatchProcessedEvent",
  "type": "object",
  "properties": {
    "eventId": { "type": "string", "format": "uuid" },
    "batchId": { "type": "string", "format": "uuid" },
    "operationType": { "type": "string" },
    "totalRecords": { "type": "integer" },
    "successRecords": { "type": "integer" },
    "failedRecords": { "type": "integer" },
    "executedBy": { "type": "string" },
    "origin": { "type": "string", "enum": ["carga masiva"] },
    "timestamp": { "type": "string", "format": "date-time" }
  },
  "required": ["eventId", "batchId", "operationType", "totalRecords", "successRecords", "failedRecords", "executedBy", "origin", "timestamp"]
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

El esquema de base de datos gestiona el ciclo de vida de los lotes y la persistencia de las celdas en PostgreSQL Aurora 16.

```sql
-- =============================================================================
-- TABLA: lotes_carga_masiva (Cabecera y control transaccional de lotes masivos)
-- =============================================================================
CREATE TABLE IF NOT EXISTS lotes_carga_masiva (
    id_lote UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tipo_operacion VARCHAR(64) NOT NULL,
    nombre_archivo_original VARCHAR(255) NOT NULL,
    peso_bytes BIGINT NOT NULL,
    total_registros INT NOT NULL DEFAULT 0,
    registros_ok INT NOT NULL DEFAULT 0,
    registros_error INT NOT NULL DEFAULT 0,
    estado_lote VARCHAR(32) NOT NULL DEFAULT 'VALIDADO', -- VALIDADO, PROCESADO_TOTAL, PROCESADO_PARCIAL, RECHAZADO
    usuario_creacion VARCHAR(128) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_ejecucion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT chk_estado_lote CHECK (estado_lote IN ('VALIDADO', 'PROCESADO_TOTAL', 'PROCESADO_PARCIAL', 'RECHAZADO'))
);

CREATE INDEX idx_lotes_usuario ON lotes_carga_masiva(usuario_creacion);
CREATE INDEX idx_lotes_fecha ON lotes_carga_masiva(fecha_creacion DESC);

-- =============================================================================
-- TABLA: detalle_lote_celdas (Filas del lote, estados de verificación y errores)
-- =============================================================================
CREATE TABLE IF NOT EXISTS detalle_lote_celdas (
    id_detalle BIGSERIAL PRIMARY KEY,
    id_lote UUID NOT NULL REFERENCES lotes_carga_masiva(id_lote) ON DELETE CASCADE,
    numero_fila INT NOT NULL,
    identificador_base VARCHAR(32) NOT NULL, -- codigo_unico o codigo_celda
    estado_verificacion VARCHAR(16) NOT NULL, -- OK, ERROR, OMITIDO_POR_ERROR, PERSISTIDO
    columna_error VARCHAR(64),
    codigo_mensaje_error VARCHAR(32),
    detalle_error TEXT,
    payload_fila JSONB NOT NULL,
    pire_calculado NUMERIC(6, 2),
    ganancia_antena NUMERIC(5, 2),
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_estado_verif CHECK (estado_verificacion IN ('OK', 'ERROR', 'OMITIDO_POR_ERROR', 'PERSISTIDO'))
);

CREATE INDEX idx_detalle_lote_estado ON detalle_lote_celdas(id_lote, estado_verificacion);
CREATE INDEX idx_detalle_lote_idbase ON detalle_lote_celdas(identificador_base);

-- =============================================================================
-- ESTRUCTURA ACTUALIZADA: celdas (Entidad principal con auditoría de origen)
-- =============================================================================
ALTER TABLE celdas ADD COLUMN IF NOT EXISTS origen VARCHAR(32) DEFAULT 'manual';
ALTER TABLE celdas ADD COLUMN IF NOT EXISTS pire NUMERIC(6, 2);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Ingeniero RF / Gestor Operaciones
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    %% Paso 1: Ingesta
    Usuario->>UI: Accede a Carga Masiva y selecciona tipo de importación
    UI->>Usuario: Habilita uploader CSV y descarga de plantilla oficial
    Usuario->>UI: Arrastra archivo "campana_lote.csv" (<= 10 MB)
    UI->>UI: Valida peso y estructura CSV en cliente
    Usuario->>UI: Clic en botón "Siguiente"

    %% Paso 2: Validación en Memoria
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV + Tipo)
    APIGW->>Backend: Valida JWT y despacha petición
    Backend->>Backend: Parsea CSV en memoria y genera batchId (UUID)
    Backend->>DB: Consulta existencia de Código Único / Celda y catálogos
    DB-->>Backend: Retorna datos maestros
    Backend->>Backend: Aplica reglas de rango (RN-096), tecnología (RN-097)
    Backend->>Backend: Deduces PIRE, Ganancia y Haz de Antena (RN-098)
    Backend->>DB: Inserta cabecera y detalle de previsualización (lotes_carga_masiva)
    Backend-->>APIGW: 200 OK con CellBatchValidationResponseDto
    APIGW-->>UI: Retorna resumen de lote y filas previsualizadas
    UI->>Usuario: Renderiza Grilla con Badges (OK / ERROR) y botón "Confirmar" habilitado

    %% Paso 3: Confirmación y Persistencia
    Usuario->>UI: Clic en botón "Confirmar" (Paso 3)
    UI->>APIGW: POST /api/v1/celdas/importacion/ejecutar { batchId }
    APIGW->>Backend: Despacha confirmación de lote
    Backend->>DB: Inicia @Transactional: Filtra filas en estado "OK"
    Backend->>DB: Ejecuta batch insert/update en celdas (origen = 'carga masiva')
    Backend->>DB: Actualiza lote a estado PROCESADO_PARCIAL
    DB-->>Backend: Transacción consolidada (Commit)
    Backend->>Kafka: Publica CellInventoryBatchProcessedEvent
    Backend-->>APIGW: 200 OK (Total, Éxitos, Errores, URL descarga errores)
    APIGW-->>UI: Retorna balance de ejecución y toast MSG-SIT-SUC-011
    UI->>Usuario: Presenta Tarjetas KPI y botón "Exportar Errores"
    opt Si existen registros erróneos
        Usuario->>UI: Clic en "Exportar Errores"
        UI->>APIGW: GET /api/v1/celdas/importacion/errores/{batchId}
        APIGW->>Backend: Genera streaming CSV de filas rechazadas
        Backend-->>Usuario: Descarga archivo "errores_lote_{batchId}.csv"
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Lineamientos de Arquitectura CoE Aplicados
* **Gobierno API REST:** Cumplimiento de estándares OpenAPI 3.0, códigos HTTP determinísticos (200, 400, 403, 404, 409, 500) y nombres de recursos en plural bajo convención kebab-case/camelCase.
* **CoE Seguridad & DevSecOps:** Autenticación estricta OAuth2/JWT con segregación de scopes granulares (`sites:cells:batch:write`). Validación estricta en servidor contra ataques de denegación de servicio por subida de archivos pesados (límite de 10 MB forzado a nivel de API Gateway y Spring Boot).
* **CoE Observabilidad:** Métricas Micrometer de conteo de filas procesadas por lote (`cell.batch.records.processed`), histogramas de tiempo de validación y traza estructurada `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI formalizado con estructuras DTO de request y response.
  - [x] Esquema relacional DDL definido para tablas de control de lotes y detalle.
  - [x] Tópico y esquema de evento Kafka documentados.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de validación y cálculo de PIRE.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin advertencias.
  - [x] Visor técnico interactivo HTML compilado y operativo.
