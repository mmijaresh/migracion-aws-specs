---
id: HU-SIT-019
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-019 -- Especificación Técnica: Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 5: "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"** dentro del Asistente de Carga Masiva de `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en la base de datos, la fila es rechazada de inmediato con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación Estricta de Tipos Numéricos (`RN-SIT-116`):**
   - `EUTRAN`, `Cell ID / CI-SAC` y `Azimuth`: deben ser parseables como números enteros positivos (`Long` / `Integer`). Rechaza decimales, comas o caracteres alfabéticos (`MSG-SIT-ERR-084`).
   - `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena`: deben ser parseables como números decimales de precisión fija (`BigDecimal` con scale 2) utilizando punto (`.`) como separador decimal (`MSG-SIT-ERR-085`).
3. **Control de Tolerancias Técnicas y Rangos Máximos As-Is (`RN-SIT-115`, `RN-SIT-231`):**
   - `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena`: admiten valores hasta un límite máximo de `999.99`. No se imponen restricciones operativas acotadas de RF (ej. [-15° a +15°]).
   - `EUTRAN`, `Cell ID` y `Azimuth`: admiten valores enteros hasta un límite máximo de `999999999`. Para el campo `Azimuth`, no se restringe la validación al ángulo geográfico estándar de `[0° a 360°]`.
   - Cualquier valor que supere estos límites es rechazado con `MSG-SIT-ERR-087`.
4. **Validación Condicional por Tecnología (`RN-SIT-117`):**
   - Celdas `LTE`: el campo `eutran` no puede ser nulo ni vaciado (`MSG-SIT-ERR-086`).
   - Celdas `GSM` y `UMTS`: el campo `ci_sac` es requerido y no puede ser nulo.
   - Campos no informados (en blanco) retienen intacto su valor preexistente en base de datos (`RN-SIT-103`).
5. **Aislamiento Funcional e Independencia de Cálculos de RF (`RN-SIT-118`):** Esta operación modifica exclusivamente los identificadores lógicos y las variables de inclinación/orientación física de la antena. No altera potencias, pérdidas, bandas ni modelos de antena, por lo que **no dispara recálculos** de Potencia Efectiva Irradiada (PIRE), ganancia ni ancho de haz.
6. **Persistencia Transaccional Coordinada:** Ejecutar actualización en bloque (JDBC Batching, `batch_size = 100`) distribuyendo los atributos en las tablas `celdas` (eutran, ci_sac) y `antenas_celda` (tilt_mecanico, tilt_electrico, altura_antena, azimuth) bajo una única frontera `@Transactional`.
7. **Detección y Omisión Segura de Filas Sin Cambios (`RN-SIT-105`):** Comparar los valores provistos con el estado actual en base de datos. Si una fila válida no altera ningún atributo de los 6 editables, catalogarla como `SIN_CAMBIOS` y omitir transacciones innecesarias de escritura en BD.
8. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
9. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_RADIO_FISICO"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización coordinada de celdas y antenas. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación de existencia de celdas activas (TTL: 2 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`CELL-INTEGER-INVALID`** | EUTRAN, Cell ID o Azimuth contienen letras o decimales | Fila rechazada con badge `ERROR` | Validación en DTO emitiendo `MSG-SIT-ERR-084`. |
| **`CELL-DECIMAL-INVALID`** | Tilts o Altura no son números decimales válidos | Fila rechazada con badge `ERROR` | Validación en DTO emitiendo `MSG-SIT-ERR-085`. |
| **`CELL-OUT-OF-RANGE`** | Valor numérico supera 999.99 o 999999999 | Fila rechazada con badge `ERROR` | Validación en DTO emitiendo `MSG-SIT-ERR-087`. |
| **`CELL-LTE-EUTRAN-MANDATORY`** | Celda LTE con EUTRAN nulo o vaciado | Fila rechazada con badge `ERROR` | Validación condicional de tecnología emitiendo `MSG-SIT-ERR-086`. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Fila individual aislada | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-084: Valor inválido: EUTRAN / Cell ID / Azimuth debe ser un número entero.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-085: Valor inválido: Tilts y Altura deben ser números decimales válidos.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-086: EUTRAN es mandatorio para celdas con tecnología LTE y no puede ser nulo.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-087: Valor fuera de rango permitido: máximo 999.99 para tilts/altura o 999999999 para identificadores/azimut.`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS_RADIO_FISICO`.
2. `CellPhysicalBatchService` procesa el stream del archivo:
   - **Mapeo de Columnas:** Extrae `Celda`, `EUTRAN`, `Cell ID`, `Tilt Mecánico`, `Tilt Eléctrico`, `Altura Antena`, `Azimuth`.
   - **Verificación de Existencia (`RN-SIT-107`):** Consulta la base de datos o caché Redis por `codigo_celda`. Si no existe, rechaza con `MSG-SIT-ERR-078`.
   - **Validación de Tipos y Rangos (`RN-SIT-115`, `RN-SIT-116`, `RN-SIT-231`):**
     * Valida enteros en $[0 \dots 999999999]$ para `eutran`, `ci_sac` y `azimuth`.
     * Valida decimales en $[0.00 \dots 999.99]$ para `tilt_mecanico`, `tilt_electrico` y `altura_antena`.
   - **Validación Tecnológica Condicional (`RN-SIT-117`):** Si la tecnología de la celda es `LTE`, comprueba que `eutran` no sea nulo. Si es `GSM` o `UMTS`, comprueba que `ci_sac` no sea nulo.
   - **Preservación ante Blancos (`RN-SIT-103`):** Si un campo viene en blanco, retiene el valor vigente en BD.
   - **Aislamiento de RF (`RN-SIT-118`):** No invoca al calculador de PIRE; conserva intactos los valores vigentes de radiación.
   - **Detección de Delta (`RN-SIT-105`):** Si ninguno de los 6 atributos difiere del estado actual en BD, cataloga la fila como `SIN_CAMBIOS`.
   - Si no hay errores y existen deltas, asigna badge `OK`.
3. Registra el lote temporal en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Confirmación y Persistencia (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellPhysicalBatchService` abre una transacción `@Transactional`:
   - Recupera exclusivamente las filas del lote con estado `OK`.
   - Ejecuta sentencia en bloque sobre la tabla `celdas`:  
     `UPDATE celdas SET eutran = COALESCE(:eutran, eutran), ci_sac = COALESCE(:ciSac, ci_sac), origen = 'carga masiva', usuario_modificacion = :usr, fecha_modificacion = NOW() WHERE codigo_celda = :cod`.
   - Ejecuta sentencia en bloque sobre `antenas_celda`:  
     `UPDATE antenas_celda SET tilt_mecanico = COALESCE(:tm, tilt_mecanico), tilt_electrico = COALESCE(:te, tilt_electrico), altura_antena = COALESCE(:alt, altura_antena), azimuth = COALESCE(:az, azimuth) WHERE codigo_celda = :cod`.
   - Registra en `auditoria_celdas` la bitácora histórica de valores modificados.
