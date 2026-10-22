---
id: HU-FIJ-233
title: "Especificación Técnica: Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-233 — Especificación Técnica: Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_validacion.php::generarSolicitudOcCertiEdi` (Ruta `/generarSolicitudOcCertiEdi`, Permiso DB `299`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica responde a las directivas del CoE Cloud y al arquetipo oficial Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Signals / MatDialog | Pop-up interactivo de cierre con check verde animado, detección reactiva de conclusión total y refresco automático de la bandeja retirando la fila evaluada. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Terminación TLS 1.3, validación de firma JWT (RS256), validación de scope OAuth2, rate limiting e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Data JPA, orquestador transaccional ACID de cierre total y productor de eventos Kafka MSK. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para actualización atómica masiva de hijos a `Validado`, cierre de la obra madre e inserción dual en `solicitud_orden_compra_madre`. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación de eventos de dominio `fija.obras-publicas.validacion-itemplan-madre-completada.v1` e integración asíncrona con el subsistema de compras SAP ERP. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:validacion_itemplan_madre:evaluate`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`)
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`)
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`)
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido terminantemente con retorno `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/validacion-itemplan-madre")
@RequiredArgsConstructor
@Validated
public class ValidacionItemplanMadreCierreController {

    private final ValidacionItemplanMadreCierreService cierreService;

    @PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")
    @PostMapping("/evaluar")
    public ResponseEntity<DictamenEvaluacionResponseDTO> evaluarYVerificarCierre(
            @RequestBody @Valid EvaluarFrenteHijoRequestDTO request,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        String usuario = jwt.getClaimAsString("preferred_username");

        return ResponseEntity.ok(cierreService.procesarDictamenYCierre(request, usuario));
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

### 3.1 Endpoint: Emisión de Dictamen con Orquestación Dual de Cierre (POST)

```http
POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: 8a9b0c1d-2345-6789-abcd-ef0123456789
```

#### OpenAPI 3.0 YAML Definition:
```yaml
paths:
  /api/v1/obras-publicas/validacion-itemplan-madre/evaluar:
    post:
      summary: Emitir dictamen técnico y verificar compuerta de cierre total con disparo dual de OC
      description: Endpoint transaccional ACID que registra el dictamen emitido. Si el 100% de los hijos cuentan con aprobación bipartita, promueve los hijos a 'Validado', concluye la validación de la obra madre y genera automáticamente las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta).
      operationId: evaluarYVerificarCierre
      security:
        - OAuth2Bearer:
            - fija:validacion_itemplan_madre:evaluate
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/EvaluarFrenteHijoRequestDTO'
      responses:
        '200':
          description: Dictamen registrado exitosamente; incluye indicadores de cierre y solicitudes generadas si aplica
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DictamenEvaluacionResponseDTO'
        '400':
          description: Error de validación en campos obligatorios (MSG-FIJ-682 o MSG-FIJ-683)
        '403':
          description: Acceso denegado por falta de scope o perfil no autorizado (MSG-FIJ-692)
        '500':
          description: Error interno en la orquestación transaccional
```

---

## 4. DTOs y Modelos de Transferencia (Java 21 Records)

```java
package com.telefonica.fija.obraspublicas.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

public final class CierreValidacionDTOs {

    private CierreValidacionDTOs() {}

    public enum FrenteEvaluacion { DISENO, OPERACION }
    public enum AccionDictamen { APROBAR, RECHAZAR }

    public record EvaluarFrenteHijoRequestDTO(
        @NotBlank String itemplanMadre,
        @NotBlank String itemplanHijo,
        @NotNull FrenteEvaluacion frente,
        @NotNull AccionDictamen accion,
        @NotBlank(message = "MSG-FIJ-682")
        @Size(min = 5, max = 1000)
        String comentario
    ) {}

    public record DictamenEvaluacionResponseDTO(
        String itemplanMadre,
        String itemplanHijo,
        String frente,
        String accion,
        String estadoDiseno,
        String estadoOperacion,
        boolean derivadoObservacion,
        boolean flgValidacionCompleta,
        Long idSolicitudEdicionOc,
        Long idSolicitudCertificacionOc,
        String mensaje
    ) {}
}
```

---

## 5. Capa de Servicios y Lógica Transaccional (Spring Boot 3 / ACID)

```java
package com.telefonica.fija.obraspublicas.service;

