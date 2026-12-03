# Especificación Técnica HU-MAS-059: Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad

---

## 1. Resumen Técnico y Arquitectura de Integración

| Atributo | Detalle |
| :--- | :--- |
| **Historia de Usuario** | `HU-MAS-059` (Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Framework Base** | Java 21 LTS / Spring Boot 3.3.x |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x Multi-AZ |
| **Persistencia** | Spring Data JPA / Hibernate 6 con constraint de unicidad en base de datos |
| **Protocolo y Autenticación** | REST / JSON con OAuth2 / JWT (AWS Cognito) |
| **Scope OAuth2 Requerido** | `mas_despliegue:presupuesto:combinatoria_opex:create` |
| **Tabla Destino** | `combinatoria_opex` (Clave compuesta: `ceco`, `cuenta`, `area_funcional`) |

### 1.1. Arquitectura Transaccional y Control de Concurrencia
La creación unitaria de combinatorias contables requiere una garantía absoluta de no colisión. Para ello, el backend implementa una estrategia de doble barrera:
1. **Barrera a Nivel de Aplicación:** Consulta rápida `existsByCecoAndCuentaAndAreaFuncional` antes de la persistencia para emitir tempranamente el código HTTP 409 Conflict con el payload oficial de error `MSG-MAS-CMB-002`.
2. **Barrera a Nivel de Base de Datos:** Restricción de unicidad formal `uq_combinatoria_terna` sobre `(ceco, cuenta, area_funcional)`. En caso de carreras de concurrencia entre dos peticiones simultáneas, el manejador global de excepciones captura `DataIntegrityViolationException` y la transforma transparentemente en un HTTP 409 Conflict.

---

## 2. Contratos de Interfaz (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Registro de Combinatorias Contables OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoint para el alta unitaria interactiva de combinatorias contables OPEX con validación de unicidad.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway Corporativo AWS
paths:
  /presupuesto/combinatorias-opex:
    post:
      tags:
        - Combinatorias Contables OPEX
      summary: Crear una nueva combinatoria contable OPEX
      operationId: crearCombinatoriaOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:create
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearCombinatoriaOpexDTO'
      responses:
        '201':
          description: Combinatoria creada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CombinatoriaOpexDTO'
        '400':
          description: Datos de entrada inválidos o incompletos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '409':
          description: Conflicto de unicidad - La combinatoria contable ya existe
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:combinatoria_opex:create: Creación de combinatorias contables OPEX

  schemas:
    CrearCombinatoriaOpexDTO:
      type: object
      required:
        - ceco
        - cuenta
        - areaFuncional
      properties:
        ceco:
          type: string
          pattern: '^[A-Za-z0-9_-]{3,30}$'
          example: "PEN100100"
          description: Código del Centro de Costos
        cuenta:
          type: string
          pattern: '^[0-9]{6,10}$'
          example: "601101"
          description: Código numérico de Cuenta Contable
        areaFuncional:
          type: string
          pattern: '^[A-Za-z0-9_-]{2,30}$'
          example: "F001"
          description: Código de Área Funcional (se normaliza en mayúsculas)

    CombinatoriaOpexDTO:
      type: object
      properties:
        idCombinatoria:
          type: integer
          format: int64
          example: 1046
        ceco:
          type: string
          example: "PEN100100"
        cuenta:
          type: string
          example: "601101"
        areaFuncional:
          type: string
          example: "F001"
        estado:
          type: integer
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-11-11T16:30:00Z"

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-CMB-002"
        mensaje:
          type: string
          example: "La combinatoria contable ingresada ya existe."

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
```

---

## 3. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public final class CrearCombinatoriaDTOs {

    private CrearCombinatoriaDTOs() {}

    public record CrearCombinatoriaRequest(
        @NotBlank(message = "El Centro de Costos (CECO) es obligatorio")
        @Size(min = 3, max = 30, message = "El CECO debe tener entre 3 y 30 caracteres")
        @Pattern(regexp = "^[A-Za-z0-9_-]+$", message = "El CECO contiene caracteres no permitidos")
        String ceco,

        @NotBlank(message = "La Cuenta Contable es obligatoria")
        @Pattern(regexp = "^[0-9]{6,10}$", message = "La Cuenta Contable debe ser numérica de 6 a 10 dígitos")
        String cuenta,

        @NotBlank(message = "El Área Funcional es obligatoria")
        @Size(min = 2, max = 30, message = "El Área Funcional debe tener entre 2 y 30 caracteres")
        @Pattern(regexp = "^[A-Za-z0-9_-]+$", message = "El Área Funcional contiene caracteres no permitidos")
        String areaFuncional
    ) {
        public CrearCombinatoriaRequest {
            ceco = ceco != null ? ceco.trim().toUpperCase() : null;
            cuenta = cuenta != null ? cuenta.trim() : null;
            areaFuncional = areaFuncional != null ? areaFuncional.trim().toUpperCase() : null;
        }
    }
}
```

---

## 4. Lógica de Negocio y Servicio Transaccional

```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.common.exception.DuplicateResourceException;
import com.telefonica.masdespliegue.presupuesto.dto.CombinatoriaOpexDTOs.CombinatoriaOpexResponse;
import com.telefonica.masdespliegue.presupuesto.dto.CrearCombinatoriaDTOs.CrearCombinatoriaRequest;
import com.telefonica.masdespliegue.presupuesto.entity.CombinatoriaOpex;
import com.telefonica.masdespliegue.presupuesto.repository.CombinatoriaOpexRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class RegistroCombinatoriaOpexService {

    private final CombinatoriaOpexRepository repository;

    @Transactional
    public CombinatoriaOpexResponse registrarCombinatoria(CrearCombinatoriaRequest request) {
        String ceco = request.ceco();
        String cuenta = request.cuenta();
        String areaFuncional = request.areaFuncional();

        // 1. Control de Unicidad Preventivo RN-MAS-022
        if (repository.existsByCecoAndCuentaAndAreaFuncional(ceco, cuenta, areaFuncional)) {
            log.warn("Intento de registro de combinatoria contable duplicada: CECO={}, Cuenta={}, AF={}", 
                ceco, cuenta, areaFuncional);
            throw new DuplicateResourceException("MSG-MAS-CMB-002", "La combinatoria contable ingresada ya existe.");
        }

        // 2. Extracción de Usuario Autenticado RN-GLO-001
        String usuario = SecurityContextHolder.getContext().getAuthentication().getName();

        // 3. Creación y Persistencia
        CombinatoriaOpex entidad = new CombinatoriaOpex();
        entidad.setCeco(ceco);
        entidad.setCuenta(cuenta);
        entidad.setAreaFuncional(areaFuncional);
        entidad.setEstado(1);
        entidad.setUsuarioRegistro(usuario);

        CombinatoriaOpex guardada = repository.save(entidad);

        log.info("Combinatoria OPEX creada exitosamente con ID: {} por usuario: {}", 
            guardada.getIdCombinatoria(), usuario);

        return new CombinatoriaOpexResponse(
            guardada.getIdCombinatoria(),
            guardada.getCeco(),
            guardada.getCuenta(),
            guardada.getAreaFuncional(),
            guardada.getEstado(),
            guardada.getUsuarioRegistro(),
            guardada.getFechaRegistro()
        );
    }
}
```

---

## 5. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- DDL Constraint de Unicidad y Estructura en Aurora PostgreSQL

CREATE TABLE IF NOT EXISTS combinatoria_opex (
    id_combinatoria BIGSERIAL PRIMARY KEY,
    ceco VARCHAR(30) NOT NULL,
    cuenta VARCHAR(30) NOT NULL,
    area_funcional VARCHAR(30) NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1, -- 1: ACTIVO, 0: INACTIVO
    id_usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_combinatoria_terna UNIQUE (ceco, cuenta, area_funcional)
);

CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_busqueda 
ON combinatoria_opex (ceco, cuenta, area_funcional, estado);
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+ (MatDialog)"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Completa CECO, Cuenta y Área Funcional y pulsa 'Guardar'
    Front ->> Gateway: POST /presupuesto/combinatorias-opex (JSON)
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:combinatoria_opex:create'
    MS ->> Aurora: SELECT EXISTS (SELECT 1 FROM combinatoria_opex WHERE ceco=:ceco AND cuenta=:cuenta AND area_funcional=:af)
    Aurora -->> MS: False (No existe)
    MS ->> Aurora: INSERT INTO combinatoria_opex (ceco, cuenta, area_funcional, estado, id_usuario_registro, fecha_registro)
    Aurora -->> MS: ID generado (1046)
    MS -->> Gateway: 201 Created (CombinatoriaOpexDTO)
    Gateway -->> Front: 201 Created
    Front ->> Front: Cierra modal mdlRegistroCombinatoria
    Front -->> Usuario: Emite toast de éxito MSG-MAS-SUC-059
    Front ->> Gateway: Dispara recarga de grilla GET /presupuesto/combinatorias-opex
```

---

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** JWT validado por AWS API Gateway contra AWS Cognito User Pool.
- **Autorización por Scopes:**
  - Inserción unitaria: `mas_despliegue:presupuesto:combinatoria_opex:create`
- **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
- **Sanitización de Datos:** Trim de espacios y normalización en mayúsculas en el constructor del Record.

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Micrometer / Prometheus:**
  - `mas_despliegue.combinatorias.opex.creadas.total`: Conteo de combinatorias dadas de alta.
  - `mas_despliegue.combinatorias.opex.duplicadas.total`: Conteo de rechazos por HTTP 409.
- **Trazabilidad Distribuida:** Headers `traceparent` transmitidos de extremo a extremo hacia AWS X-Ray.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-059-01** | Unitaria | `registrarCombinatoria` | Terna nueva no existente | Inserta registro y retorna HTTP 201 con ID asignado |
| **UT-MAS-059-02** | Unitaria | `registrarCombinatoria` | Terna ya existente en base de datos | Lanza `DuplicateResourceException` con `MSG-MAS-CMB-002` |
| **UT-MAS-059-03** | Unitaria | `CrearCombinatoriaRequest` | Cuenta contable alfanumérica | Falla validación Jakarta Bean Validation (`@Pattern`) |
| **UT-MAS-059-04** | Unitaria | `CrearCombinatoriaRequest` | Normalización en constructor | CECO y Área Funcional se transforman a mayúsculas |
| **IT-MAS-059-01** | Integración | `POST /presupuesto/combinatorias-opex` | Payload válido con token de permisos | Retorna HTTP 201 con entidad persistida en PostgreSQL |
| **IT-MAS-059-02** | Integración | `POST /presupuesto/combinatorias-opex` | Payload duplicado contra Testcontainers | Retorna HTTP 409 Conflict con JSON `ErrorRespuestaDTO` |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Cumplimiento total de contratos REST OpenAPI 3.0, códigos HTTP canónicos (201 Created, 400 Bad Request, 409 Conflict).
- **Seguridad CoE:** Principio de menor privilegio, transacciones ACID aisladas y captura segura de violaciones de integridad relacional.
- **FinOps CoE:** Operación atómica de bajísima sobrecarga computacional sin impacto en latencia de contenedores ECS Fargate.

