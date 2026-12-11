---
id: HU-FIJ-232
title: "Especificación Técnica: Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-232 — Especificación Técnica: Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_validacion.php::itValidar` (Ruta `/lstItemplanHijoVali`, `/itValidar`, Permiso DB `299`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se diseña siguiendo las directivas del CoE Cloud y el arquetipo oficial Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / MatDialog / Angular Signals | Diálogo modal jerárquico de inspección de hijos, modales de dictamen con validación reactiva de comentarios, alternancia visual dinámica (lápiz/check/aspa) y sincronización reactiva de estado. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes OAuth2 (`fija:validacion_itemplan_madre:evaluate`), inyección de Correlation-ID y rate limiting. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Data JPA, transacciones ACID declarativas para el guardado de dictámenes y productor de eventos Kafka MSK. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para persistir dictámenes en `itemplan_hijo_validacion_frente`, actualizar frentes en `itemplan_hijo` y derivar a `itemplan_observacion` ante rechazos. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación de eventos de dictamen y consumo de eventos de subsanación (`fija.obras-publicas.observacion-subsanada.v1`) para reactivación automática del lápiz en frontend. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Dictamen y Evaluación:** `fija:validacion_itemplan_madre:evaluate`
* **Scope Análisis Económico:** `fija:analisis_economico:read`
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
public class ValidacionItemplanMadreEvaluacionController {

    private final ValidacionItemplanMadreEvaluacionService evaluacionService;

    @PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")
    @GetMapping("/{itemplanMadre}/hijos")
    public ResponseEntity<ItemplanHijosResumenDTO> listarHijosParaValidacion(
            @PathVariable @Pattern(regexp = "^M-\\d{2}-\\d{2}-\\d{3,4}$") String itemplanMadre,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        return ResponseEntity.ok(evaluacionService.obtenerHijosParaValidacion(itemplanMadre));
    }

