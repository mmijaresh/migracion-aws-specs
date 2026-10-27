---
id: HU-SIT-022
title: "Especificación Técnica: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-022 -- Especificación Técnica: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 8: "Editar celdas: Estado Servicio y Fecha Creación"** dentro del Asistente de Carga Masiva en `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Identificación Obligatoria por Código de Celda (`RN-SIT-107`):** Verificar la preexistencia de cada celda informada mediante `codigo_celda` (`C00000000X`). Si el campo viene vacío o el identificador no existe en el repositorio de base de datos o caché Redis, la fila se rechaza con badge `ERROR` (`MSG-SIT-ERR-078`).
2. **Validación del Catálogo Bivalente y Efecto de Baja Lógica (`RN-SIT-125`, `RN-SIT-234`):**
   - Validar que el valor de `Estado Servicio` pertenezca estrictamente al conjunto admitido: `{"En servicio", "Fuera de servicio"}`.
   - Cualquier valor divergente (ej. *"Desmontada"*, *"Activa"*, *"Mantenimiento"*) es rechazado con `MSG-SIT-ERR-090`.
   - Cuando una celda se actualiza a `"Fuera de servicio"`, se marca su baja lógica operativa, haciendo que la consulta de la grilla principal de Cell Inventory la filtre automáticamente (`WHERE estado_servicio != 'Fuera de servicio'`).
3. **Validación Estructural y Permisividad de Fechas (`RN-SIT-126`, `RN-SIT-234`):**
   - Verificar que el campo `Fecha Creacion` cumpla con el formato cronológico estricto `DD/MM/AAAA` (parseable a `java.time.LocalDate` mediante patrón `dd/MM/yyyy`).
   - El sistema opera bajo una política permisiva sin bloqueos temporales: admite fechas pasadas, presentes o futuras sin requerir aprobaciones adicionales ni flujos de activación programada.
   - Si el valor no puede parsearse o representa una fecha cronológicamente imposible (ej. 31/02/2026), se rechaza con `MSG-SIT-ERR-091`.
4. **Prohibición de Vaciado en Estado de Servicio (`RN-SIT-127`):**
   - Si la columna `Estado Servicio` contiene explícitamente el literal `"null"` o se encuentra vacía habiéndose seleccionado para edición, se rechaza la fila con `MSG-SIT-ERR-092`.
5. **Preservación por Omisión de Campo (`RN-SIT-103`):**
   - Si una columna viene en blanco/nula en el CSV, se conserva intacto el valor preexistente en la base de datos para dicho atributo.
6. **Independencia Operacional Total de RF (`RN-SIT-128`):**
   - Esta operación actualiza exclusivamente atributos de ciclo de vida operacional en la tabla `celdas`. No altera potencias, ganancias de antena, pérdidas de conector ni disparos de balance de enlace PIRE (`antenas_celda`).
7. **Detección y Omisión de Filas Sin Cambios (`RN-SIT-105`):**
   - Si los valores informados coinciden exactamente con los vigentes en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
8. **Persistencia Transaccional Coordinada:**
   - Ejecutar la actualización en bloque (JDBC Batching, `batch_size = 100`) sobre la tabla `celdas` bajo una única frontera `@Transactional`.
9. **Trazabilidad Inmutable del Origen (`RN-SIT-099`):**
   - Marcar las celdas actualizadas con `origen = "carga masiva"` y registrar el usuario autenticado y timestamp UTC en `auditoria_celdas`.
10. **Integración Asíncrona (Apache Kafka MSK):**
    - Emitir evento consolidado en el tópico `telecom.sites.cellinventory.batch.processed.v1` con `operationType = "EDITAR_CELDAS_ESTADO_FECHA"`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:edit` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para actualización de estado de servicio y fecha en `celdas`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para validación de existencia de celdas activas (TTL: 2 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-NOT-FOUND`** | `Código de Celda` no existe en inventario | Fila rechazada con badge `ERROR` | Verificación en memoria contra set de celdas activas, emitiendo `MSG-SIT-ERR-078`. |
