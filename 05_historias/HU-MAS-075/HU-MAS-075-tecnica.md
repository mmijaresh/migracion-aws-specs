# HU-MAS-075: Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP
## Especificación Técnica de Software (SDD)

---

## 1. Resumen de Arquitectura y Stack Tecnológico

La presente especificación técnica define el diseño e implementación del servicio transaccional para la clasificación y tipificación operativa de categorías de margen sobre elementos PEP 1 para proyectos de inversión de capital (**CAPEX**) en Más Despliegue.

```mermaid
flowchart LR
    A["Modal Reactivo SPA<br>(Angular 18+ Material Dialog)"] -->|PUT JSON / HTTPS| B["AWS API Gateway / ALB"]
    B -->|OAuth2 Bearer JWT| C["ms-obras-mas-despliegue<br>(Spring Boot 3.3.x / Java 21 LTS)"]
    C -->|JDBC HikariCP| D[("Amazon Aurora PostgreSQL<br>(Multi-AZ Serverless v2)")]
    C -->|Micrometer Metrics| E["AWS CloudWatch / Prometheus"]
```

### 1.1 Ficha Técnica de Arquitectura Target
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Framework Backend:** Spring Boot 3.3.x / Java 21 LTS (Spring MVC, Spring Data JPA, Spring Security OAuth2 Resource Server, Jakarta Bean Validation).
* **Framework Frontend:** Angular 18+ (Angular Material `MatDialog`, `MatSelect`, Reactive Forms).
* **Base de Datos:** PostgreSQL 16+ en Amazon Aurora Multi-AZ Serverless v2.
* **Control de Migraciones DDL:** Flyway.
* **Seguridad:** OAuth2 Resource Server con validación de JWT emitidos por AWS Cognito / Keycloak, evaluando el scope `mas_despliegue:presupuesto:margen_pep:write`.

---

## 2. Modelo de Datos Físico (PostgreSQL DDL / Aurora)

La actualización de la categoría operativa se persiste en la tabla `presupuesto.pep1_margen` con validación de valores admisibles mediante una restricción `CHECK`.

```sql
-- DDL de Migración Flyway: V1.75__update_pep1_margen_tipo_check.sql
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Restricción de Integridad de Tipología de Margen
ALTER TABLE presupuesto.pep1_margen 
    DROP CONSTRAINT IF EXISTS chk_pep1_margen_tipo,
    ADD CONSTRAINT chk_pep1_margen_tipo 
    CHECK (tipo IN ('ESTÁNDAR', 'EXCEPCIÓN', 'URGENCIA', 'RESTRINGIDO', 'SIN TIPO'));

-- Actualización atómica de tipología y auditoría
UPDATE presupuesto.pep1_margen
SET tipo = :nuevoTipo,
    id_usuario_modificacion = :idUsuario,
    fecha_modificacion = CURRENT_TIMESTAMP
WHERE pep1 = :pep1;
```

---

## 3. Contratos de Interfaz REST (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Tipificación de Margen de Maniobra PEP - Más Despliegue
  version: 1.0.0
  description: Endpoint REST para la actualización de la categoría operativa asignada al margen de maniobra de un elemento PEP 1.
paths:
  /api/v1/mas-despliegue/presupuesto/margen-pep/{pep1}/tipo:
    put:
      summary: Clasificación o actualización de la categoría operativa de margen de un PEP 1
      operationId: actualizarTipoMargenPep
      tags:
        - Mantenimiento Margen PEP
      security:
        - BearerAuth: ["mas_despliegue:presupuesto:margen_pep:write"]
      parameters:
        - name: pep1
          in: path
          required: true
          schema:
            type: string
          description: Código unívoco del elemento PEP 1 en WBS SAP
          example: "P-2026-001"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActualizarTipoMargenPepRequest'
      responses:
        '200':
          description: Categoría de margen actualizada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SaldoMargenPepResponse'
        '400':
          description: Categoría inválida o no homologada (MSG-MAS-ERR-075)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetails'
        '401':
          $ref: '#/components/responses/401Unauthorized'
        '403':
          $ref: '#/components/responses/403Forbidden'
        '404':
          description: Elemento PEP 1 no encontrado en el catálogo

