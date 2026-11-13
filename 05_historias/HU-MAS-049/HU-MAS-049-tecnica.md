---
id: HU-MAS-049
title: "Especificación Técnica: Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-049 -- Especificación Técnica: Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/filtroPepBolsa`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST de consulta y filtrado multicriterio de **Bolsas Presupuestales PEP** para proyectos **CAPEX** en Más Despliegue. Expone capacidades optimizadas de lectura paginada sobre **Amazon Aurora PostgreSQL** (nodo Reader), resolviendo consultas complejas entre `bolsa_pep`, `subproyecto`, `fase`, `estacion` y `proyecto`:

1. **Consulta Multicriterio Paginada (`Pageable`):** Búsqueda combinada por filtros opcionales de Proyecto (`idProyecto`), Subproyecto (`idSubproyecto`), PEP 1 y PEP 2 con ordenamiento dinámico y paginación estándar Spring Data.
2. **Cálculo Algorítmico de Días Operativos:** Computación a nivel de base de datos o capa de servicio de la diferencia temporal:
   $$\text{diasOperativos} = \text{ChronoUnit.DAYS.between(LocalDate.now(), fechaProgramacion)}$$
3. **Catálogos en Cascada:** Endpoints auxiliares cacheados con Redis/Caffeine para alimentar los selectores de proyectos y subproyectos dependientes.
4. **Seguridad Stateless:** Validación estricta de Bearer Token JWT mediante Spring Security 6.3 verificando el scope granular `mas_despliegue:presupuesto:bolsa_pep:read`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(tblBolsasPep)"] -->|GET /api/v1/mas-despliegue/presupuesto/bolsas-pep| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ReadOnly ["Capa de Consulta Read-Only (@Transactional(readOnly = true))"]
        MS -->|1. Valida Scope mas_despliegue:presupuesto:bolsa_pep:read| Sec["Spring Security 6.3"]
        Sec -->|2. Invoca BolsaPepQueryService| Svc["BolsaPepQueryServiceImpl"]
        Svc -->|3. Ejecuta Query con Paginación y Joins| Repo["BolsaPepRepository"]
    end
    
    Repo -->|4. SELECT con CURRENT_DATE| DBReader[("Amazon Aurora PostgreSQL 15+<br>(Reader Replica)")]
    DBReader -->>Repo: Dataset de Bolsas PEP
    Repo -->>Svc: Page<BolsaPepView>
    Svc -->>MS: Page<BolsaPepResponseDto>
    MS -->>APIGW: HTTP 200 OK (JSON)
    APIGW -->>Client: Renderizado en MatTable
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material Data Tables | Grilla paginada reactiva con ordenamiento dinámico y componentes semafóricos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y Spring Data JPA. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Consulta optimizada sobre réplica de lectura con índices compuestos. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT y scopes granulares. |
| **Caché Distribuida** | AWS ElastiCache Redis / Spring Cache | Almacenamiento en memoria de catálogos maestros de proyectos y subproyectos. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:presupuesto:bolsa_pep:read`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_SUPERVISOR_FINANZAS`
  * `ROLE_GESTOR_INTEGRATEL`
  * `ROLE_GESTOR_MOVIL`
* **Claims JWT Evaluados:**
  * `iss`: Emisor verificado de AWS Cognito User Pool.
  * `custom:segmento`: Debe corresponder a `"MAS_DESPLIEGUE"`.
  * `custom:tipo_financiamiento`: Debe incluir o permitir `"CAPEX"`.

