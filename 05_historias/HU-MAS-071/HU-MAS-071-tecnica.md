---
id: "HU-MAS-071-tecnica"
code: "HU-MAS-071"
title: "Especificación Técnica (SDD): Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
target_stack:
  backend: "Spring Boot 3.3+ / Java 21 LTS / Spring Data JPA"
  frontend: "Angular 18+ (Signals / MatTable / MatDialog)"
  database: "AWS Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
---

# HU-MAS-071: Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)

> **Documento:** Especificación Técnica de Diseño de Software (SDD)  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084)  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` (`02_contexto/flujos/mas_despliegue/administrativo/mant_id_producto.md`)  

---

## 1. Alcance General y Arquitectura de la Solución

### 1.1 Propósito Técnico
Implementar la capa de endpoints RESTful, validaciones de dominio y servicios de persistencia transaccional para la consulta paginada, alta interactiva, edición funcional y conmutación de estado de Identificadores de Producto de inversión (**CAPEX**) en `ms-obras-mas-despliegue`.

```text
[ Angular 18+ Client ]
         |
         | GET / POST / PUT / PATCH /productos-capex (Bearer JWT)
         v
[ AWS ALB / API Gateway ]
         |
         v
[ ms-obras-mas-despliegue:8084 ]
    ├── SecurityFilter (OAuth2 Resource Server / Scopes Evaluator)
    ├── ProductoCapexController
    ├── ProductoCapexService (@Transactional)
    └── ProductoCapexRepository (Spring Data JPA / PostgreSQL Aurora)
```

### 1.2 Estrategia de Persistencia e Integridad de Clave
1. **Unicidad de Clave Primaria Natural:** El campo `id_producto` (numérico entero positivo) es clave candidata estricta en la tabla `mas_despliegue.config_id_producto_capex`.
2. **Protección en Edición:** Durante peticiones `PUT`, el `id_producto` se recibe como variable de ruta (`@PathVariable`) y se prohíbe su alteración en la entidad, actualizando exclusivamente los atributos mutables (`descripcion`, `estado`, `id_usuario_modifica`, `fecha_modifica`).
3. **Manejo de Concurrencia y Errores:** Se capturan violaciones de restricción única (`DataIntegrityViolationException`) mapeándolas hacia código HTTP 409 Conflict con cuerpo RFC 7807 `ProblemDetails` y código de error oficial `MSG-MAS-PRD-004`.

---

## 2. Seguridad, Perfilamiento e Infraestructura

### 2.1 Perfilamiento y Control de Acceso (OAuth2 / RBAC / ABAC)
* **Roles Autorizados:**
  * Lectura: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
  * Escritura: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scopes OAuth2 Obligatorios:**
  * Consulta: `mas_despliegue:presupuesto:id_producto_capex:read`.
  * Mutación (Alta/Edición): `mas_despliegue:presupuesto:id_producto_capex:write`.
* **Claims ABAC Evaluados:**
  ```json
  {
    "custom:segmento": "MAS_DESPLIEGUE",
    "custom:tipo_financiamiento": "CAPEX"
  }
  ```
* **Anotaciones de Seguridad en Controlador:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:id_producto_capex:read')")
  // En métodos POST / PUT / PATCH:
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:id_producto_capex:write') and " +
                "hasAnyRole('ROLE_ANALISTA_GETEC', 'ROLE_SUPERVISOR_FINANZAS', 'ROLE_ADMINISTRADOR')")
  ```

### 2.2 Endpoints de Salud y Métricas
* `/actuator/health`: Estado del pool HikariCP y persistencia Aurora PostgreSQL.
* `/actuator/metrics/presupuesto.producto_capex.duration`: Métrica Timer que monitorea la latencia por tipo de operación (`operation=create|update|list`).

---

## 3. Matriz de Endpoints y Contratos OpenAPI 3.0

### 3.1 Endpoints Expuestos

| Método | Ruta del Endpoint | Resumen Operativo | Códigos HTTP |
| :---: | :--- | :--- | :---: |
| `GET` | `/api/v1/mas-despliegue/presupuesto/productos-capex` | Consulta paginada y filtrada de productos CAPEX. | 200, 401, 403 |
| `POST` | `/api/v1/mas-despliegue/presupuesto/productos-capex` | Registra un nuevo ID de Producto CAPEX con validación de unicidad. | 201, 400, 401, 403, 409 |
| `PUT` | `/api/v1/mas-despliegue/presupuesto/productos-capex/{idProducto}` | Actualiza la descripción y estado de un producto CAPEX existente. | 200, 400, 403, 404 |
| `PATCH`| `/api/v1/mas-despliegue/presupuesto/productos-capex/{idProducto}/estado` | Conmuta rápidamente el estado Activo/Inactivo. | 200, 400, 403, 404 |

