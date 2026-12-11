---
id: "HU-FIJ-210"
title: "Especificación Técnica: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-210 — Especificación Técnica: Aprobación Transaccional de PO OPEX, Débito Presupuestal y Pase de ItemPlan a En Obra

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Controlador Legacy:** `controllers/cf_gestion_vr/C_gestion_vr.php::asignarGrafo`  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura sigue el arquetipo de modernización cloud target institucional para Planta Fija en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / RxJS | Gestión reactiva del estado, disparador con bloqueo de concurrencia y actualización de tabla sin recarga. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Terminación SSL/TLS, validación perimetral de JWT, inspección de scopes y enrutamiento hacia VPC privada. |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular con Spring Data JPA, Spring Security, Hibernate y control transaccional declarativo. |
| **Transaccionalidad** | Spring `@Transactional(rollbackFor = Exception.class)` | Garantía de atomicidad ACID (4 operaciones sincronizadas: PO, ItemPlan, Cuenta OPEX y Bitácora). |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia relacional con aislamiento `READ_COMMITTED` y bloqueos pesimistas (`SELECT ... FOR UPDATE`). |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | Publicación de eventos de dominio `PoOpexAprobadaEvent` para sincronización con sistemas satélites. |
| **Observabilidad** | OpenTelemetry / Micrometer / CloudWatch | Trazabilidad distribuida con estándares W3C, métricas transaccionales y alarmas operativas. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

La ejecución de la transacción exige credenciales de un Gestor TDP autorizadas mediante cabecera `Authorization: Bearer <JWT>`.

### 2.1 Especificación de Scopes y Permisos
* **Scopes OAuth2 Requeridos:** `fija:opex:approve` (primario), `fija:vr:assign`
* **Permiso DB Legacy Mapeado:** `ID: 296` (`Bandeja Aprob (OPEX)`, Permiso Padre `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).

### 2.2 Política de Segregación SoD (`SOD-FIJ-001`)
* Las contratas (EECC) no pueden ejecutar la transacción de aprobación ni debitar presupuestos.
* **Control en Spring Security:**
```java
@PreAuthorize("hasAuthority('SCOPE_fija:opex:approve')")
@PostMapping("/api/v1/fija/gestion-vr/opex/po/{codigoPo}/asignar-vr")
public ResponseEntity<AsignarVrOpexResponse> asignarValeReservaTransaccional(
        @PathVariable String codigoPo,
        @Valid @RequestBody AsignarVrOpexRequest request,
        @AuthenticationPrincipal Jwt jwt) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido en token JWT");
    }

    String userRole = jwt.getClaimAsString("custom:role");
    if (userRole != null && userRole.contains("CONTRATAS")) {
        throw new AccessDeniedException("Acceso restringido: política SOD-FIJ-001");
    }

    String username = jwt.getClaimAsString("sub");
    return ResponseEntity.ok(aprobacionOpexService.ejecutarAprobacionAtomics(codigoPo, request, username));
}
```

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

```yaml
openapi: 3.0.3
info:
  title: Microservicio Fija - Aprobación Transaccional OPEX
  version: 1.0.0
  description: API para la aprobación atómica de órdenes OPEX, asignación de Vale de Reserva y pase a En Obra.
