# Especificación Técnica (SDD): HU-MAS-093

## Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-093`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `catalogos`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `obras.planobra_bolsa`
  * `obras.planobra`
  * `catalogos.motivo` (`flg_tipo = 7`)
  * `catalogos.estado_plan`
  * `catalogos.linea_opex`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` optimizado para Amazon Aurora PostgreSQL Read Replicas
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, MatDialog, OnPush Change Detection)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandejaQuiebre`
  * Permiso DB Legacy: `453` (Módulo Padre 451)
  * Endpoint Legacy: `ItemplanBolsa/getDetalleIpHijosByIpBolsa`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Gestor Móvil
    participant UI as Angular 18 (mdlDetalleHijosQuiebre)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as DetalleHijosQuiebreController
    participant Svc as DetalleHijosQuiebreService
    participant Repo as DetalleHijosQuiebreRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Apertura Modal e Invocación REST
    Operador->>UI: Pulsa 'Ver Hijos' (.btnVerHijosFila) en la fila de bolsa en quiebre
    UI->>UI: Abre modal y activa spinner 'spnCargaDetalleHijos'
    
    UI->>GW: GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos-quiebre
    GW->>Auth: Verifica Token JWT y evalúa Scope 'mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read'
    Auth-->>Ctrl: Contexto autorizado (Usuario: 'calvarado', Rol: ROLE_ANALISTA_GETEC)

    Note over Ctrl, DB: 2. Validación de Contenedor y Consulta (@Transactional readOnly=true)
    Ctrl->>Svc: obtenerDetalleHijosEnQuiebre(itemplanBolsa)
    
    rect rgb(20, 30, 45)
        Svc->>Repo: findBolsaQuiebreContext(itemplanBolsa)
        Repo->>DB: SELECT pb.itemplan, s.codigo_solicitud, pb.flg_quiebre, m.descripcion as motivo, ...<br>FROM obras.planobra_bolsa pb<br>INNER JOIN certificacion_compras.solicitud_oc_bolsa s ON pb.itemplan = s.itemplan_bolsa<br>LEFT JOIN catalogos.motivo m ON pb.motivo_quiebre_id = m.id<br>WHERE pb.itemplan = :itemplanBolsa
        DB-->>Repo: BolsaQuiebreContextProjection
        
        Svc->>Repo: findHijosByItemplanBolsa(itemplanBolsa)
        Repo->>DB: SELECT h.itemplan, h.id_estado_plan, ep.estado, h.pep2, h.ceco, h.cuenta, ...<br>WHERE h.itemplan_padre = :itemplanBolsa<br>ORDER BY h.fecha_registro ASC
        DB-->>Repo: List<ObraHijaProjection>
    end

    Note over Svc, UI: 3. Cálculo de Consolidado y Exclusión de Cancelados
    Svc->>Svc: Computa montoTotalConsolidado excluyendo obras con idEstadoPlan == 6 (RN-MAS-022)
    Svc-->>Ctrl: DetalleHijosQuiebreResponse(itemplanBolsa, codigoSol, tipoPpt, motivo, comentario, montoTotal, listaHijos)
    Ctrl-->>GW: HTTP 200 OK (JSON estructurado)
    GW-->>UI: Retorna payload con desglose y diagnóstico
    UI->>UI: Desactiva spinner y renderiza tabla con filas canceladas destacadas
    UI-->>Operador: Visualización de desglose de obras hijas y sumatoria neta
