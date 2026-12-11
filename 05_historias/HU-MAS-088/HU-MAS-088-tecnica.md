# Especificación Técnica (SDD): HU-MAS-088

## Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-088`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `catalogos`, `seguridad`
* **Tablas Principales:** 
  * `certificacion_compras.solicitud_oc_bolsa`
  * `obras.planobra_bolsa`
  * `obras.planobra`
  * `catalogos.proveedor`
  * `catalogos.contrato_marco`
  * `seguridad.usuario`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` para optimización de réplicas de lectura de Aurora
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Material Table serverSide pagination, HttpClient)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `SolicitudOcBolsa/getBandeja`
  * Permiso DB Legacy: `452` (Módulo Padre 451)
  * Endpoint Legacy: `/SolicitudOcBolsa/listar`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:solicitud_oc_grupal:bandeja:read`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Móvil / Analista GETEC
    participant UI as Angular 18 (pnlFiltrosBandejaGrupal)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as BandejaOcGrupalController
    participant Svc as BandejaOcGrupalService
    participant Repo as SolicitudOcBolsaRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Petición Paginada con Filtros Multicriterio
    Operador->>UI: Ingresa criterios (cód. solicitud, Itemplan, estado) y pulsa 'Buscar'
    UI->>UI: Activa spinner de carga 'spnCargandoBandejaGrupal'
    
    UI->>GW: POST /api/v1/mas-despliegue/solicitudes-oc-grupal/listar<br>(JSON: ListarSolicitudesOcGrupalRequest)
    GW->>Auth: Valida Token JWT y evalúa Scope
    Auth-->>Ctrl: Autorizado (SecurityContext: sub="usr_calvarado", roles=[ROLE_GESTOR_MOVIL])

    Note over Ctrl, DB: 2. Ejecución de Consulta No Bloqueante (@Transactional readOnly=true)
    Ctrl->>Svc: listarSolicitudesGrupal(request, pageable)
    
    rect rgb(20, 30, 45)
        Note over Svc, DB: Filtrado Obligatorio de Quiebres y Agregación de Obras Hijas
        Svc->>Repo: findSolicitudesBolsaPaginadas(filtros, pageable)
        Repo->>DB: SELECT s.*, prov.razon_social, cm.codigo_contrato, COUNT(h.*) ...<br>WHERE s.flg_quiebre = 0 AND ...<br>GROUP BY s.id ... LIMIT :limit OFFSET :offset
        DB-->>Repo: Page<SolicitudOcBolsaProjection>
    end

    Svc->>Svc: Mapea a DTOs tipados y evalúa flags booleanos (permiteAtender, permiteQuiebre)
    Svc-->>Ctrl: PageResponse<SolicitudOcGrupalDto>
    Ctrl-->>GW: HTTP 200 OK (JSON Paginado)
    GW-->>UI: Retorna datos de solicitudes y metadatos de paginación

    Note over UI, Operador: 3. Renderizado Reactivo y Habilitación Condicional de Acciones
    UI->>UI: Desactiva spinner, actualiza signals y renderiza MatTable
    UI->>UI: Si estado == 1 (PENDIENTE) -> Muestra botones 'Atender' y 'Enviar a Quiebre'
    UI->>UI: Si estado != 1 -> Oculta o inhabilita 'Atender' y 'Enviar a Quiebre'
    UI-->>Operador: Grilla interactiva lista para navegación
