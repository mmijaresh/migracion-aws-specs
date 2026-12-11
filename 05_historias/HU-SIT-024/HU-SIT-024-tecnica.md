---
id: HU-SIT-024
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-28
---

# HU-SIT-024 -- Especificación Técnica: Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la opción **"Editar celdas: Modelo Antena"** dentro del Asistente de Carga Masiva en `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en base de datos o en caché Redis, la fila se rechaza con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación Estricta contra Catálogo Maestro de Antenas (`RN-SIT-131`):** Validar que el valor recibido en `modelo_antena` exista activamente en la tabla de catálogo `catalogo_modelos_antena`. Si no coincide, la fila se rechaza con `MSG-SIT-ERR-094`.
3. **Prohibición Estricta de Vaciado con "null" (`RN-SIT-132`):** Si el valor recibido es `"null"` (case-insensitive), el backend rechaza la orden de vaciado emitiendo `MSG-SIT-ERR-095`, dado que toda celda requiere un elemento radiante asignado.
4. **Motor de Cálculos de Ingeniería de Radiación (`RN-SIT-133`):** Al actualizarse el modelo de antena, el backend extrae del catálogo maestro la ganancia nominal (`ganancia_nominal`), apertura horizontal (`ancho_haz_horizontal`) y apertura vertical (`ancho_haz_vertical`), y recalcula atómicamente la Potencia Efectiva Irradiada (`PIRE`):
   $$\text{PIRE} = \text{potencia} + \text{ganancia\_nominal} - \text{perdida\_conector}$$
5. **Permisividad de Cobertura de Bandas y Sub-puertos (As-Is - `RN-SIT-133`):**
   - El sistema no restringe ni alerta si el rango de frecuencias de la antena difiere de la banda operativa de la celda.
   - En antenas multibanda, no se exige discriminación por puerto; la actualización impacta a nivel integral del registro de la celda.
