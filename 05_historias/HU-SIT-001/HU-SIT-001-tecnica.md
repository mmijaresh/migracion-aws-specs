---
id: HU-SIT-001
title: "Especificación Técnica: Consulta y Listado de Códigos Únicos en Inventario de Sitios"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: sites_inventory
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-001 -- Especificación Técnica: Consulta y Listado de Códigos Únicos en Inventario de Sitios

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.x / Java 21 LTS)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_SITE_INVENTORY_VIEWER`, `ROLE_SITE_INVENTORY_ADMIN`, `ROLE_CONTRATISTA`) según `RN-SIT-005`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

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

Esta especificación diseña y define los componentes backend y frontend necesarios para implementar la consulta filtrada, paginada y reactiva del inventario de sitios y estaciones de telecomunicaciones, así como la generación y descarga de reportes en formatos Excel (`.xlsx`) y CSV (`.csv`).

El microservicio responsable es:

`ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Host / Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Host / Endpoint Reader** | `aurora-pg-sitios-prod.cluster-ro-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 30`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Conexión a Broker Kafka (Amazon MSK)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Broker de Mensajería** | Apache Kafka 3.6 (Amazon Managed Streaming for Kafka - MSK) |
| **Bootstrap Servers** | `b-1.msk-cluster-telecom.prod.aws.internal:9092,b-2.msk-cluster-telecom.prod.aws.internal:9092` |
| **Tópico Eventos Sitios** | `telecom.sitios.eventos.v1` |
| **Tópico Auditoría** | `telecom.auditoria.operaciones.v1` |

### 2.3 Conexión a Almacenamiento de Objetos (Amazon S3)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Servicio de Almacenamiento** | Amazon Simple Storage Service (S3) |
| **Bucket de Reportes** | `telecom-sitios-reportes-prod` |
| **Prefijo de Exportaciones** | `/exportaciones/codigos-unicos/{año}/{mes}/` |
| **Cifrado en Reposo** | AWS KMS (`aws:kms`, SSE-KMS) |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente / Dependencia | Escenario de Error | Endpoint Actuator | Indicador | Código Interno |
| :--- | :--- | :--- | :---: | :--- |
| **Amazon Aurora PostgreSQL** | Falla de conexión o timeout en pool HikariCP | `/actuator/health/db` | `DOWN` | `DATABASE_CONNECTION_FAILURE` |
| **Amazon MSK (Kafka)** | Inaccesibilidad de brokers en cluster MSK | `/actuator/health/kafka` | `DOWN` | `KAFKA_BROKER_UNREACHABLE` |
| **Amazon S3** | Timeout o error de autenticación IAM al generar reportes | `/actuator/health/s3` | `DOWN` | `S3_STORAGE_UNAVAILABLE` |

---

## 4. Narrativa Técnica del Proceso

### Premisa de Formato de Excepciones
Toda excepción transaccional controlada o de validación responde a la convención empresarial:
`{Nombre_Servicio}: code--> {code}:message->{message}`

*Ejemplo:*
`ms-sites-inventory: code--> MSG-ERR-012:message->Los criterios de búsqueda ingresados contienen caracteres o formatos no válidos.`

---

### Flujo Técnico Paso a Paso

#### Fase 1: Intercepción de Petición y Seguridad RBAC (`RN-SIT-005`, `RN-GLO-002`)
1. El cliente **Angular 17+** envía la solicitud `GET /api/v1/sitios` con los parámetros de consulta y las cabeceras estándar:
   * `Authorization: Bearer <JWT>`
   * `X-Correlation-Id: <UUIDv4>`
2. El filtro `JwtAuthenticationFilter` en `ms-sites-inventory` valida la firma del token contra AWS IAM / Cognito y extrae los claims:
   * `roles`: Lista de roles asignados (`ROLE_SITE_INVENTORY_VIEWER`, `ROLE_SITE_INVENTORY_ADMIN`, `ROLE_CONTRATISTA`).
   * `companyId`: Identificador corporativo de la empresa del usuario (ej: `1001` para Integratel, `2045` para contratista).
