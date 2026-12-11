# Especificación Técnica (SDD): HU-MAS-087

## Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (RN-MAS-021)

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-087`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `obras` y `certificacion_compras`
* **Tablas Principales:** 
  * `obras.planobra`
  * `certificacion_compras.solicitud_orden_compra`
  * `certificacion_compras.itemplan_x_solicitud_oc`
  * `certificacion_compras.cuenta_x_producto`
  * `obras.log_planobra`
* **Broker de Mensajería:** Amazon Managed Streaming for Apache Kafka (MSK 3.7.x)
* **Topic de Publicación:** `mas-despliegue.obra.fasttrack.despachada`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Material Tables, HttpClient)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/atencionMasiva`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Método Legacy: `C_atencion_solicitud_oc_bolsa::procesarHijosBolsa`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`, `ROLE_SISTEMA_ORQUESTADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-021`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Trigger as Orquestador Interno / Analista GETEC
    participant Ctrl as FastTrackController
    participant Svc as FastTrackOrchestrationService
    participant RepoPlan as PlanobraRepository
    participant RepoSol as SolicitudOrdenCompraRepository
    participant RepoProd as CuentaXProductoRepository
    participant DB as Aurora PostgreSQL (Dual Schema)
    participant Kafka as KafkaTemplate (MSK Broker)

    Note over Trigger, Kafka: 1. Disparo de Orquestación Fast-Track (RN-MAS-021)
    Trigger->>Ctrl: POST /api/v1/mas-despliegue/obras-hijas/fast-track/despachar<br>(DespacharFastTrackRequest: itemplanBolsa, oc, cesta, tipoPresupuesto)
    Ctrl->>Svc: despacharObrasHijas(request, authUser)

    Note over Svc, DB: 2. Identificación de Obras Hijas en Aprobación (RN-MAS-011)
    Svc->>RepoPlan: findObrasHijasEnAprobacion(itemplanBolsa)
    RepoPlan->>DB: SELECT p.* FROM obras.planobra p<br>WHERE p.itemplan_padre = :itemplanBolsa AND p.id_estado_plan = 2 FOR UPDATE
    DB-->>RepoPlan: Lista de obras hijas en estado EN APROBACIÓN
    RepoPlan-->>Svc: List<PlanobraHijoEntity>

    loop Para cada Obra Hija en el Contenedor
        rect rgb(20, 30, 45)
            Note over Svc, RepoProd: Evaluación Presupuestal y Derivación Contable (RN-MAS-010)
            alt tipoPresupuesto == 1 (CAPEX)
                Svc->>Svc: Asigna elemento PEP 2 de la bolsa contenedora
            else tipoPresupuesto == 2 (OPEX)
                Svc->>Svc: Asigna CECO, Cuenta, Área Funcional y Línea OPEX
                alt Contrato Marco es TDP (id_contrato_padre == 1)
                    Svc->>RepoProd: findIdProductoByCuenta(cuenta)
                    RepoProd->>DB: SELECT id_producto FROM certificacion_compras.cuenta_x_producto WHERE cuenta = :cuenta
                    DB-->>RepoProd: Optional<Integer> idProducto
                    
                    alt Cuenta sin ID Producto
                        Svc->>Svc: Lanza ProductoNoEncontradoException("MSG-MAS-OCG-026")
                        Note over Svc: Reversión de obra individual (Savepoint / Error Audit)
                    else Producto encontrado
                        Svc->>Svc: Fija id_producto derivado
                    end
                end
            end
        end

        Note over Svc, DB: Generación de Solicitud Hijo y Mutación de Estado (Bypass PDT. OC)
        Svc->>RepoSol: getNextCodSolicitud()
        RepoSol->>DB: SELECT nextval('certificacion_compras.seq_cod_solicitud_oc')
        DB-->>RepoSol: codSolicitudHijo

        Svc->>RepoSol: insertSolicitudOcHijo(codSolicitudHijo, oc, cesta, pep2, ceco, ...)
        RepoSol->>DB: INSERT INTO certificacion_compras.solicitud_orden_compra (estado=2, ...)

        Svc->>RepoPlan: promoverAEnObra(itemplanHijo, oc, cesta)
        RepoPlan->>DB: UPDATE obras.planobra SET id_estado_plan=3, orden_compra=:oc, cesta=:cesta<br>WHERE itemplan=:itemplanHijo

        Note over Svc, Kafka: Emisión Asíncrona de Evento de Dominio (Outbox / Kafka)
        Svc->>Kafka: send("mas-despliegue.obra.fasttrack.despachada", ObraFastTrackDespachadaEvent)
    end

    Note over Svc, Trigger: 3. Consolidación de Resultados
    Svc-->>Ctrl: DespacharFastTrackResponse(totalPromovidos, "MSG-MAS-SUC-087", listaDetalle)
    Ctrl-->>Trigger: HTTP 200 OK (JSON Response)
```

