# Especificación Técnica (SDD) - HU-MAS-080: Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución técnica digitaliza el módulo legacy `getMantLineaOpexProveedor` en el microservicio `ms-obras-mas-despliegue` (puerto 8084) desplegado sobre **AWS ECS Fargate**. Provee endpoints desacoplados de reportería y consulta sobre **Amazon Aurora PostgreSQL 16**, consumidos por una Single Page Application en **Angular 18+** optimizada con Signals y tablas reactivas.

```mermaid
flowchart TD
    subgraph ClientLayer ["Capa de Presentación (Frontend)"]
        SPA["Angular 18+ Single Page App<br>Consola /presupuesto/linea-opex-proveedor<br>Signals + MatTable"]
    end

    subgraph SecurityGateway ["Capa de Red y Seguridad"]
        ALB["AWS Application Load Balancer<br>TLS 1.3 Termination"]
        OAUTH["OAuth2 / OIDC JWT Validator<br>AWS Cognito / Keycloak"]
    end

    subgraph ServiceLayer ["Capa de Negocio (Backend)"]
        MS["ms-obras-mas-despliegue:8084<br>Spring Boot 3.3.x | Java 21 LTS<br>Virtual Threads (Project Loom)"]
        CTRL["LineaOpexProveedorController<br>GET /linea-opex-proveedor"]
        SVC["LineaOpexProveedorQueryService<br>Filtros dinámicos + Mapeo DTO"]
        REPO["LineaOpexProveedorRepository<br>Spring Data JPA Read Replica"]
    end

    subgraph DataLayer ["Capa de Persistencia"]
        AURORA[("Amazon Aurora PostgreSQL 16<br>Table: lineaopex_proveedor<br>JOINs: promotor, lineaopex_origen, contratas")]
    end

    SPA -->|"HTTPS Bearer JWT"| ALB
    ALB -->|"Token Introspection / Scopes"| OAUTH
    ALB -->|"HTTP Forwarding"| MS
    MS --> CTRL
    CTRL --> SVC
    SVC --> REPO
    REPO -->|"SQL SELECT con JOINs indexados"| AURORA
```

### Especificaciones de Stack
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads habilitados mediante `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 sobre distroless container.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 (Instancia Read Replica para reportería y catálogos).
- **Framework Frontend:** Angular 18+ con Signals reactivos, `MatTable`, `MatSelect` y RxJS 7+.

---

## 2. Modelo de Datos DDL (PostgreSQL Aurora)

La tabla `presupuesto.lineaopex_proveedor` almacena la cuádrupla de asignación de gasto operativo entre promotores, líneas matrices, contratistas y sub-líneas.

```sql
-- Creación de esquema si no existe
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Tabla de Asignaciones OPEX por Proveedor
CREATE TABLE IF NOT EXISTS presupuesto.lineaopex_proveedor (
    id_lineaopex_proveedor  BIGSERIAL PRIMARY KEY,
    id_promotor             INTEGER NOT NULL,
    id_lineaopex_origen     INTEGER NOT NULL,
    id_proveedor            INTEGER NOT NULL,
    lineaopex_proveedor     VARCHAR(100) NOT NULL,
    estado                  SMALLINT NOT NULL DEFAULT 1,
    usuario_registro        VARCHAR(100) NOT NULL,
    fecha_registro          TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion    VARCHAR(100),
    fecha_modificacion      TIMESTAMPTZ,

    CONSTRAINT chk_lineaopex_prov_estado 
        CHECK (estado IN (0, 1)),
    CONSTRAINT uq_lineaopex_prov_cuadrupla 
        UNIQUE (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor)
);

-- Índices de consulta y rendimiento
CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_proveedor 
    ON presupuesto.lineaopex_proveedor (id_proveedor);

CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_promotor 
    ON presupuesto.lineaopex_proveedor (id_promotor);

CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_estado 
    ON presupuesto.lineaopex_proveedor (estado);

CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_busqueda_trgm 
    ON presupuesto.lineaopex_proveedor USING gin (lineaopex_proveedor gin_trgm_ops);

