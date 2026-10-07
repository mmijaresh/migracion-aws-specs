---
id: HU-SIT-005
title: "Especificación Técnica: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: sites_inventory
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-005 -- Especificación Técnica: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud, Especialistas de Datos y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_ADMIN`, `ROLE_OPERACIONES`, `ROLE_IMPLEMENTADOR`) según `RN-SIT-005`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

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

Esta especificación técnica diseña la arquitectura, contratos OpenAPI, lógica de validación desacoplada, procesamiento parcial en lote tolerante a fallos (`RN-SIT-035`), persistencia transaccional en Amazon Aurora PostgreSQL y auditoría atómica (`RN-SIT-036`) para el asistente de importación masiva de 3 pasos en `ms-sites-inventory`.

El servicio opera con:
* **Microservicio:** `ms-sites-inventory`
* **Stack Tecnológico:** Spring Boot 3.3.x, Java 21 LTS, Apache POI 5.2.x (para procesamiento Excel `.xlsx`), OpenCSV 5.9 (para `.csv`), Spring Data JPA con Hibernate 6.x.
* **Capa Frontend:** Angular 17 con arquitectura Standalone Components, Reactive Forms y RxJS.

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
* **Uso:** Precarga en memoria RAM de los valores válidos de las 24 entidades para resolución de validaciones a velocidad sub-milisegundo durante el Paso 2.
* **TTL:** 12 horas con invalidación reactiva ante cambios en tablas de catálogo.

### 2.3 Event Streaming Asíncrono (Amazon Managed Streaming for Apache Kafka - MSK)
* **Tópico Kafka:** `telecom.sites.eventos.v1`
* **Evento Emitido:** `ImportacionMasivaCompletadaEvent`
* **Propósito:** Notificar a sistemas analíticos y tableros de control sobre la finalización del lote y volumen de sitios actualizados.

---

## 3. Tabla de Errores de Conectividad y Salud

| Código Error | Origen / Causa | Impacto en Operación | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación del pool HikariCP en guardado masivo | Falla en persistencia del lote | Reintentos configurados (3 intentos con backoff de 500ms). Si persiste, rollback del bloque y error 503. |
| **`AUDIT-LOG-FAIL`** | Error en persistencia de tabla de auditoría | Bloqueo estricto de guardado | Rollback total del lote actual según `RN-SIT-036` y emisión de `MSG-SIT-ERR-013`. |
| **`FILE-FORMAT-INVALID`**| Archivo con formato distinto a .xlsx o .csv | Rechazo en Paso 1 | Interceptor de validación previa lanza `InvalidFileFormatException` con `MSG-SIT-ERR-017`. |
| **`FILE-SIZE-EXCEEDED`** | Archivo excede 1,000 KB o 15,000 registros | Sobrecarga de memoria | Validador rechaza payload con `413 Payload Too Large` antes de procesar streams. |
| **`REDIS-UNAVAILABLE`**  | Caída de nodo ElastiCache Redis | Validación en Paso 2 lenta | Fallback automático a consulta directa a tablas maestras en Aurora PostgreSQL. |

---

## 4. Narrativa Técnica del Proceso

El flujo de ejecución del asistente de 3 pasos comprende las siguientes fases:

1. **Paso 1: Ingesta y Prevalidación Estructural:**
   - El cliente envía archivo y código de entidad a `POST /api/v1/sitios/importacion-masiva/validar`.
   - Se valida el MIME type (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv`) y tamaño $\le 1\text{ MB}$.
   - Se leen las cabeceras de columnas y se retorna un identificador de sesión de importación (`sessionImportId` en UUIDv4) junto con las columnas detectadas.
2. **Paso 2: Validación Detallada Fila por Fila (Validation Engine):**
   - El motor `SitioImportValidationEngine` ejecuta validaciones en memoria usando streams:
     - **Existencia (`RN-SIT-032`):** Consulta por lote (`batch in`) contra `sitios` activos; descarta sitios inexistentes o de `BYS` con `MSG-SIT-ERR-014`.
     - **Catálogo (`RN-SIT-033`):** Compara valores contra conjuntos de Redis; inconsistencias tipográficas emiten `MSG-SIT-ERR-015`.
     - **Obligatoriedad (`RN-SIT-034`):** Comprueba presencia de campos requeridos; celdas vacías emiten `MSG-SIT-ERR-016`.
   - Genera grilla de resultados con `estado: OK | ERROR` y observaciones. Registra el lote temporal en la tabla `sitio_importacion_lotes`.
3. **Paso 3: Confirmación y Procesamiento Parcial Seguro (`RN-SIT-035`):**
   - El cliente envía `POST /api/v1/sitios/importacion-masiva/ejecutar` con `sessionImportId`.
   - El servicio recupera del lote exclusivamente los registros con estado `OK`. Las filas `ERROR` son descartadas de la actualización sin detener el proceso.
   - Aplica persistencia transaccional dividida en chunks de 100 registros (`batch_size=100`) para optimizar I/O y evitar bloqueos de tabla.
