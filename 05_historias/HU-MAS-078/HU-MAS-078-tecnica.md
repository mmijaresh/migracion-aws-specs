# Especificación Técnica (SDD) - HU-MAS-078: Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución técnica digitaliza el módulo legacy `mspg` en el microservicio `ms-obras-mas-despliegue` (puerto 8084) desplegado sobre **AWS ECS Fargate**, desacoplando la gestión de la matriz relacional mediante una API REST protegida y una aplicación frontend moderna en **Angular 18+**.

```mermaid
flowchart TD
    subgraph ClientLayer ["Capa de Presentación (Frontend)"]
        SPA["Angular 18+ Single Page App<br>Consola /mspg<br>MatTable + Standalone Modal"]
    end

    subgraph SecurityGateway ["Capa de Red y Seguridad"]
        ALB["AWS Application Load Balancer (ALB)<br>TLS 1.3 Termination"]
        OAUTH["AWS Cognito / Okta Keycloak<br>OAuth2 / OIDC JWT Validator"]
    end

    subgraph ServiceLayer ["Capa de Negocio (Backend)"]
        MS["ms-obras-mas-despliegue:8084<br>Spring Boot 3.3.x | Java 21 LTS<br>Virtual Threads (Project Loom)"]
        CTRL["PepGrafoController<br>GET, POST, PUT /pep-grafo"]
        SVC["PepGrafoService<br>Validación RN-MAS-017 + Unicidad"]
        REPO["Pep2GrafoRepository<br>Spring Data JPA"]
    end

    subgraph DataLayer ["Capa de Persistencia"]
        AURORA[("Amazon Aurora PostgreSQL 16<br>Schema: presupuesto<br>Table: pep2_grafo<br>Constraint: uq_pep2_grafo")]
    end

    SPA -->|"HTTPS Bearer JWT"| ALB
    ALB -->|"Token Introspection / Scopes"| OAUTH
    ALB -->|"HTTP Forwarding"| MS
    MS --> CTRL
    CTRL --> SVC
    SVC --> REPO
    REPO -->|"SQL SELECT / INSERT / UPDATE"| AURORA
```

### Especificaciones de Stack
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS con soporte habilitado de Virtual Threads `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 sobre contenedor distroless.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Multi-AZ.
- **Framework Frontend:** Angular 18+ con Signals reactivos, `MatDialog`, `MatTable` y RxJS 7+.

---

## 2. Modelo de Datos DDL (PostgreSQL Aurora)

La tabla `presupuesto.pep2_grafo` gestiona la correspondencia unívoca entre la posición técnica WBS de nivel 2 y la operación de red en SAP PS.

```sql
-- Creación de esquema si no existe
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Tabla de Matriz Relacional PEP 2 y Grafo SAP
CREATE TABLE IF NOT EXISTS presupuesto.pep2_grafo (
    id_pep2_grafo           BIGSERIAL PRIMARY KEY,
    pep2                    VARCHAR(50) NOT NULL,
    grafo                   VARCHAR(50) NOT NULL,
    id_usuario_registro     VARCHAR(100) NOT NULL,
    fecha_registro          TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_modificacion VARCHAR(100),
    fecha_modificacion      TIMESTAMPTZ,

    CONSTRAINT uq_pep2_grafo 
        UNIQUE (pep2),
    CONSTRAINT chk_pep2_correlativo_tres_digitos 
        CHECK (pep2 ~ '-[0-9]{3}$'),
    CONSTRAINT chk_grafo_numerico 
        CHECK (grafo ~ '^[0-9]{6,12}$')
);

-- Índices de consulta y rendimiento
CREATE INDEX IF NOT EXISTS idx_pep2_grafo_pep2 
    ON presupuesto.pep2_grafo (pep2);

CREATE INDEX IF NOT EXISTS idx_pep2_grafo_grafo 
    ON presupuesto.pep2_grafo (grafo);

