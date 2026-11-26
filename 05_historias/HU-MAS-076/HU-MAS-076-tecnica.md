# Especificación Técnica (SDD) - HU-MAS-076: Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución se implementa en la capa backend de microservicios sobre **AWS ECS Fargate** y frontend en **Angular 18+**, desacoplado mediante una arquitectura REST orientada al dominio `mas_despliegue` (subdominio `presupuesto`).

```mermaid
flowchart TD
    subgraph ClientLayer ["Capa de Presentación"]
        SPA["Angular 18+ Single Page App<br>Consola /mPepOrigen<br>Standalone Component + Signals"]
    end

    subgraph SecurityGateway ["Capa de Red y Seguridad"]
        ALB["AWS Application Load Balancer (ALB)<br>TLS 1.3 Termination"]
        OAUTH["AWS Cognito / Okta Keycloak<br>OAuth2 / OIDC JWT Validator"]
    end

    subgraph ServiceLayer ["Capa de Negocio (Backend)"]
        MS["ms-obras-mas-despliegue:8084<br>Spring Boot 3.3.x | Java 21 LTS<br>Virtual Threads (Project Loom)"]
        CTRL["PepOrigenController<br>GET /api/v1/mas-despliegue/presupuesto/pep-origen"]
        SVC["PepOrigenQueryService<br>Criterios dinámicos JPA + Paginación"]
        REPO["SapDetalleRepository<br>Spring Data JPA + Read Replica"]
    end

    subgraph DataLayer ["Capa de Persistencia"]
        AURORA[("Amazon Aurora PostgreSQL 16<br>Schema: presupuesto<br>Table: sap_detalle<br>Multi-AZ Read Replica")]
    end

    SPA -->|"HTTPS Bearer JWT"| ALB
    ALB -->|"Token Introspection / Scopes"| OAUTH
    ALB -->|"HTTP Forwarding"| MS
    MS --> CTRL
    CTRL --> SVC
    SVC --> REPO
    REPO -->|"SQL SELECT con Índices B-Tree"| AURORA
```

### Especificaciones de Stack
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS, soporte nativo de Virtual Threads mediante `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 sobre contenedor distroless.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Multi-AZ con instancias Read Replica para consultas masivas de reportería.
- **Framework Frontend:** Angular 18+ con Signals, Tailwind CSS (en visor compilado) y RxJS 7+.

---

## 2. Modelo de Datos DDL (PostgreSQL Aurora)

La tabla `presupuesto.sap_detalle` almacena la foto sincronizada desde SAP ERP PS (Project System) con el catálogo de elementos PEP 1 y sus saldos iniciales y temporales.

```sql
-- Creación de esquema si no existe
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Tabla de Detalle SAP PEP 1
CREATE TABLE IF NOT EXISTS presupuesto.sap_detalle (
    id_sap_detalle       BIGSERIAL PRIMARY KEY,
    origen               VARCHAR(50) NOT NULL,
    pep1                 VARCHAR(50) NOT NULL,
    monto_inicial        NUMERIC(15,2) NOT NULL DEFAULT 0.00,
    monto_temporal       NUMERIC(15,2) NOT NULL DEFAULT 0.00,
    situacion            VARCHAR(30) NOT NULL DEFAULT 'LIBERADO',
    fecha_sincronizacion TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    creado_por           VARCHAR(100) NOT NULL DEFAULT 'SYSTEM_SAP_SYNC',
    fecha_creacion       TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    actualizado_por      VARCHAR(100),
    fecha_actualizacion  TIMESTAMPTZ,
    
    CONSTRAINT chk_sap_situacion 
        CHECK (situacion IN ('LIBERADO', 'BLOQUEADO', 'CERRADO')),
    CONSTRAINT chk_sap_monto_inicial_pos 
        CHECK (monto_inicial >= 0.00),
    CONSTRAINT uq_sap_origen_pep1 
        UNIQUE (origen, pep1)
);

-- Índices optimizados para consulta y filtrado
CREATE INDEX IF NOT EXISTS idx_sap_detalle_origen 
    ON presupuesto.sap_detalle (origen);

CREATE INDEX IF NOT EXISTS idx_sap_detalle_situacion 
    ON presupuesto.sap_detalle (situacion);

CREATE INDEX IF NOT EXISTS idx_sap_detalle_pep1_trgm 
    ON presupuesto.sap_detalle USING gin (pep1 gin_trgm_ops);

CREATE INDEX IF NOT EXISTS idx_sap_detalle_consulta_compuesta 
    ON presupuesto.sap_detalle (origen, situacion, monto_temporal DESC);

