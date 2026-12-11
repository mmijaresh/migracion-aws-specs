# Especificación Técnica (SDD) - HU-MAS-077: Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP

## 1. Arquitectura de Componentes y Stack Tecnológico

La solución provee un mecanismo asíncrono y de baja latencia para la consulta en caliente de elementos PEP 1 origen SAP Project System (WBS). El frontend en **Angular 18+** utiliza flujos reactivos con retardo controlado (*debounce*) para mitigar el consumo de red, mientras que el backend en **Spring Boot 3.3.x** ejecuta consultas indexadas mediante operadores de similitud y prefijo en **Amazon Aurora PostgreSQL 16**.

```mermaid
flowchart TD
    subgraph Client ["Frontend: Angular 18+"]
        INP["txtBuscadorPepOrigen<br>FormControl con Reactive Extensions"]
        PIPE["RxJS Pipeline:<br>debounceTime(300)<br>distinctUntilChanged()<br>switchMap()"]
        INP --> PIPE
    end

    subgraph Security ["Seguridad Perimetral"]
        ALB["AWS Application Load Balancer<br>Terminación TLS 1.3"]
        JWT["Token Introspection<br>OAuth2 Resource Server"]
    end

    subgraph Backend ["ms-obras-mas-despliegue :8084"]
        CTRL["PepOrigenSearchController<br>GET /pep-origen/buscar"]
        SVC["PepOrigenSearchService<br>Cálculo de elegibilidad en memoria"]
        REPO["SapDetalleSearchRepository<br>Spring Data JPA / Native Trigram Query"]
    end

    subgraph Database ["Persistencia: Amazon Aurora PostgreSQL 16"]
        AURORA[("Schema: presupuesto<br>Table: sap_detalle<br>GIN pg_trgm Index on pep1")]
    end

    PIPE -->|"HTTP GET /pep-origen/buscar?query=..."| ALB
    ALB --> JWT
    JWT --> CTRL
    CTRL --> SVC
    SVC --> REPO
    REPO -->|"Búsqueda ILIKE / Trigram"| AURORA
```

### Especificaciones de Stack
- **Framework Backend:** Spring Boot 3.3.x (Java 21 LTS con soporte habilitado de Virtual Threads `spring.threads.virtual.enabled=true`).
- **Runtime:** Eclipse Temurin OpenJDK 21 distroless container.
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084).
- **Base de Datos:** Amazon Aurora PostgreSQL 16 (Instancia Read Replica para consultas de autocompletado con extensión `pg_trgm`).
- **Frontend Framework:** Angular 18+ (Standalone Components, Signals reactivos, Angular Material `MatAutocomplete`, RxJS 7+).

---

## 2. Modelo de Datos y Optimización de Índices (PostgreSQL Aurora)

Para garantizar un tiempo de respuesta inferior a 80 ms en consultas concurrentes de autocompletado, se implementa una extensión y un índice GiST o GIN Trigram sobre la columna `pep1` de la tabla `presupuesto.sap_detalle`.

```sql
-- Habilitación de extensión para búsquedas difusas e indexación de subcadenas
CREATE EXTENSION IF NOT EXISTS pg_trgm;

-- Índice GIN optimizado para coincidencias parciales ILIKE '%query%'
CREATE INDEX IF NOT EXISTS idx_sap_detalle_pep1_trgm 
    ON presupuesto.sap_detalle USING gin (pep1 gin_trgm_ops);

-- Índice compuesto B-Tree para ordenamiento prioritario por saldo temporal
CREATE INDEX IF NOT EXISTS idx_sap_detalle_pep1_disponibilidad 
    ON presupuesto.sap_detalle (pep1 varchar_pattern_ops, situacion, monto_temporal DESC);

COMMENT ON INDEX presupuesto.idx_sap_detalle_pep1_trgm IS 
    'Índice trigram para acelerar búsquedas asíncronas de autocompletado en el cuadro de búsqueda reactivo';
```

---

## 3. Contrato OpenAPI 3.0 (REST Specification)

