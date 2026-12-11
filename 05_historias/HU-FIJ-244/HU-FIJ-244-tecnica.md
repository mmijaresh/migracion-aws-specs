---
id: HU-FIJ-244
title: "Especificación Técnica: Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-244 — Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece el diseño de arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional PostgreSQL, DTOs en Java 21 y diagramas de secuencia para el servicio de auditoría y trazabilidad de expedientes de Planta Interna (`/bandejaCotizacion`), correspondiente al Hito 9.2 de Planta Interna bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la consulta legacy alojada en `controllers/cf_plantaInterna/C_bandeja_cotizacion.php::getHistorialItemplan`, migrándola hacia un componente de consulta desacoplado (Query CQRS) en **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)** y frontend reactivo en **Angular 18+ (LTS)**.

El componente garantiza:
1. Una consulta de solo lectura de alto rendimiento (`< 150 ms` en $p95$) sobre réplicas de lectura de Amazon Aurora PostgreSQL.
2. Recuperación consolidada de dos dimensiones operativas en un único viaje de red (Single Round-Trip):
   * **`detalleIp`:** Tablero de fechas críticas del ciclo de vida del expediente (`fecha_creacion`, `fecha_inicio`, `fecha_prev_ejec`, `fecha_termino`, `fecha_pre_liquidacion`).
   * **`planObra`:** Bitácora histórica inmutable de eventos registrados en `fija.log_planobra`, ordenada cronológicamente de forma descendente.
3. Validación estricta de autorización basada en roles (RBAC) y atributos (ABAC): exigencia de scope OAuth2 `fija:cotizacion_pin:read` (Permiso DB ID 96) y aislamiento territorial por contrata (`RN-FIJ-017`) mediante el claim `custom:eecc_id`.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con enrutamiento de lectura hacia Aurora Read Replica.
* **Gestor de Identidad y OAuth2:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Observabilidad y Telemetría:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    trazabilidad:
      timeout-query-ms: 3000
      max-log-records: 200
      modulo-origen: "PLANTA_INTERNA"
spring:
  datasource:
    read-replica:
      jdbc-url: ${AURORA_READ_REPLICA_JDBC_URL}
      username: ${DB_USER}
      password: ${DB_PASSWORD}
      driver-class-name: org.postgresql.Driver
      hikari:
        maximum-pool-size: 30
        minimum-idle: 10
        idle-timeout: 300000
        connection-timeout: 10000
        pool-name: HikariPool-Trazabilidad-Read
  jpa:
    open-in-view: false
    properties:
      hibernate:
        default_batch_fetch_size: 50
        jdbc:
          batch_size: 50
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Réplica de lectura Aurora no disponible o latencia > 400 ms. (Severidad: Alta). | Conmutación automática temporal de consultas hacia nodo primario Aurora. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de AWS Cognito. (Severidad: Alta). | Reintento con backoff exponencial y uso de firmas en caché local. |
| `service.trazabilidad` | `TrazabilidadServiceHealthCheck` | `UP` | Tasa de errores HTTP 500 > 1% en ventana de 5 minutos. (Severidad: Media). | Alerta preventiva en CloudWatch y reinicio de pods ECS si persiste. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El endpoint de consulta implementa el patrón Query CQRS optimizado para lectura rápida:

$$\text{Angular 18} \xrightarrow{\text{GET /obras/\{itemplan\}/trazabilidad}} \text{API Gateway} \xrightarrow{\text{JWT + Scope fija:cotizacion_pin:read}} \text{TrazabilidadController}$$
$$\implies \text{TrazabilidadService} \xrightarrow{\text{Validar RN-FIJ-017 (eecc\_id)}} \text{Aurora Read Replica (Query Fechas + Query Log)}$$
$$\implies \text{DTO Consolidado} \xrightarrow{\text{Single Round-Trip JSON}} \text{Angular 18 (MatDialog 2 Tabs)}$$