```

---

## 3. Contrato de Interfaz de Programación (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Más Despliegue - Desglose de Obras Hijas en Quiebre
  version: 1.0.0
  description: API REST para auditar la causa raíz financiera y desglose de obras secundarias de una bolsa en quiebre.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos-quiebre:
    get:
      tags:
        - Auditoría de Quiebres de Bolsa
      summary: Obtiene el diagnóstico de quiebre y desglose financiero de obras hijas
      operationId: obtenerDetalleHijosEnQuiebre
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read
      parameters:
        - name: itemplanBolsa
          in: path
          required: true
          description: Código identificador del Itemplan contenedor de la bolsa
          schema:
            type: string
            pattern: '^[A-Za-z0-9\-_]{6,30}$'
            example: "26-0110900010"
      responses:
        '200':
          description: Desglose de obras hijas y diagnóstico de quiebre recuperado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DetalleHijosQuiebreResponse'
        '400':
          description: Código de Itemplan con formato inválido
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Permisos insuficientes para consultar obras en quiebre
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '404':
          description: Bolsa o solicitud no encontrada en el sistema
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de servidor o base de datos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        bearer:
          tokenUrl: https://auth.telefonica.com.pe/oauth/token
          scopes:
            mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read: Lectura del desglose de obras hijas en quiebre

  schemas:
    DetalleHijosQuiebreResponse:
      type: object
      required:
        - itemplanBolsa
        - codigoSolicitud
        - tipoPresupuesto
        - motivoQuiebre
        - comentarioQuiebre
        - fechaQuiebre
        - usuarioQuiebre
        - totalHijos
        - totalActivos
        - totalCancelados
        - montoTotalConsolidado
        - hijos
      properties:
        itemplanBolsa:
          type: string
          example: "26-0110900010"
        codigoSolicitud:
          type: string
          example: "SOL-BOL-2026-0001"
        tipoPresupuesto:
          type: string
          enum: [CAPEX, OPEX]
          example: "CAPEX"
        motivoQuiebre:
          type: string
          example: "DÉFICIT PRESUPUESTAL SAP PS"
        comentarioQuiebre:
          type: string
          example: "Saldo insuficiente en elemento PEP P-2026-FO-LIMA-01."
        fechaQuiebre:
          type: string
          format: date-time
          example: "2026-11-11T19:35:00Z"
        usuarioQuiebre:
          type: string
          example: "CARLOS.ALVARADO"
        totalHijos:
          type: integer
          example: 12
        totalActivos:
          type: integer
          example: 11
        totalCancelados:
          type: integer
          example: 1
        montoTotalConsolidado:
          type: number
          format: double
          example: 41280.500
        hijos:
          type: array
          items:
            $ref: '#/components/schemas/ObraHijaQuiebreItemResponse'

    ObraHijaQuiebreItemResponse:
      type: object
      required:
        - itemplan
        - idEstadoPlan
        - estadoPlan
        - montoMo
        - esCancelado
      properties:
        itemplan:
          type: string
          example: "26-0110900011"
        idEstadoPlan:
          type: integer
          example: 2
        estadoPlan:
          type: string
          example: "EN APROBACIÓN"
        pep2:
          type: string
          nullable: true
          example: "P-2026-FO-LIMA-01-01"
        ceco:
          type: string
          nullable: true
          example: null
        cuenta:
          type: string
          nullable: true
          example: null
        areaFuncional:
          type: string
          nullable: true
          example: null
        lineaOpex:
          type: string
          nullable: true
          example: null
        montoMo:
          type: number
          format: double
          example: 3500.000
        esCancelado:
          type: boolean
          example: false

    ErrorResponse:
      type: object
      required:
        - codigo
        - mensaje
        - timestamp
      properties:
        codigo:
          type: string
          example: "MSG-MAS-OCG-006"
        mensaje:
          type: string
          example: "Itemplan Grupal inválido."
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T19:40:00Z"
```

---

## 4. Modelos de Dominio y DTOs (Java 21 Records)

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