### 2.2 Configuración de Seguridad en Spring Boot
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
                .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/presupuesto/bolsas-pep/**")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:read")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 3. Contratos de Interfaz REST (OpenAPI 3.0 / YAML Canónico)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto y Bolsas PEP CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue para consulta y filtrado de Bolsas PEP.
paths:
  /api/v1/mas-despliegue/presupuesto/bolsas-pep:
    get:
      summary: Consultar bolsas PEP CAPEX con filtros multicriterio
      description: Retorna el inventario paginado de bolsas PEP calculando en caliente los días operativos restantes.
      operationId: getBolsasPep
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:bolsa_pep:read
      parameters:
        - name: idProyecto
          in: query
          required: false
          schema:
            type: integer
          example: 12
        - name: idSubproyecto
          in: query
          required: false
          schema:
            type: integer
          example: 45
        - name: pep1
          in: query
          required: false
          schema:
            type: string
          example: "P-00045612"
        - name: pep2
          in: query
          required: false
          schema:
            type: string
          example: "P-00045612-01"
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
        - name: sort
          in: query
          required: false
          schema:
            type: string
            default: "fechaProgramacion,desc"
      responses:
        '200':
          description: Consulta exitosa de bolsas PEP.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageBolsaPepResponseDto'
        '401':
          description: No autenticado o token expirado.
        '403':
          description: Acceso denegado por falta de scope o permisos insuficientes.
        '500':
          description: Error interno en base de datos.

  /api/v1/mas-despliegue/presupuesto/bolsas-pep/proyectos:
    get:
      summary: Catálogo de macroproyectos CAPEX para filtro
      operationId: getProyectosBolsaPep
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:bolsa_pep:read
      responses:
        '200':
          description: Lista de proyectos activos.
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/ProyectoComboDto'

  /api/v1/mas-despliegue/presupuesto/bolsas-pep/subproyectos:
    get:
      summary: Catálogo de subproyectos dependientes por macroproyecto
      operationId: getSubproyectosBolsaPep
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:bolsa_pep:read
      parameters:
        - name: idProyecto
          in: query
          required: false
          schema:
            type: integer
      responses:
        '200':
          description: Lista de subproyectos dependientes.
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/SubproyectoComboDto'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:bolsa_pep:read: Lectura de Bolsas PEP CAPEX.

  schemas:
    PageBolsaPepResponseDto:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/BolsaPepResponseDto'
        totalElements:
          type: integer
          example: 154
        totalPages:
          type: integer
          example: 8
        size:
          type: integer
          example: 20
        number:
          type: integer
          example: 0

    BolsaPepResponseDto:
      type: object
      properties:
        idBolsa:
          type: integer
          example: 1045
        proyectoDesc:
          type: string
          example: "PLAN MOVIL 2026"
        subProyectoDesc:
          type: string
          example: "DESPLIEGUE 5G LIMA"
        estacionDesc:
          type: string
          example: "TORRE MOVIL"
        faseDesc:
          type: string
          example: "2026"
        pep1:
          type: string
          example: "P-00045612-01-01"
        pep2:
          type: string
          nullable: true
          example: "P-00045612-01-02"
        fechaProgramacion:
          type: string
          format: date
          example: "2026-12-31"
        estado:
          type: integer
          example: 1
        estadoDesc:
          type: string
          example: "ACTIVO"
        diasOperativos:
          type: integer
          example: 50
        tipoPep:
          type: string
          example: "MAT Y MO"
        usuarioRegistro:
          type: string
          example: "carlos.alvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-01-15T10:30:00Z"

    ProyectoComboDto:
      type: object
      properties:
        idProyecto:
          type: integer
          example: 12
        proyectoDesc:
          type: string
          example: "PLAN MOVIL 2026"

    SubproyectoComboDto:
      type: object
      properties:
        idSubproyecto:
          type: integer
          example: 45
        subProyectoDesc:
          type: string
          example: "DESPLIEGUE 5G LIMA"
```

---

## 4. Modelos de Datos DTOs (Java 21 Records / Lombok)

```java
package com.telefonica.gesosis.obras.dto.response;

import java.time.LocalDate;
import java.time.Instant;

public record BolsaPepResponseDto(
    Integer idBolsa,
    String proyectoDesc,
    String subProyectoDesc,
    String estacionDesc,
    String faseDesc,
    String pep1,
    String pep2,
    LocalDate fechaProgramacion,
    Integer estado,
    String estadoDesc,
    Long diasOperativos,
    String tipoPep,
    String usuarioRegistro,
    Instant fechaRegistro
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

public record ProyectoComboDto(
    Integer idProyecto,
    String proyectoDesc
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

public record SubproyectoComboDto(
    Integer idSubproyecto,
    String subProyectoDesc
) {}
```

---

## 5. Entidades JPA y Esquema DDL de Base de Datos (PostgreSQL)

### 5.1 Entidad JPA `BolsaPepEntity`
```java
package com.telefonica.gesosis.obras.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.LocalDate;
import java.time.Instant;

@Entity
@Table(name = "bolsa_pep")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class BolsaPepEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_bolsa")
    private Integer idBolsa;

    @Column(name = "pep1", length = 50, nullable = false)
    private String pep1;

    @Column(name = "pep2", length = 50)
    private String pep2;

    @Column(name = "id_subproyecto", nullable = false)
    private Integer idSubproyecto;

    @Column(name = "id_fase", nullable = false)
    private Integer idFase;

    @Column(name = "id_estacion", nullable = false)
    private Integer idEstacion;

    @Column(name = "fecha_programacion", nullable = false)
    private LocalDate fechaProgramacion;

    @Column(name = "estado", nullable = false)
    private Integer estado; // 1: Activo, 2: Inactivo

    @Column(name = "tipo_pep", length = 20, nullable = false)
    private String tipoPep; // 'MAT', 'MO', 'MAT Y MO'

    @Column(name = "usuario_registro", length = 50, nullable = false)
    private String usuarioRegistro;

    @Column(name = "fecha_registro", nullable = false)
    private Instant fechaRegistro;

    @Column(name = "usuario_cancela", length = 50)
    private String usuarioCancela;

    @Column(name = "fecha_cancela")
    private Instant fechaCancela;
}
```

### 5.2 Esquema DDL Relacional (Amazon Aurora PostgreSQL 15+)
```sql
CREATE TABLE IF NOT EXISTS bolsa_pep (
    id_bolsa SERIAL PRIMARY KEY,
    pep1 VARCHAR(50) NOT NULL,
    pep2 VARCHAR(50),
    id_subproyecto INT NOT NULL,
    id_fase INT NOT NULL,
    id_estacion INT NOT NULL,
    fecha_programacion DATE NOT NULL,
    estado INT NOT NULL DEFAULT 1, -- 1: Activo, 2: Inactivo
    tipo_pep VARCHAR(20) NOT NULL, -- MAT, MO, MAT Y MO
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_cancela VARCHAR(50),
    fecha_cancela TIMESTAMPTZ,
    CONSTRAINT fk_bolsa_subproyecto FOREIGN KEY (id_subproyecto) REFERENCES subproyecto(id_subproyecto),
    CONSTRAINT fk_bolsa_fase FOREIGN KEY (id_fase) REFERENCES fase(id_fase),
    CONSTRAINT fk_bolsa_estacion FOREIGN KEY (id_estacion) REFERENCES estacion(id_estacion)
);

CREATE INDEX IF NOT EXISTS idx_bolsa_pep_subproyecto ON bolsa_pep(id_subproyecto, id_fase, id_estacion);
CREATE INDEX IF NOT EXISTS idx_bolsa_pep1 ON bolsa_pep(pep1);
CREATE INDEX IF NOT EXISTS idx_bolsa_fecha_prog ON bolsa_pep(fecha_programacion);
```

---

## 6. Lógica Transaccional y Reglas de Negocio en Capa de Servicio

```java
package com.telefonica.gesosis.obras.service.impl;

import com.telefonica.gesosis.obras.dto.response.BolsaPepResponseDto;
import com.telefonica.gesosis.obras.repository.BolsaPepRepository;
import com.telefonica.gesosis.obras.service.BolsaPepQueryService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.time.temporal.ChronoUnit;

@Slf4j
@Service
@RequiredArgsConstructor
public class BolsaPepQueryServiceImpl implements BolsaPepQueryService {

    private final BolsaPepRepository bolsaPepRepository;

    @Override
    @Transactional(readOnly = true)
    public Page<BolsaPepResponseDto> getBolsasPep(
            Integer idProyecto, Integer idSubproyecto, String pep1, String pep2, Pageable pageable) {
        log.info("Consultando Bolsas PEP - Filtros: idProyecto={}, idSubproyecto={}, pep1={}, pep2={}",
                idProyecto, idSubproyecto, pep1, pep2);

        LocalDate hoy = LocalDate.now();

        return bolsaPepRepository.findBolsasWithFilters(idProyecto, idSubproyecto, pep1, pep2, pageable)
            .map(row -> {
                long diasOperativos = ChronoUnit.DAYS.between(hoy, row.getFechaProgramacion());
                String estadoDesc = row.getEstado() == 1 ? "ACTIVO" : "INACTIVO";

                return new BolsaPepResponseDto(
                    row.getIdBolsa(),
                    row.getProyectoDesc(),
                    row.getSubProyectoDesc(),
                    row.getEstacionDesc(),
                    row.getFaseDesc(),
                    row.getPep1(),
                    row.getPep2(),
                    row.getFechaProgramacion(),
                    row.getEstado(),
                    estadoDesc,
                    diasOperativos,
                    row.getTipoPep(),
                    row.getUsuarioRegistro(),
                    row.getFechaRegistro()
                );
            });
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC (ROLE_ANALISTA_GETEC)
    participant UI as Consola Bolsas PEP (Angular 18+)
    participant MS as ms-obras-mas-despliegue (Spring Boot 3)
    participant Cache as Redis (ElastiCache)
    participant DB as Amazon Aurora PostgreSQL (Reader)

    Analista->>UI: 1. Ingresa a /presupuesto/bolsas-pep
    UI->>MS: 2. GET /proyectos (Cargar combo Proyecto)
    MS->>Cache: 3. Consulta proyectos en caché
    Cache-->>MS: 4. Retorna proyectos
    MS-->>UI: 5. Renderiza cboFiltroProyecto
    
    Analista->>UI: 6. Selecciona Proyecto y pulsa "Filtrar"
    UI->>MS: 7. GET /bolsas-pep?idProyecto=12&page=0&size=20
    MS->>MS: 8. Valida scope mas_despliegue:presupuesto:bolsa_pep:read
    MS->>DB: 9. SELECT b.*, (b.fecha_programacion - CURRENT_DATE) FROM bolsa_pep b ...
    DB-->>MS: 10. Dataset paginado
    MS->>MS: 11. Mapea BolsaPepResponseDto calculando Días Operativos
    MS-->>UI: 12. HTTP 200 OK (PageBolsaPepResponseDto)
    UI->>UI: 13. Renderiza tblBolsasPep aplicando semáforo de días operativos
    UI->>Analista: 14. Exhibe grilla y toast MSG-MAS-SUC-049
```

---

## 8. Pruebas Automatizadas y Estrategia de Testing (TDD)

```java
package com.telefonica.gesosis.obras.service;

import com.telefonica.gesosis.obras.dto.response.BolsaPepResponseDto;
import com.telefonica.gesosis.obras.repository.BolsaPepProjection;
import com.telefonica.gesosis.obras.repository.BolsaPepRepository;
import com.telefonica.gesosis.obras.service.impl.BolsaPepQueryServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;

import java.time.Instant;
import java.time.LocalDate;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class BolsaPepQueryServiceTest {

    @Mock private BolsaPepRepository bolsaPepRepository;
    @InjectMocks private BolsaPepQueryServiceImpl queryService;

    @Test
    @DisplayName("Debe consultar bolsas y calcular días operativos positivos para bolsa vigente")
    void testGetBolsasPepCalculoDiasOperativos() {
        LocalDate fechaFutura = LocalDate.now().plusDays(45);

        BolsaPepProjection proj = new BolsaPepProjection() {
            public Integer getIdBolsa() { return 100; }
            public String getProyectoDesc() { return "PLAN MOVIL 2026"; }
            public String getSubProyectoDesc() { return "5G LIMA"; }
            public String getEstacionDesc() { return "TORRE"; }
            public String getFaseDesc() { return "2026"; }
            public String getPep1() { return "P-123"; }
            public String getPep2() { return null; }
            public LocalDate getFechaProgramacion() { return fechaFutura; }
            public Integer getEstado() { return 1; }
            public String getTipoPep() { return "MAT"; }
            public String getUsuarioRegistro() { return "analista"; }
            public Instant getFechaRegistro() { return Instant.now(); }
        };

        when(bolsaPepRepository.findBolsasWithFilters(eq(1), any(), any(), any(), any()))
            .thenReturn(new PageImpl<>(List.of(proj)));

        Page<BolsaPepResponseDto> page = queryService.getBolsasPep(1, null, null, null, PageRequest.of(0, 10));

        assertThat(page.getTotalElements()).isEqualTo(1);
        BolsaPepResponseDto item = page.getContent().get(0);
        assertThat(item.diasOperativos()).isEqualTo(45L);
        assertThat(item.estadoDesc()).isEqualTo("ACTIVO");
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas CloudWatch

### 9.1 Logging Estructurado en Formato JSON
```json
{
  "timestamp": "2026-11-11T15:45:00.050Z",
  "level": "INFO",
  "logger": "com.telefonica.gesosis.obras.service.impl.BolsaPepQueryServiceImpl",
  "message": "Consulta de Bolsas PEP ejecutada exitosamente. Total registros: 154",
  "context": {
    "usuario": "carlos.alvarado",
    "idProyecto": 12,
    "page": 0,
    "size": 20,
    "executionTimeMs": 35
  }
}
```

### 9.2 Métricas de CloudWatch
| Métrica | Namespace | Tipo | Propósito |
|---|---|---|---|
| `BolsaPepQueryCount` | `GESOSIS/MasDespliegue/Presupuesto` | Counter | Número de consultas ejecutadas a la consola de Bolsas PEP. |
| `BolsaPepExpiredWarningCount` | `GESOSIS/MasDespliegue/Presupuesto` | Counter | Número de bolsas consultadas con días operativos $\le 0$. |
| `BolsaPepQueryLatency` | `GESOSIS/MasDespliegue/Presupuesto` | Latency (p95, p99) | Latencia de lectura paginada en Aurora PostgreSQL. |

---

## 10. Trazabilidad y Dependencias de Arquitectura

* **Componente Invocador:** `Consola de Bolsas PEP` (Angular 18+).
* **Módulo Base:** [`Configuración y Datos Maestros (HU-MAS-010)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md).
* **Módulos Sucesores:**
  * [`Registro Unitario de Bolsa PEP (HU-MAS-050)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-050/HU-MAS-050.md)
  * [`Carga Masiva Excel de Bolsas PEP (HU-MAS-051)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-051/HU-MAS-051.md)
  * [`Inactivación Lógica de Bolsa PEP (HU-MAS-052)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-052/HU-MAS-052.md)
* **Flujo Maestro:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md).

