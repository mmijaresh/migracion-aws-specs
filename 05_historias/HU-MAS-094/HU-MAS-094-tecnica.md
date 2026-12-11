# Especificación Técnica (SDD): HU-MAS-094

## Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-094`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `auditoria`
* **Tablas Afectadas:**
  * `obras.planobra_bolsa` (Update: `flg_quiebre = 0`, `fecha_liberacion = NOW()`, `usuario_liberacion = ?`)
  * `certificacion_compras.solicitud_oc_bolsa` (Update: `estado = 1 (PENDIENTE)`, `tipo_movimiento = 5 (LIBERACION_QUIEBRE)`)
  * `certificacion_compras.log_solicitud_oc_bolsa` (Insert: bitácora transaccional de estados)
  * `certificacion_compras.log_bandeja_quiebres_bolsa` (Insert: auditoría resolutiva `flg_accion = 2 (LIBERADO)`)
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads activos: `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)` sobre Amazon Aurora PostgreSQL Writer Node
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, MatDialog, reactive state management)
* **Base de Datos Target:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandejaQuiebre` (Permiso DB Legacy: `453` bajo módulo padre `451`)
  * Acción Legacy: `SolicitudOcBolsa/liberarSolicitudQuiebre`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-024`, `RN-MAS-022`, `RN-MAS-010`, `RN-MAS-011`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor Finanzas
    participant UI as Angular 18 (BandejaQuiebresComponent)
    participant Modal as MatDialog (dlgConfirmarLiberacion)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as LiberarQuiebreBolsaController
    participant Svc as LiberarQuiebreBolsaService
    participant Repo as SolicitudOcBolsaRepository
    participant DB as Aurora PostgreSQL (Writer Node)

    Note over Operador, DB: 1. Confirmación en Interfaz y Envío de Dictamen
    Operador->>UI: Pulsa 'Liberar' (.btnLiberarFila) en fila de solicitud en quiebre
    UI->>Modal: Abre diálogo modal con datos de la solicitud y aviso MSG-MAS-OCG-016
    Operador->>Modal: Ingresa nota de regularización en txtComentarioLiberacion y pulsa 'Confirmar'
    Modal->>Modal: Deshabilita botones y muestra spinner reactivo (spnLiberacion)
    
    Modal->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar<br>{ "codigoSolicitud": "SOL-OCG-2026-0041", "comentario": "Regularización aprobada SAP" }
    GW->>Auth: Valida JWT y evalúa scope 'mas_despliegue:solicitud_oc_grupal:quiebre:liberar'
    Auth-->>Ctrl: Contexto autenticado (Usuario: 'calvarado', Roles: [ROLE_ANALISTA_GETEC])

    Note over Ctrl, DB: 2. Transacción ACID con Bloqueo Pesimista (@Transactional READ_COMMITTED)
    Ctrl->>Svc: liberarSolicitudEnQuiebre(request, username)
    
    rect rgb(20, 30, 45)
        Svc->>Repo: findSolicitudForUpdate(codigoSolicitud)
        Repo->>DB: SELECT s.*, pb.flg_quiebre FROM certificacion_compras.solicitud_oc_bolsa s<br>INNER JOIN obras.planobra_bolsa pb ON s.itemplan_bolsa = pb.itemplan<br>WHERE s.codigo_solicitud = :codigoSolicitud FOR UPDATE
        DB-->>Repo: SolicitudBolsaEntity (Pessimistic Lock adquirido)
        
        Svc->>Svc: Valida: ¿pb.flg_quiebre == 1? (RN-MAS-024)
        alt flg_quiebre == 0 (Ya liberada previamente)
            Svc-->>Ctrl: Lanza IllegalStateException(MSG-MAS-OCG-013)
            Ctrl-->>GW: HTTP 409 Conflict
            GW-->>Modal: Notifica conflicto de estado
            Modal-->>UI: Cierra modal y refresca grilla reactiva
        else flg_quiebre == 1 (Válido para liberación)
            Svc->>DB: UPDATE obras.planobra_bolsa<br>SET flg_quiebre = 0, fecha_liberacion = NOW(), usuario_liberacion = :username<br>WHERE itemplan = :itemplanBolsa
            
            Svc->>DB: UPDATE certificacion_compras.solicitud_oc_bolsa<br>SET estado = 1, tipo_movimiento = 5, fecha_modificacion = NOW(), usuario_modificacion = :username<br>WHERE codigo_solicitud = :codigoSolicitud
            
            Svc->>DB: INSERT INTO certificacion_compras.log_solicitud_oc_bolsa<br>(codigo_solicitud, itemplan_bolsa, estado, tipo_movimiento, comentario, usuario_registro, fecha_registro)<br>VALUES (:codigoSolicitud, :itemplanBolsa, 1, 5, :comentario, :username, NOW())
            
            Svc->>DB: INSERT INTO certificacion_compras.log_bandeja_quiebres_bolsa<br>(itemplan_bolsa, codigo_solicitud, flg_accion, observacion, usuario_accion, fecha_accion)<br>VALUES (:itemplanBolsa, :codigoSolicitud, 2, :comentario, :username, NOW())
            
            DB-->>Svc: Mutaciones exitosas (Commit transaccional)
        end
    end

    Note over Svc, UI: 3. Respuesta Exitosa y Feedback Reactivo
    Svc-->>Ctrl: LiberarQuiebreBolsaResponse (código 200 OK)
    Ctrl-->>GW: HTTP 200 OK + Payload JSON
    GW-->>Modal: HTTP 200 OK
    Modal->>UI: Emite evento 'onLiberacionCompletada' y cierra diálogo
    UI->>UI: Muestra Toast de éxito con mensaje oficial MSG-MAS-OCG-012
    UI->>UI: Remueve reactivamente la fila de la grilla sin recargar toda la página
    UI-->>Operador: Visualiza la grilla actualizada con la bolsa liberada reintegrada al flujo regular