### 3.2 Especificación OpenAPI 3.0 (Fragmento YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Identificadores de Producto CAPEX
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/presupuesto/productos-capex:
    get:
      summary: Consultar catálogo de IDs de Producto CAPEX
      operationId: listarProductosCapex
      parameters:
        - name: idProducto
          in: query
          required: false
          schema:
            type: integer
            format: int64
        - name: estado
          in: query
          required: false
          schema:
            type: integer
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
          description: Página de productos CAPEX obtenida satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageProductoCapexResponseDto'

    post:
      summary: Registrar nuevo ID de Producto CAPEX
      operationId: crearProductoCapex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearProductoCapexRequestDto'
      responses:
        '201':
          description: Producto CAPEX creado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductoCapexResponseDto'
        '400':
          description: Formato inválido o datos incompletos (MSG-MAS-ERR-071)
        '409':
          description: Código de producto ya registrado (MSG-MAS-PRD-004)

  /api/v1/mas-despliegue/presupuesto/productos-capex/{idProducto}:
    put:
      summary: Actualizar descripción y estado de producto CAPEX
      operationId: actualizarProductoCapex
      parameters:
        - name: idProducto
          in: path
          required: true
          schema:
            type: integer
            format: int64
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActualizarProductoCapexRequestDto'
      responses:
        '200':
          description: Producto CAPEX actualizado exitosamente
        '404':
          description: Producto no encontrado
```

---

## 4. Payloads JSON y Estructuras DTO (Java 21 Records)

### 4.1 Definición de DTOs Inmutables

```java
// Request para Creación
public record CrearProductoCapexRequestDto(
    @NotNull(message = "MSG-MAS-ERR-071: El ID de Producto es obligatorio")
    @Positive(message = "MSG-MAS-ERR-071: El ID de Producto debe ser un número entero positivo")
    Long idProducto,

    @NotBlank(message = "MSG-MAS-ERR-071: La descripción es obligatoria")
    @Size(min = 3, max = 150, message = "MSG-MAS-ERR-071: La descripción debe contener entre 3 y 150 caracteres")
    String descripcion,

    @NotNull(message = "El estado operativo es obligatorio")
    @Min(0) @Max(1)
    Integer estado
) {}

// Request para Actualización
public record ActualizarProductoCapexRequestDto(
    @NotBlank(message = "La descripción no puede estar vacía")
    @Size(min = 3, max = 150, message = "La descripción debe contener entre 3 y 150 caracteres")
    String descripcion,

    @NotNull(message = "El estado operativo es obligatorio")
    @Min(0) @Max(1)
    Integer estado
) {}