COMMENT ON TABLE presupuesto.pep2_grafo IS 'Matriz relacional entre posiciones PEP 2 WBS y Grafos de Operación SAP PS';
COMMENT ON COLUMN presupuesto.pep2_grafo.pep2 IS 'Código de la posición secundaria PEP 2 (con terminación en 3 dígitos)';
COMMENT ON COLUMN presupuesto.pep2_grafo.grafo IS 'Número de grafo de operación configurado en SAP';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Matriz PEP 2 y Grafo SAP
  version: 1.0.0
  description: Endpoints para consulta, alta y modificación de la matriz relacional PEP 2 y Grafos de Operación SAP.
paths:
  /api/v1/mas-despliegue/presupuesto/pep-grafo:
    get:
      tags:
        - Presupuesto PEP Grafo
      summary: Listado paginado de la matriz PEP 2 y Grafo SAP
      operationId: listarPepGrafo
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:pep_grafo:read
      parameters:
        - name: pep2
          in: query
          required: false
          schema: { type: string }
        - name: grafo
          in: query
          required: false
          schema: { type: string }
        - name: page
          in: query
          required: false
          schema: { type: integer, default: 0 }
        - name: size
          in: query
          required: false
          schema: { type: integer, default: 20, maximum: 100 }
      responses:
        '200':
          description: Listado paginado recuperado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PagePepGrafoResponse'

    post:
      tags:
        - Presupuesto PEP Grafo
      summary: Registra una nueva asociación entre PEP 2 y Grafo SAP
      operationId: crearPepGrafo
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:pep_grafo:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearPepGrafoRequest'
      responses:
        '201':
          description: Asociación creada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PepGrafoDTO'
        '400':
          description: Formato inválido de PEP 2 o Grafo
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto, el elemento PEP 2 ya se encuentra registrado

  /api/v1/mas-despliegue/presupuesto/pep-grafo/{idPep2Grafo}:
    put:
      tags:
        - Presupuesto PEP Grafo
      summary: Actualiza el número de Grafo SAP para un PEP 2 existente
      operationId: actualizarGrafo
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:pep_grafo:write
      parameters:
        - name: idPep2Grafo
          in: path
          required: true
          schema: { type: integer, format: int64 }
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActualizarGrafoRequest'
      responses:
        '200':
          description: Grafo actualizado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PepGrafoDTO'
        '404':
          description: Registro no encontrado

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:pep_grafo:read: Lectura de la matriz PEP Grafo
            mas_despliegue:presupuesto:pep_grafo:write: Mantenimiento de la matriz PEP Grafo

  schemas:
    PagePepGrafoResponse:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/PepGrafoDTO'
        totalElements: { type: integer, example: 54 }
        totalPages: { type: integer, example: 3 }
        size: { type: integer, example: 20 }
        number: { type: integer, example: 0 }

    PepGrafoDTO:
      type: object
      properties:
        idPep2Grafo: { type: integer, format: int64, example: 10 }
        pep2: { type: string, example: P-2024-FO-01-001 }
        grafo: { type: string, example: '4000100234' }
        fechaRegistro: { type: string, format: date-time }
        usuarioRegistro: { type: string, example: CALVARADO }

    CrearPepGrafoRequest:
      type: object
      required: [pep2, grafo]
      properties:
        pep2:
          type: string
          pattern: '.*-[0-9]{3}$'
          example: P-2026-001-01-001
        grafo:
          type: string
          pattern: '^[0-9]{6,12}$'
          example: '4000889911'

    ActualizarGrafoRequest:
      type: object
      required: [grafo]
      properties:
        grafo:
          type: string
          pattern: '^[0-9]{6,12}$'
          example: '4000999988'

    ProblemDetail:
      type: object
      properties:
        type: { type: string, format: uri }
        title: { type: string }
        status: { type: integer }
        detail: { type: string }
        codigoError: { type: string, example: MSG-MAS-ERR-078 }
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
@Table(name = "pep2_grafo", schema = "presupuesto")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Pep2GrafoEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_pep2_grafo")
    private Long idPep2Grafo;

    @Column(name = "pep2", nullable = false, unique = true, length = 50)
    private String pep2;

    @Column(name = "grafo", nullable = false, length = 50)
    private String grafo;

    @Column(name = "id_usuario_registro", nullable = false, length = 100)
    private String usuarioRegistro;

    @CreationTimestamp
    @Column(name = "fecha_registro", nullable = false, updatable = false)
    private Instant fechaRegistro;

    @Column(name = "id_usuario_modificacion", length = 100)
    private String usuarioModificacion;

    @UpdateTimestamp
    @Column(name = "fecha_modificacion")
    private Instant fechaModificacion;
}
```

### Record DTOs
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import java.time.Instant;

public record PepGrafoDTO(
    Long idPep2Grafo,
    String pep2,
    String grafo,
    Instant fechaRegistro,
    String usuarioRegistro
) {}

public record CrearPepGrafoRequest(
    @NotBlank(message = "El código PEP 2 es obligatorio")
    @Pattern(regexp = ".*-[0-9]{3}$", message = "El código PEP 2 debe terminar en un correlativo de 3 dígitos (RN-MAS-017)")
    String pep2,

    @NotBlank(message = "El número de Grafo SAP es obligatorio")
    @Pattern(regexp = "^[0-9]{6,12}$", message = "El Grafo SAP debe contener entre 6 y 12 caracteres numéricos")
    String grafo
) {}

public record ActualizarGrafoRequest(
    @NotBlank(message = "El número de Grafo SAP es obligatorio")
    @Pattern(regexp = "^[0-9]{6,12}$", message = "El Grafo SAP debe contener entre 6 y 12 caracteres numéricos")
    String grafo
) {}
```