### Premisas Técnicas y Respuestas HTTP Normalizadas
* `Autenticación`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización RBAC`: code--> `403`:message->`MSG-FIJ-722: Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN.`
* `Seguridad ABAC Contrata`: code--> `403`:message->`MSG-FIJ-721: Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada.`
* `No Encontrado`: code--> `404`:message->`MSG-GLO-004: El Itemplan especificado no existe o no se encuentra activo.`
* `Consulta Exitosa`: code--> `200`:message->`Consulta de trazabilidad ejecutada con éxito.`
* `Error de Parámetros`: code--> `400`:message->`Petición inválida: el formato del código Itemplan es incorrecto.`
* `Error Transaccional`: code--> `500`:message->`Error interno al consultar la trazabilidad del Itemplan en base de datos.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad` | `GET` | `fija:cotizacion_pin:read` | Retorna el tablero de 5 fechas operativas de Planta Interna y la bitácora transaccional inmutable del expediente. Aplica aislamiento de contrata (RN-FIJ-017). |

### Parámetros del Endpoint
* **Path Parameter:**
  * `itemplan` (String, Obligatorio): Código unívoco del plan de obra. Validación estricta por expresión regular: `^[0-9]{2}-[0-9]{10}$` (ej. `26-9913427334`).
* **Request Headers:**
  * `Authorization: Bearer {jwt_token}` (Obligatorio).
  * `Accept: application/json` (Obligatorio).
  * `X-Correlation-Id: {uuid}` (Opcional, inyectado por API Gateway).

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: Consulta Exitosa de Trazabilidad

```json
{
  "itemplan": "26-9913427334",
  "detalleIp": {
    "fechaCreacion": "2024-04-25",
    "fechaInicio": "2024-04-26",
    "fechaPrevEjec": "2024-05-26",
    "fechaTermino": null,
    "fechaPreLiquidacion": null
  },
  "planObra": [
    {
      "idLog": 108429,
      "accion": "CREACION",
      "usuario": "TDP_GESTOR_01",
      "fechaRegistro": "2026-08-17T10:25:00Z",
      "observaciones": "Alta formal en Registro Obra PIN"
    },
    {
      "idLog": 109155,
      "accion": "RECHAZO_COTIZACION",
      "usuario": "TDP_SUPERVISOR_02",
      "fechaRegistro": "2026-08-25T16:10:12Z",
      "observaciones": "Partidas de materiales exceden metrado de sala"
    }
  ]
}
```

### 6.2 Response 400 Bad Request: Formato de Itemplan Inválido

```json
{
  "codigo": "HTTP-400",
  "mensaje": "Petición inválida: el formato del código Itemplan es incorrecto.",
  "timestamp": "2026-11-09T17:10:00Z"
}
```

### 6.3 Response 401 Unauthorized: Sesión Expirada (`MSG-FIJ-691`)

```json
{
  "codigo": "MSG-FIJ-691",
  "mensaje": "Su sesión ha expirado, ingrese nuevamente al sistema.",
  "timestamp": "2026-11-09T17:10:00Z"
}
```

### 6.4 Response 403 Forbidden: Sin Permiso DB 96 (`MSG-FIJ-722`)

```json
{
  "codigo": "MSG-FIJ-722",
  "mensaje": "Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN.",
  "timestamp": "2026-11-09T17:10:00Z"
}
```

### 6.5 Response 403 Forbidden: Aislamiento Territorial de Contrata (`MSG-FIJ-721`)

```json
{
  "codigo": "MSG-FIJ-721",
  "mensaje": "Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada.",
  "timestamp": "2026-11-09T17:10:00Z"
}
```

### 6.6 Response 404 Not Found: Itemplan Inexistente (`MSG-GLO-004`)

```json
{
  "codigo": "MSG-GLO-004",
  "mensaje": "El Itemplan especificado no existe o no se encuentra activo.",
  "timestamp": "2026-11-09T17:10:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

* **Consumo de Solo Lectura:** La operación es una consulta pura que no altera el estado de ninguna entidad transaccional.
* **Optimización de Lectura:** Se conecta a la réplica de lectura Aurora Serverless v2 utilizando un índice B-tree compuesto sobre `(itemplan, fecha_registro DESC)` en la tabla `fija.log_planobra`.
* **Sin Publicación Kafka:** Por tratarse de una consulta informativa de pantalla, no genera eventos asíncronos en Kafka. Las métricas de acceso se transmiten a AWS CloudWatch Logs y Métricas.

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL)

