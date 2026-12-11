---
id: HU-FIJ-230
title: "Especificación Técnica: Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-230 — Especificación Técnica: Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::liquiSolHabPresuMadre` (Ruta `/liquiSolHabPresuMadre`, Permiso DB `406`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica responde a los lineamientos del CoE de Arquitectura Cloud y al arquetipo Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Reactive Forms / MatDialog / Signals | Diálogos modales desacoplados, máscara de validación reactiva de PEP1, prevención de doble submit y feedback inmediato con modales de éxito interactivos. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Terminación TLS 1.3, validación de firma JWT (RS256), validación de scope OAuth2, rate limiting e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Security, Spring Data JPA, gestión transaccional declarativa ACID y productor Kafka MSK. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para actualización atómica de solicitud a `ATENDIDO`, imputación de PEP1 en `itemplan_madre` e inserción en `solicitud_orden_compra_madre`. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación desacoplada del evento de integración de dominio `fija.obras-publicas.habilitacion-presupuestal-liquidada.v1`. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:habilitacion_presupuestal:settle`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Perfiles Técnicos Autorizados:**
  * `PLANESTRATEGICA_CONTROLADOR` (ID `112`, scope `fija:plan:control`)
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`)
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`)
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`)
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`)
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido terminantemente con retorno `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/habilitacion-presupuestal")
@RequiredArgsConstructor
@Validated
public class HabilitacionPresupuestalLiquidacionController {

    private final HabilitacionPresupuestalLiquidacionService liquidacionService;

    @PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:settle')")
    @PutMapping("/{id}/liquidar")
    public ResponseEntity<SolicitudLiquidadaResponseDTO> liquidarSolicitud(
            @PathVariable @Positive(message = "El identificador de solicitud debe ser positivo") Long id,
            @RequestBody @Valid LiquidarSolicitudPresupuestalRequestDTO request,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        String usuario = jwt.getClaimAsString("preferred_username");

        return ResponseEntity.ok(liquidacionService.liquidarSolicitud(id, request.pep1().trim().toUpperCase(), usuario));
    }

    private void validarClaimsSegmento(Jwt jwt) {
        String segmento = jwt.getClaimAsString("custom:segmento");
        if (!"FIJA".equalsIgnoreCase(segmento)) {
            throw new AccessDeniedException("Segmento de red no autorizado para esta operación");
        }
    }
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Endpoint: Liquidación con Asignación de PEP1 y Disparo de OC (PUT)

```http
PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/liquidar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: 7a8b9c0d-1234-5678-9abc-def012345678
```

#### OpenAPI 3.0 YAML Definition:
```yaml
paths:
  /api/v1/obras-publicas/habilitacion-presupuestal/{id}/liquidar:
    put:
      summary: Liquidar solicitud presupuestal, asignar PEP1 y disparar Solicitud de Orden de Compra
      description: Endpoint transaccional ACID que valida estado GESTIONADO, sintaxis de PEP1, ausencia de Solicitud de OC previa, transiciona a ATENDIDO, imputa PEP1 en Itemplan Madre y genera la Solicitud de OC en estado PENDIENTE.
      operationId: liquidarSolicitudPresupuestal
      security:
        - OAuth2Bearer:
            - fija:habilitacion_presupuestal:settle
      parameters:
        - name: id
          in: path
          required: true
          description: Identificador numérico único de la solicitud
          schema:
            type: integer
            format: int64
            example: 1042
        - name: X-Correlation-ID
          in: header
          required: false
          schema:
            type: string
            format: uuid
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LiquidarSolicitudPresupuestalRequestDTO'
      responses:
        '200':
          description: Solicitud liquidada exitosamente con PEP1 y Solicitud de OC generada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SolicitudLiquidadaResponseDTO'
        '400':
          description: Error de validación en parámetros o formato inválido de PEP1 (MSG-FIJ-673 / MSG-FIJ-674)
        '403':
          description: Acceso denegado por falta de scope o perfil no autorizado (MSG-FIJ-692)
        '404':
          description: Solicitud presupuestal no encontrada
        '409':
          description: Conflicto de estado (no está en GESTIONADO o ya posee Solicitud de OC previa - MSG-FIJ-675)
        '500':
          description: Error interno del servidor durante la transacción
