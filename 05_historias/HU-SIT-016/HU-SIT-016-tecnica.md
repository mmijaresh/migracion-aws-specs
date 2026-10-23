---
id: HU-SIT-016
title: "Especificación Técnica: Carga Masiva: Edición y Actualización Integral de Celdas Existentes"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-016 -- Especificación Técnica: Carga Masiva: Edición y Actualización Integral de Celdas Existentes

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 2: "Editar celdas"** dentro del Asistente de Carga Masiva de `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Exigir y verificar la existencia preexistente de cada celda informada mediante su clave primaria `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en la base de datos, la fila es rechazada de inmediato con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Política Estricta de No Alteración ni Vaciado (`RN-SIT-103`, `RN-SIT-104`):** Implementar lógica de actualización selectiva (*selective patch*) donde las columnas recibidas en blanco, vacías o con el valor literal en texto `"null"` son ignoradas en el mapeo dinámico del statement `UPDATE`. Bajo ninguna circunstancia se limpian ni sobrescriben datos preexistentes válidos en PostgreSQL.
3. **Reasignación Permitida de Sitio (`RN-SIT-225`):** Permitir que el campo `codigo_unico` sea modificado durante la edición masiva. Si el valor provisto difiere del sitio actual, validar contra la tabla maestra `sitios` y, de ser consistente, reasignar la clave foránea del emplazamiento en la celda.
4. **Recálculo Selectivo de Ingeniería RF (`RN-SIT-100`, `RN-SIT-106`):** Detectar si la fila modifica al menos uno de los 4 atributos disparadores (`banda_frecuencia`, `modelo_antena`, `potencia`, `perdida_conector`). De ser así, invocar al motor `RfEngineeringCalculator` para recalcular:
   - Ganancia de Antena en dBi y Amplitud Beam en grados (según tabla de patrones de antena en caché).
   - PIRE (Potencia Efectiva Irradiada): $\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$.  
   Si ninguno de estos 4 campos cambia, se conservan los valores vigentes de ganancia, haz y PIRE sin cómputos redundantes.