3. Si el usuario cuenta con `ROLE_CONTRATISTA`, el servicio inyecta de forma forzada la condición `propietarioEmpresaId = companyId` en la consulta JPA Criteria, garantizando que el usuario jamás visualice infraestructura ajena a su titularidad (`RN-SIT-005`).

#### Fase 2: Construcción Dinámica de Consulta (Spring Data JPA Specification)
1. La clase `SitioSpecificationBuilder` procesa los parámetros de búsqueda recibidos:
   * **`codigosUnicos`:** Si se recibe lista de códigos, aplica predicado `root.get("codigoUnico").in(codigos)`.
   * **`nombreEstacion`:** Si se ingresa texto, aplica predicado case-insensitive: `cb.like(cb.lower(root.get("nombreEstacion")), "%" + nombre.toLowerCase() + "%")`.
   * **`tipoEstacion`:** Aplica coincidencia exacta sobre el enum tipología (`EBC`, `HBTS`, etc.).
   * **`fechaTraficoNulos`:** Si es `true`, aplica `cb.isNull(root.get("fechaTrafico"))`; si es `false` y existe `fechaTrafico`, evalúa igualdad de fecha truncada (`DATE(fecha_trafico) = :fecha`).
   * **`fechaPesNulos`:** Si es `true`, aplica `cb.isNull(root.get("fechaPes"))`; si es `false` y existe `fechaPes`, evalúa igualdad de fecha truncada.
   * **`estadoGlobal`:** Filtra por enum `ACTIVO` o `INACTIVO`.
   * **`operatividadGlobal`:** Filtra por enum `OPERATIVO` o `INOPERATIVO`.
   * **`renta`:** Evalúa condición de renta contra el catálogo relacional.
   * **`disolucionContractual`:** Evalúa causal contractual.
2. Si los criterios de fecha no cumplen formato ISO-8601 (`YYYY-MM-DD`), el validador interrumpe el flujo y arroja `InvalidFilterException` con `HTTP 400 Bad Request` y código `MSG-ERR-012`.

#### Fase 3: Ejecución Paginada y Mapeo DTO
1. La consulta se ejecuta sobre el endpoint Reader de Amazon Aurora con paginación optimizada mediante `PageRequest.of(page, size, Sort.by(sortDirection, sortBy))`.
2. El resultado `Page<Sitio>` se mapea a través de MapStruct hacia `PageResponse<SitioResumenDTO>`.
3. Se registra la métrica Micrometer `sites.query.latency` etiquetada con `tenant=companyId` y se retorna `HTTP 200 OK`.