components:
  schemas:
    ActualizarTipoMargenPepRequest:
      type: object
      required:
        - tipo
      properties:
        tipo:
          type: string
          enum: [ESTÁNDAR, EXCEPCIÓN, URGENCIA, RESTRINGIDO]
          description: Categoría operativa homologada del margen PEP
          example: "ESTÁNDAR"

    SaldoMargenPepResponse:
      type: object
      properties:
        idPepMargen:
          type: integer
          example: 101
        pep1:
          type: string
          example: "P-2026-001"
        disponibleSap:
          type: number
          format: double
          example: 40000.00
        margen:
          type: number
          format: double
          example: 15000.00
        montoTemporalProyectado:
          type: number
          format: double
          example: 55000.00
        tipo:
          type: string
          example: "ESTÁNDAR"
        fechaModificacion:
          type: string
          format: date-time
          example: "2026-11-11T16:45:00Z"
        idUsuarioModificacion:
          type: string
          example: "CALVARADO"

    ProblemDetails:
      type: object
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
        code:
          type: string
          example: "MSG-MAS-ERR-075"
```

---

## 4. Lógica de Dominio y Validaciones de Negocio (Spring Boot 3 / Java 21)

### 4.1 Record DTO de Entrada
```java
package com.telefonica.masdespliegue.presupuesto.domain.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;

public record ActualizarTipoMargenPepRequestDTO(
    @NotBlank(message = "La categoría de margen es obligatoria")
    @Pattern(
        regexp = "^(ESTÁNDAR|EXCEPCIÓN|URGENCIA|RESTRINGIDO)$",
        message = "Debe seleccionar una categoría de margen válida (MSG-MAS-ERR-075)"
    )
    String tipo
) {}
```

### 4.2 Servicio Transaccional de Negocio (`RN-MAS-022`)
```java
package com.telefonica.masdespliegue.presupuesto.application.service;

import com.telefonica.masdespliegue.presupuesto.domain.dto.ActualizarTipoMargenPepRequestDTO;
import com.telefonica.masdespliegue.presupuesto.domain.dto.SaldoMargenPepResponseDTO;
import com.telefonica.masdespliegue.presupuesto.domain.entity.Pep1Margen;
import com.telefonica.masdespliegue.presupuesto.domain.exception.RecursoNoEncontradoException;
import com.telefonica.masdespliegue.presupuesto.domain.repository.Pep1MargenRepository;
import com.telefonica.masdespliegue.presupuesto.domain.repository.VistaSaldoMargenPepRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;

@Service
@RequiredArgsConstructor
@Slf4j
public class ActualizarTipoMargenPepService {

    private final Pep1MargenRepository repository;
    private final VistaSaldoMargenPepRepository vistaRepository;

