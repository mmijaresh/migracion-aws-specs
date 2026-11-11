---
id: HU-FIJ-240
title: "Especificación Técnica: Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-240 — Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional PostgreSQL y diagramas de secuencia para el componente de consulta y fiscalización de cotizaciones de Planta Interna (`/aprobInterna`), correspondiente al Hito 9.3 de Planta Interna bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica monolítica legacy contenida en `controllers/cf_plantaInterna/C_aprobacion_interna.php`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)** y frontend reactivo en **Angular 18+ (LTS)**. Implementa la consulta multicriterio con 6 selectores combinables, la paginación reactiva, la normalización del código de etapa de cotización/PTR (`01`, sobre Itemplan en `DISEÑO` [`ID 2`]) a badge To-Be (`Pendiente de Validación`) y la auditoría analítica de fórmulas matemáticas de Mano de Obra y Materiales en el modal "COTIZACIÓN".

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Seguridad y JWT:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Broker de Eventos:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Trazabilidad y Métricas:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    aprobacion:
      id-tipo-planta: 2
      page-size-default: 15
      max-page-size: 100
      cache-ttl-minutes: 10
      export-chunk-size: 1000
spring:
  datasource:
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 800 ms. (Severidad: Crítica). | Alertar en CloudWatch y derivar lectura a réplica de lectura Aurora. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación JWKS con AWS Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Conexión a Redis caída. (Severidad: Media). | Degradar a consulta directa a Aurora DB temporalmente. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Broker no responde en timeout de 3000 ms. (Severidad: Baja). | Encolar logs de auditoría en memoria local. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

