# Especificación Técnica (SDD): HU-MAS-086

## Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-086`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras` y `obras`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `obras.planobra_bolsa`
  * `certificacion_compras.log_solicitud_oc_bolsa`
  * `obras.log_planobra_bolsa_auditoria`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(rollbackFor = Exception.class, isolation = Isolation.READ_COMMITTED)` con semántica ACID estricta
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Material Dialog, HttpClient)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/atencionMasiva`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Endpoint Legacy: `/SolicitudOcBolsa/atenderMasivo`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-022`, `RN-MAS-023`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Angular 18 (pnlAtencionMasivaGrupal)
    participant Modal as Angular Material (dlgConfirmarAtencionMasiva)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as AtencionMasivaOcGrupalController
    participant Svc as AtencionMasivaOcGrupalService
    participant RepoSol as SolicitudOcBolsaRepository
    participant RepoBolsa as PlanobraBolsaRepository
    participant Audit as AuditoriaDeltaService
    participant DB as Aurora PostgreSQL (Dual Schema)

    Note over Operador, DB: 1. Confirmación de Usuario y Disparo de Transacción Batch
    Operador->>UI: Pulsa 'btnAtenderMasivoPrincipal'
    UI->>Modal: Abre diálogo modal con resumen (totalValidos, tipoSolicitud)
    Modal-->>Operador: Muestra MSG-MAS-CNF-086 e impacto operativo
    Operador->>Modal: Pulsa 'btnConfirmarAtencionBatch'
    Modal->>UI: Notifica confirmación
    UI->>UI: Activa spinner de bloqueo 'spnGuardandoLiquidacionBatch'

    UI->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/confirmar<br>(JSON: ConfirmarAtencionMasivaRequest)
    GW->>Auth: Verifica token JWT y evalúa Scope
    Auth-->>Ctrl: Autorizado (SecurityContext: sub="usr_calvarado", roles=[ROLE_ANALISTA_GETEC])

    Note over Ctrl, DB: 2. Inicio de Transacción ACID (@Transactional)
    Ctrl->>Svc: confirmarAtencionMasiva(request, authUser)
    
    rect rgb(20, 30, 45)
        Note over Svc, DB: Verificación de Integridad y Unicidad Concurrente (RN-MAS-024)
        Svc->>RepoSol: validarUnicidadOrdenesCompra(listaOCs)
        RepoSol->>DB: SELECT orden_compra FROM obras.planobra_bolsa WHERE orden_compra IN (:ocs)
        DB-->>RepoSol: Resultados de colisión (si existen)
        
        alt Colisión de OC detectada
            Svc-->>Ctrl: Lanza ConcurrenciaException("OC ya registrada concurrentemente")
            Ctrl-->>GW: HTTP 409 Conflict (MSG-MAS-ERR-086)
            GW-->>UI: Despliega alerta de reversión
        end
    end

    loop Para cada Solicitud en el Lote (Batch Update)
        Svc->>RepoSol: updateEstadoAtendido(id, oc, cesta, costoSap, authUser)
        RepoSol->>DB: UPDATE certificacion_compras.solicitud_oc_bolsa<br>SET estado=2, fecha_atencion=NOW(), usuario_atencion_id=:authUser,<br>orden_compra=:oc, cesta=:cesta, costo_sap=:costoSap<br>WHERE id=:id AND estado=1
        
        Svc->>Audit: registrarLogSolicitud(id, tipoMovimiento=2, estadoPrevio=1, estadoNuevo=2)
        Audit->>DB: INSERT INTO certificacion_compras.log_solicitud_oc_bolsa (...)
    end

    loop Para cada Contenedor Macro de Bolsa (Sincronización Jerárquica RN-MAS-011)
        alt tipoSolicitud == 1 (Creación de OC)
            Svc->>RepoBolsa: sincronizarCreacionOc(itemplanBolsa, oc, cesta, costoSap)
            RepoBolsa->>DB: UPDATE obras.planobra_bolsa<br>SET orden_compra=:oc, cesta=:cesta, costo_sap=:costoSap, estado='EN OBRA'<br>WHERE itemplan=:itemplanBolsa
        else tipoSolicitud == 2 (Edición de OC)
            Svc->>RepoBolsa: sincronizarEdicionOc(itemplanBolsa, costoSap)
            RepoBolsa->>DB: UPDATE obras.planobra_bolsa<br>SET costo_sap=:costoSap, estado='TERMINADO'<br>WHERE itemplan=:itemplanBolsa
        else tipoSolicitud == 4 (Anulación de OC)
            Svc->>RepoBolsa: sincronizarAnulacionOc(itemplanBolsa)
            RepoBolsa->>DB: UPDATE obras.planobra_bolsa<br>SET orden_compra=NULL, estado='ANULADO'<br>WHERE itemplan=:itemplanBolsa
        end
        
        Svc->>Audit: registrarLogPlanobraBolsa(itemplanBolsa, authUser, detalleDelta)
        Audit->>DB: INSERT INTO obras.log_planobra_bolsa_auditoria (...)
    end

    Note over Svc, DB: 3. Commit Transaccional y Emisión de Métricas
    DB-->>Svc: Commit completado exitosamente
    Svc->>Svc: Registra métrica Micrometer ("oc_grupal.atencion_masiva.completada")
    Svc-->>Ctrl: ConfirmarAtencionMasivaResponse(totalAtendidos, codigoMensaje="MSG-MAS-OCG-027")
    Ctrl-->>GW: HTTP 200 OK (JSON Response)
    GW-->>UI: Recibe confirmación de liquidación
    
    UI->>UI: Desactiva spinner, limpia grilla y muestra Toast verde
    alt tipoSolicitud == 1
        UI->>UI: Redirige a orquestador Fast-Track (HU-MAS-087)
    else
        UI->>UI: Retorna foco a consola principal
    end
```