```

---

## 4. DTOs y Modelos de Transferencia (Java 21 Records)

```java
package com.telefonica.fija.obraspublicas.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import java.math.BigDecimal;
import java.time.LocalDateTime;

public final class HabilitacionPresupuestalDTOs {

    private HabilitacionPresupuestalDTOs() {}

    public record LiquidarSolicitudPresupuestalRequestDTO(
        @NotBlank(message = "MSG-FIJ-673")
        @Pattern(
            regexp = "^[A-Za-z0-9]{1,4}(-[A-Za-z0-9]{2,6}){2,5}$",
            message = "MSG-FIJ-674"
        )
        String pep1
    ) {}

    public record SolicitudLiquidadaResponseDTO(
        Long id,
        String codigoSolicitud,
        String itemplanMadre,
        String pep1,
        String estado,
        Long solicitudOcId,
        BigDecimal montoObra,
        String usuarioAtencion,
        LocalDateTime fechaAtencion,
        String mensaje
    ) {}
}
```

---

## 5. Capa de Servicios y Lógica Transaccional (Spring Boot 3 / ACID)

```java
package com.telefonica.fija.obraspublicas.service;

import com.telefonica.fija.obraspublicas.dto.HabilitacionPresupuestalDTOs.*;
import com.telefonica.fija.obraspublicas.entity.SolicitudHabilitacionPresupuestal;
import com.telefonica.fija.obraspublicas.entity.ItemplanMadre;
import com.telefonica.fija.obraspublicas.entity.SolicitudOrdenCompraMadre;
import com.telefonica.fija.obraspublicas.exception.*;
import com.telefonica.fija.obraspublicas.repository.*;
import com.telefonica.fija.obraspublicas.event.HabilitacionPresupuestalEventProducer;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;

@Service
@RequiredArgsConstructor
@Slf4j
public class HabilitacionPresupuestalLiquidacionService {

    private final SolicitudHabilitacionPresupuestalRepository solicitudRepository;
    private final ItemplanMadreRepository itemplanMadreRepository;
    private final SolicitudOrdenCompraMadreRepository solicitudOcRepository;
    private final SolicitudHabilitacionPresupuestalLogRepository logRepository;
    private final HabilitacionPresupuestalEventProducer eventProducer;