#### Fase 4: Exportación Masiva (Excel / CSV)
1. Para peticiones `GET /api/v1/sitios/exportar/excel` o `GET /api/v1/sitios/exportar/csv`, el servicio utiliza un cursor de lectura JDBC (`FetchSize=1000`) para evitar desbordamiento de memoria heap (OOM) en el pod Kubernetes.
2. En la modalidad Excel, se genera el archivo mediante Apache POI en modo streaming (`SXSSFWorkbook` con ventana de 100 filas en memoria y volcado a disco temporal).
3. En la modalidad CSV, se escribe directamente en un `OutputStream` comprimido en formato Zip o texto plano UTF-8.
4. Se retorna la respuesta con encabezados `Content-Disposition: attachment; filename="reporte_sitios_YYYYMMDD_HHmmss.xlsx"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### Endpoint Principal: Consulta Paginada de Sitios
`GET /api/v1/sitios`

| Parámetro | Ubicación | Tipo | Obligatorio | Descripción / Validación |
| :--- | :--- | :--- | :---: | :--- |
| `codigoUnico` | Query | `List<String>` | No | Lista de códigos de sitio a buscar (ej: `PI00900,AR00864`). |
| `nombreEstacion` | Query | `String` | No | Texto de búsqueda para coincidencia en nombre de estación. |
| `tipoEstacion` | Query | `String` | No | Valor de tipo de estación (`EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`). |
| `fechaTrafico` | Query | `LocalDate` | No | Fecha puntual de inicio de tráfico en formato `YYYY-MM-DD`. |
| `fechaTraficoNulos` | Query | `Boolean` | No | Si es `true`, busca sitios sin fecha de tráfico registrada. |
| `renta` | Query | `String` | No | Tipo de arrendamiento (`Con renta[infra]`, `Con renta[piso]`, etc.). |
| `estadoGlobal` | Query | `String` | No | Estado administrativo: `ACTIVO` o `INACTIVO`. |
| `operatividadGlobal` | Query | `String` | No | Operatividad técnica: `OPERATIVO` o `INOPERATIVO`. |
| `disolucionContractual` | Query | `String` | No | Causal de disolución: `Plazo forzoso`, `Plazo no forzoso`, etc. |
| `propietarioServicio` | Query | `String` | No | Propietario del servicio (`TDP`, terceros). |
| `fechaPes` | Query | `LocalDate` | No | Fecha de puesta en servicio en formato `YYYY-MM-DD`. |
| `fechaPesNulos` | Query | `Boolean` | No | Si es `true`, busca sitios sin fecha P.E.S. registrada. |
| `page` | Query | `Integer` | No | Número de página (0-indexed). Por defecto: `0`. |
| `size` | Query | `Integer` | No | Cantidad de registros por página. Por defecto: `10`. |
| `sort` | Query | `String` | No | Campo y dirección de ordenamiento. Por defecto: `codigoUnico,asc`. |

### Endpoints de Exportación
* `GET /api/v1/sitios/exportar/excel` (Admite los mismos query params de filtrado).
* `GET /api/v1/sitios/exportar/csv` (Admite los mismos query params de filtrado).

---

## 6. Matriz de Parámetros de Salida (Response)

### Objeto `PageResponse<SitioResumenDTO>`

| Atributo JSON | Tipo de Dato | Nullable | Descripción |
| :--- | :--- | :---: | :--- |
| `content` | `List<SitioResumenDTO>` | No | Lista de elementos devueltos para la página actual. |
| `content[].id` | `Long` | No | Identificador único primario del sitio en base de datos. |
| `content[].codigoUnico` | `String` | No | Código único nacional asignado al sitio (ej: `PI00900`). |
| `content[].tipoEstacion` | `String` | No | Tipología estructural o de servicio (ej: `EBC`, `HBTS`). |
| `content[].nombreEstacion` | `String` | No | Nombre oficial registrado para la estación. |
| `content[].estadoGlobal` | `String` | No | Condición administrativa (`ACTIVO`, `INACTIVO`). |
| `content[].operatividadGlobal` | `String` | No | Condición técnica (`OPERATIVO`, `INOPERATIVO`). |
| `content[].estadoReqAlta` | `String` | Sí | Estado del requerimiento en B&S (`en-proceso-bs`, etc.). |
| `content[].propietarioEmpresa` | `String` | No | Razón social de la empresa propietaria de la infraestructura. |
| `totalElements` | `Long` | No | Conteo total de registros que satisfacen los criterios aplicados. |
| `totalPages` | `Integer` | No | Número total de páginas calculadas según el `size`. |
| `size` | `Integer` | No | Tamaño de página solicitado. |
| `number` | `Integer` | No | Índice de página devuelto (0-indexed). |
| `first` | `Boolean` | No | Indicador de primera página. |
| `last` | `Boolean` | No | Indicador de última página. |
| `empty` | `Boolean` | No | `true` si no se encontraron registros coincidentes. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Respuesta Exitosa HTTP 200 OK (`GET /api/v1/sitios?page=0&size=10`)

```json
{
  "content": [
    {
      "id": 10452,
      "codigoUnico": "AR00863",
      "tipoEstacion": "EBC",
      "nombreEstacion": "OCONA_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "estadoReqAlta": "finalizado-implementacion",
      "propietarioEmpresa": "TELEFONICA DEL PERU S.A.A."
    },
    {
      "id": 10453,
      "codigoUnico": "PI00900",
      "tipoEstacion": "HBTS",
      "nombreEstacion": "LA_TORRE_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "INOPERATIVO",
      "estadoReqAlta": "en-proceso-bs",
      "propietarioEmpresa": "TELEFONICA DEL PERU S.A.A."
    }
  ],
  "totalElements": 17898,
  "totalPages": 1790,
  "size": 10,
  "number": 0,
  "first": true,
  "last": false,
  "empty": false
}
```

### 7.2 Respuesta Sin Coincidencias HTTP 200 OK (`GET /api/v1/sitios?codigoUnico=XX99999`)

```json
{
  "content": [],
  "totalElements": 0,
  "totalPages": 0,
  "size": 10,
  "number": 0,
  "first": true,
  "last": true,
  "empty": true
}
```

### 7.3 Respuesta de Validación HTTP 400 Bad Request (`MSG-ERR-012`)

```json
{
  "timestamp": "2026-10-02T16:30:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-ERR-012",
  "message": "Los criterios de búsqueda ingresados contienen caracteres o formatos no válidos.",
  "path": "/api/v1/sitios",
  "details": [
    {
      "field": "fechaTrafico",
      "rejectedValue": "2026/13/45",
      "message": "Formato de fecha inválido. Se espera YYYY-MM-DD."
    }
  ]
}
```

### 7.4 Respuesta de Acceso Denegado HTTP 403 Forbidden (`RN-SIT-005`)

```json
{
  "timestamp": "2026-10-02T16:30:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-SIT-ERR-009",
  "message": "No cuenta con los permisos requeridos para acceder al inventario de sitios especificado.",
  "path": "/api/v1/sitios"
}
```

### 7.5 Respuesta de Error Interno HTTP 500 Internal Server Error (`MSG-SIT-ERR-002`)

```json
{
  "timestamp": "2026-10-02T16:30:00Z",
  "status": 500,
  "error": "Internal Server Error",
  "code": "MSG-SIT-ERR-002",
  "message": "No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.",
  "path": "/api/v1/sitios"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

| Entidad / Evento | Origen | Destino | Tipo de Operación | Observabilidad / Métrica |
| :--- | :--- | :--- | :--- | :--- |
| **Consulta Paginada** | Frontend Angular | `ms-sites-inventory` | Síncrono (HTTP REST) | Métrica Micrometer: `sites.query.latency` (histograma percentiles p95, p99). |
| **Exportación de Reporte** | Frontend Angular | `ms-sites-inventory` / S3 | Síncrono Streaming | Métrica Micrometer: `sites.export.count` y `sites.export.duration`. |
| **Auditoría de Acceso** | `ms-sites-inventory` | Tópico Kafka `telecom.auditoria.operaciones.v1` | Asíncrono (Fire & Forget) | Registro de evento con `userId`, `timestamp`, `ipAddress` y `criteriosFiltro`. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL (PostgreSQL 16)

```sql
-- Esquema: bd_sitios_inventory
CREATE SCHEMA IF NOT EXISTS bd_sitios_inventory;
SET search_path TO bd_sitios_inventory, public;

-- Tabla de Empresas Titulares / Colaboradoras
CREATE TABLE IF NOT EXISTS empresas (
    id BIGSERIAL PRIMARY KEY,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    razon_social VARCHAR(200) NOT NULL,
    es_propietario BOOLEAN NOT NULL DEFAULT FALSE,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Principal de Sitios e Infraestructura
CREATE TABLE IF NOT EXISTS sitios (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL UNIQUE,
    tipo_estacion VARCHAR(20) NOT NULL,
    nombre_estacion VARCHAR(150) NOT NULL,
    estado_global VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    operatividad_global VARCHAR(20) NOT NULL DEFAULT 'OPERATIVO',
    estado_req_alta VARCHAR(50),
    renta_tipo VARCHAR(50),
    fecha_trafico DATE,
    fecha_pes DATE,
    disolucion_contractual VARCHAR(50),
    propietario_empresa_id BIGINT NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_sitios_empresa FOREIGN KEY (propietario_empresa_id)
        REFERENCES empresas (id) ON DELETE RESTRICT,
    CONSTRAINT chk_sitios_estado_global CHECK (estado_global IN ('ACTIVO', 'INACTIVO')),
    CONSTRAINT chk_sitios_operatividad CHECK (operatividad_global IN ('OPERATIVO', 'INOPERATIVO'))
);

-- Índices Relacionales Optimizados
CREATE UNIQUE INDEX IF NOT EXISTS idx_sitios_codigo_unico ON sitios (codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitios_nombre_lower ON sitios (LOWER(nombre_estacion));
CREATE INDEX IF NOT EXISTS idx_sitios_filtros_compuestos ON sitios (estado_global, operatividad_global, propietario_empresa_id);
CREATE INDEX IF NOT EXISTS idx_sitios_tipo_estacion ON sitios (tipo_estacion);
CREATE INDEX IF NOT EXISTS idx_sitios_fechas_hitos ON sitios (fecha_trafico, fecha_pes);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    EMPRESAS ||--o{ SITIOS : "posee_titularidad"
    
    EMPRESAS {
        bigint id PK
        varchar ruc UK
        varchar razon_social
        boolean es_propietario
        varchar estado
        timestamp fecha_creacion
    }
    
    SITIOS {
        bigint id PK
        varchar codigo_unico UK
        varchar tipo_estacion
        varchar nombre_estacion
        varchar estado_global
        varchar operatividad_global
        varchar estado_req_alta
        varchar renta_tipo
        date fecha_trafico
        date fecha_pes
        varchar disolucion_contractual
        bigint propietario_empresa_id FK
        timestamp fecha_creacion
    }
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Contratista
    participant UI as Angular 17 Frontend
    participant Gateway as AWS API Gateway
    participant Backend as ms-sites-inventory
    participant DB as Aurora PostgreSQL (Reader)
    participant Kafka as Amazon MSK (Auditoría)

    Usuario->>UI: Ingresa criterios y presiona "FILTRAR"
    UI->>UI: Sanitiza filtros y valida tipos en cliente
    UI->>Gateway: GET /api/v1/sitios?criterios... (Auth Bearer JWT, X-Correlation-Id)
    Gateway->>Backend: Enruta petición con token validado
    
    activate Backend
    Backend->>Backend: JwtAuthenticationFilter extrae roles y companyId (RN-GLO-002)
    
    alt Usuario es Contratista (ROLE_CONTRATISTA)
        Backend->>Backend: Inyecta cláusula: propietarioEmpresaId = companyId (RN-SIT-005)
    else Gestor Integratel Global
        Backend->>Backend: Permite consulta sobre universo nacional completo
    end
    
    Backend->>Backend: SitioSpecificationBuilder construye predicado dinámico
    
    Backend->>DB: SELECT * FROM sitios WHERE [predicados] LIMIT 10 OFFSET :offset
    activate DB
    DB-->>Backend: Retorna lista de registros y conteo total (totalElements)
    deactivate DB
    
    Backend->>Kafka: Publica evento asíncrono telecom.auditoria.operaciones.v1
    Backend-->>Gateway: HTTP 200 OK (PageResponse<SitioResumenDTO>)
    deactivate Backend
    
    Gateway-->>UI: HTTP 200 OK con payload paginado
    UI->>UI: Renderiza grilla con 10 filas y actualiza paginador
    UI-->>Usuario: Muestra resultados visuales e indicadores semánticos
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico
- [x] Contrato OpenAPI 3.0 formalizado con parámetros de entrada, códigos de error HTTP y payloads JSON.
- [x] Script DDL e índices relacionales en PostgreSQL diseñados para volumetría de $>50,000$ registros.
- [x] Regla de segregación por empresa (`RN-SIT-005`) modelada en capa de seguridad y repositorio.
- [x] Diagramas Mermaid en sintaxis nativa sin dependencias externas.
- [x] Healthchecks de infraestructura definidos en Spring Boot Actuator.

### Definition of Done (DoD) Técnico
- [ ] Cobertura de pruebas unitarias $\ge 85\%$ en servicios y especificaciones JPA (JUnit 5, Mockito).
- [ ] Pruebas de integración con Testcontainers (PostgreSQL 16) ejecutadas en verde.
- [ ] Verificación de tiempo de respuesta backend $< 300\text{ ms}$ en $p95$ para consultas paginadas.
- [ ] Análisis de seguridad estático SonarQube sin vulnerabilidades (Quality Gate Passed).
- [ ] Pipeline CI/CD en AWS CodePipeline desplegado en ambiente de Staging.
