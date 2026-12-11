# Especificación Técnica: HU-MAS-065 - Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-065
- **Título Técnico:** Implementación de Endpoint REST de Consulta y Cálculo Dinámico de Presupuestos OPEX por Fase
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Techos Presupuestales)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0 / Swagger.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS / JSON.
- **Endpoint Principal:** `GET /presupuesto/lineas-fases`
- **Operación Legacy Equivalente:** `/getLineaOpexFase` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El frontend (Angular 18+) envía una petición HTTP `GET` al endpoint `/api/v1/presupuesto/lineas-fases` con parámetros opcionales de filtrado (`idLineaOpex`, `idFase`, `page`, `size`) y el token Bearer JWT. El API Gateway valida el scope `mas_despliegue:presupuesto:linea_fase:read`. El microservicio ejecuta una consulta optimizada sobre `lineaopex_fase` vinculando mediante `JOIN` las tablas de dimensión `lineaopex` y `fase`.

En la capa de servicio se evalúa la fórmula matemática:
$$\text{montoDisponible} = \text{presupuestoBase} - (\text{montoReal} + \text{montoProyectado})$$
$$\text{porcentajeDisponible} = \left(\frac{\text{montoDisponible}}{\text{presupuestoBase}}\right) \times 100$$
Se asigna el semáforo de color (`VERDE` si $> 20\%$, `AMBAR` si $\le 20\%$, `ROJO` si $\le 0\%$) y se retorna la página de resultados paginada hacia el cliente.

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Accede a /presupuesto/linea-opex/fases
    FE->>AGW: GET /api/v1/presupuesto/lineas-fases?idFase=2026 (Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:read'
    AGW->>MS: Enruta petición de consulta

    MS->>DB: SELECT lof.*, lo.descripcion_linea, f.descripcion_fase FROM lineaopex_fase lof JOIN lineaopex lo ON ... WHERE ...
    DB-->>MS: Retorna filas de presupuestos

    loop Cálculo de saldo y semáforo
        MS->>MS: Disponible = Presupuesto - (Real + Proyectado)
        MS->>MS: Determina semáforo: VERDE (>20%), AMBAR (<=20%), ROJO (<=0)
    end

    MS-->>AGW: HTTP 200 OK (ConsultaLineaFasePageResponse)
    AGW-->>FE: HTTP 200 OK
    FE->>FE: Renderiza tblPresupuestosLineaFase con colores semánticos
    FE-->>User: Visualiza estado financiero en tiempo real
```

---

## 3. Contrato de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Monitoreo de Presupuestos OPEX por Fase
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Consulta de techos, compromisos y saldos disponibles por línea operativa y fase anual.
paths:
  /presupuesto/lineas-fases:
    get:
      summary: Consultar lista paginada de presupuestos OPEX por línea y fase anual
      operationId: listarPresupuestosLineaFase
      tags:
        - Presupuesto OPEX - Líneas por Fase
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:linea_fase:read
      parameters:
        - name: idLineaOpex
          in: query
          required: false
          description: Identificador opcional de la Línea OPEX a filtrar.
          schema:
            type: integer
            format: int64
            example: 10
        - name: idFase
          in: query
          required: false
          description: Identificador o año de la fase anual a filtrar.
          schema:
            type: integer
            format: int64
            example: 2026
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
            default: 20
      responses:
        '200':
          description: Consulta completada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ConsultaLineaFasePageResponse'
        '401':
          description: Token JWT no provisto o expirado (MSG-MAS-LNF-001).
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '403':
          description: Acceso denegado - Scope insuficiente (MSG-MAS-SEC-002).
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
    ConsultaLineaFasePageResponse:
      type: object
      properties:
        totalRegistros:
          type: integer
          format: int64
          example: 45
        pagina:
          type: integer
          example: 0
        tamano:
          type: integer
          example: 20
        totalPaginas:
          type: integer
          example: 3
        elementos:
          type: array
          items:
            $ref: '#/components/schemas/LineaOpexFaseItemDto'

    LineaOpexFaseItemDto:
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
        lineaOpex:
          type: string
          example: 'Mantenimiento Preventivo Red Fibra'
        idFase:
          type: integer
          format: int64
          example: 2026
        fase:
          type: string
          example: '2026'
        presupuestoBase:
          type: number
          format: double
          example: 1500000.00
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
          example: 850000.00
        porcentajeDisponible:
          type: number
          format: double
          example: 56.67
        alertaSemaforo:
          type: string
          enum: [VERDE, AMBAR, ROJO]
          example: 'VERDE'
        estado:
          type: integer
          example: 1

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

### 4.1 Script DDL Aurora PostgreSQL (`lineaopex_fase`)
```sql
CREATE TABLE IF NOT EXISTS lineaopex_fase (
    id_linea_opex_fase BIGSERIAL PRIMARY KEY,
    id_linea_opex BIGINT NOT NULL,
    id_fase BIGINT NOT NULL,
    presupuesto_base NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    monto_real NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    monto_proyectado NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    estado SMALLINT NOT NULL DEFAULT 1 CHECK (estado IN (0, 1)),
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_modificacion TIMESTAMPTZ,
    id_usuario_modificacion VARCHAR(50),

    CONSTRAINT fk_lof_linea FOREIGN KEY (id_linea_opex) 
        REFERENCES lineaopex (id_linea_opex) ON DELETE RESTRICT,
    CONSTRAINT fk_lof_fase FOREIGN KEY (id_fase) 
        REFERENCES fase (id_fase) ON DELETE RESTRICT
);

-- Índice único compuesto para evitar doble techo por línea y fase
CREATE UNIQUE INDEX IF NOT EXISTS uq_lineaopex_fase_activo 
    ON lineaopex_fase (id_linea_opex, id_fase) 
    WHERE estado = 1;

-- Índices para optimizar filtros de búsqueda
CREATE INDEX IF NOT EXISTS idx_lof_fase ON lineaopex_fase (id_fase);
CREATE INDEX IF NOT EXISTS idx_lof_linea ON lineaopex_fase (id_linea_opex);
```

### 4.2 Entidad JPA Java 21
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
    @Builder.Default
    private BigDecimal presupuestoBase = BigDecimal.ZERO;

    @Column(name = "monto_real", nullable = false, precision = 15, scale = 2)
    @Builder.Default
    private BigDecimal montoReal = BigDecimal.ZERO;

    @Column(name = "monto_proyectado", nullable = false, precision = 15, scale = 2)
    @Builder.Default
    private BigDecimal montoProyectado = BigDecimal.ZERO;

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

import java.math.BigDecimal;
import java.util.List;

public final class ConsultaLineaOpexFaseDto {

    public enum SemaforoPresupuesto {
        VERDE, AMBAR, ROJO
    }

    public record LineaOpexFaseItemDto(
        Long idLineaOpexFase,
        Long idLineaOpex,
        String lineaOpex,
        Long idFase,
        String fase,
        BigDecimal presupuestoBase,
        BigDecimal montoReal,
        BigDecimal montoProyectado,
        BigDecimal montoDisponible,
        Double porcentajeDisponible,
        SemaforoPresupuesto alertaSemaforo,
        Integer estado
    ) {}

    public record ConsultaLineaFasePageResponse(
        long totalRegistros,
        int pagina,
        int tamano,
        int totalPaginas,
        List<LineaOpexFaseItemDto> elementos
    ) {}
}
```

### 5.2 Capa de Servicio y Algoritmo de Semáforo
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.presupuesto.application.dto.ConsultaLineaOpexFaseDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.ConsultaLineaOpexFaseService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.LineaOpexFaseRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.math.RoundingMode;

@Slf4j
@Service
@RequiredArgsConstructor
public class ConsultaLineaOpexFaseServiceImpl implements ConsultaLineaOpexFaseService {

    private final LineaOpexFaseRepository repository;

    @Override
    @Transactional(readOnly = true)
    public ConsultaLineaFasePageResponse listarPresupuestos(Long idLineaOpex, Long idFase, Pageable pageable) {
        log.info("Consultando presupuestos OPEX con filtros -> idLineaOpex: {}, idFase: {}, page: {}",
                idLineaOpex, idFase, pageable.getPageNumber());

        Page<LineaOpexFaseProjection> pageResult = repository.buscarPorFiltros(idLineaOpex, idFase, pageable);

        var elementos = pageResult.getContent().stream()
                .map(this::mapearItemConCalculo)
                .toList();

        return new ConsultaLineaFasePageResponse(
                pageResult.getTotalElements(),
                pageResult.getNumber(),
                pageResult.getSize(),
                pageResult.getTotalPages(),
                elementos
        );
    }

    private LineaOpexFaseItemDto mapearItemConCalculo(LineaOpexFaseProjection p) {
        BigDecimal base = p.getPresupuestoBase();
        BigDecimal real = p.getMontoReal();
        BigDecimal proyectado = p.getMontoProyectado();

        BigDecimal consumido = real.add(proyectado);
        BigDecimal disponible = base.subtract(consumido);

        double pctDisponible = 0.0;
        if (base.compareTo(BigDecimal.ZERO) > 0) {
            pctDisponible = disponible.divide(base, 4, RoundingMode.HALF_UP)
                    .multiply(BigDecimal.valueOf(100))
                    .doubleValue();
        }

        SemaforoPresupuesto semaforo;
        if (disponible.compareTo(BigDecimal.ZERO) <= 0) {
            semaforo = SemaforoPresupuesto.ROJO;
        } else if (pctDisponible <= 20.0) {
            semaforo = SemaforoPresupuesto.AMBAR;
        } else {
            semaforo = SemaforoPresupuesto.VERDE;
        }

        return new LineaOpexFaseItemDto(
                p.getIdLineaOpexFase(),
                p.getIdLineaOpex(),
                p.getDescripcionLinea(),
                p.getIdFase(),
                p.getDescripcionFase(),
                base,
                real,
                proyectado,
                disponible,
                pctDisponible,
                semaforo,
                p.getEstado()
        );
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:read')")
  ```
- **Control RBAC:** Permite la lectura a perfiles operativos (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`).

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:**
  - Paginación estandarizada bajo `Pageable` de Spring Data (`page`, `size`, `sort`).
  - Uso de DTOs proyectados para evitar consultas redundantes de entidades completas.
- **CoE Rendimiento:**
  - Consultas indexadas mediante `uq_lineaopex_fase_activo` e índices sobre `id_fase`.
  - Transacciones de solo lectura `@Transactional(readOnly = true)` para optimizar el pool de conexiones Aurora.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Validación del algoritmo de cálculo de saldo disponible y asignación de semáforos verde, ámbar y rojo.
   - Manejo de casos límite: presupuesto base en 0 o montos consumidos superiores al techo base (saldo negativo).
2. **Pruebas de Integración (MockMvc + Testcontainers):**
   - Verificación del contrato REST y estructura JSON de paginación con HTTP 200 OK.
   - Verificación de rechazo con HTTP 403 Forbidden para tokens sin el scope requerido.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Endpoint REST** | `GET /presupuesto/lineas-fases` | Consulta paginada y filtrada para la consola. |
| **Controlador** | `ConsultaLineaOpexFaseController` | Exposición OpenAPI y control de scopes RBAC (`RN-GLO-002`). |
| **Servicio** | `ConsultaLineaOpexFaseServiceImpl` | Cálculo de disponibilidad financiera y semáforos (`RN-MAS-022`). |
| **Repositorio** | `LineaOpexFaseRepository` | Consulta JPA optimizada con proyección y paginación. |
| **Base de Datos** | `lineaopex_fase` | Tabla física en Aurora PostgreSQL con auditoría (`RN-GLO-001`). |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia:** Despliegue Rolling Update sin caída de servicio sobre clúster Amazon ECS Fargate.
- **Rollback:** Reversión transparente a la versión previa de la imagen Docker en ECR.

