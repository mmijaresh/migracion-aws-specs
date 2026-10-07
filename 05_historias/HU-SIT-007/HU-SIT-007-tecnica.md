---
id: HU-SIT-007
title: "Especificación Técnica: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-007 -- Especificación Técnica: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud, Especialistas GIS y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de actualización masiva de georreferenciación y regulación penitenciaria de Sites Inventory. Resto de secciones preservadas íntegramente.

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

Esta especificación técnica diseña la arquitectura, contratos OpenAPI, motor de validación geográfica y territorial jerárquica (`RN-SIT-043`, `RN-SIT-044`), algoritmo de resolución espacial automática de centros poblados por proximidad (`RN-SIT-045`), inserción atómica de inspecciones técnicas (`RN-SIT-047`), persistencia en Amazon Aurora PostgreSQL con extensión PostGIS y auditoría atómica (`RN-SIT-036`) para las casuísticas de ubicación y regulación penitenciaria en `ms-sites-inventory`.

* **Microservicio:** `ms-sites-inventory`
* **Stack Tecnológico:** Spring Boot 3.3.x, Java 21 LTS, Hibernate Spatial / PostGIS, Apache POI 5.2.x, OpenCSV 5.9, Spring Data JPA.
* **Capa Frontend:** Angular 17 Standalone Components con directivas de seguridad RBAC (`*hasRole('Operaciones')`).

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL con PostGIS)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 con extensión PostGIS 3.4 (Amazon Aurora Serverless v2) |
| **Host / Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` con procesamiento por bloques (`batch_size: 100`) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 30`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Caché de Ubigeo y Centros Poblados (Amazon ElastiCache Redis)
* **Cluster:** `redis-sitios-catalogos-prod.cache.amazonaws.com:6379`
* **Propósito:** Resolución en memoria de la jerarquía Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito y pre-filtrado de centros poblados por distrito para minimizar latencia en validación masiva.

### 2.3 Event Streaming Asíncrono (Amazon Managed Streaming for Apache Kafka - MSK)
* **Tópico Kafka:** `telecom.sites.eventos.v1`
* **Evento Emitido:** `ImportacionMasivaUbicacionCompletadaEvent`
* **Propósito:** Notificar a sistemas cartográficos, herramientas de radiofrecuencia (Atoll/Planet) y tableros de cobertura sobre la georreferenciación de sitios.

---

## 3. Tabla de Errores de Conectividad y Salud

| Código Error | Origen / Causa | Impacto en Operación | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP en guardado masivo | Falla en persistencia del lote | Reintentos configurados (3x con backoff 500ms). Si persiste, rollback del chunk y error 503. |
| **`AUDIT-LOG-FAIL`** | Error en persistencia de tabla de auditoría | Bloqueo estricto de guardado | Rollback atómico del registro según `RN-SIT-036` y emisión de `MSG-SIT-ERR-013`. |
| **`INVALID-COORDINATES`** | Coordenadas con comas o no decimales | Rechazo en Paso 2 | Marcación de fila como `ERROR` con `MSG-SIT-ERR-032` a `035`. |
| **`UBIGEO-HIERARCHY-ERROR`**| Inconsistencia Provincia/Distrito/CCPP | Rechazo en Paso 2 | Marcación de fila como `ERROR` con `MSG-SIT-ERR-037` a `039`. |
| **`SPATIAL-CALC-FAIL`** | Falla en función de distancia PostGIS | Fallback centro poblado | Asigna centro poblado capital de distrito y emite log de advertencia. |

---

## 4. Narrativa Técnica del Proceso

El procesamiento de las casuísticas de ubicación y penitenciarios ejecuta el siguiente flujo:

1. **Intercepción y Validación RBAC (`RN-SIT-005`):**
   - El filtro `BulkOperationSecurityInterceptor` comprueba que el token JWT del usuario contenga el rol `Operaciones` o scope `sites_inventory:bulk:ubicacion`. Si carece de acceso, rechaza con `403 Forbidden`.