```

---

## 3. Contrato de API (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: Microservicio Obras Mas Despliegue - Bandeja de Solicitudes OC Grupal
  description: Servicio de consulta paginada y filtrado multicriterio para el monitoreo de solicitudes de órdenes de compra en bolsas grupales.
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/listar:
    post:
      summary: Consulta paginada multicriterio de solicitudes de bolsa activas
      description: |
        Retorna el listado paginado serverSide de solicitudes de bolsas grupales excluyendo
        automáticamente los registros retenidos en quiebre (flg_quiebre = 0), calculando la proporción
        de obras hijas aprobadas y resolviendo banderas condicionales de acción por fila.
      operationId: listarSolicitudesOcGrupal
      security:
        - BearerAuth:
            - mas_despliegue:solicitud_oc_grupal:bandeja:read
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ListarSolicitudesOcGrupalRequest'
      responses:
        '200':
          description: Listado paginado obtenido exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageResponseSolicitudOcGrupalDto'
        '400':
          description: Parámetros de paginación o filtros inválidos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '401':
          description: Token de autenticación ausente o expirado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Permiso DB 452 o Scope insuficiente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de servidor en la consulta de réplica de lectura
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
    ListarSolicitudesOcGrupalRequest:
      type: object
      properties:
        codigoSolicitud:
          type: string
          maxLength: 14
          nullable: true
          example: "20240010000001"
        itemplanBolsa:
          type: string
          maxLength: 15
          nullable: true
          example: "24-0010000001"
        estadoSolicitud:
          type: integer
          nullable: true
          description: "1 = PENDIENTE, 2 = ATENDIDO, 3 = CANCELADO, 4 = EN QUIEBRE"
          example: 1
        page:
          type: integer
          minimum: 0
          default: 0
          example: 0
        size:
          type: integer
          minimum: 1
          maximum: 100
          default: 10
          example: 10
        sortBy:
          type: string
          default: "fechaCreacion"
          example: "fechaCreacion"
        sortDirection:
          type: string
          enum: [ASC, DESC]
          default: "DESC"
          example: "DESC"

    PageResponseSolicitudOcGrupalDto:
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
            $ref: '#/components/schemas/SolicitudOcGrupalDto'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 10
        totalElements:
          type: integer
          format: int64
          example: 45
        totalPages:
          type: integer
          example: 5
        last:
          type: boolean
          example: false

    SolicitudOcGrupalDto:
      type: object
      required:
        - id
        - codigoSolicitud
        - itemplanBolsa
        - tipoSolicitud
        - tipoTransaccionDescripcion
        - proveedor
        - hijosAprobados
        - totalHijos
        - costoTotalSolicitud
        - estado
        - estadoDescripcion
        - tipoPresupuesto
        - tipoPresupuestoDescripcion
        - permiteAtender
        - permiteQuiebre
      properties:
        id:
          type: integer
          format: int64
          example: 10452
        codigoSolicitud:
          type: string
          example: "20240010000001"
        itemplanBolsa:
          type: string
          example: "24-0010000001"
        tipoSolicitud:
          type: integer
          example: 1
        tipoTransaccionDescripcion:
          type: string
          example: "CREACIÓN DE OC"
        proveedor:
          type: string
          example: "COBRA PERU S.A."
        contratoMarco:
          type: string
          nullable: true
          example: "CM-2024-TDP-001"
        hijosAprobados:
          type: integer
          example: 12
        totalHijos:
          type: integer
          example: 12
        costoTotalSolicitud:
          type: number
          format: double
          example: 48500.000
        costoSap:
          type: number
          format: double
          nullable: true
          example: 48500.000
        cestaSap:
          type: string
          nullable: true
          example: "CST-2024-9981"
        ordenCompraSap:
          type: string
          nullable: true
          example: "OC-4500987123"
        estado:
          type: integer
          example: 1
        estadoDescripcion:
          type: string
          example: "PENDIENTE"
        tipoPresupuesto:
          type: integer
          example: 1
        tipoPresupuestoDescripcion:
          type: string
          example: "CAPEX"
        gestorEmisor:
          type: string
          nullable: true
          example: "Carlos Alvarado"
        fechaCreacion:
          type: string
          format: date-time
          example: "2026-11-10T14:30:00Z"
        validadorGetec:
          type: string
          nullable: true
          example: "Ana Lucía Méndez"
        fechaValidacion:
          type: string
          format: date-time
          nullable: true
          example: "2026-11-11T19:15:30Z"
        permiteAtender:
          type: boolean
          example: true
        permiteQuiebre:
          type: boolean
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
          example: 403
        error:
          type: string
          example: "Forbidden"
        codigoMensaje:
          type: string
          example: "MSG-MAS-OCG-002"
        message:
          type: string
          example: "Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal."
```

---

## 4. Modelos de Datos DTO (Java 21 Records con Bean Validation)