```sql
-- Esquema: fija
-- Tabla de Cabecera de Plan de Obra (Fechas de Planta Interna)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INTEGER NOT NULL,
    id_central INTEGER NOT NULL,
    id_zonal INTEGER NOT NULL,
    id_empresa_colaboradora INTEGER NOT NULL,
    id_estado_plan INTEGER NOT NULL DEFAULT 1,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_inicio DATE NOT NULL,
    fecha_prev_ejec DATE NOT NULL,
    fecha_termino DATE,
    fecha_pre_liquidacion DATE,
    flg_activo BOOLEAN DEFAULT TRUE,
    usuario_registro VARCHAR(50) NOT NULL,
    CONSTRAINT fk_planobra_eecc FOREIGN KEY (id_empresa_colaboradora)
        REFERENCES fija.empresa_colaboradora (id_empresa_colaboradora)
);

-- Tabla de Bitácora Histórica de Eventos de Plan de Obra
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL,
    id_estado_origen INTEGER,
    id_estado_destino INTEGER,
    accion VARCHAR(100) NOT NULL,
    usuario_accion VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    observaciones TEXT,
    monto_total NUMERIC(14, 2),
    codigo_solicitud_oc VARCHAR(30),
    CONSTRAINT fk_log_planobra_itemplan FOREIGN KEY (itemplan)
        REFERENCES fija.planobra (itemplan)
);

-- Índice optimizado para consulta cronológica de trazabilidad
CREATE INDEX IF NOT EXISTS idx_log_planobra_itemplan_fecha
    ON fija.log_planobra (itemplan, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E (Sequence Diagram Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador EECC / Gestor TDP
    participant UI as Angular 18 (mdlAuditoriaTrazabilidad)
    participant Sec as Spring Security (OAuth2 / ABAC)
    participant Ctrl as TrazabilidadController
    participant Svc as TrazabilidadService
    participant DB as Aurora PostgreSQL (Read Replica)

    Usuario->>UI: Clic en ícono de lupa en columna "VER LOG"
    UI->>UI: Abre modal y despliega spinner (spnCargaTrazabilidad)
    UI->>Ctrl: GET /api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad
    
    Ctrl->>Sec: Validar JWT Bearer y Scope fija:cotizacion_pin:read
    alt Token ausente o caducado
        Sec-->>Ctrl: 401 Unauthorized
        Ctrl-->>UI: MSG-FIJ-691 (Sesión expirada)
        UI-->>Usuario: Muestra alerta y redirige a login
    else Perfil sin Permiso DB 96
        Sec-->>Ctrl: 403 Forbidden
        Ctrl-->>UI: MSG-FIJ-722 (Acceso denegado)
        UI-->>Usuario: Muestra alerta de permisos insuficientes
    else Autorización Conforme
        Sec-->>Ctrl: Token válido con claims (custom:eecc_id)
        Ctrl->>Svc: obtenerTrazabilidad(itemplan, userClaims)
        
        Svc->>DB: SELECT id_empresa_colaboradora, fecha_creacion, fecha_inicio, fecha_prev_ejec, fecha_termino, fecha_pre_liquidacion FROM fija.planobra WHERE itemplan = ?
        alt Itemplan no existe
            DB-->>Svc: Resultado vacío (0 filas)
            Svc-->>Ctrl: 404 Not Found (MSG-GLO-004)
            Ctrl-->>UI: Itemplan no encontrado
            UI-->>Usuario: Alerta de expediente no registrado
        else Itemplan localizado
            DB-->>Svc: Retorna datos de fechas y contrata
            
            alt Usuario EECC y obra de otra contrata (RN-FIJ-017)
                Svc-->>Ctrl: 403 Forbidden (MSG-FIJ-721)
                Ctrl-->>UI: Bloqueo por aislamiento territorial
                UI-->>Usuario: Alerta de acceso denegado a obra ajena
            else Contrata autorizada o Gestor TDP
                Svc->>DB: SELECT id_log, accion, usuario_accion, fecha_registro, observaciones FROM fija.log_planobra WHERE itemplan = ? ORDER BY fecha_registro DESC LIMIT 200
                DB-->>Svc: Retorna colección de eventos de bitácora
                
                Svc->>Svc: Mapear a TrazabilidadResponseDTO (detalleIp, planObra)
                Svc-->>Ctrl: DTO consolidado
                Ctrl-->>UI: HTTP 200 OK con JSON de trazabilidad
                UI->>UI: Oculta spinner y renderiza Tab 1 "DETALLE IP" y Tab 2 "PLAN DE OBRA"
                UI-->>Usuario: Despliega modal interactivo listo para auditoría
            end
        end
    end

    Usuario->>UI: Clic en botón "x" (btnCerrarModalAuditoria)
    UI->>UI: Cierra modal y restituye foco a grilla principal
    UI-->>Usuario: Grilla intacta con filtros y paginación preservados
```

---

## 10. DTOs y Contratos de Código Spring Boot (Java 21)

```java
package com.telecom.fija.plantainterna.dto;

import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.List;

/**
 * DTO Raíz de Respuesta para el Modal de Trazabilidad y Auditoría de Itemplan.
 */
public record TrazabilidadResponseDTO(
    String itemplan,
    DetalleIpDTO detalleIp,
    List<LogPlanObraItemDTO> planObra
) {}

/**
 * DTO con el Tablero de Fechas Críticas de Planta Interna (Tab 1: DETALLE IP).
 */
public record DetalleIpDTO(
    LocalDate fechaCreacion,
    LocalDate fechaInicio,
    LocalDate fechaPrevEjec,
    LocalDate fechaTermino,
    LocalDate fechaPreLiquidacion
) {}

/**
 * DTO con un Registro Individual de Bitácora Transaccional (Tab 2: PLAN DE OBRA).
 */
public record LogPlanObraItemDTO(
    Long idLog,
    String accion,
    String usuario,
    OffsetDateTime fechaRegistro,
    String observaciones
) {}
```

