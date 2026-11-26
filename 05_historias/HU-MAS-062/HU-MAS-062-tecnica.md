# Especificación Técnica: HU-MAS-062 - Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-062
- **Título Técnico:** Implementación de Endpoint REST para Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Enlaces de Subproyecto)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0 / Swagger.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS / JSON.
- **Endpoint Principal:** `POST /presupuesto/subproyectos-lineas`
- **Operación Legacy Equivalente:** `/ajaxSaveOpexLineaSubproyecto` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El frontend (Angular 17+) captura los valores de los selectores mandatorios en el modal `mdlAsignarSubproyectoLinea`, valida localmente y envía una petición HTTP `POST` con payload JSON firmado por el token Bearer JWT. El microservicio valida el scope OAuth2, verifica la existencia y tipificación de los elementos (subproyecto OPEX vía `RN-MAS-010`), valida la no existencia previa de la combinación (`RN-MAS-022`) y ejecuta la persistencia transaccional con auditoría (`RN-GLO-001`). En caso de conflicto de duplicidad, intercepta la violación y retorna un código HTTP 409 Conflict normalizado bajo RFC 7807 (Problem Details).

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 17+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Selecciona Subproyecto, Línea OPEX y Combinatoria en modal
    User->>FE: Clic en "Guardar Asignación"
    FE->>FE: Valida completitud de campos en cliente

    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas (Bearer JWT, JSON)
    AGW->>AGW: Inspecciona token y valida scope 'mas_despliegue:presupuesto:subproyecto_linea:create'
    AGW->>MS: Enruta petición con headers de usuario propagados

    MS->>MS: Valida @Valid DTO AsignacionSubproyectoLineaRequest

    MS->>DB: SELECT count(1) FROM subproyecto WHERE id_subproyecto = :id AND tipo_gasto = 'OPEX' AND estado = 1
    DB-->>MS: Retorna 1 (Subproyecto OPEX válido)

    MS->>DB: SELECT count(1) FROM subproyecto_lineaopex_combinatoria WHERE id_subproyecto = :sub AND id_linea_opex_fase = :lin AND id_combinatoria = :comb AND estado = 1
    DB-->>MS: Retorna 0 (No existe duplicado)

    alt Si ya existe relación activa (RN-MAS-022)
        MS-->>FE: HTTP 409 Conflict (RFC 7807: MSG-MAS-CFS-002)
        FE-->>User: Despliega alerta de conflicto en el modal
    else Si no existe relación (Camino Válido)
        MS->>DB: INSERT INTO subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria, estado, fecha_registro, id_usuario_registro) VALUES (...)
        DB-->>MS: Retorna registro generado con id_asignacion
        MS-->>AGW: HTTP 201 Created (AsignacionSubproyectoLineaResponse)
        AGW-->>FE: HTTP 201 Created
        FE->>FE: Cierra modal y refresca grilla HU-MAS-061
        FE-->>User: Muestra notificación de éxito MSG-MAS-SUC-062
    end
```

---

## 3. Contrato de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Presupuesto OPEX - Asignación de Subproyectos
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Operación unitaria para vincular subproyectos OPEX a líneas operativas y combinatorias contables.
paths:
  /presupuesto/subproyectos-lineas:
    post:
      summary: Asignar unitariamente un Subproyecto a una Línea OPEX Fase y Combinatoria Contable
      operationId: crearAsignacionSubproyectoLinea
      tags:
        - Presupuesto OPEX
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:subproyecto_linea:create
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AsignacionSubproyectoLineaRequest'
      responses:
        '201':
          description: Asignación creada exitosamente en el sistema.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AsignacionSubproyectoLineaResponse'
        '400':
          description: Petición inválida o parámetros requeridos faltantes.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto de duplicidad - La combinación ya existe activa (RN-MAS-022).
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '500':
          description: Error interno del servidor al procesar la asignación.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    AsignacionSubproyectoLineaRequest:
      type: object
      required:
        - idSubProyecto
        - idLineaOpexFase
        - idCombinatoria
      properties:
        idSubProyecto:
          type: integer
          format: int64
          example: 101
          description: Identificador único del subproyecto OPEX a asociar.
        idLineaOpexFase:
          type: integer
          format: int64
          example: 201
          description: Identificador de la Línea OPEX Fase presupuestal activa.
        idCombinatoria:
          type: integer
          format: int64
          example: 301
          description: Identificador de la Combinatoria Contable oficial aprobada.

    AsignacionSubproyectoLineaResponse:
      type: object
      properties:
        idAsignacion:
          type: integer
          format: int64
          example: 4501
        idSubProyecto:
          type: integer
          format: int64
          example: 101
        idLineaOpexFase:
          type: integer
          format: int64
          example: 201
        idCombinatoria:
          type: integer
          format: int64
          example: 301
        estado:
          type: integer
          example: 1
          description: Estado del registro (1 = Activo).
        fechaRegistro:
          type: string
          format: date-time
          example: '2026-11-11T17:30:00Z'
        idUsuarioRegistro:
          type: string
          example: 'calvarado'
        mensaje:
          type: string
          example: 'La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente.'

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
          example: 'https://api.telefónica.com/errors/conflict'
        title:
          type: string
          example: 'Conflict'
        status:
          type: integer
          example: 409
        detail:
          type: string
          example: 'El subproyecto ya se encuentra asociado a esta línea y combinatoria contable (RN-MAS-022).'
        instance:
          type: string
          example: '/api/v1/presupuesto/subproyectos-lineas'
        timestamp:
          type: string
          format: date-time
          example: '2026-11-11T17:30:05Z'
```

