---
id: HU-PAN-003
title: "Especificación Técnica (SDD): Trazabilidad Histórica de Transición de Estados de Obra Madre"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-003 -- Especificación Técnica (SDD): Trazabilidad Histórica de Transición de Estados de Obra Madre

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, la consulta paginada e inmutable de la bitácora de transiciones de estado en Amazon Aurora PostgreSQL (Read Replica), las reglas de normalización de respuesta y los controles de seguridad RBAC/multitenant para el modal **LOG DE ESTADOS** de Obra Madre en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **API REST de Bitácora Cronológica (`GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-estados`):**
   - Validar existencia de la Obra Madre y verificar pertenencia multitenant (`RN-GLO-002`) cuando el usuario autenticado es `ROLE_EECC`.
   - Consultar los eventos históricos ordenados estrictamente en **orden cronológico ascendente** (`ORDER BY fecha_registro ASC, id_log ASC`) para reflejar fielmente la evolución desde `REGISTRADO` hasta el estado más reciente (`RN-GLO-001`).
   - Aplicar paginación ligera en servidor configurada por defecto en **10 registros por página** (`page=0`, `size=10`, máximo `50`).
   - Normalizar en la capa de mapeo de DTO:
     * `nombreUsuario`: transformado en mayúsculas (`UPPER`).
     * `motivo`: si es `null` o cadena vacía/espacios, estandarizar estrictamente a `"-"` para consistencia visual.
     * `comentario`: retornar cadena original recortada (`trim()`) o `"-"` si está ausente.
   - Si la obra madre existe pero no registra filas en el log, retornar `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-026"`.
2. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Transacción marcada con `@Transactional(readOnly = true)` ejecutada sobre Aurora Read Replica bajo un rol PostgreSQL exclusivamente `SELECT`.

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC, timeout 10s (`MSG-PAN-005`), `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen distroless Eclipse Temurin 21. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x Reader Endpoint, HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Frontend Microfrontend** | Angular 17+ (`ModalLogEstadosObraMadreComponent`) | Standalone Component, paginación 10/pág., solo lectura, cero controles de escritura. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas, logs JSON estructurados y métricas p95. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud (Spring Boot Actuator)
* `GET /actuator/health/liveness` y `GET /actuator/health/readiness` — Verifican estado del runtime y del pool HikariCP hacia Aurora Read Replica.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente o expirado | `MSG-ERR-001` | Interceptor Angular redirige a autenticación (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Usuario `ROLE_EECC` intenta consultar Obra Madre de otra contrata o falta scope | `MSG-ERR-001` | Bloqueo inmediato en capa Service + alerta de seguridad en CloudWatch. |
| **`PAN-VAL-400`** | `400` | Parámetros inválidos (`page < 0`, `size > 50`, `itemplanMadre` vacío) | Error de validación | `@Validated` en Controller evita invocaciones innecesarias a BD. |
| **`PAN-IPM-404`** | `404` | Código `itemplanMadre` no existe en el repositorio maestro | Recurso no encontrado | `GlobalExceptionHandler` retorna respuesta estructurada 404. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta excede `statement_timeout` (9s) o API GW (10s) | `MSG-PAN-005` | Cancelación segura de query PostgreSQL y aviso amigable al usuario. |
| **`PAN-INT-500`** | `500` | Fallo no controlado en repositorio o serialización | Error interno controlado | Registro completo con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso denegado al log de estados de M-EXT-24-10-002 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->PAN-IPM-404: Obra Madre M-EXT-99-99-999 no encontrada.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar log de estados de M-EXT-24-10-002.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al recuperar log de estados.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación de Seguridad y Propiedad Tenant:** El servicio busca `itemplan_madre` por clave primaria. Si no existe $\rightarrow$ `404`. Si el usuario tiene `ROLE_EECC` y `obraMadre.idEmpresaColab != jwt.empresaColabId` $\rightarrow$ `403 (MSG-ERR-001)`.
2. **Consulta Paginada Ordenada Ascendentemente:** Ejecuta consulta `SELECT` paginada (`page=0`, `size=10`) sobre `pangeaco.planobra_log` con `JOIN` a `estado_plan` y `LEFT JOIN` a `motivo_cambio_estado` y `usuario`, usando el índice compuesto `(itemplan_madre, fecha_registro ASC, id_log ASC)`.
3. **Normalización y Respuesta:** Mapea a `LogEstadoObraMadreItemDTO`, garantizando `motivo = "-"` cuando es nulo/vacío y `nombreUsuario` en mayúsculas. Si el total de elementos es `0`, incluye `metadata.noticeCode = "MSG-PAN-026"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/log-estados` | `pangeaco:obras-madre:read` | Obtiene la bitácora histórica paginada (10/pág.) en orden cronológico ascendente. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` válido. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Traza distribuida E2E. |
| `itemplanMadre` | Path | `string` | **Sí** | — | Código único de Obra Madre (`@NotBlank @Size(max=30)`). |
| `page` | Query | `integer` | No | `0` | Índice de página base 0 (`@Min(0)`). |
| `size` | Query | `integer` | No | `10` | Tamaño de página ligera (`@Min(1) @Max(50)`, default `10`). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplanMadre` | `string` | `"M-EXT-24-10-002"` | Código de Obra Madre consultada (subtítulo del modal). |
| `content[].estado` | `string` | `"CERTIFICADO"` | Estado operativo alcanzado en la transición (`RN-GLO-001`). |
| `content[].fechaRegistro` | `string` | `"2025-04-01T16:53:55Z"` | Estampa temporal exacta en ISO-8601 UTC (UI formatea `AAAA-MM-DD HH:mm:ss` en zona `America/Lima`). |
| `content[].nombreUsuario` | `string` | `"ALONSO CORNELIO FUENTES"` | Nombre completo en mayúsculas del responsable de la transición. |
| `content[].motivo` | `string` | `"-"` | Motivo formal del cambio o `"-"` cuando no aplique causal formal. |
| `content[].comentario` | `string` | `"CANCELADO A SOLICITUD DE OWEN POR Jenny Guerrero Ynga"` | Comentario u observación libre registrada (o `"-"`). |
| `page.number` | `integer` | `0` | Página actual (base 0). |
| `page.size` | `integer` | `10` | Tamaño de página (10 por defecto). |
| `page.totalElements` | `long` | `5` | Total de transiciones registradas en la bitácora. |
| `page.totalPages` | `integer` | `1` | Total de páginas disponibles. |
| `metadata.orderDirection` | `string` | `"ASC"` | Confirmación explícita de orden cronológico ascendente. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-026"` | Presente únicamente cuando no existen transiciones registradas. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Cronológica Ascendente (`HTTP 200 OK`)

