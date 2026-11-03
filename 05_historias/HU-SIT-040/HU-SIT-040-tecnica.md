---
id: HU-SIT-040
title: "Especificación Técnica: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-040 -- Especificación Técnica: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores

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

La presente especificación técnica define los contratos REST, optimización de consultas SQL paginadas, políticas de seguridad perimetral RBAC y métricas de observabilidad para la consulta del catálogo maestro de controladores de red móvil mediante el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API REST de Consulta Paginada (`GET /api/v1/controladores`):**
   - Exponer un servicio de alta concurrencia que resuelva la búsqueda por coincidencia parcial insensible a mayúsculas sobre el nombre del controlador (`RN-SIT-207`).
   - Delegar la paginación a nivel de motor de base de datos (`LIMIT 10 OFFSET :offset`), asegurando tiempos de respuesta p95 inferiores a 250 ms (`RN-SIT-208`).
   - Retornar la colección de 10 elementos y el total consolidado de registros (`totalElements`), permitiendo al cliente renderizar el paginador y la etiqueta `Total {N}`.
2. **Seguridad y Control de Acceso RBAC (`RN-SIT-206`):**
   - Validar que el token JWT del solicitante incluya al menos una de las autoridades autorizadas: `sites:controllers:edit` o `sites:controllers:create`.
   - Denegar solicitudes de perfiles no autorizados con `HTTP 403 Forbidden` (`MSG-SIT-ERR-144`).
3. **Integridad de Datos y Filtrado Lógico (`RN-SIT-210`):**
   - Restringir la consulta exclusivamente a registros con estado operativo activo (`estado = 'ACTIVO'`), excluyendo controladores descontinuados u obsoletos.
4. **Ordenamiento Determinista (`RN-SIT-209`):**
   - Aplicar ordenamiento lexicográfico ascendente (`ORDER BY c.nombre ASC`), garantizando estabilidad determinista sin duplicidad entre páginas.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Consulta contra réplica de lectura (Reader Endpoint). |
| **Monitoreo & Métricas** | Amazon CloudWatch / Prometheus | Micrometer `@Timed(value = "sites.controllers.list")`, trazas distribuidas con AWS X-Ray. |
| **Gestor de Secretos** | AWS Secrets Manager | Credenciales de base de datos con rotación automática mediante IAM task execution roles. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CTRL-RBAC-403`** | Token sin scope `sites:controllers:edit` ni `create` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security emite MSG-SIT-ERR-144. |
| **`CTRL-INVALID-PARAM-400`**| Término de búsqueda con caracteres maliciosos o longitud > 50 | Retorno HTTP 400 Bad Request | Constraint `@Pattern` y `@Size` emite MSG-SIT-ERR-148. |
| **`CTRL-TIMEOUT-504`** | Exceso de tiempo de espera en réplica de lectura (> 5s) | Retorno HTTP 504 Gateway Timeout | Circuit breaker Resilience4j conmuta a fallback con MSG-SIT-ERR-147. |
| **`CTRL-DB-FAIL-500`** | Falla general de conectividad al cluster Aurora | Retorno HTTP 500 Internal Error | GlobalExceptionHandler captura SQLException y emite MSG-SIT-ERR-147. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen estrictamente el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-144: No cuenta con los permisos necesarios para acceder al catálogo de controladores.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-148: El término de búsqueda contiene caracteres no válidos.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-147: No fue posible cargar el catálogo de controladores. Por favor, verifique su conexión o intente nuevamente más tarde.`

### 4.2 Pipeline de Consulta Paginada
1. **Inspección de Seguridad:** El filtro `JwtAuthenticationFilter` valida el token JWT y evalúa que el usuario posea la autoridad `sites:controllers:edit` o `sites:controllers:create`. Ante ausencia de ambas, retorna `HTTP 403 Forbidden`.
2. **Sanitización de Entrada:** El controlador aplica `trim()` sobre el parámetro `nombre`. Si contiene caracteres fuera del patrón alfanumérico seguro `^[a-zA-Z0-9_\-\s]*$`, retorna `HTTP 400 Bad Request`.
3. **Construcción de Parámetros Paginados (Spring Data Pageable):**
   - `page`: default 0.
   - `size`: 10 (fijo, ignorando sobreescrituras arbitrarias del cliente para preservar `RN-SIT-208`).
   - `sort`: `Sort.by(Sort.Direction.ASC, "nombre")`.