---

## 3. Contrato de API (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Mas Despliegue - Liquidación Transaccional Batch de Solicitudes OC Grupal
  description: Endpoint transaccional para la liquidación definitiva y atención masiva de solicitudes de bolsa móvil tras conciliación SAP ERP.
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/atencion-masiva/confirmar:
    post:
      summary: Ejecuta la liquidación atómica y conmutación de estado de solicitudes y bolsas
      description: |
        Asienta de forma transaccional el lote de solicitudes validadas, fijando su estado en ATENDIDO (2),
        imputando Orden de Compra, Cesta y Costo SAP, mutando el contenedor macro de bolsa y registrando
        auditoría delta bajo semántica ACID estricta.
      operationId: confirmarAtencionMasiva
      security:
        - BearerAuth:
            - mas_despliegue:solicitud_oc_grupal:atencion_masiva:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmarAtencionMasivaRequest'
      responses:
        '200':
          description: Liquidación batch ejecutada y persistida exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ConfirmarAtencionMasivaResponse'
        '400':
          description: Petición malformada, lista de solicitudes vacía o datos inconsistentes
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '401':
          description: Token JWT expirado o ausente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Scope insuficiente o rol no autorizado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '409':
          description: Conflicto de concurrencia o colisión de unicidad de Orden de Compra
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de base de datos con reversión transaccional total (Rollback)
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
    ConfirmarAtencionMasivaRequest:
      type: object
      required:
        - tipoSolicitud
        - solicitudes
      properties:
        tipoSolicitud:
          type: integer
          enum: [1, 2, 4]
          description: |
            Modalidad de solicitud:
            * 1 = Creación de OC
            * 2 = Edición de OC
            * 4 = Anulación de OC
          example: 1
        solicitudes:
          type: array
          minItems: 1
          items:
            $ref: '#/components/schemas/SolicitudLiquidacionItemDto'

    SolicitudLiquidacionItemDto:
      type: object
      required:
        - idSolicitud
        - codigoSolicitud
        - itemplanBolsa
      properties:
        idSolicitud:
          type: integer
          format: int64
          example: 10452
        codigoSolicitud:
          type: string
          pattern: '^[0-9]{14}$'
          example: "20240010000001"
        itemplanBolsa:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "24-0010000001"
        ordenCompra:
          type: string
          maxLength: 20
          nullable: true
          example: "OC-4500987123"
        cesta:
          type: string
          maxLength: 30
          nullable: true
          example: "CST-2024-9981"
        costoSap:
          type: number
          format: double
          minimum: 0.0
          nullable: true
          example: 48500.00

    ConfirmarAtencionMasivaResponse:
      type: object
      required:
        - totalAtendidos
        - codigoMensaje
        - mensaje
        - fechaHoraProceso
      properties:
        totalAtendidos:
          type: integer
          example: 15
        codigoMensaje:
          type: string
          example: "MSG-MAS-OCG-027"
        mensaje:
          type: string
          example: "Todos los registros fueron procesados correctamente"
        fechaHoraProceso:
          type: string
          format: date-time
          example: "2026-11-11T19:15:30Z"
        requiereFastTrack:
          type: boolean
          description: Indica si el frontend debe invocar la orquestación Fast-Track (HU-MAS-087)
          example: true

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
          example: "2026-11-11T19:15:32Z"
        status:
          type: integer
          example: 409
        error:
          type: string
          example: "Conflict"
        codigoMensaje:
          type: string
          example: "MSG-MAS-ERR-086"
        message:
          type: string
          example: "Error transaccional al procesar la liquidación masiva de bolsas. Se ejecutó reversión total."
