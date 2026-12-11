# Especificación Técnica (SDD) - HU-MAS-081: Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución provee un servicio REST transaccional en el microservicio `ms-obras-mas-despliegue` (puerto 8084) para el alta unitaria y guiada de asignaciones presupuestarias OPEX. El frontend en **Angular 18+** orquesta la carga reactiva en cascada de sub-líneas mediante flujos RxJS (`switchMap`), mientras que el backend en **Spring Boot 3.3.x** garantiza la atomicidad y unicidad de la tupla cuádrupla sobre **Amazon Aurora PostgreSQL 16**.

```mermaid
flowchart TD
    subgraph ClientLayer ["Capa de Presentación (Frontend)"]
        SPA["Angular 18+ Single Page App<br>mdlAddLineaOpexProv<br>ReactiveForm + Cascading Selectors"]
    end

    subgraph SecurityGateway ["Capa de Red y Seguridad"]
        ALB["AWS Application Load Balancer<br>TLS 1.3 Termination"]
        OAUTH["OAuth2 / OIDC JWT Validator<br>AWS Cognito / Keycloak"]
    end

    subgraph ServiceLayer ["Capa de Negocio (Backend)"]
        MS["ms-obras-mas-despliegue:8084<br>Spring Boot 3.3.x | Java 21 LTS<br>Virtual Threads (Project Loom)"]
        CTRL["LineaOpexProveedorCommandController<br>POST /linea-opex-proveedor"]
        SVC["LineaOpexProveedorCommandService<br>Validación de Unicidad + Transaccionalidad"]
        REPO["LineaOpexProveedorRepository<br>Spring Data JPA Primary Instance"]
    end

    subgraph DataLayer ["Capa de Persistencia"]
        AURORA[("Amazon Aurora PostgreSQL 16<br>Table: lineaopex_proveedor<br>Constraint: uq_lineaopex_prov_cuadrupla")]
    end

    SPA -->|"POST /linea-opex-proveedor (Bearer JWT)"| ALB
    ALB -->|"Token Introspection / Scopes"| OAUTH
    ALB -->|"HTTP Forwarding"| MS
    MS --> CTRL
    CTRL --> SVC
    SVC --> REPO
    REPO -->|"SQL INSERT con aislamiento READ_COMMITTED"| AURORA
```

### Especificaciones de Stack
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 sobre distroless container.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Multi-AZ (Instancia Primary / Writer).
- **Framework Frontend:** Angular 18+ con Reactive Forms, `MatDialog`, RxJS `switchMap` y Signals reactivos.

---

## 2. Modelo de Datos DDL (PostgreSQL Aurora)

La tabla `presupuesto.lineaopex_proveedor` almacena la asignación cuádrupla con restricción de unicidad estricta para evitar duplicidades contractuales.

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

-- Índices de aceleración para validación de existencia previa
CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_unicidad_val 
    ON presupuesto.lineaopex_proveedor (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor);

COMMENT ON CONSTRAINT uq_lineaopex_prov_cuadrupla ON presupuesto.lineaopex_proveedor IS 
    'Garantiza que una contrata no posea asignaciones duplicadas para la misma combinación de promotor, origen y línea';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Alta de Línea OPEX Proveedor
  version: 1.0.0
  description: Endpoints para registro unitario y carga en cascada de sub-líneas OPEX por contrata.
