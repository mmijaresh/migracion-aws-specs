# Especificación Técnica (SDD) - HU-MAS-079: Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución provee un servicio REST de reportería y auditoría de imputaciones presupuestarias sobre el microservicio `ms-obras-mas-despliegue` (puerto 8084). Permite consultar la asignación de obras individuales (**Itemplans**) a números de **Grafo de Operación SAP WBS**, procesando consultas indexadas y paginadas sobre **Amazon Aurora PostgreSQL 16** con soporte de Virtual Threads en **Spring Boot 3.3.x**.

```mermaid
flowchart TD
    subgraph ClientLayer ["Capa de Presentación (Frontend)"]
        SPA["Angular 18+ Single Page App<br>Consola /mspg (tabItemplanGrafo)<br>Signals + MatTable"]
    end

    subgraph SecurityGateway ["Capa de Red y Seguridad"]
        ALB["AWS Application Load Balancer<br>TLS 1.3 Termination"]
        OAUTH["OAuth2 / OIDC JWT Validator<br>AWS Cognito / Keycloak"]
    end

    subgraph ServiceLayer ["Capa de Negocio (Backend)"]
        MS["ms-obras-mas-despliegue:8084<br>Spring Boot 3.3.x | Java 21 LTS<br>Virtual Threads (Project Loom)"]
        CTRL["ItemplanGrafoController<br>GET /itemplan-grafo"]
        SVC["ItemplanGrafoQueryService<br>Filtros dinámicos + Mapeo a DTO"]
        REPO["ItemplanGrafoRepository<br>Spring Data JPA Read Replica"]
    end

    subgraph DataLayer ["Capa de Persistencia"]
        AURORA[("Amazon Aurora PostgreSQL 16<br>Table: itemplan_pep2_grafo<br>Índices B-Tree en itemplan y grafo")]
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
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 sobre contenedor distroless.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 (Instancia Read Replica para consultas analíticas de auditoría).
- **Framework Frontend:** Angular 18+ con Signals reactivos y componentes Angular Material (`MatTable`, `MatPaginator`).

---

## 2. Modelo de Datos DDL (PostgreSQL Aurora)

La tabla o vista materializada `presupuesto.itemplan_pep2_grafo` centraliza la relación denormalizada entre el Itemplan de la obra, el subproyecto asignado, la posición secundaria PEP 2 y el número de Grafo de Operación SAP PS.

```sql
-- Creación de esquema si no existe
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Tabla de Auditoría e Imputación de Itemplan a Grafo SAP
CREATE TABLE IF NOT EXISTS presupuesto.itemplan_pep2_grafo (
    id_itemplan_grafo     BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(50) NOT NULL,
    subproyecto           VARCHAR(100) NOT NULL,
    pep2                  VARCHAR(50) NOT NULL,
    grafo                 VARCHAR(50) NOT NULL,
    estado_obra           VARCHAR(30) NOT NULL DEFAULT 'EN OBRA',
    fecha_asignacion      TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    creado_por            VARCHAR(100) NOT NULL DEFAULT 'SYSTEM_IMPUTACION',
    fecha_creacion        TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_itemplan_grafo 
        UNIQUE (itemplan, grafo),
    CONSTRAINT chk_estado_obra_valido 
        CHECK (estado_obra IN ('EN OBRA', 'PRE-LIQUIDADO', 'TERMINADO', 'ANULADO'))
);

-- Índices de búsqueda y aceleración de consultas
CREATE INDEX IF NOT EXISTS idx_itemplan_grafo_itemplan 
    ON presupuesto.itemplan_pep2_grafo (itemplan);

CREATE INDEX IF NOT EXISTS idx_itemplan_grafo_pep2 
    ON presupuesto.itemplan_pep2_grafo (pep2);

CREATE INDEX IF NOT EXISTS idx_itemplan_grafo_grafo 
    ON presupuesto.itemplan_pep2_grafo (grafo);

CREATE INDEX IF NOT EXISTS idx_itemplan_grafo_busqueda_compuesta 
    ON presupuesto.itemplan_pep2_grafo (itemplan, pep2, grafo, estado_obra);

