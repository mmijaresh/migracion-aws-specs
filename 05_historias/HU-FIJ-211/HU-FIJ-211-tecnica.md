---
id: "HU-FIJ-211"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-211 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Controlador Legacy:** `controllers/cf_liquidacion/C_liquidacion.php::index` / `getTablaLiquidacion`  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La solución se alinea estrictamente con los lineamientos corporativos del arquetipo cloud target de Telefónica del Perú:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / RxJS / Signals | Interfaz web reactiva con gestión de estado mediante Angular Signals, paginación configurable y búsqueda reactiva con `debounceTime(300)`. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación perimetral de JWT Bearer, verificación de scopes `fija:capex:approve`, limitación de tasa (Rate Limiting) y enrutamiento hacia la VPC privada. |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular con arquitectura hexagonal, Spring Data JPA, Spring Security y especificaciones JPA para filtrado multicriterio dinámico. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia relacional optimizada con índices B-Tree compuestos parciales para la resolución ultra-rápida de la triple condición de visibilidad. |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | Clúster gestionado de mensajería para auditoría de accesos y sincronización de estados con sistemas de reportería analítica. |
| **Observabilidad** | OpenTelemetry / Micrometer / CloudWatch | Métricas de latencia de consulta, distribución de filtros de búsqueda y trazas distribuidas bajo estándares W3C TraceContext. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

El acceso a la consola y a sus endpoints REST está protegido mediante autenticación centralizada OAuth2 / JWT.

### 2.1 Especificación de Scopes y Permisos
* **Scope OAuth2 Requerido:** `fija:capex:approve` (primario), `fija:materiales:audit`
* **Permiso DB Legacy Mapeado:** `ID: 11` (`Bandeja Aprob`, Permiso Padre `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149), `ADMINISTRADOR` (4).

### 2.2 Política de Segregación SoD (`SOD-FIJ-001`)
* Bloqueo perimetral HTTP 403 Forbidden para usuarios pertenecientes a Empresas Colaboradoras (`JEFE DE OBRA EECC`, `TECNICO EECC`, `CONSULTOR COTIZACIONES`).
* **Control en Spring Security:**
```java
@PreAuthorize("hasAuthority('SCOPE_fija:capex:approve')")
@GetMapping("/api/v1/fija/gestion-vr/capex/ordenes")
public ResponseEntity<PageResponse<OrdenCapexItemDto>> listarOrdenesCapex(
        @Valid OrdenCapexFilterRequest filtros,
        @PageableDefault(size = 15, sort = "fechaSolicitud", direction = Sort.Direction.DESC) Pageable pageable,
        @AuthenticationPrincipal Jwt jwt) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento de red no autorizado");
    }

    String userRole = jwt.getClaimAsString("custom:role");
    if (userRole != null && (userRole.contains("CONTRATAS") || userRole.contains("EECC"))) {
        throw new AccessDeniedException("Acceso denegado: política SOD-FIJ-001");
    }

    return ResponseEntity.ok(bandejaCapexService.consultarOrdenes(filtros, pageable));
}
```

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

```yaml
openapi: 3.0.3
info:
  title: Microservicio Fija - Bandeja de Aprobación CAPEX
  version: 1.0.0
  description: API para la consulta y filtrado multicriterio de órdenes de materiales CAPEX bajo triple condición de visibilidad.
