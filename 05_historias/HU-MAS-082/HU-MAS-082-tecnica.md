# Especificación Técnica (SDD): HU-MAS-082

## Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-082`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `presupuesto`
* **Esquema de Base de Datos:** `presupuesto`
* **Tabla Principal:** `presupuesto.lineaopex_proveedor`
* **Runtime Backend:** Java 21 LTS (Oracle OpenJDK) con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Reactive Forms, Angular Material Dialog)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `getMantLineaOpexProveedor`
  * Permiso DB Legacy: `344` (Módulo 319)
  * Acción Legacy: `/updateLineaOpexProveedor`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:presupuesto:linea_opex_proveedor:write`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Angular 18 (mdlEditLineaOpexProv)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (JWT / Scope)
    participant Ctrl as LineaOpexProveedorController
    participant Svc as LineaOpexProveedorService
    participant Repo as LineaOpexProveedorRepository
    participant DB as Aurora PostgreSQL (presupuesto)
    participant Downstream as Módulo OCs / Presupuesto

    %% Flujo 1: Obtención de detalle inicial
    Note over Operador, DB: 1. Consulta y Precarga de Datos de Asignación Existente
    Operador->>UI: Click en 'Editar' en fila ID 145 (HU-MAS-080)
    UI->>GW: GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/145
    GW->>Auth: Valida Bearer JWT + Scope :read o :write
    Auth->>Ctrl: getById(145)
    Ctrl->>Svc: findById(145)
    Svc->>Repo: findById(145)
    Repo->>DB: SELECT * FROM presupuesto.lineaopex_proveedor WHERE id_lineaopex_proveedor = 145
    DB-->>Repo: Registro {id: 145, promotor: 1, origen: 101, prov: 501, sub: 'MANT_PREV', estado: 1}
    Repo-->>Svc: Optional<LineaOpexProveedorEntity>
    Svc-->>Ctrl: LineaOpexProveedorResponseDTO
    Ctrl-->>GW: HTTP 200 OK + Payload
    GW-->>UI: Despliega mdlEditLineaOpexProv con datos precargados

    %% Flujo 2: Modificación y Suspensión Lógica
    Note over Operador, DB: 2. Modificación de Parámetros o Suspensión (Soft Delete)
    Operador->>UI: Conmuta cboEditEstado a INACTIVO (0) y presiona 'Guardar'
    UI->>UI: Despliega dlgConfirmarEdicion (MSG-MAS-CNF-082 con advertencia)
    Operador->>UI: Confirma operación en el diálogo
    UI->>GW: PUT /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/145<br>Payload: UpdateLineaOpexProveedorRequestDTO
    GW->>Auth: Valida Scope 'mas_despliegue:presupuesto:linea_opex_proveedor:write'
    Auth-->>Ctrl: Autorizado (SecurityContext: sub="usr_calvarado", roles=[...])
    
    Ctrl->>Svc: update(145, dto, authUser)
    
    rect rgb(20, 30, 45)
        Note over Svc, DB: Transacción Atómica (@Transactional)
        Svc->>Repo: findById(145)
        alt ID no existe
            Svc-->>Ctrl: throw ResourceNotFoundException("MSG-MAS-PRV-004")
            Ctrl-->>GW: HTTP 404 Not Found
            GW-->>UI: Muestra toast de error
        else ID existe
            Svc->>Svc: Evalúa cambio de combinación cuádrupla
            opt Si modificó Promotor/Línea/Proveedor/Sublínea
                Svc->>Repo: existsByCuadrupla(promotor, origen, prov, sub, excludeId=145)
                Repo->>DB: SELECT count(1) FROM ...
                alt Colisión detectada
                    Svc-->>Ctrl: throw DuplicateResourceException("MSG-MAS-PRV-009")
                    Ctrl-->>GW: HTTP 409 Conflict
                end
            end
            Svc->>Svc: Aplica Soft Delete / Update (estado = 0, audit: usr_calvarado, now())
            Svc->>Repo: save(entity)
            Repo->>DB: UPDATE presupuesto.lineaopex_proveedor SET estado=0, usuario_modificacion=..., fecha_modificacion=... WHERE id=145
            DB-->>Repo: 1 row affected
        end
    end

    Svc-->>Ctrl: LineaOpexProveedorResponseDTO (estado: 0)
    Ctrl-->>GW: HTTP 200 OK + ResponseDTO
    GW-->>UI: Cierra modal, toast MSG-MAS-SUC-082, refresca badge en grilla

    %% Efecto Downstream
    Note over DB, Downstream: Downstream: Siguiente intento de emisión de OC consulta estado = 1
    Downstream->>DB: SELECT estado FROM presupuesto.lineaopex_proveedor WHERE id = 145
    DB-->>Downstream: estado = 0 (INACTIVO)
    Downstream-->>Downstream: Bloquea generación de OC (RN-MAS-022)
```