```json
{
  "itemplanMadre": "M-EXT-24-10-002",
  "content": [
    {
      "estado": "REGISTRADO",
      "fechaRegistro": "2024-10-15T14:12:08Z",
      "nombreUsuario": "JORGE VASQUEZ",
      "motivo": "-",
      "comentario": "-"
    },
    {
      "estado": "LIQUIDADO",
      "fechaRegistro": "2025-02-18T11:25:40Z",
      "nombreUsuario": "FERNANDO LOZADA",
      "motivo": "-",
      "comentario": "Liquidación consolidada de obras hijas."
    },
    {
      "estado": "TERMINADO",
      "fechaRegistro": "2025-03-10T16:05:19Z",
      "nombreUsuario": "PERCY JOSIAS RAMOS",
      "motivo": "-",
      "comentario": "-"
    },
    {
      "estado": "EN CERTIFICACIÓN",
      "fechaRegistro": "2025-03-31T14:53:11Z",
      "nombreUsuario": "ALONSO CORNELIO FUENTES",
      "motivo": "-",
      "comentario": "Acta remitida a circuito de firmas."
    },
    {
      "estado": "CERTIFICADO",
      "fechaRegistro": "2025-04-01T16:53:55Z",
      "nombreUsuario": "ALONSO CORNELIO FUENTES",
      "motivo": "-",
      "comentario": "-"
    }
  ],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 5,
    "totalPages": 1
  },
  "metadata": {
    "orderDirection": "ASC",
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Bitácora Vacía (`HTTP 200 OK` — `MSG-PAN-026`)

```json
{
  "itemplanMadre": "M-EXT-24-01-000",
  "content": [],
  "page": {
    "number": 0,
    "size": 10,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "orderDirection": "ASC",
    "noticeCode": "MSG-PAN-026",
    "noticeMessage": "La Obra Madre seleccionada no registra transiciones de estado en la bitácora histórica."
  }
}
```

### 7.3 Error de Validación (`HTTP 400 Bad Request`) / Acceso Denegado (`HTTP 403 Forbidden`) / No Encontrado (`HTTP 404 Not Found`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente.",
  "correlationId": "a7b8c9d0-e1f2-3456-abcd-567890123456",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-10-002/log-estados"
}
```

### 7.4 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`) / Error Interno (`HTTP 500`)