paths:
  /api/v1/fija/gestion-vr/opex/po/{codigoPo}/asignar-vr:
    post:
      summary: Aprobación atómica de PO OPEX, asignación de VR y transición de ItemPlan a En Obra
      operationId: asignarValeReservaTransaccional
      security:
        - BearerAuth: [fija:opex:approve]
      parameters:
        - name: codigoPo
          in: path
          required: true
          description: Código identificador de la orden de trabajo (PTR/PO)
          schema:
            type: string
            pattern: '^[0-9]{4}-[0-9]{9}$'
            example: "2026-030300015"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AsignarVrOpexRequest'
      responses:
        '200':
          description: Transacción ACID confirmada exitosamente (Commit)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AsignarVrOpexResponse'
        '400':
          description: Error en formato o longitud de Vale de Reserva (MSG-FIJ-602)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Sesión expirada o token no provisto (MSG-FIJ-601)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '403':
          description: Acceso denegado por SoD o scopes insuficientes (SOD-FIJ-001)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '404':
          description: Orden de trabajo o ItemPlan no localizado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto de concurrencia; orden no se encuentra en estado Pre-aprobado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '500':
          description: Error transaccional en servidor; se ejecutó rollback completo (MSG-FIJ-604)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    AsignarVrOpexRequest:
      type: object
      required:
        - valeReserva
      properties:
        valeReserva:
          type: string
          pattern: '^[0-9]{7}$'
          minLength: 7
          maxLength: 7
          example: "7654321"

    AsignarVrOpexResponse:
      type: object
      required:
        - codigoPo
        - itemplan
        - estadoPo
        - idEstadoPlan
        - estadoPlan
        - valeReserva
        - montoDebitado
        - timestamp
      properties:
        codigoPo:
          type: string
          example: "2026-030300015"
        itemplan:
          type: string
          example: "26-1351322590"
        estadoPo:
          type: string
          example: "Aprobado"
        idEstadoPlan:
          type: integer
          example: 4
        estadoPlan:
          type: string
          example: "En Obra"
        valeReserva:
          type: string
          example: "7654321"
        montoDebitado:
          type: number
          format: double
          example: 1232.00
        timestamp:
          type: string
          format: date-time
          example: "2026-11-30T14:30:00Z"

    ProblemDetail:
      type: object
      required:
        - type
        - title
        - status
        - detail
      properties:
        type:
          type: string
          example: "https://api.telefonica.com.pe/errors/transaccional"
        title:
          type: string
          example: "Falla Transaccional"
        status:
          type: integer
          example: 500
        detail:
          type: string
          example: "Error al asociar Vale de Reserva. La transacción no se completó."
        instance:
          type: string
          example: "/api/v1/fija/gestion-vr/opex/po/2026-030300015/asignar-vr"
        code:
          type: string
          example: "MSG-FIJ-604"
```

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Core)

```java
package pe.com.telefonica.fija.gestionvr.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import java.math.BigDecimal;
import java.time.Instant;

public final class AprobacionOpexDtos {

    private AprobacionOpexDtos() {}

    public record AsignarVrOpexRequest(
            @JsonProperty("valeReserva")
            @NotBlank(message = "El vale de reserva es obligatorio")
            @Size(min = 7, max = 7, message = "El vale de reserva debe tener exactamente 7 dígitos")
            @Pattern(regexp = "^[0-9]{7}$", message = "El vale de reserva debe ser numérico")
            String valeReserva
    ) {}

    public record AsignarVrOpexResponse(
            @JsonProperty("codigoPo") String codigoPo,
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("estadoPo") String estadoPo,
            @JsonProperty("idEstadoPlan") Integer idEstadoPlan,
            @JsonProperty("estadoPlan") String estadoPlan,
            @JsonProperty("valeReserva") String valeReserva,
            @JsonProperty("montoDebitado") BigDecimal montoDebitado,
            @JsonProperty("timestamp") Instant timestamp
    ) {}
}
```

### 4.2 Interfaces en Angular 18+ (Frontend)

```typescript
export interface AsignarVrOpexRequest {
  valeReserva: string;
}

export interface AsignarVrOpexResponse {
  codigoPo: string;
  itemplan: string;
  estadoPo: string;
  idEstadoPlan: number;
  estadoPlan: string;
  valeReserva: string;
  montoDebitado: number;
  timestamp: string;
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL Aurora)

La transacción ACID actualiza 4 tablas atómicamente empleando bloqueos de fila (`SELECT ... FOR UPDATE`):

```sql
-- 1. Bloqueo pesimista concurrente sobre la orden de trabajo
SELECT codigo_po, itemplan, estado_po, costo_total 
FROM planobra_po 
WHERE codigo_po = :codigoPo 
  AND flg_tipo_area = 2 
FOR UPDATE;

-- 2. Mutación de la orden de trabajo: estado 2 (Pre-aprobado) -> 3 (Aprobado)
UPDATE planobra_po
SET estado_po = 3,
    vale_reserva = :valeReserva,
    fecha_aprobacion = NOW(),
    usuario_aprobacion = :usuarioGestor
WHERE codigo_po = :codigoPo
  AND estado_po = 2;

-- 3. Transición del ItemPlan a estado 4 (En Obra) si se encontraba en un estado previo (el estado En Aprobación no es obligatorio; se rechazan estados posteriores a En Obra)
UPDATE planobra p
SET idEstadoPlan = 4,
    fecha_modificacion = NOW(),
    usuario_modificacion = :usuarioGestor
FROM estadoplan ep
WHERE p.itemplan = :itemplan
  AND ep.idEstadoPlan = p.idEstadoPlan
  AND ep.orden_flujo < (SELECT orden_flujo FROM estadoplan WHERE estadoPlanDesc = 'En Obra');

-- 4. Débito presupuestal en cuenta OPEX
UPDATE cuenta_opex_pex
SET saldo_disponible = saldo_disponible - :costoTotal,
    monto_comprometido = monto_comprometido + :costoTotal,
    fecha_actualizacion = NOW()
WHERE itemplan = :itemplan;

-- 5. Inserción inmutable en bitácora de auditoría
INSERT INTO log_planobra_po (
    codigo_po,
    itemplan,
    id_usuario,
    fecha_registro,
    id_estado_po,
    controlador,
    vale_reserva,
    observacion
) VALUES (
    :codigoPo,
    :itemplan,
    :usuarioGestor,
    NOW(),
    3,
    'BANDEJA APROB OPEX',
    :valeReserva,
    'Aprobación formal OPEX y asignación de Vale de Reserva'
);
```

