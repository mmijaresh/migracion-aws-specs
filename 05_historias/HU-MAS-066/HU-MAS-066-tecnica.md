# Especificación Técnica: HU-MAS-066 - Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-066
- **Título Técnico:** Implementación de Endpoints REST (POST/PUT) para Creación y Ajuste de Techo Presupuestal OPEX con Validación Financiera
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Techos Presupuestales)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0 / Swagger.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS / JSON.
- **Endpoints Principales:**
  - `POST /presupuesto/lineas-fases`: Asignación unitaria de nuevo techo presupuestal.
  - `PUT /presupuesto/lineas-fases/{idLineaOpexFase}`: Ajuste o ampliación de techo presupuestal existente.
- **Operación Legacy Equivalente:** `/ajaxSaveOpexLinea` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El frontend (Angular 18+) envía una petición HTTP `POST` (creación) o `PUT` (ajuste) hacia el microservicio con el payload JSON y token Bearer JWT. El API Gateway valida el scope `mas_despliegue:presupuesto:linea_fase:write`.

En el caso de ajuste (`PUT`):
1. El servicio recupera la entidad `lineaopex_fase` y valida su estado activo.
2. Suma el `monto_real` liquidado y el `monto_proyectado` comprometido.
3. Evalúa la regla de integridad financiera `RN-MAS-022`:
   $$\text{presupuestoBase} \ge \text{montoReal} + \text{montoProyectado}$$