| **`SERVICE-STATE-INVALID`** | Valor no coincide con `"En servicio"` o `"Fuera de servicio"` | Fila rechazada con badge `ERROR` | Validación contra enum de catálogo estricto, emitiendo `MSG-SIT-ERR-090`. |
| **`DATE-FORMAT-INVALID`** | Fecha con formato no parseable o fecha inexistente | Fila rechazada con badge `ERROR` | Parseo estricto `DateTimeFormatter.ofPattern("dd/MM/yyyy")` emitiendo `MSG-SIT-ERR-091`. |
| **`SERVICE-STATE-NULL`** | Intento explícito de vaciar o enviar "null" en estado | Fila rechazada con badge `ERROR` | Bloqueo por regla `RN-SIT-127` emitiendo `MSG-SIT-ERR-092`. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia transaccional JDBC | Lote aislado o reintento | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene estrictamente el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-078: Celda no existe en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-090: Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: {valor}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-091: Fecha Creacion: Valor no permitido o fecha inválida: {valor} (Se espera formato DD/MM/AAAA)`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-092: Estado Servicio: No se permite vaciar el estado de servicio de la celda.`

### 4.2 Pipeline de Validación y Previsualización (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y parámetro `tipoOperacion = EDITAR_CELDAS_ESTADO_FECHA`.
2. `CellStatusDateBatchService` procesa el stream del archivo:
   - **Mapeo de Columnas (3 Columnas):** Extrae `Celda`, `Estado Servicio` y `Fecha Creacion`.
   - **Verificación de Existencia (`RN-SIT-107`):** Valida que `codigo_celda` exista en base de datos / Redis. Si no existe, cataloga como `ERROR` (`MSG-SIT-ERR-078`).
   - **Validación de Estado de Servicio (`RN-SIT-125`, `RN-SIT-127`, `RN-SIT-234`):**
     * Si viene informado como `"null"` o vacío intentando borrar, rechaza con `MSG-SIT-ERR-092`.
     * Si no coincide exactamente con `"En servicio"` o `"Fuera de servicio"`, rechaza con `MSG-SIT-ERR-090`.
     * Si la columna se omite completamente, preserva el valor vigente (`RN-SIT-103`).
   - **Validación de Fecha Creación (`RN-SIT-126`, `RN-SIT-234`):**
     * Si viene informada, valida su parseo estricto a fecha válida (`dd/MM/yyyy`). Si falla, rechaza con `MSG-SIT-ERR-091`.
     * Si es válida (pasada, presente o futura), se admite sin restricciones.
     * Si viene vacía, preserva el valor vigente (`RN-SIT-103`).
   - **Detección de Deltas (`RN-SIT-105`):** Compara los valores informados contra el registro vigente en base de datos. Si ambos coinciden, cataloga la fila como `SIN_CAMBIOS`.
   - Si no hay errores y existen deltas, asigna badge `OK`.
3. Registra el lote temporal en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Confirmación y Persistencia (Paso 3)
1. El usuario confirma e invoca `POST /api/v1/celdas/importacion/ejecutar` enviando `{ "batchId": "..." }`.
2. `CellStatusDateBatchService` ejecuta una transacción `@Transactional`:
   - Recupera exclusivamente las filas del lote con estado `OK`.
   - Para cada celda, ejecuta la actualización en bloque sobre la tabla `celdas`:  
     ```sql
     UPDATE celdas 
     SET estado_servicio = COALESCE(:nuevoEstado, estado_servicio),
         fecha_puesta_servicio = COALESCE(:nuevaFecha, fecha_puesta_servicio),
         origen = 'carga masiva',
         usuario_modificacion = :usuario,
         fecha_modificacion = NOW()
     WHERE codigo_celda = :codigoCelda;
     ```
   - Registra en `auditoria_celdas` la bitácora histórica de valores modificados (estado anterior vs nuevo, fecha anterior vs nueva).
   - *Nota técnica sobre "Fuera de servicio":* Al actualizarse a `"Fuera de servicio"`, no se elimina físicamente la fila; el repositorio aplica la condición de negocio que excluye este estado de la grilla principal (`RN-SIT-125`).