---

## 3. Contratos de API REST / OpenAPI 3.0

### 3.1 Obtención de Detalle de Asignación por ID
* **Método:** `GET`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}`
* **Descripción:** Retorna los atributos actuales de la asignación para poblar el modal de edición.
* **Seguridad:** `@PreAuthorize("hasAnyAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:read', 'SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:write')")`

#### Respuestas HTTP:
* **200 OK:**
```json
{
  "idLineaOpexProveedor": 145,
  "idPromotor": 1,
  "nombrePromotor": "TELEFÓNICA DEL PERÚ S.A.A. (TDP)",
  "idLineaOpexOrigen": 101,
  "nombreLineaOpexOrigen": "MANTENIMIENTO DE TRANSMISIÓN MÓVIL",
  "idProveedor": 501,
  "nombreProveedor": "COBRA PERU S.A.",
  "rucProveedor": "20251456987",
  "lineaOpexProveedor": "MANTENIMIENTO PREVENTIVO MÓVIL",
  "estado": 1,
  "descripcionEstado": "ACTIVO",
  "usuarioRegistro": "jramirez",
  "fechaRegistro": "2026-03-10T14:32:00Z",
  "usuarioModificacion": null,
  "fechaModificacion": null
}
```
* **404 Not Found:**
```json
{
  "timestamp": "2026-11-11T18:43:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-MAS-PRV-004",
  "message": "Hubo un error al recibir el id. Asignación presupuestal no encontrada.",
  "path": "/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/999999"
}
```

---

### 3.2 Actualización Integral de Asignación (PUT)
* **Método:** `PUT`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}`
* **Descripción:** Actualiza los parámetros contractuales y/o el estado operativo de la asignación.
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:write')")`

#### Request Payload:
```json
{
  "idPromotor": 1,
  "idLineaOpexOrigen": 101,
  "idProveedor": 501,
  "lineaOpexProveedor": "MANTENIMIENTO CORRECTIVO DE ENLACES",
  "estado": 0
}
```

#### Respuestas HTTP:
* **200 OK:**
```json
{
  "idLineaOpexProveedor": 145,
  "idPromotor": 1,
  "nombrePromotor": "TELEFÓNICA DEL PERÚ S.A.A. (TDP)",
  "idLineaOpexOrigen": 101,
  "nombreLineaOpexOrigen": "MANTENIMIENTO DE TRANSMISIÓN MÓVIL",
  "idProveedor": 501,
  "nombreProveedor": "COBRA PERU S.A.",
  "lineaOpexProveedor": "MANTENIMIENTO CORRECTIVO DE ENLACES",
  "estado": 0,
  "descripcionEstado": "INACTIVO",
  "usuarioRegistro": "jramirez",
  "fechaRegistro": "2026-03-10T14:32:00Z",
  "usuarioModificacion": "calvarado",
  "fechaModificacion": "2026-11-11T18:43:15Z"
}
```
* **400 Bad Request:** Payload malformado o campos requeridos ausentes.
* **404 Not Found:** Identificador ID no existe (`MSG-MAS-PRV-004`).
* **409 Conflict:** Combinación cuádrupla colisiona con otra asignación existente (`MSG-MAS-PRV-009`).

---

### 3.3 Conmutación Rápida de Estado / Soft Delete (PATCH)
* **Método:** `PATCH`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}/estado`
* **Descripción:** Permite conmutar directamente el estado operativo entre ACTIVO (1) e INACTIVO (0) sin reenviar el resto de los parámetros.

#### Request Payload:
```json
{
  "estado": 0
}
```

#### Respuestas HTTP:
* **200 OK:** Retorna DTO actualizado con el nuevo estado y metadatos de auditoría.

---

## 4. Modelo de Datos y DDL PostgreSQL Aurora

El almacenamiento reside en el esquema `presupuesto` dentro del cluster Aurora PostgreSQL. La tabla `lineaopex_proveedor` incluye columnas de auditoría para registro y modificación, y el índice de unicidad cuádruplo.

```sql
-- =============================================================================
-- ESQUEMA: presupuesto
-- TABLA: lineaopex_proveedor
-- DESCRIPCIÓN: Almacena las asignaciones contractuales de líneas OPEX por proveedor
-- =============================================================================

