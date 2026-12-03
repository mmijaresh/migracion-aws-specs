# Especificación Técnica (SDD): HU-MAS-092

## Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-092`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `catalogos`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `obras.planobra_bolsa`
  * `catalogos.motivo` (`flg_tipo = 7`)
  * `obras.empresacolab`
  * `obras.contrato_padre`
  * `catalogos.estado_solicitud_orden_compra`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` optimizado para Amazon Aurora PostgreSQL Read Replicas
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Reactive Forms, MatTable, MatPaginator)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandejaQuiebre`
  * Permiso DB Legacy: `453` (Módulo Padre 451)
  * Endpoint Legacy: `/SolicitudOcBolsa/listar` (con parámetro `flg_quiebre: 1`)
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:quiebre:read`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Gestor Móvil
    participant UI as Angular 18 (tblBandejaQuiebres)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as QuiebreSolicitudBolsaConsultaController
    participant Svc as QuiebreSolicitudBolsaConsultaService
    participant Repo as SolicitudOcBolsaQuiebreRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Navegación e Invocación Paginada (flg_quiebre = 1)
    Operador->>UI: Accede a Bandeja de Quiebres y pulsa 'Consultar'
    UI->>UI: Activa spinner de carga 'spnCargaBandeja'
    
    UI->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/search (Payload Filtros)
    GW->>Auth: Verifica firma de Token JWT y Scope 'mas_despliegue:solicitud_oc_grupal:quiebre:read'
    Auth-->>Ctrl: Contexto autorizado (Usuario: 'r_sanchez', Roles: [ROLE_ANALISTA_GETEC])

    Note over Ctrl, DB: 2. Ejecución de Query Paginada en Read Replica (@Transactional readOnly=true)
    Ctrl->>Svc: buscarSolicitudesEnQuiebre(request, pageable)
    
    rect rgb(20, 30, 45)
        Svc->>Repo: findSolicitudesQuiebrePaginadas(filtros, pageable)
        Repo->>DB: SELECT s.id, s.codigo_solicitud, s.itemplan_bolsa, pb.flg_quiebre, m.descripcion as motivo, ...<br>FROM certificacion_compras.solicitud_oc_bolsa s<br>INNER JOIN obras.planobra_bolsa pb ON s.itemplan_bolsa = pb.itemplan<br>LEFT JOIN catalogos.motivo m ON pb.motivo_quiebre_id = m.id<br>WHERE pb.flg_quiebre = 1<br>ORDER BY pb.fecha_quiebre DESC<br>LIMIT :size OFFSET :offset
        DB-->>Repo: Page<SolicitudQuiebreProjection>
    end

    Note over Svc, UI: 3. Formateo y Renderizado Reactivo
    Svc->>Svc: Mapea proyecciones a DTOs inmutables con tipología de presupuesto
    Svc-->>Ctrl: PageResponse<SolicitudQuiebreItemResponse>
    Ctrl-->>GW: HTTP 200 OK (JSON estructurado)
    GW-->>UI: Retorna payload paginado
    UI->>UI: Desactiva spinner y renderiza grilla con motivos en ámbar y badges
    UI-->>Operador: Visualización de solicitudes retenidas en quiebre
```

---