// Response DTO
public record ProductoCapexResponseDto(
    Long id,
    Long idProducto,
    String descripcion,
    Integer estado,
    String idUsuarioRegistro,
    Instant fechaRegistro,
    String idUsuarioModifica,
    Instant fechaModifica
) {}
```

### 4.2 Ejemplo de Payload JSON: Petición y Respuestas

**Request Body (`POST /api/v1/mas-despliegue/presupuesto/productos-capex`):**
```json
{
  "idProducto": 5000045099,
  "descripcion": "EQUIPAMIENTO ACCESO BANDA ANCHA",
  "estado": 1
}
```

**Respuesta Exitosa (`201 Created`):**
```json
{
  "id": 18,
  "idProducto": 5000045099,
  "descripcion": "EQUIPAMIENTO ACCESO BANDA ANCHA",
  "estado": 1,
  "idUsuarioRegistro": "calvarado",
  "fechaRegistro": "2026-11-11T17:45:00Z",
  "idUsuarioModifica": null,
  "fechaModifica": null
}
```

---

## 5. Servicios de Dominio y Lógica Transaccional

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ProductoCapexService {

    private final ProductoCapexRepository productoCapexRepository;

    @Transactional(readOnly = true)
    public Page<ProductoCapexResponseDto> listarProductos(Long idProducto, Integer estado, Pageable pageable) {
        return productoCapexRepository.findByFiltros(idProducto, estado, pageable)
                .map(this::mapToDto);
    }

    @Transactional(rollbackFor = Exception.class)
    public ProductoCapexResponseDto crearProducto(CrearProductoCapexRequestDto request, String username) {
        log.info("Creando nuevo ID Producto CAPEX: {} por usuario: {}", request.idProducto(), username);

        if (productoCapexRepository.existsByIdProducto(request.idProducto())) {
            throw new DuplicatedEntityException("MSG-MAS-PRD-004", "El Id Producto ingresado ya se encuentra registrado.");
        }

        ConfigIdProductoCapex entidad = ConfigIdProductoCapex.builder()
                .idProducto(request.idProducto())
                .descripcion(request.descripcion().trim().toUpperCase())
                .estado(request.estado())
                .idUsuarioRegistro(username)
                .fechaRegistro(Instant.now())
                .build();

        ConfigIdProductoCapex guardado = productoCapexRepository.save(entidad);
        return mapToDto(guardado);
    }

    @Transactional(rollbackFor = Exception.class)
    public ProductoCapexResponseDto actualizarProducto(Long idProducto, ActualizarProductoCapexRequestDto request, String username) {
        log.info("Actualizando ID Producto CAPEX: {} por usuario: {}", idProducto, username);

        ConfigIdProductoCapex entidad = productoCapexRepository.findByIdProducto(idProducto)
                .orElseThrow(() -> new EntityNotFoundException("Producto CAPEX no encontrado con ID: " + idProducto));

        entidad.setDescripcion(request.descripcion().trim().toUpperCase());
        entidad.setEstado(request.estado());
        entidad.setIdUsuarioModifica(username);
        entidad.setFechaModifica(Instant.now());

        ConfigIdProductoCapex actualizado = productoCapexRepository.save(entidad);
        return mapToDto(actualizado);
    }

    private ProductoCapexResponseDto mapToDto(ConfigIdProductoCapex entity) {
        return new ProductoCapexResponseDto(
            entity.getId(),
            entity.getIdProducto(),
            entity.getDescripcion(),
            entity.getEstado(),
            entity.getIdUsuarioRegistro(),
            entity.getFechaRegistro(),
            entity.getIdUsuarioModifica(),
            entity.getFechaModifica()
        );
    }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Tabla principal de Identificadores de Producto CAPEX
CREATE TABLE IF NOT EXISTS mas_despliegue.config_id_producto_capex (
    id BIGSERIAL PRIMARY KEY,
    id_producto BIGINT NOT NULL,
    descripcion VARCHAR(150) NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_modifica VARCHAR(50),
    fecha_modifica TIMESTAMPTZ,
    CONSTRAINT uk_config_id_producto_capex UNIQUE (id_producto)
);

-- Índices B-Tree
CREATE INDEX IF NOT EXISTS idx_config_id_producto_capex_estado ON mas_despliegue.config_id_producto_capex (estado);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor Finanzas
    participant UI as Angular 18+ Client (mdlProductoCapex)
    participant GW as AWS API Gateway / Reverse Proxy
    participant CTRL as ProductoCapexController
    participant SVC as ProductoCapexService
    participant DB as Aurora PostgreSQL (config_id_producto_capex)

    Note over Operador,UI: Alta de ID Producto CAPEX
    Operador->>UI: 1. Ingresa idProducto, descripción y pulsa "Guardar"
    UI->>UI: 2. Modal confirmación MSG-MAS-CNF-071
    Operador->>UI: 3. Confirma guardado
    UI->>GW: 4. POST /api/v1/mas-despliegue/presupuesto/productos-capex (JSON)
    GW->>CTRL: 5. Valida JWT y scope id_producto_capex:write
    CTRL->>SVC: 6. crearProducto(request, username)
    SVC->>DB: 7. SELECT count(*) FROM config_id_producto_capex WHERE id_producto = ?
    alt Código Duplicado
        DB-->>SVC: 8. Conteo > 0
        SVC-->>CTRL: 9. Throw DuplicatedEntityException(MSG-MAS-PRD-004)
        CTRL-->>GW: 10. HTTP 409 Conflict
        GW-->>UI: 11. Despliega alerta en modal
    else Código Único
        DB-->>SVC: 12. Conteo = 0
        SVC->>DB: 13. INSERT INTO config_id_producto_capex VALUES (...)
        DB-->>SVC: 14. Confirmación
        SVC-->>CTRL: 15. ProductoCapexResponseDto
        CTRL-->>GW: 16. HTTP 201 Created
        GW-->>UI: 17. Toast MSG-MAS-SUC-071 y recarga grilla
    end
```

---

## 8. Sincronización y Eventos Asíncronos (Apache Kafka)

* **Tópico:** `telecom.masdespliegue.presupuesto.eventos.v1`
* **Evento Publicado:** `com.telecom.masdespliegue.presupuesto.producto_capex_creado`
* **Payload JSON Kafka:**
  ```json
  {
    "evento": "PRODUCTO_CAPEX_CREADO",
    "idProducto": 5000045099,
    "descripcion": "EQUIPAMIENTO ACCESO BANDA ANCHA",
    "estado": 1,
    "usuario": "calvarado",
    "timestamp": "2026-11-11T17:45:00Z"
  }
  ```

---

## 9. Consideraciones de Rendimiento, Seguridad y Directivas CoE

1. **Gobierno API y Tratamiento de Errores:** Errores formalizados con RFC 7807 (`ProblemDetails`) y códigos `MSG-MAS-PRD-004`.
2. **Protección Contra Sobrescrituras:** El identificador numérico de producto es inmutable tras su creación, permitiendo únicamente mutar descripción y estado.
3. **Observabilidad:** Métrica `presupuesto.producto_capex.duration` para registrar latencias de lectura y escritura.

---

## 10. Quality Gates Técnicos y Criterios DoD

* **Cobertura de Pruebas Unitarias:** Cobertura de código $\ge 85\%$ en Controller y Service con JUnit 5 y Mockito.
* **Pruebas de Integración:** Testcontainers validando creación, edición y captura de conflicto 409.
* **SonarQube Quality Gate:** Cero vulnerabilidades críticas en SonarQube (*Security Hotspots: 0*).