CREATE TABLE IF NOT EXISTS presupuesto.lineaopex_proveedor (
    id_lineaopex_proveedor BIGSERIAL PRIMARY KEY,
    id_promotor            INT NOT NULL,
    id_lineaopex_origen    INT NOT NULL,
    id_proveedor           INT NOT NULL,
    lineaopex_proveedor    VARCHAR(100) NOT NULL,
    estado                 SMALLINT NOT NULL DEFAULT 1,
    usuario_registro       VARCHAR(100) NOT NULL,
    fecha_registro         TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion   VARCHAR(100),
    fecha_modificacion     TIMESTAMPTZ,
    
    -- Restricción de Integridad Referencial
    CONSTRAINT fk_lineaopex_prov_promotor 
        FOREIGN KEY (id_promotor) REFERENCES maestro.promotores(id_promotor),
    CONSTRAINT fk_lineaopex_prov_origen 
        FOREIGN KEY (id_lineaopex_origen) REFERENCES presupuesto.lineaopex_origen(id_lineaopex_origen),
    CONSTRAINT fk_lineaopex_prov_proveedor 
        FOREIGN KEY (id_proveedor) REFERENCES maestro.proveedores(id_proveedor),
    
    -- Restricción de Unicidad Cuádrupla Contractual
    CONSTRAINT uq_lineaopex_prov_cuadrupla 
        UNIQUE (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor),

    -- Control de Estados Válidos (1=ACTIVO, 0=INACTIVO)
    CONSTRAINT ck_lineaopex_prov_estado 
        CHECK (estado IN (0, 1))
);

-- Índices de Rendimiento Operativo
CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_proveedor_estado 
    ON presupuesto.lineaopex_proveedor (id_proveedor, estado);

CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_linea_origen 
    ON presupuesto.lineaopex_proveedor (id_lineaopex_origen);

-- Comentarios Documentales
COMMENT ON TABLE presupuesto.lineaopex_proveedor IS 'Asignaciones de líneas presupuestales OPEX a empresas colaboradoras';
COMMENT ON COLUMN presupuesto.lineaopex_proveedor.estado IS 'Estado operativo: 1=ACTIVO (habilitado para OCs), 0=INACTIVO (suspendido via Soft Delete)';
COMMENT ON COLUMN presupuesto.lineaopex_proveedor.usuario_modificacion IS 'Usuario corporativo que realizó la última edición o suspensión (RN-GLO-001)';
```

---

## 5. DTOs y Mapeo en Java 21 (Records Inmutables)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import com.fasterxml.jackson.annotation.JsonInclude;
import jakarta.validation.constraints.*;
import java.time.Instant;

/**
 * DTO para la actualización completa o modificación de parámetros de la asignación.
 */
@JsonInclude(JsonInclude.Include.NON_NULL)
public record UpdateLineaOpexProveedorRequest(
    @NotNull(message = "El idPromotor es obligatorio")
    Integer idPromotor,

    @NotNull(message = "El idLineaOpexOrigen es obligatorio")
    Integer idLineaOpexOrigen,

    @NotNull(message = "El idProveedor es obligatorio")
    Integer idProveedor,

    @NotBlank(message = "La sub-línea autorizada no puede estar vacía")
    @Size(max = 100, message = "La sub-línea no debe exceder 100 caracteres")
    String lineaOpexProveedor,

    @NotNull(message = "El estado operativo es obligatorio")
    @Min(value = 0, message = "Estado inválido: 0 (Inactivo) o 1 (Activo)")
    @Max(value = 1, message = "Estado inválido: 0 (Inactivo) o 1 (Activo)")
    Integer estado
) {}

/**
 * DTO para conmutación puntual de estado operativo (Soft Delete).
 */
public record PatchEstadoRequest(
    @NotNull(message = "El estado es obligatorio")
    @Min(value = 0, message = "El estado debe ser 0 (Inactivo) o 1 (Activo)")
    @Max(value = 1, message = "El estado debe ser 0 (Inactivo) o 1 (Activo)")
    Integer estado
) {}

/**
 * DTO de respuesta detallada para consultas y operaciones exitosas.
 */
public record LineaOpexProveedorResponse(
    Long idLineaOpexProveedor,
    Integer idPromotor,
    String nombrePromotor,
    Integer idLineaOpexOrigen,
    String nombreLineaOpexOrigen,
    Integer idProveedor,
    String nombreProveedor,
    String rucProveedor,
    String lineaOpexProveedor,
    Integer estado,
    String descripcionEstado,
    String usuarioRegistro,
    Instant fechaRegistro,
    String usuarioModificacion,
    Instant fechaModificacion
) {}
```

