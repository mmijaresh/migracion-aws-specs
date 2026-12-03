# Especificación Técnica (SDD): HU-MAS-089

## Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-089`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `obras`, `catalogos`
* **Tablas Principales:** 
  * `obras.planobra`
  * `obras.planobra_bolsa`
  * `obras.ptr_planta_interna`
  * `catalogos.estado_plan`
  * `catalogos.linea_opex`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` para optimización en réplicas de lectura de Aurora
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Material Dialog, Computed Properties)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandeja`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Endpoint Legacy: `ItemplanBolsa/getDetalleIpHijosByIpBolsa`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-020`, `RN-MAS-021`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Móvil / Analista GETEC
    participant UI as Angular 18 (mdlDetalleHijosBolsa)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as DetalleHijosBolsaController
    participant Svc as DetalleHijosBolsaService
    participant Repo as PlanobraHijoRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Apertura Modal e Invocación REST
    Operador->>UI: Pulsa 'Ver Hijos' (.btn-ver) en la fila de la bolsa
    UI->>UI: Abre modal y activa spinner 'spnCargandoHijos'
    
    UI->>GW: GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos
    GW->>Auth: Verifica Token JWT y evalúa Scope
    Auth-->>Ctrl: Autorizado (SecurityContext: sub="usr_calvarado", roles=[ROLE_GESTOR_MOVIL])

    Note over Ctrl, DB: 2. Validación de Contenedor y Consulta (@Transactional readOnly=true)
    Ctrl->>Svc: obtenerDetalleHijos(itemplanBolsa)
    
    rect rgb(20, 30, 45)
        Svc->>Repo: existsByItemplanBolsa(itemplanBolsa)
        Repo->>DB: SELECT 1 FROM obras.planobra_bolsa WHERE itemplan = :itemplanBolsa
        DB-->>Repo: true
        
        Svc->>Repo: findHijosByItemplanBolsa(itemplanBolsa)
        Repo->>DB: SELECT h.itemplan, h.id_estado_plan, ep.estado, h.pep2, h.ceco, h.cuenta, ...<br>WHERE h.itemplan_padre = :itemplanBolsa<br>ORDER BY h.fecha_registro ASC
        DB-->>Repo: List<ObraHijaProjection>
    end

    Note over Svc, UI: 3. Cálculo de Consolidado y Exclusión de Cancelados
    Svc->>Svc: Computa montoTotalConsolidado excluyendo obras con idEstadoPlan == 6
    Svc-->>Ctrl: DetalleHijosBolsaResponse(itemplanBolsa, tipoPresupuesto, totalHijos, montoTotal, listaHijos)
    Ctrl-->>GW: HTTP 200 OK (JSON Response)
    GW-->>UI: Retorna payload estructurado

    UI->>UI: Desactiva spinner, evalúa régimen presupuestal (CAPEX vs OPEX)
    UI->>UI: Resalta en rojizo filas con esCancelado == true
    UI->>UI: Renderiza pie de tabla con sumatoria acumulada reactiva
    UI-->>Operador: Vista de auditoría lista para inspección
```

---

