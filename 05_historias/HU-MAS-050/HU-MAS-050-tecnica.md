---
id: HU-MAS-050
title: "Especificación Técnica: Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-050 -- Especificación Técnica: Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/savePepBol`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para el alta interactiva de nuevas **Bolsas Presupuestales PEP** vinculadas a inversiones **CAPEX** en Más Despliegue. Expone un endpoint de mutación que genera y persiste de forma atómica en **Amazon Aurora PostgreSQL** (nodo Writer) la matriz cartesiana de asignaciones para un elemento PEP 1:

1. **Expansión Cartesiana Transaccional:** A partir de un único código PEP 1, expande y persiste todas las combinaciones posibles resultantes de:
   $$\text{Registros a Persistir} = \{(s, f, e) \mid s \in \text{subproyectos}, f \in \text{fases}, e \in \text{estaciones}\}$$
2. **Validación de Duplicidad en Lote:** Antes de ejecutar el batch de inserción, ejecuta una verificación de clave única de negocio sobre la tabla `bolsa_pep` (`pep1`, `id_subproyecto`, `id_fase`, `id_estacion`, `estado = 1`), abortando la transacción si alguna combinatoria ya se encuentra activa (`MSG-MAS-PEP-009`).
3. **Consistencia ACID Estricta:** Ejecuta la operación bajo nivel de aislamiento `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`, garantizando que el lote completo se persista o se revierta en su totalidad ante fallos.
4. **Seguridad Stateless:** Protección del recurso mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:write')")`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlRegistroBolsaPep)"] -->|POST /api/v1/mas-despliegue/presupuesto/bolsas-pep| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. Validación de Duplicidad en Lote| CheckDup["SELECT COUNT(*) FROM bolsa_pep WHERE estado = 1"]
        CheckDup -->|Si count > 0 -> Rollback| ErrDup["Throw DuplicateResourceException (MSG-MAS-PEP-009)"]
        CheckDup -->|Si count == 0 -> Proceder| Matrix["2. Generar Producto Cartesiano (Subproyectos x Fases x Estaciones)"]
        Matrix -->|3. Batch Insert con estado=1 y usuario_registro| BatchInsert["Repository batchInsert(bolsaPepList)"]
    end
    
    BatchInsert -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|CrearBolsaPepResponseDto (201 Created)| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / MatDialog & MatSelect Multi | Formulario reactivo modal con selección múltiple y validadores en tiempo real. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y persistencia batch. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Inserción en lote (`saveAll`) con control transaccional estricto y claves foráneas validadas. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de claims y scopes granulares. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:presupuesto:bolsa_pep:write`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`
* **Claims JWT Evaluados:**
  * `iss`: Emisor verificado de AWS Cognito User Pool.
  * `sub` / `preferred_username`: Identificador unívoco del analista para auditoría inmutable.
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
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/presupuesto/bolsas-pep")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:write")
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
  title: API de Creación y Formalización de Bolsas PEP CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue para alta interactiva unitaria de bolsas PEP con asignación múltiple.