```

---

## 4. Modelos de Datos DTO (Java 21 Records con Bean Validation)

```java
package com.telefonica.masdespliegue.certificacion.dto.request;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.PositiveOrZero;
import java.math.BigDecimal;
import java.util.List;

/**
 * Payload de entrada para la liquidación batch transaccional de solicitudes de bolsa.
 */
public record ConfirmarAtencionMasivaRequest(
    @NotNull(message = "El tipo de solicitud es mandatorio")
    Integer tipoSolicitud,

    @NotEmpty(message = "La lista de solicitudes a liquidar no puede estar vacía")
    @Valid
    List<SolicitudLiquidacionItemDto> solicitudes
) {}

package com.telefonica.masdespliegue.certificacion.dto.request;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.PositiveOrZero;
import jakarta.validation.constraints.Size;
import java.math.BigDecimal;

/**
 * Representa una solicitud individual dentro del lote a liquidar.
 */
public record SolicitudLiquidacionItemDto(
    @NotNull(message = "El id de solicitud es obligatorio")
    Long idSolicitud,

    @NotBlank(message = "El código de solicitud es obligatorio")
    @Pattern(regexp = "^[0-9]{14}$", message = "El código de solicitud debe tener exactamente 14 dígitos numéricos")
    String codigoSolicitud,

    @NotBlank(message = "El itemplan de la bolsa es obligatorio")
    @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de itemplan grupal inválido (YY-XXXXXXXXXX)")
    String itemplanBolsa,

    @Size(max = 20, message = "La Orden de Compra no debe superar los 20 caracteres")
    String ordenCompra,

    @Size(max = 30, message = "La Cesta SAP no debe superar los 30 caracteres")
    String cesta,

    @PositiveOrZero(message = "El costo SAP no puede ser negativo")
    BigDecimal costoSap
) {}

package com.telefonica.masdespliegue.certificacion.dto.response;

import java.time.Instant;

/**
 * Respuesta consolidada tras la confirmación atómica en servidor.
 */
public record ConfirmarAtencionMasivaResponse(
    int totalAtendidos,
    String codigoMensaje,
    String mensaje,
    Instant fechaHoraProceso,
    boolean requiereFastTrack
) {}
```

---

## 5. Implementación del Servicio Transaccional (`@Transactional` ACID)

```java
package com.telefonica.masdespliegue.certificacion.service.impl;

import com.telefonica.masdespliegue.certificacion.dto.request.ConfirmarAtencionMasivaRequest;
import com.telefonica.masdespliegue.certificacion.dto.request.SolicitudLiquidacionItemDto;
import com.telefonica.masdespliegue.certificacion.dto.response.ConfirmarAtencionMasivaResponse;
import com.telefonica.masdespliegue.certificacion.exception.ConcurrenciaException;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.certificacion.service.AtencionMasivaOcGrupalService;
import com.telefonica.masdespliegue.certificacion.service.AuditoriaDeltaService;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.List;
import java.util.Objects;

@Service
public class AtencionMasivaOcGrupalServiceImpl implements AtencionMasivaOcGrupalService {

    private static final Logger log = LoggerFactory.getLogger(AtencionMasivaOcGrupalServiceImpl.class);

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final PlanobraBolsaRepository bolsaRepository;
    private final AuditoriaDeltaService auditoriaService;
    private final MeterRegistry meterRegistry;

    public AtencionMasivaOcGrupalServiceImpl(
            SolicitudOcBolsaRepository solicitudRepository,
            PlanobraBolsaRepository bolsaRepository,
            AuditoriaDeltaService auditoriaService,
            MeterRegistry meterRegistry) {
        this.solicitudRepository = solicitudRepository;
        this.bolsaRepository = bolsaRepository;
        this.auditoriaService = auditoriaService;
        this.meterRegistry = meterRegistry;
    }