5. **Detección y Omisión Segura de Filas Sin Cambios (`RN-SIT-105`):** Comparar los valores provistos con el estado actual en base de datos. Si una fila válida no altera ningún atributo de la celda ni de su antena, catalogarla como `SIN_CAMBIOS` y omitir transacciones innecesarias de escritura en BD.
6. **Desacoplamiento de Auditoría Histórica (`RN-SIT-226`):** El archivo exportable de errores o resultados del Asistente solo reporta el estado operativo (`ACTUALIZADO` o `ERROR`); el historial detallado de auditoría (*Before/After diff*) se registra de forma asíncrona en la tabla `auditoria_celdas` y se expone a través del microservicio de `MANTENIMIENTO > Seguimiento / Auditoría`.
7. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):** Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en los campos de auditoría.
8. **Integración Asíncrona (Apache Kafka MSK):** Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización selectiva de celdas. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para catálogos maestros y metadatos de modelos de antena (TTL: 12 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`CELL-SITE-NOT-FOUND`** | Nuevo `Código Único` no existe en catálogo de sitios | Fila rechazada con badge `ERROR` | Validación en memoria con caché local emitiendo `MSG-SIT-ERR-077`. |
| **`CELL-CATALOG-MISMATCH`** | Atributo modificado no existe en catálogo maestro | Fila rechazada con badge `ERROR` | Validación contra sets en memoria emitiendo mensajes específicos (`MSG-SIT-ERR-081` a `094`). |
| **`CELL-OUT-OF-RANGE`** | Valor numérico excede rango [-999.99 a 999.99] | Fila rechazada con badge `ERROR` | Validación en backend emitiendo `Valor fuera de rango permitido`. |
| **`CELL-TX-ROLLBACK`** | Error concurrente en actualización de fila | Aislamiento a nivel de fila individual | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-077: El identificador base (Código Único / Código de Celda) no existe en la base de datos.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-079: Celda: El código de celda es mandatorio y debe tener el formato alfanumérico C00000000X.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-081: Modelo de antena no válido según catálogo maestro.`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS`.
2. `CellEditBatchService` procesa las filas en memoria:
   - **Clave Primaria Mandatoria:** Extrae `codigoCelda`. Si es nulo, vacío o no existe en la base de datos, rechaza la fila con `MSG-SIT-ERR-078` o `MSG-SIT-ERR-079` (`RN-SIT-107`).
   - **Carga de Estado Actual:** Recupera de base de datos la entidad `Celda` y su `AntenaCelda` correspondiente.
   - **Filtrado de No Vaciado (`RN-SIT-103`, `RN-SIT-104`):** Para cada una de las columnas recibidas, si el valor está en blanco, vacío o es la cadena `"null"`, se descarta de la lista de modificaciones y se retiene el valor actual en BD.
   - **Validación de Reasignación de Sitio (`RN-SIT-225`):** Si se informa un nuevo `codigoUnico`, valida que exista en la tabla `sitios`.
   - **Validación de Catálogos y Rangos:** Aplica reglas únicamente a los campos que presentan modificaciones reales frente a los valores vigentes.
   - **Evaluación de Disparadores RF (`RN-SIT-106`):**
     * Si `bandaFrecuencia`, `modeloAntena`, `potencia` o `perdidaConector` cambian:
       - Consulta patrones en `RfEngineeringCalculator` para deducir nueva Ganancia y Beam Width.
       - Calcula $\text{PIRE} = \text{potencia} + \text{gananciaAntena} - \text{perdidaConector}$.
     * Si ninguno de estos 4 campos varía: conserva el PIRE, Ganancia y Haz preexistentes.
   - **Detección de Filas Sin Cambios (`RN-SIT-105`):** Si ningún campo presenta diferencias respecto a la BD, asigna estado `SIN_CAMBIOS`.
   - Si no hay errores, asigna estado `OK`. Si hay inconsistencias, asigna `ERROR` con la concatenación de mensajes.
3. Persiste el resumen temporal del lote en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización con resumen de conteos (`total`, `validos`, `conErrores`, `sinCambios`).

### 4.3 Pipeline de Confirmación y Persistencia (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellEditBatchService` abre una transacción `@Transactional`:
   - Itera exclusivamente sobre las filas del lote con estado `OK`.
   - Construye la sentencia `UPDATE` dinámica (*selective update*) afectando únicamente los campos modificados.
   - Si hubo reasignación de sitio, actualiza `codigo_unico`.
   - Si hubo recálculo de RF, actualiza `potencia`, `perdida_conector`, `ganancia_antena`, `amplitud_beam` y `pire` en `antenas_celda`.
   - Actualiza metadatos de auditoría: `origen = 'carga masiva'`, `usuario_modificacion = :currentUser`, `fecha_modificacion = NOW()`.
   - Registra en `auditoria_celdas` la bitácora histórica de valores anteriores y nuevos (`RN-SIT-226`).
3. Actualiza el estado del lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el listado de celdas actualizadas (badge `ACTUALIZADO`), omitidas y URL de descarga de errores.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS` | Valida archivo, existencia de celdas, reglas de no vaciado y calcula RF. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste en BD las filas `OK` aplicando actualización selectiva y genera auditoría. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV oficial preconfigurada para edición masiva. |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con el reporte de celdas rechazadas y su causa. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas al estado actual en BD. |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].codigoUnico` | String | Sí | Código de estación (nuevo si hubo reasignación). |
| `previsualizacion[].estadoVerificacion` | String | No | Valores: `OK`, `ERROR`, `SIN_CAMBIOS`. |
| `previsualizacion[].recalculoRf` | Boolean | No | Indica si se disparó recálculo de PIRE/Ganancia. |
| `previsualizacion[].pireCalculado` | Decimal | Sí | Nuevo PIRE en dBm si hubo recálculo; null si no aplica. |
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
| `celdasActualizadas[].codigoUnico` | String | No | Sitio asignado tras la operación. |
| `celdasActualizadas[].estadoServicio` | String | No | Estado de servicio vigente en BD. |
| `celdasActualizadas[].pire` | Decimal | No | PIRE consolidado en BD. |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "c5a1d7f2-3b48-4e9a-8c12-78d9e0f1a2b3",
  "tipoOperacion": "EDITAR_CELDAS",
  "totalRegistros": 3,
  "registrosValidos": 1,
  "registrosConError": 1,
  "registrosSinCambios": 1,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "codigoUnico": "LI07185",
      "estadoVerificacion": "OK",
      "recalculoRf": true,
      "pireCalculado": 59.20,
      "gananciaAntena": 17.50,
      "amplitudBeam": 65.00,
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000999999",
      "codigoUnico": "LI07185",
      "estadoVerificacion": "ERROR",
      "recalculoRf": false,
      "pireCalculado": null,
      "gananciaAntena": null,
      "amplitudBeam": null,
      "detalleError": "MSG-SIT-ERR-078: Celda no existe en el sistema."
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193380",
      "codigoUnico": "LI07185",
      "estadoVerificacion": "SIN_CAMBIOS",
      "recalculoRf": false,
      "pireCalculado": null,
      "gananciaAntena": null,
      "amplitudBeam": null,
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Edición (`/ejecutar`)
```json
{
  "batchId": "c5a1d7f2-3b48-4e9a-8c12-78d9e0f1a2b3",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 3,
  "registrosActualizados": 1,
  "registrosOmitidos": 2,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "codigoUnico": "LI07185",
      "estadoServicio": "En servicio",
      "pire": 59.20,
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/c5a1d7f2-3b48-4e9a-8c12-78d9e0f1a2b3"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación de Estructura
```json
{
  "timestamp": "2026-10-22T19:35:10Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-079: Celda: El código de celda es mandatorio y debe tener el formato alfanumérico C00000000X.",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T19:35:12Z",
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
  "timestamp": "2026-10-22T19:35:15Z",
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
  "timestamp": "2026-10-22T19:35:18Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la actualización masiva de celdas.",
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
  "eventId": "e8d2a1b4-5c63-4d7e-9f01-23a4b5c6d7e8",
  "batchId": "c5a1d7f2-3b48-4e9a-8c12-78d9e0f1a2b3",
  "operationType": "EDITAR_CELDAS",
  "totalRecords": 3,
  "successRecords": 1,
  "failedRecords": 1,
  "skippedRecords": 1,
  "cellsUpdated": ["C000193382"],
  "siteReassignments": [
    {
      "codigoCelda": "C000193382",
      "previousSite": "LI07185",
      "newSite": "LI07185"
    }
  ],
  "executedBy": "ivan.araujo@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T19:35:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: celdas (Entidad principal de inventario celular)
-- =============================================================================
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(10) PRIMARY KEY, -- Clave principal: C00000000X
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico),
    sector_fisico INT NOT NULL,
    sector_logico INT,
    banda_frecuencia VARCHAR(16) NOT NULL,
    tecnologia VARCHAR(16) NOT NULL,
    numero_portadora VARCHAR(32),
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
    CONSTRAINT chk_estado_servicio CHECK (estado_servicio IN ('En servicio', 'Fuera de servicio'))
);