4. **Auditoría Transaccional Inmutable (`RN-SIT-036`):**
   - Para cada sitio actualizado, inserta en `sitios_auditoria_log` un registro comparativo con origen `"IMPORTACIÓN MASIVA"`, identificador de usuario y timestamp. Si la auditoría falla, toda la transacción del chunk se revierte con `MSG-SIT-ERR-013`.
5. **Notificación y Event Streaming:**
   - Retorna `200 OK` con conteo de registros actualizados y mensaje `MSG-SIT-SUC-003`.
   - Publica en Kafka el evento `ImportacionMasivaCompletadaEvent`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint 1: Validación Fila por Fila de Archivo (Paso 2)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Parámetro | Tipo | Ubicación | Obligatorio | Descripción / Regla |
| :--- | :--- | :--- | :---: | :--- |
| `file` | Binary | Form-Data | Sí | Archivo en formato `.xlsx` o `.csv` (hasta 1,000 KB). |
| `entidad` | String | Form-Data | Sí | Código de la entidad a actualizar (ej. `LEYENDA_TORRE`, `FECHA_BAJA`). |
| `mapeoColumnas` | String (JSON) | Form-Data | No | JSON con lista de columnas seleccionadas/omitidas por el usuario. |

### 5.2 Endpoint 2: Ejecución Parcial Segura del Lote (Paso 3)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/ejecutar`
* **Content-Type:** `application/json`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Campo | Tipo | Obligatorio | Descripción / Validación |
| :--- | :--- | :---: | :--- |
| `sessionImportId` | UUID | Sí | Identificador único de la sesión de validación generada en Paso 2. |
| `entidad` | String | Sí | Entidad validada coincidente con la sesión. |
| `confirmadoPorUsuario` | Boolean | Sí | Debe ser `true` indicando aceptación explícita en modal `MSG-SIT-CNF-002`. |