4. Si el monto propuesto es menor, se lanza `FinancialValidationException` mapeada a HTTP 422 Unprocessable Entity con payload RFC 7807 (`MSG-MAS-ERR-066`).
5. Si es válido, actualiza el techo y persiste la auditoría inmutable (`RN-GLO-001`), retornando HTTP 200 OK estructurado.

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Ingresa nuevo monto en modal y pulsa "Guardar"
    FE->>AGW: PUT /api/v1/presupuesto/lineas-fases/201 (Payload JSON, Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:write'
    AGW->>MS: Enruta petición con usuario propagado

    MS->>DB: SELECT * FROM lineaopex_fase WHERE id_linea_opex_fase = 201 AND estado = 1
    DB-->>MS: Retorna registro actual (Real: 450k, Proy: 200k)

    MS->>MS: Evalúa RN-MAS-022: ¿Monto >= 650,000.00?

    alt Si el monto propuesto es menor a lo comprometido
        MS-->>FE: HTTP 422 Unprocessable Entity (MSG-MAS-ERR-066)
        FE-->>User: Muestra alerta en modal resaltando monto mínimo
    else Monto válido
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = :monto, fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE id_linea_opex_fase = 201
        DB-->>MS: Confirmación de actualización
        MS-->>AGW: HTTP 200 OK (GestionPresupuestoResponse)
        AGW-->>FE: HTTP 200 OK
        FE->>FE: Cierra modal, emite MSG-MAS-SUC-066 y recarga grilla
        FE-->>User: Notificación Toast de éxito
    end
```

---

## 3. Contratos de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Techos Presupuestales OPEX por Fase
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Endpoints para alta y ajuste de presupuestos anuales de gasto corriente.
paths:
  /presupuesto/lineas-fases:
    post:
      summary: Asignar un nuevo techo presupuestal a una Línea OPEX y Fase
      operationId: crearTechoPresupuestal
      tags:
        - Presupuesto OPEX - Techos
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:linea_fase:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearTechoPresupuestalRequest'
      responses:
        '201':
          description: Techo presupuestal creado exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GestionPresupuestoResponse'
        '400':
          description: Parámetros inválidos.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto - Ya existe un techo asignado para esta línea y fase.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

  /presupuesto/lineas-fases/{idLineaOpexFase}:
    put:
      summary: Ajustar el techo presupuestal de una Línea OPEX y Fase existente
      operationId: ajustarTechoPresupuestal
      tags:
        - Presupuesto OPEX - Techos
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:linea_fase:write
      parameters:
        - name: idLineaOpexFase
          in: path
          required: true
          schema:
            type: integer
            format: int64
            example: 201
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AjustarTechoPresupuestalRequest'
      responses:
        '200':
          description: Techo presupuestal actualizado exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GestionPresupuestoResponse'
        '404':
          description: Línea OPEX Fase no encontrada.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '422':
          description: Error financiero - Monto propuesto inferior a lo comprometido (RN-MAS-022).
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
    CrearTechoPresupuestalRequest:
      type: object
      required:
        - idLineaOpex
        - idFase
        - presupuestoBase
      properties:
        idLineaOpex:
          type: integer
          format: int64
          example: 10
        idFase:
          type: integer
          format: int64
          example: 2026
        presupuestoBase:
          type: number
          format: double
          minimum: 0.01
          example: 1500000.00

    AjustarTechoPresupuestalRequest:
      type: object
      required:
        - nuevoPresupuestoBase
      properties:
        nuevoPresupuestoBase:
          type: number
          format: double
          minimum: 0.01
          example: 1200000.00

    GestionPresupuestoResponse:
      type: object
      properties:
        idLineaOpexFase:
          type: integer
          format: int64
          example: 201
        idLineaOpex:
          type: integer
          format: int64
          example: 10
        idFase:
          type: integer
          format: int64
          example: 2026
        presupuestoBase:
          type: number
          format: double
          example: 1200000.00
        montoReal:
          type: number
          format: double
          example: 450000.00
        montoProyectado:
          type: number
          format: double
          example: 200000.00
        montoDisponible:
          type: number
          format: double
          example: 550000.00
        fechaModificacion:
          type: string
          format: date-time
          example: '2026-11-11T18:10:00Z'
        idUsuarioModificacion:
          type: string
          example: 'calvarado'
        mensaje:
          type: string
          example: 'Presupuesto de Línea OPEX registrado/actualizado exitosamente.'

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
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        instance:
          type: string
```

---

## 4. Modelos de Dominio y Persistencia (DDL y JPA)

### 4.1 Entidad JPA y Optimistic Locking
Para evitar colisiones entre dos operadores ajustando techos simultáneamente, se implementa bloqueo optimista mediante `@Version`:

```java
package com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity;

import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.CreationTimestamp;
import org.hibernate.annotations.UpdateTimestamp;

import java.math.BigDecimal;
import java.time.Instant;

@Entity
@Table(name = "lineaopex_fase")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LineaOpexFaseEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_linea_opex_fase")
    private Long idLineaOpexFase;

    @Column(name = "id_linea_opex", nullable = false)
    private Long idLineaOpex;

    @Column(name = "id_fase", nullable = false)
    private Long idFase;

    @Column(name = "presupuesto_base", nullable = false, precision = 15, scale = 2)
    private BigDecimal presupuestoBase;

    @Column(name = "monto_real", nullable = false, precision = 15, scale = 2)
    @Builder.Default
    private BigDecimal montoReal = BigDecimal.ZERO;

    @Column(name = "monto_proyectado", nullable = false, precision = 15, scale = 2)
    @Builder.Default
    private BigDecimal montoProyectado = BigDecimal.ZERO;

    @Column(name = "estado", nullable = false)
    @Builder.Default
    private Integer estado = 1;

    @Version
    @Column(name = "version")
    private Long version;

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

import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.Instant;

public final class GestionPresupuestoDto {

    public record CrearTechoPresupuestalRequest(
        @NotNull(message = "idLineaOpex es requerido") Long idLineaOpex,
        @NotNull(message = "idFase es requerido") Long idFase,
        @NotNull(message = "presupuestoBase es requerido")
        @DecimalMin(value = "0.01", message = "El presupuesto debe ser mayor a cero")
        BigDecimal presupuestoBase
    ) {}

    public record AjustarTechoPresupuestalRequest(
        @NotNull(message = "nuevoPresupuestoBase es requerido")
        @DecimalMin(value = "0.01", message = "El nuevo presupuesto debe ser mayor a cero")
        BigDecimal nuevoPresupuestoBase
    ) {}

    public record GestionPresupuestoResponse(
        Long idLineaOpexFase,
        Long idLineaOpex,
        Long idFase,
        BigDecimal presupuestoBase,
        BigDecimal montoReal,
        BigDecimal montoProyectado,
        BigDecimal montoDisponible,
        Instant fechaModificacion,
        String idUsuarioModificacion,
        String mensaje
    ) {}
}
```

### 5.2 Capa de Servicio y Validación de Techo Mínimo Comprometido
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.common.exception.BusinessConflictException;
import com.telefonica.masdespliegue.common.exception.EntityNotFoundException;
import com.telefonica.masdespliegue.common.exception.FinancialValidationException;
import com.telefonica.masdespliegue.presupuesto.application.dto.GestionPresupuestoDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.GestionPresupuestoService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.LineaOpexFaseEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.LineaOpexFaseRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class GestionPresupuestoServiceImpl implements GestionPresupuestoService {

    private final LineaOpexFaseRepository repository;

    @Override
    @Transactional
    public GestionPresupuestoResponse crearTechoPresupuestal(CrearTechoPresupuestalRequest request, String idUsuarioSesion) {
        log.info("Creando techo presupuestal para Línea: {}, Fase: {}, Monto: {} por usuario: {}",
                request.idLineaOpex(), request.idFase(), request.presupuestoBase(), idUsuarioSesion);

        if (repository.existsByIdLineaOpexAndIdFaseAndEstado(request.idLineaOpex(), request.idFase(), 1)) {
            throw new BusinessConflictException("Ya existe un presupuesto activo configurado para esta Línea OPEX y Fase anual.");
        }

        LineaOpexFaseEntity entity = LineaOpexFaseEntity.builder()
                .idLineaOpex(request.idLineaOpex())
                .idFase(request.idFase())
                .presupuestoBase(request.presupuestoBase())
                .montoReal(BigDecimal.ZERO)
                .montoProyectado(BigDecimal.ZERO)
                .estado(1)
                .idUsuarioRegistro(idUsuarioSesion)
                .build();

        LineaOpexFaseEntity guardado = repository.save(entity);

        return mapearRespuesta(guardado, "Presupuesto de Línea OPEX registrado/actualizado exitosamente.");
    }

    @Override
    @Transactional
    public GestionPresupuestoResponse ajustarTechoPresupuestal(Long idLineaOpexFase, AjustarTechoPresupuestalRequest request, String idUsuarioSesion) {
        log.info("Ajustando techo para idLineaOpexFase: {}, Nuevo Monto: {} por usuario: {}",
                idLineaOpexFase, request.nuevoPresupuestoBase(), idUsuarioSesion);

        LineaOpexFaseEntity entity = repository.findById(idLineaOpexFase)
                .filter(e -> e.getEstado() == 1)
                .orElseThrow(() -> new EntityNotFoundException("La Línea OPEX Fase no existe o se encuentra inactiva."));

        // Regla RN-MAS-022: Techo mínimo comprometido
        BigDecimal totalComprometido = entity.getMontoReal().add(entity.getMontoProyectado());
        if (request.nuevoPresupuestoBase().compareTo(totalComprometido) < 0) {
            log.warn("Rechazando ajuste: nuevo monto {} es inferior al comprometido {}",
                    request.nuevoPresupuestoBase(), totalComprometido);
            throw new FinancialValidationException(String.format(
                    "El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido (S/ %,.2f).",
                    totalComprometido
            ));
        }

        entity.setPresupuestoBase(request.nuevoPresupuestoBase());
        entity.setIdUsuarioModificacion(idUsuarioSesion);

        LineaOpexFaseEntity actualizado = repository.save(entity);

        return mapearRespuesta(actualizado, "Presupuesto de Línea OPEX registrado/actualizado exitosamente.");
    }

    private GestionPresupuestoResponse mapearRespuesta(LineaOpexFaseEntity e, String mensaje) {
        BigDecimal disponible = e.getPresupuestoBase().subtract(e.getMontoReal().add(e.getMontoProyectado()));
        return new GestionPresupuestoResponse(
                e.getIdLineaOpexFase(),
                e.getIdLineaOpex(),
                e.getIdFase(),
                e.getPresupuestoBase(),
                e.getMontoReal(),
                e.getMontoProyectado(),
                disponible,
                e.getFechaModificacion() != null ? e.getFechaModificacion() : e.getFechaRegistro(),
                e.getIdUsuarioModificacion() != null ? e.getIdUsuarioModificacion() : e.getIdUsuarioRegistro(),
                mensaje
        );
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:write')")
  ```
- **Auditoría Transaccional:** Se captura inmutablemente el usuario del Security Context y se persiste en `id_usuario_registro` o `id_usuario_modificacion`.

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:**
  - `POST` para creación con retorno HTTP 201 Created.
  - `PUT` para actualización completa con retorno HTTP 200 OK.
  - Excepciones financieras canalizadas bajo RFC 7807 (`ProblemDetail`) con código HTTP 422 Unprocessable Entity.
- **CoE Concurrencia:** Bloqueo optimista `@Version` que previene condiciones de carrera o *lost updates*.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Validación de lanzamiento de `FinancialValidationException` cuando el monto propuesto es inferior a `montoReal + montoProyectado`.
   - Validación de éxito en ampliación y recálculo correcto de saldo disponible.
2. **Pruebas de Integración (MockMvc + Testcontainers PostgreSQL):**
   - Validación de unicidad de clave compuesta `(id_linea_opex, id_fase)` ante intentos de duplicidad.
   - Verificación de retornos HTTP 201 y 200 estructurados.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Controlador** | `GestionPresupuestoController` | Exposición POST/PUT y autorización RBAC (`RN-GLO-002`). |
| **Servicio** | `GestionPresupuestoServiceImpl` | Validación de techo mínimo comprometido (`RN-MAS-022`). |
| **Excepción** | `FinancialValidationException` | Mapeo HTTP 422 RFC 7807 (`MSG-MAS-ERR-066`). |
| **Entidad** | `LineaOpexFaseEntity` | Persistencia con `@Version` y auditoría (`RN-GLO-001`). |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia:** Despliegue continuo Canary / Rolling Update mediante pipeline GitLab CI/CD.
- **Rollback:** Reversión transparente a la versión anterior de la imagen Docker en Amazon ECR.

