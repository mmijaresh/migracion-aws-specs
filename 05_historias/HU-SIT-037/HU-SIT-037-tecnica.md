---
id: HU-SIT-037
title: "Especificación Técnica: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-037 -- Especificación Técnica: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Generated (Generado - Pendiente de Validación Técnica)  
> **Última Actualización:** 2026-11-03  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Estructuras de Request y Responses](#7-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica establece el diseño de arquitectura backend y frontend para la consulta, filtrado dinámico y visualización del catálogo de modelos de antenas y sus rangos de frecuencia asociados en el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API de Consulta Paginada de Modelos de Antena (`RN-SIT-186`):**
   - Exponer `GET /api/v1/antenas/modelos` con soporte de filtrado multicriterio (`nombre`, `idProveedor`, `idTipo`) mediante Spring Data JPA Specifications.
   - Ordenamiento por defecto fijo en base de datos por fecha de creación descendente (`created_at DESC`), sin ordenamiento dinámico por encabezado de columna.
2. **API de Consulta de Frecuencias por Modelo (`RN-SIT-188`, `RN-SIT-189`):**
   - Exponer `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias` para consultar asíncronamente las sub-bandas de radiofrecuencia (frecuencia inferior y superior, anchos de haz y ganancias dBi).
   - Mapeo y tratamiento estricto de nulos en `ganancia_minima_dbi`, garantizando que valores nulos sean devueltos como `null` para renderizarse como guion (`-`) en frontend.
3. **APIs de Soporte para Catálogos de Cabecera:**
   - Exponer `GET /api/v1/antenas/catalogos/proveedores` (25 fabricantes homologados).
   - Exponer `GET /api/v1/antenas/catalogos/tipos` (6 tipologías homologadas).
4. **Control de Acceso y Autorización RBAC (`RN-SIT-185`, `RN-SIT-005`):**
   - Validar en el filtro de seguridad que el token JWT contenga el claim de permiso oficial `Visualizar Modelo Antenas` (scope `sites:antenna-models:read`).
   - Retornar `HTTP 403 Forbidden` (`MSG-SIT-ERR-128`) si el claim no está presente.
5. **Caché en Memoria para Catálogos de Soporte:**
   - Implementar caché local (Caffeine / Redis) con TTL de 24 horas para los catálogos de proveedores y tipos, minimizando lecturas repetitivas sobre Aurora PostgreSQL.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Lecturas con `@Transactional(readOnly = true)`. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico de auditoría `telecom.sites.cellinventory.antenas.v1`. |
| **Caché de Aplicación** | Redis Cluster / Spring Cache | TTL de 86,400 s (24 horas) para catálogos estáticos de proveedores y tipos de antena. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`ANT-RBAC-403`** | Token sin scope `sites:antenna-models:read` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security retorna `MSG-SIT-ERR-128`. |
| **`ANT-NOTFOUND-404`** | `idModeloAntena` inexistente en consulta de frecuencias | Retorno HTTP 404 Not Found | Manejador global con mensaje `MSG-SIT-ERR-129`. |
| **`ANT-PARAM-400`** | Parámetros de paginación o IDs numéricos inválidos | Retorno HTTP 400 Bad Request | Validación temprana con Jakarta Validation `@Min(0)`. |
| **`ANT-DB-TIMEOUT-504`**| Latencia excesiva en consulta Aurora (>30s) | Retorno HTTP 504 Gateway Timeout | Índices optimizados en `tbl_modelo_antenas` y `tbl_modelo_antena_frecuencias`. |
| **`ANT-SVC-DOWN-503`** | Falla temporal al consultar frecuencias desde el modal | Retorno HTTP 503 Service Unavailable | Frontend captura error y despliega `MSG-SIT-ERR-129` permitiendo reintentar. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen el lineamiento corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-128: No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-129: Ocurrió un error al consultar las frecuencias técnicas del modelo de antena {modelo_nombre}. Por favor, intente nuevamente.`

### 4.2 Pipeline de Carga Inicial y Filtrado de Modelos
1. **Autenticación e Inspección JWT:** El filtro `JwtAuthenticationFilter` valida el token y la presencia del permiso `Visualizar Modelo Antenas`.
2. **Carga de Catálogos de Soporte:** El frontend consume en paralelo `GET /catalogos/proveedores` y `GET /catalogos/tipos`, almacenándolos en estado de cliente o caché de sesión.
3. **Construcción de Predicados Dinámicos:**
   - Si `nombre` tiene valor, aplica `cb.like(cb.lower(root.get("nombre")), "%" + nombre.toLowerCase().trim() + "%")`.
   - Si `idProveedor` tiene valor, agrega predicado de igualdad `cb.equal(root.get("proveedor").get("idProveedorAntena"), idProveedor)`.
   - Si `idTipo` tiene valor, agrega predicado de igualdad `cb.equal(root.get("tipo").get("idTipoAntena"), idTipo)`.
4. **Ejecución y Ordenamiento:**
   - La consulta ejecuta `SELECT ... ORDER BY created_at DESC` con paginación (`LIMIT 10 OFFSET :offset`).
   - Retorna el objeto `Page<ModeloAntenaResponseDto>` conteniendo los 133 registros iniciales o el total acotado.

### 4.3 Pipeline de Consulta de Frecuencias en Modal
1. Al hacer clic en "Ver Frecuencias", Angular envía `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias?page=0&size=10`.
2. El servicio valida la existencia del modelo. Si existe, consulta `tbl_modelo_antena_frecuencias` filtrando por `id_modelo_antena`.
3. Retorna la lista paginada de frecuencias. En el mapeo a DTO, si `ganancia_minima_dbi` es `null`, se transmite como `null`.
4. En el template de Angular, una tubería (pipe) o directiva condicional evalúa: `{{ frecuencia.gananciaMinimaDbi !== null ? (frecuencia.gananciaMinimaDbi | number:'1.2-2') : '-' }}`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/antenas/modelos` (Consulta Paginada de Modelos de Antena)

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Valores Permitidos / Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `nombre` | String | Query | No | Texto libre (ej: `AAU5356`, `ATR4518R25v06`) | Filtro parcial insensible a mayúsculas/minúsculas. |
| `idProveedor` | Integer | Query | No | Entero positivo (ej: `1`) | ID del fabricante homologado (`tbl_proveedor_antenas`). |
| `idTipo` | Integer | Query | No | Entero positivo (ej: `1`) | ID de la tipología estructural (`tbl_tipo_antenas`). |
| `page` | Integer | Query | No | Entero $\ge 0$ (Default `0`) | Número de página solicitada. |
| `size` | Integer | Query | No | Entero (Default `10`) | Registros por página. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>` (Scope `sites:antenna-models:read`).

---

### 5.2 `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias` (Consulta de Frecuencias del Modelo)

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Valores Permitidos | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `idModeloAntena` | Long | Path | **Sí** | Entero positivo | Identificador único del modelo de antena. |
| `page` | Integer | Query | No | Entero $\ge 0$ (Default `0`) | Número de página interna del modal. |
| `size` | Integer | Query | No | Entero (Default `10`) | Registros por página del modal. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>` (Scope `sites:antenna-models:read`).

---

### 5.3 `GET /api/v1/antenas/catalogos/proveedores` y `GET /api/v1/antenas/catalogos/tipos`
* Endpoints de solo lectura para alimentar selectores desplegables de cabecera.

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuestas para `GET /api/v1/antenas/modelos`

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Consulta exitosa (con o sin resultados) | JSON con estructura `Page<ModeloAntenaResponseDto>`. Si no hay coincidencias: `content: []`, `totalElements: 0` (`MSG-SIT-INF-017`). |
| **`400 Bad Request`** | Parámetros de paginación inválidos | JSON `ErrorResponseDto`. |
| **`403 Forbidden`** | Usuario sin scope `sites:antenna-models:read` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-128`. |
| **`500 Internal Server Error`** | Falla de conexión o base de datos | JSON `ErrorResponseDto` con traza CoE. |

### 6.2 Respuestas para `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias`

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Consulta exitosa de frecuencias | JSON `Page<ModeloAntenaFrecuenciaResponseDto>`. Si no tiene frecuencias: `content: []`, `totalElements: 0` (`MSG-SIT-INF-020`). |
| **`404 Not Found`** | `idModeloAntena` inexistente en inventario | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-129`. |
| **`403 Forbidden`** | Carencia de privilegios RBAC | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-128`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Modelo de Antena (`ModeloAntenaResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ModeloAntenaResponseDto {
    private Long idModeloAntena;
    private String nombre;
    private ProveedorAntenaDto proveedor;
    private TipoAntenaDto tipo;
    private LocalDateTime fechaCreacion;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class ProveedorAntenaDto {
        private Integer idProveedorAntena;
        private String nombre;
    }

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class TipoAntenaDto {
        private Integer idTipoAntena;
        private String nombre;
    }
}
```

### 7.2 DTO de Frecuencia Técnica (`ModeloAntenaFrecuenciaResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.math.BigDecimal;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ModeloAntenaFrecuenciaResponseDto {
    private Long idFrecuencia;
    private Long idModeloAntena;
    private BigDecimal frecuenciaInferior;   // ej: 690.00 MHz
    private BigDecimal frecuenciaSuperior;   // ej: 803.00 MHz
    private BigDecimal anchoHazVertical;     // ej: 8.80 grados
    private BigDecimal anchoHazHorizontal;   // ej: 68.00 grados
    private BigDecimal gananciaMinimaDbi;    // Puede ser null -> renderizar '-'
    private BigDecimal gananciaMaximaDbi;    // ej: 15.50 dBi
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Registro de Auditoría de Consulta (Opcional CoE)
Las consultas de catálogos son operaciones de solo lectura (`read-only`) y no generan eventos mutacionales en Kafka. Sin embargo, para fines de telemetría y auditoría de uso, se registran trazas en CloudWatch Logs con correlación de `traceId` y `userId`.

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (PostgreSQL 16 Aurora Serverless v2)

```sql
-- ============================================================================
-- Catálogo Maestro de Modelos de Antenas y Frecuencias Técnicas
-- Esquema: cell_inventory
-- ============================================================================

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_proveedor_antenas (
    id_proveedor_antena SERIAL PRIMARY KEY,
    nombre              VARCHAR(100) NOT NULL UNIQUE,
    activo              BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_tipo_antenas (
    id_tipo_antena      SERIAL PRIMARY KEY,
    nombre              VARCHAR(100) NOT NULL UNIQUE,
    activo              BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_modelo_antenas (
    id_modelo_antena    BIGSERIAL PRIMARY KEY,
    nombre              VARCHAR(100) NOT NULL UNIQUE,
    id_proveedor_antena INTEGER NOT NULL,
    id_tipo_antena      INTEGER NOT NULL,
    created_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT fk_modelo_proveedor FOREIGN KEY (id_proveedor_antena) 
        REFERENCES cell_inventory.tbl_proveedor_antenas (id_proveedor_antena),
    CONSTRAINT fk_modelo_tipo FOREIGN KEY (id_tipo_antena) 
        REFERENCES cell_inventory.tbl_tipo_antenas (id_tipo_antena)
);

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_modelo_antena_frecuencias (
    id_frecuencia         BIGSERIAL PRIMARY KEY,
    id_modelo_antena      BIGINT NOT NULL,
    frecuencia_inferior   NUMERIC(7,2) NOT NULL,
    frecuencia_superior   NUMERIC(7,2) NOT NULL,
    ancho_haz_vertical    NUMERIC(5,2) NOT NULL,
    ancho_haz_horizontal  NUMERIC(7,2) NOT NULL,
    ganancia_minima_dbi   NUMERIC(5,2) NULL,
    ganancia_maxima_dbi   NUMERIC(5,2) NOT NULL,
    created_at            TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT fk_frecuencia_modelo FOREIGN KEY (id_modelo_antena) 
        REFERENCES cell_inventory.tbl_modelo_antenas (id_modelo_antena) ON DELETE CASCADE,
    CONSTRAINT chk_rango_frecuencia CHECK (frecuencia_inferior < frecuencia_superior)
);

-- Índices de consulta optimizada
CREATE INDEX IF NOT EXISTS idx_modelo_antenas_created_at 
    ON cell_inventory.tbl_modelo_antenas (created_at DESC);

CREATE INDEX IF NOT EXISTS idx_modelo_antenas_proveedor 
    ON cell_inventory.tbl_modelo_antenas (id_proveedor_antena);

CREATE INDEX IF NOT EXISTS idx_modelo_antenas_tipo 
    ON cell_inventory.tbl_modelo_antenas (id_tipo_antena);

CREATE INDEX IF NOT EXISTS idx_frecuencias_modelo 
    ON cell_inventory.tbl_modelo_antena_frecuencias (id_modelo_antena);
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_PROVEEDOR_ANTENAS ||--o{ TBL_MODELO_ANTENAS : "provee"
    TBL_TIPO_ANTENAS ||--o{ TBL_MODELO_ANTENAS : "clasifica"
    TBL_MODELO_ANTENAS ||--o{ TBL_MODELO_ANTENA_FRECUENCIAS : "contiene"

    TBL_PROVEEDOR_ANTENAS {
        serial id_proveedor_antena PK
        varchar nombre "Nombre del fabricante"
        boolean activo "Estado activo"
    }

    TBL_TIPO_ANTENAS {
        serial id_tipo_antena PK
        varchar nombre "Clasificacion tecnica"
        boolean activo "Estado activo"
    }

    TBL_MODELO_ANTENAS {
        bigserial id_modelo_antena PK
        varchar nombre "Modelo oficial (AAU5356, etc.)"
        integer id_proveedor_antena FK
        integer id_tipo_antena FK
        timestamp created_at "Fecha registro"
        timestamp updated_at "Fecha actualizacion"
    }

    TBL_MODELO_ANTENA_FRECUENCIAS {
        bigserial id_frecuencia PK
        bigint id_modelo_antena FK
        numeric frecuencia_inferior "Cota inferior MHz"
        numeric frecuencia_superior "Cota superior MHz"
        numeric ancho_haz_vertical "Apertura vertical grados"
        numeric ancho_haz_horizontal "Apertura horizontal grados"
        numeric ganancia_minima_dbi "Ganancia minima dBi (NULLable)"
        numeric ganancia_maxima_dbi "Ganancia maxima dBi"
        timestamp created_at "Fecha registro"
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    participant USR as Usuario / Navegador
    participant UI as Frontend Angular 17+
    participant AGW as API Gateway
    participant MS as ms-cell-inventory (Spring Boot)
    participant DB as Aurora PostgreSQL 16

    Note over USR,DB: FASE 1: Carga Inicial de Catálogo de Modelos
    USR->>UI: Navega a /cell-inventory/antenna-models
    UI->>AGW: GET /api/v1/antenas/catalogos/proveedores
    AGW->>MS: Enruta con Bearer JWT
    MS->>DB: SELECT * FROM tbl_proveedor_antenas WHERE activo = true
    DB-->>MS: Lista de 25 proveedores
    MS-->>UI: 200 OK (Lista Proveedores)

    UI->>AGW: GET /api/v1/antenas/catalogos/tipos
    AGW->>MS: Enruta con Bearer JWT
    MS->>DB: SELECT * FROM tbl_tipo_antenas WHERE activo = true
    DB-->>MS: Lista de 6 tipos
    MS-->>UI: 200 OK (Lista Tipos)

    UI->>AGW: GET /api/v1/antenas/modelos?page=0&size=10
    AGW->>MS: Enruta validando scope 'sites:antenna-models:read'
    MS->>DB: SELECT * FROM tbl_modelo_antenas ORDER BY created_at DESC LIMIT 10
    DB-->>MS: 133 registros totales (Página 1 con 10 modelos)
    MS-->>UI: 200 OK (Page<ModeloAntenaResponseDto>)
    UI-->>USR: Presenta grilla con 133 registros y totalizador

    Note over USR,DB: FASE 2: Filtrado por Clic en Botón "FILTRAR"
    USR->>UI: Selecciona Proveedor "HUAWEI" y pulsa "FILTRAR"
    UI->>AGW: GET /api/v1/antenas/modelos?idProveedor=1&page=0&size=10
    AGW->>MS: Enruta con filtro
    MS->>DB: SELECT * FROM tbl_modelo_antenas WHERE id_proveedor_antena = 1 ORDER BY created_at DESC
    DB-->>MS: 18 registros totales coincidentes
    MS-->>UI: 200 OK (Page con 18 registros en 2 páginas)
    UI-->>USR: Actualiza grilla con 18 filas y recalcula totalizador

    Note over USR,DB: FASE 3: Consulta Modal "Tabla de frecuencias"
    USR->>UI: Clic en '⋮' de una fila y selecciona "Ver Frecuencias"
    UI->>UI: Abre modal emergente con título "Tabla de frecuencias" y spinner
    UI->>AGW: GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias?page=0&size=10
    AGW->>MS: Enruta con ID de modelo
    MS->>DB: SELECT * FROM tbl_modelo_antena_frecuencias WHERE id_modelo_antena = :id
    DB-->>MS: Frecuencias, haces y ganancias
    MS-->>UI: 200 OK (Page<ModeloAntenaFrecuenciaResponseDto>)
    UI->>UI: Renderiza valores decimales; ganancia mínima nula como guion '-'
    UI-->>USR: Presenta tabla de frecuencias con cotas y botón CERRAR
    USR->>UI: Clic en botón "CERRAR"
    UI-->>USR: Cierra modal conservando grilla y filtros intactos
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contratos OpenAPI 3.0 definidos para consulta de modelos y frecuencias técnicas.
* [x] Catálogos de proveedores (25) y tipos de antena (6) formalizados.
* [x] Validación de negocio confirmada: sin ordenamiento por encabezados y disparo obligatorio por clic en botón "FILTRAR".
* [x] Reglas de tratamiento de nulos (`RN-SIT-189`) y título estático modal (`RN-SIT-188`) validadas.

### 11.2 Definition of Done (DoD)
* [x] Pruebas unitarias de controladores y repositorios con cobertura $\ge 85\%$.
* [x] Manejador de excepciones adaptado al estándar de traza CoE `{Servicio}: code--> {code}:message->{message}`.
* [x] Integración de componentes Angular 17+ con directivas para renderizado de guion `-` ante nulos.
* [x] Verificación de seguridad: denegación `HTTP 403` si falta el permiso `Visualizar Modelo Antenas`.