4. **Ejecución en Base de Datos (PostgreSQL Aurora):**
   - Si `nombre` es nulo o vacío:
     `SELECT * FROM cell_inventory.tbl_controladores WHERE estado = 'ACTIVO' ORDER BY nombre ASC LIMIT 10 OFFSET :offset`
   - Si `nombre` contiene texto:
     `SELECT * FROM cell_inventory.tbl_controladores WHERE estado = 'ACTIVO' AND LOWER(nombre) LIKE LOWER(:pattern) ORDER BY nombre ASC LIMIT 10 OFFSET :offset`
   - Consulta simultánea de conteo total:
     `SELECT COUNT(*) FROM cell_inventory.tbl_controladores WHERE estado = 'ACTIVO' [AND LOWER(nombre) LIKE LOWER(:pattern)]`
5. **Ensamblado y Retorno:** Mapea las entidades a `ControladorResponseDto`, construye la respuesta `PageControladorResponseDto` y responde `HTTP 200 OK`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/controladores` (Listado y Búsqueda Paginada de Controladores)

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Validaciones y Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `nombre` | String | Query | No | `@Size(max = 50)`, `@Pattern(regexp = "^[a-zA-Z0-9_\\-\\s]*$")` | Criterio de búsqueda por coincidencia parcial (ej: `BSC`, `RNC21HTR`). |
| `page` | Integer | Query | No | `@Min(0)`, default = 0 | Índice de la página solicitada (base cero). |
| `size` | Integer | Query | No | `@Min(1)`, `@Max(50)`, default = 10 | Cantidad de registros por página (estándar fijo a 10). |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>`, `Accept: application/json`.

---