---

## 6. Lógica de Servicio, Transaccionalidad y Manejo de Errores

```java
package com.telefonica.masdespliegue.presupuesto.service.impl;

import com.telefonica.masdespliegue.presupuesto.dto.*;
import com.telefonica.masdespliegue.presupuesto.entity.LineaOpexProveedorEntity;
import com.telefonica.masdespliegue.presupuesto.exception.*;
import com.telefonica.masdespliegue.presupuesto.repository.LineaOpexProveedorRepository;
import com.telefonica.masdespliegue.presupuesto.service.LineaOpexProveedorService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class LineaOpexProveedorServiceImpl implements LineaOpexProveedorService {

    private final LineaOpexProveedorRepository repository;

    @Override
    @Transactional(readOnly = true)
    public LineaOpexProveedorResponse findById(Long id) {
        log.info("Consultando asignación Línea OPEX Proveedor ID: {}", id);
        return repository.findById(id)
                .map(this::mapToResponse)
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-PRV-004", 
                        "Asignación presupuestal no encontrada con ID: " + id));
    }

    @Override
    @Transactional
    public LineaOpexProveedorResponse update(Long id, UpdateLineaOpexProveedorRequest request, String username) {
        log.info("Actualizando asignación ID: {} por usuario: {}", id, username);

        LineaOpexProveedorEntity entity = repository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-PRV-004", 
                        "Asignación no encontrada con ID: " + id));

        // Evaluar conflicto de unicidad si los parámetros cuádruplos cambiaron
        boolean paramsChanged = !entity.getIdPromotor().equals(request.idPromotor()) ||
                                !entity.getIdLineaOpexOrigen().equals(request.idLineaOpexOrigen()) ||
                                !entity.getIdProveedor().equals(request.idProveedor()) ||
                                !entity.getLineaOpexProveedor().equalsIgnoreCase(request.lineaOpexProveedor().trim());

        if (paramsChanged) {
            boolean existsDuplicate = repository.existsByPromotorOrigenProveedorSublineaExcludeId(
                    request.idPromotor(),
                    request.idLineaOpexOrigen(),
                    request.idProveedor(),
                    request.lineaOpexProveedor().trim(),
                    id
            );
            if (existsDuplicate) {
                log.warn("Conflicto de unicidad en asignación ID: {}", id);
                throw new DuplicateResourceException("MSG-MAS-PRV-009", 
                        "La asignación ingresada ya existe para este proveedor y línea.");
            }
            entity.setIdPromotor(request.idPromotor());
            entity.setIdLineaOpexOrigen(request.idLineaOpexOrigen());
            entity.setIdProveedor(request.idProveedor());
            entity.setLineaOpexProveedor(request.lineaOpexProveedor().trim().toUpperCase());
        }

        // Actualización de estado y auditoría (RN-GLO-001)
        entity.setEstado(request.estado());
        entity.setUsuarioModificacion(username);
        entity.setFechaModificacion(Instant.now());

        LineaOpexProveedorEntity saved = repository.save(entity);
        log.info("Asignación ID: {} actualizada exitosamente. Nuevo estado: {}", id, saved.getEstado());
        return mapToResponse(saved);
    }

    @Override
    @Transactional
    public LineaOpexProveedorResponse patchEstado(Long id, Integer nuevoEstado, String username) {
        log.info("Conmutando estado de asignación ID: {} a {} por usuario: {}", id, nuevoEstado, username);
        LineaOpexProveedorEntity entity = repository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-PRV-004", 
                        "Asignación no encontrada con ID: " + id));

        entity.setEstado(nuevoEstado);
        entity.setUsuarioModificacion(username);
        entity.setFechaModificacion(Instant.now());

        LineaOpexProveedorEntity saved = repository.save(entity);
        return mapToResponse(saved);
    }

    private LineaOpexProveedorResponse mapToResponse(LineaOpexProveedorEntity e) {
        return new LineaOpexProveedorResponse(
                e.getIdLineaOpexProveedor(),
                e.getIdPromotor(),
                e.getPromotor() != null ? e.getPromotor().getNombrePromotor() : null,
                e.getIdLineaOpexOrigen(),
                e.getLineaOrigen() != null ? e.getLineaOrigen().getNombreLineaOpex() : null,
                e.getIdProveedor(),
                e.getProveedor() != null ? e.getProveedor().getNombreProveedor() : null,
                e.getProveedor() != null ? e.getProveedor().getRuc() : null,
                e.getLineaOpexProveedor(),
                e.getEstado(),
                e.getEstado() == 1 ? "ACTIVO" : "INACTIVO",
                e.getUsuarioRegistro(),
                e.getFechaRegistro(),
                e.getUsuarioModificacion(),
                e.getFechaModificacion()
        );
    }
}
```