## 3. Contrato de Interfaz de Programación (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Más Despliegue - Consulta de Solicitudes en Quiebre
  version: 1.0.0
  description: API REST para la búsqueda y paginación multicriterio de solicitudes de bolsa retenidas en quiebre presupuestal.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/search:
    post:
      tags:
        - Consulta de Quiebres Grupales
      summary: Búsqueda paginada multicriterio de solicitudes de bolsa en quiebre
      operationId: buscarSolicitudesEnQuiebre
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:quiebre:read
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BusquedaSolicitudesQuiebreRequest'
      responses:
        '200':
          description: Listado paginado de solicitudes en quiebre recuperado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageResponseSolicitudQuiebre'
        '400':
          description: Criterios de búsqueda con formato inválido
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Permisos insuficientes (falta scope de quiebres grupales)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de base de datos o servidor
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
            mas_despliegue:solicitud_oc_grupal:quiebre:read: Lectura y consulta de solicitudes en quiebre

  schemas:
    BusquedaSolicitudesQuiebreRequest:
      type: object
      properties:
        codigoSolicitud:
          type: string
          pattern: '^[A-Za-z0-9\-_]{0,30}$'
          example: "SOL-BOL-2026-0001"
        itemplanBolsa:
          type: string
          pattern: '^[A-Za-z0-9\-_]{0,30}$'
          example: "26-0110900010"
        idEstado:
          type: integer
          nullable: true
          example: null
        tipoPresupuesto:
          type: string
          enum: [CAPEX, OPEX]
          nullable: true
          example: "CAPEX"
        page:
          type: integer
          default: 0
          example: 0
        size:
          type: integer
          default: 10
          example: 10
        sortBy:
          type: string
          default: "fechaQuiebre"
          example: "fechaQuiebre"
        sortDirection:
          type: string
          enum: [ASC, DESC]
          default: "DESC"
          example: "DESC"

    PageResponseSolicitudQuiebre:
      type: object
      required:
        - content
        - pageNumber
        - pageSize
        - totalElements
        - totalPages
        - last
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SolicitudQuiebreItemResponse'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 10
        totalElements:
          type: integer
          format: int64
          example: 3
        totalPages:
          type: integer
          example: 1
        last:
          type: boolean
          example: true

    SolicitudQuiebreItemResponse:
      type: object
      required:
        - idSolicitud
        - codigoSolicitud
        - itemplanBolsa
        - idMotivoQuiebre
        - motivoQuiebreDescripcion
        - comentarioQuiebre
        - fechaQuiebre
        - usuarioQuiebre
        - proveedor
        - contratoMarco
        - hijosAprobados
        - totalHijos
        - costoTotal
        - estadoSolicitud
        - tipoPresupuesto
      properties:
        idSolicitud:
          type: integer
          format: int64
          example: 1045
        codigoSolicitud:
          type: string
          example: "SOL-BOL-2026-0001"
        itemplanBolsa:
          type: string
          example: "26-0110900010"
        idMotivoQuiebre:
          type: integer
          example: 42
        motivoQuiebreDescripcion:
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
        proveedor:
          type: string
          example: "COBRA PERU S.A."
        contratoMarco:
          type: string
          example: "CM-2024-FO-01"
        hijosAprobados:
          type: integer
          example: 12
        totalHijos:
          type: integer
          example: 12
        costoTotal:
          type: number
          format: double
          example: 45280.500
        costoSap:
          type: number
          format: double
          nullable: true
          example: null
        estadoSolicitud:
          type: string
          example: "EN QUIEBRE"
        tipoPresupuesto:
          type: string
          enum: [CAPEX, OPEX]
          example: "CAPEX"

    ErrorResponse:
      type: object
      required:
        - codigo
        - mensaje
        - timestamp
      properties:
        codigo:
          type: string
          example: "MSG-MAS-OCG-003"
        mensaje:
          type: string
          example: "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."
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

public record BusquedaSolicitudesQuiebreRequest(
    String codigoSolicitud,
    String itemplanBolsa,
    Integer idEstado,
    String tipoPresupuesto,
    int page,
    int size,
    String sortBy,
    String sortDirection
) {
    public BusquedaSolicitudesQuiebreRequest {
        if (page < 0) page = 0;
        if (size <= 0 || size > 100) size = 10;
        if (sortBy == null || sortBy.isBlank()) sortBy = "fechaQuiebre";
        if (sortDirection == null || (!sortDirection.equalsIgnoreCase("ASC") && !sortDirection.equalsIgnoreCase("DESC"))) {
            sortDirection = "DESC";
        }
    }
}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.math.BigDecimal;
import java.time.Instant;

public record SolicitudQuiebreItemResponse(
    Long idSolicitud,
    String codigoSolicitud,
    String itemplanBolsa,
    Integer idMotivoQuiebre,
    String motivoQuiebreDescripcion,
    String comentarioQuiebre,
    Instant fechaQuiebre,
    String usuarioQuiebre,
    String proveedor,
    String contratoMarco,
    int hijosAprobados,
    int totalHijos,
    BigDecimal costoTotal,
    BigDecimal costoSap,
    String estadoSolicitud,
    String tipoPresupuesto
) {}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.dto;

import java.util.List;