COMMENT ON TABLE presupuesto.sap_detalle IS 'Almacén de elementos PEP 1 extraídos de SAP ERP PS para asignación a Bolsas PEP';
COMMENT ON COLUMN presupuesto.sap_detalle.origen IS 'Código o proyecto de origen SAP (ej. P-2024-FO-01)';
COMMENT ON COLUMN presupuesto.sap_detalle.pep1 IS 'Identificador estándar WBS del elemento PEP 1';
COMMENT ON COLUMN presupuesto.sap_detalle.monto_inicial IS 'Presupuesto base asignado originalmente en SAP';
COMMENT ON COLUMN presupuesto.sap_detalle.monto_temporal IS 'Saldo presupuestal disponible para consumo en bolsas';
COMMENT ON COLUMN presupuesto.sap_detalle.situacion IS 'Estado operativo en SAP: LIBERADO, BLOQUEADO o CERRADO';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Elementos PEP Origen SAP
  version: 1.0.0
  description: Endpoints para consulta, filtrado y monitoreo de elementos PEP 1 provenientes de SAP WBS.
paths:
  /api/v1/mas-despliegue/presupuesto/pep-origen:
    get:
      tags:
        - Presupuesto PEP Origen
      summary: Consulta paginada y filtrada de elementos PEP 1 origen SAP
      description: Recupera el listado de registros de la tabla sap_detalle aplicando filtros por origen, situación y búsqueda parcial por código PEP 1.
      operationId: listarPepOrigen
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:pep_origen:read
      parameters:
        - name: origen
          in: query
          required: false
          description: Filtro exacto por origen del proyecto SAP
          schema:
            type: string
            example: P-2024-FO-01
        - name: situacion
          in: query
          required: false
          description: Filtro por situación operativa del PEP en SAP
          schema:
            type: string
            enum: [LIBERADO, BLOQUEADO, CERRADO]
            example: LIBERADO
        - name: pep1
          in: query
          required: false
          description: Búsqueda parcial o exacta de código de elemento PEP 1
          schema:
            type: string
            example: PEP-01-2024-001
        - name: page
          in: query
          required: false
          description: Número de página (base 0)
          schema:
            type: integer
            default: 0
            minimum: 0
        - name: size
          in: query
          required: false
          description: Cantidad de registros por página
          schema:
            type: integer
            default: 20
            maximum: 100
        - name: sort
          in: query
          required: false
          description: Criterio de ordenamiento (campo,asc|desc)
          schema:
            type: string
            default: idSapDetalle,asc
      responses:
        '200':
          description: Lista paginada de elementos PEP 1 recuperada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PagePepOrigenResponse'
        '400':
          description: Parámetros de consulta inválidos
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Token no provisto o inválido
        '403':
          description: Privilegios insuficientes (falta scope mas_despliegue:presupuesto:pep_origen:read)
        '500':
          description: Error interno de servidor o falla de conectividad a base de datos

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:pep_origen:read: Consulta de elementos PEP origen SAP

  schemas:
    PagePepOrigenResponse:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/PepOrigenDTO'
        totalElements:
          type: integer
          example: 125
        totalPages:
          type: integer
          example: 7
        size:
          type: integer
          example: 20
        number:
          type: integer
          example: 0
        numberOfElements:
          type: integer
          example: 20
        first:
          type: boolean
          example: true
        last:
          type: boolean
          example: false
        empty:
          type: boolean
          example: false

    PepOrigenDTO:
      type: object
      properties:
        idSapDetalle:
          type: integer
          format: int64
          example: 101
        origen:
          type: string
          example: P-2024-FO-01
        pep1:
          type: string
          example: PEP-01-2024-001
        montoInicial:
          type: number
          format: double
          example: 1500000.00
        montoTemporal:
          type: number
          format: double
          example: 450250.75
        situacion:
          type: string
          example: LIBERADO
        fechaSincronizacion:
          type: string
          format: date-time
          example: '2024-10-24T08:30:00Z'
        elegibleParaBolsa:
          type: boolean
          description: Calculado por backend (situacion == 'LIBERADO' && montoTemporal > 0)
          example: true

    ProblemDetail:
      type: object
      properties:
        type:
          type: string
          format: uri
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        instance:
          type: string
        codigoError:
          type: string
          example: MSG-MAS-POR-001
        timestamp:
          type: string
          format: date-time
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

import java.math.BigDecimal;
import java.time.Instant;