### Repositorio Spring Data JPA
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.Pep2GrafoEntity;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface Pep2GrafoRepository extends JpaRepository<Pep2GrafoEntity, Long> {

    boolean existsByPep2IgnoreCase(String pep2);

    Optional<Pep2GrafoEntity> findByPep2IgnoreCase(String pep2);

    @Query("""
        SELECT p FROM Pep2GrafoEntity p
        WHERE (:pep2 IS NULL OR UPPER(p.pep2) LIKE CONCAT('%', UPPER(:pep2), '%'))
          AND (:grafo IS NULL OR p.grafo LIKE CONCAT('%', :grafo, '%'))
        """)
    Page<Pep2GrafoEntity> buscarConFiltros(
            @Param("pep2") String pep2,
            @Param("grafo") String grafo,
            Pageable pageable);
}
```

### Servicio de Negocio
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.Pep2GrafoEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.*;
import com.telefonica.gesosis.masdespliegue.presupuesto.exception.EntidadDuplicadaException;
import com.telefonica.gesosis.masdespliegue.presupuesto.exception.RecursoNoEncontradoException;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.Pep2GrafoRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class PepGrafoService {

    private final Pep2GrafoRepository pep2GrafoRepository;

    @Transactional(readOnly = true)
    public Page<PepGrafoDTO> listarPepGrafo(String pep2, String grafo, Pageable pageable) {
        return pep2GrafoRepository.buscarConFiltros(pep2, grafo, pageable)
                .map(this::mapearADto);
    }

    @Transactional
    public PepGrafoDTO crearPepGrafo(CrearPepGrafoRequest request, String usuarioAuditoria) {
        log.info("Registrando nueva vinculación PEP 2 - Grafo: pep2={}, grafo={}, usuario={}",
                request.pep2(), request.grafo(), usuarioAuditoria);

        if (pep2GrafoRepository.existsByPep2IgnoreCase(request.pep2().trim())) {
            throw new EntidadDuplicadaException("MSG-MAS-ERR-078", 
                "El elemento PEP 2 ya se encuentra registrado en la matriz.");
        }

        Pep2GrafoEntity entity = Pep2GrafoEntity.builder()
                .pep2(request.pep2().trim().toUpperCase())
                .grafo(request.grafo().trim())
                .usuarioRegistro(usuarioAuditoria)
                .build();

        Pep2GrafoEntity guardado = pep2GrafoRepository.save(entity);
        return mapearADto(guardado);
    }

    @Transactional
    public PepGrafoDTO actualizarGrafo(Long idPep2Grafo, ActualizarGrafoRequest request, String usuarioAuditoria) {
        log.info("Actualizando grafo SAP para ID: id={}, nuevoGrafo={}, usuario={}",
                idPep2Grafo, request.grafo(), usuarioAuditoria);

        Pep2GrafoEntity entity = pep2GrafoRepository.findById(idPep2Grafo)
                .orElseThrow(() -> new RecursoNoEncontradoException("MSG-MAS-ERR-078", 
                    "No se encontró el registro de vinculación con ID: " + idPep2Grafo));

        entity.setGrafo(request.grafo().trim());
        entity.setUsuarioModificacion(usuarioAuditoria);

        return mapearADto(entity);
    }

    private PepGrafoDTO mapearADto(Pep2GrafoEntity entity) {
        return new PepGrafoDTO(
                entity.getIdPep2Grafo(),
                entity.getPep2(),
                entity.getGrafo(),
                entity.getFechaRegistro(),
                entity.getUsuarioRegistro()
        );
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.*;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.PepGrafoService;
import io.micrometer.core.annotation.Timed;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.data.web.PageableDefault;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/mas-despliegue/presupuesto/pep-grafo")
@RequiredArgsConstructor
public class PepGrafoController {

    private final PepGrafoService pepGrafoService;

    @GetMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_grafo:read')")
    @Timed(value = "presupuesto_pep_grafo_listar_duration")
    public ResponseEntity<Page<PepGrafoDTO>> listarPepGrafo(
            @RequestParam(required = false) String pep2,
            @RequestParam(required = false) String grafo,
            @PageableDefault(size = 20, sort = "idPep2Grafo", direction = Sort.Direction.DESC) Pageable pageable) {

        return ResponseEntity.ok(pepGrafoService.listarPepGrafo(pep2, grafo, pageable));
    }

    @PostMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_grafo:write')")
    public ResponseEntity<PepGrafoDTO> crearPepGrafo(
            @Valid @RequestBody CrearPepGrafoRequest request,
            @AuthenticationPrincipal Jwt jwt) {

        String usuario = jwt.getClaimAsString("username") != null 
                ? jwt.getClaimAsString("username") : "ANONYMOUS_USER";
        PepGrafoDTO creado = pepGrafoService.crearPepGrafo(request, usuario);
        return ResponseEntity.status(HttpStatus.CREATED).body(creado);
    }

    @PutMapping("/{idPep2Grafo}")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_grafo:write')")
    public ResponseEntity<PepGrafoDTO> actualizarGrafo(
            @PathVariable Long idPep2Grafo,
            @Valid @RequestBody ActualizarGrafoRequest request,
            @AuthenticationPrincipal Jwt jwt) {

        String usuario = jwt.getClaimAsString("username") != null 
                ? jwt.getClaimAsString("username") : "ANONYMOUS_USER";
        return ResponseEntity.ok(pepGrafoService.actualizarGrafo(idPep2Grafo, request, usuario));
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
    participant CTRL as PepGrafoController
    participant SVC as PepGrafoService
    participant BD as Aurora PostgreSQL 16

    Operador->>SPA: Abre modal y digita PEP 2 y Grafo SAP
    Operador->>SPA: Presiona "Guardar" y confirma diálogo
    SPA->>GW: POST /api/v1/mas-despliegue/presupuesto/pep-grafo<br>{pep2, grafo} (Bearer JWT)
    GW->>GW: Valida token y scope pep_grafo:write
    GW->>CTRL: Enruta petición autenticada
    CTRL->>SVC: crearPepGrafo(request, usuario)
    SVC->>SVC: Valida formato 3 dígitos (RN-MAS-017)
    SVC->>BD: SELECT count(*) FROM presupuesto.pep2_grafo WHERE pep2 = :pep2
    BD-->>SVC: 0 coincidencias (No duplicado)
    SVC->>BD: INSERT INTO presupuesto.pep2_grafo (pep2, grafo, usuario_registro...) VALUES (...)
    BD-->>SVC: Entidad persistida con ID generado
    SVC-->>CTRL: PepGrafoDTO
    CTRL-->>GW: HTTP 201 Created
    GW-->>SPA: HTTP 201 Created
    SPA-->>Operador: Cierra modal, emite toast MSG-MAS-SUC-078 y recarga grilla
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Scopes Requeridos:**
  - Consulta: `mas_despliegue:presupuesto:pep_grafo:read`.
  - Creación y Edición: `mas_despliegue:presupuesto:pep_grafo:write`.
- **Matriz de Roles:**
  - `ROLE_GESTOR_INTEGRATEL`: Consulta y mantenimiento operativo.
  - `ROLE_ANALISTA_GETEC`: Consulta y supervisión financiera.
  - `ROLE_SUPERVISOR_FINANZAS`: Consulta y autorización.
  - `ROLE_ADMINISTRADOR`: Control global.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_pep_grafo_operaciones_total` (tags: `operacion`, `resultado`).
