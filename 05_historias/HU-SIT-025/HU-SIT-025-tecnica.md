---
id: HU-SIT-025
title: "Especificación Técnica: Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-28
---

# HU-SIT-025 -- Especificación Técnica: Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-28  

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la opción **"Editar celdas: Nombre Nodo"** dentro del Asistente de Carga Masiva en `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en base de datos o en caché Redis, la fila se rechaza con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación Estricta de Longitud de Cadena (`RN-SIT-134`):** Validar que la cadena provista en `nombre_nodo` posea como máximo **127 caracteres**. Si excede este límite (128 o más), la fila se rechaza con `MSG-SIT-ERR-096`.
3. **Permisividad de Formato y Sin Validación con Códigos Únicos (`RN-SIT-134`, `RN-SIT-136`):** Admitir cualquier combinación de caracteres numéricos, alfabéticos, alfanuméricos, símbolos especiales y espacios sin forzado a mayúsculas ni restricción de patrones. No se valida concordancia con el nombre de sitio en Códigos Únicos.
4. **Prohibición Estricta de Vaciado con "null" (`RN-SIT-135`):** Si el valor recibido es `"null"` (case-insensitive), el backend rechaza la orden de vaciado emitiendo `MSG-SIT-ERR-097`, dado que toda celda requiere un nombre de nodo asignado.
5. **Preservación por Omisión de Campo (`RN-SIT-103`):** Si la columna viene vacía para una celda válida, se preserva el valor preexistente en la base de datos.
6. **Detección y Omisión de Filas Sin Cambios (`RN-SIT-105`):** Si el valor informado es idéntico al actual en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
7. **Independencia Operacional Total de RF (`RN-SIT-136`):** La operación actualiza exclusivamente la columna `nombre_nodo` en la tabla `celdas`. No altera potencias, ganancias, tilts ni frecuencias, y **no ejecuta** cálculos de balance de enlace PIRE.
8. **Persistencia Transaccional Coordinada:** Ejecutar la actualización en bloque (JDBC Batching, `batch_size = 100`) sobre la tabla `celdas` actualizando `nombre_nodo` y `origen = 'carga masiva'` bajo una única frontera `@Transactional`.
9. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
10. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_NOMBRE_NODO"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de `nombre_nodo` en `celdas`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación de existencia de celdas activas (TTL: 2 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`NODE-NAME-MAX-LENGTH`** | Longitud de `nombre_nodo` > 127 caracteres | Fila rechazada con badge `ERROR` | Validación en memoria, emitiendo `MSG-SIT-ERR-096`. |
| **`NODE-NAME-NULL-FORBIDDEN`** | Intento de vaciado con literal `"null"` | Fila rechazada con badge `ERROR` | Bloqueo en fase de validación sin persistir, emitiendo `MSG-SIT-ERR-097`. |
| **`CSV-FORMAT-INVALID`** | Archivo no delimitado por comas o codificación incorrecta | Lote rechazado completo | Validación en `CsvParserService` emitiendo HTTP 400 Bad Request. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Lote aislado o reintento | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-096: Nombre Nodo: Longitud excedida (máx. 127 caracteres): {valor}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-097: Nombre Nodo: No se permite vaciar el nombre del nodo.`