import com.telefonica.fija.obraspublicas.dto.CierreValidacionDTOs.*;
import com.telefonica.fija.obraspublicas.entity.*;
import com.telefonica.fija.obraspublicas.repository.*;
import com.telefonica.fija.obraspublicas.event.ValidacionItemplanEventProducer;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.List;

@Service
@RequiredArgsConstructor
@Slf4j
public class ValidacionItemplanMadreCierreService {

    private final ItemplanMadreRepository madreRepository;
    private final ItemplanHijoRepository hijoRepository;
    private final ItemplanHijoValidacionFrenteRepository validacionFrenteRepository;
    private final SolicitudOrdenCompraMadreRepository solicitudOcRepository;
    private final ItemplanMadreValidacionLogRepository logRepository;
    private final ValidacionItemplanEventProducer eventProducer;

    @Transactional(isolation = Isolation.READ_COMMITTED, timeout = 12)
    public DictamenEvaluacionResponseDTO procesarDictamenYCierre(EvaluarFrenteHijoRequestDTO request, String usuario) {
        log.info("Procesando evaluación y evaluando cierre: Madre={}, Hijo={}, Frente={}, Accion={}, Usuario={}",
                request.itemplanMadre(), request.itemplanHijo(), request.frente(), request.accion(), usuario);

        ItemplanHijo hijo = hijoRepository.findById(request.itemplanHijo())
                .orElseThrow(() -> new IllegalArgumentException("Itemplan hijo no encontrado: " + request.itemplanHijo()));

        LocalDateTime ahora = LocalDateTime.now();

        // 1. Persistir auditoría de evaluación de frente
        ItemplanHijoValidacionFrente logFrente = ItemplanHijoValidacionFrente.builder()
                .itemplanMadre(request.itemplanMadre())
                .itemplanHijo(request.itemplanHijo())
                .frente(request.frente().name())
                .accion(request.accion().name())
                .comentario(request.comentario())
                .usuarioEvaluador(usuario)
                .fechaEvaluacion(ahora)
                .build();
        validacionFrenteRepository.save(logFrente);

        // 2. Actualizar frente del hijo
        boolean esAprobado = request.accion() == AccionDictamen.APROBAR;
        if (request.frente() == FrenteEvaluacion.DISENO) {
            hijo.setEstadoValidacionDiseno(esAprobado ? "APROBADO" : "RECHAZADO");
        } else {
            hijo.setEstadoValidacionOperacion(esAprobado ? "APROBADO" : "RECHAZADO");
        }
        hijoRepository.save(hijo);

        // Si fue rechazo, no hay cierre total
        if (!esAprobado) {
            return new DictamenEvaluacionResponseDTO(
                    request.itemplanMadre(), request.itemplanHijo(), request.frente().name(),
                    request.accion().name(), hijo.getEstadoValidacionDiseno(), hijo.getEstadoValidacionOperacion(),
                    true, false, null, null, "ItemPlan derivado a Bandeja de Observación por rechazo técnico"
            );
        }

        // 3. Evaluar compuerta de completitud bipartita del 100% (RN-FIJ-018)
        List<ItemplanHijo> hijos = hijoRepository.findByItemplanMadre(request.itemplanMadre());
        boolean todosAprobados = hijos.stream().allMatch(h ->
                "APROBADO".equalsIgnoreCase(h.getEstadoValidacionDiseno()) &&
                "APROBADO".equalsIgnoreCase(h.getEstadoValidacionOperacion())
        );

        if (!todosAprobados) {
            return new DictamenEvaluacionResponseDTO(
                    request.itemplanMadre(), request.itemplanHijo(), request.frente().name(),
                    request.accion().name(), hijo.getEstadoValidacionDiseno(), hijo.getEstadoValidacionOperacion(),
                    false, false, null, null, "Se valido correctamente"
            );
        }

        // 4. EJECUCIÓN ATÓMICA DE CIERRE TOTAL (RN-FIJ-018, RN-FIJ-019)
        log.info("100% de aprobación alcanzado para Itemplan Madre {}. Ejecutando cierre técnico y dual OC.", request.itemplanMadre());

        // 4.1 Promover hijos a 'Validado'
        hijos.forEach(h -> h.setEstado("Validado"));
        hijoRepository.saveAll(hijos);

        // 4.2 Cerrar madre
        ItemplanMadre madre = madreRepository.findByItemplanMadre(request.itemplanMadre())
                .orElseThrow(() -> new IllegalStateException("Itemplan Madre no encontrado: " + request.itemplanMadre()));
        madre.setEstadoValidacionTecnica("VALIDADO");
        madre.setFechaCierreValidacion(ahora);
        madre.setUsuarioCierreValidacion(usuario);
        madreRepository.save(madre);

        // 4.3 Generar Solicitud de EDICION OC en estado PENDIENTE
        SolicitudOrdenCompraMadre edicionOc = SolicitudOrdenCompraMadre.builder()
                .itemplanMadre(madre.getItemplanMadre())
                .pep1(madre.getPep1())
                .montoOc(madre.getMontoPresupuestal())
                .moneda("PEN")
                .tipoSolicitud("EDICION_OC")
                .origen("VALIDACION_TECNICA")
                .estado("PENDIENTE")
                .usuarioCreacion(usuario)
                .fechaCreacion(ahora)
                .build();
        solicitudOcRepository.save(edicionOc);

        // 4.4 Generar Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA
        SolicitudOrdenCompraMadre certificacionOc = SolicitudOrdenCompraMadre.builder()
                .itemplanMadre(madre.getItemplanMadre())
                .pep1(madre.getPep1())
                .montoOc(madre.getMontoPresupuestal())
                .moneda("PEN")
                .tipoSolicitud("CERTIFICACION_OC")
                .origen("VALIDACION_TECNICA")
                .estado("EN ESPERA ACTA")
                .usuarioCreacion(usuario)
                .fechaCreacion(ahora)
                .build();
        solicitudOcRepository.save(certificacionOc);

        // 4.5 Registrar log de cierre
        logRepository.registrarLogCierre(madre.getItemplanMadre(), usuario, edicionOc.getId(), certificacionOc.getId());

        // 4.6 Publicar eventos en Kafka MSK
        eventProducer.publicarCierreValidacion(madre, edicionOc, certificacionOc);

        return new DictamenEvaluacionResponseDTO(
                request.itemplanMadre(), request.itemplanHijo(), request.frente().name(),
                request.accion().name(), "APROBADO", "APROBADO",
                false, true, edicionOc.getId(), certificacionOc.getId(),
                "Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"
        );
    }
}
```

---

## 6. Modelo de Datos PostgreSQL Aurora Serverless v2

```sql
-- 1. Promoción atómica de los tramos hijos a 'Validado'
UPDATE itemplan_hijo
SET estado = 'Validado',
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- 2. Cierre de la obra madre en validación técnica
UPDATE itemplan_madre
SET estado_validacion_tecnica = 'VALIDADO',
    fecha_cierre_validacion = NOW(),
    usuario_cierre_validacion = :usuario,
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- 3. Inserción de Solicitud de EDICION OC en estado PENDIENTE
INSERT INTO solicitud_orden_compra_madre (
    itemplan_madre, pep1, monto_oc, moneda,
    tipo_solicitud, origen, estado,
    usuario_creacion, fecha_creacion
) VALUES (
    :itemplanMadre, :pep1, :montoObra, 'PEN',
    'EDICION_OC', 'VALIDACION_TECNICA', 'PENDIENTE',
    :usuario, NOW()
);