    @Transactional(isolation = Isolation.READ_COMMITTED, timeout = 10)
    public SolicitudLiquidadaResponseDTO liquidarSolicitud(Long id, String pep1, String usuario) {
        log.info("Iniciando liquidación de solicitud presupuestal id={}, PEP1={}, usuario={}", id, pep1, usuario);

        // 1. Obtener solicitud con bloqueo pesimista/optimista
        SolicitudHabilitacionPresupuestal solicitud = solicitudRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Solicitud presupuestal no encontrada con ID: " + id));

        // 2. Validar que se encuentre en estado GESTIONADO
        if (!"GESTIONADO".equalsIgnoreCase(solicitud.getEstado())) {
            log.warn("Transición rechazada: Solicitud id={} se encuentra en estado {}", id, solicitud.getEstado());
            throw new BusinessException("MSG-FIJ-672", "Solo puede liquidar solicitudes que se encuentren en estado GESTIONADO");
        }

        String itemplanMadreCod = solicitud.getItemplanMadre();

        // 3. Validar elegibilidad de la obra macro (RN-FIJ-020)
        ItemplanMadre itemplanMadre = itemplanMadreRepository.findByItemplanMadre(itemplanMadreCod)
                .orElseThrow(() -> new BusinessException("MSG-FIJ-675", "No se encontró el Itemplan Madre asociado: " + itemplanMadreCod));

        if (!"Registrado".equalsIgnoreCase(itemplanMadre.getEstado())) {
            throw new BusinessException("MSG-FIJ-675", "El Itemplan Madre no se encuentra en estado Registrado");
        }

        // 4. Validar que no cuente con Solicitud de OC previa (RN-FIJ-018)
        if (solicitudOcRepository.existsByItemplanMadre(itemplanMadreCod)) {
            log.warn("Conflicto detectado: Itemplan Madre {} ya registra Solicitud de OC previa", itemplanMadreCod);
            throw new ConflictException("MSG-FIJ-675", "No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa.");
        }

        LocalDateTime ahora = LocalDateTime.now();

        // 5. Transicionar estado de solicitud a ATENDIDO (RN-FIJ-002, RN-FIJ-018)
        solicitud.setEstado("ATENDIDO");
        solicitud.setPep1(pep1);
        solicitud.setUsuarioAtencion(usuario);
        solicitud.setFechaAtencion(ahora);
        solicitudRepository.save(solicitud);

        // 6. Imputar PEP1 en Itemplan Madre
        itemplanMadre.setPep1(pep1);
        itemplanMadreRepository.save(itemplanMadre);

        // 7. Generar Solicitud de Orden de Compra en estado PENDIENTE ante SAP ERP (RN-FIJ-019)
        SolicitudOrdenCompraMadre solicitudOc = SolicitudOrdenCompraMadre.builder()
                .itemplanMadre(itemplanMadreCod)
                .pep1(pep1)
                .montoOc(itemplanMadre.getMontoPresupuestal())
                .moneda("PEN")
                .tipoSolicitud("CREACION")
                .origen("HABILITACION_PRESUPUESTAL")
                .estado("PENDIENTE")
                .usuarioCreacion(usuario)
                .fechaCreacion(ahora)
                .build();
        solicitudOcRepository.save(solicitudOc);

        // 8. Registrar auditoría inmutable
        logRepository.registrarLog(id, "GESTIONADO", "ATENDIDO", usuario, "LIQUIDACION_CON_PEP1",
                "Asignación de Elemento PEP1: " + pep1 + " y disparo automático de Solicitud de OC ID: " + solicitudOc.getId());

        // 9. Publicar evento en Kafka MSK
        eventProducer.publicarLiquidacionExitosa(solicitud, itemplanMadre, solicitudOc);

        log.info("Liquidación completada exitosamente. Solicitud id={}, SolicitudOC id={}", id, solicitudOc.getId());

        return new SolicitudLiquidadaResponseDTO(
                solicitud.getId(),
                solicitud.getCodigoSolicitud(),
                solicitud.getItemplanMadre(),
                solicitud.getPep1(),
                solicitud.getEstado(),
                solicitudOc.getId(),
                itemplanMadre.getMontoPresupuestal(),
                solicitud.getUsuarioAtencion(),
                solicitud.getFechaAtencion(),
                "Se liquidó con éxito la solicitud"
        );
    }
}
```

---

## 6. Modelo de Datos PostgreSQL Aurora Serverless v2

```sql
-- Actualización atómica de la solicitud condicionada al estado GESTIONADO
UPDATE solicitud_habilitacion_presupuestal
SET estado = 'ATENDIDO',
    pep1 = :pep1,
    usuario_atencion = :usuario,
    fecha_atencion = NOW(),
    updated_at = NOW()
WHERE id = :id
  AND estado = 'GESTIONADO';

-- Imputación de PEP1 en el expediente Itemplan Madre
UPDATE itemplan_madre
SET pep1 = :pep1,
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- Creación automática de Solicitud de Orden de Compra ante SAP ERP
INSERT INTO solicitud_orden_compra_madre (
    itemplan_madre,
    pep1,
    monto_oc,
    moneda,
    tipo_solicitud,
    origen,
    estado,
    usuario_creacion,
    fecha_creacion
) VALUES (
    :itemplanMadre,
    :pep1,
    :montoObra,
    'PEN',
    'CREACION',
    'HABILITACION_PRESUPUESTAL',
    'PENDIENTE',
    :usuario,
    NOW()
);