```

---

## 3. Contratos de API (OpenAPI 3.0.3)

```yaml
openapi: 3.0.3
info:
  title: API de Liberación Transaccional de Quiebres - ms-obras-mas-despliegue
  version: 1.0.0
  description: >
    Endpoint transaccional para ejecutar el dictamen resolutivo de levantamiento
    de retención por quiebre presupuestal sobre solicitudes de bolsa de OC grupal.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar:
    post:
      summary: Dictaminar y liberar solicitud de bolsa en quiebre presupuestal
      operationId: liberarSolicitudEnQuiebre
      tags:
        - Bandeja de Quiebres
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:quiebre:liberar
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LiberarQuiebreBolsaRequest'
            example:
              codigoSolicitud: "SOL-OCG-2026-0041"
              comentario: "Se amplió asignación presupuestal PEP 2 en SAP mediante reserva MIGO-99824. Aprobado Finanzas."
      responses:
        '200':
          description: Solicitud liberada exitosamente. Se restableció al estado PENDIENTE.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LiberarQuiebreBolsaResponse'
              example:
                codigoSolicitud: "SOL-OCG-2026-0041"
                itemplanBolsa: "PLAN_OBRA_BOLSA_2026_001"
                estadoNuevo: 1
                estadoDescripcion: "PENDIENTE"
                tipoMovimiento: 5
                tipoMovimientoDescripcion: "LIBERACION_QUIEBRE"
                fechaLiberacion: "2026-11-11T19:45:00Z"
                usuarioLiberacion: "calvarado"
                mensaje: "La solicitud ha sido liberada exitosamente."
        '400':
          description: Datos de entrada inválidos o faltantes.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:45:01Z"
                status: 400
                error: "Bad Request"
                message: "El código de solicitud es obligatorio y no puede estar vacío."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar"
        '404':
          description: Solicitud no encontrada en base de datos.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:45:02Z"
                status: 404
                error: "Not Found"
                message: "No se encontró la solicitud de bolsa especificada."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar"
        '409':
          description: Conflicto de estado de negocio (solicitud no se encuentra en quiebre).
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:45:03Z"
                status: 409
                error: "Conflict"
                message: "La solicitud no se encuentra en estado de retención por quiebre presupuestal."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar"
        '500':
          description: Error interno al procesar la transacción en base de datos.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:45:04Z"
                status: 500
                error: "Internal Server Error"
                message: "Error interno al procesar la transacción. Intente nuevamente."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar"

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.telefónica.com.pe/oauth/authorize
          tokenUrl: https://auth.telefónica.com.pe/oauth/token
          scopes:
            mas_despliegue:solicitud_oc_grupal:quiebre:liberar: Permiso para dictaminar y liberar quiebres de solicitudes de bolsa
  schemas:
    LiberarQuiebreBolsaRequest:
      type: object
      required:
        - codigoSolicitud
      properties:
        codigoSolicitud:
          type: string
          pattern: '^SOL-OCG-\d{4}-\d{4,8}$'
          description: Identificador único de la solicitud de bolsa de orden de compra grupal
          example: "SOL-OCG-2026-0041"
        comentario:
          type: string
          maxLength: 500
          description: Justificación o número de reserva SAP de saneamiento presupuestal
          example: "Se amplió saldo PEP en SAP. Bolsa regularizada."
    LiberarQuiebreBolsaResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-OCG-2026-0041"
        itemplanBolsa:
          type: string
          example: "PLAN_OBRA_BOLSA_2026_001"
        estadoNuevo:
          type: integer
          example: 1
        estadoDescripcion:
          type: string
          example: "PENDIENTE"
        tipoMovimiento:
          type: integer
          example: 5
        tipoMovimientoDescripcion:
          type: string
          example: "LIBERACION_QUIEBRE"
        fechaLiberacion:
          type: string
          format: date-time
          example: "2026-11-11T19:45:00Z"
        usuarioLiberacion:
          type: string
          example: "calvarado"
        mensaje:
          type: string
          example: "La solicitud ha sido liberada exitosamente."
    ErrorResponse:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        status:
          type: integer
        error:
          type: string
        message:
          type: string
        path:
          type: string