2. **Validación Sintáctica y Jerárquica en Paso 2:**
   - El servicio `SitioUbicationValidationEngine` procesa el stream del archivo:
     - **Coordenadas y Altitud (`RN-SIT-043`):** Valida el formato numérico decimal con signo y punto (`/^-?\d+\.\d+$/`). Si contiene comas o letras, emite `MSG-SIT-ERR-033` o `MSG-SIT-ERR-035`. Valida `msnm` numérico $\ge 0$ (`MSG-SIT-ERR-036`).
     - **Jerarquía de Ubigeo (`RN-SIT-044`):** Comprueba que el departamento exista en Redis/BD, que la provincia pertenezca al departamento (`MSG-SIT-ERR-037`) y que el distrito pertenezca a la provincia (`MSG-SIT-ERR-038`).
     - **Resolución Espacial de Centro Poblado (`RN-SIT-045`):** Si `centro_poblado` viene informado, valida su pertenencia al distrito (`MSG-SIT-ERR-039`). Si viene vacío, invoca el módulo `CentroPobladoSpatialResolver`:
       ```sql
       SELECT ccpp.id, ccpp.nombre 
       FROM centros_poblados ccpp 
       WHERE ccpp.distrito_id = :distritoId 
       ORDER BY ccpp.geom <-> ST_SetSRID(ST_MakePoint(:longitud, :latitud), 4326) 
       LIMIT 1;
       ```
       El centro poblado resuelto se inyecta en el payload de la fila y se califica con estado `OK`.
     - **Inspección Técnica (`RN-SIT-046`):** Si se incluye fecha de inspección, valida que esté comprendida entre `01/01/1990` y `current_date` (`MSG-SIT-ERR-040`).
     - **Alrededor Penitenciarios (`RN-SIT-048`):** Valida coincidencia contra valores 'SI' / 'NO'.
   - Persiste los resultados temporales en `sitio_importacion_filas` bajo `sessionImportId`.
3. **Ejecución Parcial Segura en Paso 3 (`RN-SIT-035`):**
   - Recupera exclusivamente las filas en estado `OK`. Las filas `ERROR` son ignoradas.
   - Procesa en chunks de 100 registros:
     - Actualiza las tablas `sitios` y `ubicaciones_sitio` (latitud, longitud, dirección, ubigeo, msnm, alrededor_penitenciario).
     - Si se proveyó inspección, inserta una fila en `sitios_inspecciones` con `fuente = 'actualizacion_masiva_codigos_unicos'` (`RN-SIT-047`).
     - Inserta los registros comparativos en `sitios_auditoria_log` con origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`).
4. **Notificación y Publicación Kafka:**
   - Retorna `200 OK` con conteo de registros persistidos y `MSG-SIT-SUC-003`.
   - Publica en Apache Kafka MSK el evento `ImportacionMasivaUbicacionCompletadaEvent`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint 1: Validación de Archivo de Ubicación (Paso 2)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/ubicacion/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Parámetro | Tipo | Ubicación | Obligatorio | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| `file` | Binary | Form-Data | Sí | Archivo Excel `.xlsx` o `.csv` (hasta 1,000 KB). |
| `casuistica` | String | Form-Data | Sí | `LEYENDA_UBICACION` o `ALREDEDOR_PENITENCIARIOS`. |
| `mapeoColumnas` | String (JSON) | Form-Data | No | JSON con columnas seleccionadas/omitidas. |

### 5.2 Endpoint 2: Ejecución del Lote Validado (Paso 3)
* **Método:** `POST`
* **Ruta:** `/api/v1/sitios/importacion-masiva/ubicacion/ejecutar`
* **Content-Type:** `application/json`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`

| Campo | Tipo | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| `sessionImportId` | UUID | Sí | Identificador único de sesión obtenido en la validación. |
| `casuistica` | String | Sí | Casuística coincidente con la sesión. |
| `confirmadoPorUsuario` | Boolean | Sí | Debe ser `true` indicando aceptación en modal `MSG-SIT-CNF-002`. |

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
| `resultados` | Array | Lista paginada: `filaNumero`, `codigoUnico`, `estado`, `observacion`, `centroPobladoAutoResuelto`. |

### 6.2 Respuesta de Ejecución (Paso 3)
* **HTTP Status:** `200 OK`

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `sessionImportId` | UUID | Identificador del lote ejecutado. |
| `totalActualizados` | Integer | Conteo de sitios persistidos exitosamente. |
| `totalOmitidos` | Integer | Conteo de filas omitidas por contener inconsistencias. |
| `mensaje` | String | Texto oficial `MSG-SIT-SUC-003`. |
| `timestamp` | OffsetDateTime | Momento de culminación de la persistencia. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Response Validación (`POST .../validar`)
```json
{
  "sessionImportId": "8f1a2345-67bc-4890-a123-456789abcdef",
  "casuistica": "LEYENDA_UBICACION",
  "totalFilas": 25,
  "totalValidos": 24,
  "totalErrores": 1,
  "resultados": [
    {
      "filaNumero": 2,
      "codigoUnico": "LI07395",
      "estado": "ERROR",
      "observacion": "El campo latitud debe tener el formato correcto (ejemplo: -14.958982)."
    },
    {
      "filaNumero": 3,
      "codigoUnico": "LI01044",
      "estado": "OK",
      "observacion": null,
      "centroPobladoAutoResuelto": "SANTA ROSA"
    }
  ]
}
```

