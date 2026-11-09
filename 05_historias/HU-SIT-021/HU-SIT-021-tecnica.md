---
id: HU-SIT-021
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-021 -- Especificación Técnica: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 7: "Editar celdas: Pérdida Conector"** dentro del Asistente de Carga Masiva en `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en la base de datos, la fila es rechazada de inmediato con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación de Rango Numérico Estricto (`RN-SIT-122`, `RN-SIT-233`):**
   - Para calificar como actualización efectiva, el valor ingresado debe ser un número decimal estrictamente mayor a `0` (`> 0`) y no exceder `999.99` dB.
   - Cualquier valor superior a 999.99 conlleva el rechazo de la fila con `MSG-SIT-ERR-075` o `MSG-SIT-ERR-088`.
3. **Preservación por Cero, Vacío o "null" (`RN-SIT-103`, `RN-SIT-104`, `RN-SIT-122`, `RN-SIT-233`):** Si en el archivo se coloca el valor `0`, se omite la columna o se incluye el literal `"null"`, el microservicio interpreta la instrucción como no modificación, preservando intacto el valor preexistente en la base de datos y marcando la fila como `SIN_CAMBIOS`.
4. **Recálculo Síncrono de Parámetros de Radiofrecuencia (`RN-SIT-123`):**
   - Al modificarse la pérdida de conector, el servicio recalcula de forma síncrona la Potencia Efectiva Irradiada aplicando la ecuación de balance de enlace:  
     `pire = potencia + ganancia_antena - perdida_conector`
   - El nuevo valor de `pire` se persiste en `antenas_celda` con tipo `NUMERIC(6,2)`.
5. **Aislamiento Total de Atributos (`RN-SIT-124`):** Ninguna otra variable de la celda (potencia, azimut, tilts, modelo de antena, equipo, sectores, frecuencias) es modificada más allá del valor de atenuación y su correspondiente recálculo de PIRE.
6. **Detección y Omisión Segura de Filas Sin Cambios (`RN-SIT-105`):** Comparar el valor de atenuación informado contra la base de datos. Si no hay deltas, catalogar la fila como `SIN_CAMBIOS` y omitir escrituras redundantes.
7. **Persistencia Transaccional Coordinada:** Ejecutar actualización en bloque (JDBC Batching, `batch_size = 100`) sobre la tabla `antenas_celda` bajo una única frontera `@Transactional`.
8. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
9. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_PERDIDA_CONECTOR"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de atenuación y PIRE en `antenas_celda`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación de existencia de celdas activas (TTL: 2 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`CONNECTOR-LOSS-OUT-OF-RANGE`** | Pérdida supera límite de 999.99 dB | Fila rechazada con badge `ERROR` | Validación de rango numérico emitiendo `MSG-SIT-ERR-075` / `MSG-SIT-ERR-088`. |
| **`CONNECTOR-LOSS-FORMAT-INVALID`** | Valor alfabético o no parseable a decimal | Fila rechazada con badge `ERROR` | Validación de formato numérico emitiendo `MSG-SIT-ERR-089`. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Fila individual aislada | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-075: Valor fuera de rango permitido: 999.99`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-088: Pérdida Conector: Valor fuera de rango permitido (-999.99 a 999.99): {valor}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-089: Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: {valor}`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS_PERDIDA_CONECTOR`.
2. `CellConnectorLossBatchService` procesa el stream del archivo:
   - **Mapeo de Columnas:** Extrae `Celda` y `Pérdida Conector`.
   - **Verificación de Existencia (`RN-SIT-107`):** Consulta la base de datos o caché Redis por `codigo_celda`. Si no existe, rechaza con `MSG-SIT-ERR-078`.
   - **Tratamiento de Cero, Vacío o "null" (`RN-SIT-103`, `RN-SIT-104`, `RN-SIT-122`, `RN-SIT-233`):** Si el valor es `0`, cadena vacía o `"null"`, marca la fila como `SIN_CAMBIOS` reteniendo el valor vigente en base de datos.
   - **Validación de Formato y Límite Técnico (`RN-SIT-096`, `RN-SIT-122`, `RN-SIT-233`):**
     * Valida que sea parseable a decimal (`BigDecimal`, scale 2). Si no, rechaza con `MSG-SIT-ERR-089`.
     * Valida que no supere `999.99`. Si supera, rechaza con `MSG-SIT-ERR-075`.
   - **Detección de Delta (`RN-SIT-105`):** Si el valor provisto coincide con el registrado en base de datos, marca la fila como `SIN_CAMBIOS`.
   - Si no hay errores y existen deltas, asigna badge `OK`.