    @Override
    @Transactional(
        rollbackFor = Exception.class,
        isolation = Isolation.READ_COMMITTED,
        timeout = 30
    )
    public ConfirmarAtencionMasivaResponse confirmarAtencionMasiva(ConfirmarAtencionMasivaRequest request, String authUser) {
        Timer.Sample timer = Timer.start(meterRegistry);
        int tipoSolicitud = request.tipoSolicitud();
        List<SolicitudLiquidacionItemDto> items = request.solicitudes();

        log.info("Iniciando liquidación transaccional batch para {} solicitudes en modalidad {}", items.size(), tipoSolicitud);

        try {
            // 1. Verificación de unicidad de Orden de Compra contra base de datos (RN-MAS-024)
            if (tipoSolicitud == 1) {
                List<String> ordenesCompra = items.stream()
                        .map(SolicitudLiquidacionItemDto::ordenCompra)
                        .filter(Objects::nonNull)
                        .toList();

                List<String> duplicadas = bolsaRepository.findOrdenesCompraExistentes(ordenesCompra);
                if (!duplicadas.isEmpty()) {
                    log.error("Colisión de concurrencia: Las siguientes OC ya fueron registradas previamente: {}", duplicadas);
                    throw new ConcurrenciaException("Conflicto de unicidad en Órdenes de Compra: " + duplicadas);
                }
            }

            // 2. Procesamiento de Solicitudes y Sincronización de Contenedores Macro
            for (SolicitudLiquidacionItemDto item : items) {
                // Actualizar solicitud_oc_bolsa a ATENDIDO (estado = 2)
                int rowsSol = solicitudRepository.actualizarAtencionSolicitud(
                        item.idSolicitud(),
                        item.ordenCompra(),
                        item.cesta(),
                        item.costoSap(),
                        authUser
                );

                if (rowsSol == 0) {
                    throw new IllegalStateException("La solicitud id=" + item.idSolicitud() + " no existe o ya fue atendida concurrentemente");
                }

                // Auditoría delta en log_solicitud_oc_bolsa (RN-GLO-001)
                auditoriaService.registrarLogSolicitud(item.idSolicitud(), 2, 1, 2, authUser);

                // Mutación del contenedor macro planobra_bolsa según tipología
                switch (tipoSolicitud) {
                    case 1 -> { // Creación
                        bolsaRepository.sincronizarCreacionOc(
                                item.itemplanBolsa(),
                                item.ordenCompra(),
                                item.cesta(),
                                item.costoSap()
                        );
                        auditoriaService.registrarLogPlanobraBolsa(item.itemplanBolsa(), authUser, "ASIGNACION_OC_EN_OBRA");
                    }
                    case 2 -> { // Edición
                        bolsaRepository.sincronizarEdicionOc(
                                item.itemplanBolsa(),
                                item.costoSap()
                        );
                        auditoriaService.registrarLogPlanobraBolsa(item.itemplanBolsa(), authUser, "ACTUALIZACION_COSTO_TERMINADO");
                    }
                    case 4 -> { // Anulación
                        bolsaRepository.sincronizarAnulacionOc(item.itemplanBolsa());
                        auditoriaService.registrarLogPlanobraBolsa(item.itemplanBolsa(), authUser, "DESVINCULACION_OC_ANULADO");
                    }
                    default -> throw new IllegalArgumentException("Tipo de solicitud no soportado: " + tipoSolicitud);
                }
            }

            // 3. Métricas y Telemetría
            Counter.builder("mas_despliegue.oc_grupal.atencion_masiva.completada")
                    .tag("tipo", String.valueOf(tipoSolicitud))
                    .register(meterRegistry)
                    .increment(items.size());

            boolean requiereFastTrack = (tipoSolicitud == 1);

            return new ConfirmarAtencionMasivaResponse(
                    items.size(),
                    "MSG-MAS-OCG-027",
                    "Todos los registros fueron procesados correctamente",
                    Instant.now(),
                    requiereFastTrack
            );

        } finally {
            timer.stop(Timer.builder("mas_despliegue.oc_grupal.atencion_masiva.duration")
                    .tag("tipo", String.valueOf(tipoSolicitud))
                    .register(meterRegistry));
        }
    }
}
```

---

## 6. Persistencia y Scripts DDL PostgreSQL (Dual Schema)

```sql
-- Esquema: certificacion_compras
-- Tabla: solicitud_oc_bolsa
-- Actualización atómica en lote
UPDATE certificacion_compras.solicitud_oc_bolsa
SET estado = 2,
    fecha_atencion = NOW(),
    usuario_atencion_id = :authUser,
    orden_compra = :ordenCompra,
    cesta = :cesta,
    costo_sap = :costoSap,
    fecha_modificacion = NOW()