## 3. Contrato de API (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Mas Despliegue - Desglose de Obras Hijas de Bolsa
  description: Servicio de consulta jerárquica para la auditoría de obras secundarias agrupadas bajo una bolsa de compra.
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos:
    get:
      summary: Retorna el desglose de obras hijas y costos individuales de una bolsa
      description: |
        Consulta las obras secundarias subordinadas a un Itemplan Bolsa, exponiendo sus atributos de
        imputación contable (PEP 2 en CAPEX o CECO/Cuenta en OPEX) y computando el total acumulado
        con exclusión automática de obras canceladas (idEstadoPlan = 6).
      operationId: obtenerDetalleHijosBolsa
      security:
        - BearerAuth:
            - mas_despliegue:solicitud_oc_grupal:detalle_hijos:read
      parameters:
        - name: itemplanBolsa
          in: path
          required: true
          description: Código del Itemplan Grupal contenedor (formato YY-XXXXXXXXXX)
          schema:
            type: string
            pattern: '^[0-9]{2}-[0-9]{10}$'
            example: "24-0010000001"
      responses:
        '200':
          description: Desglose de obras hijas obtenido exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DetalleHijosBolsaResponse'
        '400':
          description: Formato de Itemplan Bolsa inválido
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
          description: Scope insuficiente o rol no autorizado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '404':
          description: Itemplan Bolsa inexistente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de servidor en la consulta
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
    DetalleHijosBolsaResponse:
      type: object
      required:
        - itemplanBolsa
        - tipoPresupuesto
        - tipoPresupuestoDescripcion
        - totalHijos
        - totalHijosActivos
        - montoTotalConsolidado
        - hijos
      properties:
        itemplanBolsa:
          type: string
          example: "24-0010000001"
        tipoPresupuesto:
          type: integer
          enum: [1, 2]
          description: "1 = CAPEX, 2 = OPEX"
          example: 1
        tipoPresupuestoDescripcion:
          type: string
          example: "CAPEX"
        totalHijos:
          type: integer
          example: 3
        totalHijosActivos:
          type: integer
          example: 2
        montoTotalConsolidado:
          type: number
          format: double
          description: Sumatoria acumulada de costo de mano de obra excluyendo cancelados
          example: 48500.000
        hijos:
          type: array
          items:
            $ref: '#/components/schemas/ObraHijaDetalleDto'

    ObraHijaDetalleDto:
      type: object
      required:
        - itemplanHijo
        - idEstadoPlan
        - estadoDescripcion
        - montoMo
        - esCancelado
      properties:
        itemplanHijo:
          type: string
          example: "24-0100000101"
        idEstadoPlan:
          type: integer
          example: 2
        estadoDescripcion:
          type: string
          example: "EN APROBACIÓN"
        pep2:
          type: string
          nullable: true
          example: "PEP2-001"
        ceco:
          type: string
          nullable: true
          example: "9812"
        cuenta:
          type: string
          nullable: true
          example: "6510"
        areaFuncional:
          type: string
          nullable: true
          example: "AF-100"
        lineaOpex:
          type: string
          nullable: true
          example: "INSTALACIONES MÓVIL"
        montoMo:
          type: number
          format: double
          example: 28500.000
        esCancelado:
          type: boolean
          example: false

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
          example: "2026-11-11T19:25:32Z"
        status:
          type: integer
          example: 400
        error:
          type: string
          example: "Bad Request"
        codigoMensaje:
          type: string
          example: "MSG-MAS-OCG-006"
        message:
          type: string
          example: "Itemplan Grupal inválido."
```

---

## 4. Modelos de Datos DTO (Java 21 Records con Validación)

```java
package com.telefonica.masdespliegue.certificacion.dto.response;

import java.math.BigDecimal;
import java.util.List;

/**
 * Respuesta que agrupa el desglose de obras secundarias de una bolsa grupal.
 */
public record DetalleHijosBolsaResponse(
    String itemplanBolsa,
    Integer tipoPresupuesto,
    String tipoPresupuestoDescripcion,
    int totalHijos,
    int totalHijosActivos,
    BigDecimal montoTotalConsolidado,
    List<ObraHijaDetalleDto> hijos
) {}

package com.telefonica.masdespliegue.certificacion.dto.response;

import java.math.BigDecimal;

/**
 * Detalle individual de cada obra hija subordinada a la bolsa.
 */
public record ObraHijaDetalleDto(
    String itemplanHijo,
    Integer idEstadoPlan,
    String estadoDescripcion,
    String pep2,
    String ceco,
    String cuenta,
    String areaFuncional,
    String lineaOpex,
    BigDecimal montoMo,
    boolean esCancelado
) {}
```

---

## 5. Implementación del Servicio de Consulta (`@Transactional(readOnly = true)`)

```java
package com.telefonica.masdespliegue.certificacion.service.impl;

import com.telefonica.masdespliegue.certificacion.dto.response.DetalleHijosBolsaResponse;
import com.telefonica.masdespliegue.certificacion.dto.response.ObraHijaDetalleDto;
import com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraHijoRepository;
import com.telefonica.masdespliegue.certificacion.repository.projection.ObraHijaProjection;
import com.telefonica.masdespliegue.certificacion.service.DetalleHijosBolsaService;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;

@Service
public class DetalleHijosBolsaServiceImpl implements DetalleHijosBolsaService {

    private final PlanobraBolsaRepository bolsaRepository;
    private final PlanobraHijoRepository hijoRepository;
    private final MeterRegistry meterRegistry;

