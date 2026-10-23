---
id: HU-SIT-015
title: "Especificación Técnica: Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-015 -- Especificación Técnica: Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil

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

La presente especificación técnica formaliza los componentes de software requeridos para la ejecución de la **Opción 1: "Crear celdas"** dentro del Asistente de Carga Masiva de `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Validación Estructural y de Catálogos (Paso 2, `RN-SIT-102`):** Ingestar y validar en memoria la matriz de 26 columnas contra las tablas maestras de sitios (`Código Único`), los 9 catálogos de referencia vinculados y las restricciones condicionales de red (LTE exige Sector Lógico y EUTRAN; UMTS exige Portadora).
2. **Motor Algorítmico de Ingeniería RF (`RN-SIT-100`, `RN-SIT-101`):** Consultar en caché los patrones de radiación del modelo de antena y frecuencia para computar en memoria:
   - Ganancia de Antena en dBi.
   - Amplitud Beam en grados.
   - PIRE (Potencia Efectiva Irradiada): $\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$.
3. **Generación Concurrente de Nomenclatura Global (`RN-SIT-222`):** Administrar la secuencia atómica `seq_codigo_celda` para emitir el identificador formateado `C00000000X` (iniciando en `C000193382`), garantizando cero colisiones y unicidad global en entornos con múltiples instancias del microservicio.
4. **Inicialización y Trazabilidad de Ciclo de Vida (`RN-SIT-099`, `RN-SIT-223`):** Inicializar toda celda creada con estado `"En servicio"` y metadato inmutable `origen = "carga masiva"`.
5. **Comportamiento Permisivo As-Is (`RN-SIT-224`):** Omitir restricciones de unicidad sobre la tupla `(codigo_unico, sector_fisico, banda_frecuencia, tecnologia)`, permitiendo la persistencia válida de celdas adicionales en la misma estación base.
6. **Persistencia Transaccional Atómica:** Ejecutar inserción en bloque (JDBC Batching, `batch_size = 100`) para entidades `celdas`, `antenas_celda` y `frecuencias_celda` dentro de una única frontera `@Transactional`.
7. **Integración Asíncrona (Apache Kafka MSK):** Publicar eventos de auditoría en el tópico `telecom.sites.cellinventory.batch.processed.v1`.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de scopes OAuth2 `sites:cells:create` y `sites:cells:batch:write`. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 réplicas sin estado. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 20000`, `leak-detection-threshold: 60000`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_db`. Read-Write para creación de celdas. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.batch.processed.v1`. |
| **Caché Distribuida** | Amazon ElastiCache (Redis 7.1) | Caché L2 para los 9 catálogos de referencia y límites de modelos de antena (TTL: 12 horas). |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-CREATION-NOT-FOUND`** | `Código Único` no existe en catálogo de sitios | Fila rechazada con badge `ERROR` | Validación previa en memoria con caché local emitiendo `MSG-SIT-ERR-077`. |
| **`CELL-CREATION-LTE-COND`** | Celda LTE sin sector lógico o EUTRAN | Fila rechazada con badge `ERROR` | Regla de validación condicional en backend emitiendo `MSG-SIT-ERR-080`. |
| **`CELL-CATALOG-MISMATCH`** | Valor no existe en catálogo oficial | Fila rechazada con badge `ERROR` | Validación contra sets en memoria emitiendo mensajes específicos (`MSG-SIT-ERR-081` a `094`). |
| **`CELL-SEQ-LOCK-TIMEOUT`** | Concurrencia alta al reservar correlativo | Espera y reintento transaccional | Uso de `SEQUENCE` de PostgreSQL de alta velocidad sin bloqueos pesados de tabla. |
| **`CELL-TX-ROLLBACK`** | Error en persistencia de bloque | Fila individual aislada | Transacciones atómicas por lote con omisión de fallos según `RN-SIT-095`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
Se mantiene el estándar corporativo:  
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-077: El identificador base (Código Único / Código de Celda) no existe en la base de datos.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-080: Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-083: Portadora: La portadora es obligatoria para celdas UMTS y no puede ser nula.`