-- Registro inmutable en log de auditoría
INSERT INTO solicitud_habilitacion_presupuestal_log (
    id_solicitud,
    estado_anterior,
    estado_nuevo,
    usuario,
    accion,
    comentario,
    fecha
) VALUES (
    :id,
    'GESTIONADO',
    'ATENDIDO',
    :usuario,
    'LIQUIDACION_CON_PEP1',
    CONCAT('Asignación de Elemento PEP1: ', :pep1, ' y generación de Solicitud de OC'),
    NOW()
);

-- Índices estratégicos para optimización de consultas
CREATE INDEX IF NOT EXISTS idx_shp_estado_itemplan 
    ON solicitud_habilitacion_presupuestal (estado, itemplan_madre);

CREATE INDEX IF NOT EXISTS idx_socm_itemplan 
    ON solicitud_orden_compra_madre (itemplan_madre);
```

---

## 7. Eventos de Dominio e Integración Asíncrona (Apache Kafka MSK)

### 7.1 Especificación del Tópico Kafka
* **Topic Name:** `fija.obras-publicas.habilitacion-presupuestal-liquidada.v1`
* **Message Key:** `itemplanMadre` (Garantiza orden de partición por expediente macro)
* **Particiones:** 6
* **Replication Factor:** 3 (In-sync replicas = 2)

### 7.2 Schema Avro del Evento
```json
{
  "type": "record",
  "name": "HabilitacionPresupuestalLiquidadaEvent",
  "namespace": "com.telefonica.fija.obraspublicas.events",
  "fields": [
    { "name": "eventId", "type": "string" },
    { "name": "eventType", "type": "string", "default": "HabilitacionPresupuestalLiquidada" },
    { "name": "timestamp", "type": "string" },
    {
      "name": "data",
      "type": {
        "type": "record",
        "name": "LiquidacionPayload",
        "fields": [
          { "name": "solicitudId", "type": "long" },
          { "name": "codigoSolicitud", "type": "string" },
          { "name": "itemplanMadre", "type": "string" },
          { "name": "pep1", "type": "string" },
          { "name": "montoObra", "type": { "type": "bytes", "logicalType": "decimal", "precision": 14, "scale": 2 } },
          { "name": "solicitudOcId", "type": "long" },
          { "name": "estadoSolicitud", "type": "string" },
          { "name": "estadoSolicitudOc", "type": "string" },
          { "name": "usuarioAtencion", "type": "string" },
          { "name": "fechaAtencion", "type": "string" }
        ]
      }
    }
  ]
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador (FinOps / TDP)
    participant UI as Frontend (Angular 18)
    participant GW as API Gateway (AWS)
    participant Ctrl as HabilitacionPresupuestalCtrl
    participant Svc as LiquidacionService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)
    participant SAP as SAP Adapter (GETEC)

    Operador->>UI: Clic en icnLiquidar (fila GESTIONADO)
    UI->>UI: Desplegar mdlLiquidarSolicitud con SOLICITUD: SHP-...
    Operador->>UI: Ingresa PEP1 en txtPep1 y clic btnLiquidar
    UI->>UI: Validar sintaxis alfanumérica canónica
    UI->>UI: Desplegar mdlConfirmacionPreventiva (MSG-FIJ-678)
    Operador->>UI: Clic en btnConfirmarSi ("SÍ")
    UI->>GW: PUT /api/v1/obras-publicas/habilitacion-presupuestal/1042/liquidar {pep1}
    GW->>GW: Validar token JWT y scope fija:habilitacion_presupuestal:settle
    GW->>Ctrl: Forward con Correlation-ID y claims
    Ctrl->>Svc: liquidarSolicitud(1042, "P-0000-24-0137-00002", "JESUS.SALAZAR")
    
    rect rgb(240, 245, 255)
        Note over Svc,DB: Transacción ACID (Isolation READ_COMMITTED)
        Svc->>DB: SELECT * FROM solicitud_habilitacion_presupuestal WHERE id = 1042 FOR UPDATE
        Svc->>DB: SELECT * FROM itemplan_madre WHERE itemplan_madre = 'M-26-10-016'
        Svc->>DB: SELECT COUNT(*) FROM solicitud_orden_compra_madre WHERE itemplan_madre = 'M-26-10-016'
        alt Ya cuenta con Solicitud de OC previa
            Svc-->>Ctrl: throw ConflictException("MSG-FIJ-675")
            Ctrl-->>GW: HTTP 409 Conflict
            GW-->>UI: Error 409 + MSG-FIJ-675
            UI-->>Operador: Alerta bloqueante: "Ya cuenta con solicitud de OC previa"
        else Sin Solicitud de OC previa
            Svc->>DB: UPDATE solicitud_habilitacion_presupuestal SET estado = 'ATENDIDO', pep1 = :pep1, usuario_atencion = :usr
            Svc->>DB: UPDATE itemplan_madre SET pep1 = :pep1
            Svc->>DB: INSERT INTO solicitud_orden_compra_madre (monto, estado='PENDIENTE', pep1)
            Svc->>DB: INSERT INTO solicitud_habilitacion_presupuestal_log (...)
        end
    end

    Svc->>MSK: Publicar fija.obras-publicas.habilitacion-presupuestal-liquidada.v1
    MSK-->>SAP: Consumo asíncrono para trámite formal de OC
    Svc-->>Ctrl: SolicitudLiquidadaResponseDTO
    Ctrl-->>GW: HTTP 200 OK
    GW-->>UI: HTTP 200 OK + payload
    UI->>UI: Desplegar mdlExitoLiquidacion con check verde (MSG-FIJ-676)
    Operador->>UI: Clic en btnOkPopup
    UI->>UI: Cerrar modales y recargar grilla con estado ATENDIDO