paths:
  /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor:
    post:
      tags:
        - Presupuesto OPEX Proveedor
      summary: Registra de manera unitaria una asignación cuádrupla OPEX
      operationId: crearLineaOpexProveedor
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:linea_opex_proveedor:create
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearLineaOpexProveedorRequest'
      responses:
        '201':
          description: Asignación registrada exitosamente con estado ACTIVO
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LineaOpexProveedorCreadoDTO'
        '400':
          description: Datos de entrada incompletos o inválidos
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto, la asignación cuádrupla ya existe en el sistema
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

  /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/combo-sublineas:
    get:
      tags:
        - Presupuesto OPEX Proveedor
      summary: Carga en cascada de sub-líneas OPEX autorizadas por Empresa Colaboradora
      operationId: listarSublineasPorProveedor
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:linea_opex_proveedor:read
      parameters:
        - name: idProveedor
          in: query
          required: true
          schema: { type: integer, example: 42 }
      responses:
        '200':
          description: Lista de sub-líneas disponibles para el proveedor
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/SublineaComboDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:linea_opex_proveedor:create: Alta unitaria de líneas OPEX proveedor
            mas_despliegue:presupuesto:linea_opex_proveedor:read: Consulta de catálogos y líneas

  schemas:
    CrearLineaOpexProveedorRequest:
      type: object
      required: [idPromotor, idLineaopexOrigen, idProveedor, lineaopexProveedor]
      properties:
        idPromotor: { type: integer, example: 1 }
        idLineaopexOrigen: { type: integer, example: 5 }
        idProveedor: { type: integer, example: 12 }
        lineaopexProveedor: { type: string, maxLength: 100, example: COB-FTTH-01 }

    LineaOpexProveedorCreadoDTO:
      type: object
      properties:
        idLineaopexProveedor: { type: integer, format: int64, example: 105 }
        idPromotor: { type: integer, example: 1 }
        idLineaopexOrigen: { type: integer, example: 5 }
        idProveedor: { type: integer, example: 12 }
        lineaopexProveedor: { type: string, example: COB-FTTH-01 }
        estado: { type: integer, example: 1 }
        fechaRegistro: { type: string, format: date-time }
        usuarioRegistro: { type: string, example: CALVARADO }

    SublineaComboDTO:
      type: object
      properties:
        codigo: { type: string, example: COB-FTTH-01 }
        descripcion: { type: string, example: COB-FTTH-01 (Instalaciones Planta Interna) }

    ProblemDetail:
      type: object
      properties:
        type: { type: string, format: uri }
        title: { type: string }
        status: { type: integer }
        detail: { type: string }
        codigoError: { type: string, example: MSG-MAS-PRV-009 }
```

---

## 4. Implementación del Dominio Spring Boot 3 (Java 21)

### Record DTOs de Entrada y Salida
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import java.time.Instant;

public record CrearLineaOpexProveedorRequest(
    @NotNull(message = "MSG-MAS-PRV-010: Debe seleccionar un Promotor.")
    Integer idPromotor,

    @NotNull(message = "MSG-MAS-PRV-011: Debe seleccionar una Línea OPEX de Origen.")
    Integer idLineaopexOrigen,

    @NotNull(message = "MSG-MAS-PRV-012: Debe seleccionar un Proveedor (Empresa Colaboradora).")
    Integer idProveedor,

    @NotBlank(message = "MSG-MAS-PRV-013: Debe seleccionar una Línea OPEX de Proveedor.")
    @Size(max = 100, message = "La descripción de la línea no puede exceder 100 caracteres")
    String lineaopexProveedor
) {}

public record LineaOpexProveedorCreadoDTO(
    Long idLineaopexProveedor,
    Integer idPromotor,
    Integer idLineaopexOrigen,
    Integer idProveedor,
    String lineaopexProveedor,
    Integer estado,
    Instant fechaRegistro,
    String usuarioRegistro
) {}

public record SublineaComboDTO(
    String codigo,
    String descripcion
) {}
```

