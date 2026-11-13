---
id: HU-MAS-042
title: "Especificación Técnica: Liberación Administrativa Directa de Contingencia Presupuestal CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-042 -- Especificación Técnica: Liberación Administrativa Directa de Contingencia Presupuestal CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/liberarQuiebreAdm`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional acelerado ("fast-track") para procesar la liberación administrativa directa de solicitudes de **Orden de Compra CAPEX** retenidas en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` para evitar colisiones con otros analistas o procesos automáticos.
2. **Limpieza Atómica de la Bandera de Quiebre:** Actualiza `planobra` estableciendo `flg_presupuesto_oc = NULL`, consignando además `usuario_atencion_quiebre` y `fecha_atencion_quiebre` con timezone (`RN-MAS-024`).
3. **Auditoría de Excepción Inmutable:** Registra la traza en `log_bandeja_quiebre` tipificada con `tipo_liberacion = 'LIBERADO'`, `modulo = 'MAS DESPLIEGUE'` y `comentario = 'ADMINISTRATIVO'` (`RN-MAS-028`, `RN-GLO-001`).
4. **Preservación del Ciclo de Vida del Itemplan:** Mantiene intacto el valor de `id_estado_plan`, permitiendo que la solicitud continúe inmediatamente hacia la bandeja de atención masiva de compras (`/upMasiOcMen`).
5. **Modernización de Seguridad y Erradicación de Antipatrones:** Sustituye la validación legacy por listas de IDs de usuario hardcodeados (`Cobra::usuariosLiberarQuiebreAdm`) por la comprobación criptográfica del scope `mas_despliegue:quiebres_capex:liberar_admin` y claims de atribución supervisor en el token JWT (`RN-GLO-002`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlConfirmarLiberacionAdmin)"] -->|POST /api/v1/.../liberar-administrativo| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope Supervisor| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. UPDATE planobra (flg_presupuesto_oc=NULL)| UpdatePlan["Limpieza de Contingencia (RN-MAS-024)"]
        UpdatePlan -->|3. INSERT log_bandeja_quiebre| InsertLog["Traza Inmutable ADMINISTRATIVO (RN-MAS-028)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|LiberarQuiebreAdminResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Modal Dialog Component | Modal ágil de confirmación en dos pasos condicionado por directiva estructural. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista `PESSIMISTIC_WRITE` y commit atómico unificado. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Verificación de firma JWT, extracción de identidad y comprobación ABAC de nivel de atribución. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_bandeja_quiebre`) | Registro inmutable de eventos de excepción conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:liberar_admin`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Supervisores financieros autorizados para liberar quiebres.
  * `ROLE_JEFATURA_GETEC`: Jefaturas operativas con potestad gerencial sobre fondos.
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:nivel_atribucion == "SUPERVISOR"`
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: f8d91a23-4c12-4f99-88ab-e2c3b4a5d661
  Content-Type: application/json
  Accept: application/json
  ```

### 2.2 Mitigación de Antipatrones de Seguridad Legacy
En el sistema legacy, se empleaba una lista dura de identificadores de usuario en código PHP (`Cobra::usuariosLiberarQuiebreAdm`). En la arquitectura moderna To-Be:
1. El backend utiliza seguridad declarativa con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:liberar_admin') and (hasRole('ADMIN_FINANCIERO_QUIEBRES') or hasRole('JEFATURA_GETEC'))")`.
2. Las llamadas sin las credenciales o atributos requeridos son interceptadas inmediatamente retornando `HTTP 403 Forbidden` (`MSG-MAS-QBR-009`).
3. Toda invocación es trazada en logs estructurados con el ID del usuario, correlación y contexto de auditoría.

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Liberación Administrativa de Quiebres CAPEX
  version: 1.0.0
  description: Endpoint transaccional acelerado para procesar la liberación administrativa directa de contingencias presupuestales en solicitudes de compra.
paths:
  /api/v1/mas-despliegue/capex/quiebres/liberar-administrativo:
    post:
      summary: Liberación administrativa directa de contingencia presupuestal
      operationId: liberarQuiebreAdm
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_capex:liberar_admin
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
              $ref: '#/components/schemas/LiberarQuiebreAdminRequest'
      responses:
        '200':
          description: Liberación administrativa procesada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LiberarQuiebreAdminResponse'
        '400':
          description: Petición inválida o parámetros incompletos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Privilegios de supervisión/jefatura insuficientes (MSG-MAS-QBR-009)
        '404':
          description: Solicitud u obra no encontrada (MSG-MAS-QBR-008)
        '409':
          description: Conflicto de estado (obra no está en quiebre o ya fue atendida)
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    LiberarQuiebreAdminRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
      properties:
        codigoSolicitud:
          type: string
          example: "2026-06-00431"
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0009988771"
    LiberarQuiebreAdminResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-06-00431"
        itemplan:
          type: string
          example: "26-0009988771"
        estadoLiberacion:
          type: string
          example: "LIBERADO"
        tipoLiberacion:
          type: string
          example: "ADMINISTRATIVO"
        flgPresupuestoOcLimpio:
          type: boolean
          example: true
        timestamp:
          type: string
          format: date-time
        mensaje:
          type: string
          example: "La solicitud 2026-06-00431 de la obra 26-0009988771 fue liberada administrativamente con éxito."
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
import java.time.Instant;

public final class LiberarQuiebreAdminDto {

    private LiberarQuiebreAdminDto() {}

    @Schema(description = "Solicitud de liberación administrativa directa de quiebre")
    public record Request(
        @NotBlank(message = "MSG-MAS-QBR-008")
        @Schema(description = "Código de la solicitud en quiebre", example = "2026-06-00431")
        String codigoSolicitud,

        @NotBlank(message = "MSG-MAS-QBR-008")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido")
        @Schema(description = "Identificador único de la obra", example = "26-0009988771")
        String itemplan
    ) {}

    @Schema(description = "Respuesta de confirmación de liberación administrativa directa")
    public record Response(
        String codigoSolicitud,
        String itemplan,
        String estadoLiberacion,
        String tipoLiberacion,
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

import com.telefonica.masdespliegue.adapter.in.web.dto.LiberarQuiebreAdminDto;
import com.telefonica.masdespliegue.domain.exception.BusinessRuleException;
import com.telefonica.masdespliegue.domain.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.domain.port.out.LogBandejaQuiebreRepositoryPort;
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
public class LiberarQuiebreAdminService {

    private static final String TIPO_LIBERACION = "LIBERADO";
    private static final String MODULO_DESPLIEGUE = "MAS DESPLIEGUE";
    private static final String COMENTARIO_ADMINISTRATIVO = "ADMINISTRATIVO";

    private final PlanObraRepositoryPort planObraPort;
    private final LogBandejaQuiebreRepositoryPort logBandejaPort;

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public LiberarQuiebreAdminDto.Response ejecutarLiberacionAdmin(LiberarQuiebreAdminDto.Request request, String usuarioAuditoria) {
        log.info("Iniciando liberación administrativa directa para Itemplan: {} y Solicitud: {} por supervisor: {}",
                request.itemplan(), request.codigoSolicitud(), usuarioAuditoria);

        // 1. Bloqueo pesimista y verificación de la obra
        var planObra = planObraPort.findByItemplanForUpdate(request.itemplan())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBR-008", "No se encontró la obra: " + request.itemplan()));

        if (planObra.getFlgPresupuestoOc() == null) {
            throw new BusinessRuleException("RN-MAS-024", "La obra no se encuentra en estado de quiebre o ya fue liberada previamente");
        }

        // 2. Limpieza de bandera de quiebre y registro de usuario/fecha de atención
        planObra.setFlgPresupuestoOc(null);
        planObra.setUsuarioAtencionQuiebre(usuarioAuditoria);
        planObra.setFechaAtencionQuiebre(Instant.now());
        planObra.setFechaModificacion(Instant.now());
        planObra.setUsuarioModificacion(usuarioAuditoria);
        planObraPort.save(planObra);

        // 3. Registrar auditoría inmutable de excepción en log_bandeja_quiebre
        logBandejaPort.registrarLiberacion(
                request.itemplan(),
                request.codigoSolicitud(),
                TIPO_LIBERACION,
                MODULO_DESPLIEGUE,
                COMENTARIO_ADMINISTRATIVO,
                usuarioAuditoria,
                Instant.now()
        );

        log.info("Liberación administrativa directa completada con éxito para Itemplan: {}. Solicitud: {}",
                request.itemplan(), request.codigoSolicitud());

        return new LiberarQuiebreAdminDto.Response(
                request.codigoSolicitud(),
                request.itemplan(),
                TIPO_LIBERACION,
                COMENTARIO_ADMINISTRATIVO,
                true,
                Instant.now(),
                "La solicitud " + request.codigoSolicitud() + " de la obra " + request.itemplan() + " fue liberada administrativamente con éxito."
        );
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Trazabilidad de Liberación Administrativa de Quiebres
-- =============================================================================

-- Tabla de Log de Bandeja de Quiebres (Auditoría Inmutable)
CREATE TABLE IF NOT EXISTS obras_mas_despliegue.log_bandeja_quiebre (
    id_log_quiebre      BIGSERIAL PRIMARY KEY,
    itemplan            VARCHAR(13) NOT NULL,
    codigo_solicitud    VARCHAR(30) NOT NULL,
    tipo_liberacion     VARCHAR(20) NOT NULL,
    modulo              VARCHAR(40) NOT NULL DEFAULT 'MAS DESPLIEGUE',
    comentario          VARCHAR(255) NOT NULL DEFAULT 'ADMINISTRATIVO',
    usuario_registro    VARCHAR(64) NOT NULL,
    fecha_registro      TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_log_quiebre_planobra FOREIGN KEY (itemplan)
        REFERENCES obras_mas_despliegue.planobra (itemplan) ON DELETE RESTRICT
);

-- Índices de consulta y fiscalización
CREATE INDEX IF NOT EXISTS idx_log_quiebre_itemplan 
    ON obras_mas_despliegue.log_bandeja_quiebre (itemplan);

CREATE INDEX IF NOT EXISTS idx_log_quiebre_solicitud 
    ON obras_mas_despliegue.log_bandeja_quiebre (codigo_solicitud);

CREATE INDEX IF NOT EXISTS idx_log_quiebre_tipo_fecha 
    ON obras_mas_despliegue.log_bandeja_quiebre (tipo_liberacion, fecha_registro DESC);

COMMENT ON TABLE obras_mas_despliegue.log_bandeja_quiebre IS 
'Registro inmutable de trazabilidad de resoluciones de excepciones y liberaciones de quiebre (RN-GLO-001, RN-MAS-028)';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as "Jefatura / Supervisor Finanzas"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Supervisor->>UI: "1. Clic en 'Liberación Administrativa' (icnAccionLiberarAdm)"
    UI-->>Supervisor: "2. Despliega confirmación (mdlConfirmarLiberacionAdmin)"
    Supervisor->>UI: "3. Confirma operación (btnEjecutarLiberacionAdmin)"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/liberar-administrativo (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:liberar_admin'"
    Gateway->>MS: "6. Reenvía petición con claims de supervisor"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE"
    MS->>DB: "8. UPDATE planobra SET flg_presupuesto_oc = NULL, usuario/fecha_atencion"
    MS->>DB: "9. INSERT INTO log_bandeja_quiebre (LIBERADO / ADMINISTRATIVO)"
    DB-->>MS: "10. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "11. HTTP 200 OK (LiberarQuiebreAdminResponse)"
    Gateway-->>UI: "12. HTTP 200 OK"
    UI-->>Supervisor: "13. Cierra modal, remueve fila y muestra MSG-MAS-SUC-042"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebre_liberar_admin_total{status="success|failure"}`: Contador acumulativo de liberaciones administrativas ejecutadas.
* `mas_despliegue_quiebre_liberar_admin_duration_seconds`: Histograma de tiempo de ejecución transaccional (p95 < 150ms).

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:10:00.045Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.LiberarQuiebreAdminService",
  "correlationId": "f8d91a23-4c12-4f99-88ab-e2c3b4a5d661",
  "userId": "JEFATURA_GETEC_01",
  "itemplan": "26-0009988771",
  "codigoSolicitud": "2026-06-00431",
  "tipoLiberacion": "LIBERADO",
  "modulo": "MAS DESPLIEGUE",
  "comentario": "ADMINISTRATIVO",
  "message": "Liberación administrativa directa completada con éxito para Itemplan: 26-0009988771. Solicitud: 2026-06-00431"
}
```

---

## 8. Estrategia de Resiliencia y Control de Concurrencia

1. **Bloqueo Pesimista (Pessimistic Write Lock):** Mediante `SELECT ... FOR UPDATE` en `planobra`, se previene que la obra sea atendida en paralelo por otra transacción de sustitución de PEP o devolución.
2. **Idempotencia de Estado:** Si `flg_presupuesto_oc` ya es `NULL`, la operación aborta limpiamente retornando error `HTTP 409 Conflict`.
3. **Timeout Transaccional:** Configurado en 3 segundos (`@Transactional(timeout = 3)`), garantizando un consumo mínimo de conexiones de base de datos.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Cifrado en reposo en Aurora PostgreSQL mediante **AWS KMS** (CMK administrada).
2. **Gestión de Secretos:**
   - Cero credenciales embebidas en código o configuración; todas las conexiones se inyectan dinámicamente mediante **AWS Secrets Manager**.
3. **Pipelines CI/CD:**
   - Verificación estática SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Verificación continua de vulnerabilidades de dependencias y escaneo de contenedores en AWS ECR.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-042.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042.md)
  - Especificación funcional: [`HU-MAS-042-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042-funcional.md)
  - Visor funcional HTML: [`HU-MAS-042-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042-funcional.html)
  - Visor técnico HTML: [`HU-MAS-042-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042-tecnica.html)