    @PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")
    @PostMapping("/evaluar")
    public ResponseEntity<DictamenEvaluacionResponseDTO> emitirDictamenTecnico(
            @RequestBody @Valid EvaluarFrenteHijoRequestDTO request,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        String usuario = jwt.getClaimAsString("preferred_username");

        return ResponseEntity.ok(evaluacionService.evaluarFrenteHijo(request, usuario));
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

### 3.1 Endpoint 1: Listado de Hijos y Totales del Itemplan Madre (GET)

```http
GET /api/v1/obras-publicas/validacion-itemplan-madre/M-26-10-016/hijos
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: <UUID>
```

### 3.2 Endpoint 2: Emisión de Dictamen Técnico por Frente (POST)

```http
POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: <UUID>
```

#### OpenAPI 3.0 YAML Definition:
```yaml
paths:
  /api/v1/obras-publicas/validacion-itemplan-madre/{itemplanMadre}/hijos:
    get:
      summary: Obtener desglose de obras hijas y sumatorias económicas de la obra macro
      operationId: listarHijosParaValidacion
      security:
        - OAuth2Bearer:
            - fija:validacion_itemplan_madre:evaluate
      parameters:
        - name: itemplanMadre
          in: path
          required: true
          schema:
            type: string
            example: "M-26-10-016"
      responses:
        '200':
          description: Listado de obras hijas y totales acumulados
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ItemplanHijosResumenDTO'
        '403':
          description: Acceso denegado (MSG-FIJ-692)

  /api/v1/obras-publicas/validacion-itemplan-madre/evaluar:
    post:
      summary: Emitir dictamen técnico de Aprobación o Rechazo sobre un frente de un hijo
      operationId: emitirDictamenTecnico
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
          description: Dictamen registrado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DictamenEvaluacionResponseDTO'
        '400':
          description: Parámetros inválidos (MSG-FIJ-682 o MSG-FIJ-683)
        '403':
          description: Acceso denegado (MSG-FIJ-692)
```

---

## 4. DTOs y Modelos de Transferencia (Java 21 Records)

```java
package com.telefonica.fija.obraspublicas.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import java.math.BigDecimal;
import java.util.List;

public final class EvaluacionItemplanMadreDTOs {

    private EvaluacionItemplanMadreDTOs() {}

    public enum FrenteEvaluacion { DISENO, OPERACION }
    public enum AccionDictamen { APROBAR, RECHAZAR }
    public enum EstadoFrente { PENDIENTE, APROBADO, RECHAZADO }

    public record ItemplanHijoDetalleDTO(
        String itemplanHijo,
        String proyecto,
        String subProyecto,
        String eecc,
        String estado,
        BigDecimal costoMateriales,
        BigDecimal costoManoObra,
        EstadoFrente estadoDiseno,
        EstadoFrente estadoOperacion
    ) {}

    public record ItemplanHijosResumenDTO(
        String itemplanMadre,
        List<ItemplanHijoDetalleDTO> hijos,
        BigDecimal totalMateriales,
        BigDecimal totalManoObra
    ) {}

    public record EvaluarFrenteHijoRequestDTO(
        @NotBlank String itemplanMadre,
        @NotBlank String itemplanHijo,
        @NotNull(message = "MSG-FIJ-683") FrenteEvaluacion frente,
        @NotNull(message = "MSG-FIJ-683") AccionDictamen accion,
        @NotBlank(message = "MSG-FIJ-682")
        @Size(min = 5, max = 1000, message = "El comentario debe tener entre 5 y 1000 caracteres")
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
        String mensaje
    ) {}
}
```

---

## 5. Capa de Servicios y Lógica Transaccional (Spring Boot 3 / ACID)

```java
package com.telefonica.fija.obraspublicas.service;

import com.telefonica.fija.obraspublicas.dto.EvaluacionItemplanMadreDTOs.*;
import com.telefonica.fija.obraspublicas.entity.ItemplanHijo;
import com.telefonica.fija.obraspublicas.entity.ItemplanHijoValidacionFrente;
import com.telefonica.fija.obraspublicas.entity.ItemplanObservacion;
import com.telefonica.fija.obraspublicas.repository.*;
import com.telefonica.fija.obraspublicas.event.ValidacionItemplanEventProducer;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;

@Service
@RequiredArgsConstructor
@Slf4j
public class ValidacionItemplanMadreEvaluacionService {

    private final ItemplanHijoRepository hijoRepository;
    private final ItemplanHijoValidacionFrenteRepository validacionFrenteRepository;
    private final ItemplanObservacionRepository observacionRepository;
    private final ValidacionItemplanEventProducer eventProducer;

    @Transactional
    public DictamenEvaluacionResponseDTO evaluarFrenteHijo(EvaluarFrenteHijoRequestDTO request, String usuario) {
        log.info("Procesando dictamen técnico: Madre={}, Hijo={}, Frente={}, Accion={}, Usuario={}",
                request.itemplanMadre(), request.itemplanHijo(), request.frente(), request.accion(), usuario);

        ItemplanHijo hijo = hijoRepository.findById(request.itemplanHijo())
                .orElseThrow(() -> new IllegalArgumentException("Itemplan hijo no encontrado: " + request.itemplanHijo()));

        LocalDateTime ahora = LocalDateTime.now();

        // 1. Persistir histórico en tabla de validación de frentes (RN-FIJ-002)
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

        // 2. Actualizar estado del frente en la entidad hijo
        boolean esAprobado = request.accion() == AccionDictamen.APROBAR;
        EstadoFrente nuevoEstadoFrente = esAprobado ? EstadoFrente.APROBADO : EstadoFrente.RECHAZADO;

        if (request.frente() == FrenteEvaluacion.DISENO) {
            hijo.setEstadoValidacionDiseno(nuevoEstadoFrente.name());
        } else {
            hijo.setEstadoValidacionOperacion(nuevoEstadoFrente.name());
        }
        hijoRepository.save(hijo);

        // 3. Manejo del circuito de observaciones ante RECHAZO (RN-FIJ-016)
        boolean derivado = false;
        if (!esAprobado) {
            ItemplanObservacion obs = ItemplanObservacion.builder()
                    .itemplanMadre(request.itemplanMadre())
                    .itemplanHijo(request.itemplanHijo())
                    .frente(request.frente().name())
                    .motivoRechazo(request.comentario())
                    .estadoObservacion("PENDIENTE_SUBSANACION")
                    .usuarioCreacion(usuario)
                    .fechaCreacion(ahora)
                    .build();
            observacionRepository.save(obs);
            derivado = true;
            log.info("Obra hija {} derivada a banIMadreObs por rechazo en {}", request.itemplanHijo(), request.frente());
        }

        // 4. Publicar evento en Kafka MSK
        eventProducer.publicarDictamenEmitido(request, usuario, derivado);

        return new DictamenEvaluacionResponseDTO(
                request.itemplanMadre(),
                request.itemplanHijo(),
                request.frente().name(),
                request.accion().name(),
                hijo.getEstadoValidacionDiseno(),
                hijo.getEstadoValidacionOperacion(),
                derivado,
                "Se valido correctamente"
        );
    }
}
```

---

## 6. Modelo de Datos PostgreSQL Aurora Serverless v2

```sql
-- Tabla histórica inmutable de dictámenes por frente
CREATE TABLE IF NOT EXISTS itemplan_hijo_validacion_frente (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL,
    itemplan_hijo VARCHAR(25) NOT NULL,
    frente VARCHAR(15) NOT NULL, -- 'DISENO', 'OPERACION'
    accion VARCHAR(15) NOT NULL, -- 'APROBAR', 'RECHAZAR'
    comentario TEXT NOT NULL,
    usuario_evaluador VARCHAR(50) NOT NULL,
    fecha_evaluacion TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    CONSTRAINT fk_ihvf_hijo FOREIGN KEY (itemplan_hijo) REFERENCES itemplan_hijo(itemplan)
);

-- Tabla de observaciones para circuito con la EECC
CREATE TABLE IF NOT EXISTS itemplan_observacion (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL,
    itemplan_hijo VARCHAR(25) NOT NULL,
    frente VARCHAR(15) NOT NULL,
    motivo_rechazo TEXT NOT NULL,
    estado_observacion VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE_SUBSANACION',
    comentario_subsanacion TEXT,
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    usuario_subsanacion VARCHAR(50),
    fecha_subsanacion TIMESTAMP WITH TIME ZONE
);

-- Índices estratégicos
CREATE INDEX IF NOT EXISTS idx_ihvf_hijo_frente ON itemplan_hijo_validacion_frente(itemplan_hijo, frente);
CREATE INDEX IF NOT EXISTS idx_io_madre_estado ON itemplan_observacion(itemplan_madre, estado_observacion);
```

---

## 7. Eventos de Dominio e Integración Asíncrona (Apache Kafka MSK)

### 7.1 Topic de Emisión de Dictamen
* **Topic:** `fija.obras-publicas.dictamen-evaluacion-hijo.v1`
* **Partition Key:** `itemplanHijo`
* **Payload JSON:**
```json
{
  "eventId": "a7b8c9d0-1234-5678-9abc-def012345678",
  "eventType": "DictamenEvaluacionEmitidoEvent",
  "timestamp": "2026-10-19T22:45:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "itemplanHijo": "26-10016-001",
    "frente": "DISENO",
    "accion": "APROBAR",
    "comentario": "Ingeniería de detalle conforme",
    "usuarioEvaluador": "JESUS.SALAZAR",
    "derivadoObservacion": false
  }
}
```

### 7.2 Topic de Consumo: Subsanación por la EECC (Reactivación de Lápiz)
* **Topic:** `fija.obras-publicas.observacion-subsanada.v1`
* **Acción en Consumidor:** Al recibir la subsanación de la contrata, el microservicio actualiza el estado del frente en `itemplan_hijo` a `PENDIENTE` y notifica vía SSE/WebSocket al frontend para rehabilitar reactivamente el ícono de lápiz (`RN-FIJ-017`).

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Integratel)
    participant UI as Frontend (Angular 18)
    participant GW as API Gateway (AWS)
    participant Ctrl as ValidacionEvaluacionCtrl
    participant Svc as ValidacionEvaluacionSvc
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)
    participant Obs as Bandeja Obs (banIMadreObs)

    Gestor->>UI: Clic en lápiz de DISEÑO (hijo 26-10016-001)
    UI->>UI: Abrir mdlDictamen (Título: VALIDACIÓN DE DISEÑO)
    Gestor->>UI: Selecciona APROBAR/RECHAZAR e ingresa comentario
    Gestor->>UI: Clic en btnAceptarDictamen
    UI->>GW: POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar
    GW->>GW: Validar JWT y scope fija:validacion_itemplan_madre:evaluate
    GW->>Ctrl: Forward con Correlation-ID
    Ctrl->>Svc: evaluarFrenteHijo(request, "JESUS.SALAZAR")
    
    rect rgb(240, 245, 255)
        Note over Svc,DB: Transacción ACID
        Svc->>DB: INSERT INTO itemplan_hijo_validacion_frente (...)
        Svc->>DB: UPDATE itemplan_hijo SET estado_validacion_diseno = :accion
        alt Dictamen fue RECHAZAR
            Svc->>DB: INSERT INTO itemplan_observacion (...)
            Svc->>MSK: Publicar fija.obras-publicas.dictamen-evaluacion-hijo.v1 (RECHAZADO)
            MSK-->>Obs: Consumo y creación de caso en banIMadreObs
        else Dictamen fue APROBAR
            Svc->>MSK: Publicar fija.obras-publicas.dictamen-evaluacion-hijo.v1 (APROBADO)
        end
    end

    Svc-->>Ctrl: DictamenEvaluacionResponseDTO
    Ctrl-->>GW: HTTP 200 OK + payload
    GW-->>UI: HTTP 200 OK
    UI->>UI: Cerrar mdlDictamen
    alt Fue APROBAR
        UI->>UI: Reemplazar lápiz por Check Verde (icnCheckDiseno)
        UI-->>Gestor: Toast: "Se valido correctamente" (MSG-FIJ-684)
    else Fue RECHAZAR
        UI->>UI: Reemplazar lápiz por Aspa Roja X (icnAspaDiseno)
        UI-->>Gestor: Notificación: "ItemPlan derivado a Observación..." (MSG-FIJ-687)
    end