paths:
  /api/v1/fija/gestion-vr/capex/ordenes:
    get:
      summary: Consulta paginada y filtrada de órdenes CAPEX elegibles
      operationId: listarOrdenesCapex
      security:
        - BearerAuth: [fija:capex:approve]
      parameters:
        - name: subProyecto
          in: query
          required: false
          schema:
            type: string
          example: "FTTH BARRANCA"
        - name: eeccId
          in: query
          required: false
          schema:
            type: integer
          example: 1
        - name: fase
          in: query
          required: false
          schema:
            type: integer
          example: 2026
        - name: zonalId
          in: query
          required: false
          schema:
            type: integer
          example: 8
        - name: mesPrevisto
          in: query
          required: false
          schema:
            type: string
            enum: [ENE, FEB, MAR, ABR, MAY, JUN, JUL, AGO, SET, OCT, NOV, DIC]
          example: "OCT"
        - name: anio
          in: query
          required: false
          schema:
            type: integer
          example: 2026
        - name: search
          in: query
          required: false
          schema:
            type: string
          example: "2026-0303"
        - name: page
          in: query
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          required: false
          schema:
            type: integer
            default: 15
        - name: sort
          in: query
          required: false
          schema:
            type: string
            default: "fechaSolicitud,desc"
      responses:
        '200':
          description: Listado de órdenes obtenido exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageOrdenCapexResponse'
        '401':
          description: Sesión expirada o token no provisto (MSG-FIJ-612)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '403':
          description: Acceso denegado por SoD o scopes insuficientes (MSG-FIJ-617)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    PageOrdenCapexResponse:
      type: object
      required:
        - content
        - totalElements
        - totalPages
        - size
        - number
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/OrdenCapexItemDto'
        totalElements:
          type: integer
          example: 142
        totalPages:
          type: integer
          example: 10
        size:
          type: integer
          example: 15
        number:
          type: integer
          example: 0

    OrdenCapexItemDto:
      type: object
      required:
        - ptr
        - itemplan
        - estadoPlan
        - pep2
        - grafo
        - subProyecto
        - zonal
        - eecc
        - fase
        - fecSol
        - mesPrevisto
        - anioPrevisto
        - area
        - tipo
        - valorMat
        - estado
        - priorizado
        - nuevoModelo
        - conLicencia
      properties:
        ptr:
          type: string
          example: "2026-030300015"
        itemplan:
          type: string
          example: "26-1351322590"
        estadoPlan:
          type: string
          example: "En Aprobación"
        pep2:
          type: string
          example: "P-000123-01-01"
        grafo:
          type: string
          example: "10004589"
        subProyecto:
          type: string
          example: "FTTH BARRANCA"
        zonal:
          type: string
          example: "LIMA NORTE"
        eecc:
          type: string
          example: "COBRA"
        fase:
          type: integer
          example: 2026
        per:
          type: string
          example: "PLAN_2026_Q4"
        fecSol:
          type: string
          format: date-time
          example: "2026-10-15T09:30:00Z"
        tipoEsp:
          type: string
          example: "FO"
        mesPrevisto:
          type: string
          example: "OCT"
        anioPrevisto:
          type: integer
          example: 2026
        area:
          type: string
          example: "MAT_FO"
        tipo:
          type: string
          example: "MAT"
        valorMat:
          type: number
          format: double
          example: 4520.50
        estado:
          type: string
          example: "Pre"
        priorizado:
          type: boolean
          example: true
        nuevoModelo:
          type: boolean
          example: false
        conLicencia:
          type: boolean
          example: true
        fEnvioRobot:
          type: string
          format: date-time
          nullable: true
          example: "2026-10-15T11:00:00Z"
        ultimoMsgRobot:
          type: string
          nullable: true
          example: "No se encontró el elemento. Descripción: Material sin stock en almacén"

    ProblemDetail:
      type: object
      required:
        - type
        - title
        - status
        - detail
      properties:
        type:
          type: string
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        code:
          type: string
```

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Core)

```java
package pe.com.telefonica.fija.gestionvr.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.time.Instant;

public final class BandejaCapexDtos {

    private BandejaCapexDtos() {}

    public record OrdenCapexFilterRequest(
            String subProyecto,
            Integer eeccId,
            Integer fase,
            Integer zonalId,
            String mesPrevisto,
            Integer anio,
            String search
    ) {}