WHERE id = :idSolicitud
  AND estado = 1;

-- Auditoría delta de la solicitud (RN-GLO-001)
INSERT INTO certificacion_compras.log_solicitud_oc_bolsa (
    solicitud_oc_bolsa_id,
    tipo_movimiento,
    estado_previo,
    estado_nuevo,
    usuario_id,
    fecha_registro,
    detalle
) VALUES (
    :idSolicitud,
    2, -- 2: Atención / Liquidación
    1, -- 1: Pendiente
    2, -- 2: Atendido
    :authUser,
    NOW(),
    'Liquidación transaccional batch desde conciliación SAP'
);

-- Esquema: obras
-- Mutación 1: Creación de OC -> Estado 'EN OBRA'
UPDATE obras.planobra_bolsa
SET orden_compra = :ordenCompra,
    cesta = :cesta,
    costo_sap = :costoSap,
    estado_bolsa = 'EN OBRA',
    fecha_modificacion = NOW()
WHERE itemplan = :itemplanBolsa;

-- Mutación 2: Edición de OC -> Estado 'TERMINADO'
UPDATE obras.planobra_bolsa
SET costo_sap = :costoSap,
    estado_bolsa = 'TERMINADO',
    fecha_modificacion = NOW()
WHERE itemplan = :itemplanBolsa;

-- Mutación 3: Anulación de OC -> Estado 'ANULADO'
UPDATE obras.planobra_bolsa
SET orden_compra = NULL,
    estado_bolsa = 'ANULADO',
    fecha_modificacion = NOW()
WHERE itemplan = :itemplanBolsa;

-- Auditoría delta del contenedor macro (RN-GLO-001)
INSERT INTO obras.log_planobra_bolsa_auditoria (
    itemplan_bolsa,
    accion,
    usuario_id,
    fecha_registro,
    datos_delta
) VALUES (
    :itemplanBolsa,
    :accion,
    :authUser,
    NOW(),
    jsonb_build_object(
        'orden_compra', :ordenCompra,
        'cesta', :cesta,
        'costo_sap', :costoSap,
        'transicion', :accion
    )
);
```

---

## 7. Pruebas Unitarias y de Integración (JUnit 5 + Mockito)

```java
package com.telefonica.masdespliegue.certificacion.service;

