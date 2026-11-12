---
id: HU-FIJ-249
title: "Especificación Técnica: Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-249 — Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos REST OpenAPI 3.0, modelo relacional PostgreSQL sobre Amazon Aurora Serverless v2, estrategias de indexación y diagramas de secuencia para el microservicio de consulta y filtrado multicriterio de Peticiones de Trabajo (PTR) de Planta Interna en estado de ejecución activa (`EN OBRA`). El componente corresponde a la Bandeja de PTR Interna Pendiente (`/bandPendientes`), enmarcada en la Épica Madre **HL-133** y el Bounded Context **Planta Interna** del dominio Red Fija.

Este microservicio desacopla y moderniza la lógica transaccional legacy alojada en `controllers/cf_plantaInterna/C_bandeja_pendientes.php` (`index`, `getDataTableItem`, `makeHTLMTablaPrincipal`) y su correspondiente vista PHP `V_bandeja_pendientes.php`. La solución To-Be se implementa sobre **Spring Boot 3 (Java 21 LTS)**, con frontend reactivo en **Angular 18+ (LTS)** y persistencia distribuida en **Amazon Aurora Serverless v2 (PostgreSQL 15+)**.

Como directiva arquitectural clave de optimización, el microservicio implementa la regla `RN-FIJ-015`: elimina el parámetro de entrada `idTipoPlanta` del contrato público e inyecta de manera fija, inmutable y transparente los valores `idTipoPlanta = 2` (Planta Interna), `idEstadoPlan = 3` (`EN OBRA` en `fija.planobra`) y `estadoPtr = 1` (PTR activa en `fija.ptr_planta_interna`), erradicando el control legacy redundante de la interfaz de usuario y optimizando las consultas SQL mediante planes de ejecución indexados.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con réplicas de solo lectura (Read Replicas) para consultas analíticas.
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Caché Distribuida:** Amazon ElastiCache for Redis (catálogos de proyectos marco y subproyectos PIN con TTL de 24 horas).
* **Trazabilidad y Observabilidad:** AWS CloudWatch, OpenTelemetry Tracer, Micrometer Prometheus.
* **Seguridad de Red:** AWS Application Load Balancer (ALB), VPC privada con subnets aisladas sin acceso a Internet público.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    pendientes:
      id-tipo-planta-fijo: 2
      id-estado-plan-en-obra: 3
      estado-ptr-activa: 1
      paginacion:
        default-page-size: 15
        max-page-size: 100
      cache:
        catalogos-ttl-minutes: 1440
  security:
    oauth2:
      resource-server:
        jwt:
          issuer-uri: "https://cognito-idp.us-east-1.amazonaws.com/us-east-1_telecom_auth"
          required-scope: "fija:ptr_pendiente_pin:read"
