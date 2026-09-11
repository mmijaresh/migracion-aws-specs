---
id: HU-SIT-001
title: HU-SIT-001 - Técnica
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-001
  - RN-GLO-002
  - RN-GLO-003
---

#### Fase 3: Exportación a CSV (`GET /api/v1/sitios/exportar/csv`)

1. El frontend solicita `GET /api/v1/sitios/exportar/csv` con los parámetros de filtro.
2. El backend abre un flujo `StreamingResponseBody` con codificación `UTF-8` y prefijo BOM (`\uFEFF`) para compatibilidad directa con Microsoft Excel en español.
3. Escribe los registros delimitados por punto y coma (`;`) y valores escapados entre comillas dobles.
4. Retorna HTTP `200 OK` con `Content-Type: text/csv; charset=UTF-8` y cabecera `Content-Disposition: attachment; filename="Inventario_Sitios_YYYYMMDD_HHmm.csv"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### Endpoint Principal: `GET /api/v1/sitios`

| Parámetro | Tipo | Ubicación | Obligatorio | Validaciones / Catálogo | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `codigoUnico` | String | Query | No | `^[A-Z0-9]{2,10}$` | Código único de la estación (ej: `PI00900`). |
| `nombreEstacion` | String | Query | No | Max 150 caracteres | Coincidencia parcial en nombre de estación. |
| `tipoEstacion` | String | Query | No | `EBC, HBTS, CATV, CAV, ERMO, URA, LOCA, PASIVO, RFO` | Tipología estructural de la estación. |
| `fechaTrafico` | LocalDate | Query | No | Formato `YYYY-MM-DD` | Fecha en que comenzó a cursar tráfico. |
| `fechaTraficoNulos` | Boolean | Query | No | `true` o `false` (Default: false) | Búsqueda de registros sin fecha de tráfico. |
| `renta` | String | Query | No | `PROPIO, ALQUILADO, COUBICADO, CEDIDO` | Condición contractual del predio. |
| `estadoGlobal` | String | Query | No | `ACTIVO, INACTIVO, SUSPENDIDO` | Estado administrativo del sitio. |
| `operatividadGlobal` | String | Query | No | `OPERATIVO, INOPERATIVO` | Condición técnica de operatividad. |
| `disolucionContractual` | String | Query | No | `SIN_DISOLUCION, EN_DISOLUCION, DISUELTO` | Situación contractual del sitio. |
| `propietarioServicio` | String | Query | No | `TDP, TORRE_AZUL, TERCEROS` | Entidad propietaria de infraestructura. |
| `fechaPes` | LocalDate | Query | No | Formato `YYYY-MM-DD` | Fecha de Puesta En Servicio. |
| `fechaPesNulos` | Boolean | Query | No | `true` o `false` (Default: false) | Búsqueda de registros sin fecha PES. |
| `page` | Integer | Query | No | $\ge 0$ (Default: 0) | Índice de página solicitada (base 0). |
| `size` | Integer | Query | No | Min 1, Max 100 (Default: 10) | Cantidad de registros por página. |
| `sort` | String | Query | No | Propiedad y dirección (ej: `codigoUnico,asc`) | Criterio de ordenamiento. |

---

## 6. Matriz de Parámetros de Salida (Response)

### Estructura de Respuesta Paginada (`PageResponseDTO<SitioResumenDTO>`)

| Campo | Tipo | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| `content` | Array[`SitioResumenDTO`] | Sí | Lista de registros de sitios de la página actual. |
| `content[].id` | Long | Sí | Identificador numérico primario del sitio en base de datos. |
| `content[].codigoUnico` | String | Sí | Código unívoco del sitio (ej: `PI00900`). |
| `content[].tipoEstacion` | String | Sí | Tipología de la estación (ej: `HBTS`). |
| `content[].nombreEstacion` | String | Sí | Nombre oficial asignado al sitio (ej: `LA_TORRE_REEM`). |
| `content[].estadoGlobal` | String | Sí | Estado administrativo (`ACTIVO`, `INACTIVO`). |
| `content[].operatividadGlobal` | String | Sí | Estado técnico (`OPERATIVO`, `INOPERATIVO`). |
| `content[].estadoReqAlta` | String | No | Estado de incorporación al inventario (ej: `finalizado-implementacion`). |
| `content[].rentaTipo` | String | No | Tipo de renta (`ALQUILADO`, `PROPIO`). |
| `content[].propietarioNombre` | String | Sí | Razón social o sigla de la empresa propietaria (ej: `TDP`). |
| `content[].fechaTrafico` | LocalDate | No | Fecha en que comenzó tráfico (`YYYY-MM-DD` o null). |
| `content[].fechaPes` | LocalDate | No | Fecha de puesta en servicio (`YYYY-MM-DD` o null). |
| `pageNumber` | Integer | Sí | Número de página actual (base 0). |
| `pageSize` | Integer | Sí | Tamaño de página aplicado. |
| `totalElements` | Long | Sí | Conteo total de registros que satisfacen los filtros. |
| `totalPages` | Integer | Sí | Conteo total de páginas calculadas. |
| `first` | Boolean | Sí | Indica si es la primera página. |
| `last` | Boolean | Sí | Indica si es la última página. |
| `empty` | Boolean | Sí | Indica si la página no contiene registros. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Ejemplo de Petición HTTP
```http
GET /api/v1/sitios?tipoEstacion=HBTS&fechaTraficoNulos=true&page=0&size=10&sort=codigoUnico,asc HTTP/1.1
Host: api.telecom.internal
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
X-Correlation-Id: 7b2c9d81-4e12-4c28-98e3-0d67451829af
Accept: application/json
```

### 7.2 Respuesta Exitosa con Datos (HTTP 200 OK)
```json
{
  "content": [
    {
      "id": 10482,
      "codigoUnico": "AR00864",
      "tipoEstacion": "HBTS",
      "nombreEstacion": "OCONA_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "estadoReqAlta": "finalizado-implementacion",
      "rentaTipo": "ALQUILADO",
      "propietarioNombre": "TDP",
      "fechaTrafico": null,
      "fechaPes": "2024-03-15"
    },
    {
      "id": 10483,
      "codigoUnico": "PI00900",
      "tipoEstacion": "HBTS",
      "nombreEstacion": "LA_TORRE_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "estadoReqAlta": "finalizado-implementacion",
      "rentaTipo": "PROPIO",
      "propietarioNombre": "TDP",
      "fechaTrafico": null,
      "fechaPes": null
    }
  ],
  "pageNumber": 0,
  "pageSize": 10,
  "totalElements": 2,
  "totalPages": 1,
  "first": true,
  "last": true,
  "empty": false
}
```

### 7.3 Respuesta Exitosa sin Coincidencias (HTTP 200 OK)
```json
{
  "content": [],
  "pageNumber": 0,
  "pageSize": 10,
  "totalElements": 0,
  "totalPages": 0,
  "first": true,
  "last": true,
  "empty": true
}
```

### 7.4 Respuesta de Error de Validación (HTTP 400 Bad Request)
```json
{
  "timestamp": "2026-09-08T16:15:30Z",
  "status": 400,
  "error": "Bad Request",
  "codigoError": "MSG-ERR-012",
  "mensaje": "Los criterios de búsqueda ingresados contienen caracteres o formatos no válidos.",
  "detalles": [
    {
      "campo": "fechaTrafico",
      "valorRechazado": "35-13-2024",
      "motivo": "Formato de fecha inválido. Se espera YYYY-MM-DD"
    }
  ],
  "path": "/api/v1/sitios",
  "correlationId": "7b2c9d81-4e12-4c28-98e3-0d67451829af"
}
```

### 7.5 Respuesta de Error Interno de Base de Datos (HTTP 500 Internal Server Error)
```json
{
  "timestamp": "2026-09-08T16:15:32Z",
  "status": 500,
  "error": "Internal Server Error",
  "codigoError": "MSG-SIT-ERR-002",
  "mensaje": "No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.",
  "detalles": "ms-sitios-inventory: code--> UNAVAILABLE:message->Timeout de comunicación con réplica de lectura Aurora PostgreSQL",
  "path": "/api/v1/sitios",
  "correlationId": "7b2c9d81-4e12-4c28-98e3-0d67451829af"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Capas

| Columna PostgreSQL (`sitios`) | Atributo JPA (`SitioEntity`) | Campo DTO (`SitioResumenDTO`) | Propiedad UI (`SitioModel`) | Etiqueta en Grilla UI |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `Long id` | `Long id` | `id: number` | Identificador interno |
| `codigo_unico` | `String codigoUnico` | `String codigoUnico` | `codigoUnico: string` | Código Unicos |
| `tipo_estacion` | `String tipoEstacion` | `String tipoEstacion` | `tipoEstacion: string` | Tipo de estación |
| `nombre_estacion` | `String nombreEstacion` | `String nombreEstacion` | `nombreEstacion: string` | Nombre de Estación |
| `estado_global` | `String estadoGlobal` | `String estadoGlobal` | `estadoGlobal: string` | Estado global |
| `operatividad_global`| `String operatividadGlobal`| `String operatividadGlobal`| `operatividadGlobal: string`| Operatividad global |
| `estado_req_alta` | `String estadoReqAlta` | `String estadoReqAlta` | `estadoReqAlta: string` | Estado Req. Alta |
| `renta_tipo` | `String rentaTipo` | `String rentaTipo` | `rentaTipo: string` | Renta |
| `fecha_trafico` | `LocalDate fechaTrafico` | `LocalDate fechaTrafico` | `fechaTrafico: string` | Fecha Tráfico |
| `fecha_pes` | `LocalDate fechaPes` | `LocalDate fechaPes` | `fechaPes: string` | Fecha P.E.S |
| `propietario_empresa_id`| `EmpresaEntity propietario`| `String propietarioNombre`| `propietarioNombre: string`| Propietario servicio |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    EMPRESAS ||--o{ SITIOS : "posee en propiedad"
    CATALOGO_TIPOS_ESTACION ||--o{ SITIOS : "clasifica"
    
    EMPRESAS {
        bigint id PK
        varchar ruc UK
        varchar razon_social
        varchar sigla
        boolean es_propietario
        timestamp_with_time_zone fecha_creacion
    }

    CATALOGO_TIPOS_ESTACION {
        varchar codigo PK
        varchar descripcion
        boolean activo
    }

    SITIOS {
        bigint id PK
        varchar codigo_unico UK
        varchar nombre_estacion
        varchar tipo_estacion FK
        varchar estado_global
        varchar operatividad_global
        varchar estado_req_alta
        varchar renta_tipo
        varchar disolucion_contractual
        date fecha_trafico
        date fecha_pes
        bigint propietario_empresa_id FK
        timestamp_with_time_zone fecha_creacion
        varchar usuario_creacion
        timestamp_with_time_zone fecha_modificacion
        varchar usuario_modificacion
    }
```

### 9.2 Script DDL de Migración Flyway (`V1.1__create_sitios_inventory_tables.sql`)

```sql
-- Creación de tabla de empresas para segregación de inventario (RN-SIT-005)
CREATE TABLE IF NOT EXISTS empresas (
    id BIGSERIAL PRIMARY KEY,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    razon_social VARCHAR(200) NOT NULL,
    sigla VARCHAR(50) NOT NULL,
    es_propietario BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Catálogo oficial de tipos de estación
CREATE TABLE IF NOT EXISTS catalogo_tipos_estacion (
    codigo VARCHAR(20) PRIMARY KEY,
    descripcion VARCHAR(100) NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- Tabla principal de sitios de infraestructura
CREATE TABLE IF NOT EXISTS sitios (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL UNIQUE,
    nombre_estacion VARCHAR(150) NOT NULL,
    tipo_estacion VARCHAR(20) NOT NULL REFERENCES catalogo_tipos_estacion(codigo),
    estado_global VARCHAR(20) NOT NULL CHECK (estado_global IN ('ACTIVO', 'INACTIVO', 'SUSPENDIDO')),
    operatividad_global VARCHAR(20) NOT NULL CHECK (operatividad_global IN ('OPERATIVO', 'INOPERATIVO')),
    estado_req_alta VARCHAR(50) DEFAULT 'en-proceso-bs',
    renta_tipo VARCHAR(20) CHECK (renta_tipo IN ('PROPIO', 'ALQUILADO', 'COUBICADO', 'CEDIDO')),
    disolucion_contractual VARCHAR(30) DEFAULT 'SIN_DISOLUCION',
    fecha_trafico DATE NULL,
    fecha_pes DATE NULL,
    propietario_empresa_id BIGINT NOT NULL REFERENCES empresas(id),
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_creacion VARCHAR(100) NOT NULL,
    fecha_modificacion TIMESTAMP WITH TIME ZONE NULL,
    usuario_modificacion VARCHAR(100) NULL
);

-- Índices optimizados para búsquedas y filtros dinámicos (SLA < 300ms)
CREATE UNIQUE INDEX IF NOT EXISTS idx_sitios_codigo_unico ON sitios (codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitios_nombre_lower ON sitios (LOWER(nombre_estacion));
CREATE INDEX IF NOT EXISTS idx_sitios_tipo_estacion ON sitios (tipo_estacion);
CREATE INDEX IF NOT EXISTS idx_sitios_estado_operatividad ON sitios (estado_global, operatividad_global);
CREATE INDEX IF NOT EXISTS idx_sitios_propietario_empresa ON sitios (propietario_empresa_id);
CREATE INDEX IF NOT EXISTS idx_sitios_fecha_trafico_nulos ON sitios (fecha_trafico) WHERE fecha_trafico IS NULL;
CREATE INDEX IF NOT EXISTS idx_sitios_fecha_pes_nulos ON sitios (fecha_pes) WHERE fecha_pes IS NULL;
```

---

## 10. Diagrama de Secuencia E2E

El siguiente diagrama detalla el flujo de ejecución completo entre el navegador del cliente, la pasarela de APIs, el microservicio Spring Boot y Aurora PostgreSQL:

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Usuario Operativo
    participant Web as Frontend Angular 17+
    participant GW as AWS API Gateway
    participant CTRL as SitiosConsultaController
    participant SEC as SecurityContext & JwtFilter
    participant SERV as SitiosConsultaService
    participant SPEC as SitioSpecificationBuilder
    participant REPO as SitioRepository (JPA)
    participant DB as Aurora PostgreSQL (Reader)

    Operador->>Web: Ingresa a "Códigos Únicos", aplica filtros y presiona FILTRAR
    Web->>GW: GET /api/v1/sitios?tipoEstacion=HBTS&fechaTraficoNulos=true&page=0&size=10<br/>[Header: Authorization: Bearer <JWT>, X-Correlation-Id]
    
    activate GW
    GW->>GW: Valida firma y expiración del JWT
    GW->>CTRL: Reenvía petición autenticada
    activate CTRL

    CTRL->>SEC: Extrae claims: preferred_username, company_id, roles
    activate SEC
    SEC-->>CTRL: Claims resueltos
    deactivate SEC

    CTRL->>SERV: listarSitios(filtroDTO, pageable, userContext)
    activate SERV

    SERV->>SPEC: build(filtroDTO, userContext)
    activate SPEC
    Note over SPEC: Si rol es CONTRATISTA, añade predicado:<br/>propietario_empresa_id == userContext.companyId (RN-SIT-005)
    Note over SPEC: Si fechaTraficoNulos == true, añade:<br/>fecha_trafico IS NULL (RN-SIT-008)
    SPEC-->>SERV: Specification<SitioEntity> construida
    deactivate SPEC

    SERV->>REPO: findAll(specification, pageable)
    activate REPO

    REPO->>DB: SELECT s.* FROM sitios s WHERE ... LIMIT 10 OFFSET 0;<br/>SELECT COUNT(*) FROM sitios s WHERE ...;
    activate DB
    DB-->>REPO: Retorna lista de 10 entidades y total count (1,790)
    deactivate DB

    REPO-->>SERV: Page<SitioEntity>
    deactivate REPO

    SERV->>SERV: Mapea entidades a SitioResumenDTO
    SERV-->>CTRL: PageResponseDTO<SitioResumenDTO>
    deactivate SERV

    CTRL-->>GW: HTTP 200 OK con payload JSON paginado
    deactivate CTRL

    GW-->>Web: HTTP 200 OK [JSON con content, totalElements, totalPages]
    deactivate GW

    Web->>Operador: Renderiza tabla con 10 filas, badges semánticos y paginador
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR Técnico)
- [x] Contratos OpenAPI formales definidos para consulta paginada y exportación.
- [x] Catálogo oficial de excepciones y premisa de errores corporativa estandarizada.
- [x] Modelo relacional DDL para PostgreSQL con llaves foráneas e índices optimizados definidos.
- [x] Implementación de Specification JPA para queries dinámicas sin concatenación SQL (prevención SQL Injection).
- [x] Regla de seguridad y segregación de datos por token JWT (`RN-SIT-005`) modelada en la arquitectura.
- [x] Diagrama de secuencia E2E en Mermaid nativo validado.

### Definition of Done (DoD Técnico)
- [ ] Endpoints implementados en Spring Boot 3.3.x / Java 21 con soporte de Virtual Threads habilitado.
- [ ] Pruebas unitarias de controladores y servicios con Mockito y JUnit 5 superando el 85% de cobertura de líneas.
- [ ] Pruebas de integración `@DataJpaTest` validando el filtrado por fecha nula y segregación por empresa.
- [ ] Tiempo de respuesta de consulta paginada verificado $< 300\text{ ms}$ en $p95$ con carga de 50,000 registros indexados.
- [ ] Exportaciones Excel y CSV probadas con datasets de 10,000 registros sin generar `OutOfMemoryError` en heap.
- [ ] Análisis de SonarQube con Quality Gate en verde (cero vulnerabilidades y cero code smells bloqueantes).
- [ ] Pipeline de CI/CD ejecutado con despliegue exitoso en clúster Amazon EKS Staging.