---

## 3. Contrato de API (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Mas Despliegue - Motor Fast-Track de Obras Hijas
  description: Servicio de orquestación transaccional y bypass para la promoción automática de obras hijas hacia EN OBRA tras liquidación de Creación OC en bolsa.
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/obras-hijas/fast-track/despachar:
    post:
      summary: Despacha masivamente las obras hijas de una bolsa hacia el estado EN OBRA
      description: |
        Recupera las obras hijas en estado EN APROBACIÓN vinculadas a un Itemplan Bolsa,
        les hereda la OC y Cesta de la bolsa, genera su solicitud correlativa hijo,
        imputa la estructura presupuestal (CAPEX PEP 2 u OPEX con derivación de ID Producto)
        y promueve el estado operativo directamente a EN OBRA (idEstadoPlan = 3).
      operationId: despacharObrasHijasFastTrack
      security:
        - BearerAuth:
            - mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DespacharFastTrackRequest'
      responses:
        '200':
          description: Obras hijas promovidas exitosamente bajo mecanismo Fast-Track
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DespacharFastTrackResponse'
        '400':
          description: Petición inválida o cuenta contable sin ID Producto en contrato TDP
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '401':
          description: Autenticación requerida o token expirado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Scope insuficiente o privilegios no autorizados
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Falla interna durante la orquestación en bloque
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    DespacharFastTrackRequest:
      type: object
      required:
        - itemplanBolsa
        - ordenCompra
        - cesta
        - tipoPresupuesto
      properties:
        itemplanBolsa:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "24-0010000001"
        ordenCompra:
          type: string
          maxLength: 20
          example: "OC-4500987123"
        cesta:
          type: string
          maxLength: 30
          example: "CST-2024-9981"
        tipoPresupuesto:
          type: integer
          enum: [1, 2]
          description: "1 = CAPEX, 2 = OPEX"
          example: 1

    DespacharFastTrackResponse:
      type: object
      required:
        - itemplanBolsa
        - totalHijosPromovidos
        - codigoMensaje
        - mensaje
        - fechaEjecucion
        - hijos
      properties:
        itemplanBolsa:
          type: string
          example: "24-0010000001"
        totalHijosPromovidos:
          type: integer
          example: 12
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-087"
        mensaje:
          type: string
          example: "Mecanismo Fast-Track ejecutado: 12 obras hijas fueron promovidas exitosamente al estado EN OBRA con su OC heredada."
        fechaEjecucion:
          type: string
          format: date-time
          example: "2026-11-11T19:25:00Z"
        hijos:
          type: array
          items:
            $ref: '#/components/schemas/DetalleHijoPromovidoDto'

    DetalleHijoPromovidoDto:
      type: object
      required:
        - itemplanHijo
        - codigoSolicitudHijo
        - estadoAnterior
        - estadoNuevo
        - ordenCompraHeredada
        - cestaHeredada
        - tipoFinanciamiento
      properties:
        itemplanHijo:
          type: string
          example: "24-0100000101"
        codigoSolicitudHijo:
          type: string
          example: "20260010004501"
        estadoAnterior:
          type: string
          example: "EN APROBACIÓN"
        estadoNuevo:
          type: string
          example: "EN OBRA"
        ordenCompraHeredada:
          type: string
          example: "OC-4500987123"
        cestaHeredada:
          type: string
          example: "CST-2024-9981"
        tipoFinanciamiento:
          type: string
          example: "CAPEX"
        pep2:
          type: string
          nullable: true
          example: "PEP2-001"
        idProductoDerivado:
          type: integer
          nullable: true
          example: 8821

    ErrorResponse:
      type: object
      required:
        - timestamp
        - status
        - error
        - codigoMensaje
        - message
      properties:
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T19:25:02Z"
        status:
          type: integer
          example: 400
        error:
          type: string
          example: "Bad Request"
        codigoMensaje:
          type: string
          example: "MSG-MAS-OCG-026"
        message:
          type: string
          example: "No se encontró el id producto asociado a la cuenta."