```

---

## 4. Modelado de Datos y Persistencia DDL (PostgreSQL Aurora)

### 4.1. Sentencias DDL de Actualización de Esquema y Tablas de Auditoría

```sql
-- ============================================================================
-- Esquema: obras
-- Actualización de columnas de control de quiebre en obras.planobra_bolsa
-- ============================================================================
ALTER TABLE obras.planobra_bolsa
  ADD COLUMN IF NOT EXISTS flg_quiebre SMALLINT DEFAULT 0 NOT NULL,
  ADD COLUMN IF NOT EXISTS motivo_quiebre_id INTEGER NULL,
  ADD COLUMN IF NOT EXISTS comentario_quiebre VARCHAR(500) NULL,
  ADD COLUMN IF NOT EXISTS fecha_desvio TIMESTAMP WITH TIME ZONE NULL,
  ADD COLUMN IF NOT EXISTS usuario_desvio VARCHAR(50) NULL,
  ADD COLUMN IF NOT EXISTS fecha_liberacion TIMESTAMP WITH TIME ZONE NULL,
  ADD COLUMN IF NOT EXISTS usuario_liberacion VARCHAR(50) NULL;

COMMENT ON COLUMN obras.planobra_bolsa.flg_quiebre IS 'Indicador de quiebre presupuestal: 0 = Normal / Liberado, 1 = Retenido en quiebre';
COMMENT ON COLUMN obras.planobra_bolsa.fecha_liberacion IS 'Fecha y hora en que se dictaminó la liberación de la bolsa';
COMMENT ON COLUMN obras.planobra_bolsa.usuario_liberacion IS 'Identificador del usuario que ejecutó la liberación transaccional';

-- Índice para optimizar consultas de filtrado en bandeja de quiebres
CREATE INDEX IF NOT EXISTS idx_planobra_bolsa_quiebre 
  ON obras.planobra_bolsa (flg_quiebre, fecha_registro DESC)
  WHERE flg_quiebre = 1;