    public record OrdenCapexItemDto(
            @JsonProperty("ptr") String ptr,
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("estadoPlan") String estadoPlan,
            @JsonProperty("pep2") String pep2,
            @JsonProperty("grafo") String grafo,
            @JsonProperty("subProyecto") String subProyecto,
            @JsonProperty("zonal") String zonal,
            @JsonProperty("eecc") String eecc,
            @JsonProperty("fase") Integer fase,
            @JsonProperty("per") String per,
            @JsonProperty("fecSol") Instant fecSol,
            @JsonProperty("tipoEsp") String tipoEsp,
            @JsonProperty("mesPrevisto") String mesPrevisto,
            @JsonProperty("anioPrevisto") Integer anioPrevisto,
            @JsonProperty("area") String area,
            @JsonProperty("tipo") String tipo,
            @JsonProperty("valorMat") BigDecimal valorMat,
            @JsonProperty("estado") String estado,
            @JsonProperty("priorizado") boolean priorizado,
            @JsonProperty("nuevoModelo") boolean nuevoModelo,
            @JsonProperty("conLicencia") boolean conLicencia,
            @JsonProperty("fEnvioRobot") Instant fEnvioRobot,
            @JsonProperty("ultimoMsgRobot") String ultimoMsgRobot
    ) {}
}
```

### 4.2 Interfaces en Angular 18+ (Frontend)

```typescript
export interface OrdenCapexItem {
  ptr: string;
  itemplan: string;
  estadoPlan: string;
  pep2: string;
  grafo: string;
  subProyecto: string;
  zonal: string;
  eecc: string;
  fase: number;
  per?: string;
  fecSol: string;
  tipoEsp?: string;
  mesPrevisto: string;
  anioPrevisto: number;
  area: string;
  tipo: string;
  valorMat: number;
  estado: string;
  priorizado: boolean;
  nuevoModelo: boolean;
  conLicencia: boolean;
  fEnvioRobot?: string;
  ultimoMsgRobot?: string;
}

export interface OrdenCapexFiltros {
  subProyecto?: string;
  eeccId?: number;
  fase?: number;
  zonalId?: number;
  mesPrevisto?: string;
  anio?: number;
  search?: string;
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL Aurora)

### 5.1 Consulta SQL con la Triple Condición Obligatoria de Visibilidad

```sql
SELECT 
    po.codigo_po AS ptr,
    po.itemplan,
    ep_plan.descripcion AS estado_plan,
    po.pep2,
    po.grafo,
    sp.sub_proyecto_desc AS sub_proyecto,
    z.zonal_desc AS zonal,
    ec.empresa_colab_desc AS eecc,
    p.fase_anual AS fase,
    po.per,
    po.fecha_registro AS fec_sol,
    po.tipo_especialidad AS tipo_esp,
    p.mes_previsto_ejecucion AS mes_previsto,
    p.anio_previsto_ejecucion AS anio_previsto,
    po.codigo_area AS area,
    'MAT' AS tipo,
    po.costo_total AS valor_mat,
    'Pre' AS estado,
    CASE WHEN p.flg_priorizado = 1 THEN TRUE ELSE FALSE END AS priorizado,
    CASE WHEN p.flg_nuevo_modelo = 1 THEN TRUE ELSE FALSE END AS nuevo_modelo,
    CASE WHEN p.flg_licencia = 1 THEN TRUE ELSE FALSE END AS con_licencia,
    po.fecha_envio_robot AS f_envio_robot,
    po.ultimo_mensaje_robot AS ultimo_msg_robot
FROM planobra_po po
JOIN planobra p ON po.itemplan = p.itemplan
JOIN subproyecto sp ON p.id_subproyecto = sp.id_subproyecto
JOIN zonal z ON p.id_zonal = z.id_zonal
JOIN empresacolab ec ON po.id_empresa_colab = ec.id_empresa_colab
JOIN estado_plan ep_plan ON p.id_estado_plan = ep_plan.id_estado_plan
WHERE po.flg_tipo_area = 1                           -- Proyectos CAPEX
  -- TRIPLE CONDICIÓN OBLIGATORIA DE VISIBILIDAD:
  AND po.pep2 IS NOT NULL 
  AND po.pep2 != '' 
  AND po.pep2 != 'SIN CONFIGURACIÓN'                -- Condición 1: PEP 2 válida
  AND po.grafo IS NOT NULL 
  AND po.grafo != ''                                 -- Condición 2: Grafo SAP asignado
  AND po.estado_po = 2                               -- Condición 3: Estado PO Pre-aprobado ('Pre')
  -- Filtros opcionales dinámicos:
  AND (:subProyecto IS NULL OR sp.sub_proyecto_desc = :subProyecto)
  AND (:eeccId IS NULL OR po.id_empresa_colab = :eeccId)
  AND (:fase IS NULL OR p.fase_anual = :fase)
  AND (:zonalId IS NULL OR p.id_zonal = :zonalId)
  AND (:mesPrevisto IS NULL OR p.mes_previsto_ejecucion = :mesPrevisto)
  AND (:anio IS NULL OR EXTRACT(YEAR FROM po.fecha_registro) = :anio)
ORDER BY po.fecha_registro DESC;
```

