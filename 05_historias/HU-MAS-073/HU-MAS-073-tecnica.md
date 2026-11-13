# HU-MAS-073: Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP
## Especificación Técnica de Software (SDD)

---

## 1. Resumen de Arquitectura y Stack Tecnológico

La presente especificación técnica define el diseño y la implementación de la consola de supervisión presupuestaria y consulta consolidada de métricas financieras de elementos PEP 1 para proyectos de inversión (**CAPEX**) en Más Despliegue.

```mermaid
flowchart LR
    A["Cliente SPA<br>(Angular 18+ Material / Signals)"] -->|HTTPS / REST| B["AWS API Gateway / ALB"]
    B -->|OAuth2 Bearer JWT| C["ms-obras-mas-despliegue<br>(Spring Boot 3.3.x / Java 21 LTS)"]
    C -->|JDBC HikariCP| D[("Amazon Aurora PostgreSQL<br>(Multi-AZ Serverless v2)")]
    C -->|Micrometer Metrics| E["AWS CloudWatch / Prometheus"]
    F["Sincronizador Batch SAP PS"] -.->|ETL / Eventos CDC| D
```

### 1.1 Ficha Técnica de Arquitectura Target
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Framework Backend:** Spring Boot 3.3.x / Java 21 LTS (Spring MVC, Spring Data JPA, Spring Security OAuth2 Resource Server, Micrometer Metrics).
* **Framework Frontend:** Angular 18+ (Standalone Components, Angular Material Data Table, Signals Store, Semáforos de Disponibilidad).
* **Base de Datos:** PostgreSQL 16+ en Amazon Aurora Multi-AZ Serverless v2.
* **Control de Migraciones DDL:** Flyway.
* **Seguridad:** OAuth2 Resource Server con validación de JWT emitidos por AWS Cognito / Keycloak, evaluando el scope `mas_despliegue:presupuesto:margen_pep:read`.

---

## 2. Modelo de Datos Físico (PostgreSQL DDL / Aurora)

El esquema `presupuesto` contiene la tabla de configuración interna `pep1_margen` y la tabla de réplica sincronizada desde SAP PS `sap_fija`. Se define además una vista analítica `v_saldos_sap_pep1_margen` para optimizar la consulta y el cálculo de la regla `RN-MAS-013`.

```sql
-- DDL de Migración Flyway: V1.73__create_margen_pep_and_view.sql
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Tabla de Configuración de Margen de Maniobra HubLean
CREATE TABLE IF NOT EXISTS presupuesto.pep1_margen (
    id_pep_margen BIGSERIAL PRIMARY KEY,
    pep1 VARCHAR(50) NOT NULL,
    pep2 VARCHAR(50),
    margen NUMERIC(15,2) DEFAULT 0.00 NOT NULL,
    tipo VARCHAR(30) DEFAULT 'SIN TIPO' NOT NULL,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    id_usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uk_pep1_margen_pep1 UNIQUE (pep1),
    CONSTRAINT chk_pep1_margen_tipo CHECK (tipo IN ('ESTÁNDAR', 'EXCEPCIÓN', 'SIN TIPO', 'ESPECIAL'))
);

-- Tabla de Réplica / Sincronización WBS SAP PS
CREATE TABLE IF NOT EXISTS presupuesto.sap_fija (
    pep1 VARCHAR(50) PRIMARY KEY,
    presupuesto NUMERIC(15,2),
    monto_real NUMERIC(15,2) DEFAULT 0.00 NOT NULL,
    comprometido NUMERIC(15,2) DEFAULT 0.00 NOT NULL,
    planresord NUMERIC(15,2) DEFAULT 0.00 NOT NULL,
    disponible NUMERIC(15,2),
    fecha_sincronizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);

-- Índices de Rendimiento Operativo
CREATE INDEX IF NOT EXISTS idx_pep1_margen_pep1_pep2 
    ON presupuesto.pep1_margen (pep1, pep2);

CREATE INDEX IF NOT EXISTS idx_sap_fija_disponible 
    ON presupuesto.sap_fija (disponible);

-- Vista Analítica para Supervisión Consolidada
CREATE OR REPLACE VIEW presupuesto.v_saldos_sap_pep1_margen AS
SELECT 
    m.id_pep_margen,
    m.pep1,
    m.pep2,
    s.presupuesto,
    COALESCE(s.monto_real, 0.00) AS monto_real,
    COALESCE(s.comprometido, 0.00) AS comprometido,
    COALESCE(s.planresord, 0.00) AS planresord,
    s.disponible,
    COALESCE(m.margen, 0.00) AS margen,
    CASE 
        WHEN s.disponible IS NOT NULL THEN (s.disponible + COALESCE(m.margen, 0.00))
        ELSE NULL 
    END AS monto_temporal_proyectado,
    m.tipo,
    s.fecha_sincronizacion
FROM presupuesto.pep1_margen m
LEFT JOIN presupuesto.sap_fija s ON m.pep1 = s.pep1;
```

---

## 3. Contratos de Interfaz REST (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Supervisión de Métricas Financieras y Margen PEP - Más Despliegue
  version: 1.0.0
  description: Endpoint REST para la consulta consolidada, paginada y filtrada de saldos SAP WBS y margen de maniobra HubLean.