### 5.3 Endpoints de Soporte: Plantillas y Catálogos (Paso 1)
* `GET /api/v1/sitios/importacion-masiva/plantillas/{entidad}`: Descarga plantilla Excel `.xlsx` con cabeceras oficiales.
* `GET /api/v1/sitios/importacion-masiva/catalogos/{entidad}`: Descarga archivo Excel `.xlsx` con listas maestras válidas.

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de Validación (Paso 2)
* **HTTP Status:** `200 OK`

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `sessionImportId` | UUID | Identificador de la sesión de validación para ejecutar en Paso 3. |
| `entidad` | String | Código de entidad procesada. |
| `totalFilas` | Integer | Total de registros analizados. |
| `totalValidos` | Integer | Cantidad de registros en estado `OK`. |
| `totalErrores` | Integer | Cantidad de registros en estado `ERROR`. |
| `resultados` | Array | Lista paginada de resultados: `codigoUnico`, `estado`, `observacion`, `datos`. |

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
  "sessionImportId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "entidad": "LEYENDA_TORRE",
  "totalFilas": 50,
  "totalValidos": 48,
  "totalErrores": 2,
  "resultados": [
    {
      "filaNumero": 2,
      "codigoUnico": "LI07395",
      "estado": "ERROR",
      "observacion": "Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"
    },
    {
      "filaNumero": 3,
      "codigoUnico": "BYS_CANDIDATO_04",
      "estado": "ERROR",
      "observacion": "No se pudo procesar ya que no existe o pertenece a BYS."
    },
    {
      "filaNumero": 4,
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
  "sessionImportId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "entidad": "LEYENDA_TORRE",
  "confirmadoPorUsuario": true
}
```

### 7.3 Response Ejecución Exitosa (`POST .../ejecutar`)
```json
{
  "sessionImportId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "entidad": "LEYENDA_TORRE",
  "totalActualizados": 48,
  "totalOmitidos": 2,
  "mensaje": "Importación masiva completada exitosamente. Se actualizaron 48 registros.",
  "timestamp": "2026-10-02T13:45:00.123Z"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

### 8.1 Evento Kafka: `ImportacionMasivaCompletadaEvent`
* **Tópico:** `telecom.sites.eventos.v1`
* **Key:** `sessionImportId`
* **Payload:**

```json
{
  "eventId": "e91b6540-3a1b-4f9e-a89c-5e9d9e6027a1",
  "eventType": "ImportacionMasivaCompletadaEvent",
  "timestamp": "2026-10-02T13:45:00.150Z",
  "sessionImportId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "entidad": "LEYENDA_TORRE",
  "totalActualizados": 48,
  "totalOmitidos": 2,
  "usuarioId": "USR_MIGRACION_01",
  "origen": "IMPORTACIÓN MASIVA"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL (PostgreSQL)

```sql
-- Tabla de control de lotes de importación masiva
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

-- Tabla de detalle temporal de filas procesadas en validación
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

CREATE INDEX IF NOT EXISTS idx_importacion_filas_session ON sitio_importacion_filas(session_import_id, estado);
CREATE INDEX IF NOT EXISTS idx_importacion_filas_codigo ON sitio_importacion_filas(codigo_unico);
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
    actor Usuario as Gestor de Despliegue
    participant Front as Frontend (Angular 17)
    participant GW as AWS API Gateway
    participant Ctrl as ImportacionMasivaController
    participant ValEngine as SitioImportValidationEngine
    participant BatchService as SitioBatchExecutionService
    participant Redis as ElastiCache Redis
    participant DB as Aurora PostgreSQL
    participant Kafka as MSK Apache Kafka

    %% Paso 1 y Paso 2: Validación
    Usuario->>Front: Carga archivo .xlsx y pulsa 'VERIFICAR Y VALIDAR'
    Front->>GW: POST /api/v1/sitios/importacion-masiva/validar (Multipart)
    GW->>Ctrl: Petición autorizada con Claims JWT
    Ctrl->>ValEngine: procesarYValidar(archivo, entidad, mapeo)
    ValEngine->>Redis: getCatalogos(entidad)
    Redis-->>ValEngine: Retorna listas válidas
    ValEngine->>DB: Validar existencia masiva en tabla sitios (RN-SIT-032)
    DB-->>ValEngine: Sitios existentes / inexistentes
    ValEngine->>ValEngine: Validar tipos, formatos y obligatorios (RN-SIT-033, 034)
    ValEngine->>DB: Persiste sitio_importacion_lotes y sitio_importacion_filas
    DB-->>ValEngine: Confirmación de persistencia
    ValEngine-->>Ctrl: ValidationResultDTO (OK: 48, ERROR: 2)
    Ctrl-->>Front: 200 OK con sessionImportId y grilla de resultados
    Front-->>Usuario: Muestra Grilla con Badges OK/ERROR y Badge 'Cantidad de errores: 2'

    %% Paso 3: Confirmación y Ejecución
    Usuario->>Front: Pulsa 'CONFIRMAR Y COMENZAR IMPORTACIÓN' y acepta modal MSG-SIT-CNF-002
    Front->>GW: POST /api/v1/sitios/importacion-masiva/ejecutar (sessionImportId)
    GW->>Ctrl: Delegación a controlador
    Ctrl->>BatchService: ejecutarImportacionParcial(sessionImportId)
    BatchService->>DB: SELECT filas WHERE session_import_id=? AND estado='OK' (RN-SIT-035)
    DB-->>BatchService: Retorna 48 registros conformes
    
    loop Chunks de 100 registros
        BatchService->>DB: UPDATE masivo de atributos de sitios
        BatchService->>DB: INSERT masivo en sitios_auditoria_log con origen 'IMPORTACIÓN MASIVA' (RN-SIT-036)
    end
    
    BatchService->>DB: UPDATE sitio_importacion_lotes SET estado='COMPLETADO'
    BatchService->>Kafka: Publish ImportacionMasivaCompletadaEvent
    BatchService-->>Ctrl: ImportacionEjecutadaDTO (48 actualizados, 2 omitidos)
    Ctrl-->>Front: 200 OK con MSG-SIT-SUC-003
    Front-->>Usuario: Refresca grilla con 'ACTUALIZADO CORRECTAMENTE' y Toast de Éxito
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico - Cumplido
- [x] Contratos REST OpenAPI 3.0 definidos para `/validar` y `/ejecutar`.
- [x] Esquema DDL en Aurora PostgreSQL diseñado con tablas de control `sitio_importacion_lotes` y `sitio_importacion_filas`.
- [x] Estrategia de procesamiento tolerante a fallos (`batch_size=100`) acordada para `RN-SIT-035`.
- [x] Regla de auditoría atómica `RN-SIT-036` formalizada con rollback en caso de fallo.
- [x] Esquema del evento Apache Kafka `ImportacionMasivaCompletadaEvent` definido.

### Definition of Done (DoD) Técnico - Criterios de Aceptación
- [ ] Implementación de `SitioImportValidationEngine` en Spring Boot 3 con pruebas unitarias ($\ge 85\%$ cobertura).
- [ ] Implementación de `SitioBatchExecutionService` con persistencia en bloques de 100 y transacciones controladas.
- [ ] Pruebas de integración con Testcontainers verificando que filas `ERROR` se omiten y filas `OK` se actualizan.
- [ ] Verificación de auditoría: cada fila persistida cuenta con su registro en `sitios_auditoria_log` con origen `"IMPORTACIÓN MASIVA"`.
- [ ] Componente Standalone Angular 17 del Wizard de 3 pasos con manejo de estados RxJS y paginación reactiva.
- [ ] Pipeline CI/CD superado sin vulnerabilidades críticas en escaneo SAST/SonarQube.
