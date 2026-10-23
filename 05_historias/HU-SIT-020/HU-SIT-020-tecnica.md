---
id: HU-SIT-020
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-020 -- Especificación Técnica: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas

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

La presente especificación técnica define la implementación de la **Opción 6: "Editar celdas: Modelo Jumper y Longitud Jumper"** en `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Validación de Identificador Clave (`RN-SIT-107`):** Verificar la preexistencia de la celda mediante `codigo_celda` (`C00000000X`). Rechazar la fila con badge `ERROR` (`MSG-SIT-ERR-078`) si no existe en la base de datos de inventario.
2. **Validación Estricta de Catálogo Maestro de Jumpers (`RN-SIT-119`):** Contrastar el `Modelo Jumper` informado contra la caché L2 (Redis) de modelos de jumper activos. Si el valor no existe de forma idéntica, rechazar la fila con `MSG-SIT-ERR-087`.
3. **Gestión de Unidad en Metros, Límite Máximo y Política de Redondeo (`RN-SIT-120`, `RN-SIT-232`):**
   - La longitud del jumper se evalúa en **metros**.
   - Admite valores hasta el límite técnico máximo de `9999.99` metros. Valores mayores a 9999.99 son rechazados con `MSG-SIT-ERR-075`.
   - No se emiten advertencias operacionales ni bloqueos para distancias superiores a 30 metros.
   - Aplica redondeo numérico estándar hacia el entero más cercano: si el decimal es mayor o igual a `0.5`, redondea hacia arriba (`3.5 m` -> `4 m`); si es menor a `0.5`, redondea hacia abajo (`3.2 m` -> `3 m`).
4. **Aislamiento Funcional e Independencia de Cálculos de RF (`RN-SIT-121`):** La modificación de las variables físicas de cableado jumper no altera potencias, modelos de antena, tilts ni frecuencias; por ende, el microservicio **no invoca al motor de recálculo de PIRE**, ganancia ni haz.
5. **Preservación por Campo Vacío o "null" (`RN-SIT-103`, `RN-SIT-104`):** Campos no informados o enviados como `"null"` preservan el valor vigente en BD.
6. **Detección y Omisión Segura de Filas Sin Cambios (`RN-SIT-105`):** Comparar los valores provistos (post-redondeo de la longitud) contra la base de datos. Si no hay deltas, catalogar la fila como `SIN_CAMBIOS` y omitir transacciones de escritura.
7. **Persistencia Transaccional Coordinada:** Ejecutar actualización en bloque (JDBC Batching, `batch_size = 100`) sobre la tabla `antenas_celda` (`modelo_jumper`, `longitud_jumper`) bajo una única frontera `@Transactional`.
8. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
9. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_JUMPERS"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de cableado en `antenas_celda`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación ultrarrápida del catálogo de modelos de jumpers y celdas activas (TTL: 4 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`JUMPER-MODEL-INVALID`** | Modelo de jumper no existe en catálogo maestro | Fila rechazada con badge `ERROR` | Validación en caché Redis emitiendo `MSG-SIT-ERR-087`. |
| **`JUMPER-LENGTH-OUT-OF-RANGE`** | Longitud supera límite de 9999.99 metros | Fila rechazada con badge `ERROR` | Validación de rango numérico emitiendo `MSG-SIT-ERR-075`. |
| **`JUMPER-FORMAT-INVALID`** | Longitud contiene caracteres alfabéticos o símbolos | Fila rechazada con badge `ERROR` | Validación de formato numérico emitiendo `MSG-SIT-ERR-076`. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Fila individual aislada | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-087: Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: {valor}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-075: Valor fuera de rango permitido: 9999.99`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-076: Formato de dato no válido. Se esperaba un valor numérico.`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS_JUMPERS`.
2. `CellJumperBatchService` procesa el stream del archivo:
   - **Mapeo de Columnas:** Extrae `Celda`, `Modelo Jumper`, `Longitud Jumper`.
   - **Verificación de Existencia (`RN-SIT-107`):** Consulta la base de datos o caché Redis por `codigo_celda`. Si no existe, rechaza con `MSG-SIT-ERR-078`.
   - **Validación de Catálogo (`RN-SIT-119`):** Si se informa `Modelo Jumper`, comprueba su existencia en el catálogo maestro. Si no coincide, rechaza con `MSG-SIT-ERR-087`.
   - **Validación de Formato y Límite Técnico (`RN-SIT-120`, `RN-SIT-232`):**
     * Valida que `Longitud Jumper` sea parseable a número decimal no negativo.
     * Si supera `9999.99`, rechaza con `MSG-SIT-ERR-075`.
     * No aplica advertencias para longitudes mayores a 30 metros.
   - **Aplicación de Redondeo Estándar (`RN-SIT-120`):** Aplica la política matemática: `Math.round(longitud)` o `BigDecimal.setScale(0, RoundingMode.HALF_UP)`.
   - **Preservación ante Blancos (`RN-SIT-103`, `RN-SIT-104`):** Campos vacíos o `"null"` retienen el valor preexistente en BD.
   - **Aislamiento de RF (`RN-SIT-121`):** No invoca al calculador de PIRE.
   - **Detección de Delta (`RN-SIT-105`):** Si ni el modelo ni la longitud (redondeada) difieren del estado en BD, cataloga la fila como `SIN_CAMBIOS`.
   - Si no hay errores y existen deltas, asigna badge `OK`.
