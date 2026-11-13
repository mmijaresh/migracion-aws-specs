---
id: HU-MAS-040
title: "Especificación Técnica: Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-040 -- Especificación Técnica: Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/devolverObraQuiebreCapex`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar la devolución dictaminada (rollback operativo y financiero) de una obra de inversión **CAPEX** retenida en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer), resolviendo condiciones de orfandad y desincronización de solicitudes:

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` para evitar modificaciones concurrentes o colisiones con procesos automáticos de certificación.
2. **Cancelación Sincronizada de Solicitudes:** Actualiza a estado `CANCELADO` (`estado = 3`, `"CANCELADO DESDE QUIEBRE"`) la solicitud de compra activa vinculada al quiebre y cualquier solicitud complementaria o concurrente (ej. cancelación mutua entre solicitudes de certificación y de edición de OC) conforme a `RN-MAS-008` y `RN-MAS-028`.
3. **Auditoría Inmutable:** Registra el dictamen de devolución en `tb_log_devoluciones_obra`, almacenando el Itemplan, código de solicitud, estados origen/destino, comentario del analista y timestamp con timezone (`RN-GLO-001`).
4. **Retorno de Ciclo de Vida y Limpieza:** Actualiza `planobra` retrotrayendo `id_estado_plan` desde `22` (`EN CERTIFICACIÓN`) hacia `9` (`PRE-LIQUIDADO`) y restableciendo la marca de quiebre (`flg_presupuesto_oc = NULL`), reintegrando la obra al flujo de pre-liquidación técnica (`RN-MAS-005`, `RN-MAS-024`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlDevolucionObra)"] -->|POST /api/v1/.../rollback-preliquidado| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. UPDATE orden_compra_solicitud (estado=3)| UpdateSol["Cancelar Solicitud Activa y Hermana (RN-MAS-008)"]
        UpdateSol -->|3. INSERT tb_log_devoluciones_obra| InsertLog["Bitácora Inmutable de Auditoría (RN-GLO-001)"]
        InsertLog -->|4. UPDATE planobra (id_estado_plan=9, flg_presupuesto=NULL)| UpdatePlan["Retorno a PRE-LIQUIDADO (RN-MAS-005, RN-MAS-024)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|RollbackObraResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms Modal | Diálogo modal con validación reactiva de comentario y bloqueo de doble submit. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarative. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista (`LockModeType.PESSIMISTIC_WRITE`) y mutaciones atómicas en una única conexión Writer. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de `sub`/`preferred_username` y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`tb_log_devoluciones_obra`) | Registro inmutable de trazabilidad conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:rollback`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil exclusivo para dictaminar la devolución y cancelación de compromisos presupuestales en quiebre.
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: c3b9187a-8f92-4f33-8a9d-b4b1a7f0e341
  Content-Type: application/json
  Accept: application/json
  ```

### 2.2 Mitigación de Antipatrones de Seguridad Legacy
En el sistema legacy, el endpoint era invocado sin validación de roles en backend y dependía de variables de sesión (`id_usuario`) no criptográficamente verificadas. En la arquitectura To-Be:
1. La identidad del operador se extrae estrictamente del claim `preferred_username` o `sub` del token JWT verificado en Amazon API Gateway.
2. Si el token carece del scope `mas_despliegue:quiebres_capex:rollback`, el microservicio responde de forma inmediata con `HTTP 403 Forbidden`.
3. Todo intento no autorizado se registra en CloudWatch Logs con nivel `WARN` y etiqueta de auditoría de seguridad.

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Rollback de Quiebres CAPEX
  version: 1.0.0
  description: Endpoint transaccional para ejecutar la devolución de obras en quiebre al estado PRE-LIQUIDADO y cancelar solicitudes vinculadas.
paths:
  /api/v1/mas-despliegue/capex/quiebres/rollback-preliquidado:
    post:
      summary: Devolución y rollback transaccional de obra a pre-liquidado
      operationId: devolverObraQuiebreCapex
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_capex:rollback
      parameters:
        - name: X-Correlation-Id
          in: header
          required: true
          schema:
            type: string
            format: uuid
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RollbackObraRequest'
      responses:
        '200':
          description: Devolución ejecutada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RollbackObraResponse'
        '400':
          description: Datos de entrada inválidos (comentario vacío o menor a 10 caracteres)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Token inválido o permisos insuficientes
        '404':
          description: Obra o solicitud no encontrada
        '409':
          description: Conflicto de concurrencia o estado no permitido
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    RollbackObraRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
        - comentario
      properties:
        codigoSolicitud:
          type: string
          example: "2026-04-00998"
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0008877665"
        comentario:
          type: string
          minLength: 10
          maxLength: 512
          example: "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC"
    RollbackObraResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-04-00998"
        itemplan:
          type: string
          example: "26-0008877665"
        nuevoEstadoPlan:
          type: string
          example: "PRE-LIQUIDADO"
        idEstadoPlan:
          type: integer
          example: 9
        solicitudesCanceladas:
          type: array
          items:
            type: string
          example: ["2026-04-00998", "2026-04-00997"]
        timestamp:
          type: string
          format: date-time
        mensaje:
          type: string
          example: "La obra 26-0008877665 fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."
    ErrorResponse:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        status:
          type: integer
          example: 400
        error:
          type: string
          example: "Bad Request"
        code:
          type: string
          example: "MSG-MAS-QBR-007"
        message:
          type: string
          example: "Debe Ingresar un comentario!"
        correlationId:
          type: string
```

