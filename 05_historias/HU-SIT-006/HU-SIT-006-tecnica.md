---
id: HU-SIT-006
title: "Especificación Técnica: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-006 -- Especificación Técnica: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud, Especialistas de Datos y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_OPERACIONES`, `ROLE_REUBICADOR`, `ROLE_DESMONTADOR`, `ROLE_REGULATORIO`, `ROLE_IMPLEMENTADOR`, `ROLE_ADMIN`) según `RN-SIT-005`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Legado / Conexión / Infraestructura](#2-datos-de-legado--conexión--infraestructura)
- [3. Tabla de Errores de Conectividad y Salud](#3-tabla-de-errores-de-conectividad-y-salud)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Sincronización entre Servicios y Kafka](#8-matriz-de-mapeo-y-sincronización-entre-servicios-y-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql)
- [10. Diagrama de Secuencia E2E](#10-diagrama-de-secuencia-e2e)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica diseña la arquitectura, contratos OpenAPI, lógica de validación semántica especializada (`RN-SIT-037` a `RN-SIT-042`), cascadas transaccionales de apagado de servicio (`RN-SIT-039`), desduplicación inteligente de tráfico (`RN-SIT-040`), persistencia en Amazon Aurora PostgreSQL y auditoría atómica (`RN-SIT-036`) para las seis casuísticas de ciclo de vida en `ms-sites-inventory`.

* **Microservicio:** `ms-sites-inventory`
* **Stack Tecnológico:** Spring Boot 3.3.x, Java 21 LTS, Apache POI 5.2.x, OpenCSV 5.9, Spring Data JPA con Hibernate 6.x.
* **Capa Frontend:** Angular 17 Standalone Components con directivas de seguridad RBAC (`*hasAnyRole`, `*hasScope`).

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Host / Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` con procesamiento por bloques (`batch_size: 100`) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 30`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Caché de Catálogos (Amazon ElastiCache Redis)
* **Cluster:** `redis-sitios-catalogos-prod.cache.amazonaws.com:6379`
* **Propósito:** Resolución a velocidad sub-milisegundo de catálogos y conjuntos de códigos similares para validar reglas genealógicas y de nodo principal (`parent=true`).

### 2.3 Event Streaming Asíncrono (Amazon Managed Streaming for Apache Kafka - MSK)
* **Tópico Kafka:** `telecom.sites.eventos.v1`
* **Evento Emitido:** `ImportacionMasivaCicloVidaCompletadaEvent`
* **Propósito:** Notificar a microservicios satélite (Despliegue, Mantenimiento, Inventario Activo) sobre la actualización de estados y vigencia de tráfico de sitios.

---

## 3. Tabla de Errores de Conectividad y Salud

| Código Error | Origen / Causa | Impacto en Operación | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP en guardado masivo | Falla en persistencia del lote | Reintentos configurados (3x con backoff 500ms). Si persiste, rollback del chunk y error 503. |
| **`AUDIT-LOG-FAIL`** | Error en persistencia de tabla de auditoría | Bloqueo estricto de guardado | Rollback atómico del registro según `RN-SIT-036` y emisión de `MSG-SIT-ERR-013`. |
| **`INVALID-SEMANTIC-STATE`** | Incoherencia Estado=0 y Operatividad=1 | Rechazo en Paso 2 | Marcación individual de fila como `ERROR` con `MSG-SIT-ERR-022`. |
| **`BYS-NOT-RESOLVED`** | Código de seguimiento BYS no hallado | Rechazo en Paso 2 | Marcación de fila como `ERROR` con `MSG-SIT-ERR-031`. |
| **`REUBICACION-COLLISION`** | Colisión de código anterior/reubicado | Rechazo en Paso 2 | Marcación de fila como `ERROR` con `MSG-SIT-ERR-025` a `030`. |

---

## 4. Narrativa Técnica del Proceso

El procesamiento de las seis casuísticas en el importador masivo ejecuta el siguiente flujo:

1. **Intercepción RBAC y Denegación Silenciosa (`RN-SIT-005`):**
   - En Frontend, la directiva `*hasAnyScope` evalúa los claims del token JWT y oculta del dropdown las opciones para las cuales el usuario no posee rol o permiso.
   - En Backend, el filtro de seguridad `BulkOperationSecurityInterceptor` intercepta la cabecera `Authorization` y verifica que el scope corresponda a la casuística (`sites_inventory:bulk:operaciones`, `sites_inventory:bulk:baja`, `sites_inventory:bulk:trafico`, `sites_inventory:bulk:reubicador`, `sites_inventory:bulk:despliegue`, `sites_inventory:bulk:nombre`). Si no coincide, retorna `403 Forbidden`.
2. **Validación Semántica Desacoplada (Paso 2):**
   - El servicio `SitioLifecycleValidationEngine` procesa el stream del archivo aplicando validaciones específicas:
     - **Casuística 1 (`RN-SIT-037`):** Verifica que si `estadoGlobal == 0`, `operatividadGlobal == 0` y `fechaBaja != null`.
     - **Casuística 2 (`RN-SIT-038` / `039`):** Si fecha baja es `'NULL'`, consulta en BD/Redis si el código es reubicado (`MSG-SIT-ERR-024`) o si tiene códigos similares no principales (`MSG-SIT-ERR-023`).
     - **Casuística 3 (`RN-SIT-040`):** Aplica algoritmo de desduplicación en memoria: agrupa por `codigoUnico` y toma `max(fechaTrafico)`. Procesa en bloques de 500 filas.
     - **Casuística 4 (`RN-SIT-041`):** Valida anti-colisión genealógica: comprueba que `codigoAnterior` y `codigoReubicado` no sean iguales a `codigoUnico`, no estén duplicados en el lote y no existan ya vinculados a otros sitios en base de datos.
     - **Casuística 5 (`RN-SIT-042`):** Resuelve identificadores buscando primero por `codigoUnico` y luego por `codigoSeguimientoBys`.
     - **Casuística 6 (`RN-SIT-006`):** Valida unicidad global de `nombreEstacion`.
   - Persiste los resultados preliminares en `sitio_importacion_filas` con `sessionImportId`.
3. **Ejecución Parcial Segura y Cascadas (Paso 3):**
   - El cliente envía `POST /ejecutar` con `sessionImportId`.
   - Se recuperan del lote exclusivamente las filas con estado `OK` (`RN-SIT-035`). Las filas con `ERROR` son ignoradas de la actualización.
   - Se procesan en bloques de 100 registros (`batch_size=100`):
     - Si se actualizó fecha de baja válida, conmuta en cascada `estado_global = 'INACTIVO'` y `operatividad_global = 'INOPERATIVO'` (`RN-SIT-039`).
     - Si se actualizó última fecha de tráfico, recalcula la vigencia de tráfico móvil en memoria.
     - Inserta en `sitios_auditoria_log` una fila por cada campo modificado con origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`).
4. **Finalización y Event Streaming:**
   - Retorna `200 OK` con conteo de actualizados y `MSG-SIT-SUC-003`.
   - Publica en Apache Kafka MSK el evento `ImportacionMasivaCicloVidaCompletadaEvent`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint 1: Validación Semántica de Archivo (Paso 2)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/ciclo-vida/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Parámetro | Tipo | Ubicación | Obligatorio | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| `file` | Binary | Form-Data | Sí | Archivo en formato `.xlsx` o `.csv` (hasta 1,000 KB). |
| `casuistica` | String | Form-Data | Sí | Código de la casuística (`ESTADO_OPERATIVIDAD`, `FECHA_BAJA`, `ULTIMA_FECHA_TRAFICO`, `CODIGO_REUBICADO`, `FECHA_MASTER_PLAN`, `NOMBRE_ESTACION`). |
| `mapeoColumnas` | String (JSON) | Form-Data | No | JSON con personalización de columnas omitidas. |

### 5.2 Endpoint 2: Ejecución del Lote Validado (Paso 3)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/ciclo-vida/ejecutar`
* **Content-Type:** `application/json`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Campo | Tipo | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| `sessionImportId` | UUID | Sí | Identificador único de sesión obtenido en la fase de validación. |
| `casuistica` | String | Sí | Casuística validada coincidente con la sesión. |
| `confirmadoPorUsuario` | Boolean | Sí | Debe ser `true` indicando confirmación en modal `MSG-SIT-CNF-002`. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de Validación (Paso 2)
* **HTTP Status:** `200 OK`

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `sessionImportId` | UUID | Identificador de sesión para enlazar la ejecución. |
| `casuistica` | String | Casuística procesada. |
| `totalFilas` | Integer | Total de registros analizados. |
| `totalValidos` | Integer | Cantidad de registros en estado `OK`. |
| `totalErrores` | Integer | Cantidad de registros en estado `ERROR`. |
| `resultados` | Array | Lista paginada: `filaNumero`, `codigoUnico`, `estado`, `observacion`. |

### 6.2 Respuesta de Ejecución (Paso 3)
* **HTTP Status:** `200 OK`

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `sessionImportId` | UUID | Identificador del lote ejecutado. |
| `totalActualizados` | Integer | Conteo de sitios persistidos exitosamente. |
| `totalOmitidos` | Integer | Conteo de filas omitidas por contener errores. |
| `mensaje` | String | Texto oficial `MSG-SIT-SUC-003`. |
| `timestamp` | OffsetDateTime | Momento de culminación de la persistencia. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Response Validación (`POST .../validar`)
```json
{
  "sessionImportId": "3b241101-7299-4a0b-934c-1d11e8609a32",
  "casuistica": "ESTADO_OPERATIVIDAD",
  "totalFilas": 30,
  "totalValidos": 28,
  "totalErrores": 2,
  "resultados": [
    {
      "filaNumero": 5,
      "codigoUnico": "LI00045",
      "estado": "ERROR",
      "observacion": "Operatividad global del sitio: revise el estado y la operatividad del sitio"
    },
    {
      "filaNumero": 6,
      "codigoUnico": "LI00046",
      "estado": "ERROR",
      "observacion": "Estado global del sitio: revise la fecha de baja de sitio en el template"
    },
    {
      "filaNumero": 7,
      "codigoUnico": "LI01044",
      "estado": "OK",
      "observacion": null
    }
  ]
}
```

### 7.2 Request Ejecución (`POST .../ejecutar`)
```json
{
  "sessionImportId": "3b241101-7299-4a0b-934c-1d11e8609a32",
  "casuistica": "ESTADO_OPERATIVIDAD",
  "confirmadoPorUsuario": true
}
```

### 7.3 Response Ejecución Exitosa (`POST .../ejecutar`)
```json
{
  "sessionImportId": "3b241101-7299-4a0b-934c-1d11e8609a32",
  "casuistica": "ESTADO_OPERATIVIDAD",
  "totalActualizados": 28,
  "totalOmitidos": 2,
  "mensaje": "Importación masiva completada exitosamente. Se actualizaron 28 registros.",
  "timestamp": "2026-10-02T13:50:00.123Z"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

### 8.1 Evento Kafka: `ImportacionMasivaCicloVidaCompletadaEvent`
* **Tópico:** `telecom.sites.eventos.v1`
* **Key:** `sessionImportId`
* **Payload:**

```json
{
  "eventId": "a749320b-226e-44e2-881c-0b92efb11234",
  "eventType": "ImportacionMasivaCicloVidaCompletadaEvent",
  "timestamp": "2026-10-02T13:50:00.150Z",
  "sessionImportId": "3b241101-7299-4a0b-934c-1d11e8609a32",
  "casuistica": "ESTADO_OPERATIVIDAD",
  "totalActualizados": 28,
  "totalOmitidos": 2,
  "usuarioId": "USR_OPERACIONES_01",
  "origen": "IMPORTACIÓN MASIVA"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL (PostgreSQL)

```sql
-- Tablas maestras de control y persistencia
CREATE TABLE IF NOT EXISTS sitio_importacion_lotes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_import_id UUID NOT NULL UNIQUE,
    entidad VARCHAR(50) NOT NULL,
    total_filas INT NOT NULL,
    total_validos INT NOT NULL,
    total_errores INT NOT NULL,
    total_actualizados INT DEFAULT 0,
    estado VARCHAR(20) NOT NULL CHECK (estado IN ('VALIDADO', 'EN_EJECUCION', 'COMPLETADO', 'ERROR')),
    usuario_id VARCHAR(50) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sitio_importacion_filas (
    id BIGSERIAL PRIMARY KEY,
    session_import_id UUID NOT NULL REFERENCES sitio_importacion_lotes(session_import_id) ON DELETE CASCADE,
    fila_numero INT NOT NULL,
    codigo_unico VARCHAR(30) NOT NULL,
    estado VARCHAR(10) NOT NULL CHECK (estado IN ('OK', 'ERROR')),
    observacion TEXT,
    datos_json JSONB NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_ciclo_vida_filas_session ON sitio_importacion_filas(session_import_id, estado);
CREATE INDEX IF NOT EXISTS idx_ciclo_vida_filas_codigo ON sitio_importacion_filas(codigo_unico);
```

### 9.2 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    sitio_importacion_lotes ||--o{ sitio_importacion_filas : "contiene"
    sitios ||--o{ sitios_auditoria_log : "registra cambios"
    
    sitio_importacion_lotes {
        uuid id PK
        uuid session_import_id UK
        string entidad
        int total_filas
        int total_validos
        int total_errores
        int total_actualizados
        string estado
        string usuario_id
        timestamp created_at
    }

    sitio_importacion_filas {
        bigint id PK
        uuid session_import_id FK
        int fila_numero
        string codigo_unico
        string estado
        text observacion
        jsonb datos_json
    }

    sitios {
        varchar codigo_unico PK
        varchar nombre_estacion
        varchar estado_global
        varchar operatividad_global
        date fecha_baja_sitio
        date ultima_fecha_trafico
        date fecha_master_plan
        varchar codigo_anterior
        varchar codigo_reubicado
    }

    sitios_auditoria_log {
        bigint id PK
        varchar codigo_unico FK
        varchar entidad_modificada
        varchar campo_modificado
        text valor_anterior
        text valor_nuevo
        varchar origen_cambio
        varchar usuario_id
        timestamp created_at
    }
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Operaciones / Soporte
    participant Front as Frontend (Angular 17)
    participant GW as AWS API Gateway
    participant Ctrl as LifecycleImportController
    participant ValEngine as SitioLifecycleValidationEngine
    participant BatchService as LifecycleBatchExecutionService
    participant Redis as ElastiCache Redis
    participant DB as Aurora PostgreSQL
    participant Kafka as MSK Apache Kafka

    %% Paso 1 y Paso 2: Validación
    Usuario->>Front: Carga archivo .xlsx y pulsa 'VERIFICAR Y VALIDAR'
    Front->>GW: POST /api/v1/sitios/importacion-masiva/ciclo-vida/validar
    GW->>Ctrl: Petición con Claims JWT
    Ctrl->>ValEngine: validarLoteCicloVida(archivo, casuistica)
    ValEngine->>Redis: getSimilaresAndBysCatalog()
    Redis-->>ValEngine: Códigos similares y catálogo de seguimiento
    ValEngine->>DB: Validar existencia de sitios, códigos anteriores y unicidad
    DB-->>ValEngine: Estados actuales de sitios
    ValEngine->>ValEngine: Ejecutar reglas semánticas (RN-SIT-037 a 042)
    ValEngine->>DB: Persiste sitio_importacion_lotes y sitio_importacion_filas
    DB-->>ValEngine: Confirmación de almacenamiento
    ValEngine-->>Ctrl: ValidationResultDTO (OK: 28, ERROR: 2)
    Ctrl-->>Front: 200 OK con sessionImportId y grilla de resultados
    Front-->>Usuario: Muestra Grilla con Badges OK/ERROR y Badge 'Cantidad de errores: 2'

    %% Paso 3: Confirmación y Ejecución
    Usuario->>Front: Pulsa 'CONFIRMAR Y COMENZAR IMPORTACIÓN' y acepta modal MSG-SIT-CNF-002
    Front->>GW: POST /api/v1/sitios/importacion-masiva/ciclo-vida/ejecutar
    GW->>Ctrl: Delegación a controlador
    Ctrl->>BatchService: ejecutarLoteCicloVida(sessionImportId)
    BatchService->>DB: SELECT filas WHERE session_import_id=? AND estado='OK' (RN-SIT-035)
    DB-->>BatchService: Retorna 28 registros conformes
    
    loop Chunks de 100 registros
        BatchService->>DB: UPDATE masivo de atributos de sitios (con cascada por baja)
        BatchService->>DB: INSERT masivo en sitios_auditoria_log con origen 'IMPORTACIÓN MASIVA' (RN-SIT-036)
    end
    
    BatchService->>DB: UPDATE sitio_importacion_lotes SET estado='COMPLETADO'
    BatchService->>Kafka: Publish ImportacionMasivaCicloVidaCompletadaEvent
    BatchService-->>Ctrl: ExecutionResultDTO (28 actualizados, 2 omitidos)
    Ctrl-->>Front: 200 OK con MSG-SIT-SUC-003
    Front-->>Usuario: Refresca grilla con 'ACTUALIZADO CORRECTAMENTE' y Toast de Éxito
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico - Cumplido
- [x] Contratos OpenAPI 3.0 definidos para validación y ejecución de ciclo de vida.
- [x] Reglas semánticas `RN-SIT-037` a `RN-SIT-042` modeladas en la arquitectura backend.
- [x] Esquema DDL en Aurora PostgreSQL listo con soporte para trazabilidad genealógica.
- [x] Estrategia de desduplicación temporal en memoria (`max(fecha)`) y chunks de 100 acordada.
- [x] Esquema del evento Apache Kafka `ImportacionMasivaCicloVidaCompletadaEvent` definido.

### Definition of Done (DoD) Técnico - Criterios de Aceptación
- [ ] Implementación de `SitioLifecycleValidationEngine` en Spring Boot 3 con cobertura $\ge 85\%$.
- [ ] Pruebas unitarias de las 6 casuísticas con JUnit 5 cubriendo casos positivos y negativos.
- [ ] Verificación de cascada automática: asignación de fecha de baja apaga estado y operatividad.
- [ ] Verificación de desduplicación heurística en tráfico con lotes de prueba que contienen códigos repetidos.
- [ ] Directivas RBAC en Angular 17 operando con denegación silenciosa según token de sesión.
- [ ] Pipeline CI/CD superado sin fallos ni vulnerabilidades críticas en SonarQube.