### Repositorio Spring Data JPA
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.LineaOpexProveedorEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface LineaOpexProveedorCommandRepository extends JpaRepository<LineaOpexProveedorEntity, Long> {

    @Query("""
        SELECT COUNT(l) > 0 FROM LineaOpexProveedorEntity l
        WHERE l.idPromotor = :idPromotor
          AND l.idLineaopexOrigen = :idOrigen
          AND l.idProveedor = :idProveedor
          AND UPPER(l.lineaopexProveedor) = UPPER(:lineaProv)
        """)
    boolean existeCuadrupla(
            @Param("idPromotor") Integer idPromotor,
            @Param("idOrigen") Integer idOrigen,
            @Param("idProveedor") Integer idProveedor,
            @Param("lineaProv") String lineaProv);
}
```

### Servicio de Negocio Transaccional
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.LineaOpexProveedorEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.CrearLineaOpexProveedorRequest;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.LineaOpexProveedorCreadoDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.exception.EntidadDuplicadaException;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.LineaOpexProveedorCommandRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class LineaOpexProveedorCommandService {

    private final LineaOpexProveedorCommandRepository repository;

    @Transactional
    public LineaOpexProveedorCreadoDTO registrarAsignacion(CrearLineaOpexProveedorRequest req, String usuarioAuditoria) {
        log.info("Iniciando registro de asignación OPEX: promotor={}, origen={}, proveedor={}, linea={}, usuario={}",
                req.idPromotor(), req.idLineaopexOrigen(), req.idProveedor(), req.lineaopexProveedor(), usuarioAuditoria);

        boolean yaExiste = repository.existeCuadrupla(
                req.idPromotor(), 
                req.idLineaopexOrigen(), 
                req.idProveedor(), 
                req.lineaopexProveedor().trim());

        if (yaExiste) {
            throw new EntidadDuplicadaException("MSG-MAS-PRV-009", 
                "La asignación ingresada ya existe para este proveedor y línea.");
        }

        LineaOpexProveedorEntity entity = LineaOpexProveedorEntity.builder()
                .idPromotor(req.idPromotor())
                .idLineaopexOrigen(req.idLineaopexOrigen())
                .idProveedor(req.idProveedor())
                .lineaopexProveedor(req.lineaopexProveedor().trim().toUpperCase())
                .estado(1) // 1: ACTIVO
                .usuarioRegistro(usuarioAuditoria)
                .build();

        LineaOpexProveedorEntity persistido = repository.save(entity);

        return new LineaOpexProveedorCreadoDTO(
                persistido.getIdLineaopexProveedor(),
                persistido.getIdPromotor(),
                persistido.getIdLineaopexOrigen(),
                persistido.getIdProveedor(),
                persistido.getLineaopexProveedor(),
                persistido.getEstado(),
                persistido.getFechaRegistro(),
                persistido.getUsuarioRegistro()
        );
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.*;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.LineaOpexProveedorCommandService;
import io.micrometer.core.annotation.Timed;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor")
@RequiredArgsConstructor
public class LineaOpexProveedorCommandController {

    private final LineaOpexProveedorCommandService commandService;

    @PostMapping
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:create')")
    @Timed(value = "presupuesto_linea_opex_prov_create_duration")
    public ResponseEntity<LineaOpexProveedorCreadoDTO> registrarAsignacion(
            @Valid @RequestBody CrearLineaOpexProveedorRequest request,
            @AuthenticationPrincipal Jwt jwt) {

        String usuario = jwt.getClaimAsString("username") != null 
                ? jwt.getClaimAsString("username") : "ANONYMOUS_USER";

        LineaOpexProveedorCreadoDTO respuesta = commandService.registrarAsignacion(request, usuario);
        return ResponseEntity.status(HttpStatus.CREATED).body(respuesta);
    }

    @GetMapping("/combo-sublineas")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:read')")
    public ResponseEntity<List<SublineaComboDTO>> listarSublineasPorProveedor(
            @RequestParam Integer idProveedor) {

        // Retorna las sublíneas autorizadas para la contrata
        return ResponseEntity.ok(List.of(
                new SublineaComboDTO("COB-FTTH-01", "COB-FTTH-01 (Instalaciones Planta Interna)"),
                new SublineaComboDTO("COB-AVE-04", "COB-AVE-04 (Averías y Emergencias)"),
                new SublineaComboDTO("COB-OBRA-08", "COB-OBRA-08 (Obras Civiles)")
        ));
    }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant SPA as Angular 18+ (mdlAddLineaOpexProv)
    participant GW as AWS ALB / Gateway (TLS 1.3)
    participant CTRL as LineaOpexProveedorCommandController
    participant SVC as LineaOpexProveedorCommandService
    participant BD as Aurora PostgreSQL 16 (Primary)

    Operador->>SPA: Abre modal y selecciona Promotor, Origen y Proveedor
    SPA->>GW: GET /linea-opex-proveedor/combo-sublineas?idProveedor=12
    GW-->>SPA: Retorna array de sublíneas autorizadas
    SPA-->>Operador: Habilita cboModalLineaProv y selecciona sublínea
    Operador->>SPA: Presiona "Guardar Asignación" y confirma diálogo
    
    SPA->>GW: POST /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor<br>{idPromotor, idOrigen, idProveedor, lineaProv} (Bearer JWT)
    GW->>GW: Valida token y scope linea_opex_proveedor:create
    GW->>CTRL: Enruta petición autenticada
    CTRL->>SVC: registrarAsignacion(request, usuario)
    SVC->>BD: SELECT COUNT(*) FROM lineaopex_proveedor WHERE id_promotor=... AND lineaopex_proveedor=...
    BD-->>SVC: 0 coincidencias (No duplicado)
    SVC->>BD: INSERT INTO presupuesto.lineaopex_proveedor (...) VALUES (...)
    BD-->>SVC: Entidad persistida con ID 105 y estado 1 (ACTIVO)
    SVC-->>CTRL: LineaOpexProveedorCreadoDTO
    CTRL-->>GW: HTTP 201 Created
    GW-->>SPA: HTTP 201 Created
    SPA-->>Operador: Cierra modal, emite toast MSG-MAS-SUC-081 y refresca grilla HU-MAS-080
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:create`.
- **Claims Evaluados (ABAC):**
  - `custom:segmento == "MAS_DESPLIEGUE"`
  - `custom:tipo_financiamiento == "OPEX"`