COMMENT ON TABLE presupuesto.lineaopex_proveedor IS 'Matriz de asignación de techos y líneas de gasto operativo OPEX por contratista';
COMMENT ON COLUMN presupuesto.lineaopex_proveedor.estado IS 'Vigencia operativa: 1=ACTIVO, 0=INACTIVO (Soft Delete)';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Líneas OPEX por Proveedor
  version: 1.0.0
  description: Endpoints para consulta, supervisión y filtrado de asignaciones presupuestarias OPEX a Empresas Colaboradoras.
paths:
  /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor:
    get:
      tags:
        - Presupuesto OPEX Proveedor
      summary: Listado paginado de asignaciones OPEX por proveedor
      operationId: listarLineaOpexProveedor
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:linea_opex_proveedor:read
      parameters:
        - name: lineaProv
          in: query
          required: false
          schema: { type: string, example: COB-FTTH-01 }
        - name: idPromotor
          in: query
          required: false
          schema: { type: integer, example: 1 }
        - name: idProveedor
          in: query
          required: false
          schema: { type: integer, example: 42 }
        - name: estado
          in: query
          required: false
          schema: { type: integer, enum: [0, 1], example: 1 }
        - name: page
          in: query
          required: false
          schema: { type: integer, default: 0 }
        - name: size
          in: query
          required: false
          schema: { type: integer, default: 20, maximum: 100 }
        - name: sort
          in: query
          required: false
          schema: { type: string, default: idLineaopexProveedor,desc }
      responses:
        '200':
          description: Listado de asignaciones recuperado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageLineaOpexProveedorResponse'
        '401':
          description: Sesión expirada o token no provisto
        '403':
          description: Privilegios insuficientes (falta scope)

  /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/catalogos:
    get:
      tags:
        - Presupuesto OPEX Proveedor
      summary: Catálogos maestros para filtros de la consola OPEX
      operationId: obtenerCatalogosFiltro
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:linea_opex_proveedor:read
      responses:
        '200':
          description: Catálogos recuperados exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CatalogosFiltroOpexDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:linea_opex_proveedor:read: Lectura y consulta de líneas OPEX por proveedor

  schemas:
    PageLineaOpexProveedorResponse:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/LineaOpexProveedorDTO'
        totalElements: { type: integer, example: 85 }
        totalPages: { type: integer, example: 5 }
        size: { type: integer, example: 20 }
        number: { type: integer, example: 0 }

    LineaOpexProveedorDTO:
      type: object
      properties:
        idLineaopexProveedor: { type: integer, format: int64, example: 10 }
        idPromotor: { type: integer, example: 1 }
        promotor: { type: string, example: TELEFONICA DEL PERU }
        idLineaopexOrigen: { type: integer, example: 5 }
        lineaOrigen: { type: string, example: MANTENIMIENTO FTTH LIMA }
        idProveedor: { type: integer, example: 12 }
        proveedor: { type: string, example: COBRA PERU S.A. }
        lineaopexProveedor: { type: string, example: COB-FTTH-01 }
        estado: { type: integer, example: 1 }
        estadoDescripcion: { type: string, example: ACTIVO }
        fechaRegistro: { type: string, format: date-time }
        usuarioRegistro: { type: string, example: CALVARADO }

    CatalogosFiltroOpexDTO:
      type: object
      properties:
        promotores:
          type: array
          items:
            type: object
            properties:
              idPromotor: { type: integer }
              nombre: { type: string }
        proveedores:
          type: array
          items:
            type: object
            properties:
              idProveedor: { type: integer }
              razonSocial: { type: string }
        lineasOrigen:
          type: array
          items:
            type: object
            properties:
              idLineaopexOrigen: { type: integer }
              descripcion: { type: string }

    ProblemDetail:
      type: object
      properties:
        type: { type: string, format: uri }
        title: { type: string }
        status: { type: integer }
        detail: { type: string }
        codigoError: { type: string, example: MSG-MAS-PRV-005 }