La consulta y auditoría de cotizaciones opera bajo un modelo de solo lectura optimizado:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /cotizaciones-pendientes}} \text{Spring Security (Read Scope)} \xrightarrow{\text{Validar SoD + ABAC}} \text{QueryService}$$
$$\implies \text{Aurora Replica (Index Scan)} \xrightarrow{\text{Proyección DTO}} \text{HTTP 200 OK (Page Object)}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-711: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`
* `Consulta Exitosa`: code--> `200`:message->`Recuperación conforme de cotizaciones pendientes.`
* `Recurso No Encontrado`: code--> `404`:message->`MSG-GLO-004: No se encontraron cotizaciones pendientes con los criterios de búsqueda seleccionados.`
* `Error de Servidor`: code--> `500`:message->`Ocurrió un error interno al procesar la auditoría de cotizaciones.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/cotizaciones-pendientes` | `GET` | `fija:aprobacion_pin:read` | Consulta paginada y filtrada multicriterio de órdenes de cotización. Inyecta `idTipoPlanta = 2`. |
| `/api/v1/fija/planta-interna/cotizaciones/{itemplan}/detalle` | `GET` | `fija:aprobacion_pin:read` | Retorna el desglose analítico de partidas, baremos y fórmulas calculadas para el modal "$". |
| `/api/v1/fija/planta-interna/cotizaciones/exportar` | `GET` | `fija:aprobacion_pin:read` | Exporta el set filtrado de cotizaciones a formatos `.xlsx` o `.csv` en streaming. |

### Parámetros de Consulta para `GET /cotizaciones-pendientes`
* `idSubproyecto` (Query, Integer, Opcional): Filtro por ID de subproyecto PIN.
* `idEmpresaColab` (Query, Integer, Opcional): Filtro por ID de Empresa Colaboradora.
* `idZonal` (Query, Integer, Opcional): Filtro por demarcación territorial zonal.
* `mesPrevisto` (Query, Integer, Opcional): Mes calendario programado (1 a 12).
* `area` (Query, String, Opcional): Área presupuestal (`MO_PIN`, `MAT_PIN`, `TODOS`).
* `idUsuario` (Query, Integer, Opcional): Filtro por ID de gestor asignado.
* `search` (Query, String, Opcional): Texto libre para búsqueda reactiva instantánea.
* `page` (Query, Integer, Default 0): Índice de página para paginación.
* `size` (Query, Integer, Default 15): Tamaño de página configurable (15, 30, 50, 100).

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET /cotizaciones-pendientes

```json
{
  "content": [
    {
      "ptr": "2019-25060013",
      "itemplan": "19-2520600013",
      "proyecto": "PIN INDOOR/OUTDOOR",
      "subproyecto": "ADECUACIONES INDOOR/OUTDOOR",
      "zonal": "ICA",
      "eecc": "LARI",
      "desArea": "MO_PIN",
      "fecPrevista": "2020-01-01",
      "valorMat": 0.00,
      "valorMo": 129.57,
      "total": 129.57,
      "idEstadoPlan": 2,
      "estadoItemplan": "DISEÑO",
      "codigoEstadoCotizacion": "01",
      "descripcionEstado": "Pendiente de Validación"
    },
    {
      "ptr": "2019-26110103",
      "itemplan": "19-2611100110",
      "proyecto": "PIN CREC.Y DESARR.",
      "subproyecto": "VIDEO DIGITAL",
      "zonal": "LIMA OESTE",
      "eecc": "COBRA",
      "desArea": "MO_PIN",
      "fecPrevista": "2019-12-28",
      "valorMat": 4168.50,
      "valorMo": 453.50,
      "total": 4622.00,
      "idEstadoPlan": 2,
      "estadoItemplan": "DISEÑO",
      "codigoEstadoCotizacion": "01",
      "descripcionEstado": "Pendiente de Validación"
    }
  ],
  "pageable": {
    "pageNumber": 0,
    "pageSize": 15,
    "totalElements": 2,
    "totalPages": 1
  }
}
```

### 6.2 Response 200 OK: GET /cotizaciones/{itemplan}/detalle

```json
{
  "itemplan": "19-2520600013",
  "ptr": "2019-25060013",
  "partidas": [
    {
      "idDetalle": 105021,
      "actividad": "TECHNICAL SITE SURVEY RESIDENCIAL",
      "precio": 43.19,
      "baremo": 3,
      "cantidad": 1,
      "costoMo": 129.57,
      "precioKit": 0.00,
      "costoMat": 0.00,
      "total": 129.57
    }
  ],
  "resumen": {
    "totalCostoMo": 129.57,
    "totalCostoMat": 0.00,
    "totalGeneral": 129.57
  }
}
```

### 6.3 Response 403 Forbidden (`MSG-FIJ-711`)

```json
{
  "timestamp": "2026-11-09T14:15:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-711",
  "message": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "path": "/api/v1/fija/planta-interna/cotizaciones-pendientes"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Consulta Cotizaciones | Aurora PostgreSQL | Síncrono | `SELECT ... JOIN` con índices | Lectura en réplica (`Isolation.READ_COMMITTED`) |
| Consulta Detalle Partidas | Aurora PostgreSQL | Síncrono | `SELECT ... WHERE itemplan = ?` | Proyección optimizada DTO sin lock |
| Cache de Filtros | Redis ElastiCache | Síncrono | `GET / SETEX` (TTL 10 min) | Cache de catálogos maestros de subproyectos y zonales |
| Auditoría de Consulta | Apache Kafka (MSK) | Asíncrono | `Producer.send()` fire-and-forget | Tópico `telecom.fija.planta_interna.auditoria.v1` |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema relacional para Bandeja de Aprobación PIN
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla general de Obras (Lectura de Cotizaciones)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INT NOT NULL,
    id_central INT NOT NULL,
    id_zonal INT NOT NULL,
    id_empresa_colab INT NOT NULL,
    id_tipo_planta INT NOT NULL DEFAULT 2,
    id_estado_plan INT NOT NULL DEFAULT 1, -- 1: PRE-DISEÑO, 2: DISEÑO, 3: EN OBRA, 4: TERMINADO, 9: PRE-LIQUIDADO, 22: EN CERTIFICACIÓN, 23: CERTIFICADO
    fecha_inicio DATE,
    fecha_prev_ejec DATE,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_registro VARCHAR(50) NOT NULL
);

-- Tabla de Peticiones de Trabajo (PTR) de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    id_area VARCHAR(10) NOT NULL,
    rango_ptr VARCHAR(20),
    valor_material NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    estado_ptr INT NOT NULL DEFAULT 1,
    fecha_cotizacion TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Detalle de Partidas Cotizadas
CREATE TABLE IF NOT EXISTS fija.detalle_ptr_cotizacion (
    id_detalle BIGSERIAL PRIMARY KEY,
    codigo_ptr VARCHAR(20) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr),
    id_partida INT NOT NULL,
    descripcion_actividad VARCHAR(255) NOT NULL,
    precio_unitario NUMERIC(12,2) NOT NULL,
    baremo INT NOT NULL DEFAULT 1,
    cantidad INT NOT NULL DEFAULT 1,
    costo_mo NUMERIC(14,2) NOT NULL,
    precio_kit NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    costo_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_partida NUMERIC(14,2) NOT NULL
);