### 3.2 DTOs de Backend (Java 21 Records)

```java
package com.telefonica.masdespliegue.adapter.in.web.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import java.time.Instant;
import java.util.List;

public final class RollbackObraDto {

    private RollbackObraDto() {}

    @Schema(description = "Solicitud de rollback y devolución de obra en quiebre")
    public record Request(
        @NotBlank(message = "MSG-MAS-QBR-008")
        @Schema(description = "Código de la solicitud en quiebre", example = "2026-04-00998")
        String codigoSolicitud,

        @NotBlank(message = "MSG-MAS-QBR-008")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido")
        @Schema(description = "Identificador único de la obra", example = "26-0008877665")
        String itemplan,

        @NotBlank(message = "MSG-MAS-QBR-007")
        @Size(min = 10, max = 512, message = "La justificación debe contener entre 10 y 512 caracteres")
        @Schema(description = "Justificación técnica obligatoria del dictamen de devolución", example = "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC")
        String comentario
    ) {}

    @Schema(description = "Respuesta de confirmación de rollback transaccional")
    public record Response(
        String codigoSolicitud,
        String itemplan,
        String nuevoEstadoPlan,
        Integer idEstadoPlan,
        List<String> solicitudesCanceladas,
        Instant timestamp,
        String mensaje
    ) {}
}
```

---

## 4. Lógica de Dominio y Transaccionalidad ACID en Aurora PostgreSQL

### 4.1 Servicio Transaccional de Dominio (Spring Boot 3 / Java 21)