@Entity
@Table(name = "sap_detalle", schema = "presupuesto")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class SapDetalleEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_sap_detalle")
    private Long idSapDetalle;

    @Column(name = "origen", nullable = false, length = 50)
    private String origen;

    @Column(name = "pep1", nullable = false, length = 50)
    private String pep1;

    @Column(name = "monto_inicial", nullable = false, precision = 15, scale = 2)
    private BigDecimal montoInicial;

    @Column(name = "monto_temporal", nullable = false, precision = 15, scale = 2)
    private BigDecimal montoTemporal;

    @Column(name = "situacion", nullable = false, length = 30)
    private String situacion;

    @Column(name = "fecha_sincronizacion", nullable = false)
    private Instant fechaSincronizacion;

    @Column(name = "creado_por", nullable = false, length = 100)
    private String creadoPor;

    @CreationTimestamp
    @Column(name = "fecha_creacion", nullable = false, updatable = false)
    private Instant fechaCreacion;

    @Column(name = "actualizado_por", length = 100)
    private String actualizadoPor;

    @UpdateTimestamp
    @Column(name = "fecha_actualizacion")
    private Instant fechaActualizacion;

    public boolean isElegibleParaBolsa() {
        return "LIBERADO".equalsIgnoreCase(this.situacion) 
            && this.montoTemporal != null 
            && this.montoTemporal.compareTo(BigDecimal.ZERO) > 0;
    }
}
```

### Record DTO
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import java.math.BigDecimal;
import java.time.Instant;

public record PepOrigenDTO(
    Long idSapDetalle,
    String origen,
    String pep1,
    BigDecimal montoInicial,
    BigDecimal montoTemporal,
    String situacion,
    Instant fechaSincronizacion,
    boolean elegibleParaBolsa
) {}
```

### Repositorio Spring Data JPA con Specification
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.SapDetalleEntity;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

@Repository
public interface SapDetalleRepository extends 
    JpaRepository<SapDetalleEntity, Long>, 
    JpaSpecificationExecutor<SapDetalleEntity> {
}
```

### Servicio de Consulta y Mapeo
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.SapDetalleEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.PepOrigenDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.SapDetalleRepository;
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
public class PepOrigenQueryService {

    private final SapDetalleRepository sapDetalleRepository;

    @Transactional(readOnly = true)
    public Page<PepOrigenDTO> listarPepOrigen(String origen, String situacion, String pep1, Pageable pageable) {
        log.debug("Ejecutando consulta de PEPs origen SAP con filtros: origen={}, situacion={}, pep1={}", 
                origen, situacion, pep1);

        Specification<SapDetalleEntity> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            if (origen != null && !origen.isBlank()) {
                predicates.add(cb.equal(cb.upper(root.get("origen")), origen.trim().toUpperCase()));
            }
            if (situacion != null && !situacion.isBlank()) {
                predicates.add(cb.equal(cb.upper(root.get("situacion")), situacion.trim().toUpperCase()));
            }
            if (pep1 != null && !pep1.isBlank()) {
                predicates.add(cb.like(cb.upper(root.get("pep1")), "%" + pep1.trim().toUpperCase() + "%"));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        return sapDetalleRepository.findAll(spec, pageable)
                .map(entity -> new PepOrigenDTO(
                        entity.getIdSapDetalle(),
                        entity.getOrigen(),
                        entity.getPep1(),
                        entity.getMontoInicial(),
                        entity.getMontoTemporal(),
                        entity.getSituacion(),
                        entity.getFechaSincronizacion(),
                        entity.isElegibleParaBolsa()
                ));
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.PepOrigenDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.PepOrigenQueryService;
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
@RequestMapping("/api/v1/mas-despliegue/presupuesto/pep-origen")
@RequiredArgsConstructor
public class PepOrigenController {

    private final PepOrigenQueryService pepOrigenQueryService;

    @GetMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_origen:read')")
    @Timed(value = "presupuesto_pep_origen_query_duration", description = "Tiempo de respuesta de consulta de PEPs origen SAP")
    public ResponseEntity<Page<PepOrigenDTO>> listarPepOrigen(
            @RequestParam(required = false) String origen,
            @RequestParam(required = false) String situacion,
            @RequestParam(required = false) String pep1,
            @PageableDefault(size = 20, sort = "idSapDetalle", direction = Sort.Direction.ASC) Pageable pageable) {

        Page<PepOrigenDTO> resultado = pepOrigenQueryService.listarPepOrigen(origen, situacion, pep1, pageable);
        return ResponseEntity.ok(resultado);
    }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor Integratel / Finanzas
    participant SPA as Angular 18+ (/mPepOrigen)
    participant GW as AWS ALB / API Gateway
    participant CTRL as PepOrigenController
    participant SVC as PepOrigenQueryService
    participant BD as PostgreSQL Aurora (Read Replica)

    Usuario->>SPA: Ingresa a Consola de Consulta PEP Origen SAP
    Usuario->>SPA: Selecciona Origen "P-2024-FO-01" y Situación "LIBERADO"
    Usuario->>SPA: Presiona botón "Buscar / Filtrar"
    
    SPA->>GW: GET /api/v1/mas-despliegue/presupuesto/pep-origen?origen=P-2024-FO-01&situacion=LIBERADO&page=0&size=20<br>Bearer JWT Token
    GW->>GW: Valida firma JWT y Scope mas_despliegue:presupuesto:pep_origen:read
    GW->>CTRL: Enruta petición autenticada
    
    CTRL->>SVC: listarPepOrigen(origen, situacion, pep1, pageable)
    SVC->>BD: SELECT * FROM presupuesto.sap_detalle WHERE origen='P-2024-FO-01' AND situacion='LIBERADO' ORDER BY id_sap_detalle ASC LIMIT 20 OFFSET 0
    BD-->>SVC: Retorna ResultSet (20 registros + Total Count)
    
    SVC->>SVC: Mapea a PepOrigenDTO calculando flag elegibleParaBolsa
    SVC-->>CTRL: Page<PepOrigenDTO>
    CTRL-->>GW: HTTP 200 OK con JSON paginado
    GW-->>SPA: HTTP 200 OK
    
    SPA->>SPA: Renderiza tabla de datos, chips de situación y badges de elegibilidad
    SPA-->>Usuario: Muestra resultados con totalizadores y paginador activo
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Esquema de Autenticación:** OAuth2 Resource Server con tokens Bearer JWT validados en cada petición.
- **Scope Obligatorio:** `mas_despliegue:presupuesto:pep_origen:read`.
- **Mapeo de Roles de Negocio:**
  - `ROLE_GESTOR_INTEGRATEL`: Lectura y supervisión técnica.
  - `ROLE_ANALISTA_GETEC`: Verificación de saldos y disponibilidad de PEPs.
  - `ROLE_SUPERVISOR_FINANZAS`: Auditoría de fondos iniciales vs temporales.
  - `ROLE_ADMINISTRADOR`: Acceso irrestricto transversal.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_pep_origen_query_duration` (Histograma SLA p95 < 200ms).