    public DetalleHijosBolsaServiceImpl(
            PlanobraBolsaRepository bolsaRepository,
            PlanobraHijoRepository hijoRepository,
            MeterRegistry meterRegistry) {
        this.bolsaRepository = bolsaRepository;
        this.hijoRepository = hijoRepository;
        this.meterRegistry = meterRegistry;
    }

    @Override
    @Transactional(readOnly = true)
    public DetalleHijosBolsaResponse obtenerDetalleHijos(String itemplanBolsa) {
        Timer.Sample timer = Timer.start(meterRegistry);

        PlanobraBolsaEntity bolsa = bolsaRepository.findById(itemplanBolsa)
                .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-OCG-006", "Itemplan Grupal inválido: " + itemplanBolsa));

        try {
            List<ObraHijaProjection> projections = hijoRepository.findHijosByItemplanBolsa(itemplanBolsa);

            List<ObraHijaDetalleDto> hijos = projections.stream()
                    .map(this::mapToDto)
                    .toList();

            // Cálculo reactivo del total consolidado excluyendo obras canceladas (idEstadoPlan == 6)
            BigDecimal totalConsolidado = hijos.stream()
                    .filter(h -> !h.esCancelado())
                    .map(ObraHijaDetalleDto::montoMo)
                    .reduce(BigDecimal.ZERO, BigDecimal::add);

            int activos = (int) hijos.stream().filter(h -> !h.esCancelado()).count();

            Counter.builder("mas_despliegue.detalle_hijos.consultas")
                    .register(meterRegistry)
                    .increment();

            return new DetalleHijosBolsaResponse(
                    itemplanBolsa,
                    bolsa.getTipoPresupuesto(),
                    (bolsa.getTipoPresupuesto() != null && bolsa.getTipoPresupuesto() == 1) ? "CAPEX" : "OPEX",
                    hijos.size(),
                    activos,
                    totalConsolidado,
                    hijos
            );

        } finally {
            timer.stop(Timer.builder("mas_despliegue.detalle_hijos.duration")
                    .register(meterRegistry));
        }
    }

    private ObraHijaDetalleDto mapToDto(ObraHijaProjection p) {
        boolean cancelado = (p.getIdEstadoPlan() != null && p.getIdEstadoPlan() == 6);
        BigDecimal monto = (p.getMontoMo() != null) ? p.getMontoMo() : BigDecimal.ZERO;

        return new ObraHijaDetalleDto(
                p.getItemplanHijo(),
                p.getIdEstadoPlan(),
                p.getEstadoDescripcion(),
                p.getPep2(),
                p.getCeco(),
                p.getCuenta(),
                p.getAreaFuncional(),
                p.getLineaOpex(),
                monto,
                cancelado
        );
    }
}
```

---

## 6. Persistencia y Consultas SQL (Aurora PostgreSQL)

```sql
-- Query nativa en PlanobraHijoRepository
SELECT 
    h.itemplan AS itemplanHijo,
    h.id_estado_plan AS idEstadoPlan,
    ep.estado AS estadoDescripcion,
    h.pep2,
    h.ceco,
    h.cuenta,
    h.area_funcional AS areaFuncional,
    lo.descripcion AS lineaOpex,
    COALESCE(po.costo_total_mo, 0.000) AS montoMo,
    (h.id_estado_plan = 6) AS esCancelado
FROM obras.planobra h
INNER JOIN catalogos.estado_plan ep ON h.id_estado_plan = ep.id
LEFT JOIN obras.ptr_planta_interna po ON h.itemplan = po.itemplan AND po.flg_activa = 1
LEFT JOIN catalogos.linea_opex lo ON h.idlineaopex = lo.id
WHERE h.itemplan_padre = :itemplanBolsa
ORDER BY h.fecha_registro ASC;
```

---

## 7. Pruebas Unitarias y de Integración (JUnit 5 + Mockito)

```java
package com.telefonica.masdespliegue.certificacion.service;