```java
package com.telefonica.masdespliegue.application.service;

import com.telefonica.masdespliegue.adapter.in.web.dto.RollbackObraDto;
import com.telefonica.masdespliegue.domain.exception.BusinessRuleException;
import com.telefonica.masdespliegue.domain.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.domain.port.out.OrdenCompraSolicitudRepositoryPort;
import com.telefonica.masdespliegue.domain.port.out.PlanObraRepositoryPort;
import com.telefonica.masdespliegue.domain.port.out.LogDevolucionRepositoryPort;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class RollbackQuiebreCapexService {

    private static final int ESTADO_PLAN_PRE_LIQUIDADO = 9;
    private static final int ESTADO_PLAN_EN_CERTIFICACION = 22;
    private static final int ESTADO_SOLICITUD_CANCELADO = 3;
    private static final String MOTIVO_CANCELACION = "CANCELADO DESDE QUIEBRE";

    private final PlanObraRepositoryPort planObraPort;
    private final OrdenCompraSolicitudRepositoryPort solicitudPort;
    private final LogDevolucionRepositoryPort logDevolucionPort;

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public RollbackObraDto.Response ejecutarRollback(RollbackObraDto.Request request, String usuarioAuditoria) {
        log.info("Iniciando rollback transaccional para Itemplan: {} y Solicitud: {} por usuario: {}",
                request.itemplan(), request.codigoSolicitud(), usuarioAuditoria);

        // 1. Bloqueo Pesimista del Itemplan para evitar colisiones concurrentes
        var planObra = planObraPort.findByItemplanForUpdate(request.itemplan())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBR-008", "No se encontró la obra: " + request.itemplan()));

        // Validación de coherencia de estado
        if (planObra.getIdEstadoPlan() != ESTADO_PLAN_EN_CERTIFICACION && planObra.getFlgPresupuestoOc() == null) {
            throw new BusinessRuleException("RN-MAS-028", "La obra no se encuentra en estado de quiebre o no es elegible para rollback");
        }

        // 2. Localizar y cancelar solicitudes activas (activa + hermana complementaria)
        List<String> codigosCancelados = new ArrayList<>();
        var solicitudesActivas = solicitudPort.findActiveByItemplan(request.itemplan());

        for (var sol : solicitudesActivas) {
            sol.setEstado(ESTADO_SOLICITUD_CANCELADO);
            sol.setDescripcionCancelacion(MOTIVO_CANCELACION);
            sol.setFechaCancelacion(Instant.now());
            sol.setUsuarioCancelacion(usuarioAuditoria);
            solicitudPort.save(sol);
            codigosCancelados.add(sol.getCodigoSolicitud());
            log.info("Solicitud vinculada cancelada transaccionalmente: {}", sol.getCodigoSolicitud());
        }

        // 3. Registrar auditoría inmutable de devolución
        logDevolucionPort.registrarDevolucion(
                request.itemplan(),
                request.codigoSolicitud(),
                planObra.getIdEstadoPlan(),
                ESTADO_PLAN_PRE_LIQUIDADO,
                request.comentario(),
                usuarioAuditoria,
                Instant.now()
        );

        // 4. Retrotraer ciclo de vida a PRE-LIQUIDADO y limpiar marca de quiebre
        planObra.setIdEstadoPlan(ESTADO_PLAN_PRE_LIQUIDADO);
        planObra.setFlgPresupuestoOc(null);
        planObra.setFechaModificacion(Instant.now());
        planObra.setUsuarioModificacion(usuarioAuditoria);
        planObraPort.save(planObra);

        log.info("Rollback completado exitosamente para Itemplan: {}. Obra retrotraída a PRE-LIQUIDADO.", request.itemplan());

        return new RollbackObraDto.Response(
                request.codigoSolicitud(),
                request.itemplan(),
                "PRE-LIQUIDADO",
                ESTADO_PLAN_PRE_LIQUIDADO,
                codigosCancelados,
                Instant.now(),
                "La obra " + request.itemplan() + " fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."
        );
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Transaccionalidad de Rollback y Bitácora Inmutable de Devolución
-- =============================================================================

-- Tabla de Bitácora de Devoluciones de Obras
CREATE TABLE IF NOT EXISTS obras_mas_despliegue.tb_log_devoluciones_obra (
    id_log_devolucion      BIGSERIAL PRIMARY KEY,
    itemplan               VARCHAR(13) NOT NULL,
    codigo_solicitud       VARCHAR(30) NOT NULL,
    id_estado_origen       INTEGER NOT NULL,
    id_estado_destino      INTEGER NOT NULL DEFAULT 9,
    comentario_justificacion VARCHAR(512) NOT NULL,
    usuario_registro       VARCHAR(64) NOT NULL,
    fecha_registro         TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_log_devolucion_planobra FOREIGN KEY (itemplan)
        REFERENCES obras_mas_despliegue.planobra (itemplan) ON DELETE RESTRICT
);

-- Índices de consulta y auditoría
CREATE INDEX IF NOT EXISTS idx_log_devolucion_itemplan 
    ON obras_mas_despliegue.tb_log_devoluciones_obra (itemplan);

CREATE INDEX IF NOT EXISTS idx_log_devolucion_solicitud 
    ON obras_mas_despliegue.tb_log_devoluciones_obra (codigo_solicitud);

CREATE INDEX IF NOT EXISTS idx_log_devolucion_fecha 
    ON obras_mas_despliegue.tb_log_devoluciones_obra (fecha_registro DESC);

COMMENT ON TABLE obras_mas_despliegue.tb_log_devoluciones_obra IS 
'Bitácora inmutable de dictámenes de devolución de obras desde quiebres hacia pre-liquidación (RN-GLO-001)';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Finanzas as "Analista Finanzas Quiebres"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Finanzas->>UI: "1. Clic en 'Devolver Obra' (mdlDevolucionObra)"
    UI-->>Finanzas: "2. Muestra modal solicitando justificación (txtComentarioDevolucion)"
    Finanzas->>UI: "3. Ingresa comentario y pulsa 'Confirmar Devolución'"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/rollback-preliquidado (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:rollback'"
    Gateway->>MS: "6. Reenvía petición con Claims de Usuario"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE"
    MS->>DB: "8. UPDATE orden_compra_solicitud SET estado = 3 (Activa y Hermana)"
    MS->>DB: "9. INSERT INTO tb_log_devoluciones_obra (auditoría inmutable)"
    MS->>DB: "10. UPDATE planobra SET id_estado_plan = 9, flg_presupuesto_oc = NULL"
    DB-->>MS: "11. Transacción confirmada (COMMIT)"
    deactivate MS

    MS-->>Gateway: "12. HTTP 200 OK (RollbackObraResponse)"
    Gateway-->>UI: "13. HTTP 200 OK"
    UI-->>Finanzas: "14. Cierra modal y emite toast MSG-MAS-SUC-040"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebre_rollback_total{status="success|failure"}`: Contador acumulativo de operaciones de devolución ejecutadas.