- **Contador de Consultas:** `presupuesto_pep_origen_requests_total` etiquetado por `origen` y `situacion`.
- **Formato de Log Estructurado (JSON):**
```json
{
  "@timestamp": "2024-10-24T14:32:10.123Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
  "spanId": "1a2b3c4d5e6f7g8h",
  "thread": "virtual-thread-42",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.PepOrigenQueryService",
  "message": "Consulta de PEPs origen SAP completada",
  "filtros": {
    "origen": "P-2024-FO-01",
    "situacion": "LIBERADO",
    "pep1": null
  },
  "resultados": 20,
  "tiempoEjecucionMs": 48
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class PepOrigenControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:pep_origen:read")
    void dadaPeticionValida_cuandoConsultarPepOrigen_entoncesRetorna200YPaginacion() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/pep-origen")
                .param("situacion", "LIBERADO")
                .param("page", "0")
                .param("size", "10")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.size").value(10))
                .andExpect(jsonPath("$.content").isArray());
    }

    @Test
    void dadaPeticionSinToken_cuandoConsultarPepOrigen_entoncesRetorna401() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/pep-origen"))
                .andExpect(status().isUnauthorized());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando un parámetro de búsqueda es inválido o se sobrepasa el límite máximo permitido por página (`size > 100`):

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/parametro-invalido",
  "title": "Parámetro de Paginación Excedido",
  "status": 400,
  "detail": "El tamaño de página solicitado (150) excede el máximo permitido de 100 elementos",
  "instance": "/api/v1/mas-despliegue/presupuesto/pep-origen",
  "codigoError": "MSG-MAS-POR-001",
  "timestamp": "2024-10-24T14:35:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Despliegue de script `V1.24__create_table_presupuesto_sap_detalle.sql` en esquema Aurora PostgreSQL.
2. **Despliegue Backend:** Despliegue de imagen Docker en cluster ECS `ms-obras-mas-despliegue` con estrategia Rolling Update (Zero Downtime).
3. **Despliegue Frontend:** Publicación del bundle Angular 18 en bucket S3 y distribución vía CloudFront CDN.
4. **Smoke Testing Post-Deploy:** Verificación del endpoint `/health` y prueba sintética de consulta GET con usuario de prueba.

