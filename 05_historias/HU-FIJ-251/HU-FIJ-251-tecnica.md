---
id: HU-FIJ-251
title: "Especificación Técnica: Tablero Read-Only y Exportación de Auditoría Económica PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-251 — Tablero Read-Only y Exportación de Auditoría Económica PIN

## 1. Alcance General y Propósito del Componente

La presente especificación técnica formaliza la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo de persistencia PostgreSQL sobre Amazon Aurora Serverless v2, motor de streaming binario de exportación con Apache POI (`SXSSFWorkbook`) y CSV Writer, y diagramas de secuencia E2E para el componente de Tablero Read-Only y Exportación de Auditoría Económica de la Bandeja de PTR Interna Pendiente (`/bandPendientes`), correspondiente a la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza el endpoint legacy alojado en `controllers/cf_plantaInterna/C_bandeja_pendientes.php::exportar`, migrándolo hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, con frontend reactivo en **Angular 18+ (LTS)**. Implementa de manera estricta el blindaje inmutable de solo lectura (`RN-FIJ-017`), eliminando hipervínculos de navegación y botones de acción sobre las filas, proveyendo al mismo tiempo utilitarios de exportación masiva resilientes que operan bajo streaming HTTP para evitar sobrecargas de memoria (OutOfMemoryError), asegurando el aislamiento territorial de datos para usuarios de Empresas Colaboradoras (`custom:eecc_id`) y registrando estampas de auditoría pasiva (`RN-GLO-002`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con endpoint de lectura (`aurora-ro.fija.internal`) para consultas pesadas de reportería.
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Observabilidad y Métricas:** AWS CloudWatch, Micrometer, OpenTelemetry y Prometheus (`/actuator/prometheus`).
* **Manejo de Archivos Temporales en Memoria/Disco:** Apache POI `SXSSFWorkbook` con compresión temporal en `/tmp/poi-streaming/`.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    pendientes:
      id-tipo-planta: 2
      id-estado-plan-en-obra: 3
      estado-ptr-activa: 1
      exportacion:
        max-records-limit: 25000
        excel:
          row-access-window-size: 100
          temp-dir: "/tmp/poi-streaming"
          compress-temp-files: true
        csv:
          encoding: "UTF-8"
          write-bom: true
          delimiter: ","
    seguridad:
      scope-requerido: "fija:ptr_pendiente_pin:read"
      permiso-db-id: 65
spring:
  datasource:
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
      read-only: true
  jpa:
    open-in-view: false
    properties:
      hibernate.jdbc.batch_size: 50
      hibernate.jdbc.fetch_size: 100
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Réplica de lectura inaccesible o latencia > 1000 ms. (Severidad: Alta). | Conmutar dinámicamente consultas al endpoint primario de Aurora. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación de claves JWKS de AWS Cognito. (Severidad: Crítica). | Reintentar sincronización con backoff exponencial. |
| `export.streaming.disk` | `DiskSpaceHealthIndicator` | `UP` | Espacio libre en `/tmp/poi-streaming` < 500 MB. (Severidad: Media). | Ejecutar rutina de purga de archivos temporales huérfanos. |
| `metrics.export` | `PrometheusHealthIndicator` | `UP` | Error en recolección de métricas de exportación. (Severidad: Baja). | Reiniciar colector de Micrometer en contexto Spring. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El proceso de exportación masiva opera mediante un modelo de streaming continuo desde la base de datos hacia el cliente HTTP, desacoplando la consulta de reportería de las transacciones operativas:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET .../pendientes/exportar?formato=xlsx}} \text{Spring Security (Token JWT / Scope: fija:ptr\_pendiente\_pin:read)}$$
$$\implies \text{ABAC Evaluator} \xrightarrow{\text{Si Rol == EECC inyecta: id\_empresa\_colab = custom:eecc\_id}} \text{Aurora Read Replica}$$
$$\implies \text{ExportService (JPA Stream)} \xrightarrow{\text{Cursor JDBC Fetch Size: 100}} \text{SXSSFWorkbook (Memoria: 100 filas, disco: swap)}$$
$$\implies \text{StreamingResponseBody} \xrightarrow{\text{Transfer-Encoding: chunked}} \text{Stream Binario al Cliente} \longrightarrow \text{HTTP 200 OK}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-741: Su sesión ha caducado, recargue la página nuevamente.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-742: Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.`
* `Sin Coincidencias`: code--> `404`:message->`MSG-FIJ-743: No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados.`
* `Error de Compilación`: code--> `500`:message->`MSG-FIJ-744: Ocurrió un error al compilar los registros de la bandeja de pendientes.`
* `Éxito`: code--> `200`:message->`MSG-FIJ-746: Consulta de órdenes de Planta Interna en ejecución completada con éxito.`

---

## 5. Matriz de Endpoints, Parámetros y Payloads OpenAPI 3.0

### 5.1 Especificación de Endpoint Principal de Exportación

* **Método y Ruta:** `GET /api/v1/fija/planta-interna/pendientes/exportar`
* **Descripción:** Genera y descarga el archivo consolidado de auditoría contable en formato Excel (`.xlsx`) o CSV texto plano conteniendo las 11 columnas operativas para el universo total filtrado.
* **Seguridad:** Requiere Bearer Token JWT con claim `scope` conteniendo `fija:ptr_pendiente_pin:read`.
* **Parámetros de Consulta (Query Parameters):**

| Parámetro | Tipo | ¿Oblig.? | Valores Permitidos | Descripción Operativa |
|---|---|:---:|---|---|
| `formato` | String | Sí | `xlsx`, `csv` | Formato del archivo generado. Por defecto `xlsx`. |
| `idProyecto` | Integer | No | IDs de proyectos activos | Filtra órdenes por proyecto macro de red fija. |
| `idSubProyecto` | Integer | No | IDs de subproyectos PIN | Delimita por línea técnica de inversión (ej. `OBRAS 020 CAPEX C.T.`). |
| `itemplan` | String | No | Regex `^[0-9]{2}-[0-9]{10}$` | Búsqueda por código unívoco de obra. |

* **Cabeceras de Respuesta (HTTP Response Headers):**
  * `Content-Type`: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (para `.xlsx`) o `text/csv; charset=UTF-8` (para `.csv`).
  * `Content-Disposition`: `attachment; filename="reporte_ptr_pendientes_pin_YYYYMMDD_HHmmss.[xlsx|csv]"`.
  * `Transfer-Encoding`: `chunked` (permite inicio inmediato de descarga sin esperar la compilación total).

---

## 6. Payloads JSON Exhaustivos y DTOs

### 6.1 DTO Interno de Mapeo de Exportación (`PtrPendienteExportDto`)

```json
{
  "itemplan": "26-6993469121",
  "ptr": "2026-0610000001",
  "subproyecto": "OBRAS 020 CAPEX C.T.",
  "mdfNodo": "CUYA-YAURI",
  "zonal": "CUZCO",
  "eecc": "LARI",
  "fechaPrevistaEjecucion": "2026-11-20",
  "costoMaterial": 1250.00,
  "costoManoObra": 2400.00,
  "costoTotal": 3650.00,
  "idEstadoPtr": 1
}
```

### 6.2 Response 400 Bad Request: Parámetro de Formato Inválido

```json
{
  "timestamp": "2026-11-09T17:35:10Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-400",
  "message": "El formato solicitado no es soportado. Valores permitidos: xlsx, csv.",
  "path": "/api/v1/fija/planta-interna/pendientes/exportar"
}
```

### 6.3 Response 401 Unauthorized: Sesión Caducada (`MSG-FIJ-741`)

```json
{
  "timestamp": "2026-11-09T17:35:12Z",
  "status": 401,
  "error": "Unauthorized",
  "code": "MSG-FIJ-741",
  "message": "Su sesión ha caducado, recargue la página nuevamente.",
  "path": "/api/v1/fija/planta-interna/pendientes/exportar"
}
```

### 6.4 Response 403 Forbidden: Sin Permiso DB ID 65 (`MSG-FIJ-742`)

```json
{
  "timestamp": "2026-11-09T17:35:15Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-742",
  "message": "Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.",
  "path": "/api/v1/fija/planta-interna/pendientes/exportar"
}
```

### 6.5 Response 404 Not Found: Sin Registros para Filtros Aplicados (`MSG-FIJ-743`)

```json
{
  "timestamp": "2026-11-09T17:35:18Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-FIJ-743",
  "message": "No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados.",
  "path": "/api/v1/fija/planta-interna/pendientes/exportar"
}
```

### 6.6 Response 500 Internal Server Error: Falla en Compilación (`MSG-FIJ-744`)

```json
{
  "timestamp": "2026-11-09T17:35:20Z",
  "status": 500,
  "error": "Internal Server Error",
  "code": "MSG-FIJ-744",
  "message": "Ocurrió un error al compilar los registros de la bandeja de pendientes.",
  "path": "/api/v1/fija/planta-interna/pendientes/exportar"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Consulta de Órdenes | Aurora Replica (PostgreSQL) | Síncrono | `SELECT ... FROM fija.ptr_planta_interna JOIN fija.planobra ...` | Lectura no bloqueante con aislamiento `READ_COMMITTED` e `id_tipo_planta = 2` |
| Filtro Territorial EECC | Aurora Replica (PostgreSQL) | Síncrono | `WHERE p.id_empresa_colab = :idEmpresaColab` | Inyección forzosa para perfiles `TERRITORIO_INGENIERIA_CONTRATAS` |
| Auditoría de Exportación | Aurora Master (PostgreSQL) | Asíncrono | `INSERT INTO fija.log_exportacion` | Estampa pasiva con usuario, IP, formato y total de registros exportados |
| Stream Binario Excel/CSV | Cliente HTTP (Browser) | Síncrono | `StreamingResponseBody (chunked)` | Flujo de bytes continuo con buffer de 100 filas en memoria |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema del dominio de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla maestra de proyectos de inversión
CREATE TABLE IF NOT EXISTS fija.proyecto (
    id_proyecto SERIAL PRIMARY KEY,
    nombre_proyecto VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255),
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- Tabla de subproyectos técnicos
CREATE TABLE IF NOT EXISTS fija.subproyecto (
    id_subproyecto SERIAL PRIMARY KEY,
    id_proyecto INT NOT NULL REFERENCES fija.proyecto(id_proyecto),
    nombre_subproyecto VARCHAR(150) NOT NULL,
    id_tipo_planta INT NOT NULL DEFAULT 2, -- 2: Planta Interna
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- Tabla maestra de centrales técnicas / MDF
CREATE TABLE IF NOT EXISTS fija.central (
    id_central SERIAL PRIMARY KEY,
    codigo_central VARCHAR(10) NOT NULL UNIQUE,
    nombre_central VARCHAR(100) NOT NULL,
    id_zonal INT NOT NULL
);

-- Tabla de zonales geográficas
CREATE TABLE IF NOT EXISTS fija.zonal (
    id_zonal SERIAL PRIMARY KEY,
    nombre_zonal VARCHAR(50) NOT NULL UNIQUE
);

-- Tabla de empresas colaboradoras (EECC)
CREATE TABLE IF NOT EXISTS fija.empresa_colab (
    id_empresa_colab SERIAL PRIMARY KEY,
    razon_social VARCHAR(150) NOT NULL UNIQUE,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- Tabla de obras del Plan de Obras (PlanObra)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INT NOT NULL REFERENCES fija.subproyecto(id_subproyecto),
    id_central INT NOT NULL REFERENCES fija.central(id_central),
    id_zonal INT NOT NULL REFERENCES fija.zonal(id_zonal),
    id_empresa_colab INT NOT NULL REFERENCES fija.empresa_colab(id_empresa_colab),
    id_tipo_planta INT NOT NULL DEFAULT 2, -- 2: Planta Interna
    id_estado_plan INT NOT NULL DEFAULT 3, -- 3: EN OBRA (Estado canónico Itemplan)
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Peticiones de Trabajo (PTR) de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    valor_material NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_prevista_ejecucion DATE NOT NULL,
    estado_ptr INT NOT NULL DEFAULT 1, -- 1: PTR Activa (sobre Itemplan 3: EN OBRA)
    fecha_modificacion TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Bitácora y Auditoría Pasiva de Exportaciones
CREATE TABLE IF NOT EXISTS fija.log_exportacion (
    id_log BIGSERIAL PRIMARY KEY,
    id_usuario VARCHAR(50) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    formato_exportacion VARCHAR(10) NOT NULL,
    modulo VARCHAR(50) NOT NULL DEFAULT 'PLANTA_INTERNA_PENDIENTES',
    criterios_filtro JSONB NOT NULL,
    cantidad_registros INT NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices relacionales para optimización de consultas de exportación masiva
CREATE INDEX IF NOT EXISTS idx_planobra_pin_consulta ON fija.planobra (id_tipo_planta, id_subproyecto, id_empresa_colab);
CREATE INDEX IF NOT EXISTS idx_ptr_estado_fecha ON fija.ptr_planta_interna (estado_ptr, fecha_prevista_ejecucion);
CREATE INDEX IF NOT EXISTS idx_ptr_itemplan ON fija.ptr_planta_interna (itemplan);
CREATE INDEX IF NOT EXISTS idx_log_exportacion_usuario ON fija.log_exportacion (id_usuario, fecha_registro DESC);
```

---

## 9. Diagrama de Entidad-Relación (ERD Mermaid)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : contiene
    SUBPROYECTO ||--o{ PLANOBRA : clasifica
    CENTRAL ||--o{ PLANOBRA : localiza
    ZONAL ||--o{ CENTRAL : agrupa
    EMPRESA_COLAB ||--o{ PLANOBRA : ejecuta
    PLANOBRA ||--o{ PTR_PLANTA_INTERNA : genera
    PTR_PLANTA_INTERNA ||--o{ LOG_EXPORTACION : audita

    PROYECTO {
        int id_proyecto PK
        string nombre_proyecto
        boolean activo
    }

    SUBPROYECTO {
        int id_subproyecto PK
        int id_proyecto FK
        string nombre_subproyecto
        int id_tipo_planta
    }

    CENTRAL {
        int id_central PK
        string codigo_central
        string nombre_central
        int id_zonal FK
    }

    ZONAL {
        int id_zonal PK
        string nombre_zonal
    }

    EMPRESA_COLAB {
        int id_empresa_colab PK
        string razon_social
        string ruc
    }

    PLANOBRA {
        string itemplan PK
        int id_subproyecto FK
        int id_central FK
        int id_zonal FK
        int id_empresa_colab FK
        int id_tipo_planta
        int id_estado_plan
    }

    PTR_PLANTA_INTERNA {
        string codigo_ptr PK
        string itemplan FK
        numeric valor_material
        numeric valor_mo
        numeric total_ptr
        date fecha_prevista_ejecucion
        int estado_ptr
    }

    LOG_EXPORTACION {
        bigint id_log PK
        string id_usuario
        string ip_origen
        string formato_exportacion
        jsonb criterios_filtro
        int cantidad_registros
        timestamp fecha_registro
    }
```

---

## 10. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor TDP / Operador EECC (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora Replica (PostgreSQL)
    participant Engine as Export Streaming Engine (POI/CSV)
    participant Log as Logger Auditoría Pasiva

    Note over Usuario,Log: 1. Solicitud de Exportación Masiva desde Consola
    Usuario->>UI: Clic en "btnExportarExcel" o "btnExportarCsv"
    UI->>UI: Activa spnExportacionReporte y deshabilita botones utilitarios
    UI->>GW: GET /api/v1/fija/planta-interna/pendientes/exportar?formato=xlsx&subProy=...
    GW->>GW: Validar Bearer JWT y Scope fija:ptr_pendiente_pin:read (Permiso DB 65)

    alt Token ausente o caducado
        GW-->>UI: HTTP 401 Unauthorized (MSG-FIJ-741)
        UI-->>Usuario: Notificación de sesión expirada
    else Permiso DB ID 65 ausente
        GW-->>UI: HTTP 403 Forbidden (MSG-FIJ-742)
        UI-->>Usuario: Alerta de acceso denegado
    else Token y Scope Válidos
        GW->>Core: Enruta petición autorizada con Claims

        Note over Core,DB: 2. Aplicación de Aislamiento Territorial y Consulta
        Core->>Core: Evaluar Claim custom:eecc_id
        alt Usuario es Operador EECC (Perfil 127)
            Core->>DB: Stream Query con id_tipo_planta = 2 AND id_estado_plan = 3 AND estado_ptr = 1 AND id_empresa_colab = custom:eecc_id
        else Usuario es Gestor TDP (Perfil 110/119/106/149)
            Core->>DB: Stream Query con id_tipo_planta = 2 AND id_estado_plan = 3 AND estado_ptr = 1 (Universo Completo Filtrado)
        end
        DB-->>Core: Retorna Cursor JDBC con registros coincidentes

        alt Cero registros coincidentes
            Core-->>GW: HTTP 404 Not Found (MSG-FIJ-743)
            GW-->>UI: HTTP 404 Not Found
            UI->>UI: Desactiva spinner y restaura botones
            UI-->>Usuario: Alerta flotante informativa (MSG-FIJ-743)
        else Registros Encontrados (45 registros)
            Note over Core,Engine: 3. Compilación por Streaming (Transfer-Encoding: chunked)
            alt Formato Excel (.xlsx)
                Core->>Engine: Inicializar SXSSFWorkbook(windowSize=100)
                Engine->>Engine: Escribir fila de cabecera (11 columnas)
                loop Por cada fila del Cursor JDBC
                    Engine->>Engine: Insertar fila formateando montos monetarios PEN
                end
            else Formato CSV (.csv)
                Core->>Engine: Inicializar CSVWriter con BOM UTF-8 y delimitador comas
                Engine->>Engine: Transmitir cabecera y filas sin truncamiento
            end

            Engine-->>Core: Flujo binario / texto estructurado
            Core->>Log: Registrar estampa pasiva en fija.log_exportacion (RN-GLO-002)
            Core-->>GW: HTTP 200 OK (Stream chunked con Content-Disposition: attachment)
            GW-->>UI: Transmisión de archivo binario
            UI->>UI: Desencadenar descarga automática en navegador
            UI->>UI: Desactiva spinner y despliega tstNotificacionDescarga
            UI-->>Usuario: Descarga finalizada conforme
        end
    end
```

---

## 11. Quality Gates Técnicos y Lineamientos CoE

* **Gobierno de API (`Gobierno API.md`):**
  * Respuestas de error estandarizadas conforme a RFC 7807 (`ProblemDetail`).
  * Endpoints RESTful con verbos semánticos (`GET` para consultas y exportaciones de solo lectura).
  * Cabeceras HTTP estándar para descarga de adjuntos (`Content-Disposition: attachment`).
* **Seguridad y ABAC (`CoE Seguridad.md`):**
  * Validación estricta del scope `fija:ptr_pendiente_pin:read` y Permiso DB ID 65 en API Gateway y Spring Security (`@PreAuthorize`).
  * Aislamiento territorial de datos: Inyección forzosa e inmutable del filtro por contratista para perfiles EECC (`custom:eecc_id`), previniendo cualquier fuga de información financiera inter-contrata.
* **Rendimiento y Escalabilidad Cloud (`CoE Arquitectura.md`):**
  * Utilización de Apache POI `SXSSFWorkbook` con ventana deslizante de 100 filas en memoria y vertido temporal a disco para mantener el consumo de JVM heap $< 256\text{ MB}$ ante exportaciones de hasta 25,000 registros.
  * Consumo exclusivo de la réplica de lectura de Aurora (`aurora-ro.fija.internal`) para evitar contención de bloqueos con transacciones de escritura.
* **Observabilidad (`CoE Observabilidad.md`):**
  * Métrica Micrometer expuesta en `/actuator/prometheus`:
    * `fija_exportacion_solicitudes_total{formato="xlsx|csv",status="200|400|403|404|500"}`
    * `fija_exportacion_duracion_segundos` (Histograma de latencia de exportación).
* **DevSecOps (`Lineamiento DevSecOps.md`):**
  * Cobertura de pruebas unitarias e integración $\ge 85\%$ en Spring Boot 3 (`@WebMvcTest`, `@DataJpaTest`).
  * Calidad SonarQube: 0 vulnerabilidades bloqueantes o críticas (Quality Gate A Passed).