CREATE INDEX IF NOT EXISTS idx_celdas_sitio ON celdas(codigo_unico);
CREATE INDEX IF NOT EXISTS idx_celdas_tec_banda ON celdas(tecnologia, banda_frecuencia);

-- =============================================================================
-- TABLA: antenas_celda (Parámetros electromagnéticos y físicos de antena)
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

-- =============================================================================
-- TABLA: auditoria_celdas (Registro desacoplado de cambios para Mantenimiento)
-- =============================================================================
CREATE TABLE IF NOT EXISTS auditoria_celdas (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(10) NOT NULL,
    batch_id UUID,
    campo_modificado VARCHAR(64) NOT NULL,
    valor_anterior TEXT,
    valor_nuevo TEXT,
    usuario_modificacion VARCHAR(128) NOT NULL,
    fecha_modificacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    origen_cambio VARCHAR(32) NOT NULL DEFAULT 'carga masiva'
);

CREATE INDEX IF NOT EXISTS idx_auditoria_celda ON auditoria_celdas(codigo_celda);
CREATE INDEX IF NOT EXISTS idx_auditoria_batch ON auditoria_celdas(batch_id);

-- =============================================================================
-- TABLA: lotes_carga_masiva (Encabezado del proceso por lotes)
-- =============================================================================
CREATE TABLE IF NOT EXISTS lotes_carga_masiva (
    batch_id UUID PRIMARY KEY,
    tipo_operacion VARCHAR(32) NOT NULL, -- EDITAR_CELDAS
    nombre_archivo VARCHAR(256) NOT NULL,
    total_registros INT NOT NULL DEFAULT 0,
    registros_validos INT NOT NULL DEFAULT 0,
    registros_con_error INT NOT NULL DEFAULT 0,
    registros_sin_cambios INT NOT NULL DEFAULT 0,
    estado_lote VARCHAR(32) NOT NULL, -- VALIDADO, PROCESADO_TOTAL, PROCESADO_PARCIAL
    usuario_ejecutor VARCHAR(128) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =============================================================================
-- TABLA: detalle_lote_celdas (Detalle temporal de filas validadas / ejecutadas)
-- =============================================================================
CREATE TABLE IF NOT EXISTS detalle_lote_celdas (
    id_detalle BIGSERIAL PRIMARY KEY,
    batch_id UUID NOT NULL REFERENCES lotes_carga_masiva(batch_id) ON DELETE CASCADE,
    numero_fila INT NOT NULL,
    codigo_celda VARCHAR(10),
    codigo_unico VARCHAR(10),
    estado_verificacion VARCHAR(16) NOT NULL, -- OK, ERROR, SIN_CAMBIOS, ACTUALIZADO
    detalle_error TEXT,
    payload_original JSONB NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_detalle_lote_batch ON detalle_lote_celdas(batch_id);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Ingeniero RF / Gestor de Operaciones
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona "Editar celdas" y sube CSV con atributos modificados
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y permisos (Editar Celdas)
    Backend->>Backend: Parsea archivo y extrae código de celda por fila
    loop Por cada fila en el archivo
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe o código vacío
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe en BD
            Backend->>Backend: Aplica regla de no vaciado por blanco o "null" (RN-SIT-103, RN-SIT-104)
            alt Informa nuevo Código Único (RN-SIT-225)
                Backend->>DB: Valida existencia en catálogo de sitios
            end
            Backend->>Backend: Evalúa si hay cambios frente a valores vigentes en BD
            alt Fila idéntica al estado actual (RN-SIT-105)
                Backend->>Backend: Marca fila como SIN_CAMBIOS
            else Fila con cambios
                alt Altera banda, modelo antena, potencia o pérdida conector (RN-SIT-106)
                    Backend->>Backend: Invoca RfEngineeringCalculator -> Recalcula PIRE y Ganancia
                end
                Backend->>Backend: Marca fila como OK
            end
        end
    end
    Backend->>DB: Persiste estado temporal en lotes_carga_masiva y detalle_lote_celdas
    Backend-->>UI: 200 OK con grilla previsualizada (badges OK / ERROR / SIN_CAMBIOS)
    UI->>Usuario: Muestra Grilla y habilita botón "Confirmar e importar"

    Usuario->>UI: Clic en botón "Confirmar e importar" (Paso 3)
    UI->>APIGW: POST /api/v1/celdas/importacion/ejecutar { batchId }
    APIGW->>Backend: Despacha ejecución de persistencia
    Backend->>DB: Inicia transacción @Transactional
    loop Por cada fila con estado OK
        Backend->>DB: UPDATE dinámico en celdas (campos selectivos, origen = "carga masiva")
        alt Hubo recálculo de parámetros RF
            Backend->>DB: UPDATE en antenas_celda (potencia, ganancia, beam, pire)
        end
        Backend->>DB: INSERT INTO auditoria_celdas (valor_anterior vs valor_nuevo)
    end
    Backend->>DB: Commit de transacción
    Backend->>Kafka: Publica CellInventoryBatchProcessedEvent (tópico batch.processed.v1)
    Backend-->>UI: 200 OK con resumen, celdas en estado ACTUALIZADO y toast MSG-SIT-SUC-011
    UI->>Usuario: Presenta resultado con badges ACTUALIZADO y botón Exportar Errores
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Lineamientos de Arquitectura CoE Aplicados
* **Gobierno API REST:** Implementación estricta de verbos HTTP, rutas kebab-case orientadas a recursos (`/api/v1/celdas/importacion/...`), DTOs camelCase y estructura determinística para responses de éxito y fallo.
* **CoE Seguridad & DevSecOps:** Verificación obligatoria de claims JWT con scope específico de edición de celdas (`sites:cells:edit`), saneamiento de entradas CSV previniendo inyecciones de fórmulas y auditoría inmutable de autoría en base de datos.
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.batch.updated.count`, `cell.batch.skipped.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución y descarga de errores.
  - [x] Especificación de política de no alteración ni vaciado formalizada en reglas `RN-SIT-103` y `RN-SIT-104`.
  - [x] Tabla de auditoría `auditoria_celdas` estructurada para desacoplar el seguimiento histórico del visor de importación.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización selectiva y cálculo de PIRE.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