import com.telefonica.masdespliegue.certificacion.dto.request.ConfirmarAtencionMasivaRequest;
import com.telefonica.masdespliegue.certificacion.dto.request.SolicitudLiquidacionItemDto;
import com.telefonica.masdespliegue.certificacion.dto.response.ConfirmarAtencionMasivaResponse;
import com.telefonica.masdespliegue.certificacion.exception.ConcurrenciaException;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.certificacion.service.impl.AtencionMasivaOcGrupalServiceImpl;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.Collections;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyLong;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class AtencionMasivaOcGrupalServiceTest {

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private PlanobraBolsaRepository bolsaRepository;

    @Mock
    private AuditoriaDeltaService auditoriaService;

    private AtencionMasivaOcGrupalService service;

    @BeforeEach
    void setUp() {
        service = new AtencionMasivaOcGrupalServiceImpl(
                solicitudRepository,
                bolsaRepository,
                auditoriaService,
                new SimpleMeterRegistry()
        );
    }

    @Test
    @DisplayName("Debe liquidar exitosamente lote en modalidad Creación y requerir Fast-Track")
    void debeLiquidarExitosamenteCreacionOc() {
        // Arrange
        SolicitudLiquidacionItemDto item = new SolicitudLiquidacionItemDto(
                101L, "20240010000001", "24-0010000001", "OC-4500987123", "CST-2024-9981", BigDecimal.valueOf(48500.00)
        );
        ConfirmarAtencionMasivaRequest request = new ConfirmarAtencionMasivaRequest(1, List.of(item));

        when(bolsaRepository.findOrdenesCompraExistentes(anyList())).thenReturn(Collections.emptyList());
        when(solicitudRepository.actualizarAtencionSolicitud(anyLong(), anyString(), anyString(), any(), anyString())).thenReturn(1);

        // Act
        ConfirmarAtencionMasivaResponse response = service.confirmarAtencionMasiva(request, "usr_calvarado");

        // Assert
        assertThat(response.totalAtendidos()).isEqualTo(1);
        assertThat(response.codigoMensaje()).isEqualTo("MSG-MAS-OCG-027");
        assertThat(response.requiereFastTrack()).isTrue();

        verify(solicitudRepository).actualizarAtencionSolicitud(101L, "OC-4500987123", "CST-2024-9981", BigDecimal.valueOf(48500.00), "usr_calvarado");
        verify(bolsaRepository).sincronizarCreacionOc("24-0010000001", "OC-4500987123", "CST-2024-9981", BigDecimal.valueOf(48500.00));
        verify(auditoriaService).registrarLogSolicitud(101L, 2, 1, 2, "usr_calvarado");
    }

    @Test
    @DisplayName("Debe lanzar ConcurrenciaException y abortar si la OC ya existe en BD")
    void debeLanzarExcepcionPorColisionDeOrdenCompra() {
        // Arrange
        SolicitudLiquidacionItemDto item = new SolicitudLiquidacionItemDto(
                102L, "20240010000002", "24-0010000002", "OC-4500987123", "CST-2024-9982", BigDecimal.valueOf(12000.00)
        );
        ConfirmarAtencionMasivaRequest request = new ConfirmarAtencionMasivaRequest(1, List.of(item));

        when(bolsaRepository.findOrdenesCompraExistentes(anyList())).thenReturn(List.of("OC-4500987123"));

        // Act & Assert
        assertThatThrownBy(() -> service.confirmarAtencionMasiva(request, "usr_calvarado"))
                .isInstanceOf(ConcurrenciaException.class)
                .hasMessageContaining("Conflicto de unicidad en Órdenes de Compra");

        verifyNoInteractions(solicitudRepository);
    }
}
```

---

## 8. Seguridad, Perfilamiento y Autorización (ABAC / OAuth2)

* **Seguridad Declarativa:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:write')")`
* **Evaluación de Roles:** Permite el consumo únicamente a usuarios con `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR`.
* **Sanitización de Insumos:** Validación estricta con Hibernate Validator (`@Valid`, expresiones regulares de códigos y montos positivos).
* **Manejo de Errores Global:** Implementación de `GlobalExceptionHandler` que captura `ConcurrenciaException`, `DataIntegrityViolationException` y fallos transaccionales, devolviendo el código estándar `MSG-MAS-ERR-086` con HTTP 409 o 500 y ocultando detalles internos de la infraestructura.

---

## 9. Observabilidad, Métricas y Trazabilidad (CoE)

* **Métricas Clave (Micrometer / Prometheus):**
  * `mas_despliegue.oc_grupal.atencion_masiva.completada` (Counter): Cuenta el volumen acumulado de solicitudes atendidas por tipología.
  * `mas_despliegue.oc_grupal.atencion_masiva.duration` (Timer): Mide la latencia del commit transaccional y bloqueos en base de datos.
  * `mas_despliegue.oc_grupal.atencion_masiva.rollback` (Counter): Registra la frecuencia de reversiones transaccionales por colisión.
* **Logging Estructurado (JSON):**
  * Logs en formato JSON con contextualización de `traceId`, `spanId`, `usuario_id`, `tipo_solicitud` y `total_items`.
* **Health Check:** Spring Boot Actuator `/actuator/health` verificando conectividad a los esquemas `certificacion_compras` y `obras`.

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Dominio CoE | Lineamiento Aplicado | Evidencia Técnica en el Componente |
|---|---|---|
| **Gobierno API** | Contratos RESTful OpenAPI 3.0 | Definición canónica de endpoint `/confirmar`, respuestas tipadas, DTOs inmutables con records Java 21. |
| **Arquitectura Cloud** | Microservicios desacoplados | Servicio stateless en contenedor ECS/Fargate sobre base de datos Aurora PostgreSQL Serverless v2. |
| **DevSecOps** | Autenticación OAuth2 y ABAC | Filtrado por scopes JWT (`:write`), validación estricta de regex en identificadores y prevención de inyección SQL mediante JPA Bindings. |
| **FinOps** | Optimización de recursos cloud | Uso de Virtual Threads en Spring Boot 3 para alta concurrencia con mínimo footprint de memoria. |
| **Observabilidad** | Telemetría y Trazabilidad E2E | Métricas custom con Micrometer, logs estructurados JSON con OpenTelemetry trace propagation. |