---

## 4. Modelos de Dominio y Persistencia (DDL y JPA)

### 4.1 Script DDL Aurora PostgreSQL (Migración Flyway `V1.32__create_subproyecto_lineaopex_combinatoria.sql`)
```sql
-- Creación de la tabla de enlaces Subproyecto - Línea OPEX - Combinatoria
CREATE TABLE IF NOT EXISTS subproyecto_lineaopex_combinatoria (
    id_asignacion BIGSERIAL PRIMARY KEY,
    id_subproyecto BIGINT NOT NULL,
    id_linea_opex_fase BIGINT NOT NULL,
    id_combinatoria BIGINT NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1 CHECK (estado IN (0, 1)),
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_modificacion TIMESTAMPTZ,
    id_usuario_modificacion VARCHAR(50),

    CONSTRAINT fk_subproj_linea_subproyecto FOREIGN KEY (id_subproyecto)
        REFERENCES subproyecto (id_subproyecto) ON DELETE RESTRICT,
    CONSTRAINT fk_subproj_linea_fase FOREIGN KEY (id_linea_opex_fase)
        REFERENCES linea_opex_fase (id_linea_opex_fase) ON DELETE RESTRICT,
    CONSTRAINT fk_subproj_linea_combinatoria FOREIGN KEY (id_combinatoria)
        REFERENCES combinatoria_contable_opex (id_combinatoria) ON DELETE RESTRICT
);

-- Índice único compuesto para asegurar la regla de unicidad RN-MAS-022
CREATE UNIQUE INDEX IF NOT EXISTS uq_subproyecto_linea_comb_activo
    ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria)
    WHERE estado = 1;

-- Índices de consulta para optimizar búsquedas por subproyecto y combinatoria
CREATE INDEX IF NOT EXISTS idx_subproj_linea_subproyecto 
    ON subproyecto_lineaopex_combinatoria (id_subproyecto);

CREATE INDEX IF NOT EXISTS idx_subproj_linea_combinatoria 
    ON subproyecto_lineaopex_combinatoria (id_combinatoria);

COMMENT ON TABLE subproyecto_lineaopex_combinatoria IS 'Vinculación de Subproyectos OPEX a Líneas de Presupuesto Operativo y Combinatorias Contables';
COMMENT ON COLUMN subproyecto_lineaopex_combinatoria.estado IS 'Estado lógico: 1 = Activo, 0 = Inactivo';
```

### 4.2 Entidad JPA Java 21
```java
package com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity;

import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import java.time.Instant;

@Entity
@Table(name = "subproyecto_lineaopex_combinatoria")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class SubproyectoLineaOpexCombinatoriaEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_asignacion")
    private Long idAsignacion;

    @Column(name = "id_subproyecto", nullable = false)
    private Long idSubProyecto;

    @Column(name = "id_linea_opex_fase", nullable = false)
    private Long idLineaOpexFase;

    @Column(name = "id_combinatoria", nullable = false)
    private Long idCombinatoria;

    @Column(name = "estado", nullable = false)
    @Builder.Default
    private Integer estado = 1;

    @CreationTimestamp
    @Column(name = "fecha_registro", nullable = false, updatable = false)
    private Instant fechaRegistro;

    @Column(name = "id_usuario_registro", nullable = false, length = 50, updatable = false)
    private String idUsuarioRegistro;

    @UpdateTimestamp
    @Column(name = "fecha_modificacion")
    private Instant fechaModificacion;

    @Column(name = "id_usuario_modificacion", length = 50)
    private String idUsuarioModificacion;
}
```