```

---

## 4. Modelos de Datos DTO (Java 21 Records con Validación)

```java
package com.telefonica.masdespliegue.certificacion.dto.request;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

/**
 * Petición de disparo para la herencia y despacho masivo Fast-Track de obras hijas.
 */
public record DespacharFastTrackRequest(
    @NotBlank(message = "El Itemplan Bolsa es obligatorio")
    @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan Bolsa inválido (YY-XXXXXXXXXX)")
    String itemplanBolsa,

    @NotBlank(message = "La Orden de Compra es obligatoria")
    @Size(max = 20, message = "La Orden de Compra no debe exceder 20 caracteres")
    String ordenCompra,

    @NotBlank(message = "La Cesta de compras es obligatoria")
    @Size(max = 30, message = "La Cesta no debe exceder 30 caracteres")
    String cesta,

    @NotNull(message = "El tipo de presupuesto es obligatorio (1=CAPEX, 2=OPEX)")
    Integer tipoPresupuesto
) {}

package com.telefonica.masdespliegue.certificacion.dto.response;

import java.time.Instant;
import java.util.List;

/**
 * Respuesta consolidada del despacho de obras hijas tras la ejecución de RN-MAS-021.
 */
public record DespacharFastTrackResponse(
    String itemplanBolsa,
    int totalHijosPromovidos,
    String codigoMensaje,
    String mensaje,
    Instant fechaEjecucion,
    List<DetalleHijoPromovidoDto> hijos
) {}

package com.telefonica.masdespliegue.certificacion.dto.response;

/**
 * Detalle individual de auditoría para cada obra hija promovida.
 */
public record DetalleHijoPromovidoDto(
    String itemplanHijo,
    String codigoSolicitudHijo,
    String estadoAnterior,
    String estadoNuevo,
    String ordenCompraHeredada,
    String cestaHeredada,
    String tipoFinanciamiento,
    String pep2,
    Integer idProductoDerivado
) {}
```

---

## 5. Implementación del Servicio de Dominio Transaccional

```java
package com.telefonica.masdespliegue.certificacion.service.impl;

import com.telefonica.masdespliegue.certificacion.dto.event.ObraFastTrackDespachadaEvent;
import com.telefonica.masdespliegue.certificacion.dto.request.DespacharFastTrackRequest;
import com.telefonica.masdespliegue.certificacion.dto.response.DespacharFastTrackResponse;
import com.telefonica.masdespliegue.certificacion.dto.response.DetalleHijoPromovidoDto;
import com.telefonica.masdespliegue.certificacion.entity.PlanobraHijoEntity;
import com.telefonica.masdespliegue.certificacion.exception.ProductoNoEncontradoException;
import com.telefonica.masdespliegue.certificacion.repository.CuentaXProductoRepository;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraRepository;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOrdenCompraRepository;
import com.telefonica.masdespliegue.certificacion.service.FastTrackOrchestrationService;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Service
public class FastTrackOrchestrationServiceImpl implements FastTrackOrchestrationService {

    private static final Logger log = LoggerFactory.getLogger(FastTrackOrchestrationServiceImpl.class);
    private static final String TOPIC_FASTTRACK = "mas-despliegue.obra.fasttrack.despachada";

    private final PlanobraRepository planobraRepository;
    private final SolicitudOrdenCompraRepository solicitudRepository;
    private final CuentaXProductoRepository cuentaXProductoRepository;
    private final KafkaTemplate<String, Object> kafkaTemplate;
    private final MeterRegistry meterRegistry;