### Implementación del Servicio de Consulta con Read-Only Transaction

```java
package com.telecom.fija.plantainterna.service;

import com.telecom.fija.plantainterna.dto.*;
import com.telecom.fija.plantainterna.exception.*;
import com.telecom.fija.plantainterna.repository.*;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;

@Service
public class TrazabilidadServiceImpl implements TrazabilidadService {

    private final PlanObraRepository planObraRepository;
    private final LogPlanObraRepository logPlanObraRepository;

    public TrazabilidadServiceImpl(PlanObraRepository planObraRepository,
                                   LogPlanObraRepository logPlanObraRepository) {
        this.planObraRepository = planObraRepository;
        this.logPlanObraRepository = logPlanObraRepository;
    }

    @Override
    @Transactional(readOnly = true)
    public TrazabilidadResponseDTO obtenerTrazabilidad(String itemplan, SecurityUserContext context) {
        var plan = planObraRepository.findByItemplan(itemplan)
            .orElseThrow(() -> new EntityNotFoundException("MSG-GLO-004"));

        // Validación ABAC de aislamiento territorial de contrata (RN-FIJ-017)
        if (context.isEecc() && !plan.getIdEmpresaColaboradora().equals(context.getEeccId())) {
            throw new AccessDeniedSecurityException("MSG-FIJ-721");
        }

        var detalleIp = new DetalleIpDTO(
            plan.getFechaCreacion() != null ? plan.getFechaCreacion().toLocalDate() : null,
            plan.getFechaInicio(),
            plan.getFechaPrevEjec(),
            plan.getFechaTermino(),
            plan.getFechaPreLiquidacion()
        );

        List<LogPlanObraItemDTO> bitacora = logPlanObraRepository
            .findByItemplanOrderByFechaRegistroDesc(itemplan)
            .stream()
            .map(log -> new LogPlanObraItemDTO(
                log.getIdLog(),
                log.getAccion(),
                log.getUsuarioAccion(),
                log.getFechaRegistro(),
                log.getObservaciones()
            ))
            .toList();

        return new TrazabilidadResponseDTO(itemplan, detalleIp, bitacora);
    }
}
```

---

## 11. Quality Gates Técnicos y Lineamientos CoE

### 11.1 Criterios de Aceptación Técnicos (DoR / DoD)
* **SLA de Rendimiento:** Latencia de consulta backend $< 150\text{ ms}$ en $p95$ sobre réplicas de lectura de Amazon Aurora PostgreSQL.
* **Concurrencia:** Soporte probado de hasta 150 consultas concurrentes simultáneas sin degradación de tiempo de respuesta ni saturación de conexiones HikariCP.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en Spring Boot (`MockMvc`, `Testcontainers PostgreSQL`) y Angular (`Jasmine` / `Karma`).
* **Seguridad Estricta:** Verificación mandatoria de scope `fija:cotizacion_pin:read` y aislamiento ABAC `RN-FIJ-017` contra el claim `custom:eecc_id` del token JWT.
* **DoR Técnico:** Especificación técnica completa, DDL relacional con índices adecuados, DTOs Java 21 documentados, contratos OpenAPI 3.0 definidos.
* **DoD Técnico:** Cobertura de tests validada, pipeline DevSecOps en verde, escaneo SonarQube con 0 vulnerabilidades (Quality Gate Passed), documentación técnica versionada bajo Docs-as-Code.

### 11.2 Alineación con Lineamientos CoE y Arquitectura Empresarial
* **Gobierno de APIs (`Gobierno API.md`):** Endpoint REST bajo estándares corporativos, uso de método `GET` idempotente para operaciones de lectura, serialización DTO camelCase, manejo de errores normalizado según RFC 7807 (`ProblemDetail`).
* **Seguridad y Control de Acceso (`CoE Seguridad.md`):** Autenticación mediante tokens JWT OAuth2 emitidos por AWS Cognito, segregación estricta de perfiles y aislamiento territorial por contrata con `@PreAuthorize`.
* **Observabilidad (`CoE Observabilidad.md`):** Trazabilidad distribuida con OpenTelemetry, inyección de encabezado `X-Correlation-Id` en logs JSON estructurados y métricas de latencia de consulta en AWS CloudWatch.
* **DevSecOps (`Lineamiento DevSecOps.md`):** Despliegue automatizado en AWS ECS Fargate mediante contenedor inmutable Docker, escaneo continuo de dependencias y vulnerabilidades Trivy en CI/CD.