```java
package com.telefonica.masdespliegue.certificacion.dto.request;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

/**
 * Filtros de búsqueda y parámetros de paginación para la bandeja de solicitudes OC grupal.
 */
public record ListarSolicitudesOcGrupalRequest(
    @Size(max = 14, message = "El código de solicitud no puede superar 14 caracteres")
    String codigoSolicitud,

    @Size(max = 15, message = "El Itemplan Bolsa no puede superar 15 caracteres")
    String itemplanBolsa,

    Integer estadoSolicitud,

    @Min(value = 0, message = "El número de página no puede ser negativo")
    Integer page,

    @Min(value = 1, message = "El tamaño de página debe ser al menos 1")
    @Max(value = 100, message = "El tamaño de página no puede exceder 100")
    Integer size,

    String sortBy,

    @Pattern(regexp = "^(ASC|DESC)$", message = "La dirección de ordenamiento debe ser ASC o DESC")
    String sortDirection
) {
    public ListarSolicitudesOcGrupalRequest {
        if (page == null) page = 0;
        if (size == null) size = 10;
        if (sortBy == null || sortBy.isBlank()) sortBy = "fechaCreacion";
        if (sortDirection == null || sortDirection.isBlank()) sortDirection = "DESC";
    }
}

package com.telefonica.masdespliegue.certificacion.dto.response;

import java.math.BigDecimal;
import java.time.Instant;

/**
 * Fila consolidada de la grilla de solicitudes de bolsa grupal.
 */
public record SolicitudOcGrupalDto(
    Long id,
    String codigoSolicitud,
    String itemplanBolsa,
    Integer tipoSolicitud,
    String tipoTransaccionDescripcion,
    String proveedor,
    String contratoMarco,
    int hijosAprobados,
    int totalHijos,
    BigDecimal costoTotalSolicitud,
    BigDecimal costoSap,
    String cestaSap,
    String ordenCompraSap,
    Integer estado,
    String estadoDescripcion,
    Integer tipoPresupuesto,
    String tipoPresupuestoDescripcion,
    String gestorEmisor,
    Instant fechaCreacion,
    String validadorGetec,
    Instant fechaValidacion,
    boolean permiteAtender,
    boolean permiteQuiebre
) {}

package com.telefonica.masdespliegue.certificacion.dto.response;

import java.util.List;

/**
 * Envoltorio genérico de paginación serverSide.
 */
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

## 5. Implementación del Servicio de Consulta (`@Transactional(readOnly = true)`)

```java
package com.telefonica.masdespliegue.certificacion.service.impl;

import com.telefonica.masdespliegue.certificacion.dto.request.ListarSolicitudesOcGrupalRequest;
import com.telefonica.masdespliegue.certificacion.dto.response.PageResponse;
import com.telefonica.masdespliegue.certificacion.dto.response.SolicitudOcGrupalDto;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.projection.SolicitudOcBolsaProjection;
import com.telefonica.masdespliegue.certificacion.service.BandejaOcGrupalService;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class BandejaOcGrupalServiceImpl implements BandejaOcGrupalService {

    private final SolicitudOcBolsaRepository repository;
    private final MeterRegistry meterRegistry;

    public BandejaOcGrupalServiceImpl(SolicitudOcBolsaRepository repository, MeterRegistry meterRegistry) {
        this.repository = repository;
        this.meterRegistry = meterRegistry;
    }

    @Override
    @Transactional(readOnly = true)
    public PageResponse<SolicitudOcGrupalDto> listarSolicitudesGrupal(ListarSolicitudesOcGrupalRequest request) {
        Timer.Sample timer = Timer.start(meterRegistry);

        Sort.Direction direction = Sort.Direction.fromString(request.sortDirection());
        Pageable pageable = PageRequest.of(request.page(), request.size(), Sort.by(direction, request.sortBy()));

        try {
            Page<SolicitudOcBolsaProjection> pageResult = repository.findSolicitudesBolsaPaginadas(
                    request.codigoSolicitud(),
                    request.itemplanBolsa(),
                    request.estadoSolicitud(),
                    pageable
            );

            List<SolicitudOcGrupalDto> dtos = pageResult.getContent().stream()
                    .map(this::mapToDto)
                    .toList();

            Counter.builder("mas_despliegue.bandeja_oc_grupal.consultas")
                    .register(meterRegistry)
                    .increment();

            return new PageResponse<>(
                    dtos,
                    pageResult.getNumber(),
                    pageResult.getSize(),
                    pageResult.getTotalElements(),
                    pageResult.getTotalPages(),
                    pageResult.isLast()
            );

        } finally {
            timer.stop(Timer.builder("mas_despliegue.bandeja_oc_grupal.duration")
                    .register(meterRegistry));
        }
    }

    private SolicitudOcGrupalDto mapToDto(SolicitudOcBolsaProjection p) {
        boolean esPendiente = (p.getEstado() != null && p.getEstado() == 1);

        return new SolicitudOcGrupalDto(
                p.getId(),
                p.getCodigoSolicitud(),
                p.getItemplanBolsa(),
                p.getTipoSolicitud(),
                p.getTipoTransaccionDescripcion(),
                p.getProveedor(),
                p.getContratoMarco(),
                p.getHijosAprobados(),
                p.getTotalHijos(),
                p.getCostoTotalSolicitud(),
                p.getCostoSap(),
                p.getCestaSap(),
                p.getOrdenCompraSap(),
                p.getEstado(),
                p.getEstadoDescripcion(),
                p.getTipoPresupuesto(),
                p.getTipoPresupuestoDescripcion(),
                p.getGestorEmisor(),
                p.getFechaCreacion(),
                p.getValidadorGetec(),
                p.getFechaValidacion(),
                esPendiente, // permiteAtender (Visible solo si PENDIENTE)
                esPendiente  // permiteQuiebre (Visible solo si PENDIENTE)
        );
    }
}
```

---

## 6. Persistencia y Consultas de Optimización (Aurora PostgreSQL)

```sql
-- Índice B-Tree para optimización de paginación y exclusión de quiebres
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_bolsa_bandeja
    ON certificacion_compras.solicitud_oc_bolsa (flg_quiebre, estado, fecha_creacion DESC);