---

## 6. Lógica Transaccional y Orquestación Backend (Spring Boot 3)

```java
package pe.com.telefonica.fija.gestionvr.service.impl;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import pe.com.telefonica.fija.gestionvr.dto.AprobacionOpexDtos.*;
import pe.com.telefonica.fija.gestionvr.entity.*;
import pe.com.telefonica.fija.gestionvr.exception.*;
import pe.com.telefonica.fija.gestionvr.repository.*;

import java.math.BigDecimal;
import java.time.Instant;

@Service
public class AprobacionOpexServiceImpl implements AprobacionOpexService {

    private final PlanObraPoRepository poRepository;
    private final PlanObraRepository planObraRepository;
    private final CuentaOpexRepository cuentaOpexRepository;
    private final LogPlanObraPoRepository logRepository;
    private final KafkaEventPublisher kafkaPublisher;

    public AprobacionOpexServiceImpl(
            PlanObraPoRepository poRepository,
            PlanObraRepository planObraRepository,
            CuentaOpexRepository cuentaOpexRepository,
            LogPlanObraPoRepository logRepository,
            KafkaEventPublisher kafkaPublisher) {
        this.poRepository = poRepository;
        this.planObraRepository = planObraRepository;
        this.cuentaOpexRepository = cuentaOpexRepository;
        this.logRepository = logRepository;
        this.kafkaPublisher = kafkaPublisher;
    }

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public AsignarVrOpexResponse ejecutarAprobacionAtomics(
            String codigoPo, AsignarVrOpexRequest request, String username) {

        // 1. Bloqueo pesimista y verificación de la PTR/PO (RN-FIJ-001)
        PlanObraPo po = poRepository.findByCodigoPoForUpdate(codigoPo)
                .orElseThrow(() -> new EntityNotFoundException("Orden no encontrada: " + codigoPo));

        if (po.getEstadoPo() != 2) { // 2 = Pre-aprobado
            throw new StateConflictException("La orden no se encuentra en estado Pre-aprobado");
        }

        // 2. Verificación de ItemPlan (admisible en cualquier estado no posterior a En Obra; "En Aprobación" no es obligatorio)
        PlanObra itemplan = planObraRepository.findByItemplanForUpdate(po.getItemplan())
                .orElseThrow(() -> new EntityNotFoundException("ItemPlan no encontrado: " + po.getItemplan()));

        if (planObraRepository.isEstadoPosteriorAEnObra(itemplan.getIdEstadoPlan())) {
            throw new StateConflictException("El ItemPlan no puede encontrarse en un estado posterior a En Obra (Pre-Liquidado o superior)");
        }

        // 3. Mutación de la orden de trabajo (RN-GLO-001, RN-FIJ-023)
        po.setEstadoPo(3); // 3 = Aprobado
        po.setValeReserva(request.valeReserva());
        po.setFechaAprobacion(Instant.now());
        po.setUsuarioAprobacion(username);
        poRepository.save(po);

        // 4. Mutación del ItemPlan a En Obra (idEstadoPlan = 4) solo si estaba en un estado previo
        if (itemplan.getIdEstadoPlan() != 4) {
            itemplan.setIdEstadoPlan(4); // 4 = En Obra
            itemplan.setFechaModificacion(Instant.now());
            itemplan.setUsuarioModificacion(username);
            planObraRepository.save(itemplan);
        }

        // 5. Débito presupuestal en cuenta OPEX (RN-FIJ-005)
        BigDecimal costoTotal = po.getCostoTotal() != null ? po.getCostoTotal() : BigDecimal.ZERO;
        cuentaOpexRepository.debitarSaldo(itemplan.getItemplan(), costoTotal);

        // 6. Asiento inmutable de auditoría (RN-FIJ-025)
        LogPlanObraPo log = new LogPlanObraPo();
        log.setCodigoPo(po.getCodigoPo());
        log.setItemplan(po.getItemplan());
        log.setIdUsuario(username);
        log.setFechaRegistro(Instant.now());
        log.setIdEstadoPo(3);
        log.setControlador("BANDEJA APROB OPEX");
        log.setValeReserva(request.valeReserva());
        log.setObservacion("Aprobación formal OPEX y asignación de VR");
        logRepository.save(log);

        // 7. Emisión de Evento de Dominio Kafka (asíncrono post-commit)
        kafkaPublisher.publishPoAprobada(new PoOpexAprobadaEvent(
                po.getCodigoPo(), po.getItemplan(), request.valeReserva(), costoTotal, username, Instant.now()));

        return new AsignarVrOpexResponse(
                po.getCodigoPo(),
                po.getItemplan(),
                "Aprobado",
                4,
                "En Obra",
                request.valeReserva(),
                costoTotal,
                Instant.now()
        );
    }
}
```