### 4.2 Pipeline de Validación y Enriquecimiento (Paso 2)
1. El frontend envía `POST /api/v1/celdas/importacion/validar` con el archivo CSV y `tipoOperacion = CREAR_CELDAS`.
2. `CellCreationBatchService` ejecuta un mapeo posicional de las 26 columnas:
   - Valida que `codigoUnico` exista activamente en el catálogo `sitios` (`RN-SIT-102`).
   - Valida consistencia contra los 9 catálogos maestros precargados en Redis (`bandaFrecuencia`, `modeloAntena`, `modeloJumper`, `tecnologia`, etc.).
   - Aplica validación condicional tecnológica: si `tecnologia == "LTE"`, verifica presencia de `sectorLogico`, `eutran` y `enodeb`; si `tecnologia == "UMTS"`, verifica `numeroPortadora`.
   - Si la fila cumple todas las validaciones, invoca a `RfEngineeringCalculator`:
     * Busca los parámetros electromagnéticos de `modeloAntena` para la frecuencia aproximada (`RN-SIT-100`, `RN-SIT-101`).
     * Calcula $\text{PIRE} = \text{potencia} + \text{gananciaAntena} - \text{perdidaConector}$.
     * Marca la fila con estado `"OK"`.
   - Si la fila falla alguna regla, acumula los errores y marca `"ERROR"`.
3. Graba el estado del lote en `lotes_carga_masiva` y las filas en `detalle_lote_celdas`. Retorna el DTO de previsualización al cliente.

### 4.3 Pipeline de Persistencia y Generación de Correlativo (Paso 3)
1. El usuario confirma el lote mediante `POST /api/v1/celdas/importacion/ejecutar`.
2. Se abre una transacción `@Transactional(isolation = Isolation.READ_COMMITTED)`.
3. Se recuperan las filas con estado `"OK"`:
   - Para cada fila válida:
     * Se ejecuta `SELECT nextval('seq_codigo_celda')` obteniendo el entero correlativo $N$ (ej: $193382$).
     * Se formatea el código de celda como `String.format("C%09d", N)` resultando `C000193382` (`RN-SIT-222`).
     * Se inicializa el atributo `estado_servicio = "En servicio"` (`RN-SIT-223`).
     * Se asigna el atributo `origen = "carga masiva"` (`RN-SIT-099`).
     * Se inserta el registro en la tabla `celdas` y sus tablas hijas (`antenas_celda`, `frecuencias_celda`).
4. Se actualiza el detalle del lote a estado `PERSISTIDO` con el código asignado.
5. Se confirma la transacción en base de datos.
6. Se publica el evento Kafka `CellInventoryBatchProcessedEvent`.
7. Se retorna el balance final al cliente con toast `MSG-SIT-SUC-011`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `POST /api/v1/celdas/importacion/validar`
* **Content-Type:** `multipart/form-data`
* **Parámetros:**

| Parámetro | Tipo | Ubicación | Obligatorio | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| **`file`** | `MultipartFile` | `FormData` | **Sí** | Archivo CSV con 26 columnas, codificación UTF-8, máximo 10 MB. |
| **`tipoOperacion`** | `String` | `FormData` | **Sí** | Valor literal: `"CREAR_CELDAS"`. |

### 5.2 `POST /api/v1/celdas/importacion/ejecutar`
* **Content-Type:** `application/json`
* **Body:**

| Campo | Tipo | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`batchId`** | `UUID` | **Sí** | Identificador del lote validado en el Paso 2. |

### 5.3 `GET /api/v1/celdas/importacion/plantillas/CREAR_CELDAS`
* **Descripción:** Descarga el archivo CSV base con las 26 cabeceras de alta de celda.
* **Respuesta:** `Content-Type: text/csv; charset=UTF-8`.

### 5.4 `GET /api/v1/celdas/importacion/catalogos/referencia`
* **Descripción:** Descarga archivo comprimido ZIP o Excel con los 9 catálogos de referencia.
* **Respuesta:** `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`.

---

## 6. Matriz de Parámetros de Salida (Response)

### DTO: `CellBatchValidationResponseDto` (Salida de `/validar`)