public record PageResponse<T>(
    List<T> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean last
) {}
```

---

## 5. Diseño de Consultas y Repositorio JPA (Read Replica)

```java
package pe.com.telefonica.masdespliegue.certificacion.repository.projection;

import java.math.BigDecimal;
import java.time.Instant;

public interface SolicitudQuiebreProjection {
    Long getIdSolicitud();
    String getCodigoSolicitud();
    String getItemplanBolsa();
    Integer getIdMotivoQuiebre();
    String getMotivoQuiebreDescripcion();
    String getComentarioQuiebre();
    Instant getFechaQuiebre();
    String getUsuarioQuiebre();
    String getProveedor();
    String getContratoMarco();
    Integer getHijosAprobados();
    Integer getTotalHijos();
    BigDecimal getCostoTotal();
    BigDecimal getCostoSap();
    String getEstadoSolicitud();
    String getTipoPresupuesto();
}
```

```java
package pe.com.telefonica.masdespliegue.certificacion.repository;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import pe.com.telefonica.masdespliegue.certificacion.entity.SolicitudOcBolsaEntity;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.SolicitudQuiebreProjection;

@Repository
public interface SolicitudOcBolsaQuiebreRepository extends JpaRepository<SolicitudOcBolsaEntity, Long> {

    @Query(value = """
        SELECT 
            s.id AS idSolicitud,
            s.codigo_solicitud AS codigoSolicitud,
            s.itemplan_bolsa AS itemplanBolsa,
            pb.motivo_quiebre_id AS idMotivoQuiebre,
            COALESCE(m.descripcion, 'SIN MOTIVO') AS motivoQuiebreDescripcion,
            pb.comentario_quiebre AS comentarioQuiebre,
            pb.fecha_quiebre AS fechaQuiebre,
            pb.usuario_quiebre AS usuarioQuiebre,
            ec.empresaColabDesc AS proveedor,
            cp.contrato_padre_codigo AS contratoMarco,
            s.hijos_aprobados AS hijosAprobados,
            s.total_hijos AS totalHijos,
            s.costo_solicitud AS costoTotal,
            s.costo_sap AS costoSap,
            'EN QUIEBRE' AS estadoSolicitud,
            CASE WHEN pb.id_producto_capex IS NOT NULL THEN 'CAPEX' ELSE 'OPEX' END AS tipoPresupuesto
        FROM certificacion_compras.solicitud_oc_bolsa s
        INNER JOIN obras.planobra_bolsa pb ON s.itemplan_bolsa = pb.itemplan
        LEFT JOIN catalogos.motivo m ON pb.motivo_quiebre_id = m.id
        LEFT JOIN obras.empresacolab ec ON s.id_empresa_colab = ec.idEmpresaColab
        LEFT JOIN obras.contrato_padre cp ON s.id_contrato_padre = cp.id
        WHERE pb.flg_quiebre = 1
          AND (:codigoSolicitud IS NULL OR UPPER(s.codigo_solicitud) LIKE UPPER(CONCAT('%', :codigoSolicitud, '%')))
          AND (:itemplanBolsa IS NULL OR UPPER(s.itemplan_bolsa) LIKE UPPER(CONCAT('%', :itemplanBolsa, '%')))
          AND (:tipoPresupuesto IS NULL OR 
               (:tipoPresupuesto = 'CAPEX' AND pb.id_producto_capex IS NOT NULL) OR 
               (:tipoPresupuesto = 'OPEX' AND pb.id_producto_capex IS NULL))
        ORDER BY pb.fecha_quiebre DESC
        """,
        countQuery = """
        SELECT COUNT(s.id)
        FROM certificacion_compras.solicitud_oc_bolsa s
        INNER JOIN obras.planobra_bolsa pb ON s.itemplan_bolsa = pb.itemplan
        WHERE pb.flg_quiebre = 1
          AND (:codigoSolicitud IS NULL OR UPPER(s.codigo_solicitud) LIKE UPPER(CONCAT('%', :codigoSolicitud, '%')))
          AND (:itemplanBolsa IS NULL OR UPPER(s.itemplan_bolsa) LIKE UPPER(CONCAT('%', :itemplanBolsa, '%')))
          AND (:tipoPresupuesto IS NULL OR 
               (:tipoPresupuesto = 'CAPEX' AND pb.id_producto_capex IS NOT NULL) OR 
               (:tipoPresupuesto = 'OPEX' AND pb.id_producto_capex IS NULL))
        """,
        nativeQuery = true)
    Page<SolicitudQuiebreProjection> findSolicitudesQuiebre(
        @Param("codigoSolicitud") String codigoSolicitud,
        @Param("itemplanBolsa") String itemplanBolsa,
        @Param("tipoPresupuesto") String tipoPresupuesto,
        Pageable pageable
    );
}
```

---

## 6. Lógica de Servicio de Consulta

```java
package pe.com.telefonica.masdespliegue.certificacion.service.impl;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import pe.com.telefonica.masdespliegue.certificacion.dto.BusquedaSolicitudesQuiebreRequest;
import pe.com.telefonica.masdespliegue.certificacion.dto.PageResponse;
import pe.com.telefonica.masdespliegue.certificacion.dto.SolicitudQuiebreItemResponse;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaQuiebreRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.SolicitudQuiebreProjection;
import pe.com.telefonica.masdespliegue.certificacion.service.QuiebreSolicitudBolsaConsultaService;

