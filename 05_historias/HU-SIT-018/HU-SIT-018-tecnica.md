---
id: HU-SIT-018
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-018 -- Especificación Técnica: Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 4: "Editar celdas: Banda Frecuencia y Número Portadora"** dentro del Asistente de Carga Masiva de `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en la base de datos, la fila es rechazada de inmediato con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación Estricta contra Catálogos Maestros (`RN-SIT-111`):** Validar que los valores informados para `Banda Frecuencia` y `Número Portadora` existan activamente en las tablas maestras `bandas_frecuencia` y `portadoras` precargadas en ElastiCache Redis. Si no existen, rechaza con `MSG-SIT-ERR-081` o `MSG-SIT-ERR-082`.
3. **Universalidad Tecnológica de Bandas (`RN-SIT-230`):** No restringir la asociación de bandas según la tecnología de la celda. Permitir que cualquier banda existente en catálogo sea asignada válidamente a celdas `LTE`, `GSM`, `UMTS`, `CAMBIUM` o `NR` bajo el comportamiento As-Is.
4. **Independencia Operativa Banda vs. Modelo Antena (`RN-SIT-229`):** No ejecutar validaciones cruzadas de compatibilidad entre la nueva banda asignada y el modelo de antena preexistente instalado en la celda.
5. **Dependencia Condicional Tecnológica para UMTS (`RN-SIT-112`):** Si la celda pertenece a la tecnología `UMTS`, validar obligatoriamente que `numero_portadora` no sea nulo ni vacío (`MSG-SIT-ERR-083`).
6. **Motor Algorítmico de Recálculo Síncrono de RF (`RN-SIT-113`):** Al detectar una alteración en `banda_frecuencia`, invocar de forma síncrona al componente `RfEngineeringCalculator`:
   - Deducir la Ganancia de Antena nominal (dBi) y Amplitud Beam (grados) para la nueva frecuencia a partir de la tabla de patrones de antena.
   - Computar el nuevo valor de Potencia Efectiva Irradiada (PIRE):  
     $$\text{PIRE} = \text{potencia} + \text{gananciaAntena} - \text{perdidaConector}$$
7. **Aislamiento Estricto de Escritura (`RN-SIT-114`):** Actualizar exclusivamente las columnas `banda_frecuencia` y `numero_portadora` en la entidad `celdas`, y persistir los derivados electromagnéticos calculados en `antenas_celda`. No mutar ningún otro atributo de la estación.
8. **Detección y Omisión Segura de Filas Sin Cambios (`RN-SIT-105`):** Comparar los valores provistos con el estado actual en base de datos. Si una fila válida no altera la banda ni la portadora, catalogarla como `SIN_CAMBIOS` y omitir transacciones innecesarias de escritura en BD.
9. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
10. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_BANDA_PORTADORA"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de bandas y antenas. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para catálogos maestros de `bandas_frecuencia`, `portadoras` y patrones de antena (TTL: 12 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`CELL-BAND-INVALID`** | Banda no existe en catálogo maestro | Fila rechazada con badge `ERROR` | Validación en memoria contra catálogo en caché emitiendo `MSG-SIT-ERR-081`. |
| **`CELL-CARRIER-INVALID`** | Portadora no existe en catálogo maestro | Fila rechazada con badge `ERROR` | Validación en memoria contra catálogo en caché emitiendo `MSG-SIT-ERR-082`. |
| **`CELL-UMTS-CARRIER-MANDATORY`** | Celda UMTS sin número de portadora | Fila rechazada con badge `ERROR` | Regla condicional en backend emitiendo `MSG-SIT-ERR-083`. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Fila individual aislada | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-081: Banda de frecuencia no válida según catálogo maestro.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-082: Número de portadora no válido según catálogo maestro.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-083: Portadora es obligatoria para celdas UMTS y no puede ser nula.`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS_BANDA_PORTADORA`.
2. `CellFrequencyBatchService` procesa el stream del archivo:
   - **Mapeo de Columnas:** Extrae `Celda`, `Banda Frecuencia` y `Número Portadora`.
   - **Verificación de Existencia (`RN-SIT-107`):** Consulta la base de datos o caché Redis por `codigo_celda`. Si no existe, rechaza con `MSG-SIT-ERR-078`.
   - **Validación de Catálogos (`RN-SIT-111`):**
     * Si `bandaFrecuencia` fue informada, valida su existencia en el set `catalog:bandas_frecuencia`. Si no coincide, rechaza con `MSG-SIT-ERR-081`.
     * Si `numeroPortadora` fue informada, valida su existencia en `catalog:portadoras`. Si no coincide, rechaza con `MSG-SIT-ERR-082`.
   - **Permisividad Tecnológica y de Antena (`RN-SIT-229`, `RN-SIT-230`):** No valida si la banda corresponde a la tecnología ni si cae en el rango del modelo de antena; permite la asociación continua.
   - **Validación Condicional UMTS (`RN-SIT-112`):** Si la tecnología de la celda es `UMTS`, verifica que la portadora resultante no sea nula. De ser nula, marca `ERROR` con `MSG-SIT-ERR-083`.
   - **Preservación ante Blancos (`RN-SIT-103`):** Si un campo viene en blanco, retiene el valor vigente en BD.
   - **Recálculo de Ingeniería RF (`RN-SIT-113`):** Si la banda difiere de la actual en BD:
     * Invoca `RfEngineeringCalculator` para computar nueva Ganancia, Amplitud Beam y $\text{PIRE} = \text{potencia} + \text{ganancia} - \text{perdida}$.
   - **Detección de Delte (`RN-SIT-105`):** Si ni la banda ni la portadora cambian frente a BD, cataloga la fila como `SIN_CAMBIOS`.
   - Si no hay errores y existen deltas, asigna badge `OK` e incluye el `pireCalculado` en el DTO de respuesta.
3. Registra el lote temporal en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Confirmación y Persistencia (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellFrequencyBatchService` abre una transacción `@Transactional`:
   - Recupera exclusivamente las filas del lote con estado `OK`.
   - Ejecuta sentencia `UPDATE celdas SET banda_frecuencia = :bf, numero_portadora = :np, origen = 'carga masiva', usuario_modificacion = :usr, fecha_modificacion = NOW() WHERE codigo_celda = :cod` mediante JDBC Batching.
   - Si hubo recálculo de RF por cambio de banda, ejecuta en lote: `UPDATE antenas_celda SET ganancia_antena = :ga, amplitud_beam = :ab, pire = :pi WHERE codigo_celda = :cod`.
   - Registra en `auditoria_celdas` la bitácora histórica de valores anteriores y nuevos.