import com.telefonica.masdespliegue.certificacion.dto.response.DetalleHijosBolsaResponse;
import com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.PlanobraHijoRepository;
import com.telefonica.masdespliegue.certificacion.repository.projection.ObraHijaProjection;
import com.telefonica.masdespliegue.certificacion.service.impl.DetalleHijosBolsaServiceImpl;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class DetalleHijosBolsaServiceTest {

    @Mock
    private PlanobraBolsaRepository bolsaRepository;

    @Mock
    private PlanobraHijoRepository hijoRepository;

    private DetalleHijosBolsaService service;

    @BeforeEach
    void setUp() {
        service = new DetalleHijosBolsaServiceImpl(bolsaRepository, hijoRepository, new SimpleMeterRegistry());
    }

    @Test
    @DisplayName("Debe calcular montoTotalConsolidado excluyendo obras canceladas")
    void debeCalcularTotalExcluyendoCancelados() {
        // Arrange
        PlanobraBolsaEntity bolsa = new PlanobraBolsaEntity();
        bolsa.setItemplan("24-0010000001");
        bolsa.setTipoPresupuesto(1); // CAPEX

        ObraHijaProjection h1 = mock(ObraHijaProjection.class);
        when(h1.getItemplanHijo()).thenReturn("24-0100000101");
        when(h1.getIdEstadoPlan()).thenReturn(2);
        when(h1.getMontoMo()).thenReturn(BigDecimal.valueOf(28500.00));

        ObraHijaProjection h2 = mock(ObraHijaProjection.class);
        when(h2.getItemplanHijo()).thenReturn("24-0100000102");
        when(h2.getIdEstadoPlan()).thenReturn(6); // CANCELADO
        when(h2.getMontoMo()).thenReturn(BigDecimal.valueOf(5000.00));

        when(bolsaRepository.findById("24-0010000001")).thenReturn(Optional.of(bolsa));
        when(hijoRepository.findHijosByItemplanBolsa("24-0010000001")).thenReturn(List.of(h1, h2));

        // Act
        DetalleHijosBolsaResponse response = service.obtenerDetalleHijos("24-0010000001");

        // Assert
        assertThat(response.totalHijos()).isEqualTo(2);
        assertThat(response.totalHijosActivos()).isEqualTo(1);
        assertThat(response.montoTotalConsolidado()).isEqualByComparingTo(BigDecimal.valueOf(28500.00));
        assertThat(response.hijos().get(1).esCancelado()).isTrue();
    }

    @Test
    @DisplayName("Debe lanzar RecursoNoEncontradoException ante Itemplan inexistente")
    void debeLanzarExcepcionPorItemplanInexistente() {
        // Arrange
        when(bolsaRepository.findById("24-9999999999")).thenReturn(Optional.empty());

        // Act & Assert
        assertThatThrownBy(() -> service.obtenerDetalleHijos("24-9999999999"))
                .isInstanceOf(RecursoNoEncontradoException.class)
                .hasMessageContaining("Itemplan Grupal inválido");
    }
}
```

---

## 8. Seguridad, Perfilamiento y Autorización (ABAC / OAuth2)

* **Seguridad Declarativa:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:detalle_hijos:read')")`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Sanitización:** Expresión regular obligatoria `^[0-9]{2}-[0-9]{10}$` en la variable de ruta para evitar inyección SQL o path traversal.

---

## 9. Observabilidad, Métricas y Trazabilidad (CoE)

* **Métricas Clave:**
  * `mas_despliegue.detalle_hijos.consultas` (Counter): Frecuencia de apertura del modal de detalle de obras hijas.
  * `mas_despliegue.detalle_hijos.duration` (Timer): Latencia de la consulta en base de datos.
* **Logging Estructurado:** Formato JSON con `traceId`, `spanId`, `usuario_id`, `itemplanBolsa` y `totalHijos`.

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Dominio CoE | Lineamiento Aplicado | Evidencia Técnica en HU-MAS-089 |
|---|---|---|
| **Gobierno API** | RESTful Contracts & DTO Inmutability | OpenAPI 3.0 con paths canónicos y records Java 21 inmutables. |
| **Arquitectura Cloud** | Réplica de Lectura Aurora | Consulta no bloqueante bajo `@Transactional(readOnly = true)`. |
| **DevSecOps** | Autenticación OAuth2 y ABAC | Scope `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read`. |
| **FinOps** | Eficiencia computacional | Mapeo ligero de proyecciones JPA sin sobrecarga de entidades completas. |
| **Observabilidad** | Telemetría Micrometer | Instrumentación de métricas custom integradas en el servicio. |