-- 4. Inserción de Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA
INSERT INTO solicitud_orden_compra_madre (
    itemplan_madre, pep1, monto_oc, moneda,
    tipo_solicitud, origen, estado,
    usuario_creacion, fecha_creacion
) VALUES (
    :itemplanMadre, :pep1, :montoObra, 'PEN',
    'CERTIFICACION_OC', 'VALIDACION_TECNICA', 'EN ESPERA ACTA',
    :usuario, NOW()
);

-- 5. Entrada inmutable en bitácora de auditoría
INSERT INTO itemplan_madre_validacion_log (
    itemplan_madre, accion, usuario, comentario, fecha
) VALUES (
    :itemplanMadre, 'CIERRE_VALIDACION_TECNICA_DUAL_OC', :usuario,
    'Validación técnica completada al 100%. Generadas solicitudes de Edición OC y Certificación OC.', NOW()
);
```

---

## 7. Eventos de Dominio e Integración Asíncrona (Apache Kafka MSK)

### 7.1 Topic de Cierre de Validación
* **Topic Name:** `fija.obras-publicas.validacion-itemplan-madre-completada.v1`
* **Partition Key:** `itemplanMadre`
* **Payload JSON:**
```json
{
  "eventId": "e9b0c1d2-3456-7890-abcd-ef1234567890",
  "eventType": "ValidacionItemplanMadreCompletadaEvent",
  "timestamp": "2026-10-19T22:50:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "totalHijos": 3,
    "solicitudEdicionOcId": 7001,
    "estadoEdicionOc": "PENDIENTE",
    "solicitudCertificacionOcId": 7002,
    "estadoCertificacionOc": "EN ESPERA ACTA",
    "usuarioCierre": "JESUS.SALAZAR",
    "fechaCierre": "2026-10-19T22:50:00Z"
  }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Integratel)
    participant UI as Frontend (Angular 18)
    participant GW as API Gateway (AWS)
    participant Ctrl as ValidacionCierreCtrl
    participant Svc as ValidacionCierreSvc
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)
    participant SAP as SAP ERP Adapter

    Gestor->>UI: Emite APROBAR sobre último frente pendiente
    UI->>GW: POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar
    GW->>Ctrl: Forward con Correlation-ID y JWT
    Ctrl->>Svc: procesarDictamenYCierre(request, "JESUS.SALAZAR")
    
    rect rgb(240, 245, 255)
        Note over Svc,DB: Transacción ACID (Isolation READ_COMMITTED)
        Svc->>DB: INSERT INTO itemplan_hijo_validacion_frente (...)
        Svc->>DB: UPDATE itemplan_hijo SET estado_validacion_operacion = 'APROBADO'
        Svc->>DB: SELECT * FROM itemplan_hijo WHERE itemplan_madre = 'M-26-10-016'
        Note over Svc: Constatación: 100% de hijos y frentes APROBADOS
        Svc->>DB: UPDATE itemplan_hijo SET estado = 'Validado' WHERE madre = 'M-26-10-016'
        Svc->>DB: UPDATE itemplan_madre SET estado_validacion_tecnica = 'VALIDADO'
        Svc->>DB: INSERT INTO solicitud_orden_compra_madre (EDICION_OC, PENDIENTE)
        Svc->>DB: INSERT INTO solicitud_orden_compra_madre (CERTIFICACION_OC, EN ESPERA ACTA)
        Svc->>DB: INSERT INTO itemplan_madre_validacion_log (...)
    end

    Svc->>MSK: Publicar fija.obras-publicas.validacion-itemplan-madre-completada.v1
    MSK-->>SAP: Encolamiento para creación de pedidos en SAP
    Svc-->>Ctrl: DictamenEvaluacionResponseDTO (flgValidacionCompleta = true)
    Ctrl-->>GW: HTTP 200 OK + payload
    GW-->>UI: HTTP 200 OK
    UI->>UI: Desplegar mdlExitoCierreValidacion con check verde (MSG-FIJ-688)
    Gestor->>UI: Clic en btnOkCierre
    UI->>UI: Cerrar modales y retirar fila M-26-10-016 de /banIMadreVali