### 4.2 Flujo Síncrono y Asíncrono
1. **Fase de Validación (Síncrona):** El frontend envía el multipart CSV al endpoint `/validar`. El servicio analiza fila por fila en memoria, verifica la presencia de `codigo_celda` en base de datos o Redis, comprueba que la longitud de `nombre_nodo` sea `<= 127`, rechaza `"null"`, detecta deltas y retorna la lista de resultados con estado `OK` o `ERROR`.
2. **Fase de Confirmación (Síncrona Transaccional):** El usuario envía el `batchId` al endpoint `/ejecutar`. El backend extrae exclusivamente las filas en estado `OK`, ejecuta el update por lotes JDBC en `celdas`, persiste la auditoría en `auditoria_celdas` y emite el balance final.
3. **Fase de Notificación Asíncrona:** Finalizada la transacción, el backend publica el evento `CellInventoryBatchProcessedEvent` en el tópico de Apache Kafka MSK para consumo de microservicios satélites.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método HTTP | Endpoint URI | Headers Requeridos | Parámetros de Entrada (Payload / Query) | Descripción Funcional |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer <JWT>`, `Content-Type: multipart/form-data` | `file`: Archivo CSV (Multipart), `tipoOperacion`: `EDITAR_CELDAS_NOMBRE_NODO` | Procesa en memoria la validación de celdas y nombres de nodo sin persistir. |
| `POST` | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer <JWT>`, `Content-Type: application/json` | JSON Body: `{ "batchId": "UUID", "tipoOperacion": "EDITAR_CELDAS_NOMBRE_NODO" }` | Ejecuta la actualización atómica en base de datos para filas `OK`. |
| `GET` | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_NOMBRE_NODO` | `Authorization: Bearer <JWT>` | Ninguno | Descarga el CSV con cabeceras `Celda,Nombre Nodo`. |
| `GET` | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer <JWT>` | Path variable: `batchId` (UUID) | Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Parámetro Salida (JSON) | Tipo de Dato | Descripción |
| :--- | :---: | :--- | :--- | :--- |
| `/validar` | `200 OK` | `batchId` | String (UUID) | Identificador único del lote en sesión / caché. |
| | | `totalRegistros` | Integer | Total de filas evaluadas en el archivo CSV. |
| | | `registrosValidos` | Integer | Cantidad de filas con badge `OK`. |
| | | `registrosInvalidos` | Integer | Cantidad de filas con badge `ERROR`. |
| | | `detalles[]` | Array | Lista de previsualización por fila con `fila`, `codigoCelda`, `nombreNodo`, `estado`, `mensaje`. |
| `/ejecutar` | `200 OK` | `batchId` | String (UUID) | Identificador del lote ejecutado. |
| | | `totalActualizados` | Integer | Cantidad de celdas persistidas exitosamente. |
| | | `totalOmitidos` | Integer | Cantidad de celdas omitidas por error o sin cambios. |
| | | `codigoMensaje` | String | Código de éxito `MSG-SIT-SUC-011`. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response: Validación Exitosa (`POST /validar` -> HTTP 200 OK)
```json
{
  "batchId": "b2c3d4e5-f6a7-8b9c-0d1e-2f3a4b5c6d7e",
  "tipoOperacion": "EDITAR_CELDAS_NOMBRE_NODO",
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosInvalidos": 2,
  "detalles": [
    {
      "fila": 1,
      "codigoCelda": "C000193382",
      "nombreNodo": "NODO SUR / San Borja - Sector 2 (5G)",
      "estado": "OK",
      "mensaje": null
    },
    {
      "fila": 2,
      "codigoCelda": "C000193383",
      "nombreNodo": "NODO_HIBRIDO_LIMA_NORTE",
      "estado": "OK",
      "mensaje": null
    },
    {
      "fila": 3,
      "codigoCelda": "C000193384",
      "nombreNodo": "null",
      "estado": "ERROR",
      "mensaje": "MSG-SIT-ERR-097: Nombre Nodo: No se permite vaciar el nombre del nodo."
    },
    {
      "fila": 4,
      "codigoCelda": "C000193385",
      "nombreNodo": "ESTE-NOMBRE-DE-NODO-ES-EXTREMADAMENTE-LARGO-Y-SUPERA-LOS-CIENTO-VEINTISIETE-CARACTERES-MAXIMOS-PERMITIDOS-POR-EL-SISTEMA-PARA-SU-REGISTRO-EN-BASE-DE-DATOS-128",
      "estado": "ERROR",
      "mensaje": "MSG-SIT-ERR-096: Nombre Nodo: Longitud excedida (máx. 127 caracteres): ESTE-NOMBRE-DE-NODO-ES-EXTREMADAMENTE-LARGO..."
    }
  ]
}
```

### 7.2 Request y Response: Confirmación de Lote (`POST /ejecutar`)
```json
// Request Body
{
  "batchId": "b2c3d4e5-f6a7-8b9c-0d1e-2f3a4b5c6d7e",
  "tipoOperacion": "EDITAR_CELDAS_NOMBRE_NODO"
}

// Response Body (HTTP 200 OK)
{
  "batchId": "b2c3d4e5-f6a7-8b9c-0d1e-2f3a4b5c6d7e",
  "tipoOperacion": "EDITAR_CELDAS_NOMBRE_NODO",
  "totalActualizados": 2,
  "totalOmitidos": 2,
  "codigoMensaje": "MSG-SIT-SUC-011",
  "mensaje": "Proceso masivo completado exitosamente: 2 registros actualizados.",
  "timestamp": "2026-10-28T14:30:00Z"
}
```

### 7.3 Response: Error de Formato de Archivo (`POST /validar` -> HTTP 400 Bad Request)
```json
{
  "traceId": "e5f6a7b8-c9d0-1e2f-3a4b-5c6d7e8f9a0b",
  "timestamp": "2026-10-28T14:30:00Z",
  "status": 400,
  "error": "Bad Request",
  "message": "ms-cell-inventory: code--> 400:message->El archivo CSV está vacío o supera el tamaño máximo permitido de 10 MB.",
  "path": "/api/v1/celdas/importacion/validar"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Contrato del Evento Kafka
* **Tópico:** `telecom.sites.cellinventory.batch.processed.v1`
* **Key:** `batchId` (UUID)
* **Payload Schema:**
```json
{
  "eventId": "a2b3c4d5-e6f7-8901-2345-6789abcdef01",
  "eventType": "CellInventoryBatchProcessedEvent",
  "operationType": "EDITAR_CELDAS_NOMBRE_NODO",
  "batchId": "b2c3d4e5-f6a7-8b9c-0d1e-2f3a4b5c6d7e",
  "userId": "usr_ops_055",
  "timestamp": "2026-10-28T14:30:01Z",
  "summary": {
    "totalProcessed": 4,
    "successfulUpdates": 2,
    "failedRows": 2
  },
  "affectedCellIds": [
    "C000193382",
    "C000193383"
  ]
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- Tabla principal de celdas (fragmento relevante para nombre de nodo)
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda        VARCHAR(32) PRIMARY KEY,
    codigo_unico        VARCHAR(32) NOT NULL,
    nombre_nodo         VARCHAR(127) NOT NULL,
    estado_servicio     VARCHAR(32) NOT NULL DEFAULT 'En servicio',
    origen              VARCHAR(32) NOT NULL DEFAULT 'manual',
    fecha_modificacion  TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(64) NOT NULL,
    CONSTRAINT fk_celda_codigo_unico FOREIGN KEY (codigo_unico) 
        REFERENCES codigos_unicos(codigo_unico) ON UPDATE CASCADE
);