COMMENT ON TABLE presupuesto.itemplan_pep2_grafo IS 'Mapeo y auditoría de obras (Itemplans) imputadas a Grafos de Operación SAP PS';
COMMENT ON COLUMN presupuesto.itemplan_pep2_grafo.itemplan IS 'Código único de la obra en Más Despliegue';
COMMENT ON COLUMN presupuesto.itemplan_pep2_grafo.grafo IS 'Número de grafo de red en SAP PS donde se devenga el gasto';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Auditoría de Obras a Grafos SAP
  version: 1.0.0
  description: Endpoints para consulta, supervisión y filtrado de imputaciones de Itemplans a Grafos de Operación SAP WBS.
paths:
  /api/v1/mas-despliegue/presupuesto/itemplan-grafo:
    get:
      tags:
        - Auditoría Itemplan Grafo
      summary: Consulta paginada y filtrada de asignación de Itemplans a Grafos SAP
      operationId: listarItemplanGrafo
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:itemplan_grafo:read
      parameters:
        - name: itemplan
          in: query
          required: false
          schema: { type: string, example: 26-3510900001 }
        - name: pep2
          in: query
          required: false
          schema: { type: string, example: P-2024-LTE-03-001 }
        - name: grafo
          in: query
          required: false
          schema: { type: string, example: '4000200891' }
        - name: estadoObra
          in: query
          required: false
          schema: { type: string, enum: [EN OBRA, PRE-LIQUIDADO, TERMINADO, ANULADO] }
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
          schema: { type: string, default: idItemplanGrafo,desc }
      responses:
        '200':
          description: Lista paginada recuperada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageItemplanGrafoResponse'
        '401':
          description: Sesión expirada o token no provisto
        '403':
          description: Privilegios insuficientes (falta scope itemplan_grafo:read)

  /api/v1/mas-despliegue/presupuesto/itemplan-grafo/{itemplan}:
    get:
      tags:
        - Auditoría Itemplan Grafo
      summary: Detalle de asignación de grafo para un Itemplan específico
      operationId: obtenerItemplanGrafoPorCodigo
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:itemplan_grafo:read
      parameters:
        - name: itemplan
          in: path
          required: true
          schema: { type: string, example: 26-3510900001 }
      responses:
        '200':
          description: Detalle de imputación recuperado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ItemplanGrafoDTO'
        '404':
          description: Itemplan no encontrado en la matriz de imputaciones

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:itemplan_grafo:read: Lectura y auditoría de imputaciones Itemplan-Grafo

  schemas:
    PageItemplanGrafoResponse:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/ItemplanGrafoDTO'
        totalElements: { type: integer, example: 150 }
        totalPages: { type: integer, example: 8 }
        size: { type: integer, example: 20 }
        number: { type: integer, example: 0 }

    ItemplanGrafoDTO:
      type: object
      properties:
        idItemplanGrafo: { type: integer, format: int64, example: 101 }
        itemplan: { type: string, example: 26-3510900001 }
        subproyecto: { type: string, example: AMPLIACION 4G LIMA NORTE }
        pep2: { type: string, example: P-2024-LTE-03-001 }
        grafo: { type: string, example: '4000200891' }
        estadoObra: { type: string, example: EN OBRA }
        fechaAsignacion: { type: string, format: date-time }

    ProblemDetail:
      type: object
      properties:
        type: { type: string, format: uri }
        title: { type: string }
        status: { type: integer }
        detail: { type: string }
        codigoError: { type: string, example: MSG-MAS-ERR-079 }
```

---

## 4. Implementación del Dominio Spring Boot 3 (Java 21)

### Entidad JPA
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity;

import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.CreationTimestamp;

import java.time.Instant;

@Entity
@Table(name = "itemplan_pep2_grafo", schema = "presupuesto")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ItemplanPep2GrafoEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_itemplan_grafo")
    private Long idItemplanGrafo;

    @Column(name = "itemplan", nullable = false, length = 50)
    private String itemplan;

    @Column(name = "subproyecto", nullable = false, length = 100)
    private String subproyecto;

    @Column(name = "pep2", nullable = false, length = 50)
    private String pep2;

    @Column(name = "grafo", nullable = false, length = 50)
    private String grafo;

    @Column(name = "estado_obra", nullable = false, length = 30)
    private String estadoObra;

    @Column(name = "fecha_asignacion", nullable = false)
    private Instant fechaAsignacion;

    @Column(name = "creado_por", nullable = false, length = 100)
    private String creadoPor;

    @CreationTimestamp
    @Column(name = "fecha_creacion", nullable = false, updatable = false)
    private Instant fechaCreacion;
}
```

