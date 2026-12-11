---
id: HU-FIJ-234
title: "Especificación Técnica: Consulta Multicriterio y Grilla Principal de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-234 — Consulta Multicriterio y Grilla Principal de ItemPlan Madre

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la implementación Cloud-Native del microservicio y componentes frontend responsables de la búsqueda multicriterio y renderizado de la grilla principal de ItemPlan Madre en la consola `/getConsultaItemMadre` para el dominio **Fija** y bounded context **Obras Públicas** (`HL-133`).

El sistema reemplaza de forma canónica el endpoint legacy `controllers/cf_itemplan_madre/C_bandeja_consulta.php::consultaTablaItemplanMadre`, migrándolo hacia una arquitectura modular en **Spring Boot 3 (Java 21 LTS)** con base de datos **PostgreSQL 15+ en Amazon Aurora Serverless v2**, protegiendo la latencia transaccional mediante inicialización sin consulta (*zero-query initial load*) y limitando estrictamente el filtrado masivo a **hasta 15 códigos de ItemPlan Madre por consulta** (`RN-FIJ-016`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (Microservicio `fija-obras-publicas-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Identidad y Seguridad:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Trazabilidad y Observabilidad:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.
* **Caché Distribuido (Opcional):** Amazon ElastiCache Redis para catálogos de proyectos, subproyectos y contratas.

### Variables de Configuración de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    consulta-madre:
      max-codigos-batch: 15
      default-page-size: 15
      max-page-size: 100
      timeout-query-ms: 3000
spring:
  datasource:
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      connection-timeout: 30000
      idle-timeout: 600000
      max-lifetime: 1800000
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.obras_publicas` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 3000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar réplica de lectura. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Imposibilidad de validar firma JWKS de Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `diskSpace` | `DiskSpaceHealthIndicator` | `UP` | Espacio disponible < 10%. (Severidad: Media). | Limpieza de logs rotados en contenedor Fargate. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El servicio expone un endpoint seguro y tipado bajo estándares RESTful OpenAPI 3.0:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST /consulta-madre}} \text{Spring Security RBAC} \xrightarrow{\text{JPA Specification / Native Query}} \text{Aurora PostgreSQL}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Validación Parámetros`: code--> `400`:message->`MSG-FIJ-697: Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos.`
* `Consulta Conforme`: code--> `200`:message->`Dataset paginado de ItemPlan Madre compilado en 18 columnas oficiales.`
* `Falla Interna`: code--> `500`:message->`Error interno no controlado durante la compilación del reporte tabular.`

---

## 5. Matriz de Endpoints y Parámetros

### 5.1 Especificación OpenAPI 3.0

* **Ruta:** `/api/v1/obras-publicas/consulta-madre`
* **Método HTTP:** `POST`
* **Seguridad:** `@PreAuthorize("hasAuthority('fija:consulta_itemplan_madre:read')")`
* **Consumes:** `application/json`
* **Produces:** `application/json`

| Parámetro DTO | Tipo de Dato | ¿Obligatorio? | Ubicación | Descripción y Reglas de Validación |
|---|---|:---:|:---:|---|
| `codigos` | `List<String>` | Sí | Body | Lista de códigos de ItemPlan Madre (`M-AA-MM-XXX`). Tamaño mínimo: 1, tamaño máximo: 15 (`RN-FIJ-016`). |
| `page` | `Integer` | No | Body | Número de página base 0. Por defecto: `0`. |
| `size` | `Integer` | No | Body | Registros por página. Por defecto: `15`. Rango permitido: [1, 100]. |
| `sortBy` | `String` | No | Body | Campo de ordenamiento. Por defecto: `itemplanMadre`. |
| `sortDirection` | `String` | No | Body | Dirección de orden (`ASC` / `DESC`). Por defecto: `ASC`. |

---

## 6. Esquema de Payloads JSON

### 6.1 Request (HTTP POST)

```json
{
  "codigos": [
    "M-26-08-067",
    "M-26-07-081",
    "M-26-10-053"
  ],
  "page": 0,
  "size": 15,
  "sortBy": "itemplanMadre",
  "sortDirection": "ASC"
}
```

### 6.2 Response 200 OK (Consulta Exitosa)

```json
{
  "content": [
    {
      "itemplanMadre": "M-26-08-067",
      "cui": "2498112",
      "itemplanHijosCount": 4,
      "ordenCompra": "4500128912",
      "estadoOc": "ATENDIDA",
      "nombre": "REUBICACION REDES AV JAVIER PRADO",
      "pep": "P-26-00123-01",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDAD DE SAN ISIDRO",
      "prioridad": true,
      "monto": 145800.50,
      "solicitudOc": "SOL-2026-00451",
      "eecc": "COBRA PERU S.A.",
      "encargado": "JUAN PEREZ",
      "numeroCarta": "OF-2026-0451-MSI",
      "fechaRecepcion": "2026-03-15",
      "estado": "TERMINADO",
      "accionesPermitidas": [
        "DESCARGAR_CARTA",
        "REPORTE_DISENOS_EXCEL",
        "VER_HIJOS",
        "VER_LOG_OC",
        "VER_LOG_MOVIMIENTOS",
        "REPORTES_ITEMPLAN_HIJO",
        "DESCARGAR_MONTOS"
      ]
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 1,
  "totalPages": 1,
  "first": true,
  "last": true
}
```

### 6.3 Response 400 Bad Request (Límite Excedido - `RN-FIJ-016`)

```json
{
  "timestamp": "2026-10-19T23:00:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-697",
  "message": "Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos.",
  "path": "/api/v1/obras-publicas/consulta-madre"
}
```

### 6.4 Response 403 Forbidden (Seguridad RBAC - `RN-GLO-001`)

```json
{
  "timestamp": "2026-10-19T23:00:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-692",
  "message": "Acceso denegado: No cuenta con el permiso requerido para esta acción.",
  "path": "/api/v1/obras-publicas/consulta-madre"
}
```

---

## 7. Matriz de Sincronización e Integraciones

| Entidad / Canal | Mecanismo de Interacción | Modo | Propósito y Criterio de Consistencia |
|---|---|:---:|---|
| `itemplan_madre` | Consulta Indexada PostgreSQL | Síncrono | Obtención del registro cabecera de la obra macro. |
| `solicitud_orden_compra_madre` | Join / Subconsulta | Síncrono | Obtención del estado actual de la OC y número de solicitud. |
| `planobra` | `COUNT(1)` / Agregación | Síncrono | Cálculo atómico de la cantidad de obras hijas vinculadas (`RN-FIJ-015`). |
| `bitacora_consulta` | Inserción Asíncrona (`@Async`) | Asíncrono | Auditoría regulatoria inmutable de consultas masivas (`RN-GLO-002`). |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Tabla principal de ItemPlan Madre
CREATE TABLE IF NOT EXISTS fija_obras_publicas.itemplan_madre (
    itemplan_madre VARCHAR(20) PRIMARY KEY,
    cui VARCHAR(20),
    nombre VARCHAR(255) NOT NULL,
    id_proyecto INT NOT NULL DEFAULT 1,
    id_subproyecto INT NOT NULL,
    id_empresa_colab INT NOT NULL,
    id_usuario_encargado INT,
    pep VARCHAR(30),
    flg_prioridad BOOLEAN NOT NULL DEFAULT FALSE,
    costo_total NUMERIC(14,2) DEFAULT 0.00,
    num_carta VARCHAR(100),
    fec_recepcion_carta DATE,
    estado VARCHAR(30) NOT NULL DEFAULT 'Registrado',
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT chk_estado_madre CHECK (
        estado IN ('Registrado', 'Diseño', 'Diseño Ejecutado', 'Terminado', 'En Certificación', 'Certificado', 'CANCELADO')
    )
);

-- Índices B-Tree optimizados para búsqueda multicriterio
CREATE INDEX IF NOT EXISTS idx_itemplan_madre_codigo ON fija_obras_publicas.itemplan_madre(itemplan_madre);
CREATE INDEX IF NOT EXISTS idx_itemplan_madre_eecc ON fija_obras_publicas.itemplan_madre(id_empresa_colab);
CREATE INDEX IF NOT EXISTS idx_itemplan_madre_estado ON fija_obras_publicas.itemplan_madre(estado);

-- Tabla de Auditoría Inmutable de Consultas
CREATE TABLE IF NOT EXISTS fija_obras_publicas.bitacora_consulta_madre (
    id_auditoria BIGSERIAL PRIMARY KEY,
    usuario VARCHAR(100) NOT NULL,
    perfil VARCHAR(100) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    codigos_consultados TEXT NOT NULL,
    cantidad_registros INT NOT NULL,
    fecha_consulta TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_bitacora_consulta_fec ON fija_obras_publicas.bitacora_consulta_madre(fecha_consulta);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor TDP / EECC
    participant UI as Frontend Angular (HubLean)
    participant Gateway as API Gateway (Kong / AWS)
    participant Backend as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL

    Note over Usuario,DB: Flujo de Consulta Multicriterio (hasta 15 códigos)
    Usuario->>UI: Accede a /getConsultaItemMadre
    UI->>UI: Inicializa grilla vacía ("Showing 0 to 0 of 0 entries")
    Usuario->>UI: Ingresa lista de códigos ("M-26-08-067, M-26-07-081...") y pulsa "btnConsultar"
    
    alt Códigos superan el límite de 15 (RN-FIJ-016)
        UI-->>Usuario: Bloqueo en cliente y alerta MSG-FIJ-697
    else Lista válida (1 a 15 códigos)
        UI->>Gateway: POST /api/v1/obras-publicas/consulta-madre (Bearer Token, JSON)
        Gateway->>Gateway: Validar firma JWT y scope fija:consulta_itemplan_madre:read
        Gateway->>Backend: Enrutar petición autenticada
        
        Backend->>Backend: Validar constraints DTO (@Size(max = 15))
        alt Si usuario es EECC (ID 127)
            Backend->>Backend: Inyectar predicado SoD (id_empresa_colab == custom:eecc_id)
        end
        
        Backend->>DB: SELECT ipm.*, oc.num_oc, oc.estado_oc, (SELECT count(1) FROM planobra WHERE itemplan_madre = ipm.itemplan_madre) FROM itemplan_madre ipm WHERE ipm.itemplan_madre IN (:codigos)
        DB-->>Backend: Dataset de registros coincidentes
        
        Backend->>Backend: Compilar DTO con lista de 18 columnas y calcular accionesPermitidas por estado/rol
        Backend->>DB: INSERT INTO bitacora_consulta_madre (auditoría asíncrona)
        Backend-->>Gateway: HTTP 200 OK (PageResponseDTO)
        Gateway-->>UI: HTTP 200 OK
        
        UI->>UI: Renderizar DataTable de 18 columnas con paginación a 15 filas
        UI-->>Usuario: Despliega resultados con botones dinámicos modulados por estado
    end
```

---

## 10. Lineamientos CoE y Consideraciones de Arquitectura Cloud

* **Gobierno API REST:** Implementación estricta de nombres en plural kebab-case (`/api/v1/obras-publicas/consulta-madre`), DTOs camelCase, paginación normalizada (`content`, `page`, `size`, `totalElements`) y códigos de error normalizados RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & DevSecOps:**
  * No se exponen datos confidenciales de costos internos a perfiles sin atribución económica.
  * Sanitización de parámetros de entrada para mitigar ataques de inyección SQL mediante sentencias parametrizadas nativas JPA.
  * Verificación estricta de SoD: usuarios de contratistas solo pueden acceder a sus propios registros vía claim inmutable inyectado desde el token JWT.
* **CoE Observabilidad:**
  * Métricas Micrometer para conteo de consultas por tamaño de batch (`fija_consulta_madre_batch_size`).
  * Trazabilidad distribuida con OpenTelemetry propagando `traceId` y `spanId` en cabeceras de respuesta HTTP.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contrato OpenAPI 3.0 definido y validado.
  - [x] DDL de PostgreSQL Aurora diseñado con índices B-Tree específicos para filtrado `IN (:codigos)`.
  - [x] Diagrama de secuencia E2E estructurado sin sintaxis léxica ambigua.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias (JUnit 5 + Mockito) $\ge 85\%$.
  - [ ] Validación de rendimiento: tiempo de respuesta $< 500\text{ ms}$ para lotes de 15 códigos.
  - [ ] Análisis estático SonarQube con 0 vulnerabilidades bloqueantes o críticas.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
