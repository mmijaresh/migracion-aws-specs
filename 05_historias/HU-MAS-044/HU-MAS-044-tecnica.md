---
id: HU-MAS-044
title: "Especificación Técnica: Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-044 -- Especificación Técnica: Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/liberarSolicitudOpexRobotRPADespliegue`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar el dictamen de liberación presupuestal y reasignación contable de solicitudes de **Orden de Compra OPEX** en estado de quiebre (`flg_presupuesto_oc IN (1, 2, 3)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` garantizando exclusión mutua frente a llamadas concurrentes.
2. **Evaluación de Modalidad Resolutiva:**
   - Si la acción es `'P'` (`SOLO_LIBERAR`), preserva la imputación contable actual.
   - Si la acción es `'S'` (`CAMBIAR_CUENTA`), valida la nueva combinatoria autorizada (CECO, Cuenta Contable, Área Funcional y `id_linea_opex`) verificando la disponibilidad proyectada (`RN-MAS-022`). Si la solicitud es de certificación (`tipo_solicitud == 3`), se prohíbe el cambio de cuenta por regla de negocio.
3. **Resolución Automática SBE (`cuenta_x_producto`):** Si la obra pertenece a un contrato padre **SBE** (`id_contrato_padre = 1`), el microservicio consulta obligatoriamente el catálogo `cuenta_x_producto` para resolver el `id_producto` homólogo en SAP. Si no existe coincidencia, la transacción se aborta arrojando `HTTP 400 Bad Request` con código `MSG-MAS-QBO-010`.
4. **Mutación Atómica y Limpieza de Quiebre:** Actualiza `orden_compra_solicitud`, setea `planobra.flg_presupuesto_oc = NULL` y `planobra.flg_liberacion = 1` (`RN-MAS-024`), e inserta la traza de auditoría en `log_bandeja_quiebre` (`RN-MAS-028`, `RN-GLO-001`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlLiberarSolicitudOpex)"] -->|POST /api/v1/.../quiebres/liberar| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. ¿Contrato Padre SBE (id=1)?| CheckSBE{"Validar SBE"}
        CheckSBE -- "Sí" --> SbeQuery["SELECT id_producto FROM cuenta_x_producto"]
        SbeQuery -- "No existe homólogo" --> AbortTx["Rollback: MSG-MAS-QBO-010"]
        SbeQuery -- "Existe" --> UpdateSol["UPDATE orden_compra_solicitud (imputación + id_producto)"]
        CheckSBE -- "No" --> UpdateSol
        UpdateSol -->|3. UPDATE planobra (flg_presupuesto=NULL, flg_liberacion=1)| UpdatePlan["Limpieza de Quiebre (RN-MAS-024)"]
        UpdatePlan -->|4. INSERT log_bandeja_quiebre| InsertLog["Traza Inmutable LIBERADO (RN-MAS-028)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|LiberarSolicitudOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Modal Dialog Component | Modal reactivo estructurado con validación condicional y subcomponente contable. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista `LockModeType.PESSIMISTIC_WRITE` y mutaciones atómicas unificadas. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de `sub` y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_bandeja_quiebre`) | Registro inmutable de eventos de excepción conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:liberar`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Evaluación operativa y emisión de dictamen de liberación.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Aprobación y visado de reasignaciones contables.
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e
  Content-Type: application/json
  Accept: application/json
  ```

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Liberación de Quiebres OPEX
  version: 1.0.0
  description: Endpoint transaccional para dictaminar la liberación presupuestal y reasignación contable OPEX con resolución SBE.
paths:
  /api/v1/mas-despliegue/opex/quiebres/liberar:
    post:
      summary: Dictamen de liberación presupuestal y reasignación contable OPEX
      operationId: liberarSolicitudOpex
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_opex:liberar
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
              $ref: '#/components/schemas/LiberarSolicitudOpexRequest'
      responses:
        '200':
          description: Solicitud liberada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LiberarSolicitudOpexResponse'
        '400':
          description: Datos inválidos o producto SBE no encontrado (MSG-MAS-QBO-010)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Privilegios insuficientes (MSG-MAS-QBO-002)
        '404':
          description: Solicitud u obra no encontrada (MSG-MAS-QBO-008)
        '409':
          description: Conflicto de estado o fondos insuficientes (RN-MAS-022)
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    LiberarSolicitudOpexRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
        - accion
      properties:
        codigoSolicitud:
          type: string
          example: "2026-07-00321"
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0003322114"
        accion:
          type: string
          enum: ["CAMBIAR_CUENTA", "SOLO_LIBERAR"]
          example: "CAMBIAR_CUENTA"
        ceco:
          type: string
          nullable: true
          example: "PE102030"
        cuentaContable:
          type: string
          nullable: true
          example: "6220101000"
        areaFuncional:
          type: string
          nullable: true
          example: "1001"
        idLineaOpex:
          type: integer
          nullable: true
          example: 14
    LiberarSolicitudOpexResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-07-00321"
        itemplan:
          type: string
          example: "26-0003322114"
        estadoLiberacion:
          type: string
          example: "LIBERADO"
        modalidad:
          type: string
          example: "CAMBIAR_CUENTA"
        idProductoHomologo:
          type: string
          nullable: true
          example: "5000045046"
        flgPresupuestoOcLimpio:
          type: boolean
          example: true
        timestamp:
          type: string
          format: date-time
        mensaje:
          type: string
          example: "La solicitud 2026-07-00321 de la obra 26-0003322114 ha sido liberada exitosamente."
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
          example: "MSG-MAS-QBO-010"
        message:
          type: string
          example: "No se encontró el id producto asociado a la cuenta."
        correlationId:
          type: string
```

### 3.2 DTOs de Backend (Java 21 Records)

```java
package com.telefonica.masdespliegue.adapter.in.web.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import java.time.Instant;

public final class LiberarSolicitudOpexDto {

    private LiberarSolicitudOpexDto() {}

    public enum ModalidadAccion {
        CAMBIAR_CUENTA,
        SOLO_LIBERAR
    }

    @Schema(description = "Payload para ejecutar el dictamen de liberación OPEX")
    public record Request(
        @NotBlank(message = "MSG-MAS-QBO-008")
        @Schema(description = "Código de la solicitud en quiebre", example = "2026-07-00321")
        String codigoSolicitud,

        @NotBlank(message = "MSG-MAS-QBO-008")
        @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido")
        @Schema(description = "Identificador único de la obra", example = "26-0003322114")
        String itemplan,

        @NotNull(message = "MSG-MAS-QBO-003")
        @Schema(description = "Modalidad resolutiva seleccionada", example = "CAMBIAR_CUENTA")
        ModalidadAccion accion,

        @Schema(description = "Centro de costos reasignado", example = "PE102030")
        String ceco,

        @Schema(description = "Cuenta contable reasignada", example = "6220101000")
        String cuentaContable,

        @Schema(description = "Área funcional reasignada", example = "1001")
        String areaFuncional,

        @Schema(description = "ID de la Línea OPEX reasignada", example = "14")
        Integer idLineaOpex
    ) {}

    @Schema(description = "Respuesta de confirmación de liberación OPEX")
    public record Response(
        String codigoSolicitud,
        String itemplan,
        String estadoLiberacion,
        String modalidad,
        String idProductoHomologo,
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

import com.telefonica.masdespliegue.adapter.in.web.dto.LiberarSolicitudOpexDto;
import com.telefonica.masdespliegue.domain.exception.BusinessRuleException;
import com.telefonica.masdespliegue.domain.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.domain.port.out.CuentaPorProductoRepositoryPort;
import com.telefonica.masdespliegue.domain.port.out.LogBandejaQuiebreRepositoryPort;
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
public class LiberarSolicitudOpexService {

    private static final int CONTRATO_PADRE_SBE = 1;
    private static final int TIPO_SOLICITUD_CERTIFICACION = 3;
    private static final String TIPO_LIBERACION = "LIBERADO";
    private static final String MODULO_DESPLIEGUE = "MAS DESPLIEGUE OPEX";

    private final PlanObraRepositoryPort planObraPort;
    private final OrdenCompraSolicitudRepositoryPort solicitudPort;
    private final CuentaPorProductoRepositoryPort cuentaPorProductoPort;
    private final LogBandejaQuiebreRepositoryPort logBandejaPort;

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public LiberarSolicitudOpexDto.Response ejecutarLiberacion(LiberarSolicitudOpexDto.Request request, String usuarioAuditoria) {
        log.info("Iniciando liberación OPEX para Itemplan: {} y Solicitud: {} bajo modalidad: {}",
                request.itemplan(), request.codigoSolicitud(), request.accion());

        // 1. Bloqueo Pesimista del Itemplan
        var planObra = planObraPort.findByItemplanForUpdate(request.itemplan())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-008", "No se encontró la obra: " + request.itemplan()));

        // 2. Bloqueo Pesimista de la Solicitud
        var solicitud = solicitudPort.findByCodigoForUpdate(request.codigoSolicitud())
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-008", "No se encontró la solicitud: " + request.codigoSolicitud()));

        String idProductoHomologo = null;

        // 3. Validación de Modalidad de Acción
        if (request.accion() == LiberarSolicitudOpexDto.ModalidadAccion.CAMBIAR_CUENTA) {
            if (solicitud.getTipoSolicitud() == TIPO_SOLICITUD_CERTIFICACION) {
                throw new BusinessRuleException("RN-MAS-024", "Las solicitudes de certificación no admiten cambio de cuenta");
            }
            if (request.ceco() == null || request.cuentaContable() == null || request.areaFuncional() == null) {
                throw new BusinessRuleException("MSG-MAS-QBO-004", "Debe ingresar una cuenta, CECO y área funcional para guardar");
            }

            // 4. Resolución obligatoria de Producto Homólogo en Contratos SBE
            if (planObra.getIdContratoPadre() != null && planObra.getIdContratoPadre() == CONTRATO_PADRE_SBE) {
                idProductoHomologo = cuentaPorProductoPort.findIdProductoByCuentaContable(request.cuentaContable())
                        .orElseThrow(() -> new BusinessRuleException("MSG-MAS-QBO-010", "No se encontró el id producto asociado a la cuenta: " + request.cuentaContable()));
                log.info("Producto homólogo SBE resuelto: {} para cuenta: {}", idProductoHomologo, request.cuentaContable());
            }

            // Actualizar imputación contable en solicitud
            solicitud.setCeco(request.ceco());
            solicitud.setCuentaContable(request.cuentaContable());
            solicitud.setAreaFuncional(request.areaFuncional());
            solicitud.setIdLineaOpex(request.idLineaOpex());
            solicitud.setIdProducto(idProductoHomologo);
            solicitud.setUsuarioModificacion(usuarioAuditoria);
            solicitud.setFechaModificacion(Instant.now());
            solicitudPort.save(solicitud);
        }

        // 5. Limpieza de bandera de quiebre y activación de liberación en planobra (RN-MAS-024)
        planObra.setFlgPresupuestoOc(null);
        planObra.setFlgLiberacion(1);
        planObra.setUsuarioModificacion(usuarioAuditoria);
        planObra.setFechaModificacion(Instant.now());
        planObraPort.save(planObra);

        // 6. Auditoría inmutable en log_bandeja_quiebre (RN-MAS-028)
        logBandejaPort.registrarLiberacionOpex(
                request.itemplan(),
                request.codigoSolicitud(),
                TIPO_LIBERACION,
                MODULO_DESPLIEGUE,
                request.ceco(),
                request.cuentaContable(),
                request.areaFuncional(),
                request.idLineaOpex(),
                usuarioAuditoria,
                Instant.now()
        );

        log.info("Liberación OPEX confirmada exitosamente para Itemplan: {}. Solicitud: {}",
                request.itemplan(), request.codigoSolicitud());

        return new LiberarSolicitudOpexDto.Response(
                request.codigoSolicitud(),
                request.itemplan(),
                TIPO_LIBERACION,
                request.accion().name(),
                idProductoHomologo,
                true,
                Instant.now(),
                "La solicitud " + request.codigoSolicitud() + " de la obra " + request.itemplan() + " ha sido liberada exitosamente."
        );
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Catálogo Maestro de Homologación SBE y Trazabilidad de Quiebres OPEX
-- =============================================================================

-- Catálogo Maestro Cuenta x Producto SBE
CREATE TABLE IF NOT EXISTS obras_mas_despliegue.cuenta_x_producto (
    id_cuenta_producto  SERIAL PRIMARY KEY,
    cuenta_contable     VARCHAR(20) NOT NULL,
    id_producto         VARCHAR(20) NOT NULL,
    descripcion_producto VARCHAR(150),
    estado_activo       BOOLEAN NOT NULL DEFAULT TRUE,
    CONSTRAINT uq_cuenta_producto UNIQUE (cuenta_contable)
);

CREATE INDEX IF NOT EXISTS idx_cuenta_producto_cuenta 
    ON obras_mas_despliegue.cuenta_x_producto (cuenta_contable);

COMMENT ON TABLE obras_mas_despliegue.cuenta_x_producto IS 
'Tabla de homologación entre cuentas contables de gasto y códigos de producto SAP en contratos marco SBE';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as "Analista GETEC / Supervisor Finanzas"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Analista->>UI: "1. Clic en 'Liberar Solicitud' (icnAccionLiberarOpex)"
    UI-->>Analista: "2. Despliega modal de liberación (mdlLiberarSolicitudOpex)"
    Analista->>UI: "3. Selecciona 'CAMBIAR CUENTA', asocia combinatoria y pulsa Aceptar"
    UI->>UI: "4. Activa spinner spnProcesandoLiberacionOpex"
    UI->>Gateway: "5. POST /api/v1/mas-despliegue/opex/quiebres/liberar (JSON + JWT)"
    Gateway->>Gateway: "6. Valida token y scope 'mas_despliegue:quiebres_opex:liberar'"
    Gateway->>MS: "7. Reenvía petición con claims verificados"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "8. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE"
    opt Es Contrato Padre SBE (id_contrato_padre = 1)
        MS->>DB: "9. SELECT id_producto FROM cuenta_x_producto WHERE cuenta = ?"
        alt Cuenta sin homólogo
            DB-->>MS: "10. Retorna null"
            MS-->>Gateway: "11. HTTP 400 Bad Request (MSG-MAS-QBO-010)"
            Gateway-->>UI: "12. Muestra error y cancela"
        end
    end
    MS->>DB: "13. UPDATE orden_compra_solicitud (imputación contable + id_producto)"
    MS->>DB: "14. UPDATE planobra SET flg_presupuesto_oc = NULL, flg_liberacion = 1"
    MS->>DB: "15. INSERT INTO log_bandeja_quiebre (auditoría inmutable)"
    DB-->>MS: "16. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "17. HTTP 200 OK (LiberarSolicitudOpexResponse)"
    Gateway-->>UI: "18. HTTP 200 OK JSON"
    UI-->>Analista: "19. Cierra modal, remueve fila y muestra MSG-MAS-SUC-044"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebre_opex_liberar_total{modalidad="CAMBIAR_CUENTA|SOLO_LIBERAR",status="success|failure"}`: Contador de liberaciones procesadas.
* `mas_despliegue_quiebre_opex_liberar_duration_seconds`: Histograma de tiempo de ejecución transaccional (p95 < 250ms).

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:15:00.182Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.LiberarSolicitudOpexService",
  "correlationId": "b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e",
  "userId": "ANALISTA_GETEC_03",
  "itemplan": "26-0003322114",
  "codigoSolicitud": "2026-07-00321",
  "modalidad": "CAMBIAR_CUENTA",
  "ceco": "PE102030",
  "cuentaContable": "6220101000",
  "idProductoHomologo": "5000045046",
  "message": "Liberación OPEX confirmada exitosamente para Itemplan: 26-0003322114. Solicitud: 2026-07-00321"
}
```

---

## 8. Estrategia de Resiliencia y Control de Concurrencia

1. **Bloqueo Pesimista (Pessimistic Locking):** Bloqueo en cascada de `planobra` y `orden_compra_solicitud` para erradicar condiciones de carrera frente a procesos paralelos de integración SAP.
2. **Idempotencia de Estado:** Si `flg_presupuesto_oc` ya es `NULL`, la operación aborta limpiamente retornando error controlado `HTTP 409 Conflict`.
3. **Timeout Transaccional:** Fijado en 5 segundos (`@Transactional(timeout = 5)`) para prevenir bloqueos en contención sobre Aurora Writer.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Cifrado en reposo en Aurora PostgreSQL mediante **AWS KMS** (CMK administrada).
2. **Gestión de Secretos:**
   - Cero credenciales embebidas en el repositorio. Conexiones inyectadas dinámicamente mediante **AWS Secrets Manager**.
3. **Pipelines CI/CD:**
   - Análisis de seguridad estático SAST con SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Escaneo de contenedor en AWS ECR antes del despliegue en Amazon EKS.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-044.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md)
  - Especificación funcional: [`HU-MAS-044-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044-funcional.md)
  - Visor funcional HTML: [`HU-MAS-044-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044-funcional.html)
  - Visor técnico HTML: [`HU-MAS-044-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044-tecnica.html)

