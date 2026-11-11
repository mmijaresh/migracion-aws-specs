---
id: HU-FIJ-250
title: "Especificación Técnica: Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-250 — Auditoría Económica y Control de Fechas Previstas en PTRs de Planta Interna

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece los contratos de interfaz REST OpenAPI 3.0, el modelo de datos relacional para **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, la orquestación en **Spring Boot 3 (Java 21 LTS)**, la serialización con alta precisión aritmética (`java.math.BigDecimal`), la observabilidad y los diagramas de interacción para la capacidad de Auditoría Económica y Control de Fechas Previstas en la Bandeja de PTRs Pendientes de Planta Interna (`/bandPendientes`), correspondiente a la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica de consulta y formateo tabular legacy alojada en `controllers/cf_plantaInterna/C_bandeja_pendientes.php` (`getDataTableItem` y `makeHTLMTablaPrincipal`). Implementa un servicio de lectura optimizado (`ReadOnlyTransaction`) que fija de manera inmutable la condición de Planta Interna (`idTipoPlanta = 2`, `RN-FIJ-015`), aplica segregación por contrata en perfiles EECC (`RN-GLO-001`), normaliza la formulación matemática estricta de costos ($\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$, `RN-FIJ-019`) y serializa de forma inequívoca la columna `FEC. EJEC.` exclusivamente como Fecha Prevista de Ejecución planificada en cronograma (`RN-FIJ-018`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con réplicas de solo lectura (Read Replicas) para consultas masivas.
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Broker de Mensajería y Eventos:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Caché Distribuida:** Amazon ElastiCache for Redis (catálogos de centrales, zonales y subproyectos).
* **Trazabilidad y Observabilidad:** AWS CloudWatch, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    pendientes:
      id-tipo-planta-default: 2
      id-estado-plan-en-obra: 3
      estado-ptr-activo-default: 1
      page-size-default: 15
      max-page-size: 100
      sort-default: "fechaPrevistaEjecucion,desc"
    auditoria:
      kafka:
        topic: "telecom.fija.planta_interna.auditoria.v1"
        enabled: true
spring:
  datasource:
    url: jdbc:postgresql://${DB_AURORA_RO_HOST:localhost}:5432/db_fija_redes?currentSchema=fija
    username: ${DB_AURORA_USER:fija_user}
    password: ${DB_AURORA_PASSWORD:fija_secret}
    hikari:
      pool-name: HikariPool-FijaPendientesRO
      maximum-pool-size: 30
      minimum-idle: 10
      idle-timeout: 300000
      connection-timeout: 20000
      read-only: true
  jpa:
    open-in-view: false
    properties:
      hibernate:
        default_schema: fija
        jdbc.batch_size: 50
        order_inserts: false
        order_updates: false
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Réplica de lectura Aurora no responde o latencia > 800 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar el pool Hikari hacia réplica de lectura secundaria. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de AWS Cognito. (Severidad: Alta). | Reintentar consulta de claves públicas JWKS con backoff exponencial. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Conexión a clúster ElastiCache rechazada o timeout > 300 ms. (Severidad: Media). | Degradar temporalmente hacia consulta directa a base de datos relacional. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Fallo de conexión con broker Amazon MSK para eventos de auditoría. (Severidad: Baja). | Enrutar trazas de auditoría a logs locales CloudWatch sin bloquear consulta. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El endpoint opera como una consulta de solo lectura (`@Transactional(readOnly = true)`) optimizada para alta concurrencia mediante réplicas de lectura de Amazon Aurora:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /api/v1/fija/planta-interna/pendientes}} \text{Spring Security (Valida Permiso DB 65 / fija:ptr\_pendiente\_pin:read)}$$
$$\implies \text{ABAC Filter: SI Rol EECC} \xrightarrow{\text{Inyectar custom:eecc\_id == id\_empresa\_colab}} \text{QueryBuilder}$$
$$\implies \text{QueryBuilder: Forzar id\_tipo\_planta = 2 + id\_estado\_plan = 3 (EN OBRA) + estado\_ptr\_id = 1} \xrightarrow{\text{Paginación SQL LIMIT 15 OFFSET } n} \text{Aurora Read Replica}$$
$$\implies \text{Projection Mapper: BigDecimal Math: } \text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO} \xrightarrow{\text{Serializar ISO YYYY-MM-DD}} \text{PagedModel DTO}$$
$$\implies \text{HTTP 200 OK} \longrightarrow \text{Angular mat-table (Renderiza 11 columnas con pipes PEN y fechas)}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-741: Su sesión ha caducado, recargue la página nuevamente.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-742: Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.`
* `Parámetros Inválidos`: code--> `400`:message->`Parámetros de paginación u ordenamiento inválidos.`
* `Consulta Conforme`: code--> `200`:message->`MSG-FIJ-746: Consulta de órdenes de Planta Interna en ejecución completada con éxito.`
* `Sin Coincidencias`: code--> `200`:message->`MSG-FIJ-743: No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados.` (Colección vacía con metadatos).
* `Falla Interna`: code--> `500`:message->`MSG-FIJ-744: Ocurrió un error al compilar los registros de la bandeja de pendientes.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/pendientes` | `GET` | `fija:ptr_pendiente_pin:read` | Consulta paginada y reactiva de la grilla de PTRs pendientes de Planta Interna con proyección de los 11 campos oficiales. |

### Parámetros de Consulta (Query Parameters)
* `page` (Query, Integer, Opcional, default: `0`): Índice de página para paginación basada en cero.
* `size` (Query, Integer, Opcional, default: `15`): Cantidad de registros por página (configurado por defecto en 15 según estándar de bandeja).
* `sort` (Query, String, Opcional, default: `fechaPrevistaEjecucion,desc`): Campo y dirección de ordenamiento.
* `proyectoId` (Query, Integer, Opcional): Filtro por ID de proyecto macro.
* `subProyectoId` (Query, Integer, Opcional): Filtro por ID de subproyecto de inversión.
* `itemplan` (Query, String, Opcional): Búsqueda por código de Itemplan (longitud: 10 caracteres).

---

## 6. Esquema de Payloads JSON

### 6.1 Response Body exitoso (`200 OK`) con Datos Reales de Producción

```json
{
  "content": [
    {
      "itemplan": "25-5476731912",
      "ptr": "2025-960600001",
      "subproyecto": "OBRAS B2B CAPEX C.T.",
      "mdfNodo": "CUYA-YAURI",
      "zonal": "CUZCO",
      "eecc": "LARI",
      "fechaPrevistaEjecucion": "2025-11-03",
      "costoMateriales": 9450.00,
      "costoManoObra": 30041.60,
      "costoTotal": 39491.60,
      "estadoPtrId": 1
    },
    {
      "itemplan": "25-5843130906",
      "ptr": "2025-951300205",
      "subproyecto": "OBRAS B2B CAPEX C.RI.",
      "mdfNodo": "CA-CALLAO",
      "zonal": "LIMA OESTE",
      "eecc": "DOMINION",
      "fechaPrevistaEjecucion": "2026-02-24",
      "costoMateriales": 1470.00,
      "costoManoObra": 2347.00,
      "costoTotal": 3817.00,
      "estadoPtrId": 1
    },
    {
      "itemplan": "25-6493886972",
      "ptr": "2025-960600002",
      "subproyecto": "OBRAS B2B CAPEX C.T.",
      "mdfNodo": "CUYA-YAURI",
      "zonal": "CUZCO",
      "eecc": "LARI",
      "fechaPrevistaEjecucion": "2025-11-14",
      "costoMateriales": 0.00,
      "costoManoObra": 20090.32,
      "costoTotal": 20090.32,
      "estadoPtrId": 1
    },
    {
      "itemplan": "25-7733413445",
      "ptr": "2025-1580100002",
      "subproyecto": "MICROONDAS CAPEX 2026",
      "mdfNodo": "ICPI-PISCO",
      "zonal": "ICA",
      "eecc": "DOMINION",
      "fechaPrevistaEjecucion": "2026-01-27",
      "costoMateriales": 5976.00,
      "costoManoObra": 13941.18,
      "costoTotal": 19917.18,
      "estadoPtrId": 1
    },
    {
      "itemplan": "25-9123310680",
      "ptr": "2025-961200004",
      "subproyecto": "OBRAS MAYORISTA OPEX C.T.",
      "mdfNodo": "LOIQ-IQUITOS-IQUITOS",
      "zonal": "IQUITOS",
      "eecc": "LARI",
      "fechaPrevistaEjecucion": "2025-12-28",
      "costoMateriales": 1061.32,
      "costoManoObra": 15705.85,
      "costoTotal": 16767.17,
      "estadoPtrId": 1
    },
    {
      "itemplan": "25-9770851729",
      "ptr": "2025-1581500002",
      "subproyecto": "MICROONDAS CAPEX 2026",
      "mdfNodo": "PICH-CHULUCANAS",
      "zonal": "PIURA",
      "eecc": "DOMINION",
      "fechaPrevistaEjecucion": "2026-01-27",
      "costoMateriales": 5706.00,
      "costoManoObra": 13377.90,
      "costoTotal": 19083.90,
      "estadoPtrId": 1
    },
    {
      "itemplan": "26-1011215798",
      "ptr": "2026-1701300097",
      "subproyecto": "OBRAS SERVIDORES CACHE",
      "mdfNodo": "ARAR-AREQUIPA PRX",
      "zonal": "AREQUIPA",
      "eecc": "DOMINION",
      "fechaPrevistaEjecucion": "2026-06-30",
      "costoMateriales": 1442.08,
      "costoManoObra": 3825.61,
      "costoTotal": 5267.69,
      "estadoPtrId": 1
    },
    {
      "itemplan": "26-1030621542",
      "ptr": "2026-1691300051",
      "subproyecto": "OBRAS OPEX CT MAGDALENA ...",
      "mdfNodo": "MAU2-SAN MIGUEL LIM",
      "zonal": "LIMA OESTE",
      "eecc": "DOMINION",
      "fechaPrevistaEjecucion": "2026-05-17",
      "costoMateriales": 0.00,
      "costoManoObra": 1408.20,
      "costoTotal": 1408.20,
      "estadoPtrId": 1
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
  "totalElements": 142,
  "totalPages": 10,
  "last": false,
  "size": 15,
  "number": 0,
  "numberOfElements": 8,
  "first": true,
  "empty": false
}
```

### 6.2 Response Body de Error (`403 Forbidden`)

```json
{
  "codigo": "MSG-FIJ-742",
  "mensaje": "Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN.",
  "timestamp": "2026-11-09T17:30:00Z",
  "path": "/api/v1/fija/planta-interna/pendientes"
}
```

### 6.3 Response Body de Error (`500 Internal Server Error`)

```json
{
  "codigo": "MSG-FIJ-744",
  "mensaje": "Ocurrió un error al compilar los registros de la bandeja de pendientes.",
  "timestamp": "2026-11-09T17:30:00Z",
  "path": "/api/v1/fija/planta-interna/pendientes"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Canal / Recurso | Tipo de Integración | Mecanismo y Tópico / Clave | Propósito Operativo | SLA y Resiliencia |
|---|:---:|---|---|---|
| **PostgreSQL Aurora** | Síncrono (JDBC / Read Replica) | Query SQL paginada con cláusula `WHERE id_tipo_planta = 2 AND id_estado_plan = 3 AND estado_ptr_id = 1` | Recuperación de los 11 campos de la grilla con cálculo matemático consolidado. | Latencia $< 200\text{ ms}$ en $p95$. Timeout: 5 segundos. |
| **Amazon MSK (Kafka)** | Asíncrono (Event-Driven) | Tópico: `telecom.fija.planta_interna.auditoria.v1` | Publicación de eventos de auditoría pasiva por acceso a información económica (`RN-GLO-002`). | `acks=1`, retries=3, buffer no bloqueante. |
| **ElastiCache Redis** | Síncrono (In-Memory) | Clave: `fija:catalogos:centrales:pin` y `fija:catalogos:subproyectos:pin` | Caché de nombres de centrales y subproyectos para evitar JOINS redundantes. | Latencia $< 5\text{ ms}$. TTL: 12 horas. |

---

## 8. Modelo de Datos y Persistencia PostgreSQL DDL (Aurora Serverless v2)

```sql
-- =============================================================================
-- Esquema: fija (Red Fija y Planta Interna)
-- Tablas involucradas en la Bandeja de PTR Interna Pendiente PIN
-- =============================================================================

-- 1. Tabla de Órdenes de Trabajo de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    ptr                     VARCHAR(20) NOT NULL,
    itemplan                VARCHAR(10) NOT NULL,
    rango_ptr               INTEGER DEFAULT 1,
    costo_materiales        NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_mano_obra         NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_total             NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_prevista_ejecucion DATE NOT NULL,
    estado_ptr_id           INTEGER NOT NULL DEFAULT 1, -- 1: PTR Activa (sobre Itemplan 3: EN OBRA)
    usuario_registro        VARCHAR(50) NOT NULL,
    fecha_registro          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_ptr_planta_interna PRIMARY KEY (ptr),
    CONSTRAINT fk_ptr_planobra FOREIGN KEY (itemplan)
        REFERENCES fija.planobra (itemplan) ON DELETE RESTRICT
);

-- Índices de Optimización para Grilla de Pendientes
CREATE INDEX IF NOT EXISTS idx_ptr_pin_itemplan_estado
    ON fija.ptr_planta_interna (itemplan, estado_ptr_id);

CREATE INDEX IF NOT EXISTS idx_ptr_pin_fecha_prevista
    ON fija.ptr_planta_interna (fecha_prevista_ejecucion DESC);

-- 2. Cláusula de Verificación de Integridad Matemática (Check Constraint)
ALTER TABLE fija.ptr_planta_interna
    DROP CONSTRAINT IF EXISTS chk_ptr_pin_costo_total_consistente;

ALTER TABLE fija.ptr_planta_interna
    ADD CONSTRAINT chk_ptr_pin_costo_total_consistente
    CHECK (costo_total = (costo_materiales + costo_mano_obra));

-- 3. Vista de Proyección de Solo Lectura para la Grilla de Pendientes PIN
CREATE OR REPLACE VIEW fija.v_ptr_pendientes_planta_interna AS
SELECT 
    po.itemplan,
    p.ptr,
    sp.sub_proyecto_desc   AS subproyecto,
    c.codigo_central || '-' || c.central_desc AS mdf_nodo,
    z.zonal_desc           AS zonal,
    ec.empresa_colab_desc  AS eecc,
    p.fecha_prevista_ejecucion,
    p.costo_materiales,
    p.costo_mano_obra,
    p.costo_total,
    p.estado_ptr_id,
    po.id_proyecto,
    po.id_subproyecto,
    po.id_empresa_colab
FROM fija.ptr_planta_interna p
INNER JOIN fija.planobra po ON p.itemplan = po.itemplan
INNER JOIN fija.subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
INNER JOIN fija.central c ON po.id_central = c.id_central
INNER JOIN fija.zonal z ON po.id_zonal = z.id_zonal
INNER JOIN fija.empresa_colaboradora ec ON po.id_empresa_colab = ec.id_empresa_colab
WHERE po.id_tipo_planta = 2 -- Planta Interna
  AND po.id_estado_plan = 3 -- EN OBRA (Estado canónico Itemplan)
  AND p.estado_ptr_id = 1;  -- PTR Activa en ejecución
```

---

## 9. Diagrama de Relación de Entidades (ERD Mermaid)

```mermaid
erDiagram
    PLANOBRA ||--o{ PTR_PLANTA_INTERNA : "posee órdenes"
    SUBPROYECTO ||--o{ PLANOBRA : "clasifica"
    CENTRAL ||--o{ PLANOBRA : "ubica sala MDF"
    ZONAL ||--o{ PLANOBRA : "demarca zonal"
    EMPRESA_COLABORADORA ||--o{ PLANOBRA : "ejecuta contrata"

    PLANOBRA {
        varchar(10) itemplan PK "Código unívoco de obra"
        integer id_subproyecto FK "Línea de inversión"
        integer id_central FK "Central técnica o nodo"
        integer id_zonal FK "Zonal geográfica"
        integer id_empresa_colab FK "Contrata EECC"
        integer id_tipo_planta "2 = Planta Interna"
        integer id_estado_plan "Estado Itemplan (3 = EN OBRA)"
    }

    PTR_PLANTA_INTERNA {
        varchar(20) ptr PK "Código de Petición de Trabajo"
        varchar(10) itemplan FK "Referencia a obra"
        numeric costo_materiales "COSTO MAT valorizado"
        numeric costo_mano_obra "COSTO MO valorizado"
        numeric costo_total "TOTAL consolidado"
        date fecha_prevista_ejecucion "FEC. EJEC. planificada"
        integer estado_ptr_id "Subestado PTR (1=Activa)"
    }

    SUBPROYECTO {
        integer id_subproyecto PK
        varchar sub_proyecto_desc "Descripción de subproyecto"
        integer id_proyecto "Proyecto macro"
    }

    CENTRAL {
        integer id_central PK
        varchar codigo_central "Nemónico de central"
        varchar central_desc "Nombre sala MDF/Nodo"
    }

    ZONAL {
        integer id_zonal PK
        varchar zonal_desc "Demarcación zonal"
    }

    EMPRESA_COLABORADORA {
        integer id_empresa_colab PK
        varchar empresa_colab_desc "Razón social EECC"
    }
```

---

## 10. Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor TDP / Operador EECC
    participant UI as Consola Angular 18 (/bandPendientes)
    participant Gateway as AWS API Gateway / Security
    participant Core as fija-planta-interna-service (Spring Boot 3)
    participant Redis as ElastiCache Redis
    participant DB as Aurora PostgreSQL (Read Replica)
    participant MSK as Amazon MSK (Kafka)

    Usuario->>UI: Ingresa a Bandeja de PTR Interna Pendiente
    UI->>Gateway: GET /api/v1/fija/planta-interna/pendientes?page=0&size=15
    Gateway->>Gateway: Validar JWT, Scope fija:ptr_pendiente_pin:read y ABAC
    
    alt Token Inválido o Expirado
        Gateway-->>UI: HTTP 401 Unauthorized (MSG-FIJ-741)
        UI-->>Usuario: Redirigir a login
    else Sin Permiso DB 65
        Gateway-->>UI: HTTP 403 Forbidden (MSG-FIJ-742)
        UI-->>Usuario: Mostrar alerta de seguridad
    else Autorizado Conforme
        Gateway->>Core: Delegar petición con Headers y Claims
        Note over Core: Fija id_tipo_planta = 2, id_estado_plan = 3 (EN OBRA) y estado_ptr_id = 1 (RN-FIJ-015)
        Note over Core: Si es EECC inyecta filtro id_empresa_colab (RN-GLO-001)
        
        Core->>Redis: Consultar metadatos de catálogos en caché
        Redis-->>Core: Retorna catálogos
        
        Core->>DB: SELECT * FROM fija.v_ptr_pendientes_planta_interna WHERE ... LIMIT 15 OFFSET 0
        DB-->>Core: Retorna tuplas relacionales
        
        Note over Core: Normaliza cálculo matemático TOTAL = COSTO MAT + COSTO MO (RN-FIJ-019)
        Note over Core: Mapea FEC. EJEC. exclusivamente a Fecha Prevista (RN-FIJ-018)
        
        Core->>MSK: Publicar PtrPendienteConsultadaEvent (Auditoría RN-GLO-002)
        Core-->>Gateway: HTTP 200 OK con PagedModel de PtrPendientePinDto
        Gateway-->>UI: JSON con lista de 15 registros y 11 columnas
        UI-->>Usuario: Renderiza mat-table (Itemplan plano, pipes PEN y formato fecha)
    end
```

---

## 11. Quality Gates y Lineamientos Técnicos CoE

### 11.1 Verificación de Lineamientos CoE y Arquitectura Cloud
* **Gobierno API (`Gobierno API.md`):** Nomenclatura REST uniforme en plural (`/api/v1/fija/planta-interna/pendientes`), DTOs camelCase, paginación estandarizada bajo modelo Spring Data `PagedModel` y códigos de estado HTTP semánticos (`200`, `400`, `401`, `403`, `500`).
* **CoE Seguridad (`CoE Seguridad.md`):** Validación OAuth2 basada en scopes (`fija:ptr_pendiente_pin:read`), evaluación de atributos ABAC en contexto (`custom:segmento`, `custom:modulo`, `custom:eecc_id`) y principio de menor privilegio con usuario de base de datos de solo lectura.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Monitoreo integral vía `/actuator/health`, correlación con `traceId` / `spanId` OpenTelemetry propagados en cabecera HTTP `X-Correlation-Id` y métricas de latencia de consulta en CloudWatch.
* **CoE Arquitectura y Rendimiento:** Uso de `java.math.BigDecimal` con `RoundingMode.HALF_UP` para evitar imprecisiones de coma flotante en montos financieros, indexación compuesta en PostgreSQL y consulta directa a réplica de lectura.

### 11.2 Criterios DoR y DoD Técnicos
* **DoR Técnico:** Contratos OpenAPI 3.0 formalizados, modelo DDL PostgreSQL con constraints de consistencia matemática definidos, reglas de negocio mapeadas y catálogo de errores estandarizado con códigos oficiales `MSG-FIJ-XXX`.
* **DoD Técnico:** Cobertura de pruebas unitarias backend $\ge 85\%$ (`@WebMvcTest`, `@DataJpaTest`), pruebas de serialización DTO en verde garantizando la fórmula $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$, escaneo SonarQube sin deuda técnica crítica, y suite de especificaciones técnicas generada con estado `Generated`.