* `mas_despliegue_quiebre_rollback_duration_seconds`: Histograma de tiempo de ejecución de la transacción ACID (p95 < 350ms).
* `mas_despliegue_quiebre_solicitudes_canceladas_total`: Contador de solicitudes hermanas y activas canceladas concurrentemente.

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:00:00.124Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.RollbackQuiebreCapexService",
  "correlationId": "c3b9187a-8f92-4f33-8a9d-b4b1a7f0e341",
  "userId": "FIN_OPERATOR_01",
  "itemplan": "26-0008877665",
  "codigoSolicitud": "2026-04-00998",
  "solicitudesCanceladas": ["2026-04-00998", "2026-04-00997"],
  "idEstadoPlanOrigen": 22,
  "idEstadoPlanDestino": 9,
  "message": "Rollback completado exitosamente para Itemplan: 26-0008877665. Obra retrotraída a PRE-LIQUIDADO."
}
```

---

## 8. Estrategia de Resiliencia y Control de Concurrencia

1. **Bloqueo Pesimista (Pessimistic Write Lock):** Mediante `SELECT ... FOR UPDATE` en `planobra`, se evita que dos analistas o un proceso batch intenten procesar la misma obra simultáneamente.
2. **Idempotencia de Estado:** Si la obra ya se encuentra en estado `9` (`PRE-LIQUIDADO`) o no registra bandera de quiebre, el servicio aborta limpiamente lanzando excepción controlada con código HTTP `409 Conflict`.
3. **Timeout Transaccional:** Se fija un timeout estricto de 5 segundos (`@Transactional(timeout = 5)`) para prevenir bloqueos prolongados en Aurora Writer ante contención de recursos.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Los datos en reposo en Aurora PostgreSQL están cifrados con **AWS KMS** (clave administrada por el cliente CMK).
2. **Gestión de Secretos:**
   - Cero credenciales embebidas en el repositorio. Toda conexión y credencial se gestiona mediante **AWS Secrets Manager** con rotación automática cada 30 días.
3. **Pipelines CI/CD:**
   - Análisis estático de código con SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Escaneo de dependencias mediante Snyk y verificación de contenedor con AWS ECR Image Scanning.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-040.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-040/HU-MAS-040.md)
  - Especificación funcional: [`HU-MAS-040-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-040/HU-MAS-040-funcional.md)
  - Visor funcional HTML: [`HU-MAS-040-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-040/HU-MAS-040-funcional.html)
  - Visor técnico HTML: [`HU-MAS-040-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-040/HU-MAS-040-tecnica.html)