    public FastTrackOrchestrationServiceImpl(
            PlanobraRepository planobraRepository,
            SolicitudOrdenCompraRepository solicitudRepository,
            CuentaXProductoRepository cuentaXProductoRepository,
            KafkaTemplate<String, Object> kafkaTemplate,
            MeterRegistry meterRegistry) {
        this.planobraRepository = planobraRepository;
        this.solicitudRepository = solicitudRepository;
        this.cuentaXProductoRepository = cuentaXProductoRepository;
        this.kafkaTemplate = kafkaTemplate;
        this.meterRegistry = meterRegistry;
    }

    @Override
    @Transactional(
        rollbackFor = Exception.class,
        isolation = Isolation.READ_COMMITTED,
        timeout = 45
    )
    public DespacharFastTrackResponse despacharObrasHijas(DespacharFastTrackRequest request, String authUser) {
        Timer.Sample timer = Timer.start(meterRegistry);
        String itemplanBolsa = request.itemplanBolsa();
        String oc = request.ordenCompra();
        String cesta = request.cesta();
        int tipoPresupuesto = request.tipoPresupuesto();

        log.info("Iniciando despacho Fast-Track para obras hijas de la bolsa: {}", itemplanBolsa);

        List<PlanobraHijoEntity> obrasHijas = planobraRepository.findObrasHijasEnAprobacion(itemplanBolsa);
        List<DetalleHijoPromovidoDto> detallePromovidos = new ArrayList<>();

        try {
            for (PlanobraHijoEntity hijo : obrasHijas) {
                String itemplanHijo = hijo.getItemplan();
                String pep2 = null;
                Integer idProducto = null;

                // 1. Evaluación Presupuestaria Condicional (RN-MAS-010)
                if (tipoPresupuesto == 1) { // CAPEX
                    pep2 = hijo.getPep2();
                } else if (tipoPresupuesto == 2) { // OPEX
                    if (hijo.getIdContratoPadre() != null && hijo.getIdContratoPadre() == 1) { // Telefónica del Perú
                        idProducto = cuentaXProductoRepository.findIdProductoByCuenta(hijo.getCuenta())
                                .orElseThrow(() -> new ProductoNoEncontradoException(
                                        "No se encontró el id producto asociado a la cuenta: " + hijo.getCuenta()));
                    }
                }

                // 2. Generación de Solicitud de Compra Hijo Correlativo
                String codSolicitudHijo = solicitudRepository.getNextCodSolicitud();

                solicitudRepository.insertSolicitudOcHijo(
                        codSolicitudHijo,
                        1, // Tipo Creación
                        2, // Estado Atendido
                        oc,
                        cesta,
                        pep2,
                        hijo.getCeco(),
                        hijo.getCuenta(),
                        hijo.getAreaFuncional(),
                        hijo.getIdlineaopex(),
                        idProducto,
                        authUser
                );

                solicitudRepository.linkItemplanSolicitud(itemplanHijo, codSolicitudHijo);

                // 3. Mutación Directa a EN OBRA (Bypass PDT. OC - RN-MAS-021)
                planobraRepository.promoverAEnObra(itemplanHijo, oc, cesta);

                // 4. Emisión Asíncrona a Kafka
                ObraFastTrackDespachadaEvent evento = new ObraFastTrackDespachadaEvent(
                        UUID.randomUUID().toString(),
                        itemplanHijo,
                        itemplanBolsa,
                        oc,
                        cesta,
                        2, // EN APROBACIÓN
                        3, // EN OBRA
                        tipoPresupuesto,
                        authUser,
                        Instant.now()
                );
                kafkaTemplate.send(TOPIC_FASTTRACK, itemplanHijo, evento);

                detallePromovidos.add(new DetalleHijoPromovidoDto(
                        itemplanHijo,
                        codSolicitudHijo,
                        "EN APROBACIÓN",
                        "EN OBRA",
                        oc,
                        cesta,
                        (tipoPresupuesto == 1) ? "CAPEX" : "OPEX",
                        pep2,
                        idProducto
                ));
            }

            // 5. Métricas de Observabilidad
            Counter.builder("mas_despliegue.obras_hijas.fasttrack.promovidas")
                    .tag("tipoPresupuesto", String.valueOf(tipoPresupuesto))
                    .register(meterRegistry)
                    .increment(detallePromovidos.size());

            return new DespacharFastTrackResponse(
                    itemplanBolsa,
                    detallePromovidos.size(),
                    "MSG-MAS-SUC-087",
                    "Mecanismo Fast-Track ejecutado: " + detallePromovidos.size() + " obras hijas fueron promovidas exitosamente al estado EN OBRA con su OC heredada.",
                    Instant.now(),
                    detallePromovidos
            );

        } finally {
            timer.stop(Timer.builder("mas_despliegue.obras_hijas.fasttrack.duration")
                    .register(meterRegistry));
        }
    }
}
```

---

## 6. Esquema de Eventos Asíncronos Kafka

```java
package com.telefonica.masdespliegue.certificacion.dto.event;