---

## 7. Eventos de Dominio y Publicación en Apache Kafka

Tras la confirmación exitosa de la transacción en base de datos, el servicio emite un evento en el tópico corporativo:

* **Tópico:** `fija.gestion-vr.po-aprobada.v1`
* **Key:** `itemplan`
* **Payload:**
```json
{
  "eventId": "e9a71b23-66a9-4b3f-91a5-812e9b04f123",
  "eventType": "PoOpexAprobadaEvent",
  "codigoPo": "2026-030300015",
  "itemplan": "26-1351322590",
  "valeReserva": "7654321",
  "montoDebitado": 1232.00,
  "usuarioAprobador": "JROMERO",
  "nuevoEstadoPo": "Aprobado",
  "nuevoEstadoPlan": "En Obra",
  "timestamp": "2026-11-30T14:30:00Z"
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Auditor)
    participant UI as Angular SPA (Modal Confirmación)
    participant GW as AWS API Gateway
    participant MS as ms-fija-gestion-vr (Spring Boot 3)
    participant DB as Aurora PostgreSQL
    participant KFK as Apache Kafka (MSK)

    Gestor->>UI: Clic en "Si, Asignar VR" (btnConfirmarVR)
    UI->>UI: Deshabilita botón y activa spnCargaTransaccion
    UI->>GW: POST /api/v1/fija/gestion-vr/opex/po/{codigoPo}/asignar-vr (JWT Bearer)
    GW->>MS: Valida JWT y Scope fija:opex:approve
    MS->>DB: BEGIN TRANSACTION (READ COMMITTED)
    MS->>DB: SELECT FOR UPDATE sobre planobra_po y planobra
    alt Orden != 2 (Pre-aprobado) o ItemPlan posterior a En Obra
        DB-->>MS: Estados no concuerdan
        MS->>DB: ROLLBACK
        MS-->>GW: 409 Conflict (ProblemDetail)
        GW-->>UI: 409 Conflict
        UI-->>Gestor: Toast Alerta: Orden modificada por otro usuario
    else Estados Validados Conformes
        MS->>DB: UPDATE planobra_po SET estado_po = 3, vale_reserva = :vr
        MS->>DB: UPDATE planobra SET idEstadoPlan = 4 (si era estado previo a En Obra)
        MS->>DB: UPDATE cuenta_opex_pex (Debitar costo total)
        MS->>DB: INSERT INTO log_planobra_po (Auditoría BANDEJA APROB OPEX)
        MS->>DB: COMMIT TRANSACTION
        MS->>KFK: Emitir evento PoOpexAprobadaEvent
        MS-->>GW: 200 OK (AsignarVrOpexResponse)
        GW-->>UI: 200 OK
        UI->>UI: Cierra modales mdlConfirmacionVR y mdlIngresoVR
        UI->>UI: Despliega Toast MSG-FIJ-600 (5 segundos)
        UI->>UI: Remueve fila aprobada de grilla con animación fadeOut
        UI-->>Gestor: Feedback exitoso de cierre operativo
    end
```

---

## 9. Manejo de Errores, Excepciones y Resiliencia (RFC 7807)