public record DetalleHijosQuiebreResponse(
    String itemplanBolsa,
    String codigoSolicitud,
    String tipoPresupuesto,
    String motivoQuiebre,
    String comentarioQuiebre,
    Instant fechaQuiebre,
    String usuarioQuiebre,
    int totalHijos,
    int totalActivos,
    int totalCancelados,
    BigDecimal montoTotalConsolidado,
    List<ObraHijaQuiebreItemResponse> hijos
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.math.BigDecimal;

public record ObraHijaQuiebreItemResponse(
    String itemplan,
    Integer idEstadoPlan,
    String estadoPlan,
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

## 5. Diseño de Consultas y Repositorios JPA (Read Replica)

```java
package pe.com.telefonica.masdespliegue.certificacion.repository.projection;

import java.math.BigDecimal;

public interface ObraHijaDetalleProjection {
    String getItemplan();
    Integer getIdEstadoPlan();
    String getEstadoPlan();
    String getPep2();
    String getCeco();
    String getCuenta();
    String getAreaFuncional();
    String getLineaOpex();
    BigDecimal getMontoMo();
}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import pe.com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.ObraHijaDetalleProjection;

import java.util.List;

@Repository
public interface DetalleHijosQuiebreRepository extends JpaRepository<PlanobraBolsaEntity, String> {

    @Query(value = """
        SELECT 
            p.itemplan AS itemplan,
            p.idEstadoPlan AS idEstadoPlan,
            ep.estadoPlanDesc AS estadoPlan,
            p.pep2 AS pep2,
            p.ceco AS ceco,
            p.cuenta AS cuenta,
            p.areaFuncional AS areaFuncional,
            lo.lineaOpexDesc AS lineaOpex,
            COALESCE(p.costo_mano_obra, 0) AS montoMo
        FROM obras.planobra p
        INNER JOIN obras.planobra_bolsa_x_solicitud_oc pxs ON p.itemplan = pxs.itemplan_hijo
        LEFT JOIN catalogos.estado_plan ep ON p.idEstadoPlan = ep.idEstadoPlan
        LEFT JOIN catalogos.linea_opex lo ON p.idLineaOpex = lo.idLineaOpex
        WHERE pxs.itemplan_bolsa = :itemplanBolsa
        ORDER BY p.fecha_registro ASC
        """, nativeQuery = true)
    List<ObraHijaDetalleProjection> findObrasHijasByItemplanBolsa(@Param("itemplanBolsa") String itemplanBolsa);
}
```

---

## 6. Lógica de Servicio de Consulta y Cálculo Consolidado

```java
package pe.com.telefonica.masdespliegue.certificacion.service.impl;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import pe.com.telefonica.masdespliegue.certificacion.dto.DetalleHijosQuiebreResponse;
import pe.com.telefonica.masdespliegue.certificacion.dto.ObraHijaQuiebreItemResponse;
import pe.com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.SolicitudOcBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.exception.RecursoNoEncontradoException;
import pe.com.telefonica.masdespliegue.certificacion.repository.DetalleHijosQuiebreRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.MotivoRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.ObraHijaDetalleProjection;
import pe.com.telefonica.masdespliegue.certificacion.service.DetalleHijosQuiebreService;

import java.math.BigDecimal;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class DetalleHijosQuiebreServiceImpl implements DetalleHijosQuiebreService {

    private final DetalleHijosQuiebreRepository detalleRepository;
    private final SolicitudOcBolsaRepository solicitudRepository;
    private final MotivoRepository motivoRepository;

    @Override
    @Transactional(readOnly = true)
    public DetalleHijosQuiebreResponse obtenerDetalleHijosEnQuiebre(String itemplanBolsa) {
        log.info("Consultando obras hijas y diagnóstico de quiebre para bolsa: {}", itemplanBolsa);

        PlanobraBolsaEntity bolsa = detalleRepository.findById(itemplanBolsa)
            .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-OCG-006", "Itemplan Grupal inválido: " + itemplanBolsa));

        SolicitudOcBolsaEntity solicitud = solicitudRepository.findByItemplanBolsa(itemplanBolsa)
            .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-OCG-005", "Solicitud no encontrada para la bolsa: " + itemplanBolsa));

        String motivoDesc = "SIN MOTIVO CATALOGADO";
        if (bolsa.getMotivoQuiebreId() != null) {
            motivoDesc = motivoRepository.findById(bolsa.getMotivoQuiebreId())
                .map(m -> m.getDescripcion())
                .orElse("MOTIVO DESCONOCIDO (" + bolsa.getMotivoQuiebreId() + ")");
        }

        String tipoPpt = bolsa.getIdProductoCapex() != null ? "CAPEX" : "OPEX";

        List<ObraHijaDetalleProjection> projections = detalleRepository.findObrasHijasByItemplanBolsa(itemplanBolsa);

        int totalHijos = projections.size();
        int[] totalActivos = {0};
        int[] totalCancelados = {0};
        BigDecimal[] montoTotal = {BigDecimal.ZERO};

        List<ObraHijaQuiebreItemResponse> items = projections.stream().map(p -> {
            boolean cancelado = p.getIdEstadoPlan() != null && p.getIdEstadoPlan() == 6; // CANCELADO
            if (cancelado) {
                totalCancelados[0]++;
            } else {
                totalActivos[0]++;
                if (p.getMontoMo() != null) {
                    montoTotal[0] = montoTotal[0].add(p.getMontoMo());
                }
            }

            return new ObraHijaQuiebreItemResponse(
                p.getItemplan(),
                p.getIdEstadoPlan(),
                p.getEstadoPlan() != null ? p.getEstadoPlan() : "DESCONOCIDO",
                p.getPep2(),
                p.getCeco(),
                p.getCuenta(),
                p.getAreaFuncional(),
                p.getLineaOpex(),
                p.getMontoMo() != null ? p.getMontoMo() : BigDecimal.ZERO,
                cancelado
            );
        }).toList();

        return new DetalleHijosQuiebreResponse(
            itemplanBolsa,
            solicitud.getCodigoSolicitud(),
            tipoPpt,
            motivoDesc,
            bolsa.getComentarioQuiebre() != null ? bolsa.getComentarioQuiebre() : "",
            bolsa.getFechaQuiebre(),
            bolsa.getUsuarioQuiebre() != null ? bolsa.getUsuarioQuiebre() : "-",
            totalHijos,
            totalActivos[0],
            totalCancelados[0],
            montoTotal[0],
            items
        );
    }
}
```

---

## 7. Pruebas Unitarias Automatizadas (JUnit 5 / Mockito)

```java
package pe.com.telefonica.masdespliegue.certificacion.service;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import pe.com.telefonica.masdespliegue.certificacion.dto.DetalleHijosQuiebreResponse;
import pe.com.telefonica.masdespliegue.certificacion.entity.MotivoEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.PlanobraBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.entity.SolicitudOcBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.repository.DetalleHijosQuiebreRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.MotivoRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.ObraHijaDetalleProjection;
import pe.com.telefonica.masdespliegue.certificacion.service.impl.DetalleHijosQuiebreServiceImpl;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class DetalleHijosQuiebreServiceImplTest {

    @Mock
    private DetalleHijosQuiebreRepository detalleRepository;

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private MotivoRepository motivoRepository;

    @InjectMocks
    private DetalleHijosQuiebreServiceImpl service;

    @Test
    @DisplayName("Debe computar sumatoria consolidada excluyendo obras canceladas correctamente")
    void obtenerDetalleHijos_ExcluyeCanceladas() {
        String itemplanBolsa = "26-0110900010";

        PlanobraBolsaEntity bolsa = new PlanobraBolsaEntity();
        bolsa.setItemplan(itemplanBolsa);
        bolsa.setMotivoQuiebreId(42);
        bolsa.setComentarioQuiebre("Falta de saldo PEP");
        bolsa.setFechaQuiebre(Instant.parse("2026-11-11T19:35:00Z"));
        bolsa.setUsuarioQuiebre("CARLOS.ALVARADO");
        bolsa.setIdProductoCapex(5000045046L);

        SolicitudOcBolsaEntity sol = new SolicitudOcBolsaEntity();
        sol.setCodigoSolicitud("SOL-BOL-2026-0001");
        sol.setItemplanBolsa(itemplanBolsa);

        MotivoEntity motivo = new MotivoEntity();
        motivo.setId(42);
        motivo.setDescripcion("DÉFICIT PRESUPUESTAL SAP PS");

        ObraHijaDetalleProjection h1 = mock(ObraHijaDetalleProjection.class);
        when(h1.getItemplan()).thenReturn("26-0110900011");
        when(h1.getIdEstadoPlan()).thenReturn(2); // EN APROBACIÓN
        when(h1.getMontoMo()).thenReturn(new BigDecimal("18500.000"));

        ObraHijaDetalleProjection h2 = mock(ObraHijaDetalleProjection.class);
        when(h2.getItemplan()).thenReturn("26-0110900015");
        when(h2.getIdEstadoPlan()).thenReturn(6); // CANCELADO
        when(h2.getMontoMo()).thenReturn(new BigDecimal("4000.000"));

        when(detalleRepository.findById(eq(itemplanBolsa))).thenReturn(Optional.of(bolsa));
        when(solicitudRepository.findByItemplanBolsa(eq(itemplanBolsa))).thenReturn(Optional.of(sol));
        when(motivoRepository.findById(eq(42))).thenReturn(Optional.of(motivo));
        when(detalleRepository.findObrasHijasByItemplanBolsa(eq(itemplanBolsa))).thenReturn(List.of(h1, h2));

        DetalleHijosQuiebreResponse response = service.obtenerDetalleHijosEnQuiebre(itemplanBolsa);

        assertNotNull(response);
        assertEquals(2, response.totalHijos());
        assertEquals(1, response.totalActivos());
        assertEquals(1, response.totalCancelados());
        assertEquals(new BigDecimal("18500.000"), response.montoTotalConsolidado(), "Debe excluir los 4000 de la obra cancelada");
        assertEquals("CAPEX", response.tipoPresupuesto());
        assertTrue(response.hijos().get(1).esCancelado());
    }
}
```

---

## 8. Observabilidad, Métricas y Trazabilidad (CoE Observabilidad)

* **Métricas Micrometer:**
  * `http.server.requests.seconds`: Tiempo de respuesta del endpoint de desglose (SLA P95 < 120ms).
  * `custom.certificacion.solicitud_bolsa.hijos_quiebre_consultados.count`: Contador total de inspecciones de obras hijas en quiebre.
* **Trazabilidad Distribuida (AWS X-Ray / OpenTelemetry):**
  * Propagación de encabezado `traceparent` (W3C standard) a través de API Gateway.
* **Logging Estructurado:**
  * Emisión de eventos con claves `correlationId`, `itemplanBolsa`, `totalHijos`, `montoConsolidado` y `executionTimeMs`.

---

## 9. Seguridad, Cumplimiento y Gobierno de APIs

* **Autenticación y Autorización:**
  * JWT Bearer Token con scope obligatorio `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read`.
* **Seguridad y Validación:**
  * Expresión regular de control `^[A-Za-z0-9\-_]{6,30}$` en `@PathVariable` para mitigar ataques de inyección.
* **Cumplimiento de Políticas CoE:**
  * Cumple `Gobierno API.md` (formato JSON estandarizado, versionamiento `/api/v1` y proyecciones inmutables).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Arquitecto de Software** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |
| **Lead Developer Backend** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Especialista de Calidad (QA)** | Equipo Automatización QA | APROBADO | 11/11/2026 |