import java.time.Instant;

/**
 * Evento publicado en MSK al completarse la promoción Fast-Track de una obra hija.
 */
public record ObraFastTrackDespachadaEvent(
    String eventId,
    String itemplanHijo,
    String itemplanBolsa,
    String ordenCompra,
    String cesta,
    int estadoAnterior,
    int estadoNuevo,
    int tipoPresupuesto,
    String usuarioAccion,
    Instant timestamp
) {}
```

---

## 7. Persistencia y Scripts DDL PostgreSQL (Dual Schema)

```sql
-- Esquema: obras
-- Actualización del maestro de obras para promoción directa (RN-MAS-021)
UPDATE obras.planobra
SET id_estado_plan = 3, -- 3: EN OBRA (Bypass de 24: PDT. OC)
    orden_compra = :ordenCompra,
    cesta = :cesta,
    fecha_modificacion = NOW()
WHERE itemplan = :itemplanHijo
  AND id_estado_plan = 2; -- 2: EN APROBACIÓN

-- Esquema: certificacion_compras
-- Secuencia correlativa de solicitudes
CREATE SEQUENCE IF NOT EXISTS certificacion_compras.seq_cod_solicitud_oc
    START WITH 20260010000001
    INCREMENT BY 1;

-- Inserción de la solicitud hijo correlativa en estado ATENDIDO
INSERT INTO certificacion_compras.solicitud_orden_compra (
    codigo_solicitud,
    tipo_solicitud,
    estado,
    orden_compra,
    cesta,
    pep2,
    ceco,
    cuenta,
    area_funcional,
    idlineaopex,
    id_producto,
    usuario_creacion,
    fecha_creacion
) VALUES (
    :codSolicitudHijo,
    1, -- 1: Creación de OC
    2, -- 2: Atendido
    :ordenCompra,
    :cesta,
    :pep2,
    :ceco,
    :cuenta,
    :areaFuncional,
    :idlineaopex,
    :idProducto,
    :authUser,
    NOW()
);

-- Vínculo de obra hija con su solicitud formal
INSERT INTO certificacion_compras.itemplan_x_solicitud_oc (
    itemplan,
    codigo_solicitud,
    fecha_registro
) VALUES (
    :itemplanHijo,
    :codSolicitudHijo,
    NOW()
);
```

---

## 8. Pruebas Unitarias y de Integración (JUnit 5 + Mockito)

```java
package com.telefonica.masdespliegue.certificacion.service;

import com.telefonica.masdespliegue.certificacion.dto.request.DespacharFastTrackRequest;
import com.telefonica.masdespliegue.certificacion.dto.response.DespacharFastTrackResponse;
import com.telefonica.masdespliegue.certificacion.entity.PlanobraHijoEntity;
import com.telefonica.masdespliegue.certificacion.exception.ProductoNoEncontradoException;
import com.telefonica.masdespliegue.certificacion.repository.CuentaXProductoRepository;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraRepository;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOrdenCompraRepository;
import com.telefonica.masdespliegue.certificacion.service.impl.FastTrackOrchestrationServiceImpl;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.kafka.core.KafkaTemplate;