-- Índices de optimización para la bandeja
CREATE INDEX IF NOT EXISTS idx_planobra_aprob_pin ON fija.planobra (id_tipo_planta, id_estado_plan, id_subproyecto, id_zonal);
CREATE INDEX IF NOT EXISTS idx_ptr_itemplan ON fija.ptr_planta_interna (itemplan, estado_ptr);
CREATE INDEX IF NOT EXISTS idx_detalle_ptr ON fija.detalle_ptr_cotizacion (codigo_ptr);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora (PostgreSQL)
    participant Kafka as Amazon MSK (Kafka)

    Note over Gestor,Kafka: 1. Acceso a /aprobInterna y Carga de Cotizaciones
    Gestor->>UI: Ingresa a Bandeja de Aprobación PIN
    UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones-pendientes
    GW->>GW: Validar JWT y Scope fija:aprobacion_pin:read
    GW->>Core: Reenvía petición autenticada con Claims TDP
    Core->>Core: Validar políticas SoD (RN-GLO-001)
    Core->>DB: SELECT cotizaciones WHERE id_tipo_planta=2 AND id_estado_plan=2 AND estado_ptr=1
    DB-->>Core: Retorna registros de cotizaciones y PTRs
    Core->>Core: Mapear DTO con normalización de subestado To-Be
    Core-->>GW: HTTP 200 OK (Page Object)
    GW-->>UI: HTTP 200 OK
    UI-->>Gestor: Renderiza grilla de 13 columnas con badge Pendiente de Validación

    Note over Gestor,Kafka: 2. Auditoría Financiera de Partidas (Acción "$")
    Gestor->>UI: Clic en botón "$" de fila Itemplan 19-2520600013
    UI->>GW: GET /api/v1/fija/planta-interna/cotizaciones/19-2520600013/detalle
    GW->>Core: Petición de detalle de partidas
    Core->>DB: SELECT detalle_ptr WHERE codigo_ptr = '2019-25060013'
    DB-->>Core: Retorna partidas, baremos y precios
    Core->>Core: Verificar fórmulas COSTO MO, COSTO MAT y TOTAL
    Core->>Kafka: Emitir CotizacionAuditadaEvent (asíncrono)
    Core-->>GW: HTTP 200 OK (Desglose de Partidas)
    GW-->>UI: HTTP 200 OK
    UI-->>Gestor: Despliega modal COTIZACIÓN con tabla de 8 columnas
    Gestor->>UI: Clic en botón "Cerrar" del modal
    UI-->>Gestor: Retorna a la grilla principal
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Unitarias e Integración:** $\ge 85\%$ en backend Spring Boot (`@WebMvcTest`, `@DataJpaTest`) y frontend Angular (`jasmine`, `karma`).
* **Análisis de Vulnerabilidades:** 0 incidencias críticas o bloqueantes en SonarQube (Quality Gate A Passed). Dependencias analizadas con OWASP Dependency-Check.
* **SLA de Rendimiento:** Latencia $p95 < 300\text{ ms}$ en la consulta paginada de cotizaciones. Apertura del modal de partidas $< 150\text{ ms}$.
* **Validación de Parámetros:** Uso estricto de `@Valid` y `@Pattern(regexp = "^[0-9]{2}-[0-9]{10}$")` para códigos de Itemplan.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno API (`Gobierno API.md`):** Nombres de endpoints en plural, formato kebab-case, respuestas de error normalizadas según RFC 7807 (`ProblemDetail`).
* **Seguridad (`CoE Seguridad.md`):** Principio de menor privilegio, segregación estricta de funciones SoD (bloqueo a contratas), tokens JWT de firma asimétrica RS256 con tiempo de vida limitado a 15 minutos.
* **Observabilidad (`CoE Observabilidad.md`):** Logs estructurados en formato JSON con correlation ID (`X-Correlation-Id`), métricas de latencia expuestas en `/actuator/prometheus`.
* **DevSecOps (`Lineamiento DevSecOps.md`):** Pipeline automatizado de escaneo SAST/DAST y despliegue inmutable en contenedores Docker sobre AWS ECS Fargate.

