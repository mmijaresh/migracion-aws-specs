---
id: HU-PAN-008
title: "Especificación Técnica (SDD): Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-014
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-008 -- Especificación Técnica (SDD): Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la consulta paginada e inmutable de la bitácora de transiciones de estado de Obras Hijas (`Itemplan`) en Amazon Aurora PostgreSQL 16 (Read Replica), las reglas de normalización de DTOs y los controles de seguridad RBAC/multitenant para el modal **LOG DE ESTADOS** en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Bitácora Cronológica (`GET /api/v1/pangeaco/itemplans/{itemplan}/log-estados`):**
   - Validar el formato estricto del parámetro de ruta `itemplan` mediante expresión regular `^\d{2}-\d{10}$` (13 caracteres, ej. `25-5592500061`), retornando `HTTP 400 Bad Request` con código `MSG-PAN-009` ante incumplimiento.
   - Verificar la existencia de la Obra Hija en `pangeaco.itemplan` (retornando `HTTP 404 Not Found` si no existe) y validar pertenencia multitenant (`RN-GLO-002`) comparando `itemplan.id_empresa_colab` contra el claim `empresaColabId` del token JWT cuando el usuario opera bajo `ROLE_EECC`.
   - Consultar los registros históricos ordenados determinísticamente en **orden cronológico ascendente** (`ORDER BY fecha_actualizacion ASC, id_log ASC`) para reflejar fielmente la evolución desde `REGISTRADO` hasta el estado más reciente, preservando el orden correcto incluso cuando dos transiciones comparten la misma marca temporal al segundo (`RN-PAN-014`, `RN-GLO-001`).
   - Aplicar paginación ligera en servidor configurada por defecto en **10 registros por página** (`page=0`, `size=10`, máximo `50`).
   - Normalizar en la capa de mapeo de DTO:
     * `usuario`: convertido a mayúsculas y recortado (`trim().toUpperCase(Locale.ROOT)`).
     * `motivo`: si es `null` o cadena en blanco, estandarizar estrictamente a `"-"`.
     * `comentario`: si es `null` o cadena en blanco, estandarizar estrictamente a `"-"`; de lo contrario retornar el texto original recortado (`trim()`).
   - Si el Itemplan existe pero no posee registros en la bitácora, retornar `HTTP 200 OK` con `content: []`, `page.totalElements: 0` y `metadata.noticeCode = "MSG-PAN-010"`.
2. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Operación marcada con `@Transactional(readOnly = true)` ejecutada sobre Amazon Aurora PostgreSQL Reader Endpoint con el rol de base de datos `pangea_readonly` (privilegio exclusivo `SELECT`).

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── ItemplanLogEstadoController.java
├── service/
│   └── ItemplanLogEstadoQueryService.java
├── repository/
│   ├── ItemplanReadRepository.java
│   └── ItemplanLogEstadoReadRepository.java
├── model/
│   ├── ItemplanReadEntity.java
│   ├── ItemplanLogEstadoReadEntity.java
│   ├── EstadoPlanReadEntity.java
│   └── MotivoCambioEstadoReadEntity.java
├── dto/
│   └── response/
│       ├── LogEstadoItemplanItemDTO.java
│       └── PagedLogEstadoItemplanResponseDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless, HPA 2..6 réplicas. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalLogEstadosItemplanComponent`) | Standalone Component con Angular Signals, paginación ligera 10/pág., estrictamente solo lectura, restauración de foco en `HU-PAN-007` al cerrar. |
| **Gestor de Secretos** | AWS Secrets Manager | Credenciales de solo lectura inyectadas vía External Secrets Operator (ESO) con rotación periódica. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas distribuidas E2E y métricas RED (`p50`/`p95`/`p99`). |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica disponibilidad del contenedor JVM.
* `GET /actuator/health/readiness` — Valida salud del pool HikariCP hacia Aurora PostgreSQL Read Replica.
* `GET /actuator/prometheus` — Expone latencias del endpoint `/itemplans/{itemplan}/log-estados`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al flujo de re-autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:itemplans:read` o usuario `ROLE_EECC` intenta consultar obra de otra contrata | `MSG-ERR-001` | Validación en `@PreAuthorize` + `TenantSecurityContextExtractor` + alerta de auditoría en CloudWatch. |
| **`PAN-MASK-400`** | `400` | Path param `itemplan` no cumple patrón `^\d{2}-\d{10}$` (13 caracteres) | `MSG-PAN-009` | `@Pattern` en Controller rechaza la petición antes de acceder a Aurora. |
| **`PAN-VAL-400`** | `400` | Parámetros de paginación inválidos (`page < 0`, `size < 1` o `size > 50`) | Error de validación controlada | `@Validated` (`jakarta.validation`) retorna detalle estructurado 400. |
| **`PAN-IP-404`** | `404` | Código `itemplan` no existe en la tabla maestra `pangeaco.itemplan` | Recurso no encontrado | `GlobalExceptionHandler` retorna payload 404 sanitizado. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta excede `statement_timeout` (9s) en Aurora o timeout de API GW (10s) | `MSG-PAN-005` | Cancelación segura de query (`QueryTimeoutException`) y aviso amigable en UI. |
| **`PAN-DB-503`** | `503` | Pérdida temporal de conectividad con Aurora Read Replica | Error temporal de disponibilidad | Circuit Breaker Resilience4j (`slidingWindowSize: 20`, `failureRateThreshold: 50%`). |
| **`PAN-INT-500`** | `500` | Error no controlado en consulta o serialización de respuesta | Error interno controlado | Registro completo con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '25-5592' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado al log de estados del Itemplan 25-5592500061 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->PAN-IP-404: Itemplan Hijo 25-9999999999 no encontrado en el repositorio histórico.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar log de estados del Itemplan 25-5592500061.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al recuperar log de estados del Itemplan.`

### 4.2 Flujo Técnico de Ejecución
1. **Autenticación, Scope y Validación de Ruta:**
   - `JwtAuthenticationFilter` verifica firma RS256, expiración y presencia del scope `pangeaco:itemplans:read`.
   - `ItemplanLogEstadoController` valida `itemplan` contra `^\d{2}-\d{10}$` (`400 / MSG-PAN-009`) y límites de `page >= 0` y `1 <= size <= 50`.
2. **Existencia y Aislamiento Multitenant (`RN-GLO-002`):**
   - `ItemplanLogEstadoQueryService` consulta el registro maestro en `pangeaco.itemplan`. Si no existe $\rightarrow$ `404 (PAN-IP-404)`.
   - Si el usuario opera en modo `TENANT_EECC` (`ROLE_EECC` sin roles globales) y `itemplan.idEmpresaColab != jwt.empresaColabId` $\rightarrow$ lanza `ForbiddenTenantAccessException` (`403 / MSG-ERR-001`).
3. **Lectura Paginada en Orden Cronológico Ascendente (`RN-PAN-014`, `RN-PAN-005`):**
   - Ejecuta `SELECT` paginado (`page=0`, `size=10`) sobre `pangeaco.itemplan_log_estado` con `JOIN` a `pangeaco.estado_plan` y `LEFT JOIN` a `pangeaco.motivo_cambio_estado`, aprovechando el índice compuesto `(itemplan, fecha_actualizacion ASC, id_log ASC)` para evitar ordenamientos en disco.
4. **Normalización y Respuesta Controlada:**
   - Transforma `usuario` a mayúsculas (`UPPER`), convierte `motivo` y `comentario` nulos/en blanco a `"-"`, y formatea `fechaActualizacion` en ISO-8601 UTC.
   - Si `totalElements == 0`, adjunta `metadata.noticeCode = "MSG-PAN-010"` y `metadata.noticeMessage` oficial manteniendo `HTTP 200 OK`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/log-estados` | `pangeaco:itemplans:read` | Obtiene la bitácora histórica paginada (10/pág.) de transiciones de estado de un Itemplan Hijo en orden cronológico ascendente. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` válido. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Traza distribuida E2E. |
| `itemplan` | Path | `string` | **Sí** | — | Código único de 13 caracteres (`@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`). |
| `page` | Query | `integer` | No | `0` | Índice de página base 0 (`@Min(0)`). |
| `size` | Query | `integer` | No | `10` | Tamaño de página ligera (`@Min(1) @Max(50)`, default `10`). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplan` | `string` | `"25-5592500061"` | Código del Itemplan Hijo consultado (subtítulo `ItemPlan: ...` del modal). |
| `content[].estado` | `string` | `"LIQUIDADO"` | Estado operativo alcanzado en la transición (`RN-GLO-001`, `RN-PAN-014`). |
| `content[].fechaActualizacion` | `string` | `"2025-03-27T19:30:35Z"` | Marca temporal exacta en ISO-8601 UTC (UI formatea `YYYY-MM-DD HH:mm:ss` en zona `America/Lima`). |
| `content[].usuario` | `string` | `"IPORTOCARRERO2"` | Identificador o nombre del usuario responsable normalizado en mayúsculas. |
| `content[].motivo` | `string` | `"-"` | Causal formal del cambio o `"-"` cuando no aplique causal formal. |
| `content[].comentario` | `string` | `"CERTIFICADO OC"` | Comentario u observación libre registrada o `"-"` cuando esté ausente. |
| `page.number` | `integer` | `0` | Página actual (base 0). |
| `page.size` | `integer` | `10` | Tamaño de página aplicado (`10` por defecto). |
| `page.totalElements` | `long` | `13` | Total de transiciones históricas registradas para el Itemplan Hijo. |
| `page.totalPages` | `integer` | `2` | Total de páginas disponibles. |
| `metadata.orderDirection` | `string` | `"ASC"` | Confirmación explícita de ordenamiento cronológico ascendente. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-010"` | Presente únicamente cuando no existen eventos históricos (`null` si existen filas). |
| `metadata.noticeMessage` | `string` | `"El Itemplan seleccionado..."` | Texto oficial asociado a `noticeCode` cuando la bitácora está vacía. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Cronológica Ascendente (`HTTP 200 OK`)