-- Índice optimizado para búsquedas por nombre de nodo
CREATE INDEX IF NOT EXISTS idx_celdas_nombre_nodo 
    ON celdas (nombre_nodo) 
    WHERE nombre_nodo IS NOT NULL;

-- Tabla de auditoría inmutable
CREATE TABLE IF NOT EXISTS auditoria_celdas (
    id_auditoria        BIGSERIAL PRIMARY KEY,
    codigo_celda        VARCHAR(32) NOT NULL,
    campo_modificado    VARCHAR(64) NOT NULL,
    valor_anterior      TEXT NULL,
    valor_nuevo         TEXT NULL,
    origen_modificacion VARCHAR(32) NOT NULL,
    usuario_auditoria   VARCHAR(64) NOT NULL,
    fecha_auditoria     TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    batch_id            UUID NULL
);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario (Mantenimiento / Operaciones)
    participant UI as Wizard Frontend (Angular 17+)
    participant GW as API Gateway (apigw-sites)
    participant Controller as CellBatchImportController
    participant Service as CellBatchProcessingService
    participant Repo as CellRepository (Aurora PostgreSQL)
    participant Kafka as Apache Kafka MSK

    Note over User,UI: Paso 1: Carga de Archivo CSV
    User->>UI: Selecciona "Editar celdas: Nombre Nodo" y adjunta CSV
    UI->>GW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    GW->>Controller: Enruta petición con claims JWT
    Controller->>Service: validarArchivoBatch(file, EDITAR_CELDAS_NOMBRE_NODO)
    
    Note over Service,Repo: Paso 2: Validación en Memoria
    Service->>Repo: findCeldasByCodigos(codigosList)
    Repo-->>Service: List<CeldaEntity> existentes
    loop Por cada fila del CSV
        Service->>Service: Validar existencia de celda (RN-SIT-107)
        Service->>Service: Validar que no sea "null" (RN-SIT-135)
        Service->>Service: Validar longitud nombre nodo <= 127 (RN-SIT-134)
        Service->>Service: Detectar deltas vs. BD (RN-SIT-105)
    end
    Service-->>Controller: BatchValidationResult (OK / ERROR)
    Controller-->>GW: HTTP 200 OK (Detalle por fila y batchId)
    GW-->>UI: Previsualización de grilla con Badges
    UI-->>User: Despliega resultados en pantalla
    
    Note over User,UI: Paso 3: Confirmación e Importación
    User->>UI: Clic en "Confirmar e importar"
    UI->>GW: POST /api/v1/celdas/importacion/ejecutar (batchId)
    GW->>Controller: ejecutarBatch(batchId)
    Controller->>Service: persistirBatch(batchId)
    
    critical Transacción Atómica JDBC Batch
        Service->>Repo: executeBatchUpdateNombreNodo(filasValidasOK)
        Repo-->>Service: Batch update completado
        Service->>Repo: insertAuditoriaCeldas(auditoriaList, batchId)
        Repo-->>Service: Registros de auditoría guardados
    end
    
    Service->>Kafka: send(telecom.sites.cellinventory.batch.processed.v1, Event)
    Kafka-->>Service: ACK (offset guardado)
    
    Service-->>Controller: ExecutionSummary (éxitos, omitidos)
    Controller-->>GW: HTTP 200 OK (MSG-SIT-SUC-011)
    GW-->>UI: Response con KPIs finales
    UI-->>User: Muestra tabla con estado ACTUALIZADO y emite Toast
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
- [x] Contratos OpenAPI 3.0 definidos para `/validar` y `/ejecutar`.
- [x] Esquema DDL en Aurora PostgreSQL alineado con la columna `nombre_nodo VARCHAR(127)`.
- [x] Tópico Kafka y schema JSON del evento `CellInventoryBatchProcessedEvent` aprobados.
- [x] Reglas técnicas (`RN-SIT-134`, `RN-SIT-135`, `RN-SIT-136`) formalizadas.

### 11.2 Definition of Done (DoD)
- [x] Pruebas unitarias de parsing CSV y validación de 127 caracteres con cobertura >= 85%.
- [x] Pruebas de integración transaccional JDBC Batching y rollback en fallos críticos.
- [x] Verificación de aislamiento de RF: pruebas automáticas certifican que PIRE no es recalculado.
- [x] Diagrama de secuencia Mermaid E2E validado sintácticamente.
- [x] Visor interactivo técnico HTML generado con badge `Generado`.