## 6. Matriz de Parámetros de Salida (Response)

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Consulta exitosa con o sin resultados | JSON `PageControladorResponseDto` con arreglo de controladores, `totalElements` y metadatos de paginación. |
| **`400 Bad Request`** | Parámetro `nombre` con caracteres no válidos | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-148`. |
| **`403 Forbidden`** | Usuario sin autoridad `sites:controllers:edit` ni `create` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-144`. |
| **`500 Internal Server Error`** | Falla de conexión a base de datos o timeout | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-147`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Respuesta de Controlador (`ControladorResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.OffsetDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ControladorResponseDto {
    private Long idControlador;
    private String nombre;
    private String estado;
    private OffsetDateTime createdAt;
}
```

### 7.2 DTO de Respuesta Paginada (`PageControladorResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class PageControladorResponseDto {
    private List<ControladorResponseDto> content;
    private long totalElements;
    private int totalPages;
    private int currentPage;
    private int pageSize;
    private boolean isFirst;
    private boolean isLast;
    private boolean hasNext;
    private boolean hasPrevious;
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Políticas de Publicación de Eventos
Dado que `HU-SIT-040` es una operación de **solo lectura** (consulta y filtrado), no emite eventos de mutación a tópicos de dominio. No obstante, para cumplimiento de trazabilidad CoE y observabilidad:
* **Métricas Micrometer:** Se instrumenta el controlador con `@Timed(value = "sites.controllers.list.time", histogram = true)`.
* **Auditoría de Acceso:** Las denegaciones de acceso (`HTTP 403`) se publican en el tópico interno de auditoría de seguridad `telecom.sites.security.audit.v1` para detección de intentos no autorizados.

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (PostgreSQL 16 Aurora Serverless v2)

```sql
-- Tabla maestra de controladores de red móvil
CREATE TABLE IF NOT EXISTS cell_inventory.tbl_controladores (
    id_controlador BIGSERIAL PRIMARY KEY,
    nombre         VARCHAR(50) NOT NULL,
    estado         VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    created_at     TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at     TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT uq_controlador_nombre UNIQUE (nombre),
    CONSTRAINT chk_controlador_estado CHECK (estado IN ('ACTIVO', 'INACTIVO'))
);

-- Índices optimizados para consulta y ordenamiento
CREATE INDEX IF NOT EXISTS idx_controladores_nombre_lower ON cell_inventory.tbl_controladores (LOWER(nombre));
CREATE INDEX IF NOT EXISTS idx_controladores_estado ON cell_inventory.tbl_controladores (estado);
CREATE INDEX IF NOT EXISTS idx_controladores_activo_nombre ON cell_inventory.tbl_controladores (nombre ASC) WHERE estado = 'ACTIVO';
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_CONTROLADORES ||--o{ TBL_CELDAS : "gobierna (1:N)"

    TBL_CONTROLADORES {
        bigserial id_controlador PK
        varchar nombre "UK (BSC05HLV, RNC21HTR)"
        varchar estado "ACTIVO / INACTIVO"
        timestamp created_at
        timestamp updated_at
    }

    TBL_CELDAS {
        bigserial id_celda PK
        varchar codigo_celda UK
        bigint id_controlador FK
        varchar estado_operativo "ACTIVO"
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
    participant DB as Aurora PostgreSQL 16 (Reader)

    USR->>UI: Navega a /cell-inventory/controllers
    UI->>UI: Renderiza Skeleton / Spinner (MSG-SIT-INF-022)
    UI->>AGW: GET /api/v1/controladores?page=0&size=10 (Bearer JWT)
    AGW->>MS: Valida token y authorities
    alt Usuario carece de permisos oficiales
        MS-->>UI: 403 Forbidden (MSG-SIT-ERR-144)
        UI-->>USR: Presenta pantalla de acceso denegado
    else Usuario autorizado (sites:controllers:edit o create)
        MS->>DB: SELECT * FROM tbl_controladores WHERE estado = 'ACTIVO' ORDER BY nombre ASC LIMIT 10 OFFSET 0
        MS->>DB: SELECT COUNT(*) FROM tbl_controladores WHERE estado = 'ACTIVO'
        DB-->>MS: Retorna 10 registros y totalElements = 181
        MS-->>UI: 200 OK (PageControladorResponseDto)
        UI-->>USR: Renderiza tabla A-Z, botones numéricos y Total 181

        alt Usuario ingresa texto y pulsa Enter en input Nombre
            USR->>UI: Ingresa 'RNC21HTR' y presiona tecla Enter
            Note over UI: La tecla Enter no acciona búsqueda; grilla no se altera
        else Usuario pulsa botón FILTRAR
            USR->>UI: Ingresa 'BSC' en Nombre y pulsa botón FILTRAR
            UI->>AGW: GET /api/v1/controladores?nombre=BSC&page=0&size=10
            AGW->>MS: Enruta petición con filtro
            MS->>DB: SELECT * WHERE estado = 'ACTIVO' AND LOWER(nombre) LIKE '%bsc%' ORDER BY nombre ASC LIMIT 10
            DB-->>MS: Retorna coincidencias y totalCount filtrado
            MS-->>UI: 200 OK (coincidencias)
            UI-->>USR: Actualiza grilla con nodos BSC y reinicia paginador a página 1
        end

        alt Usuario pulsa botón ⋮ en una fila
            USR->>UI: Clic en botón ⋮ de una fila
            UI->>UI: Despliega popover contextual con opción 'Editar controlador'
            USR->>UI: Clic fuera del popover o tecla Escape
            UI->>UI: Cierra popover inmediatamente (Click-Outside)
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contrato OpenAPI 3.0 documentado para `GET /api/v1/controladores`.
* [x] Reglas de búsqueda (`RN-SIT-207`), paginación (`RN-SIT-208`) y ordenamiento determinista (`RN-SIT-209`) formalizadas.
* [x] Política de acceso RBAC restrictivo (`RN-SIT-206`) confirmada por el analista funcional.
* [x] Esquema DDL e índices optimizados en PostgreSQL Aurora diseñados.

### 11.2 Definition of Done (DoD)
* [x] Cobertura de pruebas unitarias de repositorio y servicio $\ge 85\%$.
* [x] Prueba de denegación `HTTP 403` si el token carece de los scopes requeridos.
* [x] Prueba de rendimiento con tiempo de respuesta $p95 < 250\text{ ms}$ sobre el catálogo de 181 controladores.
* [x] Formato de traza CoE `{Servicio}: code--> {code}:message->{message}` validado.
* [x] Verificación de paginación resuelta en motor SQL mediante cláusulas `LIMIT/OFFSET`.