| Atributo | Tipo Java | Formato JSON | Descripción |
| :--- | :--- | :--- | :--- |
| **`batchId`** | `UUID` | `String (UUID)` | Identificador del lote generado. |
| **`tipoOperacion`** | `String` | `String` | `"CREAR_CELDAS"`. |
| **`totalRegistros`** | `Integer` | `Number` | Total de filas contenidas en el CSV. |
| **`registrosOk`** | `Integer` | `Number` | Filas que cumplen todas las reglas. |
| **`registrosError`** | `Integer` | `Number` | Filas observadas que se omitirán. |
| **`filasPrevisualizacion`** | `List<CellCreationRowDto>` | `Array` | Detalle fila por fila para la grilla. |

### DTO: `CellCreationRowDto` (Elemento de previsualización)

| Atributo | Tipo Java | Formato JSON | Descripción |
| :--- | :--- | :--- | :--- |
| **`numeroFila`** | `Integer` | `Number` | Número de fila ordinal del CSV. |
| **`estadoVerificacion`** | `String` | `String` | `"OK"` o `"ERROR"`. |
| **`codigoUnico`** | `String` | `String` | Código del sitio físico. |
| **`tecnologia`** | `String` | `String` | Tecnología declarada. |
| **`bandaFrecuencia`** | `String` | `String` | Banda declarada. |
| **`sectorFisico`** | `Integer` | `Number` | Sector físico. |
| **`pireCalculado`** | `BigDecimal` | `Number` | PIRE deducida en dBm (nulo si es error). |
| **`gananciaAntena`** | `BigDecimal` | `Number` | Ganancia deducida en dBi. |
| **`amplitudBeam`** | `BigDecimal` | `Number` | Apertura de haz deducida en grados. |
| **`detalleError`** | `String` | `String` | Motivo del rechazo en caso de fallo. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response HTTP 200 OK: Previsualización de Validación (`/validar`)
```json
{
  "batchId": "b8c4d9f3-1e52-4a8b-9c23-09f6a3b2c4d5",
  "tipoOperacion": "CREAR_CELDAS",
  "totalRegistros": 2,
  "registrosOk": 1,
  "registrosError": 1,
  "filasPrevisualizacion": [
    {
      "numeroFila": 1,
      "estadoVerificacion": "OK",
      "codigoUnico": "LI07185",
      "tecnologia": "LTE",
      "bandaFrecuencia": "700",
      "sectorFisico": 1,
      "pireCalculado": 58.50,
      "gananciaAntena": 17.50,
      "amplitudBeam": 65.00,
      "detalleError": null
    },
    {
      "numeroFila": 2,
      "estadoVerificacion": "ERROR",
      "codigoUnico": "LI07185",
      "tecnologia": "LTE",
      "bandaFrecuencia": "700",
      "sectorFisico": 2,
      "pireCalculado": null,
      "gananciaAntena": null,
      "amplitudBeam": null,
      "detalleError": "MSG-SIT-ERR-080: Sector Lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo."
    }
  ]
}
```

### 7.2 Response HTTP 200 OK: Ejecución de Creación (`/ejecutar`)
```json
{
  "batchId": "b8c4d9f3-1e52-4a8b-9c23-09f6a3b2c4d5",
  "estadoLote": "PROCESADO_PARCIAL",
  "totalRegistros": 2,
  "registrosExitosos": 1,
  "registrosOmitidos": 1,
  "celdasCreadas": [
    {
      "numeroFila": 1,
      "codigoCelda": "C000193382",
      "codigoUnico": "LI07185",
      "estadoServicio": "En servicio",
      "origen": "carga masiva",
      "pire": 58.50
    }
  ],
  "mensaje": "MSG-SIT-SUC-011: Archivo procesado con éxito.",
  "descargaErroresUrl": "/api/v1/celdas/importacion/errores/b8c4d9f3-1e52-4a8b-9c23-09f6a3b2c4d5"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

* **Tópico:** `telecom.sites.cellinventory.batch.processed.v1`
* **Key:** `batchId` (UUID String)
* **Payload de Negocio:**
```json
{
  "eventId": "c9d5e0f4-2f63-4b9c-0d34-10a7b4c3d5e6",
  "batchId": "b8c4d9f3-1e52-4a8b-9c23-09f6a3b2c4d5",
  "operationType": "CREAR_CELDAS",
  "totalRecords": 2,
  "successRecords": 1,
  "failedRecords": 1,
  "cellsCreated": ["C000193382"],
  "executedBy": "ivan.araujo@telecom.com",
  "origin": "carga masiva",
  "timestamp": "2026-10-22T19:30:00Z"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL)