```

---

## 9. Estrategia de Pruebas Automatizadas

1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   * Cobertura $\ge 85\%$ en `ValidacionItemplanMadreCierreService`.
   * Validación de que la bandera `flgValidacionCompleta` sea `false` cuando falta al menos un frente por aprobar.
   * Validación de que cuando todos los hijos están aprobados se disparen exactamente 2 llamadas al repositorio de órdenes de compra (Edición y Certificación).
2. **Pruebas de Integración (@SpringBootTest + Testcontainers):**
   * Verificación de transaccionalidad atómica completa ante inserción dual de órdenes de compra.
   * Verificación de emisión de evento en el tópico Kafka `validacion-itemplan-madre-completada`.
3. **Pruebas de Seguridad y Scopes:**
   * Invocación sin token -> `HTTP 401 Unauthorized`.
   * Invocación con perfil EECC (`ID 127`) -> `HTTP 403 Forbidden` (`RN-FIJ-001`).

---

## 10. Consideraciones No Funcionales (NFR), CoE y Observabilidad

* **Idempotencia:** Constraint único en `solicitud_orden_compra_madre (itemplan_madre, tipo_solicitud)` que impide duplicar solicitudes si se reenvía la petición.
* **Trazabilidad Distribuida:** Cabecera `X-Correlation-ID` propagada en logs, HTTP headers y trazas de Kafka.
* **Métricas Prometheus:** Métrica `fija_cierre_validacion_obras_madre_total` con tags de subproyecto y estado.

---

## 11. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Arquitecto CoE | Especificación técnica cloud target oficial generada según directivas Docs-as-Code para la microhistoria `HU-FIJ-233`. |