paths:
  /api/v1/mas-despliegue/presupuesto/bolsas-pep:
    post:
      summary: Registrar interactivamente una nueva bolsa PEP con asignaciones múltiples
      description: |
        Genera el producto cartesiano entre subproyectos, fases y estaciones técnicas,
        valida la ausencia de duplicados activos y persiste en bloque en bolsa_pep.
      operationId: crearBolsaPep
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:bolsa_pep:write
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearBolsaPepRequestDto'
      responses:
        '201':
          description: Bolsa PEP y combinatorias registradas exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CrearBolsaPepResponseDto'
        '400':
          description: Datos de entrada inválidos o campos obligatorios faltantes.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '403':
          description: Acceso denegado por privilegios insuficientes.
        '409':
          description: Conflicto por combinatoria de bolsa PEP ya registrada y activa.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '500':
          description: Error interno de procesamiento transaccional en base de datos.

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:bolsa_pep:write: Alta y mutación de Bolsas PEP CAPEX.

  schemas:
    CrearBolsaPepRequestDto:
      type: object
      required:
        - pep1
        - idProyecto
        - subproyectos
        - fases
        - estaciones
        - fechaProgramacion
        - tipoPep
      properties:
        pep1:
          type: string
          example: "P-2026-01-9988"
        pep2:
          type: string
          nullable: true
          example: null
        idProyecto:
          type: integer
          example: 12
        subproyectos:
          type: array
          items:
            type: integer
          minItems: 1
          example: [101, 102]
        fases:
          type: array
          items:
            type: integer
          minItems: 1
          example: [2026]
        estaciones:
          type: array
          items:
            type: integer
          minItems: 1
          example: [5, 8]
        fechaProgramacion:
          type: string
          format: date
          example: "2026-12-31"
        tipoPep:
          type: string
          enum: [MAT, MO, MAT Y MO]
          example: "MO"

    CrearBolsaPepResponseDto:
      type: object
      properties:
        success:
          type: boolean
          example: true
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-050"
        mensaje:
          type: string
          example: "La bolsa PEP P-2026-01-9988 y sus asignaciones fueron registradas exitosamente."
        pep1:
          type: string
          example: "P-2026-01-9988"
        totalRegistrosCreados:
          type: integer
          example: 4
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T15:50:00Z"

    ErrorResponseDto:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-MAS-PEP-009"
        mensaje:
          type: string
          example: "La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."
        timestamp:
          type: string
          format: date-time
```

---

## 4. Modelos de Datos DTOs (Java 21 Records / Lombok)

```java
package com.telefonica.gesosis.obras.dto.request;

import jakarta.validation.constraints.Future;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import java.time.LocalDate;
import java.util.List;