-- Índice de búsqueda para filtros textuales
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_bolsa_busqueda
    ON certificacion_compras.solicitud_oc_bolsa (codigo_solicitud, itemplan_bolsa);

-- Query de ejecución nativa optimizada en Repository
SELECT 
    s.id,
    s.codigo_solicitud AS codigoSolicitud,
    s.itemplan_bolsa AS itemplanBolsa,
    s.tipo_solicitud AS tipoSolicitud,
    CASE s.tipo_solicitud 
        WHEN 1 THEN 'CREACIÓN DE OC'
        WHEN 2 THEN 'EDICIÓN DE OC'
        WHEN 4 THEN 'ANULACIÓN DE OC'
        ELSE 'OTRO'
    END AS tipoTransaccionDescripcion,
    COALESCE(prov.razon_social, 'SIN PROVEEDOR') AS proveedor,
    cm.codigo_contrato AS contratoMarco,
    COUNT(CASE WHEN h.id_estado_plan = 2 THEN 1 END) AS hijosAprobados,
    COUNT(h.itemplan) AS totalHijos,
    s.costo_web AS costoTotalSolicitud,
    s.costo_sap AS costoSap,
    s.cesta AS cestaSap,
    s.orden_compra AS ordenCompraSap,
    s.estado AS estado,
    CASE s.estado
        WHEN 1 THEN 'PENDIENTE'
        WHEN 2 THEN 'ATENDIDO'
        WHEN 3 THEN 'CANCELADO'
        WHEN 4 THEN 'EN QUIEBRE'
        ELSE 'DESCONOCIDO'
    END AS estadoDescripcion,
    b.tipo_presupuesto AS tipoPresupuesto,
    CASE b.tipo_presupuesto WHEN 1 THEN 'CAPEX' ELSE 'OPEX' END AS tipoPresupuestoDescripcion,
    u_crea.nombre_completo AS gestorEmisor,
    s.fecha_creacion AS fechaCreacion,
    u_val.nombre_completo AS validadorGetec,
    s.fecha_atencion AS fechaValidacion
FROM certificacion_compras.solicitud_oc_bolsa s
INNER JOIN obras.planobra_bolsa b ON s.itemplan_bolsa = b.itemplan
LEFT JOIN catalogos.proveedor prov ON b.id_proveedor = prov.id
LEFT JOIN catalogos.contrato_marco cm ON b.id_contrato_marco = cm.id
LEFT JOIN obras.planobra h ON h.itemplan_padre = b.itemplan
LEFT JOIN seguridad.usuario u_crea ON s.usuario_creacion_id = u_crea.id
LEFT JOIN seguridad.usuario u_val ON s.usuario_atencion_id = u_val.id
WHERE s.flg_quiebre = 0
  AND (:codigoSolicitud IS NULL OR s.codigo_solicitud ILIKE CONCAT('%', :codigoSolicitud, '%'))
  AND (:itemplanBolsa IS NULL OR s.itemplan_bolsa ILIKE CONCAT('%', :itemplanBolsa, '%'))
  AND (:estadoSolicitud IS NULL OR s.estado = :estadoSolicitud)
GROUP BY s.id, b.itemplan, prov.razon_social, cm.codigo_contrato, u_crea.nombre_completo, u_val.nombre_completo;
```

---

## 7. Pruebas Unitarias y de Integración (JUnit 5 + Mockito)

```java
package com.telefonica.masdespliegue.certificacion.service;