```json
{
  "itemplan": "25-5592500061",
  "content": [
    {
      "estado": "REGISTRADO",
      "fechaActualizacion": "2025-03-26T16:00:14Z",
      "usuario": "LPARODI",
      "motivo": "-",
      "comentario": "-"
    },
    {
      "estado": "EN OBRA",
      "fechaActualizacion": "2025-03-26T16:00:14Z",
      "usuario": "LPARODI",
      "motivo": "-",
      "comentario": "-"
    },
    {
      "estado": "LIQUIDADO",
      "fechaActualizacion": "2025-03-27T19:30:35Z",
      "usuario": "IPORTOCARRERO2",
      "motivo": "-",
      "comentario": "-"
    },
    {
      "estado": "EN OBRA",
      "fechaActualizacion": "2025-03-28T16:13:56Z",
      "usuario": "DARIOU",
      "motivo": "-",
      "comentario": "GENERACIÓN DE VR - PEDIDO CARLOS ALVAREZ"
    }
  ],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 13,
    "totalPages": 2
  },
  "metadata": {
    "orderDirection": "ASC",
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Bitácora Vacía (`HTTP 200 OK` — `MSG-PAN-010`)

```json
{
  "itemplan": "22-2111100000",
  "content": [],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "orderDirection": "ASC",
    "noticeCode": "MSG-PAN-010",
    "noticeMessage": "El Itemplan seleccionado no registra transiciones de estado en la bitácora histórica."
  }
}
```

### 7.3 Error de Formato de Itemplan (`HTTP 400 Bad Request` — `MSG-PAN-009`)

```json
{
  "timestamp": "2026-12-07T05:05:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-PAN-009",
  "message": "El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001).",
  "correlationId": "c1d2e3f4-a5b6-7890-cdef-1234567890ab",
  "path": "/api/v1/pangeaco/itemplans/25-5592/log-estados"
}
```

### 7.4 Error de Acceso Multitenant / Permisos (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T05:05:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente.",
  "correlationId": "d2e3f4a5-b6c7-8901-def0-2345678901bc",
  "path": "/api/v1/pangeaco/itemplans/25-5592500061/log-estados"
}
```