import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class QuiebreSolicitudBolsaConsultaServiceImpl implements QuiebreSolicitudBolsaConsultaService {

    private final SolicitudOcBolsaQuiebreRepository quiebreRepository;

    @Override
    @Transactional(readOnly = true)
    public PageResponse<SolicitudQuiebreItemResponse> buscarSolicitudesEnQuiebre(BusquedaSolicitudesQuiebreRequest request) {
        log.info("Consultando solicitudes de bolsa en quiebre presupuestal (flg_quiebre = 1). Filtros: {}", request);

        Pageable pageable = PageRequest.of(request.page(), request.size());

        String codSol = (request.codigoSolicitud() != null && !request.codigoSolicitud().isBlank()) 
            ? request.codigoSolicitud().trim() : null;
        String ipBolsa = (request.itemplanBolsa() != null && !request.itemplanBolsa().isBlank()) 
            ? request.itemplanBolsa().trim() : null;
        String tipoPpt = (request.tipoPresupuesto() != null && !request.tipoPresupuesto().isBlank()) 
            ? request.tipoPresupuesto().trim() : null;

        Page<SolicitudQuiebreProjection> page = quiebreRepository.findSolicitudesQuiebre(codSol, ipBolsa, tipoPpt, pageable);

        List<SolicitudQuiebreItemResponse> items = page.getContent().stream().map(p -> new SolicitudQuiebreItemResponse(
            p.getIdSolicitud(),
            p.getCodigoSolicitud(),
            p.getItemplanBolsa(),
            p.getIdMotivoQuiebre(),
            p.getMotivoQuiebreDescripcion(),
            p.getComentarioQuiebre() != null ? p.getComentarioQuiebre() : "",
            p.getFechaQuiebre(),
            p.getUsuarioQuiebre() != null ? p.getUsuarioQuiebre() : "-",
            p.getProveedor() != null ? p.getProveedor() : "-",
            p.getContratoMarco() != null ? p.getContratoMarco() : "-",
            p.getHijosAprobados() != null ? p.getHijosAprobados() : 0,
            p.getTotalHijos() != null ? p.getTotalHijos() : 0,
            p.getCostoTotal(),
            p.getCostoSap(),
            p.getEstadoSolicitud(),
            p.getTipoPresupuesto()
        )).toList();

        return new PageResponse<>(
            items,
            page.getNumber(),
            page.getSize(),
            page.getTotalElements(),
            page.getTotalPages(),
            page.isLast()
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
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import pe.com.telefonica.masdespliegue.certificacion.dto.BusquedaSolicitudesQuiebreRequest;
import pe.com.telefonica.masdespliegue.certificacion.dto.PageResponse;
import pe.com.telefonica.masdespliegue.certificacion.dto.SolicitudQuiebreItemResponse;
import pe.com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaQuiebreRepository;
import pe.com.telefonica.masdespliegue.certificacion.repository.projection.SolicitudQuiebreProjection;
import pe.com.telefonica.masdespliegue.certificacion.service.impl.QuiebreSolicitudBolsaConsultaServiceImpl;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class QuiebreSolicitudBolsaConsultaServiceImplTest {

    @Mock
    private SolicitudOcBolsaQuiebreRepository quiebreRepository;

    @InjectMocks
    private QuiebreSolicitudBolsaConsultaServiceImpl service;

    @Test
    @DisplayName("Debe retornar listado paginado de solicitudes en quiebre exitosamente")
    void buscarSolicitudesEnQuiebre_Exitoso() {
        BusquedaSolicitudesQuiebreRequest request = new BusquedaSolicitudesQuiebreRequest(
            "SOL-BOL", null, null, "CAPEX", 0, 10, "fechaQuiebre", "DESC"
        );

        SolicitudQuiebreProjection proj = mock(SolicitudQuiebreProjection.class);
        when(proj.getIdSolicitud()).thenReturn(1045L);
        when(proj.getCodigoSolicitud()).thenReturn("SOL-BOL-2026-0001");
        when(proj.getItemplanBolsa()).thenReturn("26-0110900010");
        when(proj.getIdMotivoQuiebre()).thenReturn(42);
        when(proj.getMotivoQuiebreDescripcion()).thenReturn("DÉFICIT PRESUPUESTAL SAP PS");
        when(proj.getComentarioQuiebre()).thenReturn("Falta saldo");
        when(proj.getFechaQuiebre()).thenReturn(Instant.parse("2026-11-11T19:35:00Z"));
        when(proj.getUsuarioQuiebre()).thenReturn("CARLOS.ALVARADO");
        when(proj.getProveedor()).thenReturn("COBRA PERU S.A.");
        when(proj.getContratoMarco()).thenReturn("CM-2024-FO-01");
        when(proj.getHijosAprobados()).thenReturn(12);
        when(proj.getTotalHijos()).thenReturn(12);
        when(proj.getCostoTotal()).thenReturn(new BigDecimal("45280.500"));
        when(proj.getCostoSap()).thenReturn(null);
        when(proj.getEstadoSolicitud()).thenReturn("EN QUIEBRE");
        when(proj.getTipoPresupuesto()).thenReturn("CAPEX");

        Page<SolicitudQuiebreProjection> page = new PageImpl<>(List.of(proj), PageRequest.of(0, 10), 1);
        when(quiebreRepository.findSolicitudesQuiebre(eq("SOL-BOL"), isNull(), eq("CAPEX"), any()))
            .thenReturn(page);

        PageResponse<SolicitudQuiebreItemResponse> response = service.buscarSolicitudesEnQuiebre(request);

        assertNotNull(response);
        assertEquals(1, response.totalElements());
        assertEquals("SOL-BOL-2026-0001", response.content().get(0).codigoSolicitud());
        assertEquals("EN QUIEBRE", response.content().get(0).estadoSolicitud());
        assertEquals("CAPEX", response.content().get(0).tipoPresupuesto());
    }
}
```

---

## 8. Observabilidad, Métricas y Trazabilidad (CoE Observabilidad)

* **Métricas Micrometer:**
  * `http.server.requests.seconds`: Tiempo de respuesta de consulta paginada (SLA P95 < 150ms).
  * `custom.certificacion.solicitud_bolsa.quiebres_consultados.count`: Contador total de búsquedas en la bandeja de quiebres.
* **Trazabilidad Distribuida (AWS X-Ray / OpenTelemetry):**
  * Propagación de encabezado `traceparent` (W3C Trace Context) desde API Gateway hacia el microservicio.
* **Logging Estructurado:**
  * Emisión de logs en formato JSON con campos `correlationId`, `filtros`, `totalRegistros` y `executionTimeMs`.

---

## 9. Seguridad, Cumplimiento y Gobierno de APIs

* **Autenticación y Autorización:**
  * JWT Bearer Token con scope obligatorio `mas_despliegue:solicitud_oc_grupal:quiebre:read`.
* **Seguridad de Datos:**
  * Prevención de inyección SQL mediante consultas parametrizadas nativas con `@Param`.
* **Cumplimiento de Políticas CoE:**
  * Cumple las directivas de `Gobierno API.md` (paginación estandarizada, códigos HTTP semánticos y DTOs inmutables).

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Arquitecto de Software** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |
| **Lead Developer Backend** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Especialista de Calidad (QA)** | Equipo Automatización QA | APROBADO | 11/11/2026 |