import com.telefonica.masdespliegue.certificacion.dto.request.ListarSolicitudesOcGrupalRequest;
import com.telefonica.masdespliegue.certificacion.dto.response.PageResponse;
import com.telefonica.masdespliegue.certificacion.dto.response.SolicitudOcGrupalDto;
import com.telefonica.masdespliegue.certificacion.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.certificacion.repository.projection.SolicitudOcBolsaProjection;
import com.telefonica.masdespliegue.certificacion.service.impl.BandejaOcGrupalServiceImpl;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class BandejaOcGrupalServiceTest {

    @Mock
    private SolicitudOcBolsaRepository repository;

    private BandejaOcGrupalService service;

    @BeforeEach
    void setUp() {
        service = new BandejaOcGrupalServiceImpl(repository, new SimpleMeterRegistry());
    }

    @Test
    @DisplayName("Debe listar solicitudes paginadas y resolver permiteAtender=true solo para PENDIENTE")
    void debeListarSolicitudesYResolverBanderasCondicionales() {
        // Arrange
        SolicitudOcBolsaProjection p1 = mock(SolicitudOcBolsaProjection.class);
        when(p1.getId()).thenReturn(101L);
        when(p1.getCodigoSolicitud()).thenReturn("20240010000001");
        when(p1.getItemplanBolsa()).thenReturn("24-0010000001");
        when(p1.getEstado()).thenReturn(1); // PENDIENTE
        when(p1.getCostoTotalSolicitud()).thenReturn(BigDecimal.valueOf(48500.00));

        SolicitudOcBolsaProjection p2 = mock(SolicitudOcBolsaProjection.class);
        when(p2.getId()).thenReturn(102L);
        when(p2.getCodigoSolicitud()).thenReturn("20240010000002");
        when(p2.getItemplanBolsa()).thenReturn("24-0010000002");
        when(p2.getEstado()).thenReturn(2); // ATENDIDO
        when(p2.getCostoTotalSolicitud()).thenReturn(BigDecimal.valueOf(12000.00));

        Page<SolicitudOcBolsaProjection> mockPage = new PageImpl<>(List.of(p1, p2));
        when(repository.findSolicitudesBolsaPaginadas(any(), any(), any(), any(Pageable.class))).thenReturn(mockPage);

        ListarSolicitudesOcGrupalRequest request = new ListarSolicitudesOcGrupalRequest(
                null, null, null, 0, 10, "fechaCreacion", "DESC"
        );

        // Act
        PageResponse<SolicitudOcGrupalDto> response = service.listarSolicitudesGrupal(request);

        // Assert
        assertThat(response.content()).hasSize(2);
        assertThat(response.content().get(0).permiteAtender()).isTrue();
        assertThat(response.content().get(0).permiteQuiebre()).isTrue();
        assertThat(response.content().get(1).permiteAtender()).isFalse();
        assertThat(response.content().get(1).permiteQuiebre()).isFalse();
    }
}
```

---

## 8. Seguridad, Perfilamiento y Autorización (ABAC / OAuth2)

* **Seguridad Declarativa:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:bandeja:read')")`
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Sanitización de Consultas:** Parámetros de búsqueda sanitizados mediante Bindings JPA para prevención absoluta de SQL Injection.

---

## 9. Observabilidad, Métricas y Trazabilidad (CoE)

* **Métricas Clave (Micrometer):**
  * `mas_despliegue.bandeja_oc_grupal.consultas` (Counter): Cuenta la frecuencia de búsquedas ejecutadas en la bandeja.
  * `mas_despliegue.bandeja_oc_grupal.duration` (Timer): Mide la latencia de respuesta en la réplica de lectura.
* **Logging Estructurado:** Formato JSON contextualizado con `traceId`, `spanId`, `usuario_id`, `pagina` y `filtros_aplicados`.

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Dominio CoE | Lineamiento Aplicado | Evidencia Técnica en HU-MAS-088 |
|---|---|---|
| **Gobierno API** | RESTful Contracts & Paginación Canónica | OpenAPI 3.0 con schema de paginación serverSide y records Java 21 inmutables. |
| **Arquitectura Cloud** | Réplica de Lectura Aurora | `@Transactional(readOnly = true)` redirigido al endpoint de lectura del cluster Aurora. |
| **DevSecOps** | Autenticación OAuth2 y ABAC | Scope granular `:bandeja:read` y claims de segmento validados. |
| **FinOps** | Optimización de índices de base de datos | Índices B-Tree compuestos en `(flg_quiebre, estado, fecha_creacion DESC)` para evitar Table Scans. |
| **Observabilidad** | Telemetría y Contadores | Instrumentación Micrometer integrada en el pipeline del servicio. |

