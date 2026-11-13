---
id: HU-MAS-037
title: "Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-037 -- Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Datos.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/getBandejaSolPdtPptRobot`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa los servicios REST de consulta paginada, filtrado multicriterio y conciliación de saldos presupuestales para solicitudes de **Orden de Compra CAPEX** en estado de quiebre (`flg_presupuesto_oc IN (1, 2)`) en Más Despliegue. Realiza una consulta optimizada sobre **Amazon Aurora PostgreSQL** (nodo Reader) cruzando el maestro de obras (`planobra`), solicitudes de compras (`itemplan_solicitud_orden_compra`), maestros de proyectos/subproyectos y la tabla de saldos sincronizada desde SAP ERP (`sap_detalle`), calculando dinámicamente la brecha de fondos:
$$\text{costoRequerido} = \text{costoTotalMo} - \text{ultimoCostoOc}$$
$$\text{deficitSap} = \text{costoRequerido} - \text{montoDisponibleSap}$$

Asimismo, evalúa en tiempo de ejecución las políticas ABAC de aislamiento institucional B2B (`VIEW_ONLY_B2B`, `VIEW_ALL_DATA_EXCEPT_B2B`) inyectando predicados SQL dinámicos según el token JWT del usuario (`RN-MAS-010`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(tblSolicitudesQuiebreCapex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Extract Claims (ABAC B2B)| AuthContext["SecurityContext (JWT Claims)"]
    MS -->|2. Query Reader Replica (SQL Join)| DBReader[("Amazon Aurora PostgreSQL 15+<br>(Reader Replica)")]
    DBReader -->|JOIN planobra + sap_detalle + solicitudes| MS
    MS -->|3. Calculate Deficit & Filter Predicates| MS
    MS -->|Page<SolicitudQuiebreCapexResponse>| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material 18 | Data tables de alta densidad con scroll virtual, paginador reactivo y filtrado con Angular Signals. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`) para I/O concurrente eficiente en consultas masivas. |
| **Persistencia & ORM** | Spring Data JPA / Hibernate 6.5 | Consultas nativas paginadas (`Pageable`) con proyecciones DTO cerradas para óptimo rendimiento de memoria. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Ejecución de queries de agregación y joins en réplica de lectura (Reader Endpoint) sin impactar el nodo Writer. |
| **Seguridad & ABAC** | Spring Security 6.3 / Nimbus JWT | Validación de scopes y evaluación dinámica de atributos B2B en el filtro de seguridad. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Gestión y dictamen financiero.
  * `ROLE_SUPERVISOR_FINANZAS`: Aprobaciones y liberaciones de quiebre.
  * `ROLE_GESTOR_INTEGRATEL`: Consulta y auditoría operativa (solo lectura).
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`
  * `custom:b2b_access`:
    * `"VIEW_ONLY_B2B"` $\rightarrow$ Restringe la consulta exclusivamente a registros donde `po.id_promotor = :promotorB2B`.
    * `"VIEW_ALL_DATA_EXCEPT_B2B"` $\rightarrow$ Inyecta `po.id_promotor NOT IN (:promotoresB2B)`.

---

## 3. Contratos de API REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Quiebres CAPEX - Más Despliegue
  description: Servicios para la consulta paginada y filtrado multicriterio de solicitudes en quiebre CAPEX.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/capex/quiebres:
    get:
      summary: Consultar solicitudes de Orden de Compra en quiebre CAPEX
      description: Retorna la lista paginada de 25 campos de auditoría operativa y financiera con conciliación de saldos SAP.
      operationId: listarSolicitudesQuiebreCapex
      parameters:
        - name: gerencia
          in: query
          required: false
          schema:
            type: string
            example: "GERENCIA_DESPLIEGUE_MOVIL"
        - name: idPromotor
          in: query
          required: false
          schema:
            type: integer
            example: 4
        - name: idResponsable
          in: query
          required: false
          schema:
            type: integer
            example: 128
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
            default: 25
      responses:
        '200':
          description: Consulta exitosa de solicitudes en quiebre.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageSolicitudesQuiebreResponse'
        '401':
          description: No autenticado o sesión expirada.
        '403':
          description: Scope insuficiente o perfil no autorizado.

  /mas-despliegue/orden-compra/capex/quiebres/filtros:
    get:
      summary: Obtener catálogos para filtros de la bandeja
      description: Retorna los catálogos activos de Gerencias, Promotores y Responsables aplicando políticas B2B.
      operationId: obtenerFiltrosQuiebreCapex
      responses:
        '200':
          description: Catálogos obtenidos exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/FiltrosQuiebreCapexResponse'
components:
  schemas:
    PageSolicitudesQuiebreResponse:
      type: object
      properties:
        totalElementos:
          type: integer
          example: 48
        totalPaginas:
          type: integer
          example: 2
        numeroPagina:
          type: integer
          example: 0
        tamanioPagina:
          type: integer
          example: 25
        contenido:
          type: array
          items:
            $ref: '#/components/schemas/SolicitudQuiebreItemResponse'
    SolicitudQuiebreItemResponse:
      type: object
      properties:
        itemplan:
          type: string
          example: "2601004589"
        nombreProyecto:
          type: string
          example: "DESPLIEGUE MOVIL 5G"
        nombreSubproyecto:
          type: string
          example: "NODOS B2B NORTE"
        eecc:
          type: string
          example: "COBRA PERU S.A."
        codigoSolicitud:
          type: string
          example: "SOL-2026-00458"
        tipoSolicitud:
          type: integer
          example: 1
        tipoSolicitudDesc:
          type: string
          example: "CREACION OC"
        estadoSolicitud:
          type: string
          example: "PENDIENTE"
        costoTotalMo:
          type: number
          format: double
          example: 25800.00
        ultimoCostoOc:
          type: number
          format: double
          example: 0.00
        costoRequerido:
          type: number
          format: double
          example: 25800.00
        montoDisponibleSap:
          type: number
          format: double
          example: 12000.00
        deficitPresupuestal:
          type: number
          format: double
          example: 13800.00
        pep1:
          type: string
          example: "P-26-0045-01"
        pep2:
          type: string
          example: "P-26-0045-01-02"
        cesta:
          type: string
          example: "CST-8890"
        ordenCompra:
          type: string
          example: "OC-4500982311"
        motivoQuiebre:
          type: string
          example: "103 - SIN EVIDENCIAS FOTOGRAFICAS"
        comentarioQuiebre:
          type: string
          example: "Falta protocolo de aterramiento de torre"
        usuarioQuiebre:
          type: string
          example: "ROBOT_SAP"
        fechaQuiebre:
          type: string
          format: date-time
          example: "2026-11-10T14:30:00Z"
        responsableDesc:
          type: string
          example: "CARLOS ALVARADO"
        promotorDesc:
          type: string
          example: "TELEFONICA B2B"
```

---

## 4. Modelos DTO y Validación (Java 21 / Spring Boot 3)

### 4.1 Response DTO de Fila
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.math.BigDecimal;
import java.time.OffsetDateTime;

public record SolicitudQuiebreItemResponse(
    String itemplan,
    String nombreProyecto,
    String nombreSubproyecto,
    String eecc,
    String codigoSolicitud,
    Integer tipoSolicitud,
    String tipoSolicitudDesc,
    String estadoSolicitud,
    BigDecimal costoTotalMo,
    BigDecimal ultimoCostoOc,
    BigDecimal costoRequerido,
    BigDecimal montoDisponibleSap,
    BigDecimal deficitPresupuestal,
    String pep1,
    String pep2,
    String cesta,
    String ordenCompra,
    String motivoQuiebre,
    String comentarioQuiebre,
    String usuarioQuiebre,
    OffsetDateTime fechaQuiebre,
    String responsableDesc,
    String promotorDesc
) {}
```

---

## 5. Modelo de Datos y Script DDL / Conciliación SQL (Amazon Aurora PostgreSQL & SAP)

```sql
-- Query optimizada para el nodo Reader de Aurora PostgreSQL
SELECT 
    po.itemplan,
    p.nombre_proyecto,
    sp.nombre_subproyecto,
    e.nombre_empresa_colaboradora AS eecc,
    soc.codigo_solicitud,
    soc.tipo_solicitud,
    CASE soc.tipo_solicitud
        WHEN 1 THEN 'CREACION OC'
        WHEN 2 THEN 'EDICION OC'
        WHEN 3 THEN 'CERTIFICACION OC'
        WHEN 4 THEN 'ANULACION POSICION'
        ELSE 'OTRO'
    END AS tipo_solicitud_desc,
    CASE soc.id_estado
        WHEN 1 THEN 'PENDIENTE'
        WHEN 2 THEN 'ATENDIDO'
        WHEN 3 THEN 'CANCELADO'
        ELSE 'DESCONOCIDO'
    END AS estado_solicitud,
    po.costo_unitario_mo AS costo_total_mo,
    COALESCE(soc.ultimo_costo_oc, 0) AS ultimo_costo_oc,
    (po.costo_unitario_mo - COALESCE(soc.ultimo_costo_oc, 0)) AS costo_requerido,
    COALESCE(sap.monto_temporal, 0) AS monto_disponible_sap,
    GREATEST(0, (po.costo_unitario_mo - COALESCE(soc.ultimo_costo_oc, 0)) - COALESCE(sap.monto_temporal, 0)) AS deficit_presupuestal,
    po.pep1,
    po.pep2,
    po.cesta,
    po.orden_compra,
    mq.descripcion AS motivo_quiebre,
    po.comentario_quiebre,
    po.usuario_rechazo AS usuario_quiebre,
    po.fecha_rechazo AS fecha_quiebre,
    resp.nombre_completo AS responsable_desc,
    prom.nombre_promotor AS promotor_desc
FROM planobra po
INNER JOIN itemplan_solicitud_orden_compra soc ON po.itemplan = soc.itemplan
INNER JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
INNER JOIN proyecto p ON sp.id_proyecto = p.id_proyecto
INNER JOIN empresa_colaboradora e ON po.id_empresa_colaboradora = e.id_empresa_colaboradora
LEFT JOIN sap_detalle sap ON po.pep1 = sap.pep1
LEFT JOIN motivo_quiebre_capex mq ON po.id_motivo_quiebre = mq.id_motivo_quiebre
LEFT JOIN usuario resp ON po.id_responsable = resp.id_usuario
LEFT JOIN promotor prom ON po.id_promotor = prom.id_promotor
WHERE po.flg_presupuesto_oc IN (1, 2)
  AND sp.tipo_presupuesto = 'CAPEX'
  AND (:gerencia IS NULL OR po.id_gerencia = :gerencia)
  AND (:idPromotor IS NULL OR po.id_promotor = :idPromotor)
  AND (:idResponsable IS NULL OR po.id_responsable = :idResponsable)
ORDER BY po.fecha_rechazo DESC;
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.request.FiltroQuiebreCapexRequest;
import com.telefonica.masdespliegue.ordencompra.dto.response.PageSolicitudesQuiebreResponse;
import com.telefonica.masdespliegue.ordencompra.dto.response.SolicitudQuiebreItemResponse;
import com.telefonica.masdespliegue.ordencompra.repository.QuiebreCapexNativeRepository;
import com.telefonica.masdespliegue.ordencompra.service.QuiebreCapexService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class QuiebreCapexServiceImpl implements QuiebreCapexService {

    private final QuiebreCapexNativeRepository repository;

    private static final String CLAIM_B2B_ACCESS = "custom:b2b_access";
    private static final String VIEW_ONLY_B2B = "VIEW_ONLY_B2B";
    private static final String EXCEPT_B2B = "VIEW_ALL_DATA_EXCEPT_B2B";

    @Override
    @Transactional(readOnly = true)
    public PageSolicitudesQuiebreResponse listarQuiebres(FiltroQuiebreCapexRequest filtro, Pageable pageable) {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        Jwt jwt = (Jwt) auth.getPrincipal();
        String b2bClaim = jwt.getClaimAsString(CLAIM_B2B_ACCESS);

        log.info("Consultando quiebres CAPEX con perfil B2B: {} por usuario: {}", b2bClaim, auth.getName());

        // Aplicación de reglas ABAC B2B
        Integer promotorFilter = filtro.idPromotor();
        Boolean excludeB2B = false;

        if (VIEW_ONLY_B2B.equalsIgnoreCase(b2bClaim)) {
            promotorFilter = 4; // ID del Promotor Corporativo B2B
        } else if (EXCEPT_B2B.equalsIgnoreCase(b2bClaim)) {
            excludeB2B = true;
        }

        Page<SolicitudQuiebreItemResponse> page = repository.consultarQuiebresCapex(
            filtro.gerencia(),
            promotorFilter,
            filtro.idResponsable(),
            excludeB2B,
            pageable
        );

        return new PageSolicitudesQuiebreResponse(
            page.getTotalElements(),
            page.getTotalPages(),
            page.getNumber(),
            page.getSize(),
            page.getContent()
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC (ROLE_ANALISTA_GETEC)
    participant UI as Angular 18+ (tblSolicitudesQuiebreCapex)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Reader)

    Analista->>UI: Ingresa a vista y pulsa btnMostrarBandeja
    UI->>UI: Activar spnCargandoBandeja
    UI->>GW: GET /quiebres?gerencia=...&page=0&size=25 (JWT Bearer)
    GW->>GW: Validar JWT & Scope: mas_despliegue:quiebres_capex:read
    GW->>MS: Enrutar request con claims ABAC
    MS->>MS: Evaluar custom:b2b_access (VIEW_ONLY_B2B o EXCEPT_B2B)
    MS->>DB: Query optimizada con joins (planobra, sap_detalle, solicitudes)
    DB-->>MS: Retorna Page<Record> con 25 columnas y saldos
    MS->>MS: Mapear DTOs y calcular costoRequerido y deficitSap
    MS-->>GW: 200 OK PageSolicitudesQuiebreResponse
    GW-->>UI: 200 OK JSON
    UI->>UI: Renderizar grilla, resaltar saldos SAP en verde
    UI->>Analista: Mostrar tstNotificacionQuiebres (MSG-MAS-SUC-037)
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres CAPEX." | Redirección a pantalla 403 con mensaje `MSG-MAS-QBR-002`. |
| `InvalidQueryParameterException` | `400 BAD_REQUEST` | "Parámetros de paginación o filtrado inválidos" | Alerta Toast informando error de validación de formulario. |
| `DatabaseTimeoutException` | `504 GATEWAY_TIMEOUT` | "Tiempo de espera agotado al consultar la réplica de datos" | Reintento automático con backoff exponencial. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/capex/quiebres",status="200"}`
  * `quiebres_capex_consultas_total{b2b_filter="true"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:45:00.220Z",
    "level": "INFO",
    "traceId": "b2c3d4e5f6a70819",
    "spanId": "fedcba9876543210",
    "service": "ms-obras-mas-despliegue",
    "class": "QuiebreCapexServiceImpl",
    "message": "Bandeja de quiebres CAPEX consultada exitosamente",
    "totalRegistros": 48,
    "usuario": "ANALISTA_GETEC_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = QuiebreCapexController.class)
class QuiebreCapexControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private QuiebreCapexService service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:quiebres_capex:read")
    void listarQuiebres_Exitoso_Retorna200Ok() throws Exception {
        PageSolicitudesQuiebreResponse response = new PageSolicitudesQuiebreResponse(
            1, 1, 0, 25,
            List.of(new SolicitudQuiebreItemResponse(
                "2601004589", "DESPLIEGUE 5G", "NODOS NORTE", "COBRA PERU",
                "SOL-2026-00458", 1, "CREACION OC", "PENDIENTE",
                BigDecimal.valueOf(25800.00), BigDecimal.ZERO,
                BigDecimal.valueOf(25800.00), BigDecimal.valueOf(12000.00),
                BigDecimal.valueOf(13800.00), "P-26-0045-01", "P-26-0045-01-02",
                "CST-8890", "OC-4500982311", "SIN SALDO PEP", "Comentario de quiebre",
                "ROBOT_SAP", OffsetDateTime.now(), "CARLOS ALVARADO", "TELEFONICA B2B"
            ))
        );

        Mockito.when(service.listarQuiebres(Mockito.any(), Mockito.any())).thenReturn(response);

        mockMvc.perform(get("/api/v1/mas-despliegue/orden-compra/capex/quiebres")
                .param("page", "0")
                .param("size", "25"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.totalElementos").value(1))
            .andExpect(jsonPath("$.contenido[0].itemplan").value("2601004589"));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Pipeline CI/CD:** GitLab CI / GitHub Actions validando cobertura de tests $\ge 80\%$, análisis SonarQube (Quality Gate A) y escaneo de vulnerabilidades Trivy.
* **Despliegue EKS:** Despliegue en pods balanceados en múltiples zonas de disponibilidad con réplicas gestionadas por Horizontal Pod Autoscaler (HPA) según uso de CPU (umbral 70%).
* **Acceso a Base de Datos:** Conexión mediante AWS IAM Database Authentication apuntando al endpoint Reader de Amazon Aurora para aislar la carga analítica del nodo transaccional Writer.