```yaml
openapi: 3.0.3
info:
  title: API de Presupuesto +Despliegue - Búsqueda Reactiva PEP
  version: 1.0.0
  description: Endpoint de baja latencia para búsqueda asíncrona de elementos PEP 1 origen SAP.
paths:
  /api/v1/mas-despliegue/presupuesto/pep-origen/buscar:
    get:
      tags:
        - Presupuesto PEP Origen
      summary: Búsqueda reactiva de elementos PEP por código o prefijo
      description: Recupera hasta 20 coincidencias de elementos PEP 1 ordenadas por relevancia y disponibilidad de fondos.
      operationId: buscarPepOrigen
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:pep_origen:read
      parameters:
        - name: query
          in: query
          required: true
          description: Cadena de búsqueda (longitud mínima 3 caracteres)
          schema:
            type: string
            minLength: 3
            example: PEP-01
        - name: limite
          in: query
          required: false
          description: Cantidad máxima de registros devueltos (por defecto 20, máx 50)
          schema:
            type: integer
            default: 20
            maximum: 50
        - name: soloDisponibles
          in: query
          required: false
          description: Si es true, retorna únicamente elementos en situación LIBERADO y saldo > 0
          schema:
            type: boolean
            default: false
      responses:
        '200':
          description: Lista de elementos PEP encontrados
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/PepOrigenBusquedaDTO'
        '400':
          description: Longitud de consulta insuficiente o parámetro inválido
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Token no provisto o expirado
        '403':
          description: Privilegios insuficientes (falta scope)
        '404':
          description: No se encontraron coincidencias para el texto buscado
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.gesosis.telefonica.com.pe/oauth2/authorize
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:pep_origen:read: Consulta de elementos PEP origen SAP

  schemas:
    PepOrigenBusquedaDTO:
      type: object
      properties:
        idSapDetalle:
          type: integer
          format: int64
          example: 101
        pep1:
          type: string
          example: PEP-01-2024-001
        origen:
          type: string
          example: P-2024-FO-01
        montoTemporal:
          type: number
          format: double
          example: 450250.75
        situacion:
          type: string
          enum: [LIBERADO, BLOQUEADO, CERRADO]
          example: LIBERADO
        elegibleParaBolsa:
          type: boolean
          description: Calculado por backend (situacion == 'LIBERADO' && montoTemporal > 0)
          example: true

    ProblemDetail:
      type: object
      properties:
        type:
          type: string
          format: uri
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        codigoError:
          type: string
          example: MSG-MAS-ERR-077
        timestamp:
          type: string
          format: date-time
```

---

## 4. Implementación del Dominio Spring Boot 3 (Java 21)

### Record DTO
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.dto;

import java.math.BigDecimal;

public record PepOrigenBusquedaDTO(
    Long idSapDetalle,
    String pep1,
    String origen,
    BigDecimal montoTemporal,
    String situacion,
    boolean elegibleParaBolsa
) {}
```

### Repositorio Spring Data JPA con Consulta Trigram / ILIKE
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.repository;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.SapDetalleEntity;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface SapDetalleSearchRepository extends JpaRepository<SapDetalleEntity, Long> {

    @Query(value = """
        SELECT s FROM SapDetalleEntity s
        WHERE UPPER(s.pep1) LIKE CONCAT('%', UPPER(:query), '%')
           OR UPPER(s.origen) LIKE CONCAT('%', UPPER(:query), '%')
        ORDER BY 
           CASE WHEN UPPER(s.pep1) LIKE CONCAT(UPPER(:query), '%') THEN 1 ELSE 2 END,
           s.montoTemporal DESC
        """)
    List<SapDetalleEntity> buscarPorCoincidencia(
            @Param("query") String query, 
            Pageable pageable);

    @Query(value = """
        SELECT s FROM SapDetalleEntity s
        WHERE (UPPER(s.pep1) LIKE CONCAT('%', UPPER(:query), '%') OR UPPER(s.origen) LIKE CONCAT('%', UPPER(:query), '%'))
          AND UPPER(s.situacion) = 'LIBERADO'
          AND s.montoTemporal > 0
        ORDER BY s.montoTemporal DESC
        """)
    List<SapDetalleEntity> buscarSoloDisponibles(
            @Param("query") String query, 
            Pageable pageable);
}
```

### Servicio de Búsqueda y Validación en Caliente
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.service;