### 5.2 Índice B-Tree Compuesto Parcial para Optimización de Rendimiento

```sql
-- Índice parcial que acelera la consulta de órdenes CAPEX pre-aprobadas
CREATE INDEX idx_po_capex_triple_condicion ON planobra_po (
    flg_tipo_area,
    estado_po,
    id_empresa_colab,
    fecha_registro DESC
)
INCLUDE (pep2, grafo, itemplan, costo_total)
WHERE flg_tipo_area = 1 
  AND estado_po = 2 
  AND pep2 IS NOT NULL 
  AND pep2 != '' 
  AND pep2 != 'SIN CONFIGURACIÓN' 
  AND grafo IS NOT NULL 
  AND grafo != '';
```

---

## 6. Lógica de Servicio y Especificaciones JPA (Spring Boot 3)

```java
package pe.com.telefonica.fija.gestionvr.specification;

import org.springframework.data.jpa.domain.Specification;
import pe.com.telefonica.fija.gestionvr.dto.BandejaCapexDtos.OrdenCapexFilterRequest;
import pe.com.telefonica.fija.gestionvr.entity.PlanObraPo;

public final class OrdenCapexSpecifications {

    private OrdenCapexSpecifications() {}

    public static Specification<PlanObraPo> conTripleCondicionYFiltros(OrdenCapexFilterRequest filtros) {
        return (root, query, cb) -> {
            var predicates = cb.conjunction();

            // 1. Triple Condición Obligatoria (Fija CAPEX)
            predicates = cb.and(predicates, cb.equal(root.get("flgTipoArea"), 1)); // 1 = CAPEX
            predicates = cb.and(predicates, cb.equal(root.get("estadoPo"), 2));    // 2 = Pre-aprobado
            predicates = cb.and(predicates, cb.isNotNull(root.get("pep2")));
            predicates = cb.and(predicates, cb.notEqual(root.get("pep2"), ""));
            predicates = cb.and(predicates, cb.notEqual(root.get("pep2"), "SIN CONFIGURACIÓN"));
            predicates = cb.and(predicates, cb.isNotNull(root.get("grafo")));
            predicates = cb.and(predicates, cb.notEqual(root.get("grafo"), ""));

            // 2. Filtros de Cabecera Dinámicos
            if (filtros.subProyecto() != null && !filtros.subProyecto().isBlank()) {
                predicates = cb.and(predicates, cb.equal(root.join("planObra").join("subProyecto").get("subProyectoDesc"), filtros.subProyecto()));
            }
            if (filtros.eeccId() != null) {
                predicates = cb.and(predicates, cb.equal(root.get("idEmpresaColab"), filtros.eeccId()));
            }
            if (filtros.fase() != null) {
                predicates = cb.and(predicates, cb.equal(root.join("planObra").get("faseAnual"), filtros.fase()));
            }
            if (filtros.zonalId() != null) {
                predicates = cb.and(predicates, cb.equal(root.join("planObra").get("idZonal"), filtros.zonalId()));
            }
            if (filtros.mesPrevisto() != null && !filtros.mesPrevisto().isBlank()) {
                predicates = cb.and(predicates, cb.equal(root.join("planObra").get("mesPrevistoEjecucion"), filtros.mesPrevisto()));
            }

            return predicates;
        };
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Auditor)
    participant UI as Angular SPA (/liqui)
    participant GW as AWS API Gateway
    participant MS as ms-fija-gestion-vr (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Serverless v2)

    Gestor->>UI: Ingresa a consola /liqui y selecciona filtros
    UI->>GW: GET /api/v1/fija/gestion-vr/capex/ordenes?subProyecto=... (JWT Bearer)
    GW->>MS: Valida JWT, Scope fija:capex:approve y RBAC
    MS->>DB: SELECT ... WHERE flg_tipo_area = 1 AND estado_po = 2 AND pep2 IS NOT NULL AND grafo IS NOT NULL
    DB-->>MS: Retorna Page<OrdenCapex> (con trazas de RPASAPUSER)
    MS-->>GW: 200 OK (PageOrdenCapexResponse)
    GW-->>UI: 200 OK
    UI->>UI: Renderiza grilla tblAprobacionCapex (24 columnas)
    UI->>UI: Columna 1 titulada como "ACCIÓN" (btnAprobarVr y btnDescargarEvidencia)
    UI-->>Gestor: Despliega registros elegibles para auditoría
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia (RFC 7807)

```java
@RestControllerAdvice
public class BandejaCapexExceptionHandler {