3. Actualiza el lote a `PROCESADO_TOTAL` o `PROCESADO_PARCIAL`.
4. Emite el evento Kafka `CellInventoryBatchProcessedEvent`.
5. Retorna respuesta HTTP 200 con el balance final y registros en estado `ACTUALIZADO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Verbo | Path del Endpoint | Headers Requeridos | Parámetros / Request Body | Descripción Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/celdas/importacion/validar` | `Authorization: Bearer {JWT}` / `Content-Type: multipart/form-data` | `file`: Archivo CSV (máx 10 MB) / `tipoOperacion`: `EDITAR_CELDAS_ESTADO_FECHA` | Valida archivo de 3 columnas (`Celda`, `Estado Servicio`, `Fecha Creacion`), catálogo bivalente y fechas. |
| **POST** | `/api/v1/celdas/importacion/ejecutar` | `Authorization: Bearer {JWT}` / `Content-Type: application/json` | Body: `{ "batchId": "UUID" }` | Persiste filas `OK`, actualiza `estado_servicio` y `fecha_puesta_servicio` en `celdas`. |
| **GET** | `/api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_ESTADO_FECHA` | `Authorization: Bearer {JWT}` | Ninguno | Descarga plantilla CSV con las 3 columnas reglamentarias. |
| **GET** | `/api/v1/celdas/catalogos/estados-servicio` | `Authorization: Bearer {JWT}` | Ninguno | Retorna lista del catálogo bivalente: `["En servicio", "Fuera de servicio"]`. |
| **GET** | `/api/v1/celdas/importacion/errores/{batchId}` | `Authorization: Bearer {JWT}` | Path: `batchId` (UUID) | Genera y descarga archivo Excel con las celdas rechazadas y su causa de error. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Estructura Response: Validación (`/validar`)
| Campo | Tipo | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `batchId` | UUID (String) | No | Identificador único del lote en memoria/tabla temporal. |
| `tipoOperacion` | String | No | Valor fijo `EDITAR_CELDAS_ESTADO_FECHA`. |
| `totalRegistros` | Integer | No | Total de filas analizadas en el archivo CSV. |
| `registrosValidos` | Integer | No | Cantidad de filas con badge `OK` listas para persistir. |
| `registrosConError` | Integer | No | Cantidad de filas con badge `ERROR` rechazadas. |
| `registrosSinCambios` | Integer | No | Cantidad de filas idénticas a los valores en base de datos. |
| `previsualizacion` | Array[Object] | No | Colección de filas para renderizar en la grilla del Paso 2. |
| `previsualizacion[].numeroFila` | Integer | No | Número de fila en el archivo CSV original. |
| `previsualizacion[].codigoCelda` | String | No | Clave de búsqueda (`C00000000X`). |
| `previsualizacion[].estadoServicio` | String | Sí | Estado validado (`En servicio` / `Fuera de servicio`). |
| `previsualizacion[].fechaCreacion` | String | Sí | Fecha validada en formato `DD/MM/AAAA`. |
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
| `celdasActualizadas[].estadoServicio` | String | Sí | Nuevo estado persistido. |
| `celdasActualizadas[].fechaCreacion` | String | Sí | Nueva fecha persistida (`DD/MM/AAAA`). |
| `celdasActualizadas[].estadoOperacion` | String | No | Valor fijo `ACTUALIZADO`. |
| `mensaje` | String | No | Mensaje corporativo (`MSG-SIT-SUC-011`). |
| `descargaErroresUrl` | String | Sí | URL relativa para descargar reporte de errores si existieron. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "e5f6a7b8-c9d0-1e2f-3a4b-5c6d7e8f9a0b",
  "tipoOperacion": "EDITAR_CELDAS_ESTADO_FECHA",
  "totalRegistros": 4,
  "registrosValidos": 1,
  "registrosConError": 2,
  "registrosSinCambios": 1,
  "previsualizacion": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "estadoServicio": "Fuera de servicio",
      "fechaCreacion": "15/11/2026",
      "estadoVerificacion": "OK",
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "codigoCelda": "C000193383",
      "estadoServicio": "Desmontada",
      "fechaCreacion": "20/10/2026",
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-090: Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: Desmontada"
    },
    {
      "numeroFila": 3,
      "codigoCelda": "C000193384",
      "estadoServicio": "En servicio",
      "fechaCreacion": "31/02/2026",
      "estadoVerificacion": "ERROR",
      "detalleError": "MSG-SIT-ERR-091: Fecha Creacion: Valor no permitido o fecha inválida: 31/02/2026 (Se espera formato DD/MM/AAAA)"
    },
    {
      "numeroFila": 4,
      "codigoCelda": "C000193385",
      "estadoServicio": "En servicio",
      "fechaCreacion": "10/05/2024",
      "estadoVerificacion": "SIN_CAMBIOS",
      "detalleError": null
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Estado y Fecha (`/ejecutar`)
```json
{
  "batchId": "e5f6a7b8-c9d0-1e2f-3a4b-5c6d7e8f9a0b",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 4,
  "registrosActualizados": 1,
  "registrosOmitidos": 3,
  "celdasActualizadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "estadoServicio": "Fuera de servicio",
      "fechaCreacion": "15/11/2026",
      "estadoOperacion": "ACTUALIZADO"
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/e5f6a7b8-c9d0-1e2f-3a4b-5c6d7e8f9a0b"
}
```

### 7.3 Response HTTP 400 Bad Request: Error de Validación de Catálogo o Fecha
```json
{
  "timestamp": "2026-10-22T20:40:10Z",
  "status": 400,
  "error": "Bad Request",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-090: Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: En Mantenimiento",
  "path": "/api/v1/celdas/importacion/validar"
}
```

### 7.4 Response HTTP 403 Forbidden: Permiso Insuficiente
```json
{
  "timestamp": "2026-10-22T20:40:12Z",
  "status": 403,
  "error": "Forbidden",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-003: Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar celdas'.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

### 7.5 Response HTTP 404 Not Found: Lote Inexistente
```json
{
  "timestamp": "2026-10-22T20:40:15Z",
  "status": 404,
  "error": "Not Found",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-070: El lote de importación masiva no existe o ha expirado.",
  "path": "/api/v1/celdas/importacion/ejecutar"
}
```

### 7.6 Response HTTP 500 Internal Server Error: Excepción Transaccional
```json
{
  "timestamp": "2026-10-22T20:40:20Z",
  "status": 500,
  "error": "Internal Server Error",
  "service": "ms-cell-inventory",
  "trace": "ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-099: Error interno transaccional durante la persistencia de estado de servicio y fecha.",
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
  "eventId": "f6a7b8c9-d01e-2f3a-4b5c-6d7e8f9a0b1c",
  "batchId": "e5f6a7b8-c9d0-1e2f-3a4b-5c6d7e8f9a0b",
  "operationType": "EDITAR_CELDAS_ESTADO_FECHA",
  "totalRecords": 4,
  "successRecords": 1,
  "failedRecords": 2,
  "skippedRecords": 1,
  "cellsUpdated": ["C000193382"],
  "executedBy": "marcos.ramirez@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T20:40:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- TABLA: celdas (Columnas de estado de servicio y fecha de puesta en servicio)
-- =============================================================================
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(10) PRIMARY KEY,       -- Formato C00000000X
    id_sitio VARCHAR(16) NOT NULL,
    nombre_celda VARCHAR(64) NOT NULL,
    tecnologia VARCHAR(8) NOT NULL,             -- 2G, 3G, 4G, 5G
    banda_frecuencia VARCHAR(16) NOT NULL,
    estado_servicio VARCHAR(30) NOT NULL DEFAULT 'En servicio',
    fecha_puesta_servicio DATE,                -- Fecha cronológica (admite pasado, presente, futuro)
    origen VARCHAR(32) NOT NULL DEFAULT 'manual',
    usuario_creacion VARCHAR(64) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_modificacion VARCHAR(64),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT chk_estado_servicio CHECK (estado_servicio IN ('En servicio', 'Fuera de servicio'))
);

CREATE INDEX IF NOT EXISTS idx_celdas_estado_servicio ON celdas(estado_servicio);
CREATE INDEX IF NOT EXISTS idx_celdas_fecha_servicio ON celdas(fecha_puesta_servicio);

-- Vista de Inventario Activo (Aplica regla RN-SIT-125: Excluye celdas Fuera de servicio)
CREATE OR REPLACE VIEW vw_celdas_inventario_activo AS
SELECT * 
FROM celdas
WHERE estado_servicio = 'En servicio';
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Control de Gestión
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona opción "Estado Servicio y Fecha Creación" y carga CSV
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT y scope sites:cells:edit
    Backend->>Backend: Parsea las 3 columnas (Celda, Estado Servicio, Fecha Creacion)
    loop Por cada fila en el archivo CSV
        Backend->>DB: Consulta existencia de codigo_celda (RN-SIT-107)
        alt Celda no existe en inventario
            Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-078)
        else Celda existe
            alt Estado Servicio es "null" o vacío intentando vaciar (RN-SIT-127)
                Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-092)
            else Estado Servicio informado
                alt Valor no pertenece a {"En servicio", "Fuera de servicio"} (RN-SIT-125)
                    Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-090)
                else Estado bivalente válido
                    alt Fecha Creacion informada no cumple formato DD/MM/AAAA (RN-SIT-126)
                        Backend->>Backend: Marca fila como ERROR (MSG-SIT-ERR-091)
                    else Fecha válida (pasada, presente o futura admitida RN-SIT-234)
                        alt Valores idénticos a los vigentes en BD (RN-SIT-105)
                            Backend->>Backend: Marca fila como SIN_CAMBIOS
                        else Existen deltas efectivos
                            Backend->>Backend: Marca fila como OK (Programada para actualización)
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
        Backend->>DB: UPDATE celdas SET estado_servicio = :es, fecha_puesta_servicio = :fps, origen = 'carga masiva' WHERE codigo_celda = :cod
        Backend->>DB: INSERT INTO auditoria_celdas (estado_ant vs estado_nuevo, fecha_ant vs fecha_nueva)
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
* **CoE Observabilidad:** Métricas con Micrometer y CloudWatch (`cell.status_date.batch.updated.count`, `cell.status_date.batch.skipped.count`), registro de trazas estructuradas con formato `{Servicio}: code--> {code}:message->{message}` y correlación con `batchId`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para endpoints de validación, ejecución, plantilla y catálogo de estados.
  - [x] Regla de catálogo bivalente (`"En servicio"` / `"Fuera de servicio"`) y efecto de baja lógica en grilla formalizada (`RN-SIT-125`, `RN-SIT-234`).
  - [x] Regla de permisividad temporal estricta de fechas (`RN-SIT-126`, `RN-SIT-234`) y prohibición de vaciado (`RN-SIT-127`) aprobadas.
  - [x] Regla de independencia operacional total (cero recálculo de PIRE) formalizada (`RN-SIT-128`).
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de parseo de fechas, validación de catálogo y persistencia.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores sintácticos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