3. Registra el lote temporal en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Confirmación, Persistencia y Recálculo (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellConnectorLossBatchService` abre una transacción `@Transactional`:
   - Recupera exclusivamente las filas del lote con estado `OK`.
   - Recupera para cada celda la `potencia` y `ganancia_antena` de `antenas_celda`.
   - Ejecuta el recálculo síncrono del PIRE (`RN-SIT-123`):  
     `pire = potencia.add(gananciaAntena).subtract(nuevaPerdidaConector)`
   - Ejecuta sentencia en bloque sobre `antenas_celda`:  
     `UPDATE antenas_celda SET perdida_conector = :pc, pire = :pi WHERE codigo_celda = :cod`.
   - Actualiza en `celdas` la marca de trazabilidad: `origen = 'carga masiva'`, `usuario_modificacion = :usr`, `fecha_modificacion = NOW()`.
   - Registra en `auditoria_celdas` la bitácora histórica de valores modificados (pérdida anterior vs nueva, PIRE anterior vs nuevo).
3. Actualiza el lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el balance final y registros en estado `ACTUALIZADO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS_PERDIDA_CONECTOR` | Valida archivo de 2 columnas, formato decimal, rango (>0 y <=999.99) y preservación. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste filas `OK`, recalcula síncronamente el PIRE y actualiza `antenas_celda`. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_PERDIDA_CONECTOR` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV con 2 columnas (`Celda`, `Pérdida Conector`). |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con las celdas rechazadas y su causa de error. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS_PERDIDA_CONECTOR`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas o preservadas (0/"null"). |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].perdidaConector` | Decimal | Sí | Valor de pérdida validado en dB. |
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
| `celdasActualizadas[].perdidaConector` | Decimal | Sí | Nuevo valor de pérdida persistido (dB). |
| `celdasActualizadas[].pireCalculado` | Decimal | Sí | Nuevo valor de PIRE recalculado (dBm). |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "c4d5e6f7-a8b9-0c1d-2e3f-4a5b6c7d8e9f",
  "tipoOperacion": "EDITAR_CELDAS_PERDIDA_CONECTOR",
  "totalRegistros": 4,
  "registrosValidos": 1,
  "registrosConError": 1,
  "registrosSinCambios": 2,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "perdidaConector": 1.50,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "perdidaConector": 0.00,
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193384",
      "perdidaConector": 1200.50,
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-075: Valor fuera de rango permitido: 999.99"
    },
    {
      "numeroFila": 4,
      "codigoCelda": "C000193385",
      "perdidaConector": 2.50,
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Pérdida de Conector (`/ejecutar`)
```json
{
  "batchId": "c4d5e6f7-a8b9-0c1d-2e3f-4a5b6c7d8e9f",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 4,
  "registrosActualizados": 1,
  "registrosOmitidos": 3,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "perdidaConector": 1.50,
      "pireCalculado": 59.50,
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/c4d5e6f7-a8b9-0c1d-2e3f-4a5b6c7d8e9f"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación o Rango
```json
{
  "timestamp": "2026-10-22T20:25:10Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-089: Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: dos dB",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T20:25:12Z",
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
  "timestamp": "2026-10-22T20:25:15Z",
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
  "timestamp": "2026-10-22T20:25:20Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la actualización de atenuación y recálculo de PIRE.",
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
  "eventId": "d4e5f6a7-8b9c-0d1e-2f3a-4b5c6d7e8f9a",
  "batchId": "c4d5e6f7-a8b9-0c1d-2e3f-4a5b6c7d8e9f",
  "operationType": "EDITAR_CELDAS_PERDIDA_CONECTOR",
  "totalRecords": 4,
  "successRecords": 1,
  "failedRecords": 1,
  "skippedRecords": 2,
  "cellsUpdated": ["C000193382"],
  "executedBy": "marcos.ramirez@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T20:25:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: antenas_celda (Columnas de pérdida de conector y PIRE impactadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS antenas_celda (
    id_antena BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(10) NOT NULL REFERENCES celdas(codigo_celda) ON DELETE CASCADE,
    modelo_antena VARCHAR(64) NOT NULL,
    tilt_mecanico NUMERIC(5, 2) NOT NULL,
    tilt_electrico NUMERIC(5, 2) NOT NULL,
    altura_antena NUMERIC(5, 2) NOT NULL,
    azimuth BIGINT NOT NULL,
    modelo_jumper VARCHAR(64) NOT NULL,
    longitud_jumper INT NOT NULL,
    perdida_conector NUMERIC(5, 2) NOT NULL, -- Rango: [0.00..999.99]
    potencia NUMERIC(5, 2) NOT NULL,         -- En dBm
    ganancia_antena NUMERIC(5, 2),          -- En dBi
    amplitud_beam NUMERIC(5, 2),
    pire NUMERIC(6, 2),                     -- PIRE = Potencia + Ganancia - Pérdida
    CONSTRAINT chk_perdida_conector_rango CHECK (perdida_conector BETWEEN 0.00 AND 999.99),
    CONSTRAINT chk_pire_coherencia CHECK (pire IS NULL OR pire BETWEEN -999.99 AND 9999.99)
);

CREATE INDEX IF NOT EXISTS idx_antenas_perdida_conector ON antenas_celda(perdida_conector);
CREATE INDEX IF NOT EXISTS idx_antenas_pire ON antenas_celda(pire);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Ingeniero RF / Optimización
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona opción Pérdida Conector y sube CSV (2 columnas)
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y scope sites:cells:edit
    Backend->>Backend: Parsea las 2 columnas (Celda, Pérdida Conector)
    loop Por cada fila en el archivo CSV
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe en inventario
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe
            alt Valor es 0, vacío o "null" (RN-SIT-103, RN-SIT-104)
                Backend->>Backend: Marca fila como SIN_CAMBIOS (Preserva valor actual RN-SIT-122)
            else Valor informado (> 0)
                alt Formato no es decimal válido (RN-SIT-096)
                    Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-089)
                else Formato decimal válido
                    alt Pérdida mayor a 999.99 dB (RN-SIT-122, RN-SIT-233)
                        Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-075)
                    else Pérdida en rango (> 0 y <= 999.99)
                        alt Valor idéntico al vigente en BD (RN-SIT-105)
                            Backend->>Backend: Marca fila como SIN_CAMBIOS
                        else Valor con delta
                            Backend->>Backend: Marca fila como OK (Programada para recálculo de PIRE RN-SIT-123)
                        end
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
        Backend->>DB: Recupera potencia y ganancia_antena de la celda
        Backend->>Backend: Calcula pire = potencia + ganancia_antena - perdida_conector (RN-SIT-123)
        Backend->>DB: UPDATE antenas_celda SET perdida_conector = :pc, pire = :pi WHERE codigo_celda = :cod
        Backend->>DB: UPDATE celdas SET origen = 'carga masiva', fecha_modificacion = NOW() WHERE codigo_celda = :cod
        Backend->>DB: INSERT INTO auditoria_celdas (perdida_ant vs perdida_nueva, pire_ant vs pire_nuevo)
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
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.connector_loss.batch.updated.count`, `cell.connector_loss.batch.skipped.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución y plantilla de pérdida de conector.
  - [x] Reglas de tolerancia As-Is (actualización > 0 y <= 999.99 dB, preservación ante 0/"null") formalizadas (`RN-SIT-122`, `RN-SIT-233`).
  - [x] Fórmula de recálculo obligatorio de balance de enlace PIRE aprobada (`RN-SIT-123`).
  - [x] Regla de aislamiento total de RF aprobada (`RN-SIT-124`).
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de cálculo electromagnético y persistencia.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
