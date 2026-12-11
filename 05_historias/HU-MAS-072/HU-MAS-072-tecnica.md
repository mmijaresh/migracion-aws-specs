# HU-MAS-072: Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente)
## Especificación Técnica de Software (SDD)

---

## 1. Resumen de Arquitectura y Stack Tecnológico

La presente especificación técnica define la implementación de la consola y servicios REST para la administración del catálogo de correspondencias entre Cuentas Contables y códigos de ID Producto para obras financiadas con gasto operativo (**OPEX**) en Más Despliegue.

```mermaid
flowchart LR
    A["Cliente SPA<br>(Angular 18+ Material / Signals)"] -->|HTTPS / REST| B["AWS API Gateway / ALB"]
    B -->|OAuth2 Bearer JWT| C["ms-obras-mas-despliegue<br>(Spring Boot 3.3.x / Java 21 LTS)"]
    C -->|JDBC HikariCP| D[("Amazon Aurora PostgreSQL<br>(Multi-AZ Serverless v2)")]
    C -->|OpenTelemetry / Micrometer| E["AWS CloudWatch / Prometheus"]
```

### 1.1 Ficha Técnica de Arquitectura Target
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Framework Backend:** Spring Boot 3.3.x / Java 21 LTS (Spring MVC, Spring Data JPA, Spring Security OAuth2 Resource Server, Bean Validation).
* **Framework Frontend:** Angular 18+ (Standalone Components, Angular Material Data Table, Reactive Forms, Signals Store).
* **Motor de Base de Datos:** PostgreSQL 16+ en Amazon Aurora Multi-AZ Serverless v2.
* **Control de Migraciones DDL:** Flyway / Liquibase.
* **Seguridad y Perfilamiento:** OAuth2 Resource Server con validación de tokens JWT emitidos por AWS Cognito / Keycloak, evaluando roles RBAC y scopes específicos.

---

## 2. Modelo de Datos Físico (PostgreSQL DDL / Aurora)

La información se persiste en el esquema `presupuesto` dentro de la tabla `cuenta_x_producto`, garantizando la integridad de datos mediante una restricción de unicidad (`UNIQUE`) sobre la columna `cuenta_contable`.

```sql
-- DDL de Migración Flyway: V1.72__create_cuenta_x_producto_table.sql
CREATE SCHEMA IF NOT EXISTS presupuesto;

CREATE TABLE IF NOT EXISTS presupuesto.cuenta_x_producto (
    id_cuenta_producto BIGSERIAL PRIMARY KEY,
    cuenta_contable VARCHAR(20) NOT NULL,
    id_producto VARCHAR(50) NOT NULL,
    descripcion_producto VARCHAR(255) NOT NULL,
    id_contrato_padre INTEGER DEFAULT 1 NOT NULL,
    estado VARCHAR(20) DEFAULT 'ACTIVO' NOT NULL,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    id_usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uk_cuenta_x_producto_cuenta UNIQUE (cuenta_contable),
    CONSTRAINT chk_cuenta_x_producto_estado CHECK (estado IN ('ACTIVO', 'INACTIVO'))
);

-- Índices de Rendimiento Operativo
CREATE INDEX IF NOT EXISTS idx_cuenta_x_producto_busqueda 
    ON presupuesto.cuenta_x_producto (cuenta_contable, id_producto);

CREATE INDEX IF NOT EXISTS idx_cuenta_x_producto_estado 
    ON presupuesto.cuenta_x_producto (estado);

COMMENT ON TABLE presupuesto.cuenta_x_producto IS 'Catálogo maestro de correspondencia entre Cuentas Contables y códigos de ID Producto OPEX';
COMMENT ON COLUMN presupuesto.cuenta_x_producto.cuenta_contable IS 'Código numérico de la cuenta contable de gasto operativo (clave única)';
COMMENT ON COLUMN presupuesto.cuenta_x_producto.id_producto IS 'Identificador homologado de producto operativo utilizado para cotizaciones';
COMMENT ON COLUMN presupuesto.cuenta_x_producto.id_contrato_padre IS 'Identificador del contrato marco operativo asociado (1 = Contrato SBE)';
```

