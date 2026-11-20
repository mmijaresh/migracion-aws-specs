---
id: "HU-MAS-070-tecnica"
code: "HU-MAS-070"
title: "Especificación Técnica (SDD): Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad"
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
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Signals)"
  database: "AWS Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
---

# HU-MAS-070: Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad

> **Documento:** Especificación Técnica de Diseño de Software (SDD)  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084)  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`)  

---

## 1. Alcance General y Arquitectura de la Solución

### 1.1 Propósito Técnico
Implementar el endpoint RESTful y los componentes de servicio transaccionales para el alta unitaria de una nueva Línea OPEX base en `ms-obras-mas-despliegue`, garantizando la validación atómica de unicidad sobre la tupla `(UPPER(TRIM(descripcion)), fase_anual)` y la persistencia de auditoría inmutable.

```text
[ Angular 18+ Client ]
         |
         | POST /lineas-opex (Bearer JWT)
         v
[ AWS ALB / API Gateway ]
         |
         v
[ ms-obras-mas-despliegue:8084 ]
    ├── SecurityFilter (OAuth2 Resource Server / Scope Validator)
    ├── LineaOpexMutationController
    ├── LineaOpexMutationService (@Transactional)
    └── LineaOpexRepository (Spring Data JPA / PostgreSQL Aurora)
```

### 1.2 Estrategia de Validación de Unicidad y Concurrencia
1. **Normalización Previa:** En capa de servicio, la descripción recibida se normaliza mediante `descripcion.trim().toUpperCase()` para eliminar variaciones accidentales de mayúsculas o espacios múltiples intermedios.
2. **Validación de Negocio en Base de Datos:** Comprobación rápida vía `lineaOpexRepository.existsByDescripcionIgnoreCaseAndFaseAnual(normalizedDesc, faseAnual)`.
3. **Respaldo a Nivel de Motor (PostgreSQL Constraint):** Para proteger contra inserciones simultáneas concurrentes, la tabla cuenta con la restricción `CONSTRAINT uk_lineaopex_desc_fase UNIQUE (descripcion, fase_anual)`. Las excepciones de colisión `DataIntegrityViolationException` se interceptan y mapean a código HTTP 409 Conflict (`MSG-MAS-LIN-004`).

---

## 2. Seguridad, Perfilamiento e Infraestructura

### 2.1 Perfilamiento y Control de Acceso (OAuth2 / RBAC / ABAC)
* **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Obligatorio:** `mas_despliegue:presupuesto:linea_opex:create`.
* **Claims ABAC Evaluados:**
  ```json
  {
    "custom:segmento": "MAS_DESPLIEGUE",
    "custom:tipo_financiamiento": "OPEX"
  }
  ```
* **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex:create') and " +
                "hasAnyRole('ROLE_ANALISTA_GETEC', 'ROLE_SUPERVISOR_FINANZAS', 'ROLE_ADMINISTRADOR')")
  ```

### 2.2 Endpoints de Salud y Monitoreo (Spring Boot Actuator)
* `/actuator/health`: Indicadores de estado del microservicio y conectividad hacia Aurora PostgreSQL.
* `/actuator/metrics/presupuesto.linea_opex.create.duration`: Métrica tipo Timer para registrar la latencia de inserción y validación.

---

## 3. Matriz de Endpoints y Contratos OpenAPI 3.0

### 3.1 Endpoint Expuesto

| Método | Ruta del Endpoint | Resumen Operativo | Códigos HTTP |
| :---: | :--- | :--- | :---: |
| `POST` | `/api/v1/mas-despliegue/presupuesto/lineas-opex` | Registra una nueva Línea OPEX base con validación de no duplicidad. | 201, 400, 401, 403, 409 |

### 3.2 Especificación OpenAPI 3.0 (Fragmento YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Mutación de Líneas OPEX Base
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/presupuesto/lineas-opex:
    post:
      summary: Registrar una nueva Línea OPEX Base
      operationId: crearLineaOpex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearLineaOpexRequestDto'
      responses:
        '201':
          description: Línea OPEX creada exitosamente
          headers:
            Location:
              schema:
                type: string
                example: '/api/v1/mas-despliegue/presupuesto/lineas-opex/15'
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LineaOpexResponseDto'
        '400':
          description: Datos de entrada inválidos (longitud o formato)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'
        '409':
          description: Colisión por duplicidad de denominación y fase anual (RN-MAS-022)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'