```

---

## 9. Estrategia de Pruebas Automatizadas

1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   * Cobertura $\ge 85\%$ en `ValidacionItemplanMadreEvaluacionService`.
   * Validación de bloqueo ante comentario en blanco emitiendo `MethodArgumentNotValidException`.
   * Validación de persistencia en `itemplan_observacion` cuando la acción es `RECHAZAR`.
2. **Pruebas de Integración (@SpringBootTest + Testcontainers):**
   * Evaluación de concurrencia en frentes distintos del mismo hijo sin interbloqueos (deadlocks).
   * Verificación de la recepción del mensaje en el tópico Kafka de dictámenes.
3. **Pruebas de Seguridad y Scopes:**
   * Invocación sin token -> `HTTP 401 Unauthorized`.
   * Invocación sin scope `fija:validacion_itemplan_madre:evaluate` -> `HTTP 403 Forbidden`.
   * Invocación desde perfil EECC (`ID 127`) -> `HTTP 403 Forbidden` (`RN-FIJ-001`).

---

## 10. Consideraciones No Funcionales (NFR), CoE y Observabilidad

* **Latencia:** Transacción completa de evaluación $\le 350$ ms en P95.
* **Trazabilidad Distribuida:** Encabezado `X-Correlation-ID` propagado en logs, cabeceras HTTP y trazas Kafka.
* **Métricas Prometheus:** `fija_dictamen_evaluacion_total` con tags de frente (`DISENO`/`OPERACION`) y resultado (`APROBADO`/`RECHAZADO`).

---

## 11. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Arquitecto CoE | Especificación técnica cloud target oficial generada según directivas Docs-as-Code para la microhistoria `HU-FIJ-232`. |