### 7.2 Request Ejecución (`POST .../ejecutar`)
```json
{
  "sessionImportId": "8f1a2345-67bc-4890-a123-456789abcdef",
  "casuistica": "LEYENDA_UBICACION",
  "confirmadoPorUsuario": true
}
```

### 7.3 Response Ejecución Exitosa (`POST .../ejecutar`)
```json
{
  "sessionImportId": "8f1a2345-67bc-4890-a123-456789abcdef",
  "casuistica": "LEYENDA_UBICACION",
  "totalActualizados": 24,
  "totalOmitidos": 1,
  "mensaje": "Importación masiva completada exitosamente. Se actualizaron 24 registros.",
  "timestamp": "2026-10-02T13:55:00.123Z"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

### 8.1 Evento Kafka: `ImportacionMasivaUbicacionCompletadaEvent`
* **Tópico:** `telecom.sites.eventos.v1`
* **Key:** `sessionImportId`
* **Payload:**

```json
{
  "eventId": "f2345678-90ab-cdef-1234-567890abcdef",
  "eventType": "ImportacionMasivaUbicacionCompletadaEvent",
  "timestamp": "2026-10-02T13:55:00.150Z",
  "sessionImportId": "8f1a2345-67bc-4890-a123-456789abcdef",
  "casuistica": "LEYENDA_UBICACION",
  "totalActualizados": 24,
  "totalOmitidos": 1,
  "usuarioId": "USR_OPERACIONES_01",
  "origen": "IMPORTACIÓN MASIVA"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL (PostgreSQL con PostGIS)

```sql
-- Extensión espacial PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Modificaciones a tablas de sitios y ubicaciones
ALTER TABLE ubicaciones_sitio 
    ADD COLUMN IF NOT EXISTS geom GEOMETRY(Point, 4326),
    ADD COLUMN IF NOT EXISTS al_penitenciario BOOLEAN DEFAULT FALSE;

CREATE INDEX IF NOT EXISTS idx_ubicaciones_geom ON ubicaciones_sitio USING GIST(geom);

-- Tabla de inspecciones técnicas de sitios
CREATE TABLE IF NOT EXISTS sitios_inspecciones (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(30) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE CASCADE,
    tipo_inspeccion VARCHAR(50) NOT NULL,
    fecha_inspeccion DATE NOT NULL,
    usuario_id VARCHAR(50) NOT NULL,
    fuente VARCHAR(50) NOT NULL DEFAULT 'actualizacion_masiva_codigos_unicos',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_inspecciones_codigo ON sitios_inspecciones(codigo_unico);
```

### 9.2 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    sitios ||--o{ ubicaciones_sitio : "georreferenciado en"
    sitios ||--o{ sitios_inspecciones : "registra"
    sitios ||--o{ sitios_auditoria_log : "audita cambios"
    
    sitios {
        varchar codigo_unico PK
        varchar nombre_estacion
        varchar estado_global
        varchar operatividad_global
    }

    ubicaciones_sitio {
        bigint id PK
        varchar codigo_unico FK
        text direccion
        numeric latitud
        numeric longitud
        numeric msnm
        varchar departamento
        varchar provincia
        varchar distrito
        varchar centro_poblado
        boolean al_penitenciario
        geometry geom
    }

    sitios_inspecciones {
        bigint id PK
        varchar codigo_unico FK
        varchar tipo_inspeccion
        date fecha_inspeccion
        varchar usuario_id
        varchar fuente
        timestamp created_at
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
    actor Usuario as Gestor de Operaciones
    participant Front as Frontend (Angular 17)
    participant GW as AWS API Gateway
    participant Ctrl as UbicationImportController
    participant ValEngine as SitioUbicationValidationEngine
    participant SpatialResolver as CentroPobladoSpatialResolver
    participant BatchService as UbicationBatchExecutionService
    participant DB as Aurora PostgreSQL (PostGIS)
    participant Kafka as MSK Apache Kafka

    %% Paso 1 y Paso 2: Validación
    Usuario->>Front: Carga archivo .xlsx y presiona 'VERIFICAR Y VALIDAR'
    Front->>GW: POST /api/v1/sitios/importacion-masiva/ubicacion/validar
    GW->>Ctrl: Petición con Claims JWT
    Ctrl->>ValEngine: validarLoteUbicacion(archivo, casuistica)
    ValEngine->>DB: Validar formato decimal WGS84 y ubigeo jerárquico (RN-SIT-043, 044)
    DB-->>ValEngine: Departamentos, provincias y distritos
    
    opt Centro Poblado vacío en archivo
        ValEngine->>SpatialResolver: resolverCCPPPorProximidad(lat, lon, distrito)
        SpatialResolver->>DB: Consulta PostGIS ST_Distance contra centros_poblados (RN-SIT-045)
        DB-->>SpatialResolver: Retorna CCPP más cercano
        SpatialResolver-->>ValEngine: Asigna centro poblado resuelto
    end
    
    ValEngine->>DB: Persiste sitio_importacion_lotes y sitio_importacion_filas
    DB-->>ValEngine: Confirmación de persistencia
    ValEngine-->>Ctrl: ValidationResultDTO (OK: 24, ERROR: 1)
    Ctrl-->>Front: 200 OK con sessionImportId y grilla de resultados
    Front-->>Usuario: Muestra Grilla con Badges OK/ERROR y Badge 'Cantidad de errores: 1'

    %% Paso 3: Confirmación y Ejecución
    Usuario->>Front: Presiona 'CONFIRMAR Y COMENZAR IMPORTACIÓN' y confirma modal
    Front->>GW: POST /api/v1/sitios/importacion-masiva/ubicacion/ejecutar
    GW->>Ctrl: Delegación a controlador
    Ctrl->>BatchService: ejecutarLoteUbicacion(sessionImportId)
    BatchService->>DB: SELECT filas WHERE session_import_id=? AND estado='OK' (RN-SIT-035)
    DB-->>BatchService: Retorna 24 registros conformes
    
    loop Chunks de 100 registros
        BatchService->>DB: UPDATE masivo en ubicaciones_sitio (coordenadas, ubigeo, penitenciario)
        BatchService->>DB: INSERT en sitios_inspecciones con fuente 'actualizacion_masiva_codigos_unicos' (RN-SIT-047)
        BatchService->>DB: INSERT en sitios_auditoria_log con origen 'IMPORTACIÓN MASIVA' (RN-SIT-036)
    end
    
    BatchService->>DB: UPDATE sitio_importacion_lotes SET estado='COMPLETADO'
    BatchService->>Kafka: Publish ImportacionMasivaUbicacionCompletadaEvent
    BatchService-->>Ctrl: ExecutionResultDTO (24 actualizados, 1 omitido)
    Ctrl-->>Front: 200 OK con MSG-SIT-SUC-003
    Front-->>Usuario: Refresca grilla con 'ACTUALIZADO CORRECTAMENTE' y Toast de Éxito
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico - Cumplido
- [x] Contratos OpenAPI 3.0 definidos para validación y ejecución de ubicación y penitenciarios.
- [x] Reglas de validación WGS84, ubigeo jerárquico y PostGIS (`RN-SIT-043` a `RN-SIT-048`) modeladas.
- [x] Extensión PostGIS y script DDL en Aurora PostgreSQL preparados.
- [x] Estrategia de fallback espacial por proximidad de centros poblados acordada.
- [x] Esquema del evento Apache Kafka `ImportacionMasivaUbicacionCompletadaEvent` formalizado.

### Definition of Done (DoD) Técnico - Criterios de Aceptación
- [ ] Implementación de `SitioUbicationValidationEngine` en Spring Boot 3 con cobertura $\ge 85\%$.
- [ ] Implementación de `CentroPobladoSpatialResolver` con pruebas de proximidad espacial en PostGIS.
- [ ] Inserción transaccional de inspecciones técnicas en `sitios_inspecciones` verificada.
- [ ] Pruebas unitarias de las reglas WGS84 y ubigeo en cascada con JUnit 5.
- [ ] Directiva Angular 17 de seguridad RBAC (`Operaciones`) operando con denegación silenciosa.
- [ ] Pipeline CI/CD superado sin vulnerabilidades críticas en SonarQube.