6. **Preservación por Omisión de Campo (`RN-SIT-103`):** Si la columna viene vacía para una celda válida, se preserva el modelo actual y sus parámetros en la base de datos.
7. **Detección y Omisión de Filas Sin Cambios (`RN-SIT-105`):** Si el modelo informado es idéntico al actual en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional y del recálculo.
8. **Persistencia Transaccional Coordinada:** Ejecutar la actualización en bloque (JDBC Batching, `batch_size = 100`) sobre la tabla `celdas` actualizando `modelo_antena`, `ganancia_antena`, `amplitud_haz_h`, `amplitud_haz_v`, `pire` y `origen = 'carga masiva'` bajo una única frontera `@Transactional`.
9. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
10. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_MODELO_ANTENA"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de atributos radiantes en `celdas`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación de celdas y catálogos de antenas (TTL: 4 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`ANTENNA-MODEL-NOT-FOUND`** | Modelo de antena no existe en catálogo maestro | Fila rechazada con badge `ERROR` | Validación en memoria contra catálogo en caché, emitiendo `MSG-SIT-ERR-094`. |
| **`ANTENNA-MODEL-NULL-FORBIDDEN`** | Intento de vaciado con literal `"null"` | Fila rechazada con badge `ERROR` | Bloqueo en fase de validación sin persistir, emitiendo `MSG-SIT-ERR-095`. |
| **`CSV-FORMAT-INVALID`** | Archivo no delimitado por comas o codificación incorrecta | Lote rechazado completo | Validación en `CsvParserService` emitiendo HTTP 400 Bad Request. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Lote aislado o reintento | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-094: Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: {valor}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-095: Modelo Antena: El campo es obligatorio para la celda y no admite valor nulo.`

### 4.2 Flujo Síncrono y Asíncrono
1. **Fase de Validación (Síncrona):** El frontend envía el multipart CSV al endpoint `/validar`. El servicio analiza fila por fila en memoria, comprueba existencia de celda en Redis/BD, verifica que el modelo exista activo en el catálogo maestro de antenas, rechaza `"null"`, detecta deltas y precalcula en memoria la nueva ganancia y el nuevo PIRE. Retorna la previsualización con badges `OK` o `ERROR`.
2. **Fase de Confirmación (Síncrona Transaccional):** El usuario envía el `batchId` al endpoint `/ejecutar`. El backend extrae exclusivamente las filas en estado `OK`, ejecuta la actualización por lotes JDBC en `celdas` (actualizando modelo, ganancia, aperturas de haz y PIRE recalculado), persiste la auditoría en `auditoria_celdas` y emite el balance final.
3. **Fase de Notificación Asíncrona:** Finalizada la transacción, el backend publica el evento `CellInventoryBatchProcessedEvent` en el tópico de Apache Kafka MSK para consumo de microservicios satélites.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método HTTP | Endpoint URI | Headers Requeridos | Parámetros de Entrada (Payload / Query) | Descripción Funcional |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer <JWT>`, `Content-Type: multipart/form-data` | `file`: Archivo CSV (Multipart), `tipoOperacion`: `EDITAR_CELDAS_MODELO_ANTENA` | Procesa en memoria la validación de celdas, modelos de antena y precalcula PIRE sin persistir. |
| `POST` | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer <JWT>`, `Content-Type: application/json` | JSON Body: `{ "batchId": "UUID", "tipoOperacion": "EDITAR_CELDAS_MODELO_ANTENA" }` | Ejecuta la actualización atómica en base de datos para filas `OK` con recálculo de radiación. |
| `GET` | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_MODELO_ANTENA` | `Authorization: Bearer <JWT>` | Ninguno | Descarga el CSV con cabeceras `Celda,Modelo Antena`. |
| `GET` | `/api/v1/celdas/importacion/catalogos/modelos-antena` | `Authorization: Bearer <JWT>` | Ninguno | Descarga el catálogo maestro de modelos de antena homologados en formato CSV. |
| `GET` | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer <JWT>` | Path variable: `batchId` (UUID) | Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Parámetro Salida (JSON) | Tipo de Dato | Descripción |
| :--- | :---: | :--- | :--- | :--- |
| `/validar` | `200 OK` | `batchId` | String (UUID) | Identificador único del lote en sesión / caché. |
| | | `totalRegistros` | Integer | Total de filas evaluadas en el archivo CSV. |
| | | `registrosValidos` | Integer | Cantidad de filas con badge `OK`. |
| | | `registrosInvalidos` | Integer | Cantidad de filas con badge `ERROR`. |
| | | `detalles[]` | Array | Lista de previsualización por fila con `fila`, `codigoCelda`, `modeloAntena`, `gananciaCalculada`, `pireCalculado`, `estado`, `mensaje`. |
| `/ejecutar` | `200 OK` | `batchId` | String (UUID) | Identificador del lote ejecutado. |
| | | `totalActualizados` | Integer | Cantidad de celdas persistidas exitosamente con nuevo PIRE. |
| | | `totalOmitidos` | Integer | Cantidad de celdas omitidas por error o sin cambios. |
| | | `codigoMensaje` | String | Código de éxito `MSG-SIT-SUC-011`. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response: Validación Exitosa (`POST /validar` -> HTTP 200 OK)
```json
{
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "tipoOperacion": "EDITAR_CELDAS_MODELO_ANTENA",
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosInvalidos": 2,
  "detalles": [
    {
      "fila": 1,
      "codigoCelda": "C000193382",
      "modeloAntena": "Huawei ATR4518R6",
      "gananciaCalculada": 18.00,
      "pireCalculado": 58.50,
      "estado": "OK",
      "mensaje": null
    },
    {
      "fila": 2,
      "codigoCelda": "C000193383",
      "modeloAntena": "Kathrein 742215",
      "gananciaCalculada": 15.50,
      "pireCalculado": 56.00,
      "estado": "OK",
      "mensaje": null
    },
    {
      "fila": 3,
      "codigoCelda": "C000193384",
      "modeloAntena": "null",
      "gananciaCalculada": null,
      "pireCalculado": null,
      "estado": "ERROR",
      "mensaje": "MSG-SIT-ERR-095: Modelo Antena: El campo es obligatorio para la celda y no admite valor nulo."
    },
    {
      "fila": 4,
      "codigoCelda": "C000193385",
      "modeloAntena": "ANTENA-DESCONOCIDA-XYZ",
      "gananciaCalculada": null,
      "pireCalculado": null,
      "estado": "ERROR",
      "mensaje": "MSG-SIT-ERR-094: Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: ANTENA-DESCONOCIDA-XYZ"
    }
  ]
}
```

### 7.2 Request y Response: Confirmación de Lote (`POST /ejecutar`)
```json
// Request Body
{
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "tipoOperacion": "EDITAR_CELDAS_MODELO_ANTENA"
}