    @ExceptionHandler(AccessDeniedException.class)
    public ProblemDetail handleAccessDenied(AccessDeniedException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.FORBIDDEN, "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación.");
        problem.setTitle("Acceso Denegado por Política SoD");
        problem.setProperty("code", "MSG-FIJ-617");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

Métricas de Micrometer integradas en la capa de servicio:

```java
@Component
public class MetricasBandejaCapex {

    private final Counter consultaCounter;
    private final Timer queryDurationTimer;

    public MetricasBandejaCapex(MeterRegistry registry) {
        this.consultaCounter = Counter.builder("fija.gestion_vr.capex.consultas")
                .description("Total de consultas ejecutadas en la bandeja CAPEX")
                .tag("modulo", "liqui")
                .register(registry);
        this.queryDurationTimer = Timer.builder("fija.gestion_vr.capex.duracion")
                .description("Tiempo de ejecución de la consulta con triple condición")
                .register(registry);
    }

    public void registrarConsulta() { consultaCounter.increment(); }
    public Timer getQueryTimer() { return queryDurationTimer; }
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria en Frontend (Jasmine / Angular)

```typescript
describe('BandejaAprobacionCapexComponent', () => {
  let component: BandejaAprobacionCapexComponent;
  let fixture: ComponentFixture<BandejaAprobacionCapexComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [BandejaAprobacionCapexComponent, HttpClientTestingModule]
    }).compileComponents();

    fixture = TestBed.createComponent(BandejaAprobacionCapexComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('debe inicializar la paginación con 15 registros por defecto', () => {
    expect(component.tamanoPagina).toBe(15);
  });

  it('debe filtrar en caliente con debounce cuando se escribe en el buscador rápido', fakeAsync(() => {
    spyOn(component, 'filtrarEnMemoria');
    component.buscadorControl.setValue('2026-0303');
    tick(300);
    expect(component.filtrarEnMemoria).toHaveBeenCalledWith('2026-0303');
  }));
});
```

### 10.2 Prueba de Integración en Backend (Spring Boot Test)

```java
@SpringBootTest
@AutoConfigureMockMvc
class BandejaCapexControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:capex:approve"})
    void listarOrdenes_conTripleCondicion_retorna200Ok() throws Exception {
        mockMvc.perform(get("/api/v1/fija/gestion-vr/capex/ordenes")
                .param("page", "0")
                .param("size", "15"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.content").isArray())
                .andExpect(jsonPath("$.size").value(15));
    }

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:eecc:user"})
    void listarOrdenes_conUsuarioContrata_retorna403Forbidden() throws Exception {
        mockMvc.perform(get("/api/v1/fija/gestion-vr/capex/ordenes"))
                .andExpect(status().isForbidden())
                .andExpect(jsonPath("$.code").value("MSG-FIJ-617"));
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Parámetro / Componente | Implementación Target | Origen / Requerimiento |
| :--- | :--- | :--- |
| **Endpoint REST** | `GET /api/v1/fija/gestion-vr/capex/ordenes` | `C_liquidacion.php::index` |
| **Cabecera Columna 1** | Rotulada como `"ACCIÓN"` (formalizada TO BE) | Cabecera vacía en AS IS |
| **Columna Eliminada** | Eliminación de `VALOR MO` (obsoleta, S/. 0.00) | Limpieza de modelo de datos |
| **Filtros Depurados** | Eliminación de `CON ITEM PLAN`, `ESTADO`, `ÁREA` | Optimización UX TO BE |
| **Columnas RPA** | `F. ENVÍO ROBOT` y `ÚLTIMO MENSAJE ROBOT` | Diagnóstico del bot `RPASAPUSER` |
| **Triple Condición** | PEP 2 != null, Grafo != null, PO == 'Pre' | Regla `RN-FIJ-005` |
| **Versión** | `1.0.0` (2026-11-30) | Arquitectura Target Genesis / Spring Boot 3 |