3. Registra el lote temporal en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Confirmación y Persistencia (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellJumperBatchService` abre una transacción `@Transactional`:
   - Recupera exclusivamente las filas del lote con estado `OK`.
   - Ejecuta sentencia en bloque sobre `antenas_celda`:  
     `UPDATE antenas_celda SET modelo_jumper = COALESCE(:mj, modelo_jumper), longitud_jumper = COALESCE(:lj, longitud_jumper) WHERE codigo_celda = :cod`.
   - Actualiza en `celdas` la marca de trazabilidad: `origen = 'carga masiva'`, `usuario_modificacion = :usr`, `fecha_modificacion = NOW()`.
   - Registra en `auditoria_celdas` la bitácora histórica de valores modificados.
3. Actualiza el lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el balance final y registros en estado `ACTUALIZADO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS_JUMPERS` | Valida archivo de 3 columnas, catálogo de jumpers, redondeo y límite 9999.99 m. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste en BD las filas `OK` actualizando cableado en `antenas_celda`. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_JUMPERS` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV con 3 columnas del bloque de jumpers. |
| **GET** | `/api/v1/celdas/importacion/catalogos/modelos-jumper` | `Authorization: Bearer {JWT}` | Ninguno | Descarga catálogo maestro de modelos de jumper homologados. |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con las celdas rechazadas y su causa de error. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS_JUMPERS`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas al estado actual en BD. |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].modeloJumper` | String | Sí | Modelo de jumper validado contra catálogo. |
| `previsualizacion[].longitudJumper` | Integer | Sí | Longitud en metros redondeada al entero más cercano. |
| `previsualizacion[].estadoVerificacion` | String | No | Valores: `OK`, `ERROR`, `SIN_CAMBIOS`. |
| `previsualizacion[].detalleError` | String | Sí | Mensajes de error concatenados (`MSG-SIT-ERR-XXX`). |

### 6.2 Estructura Response: Ejecución (`/ejecutar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador del lote ejecutado. |
| `estadoLote` | String | No | `PROCESADO_TOTAL`, `PROCESADO_PARCIAL` o `FALLIDO`. |
| `totalRegistros` | Integer | No | Total de filas evaluadas. |
| `registrosActualizados` | Integer | No | Cantidad de registros persistidos con éxito. |
| `registrosOmitidos` | Integer | No | Cantidad de registros descartados por error o sin cambios. |
| `celdasActualizadas` | Array[Object] | No | Lista de celdas modificadas con badge `ACTUALIZADO`. |
| `celdasActualizadas[].codigoCelda` | String | No | Identificador de la celda modificada. |
| `celdasActualizadas[].modeloJumper` | String | Sí | Nuevo modelo de jumper persistido. |
| `celdasActualizadas[].longitudJumper` | Integer | Sí | Nueva longitud de jumper persistida (m). |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "tipoOperacion": "EDITAR_CELDAS_JUMPERS",
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosConError": 1,
  "registrosSinCambios": 1,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "modeloJumper": "1/2 Superflexible",
      "longitudJumper": 5,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "modeloJumper": "7/8 Foam Dielectric",
      "longitudJumper": 4,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193384",
      "modeloJumper": "Jumper Desconocido XYZ",
      "longitudJumper": 3,
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-087: Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: Jumper Desconocido XYZ"
    },
    {
      "numeroFila": 4,
      "codigoCelda": "C000193385",
      "modeloJumper": "1/2 Superflexible",
      "longitudJumper": 5,
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Edición de Jumpers (`/ejecutar`)
```json
{
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 4,
  "registrosActualizados": 2,
  "registrosOmitidos": 2,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "modeloJumper": "1/2 Superflexible",
      "longitudJumper": 5,
      "estadoOperacion": "ACTUALIZADO"
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "modeloJumper": "7/8 Foam Dielectric",
      "longitudJumper": 4,
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación o Rango
```json
{
  "timestamp": "2026-10-22T20:10:15Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-075: Valor fuera de rango permitido: 9999.99",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T20:10:18Z",
  "status": 403,
  "error": "Forbidden",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-003: Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar celdas'.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

### 7.5 Response HTTP 404 Not Found: Lote No Encontrado
```json
{
  "timestamp": "2026-10-22T20:10:20Z",
  "status": 404,
  "error": "Not Found",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-070: El lote de importación masiva no existe o ha expirado.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

### 7.6 Response HTTP 500 Internal Server Error: Excepción No Controlada
```json
{
  "timestamp": "2026-10-22T20:10:25Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la actualización de cableado jumper.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

* **Tópico:** `telecom.sites.cellinventory.batch.processed.v1`
* **Key:** `batchId` (UUID String)
* **Payload de Negocio:**
```json
{
  "eventId": "c3d4e5f6-7a8b-9c0d-1e2f-3a4b5c6d7e8f",
  "batchId": "a1b2c3d4-e5f6-7a8b-9c0d-1e2f3a4b5c6d",
  "operationType": "EDITAR_CELDAS_JUMPERS",
  "totalRecords": 4,
  "successRecords": 2,
  "failedRecords": 1,
  "skippedRecords": 1,
  "cellsUpdated": ["C000193382", "C000193383"],
  "executedBy": "carlos.mendoza@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T20:10:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: antenas_celda (Columnas de cableado jumper impactadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS antenas_celda (
    id_antena BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(10) NOT NULL REFERENCES celdas(codigo_celda) ON DELETE CASCADE,
    modelo_antena VARCHAR(64) NOT NULL,
    tilt_mecanico NUMERIC(5, 2) NOT NULL,
    tilt_electrico NUMERIC(5, 2) NOT NULL,
    altura_antena NUMERIC(5, 2) NOT NULL,
    azimuth BIGINT NOT NULL,
    modelo_jumper VARCHAR(64) NOT NULL,    -- Catálogo oficial homologado
    longitud_jumper INT NOT NULL,          -- Longitud en metros (redondeada al entero más cercano)
    perdida_conector NUMERIC(5, 2) NOT NULL,
    potencia NUMERIC(5, 2) NOT NULL,
    ganancia_antena NUMERIC(5, 2),
    amplitud_beam NUMERIC(5, 2),
    pire NUMERIC(6, 2),
    CONSTRAINT chk_longitud_jumper_rango CHECK (longitud_jumper BETWEEN 0 AND 10000)
);

CREATE INDEX IF NOT EXISTS idx_antenas_modelo_jumper ON antenas_celda(modelo_jumper);

-- =============================================================================
-- TABLA: cat_modelos_jumper (Catálogo maestro de modelos de jumper)
-- =============================================================================
CREATE TABLE IF NOT EXISTS cat_modelos_jumper (
    id_modelo_jumper SERIAL PRIMARY KEY,
    nombre_modelo VARCHAR(64) UNIQUE NOT NULL,
    tipo_conector VARCHAR(32) NOT NULL,
    diametro_pulgadas VARCHAR(16) NOT NULL,
    atenuacion_tipica_db_m NUMERIC(4, 3) NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO cat_modelos_jumper (nombre_modelo, tipo_conector, diametro_pulgadas, atenuacion_tipica_db_m)
VALUES 
    ('1/2 Superflexible', '7/16 DIN Male to DIN Male', '1/2"', 0.115),
    ('7/8 Foam Dielectric', '4.3-10 Male to DIN Male', '7/8"', 0.065),
    ('1/2 Flexible Coaxial', '4.3-10 Male to 4.3-10 Male', '1/2"', 0.118)
ON CONFLICT (nombre_modelo) DO NOTHING;
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Técnico de Planta Externa
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona opción de Jumpers y sube CSV (3 columnas)
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y scope sites:cells:edit
    Backend->>Backend: Parsea las 3 columnas (Celda, Modelo Jumper, Longitud Jumper)
    loop Por cada fila en el archivo CSV
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe en inventario
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe
            Backend->>Backend: Valida existencia de Modelo Jumper en catálogo (RN-SIT-119)
            alt Modelo no coincide con catálogo
                Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-087)
            else Modelo válido o no informado
                Backend->>Backend: Valida rango numérico de Longitud Jumper <= 9999.99 m (RN-SIT-120, RN-SIT-232)
                alt Longitud mayor a 9999.99 m
                    Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-075)
                else Longitud dentro de rango
                    Backend->>Backend: Aplica redondeo al entero más cercano (>= 0.5 arriba, < 0.5 abajo)
                    alt Valores idénticos a los vigentes en BD (RN-SIT-105)
                        Backend->>Backend: Marca fila como SIN_CAMBIOS
                    else Valores con deltas
                        Backend->>Backend: Marca fila como OK (Aislamiento de RF sin recálculo de PIRE RN-SIT-121)
                    end
                end
            end
        end
    end
    Backend->>DB: Guarda estado preliminar en lotes_carga_masiva
    Backend-->>UI: 200 OK con grilla y previsualización (badges OK / ERROR / SIN_CAMBIOS)
    UI->>Usuario: Muestra Grilla y habilita botón Confirmar

    Usuario->>UI: Clic en botón "Confirmar e importar" (Paso 3)
    UI->>APIGW: POST /api/v1/celdas/importacion/ejecutar { batchId }
    APIGW->>Backend: Despacha confirmación de persistencia
    Backend->>DB: Inicia @Transactional
    loop Por cada fila con estado OK
        Backend->>DB: UPDATE antenas_celda SET modelo_jumper = :mj, longitud_jumper = :lj WHERE codigo_celda = :cod
        Backend->>DB: UPDATE celdas SET origen = 'carga masiva', fecha_modificacion = NOW() WHERE codigo_celda = :cod
        Backend->>DB: INSERT INTO auditoria_celdas (valor_anterior vs valor_nuevo)
    end
    Backend->>DB: Commit de transacción (JDBC Batching)
    Backend->>Kafka: Publica CellInventoryBatchProcessedEvent (tópico batch.processed.v1)
    Backend-->>UI: 200 OK con registros en estado ACTUALIZADO y toast MSG-SIT-SUC-011
    UI->>Usuario: Presenta resultado con badges ACTUALIZADO y botón Exportar Errores
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Lineamientos de Arquitectura CoE Aplicados
* **Gobierno API REST:** Implementación estricta de verbos HTTP, rutas kebab-case (`/api/v1/celdas/importacion/...`), DTOs camelCase y estructura determinística para responses de éxito y fallo.
* **CoE Seguridad & DevSecOps:** Verificación obligatoria de claims JWT con scope específico `sites:cells:edit`, saneamiento de entradas CSV previniendo inyecciones de fórmulas y auditoría inmutable de autoría en base de datos.
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.jumper.batch.updated.count`, `cell.jumper.batch.skipped.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución, plantilla y catálogo de jumpers.
  - [x] Reglas de tolerancia As-Is (metros, redondeo >= 0.5, límite 9999.99 m) formalizadas (`RN-SIT-120`, `RN-SIT-232`).
  - [x] Regla de aislamiento sin recálculo de RF aprobada (`RN-SIT-121`).
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización de jumpers.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