    @Transactional
    public SaldoMargenPepResponseDTO actualizarTipo(String pep1, ActualizarTipoMargenPepRequestDTO dto, String usuarioAutenticado) {
        log.info("Actualizando categoría de margen para PEP {}: nuevo_tipo={}, usuario={}", pep1, dto.tipo(), usuarioAutenticado);

        Pep1Margen entidad = repository.findByPep1(pep1)
            .orElseThrow(() -> new RecursoNoEncontradoException("Elemento PEP " + pep1 + " no encontrado en catálogo de márgenes."));

        // RN-MAS-022: Actualización de tipología homologada y auditoría inmutable
        entidad.setTipo(dto.tipo().toUpperCase().trim());
        entidad.setIdUsuarioModificacion(usuarioAutenticado);
        entidad.setFechaModificacion(OffsetDateTime.now());

        repository.save(entidad);
        log.info("Categoría de margen persistida con éxito en BD para PEP {}", pep1);

        // Retorna DTO consolidado desde la vista analítica
        return vistaRepository.findByPep1(pep1)
            .map(v -> new SaldoMargenPepResponseDTO(
                v.getIdPepMargen(),
                v.getPep1(),
                v.getPep2(),
                v.getPresupuesto(),
                v.getMontoReal(),
                v.getComprometido(),
                v.getPlanresord(),
                v.getDisponible(),
                v.getMargen(),
                v.getMontoTemporalProyectado(),
                v.getTipo(),
                SaldoMargenPepResponseDTO.calcularSemaforo(v.getPresupuesto(), v.getMontoTemporalProyectado()),
                v.getFechaSincronizacion()
            ))
            .orElseThrow(() -> new RecursoNoEncontradoException("Error al recargar vista analítica para PEP " + pep1));
    }
}
```

---

## 5. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Modal Angular (mdlTipoMargenPep)
    participant Gateway as AWS API Gateway (OAuth2 Resource Server)
    participant Ctrl as MargenPepController
    participant Svc as ActualizarTipoMargenPepService
    participant Repo as Pep1MargenRepository
    participant DB as PostgreSQL Aurora Serverless v2

    Operador->>UI: 1. Selecciona tipo="ESTÁNDAR" y hace clic en Guardar
    UI->>UI: 2. Validación reactiva de formulario en cliente
    UI->>Gateway: 3. PUT /api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/tipo + JWT
    Gateway->>Gateway: 4. Valida scope "mas_despliegue:presupuesto:margen_pep:write"
    Gateway->>Ctrl: 5. Enruta petición HTTP PUT con payload
    Ctrl->>Svc: 6. actualizarTipo("P-2026-001", requestDTO, userId)
    Svc->>Repo: 7. findByPep1("P-2026-001")
    Repo->>DB: 8. SELECT * FROM presupuesto.pep1_margen WHERE pep1 = 'P-2026-001'
    DB-->>Repo: 9. Registro encontrado
    Svc->>Repo: 10. save(entidadActualizada)
    Repo->>DB: 11. UPDATE presupuesto.pep1_margen SET tipo = 'ESTÁNDAR', fecha_modificacion = NOW(), id_usuario_modificacion = 'CALVARADO' WHERE pep1 = 'P-2026-001'
    DB-->>Repo: 12. 1 fila actualizada (Commit)
    Svc-->>Ctrl: 13. SaldoMargenPepResponseDTO
    Ctrl-->>Gateway: 14. HTTP 200 OK + Payload
    Gateway-->>UI: 15. HTTP 200 OK
    UI->>UI: 16. Cierra modal y emite toast MSG-MAS-SUC-075
    UI->>Operador: 17. Grilla actualizada con nuevo badge de categoría ESTÁNDAR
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
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.PUT, "/api/v1/mas-despliegue/presupuesto/margen-pep/*/tipo")
                    .hasAuthority("SCOPE_mas_despliegue:presupuesto:margen_pep:write")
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
  * `presupuesto_tipo_margen_actualizado_total{categoria="ESTÁNDAR|EXCEPCIÓN|URGENCIA|RESTRINGIDO"}`: Contador acumulativo de reclasificaciones.
  * `http_server_requests_seconds{uri="/margen-pep/{pep1}/tipo"}`: Latencia de endpoint.
* **Logging Estructurado JSON:**
  * Traza con severidad `INFO` indicando el PEP y la categoría asignada.

---

## 8. Estrategia de Pruebas Automatizadas

| Nivel de Prueba | Herramientas | Aseveraciones Clave |
| :--- | :--- | :--- |
| **Unitarias** | JUnit 5 + Mockito en `ActualizarTipoMargenPepServiceTest` | Verificación de validación de tipologías contra catálogo homologado. |
| **Integración REST** | `@SpringBootTest` + `MockMvc` + Testcontainers | Retorno de 200 OK ante PUT válido y 400 Bad Request ante categoría desconocida. |
| **Componentes UI** | Jasmine / Karma en Angular | Validación de habilitación reactiva del botón Guardar al seleccionar opción. |

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

```json
{
  "type": "https://api.telefonica.com/errors/bad-request",
  "title": "Categoría de Margen Inválida",
  "status": 400,
  "detail": "Debe seleccionar una categoría de margen válida.",
  "instance": "/api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/tipo",
  "code": "MSG-MAS-ERR-075"
}
```

---

## 10. Plan de Despliegue y Consideraciones de Transición

1. **Pipeline CI/CD:** GitLab CI / GitHub Actions con pruebas de integración y despliegue a Amazon EKS.
2. **Flyway Migration:** Script `V1.75` para la actualización del check constraint de tipología sobre `pep1_margen`.
3. **Rollback Plan:** Reversión transparente sin impacto transaccional sobre órdenes de compra activas.