---

## 3. Contratos de Interfaz REST (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Cuentas por Producto OPEX - Más Despliegue
  version: 1.0.0
  description: Endpoints REST para consulta paginada, registro unitario y modificación de asignaciones cuenta contable - ID producto OPEX.
paths:
  /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex:
    get:
      summary: Consulta paginada y filtrada del catálogo de Cuentas por Producto OPEX
      operationId: listarCuentasProductosOpex
      tags:
        - Mantenimiento Cuentas OPEX
      security:
        - BearerAuth: ["mas_despliegue:presupuesto:cuenta_producto_opex:read"]
      parameters:
        - name: cuentaContable
          in: query
          required: false
          schema:
            type: string
          description: Filtro por código de cuenta contable
        - name: idProducto
          in: query
          required: false
          schema:
            type: string
          description: Filtro por código alfanumérico de ID Producto
        - name: page
          in: query
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          schema:
            type: integer
            default: 20
        - name: sort
          in: query
          schema:
            type: string
            default: "cuentaContable,asc"
      responses:
        '200':
          description: Listado paginado de cuentas por producto obtenido exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginatedResponseCuentaProducto'
        '401':
          $ref: '#/components/responses/401Unauthorized'
        '403':
          $ref: '#/components/responses/403Forbidden'

    post:
      summary: Registro unitario de nueva vinculación Cuenta Contable - ID Producto OPEX
      operationId: registrarCuentaProductoOpex
      tags:
        - Mantenimiento Cuentas OPEX
      security:
        - BearerAuth: ["mas_despliegue:presupuesto:cuenta_producto_opex:write"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearCuentaProductoOpexRequest'
      responses:
        '201':
          description: Registro creado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CuentaProductoOpexResponse'
        '400':
          description: Error de validación en parámetros de entrada (MSG-MAS-ERR-072)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'
        '409':
          description: Conflicto - Cuenta Contable previamente registrada (MSG-MAS-PRD-005)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'

  /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex/{cuentaContable}:
    put:
      summary: Actualización de ID Producto y descripción operativa para una cuenta contable
      operationId: actualizarCuentaProductoOpex
      tags:
        - Mantenimiento Cuentas OPEX
      security:
        - BearerAuth: ["mas_despliegue:presupuesto:cuenta_producto_opex:write"]
      parameters:
        - name: cuentaContable
          in: path
          required: true
          schema:
            type: string
          description: Código inmutable de la Cuenta Contable a modificar
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActualizarCuentaProductoOpexRequest'
      responses:
        '200':
          description: Registro actualizado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CuentaProductoOpexResponse'
        '404':
          description: Cuenta Contable no encontrada en el catálogo
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'

components:
  schemas:
    CrearCuentaProductoOpexRequest:
      type: object
      required:
        - cuentaContable
        - idProducto
        - descripcionProducto
      properties:
        cuentaContable:
          type: string
          pattern: '^[0-9]{6,12}$'
          example: "63110199"
        idProducto:
          type: string
          minLength: 3
          maxLength: 50
          example: "OPEX_BANDA_ANCHA_SBE"
        descripcionProducto:
          type: string
          minLength: 3
          maxLength: 150
          example: "SERVICIO DE ENLACES DEDICADOS OPEX"
        idContratoPadre:
          type: integer
          default: 1
          example: 1

    ActualizarCuentaProductoOpexRequest:
      type: object
      required:
        - idProducto
        - descripcionProducto
      properties:
        idProducto:
          type: string
          minLength: 3
          maxLength: 50
          example: "OPEX_SBE_CORPORATIVO_V2"
        descripcionProducto:
          type: string
          minLength: 3
          maxLength: 150
          example: "MANTENIMIENTO RED SBE V2"
        estado:
          type: string
          enum: [ACTIVO, INACTIVO]
          example: "ACTIVO"

    CuentaProductoOpexResponse:
      type: object
      properties:
        idCuentaProducto:
          type: integer
          example: 15
        cuentaContable:
          type: string
          example: "63110199"
        idProducto:
          type: string
          example: "OPEX_BANDA_ANCHA_SBE"
        descripcionProducto:
          type: string
          example: "SERVICIO DE ENLACES DEDICADOS OPEX"
        idContratoPadre:
          type: integer
          example: 1
        estado:
          type: string
          example: "ACTIVO"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-11-11T16:00:00Z"
        idUsuarioRegistro:
          type: string
          example: "CALVARADO"

    PaginatedResponseCuentaProducto:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/CuentaProductoOpexResponse'
        totalElements:
          type: integer
          example: 45
        totalPages:
          type: integer
          example: 3
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 20

    ProblemDetails:
      type: object
      properties:
        type:
          type: string
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        instance:
          type: string
        code:
          type: string
          example: "MSG-MAS-PRD-005"
```

---

## 4. Lógica de Dominio y Validaciones de Negocio (Spring Boot 3 / Java 21)

### 4.1 Entidad de Dominio JPA
```java
package com.telefonica.masdespliegue.presupuesto.domain.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.OffsetDateTime;

@Entity
@Table(name = "cuenta_x_producto", schema = "presupuesto")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class CuentaProductoOpex {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_cuenta_producto")
    private Long idCuentaProducto;

    @Column(name = "cuenta_contable", nullable = false, unique = true, length = 20)
    private String cuentaContable;

    @Column(name = "id_producto", nullable = false, length = 50)
    private String idProducto;

    @Column(name = "descripcion_producto", nullable = false, length = 255)
    private String descripcionProducto;

    @Column(name = "id_contrato_padre", nullable = false)
    @Builder.Default
    private Integer idContratoPadre = 1;

    @Column(name = "estado", nullable = false, length = 20)
    @Builder.Default
    private String estado = "ACTIVO";

    @Column(name = "id_usuario_registro", nullable = false, length = 50)
    private String idUsuarioRegistro;

    @Column(name = "fecha_registro", nullable = false)
    private OffsetDateTime fechaRegistro;

    @Column(name = "id_usuario_modificacion", length = 50)
    private String idUsuarioModificacion;

    @Column(name = "fecha_modificacion")
    private OffsetDateTime fechaModificacion;
}
```

### 4.2 Repositorio Spring Data JPA
```java
package com.telefonica.masdespliegue.presupuesto.domain.repository;

import com.telefonica.masdespliegue.presupuesto.domain.entity.CuentaProductoOpex;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface CuentaProductoOpexRepository extends JpaRepository<CuentaProductoOpex, Long> {

    boolean existsByCuentaContable(String cuentaContable);

    Optional<CuentaProductoOpex> findByCuentaContable(String cuentaContable);

    @Query("""
        SELECT c FROM CuentaProductoOpex c
        WHERE (:cuentaContable IS NULL OR c.cuentaContable LIKE CONCAT('%', :cuentaContable, '%'))
          AND (:idProducto IS NULL OR UPPER(c.idProducto) LIKE CONCAT('%', UPPER(:idProducto), '%'))
    """)
    Page<CuentaProductoOpex> buscarConFiltros(
        @Param("cuentaContable") String cuentaContable,
        @Param("idProducto") String idProducto,
        Pageable pageable
    );
}
```

### 4.3 Servicio de Aplicación y Control de Reglas (`RN-MAS-022`)
```java
package com.telefonica.masdespliegue.presupuesto.application.service;

import com.telefonica.masdespliegue.presupuesto.domain.dto.ActualizarCuentaProductoOpexRequestDTO;
import com.telefonica.masdespliegue.presupuesto.domain.dto.CrearCuentaProductoOpexRequestDTO;
import com.telefonica.masdespliegue.presupuesto.domain.dto.CuentaProductoOpexResponseDTO;
import com.telefonica.masdespliegue.presupuesto.domain.entity.CuentaProductoOpex;
import com.telefonica.masdespliegue.presupuesto.domain.exception.CuentaContableDuplicadaException;
import com.telefonica.masdespliegue.presupuesto.domain.exception.RecursoNoEncontradoException;
import com.telefonica.masdespliegue.presupuesto.domain.mapper.CuentaProductoOpexMapper;
import com.telefonica.masdespliegue.presupuesto.domain.repository.CuentaProductoOpexRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;

@Service
@RequiredArgsConstructor
@Slf4j
public class CuentaProductoOpexService {

    private final CuentaProductoOpexRepository repository;
    private final CuentaProductoOpexMapper mapper;

    @Transactional(readOnly = true)
    public Page<CuentaProductoOpexResponseDTO> listarConFiltros(String cuentaContable, String idProducto, Pageable pageable) {
        return repository.buscarConFiltros(cuentaContable, idProducto, pageable)
                .map(mapper::toResponseDTO);
    }

    @Transactional
    public CuentaProductoOpexResponseDTO registrar(CrearCuentaProductoOpexRequestDTO dto, String usuarioAutenticado) {
        log.info("Validando unicidad de Cuenta Contable OPEX: {}", dto.cuentaContable());
        
        // RN-MAS-022: Validación de Unicidad
        if (repository.existsByCuentaContable(dto.cuentaContable())) {
            log.warn("Cuenta Contable {} duplicada en catálogo OPEX. Violación RN-MAS-022.", dto.cuentaContable());
            throw new CuentaContableDuplicadaException(
                "MSG-MAS-PRD-005",
                "La Cuenta Contable ingresada ya se encuentra asociada a un ID de Producto."
            );
        }

        CuentaProductoOpex entidad = mapper.toEntity(dto);
        entidad.setEstado("ACTIVO");
        entidad.setIdUsuarioRegistro(usuarioAutenticado);
        entidad.setFechaRegistro(OffsetDateTime.now());

        CuentaProductoOpex guardado = repository.save(entidad);
        log.info("Cuenta Contable OPEX {} vinculada con éxito al ID Producto {}", guardado.getCuentaContable(), guardado.getIdProducto());
        return mapper.toResponseDTO(guardado);
    }

    @Transactional
    public CuentaProductoOpexResponseDTO actualizar(String cuentaContable, ActualizarCuentaProductoOpexRequestDTO dto, String usuarioAutenticado) {
        CuentaProductoOpex entidad = repository.findByCuentaContable(cuentaContable)
                .orElseThrow(() -> new RecursoNoEncontradoException("Cuenta contable " + cuentaContable + " no encontrada."));

        entidad.setIdProducto(dto.idProducto().toUpperCase().trim());
        entidad.setDescripcionProducto(dto.descripcionProducto().trim());
        if (dto.estado() != null) {
            entidad.setEstado(dto.estado());
        }
        entidad.setIdUsuarioModificacion(usuarioAutenticado);
        entidad.setFechaModificacion(OffsetDateTime.now());

        return mapper.toResponseDTO(repository.save(entidad));
    }
}
```

---

## 5. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Consola Angular 18+ (SPA)
    participant Gateway as AWS API Gateway (OAuth2 Resource Server)
    participant Ctrl as CuentaProductoOpexController
    participant Svc as CuentaProductoOpexService
    participant Repo as CuentaProductoOpexRepository
    participant DB as PostgreSQL Aurora Serverless v2

    Operador->>UI: 1. Abre modal de alta, ingresa cuenta="63110199", producto="OPEX_BANDA_ANCHA"
    Operador->>UI: 2. Clic en "Guardar" (btnGuardarProductoOpex)
    UI->>UI: 3. Validación de formato reactiva (6 a 12 dígitos)
    UI->>Gateway: 4. POST /api/v1/mas-despliegue/presupuesto/cuentas-productos-opex + JWT
    Gateway->>Gateway: 5. Valida claims y scope write
    Gateway->>Ctrl: 6. Enruta Request Body + Header X-User-Id
    Ctrl->>Svc: 7. registrar(requestDTO, userId)
    Svc->>Repo: 8. existsByCuentaContable("63110199")
    Repo->>DB: 9. SELECT COUNT(1) FROM presupuesto.cuenta_x_producto WHERE cuenta_contable = '63110199'
    DB-->>Repo: 10. Retorna 0 (No existe)
    Svc->>Repo: 11. save(entidad)
    Repo->>DB: 12. INSERT INTO presupuesto.cuenta_x_producto VALUES (...)
    DB-->>Repo: 13. Confirmación de inserción (Commit)
    Repo-->>Svc: 14. Entidad persistida
    Svc-->>Ctrl: 15. CuentaProductoOpexResponseDTO
    Ctrl-->>Gateway: 16. HTTP 201 Created
    Gateway-->>UI: 17. HTTP 201 Created + Payload
    UI->>UI: 18. Cierra modal y emite toast verde MSG-MAS-SUC-072
    UI->>Gateway: 19. GET /cuentas-productos-opex (Refresca grilla)
    Gateway-->>UI: 20. Dataset actualizado
    UI->>Operador: 21. Grilla actualizada con nueva fila
```

---

## 6. Seguridad, Autenticación y Autorización

### 6.1 Configuración Spring Security 6 / OAuth2 Resource Server
```java
@Configuration
@EnableWebSecurity
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(AbstractHttpConfigurer::disable)
            .sessionManagement(session -> session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/presupuesto/cuentas-productos-opex/**")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:cuenta_producto_opex:read")
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/presupuesto/cuentas-productos-opex/**")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:cuenta_producto_opex:write")
                .requestMatchers(HttpMethod.PUT, "/api/v1/mas-despliegue/presupuesto/cuentas-productos-opex/**")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:cuenta_producto_opex:write")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 7. Observabilidad, Logging y Métricas

* **Métricas Micrometer:**
  * `http_server_requests_seconds`: Latencia de endpoints REST (`uri=/cuentas-productos-opex`).
  * `presupuesto_cuentas_opex_total`: Contador acumulativo de cuentas creadas con tags `resultado="EXITO|DUPLICADO"`.
* **Logging Estructurado (Logback JSON / CloudWatch Logs):**
  * Toda traza contiene `traceId`, `spanId`, `usuario` y `operacion`.
  * Logs en nivel `WARN` para rechazos de duplicidad (`RN-MAS-022`) con `MSG-MAS-PRD-005`.

---

## 8. Estrategia de Pruebas Automatizadas

| Nivel de Prueba | Alcance y Herramientas | Aseveraciones Clave |
| :--- | :--- | :--- |
| **Unitarias** | JUnit 5 + Mockito en `CuentaProductoOpexServiceTest` | Validación de llamada a `existsByCuentaContable` y lanzamiento de `CuentaContableDuplicadaException`. |
| **Integración REST** | `@SpringBootTest` + `MockMvc` + Testcontainers PostgreSQL | Validación de endpoint POST retornando `409 Conflict` cuando la cuenta contable ya existe en la base. |
| **E2E Frontend** | Cypress / Playwright | Validación de flujo completo de apertura de modal, llenado de formulario, guardado y refresco de grilla. |

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

```java
@RestControllerAdvice
@Slf4j
public class GlobalExceptionHandler {

    @ExceptionHandler(CuentaContableDuplicadaException.class)
    public ResponseEntity<ProblemDetail> handleDuplicidad(CuentaContableDuplicadaException ex, HttpServletRequest request) {
        log.warn("Excepción de negocio: {}", ex.getMessage());
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, ex.getMessage());
        problem.setTitle("Cuenta Contable Duplicada");
        problem.setProperty("code", ex.getCodigo());
        problem.setInstance(URI.create(request.getRequestURI()));
        return ResponseEntity.status(HttpStatus.CONFLICT).body(problem);
    }
}
```

---

## 10. Plan de Despliegue y Consideraciones de Transición

1. **Pipeline CI/CD:** GitLab CI / GitHub Actions con compresión Docker multi-etapa hacia Amazon ECR y despliegue sobre Amazon EKS.
2. **Estrategia de Rollout:** Despliegue progresivo *Canary / Rolling Update* con verificación de Readiness y Liveness probes en `/actuator/health`.
3. **Plan de Reversión (Rollback):** Inmutabilidad del script Flyway. Los registros en `cuenta_x_producto` no alteran tablas históricas de liquidación.

