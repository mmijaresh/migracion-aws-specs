---
id: HU-MAS-041
title: "Especificación Técnica: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-041 -- Especificación Técnica: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/cancelarSolicitudQuiebre`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar la anulación y desvinculación administrativa de una solicitud de **Orden de Compra CAPEX** retenida en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Bloqueo Pesimista de la Solicitud y Obra:** Ejecuta consultas con `FOR UPDATE` para garantizar exclusión mutua frente a llamadas concurrentes.
2. **Cancelación Atómica de la Solicitud:** Actualiza la solicitud a estado `CANCELADO` (`estado = 3`), registrando el motivo de anulación, timestamp con timezone y usuario ejecutor (`RN-MAS-028`).
3. **Limpieza de Marca de Quiebre en la Obra:** Actualiza `planobra` estableciendo `flg_presupuesto_oc = NULL` (`RN-MAS-024`), removiendo la obra de la bandeja de excepciones.
4. **Preservación del Ciclo de Vida del Itemplan:** No altera el campo `id_estado_plan`, salvaguardando la integridad de fase de la obra (`RN-GLO-001`).
5. **Auditoría Inmutable:** Inserta un registro en `log_tramas_orden_compra` con tipo de evento `'LIBERADO POR CANCELAR SOLICITUD'` para trazabilidad regulatoria y de control interno.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlConfirmarCancelacionSolicitud)"] -->|POST /api/v1/.../cancelar-solicitud| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope Supervisor| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en orden_compra_solicitud & planobra"]
        Lock -->|2. UPDATE orden_compra_solicitud (estado=3)| UpdateSol["Transición a CANCELADO (RN-MAS-028)"]
        UpdateSol -->|3. UPDATE planobra (flg_presupuesto_oc=NULL)| UpdatePlan["Limpieza de Quiebre (RN-MAS-024)"]
        UpdatePlan -->|4. INSERT log_tramas_orden_compra| InsertLog["Traza Inmutable de Auditoría (RN-GLO-001)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|CancelarSolicitudQuiebreResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Confirmation Dialog Component | Diálogo modal focalizado con directiva de seguridad y control de estados reactivos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio reactivo / virtual threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista y actualización atómica en nodo Writer de alta disponibilidad. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, evaluación ABAC de atributos y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_tramas_orden_compra`) | Registro inmutable de eventos conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:cancelar_solicitud`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil con privilegios de supervisión financiera.
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:nivel_atribucion == "SUPERVISOR"`
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: e4a7192b-7f12-4d22-9a8c-a3b2c1f0d552
  Content-Type: application/json
  Accept: application/json
  ```

### 2.2 Mitigación de Antipatrones de Seguridad Legacy
En el sistema legacy, la falta de gobierno en permisos permitió cancelaciones erróneas por operadores no calificados. En To-Be:
1. Se aplica autorización basada en método con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:cancelar_solicitud') and hasRole('ADMIN_FINANCIERO_QUIEBRES')")`.
2. Las peticiones no autorizadas son interceptadas con `HTTP 403 Forbidden` (`MSG-MAS-QBR-009`).
3. Todo intento es registrado con nivel `WARN` en CloudWatch Logs para auditoría de seguridad.

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Cancelación de Solicitud en Quiebre CAPEX
  version: 1.0.0
  description: Endpoint transaccional para anular unitariamente una solicitud de compra en quiebre y desvincular la obra de la contingencia.
paths:
  /api/v1/mas-despliegue/capex/quiebres/cancelar-solicitud:
    post:
      summary: Cancelación unitaria y desvinculación de solicitud en quiebre
      operationId: cancelarSolicitudQuiebre
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_capex:cancelar_solicitud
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
              $ref: '#/components/schemas/CancelarSolicitudQuiebreRequest'
      responses:
        '200':
          description: Solicitud cancelada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CancelarSolicitudQuiebreResponse'
        '400':
          description: Petición mal formada o parámetros inválidos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Privilegios de supervisión insuficientes (MSG-MAS-QBR-009)
        '404':
          description: Solicitud u obra no encontrada (MSG-MAS-QBR-008)
        '409':
          description: Conflicto de estado (solicitud no está en quiebre o ya fue procesada)
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    CancelarSolicitudQuiebreRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
      properties:
        codigoSolicitud:
          type: string
          example: "2026-05-00112"
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0008877665"
        motivoCancelacion:
          type: string
          maxLength: 250
          example: "Duplicidad operativa por sustitución de PEP en adenda comercial"
    CancelarSolicitudQuiebreResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-05-00112"
        itemplan:
          type: string
          example: "26-0008877665"
        estadoSolicitud:
          type: string
          example: "CANCELADO"
        idEstadoSolicitud:
          type: integer
          example: 3
        flgPresupuestoOcLimpio:
          type: boolean
          example: true
        timestamp:
          type: string
          format: date-time
        mensaje:
          type: string
          example: "La solicitud 2026-05-00112 ha sido cancelada exitosamente y la obra 26-0008877665 fue liberada de la contingencia."
    ErrorResponse:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        status:
          type: integer
          example: 403
        error:
          type: string
          example: "Forbidden"
        code:
          type: string
          example: "MSG-MAS-QBR-009"
        message:
          type: string
          example: "Acción no autorizada: requiere privilegios de supervisión financiera."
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

public final class CancelarSolicitudQuiebreDto {

    private CancelarSolicitudQuiebreDto() {}

    @Schema(description = "Solicitud de baja administrativa para solicitud en quiebre")
    public record Request(
        @NotBlank(message = "MSG-MAS-QBR-008")
        @Schema(description = "Código de la solicitud en quiebre", example = "2026-05-00112")
        String codigoSolicitud,

        @NotBlank(message = "MSG-MAS-QBR-008")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido")
        @Schema(description = "Identificador único de la obra", example = "26-0008877665")
        String itemplan,

        @Size(max = 250, message = "El motivo de cancelación no debe exceder los 250 caracteres")
        @Schema(description = "Justificación o referencia administrativa opcional", example = "Duplicidad operativa por sustitución de PEP en adenda comercial")
        String motivoCancelacion
    ) {}

    @Schema(description = "Respuesta de confirmación de cancelación unitaria")
    public record Response(
        String codigoSolicitud,
        String itemplan,
        String estadoSolicitud,
        Integer idEstadoSolicitud,
        Boolean flgPresupuestoOcLimpio,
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

import com.telefonica.masdespliegue.adapter.in.web.dto.CancelarSolicitudQuiebreDto;
import com.telefonica.masdespliegue.domain.exception.BusinessRuleException;
import com.telefonica.masdespliegue.domain.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.domain.port.out.LogTramasOrdenCompraRepositoryPort;
import com.telefonica.masdespliegue.domain.port.out.OrdenCompraSolicitudRepositoryPort;
import com.telefonica.masdespliegue.domain.port.out.PlanObraRepositoryPort;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class CancelarSolicitudQuiebreService {

    private static final int ESTADO_SOLICITUD_CANCELADO = 3;
    private static final String TIPO_TRAMA_AUDITORIA = "LIBERADO POR CANCELAR SOLICITUD";
    private static final String MOTIVO_DEFAULT = "CANCELADO DESDE BANDEJA DE QUIEBRES";

    private final OrdenCompraSolicitudRepositoryPort solicitudPort;
    private final PlanObraRepositoryPort planObraPort;
    private final LogTramasOrdenCompraRepositoryPort logTramasPort;

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public CancelarSolicitudQuiebreDto.Response ejecutarCancelacion(CancelarSolicitudQuiebreDto.Request request, String usuarioAuditoria) {
        log.info("Iniciando cancelación unitaria para Solicitud: {} e Itemplan: {} por supervisor: {}",
                request.codigoSolicitud(), request.itemplan(), usuarioAuditoria);

        // 1. Bloqueo pesimista y verificación de la solicitud
        var solicitud = solicitudPort.findByCodigoForUpdate(request.codigoSolicitud())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBR-008", "No se encontró la solicitud: " + request.codigoSolicitud()));

        if (solicitud.getEstado() == ESTADO_SOLICITUD_CANCELADO) {
            throw new BusinessRuleException("RN-MAS-028", "La solicitud ya se encuentra en estado CANCELADO");
        }

        // 2. Bloqueo pesimista de la obra asociada
        var planObra = planObraPort.findByItemplanForUpdate(request.itemplan())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBR-008", "No se encontró la obra: " + request.itemplan()));

        // 3. Transicionar la solicitud a estado CANCELADO
        String motivo = (request.motivoCancelacion() != null && !request.motivoCancelacion().isBlank())
                ? request.motivoCancelacion() : MOTIVO_DEFAULT;

        solicitud.setEstado(ESTADO_SOLICITUD_CANCELADO);
        solicitud.setDescripcionCancelacion(motivo);
        solicitud.setFechaCancelacion(Instant.now());
        solicitud.setUsuarioCancelacion(usuarioAuditoria);
        solicitudPort.save(solicitud);

        // 4. Limpiar bandera de quiebre en la obra (preservando id_estado_plan intacto)
        planObra.setFlgPresupuestoOc(null);
        planObra.setFechaModificacion(Instant.now());
        planObra.setUsuarioModificacion(usuarioAuditoria);
        planObraPort.save(planObra);

        // 5. Registrar traza inmutable en bitácora de auditoría
        logTramasPort.registrarTrama(
                request.itemplan(),
                request.codigoSolicitud(),
                TIPO_TRAMA_AUDITORIA,
                "EXITO",
                usuarioAuditoria,
                Instant.now(),
                motivo
        );

        log.info("Cancelación completada exitosamente para Solicitud: {}. Obra: {} liberada de quiebre.",
                request.codigoSolicitud(), request.itemplan());

        return new CancelarSolicitudQuiebreDto.Response(
                request.codigoSolicitud(),
                request.itemplan(),
                "CANCELADO",
                ESTADO_SOLICITUD_CANCELADO,
                true,
                Instant.now(),
                "La solicitud " + request.codigoSolicitud() + " ha sido cancelada exitosamente y la obra " + request.itemplan() + " fue liberada de la contingencia."
        );
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Trazabilidad de Cancelación y Auditoría Inmutable de Trámites
-- =============================================================================

-- Tabla de Log de Tramas de Orden de Compra (Auditoría Inmutable)
CREATE TABLE IF NOT EXISTS obras_mas_despliegue.log_tramas_orden_compra (
    id_log_trama        BIGSERIAL PRIMARY KEY,
    itemplan            VARCHAR(13) NOT NULL,
    codigo_solicitud    VARCHAR(30) NOT NULL,
    tipo_trama          VARCHAR(64) NOT NULL,
    resultado           VARCHAR(20) NOT NULL,
    usuario_registro    VARCHAR(64) NOT NULL,
    fecha_registro      TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    detalle             VARCHAR(512),
    CONSTRAINT fk_log_tramas_planobra FOREIGN KEY (itemplan)
        REFERENCES obras_mas_despliegue.planobra (itemplan) ON DELETE RESTRICT
);

-- Índices de consulta y auditoría
CREATE INDEX IF NOT EXISTS idx_log_tramas_itemplan 
    ON obras_mas_despliegue.log_tramas_orden_compra (itemplan);

CREATE INDEX IF NOT EXISTS idx_log_tramas_solicitud 
    ON obras_mas_despliegue.log_tramas_orden_compra (codigo_solicitud);

CREATE INDEX IF NOT EXISTS idx_log_tramas_tipo_fecha 
    ON obras_mas_despliegue.log_tramas_orden_compra (tipo_trama, fecha_registro DESC);

COMMENT ON TABLE obras_mas_despliegue.log_tramas_orden_compra IS 
'Registro inmutable de trazabilidad de eventos y transiciones de solicitudes de OC (RN-GLO-001, RN-MAS-028)';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as "Supervisor Finanzas Quiebres"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Supervisor->>UI: "1. Clic en 'Cancelar Solicitud' (icnAccionCancelarSol)"
    UI-->>Supervisor: "2. Despliega diálogo de confirmación (mdlConfirmarCancelacionSolicitud)"
    Supervisor->>UI: "3. Confirma baja con justificación opcional"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/cancelar-solicitud (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:cancelar_solicitud'"
    Gateway->>MS: "6. Reenvía petición con claims verificados"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. UPDATE orden_compra_solicitud SET estado = 3 WHERE codigo_solicitud = ?"
    MS->>DB: "8. UPDATE planobra SET flg_presupuesto_oc = NULL WHERE itemplan = ?"
    MS->>DB: "9. INSERT INTO log_tramas_orden_compra (LIBERADO POR CANCELAR SOLICITUD)"
    DB-->>MS: "10. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "11. HTTP 200 OK (CancelarSolicitudQuiebreResponse)"
    Gateway-->>UI: "12. HTTP 200 OK"
    UI-->>Supervisor: "13. Cierra modal, remueve fila y muestra MSG-MAS-SUC-041"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebre_cancelar_solicitud_total{status="success|failure"}`: Contador de operaciones de anulación ejecutadas.
* `mas_despliegue_quiebre_cancelar_solicitud_duration_seconds`: Histograma de latencia transaccional (p95 < 200ms).

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:05:00.082Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.CancelarSolicitudQuiebreService",
  "correlationId": "e4a7192b-7f12-4d22-9a8c-a3b2c1f0d552",
  "userId": "FIN_SUPERVISOR_02",
  "itemplan": "26-0008877665",
  "codigoSolicitud": "2026-05-00112",
  "tipoTrama": "LIBERADO POR CANCELAR SOLICITUD",
  "estadoSolicitudAnterior": 1,
  "estadoSolicitudNuevo": 3,
  "message": "Cancelación completada exitosamente para Solicitud: 2026-05-00112. Obra: 26-0008877665 liberada de quiebre."
}
```

---

## 8. Estrategia de Resiliencia y Control de Concurrencia

1. **Bloqueo Pesimista (Pessimistic Write Lock):** Bloqueo en cadena de la solicitud y del plan de obra para evitar condiciones de carrera frente a procesos paralelos de SAP o consultas masivas.
2. **Idempotencia de Operación:** Si la solicitud ya se encuentra cancelada (`estado = 3`), el servicio retorna un error controlado `HTTP 409 Conflict` evitando escrituras redundantes.
3. **Timeout Transaccional:** Configuración de timeout estricto de 3 segundos (`@Transactional(timeout = 3)`) asegurando la rápida liberación de conexiones en el pool HikariCP.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Cifrado en reposo en Aurora PostgreSQL mediante **AWS KMS** (CMK administrada).
2. **Gestión de Secretos:**
   - Acceso a bases de datos y servicios auxiliares gestionado a través de **AWS Secrets Manager** sin credenciales en código ni archivos de configuración.
3. **Pipelines CI/CD:**
   - Análisis de seguridad estático SAST con SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Verificación de imagen OCI en AWS ECR antes del despliegue en Amazon EKS.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-041.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-041/HU-MAS-041.md)
  - Especificación funcional: [`HU-MAS-041-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-041/HU-MAS-041-funcional.md)
  - Visor funcional HTML: [`HU-MAS-041-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-041/HU-MAS-041-funcional.html)
  - Visor técnico HTML: [`HU-MAS-041-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-041/HU-MAS-041-tecnica.html)