3. Actualiza el lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el balance final y registros en estado `ACTUALIZADO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS_BANDA_PORTADORA` | Valida archivo de 3 columnas contra catálogos, UMTS y recalcula PIRE. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste en BD las filas `OK` actualizando banda, portadora y derivados en antenas. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_BANDA_PORTADORA` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV con 3 columnas (`Celda`, `Banda Frecuencia`, `Número Portadora`). |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con las celdas rechazadas y su causa de error. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS_BANDA_PORTADORA`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas al estado actual en BD. |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].bandaFrecuencia` | String | Sí | Banda informada o retenida. |
| `previsualizacion[].numeroPortadora` | String | Sí | Portadora informada o retenida. |
| `previsualizacion[].recalculoRf` | Boolean | No | Indica si se disparó recálculo de PIRE/Ganancia. |
| `previsualizacion[].pireCalculado` | Decimal | Sí | Nuevo PIRE en dBm si hubo recálculo; null si no aplica. |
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
| `celdasActualizadas[].bandaFrecuencia` | String | No | Nueva banda consolidada en BD. |
| `celdasActualizadas[].numeroPortadora` | String | Sí | Nueva portadora consolidada en BD. |
| `celdasActualizadas[].pire` | Decimal | No | PIRE consolidado en antena. |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "e1f4b2d3-5c63-4d9a-0e21-78f9a0b1c2d3",
  "tipoOperacion": "EDITAR_CELDAS_BANDA_PORTADORA",
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosConError": 1,
  "registrosSinCambios": 1,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "bandaFrecuencia": "700",
      "numeroPortadora": "1",
      "recalculoRf": true,
      "pireCalculado": 59.20,
      "gananciaAntena": 17.50,
      "amplitudBeam": 65.00,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "bandaFrecuencia": "700",
      "numeroPortadora": "2",
      "recalculoRf": true,
      "pireCalculado": 58.50,
      "gananciaAntena": 17.50,
      "amplitudBeam": 65.00,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193384",
      "bandaFrecuencia": "850",
      "numeroPortadora": null,
      "recalculoRf": false,
      "pireCalculado": null,
      "gananciaAntena": null,
      "amplitudBeam": null,
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-083: Portadora es obligatoria para celdas UMTS y no puede ser nula."
    },
    {
      "numeroFila": 4,
      "codigoCelda": "C000193385",
      "bandaFrecuencia": "850",
      "numeroPortadora": "1",
      "recalculoRf": false,
      "pireCalculado": null,
      "gananciaAntena": null,
      "amplitudBeam": null,
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Edición de Banda y Portadora (`/ejecutar`)
```json
{
  "batchId": "e1f4b2d3-5c63-4d9a-0e21-78f9a0b1c2d3",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 4,
  "registrosActualizados": 2,
  "registrosOmitidos": 2,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "bandaFrecuencia": "700",
      "numeroPortadora": "1",
      "pire": 59.20,
      "estadoOperacion": "ACTUALIZADO"
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "bandaFrecuencia": "700",
      "numeroPortadora": "2",
      "pire": 58.50,
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/e1f4b2d3-5c63-4d9a-0e21-78f9a0b1c2d3"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación de Estructura o Catálogo
```json
{
  "timestamp": "2026-10-22T19:45:10Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-081: Banda de frecuencia no válida según catálogo maestro.",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T19:45:12Z",
  "status": 403,
  "error": "Forbidden",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-003: Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar Celdas'.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

### 7.5 Response HTTP 404 Not Found: Lote No Encontrado
```json
{
  "timestamp": "2026-10-22T19:45:15Z",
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
  "timestamp": "2026-10-22T19:45:18Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la actualización masiva de banda y portadora.",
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
  "eventId": "a1b2c3d4-7e8f-0a12-34b5-c6d7e8f9a0b1",
  "batchId": "e1f4b2d3-5c63-4d9a-0e21-78f9a0b1c2d3",
  "operationType": "EDITAR_CELDAS_BANDA_PORTADORA",
  "totalRecords": 4,
  "successRecords": 2,
  "failedRecords": 1,
  "skippedRecords": 1,
  "cellsUpdated": ["C000193382", "C000193383"],
  "executedBy": "ivan.araujo@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T19:45:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: celdas (Columnas de banda de frecuencia y portadora impactadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(10) PRIMARY KEY, -- Clave principal: C00000000X
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico),
    sector_fisico INT NOT NULL,
    sector_logico INT,
    banda_frecuencia VARCHAR(16) NOT NULL REFERENCES bandas_frecuencia(codigo_banda),
    tecnologia VARCHAR(16) NOT NULL,
    numero_portadora VARCHAR(32) REFERENCES portadoras(codigo_portadora),
    eutran BIGINT,
    ci_sac INT,
    enodeb BIGINT,
    estado_servicio VARCHAR(32) NOT NULL DEFAULT 'En servicio',
    fecha_puesta_servicio DATE NOT NULL,
    nombre_nodo VARCHAR(128) NOT NULL,
    modelo_equipo VARCHAR(64) NOT NULL,
    subtipo_ebc VARCHAR(64) NOT NULL,
    controlador VARCHAR(64),
    lac_tac INT,
    codigo_cruce VARCHAR(32),
    arfcn VARCHAR(200),
    origen VARCHAR(32) NOT NULL DEFAULT 'carga masiva',
    usuario_creacion VARCHAR(128) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(128),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT chk_umts_portadora CHECK (
        tecnologia <> 'UMTS' OR numero_portadora IS NOT NULL
    )
);