```java
@RestControllerAdvice
public class AprobacionOpexExceptionHandler {

    @ExceptionHandler(StateConflictException.class)
    public ProblemDetail handleStateConflict(StateConflictException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.CONFLICT, ex.getMessage());
        problem.setTitle("Conflicto de Estado Concurrente");
        problem.setProperty("code", "MSG-FIJ-409");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(TransactionSystemException.class)
    public ProblemDetail handleTransactionError(TransactionSystemException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.INTERNAL_SERVER_ERROR, "Error al asociar Vale de Reserva. La transacción no se completó.");
        problem.setTitle("Falla Transaccional");
        problem.setProperty("code", "MSG-FIJ-604");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 10. Observabilidad, Métricas y Trazabilidad Distribuida

Métricas de Micrometer integradas en el pipeline transaccional:

```java
@Component
public class MetricasAprobacionOpex {

    private final Counter txExitosaCounter;
    private final Counter txRollbackCounter;
    private final Timer txDurationTimer;

    public MetricasAprobacionOpex(MeterRegistry registry) {
        this.txExitosaCounter = Counter.builder("fija.gestion_vr.aprobacion.exitosa")
                .description("Total de aprobaciones OPEX confirmadas")
                .tag("tipo", "OPEX")
                .register(registry);
        this.txRollbackCounter = Counter.builder("fija.gestion_vr.aprobacion.rollback")
                .description("Total de transacciones abortadas con rollback")
                .tag("tipo", "OPEX")
                .register(registry);
        this.txDurationTimer = Timer.builder("fija.gestion_vr.aprobacion.duracion")
                .description("Tiempo de ejecución de la transacción atómica")
                .register(registry);
    }

    public void registrarExito() { txExitosaCounter.increment(); }
    public void registrarRollback() { txRollbackCounter.increment(); }
    public Timer getDurationTimer() { return txDurationTimer; }
}
```

---

## 11. Estrategia de Pruebas Automatizadas y Matriz de Trazabilidad Técnica

### 11.1 Prueba de Integración Transaccional (Spring Boot Test)

```java
@SpringBootTest
@AutoConfigureMockMvc
class AprobacionOpexTransaccionalTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private PlanObraPoRepository poRepository;

    @Autowired
    private PlanObraRepository planObraRepository;

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:opex:approve"})
    void aprobarPoOpex_conParametrosValidos_ejecutaTransaccionAtomicamente() throws Exception {
        String jsonPayload = "{\"valeReserva\":\"7654321\"}";

        mockMvc.perform(post("/api/v1/fija/gestion-vr/opex/po/2026-030300015/asignar-vr")
                .contentType(MediaType.APPLICATION_JSON)
                .content(jsonPayload))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.estadoPo").value("Aprobado"))
                .andExpect(jsonPath("$.idEstadoPlan").value(4))
                .andExpect(jsonPath("$.estadoPlan").value("En Obra"))
                .andExpect(jsonPath("$.valeReserva").value("7654321"));
    }
}
```

### 11.2 Matriz de Trazabilidad Técnica

| Parámetro / Componente | Implementación Target | Origen / Requerimiento |
| :--- | :--- | :--- |
| **Endpoint REST** | `POST /api/v1/fija/gestion-vr/opex/po/{codigoPo}/asignar-vr` | `C_gestion_vr.php::asignarGrafo` |
| **Garantía ACID** | Spring `@Transactional(isolation = READ_COMMITTED)` | Atomicidad de 4 operaciones |
| **Estado PO** | `estado_po`: 2 (`Pre-aprobado`) $\rightarrow$ 3 (`Aprobado`) | Regla `RN-GLO-001` |
| **Estado ItemPlan** | `idEstadoPlan`: cualquier estado no posterior a `En Obra` $\rightarrow$ 4 (`En Obra`) si era previo | Habilitación de obra en campo (`En Aprobación` no obligatorio) |
| **Débito Presupuestal** | Descuento automático en `cuenta_opex_pex` | Regla `RN-FIJ-005` |
| **Bitácora Histórica** | Inserción en `log_planobra_po` (origen `'BANDEJA APROB OPEX'`) | Regla `RN-FIJ-025` |
| **Publicación Kafka** | Tópico `fija.gestion-vr.po-aprobada.v1` | Sincronización satelital |
| **Versión** | `1.0.0` (2026-11-30) | Arquitectura Genesis / Spring Boot 3 |