import java.util.List;
import java.util.Optional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class FastTrackOrchestrationServiceTest {

    @Mock
    private PlanobraRepository planobraRepository;

    @Mock
    private SolicitudOrdenCompraRepository solicitudRepository;

    @Mock
    private CuentaXProductoRepository cuentaXProductoRepository;

    @Mock
    private KafkaTemplate<String, Object> kafkaTemplate;

    private FastTrackOrchestrationService service;

    @BeforeEach
    void setUp() {
        service = new FastTrackOrchestrationServiceImpl(
                planobraRepository,
                solicitudRepository,
                cuentaXProductoRepository,
                kafkaTemplate,
                new SimpleMeterRegistry()
        );
    }

    @Test
    @DisplayName("Debe promover exitosamente obras hijas en CAPEX al estado EN OBRA")
    void debePromoverObrasHijasCapex() {
        // Arrange
        PlanobraHijoEntity hijo = new PlanobraHijoEntity();
        hijo.setItemplan("24-0100000101");
        hijo.setPep2("PEP2-001");

        DespacharFastTrackRequest request = new DespacharFastTrackRequest(
                "24-0010000001", "OC-4500987123", "CST-2024-9981", 1
        );

        when(planobraRepository.findObrasHijasEnAprobacion("24-0010000001")).thenReturn(List.of(hijo));
        when(solicitudRepository.getNextCodSolicitud()).thenReturn("20260010004501");

        // Act
        DespacharFastTrackResponse response = service.despacharObrasHijas(request, "usr_calvarado");

        // Assert
        assertThat(response.totalHijosPromovidos()).isEqualTo(1);
        assertThat(response.codigoMensaje()).isEqualTo("MSG-MAS-SUC-087");
        verify(planobraRepository).promoverAEnObra("24-0100000101", "OC-4500987123", "CST-2024-9981");
        verify(kafkaTemplate).send(eq("mas-despliegue.obra.fasttrack.despachada"), eq("24-0100000101"), any());
    }

    @Test
    @DisplayName("Debe fallar si obra OPEX TDP tiene cuenta contable sin ID Producto")
    void debeFallarPorCuentaSinIdProductoEnOpexTdp() {
        // Arrange
        PlanobraHijoEntity hijo = new PlanobraHijoEntity();
        hijo.setItemplan("24-0100000102");
        hijo.setCuenta("651099");
        hijo.setIdContratoPadre(1); // TDP

        DespacharFastTrackRequest request = new DespacharFastTrackRequest(
                "24-0010000001", "OC-4500987123", "CST-2024-9981", 2
        );

        when(planobraRepository.findObrasHijasEnAprobacion("24-0010000001")).thenReturn(List.of(hijo));
        when(cuentaXProductoRepository.findIdProductoByCuenta("651099")).thenReturn(Optional.empty());

        // Act & Assert
        assertThatThrownBy(() -> service.despacharObrasHijas(request, "usr_calvarado"))
                .isInstanceOf(ProductoNoEncontradoException.class)
                .hasMessageContaining("No se encontró el id producto asociado a la cuenta: 651099");

        verifyNoInteractions(kafkaTemplate);
    }
}
```

---

## 9. Seguridad, Perfilamiento y Autorización (ABAC / OAuth2)

* **Seguridad Declarativa:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:fast_track')")`
* **Roles RBAC:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`, `ROLE_SISTEMA_ORQUESTADOR`.
* **Protección Transaccional:** Validación de consistencia con Bean Validation y aislamiento estricto `READ_COMMITTED` para evitar lecturas sucias durante el commit en bloque.

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Dominio CoE | Lineamiento Aplicado | Evidencia Técnica en HU-MAS-087 |
|---|---|---|
| **Gobierno API** | RESTful Contracts & DTO Inmutability | OpenAPI 3.0, records inmutables Java 21 con validaciones declarativas. |
| **Fast Data** | Arquitectura orientada a eventos | Publicación en broker MSK con particionado por `itemplanHijo`. |
| **DevSecOps** | Autenticación y Autorización granular | Scope `:fast_track` y validación de atributos ABAC en tokens JWT. |
| **FinOps** | Eficiencia computacional en microservicios | Uso de Virtual Threads para procesamiento concurrente de lotes con bajo consumo de CPU/Memoria. |
| **Observabilidad** | Telemetría Micrometer y OpenTelemetry | Métricas custom de volumen de obras promovidas y Timer de duración de transacción. |