```

---

## 4. Payloads JSON y Estructuras DTO (Java 21 Records)

### 4.1 Definición de DTOs Inmutables

```java
// Request DTO para Crear Línea OPEX
public record CrearLineaOpexRequestDto(
    @NotBlank(message = "MSG-MAS-ERR-070: La descripción de la Línea OPEX es obligatoria")
    @Size(min = 3, max = 100, message = "MSG-MAS-ERR-070: La descripción debe tener entre 3 y 100 caracteres")
    @Pattern(regexp = "^[A-Za-z0-9ÁÉÍÓÚáéíóúÑñ\\s\\-]+$", message = "La descripción contiene caracteres no permitidos")
    String descripcion,

    @NotNull(message = "La fase anual operativa es obligatoria")
    @Min(value = 2020, message = "La fase anual debe ser mayor o igual a 2020")
    @Max(value = 2035, message = "La fase anual no puede superar el año 2035")
    Integer faseAnual
) {}

// Response DTO de Línea Creada
public record LineaOpexResponseDto(
    Long id,
    String descripcion,
    Integer faseAnual,
    Integer estado,
    String idUsuarioRegistro,
    Instant fechaRegistro
) {}
```

### 4.2 Ejemplo de Payload JSON: Petición y Respuestas

**Request Body (`POST /api/v1/mas-despliegue/presupuesto/lineas-opex`):**
```json
{
  "descripcion": "SOPORTE Y ADECUACIONES ELECTRICAS",
  "faseAnual": 2026
}
```

**Respuesta Exitosa (`201 Created`):**
```json
{
  "id": 15,
  "descripcion": "SOPORTE Y ADECUACIONES ELECTRICAS",
  "faseAnual": 2026,
  "estado": 1,
  "idUsuarioRegistro": "calvarado",
  "fechaRegistro": "2026-11-11T17:40:00Z"
}
```

**Respuesta de Error por Duplicidad (`409 Conflict` - RFC 7807):**
```json
{
  "type": "https://telecom.pe/errors/business-rule-violation",
  "title": "Conflicto de Unicidad en Catálogo de Presupuesto",
  "status": 409,
  "detail": "La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada.",
  "instance": "/api/v1/mas-despliegue/presupuesto/lineas-opex",
  "errorCode": "MSG-MAS-LIN-004",
  "timestamp": "2026-11-11T17:40:05Z"
}
```

---

## 5. Servicios de Dominio y Lógica Transaccional

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class LineaOpexMutationService {

    private final LineaOpexRepository lineaOpexRepository;

    @Transactional(rollbackFor = Exception.class)
    public LineaOpexResponseDto crearLineaOpex(CrearLineaOpexRequestDto request, String username) {
        // 1. Normalización de la denominación (Trim + UpperCase)
        String descNormalizada = request.descripcion().trim().replaceAll("\\s+", " ").toUpperCase();
        Integer fase = request.faseAnual();

        log.info("Iniciando registro de Línea OPEX: '{}' para la fase: {} por usuario: {}", 
                 descNormalizada, fase, username);

        // 2. Validación de no duplicidad previa (RN-MAS-022)
        if (lineaOpexRepository.existsByDescripcionIgnoreCaseAndFaseAnual(descNormalizada, fase)) {
            log.warn("Intento de registro duplicado de Línea OPEX: '{}' en fase: {}", descNormalizada, fase);
            throw new DuplicatedEntityException(
                "MSG-MAS-LIN-004",
                "La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada."
            );
        }

        // 3. Construcción y persistencia de la entidad
        LineaOpex nuevaLinea = LineaOpex.builder()
                .descripcion(descNormalizada)
                .faseAnual(fase)
                .estado(1) // 1: ACTIVO (RN-GLO-001)
                .idUsuarioRegistro(username)
                .fechaRegistro(Instant.now())
                .build();

        try {
            LineaOpex guardada = lineaOpexRepository.save(nuevaLinea);
            log.info("Línea OPEX registrada con éxito. ID: {}", guardada.getId());

            return new LineaOpexResponseDto(
                guardada.getId(),
                guardada.getDescripcion(),
                guardada.getFaseAnual(),
                guardada.getEstado(),
                guardada.getIdUsuarioRegistro(),
                guardada.getFechaRegistro()
            );
        } catch (DataIntegrityViolationException ex) {
            log.error("Violación de restricción única en BD para la línea: {}", descNormalizada, ex);
            throw new DuplicatedEntityException(
                "MSG-MAS-LIN-004",
                "La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada."
            );
        }
    }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Estructura de tabla para Líneas OPEX Base
CREATE TABLE IF NOT EXISTS mas_despliegue.lineaopex (
    id BIGSERIAL PRIMARY KEY,
    descripcion VARCHAR(100) NOT NULL,
    fase_anual INTEGER NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_modifica VARCHAR(50),
    fecha_modifica TIMESTAMPTZ,
    CONSTRAINT uk_lineaopex_desc_fase UNIQUE (descripcion, fase_anual)
);

-- Índice funcional insensible a mayúsculas para optimizar validación de unicidad
CREATE UNIQUE INDEX IF NOT EXISTS uidx_lineaopex_upper_desc_fase 
ON mas_despliegue.lineaopex (UPPER(descripcion), fase_anual);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor Finanzas
    participant UI as Angular 18+ (mdlAddLineaOpex)
    participant GW as AWS API Gateway / Reverse Proxy
    participant CTRL as LineaOpexMutationController
    participant SVC as LineaOpexMutationService
    participant DB as Aurora PostgreSQL (mas_despliegue.lineaopex)

    Operador->>UI: 1. Ingresa descripción y fase en modal y pulsa "Guardar"
    UI->>UI: 2. Despliega confirmación MSG-MAS-CNF-070
    Operador->>UI: 3. Acepta confirmación
    UI->>GW: 4. POST /api/v1/mas-despliegue/presupuesto/lineas-opex (JSON)
    GW->>CTRL: 5. Valida JWT y scope linea_opex:create
    CTRL->>SVC: 6. crearLineaOpex(request, username)
    SVC->>SVC: 7. Normalizar descripción: UPPER(TRIM(desc))
    SVC->>DB: 8. SELECT count(*) FROM lineaopex WHERE UPPER(desc) = ? AND fase = ?
    alt Línea Ya Existe (Colisión)
        DB-->>SVC: 9. Conteo > 0
        SVC-->>CTRL: 10. Throw DuplicatedEntityException(MSG-MAS-LIN-004)
        CTRL-->>GW: 11. HTTP 409 Conflict (RFC 7807 ProblemDetails)
        GW-->>UI: 12. Despliega alerta lblErrorDuplicidad en modal
    else Línea Única (Conforme)
        DB-->>SVC: 13. Conteo = 0
        SVC->>DB: 14. INSERT INTO lineaopex (desc, fase, estado=1, usuario, fecha)
        DB-->>SVC: 15. Confirmación inserción (ID generado)
        SVC-->>CTRL: 16. LineaOpexResponseDto
        CTRL-->>GW: 17. HTTP 201 Created (Header Location)
        GW-->>UI: 18. Notificación Toast MSG-MAS-SUC-070 y cierre modal
        UI->>UI: 19. Refresca grilla de Líneas OPEX (HU-MAS-069)
    end
```