// Response Body (HTTP 200 OK)
{
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "tipoOperacion": "EDITAR_CELDAS_MODELO_ANTENA",
  "totalActualizados": 2,
  "totalOmitidos": 2,
  "codigoMensaje": "MSG-SIT-SUC-011",
  "mensaje": "Proceso masivo completado exitosamente: 2 celdas actualizadas y parámetros de radiación recalculados.",
  "timestamp": "2026-10-28T14:15:00Z"
}
```

### 7.3 Response: Error de Formato de Archivo (`POST /validar` -> HTTP 400 Bad Request)
```json
{
  "traceId": "d4e5f6a7-b8c9-0d1e-2f3a-4b5c6d7e8f9a",
  "timestamp": "2026-10-28T14:15:00Z",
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
  "eventId": "f1e2d3c4-b5a6-7890-1234-56789abcdef0",
  "eventType": "CellInventoryBatchProcessedEvent",
  "operationType": "EDITAR_CELDAS_MODELO_ANTENA",
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "userId": "usr_rf_018",
  "timestamp": "2026-10-28T14:15:01Z",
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
-- Catálogo maestro de modelos de antena homologados
CREATE TABLE IF NOT EXISTS catalogo_modelos_antena (
    id_modelo_antena    BIGSERIAL PRIMARY KEY,
    modelo_antena       VARCHAR(64) UNIQUE NOT NULL,
    fabricante          VARCHAR(64) NOT NULL,
    ganancia_nominal    NUMERIC(6,2) NOT NULL,
    ancho_haz_horizontal NUMERIC(6,2) NOT NULL,
    ancho_haz_vertical   NUMERIC(6,2) NOT NULL,
    rango_frecuencia_min NUMERIC(8,2) NULL,
    rango_frecuencia_max NUMERIC(8,2) NULL,
    activo              BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion      TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabla principal de celdas (fragmento relevante para antenas y radiación)
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda        VARCHAR(32) PRIMARY KEY,
    codigo_unico        VARCHAR(32) NOT NULL,
    banda_frecuencia    VARCHAR(32) NOT NULL,
    potencia            NUMERIC(6,2) NOT NULL DEFAULT 43.00,
    perdida_conector    NUMERIC(6,2) NOT NULL DEFAULT 2.50,
    modelo_antena       VARCHAR(64) NOT NULL,
    ganancia_antena     NUMERIC(6,2) NOT NULL,
    amplitud_haz_h      NUMERIC(6,2) NOT NULL,
    amplitud_haz_v      NUMERIC(6,2) NOT NULL,
    pire                NUMERIC(8,2) NOT NULL,
    origen              VARCHAR(32) NOT NULL DEFAULT 'manual',
    fecha_modificacion  TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(64) NOT NULL,
    CONSTRAINT fk_celda_codigo_unico FOREIGN KEY (codigo_unico) 
        REFERENCES codigos_unicos(codigo_unico) ON UPDATE CASCADE,
    CONSTRAINT fk_celda_modelo_antena FOREIGN KEY (modelo_antena)
        REFERENCES catalogo_modelos_antena(modelo_antena)
);

-- Índices optimizados para consulta y recálculo
CREATE INDEX IF NOT EXISTS idx_celdas_modelo_antena 
    ON celdas (modelo_antena);

CREATE INDEX IF NOT EXISTS idx_cat_antenas_activo 
    ON catalogo_modelos_antena (modelo_antena) 
    WHERE activo IS TRUE;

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
    actor User as Usuario (Ingeniería RF / Operaciones)
    participant UI as Wizard Frontend (Angular 17+)
    participant GW as API Gateway (apigw-sites)
    participant Controller as CellBatchImportController
    participant Service as CellBatchProcessingService
    participant CatRepo as AntennaCatalogRepository
    participant Repo as CellRepository (Aurora PostgreSQL)
    participant Kafka as Apache Kafka MSK

    Note over User,UI: Paso 1: Carga de Archivo CSV
    User->>UI: Selecciona "Editar celdas: Modelo Antena" y adjunta CSV
    UI->>GW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    GW->>Controller: Enruta petición con claims JWT
    Controller->>Service: validarArchivoBatch(file, EDITAR_CELDAS_MODELO_ANTENA)
    
    Note over Service,Repo: Paso 2: Validación y Precalculo en Memoria
    Service->>Repo: findCeldasByCodigos(codigosList)
    Repo-->>Service: List<CeldaEntity> existentes
    Service->>CatRepo: findActiveModels(modelosList)
    CatRepo-->>Service: Map<String, ModeloAntenaEntity> catalogo
    
    loop Por cada fila del CSV
        Service->>Service: Validar existencia de celda (RN-SIT-107)
        Service->>Service: Validar que no sea "null" (RN-SIT-132)
        Service->>Service: Validar pertenencia a catalogo de antenas (RN-SIT-131)
        Service->>Service: Detectar deltas vs. BD (RN-SIT-105)
        Service->>Service: Precalcular PIRE = Potencia + G. Ant. - P. Con (RN-SIT-133)
    end
    Service-->>Controller: BatchValidationResult (OK / ERROR con PIRE calculado)
    Controller-->>GW: HTTP 200 OK (Detalle por fila y batchId)
    GW-->>UI: Previsualización de grilla con Badges y PIRE proyectado
    UI-->>User: Despliega resultados en pantalla
    
    Note over User,UI: Paso 3: Confirmación e Importación
    User->>UI: Clic en "Confirmar e importar"
    UI->>GW: POST /api/v1/celdas/importacion/ejecutar (batchId)
    GW->>Controller: ejecutarBatch(batchId)
    Controller->>Service: persistirBatch(batchId)
    
    critical Transacción Atómica JDBC Batch
        Service->>Repo: executeBatchUpdateModeloAntenaYPire(filasValidasOK)
        Repo-->>Service: Batch update completado (modelo, ganancia, haz, pire, origen)
        Service->>Repo: insertAuditoriaCeldas(auditoriaList, batchId)
        Repo-->>Service: Registros de auditoría guardados
    end
    
    Service->>Kafka: send(telecom.sites.cellinventory.batch.processed.v1, Event)
    Kafka-->>Service: ACK (offset guardado)
    
    Service-->>Controller: ExecutionSummary (éxitos, omitidos)
    Controller-->>GW: HTTP 200 OK (MSG-SIT-SUC-011)
    GW-->>UI: Response con KPIs finales y confirmación
    UI-->>User: Muestra tabla con estado ACTUALIZADO y emite Toast
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
- [x] Contratos OpenAPI 3.0 definidos para `/validar`, `/ejecutar` y descarga de catálogo de antenas.
- [x] Esquema DDL en Aurora PostgreSQL alineado con `catalogo_modelos_antena` y columnas radiantes de `celdas`.
- [x] Tópico Kafka y schema JSON del evento `CellInventoryBatchProcessedEvent` aprobados.
- [x] Reglas de recálculo electromagnético y permisividad As-Is formalizadas (`RN-SIT-131`, `RN-SIT-132`, `RN-SIT-133`).

### 11.2 Definition of Done (DoD)
- [x] Pruebas unitarias de parsing CSV y recálculo matemático de PIRE con cobertura >= 85%.
- [x] Pruebas de integración transaccional JDBC Batching y rollback en fallos críticos.
- [x] Verificación de catálogo: rechazo inmediato de modelos no homologados o `"null"`.
- [x] Diagrama de secuencia Mermaid E2E validado sintácticamente.
- [x] Visor interactivo técnico HTML generado con badge `Generado`.