spring:
  datasource:
    hikari:
      pool-name: "HikariPool-FijaPendientesRead"
      maximum-pool-size: 30
      minimum-idle: 10
      idle-timeout: 300000
      connection-timeout: 20000
      read-only: true
  jpa:
    open-in-view: false
    show-sql: false
    properties:
      hibernate.jdbc.batch_size: 50
      hibernate.order_inserts: true
      hibernate.query.plan_cache_max_size: 2048
  data:
    redis:
      host: "redis-cluster.fija.internal"
      port: 6379
      timeout: 2000ms
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Health Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia de lectura > 500 ms. (Severidad: Crítica). | Alertar en CloudWatch y redirigir tráfico a réplica secundaria disponible. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Conexión a Redis inalcanzable. (Severidad: Media). | Fallback transparente a consulta directa en base de datos Aurora. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Fallo en validación de claves JWKS con AWS Cognito. (Severidad: Alta). | Reintentar sincronización de JWKS con backoff exponencial. |
| `diskSpace` | `DiskSpaceHealthIndicator` | `UP` | Espacio en disco del contenedor < 10%. (Severidad: Alta). | Limpieza automática de logs locales y reciclado de tarea ECS. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El endpoint de consulta de órdenes de Planta Interna opera bajo aislamiento de solo lectura optimizado para alta concurrencia:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /api/v1/fija/planta-interna/pendientes?params}} \text{Spring Security (fija:ptr\_pendiente\_pin:read)}$$
$$\implies \text{QueryController} \xrightarrow{\text{Inyectar idTipoPlanta = 2, idEstadoPlan = 3 (EN OBRA), estadoPtr = 1}} \text{ConsultaService}$$
$$\implies \text{Verificar si hay filtro de texto o código unívoco} \xrightarrow{\text{Búsqueda Exacta o ILIKE}} \text{Aurora Read Replica}$$
$$\implies \text{Paginación con PageRequest(page, size, Sort)} \xrightarrow{\text{Total + Data Record}} \text{Response DTO}$$
$$\implies \text{Asentar estampa de acceso pasiva en fija.log\_consulta\_pendientes} \longrightarrow \text{HTTP 200 OK}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-741: Su sesión ha caducado, recargue la página nuevamente.` / `MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-742: Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.`
* `Sin Coincidencias`: code--> `200`:message->`MSG-FIJ-743: No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados.`
* `Consulta Conforme`: code--> `200`:message->`MSG-FIJ-746: Consulta de órdenes de Planta Interna en ejecución completada con éxito.`
* `Validación Payload / Filtros`: code--> `400`:message->`Formato de parámetros de filtro inválido.`
* `Falla Interna`: code--> `500`:message->`MSG-FIJ-744: Ocurrió un error al compilar los registros de la bandeja de pendientes.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/pendientes/filtros` | `GET` | `fija:ptr_pendiente_pin:read` | Recupera catálogos maestros de proyectos y subproyectos activos de Planta Interna para selectores de cabecera. Cacheado en Redis (TTL 24h). |
| `/api/v1/fija/planta-interna/pendientes` | `GET` | `fija:ptr_pendiente_pin:read` | Consulta paginada y filtrada de las 11 columnas de órdenes de Planta Interna en ejecución. Inyecta obligatoriamente `idTipoPlanta = 2`, `idEstadoPlan = 3` (`EN OBRA`) y `estadoPtr = 1` (PTR activa). |

### Parámetros de Consulta para `GET /api/v1/fija/planta-interna/pendientes`
* `idProyecto` (Query, Integer, Opcional): Identificador unívoco del proyecto marco institucional.
* `idSubproyecto` (Query, Integer, Opcional): Identificador del subproyecto PIN (ej. `OBRAS B2B CAPEX C.T.`).
* `itemplan` (Query, String, Opcional): Código de obra exacto (regex: `^[0-9]{2}-[0-9]{10}$`).
* `filtroRapido` (Query, String, Opcional): Término de búsqueda general para filtrado rápido en cualquier columna visible.
* `page` (Query, Integer, Opcional, Default `0`): Índice de página para paginación base cero.
* `size` (Query, Integer, Opcional, Default `15`): Cantidad de registros por página (15, 30, 50, 100).
* `sort` (Query, String, Opcional, Default `fechaEjecucion,desc`): Criterio de ordenamiento.

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: Catálogos de Filtros Iniciales (`GET .../filtros`)

```json
{
  "timestamp": "2026-11-09T18:00:00Z",
  "status": 200,
  "data": {
    "proyectos": [
      {
        "idProyecto": 1,
        "codigo": "PIN",
        "nombre": "PLANTA INTERNA"
      },
      {
        "idProyecto": 2,
        "codigo": "B2B",
        "nombre": "CLIENTES CORPORATIVOS B2B"
      }
    ],
    "subproyectos": [
      {
        "idSubproyecto": 101,
        "idProyecto": 1,
        "codigo": "PIN_CAPEX_CT",
        "nombre": "OBRAS B2B CAPEX C.T."
      },
      {
        "idSubproyecto": 102,
        "idProyecto": 1,
        "codigo": "PIN_CAPEX_CRI",
        "nombre": "OBRAS B2B CAPEX C.RI."
      },
      {
        "idSubproyecto": 103,
        "idProyecto": 1,
        "codigo": "PIN_MW_2026",
        "nombre": "MICROONDAS CAPEX 2026"
      },
      {
        "idSubproyecto": 104,
        "idProyecto": 1,
        "codigo": "PIN_MAY_OPEX",
        "nombre": "OBRAS MAYORISTA OPEX C.T."
      },
      {
        "idSubproyecto": 105,
        "idProyecto": 1,
        "codigo": "PIN_SRV_CACHE",
        "nombre": "OBRAS SERVIDORES CACHE"
      }
    ]
  }
}
```

### 6.2 Response 200 OK: Grilla Paginada de 11 Columnas (`GET .../pendientes`)

```json
{
  "timestamp": "2026-11-09T18:05:00Z",
  "status": 200,
  "code": "MSG-FIJ-746",
  "message": "Consulta de órdenes de Planta Interna en ejecución completada con éxito.",
  "data": {
    "content": [
      {
        "itemplan": "25-5476731912",
        "ptr": "2025-960600001",
        "subproyecto": "OBRAS B2B CAPEX C.T.",
        "mdfNodo": "CUYA-YAURI",
        "zonal": "CUZCO",
        "eecc": "LARI",
        "fechaEjecucion": "2025-11-03",
        "costoMaterial": 9450.00,
        "costoManoObra": 30041.60,
        "costoTotal": 39491.60,
        "estadoPtr": 1
      },
      {
        "itemplan": "25-5843130906",
        "ptr": "2025-951300205",
        "subproyecto": "OBRAS B2B CAPEX C.RI.",
        "mdfNodo": "CA-CALLAO",
        "zonal": "LIMA OESTE",
        "eecc": "DOMINION",
        "fechaEjecucion": "2026-02-24",
        "costoMaterial": 1470.00,
        "costoManoObra": 2347.00,
        "costoTotal": 3817.00,
        "estadoPtr": 1
      },
      {
        "itemplan": "25-6493886972",
        "ptr": "2025-960600002",
        "subproyecto": "OBRAS B2B CAPEX C.T.",
        "mdfNodo": "CUYA-YAURI",
        "zonal": "CUZCO",
        "eecc": "LARI",
        "fechaEjecucion": "2025-11-14",
        "costoMaterial": 0.00,
        "costoManoObra": 20090.32,
        "costoTotal": 20090.32,
        "estadoPtr": 1
      },
      {
        "itemplan": "25-7733413445",
        "ptr": "2025-1580100002",
        "subproyecto": "MICROONDAS CAPEX 2026",
        "mdfNodo": "ICPI-PISCO",
        "zonal": "ICA",
        "eecc": "DOMINION",
        "fechaEjecucion": "2026-01-27",
        "costoMaterial": 5976.00,
        "costoManoObra": 13941.18,
        "costoTotal": 19917.18,
        "estadoPtr": 1
      },
      {
        "itemplan": "25-9123310680",
        "ptr": "2025-961200004",
        "subproyecto": "OBRAS MAYORISTA OPEX C.T.",
        "mdfNodo": "LOIQ-IQUITOS-IQUITOS",
        "zonal": "IQUITOS",
        "eecc": "LARI",
        "fechaEjecucion": "2025-12-28",
        "costoMaterial": 1061.32,
        "costoManoObra": 15705.85,
        "costoTotal": 16767.17,
        "estadoPtr": 1
      },
      {
        "itemplan": "25-9770851729",
        "ptr": "2025-1581500002",
        "subproyecto": "MICROONDAS CAPEX 2026",
        "mdfNodo": "PICH-CHULUCANAS",
        "zonal": "PIURA",
        "eecc": "DOMINION",
        "fechaEjecucion": "2026-01-27",
        "costoMaterial": 5706.00,
        "costoManoObra": 13377.90,
        "costoTotal": 19083.90,
        "estadoPtr": 1
      },
      {
        "itemplan": "26-1011215798",
        "ptr": "2026-1701300097",
        "subproyecto": "OBRAS SERVIDORES CACHE",
        "mdfNodo": "ARAR-AREQUIPA PRX",
        "zonal": "AREQUIPA",
        "eecc": "DOMINION",
        "fechaEjecucion": "2026-06-30",
        "costoMaterial": 1442.08,
        "costoManoObra": 3825.61,
        "costoTotal": 5267.69,
        "estadoPtr": 1
      },
      {
        "itemplan": "26-1030621542",
        "ptr": "2026-1691300051",
        "subproyecto": "OBRAS OPEX CT MAGDALENA ...",
        "mdfNodo": "MAU2-SAN MIGUEL LIM",
        "zonal": "LIMA OESTE",
        "eecc": "DOMINION",
        "fechaEjecucion": "2026-05-17",
        "costoMaterial": 0.00,
        "costoManoObra": 1408.20,
        "costoTotal": 1408.20,
        "estadoPtr": 1
      }
    ],
    "pageable": {
      "pageNumber": 0,
      "pageSize": 15,
      "sort": {
        "empty": false,
        "sorted": true,
        "unsorted": false
      },
      "offset": 0,
      "paged": true,
      "unpaged": false
    },
    "totalElements": 8,
    "totalPages": 1,
    "last": true,
    "size": 15,
    "number": 0,
    "numberOfElements": 8,
    "first": true,
    "empty": false
  }
}
```

### 6.3 Response 403 Forbidden: Sin Permiso DB 65 (`MSG-FIJ-742`)

```json
{
  "timestamp": "2026-11-09T18:10:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-742",
  "message": "Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.",
  "path": "/api/v1/fija/planta-interna/pendientes"
}
```

### 6.4 Response 401 Unauthorized: Token Expirado (`MSG-FIJ-741`)

```json
{
  "timestamp": "2026-11-09T18:11:00Z",
  "status": 401,
  "error": "Unauthorized",
  "code": "MSG-FIJ-741",
  "message": "Su sesión ha caducado, recargue la página nuevamente.",
  "path": "/api/v1/fija/planta-interna/pendientes"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Catálogo de Filtros | Amazon ElastiCache (Redis) | Síncrono | `GET / SETEX` (TTL 1440 min) | Caché de segundo nivel con invalidación ante cambios en subproyectos PIN |
| Órdenes de Planta Interna | Aurora PostgreSQL (Read Replica) | Síncrono | `SELECT ... JOIN` con paginación `LIMIT 15 OFFSET 0` | Consulta de solo lectura desacoplada de la base transaccional master |
| Bitácora de Consulta Pasiva | Aurora PostgreSQL (Master) | Asíncrono | `INSERT INTO fija.log_consulta_pendientes` | Auditoría inmutable de accesos ejecutada en hilo secundario (`@Async`) |
| Métricas de Rendimiento | AWS CloudWatch / OpenTelemetry | Asíncrono | Ingesta de métricas y traces | Trazabilidad de latencia $p95$ y tasa de errores HTTP |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema oficial de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla de Proyectos Corporativos Macro
CREATE TABLE IF NOT EXISTS fija.proyecto (
    id_proyecto SERIAL PRIMARY KEY,
    codigo_proyecto VARCHAR(20) NOT NULL UNIQUE,
    nombre_proyecto VARCHAR(100) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

-- Tabla de Subproyectos Técnicos PIN
CREATE TABLE IF NOT EXISTS fija.subproyecto (
    id_subproyecto SERIAL PRIMARY KEY,
    id_proyecto INT NOT NULL REFERENCES fija.proyecto(id_proyecto),
    codigo_subproyecto VARCHAR(50) NOT NULL UNIQUE,
    nombre_subproyecto VARCHAR(150) NOT NULL,
    id_tipo_planta INT NOT NULL DEFAULT 2, -- 2: Planta Interna
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

-- Tabla de Centrales Técnicas y Salas MDF (Columna MDF/NODO)
CREATE TABLE IF NOT EXISTS fija.central (
    id_central SERIAL PRIMARY KEY,
    codigo_central VARCHAR(20) NOT NULL UNIQUE,
    nombre_central VARCHAR(150) NOT NULL,
    denominacion_mdf_nodo VARCHAR(100) NOT NULL, -- Ej: CUYA-YAURI, CA-CALLAO
    id_zonal INT NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

-- Tabla de Zonales Operativas
CREATE TABLE IF NOT EXISTS fija.zonal (
    id_zonal SERIAL PRIMARY KEY,
    codigo_zonal VARCHAR(20) NOT NULL UNIQUE,
    nombre_zonal VARCHAR(100) NOT NULL -- Ej: CUZCO, LIMA OESTE, ICA
);

-- Tabla de Empresas Colaboradoras (EECC)
CREATE TABLE IF NOT EXISTS fija.empresa_colaboradora (
    id_empresa_colab SERIAL PRIMARY KEY,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    nombre_eecc VARCHAR(150) NOT NULL, -- Ej: LARI, DOMINION
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

-- Tabla Maestro de Obras (Plan Obra de Red Fija)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INT NOT NULL REFERENCES fija.subproyecto(id_subproyecto),
    id_central INT NOT NULL REFERENCES fija.central(id_central),
    id_zonal INT NOT NULL REFERENCES fija.zonal(id_zonal),
    id_empresa_colab INT NOT NULL REFERENCES fija.empresa_colaboradora(id_empresa_colab),
    id_tipo_planta INT NOT NULL DEFAULT 2, -- 2: Planta Interna
    id_estado_plan INT NOT NULL DEFAULT 3,  -- 3: EN OBRA (Estado canónico Itemplan)
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_prevista_ejecucion DATE NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL
);

-- Tabla de Peticiones de Trabajo (PTR) de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    id_area VARCHAR(10) NOT NULL DEFAULT 'MO_PIN',
    valor_material NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    estado_ptr INT NOT NULL DEFAULT 1, -- 1: PTR Activa (sobre Itemplan 3: EN OBRA)
    fecha_prevista_ejecucion DATE NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_total_consistencia CHECK (total_ptr = valor_material + valor_mo)
);

-- Bitácora Inmutable de Auditoría Pasiva de Accesos
CREATE TABLE IF NOT EXISTS fija.log_consulta_pendientes (
    id_log BIGSERIAL PRIMARY KEY,
    id_usuario VARCHAR(50) NOT NULL,
    codigo_perfil VARCHAR(50) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    criterios_filtro JSONB,
    total_registros_retornados INT NOT NULL,
    fecha_consulta TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices de Alta Eficiencia para Grilla de 11 Columnas
CREATE INDEX IF NOT EXISTS idx_planobra_tipo_estado ON fija.planobra (id_tipo_planta, id_estado_plan);
CREATE INDEX IF NOT EXISTS idx_planobra_subproy ON fija.planobra (id_subproyecto, id_tipo_planta, id_estado_plan);
CREATE INDEX IF NOT EXISTS idx_ptr_pin_itemplan ON fija.ptr_planta_interna (itemplan, estado_ptr);
CREATE INDEX IF NOT EXISTS idx_ptr_pin_fecha_ejec ON fija.ptr_planta_interna (fecha_prevista_ejecucion DESC);
CREATE INDEX IF NOT EXISTS idx_central_mdf_nodo ON fija.central (denominacion_mdf_nodo);
CREATE INDEX IF NOT EXISTS idx_log_consulta_usuario ON fija.log_consulta_pendientes (id_usuario, fecha_consulta DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor TDP / Operador EECC (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant Redis as ElastiCache (Redis)
    participant DB as Aurora PostgreSQL (Read Replica)
    participant Audit as Aurora PostgreSQL (Master)

    Note over Usuario,Audit: 1. Carga Inicial de la Consola de Pendientes PIN
    Usuario->>UI: Navega a /bandPendientes
    UI->>GW: GET /api/v1/fija/planta-interna/pendientes/filtros
    GW->>GW: Validar token JWT y scope fija:ptr_pendiente_pin:read
    GW->>Core: Enruta petición autorizada
    Core->>Redis: Recuperar catálogo de proyectos y subproyectos PIN
    alt Cache Hit
        Redis-->>Core: Retorna listas desde memoria Redis
    else Cache Miss
        Core->>DB: Consultar fija.proyecto y fija.subproyecto WHERE id_tipo_planta = 2
        DB-->>Core: Retorna proyectos y subproyectos
        Core->>Redis: Almacenar en caché con TTL 24h
    end
    Core-->>GW: HTTP 200 OK (Catalogos JSON)
    GW-->>UI: Colecciones de proyectos y subproyectos
    UI-->>Usuario: Renderiza cabecera de filtros (sin selector Tipo Planta)

    Note over Usuario,Audit: 2. Filtrado Multicriterio y Consulta Paginada
    Usuario->>UI: Selecciona Subproyecto "OBRAS B2B CAPEX C.T."
    UI->>UI: Activa spnCargaPendientes en la tabla
    UI->>GW: GET /api/v1/fija/planta-interna/pendientes?idSubproyecto=101&page=0&size=15
    GW->>Core: Enruta solicitud con parámetros
    Note over Core: El backend fija id_tipo_planta = 2, id_estado_plan = 3 (EN OBRA) y estado_ptr = 1
    Core->>DB: SELECT 11 columnas FROM fija.ptr_planta_interna JOIN fija.planobra ... LIMIT 15 OFFSET 0
    DB-->>Core: Retorna 8 órdenes con fecha prevista y costos valorizados
    Core->>Audit: Registrar estampa pasiva en fija.log_consulta_pendientes (asíncrono)
    Core-->>GW: HTTP 200 OK (Pageable con 11 columnas, MSG-FIJ-746)
    GW-->>UI: HTTP 200 OK
    UI->>UI: Desactiva spinner y renderiza grilla tblPtrsPendientesPin
    UI-->>Usuario: Muestra 8 filas (Itemplan en texto plano, cabecera MDF/NODO, paginador 15 reg.)

    opt Búsqueda reactiva rápida en grilla
        Usuario->>UI: Digita "CUYA-YAURI" en txtBuscadorRapido
        UI->>UI: Aplica debounce(300ms) y filtra 2 registros coincidentes en memoria
        UI-->>Usuario: Despliega órdenes de central CUYA-YAURI
    end
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Unitarias e Integración:** $\ge 85\%$ en Spring Boot 3 (`@WebMvcTest`, `@DataJpaTest`, `@SpringBootTest`) validando:
  - Inyección obligatoria de `idTipoPlanta = 2`, `idEstadoPlan = 3` (`EN OBRA`) y `estadoPtr = 1` (PTR activa).
  - Paginación estricta por defecto de 15 registros.
  - Bloqueo de seguridad HTTP 403 Forbidden para usuarios sin Permiso DB ID 65.
  - Filtro automático por razón social para perfiles EECC (`custom:eecc_id`).
* **Análisis de Código y Vulnerabilidades (SonarQube):** 0 vulnerabilidades bloqueantes o críticas, 0 code smells en manejo de transacciones, Quality Gate A.
* **SLA de Rendimiento:** Latencia $p95 < 300\text{ ms}$ en la consulta paginada `GET /pendientes` con 15 registros sobre un universo de 50,000 registros en Aurora Read Replica.
* **Consistencia de Datos:** Restricción check a nivel de base de datos (`chk_total_consistencia`) que garantiza que `total_ptr = valor_material + valor_mo`.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno API (`Gobierno API.md`):** Estructura de respuestas conforme a RFC 7807 (`ProblemDetail`) para códigos de error (400, 401, 403, 500). Contratos versionados bajo `/api/v1/`.
* **Seguridad y Segregación de Funciones (`CoE Seguridad.md`):** Modelo de control de acceso RBAC/ABAC con scope obligatorio `fija:ptr_pendiente_pin:read`. Aislamiento estricto de datos de empresas colaboradoras (EECC solo pueden leer sus propias órdenes asignadas mediante claims JWT).
* **Observabilidad Cloud (`CoE Observabilidad.md`):** Métricas Micrometer expuestas en `/actuator/prometheus` monitorizando tasa de consultas (`fija_pendientes_consultas_total`), latencia de lectura de base de datos (`fija_pendientes_query_duration_seconds`) y conteo de denegaciones de seguridad (`fija_pendientes_acceso_denegado_total`).
* **DevSecOps (`Lineamiento DevSecOps.md`):** Despliegue automatizado inmutable sobre AWS ECS Fargate mediante pipeline CI/CD, análisis estático con SonarQube y escaneo de vulnerabilidades en imágenes con AWS ECR / Trivy.