public record CrearBolsaPepRequestDto(
    @NotBlank(message = "El código PEP 1 es obligatorio")
    String pep1,

    String pep2,

    @NotNull(message = "El proyecto es obligatorio")
    Integer idProyecto,

    @NotEmpty(message = "Debe seleccionar al menos un subproyecto")
    List<Integer> subproyectos,

    @NotEmpty(message = "Debe seleccionar al menos una fase")
    List<Integer> fases,

    @NotEmpty(message = "Debe seleccionar al menos una estación")
    List<Integer> estaciones,

    @NotNull(message = "La fecha de programación es obligatoria")
    @Future(message = "La fecha de programación debe ser estrictamente futura")
    LocalDate fechaProgramacion,

    @NotBlank(message = "El tipo de área / PEP es obligatorio")
    String tipoPep
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

import java.time.Instant;

public record CrearBolsaPepResponseDto(
    boolean success,
    String codigoMensaje,
    String mensaje,
    String pep1,
    int totalRegistrosCreados,
    Instant timestamp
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
    private String tipoPep; // MAT, MO, MAT Y MO

    @Column(name = "usuario_registro", length = 50, nullable = false)
    private String usuarioRegistro;

    @Column(name = "fecha_registro", nullable = false)
    private Instant fechaRegistro;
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

CREATE UNIQUE INDEX IF NOT EXISTS uq_bolsa_pep_activa 
ON bolsa_pep(pep1, id_subproyecto, id_fase, id_estacion) 
WHERE estado = 1;
```

---

## 6. Lógica Transaccional y Reglas de Negocio en Capa de Servicio

```java
package com.telefonica.gesosis.obras.service.impl;

import com.telefonica.gesosis.obras.dto.request.CrearBolsaPepRequestDto;
import com.telefonica.gesosis.obras.dto.response.CrearBolsaPepResponseDto;
import com.telefonica.gesosis.obras.entity.BolsaPepEntity;
import com.telefonica.gesosis.obras.exception.DuplicateResourceException;
import com.telefonica.gesosis.obras.repository.BolsaPepRepository;
import com.telefonica.gesosis.obras.service.CrearBolsaPepService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class CrearBolsaPepServiceImpl implements CrearBolsaPepService {

    private final BolsaPepRepository bolsaPepRepository;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public CrearBolsaPepResponseDto registrarBolsaPep(CrearBolsaPepRequestDto request) {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando registro de Bolsa PEP: {} por usuario: {}", request.pep1(), username);

        List<BolsaPepEntity> entidadesAGuardar = new ArrayList<>();
        Instant ahora = Instant.now();

        // 1. Expansión cartesiana y validación de duplicidad
        for (Integer idSubproyecto : request.subproyectos()) {
            for (Integer idFase : request.fases()) {
                for (Integer idEstacion : request.estaciones()) {
                    boolean existe = bolsaPepRepository.existsByPep1AndIdSubproyectoAndIdFaseAndIdEstacionAndEstado(
                        request.pep1(), idSubproyecto, idFase, idEstacion, 1
                    );
                    if (existe) {
                        log.warn("Colisión de Bolsa PEP duplicada para combinatoria: PEP1={}, Sub={}, Fase={}, Est={}",
                            request.pep1(), idSubproyecto, idFase, idEstacion);
                        throw new DuplicateResourceException("MSG-MAS-PEP-009",
                            "La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada.");
                    }

                    BolsaPepEntity entity = BolsaPepEntity.builder()
                        .pep1(request.pep1())
                        .pep2(request.pep2())
                        .idSubproyecto(idSubproyecto)
                        .idFase(idFase)
                        .idEstacion(idEstacion)
                        .fechaProgramacion(request.fechaProgramacion())
                        .estado(1) // Activo
                        .tipoPep(request.tipoPep())
                        .usuarioRegistro(username)
                        .fechaRegistro(ahora)
                        .build();

                    entidadesAGuardar.add(entity);
                }
            }
        }

        // 2. Persistencia en lote (ACID Commit)
        List<BolsaPepEntity> guardadas = bolsaPepRepository.saveAll(entidadesAGuardar);
        log.info("Bolsa PEP {} registrada exitosamente. Total asignaciones creadas: {}", request.pep1(), guardadas.size());

        return new CrearBolsaPepResponseDto(
            true,
            "MSG-MAS-SUC-050",
            String.format("La bolsa PEP %s y sus asignaciones fueron registradas exitosamente.", request.pep1()),
            request.pep1(),
            guardadas.size(),
            ahora
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC (ROLE_ANALISTA_GETEC)
    participant UI as Angular 18+ (mdlRegistroBolsaPep)
    participant GW as AWS API Gateway / Cognito
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL (Writer)

    Analista->>UI: 1. Abre modal y diligencia formulario
    Analista->>UI: 2. Clic en btnGuardarBolsaPep
    UI->>UI: 3. Valida formulario reactivo (Validators.required)
    UI->>GW: 4. POST /presupuesto/bolsas-pep (JSON + JWT)
    GW->>GW: 5. Valida JWT & Scope: mas_despliegue:presupuesto:bolsa_pep:write
    GW->>MS: 6. Reenvía solicitud con claims de usuario
    activate MS
    Note over MS: Iniciar @Transactional(Isolation.READ_COMMITTED)
    MS->>DB: 7. SELECT COUNT(*) FROM bolsa_pep WHERE combinatoria activa
    DB-->>MS: 8. Count = 0 (Sin duplicados)
    MS->>MS: 9. Genera producto cartesiano de combinatorias
    MS->>DB: 10. INSERT INTO bolsa_pep (pep1, subproyecto, fase, estacion, ...) [saveAll]
    DB-->>MS: 11. Registros persistidos exitosamente
    Note over MS: Commit Transaccional Exitoso
    deactivate MS
    MS-->>GW: 12. HTTP 201 Created (CrearBolsaPepResponseDto: MSG-MAS-SUC-050)
    GW-->>UI: 13. 201 Created JSON
    UI->>UI: 14. Cierra modal y refresca grilla de bolsas
    UI->>Analista: 15. Notificación Toast de éxito
```

---

## 8. Pruebas Automatizadas y Estrategia de Testing (TDD)

```java
package com.telefonica.gesosis.obras.service;

import com.telefonica.gesosis.obras.dto.request.CrearBolsaPepRequestDto;
import com.telefonica.gesosis.obras.dto.response.CrearBolsaPepResponseDto;
import com.telefonica.gesosis.obras.entity.BolsaPepEntity;
import com.telefonica.gesosis.obras.exception.DuplicateResourceException;
import com.telefonica.gesosis.obras.repository.BolsaPepRepository;
import com.telefonica.gesosis.obras.service.impl.CrearBolsaPepServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;

import java.time.LocalDate;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class CrearBolsaPepServiceTest {

    @Mock private BolsaPepRepository bolsaPepRepository;
    @InjectMocks private CrearBolsaPepServiceImpl crearBolsaPepService;

    @Test
    @DisplayName("Debe expandir producto cartesiano y registrar 4 combinatorias exitosamente")
    void testRegistrarBolsaPepExitoso() {
        SecurityContextHolder.getContext().setAuthentication(
            new UsernamePasswordAuthenticationToken("carlos.alvarado", "n/a")
        );

        CrearBolsaPepRequestDto request = new CrearBolsaPepRequestDto(
            "P-2026-01-9988", null, 12,
            List.of(101, 102), List.of(2026), List.of(5, 8),
            LocalDate.now().plusMonths(6), "MO"
        );

        when(bolsaPepRepository.existsByPep1AndIdSubproyectoAndIdFaseAndIdEstacionAndEstado(
            anyString(), anyInt(), anyInt(), anyInt(), eq(1)
        )).thenReturn(false);

        when(bolsaPepRepository.saveAll(anyList())).thenAnswer(invocation -> invocation.getArgument(0));

        CrearBolsaPepResponseDto response = crearBolsaPepService.registrarBolsaPep(request);

        assertThat(response.success()).isTrue();
        assertThat(response.totalRegistrosCreados()).isEqualTo(4);
        assertThat(response.pep1()).isEqualTo("P-2026-01-9988");

        verify(bolsaPepRepository, times(1)).saveAll(argThat(list -> list.size() == 4));
    }

    @Test
    @DisplayName("Debe lanzar DuplicateResourceException si una combinatoria ya existe activa")
    void testRegistrarBolsaPepDuplicada() {
        SecurityContextHolder.getContext().setAuthentication(
            new UsernamePasswordAuthenticationToken("carlos.alvarado", "n/a")
        );

        CrearBolsaPepRequestDto request = new CrearBolsaPepRequestDto(
            "P-2026-01-9988", null, 12,
            List.of(101), List.of(2026), List.of(5),
            LocalDate.now().plusMonths(6), "MO"
        );

        when(bolsaPepRepository.existsByPep1AndIdSubproyectoAndIdFaseAndIdEstacionAndEstado(
            eq("P-2026-01-9988"), eq(101), eq(2026), eq(5), eq(1)
        )).thenReturn(true);

        assertThatThrownBy(() -> crearBolsaPepService.registrarBolsaPep(request))
            .isInstanceOf(DuplicateResourceException.class)
            .hasMessageContaining("MSG-MAS-PEP-009");

        verify(bolsaPepRepository, never()).saveAll(any());
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas CloudWatch

### 9.1 Logging Estructurado en Formato JSON
```json
{
  "timestamp": "2026-11-11T15:50:00.120Z",
  "level": "INFO",
  "logger": "com.telefonica.gesosis.obras.service.impl.CrearBolsaPepServiceImpl",
  "message": "Bolsa PEP P-2026-01-9988 registrada exitosamente. Total asignaciones creadas: 4",
  "context": {
    "pep1": "P-2026-01-9988",
    "totalAsignaciones": 4,
    "usuario": "carlos.alvarado",
    "executionTimeMs": 42
  }
}
```

### 9.2 Métricas de CloudWatch
| Métrica | Namespace | Tipo | Propósito |
|---|---|---|---|
| `BolsaPepCreatedCount` | `GESOSIS/MasDespliegue/Presupuesto` | Counter | Número de bolsas creadas exitosamente. |
| `BolsaPepDuplicateErrorCount` | `GESOSIS/MasDespliegue/Presupuesto` | Counter | Rechazos por duplicidad de combinatoria. |
| `BolsaPepCreationLatency` | `GESOSIS/MasDespliegue/Presupuesto` | Latency (p95, p99) | Latencia transaccional de inserción múltiple. |

---

## 10. Trazabilidad y Dependencias de Arquitectura

* **Componente Invocador:** `Consola de Bolsas PEP` (Angular 18+).
* **Módulo Origen:** [`Consola de Bolsas PEP (HU-MAS-049)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-049/HU-MAS-049.md).
* **Módulos Sucesores:**
  * [`Configuración y Datos Maestros (HU-MAS-010)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md).
  * [`Estaciones y Subproyectos Móviles (HU-MAS-021)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md).
* **Flujo Maestro:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md).