CREATE INDEX IF NOT EXISTS idx_celdas_banda ON celdas(banda_frecuencia);
CREATE INDEX IF NOT EXISTS idx_celdas_portadora ON celdas(numero_portadora);

-- =============================================================================
-- TABLA: antenas_celda (Impactada por recálculo automático de PIRE)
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
    perdida_conector NUMERIC(5, 2) NOT NULL,
    potencia NUMERIC(5, 2) NOT NULL,
    ganancia_antena NUMERIC(5, 2),
    amplitud_beam NUMERIC(5, 2),
    pire NUMERIC(6, 2)
);

CREATE INDEX IF NOT EXISTS idx_antenas_celda ON antenas_celda(codigo_celda);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Ingeniero RF / Planificador
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona "Editar celdas: Banda Frecuencia y Número Portadora" y sube CSV
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y scope sites:cells:edit
    Backend->>Backend: Parsea las 3 columnas (Celda, Banda Frecuencia, Número Portadora)
    loop Por cada fila en el archivo CSV
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe en inventario
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe
            Backend->>DB: Valida banda en bandas_frecuencia (RN-SIT-111)
            alt Banda no existe en catálogo
                Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-081)
            else Banda válida
                Backend->>DB: Valida portadora en catálogo portadoras
                alt Portadora inválida
                    Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-082)
                else Portadora válida o en blanco
                    alt Celda UMTS sin portadora (RN-SIT-112)
                        Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-083)
                    else Consistente
                        alt Valores idénticos a los vigentes en BD (RN-SIT-105)
                            Backend->>Backend: Marca fila como SIN_CAMBIOS
                        else Valores con deltas
                            Backend->>Backend: Invoca RfEngineeringCalculator -> Recalcula Ganancia, Beam y PIRE (RN-SIT-113)
                            Backend->>Backend: Marca fila como OK con nuevo PIRE
                        end
                    end
                end
            end
        end
    end
    Backend->>DB: Guarda estado preliminar en lotes_carga_masiva
    Backend-->>UI: 200 OK con grilla y previsualización (badges OK / ERROR / SIN_CAMBIOS)
    UI->>Usuario: Muestra Grilla con nuevo PIRE calculado y habilita botón Confirmar

    Usuario->>UI: Clic en botón "Confirmar e importar" (Paso 3)
    UI->>APIGW: POST /api/v1/celdas/importacion/ejecutar { batchId }
    APIGW->>Backend: Despacha confirmación de persistencia
    Backend->>DB: Inicia @Transactional
    loop Por cada fila con estado OK
        Backend->>DB: UPDATE celdas SET banda_frecuencia = :bf, numero_portadora = :np, origen = 'carga masiva'
        Backend->>DB: UPDATE antenas_celda SET ganancia_antena = :ga, amplitud_beam = :ab, pire = :pi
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
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.frequency.batch.updated.count`, `cell.rf.recalculated.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución y plantilla de banda/portadora.
  - [x] Regla de universalidad tecnológica de bandas formalizada (`RN-SIT-230`).
  - [x] Regla de independencia operativa banda vs. antena formalizada (`RN-SIT-229`).
  - [x] Algoritmo de recálculo derivado de PIRE validado formalmente (`RN-SIT-113`).
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de recálculo de RF y actualización.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