### 7.5 Recurso No Encontrado (`HTTP 404 Not Found`) y Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T05:05:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "e3f4a5b6-c7d8-9012-ef01-3456789012cd",
  "path": "/api/v1/pangeaco/itemplans/25-5592500061/log-estados"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bitácora de Estados Itemplan Hijo** | Aurora PG Read Replica (`itemplan`, `itemplan_log_estado`, `estado_plan`, `motivo_cambio_estado`) | REST JSON hacia Angular | `READ-ONLY` | Índice compuesto ascendente evita sort en disco y garantiza desempate por `id_log ASC`. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | No involucra carga ni descarga de archivos (sustentos de cancelación excluidos). |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% de lectura sin emisión de eventos de dominio (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índice Cronológico Ascendente

```sql
CREATE TABLE IF NOT EXISTS pangeaco.itemplan_log_estado (
    id_log                BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    id_estado_plan        INTEGER NOT NULL REFERENCES pangeaco.estado_plan(id_estado_plan),
    fecha_actualizacion   TIMESTAMPTZ NOT NULL,
    usuario               VARCHAR(120) NOT NULL,
    id_motivo             INTEGER REFERENCES pangeaco.motivo_cambio_estado(id_motivo),
    comentario            TEXT
);

-- Índice compuesto para lectura paginada ascendente determinística sin sort en disco
CREATE INDEX IF NOT EXISTS idx_itemplan_log_estado_ip_fecha_asc
    ON pangeaco.itemplan_log_estado (itemplan, fecha_actualizacion ASC, id_log ASC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    ITEMPLAN ||--o{ ITEMPLAN_LOG_ESTADO : "registra_transiciones (RN-PAN-014)"
    ESTADO_PLAN ||--o{ ITEMPLAN_LOG_ESTADO : "estado_alcanzado"
    MOTIVO_CAMBIO_ESTADO ||--o{ ITEMPLAN_LOG_ESTADO : "causal_opcional"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
    }
    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        int id_empresa_colab FK
        int id_estado_plan FK
    }
    ITEMPLAN_LOG_ESTADO {
        bigint id_log PK
        varchar itemplan FK
        int id_estado_plan FK
        timestamptz fecha_actualizacion
        varchar usuario
        int id_motivo FK
        text comentario
    }
    ESTADO_PLAN {
        int id_estado_plan PK
        varchar descripcion
    }
    MOTIVO_CAMBIO_ESTADO {
        int id_motivo PK
        varchar descripcion
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / EECC / Auditor)
    participant UI as Angular 17+ (ModalLogEstadosItemplanComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as ItemplanLogEstadoController
    participant Svc as ItemplanLogEstadoQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Clic en botón Ver Log de la fila (25-5592500061)
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500061/log-estados?page=0&size=10
    GW->>Auth: Valida firma RS256, expiración y scope pangeaco:itemplans:read

    alt Token inválido o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Token válido
        Auth->>Ctrl: Contexto autenticado (roles, empresaColabId)
        Ctrl->>Ctrl: Valida patrón itemplan (^\d{2}-\d{10}$), page y size
        alt Formato itemplan inválido
            Ctrl-->>UI: HTTP 400 Bad Request (MSG-PAN-009)
        else Parámetros válidos
            Ctrl->>Svc: consultarLogEstados("25-5592500061", pageable, securityContext)
            Svc->>DB: Valida existencia en itemplan y pertenencia EECC (RN-GLO-002)
            alt Itemplan inexistente
                Svc-->>UI: HTTP 404 Not Found (PAN-IP-404)
            else EECC no autorizada
                Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
            else Autorizado
                Svc->>DB: SELECT log ORDER BY fecha_actualizacion ASC, id_log ASC LIMIT 10
                DB-->>Svc: Page de transiciones históricas
                Svc->>Svc: Normaliza usuario UPPER y motivo/comentario vacíos -> "-"
                Svc-->>UI: HTTP 200 OK (con MSG-PAN-010 si content vacío)
                UI-->>Usuario: Renderiza modal LOG DE ESTADOS (orden ASC, 10/pág.)
            end
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API (`Gobierno API.md`):** Subrecurso REST semántico (`/api/v1/pangeaco/itemplans/{itemplan}/log-estados`), atributos JSON estrictamente `camelCase`, fechas ISO-8601 UTC con conversión visual a `America/Lima` en Frontend y documentación OpenAPI 3.0.3.
* **CoE Seguridad (`CoE Seguridad.md` / `Lineamiento DevSecOps.md`):** Principio de mínimo privilegio (usuario Aurora exclusivo `SELECT`), aislamiento multitenant derivado exclusivamente de claims JWT (`RN-GLO-002`), credenciales rotadas en AWS Secrets Manager vía ESO y respuestas de error sanitizadas.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Propagación de `X-Correlation-Id`, patrón de log `{Servicio}: code--> {code}:message->{message}`, trazas OpenTelemetry y monitoreo en `/actuator/health`.
* **CoE FrontEnd (`FrontEnd.md`):** Standalone Component modal accesible en Angular 17+, paginación ligera 10/pág., conservación íntegra del estado de `HU-PAN-007` mediante Angular Signals y restauración de foco sobre el botón disparador al cerrar.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI 3.0.3, validación de máscara `^\d{2}-\d{10}$` (`MSG-PAN-009`), índice ascendente `(itemplan, fecha_actualizacion ASC, id_log ASC)`, normalización de `usuario` en mayúsculas y `motivo`/`comentario = "-"` y aviso `MSG-PAN-010` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL + Jest/Jasmine) validando orden cronológico ascendente, desempate por `id_log`, normalización de campos vacíos, paginación 10/pág., estado vacío `MSG-PAN-010` y bloqueo EECC con cobertura $\ge 85\%$.
- [ ] Análisis SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health` en estado `UP` y latencia $p95 < 200\text{ ms}$.