import com.telefonica.gesosis.masdespliegue.presupuesto.domain.entity.SapDetalleEntity;
import com.telefonica.gesosis.masdespliegue.presupuesto.dto.PepOrigenBusquedaDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.exception.NoCoincidenciasPepException;
import com.telefonica.gesosis.masdespliegue.presupuesto.repository.SapDetalleSearchRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class PepOrigenSearchService {

    private final SapDetalleSearchRepository sapDetalleSearchRepository;

    @Transactional(readOnly = true)
    public List<PepOrigenBusquedaDTO> buscarPep(String query, int limite, boolean soloDisponibles) {
        log.debug("Ejecutando búsqueda reactiva de PEP: query='{}', limite={}, soloDisponibles={}", 
                query, limite, soloDisponibles);

        int tamanoMaximo = Math.min(limite, 50);
        PageRequest pageRequest = PageRequest.of(0, tamanoMaximo);

        List<SapDetalleEntity> entidades = soloDisponibles
                ? sapDetalleSearchRepository.buscarSoloDisponibles(query.trim(), pageRequest)
                : sapDetalleSearchRepository.buscarPorCoincidencia(query.trim(), pageRequest);

        if (entidades.isEmpty()) {
            throw new NoCoincidenciasPepException("MSG-MAS-ERR-077", 
                "El código de elemento PEP ingresado no existe en los registros de SAP WBS o se encuentra inactivo.");
        }

        return entidades.stream()
                .map(e -> new PepOrigenBusquedaDTO(
                        e.getIdSapDetalle(),
                        e.getPep1(),
                        e.getOrigen(),
                        e.getMontoTemporal(),
                        e.getSituacion(),
                        "LIBERADO".equalsIgnoreCase(e.getSituacion()) && 
                            e.getMontoTemporal() != null && 
                            e.getMontoTemporal().compareTo(BigDecimal.ZERO) > 0
                ))
                .toList();
    }
}
```

### Controlador REST
```java
package com.telefonica.gesosis.masdespliegue.presupuesto.controller;

import com.telefonica.gesosis.masdespliegue.presupuesto.dto.PepOrigenBusquedaDTO;
import com.telefonica.gesosis.masdespliegue.presupuesto.service.PepOrigenSearchService;
import io.micrometer.core.annotation.Timed;
import jakarta.validation.constraints.Size;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Validated
@RestController
@RequestMapping("/api/v1/mas-despliegue/presupuesto/pep-origen")
@RequiredArgsConstructor
public class PepOrigenSearchController {

    private final PepOrigenSearchService pepOrigenSearchService;

    @GetMapping("/buscar")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_origen:read')")
    @Timed(value = "presupuesto_pep_origen_search_duration", description = "Latencia de búsqueda reactiva de PEPs")
    public ResponseEntity<List<PepOrigenBusquedaDTO>> buscarPepOrigen(
            @RequestParam @Size(min = 3, message = "La búsqueda requiere al menos 3 caracteres") String query,
            @RequestParam(defaultValue = "20") int limite,
            @RequestParam(defaultValue = "false") boolean soloDisponibles) {

        List<PepOrigenBusquedaDTO> resultados = pepOrigenSearchService.buscarPep(query, limite, soloDisponibles);
        return ResponseEntity.ok(resultados);
    }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant SPA as Angular 18+ (MatAutocomplete)
    participant GW as AWS ALB / Gateway (TLS 1.3)
    participant CTRL as PepOrigenSearchController
    participant SVC as PepOrigenSearchService
    participant BD as PostgreSQL Aurora (Read Replica)