-- ============================================================================
-- Esquema: certificacion_compras
-- Tabla inmutable de log para auditoría resolutiva de quiebres
-- ============================================================================
CREATE TABLE IF NOT EXISTS certificacion_compras.log_bandeja_quiebres_bolsa (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan_bolsa VARCHAR(30) NOT NULL,
    codigo_solicitud VARCHAR(50) NOT NULL,
    flg_accion SMALLINT NOT NULL, -- 1: Retención Quiebre, 2: Liberación Quiebre, 3: Rechazo
    observacion VARCHAR(500),
    usuario_accion VARCHAR(50) NOT NULL,
    fecha_accion TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
    ip_origen VARCHAR(45) NULL,
    CONSTRAINT fk_log_quiebre_solicitud 
      FOREIGN KEY (codigo_solicitud) 
      REFERENCES certificacion_compras.solicitud_oc_bolsa(codigo_solicitud)
      ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_log_quiebres_solicitud 
  ON certificacion_compras.log_bandeja_quiebres_bolsa (codigo_solicitud, fecha_accion DESC);

COMMENT ON TABLE certificacion_compras.log_bandeja_quiebres_bolsa IS 'Bitácora inmutable de eventos de retención, liberación y resolución en la bandeja de quiebres';
```

---

## 5. Lógica de Negocio y Transaccionalidad (Spring Boot 3 / Java 21)

### 5.1. DTOs Inmutables con Java 21 Records

```java
package com.telefonica.masdespliegue.compras.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import java.time.OffsetDateTime;

public final class LiberacionQuiebreDTOs {

    private LiberacionQuiebreDTOs() {}

    @Schema(description = "Payload para dictaminar la liberación transaccional de una solicitud en quiebre")
    public record LiberarQuiebreBolsaRequest(
        @NotBlank(message = "El código de solicitud es obligatorio.")
        @Pattern(regexp = "^SOL-OCG-\\d{4}-\\d{4,8}$", message = "Formato de código de solicitud no válido.")
        @Schema(description = "Identificador de la solicitud", example = "SOL-OCG-2026-0041")
        String codigoSolicitud,

        @Size(max = 500, message = "El comentario no debe superar los 500 caracteres.")
        @Schema(description = "Justificación o referencia de regularización SAP", example = "Presupuesto incrementado vía MIGO-99824.")
        String comentario
    ) {}

    @Schema(description = "Resultado del dictamen resolutivo de liberación")
    public record LiberarQuiebreBolsaResponse(
        String codigoSolicitud,
        String itemplanBolsa,
        Integer estadoNuevo,
        String estadoDescripcion,
        Integer tipoMovimiento,
        String tipoMovimientoDescripcion,
        OffsetDateTime fechaLiberacion,
        String usuarioLiberacion,
        String mensaje
    ) {}
}
```

### 5.2. Capa de Servicio Transaccional (`@Transactional`) con Bloqueo Pesimista

```java
package com.telefonica.masdespliegue.compras.service.impl;

import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaRequest;
import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaResponse;
import com.telefonica.masdespliegue.compras.entity.PlanObraBolsaEntity;
import com.telefonica.masdespliegue.compras.entity.SolicitudOcBolsaEntity;
import com.telefonica.masdespliegue.compras.exception.BusinessConflictException;
import com.telefonica.masdespliegue.compras.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.compras.repository.LogBandejaQuiebresBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.LogSolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.PlanObraBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.service.LiberarQuiebreBolsaService;
import io.micrometer.core.annotation.Timed;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;

@Slf4j
@Service
@RequiredArgsConstructor
public class LiberarQuiebreBolsaServiceImpl implements LiberarQuiebreBolsaService {

    private static final int ESTADO_PENDIENTE = 1;
    private static final int TIPO_MOV_LIBERACION = 5;
    private static final short ACCION_LIBERADO_LOG = 2;
    private static final String MSG_EXITO = "La solicitud ha sido liberada exitosamente.";
    private static final String MSG_CONFLICTO_NO_QUIEBRE = "La solicitud no se encuentra en estado de retención por quiebre presupuestal.";

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final PlanObraBolsaRepository planObraBolsaRepository;
    private final LogSolicitudOcBolsaRepository logSolicitudRepository;
    private final LogBandejaQuiebresBolsaRepository logQuiebresRepository;

    @Override
    @Timed(value = "mas_despliegue.quiebres.liberar.time", description = "Tiempo de ejecución de liberación transaccional de quiebres")
    @Transactional(
        isolation = Isolation.READ_COMMITTED,
        rollbackFor = Exception.class
    )
    public LiberarQuiebreBolsaResponse liberarSolicitudEnQuiebre(LiberarQuiebreBolsaRequest request, String username) {
        log.info("Iniciando dictamen de liberación para solicitud: {} por usuario: {}", request.codigoSolicitud(), username);

        // 1. Adquisición de bloqueo pesimista sobre la solicitud
        SolicitudOcBolsaEntity solicitud = solicitudRepository.findByCodigoSolicitudForUpdate(request.codigoSolicitud())
            .orElseThrow(() -> new ResourceNotFoundException("No se encontró la solicitud de bolsa: " + request.codigoSolicitud()));

        // 2. Bloqueo y verificación de la bolsa matriz asociada
        PlanObraBolsaEntity bolsa = planObraBolsaRepository.findByItemplanForUpdate(solicitud.getItemplanBolsa())
            .orElseThrow(() -> new ResourceNotFoundException("No se encontró la bolsa asociada: " + solicitud.getItemplanBolsa()));

        // 3. Validación de Negocio (RN-MAS-024): Debe retener bandera de quiebre activa
        if (bolsa.getFlgQuiebre() == null || bolsa.getFlgQuiebre() != 1) {
            log.warn("Conflicto: La bolsa {} no retiene flg_quiebre = 1 (Valor actual: {}). Liberación rechazada.", 
                bolsa.getItemplan(), bolsa.getFlgQuiebre());
            throw new BusinessConflictException(MSG_CONFLICTO_NO_QUIEBRE);
        }

        OffsetDateTime ahora = OffsetDateTime.now();

        // 4. Mutación en obras.planobra_bolsa
        bolsa.setFlgQuiebre((short) 0);
        bolsa.setFechaLiberacion(ahora);
        bolsa.setUsuarioLiberacion(username);
        planObraBolsaRepository.save(bolsa);

        // 5. Mutación en certificacion_compras.solicitud_oc_bolsa
        solicitud.setEstado(ESTADO_PENDIENTE);
        solicitud.setTipoMovimiento(TIPO_MOV_LIBERACION);
        solicitud.setFechaModificacion(ahora);
        solicitud.setUsuarioModificacion(username);
        solicitudRepository.save(solicitud);

        // 6. Registro inmutable en log_solicitud_oc_bolsa
        logSolicitudRepository.insertarLog(
            solicitud.getCodigoSolicitud(),
            solicitud.getItemplanBolsa(),
            ESTADO_PENDIENTE,
            TIPO_MOV_LIBERACION,
            request.comentario(),
            username,
            ahora
        );

        // 7. Registro inmutable en log_bandeja_quiebres_bolsa
        logQuiebresRepository.insertarLogQuiebre(
            bolsa.getItemplan(),
            solicitud.getCodigoSolicitud(),
            ACCION_LIBERADO_LOG,
            request.comentario(),
            username,
            ahora
        );

        log.info("Liberación transaccional culminada exitosamente para solicitud: {} y bolsa: {}", 
            solicitud.getCodigoSolicitud(), bolsa.getItemplan());

        return new LiberarQuiebreBolsaResponse(
            solicitud.getCodigoSolicitud(),
            bolsa.getItemplan(),
            ESTADO_PENDIENTE,
            "PENDIENTE",
            TIPO_MOV_LIBERACION,
            "LIBERACION_QUIEBRE",
            ahora,
            username,
            MSG_EXITO
        );
    }
}
```

### 5.3. Controlador REST con Anotaciones OpenAPI y Spring Security

```java
package com.telefonica.masdespliegue.compras.controller;

import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaRequest;
import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaResponse;
import com.telefonica.masdespliegue.compras.service.LiberarQuiebreBolsaService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres")
@RequiredArgsConstructor
@Tag(name = "Bandeja de Quiebres", description = "Endpoints para la gestión resolutiva de solicitudes en quiebre presupuestal")
public class LiberarQuiebreBolsaController {

    private final LiberarQuiebreBolsaService liberarService;

    @PostMapping("/liberar")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:liberar') or hasAnyRole('ROLE_ANALISTA_GETEC', 'ROLE_SUPERVISOR_FINANZAS', 'ROLE_ADMINISTRADOR')")
    @Operation(summary = "Dictamina la liberación transaccional de una solicitud en quiebre presupuestal")
    public ResponseEntity<LiberarQuiebreBolsaResponse> liberarSolicitud(
        @Valid @RequestBody LiberarQuiebreBolsaRequest request,
        @AuthenticationPrincipal Jwt jwt
    ) {
        String username = jwt.getClaimAsString("preferred_username");
        if (username == null || username.isBlank()) {
            username = jwt.getSubject();
        }

        LiberarQuiebreBolsaResponse response = liberarService.liberarSolicitudEnQuiebre(request, username);
        return ResponseEntity.ok(response);
    }
}
```

---

## 6. Seguridad y Autorización

* **Protocolo de Seguridad:** OAuth 2.0 Resource Server con tokens JWT firmados asimétricamente por AWS Cognito User Pool o Keycloak.
* **Scope Obligatorio:** `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`.
* **Roles RBAC Mapeados:**
  * `ROLE_ANALISTA_GETEC`: Analista de compras y finanzas facultado para tramitar la subsanación.
  * `ROLE_SUPERVISOR_FINANZAS`: Supervisor del área con facultad de dictamen excepcional.
  * `ROLE_ADMINISTRADOR`: Administrador central de la plataforma Más Despliegue.
* **Trazabilidad en JWT Claims:**
  * `sub`: Identificador de sujeto o UUID del usuario autenticado.
  * `preferred_username`: Identificador corporativo (ej: `calvarado`).
  * `roles`: Lista de roles asignados en el Identity Provider.

---

## 7. Estrategia de Pruebas Automatizadas

### 7.1. Prueba Unitaria con JUnit 5 y Mockito

```java
package com.telefonica.masdespliegue.compras.service;

import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaRequest;
import com.telefonica.masdespliegue.compras.dto.LiberacionQuiebreDTOs.LiberarQuiebreBolsaResponse;
import com.telefonica.masdespliegue.compras.entity.PlanObraBolsaEntity;
import com.telefonica.masdespliegue.compras.entity.SolicitudOcBolsaEntity;
import com.telefonica.masdespliegue.compras.exception.BusinessConflictException;
import com.telefonica.masdespliegue.compras.repository.LogBandejaQuiebresBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.LogSolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.PlanObraBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.service.impl.LiberarQuiebreBolsaServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class LiberarQuiebreBolsaServiceTest {

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private PlanObraBolsaRepository planObraBolsaRepository;

    @Mock
    private LogSolicitudOcBolsaRepository logSolicitudRepository;

    @Mock
    private LogBandejaQuiebresBolsaRepository logQuiebresRepository;

    @InjectMocks
    private LiberarQuiebreBolsaServiceImpl service;

    @Test
    @DisplayName("Debe liberar exitosamente una solicitud con flg_quiebre = 1 y retornar estado PENDIENTE")
    void debeLiberarExitosamenteSolicitudEnQuiebre() {
        // Arrange
        String codigoSolicitud = "SOL-OCG-2026-0041";
        String itemplanBolsa = "PLAN_OBRA_BOLSA_2026_001";
        String username = "calvarado";

        SolicitudOcBolsaEntity solicitudMock = new SolicitudOcBolsaEntity();
        solicitudMock.setCodigoSolicitud(codigoSolicitud);
        solicitudMock.setItemplanBolsa(itemplanBolsa);
        solicitudMock.setEstado(3); // Estado Quiebre

        PlanObraBolsaEntity bolsaMock = new PlanObraBolsaEntity();
        bolsaMock.setItemplan(itemplanBolsa);
        bolsaMock.setFlgQuiebre((short) 1);

        when(solicitudRepository.findByCodigoSolicitudForUpdate(codigoSolicitud)).thenReturn(Optional.of(solicitudMock));
        when(planObraBolsaRepository.findByItemplanForUpdate(itemplanBolsa)).thenReturn(Optional.of(bolsaMock));

        LiberarQuiebreBolsaRequest request = new LiberarQuiebreBolsaRequest(codigoSolicitud, "Regularizado en SAP");

        // Act
        LiberarQuiebreBolsaResponse response = service.liberarSolicitudEnQuiebre(request, username);

        // Assert
        assertNotNull(response);
        assertEquals(codigoSolicitud, response.codigoSolicitud());
        assertEquals(1, response.estadoNuevo());
        assertEquals("PENDIENTE", response.estadoDescripcion());
        assertEquals(5, response.tipoMovimiento());
        assertEquals((short) 0, bolsaMock.getFlgQuiebre());
        assertEquals(username, bolsaMock.getUsuarioLiberacion());

        verify(planObraBolsaRepository, times(1)).save(bolsaMock);
        verify(solicitudRepository, times(1)).save(solicitudMock);
        verify(logSolicitudRepository, times(1)).insertarLog(any(), any(), eq(1), eq(5), any(), eq(username), any());
        verify(logQuiebresRepository, times(1)).insertarLogQuiebre(any(), any(), eq((short) 2), any(), eq(username), any());
    }

    @Test
    @DisplayName("Debe lanzar BusinessConflictException si la bolsa ya tenía flg_quiebre = 0")
    void debeFallarSiBolsaYaEstabaLiberada() {
        // Arrange
        String codigoSolicitud = "SOL-OCG-2026-0041";
        String itemplanBolsa = "PLAN_OBRA_BOLSA_2026_001";

        SolicitudOcBolsaEntity solicitudMock = new SolicitudOcBolsaEntity();
        solicitudMock.setCodigoSolicitud(codigoSolicitud);
        solicitudMock.setItemplanBolsa(itemplanBolsa);

        PlanObraBolsaEntity bolsaMock = new PlanObraBolsaEntity();
        bolsaMock.setItemplan(itemplanBolsa);
        bolsaMock.setFlgQuiebre((short) 0); // Ya liberada

        when(solicitudRepository.findByCodigoSolicitudForUpdate(codigoSolicitud)).thenReturn(Optional.of(solicitudMock));
        when(planObraBolsaRepository.findByItemplanForUpdate(itemplanBolsa)).thenReturn(Optional.of(bolsaMock));

        LiberarQuiebreBolsaRequest request = new LiberarQuiebreBolsaRequest(codigoSolicitud, "Intento duplicado");

        // Act & Assert
        assertThrows(BusinessConflictException.class, () -> service.liberarSolicitudEnQuiebre(request, "usuario2"));

        verify(planObraBolsaRepository, never()).save(any());
        verify(solicitudRepository, never()).save(any());
    }
}
```

---

## 8. Observabilidad, Métricas y Logs

* **Métrica de Negocio (Micrometer):**
  * `mas_despliegue.quiebres.liberar.time`: Histograma de latencia de ejecución transaccional.
  * Tag de dimensionamiento: `estado=exito`, `estado=error_conflicto`.
* **Logging Estructurado (JSON):**
  * Inclusión obligatoria de variables en MDC:
    * `traceId` y `spanId` propagados por OpenTelemetry y AWS X-Ray.
    * `codigoSolicitud`: `SOL-OCG-2026-0041`.
    * `itemplanBolsa`: `PLAN_OBRA_BOLSA_2026_001`.
    * `usuario`: `calvarado`.
* **Alarmas CloudWatch:**
  * Alerta de umbral si la tasa de errores HTTP 500 en `/quiebres/liberar` excede el 1% en una ventana de 5 minutos.
  * Alerta si el tiempo de retención de bloqueo pesimista supera los 2 segundos continuos.

---

## 9. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Cumplimiento en HU-MAS-094 |
| :--- | :--- | :--- |
| **Gobierno API** | RESTful POST, Versionamiento `/api/v1/`, OpenAPI 3.0, DTOs inmutables con validación de expresiones regulares. | **100% CUMPLE** |
| **CoE Seguridad** | Principio de Menor Privilegio, RBAC con scopes específicos, bloqueo contra ejecución no autorizada, sanitización de cadenas. | **100% CUMPLE** |
| **CoE Arquitectura** | Separación en capas (Controller-Service-Repository), aislamiento de dominios (Bounded Context `certificacion_compras`), persistencia transaccional ACID. | **100% CUMPLE** |
| **CoE Observabilidad** | Instrumentación con Micrometer, logs JSON estructurados con traceId y correlationId, tags de métricas por operación. | **100% CUMPLE** |
| **DevSecOps** | Cobertura unitaria superior al 85%, bloqueo pesimista para evitar colisiones de concurrencia y validación estricta de parámetros. | **100% CUMPLE** |

---

## 10. Tareas de Implementación y Estimación de Esfuerzo

* **Puntos de Historia:** `8.00 SP`
* **Horas Estimadas:** `24.00 horas`

| ID Tarea | Tipo | Descripción de la Tarea | Horas Estimadas |
| :--- | :--- | :--- | :---: |
| `TSK-MAS-094-01` | Backend | Creación de endpoints REST, DTOs Java 21 Records y configuración OpenAPI 3.0. | 4.0 h |
| `TSK-MAS-094-02` | Backend | Implementación de lógica transaccional `@Transactional` con bloqueo pesimista `FOR UPDATE` en repositorio. | 6.0 h |
| `TSK-MAS-094-03` | Backend | Actualización de persistencia en `planobra_bolsa` e inserción en tablas de bitácora y auditoría inmutable. | 4.0 h |
| `TSK-MAS-094-04` | Frontend | Construcción de diálogo modal interactivo `dlgConfirmarLiberacion` en Angular 18 con MatDialog. | 4.0 h |
| `TSK-MAS-094-05` | Frontend | Integración con API de backend, manejo de estados reactivos con Signals, spinner y toasts. | 3.0 h |
| `TSK-MAS-094-06` | Testing/QA | Pruebas unitarias JUnit 5 con Mockito, pruebas de concurrencia simuladas y validación E2E. | 3.0 h |
| **TOTAL** | | **Esfuerzo Consolidado de la Historia** | **24.0 h** |