3. Actualiza el lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el balance final y registros en estado `ACTUALIZADO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS_RADIO_FISICO` | Valida archivo de 7 columnas, tipos enteros/decimales y límites técnicos. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste en BD las filas `OK` actualizando coordinadamente celdas y antenas. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_RADIO_FISICO` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV con 7 columnas del bloque físico. |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con las celdas rechazadas y su causa de error. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS_RADIO_FISICO`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas al estado actual en BD. |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].tiltMecanico` | Decimal | Sí | Tilt mecánico validado. |
| `previsualizacion[].tiltElectrico` | Decimal | Sí | Tilt eléctrico validado. |
| `previsualizacion[].alturaAntena` | Decimal | Sí | Altura de antena validada. |
| `previsualizacion[].azimuth` | Integer | Sí | Azimut validado. |
| `previsualizacion[].eutran` | Integer | Sí | Identificador EUTRAN validado. |
| `previsualizacion[].cellId` | Integer | Sí | Identificador Cell ID validado. |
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
| `celdasActualizadas[].tiltMecanico` | Decimal | Sí | Nuevo tilt mecánico persistido. |
| `celdasActualizadas[].azimuth` | Integer | Sí | Nuevo azimut persistido. |
| `celdasActualizadas[].eutran` | Integer | Sí | Nuevo EUTRAN persistido. |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "f2a5c3e4-6d74-4e9b-1f32-89a0b1c2d3e4",
  "tipoOperacion": "EDITAR_CELDAS_RADIO_FISICO",
  "totalRegistros": 4,
  "registrosValidos": 2,
  "registrosConError": 1,
  "registrosSinCambios": 1,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "tiltMecanico": 2.50,
      "tiltElectrico": 4.00,
      "alturaAntena": 32.50,
      "azimuth": 180,
      "eutran": 1234567,
      "cellId": 12,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "tiltMecanico": 45.00,
      "tiltElectrico": 25.50,
      "alturaAntena": 40.00,
      "azimuth": 720,
      "eutran": 7654321,
      "cellId": 14,
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193384",
      "tiltMecanico": 1200.50,
      "tiltElectrico": null,
      "alturaAntena": null,
      "azimuth": null,
      "eutran": null,
      "cellId": null,
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-087: Valor fuera de rango permitido: máximo 999.99 para tilts/altura o 999999999 para identificadores/azimut."
    },
    {
      "numeroFila": 4,
      "codigoCelda": "C000193385",
      "tiltMecanico": 2.00,
      "tiltElectrico": 2.00,
      "alturaAntena": 30.00,
      "azimuth": 90,
      "eutran": 1111111,
      "cellId": 1,
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Edición Física (`/ejecutar`)
```json
{
  "batchId": "f2a5c3e4-6d74-4e9b-1f32-89a0b1c2d3e4",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 4,
  "registrosActualizados": 2,
  "registrosOmitidos": 2,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "tiltMecanico": 2.50,
      "azimuth": 180,
      "eutran": 1234567,
      "estadoOperacion": "ACTUALIZADO"
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "tiltMecanico": 45.00,
      "azimuth": 720,
      "eutran": 7654321,
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/f2a5c3e4-6d74-4e9b-1f32-89a0b1c2d3e4"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación de Estructura o Formato
```json
{
  "timestamp": "2026-10-22T19:50:10Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-084: Valor inválido: EUTRAN / Cell ID / Azimuth debe ser un número entero.",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T19:50:12Z",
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
  "timestamp": "2026-10-22T19:50:15Z",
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
  "timestamp": "2026-10-22T19:50:18Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la actualización masiva de parámetros físicos.",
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
  "eventId": "b2c3d4e5-8f9a-1b23-45c6-d7e8f9a0b1c2",
  "batchId": "f2a5c3e4-6d74-4e9b-1f32-89a0b1c2d3e4",
  "operationType": "EDITAR_CELDAS_RADIO_FISICO",
  "totalRecords": 4,
  "successRecords": 2,
  "failedRecords": 1,
  "skippedRecords": 1,
  "cellsUpdated": ["C000193382", "C000193383"],
  "executedBy": "ivan.araujo@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T19:50:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: celdas (Columnas de identificación lógica eutran y ci_sac impactadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(10) PRIMARY KEY, -- Clave principal: C00000000X
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico),
    sector_fisico INT NOT NULL,
    sector_logico INT,
    banda_frecuencia VARCHAR(16) NOT NULL,
    tecnologia VARCHAR(16) NOT NULL,
    numero_portadora VARCHAR(32),
    eutran BIGINT,                        -- Límite: [0..999999999]
    ci_sac INT,                           -- Límite: [0..999999999]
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
    CONSTRAINT chk_eutran_rango CHECK (eutran IS NULL OR (eutran BETWEEN 0 AND 999999999)),
    CONSTRAINT chk_ci_sac_rango CHECK (ci_sac IS NULL OR (ci_sac BETWEEN 0 AND 999999999))
);

CREATE INDEX IF NOT EXISTS idx_celdas_eutran ON celdas(eutran);
CREATE INDEX IF NOT EXISTS idx_celdas_ci_sac ON celdas(ci_sac);

-- =============================================================================
-- TABLA: antenas_celda (Columnas de inclinación y orientación física impactadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS antenas_celda (
    id_antena BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(10) NOT NULL REFERENCES celdas(codigo_celda) ON DELETE CASCADE,
    modelo_antena VARCHAR(64) NOT NULL,
    tilt_mecanico NUMERIC(5, 2) NOT NULL,  -- Límite: [0.00..999.99]
    tilt_electrico NUMERIC(5, 2) NOT NULL, -- Límite: [0.00..999.99]
    altura_antena NUMERIC(5, 2) NOT NULL,  -- Límite: [0.00..999.99]
    azimuth BIGINT NOT NULL,               -- Límite: [0..999999999]
    modelo_jumper VARCHAR(64) NOT NULL,
    longitud_jumper INT NOT NULL,
    perdida_conector NUMERIC(5, 2) NOT NULL,
    potencia NUMERIC(5, 2) NOT NULL,
    ganancia_antena NUMERIC(5, 2),
    amplitud_beam NUMERIC(5, 2),
    pire NUMERIC(6, 2),
    CONSTRAINT chk_tilt_mecanico_rango CHECK (tilt_mecanico BETWEEN 0.00 AND 999.99),
    CONSTRAINT chk_tilt_electrico_rango CHECK (tilt_electrico BETWEEN 0.00 AND 999.99),
    CONSTRAINT chk_altura_antena_rango CHECK (altura_antena BETWEEN 0.00 AND 999.99),
    CONSTRAINT chk_azimuth_rango CHECK (azimuth BETWEEN 0 AND 999999999)
);

CREATE INDEX IF NOT EXISTS idx_antenas_azimuth ON antenas_celda(azimuth);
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

    Usuario->>UI: Selecciona opción de parámetros físicos y sube CSV
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y scope sites:cells:edit
    Backend->>Backend: Parsea las 7 columnas del bloque físico
    loop Por cada fila en el archivo CSV
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe en inventario
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe
            Backend->>Backend: Valida enteros (eutran, ci_sac, azimuth) (RN-SIT-116)
            alt Formato entero inválido
                Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-084)
            else Formato entero válido
                Backend->>Backend: Valida decimales (tilts, altura) (RN-SIT-116)
                alt Formato decimal inválido
                    Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-085)
                else Formato decimal válido
                    Backend->>Backend: Valida límites (tilts/alt <= 999.99, az/eutran <= 999999999) (RN-SIT-115, RN-SIT-231)
                    alt Límite excedido
                        Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-087)
                    else Límites conformes
                        alt Tecnología LTE y EUTRAN nulo (RN-SIT-117)
                            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-086)
                        else Consistente
                            alt Valores idénticos a los vigentes en BD (RN-SIT-105)
                                Backend->>Backend: Marca fila como SIN_CAMBIOS
                            else Valores con deltas
                                Backend->>Backend: Marca fila como OK (Aislamiento de RF sin recálculo de PIRE RN-SIT-118)
                            end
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
        Backend->>DB: UPDATE celdas SET eutran = :eu, ci_sac = :ci, origen = 'carga masiva'
        Backend->>DB: UPDATE antenas_celda SET tilt_mecanico = :tm, tilt_electrico = :te, altura_antena = :alt, azimuth = :az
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
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.physical.batch.updated.count`, `cell.physical.batch.skipped.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución y plantilla de radio/físico.
  - [x] Reglas de tolerancia As-Is (tilts/altura hasta 999.99, azimut hasta 999999999) formalizadas (`RN-SIT-231`).
  - [x] Regla de aislamiento sin recálculo de RF aprobada (`RN-SIT-118`).
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización física.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
