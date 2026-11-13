# Especificación Técnica HU-MAS-058: Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX

---

## 1. Resumen Técnico y Arquitectura de Integración

| Atributo | Detalle |
| :--- | :--- |
| **Historia de Usuario** | `HU-MAS-058` (Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Framework Base** | Java 21 LTS / Spring Boot 3.3.x |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x Multi-AZ |
| **Persistencia** | Spring Data JPA / Hibernate 6 con `JpaSpecificationExecutor` |
| **Protocolo y Autenticación** | REST / JSON con OAuth2 / JWT (AWS Cognito) |
| **Scope OAuth2 Requerido** | `mas_despliegue:presupuesto:combinatoria_opex:read` |
| **Entidad de Base de Datos** | `combinatoria_opex` (Terna `ceco`, `cuenta`, `area_funcional`) |

### 1.1. Arquitectura de Consulta Dinámica
El servicio expone un endpoint de consulta paginada optimizado que utiliza el patrón **Specification / Criteria Builder** de Spring Data JPA. Esta aproximación permite componer dinámicamente predicados SQL según los filtros que el cliente proporcione de forma opcional (`ceco`, `cuenta`, `areaFuncional`, `estado`), evitando concatenaciones de texto y mitigando riesgos de inyección SQL.

El endpoint soporta paginación estándar de Spring (`Pageable`), proyectando las entidades a DTOs inmutables mediante Java 21 Records para garantizar un payload liviano y de alto desempeño con tiempos de respuesta por debajo de 100 ms en el clúster Aurora.

---

## 2. Contratos de Interfaz (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Catálogo de Combinatorias Contables OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para consulta paginada, filtrado y detalle de combinatorias contables OPEX (CECO, Cuenta, Área Funcional).
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway Corporativo AWS
paths:
  /presupuesto/combinatorias-opex:
    get:
      tags:
        - Combinatorias Contables OPEX
      summary: Consultar catálogo de combinatorias OPEX con paginación y filtros
      operationId: listarCombinatoriasOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:read
      parameters:
        - name: ceco
          in: query
          description: Filtro por código de Centro de Costos (coincidencia parcial insensible a mayúsculas)
          required: false
          schema:
            type: string
            example: "PEN100200"
        - name: cuenta
          in: query
          description: Filtro por código numérico de Cuenta Contable
          required: false
          schema:
            type: string
            example: "63111001"
        - name: areaFuncional
          in: query
          description: Filtro por Área Funcional
          required: false
          schema:
            type: string
            example: "AF01"
        - name: estado
          in: query
          description: Filtro por estado (1=ACTIVO, 0=INACTIVO)
          required: false
          schema:
            type: integer
            enum: [0, 1]
            default: 1
        - name: page
          in: query
          description: Número de página (base 0)
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          description: Tamaño de página (elementos por página)
          required: false
          schema:
            type: integer
            default: 25
        - name: sort
          in: query
          description: Criterio de ordenamiento (campo,dirección)
          required: false
          schema:
            type: string
            default: "fechaRegistro,desc"
      responses:
        '200':
          description: Listado paginado de combinatorias contables retornado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginaCombinatoriaOpexDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'
        '500':
          $ref: '#/components/responses/ErrorInterno'

  /presupuesto/combinatorias-opex/{id}:
    get:
      tags:
        - Combinatorias Contables OPEX
      summary: Obtener detalle unitario de una combinatoria por su ID
      operationId: obtenerCombinatoriaOpexPorId
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:read
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
            format: int64
            example: 1045
      responses:
        '200':
          description: Combinatoria contable encontrada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CombinatoriaOpexDTO'
        '404':
          description: Combinatoria no encontrada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:combinatoria_opex:read: Consulta del catálogo de combinatorias contables

  schemas:
    PaginaCombinatoriaOpexDTO:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/CombinatoriaOpexDTO'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 25
        totalElements:
          type: integer
          example: 142
        totalPages:
          type: integer
          example: 6
        last:
          type: boolean
          example: false

    CombinatoriaOpexDTO:
      type: object
      properties:
        idCombinatoria:
          type: integer
          format: int64
          example: 1045
        ceco:
          type: string
          example: "PEN100200"
        cuenta:
          type: string
          example: "63111001"
        areaFuncional:
          type: string
          example: "AF01"
        estado:
          type: integer
          description: "1 = ACTIVO, 0 = INACTIVO"
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-10-15T14:30:22Z"

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-SEC-002"
        mensaje:
          type: string
          example: "Acceso denegado: no cuenta con privilegios para consultar combinatorias contables OPEX."

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
    ErrorInterno:
      description: Error inesperado en el servidor
```

---

## 3. Modelos de Dominio y DTOs (Java 21 Records)

### 3.1. Entidad JPA
```java
package com.telefonica.masdespliegue.presupuesto.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import org.hibernate.annotations.CreationTimestamp;

import java.time.Instant;

@Entity
@Table(name = "combinatoria_opex", uniqueConstraints = {
    @UniqueConstraint(name = "uq_combinatoria_terna", columnNames = {"ceco", "cuenta", "area_funcional"})
})
@Getter
@Setter
@NoArgsConstructor
public class CombinatoriaOpex {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_combinatoria")
    private Long idCombinatoria;

    @Column(name = "ceco", length = 30, nullable = false)
    private String ceco;

    @Column(name = "cuenta", length = 30, nullable = false)
    private String cuenta;

    @Column(name = "area_funcional", length = 30, nullable = false)
    private String areaFuncional;

    @Column(name = "estado", nullable = false)
    private Integer estado = 1; // 1: ACTIVO, 0: INACTIVO

    @Column(name = "id_usuario_registro", length = 60, nullable = false)
    private String usuarioRegistro;

    @CreationTimestamp
    @Column(name = "fecha_registro", nullable = false, updatable = false)
    private Instant fechaRegistro;
}
```

### 3.2. DTOs Inmutables
```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.Instant;
import java.util.List;

public final class CombinatoriaOpexDTOs {

    private CombinatoriaOpexDTOs() {}

    public record CombinatoriaOpexResponse(
        Long idCombinatoria,
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado,
        String usuarioRegistro,
        Instant fechaRegistro
    ) {}

    public record FiltroCombinatoriaRequest(
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado
    ) {}

    public record PaginaRespuesta<T>(
        List<T> content,
        int pageNumber,
        int pageSize,
        long totalElements,
        int totalPages,
        boolean last
    ) {}
}
```

---

## 4. Lógica de Negocio y Servicio de Consulta

### 4.1. Repositorio y Especificación Dinámica JPA
```java
package com.telefonica.masdespliegue.presupuesto.repository;

import com.telefonica.masdespliegue.presupuesto.entity.CombinatoriaOpex;
import jakarta.persistence.criteria.Predicate;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.ArrayList;
import java.util.List;

@Repository
public interface CombinatoriaOpexRepository extends JpaRepository<CombinatoriaOpex, Long>, JpaSpecificationExecutor<CombinatoriaOpex> {

    static Specification<CombinatoriaOpex> conFiltros(String ceco, String cuenta, String areaFuncional, Integer estado) {
        return (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            if (ceco != null && !ceco.isBlank()) {
                predicates.add(cb.like(cb.lower(root.get("ceco")), "%" + ceco.trim().toLowerCase() + "%"));
            }
            if (cuenta != null && !cuenta.isBlank()) {
                predicates.add(cb.like(cb.lower(root.get("cuenta")), "%" + cuenta.trim().toLowerCase() + "%"));
            }
            if (areaFuncional != null && !areaFuncional.isBlank()) {
                predicates.add(cb.like(cb.lower(root.get("areaFuncional")), "%" + areaFuncional.trim().toLowerCase() + "%"));
            }
            if (estado != null) {
                predicates.add(cb.equal(root.get("estado"), estado));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };
    }
}
```

### 4.2. Servicio Spring Boot
```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.common.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.presupuesto.dto.CombinatoriaOpexDTOs.*;
import com.telefonica.masdespliegue.presupuesto.entity.CombinatoriaOpex;
import com.telefonica.masdespliegue.presupuesto.repository.CombinatoriaOpexRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class CombinatoriaOpexService {

    private final CombinatoriaOpexRepository repository;

    @Transactional(readOnly = true)
    public PaginaRespuesta<CombinatoriaOpexResponse> listarCombinatorias(FiltroCombinatoriaRequest filtro, Pageable pageable) {
        Specification<CombinatoriaOpex> spec = CombinatoriaOpexRepository.conFiltros(
            filtro.ceco(), filtro.cuenta(), filtro.areaFuncional(), filtro.estado()
        );

        Page<CombinatoriaOpex> pagina = repository.findAll(spec, pageable);

        return new PaginaRespuesta<>(
            pagina.getContent().stream().map(this::mapearADto).toList(),
            pagina.getNumber(),
            pagina.getSize(),
            pagina.getTotalElements(),
            pagina.getTotalPages(),
            pagina.isLast()
        );
    }

    @Transactional(readOnly = true)
    public CombinatoriaOpexResponse obtenerPorId(Long id) {
        return repository.findById(id)
            .map(this::mapearADto)
            .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-ERR-058", "Combinatoria contable no encontrada con ID: " + id));
    }

    private CombinatoriaOpexResponse mapearADto(CombinatoriaOpex entidad) {
        return new CombinatoriaOpexResponse(
            entidad.getIdCombinatoria(),
            entidad.getCeco(),
            entidad.getCuenta(),
            entidad.getAreaFuncional(),
            entidad.getEstado(),
            entidad.getUsuarioRegistro(),
            entidad.getFechaRegistro()
        );
    }
}
```

---

## 5. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- Flyway Script: V2026.11.11_058__catalogo_combinatoria_opex.sql

-- 1. Tabla maestra de combinatorias contables OPEX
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

-- 2. Índices de optimización de consulta
CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_busqueda 
ON combinatoria_opex (ceco, cuenta, area_funcional, estado);

CREATE INDEX IF NOT EXISTS idx_combinatoria_opex_fecha 
ON combinatoria_opex (fecha_registro DESC);

COMMENT ON TABLE combinatoria_opex IS 'Catálogo maestro de ternas contables (CECO, Cuenta y Área Funcional) para imputación OPEX en Más Despliegue';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Ingresa a /presupuesto/linea-opex/combinatorias
    Front ->> Gateway: GET /presupuesto/combinatorias-opex?page=0&size=25 (Token JWT)
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:combinatoria_opex:read'
    MS ->> Aurora: SELECT * FROM combinatoria_opex WHERE estado=1 ORDER BY fecha_registro DESC LIMIT 25
    Aurora -->> MS: Listado de 25 registros y conteo total
    MS -->> Gateway: 200 OK (PaginaCombinatoriaOpexDTO)
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Renderiza grilla con columnas y badge ACTIVO

    Usuario ->> Front: Digita CECO 'PEN100200' y presiona 'btnFiltrarCombinatorias'
    Front ->> Gateway: GET /presupuesto/combinatorias-opex?ceco=PEN100200&page=0&size=25
    Gateway ->> MS: Reenvía consulta con filtro
    MS ->> Aurora: SELECT * FROM combinatoria_opex WHERE ceco ILIKE '%PEN100200%' AND estado=1
    Aurora -->> MS: Registros filtrados
    MS -->> Gateway: 200 OK
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Actualiza grilla con resultados coincidentes y toast MSG-MAS-SUC-058
```

---

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** JWT validado por AWS API Gateway contra AWS Cognito User Pool.
- **Autorización por Scopes:**
  - Consulta y filtrado: `mas_despliegue:presupuesto:combinatoria_opex:read`
- **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
- **Protección de Datos:** Consultas parametrizadas vía JPA Criteria para prevención absoluta de SQL Injection.

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Micrometer / Prometheus:**
  - `mas_despliegue.combinatorias.opex.consultas.total`: Contador de peticiones recibidas.
  - `mas_despliegue.combinatorias.opex.tiempo.respuesta`: Timer de latencia en milisegundos.
- **Trazabilidad Distribuida:** Headers W3C `traceparent` transmitidos a través de API Gateway para correlación en AWS X-Ray.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-058-01** | Unitaria | `CombinatoriaOpexService.listarCombinatorias` | Consulta sin filtros con paginación estándar | Retorna `PaginaRespuesta` con 25 elementos y metadata correcta |
| **UT-MAS-058-02** | Unitaria | `CombinatoriaOpexRepository.conFiltros` | Predicado con CECO y Cuenta especificados | Genera cláusula SQL con `ILIKE` para ambos campos |
| **UT-MAS-058-03** | Unitaria | `CombinatoriaOpexService.obtenerPorId` | Búsqueda por ID existente | Retorna `CombinatoriaOpexResponse` con datos correspondientes |
| **UT-MAS-058-04** | Unitaria | `CombinatoriaOpexService.obtenerPorId` | Búsqueda por ID inexistente | Lanza `ResourceNotFoundException` con código `MSG-MAS-ERR-058` |
| **IT-MAS-058-01** | Integración | `GET /presupuesto/combinatorias-opex` | Petición HTTP con token válido y filtro parcial | Retorna HTTP 200 con JSON paginado en menos de 100 ms |
| **IT-MAS-058-02** | Integración | `GET /presupuesto/combinatorias-opex` | Petición sin token de autenticación | Retorna HTTP 401 Unauthorized |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Convención estricta REST/JSON, URIs en kebab-case, atributos camelCase, DTOs inmutables con Records.
- **Rendimiento:** Índice compuesto `idx_combinatoria_opex_busqueda` sobre `(ceco, cuenta, area_funcional, estado)` garantiza scans indexados sin table scans.
- **FinOps CoE:** Consumo mínimo de recursos computacionales (consultas `readOnly = true` con streaming de conexiones JDBC en Aurora PostgreSQL).

