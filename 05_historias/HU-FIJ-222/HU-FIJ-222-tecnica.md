---
id: HU-FIJ-222
title: "Especificación Técnica: Consulta y Filtrado de ItemPlan Madre Observados"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-222 — Especificación Técnica: Consulta y Filtrado de ItemPlan Madre Observados

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_observacion.php::consultaTablaItemplanMadre`

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La solución se alinea a los lineamientos corporativos CoE y al estándar Target Spring Boot AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / Angular Material | Interfaz reactiva con Signals, Angular Material `mat-table` y directivas de control de permisos. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Terminación TLS, validación de JWT Bearer y enrutamiento hacia VPC privada. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular hexagonal con Spring Security, Spring Data JPA y validación Bean Validation. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia relacional ACID, particionamiento por año/fase e índices especializados B-Tree/GIN. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro de eventos de auditoría y trazabilidad asíncrona de consultas críticas. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Prometheus | Trazabilidad distribuida con `traceId` y `spanId` W3C, métricas con Micrometer y logging estructurado JSON. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

El acceso al microservicio se valida mediante cabecera HTTP estándar `Authorization: Bearer <JWT>`.

### 2.1 Especificación de Scopes y Permisos
* **Scope OAuth2 Requerido:** `fija:observacion_itemplan_madre:read`
* **Permiso DB Legacy Mapeado:** `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`

### 2.2 Política de Aislamiento Multi-Tenant (ABAC)
El microservicio evalúa los claims del token JWT para aplicar segregación de datos en tiempo de ejecución:

```java
@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:read')")
public PageResponseDTO<ItemplanMadreObsResumenDTO> listarObservados(
        @AuthenticationPrincipal Jwt jwt,
        ItemplanMadreFiltroRequest filtro,
        Pageable pageable) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido en token");
    }

    Long eeccId = null;
    String userRole = jwt.getClaimAsString("custom:role");
    if ("TERRITORIO_INGENIERIA_CONTRATAS".equals(userRole)) {
        eeccId = jwt.getClaim("custom:eecc_id");
        if (eeccId == null) {
            throw new AccessDeniedException("Usuario contrata carece de claim eecc_id");
        }
    }

    return itemplanMadreService.obtenerObservados(filtro, eeccId, pageable);
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint de Consulta

```http
GET /api/v1/obras-publicas/itemplan-madre/observados
```

#### Query Parameters:
* `itemplanMadre` *(String, opcional)*: Código canónico con regex `^M-[0-9]{2}-[0-9]{2}-[0-9]{3}$`.
* `page` *(Integer, opcional, default: 0)*: Número de página base 0.
* `size` *(Integer, opcional, default: 15)*: Cantidad de registros por página (15, 25, 50, 100).
* `sort` *(String, opcional, default: "fechaRecepcion,desc")*: Propiedad y dirección de ordenamiento.

#### Cabeceras HTTP:
* `Authorization: Bearer <token_jwt>` *(obligatorio)*
* `X-Correlation-ID: <uuid>` *(opcional, autogenerado si no se envía)*

### 3.2 Respuestas HTTP Oficiales

#### Respuesta Exitosa: `200 OK`
```json
{
  "content": [
    {
      "itemplanMadre": "M-26-10-016",
      "cantidadHijos": 4,
      "nombre": "REUBICACION DE REDES POR AMPLIACION AV JAVIER PRADO",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MTC",
      "prioridad": "SI",
      "monto": 458200.50,
      "codigoSolicitud": "SOL-2026-00481",
      "ordenCompra": "4500891234",
      "eecc": "DOMINION PERU SOLUCIONES Y SERVICIOS S.A.C.",
      "eeccId": 12,
      "encargado": "JUAN CARLOS PEREZ GOMEZ",
      "numeroCarta": "OFICIO-MTC-2026-4412",
      "fechaRecepcion": "2026-02-15"
    }
  ],
  "pageNumber": 0,
  "pageSize": 15,
  "totalElements": 1,
  "totalPages": 1,
  "isFirst": true,
  "isLast": true
}
```

#### Respuesta de Error de Validación: `400 Bad Request`
```json
{
  "timestamp": "2026-10-19T16:15:00Z",
  "status": 400,
  "error": "Bad Request",
  "errorCode": "MSG-FIJ-651",
  "message": "Debe ingresar un código de ItemPlan Madre válido para consultar.",
  "path": "/api/v1/obras-publicas/itemplan-madre/observados"
}
```

#### Respuesta de Acceso Denegado: `403 Forbidden`
```json
{
  "timestamp": "2026-10-19T16:15:00Z",
  "status": 403,
  "error": "Forbidden",
  "errorCode": "MSG-FIJ-692",
  "message": "Acceso denegado: No cuenta con el permiso requerido para esta acción.",
  "path": "/api/v1/obras-publicas/itemplan-madre/observados"
}
```

---

## 4. DTOs y Modelos de Datos en Java 21