- **Matriz de Roles:**
  - `ROLE_ANALISTA_GETEC`: Alta y parametrización de líneas.
  - `ROLE_SUPERVISOR_FINANZAS`: Aprobación y alta ejecutiva.
  - `ROLE_ADMINISTRADOR`: Acceso integral.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_linea_opex_prov_create_duration` (Histograma SLA p95 < 250ms).
- **Contador:** `presupuesto_linea_opex_prov_create_total` etiquetado por `resultado` (`SUCCESS`, `DUPLICATE_ERROR`, `SERVER_ERROR`).
- **Log Estructurado JSON:**
```json
{
  "@timestamp": "2024-10-24T18:45:00.123Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "7a8b9c0d-1e2f-3a4b-5c6d-7e8f9a0b1c2d",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.LineaOpexProveedorCommandService",
  "message": "Asignación OPEX Proveedor registrada exitosamente",
  "idLineaopexProveedor": 105,
  "idProveedor": 12,
  "lineaopexProveedor": "COB-FTTH-01",
  "usuario": "CALVARADO"
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class LineaOpexProveedorCommandControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:create")
    void dadaAsignacionValida_cuandoRegistrar_entoncesRetorna201Created() throws Exception {
        String payload = """
            {
              "idPromotor": 1,
              "idLineaopexOrigen": 5,
              "idProveedor": 12,
              "lineaopexProveedor": "COB-FTTH-01"
            }
            """;

        mockMvc.perform(post("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.estado").value(1))
                .andExpect(jsonPath("$.lineaopexProveedor").value("COB-FTTH-01"));
    }

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:create")
    void dadaAsignacionIncompleta_cuandoRegistrar_entoncesRetorna400BadRequest() throws Exception {
        String payload = """
            {
              "idPromotor": 1,
              "idProveedor": 12
            }
            """;

        mockMvc.perform(post("/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload))
                .andExpect(status().isBadRequest());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando la cuádrupla ya se encuentra registrada en la base de datos:

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/asignacion-duplicada",
  "title": "Asignación Cuádrupla Duplicada",
  "status": 409,
  "detail": "La asignación ingresada ya existe para este proveedor y línea.",
  "instance": "/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor",
  "codigoError": "MSG-MAS-PRV-009",
  "timestamp": "2024-10-24T18:50:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Script de validación de índices y restricciones sobre `lineaopex_proveedor`.
2. **Backend ECS:** Despliegue rolling update con healthcheck activo.
3. **Frontend Rollout:** Despliegue de modal reactivo con soporte de carga en cascada en Angular 18+.
4. **Verificación Smoke:** Ejecución de prueba de inserción unitaria y comprobación de rechazo por duplicidad en ambiente Staging.