### Record DTO
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import java.time.Instant;

public record ItemplanGrafoDTO(
    Long idItemplanGrafo,
    String itemplan,
    String subproyecto,
    String pep2,
    String grafo,
    String estadoObra,
    Instant fechaAsignacion
) {}
```

### Repositorio Spring Data JPA con Specification
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.ItemplanPep2GrafoEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface ItemplanGrafoRepository extends 
    JpaRepository<ItemplanPep2GrafoEntity, Long>, 
    JpaSpecificationExecutor<ItemplanPep2GrafoEntity> {

    Optional<ItemplanPep2GrafoEntity> findByItemplanIgnoreCase(String itemplan);
}
```

### Servicio de Consulta y Auditoría
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.ItemplanPep2GrafoEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.ItemplanGrafoDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.exception.RecursoNoEncontradoException;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.ItemplanGrafoRepository;
import jakarta.persistence.criteria.Predicate;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class ItemplanGrafoQueryService {

    private final ItemplanGrafoRepository itemplanGrafoRepository;

    @Transactional(readOnly = true)
    public Page<ItemplanGrafoDTO> listarItemplanGrafo(
            String itemplan, String pep2, String grafo, String estadoObra, Pageable pageable) {

        log.debug("Ejecutando consulta de Itemplans a Grafos: itemplan={}, pep2={}, grafo={}, estado={}",
                itemplan, pep2, grafo, estadoObra);

        Specification<ItemplanPep2GrafoEntity> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            if (itemplan != null && !itemplan.isBlank()) {
                predicates.add(cb.like(cb.upper(root.get("itemplan")), "%" + itemplan.trim().toUpperCase() + "%"));
            }
            if (pep2 != null && !pep2.isBlank()) {
                predicates.add(cb.like(cb.upper(root.get("pep2")), "%" + pep2.trim().toUpperCase() + "%"));
            }
            if (grafo != null && !grafo.isBlank()) {
                predicates.add(cb.like(root.get("grafo"), "%" + grafo.trim() + "%"));
            }
            if (estadoObra != null && !estadoObra.isBlank()) {
                predicates.add(cb.equal(cb.upper(root.get("estadoObra")), estadoObra.trim().toUpperCase()));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        return itemplanGrafoRepository.findAll(spec, pageable)
                .map(this::mapearADto);
    }

    @Transactional(readOnly = true)
    public ItemplanGrafoDTO obtenerPorItemplan(String itemplan) {
        return itemplanGrafoRepository.findByItemplanIgnoreCase(itemplan.trim())
                .map(this::mapearADto)
                .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-ERR-079", 
                    "No se encontró asignación de grafo para el Itemplan: " + itemplan));
    }

    private ItemplanGrafoDTO mapearADto(ItemplanPep2GrafoEntity entity) {
        return new ItemplanGrafoDTO(
                entity.getIdItemplanGrafo(),
                entity.getItemplan(),
                entity.getSubproyecto(),
                entity.getPep2(),
                entity.getGrafo(),
                entity.getEstadoObra(),
                entity.getFechaAsignacion()
        );
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.ItemplanGrafoDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.ItemplanGrafoQueryService;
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
@RequestMapping("/api/v1/mas-despliegue/presupuesto/itemplan-grafo")
@RequiredArgsConstructor
public class ItemplanGrafoController {

    private final ItemplanGrafoQueryService itemplanGrafoQueryService;

    @GetMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:itemplan_grafo:read')")
    @Timed(value = "presupuesto_itemplan_grafo_query_duration", description = "Latencia de consulta de Itemplans a Grafos")
    public ResponseEntity<Page<ItemplanGrafoDTO>> listarItemplanGrafo(
            @RequestParam(required = false) String itemplan,
            @RequestParam(required = false) String pep2,
            @RequestParam(required = false) String grafo,
            @RequestParam(required = false) String estadoObra,
            @PageableDefault(size = 20, sort = "idItemplanGrafo", direction = Sort.Direction.DESC) Pageable pageable) {

        return ResponseEntity.ok(itemplanGrafoQueryService.listarItemplanGrafo(
                itemplan, pep2, grafo, estadoObra, pageable));
    }

    @GetMapping("/{itemplan}")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:itemplan_grafo:read')")
    public ResponseEntity<ItemplanGrafoDTO> obtenerPorItemplan(@PathVariable String itemplan) {
        return ResponseEntity.ok(itemplanGrafoQueryService.obtenerPorItemplan(itemplan));
    }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant SPA as Angular 18+ (/mspg)
    participant GW as AWS ALB / Gateway (TLS 1.3)
    participant CTRL as ItemplanGrafoController
    participant SVC as ItemplanGrafoQueryService
    participant BD as PostgreSQL Aurora (Read Replica)

    Operador->>SPA: Accede a pestaña "Itemplan y Grafos"
    SPA->>GW: GET /api/v1/mas-despliegue/presupuesto/itemplan-grafo?page=0&size=20<br>(Bearer JWT)
    GW->>GW: Valida token y scope itemplan_grafo:read
    GW->>CTRL: Enruta petición
    CTRL->>SVC: listarItemplanGrafo(null, null, null, null, pageable)
    SVC->>BD: SELECT * FROM presupuesto.itemplan_pep2_grafo ORDER BY id_itemplan_grafo DESC LIMIT 20
    BD-->>SVC: ResultSet de 20 obras + Total Elements
    SVC->>SVC: Mapea a Page<ItemplanGrafoDTO>
    SVC-->>CTRL: Page<ItemplanGrafoDTO>
    CTRL-->>GW: HTTP 200 OK
    GW-->>SPA: HTTP 200 OK con JSON paginado
    SPA-->>Operador: Renderiza tblItemplanGrafo y notifica MSG-MAS-SUC-079
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Protocolo:** OAuth2 Resource Server con Bearer JWT.
- **Scope Requerido:** `mas_despliegue:presupuesto:itemplan_grafo:read`.
- **Claims Evaluados (ABAC):**
  - `custom:segmento == "MAS_DESPLIEGUE"`
  - `custom:tipo_financiamiento == "CAPEX"`
- **Matriz de Roles:**
  - `ROLE_GESTOR_INTEGRATEL`: Consulta operativa y validación de Itemplan.
  - `ROLE_ANALISTA_GETEC`: Supervisión previa a liquidación.
  - `ROLE_SUPERVISOR_FINANZAS`: Control financiero de imputaciones.
  - `ROLE_ADMINISTRADOR`: Acceso transversal.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_itemplan_grafo_query_duration` (Histograma SLA p95 < 200ms).
- **Contador:** `presupuesto_itemplan_grafo_requests_total` etiquetado por `resultado` (`SUCCESS`, `ERROR`).
- **Log Estructurado JSON:**
```json
{
  "@timestamp": "2024-10-24T17:40:00.123Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "1a2b3c4d-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.ItemplanGrafoQueryService",
  "message": "Consulta de asignación Itemplans a Grafos ejecutada exitosamente",
  "filtros": { "itemplan": "26-3510900001" },
  "resultados": 1,
  "latenciaMs": 35
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class ItemplanGrafoControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:itemplan_grafo:read")
    void dadaPeticionValida_cuandoListarItemplanGrafo_entoncesRetorna200YPaginacion() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/itemplan-grafo")
                .param("page", "0")
                .param("size", "10")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.size").value(10))
                .andExpect(jsonPath("$.content").isArray());
    }

    @Test
    void dadaPeticionSinToken_cuandoListarItemplanGrafo_entoncesRetorna401() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/itemplan-grafo"))
                .andExpect(status().isUnauthorized());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando un Itemplan específico no existe en el catálogo de imputaciones:

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/itemplan-no-encontrado",
  "title": "Itemplan No Encontrado",
  "status": 404,
  "detail": "No se encontró asignación de grafo para el Itemplan: 26-9999999999",
  "instance": "/api/v1/mas-despliegue/presupuesto/itemplan-grafo/26-9999999999",
  "codigoError": "MSG-MAS-ERR-079",
  "timestamp": "2024-10-24T17:45:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Despliegue del script `V1.27__create_table_itemplan_pep2_grafo.sql` con índices B-Tree optimizados.
2. **Backend ECS:** Despliegue en cluster ECS Fargate con rolling update.
3. **Frontend Rollout:** Publicación del bundle Angular 18 en S3/CloudFront.
4. **Verificación Smoke:** Verificación de consulta y filtrado de obras en ambiente Staging.