---

## 5. Lógica de Aplicación y Servicios (Spring Boot 3 / Java 21)

### 5.1 DTOs en Java 21 Records
```java
package com.telefonica.masdespliegue.presupuesto.application.dto;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import java.time.Instant;

public final class AsignacionSubproyectoLineaDto {

    public record AsignacionSubproyectoLineaRequest(
        @NotNull(message = "El identificador del subproyecto es obligatorio")
        @Positive(message = "El id de subproyecto debe ser mayor a cero")
        Long idSubProyecto,

        @NotNull(message = "El identificador de la Línea OPEX Fase es obligatorio")
        @Positive(message = "El id de línea opex debe ser mayor a cero")
        Long idLineaOpexFase,

        @NotNull(message = "El identificador de la Combinatoria Contable es obligatorio")
        @Positive(message = "El id de combinatoria debe ser mayor a cero")
        Long idCombinatoria
    ) {}

    public record AsignacionSubproyectoLineaResponse(
        Long idAsignacion,
        Long idSubProyecto,
        Long idLineaOpexFase,
        Long idCombinatoria,
        Integer estado,
        Instant fechaRegistro,
        String idUsuarioRegistro,
        String mensaje
    ) {}
}
```

### 5.2 Capa de Servicio e Implementación de Reglas
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.common.exception.BusinessConflictException;
import com.telefonica.masdespliegue.common.exception.EntityNotFoundException;
import com.telefonica.masdespliegue.presupuesto.application.dto.AsignacionSubproyectoLineaDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.AsignacionSubproyectoLineaService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.SubproyectoLineaOpexCombinatoriaEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.SubproyectoLineaOpexCombinatoriaRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class AsignacionSubproyectoLineaServiceImpl implements AsignacionSubproyectoLineaService {

    private final SubproyectoLineaOpexCombinatoriaRepository repository;
    private final SubproyectoValidationPort subproyectoValidationPort;

    @Override
    @Transactional
    public AsignacionSubproyectoLineaResponse registrarAsignacion(
            AsignacionSubproyectoLineaRequest request, 
            String idUsuarioSesion) {

        log.info("Iniciando registro de asignación subproyecto: {}, línea: {}, combinatoria: {} por usuario: {}",
                request.idSubProyecto(), request.idLineaOpexFase(), request.idCombinatoria(), idUsuarioSesion());

        // 1. Validar que el subproyecto exista y sea de naturaleza OPEX (RN-MAS-010)
        boolean esOpexValido = subproyectoValidationPort.esSubproyectoOpexActivo(request.idSubProyecto());
        if (!esOpexValido) {
            log.warn("El subproyecto {} no existe o no corresponde a clasificación OPEX", request.idSubProyecto());
            throw new EntityNotFoundException("El subproyecto seleccionado no existe o no es de clasificación OPEX (RN-MAS-010).");
        }

        // 2. Validar regla de unicidad (RN-MAS-022)
        boolean existeDuplicado = repository.existsByIdSubProyectoAndIdLineaOpexFaseAndIdCombinatoriaAndEstado(
                request.idSubProyecto(), 
                request.idLineaOpexFase(), 
                request.idCombinatoria(), 
                1
        );

        if (existeDuplicado) {
            log.warn("Conflicto de duplicidad detectado: Subproyecto {}, Línea {}, Combinatoria {}",
                    request.idSubProyecto(), request.idLineaOpexFase(), request.idCombinatoria());
            throw new BusinessConflictException("El subproyecto ya se encuentra asociado a esta línea y combinatoria contable (RN-MAS-022).");
        }

        // 3. Persistir nueva entidad con auditoría obligatoria (RN-GLO-001)
        SubproyectoLineaOpexCombinatoriaEntity entity = SubproyectoLineaOpexCombinatoriaEntity.builder()
                .idSubProyecto(request.idSubProyecto())
                .idLineaOpexFase(request.idLineaOpexFase())
                .idCombinatoria(request.idCombinatoria())
                .estado(1)
                .idUsuarioRegistro(idUsuarioSesion)
                .build();

        SubproyectoLineaOpexCombinatoriaEntity guardado = repository.save(entity);
        log.info("Asignación registrada con id_asignacion: {}", guardado.getIdAsignacion());

        return new AsignacionSubproyectoLineaResponse(
                guardado.getIdAsignacion(),
                guardado.getIdSubProyecto(),
                guardado.getIdLineaOpexFase(),
                guardado.getIdCombinatoria(),
                guardado.getEstado(),
                guardado.getFechaRegistro(),
                guardado.getIdUsuarioRegistro(),
                "La asignación del Subproyecto a la Línea OPEX y Combinatoria Contable se registró exitosamente."
        );
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Mecanismo:** Validación de tokens JWT en API Gateway y autorización de método en Spring Security.
- **Anotación en Controlador:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:create')")
  ```
- **Contexto de Auditoría:** El `idUsuarioRegistro` se extrae automáticamente del claim `preferred_username` o `sub` inyectado en el `SecurityContextHolder`.

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:**
  - Uso de sustantivos en plural para recursos REST (`/presupuesto/subproyectos-lineas`).
  - Retorno HTTP 201 Created con cabecera `Location` opcional y payload descriptivo.
  - Formato de error estandarizado bajo RFC 7807 (`ProblemDetail`).
- **CoE Observabilidad:**
  - Emisión de métricas Micrometer: `counter("presupuesto.subproyecto_linea.creaciones", "resultado", "exito")` y `"duplicado"`.
  - Trazabilidad distribuida con AWS X-Ray y OpenTelemetry (`traceId` y `spanId` en logs JSON estructurados).
- **CoE Seguridad & DevSecOps:**
  - Sanitización y validación estricta de parámetros `@Positive` y `@NotNull` para evitar inyecciones o desbordamientos.
  - No exposición de llaves técnicas o errores de base de datos en las respuestas públicas.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Validación de llamada exitosa al repositorio y mapeo a DTO.
   - Verificación de lanzamiento de `BusinessConflictException` cuando `existsByIdSubProyectoAndIdLineaOpexFaseAndIdCombinatoriaAndEstado` retorna `true`.
   - Verificación de rechazo con `EntityNotFoundException` para subproyectos CAPEX o inexistentes.
2. **Pruebas de Integración (Testcontainers + MockMvc):**
   - Ejecución contra contenedor Docker de PostgreSQL para validar el índice único `uq_subproyecto_linea_comb_activo`.
   - Simulación de dos llamadas concurrentes con la misma tripleta para verificar la integridad ACID a nivel de base de datos.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Endpoint REST** | `POST /presupuesto/subproyectos-lineas` | Entrada transaccional invocada desde el modal `mdlAsignarSubproyectoLinea`. |
| **Controlador** | `AsignacionSubproyectoLineaController` | Exposición OpenAPI, validación de DTOs y control de scopes RBAC (`RN-GLO-002`). |
| **Servicio** | `AsignacionSubproyectoLineaServiceImpl` | Orquestación de validaciones de negocio (`RN-MAS-010`, `RN-MAS-022`) y persistencia. |
| **Repositorio** | `SubproyectoLineaOpexCombinatoriaRepository` | Consultas Spring Data JPA y métodos `existsBy...`. |
| **Tabla DB** | `subproyecto_lineaopex_combinatoria` | Tabla física en Aurora PostgreSQL con índice único condicional. |
| **Excepción 409** | `BusinessConflictException` | Interceptor global (`@ControllerAdvice`) que retorna RFC 7807 con `MSG-MAS-CFS-002`. |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia de Despliegue:** Despliegue continuo Canary / Rolling Update mediante pipeline GitLab CI/CD en clúster Amazon ECS Fargate.
- **Migración de Datos:** Script Flyway `V1.32__create_subproyecto_lineaopex_combinatoria.sql` ejecutado durante el startup del microservicio.
- **Estrategia de Rollback:** En caso de falla crítica en producción, se revierte la imagen del contenedor a la versión estable previa; el script DDL es retrocompatible y no altera tablas existentes.