```

---

## 4. Implementación del Dominio Spring Boot 3 (Java 21)

### Entidad JPA
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity;

import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import java.time.Instant;

@Entity
@Table(name = "lineaopex_proveedor", schema = "presupuesto")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LineaOpexProveedorEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_lineaopex_proveedor")
    private Long idLineaopexProveedor;

    @Column(name = "id_promotor", nullable = false)
    private Integer idPromotor;

    @Column(name = "id_lineaopex_origen", nullable = false)
    private Integer idLineaopexOrigen;

    @Column(name = "id_proveedor", nullable = false)
    private Integer idProveedor;

    @Column(name = "lineaopex_proveedor", nullable = false, length = 100)
    private String lineaopexProveedor;

    @Column(name = "estado", nullable = false)
    private Integer estado; // 1: Activo, 0: Inactivo

    @Column(name = "usuario_registro", nullable = false, length = 100)
    private String usuarioRegistro;

    @CreationTimestamp
    @Column(name = "fecha_registro", nullable = false, updatable = false)
    private Instant fechaRegistro;

    @Column(name = "usuario_modificacion", length = 100)
    private String usuarioModificacion;

    @UpdateTimestamp
    @Column(name = "fecha_modificacion")
    private Instant fechaModificacion;
}
```

### Record DTO
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import java.time.Instant;

public record LineaOpexProveedorDTO(
    Long idLineaopexProveedor,
    Integer idPromotor,
    String promotor,
    Integer idLineaopexOrigen,
    String lineaOrigen,
    Integer idProveedor,
    String proveedor,
    String lineaopexProveedor,
    Integer estado,
    String estadoDescripcion,
    Instant fechaRegistro,
    String usuarioRegistro
) {}
```

### Repositorio Spring Data JPA con Proyección Nativa / HQL
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.LineaOpexProveedorEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.LineaOpexProveedorDTO;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

@Repository
public interface LineaOpexProveedorRepository extends JpaRepository<LineaOpexProveedorEntity, Long> {

    @Query("""
        SELECT new com.telefonica.gesosis.masdespliegue.presupuesto.dto.LineaOpexProveedorDTO(
            l.idLineaopexProveedor,
            l.idPromotor,
            COALESCE(p.nombre, 'NO DEFINIDO'),
            l.idLineaopexOrigen,
            COALESCE(o.descripcion, 'NO DEFINIDO'),
            l.idProveedor,
            COALESCE(e.razonSocial, 'NO DEFINIDO'),
            l.lineaopexProveedor,
            l.estado,
            CASE WHEN l.estado = 1 THEN 'ACTIVO' ELSE 'INACTIVO' END,
            l.fechaRegistro,
            l.usuarioRegistro
        )
        FROM LineaOpexProveedorEntity l
        LEFT JOIN PromotorEntity p ON l.idPromotor = p.idPromotor
        LEFT JOIN LineaOpexOrigenEntity o ON l.idLineaopexOrigen = o.idLineaopexOrigen
        LEFT JOIN EmpresaColaboradoraEntity e ON l.idProveedor = e.idProveedor
        WHERE (:lineaProv IS NULL OR UPPER(l.lineaopexProveedor) LIKE CONCAT('%', UPPER(:lineaProv), '%'))
          AND (:idPromotor IS NULL OR l.idPromotor = :idPromotor)
          AND (:idProveedor IS NULL OR l.idProveedor = :idProveedor)
          AND (:estado IS NULL OR l.estado = :estado)
        """)
    Page<LineaOpexProveedorDTO> buscarConFiltros(
            @Param("lineaProv") String lineaProv,
            @Param("idPromotor") Integer idPromotor,
            @Param("idProveedor") Integer idProveedor,
            @Param("estado") Integer estado,
            Pageable pageable);
}
```