```java
package com.telefonica.fija.obraspublicas.dto;

import java.math.BigDecimal;
import java.time.LocalDate;

public record ItemplanMadreObsResumenDTO(
    String itemplanMadre,
    Integer cantidadHijos,
    String nombre,
    String proyecto,
    String subproyecto,
    String prioridad,
    BigDecimal monto,
    String codigoSolicitud,
    String ordenCompra,
    String eecc,
    Long eeccId,
    String encargado,
    String numeroCarta,
    LocalDate fechaRecepcion
) {}
```

```java
package com.telefonica.fija.obraspublicas.dto;

import java.util.List;

public record PageResponseDTO<T>(
    List<T> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean isFirst,
    boolean isLast
) {}
```

---

## 5. Modelo Relacional (DDL PostgreSQL Aurora)

El esquema implementa llaves foráneas, restricciones de integridad e índices B-Tree y GIN optimizados para la consulta de la bandeja:

```sql
-- Tabla Principal de ItemPlan Madre
CREATE TABLE IF NOT EXISTS itemplan_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    proyecto VARCHAR(50) NOT NULL DEFAULT 'OBRAS PUBLICAS',
    subproyecto_id BIGINT NOT NULL,
    prioridad VARCHAR(2) NOT NULL DEFAULT 'NO' CHECK (prioridad IN ('SI', 'NO')),
    monto NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    codigo_solicitud VARCHAR(50),
    orden_compra VARCHAR(50),
    eecc_id BIGINT NOT NULL,
    supervisor_tdp_id BIGINT,
    numero_carta VARCHAR(100),
    fecha_recepcion DATE NOT NULL,
    estado VARCHAR(30) NOT NULL DEFAULT 'REGISTRADO',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uq_itemplan_madre_codigo UNIQUE (itemplan_madre)
);

-- Tabla de Hijos Asociados a la Madre
CREATE TABLE IF NOT EXISTS planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    id_madre BIGINT NOT NULL REFERENCES itemplan_madre(id),
    nombre_plan VARCHAR(255) NOT NULL,
    eecc_id BIGINT NOT NULL,
    estado VARCHAR(30) NOT NULL,
    costo_mo NUMERIC(12,2) DEFAULT 0.00,
    costo_mat NUMERIC(12,2) DEFAULT 0.00,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Validación Técnica Bipartita (Frentes de Validación)
CREATE TABLE IF NOT EXISTS itemplan_vali_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL REFERENCES planobra(itemplan),
    itemplan_madre VARCHAR(20) NOT NULL,
    estado_di VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE', -- 'APROBAR', 'RECHAZAR', 'PENDIENTE'
    estado_ope VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE', -- 'APROBAR', 'RECHAZAR', 'PENDIENTE'
    subsanado BOOLEAN NOT NULL DEFAULT FALSE,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices B-Tree para Búsqueda y Filtros
CREATE INDEX IF NOT EXISTS idx_ipm_codigo ON itemplan_madre(itemplan_madre);
CREATE INDEX IF NOT EXISTS idx_ipm_eecc ON itemplan_madre(eecc_id);
CREATE INDEX IF NOT EXISTS idx_ipm_fecha_rec ON itemplan_madre(fecha_recepcion DESC);
CREATE INDEX IF NOT EXISTS idx_ivm_rechazos ON itemplan_vali_madre(itemplan_madre)
    WHERE estado_di = 'RECHAZAR' OR estado_ope = 'RECHAZAR';
```

---

## 6. Lógica de Consulta SQL y Regla de Negocio (RN-FIJ-015)

La consulta asegura que solo se retornen ItemPlan Madre con al menos un hijo en estado de rechazo no subsanado:

```sql
SELECT 
    m.itemplan_madre,
    COUNT(DISTINCT p.itemplan) AS cantidad_hijos,
    m.nombre,
    m.proyecto,
    sp.nombre_subproyecto AS subproyecto,
    m.prioridad,
    m.monto,
    m.codigo_solicitud,
    m.orden_compra,
    e.nombre_eecc AS eecc,
    m.eecc_id,
    u.nombre_completo AS encargado,
    m.numero_carta,
    m.fecha_recepcion
FROM itemplan_madre m
INNER JOIN subproyecto sp ON sp.id = m.subproyecto_id
INNER JOIN eecc e ON e.id = m.eecc_id
LEFT JOIN usuario u ON u.id = m.supervisor_tdp_id
LEFT JOIN planobra p ON p.id_madre = m.id
WHERE EXISTS (
    SELECT 1 
    FROM itemplan_vali_madre v 
    WHERE v.itemplan_madre = m.itemplan_madre 
      AND (v.estado_di = 'RECHAZAR' OR v.estado_ope = 'RECHAZAR')
      AND v.subsanado = FALSE
)
AND (:eeccId IS NULL OR m.eecc_id = :eeccId)
AND (:codigoMadre IS NULL OR m.itemplan_madre = :codigoMadre)
GROUP BY m.id, sp.nombre_subproyecto, e.nombre_eecc, u.nombre_completo
ORDER BY m.fecha_recepcion DESC;
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador (EECC o Gestor TDP)
    participant UI as Angular SPA (/banIMadreObs)
    participant GW as AWS API Gateway
    participant MS as Core ms-obras-publicas
    participant DB as Aurora PostgreSQL

    Usuario->>UI: Accede a la URL /banIMadreObs
    UI->>GW: GET /api/v1/obras-publicas/itemplan-madre/observados?page=0&size=15
    Note over UI,GW: Adjunta Cabecera Authorization: Bearer <JWT>
    GW->>GW: Validar firma criptográfica JWT y claims
    GW->>MS: Enruta petición con claims inyectados
    
    MS->>MS: Evaluar scope 'fija:observacion_itemplan_madre:read' y permiso DB 300
    alt Usuario Contrata (EECC)
        MS->>MS: Extraer claim custom:eecc_id para filtro mandatorio
    else Gestor TDP / Soporte
        MS->>MS: Consulta abierta multi-contrata
    end

    MS->>DB: Ejecutar consulta con EXISTS de rechazos en validación (RN-FIJ-015)
    DB-->>MS: Retorna Page<ItemplanMadreEntity> (dataset de 14 columnas)
    MS-->>GW: 200 OK con PageResponseDTO
    GW-->>UI: Payload JSON estructurado
    
    UI->>UI: Renderiza grilla con 14 columnas oficiales
    Note over UI: En Columna 1 pinta EXCLUSIVAMENTE flecha circular (RN-FIJ-016)

    opt Búsqueda puntual por código
        Usuario->>UI: Ingresa 'M-26-10-016' en txtItemplanMadre y pulsa btnConsultar
        UI->>UI: Validar sintaxis regex M-AA-MM-XXX
        alt Sintaxis Inválida
            UI-->>Usuario: Despliega alerta modal MSG-FIJ-651
        else Sintaxis Conforme
            UI->>GW: GET .../observados?itemplanMadre=M-26-10-016
            GW->>MS: Enrutar filtro
            MS->>DB: Consulta filtrada por itemplan_madre
            DB-->>MS: Resultado exacto
            MS-->>UI: 200 OK con registro filtrado
            UI->>UI: Actualiza grilla con el expediente localizado
        end
    end

    Usuario->>UI: Clic en ícono de flecha circular 'Ver hijo de Itemplan Madre'
    UI->>UI: Abre modal de inspección de hijos (#modalItemplanHijos - HU-FIJ-223)
```

---

## 8. Eventos Asíncronos y Trazabilidad (Apache Kafka)

Para cumplir con las normas de gobernanza CoE y auditoría de accesos a obras observadas, el microservicio emite un evento de trazabilidad al tópico corporativo de auditoría:

* **Tópico Kafka:** `telecom.fija.obraspublicas.trazabilidad.v1`
* **Key:** Código del ItemPlan Madre consultado o `ALL`
* **Payload JSON:**

```json
{
  "eventId": "c7a8b421-12df-4bc9-93e8-5421ad990011",
  "eventType": "com.telefonica.fija.obraspublicas.consulta_observados",
  "timestamp": "2026-10-19T16:15:30Z",
  "userId": "JPEREZG",
  "userRole": "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR",
  "eeccId": null,
  "filterApplied": {
    "itemplanMadre": "M-26-10-016",
    "page": 0,
    "size": 15
  },
  "recordsReturned": 1
}
```

---

## 9. Observabilidad, Métricas CoE y Health Checks

### 9.1 Endpoint de Salud (`/actuator/health`)
* Indicador de salud de base de datos relacional (`db.ping`).
* Estado de conexión con el broker Kafka (`kafka.ping`).
* Umbral de memoria JVM heap $\le 80\%$.

### 9.2 Métricas Micrometer / Prometheus
* `http.server.requests.seconds`: Tiempo de latencia por endpoint discriminado por status HTTP.
* `obras_publicas.observados.query.duration`: Latencia de la consulta de base de datos con percentiles $p50, p95, p99$.
* `obras_publicas.observados.access.count`: Conteo de accesos a la bandeja categorizado por rol (`GESTOR` vs `EECC`).

---

## 10. Quality Gates Técnicos

1. **Pruebas Unitarias:** Cobertura de código superior al 85% medida con JaCoCo en capas Controller, Service y Repository.
2. **Pruebas de Integración:** Uso de Testcontainers con PostgreSQL real para validar la consulta SQL con subconsultas `EXISTS`.
3. **Análisis Estático (SonarQube):** 0 vulnerabilidades de seguridad OWASP, 0 bugs bloqueantes, deuda técnica menor al 5%.
4. **Verificación de Invariante UI:** Test unitario en Angular verificando que la columna de acciones no contenga elementos con selector `btn-edit` o `fa-pencil`.