```sql
-- =============================================================================
-- SECUENCIA GLOBAL: seq_codigo_celda (Garantiza correlativo C00000000X)
-- =============================================================================
CREATE SEQUENCE IF NOT EXISTS seq_codigo_celda
    START WITH 193382
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 20;

-- =============================================================================
-- ESTRUCTURA DE LA TABLA: celdas (Entidad principal de inventario celular)
-- =============================================================================
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(10) PRIMARY KEY, -- Formato C00000000X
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
    CONSTRAINT chk_estado_servicio CHECK (estado_servicio IN ('En servicio', 'Fuera de servicio'))
);

CREATE INDEX idx_celdas_sitio ON celdas(codigo_unico);
CREATE INDEX idx_celdas_tec_banda ON celdas(tecnologia, banda_frecuencia);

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

CREATE INDEX idx_antenas_celda ON antenas_celda(codigo_celda);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Ingeniero RF / Despliegue
    participant UI as Microfrontend Angular 17+
    participant APIGW as AWS API Gateway
    participant Backend as ms-cell-inventory
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka MSK

    Usuario->>UI: Selecciona "Crear celdas" y carga CSV de 26 columnas
    UI->>APIGW: POST /api/v1/celdas/importacion/validar (Multipart CSV)
    APIGW->>Backend: Valida JWT con scopes sites:cells:create
    Backend->>Backend: Parsea las 26 columnas en memoria
    Backend->>DB: Valida existencia de Código Único en sitios y catálogos
    DB-->>Backend: Confirma sitios válidos
    Backend->>Backend: Aplica validación condicional LTE/UMTS y deduce PIRE
    Backend->>DB: Guarda detalle en lotes_carga_masiva
    Backend-->>UI: 200 OK con grilla y previsualización (badges OK / ERROR)
    UI->>Usuario: Muestra Grilla y habilita botón "Confirmar"

    Usuario->>UI: Clic en botón "Confirmar" (Paso 3)
    UI->>APIGW: POST /api/v1/celdas/importacion/ejecutar { batchId }
    APIGW->>Backend: Despacha confirmación de creación
    Backend->>DB: Inicia @Transactional
    loop Por cada fila con badge OK
        Backend->>DB: SELECT nextval('seq_codigo_celda') -> Obtiene correlativo N
        Backend->>Backend: Formatea código como C00000000X (RN-SIT-222)
        Backend->>Backend: Asigna estado "En servicio" y origen "carga masiva"
        Backend->>DB: INSERT INTO celdas y antenas_celda (con PIRE)
    end
    Backend->>DB: Commit de transacción
    Backend->>Kafka: Publica CellInventoryBatchProcessedEvent
    Backend-->>UI: 200 OK con celdas creadas (badge CREADO) y toast MSG-SIT-SUC-011
    UI->>Usuario: Presenta celdas creadas con código asignado y opción de exportar errores
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Lineamientos de Arquitectura CoE Aplicados
* **Gobierno API REST:** Uso de verbos HTTP estándar, nombres de recursos en plural bajo convención kebab-case/camelCase y respuestas determinísticas (200, 400, 403, 404, 500).
* **CoE Seguridad & DevSecOps:** Scopes JWT OAuth2 granulares (`sites:cells:create`), exclusión intencional de datos sensibles y control de tamaño multipart de archivos (10 MB).
* **CoE Observabilidad:** Métricas Micrometer de celdas creadas (`cell.batch.created.count`), traza de error estructurada `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Quality Gates de Entrega
* **Definition of Ready (DoR):**
  - [x] Contrato OpenAPI 3.0 para validación y ejecución de altas masivas.
  - [x] Secuencia PostgreSQL `seq_codigo_celda` configurada para el correlativo `C00000000X`.
  - [x] Regla permisiva de duplicidad técnica y asignación por defecto de estado aprobadas.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de creación y cálculo de PIRE.
  - [x] Diagrama de secuencia E2E en Mermaid nativo validado sin errores léxicos.
  - [x] Visores interactivos técnico y funcional HTML compilados con badge `Generado`.