    Operador->>SPA: Digita "PEP-01" en txtBuscadorPepOrigen
    Note over SPA: RxJS debounceTime(300ms) + distinctUntilChanged()
    SPA->>GW: GET /api/v1/mas-despliegue/presupuesto/pep-origen/buscar?query=PEP-01&limite=20<br>(Bearer JWT)
    GW->>GW: Valida firma JWT y Scope pep_origen:read
    GW->>CTRL: Enruta petición
    CTRL->>SVC: buscarPep("PEP-01", 20, false)
    SVC->>BD: SELECT * FROM presupuesto.sap_detalle WHERE pep1 ILIKE '%PEP-01%' ORDER BY ... LIMIT 20
    BD-->>SVC: List<SapDetalleEntity> (20 registros)
    SVC->>SVC: Mapea a DTO calculando elegibleParaBolsa
    SVC-->>CTRL: List<PepOrigenBusquedaDTO>
    CTRL-->>GW: HTTP 200 OK con array JSON
    GW-->>SPA: HTTP 200 OK
    SPA-->>Operador: Despliega pnlResultadosBusquedaPep con badges de disponibilidad
```

---

## 6. Seguridad y Autorización (RBAC & Scopes)

- **Protocolo:** OAuth2 Resource Server con Bearer JWT.
- **Scope Requerido:** `mas_despliegue:presupuesto:pep_origen:read`.
- **Validación de Claims ABAC:**
  - `custom:segmento == "MAS_DESPLIEGUE"`
  - `custom:tipo_financiamiento == "CAPEX"`
- **Mapeo de Roles:**
  - `ROLE_GESTOR_INTEGRATEL`: Búsqueda operativa para vinculación a bolsas.
  - `ROLE_ANALISTA_GETEC`: Verificación de saldos en quiebres y ampliaciones.
  - `ROLE_SUPERVISOR_FINANZAS`: Auditoría en tiempo real.
  - `ROLE_ADMINISTRADOR`: Soporte transversal.

---

## 7. Observabilidad, Logging y Métricas CoE

- **Métrica Micrometer:** `presupuesto_pep_origen_search_duration` (Histograma SLA p95 < 80ms).
- **Contador de Coincidencias:** `presupuesto_pep_origen_search_hits_total` etiquetado por `resultado` (`HIT`, `MISS`).
- **Log Estructurado JSON:**
```json
{
  "@timestamp": "2024-10-24T16:15:30.450Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "c3d4e5f6-789a-bcde-f012-3456789abcde",
  "spanId": "9876543210fedcba",
  "thread": "virtual-thread-88",
  "logger": "com.telefonica.gesosis.masdespliegue.presupuesto.service.PepOrigenSearchService",
  "message": "Búsqueda reactiva de PEP completada",
  "query": "PEP-01",
  "coincidencias": 5,
  "latenciaMs": 42
}
```

---

## 8. Estrategia de Pruebas Automatizadas

```java
@SpringBootTest
@AutoConfigureMockMvc
@Testcontainers
class PepOrigenSearchControllerIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:pep_origen:read")
    void dadaQueryValida_cuandoBuscarPepOrigen_entoncesRetorna200YListaDTO() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/pep-origen/buscar")
                .param("query", "PEP-01")
                .param("limite", "10")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$").isArray());
    }

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:presupuesto:pep_origen:read")
    void dadaQueryCorta_cuandoBuscarPepOrigen_entoncesRetorna400BadRequest() throws Exception {
        mockMvc.perform(get("/api/v1/mas-despliegue/presupuesto/pep-origen/buscar")
                .param("query", "PE")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isBadRequest());
    }
}
```

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

Cuando no se encuentran coincidencias para la cadena ingresada:

```json
{
  "type": "https://gesosis.telefonica.com.pe/errors/sin-coincidencias",
  "title": "Sin Coincidencias de PEP",
  "status": 404,
  "detail": "El código de elemento PEP ingresado no existe en los registros de SAP WBS o se encuentra inactivo.",
  "instance": "/api/v1/mas-despliegue/presupuesto/pep-origen/buscar",
  "codigoError": "MSG-MAS-ERR-077",
  "timestamp": "2024-10-24T16:20:00Z"
}
```

---

## 10. Plan de Despliegue y Rollout

1. **Migración Flyway:** Despliegue de migración `V1.25__create_trgm_index_sap_detalle.sql` para crear el índice GIN en Aurora PostgreSQL.
2. **Despliegue Backend:** Actualización en AWS ECS Fargate con validación del endpoint `/actuator/health`.
3. **Frontend Rollout:** Despliegue del componente de búsqueda reactiva en Angular 18+ integrando el debouncer RxJS.
4. **Verificación Post-Deploy:** Ejecución de pruebas de carga sintéticas con 50 req/s simulando autocompletado en caliente.