```

---

## 9. Estrategia de Pruebas Automatizadas

1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   * Cobertura mínima del 85% en `HabilitacionPresupuestalLiquidacionService`.
   * Validación de bloqueo ante estado distinto de `GESTIONADO` emitiendo `BusinessException`.
   * Validación de bloqueo ante presencia de Solicitud de OC previa emitiendo `ConflictException`.
2. **Pruebas de Integración (@SpringBootTest + Testcontainers):**
   * Contenedores Docker de PostgreSQL y Kafka.
   * Ejecución atómica completa verificando mutación de estado a `ATENDIDO`, imputación de PEP1 en `itemplan_madre`, inserción en `solicitud_orden_compra_madre` y mensaje en tópico Kafka.
3. **Pruebas de Seguridad y Scopes:**
   * Petición sin token -> `HTTP 401 Unauthorized`.
   * Petición con token carente del scope `fija:habilitacion_presupuestal:settle` -> `HTTP 403 Forbidden`.
   * Petición con perfil `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) -> `HTTP 403 Forbidden` (`RN-FIJ-001`).

---

## 10. Consideraciones No Funcionales (NFR), CoE y Observabilidad

* **Latencia y Performance (SLA):** Tiempo de respuesta del endpoint $\le 450$ ms en el percentil 95 (P95).
* **Concurrencia y Bloqueo Optimista:** Cláusula `@Version` en entidad JPA para impedir colisiones si dos gestores intentan liquidar concurrentemente.
* **Trazabilidad Distribuida (OpenTelemetry / AWS X-Ray):** Propagación de cabecera `X-Correlation-ID` en logs de aplicación, trazas HTTP y headers del evento Kafka.
* **Métricas Prometheus:** Métrica personalizada `fija_habilitacion_presupuestal_liquidadas_total` con tags de segmento, subproyecto y usuario.

---

## 11. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Arquitecto CoE | Especificación técnica cloud target oficial generada según directivas Docs-as-Code para la microhistoria `HU-FIJ-230`. |