---

## 7. Seguridad, Autorización y RBAC

* **Capa de Control:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:write')")` aplicado a nivel de método en `LineaOpexProveedorController`.
* **Roles RBAC Válidos:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_SUPERVISOR_FINANZAS`
  * `ROLE_ADMINISTRADOR`
* **Evaluación ABAC:**
  * Claim `custom:segmento == 'MAS_DESPLIEGUE'`
  * Claim `custom:tipo_financiamiento == 'OPEX'`
* **Extracción de Identidad:** La identidad del operador se obtiene directamente de `SecurityContextHolder.getContext().getAuthentication().getName()`, impidiendo la suplantación de identidad en campos de auditoría.

---

## 8. Observabilidad, Métricas y Trazabilidad

* **Métricas Micrometer:**
  * `presupuesto.lineaopex_proveedor.update.count`: Contador de modificaciones exitosas.
  * `presupuesto.lineaopex_proveedor.soft_delete.count`: Contador de suspensiones lógicas ejecutadas (`estado = 0`).
  * `presupuesto.lineaopex_proveedor.reactivation.count`: Contador de reactivaciones operativas (`estado = 1`).
  * `presupuesto.lineaopex_proveedor.update.latency`: Temporizador (`Timer`) de latencia de ejecución.
* **Trazabilidad Distribuida:**
  * Inyección automática de `traceId` y `spanId` en headers HTTP (`traceparent`) y logs MDC estructurados.
* **Formato de Logs (JSON Estructurado):**
```json
{
  "timestamp": "2026-11-11T18:43:15.120Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "9b1c7a82e4f01234",
  "spanId": "4a7b8c9d0e1f2345",
  "logger": "c.t.m.p.s.i.LineaOpexProveedorServiceImpl",
  "message": "Asignación ID: 145 actualizada exitosamente. Nuevo estado: 0",
  "user": "calvarado",
  "idLineaOpexProveedor": 145,
  "nuevoEstado": 0
}
```

---

## 9. Estrategia de Testing

| Tipo de Prueba | Framework / Herramienta | Enfoque y Cobertura |
|---|---|---|
| **Unitarias (Servicio)** | JUnit 5 + Mockito | Cobertura de caminos lógicos: actualización regular, detección de conflicto de unicidad (`MSG-MAS-PRV-009`), recurso inexistente (`MSG-MAS-PRV-004`) y Soft Delete. |
| **Integración (Web)** | `@WebMvcTest` + MockMvc | Verificación de validaciones `@Valid`, control de acceso con Security Mock JWT y respuestas HTTP (200, 400, 404, 409). |
| **Persistencia (Repository)** | `@DataJpaTest` + Testcontainers PostgreSQL | Validación de constraints `uq_lineaopex_prov_cuadrupla`, `ck_lineaopex_prov_estado` y consultas de unicidad excluyendo ID. |
| **E2E / Componente** | Cucumber + WebTestClient | Ejecución automatizada de los escenarios Gherkin definidos en la especificación funcional. |

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Estado Cumplimiento |
|---|---|:---:|
| **Gobierno API** | URLs semánticas pluralizadas en minúsculas kebab-case, soporte idempotente para PUT y granular para PATCH. Retorno de `ProblemDetails` según RFC 7807 ante errores. | ✅ Cumple |
| **Seguridad** | OAuth2 Resource Server con validación estricta de scopes y sanitización de campos de entrada. Prohibición de Hard Delete. | ✅ Cumple |
| **Arquitectura** | Desacoplamiento por Bounded Context (`presupuesto`), Virtual Threads en Java 21 y transacciones atómicas `@Transactional`. | ✅ Cumple |
| **Observabilidad** | Logs estructurados JSON, correlación distribuida OpenTelemetry y métricas de negocio Micrometer. | ✅ Cumple |
| **DevSecOps** | Sin credenciales en código fuente, uso de variables de entorno administradas por AWS Secrets Manager. | ✅ Cumple |