paths:
  /api/v1/mas-despliegue/presupuesto/margen-pep:
    get:
      summary: Consulta paginada y filtrada de métricas financieras de elementos PEP 1
      operationId: listarSaldosMargenPep
      tags:
        - Supervisión Margen PEP
      security:
        - BearerAuth: ["mas_despliegue:presupuesto:margen_pep:read"]
      parameters:
        - name: pep1
          in: query
          required: false
          schema:
            type: string
          description: Filtro alfanumérico por código de elemento PEP 1
        - name: pep2
          in: query
          required: false
          schema:
            type: string
          description: Filtro alfanumérico por código de elemento PEP 2
        - name: tipo
          in: query
          required: false
          schema:
            type: string
          description: Filtro por categoría operativa de margen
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
            default: "pep1,asc"
      responses:
        '200':
          description: Métricas financieras y saldos obtenidos satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginatedResponseSaldoMargenPep'
        '401':
          $ref: '#/components/responses/401Unauthorized'
        '403':
          $ref: '#/components/responses/403Forbidden'

components:
  schemas:
    SaldoMargenPepResponse:
      type: object
      properties:
        idPepMargen:
          type: integer
          example: 101
        pep1:
          type: string
          example: "P-2026-001"
        pep2:
          type: string
          example: "P-2026-001-A"
        presupuesto:
          type: number
          format: double
          nullable: true
          example: 250000.00
        real:
          type: number
          format: double
          example: 120000.00
        comprometido:
          type: number
          format: double
          example: 80000.00
        planresord:
          type: number
          format: double
          example: 10000.00
        disponibleSap:
          type: number
          format: double
          nullable: true
          example: 40000.00
        margen:
          type: number
          format: double
          example: 15000.00
        montoTemporalProyectado:
          type: number
          format: double
          nullable: true
          example: 55000.00
        tipo:
          type: string
          example: "ESTÁNDAR"
        semaforoDisponibilidad:
          type: string
          enum: [VERDE, AMBAR, ROJO, SIN_SAP]
          example: "VERDE"
        fechaSincronizacion:
          type: string
          format: date-time
          nullable: true
          example: "2026-11-11T05:30:00Z"

    PaginatedResponseSaldoMargenPep:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SaldoMargenPepResponse'
        totalElements:
          type: integer
          example: 84
        totalPages:
          type: integer
          example: 5
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 20
```

---

## 4. Lógica de Dominio y Validaciones de Negocio (Spring Boot 3 / Java 21)

### 4.1 Record DTO de Salida y Cálculo Dinámico
```java
package com.telefonica.masdespliegue.presupuesto.domain.dto;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.OffsetDateTime;

public record SaldoMargenPepResponseDTO(
    Long idPepMargen,
    String pep1,
    String pep2,
    BigDecimal presupuesto,
    BigDecimal real,
    BigDecimal comprometido,
    BigDecimal planresord,
    BigDecimal disponibleSap,
    BigDecimal margen,
    BigDecimal montoTemporalProyectado,
    String tipo,
    SemaforoDisponibilidad semaforoDisponibilidad,
    OffsetDateTime fechaSincronizacion
) {
    public enum SemaforoDisponibilidad {
        VERDE, AMBAR, ROJO, SIN_SAP
    }

    public static SemaforoDisponibilidad calcularSemaforo(BigDecimal presupuesto, BigDecimal proyectado) {
        if (proyectado == null) return SemaforoDisponibilidad.SIN_SAP;
        if (proyectado.compareTo(BigDecimal.ZERO) <= 0) return SemaforoDisponibilidad.ROJO;
        if (presupuesto != null && presupuesto.compareTo(BigDecimal.ZERO) > 0) {
            BigDecimal ratio = proyectado.divide(presupuesto, 4, RoundingMode.HALF_UP);
            if (ratio.compareTo(new BigDecimal("0.15")) <= 0) return SemaforoDisponibilidad.AMBAR;
        }
        return SemaforoDisponibilidad.VERDE;
    }
}
```

### 4.2 Repositorio Spring Data JPA
```java
package com.telefonica.masdespliegue.presupuesto.domain.repository;

import com.telefonica.masdespliegue.presupuesto.domain.entity.VistaSaldoMargenPep;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

@Repository
public interface VistaSaldoMargenPepRepository extends JpaRepository<VistaSaldoMargenPep, Long> {

    @Query("""
        SELECT v FROM VistaSaldoMargenPep v
        WHERE (:pep1 IS NULL OR UPPER(v.pep1) LIKE CONCAT('%', UPPER(:pep1), '%'))
          AND (:pep2 IS NULL OR UPPER(v.pep2) LIKE CONCAT('%', UPPER(:pep2), '%'))
          AND (:tipo IS NULL OR v.tipo = :tipo)
    """)
    Page<VistaSaldoMargenPep> buscarSaldosConFiltro(
        @Param("pep1") String pep1,
        @Param("pep2") String pep2,
        @Param("tipo") String tipo,
        Pageable pageable
    );
}
```

### 4.3 Servicio de Aplicación (`RN-MAS-013`)
```java
package com.telefonica.masdespliegue.presupuesto.application.service;