### Servicio de Consulta
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.LineaOpexProveedorDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.LineaOpexProveedorRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class LineaOpexProveedorQueryService {

    private final LineaOpexProveedorRepository lineaOpexProveedorRepository;

    @Transactional(readOnly = true)
    public Page<LineaOpexProveedorDTO> listarAsignaciones(
            String lineaProv, Integer idPromotor, Integer idProveedor, Integer estado, Pageable pageable) {

        log.debug("Ejecutando consulta de Líneas OPEX Proveedor: lineaProv={}, promotor={}, prov={}, estado={}",
                lineaProv, idPromotor, idProveedor, estado);

        return lineaOpexProveedorRepository.buscarConFiltros(
                lineaProv, idPromotor, idProveedor, estado, pageable);
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.LineaOpexProveedorDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.LineaOpexProveedorQueryService;
import io.micrometer.core.annotation.Timed;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.data.web.PageableDefault;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor")
@RequiredArgsConstructor
public class LineaOpexProveedorController {

    private final LineaOpexProveedorQueryService lineaOpexProveedorQueryService;

    @GetMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:read')")
    @Timed(value = "presupuesto_linea_opex_prov_query_duration", description = "Latencia de consulta de líneas OPEX proveedor")
    public ResponseEntity<Page<LineaOpexProveedorDTO>> listarLineaOpexProveedor(
            @RequestParam(required = false) String lineaProv,
            @RequestParam(required = false) Integer idPromotor,
            @RequestParam(required = false) Integer idProveedor,
            @RequestParam(required = false) Integer estado,
            @PageableDefault(size = 20, sort = "idLineaopexProveedor", direction = Sort.Direction.DESC) Pageable pageable) {

        return ResponseEntity.ok(lineaOpexProveedorQueryService.listarAsignaciones(
                lineaProv, idPromotor, idProveedor, estado, pageable));
    }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant SPA as Angular 18+ (/linea-opex-proveedor)
    participant GW as AWS ALB / Gateway (TLS 1.3)
    participant CTRL as LineaOpexProveedorController
    participant SVC as LineaOpexProveedorQueryService
    participant BD as PostgreSQL Aurora (Read Replica)

    Operador->>SPA: Ingresa a la consola de Líneas OPEX Proveedor
    SPA->>GW: GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor?page=0&size=20<br>(Bearer JWT)
    GW->>GW: Valida token y scope linea_opex_proveedor:read
    GW->>CTRL: Enruta petición autenticada
    CTRL->>SVC: listarAsignaciones(null, null, null, null, pageable)
    SVC->>BD: SELECT con JOIN a promotor, origen y empresa_colaboradora ORDER BY ... LIMIT 20
    BD-->>SVC: ResultSet de 20 registros + Total Elements
    SVC-->>CTRL: Page<LineaOpexProveedorDTO>
    CTRL-->>GW: HTTP 200 OK con JSON paginado
    GW-->>SPA: HTTP 200 OK
    SPA-->>Operador: Renderiza grilla con badges semánticos de estado
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Protocolo:** OAuth2 Resource Server con Bearer JWT.
- **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:read`.
- **Claims Evaluados (ABAC):**
  - `custom:segmento == "MAS_DESPLIEGUE"`
  - `custom:tipo_financiamiento == "OPEX"`
- **Matriz de Roles:**
  - `ROLE_ANALISTA_GETEC`: Consulta y auditoría financiera.
  - `ROLE_SUPERVISOR_FINANZAS`: Aprobación y revisión transversal.
  - `ROLE_GESTOR_INTEGRATEL`: Consulta de asignación para contratas.
  - `ROLE_ADMINISTRADOR`: Control global.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_linea_opex_prov_query_duration` (Histograma SLA p95 < 200ms).
- **Contador:** `presupuesto_linea_opex_prov_requests_total` etiquetado por `resultado` (`SUCCESS`, `ERROR`).
- **Log Estructurado JSON:**
```json
{
  "@timestamp": "2024-10-24T18:10:00.123Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "9e8d7c6b-5a4f-3e2d-1c0b-9a8f7e6d5c4b",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.LineaOpexProveedorQueryService",
  "message": "Consulta de asignaciones Líneas OPEX Proveedor completada",
  "filtros": { "estado": 1 },
  "resultados": 20,
  "latenciaMs": 48
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class LineaOpexProveedorControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:read")
    void dadaPeticionValida_cuandoListarLineaOpexProveedor_entoncesRetorna200YPaginacion() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor")
                .param("page", "0")
                .param("size", "10")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.size").value(10))
                .andExpect(jsonPath("$.content").isArray());
    }

    @Test
    void dadaPeticionSinToken_cuandoListar_entoncesRetorna401() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor"))
                .andExpect(status().isUnauthorized());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando ocurre un error técnico de consulta:

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/error-consulta",
  "title": "Error de Consulta OPEX Proveedor",
  "status": 500,
  "detail": "Hubo un error al consultar las líneas OPEX por proveedor.",
  "instance": "/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor",
  "codigoError": "MSG-MAS-PRV-005",
  "timestamp": "2024-10-24T18:15:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Despliegue del script `V1.28__create_table_lineaopex_proveedor.sql` con índices B-Tree y Trigram.
2. **Backend ECS:** Despliegue rolling update con healthcheck activo.
3. **Frontend Rollout:** Despliegue de vistas y componentes en Angular 18+.
4. **Validación Smoke:** Verificación de consulta y filtrado en ambiente Staging.