---

## 8. Sincronización y Eventos Asíncronos (Apache Kafka)

* **Tópico:** `telecom.masdespliegue.presupuesto.eventos.v1`
* **Evento Publicado:** `com.telecom.masdespliegue.presupuesto.linea_opex_creada`
* **Estructura del Payload Kafka:**
  ```json
  {
    "evento": "LINEA_OPEX_CREADA",
    "idLineaOpex": 15,
    "descripcion": "SOPORTE Y ADECUACIONES ELECTRICAS",
    "faseAnual": 2026,
    "usuario": "calvarado",
    "timestamp": "2026-11-11T17:40:00Z"
  }
  ```

---

## 9. Consideraciones de Rendimiento, Seguridad y Directivas CoE

1. **Gobierno API y Errores Estandarizados:** Respuestas de error estructuradas conforme a RFC 7807 (`ProblemDetails`) con códigos `MSG-MAS-LIN-004` y trazabilidad contextual.
2. **Protección Concurrente:** Doble barrera de seguridad mediante validación previa en servicio y restricción de índice único (`uidx_lineaopex_upper_desc_fase`) en base de datos.
3. **Observabilidad:** Métrica de tiempo de ejecución `presupuesto.linea_opex.create.duration` con etiquetas de estado HTTP (`status=201`, `status=409`).

---

## 10. Quality Gates Técnicos y Criterios DoD

* **Cobertura de Pruebas Unitarias:** Cobertura de código $\ge 85\%$ en capas Controller y Service mediante JUnit 5 y Mockito.
* **Pruebas de Integración:** Test de colisión concurrente con PostgreSQL Testcontainers validando captura de `DataIntegrityViolationException`.
* **SonarQube Quality Gate:** Cero vulnerabilidades de seguridad (*Security Hotspots: 0*) y cero *code smells* críticos.