```json
{
  "timestamp": "2026-12-06T23:16:17Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "b8c9d0e1-f2a3-4567-bcde-678901234567",
  "path": "/api/v1/pangeaco/obras-madre/M-EXT-24-10-002/log-estados"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bitácora de Estados Obra Madre** | Aurora PG Read Replica (`planobra_log`, `estado_plan`, `motivo_cambio_estado`) | REST JSON hacia Angular | `READ-ONLY` | Índice compuesto ascendente evita sort en disco. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | No involucra adjuntos ni descargas de archivos. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Operación 100% de lectura sin publicación de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índice Cronológico

```sql
CREATE TABLE IF NOT EXISTS pangeaco.planobra_log (
    id_log                BIGSERIAL PRIMARY KEY,
    itemplan_madre        VARCHAR(30) NOT NULL REFERENCES pangeaco.itemplan_madre(itemplan_madre),
    id_estado_plan        INTEGER NOT NULL REFERENCES pangeaco.estado_plan(id_estado_plan),
    fecha_registro        TIMESTAMPTZ NOT NULL,
    nombre_usuario        VARCHAR(180) NOT NULL,
    id_motivo             INTEGER REFERENCES pangeaco.motivo_cambio_estado(id_motivo),
    comentario            TEXT
);

-- Índice optimizado para lectura paginada en orden cronológico ascendente
CREATE INDEX IF NOT EXISTS idx_planobra_log_ipm_fecha_asc
    ON pangeaco.planobra_log (itemplan_madre, fecha_registro ASC, id_log ASC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ PLANOBRA_LOG : "registra_historial"
    ESTADO_PLAN ||--o{ PLANOBRA_LOG : "estado_alcanzado"
    MOTIVO_CAMBIO_ESTADO ||--o{ PLANOBRA_LOG : "causal_opcional"

    ITEMPLAN_MADRE {
        varchar itemplan_madre PK
        int id_empresa_colab FK
        int id_estado_plan FK
    }
    PLANOBRA_LOG {
        bigint id_log PK
        varchar itemplan_madre FK
        int id_estado_plan FK
        timestamptz fecha_registro
        varchar nombre_usuario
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
    participant UI as Angular 17+ (ModalLogEstadosComponent)
    participant GW as AWS API Gateway
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as LogEstadosQueryService
    participant DB as Aurora PG (Read Replica)

    Usuario->>UI: Clic en botón Ver log item madre (M-EXT-24-10-002)
    UI->>GW: GET /api/v1/pangeaco/obras-madre/M-EXT-24-10-002/log-estados?page=0&size=10
    GW->>Auth: Valida JWT y scope pangeaco:obras-madre:read

    alt Token inválido o sin permiso
        Auth-->>UI: HTTP 401/403 (MSG-ERR-001)
    else Token válido
        Auth->>Svc: Contexto (roles, empresaColabId)
        Svc->>DB: Valida existencia Obra Madre y pertenencia EECC (RN-GLO-002)
        alt EECC no autorizada
            Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
        else Autorizado
            Svc->>DB: SELECT log ORDER BY fecha_registro ASC, id_log ASC LIMIT 10
            DB-->>Svc: Page de transiciones
            Svc->>Svc: Normaliza motivo null/vacío -> "-" y usuario UPPER
            Svc-->>UI: HTTP 200 OK (con MSG-PAN-026 si vacío)
            UI-->>Usuario: Renderiza modal LOG DE ESTADOS (orden ascendente, 10/pág.)
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE
* **Gobierno de API:** Subrecurso REST semántico (`/obras-madre/{itemplanMadre}/log-estados`), DTOs `camelCase`, fechas ISO-8601 UTC con conversión visual a hora Perú (`America/Lima`) en Frontend.
* **CoE Seguridad:** Validación JWT + segregación EECC en servidor, acceso de BD de solo lectura (`SELECT`), sin exposición de detalles internos en respuestas de error.
* **CoE Observabilidad:** Propagación de `X-Correlation-Id`, patrón de log `{Servicio}: code--> {code}:message->{message}`, monitoreo en `/actuator/health`.
* **CoE FrontEnd:** Standalone component modal con tabla accesible, badges alineados al Design System y restauración de foco a la fila invocadora al cerrar.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI, índice ascendente `(itemplan_madre, fecha_registro ASC, id_log ASC)`, normalización de `motivo = "-"` y código `MSG-PAN-026` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers) validando orden cronológico ascendente, normalización de motivos nulos, paginación 10/pág. y bloqueo EECC con cobertura $\ge 85\%$.
- [ ] SonarQube Quality Gate Passed y verificación en ambiente Staging.