- **Log Estructurado JSON:**
```json
{
  "@timestamp": "2024-10-24T17:10:00.123Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "8f9e0a1b-2c3d-4e5f-6a7b-8c9d0e1f2a3b",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.PepGrafoService",
  "message": "Asociación PEP 2 - Grafo persistida exitosamente",
  "pep2": "P-2026-001-01-001",
  "grafo": "4000889911",
  "usuario": "CALVARADO"
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class PepGrafoControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:pep_grafo:write")
    void dadaRelacionValida_cuandoCrearPepGrafo_entoncesRetorna201() throws Exception {
        String payload = """
            {
              "pep2": "P-2026-001-01-001",
              "grafo": "4000889911"
            }
            """;

        mockMvc.perform(post("/api/v1/mas-despliegue/presupuesto/pep-grafo")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.pep2").value("P-2026-001-01-001"));
    }

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:pep_grafo:write")
    void dadoPep2FormatoInvalido_cuandoCrearPepGrafo_entoncesRetorna400BadRequest() throws Exception {
        String payload = """
            {
              "pep2": "P-2026-001-01-01",
              "grafo": "4000889911"
            }
            """;

        mockMvc.perform(post("/api/v1/mas-despliegue/presupuesto/pep-grafo")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isBadRequest());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando el código PEP 2 no cumple el patrón de 3 dígitos correlativos:

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/formato-pep-invalido",
  "title": "Formato de Correlativo PEP 2 Inválido",
  "status": 400,
  "detail": "El código PEP 2 debe terminar en un correlativo de 3 dígitos numéricos (RN-MAS-017)",
  "instance": "/api/v1/mas-despliegue/presupuesto/pep-grafo",
  "codigoError": "MSG-MAS-ERR-078",
  "timestamp": "2024-10-24T17:15:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Despliegue de migración `V1.26__create_table_pep2_grafo.sql` en esquema `presupuesto`.
2. **Backend ECS:** Rolling Update con zero-downtime en `ms-obras-mas-despliegue`.
3. **Frontend Rollout:** Despliegue de componentes y diálogos modales en Angular 18+.
4. **Validación Smoke:** Verificación de consulta y creación de relación de prueba en ambiente Staging.