import com.telefonica.masdespliegue.presupuesto.domain.dto.SaldoMargenPepResponseDTO;
import com.telefonica.masdespliegue.presupuesto.domain.repository.VistaSaldoMargenPepRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@RequiredArgsConstructor
@Slf4j
public class SaldoMargenPepService {

    private final VistaSaldoMargenPepRepository repository;

    @Transactional(readOnly = true)
    public Page<SaldoMargenPepResponseDTO> consultarSaldosMargen(String pep1, String pep2, String tipo, Pageable pageable) {
        log.info("Consultando saldos SAP y margen PEP con filtros: pep1={}, pep2={}, tipo={}", pep1, pep2, tipo);
        
        return repository.buscarSaldosConFiltro(pep1, pep2, tipo, pageable)
            .map(entity -> new SaldoMargenPepResponseDTO(
                entity.getIdPepMargen(),
                entity.getPep1(),
                entity.getPep2(),
                entity.getPresupuesto(),
                entity.getMontoReal(),
                entity.getComprometido(),
                entity.getPlanresord(),
                entity.getDisponible(),
                entity.getMargen(),
                entity.getMontoTemporalProyectado(), // RN-MAS-013: Calculado en vista o service
                entity.getTipo(),
                SaldoMargenPepResponseDTO.calcularSemaforo(entity.getPresupuesto(), entity.getMontoTemporalProyectado()),
                entity.getFechaSincronizacion()
            ));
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
    participant Ctrl as MargenPepController
    participant Svc as SaldoMargenPepService
    participant Repo as VistaSaldoMargenPepRepository
    participant DB as PostgreSQL Aurora Serverless v2

    Operador->>UI: 1. Accede a /presupuesto/margen-pep o digita filtro PEP1="P-2026"
    UI->>Gateway: 2. GET /api/v1/mas-despliegue/presupuesto/margen-pep?pep1=P-2026 + Bearer JWT
    Gateway->>Gateway: 3. Valida JWT y scope "mas_despliegue:presupuesto:margen_pep:read"
    Gateway->>Ctrl: 4. Enruta petición al controlador
    Ctrl->>Svc: 5. consultarSaldosMargen("P-2026", null, null, pageable)
    Svc->>Repo: 6. buscarSaldosConFiltro(...)
    Repo->>DB: 7. SELECT sobre v_saldos_sap_pep1_margen
    DB-->>Repo: 8. Dataset paginado
    Repo-->>Svc: 9. Page de VistaSaldoMargenPep
    Svc->>Svc: 10. Mapea DTOs y calcula semáforo de disponibilidad
    Svc-->>Ctrl: 11. Page de SaldoMargenPepResponseDTO
    Ctrl-->>Gateway: 12. HTTP 200 OK + PaginatedResponseDTO
    Gateway-->>UI: 13. HTTP 200 OK + JSON
    UI->>UI: 14. Renderiza tabla con formato moneda y badges de semáforo
    UI->>Operador: 15. Grilla actualizada y emite MSG-MAS-SUC-073
```

---

## 6. Seguridad, Autenticación y Autorización

```java
@Configuration
@EnableWebSecurity
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(AbstractHttpConfigurer::disable)
            .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/presupuesto/margen-pep/**")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:margen_pep:read")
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
  * `presupuesto_consulta_saldos_total`: Contador de invocaciones de consulta.
  * `http_server_requests_seconds{uri="/margen-pep"}`: Tiempo de respuesta del endpoint.
* **Logging Estructurado JSON:**
  * Inyección contextual en MDC: `traceId`, `spanId`, `usuario`, `pep1Consultado`.

---

## 8. Estrategia de Pruebas Automatizadas

| Nivel de Prueba | Alcance y Herramientas | Aseveraciones Clave |
| :--- | :--- | :--- |
| **Unitarias** | JUnit 5 en `SaldoMargenPepServiceTest` | Validación de cálculo de semáforo y proyección de margen. |
| **Integración REST** | `@SpringBootTest` + `MockMvc` + Testcontainers | Retorno de 200 OK paginado y filtro por PEP1. |
| **Componentes UI** | Jasmine / Karma en Angular | Renderizado de etiquetas "SIN PRESUPUESTO" y colores semáforo. |

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

```json
{
  "type": "https://api.telefonica.com/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: no cuenta con privilegios para configurar Margen PEP.",
  "instance": "/api/v1/mas-despliegue/presupuesto/margen-pep",
  "code": "MSG-MAS-MAR-002"
}
```

---

## 10. Plan de Despliegue y Consideraciones de Transición

1. **Pipeline CI/CD:** GitLab CI / GitHub Actions con pruebas de integración contra PostgreSQL contenedorizado.
2. **Flyway Migration:** Despliegue del DDL de la vista materializada `v_saldos_sap_pep1_margen` antes de habilitar el pod backend.
3. **Rollback Plan:** Reversión transparente mediante script de eliminación de vista sin afectación sobre tablas transaccionales de obra.

