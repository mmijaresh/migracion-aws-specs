# HU-MAS-074: Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP
## Especificación Técnica de Software (SDD)

---

## 1. Resumen de Arquitectura y Stack Tecnológico

La presente especificación técnica define el diseño y la implementación del servicio transaccional para la asignación y actualización del Margen de Maniobra sobre elementos PEP 1 para proyectos de inversión de capital (**CAPEX**) en Más Despliegue.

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
* **Framework Frontend:** Angular 18+ (Angular Material `MatDialog`, Reactive Forms, Signals Store).
* **Base de Datos:** PostgreSQL 16+ en Amazon Aurora Multi-AZ Serverless v2.
* **Control de Migraciones DDL:** Flyway.
* **Seguridad:** OAuth2 Resource Server con validación de JWT emitidos por AWS Cognito / Keycloak, evaluando el scope `mas_despliegue:presupuesto:margen_pep:write`.

---

## 2. Modelo de Datos Físico (PostgreSQL DDL / Aurora)

La persistencia del margen de maniobra se realiza de manera atómica sobre la tabla `presupuesto.pep1_margen`, con restricción de chequeo a nivel de esquema (`CHECK margen >= 0`).

```sql
-- DDL de Migración Flyway: V1.74__update_pep1_margen_constraints.sql
CREATE SCHEMA IF NOT EXISTS presupuesto;

-- Restricción de Integridad Financiera
ALTER TABLE presupuesto.pep1_margen 
    ADD CONSTRAINT chk_pep1_margen_no_negativo CHECK (margen >= 0.00);

-- Comentarios Descriptivos
COMMENT ON COLUMN presupuesto.pep1_margen.margen IS 'Monto de tolerancia presupuestal autorizado en Soles (PEN) >= 0';
COMMENT ON COLUMN presupuesto.pep1_margen.id_usuario_modificacion IS 'Identificador del usuario que autorizó el último ajuste de margen';
COMMENT ON COLUMN presupuesto.pep1_margen.fecha_modificacion IS 'Estampa de tiempo del último ajuste de margen';
```

---

## 3. Contratos de Interfaz REST (OpenAPI 3.0 YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Asignación de Margen de Maniobra PEP - Más Despliegue
  version: 1.0.0
  description: Endpoint REST para la actualización atómica del monto de margen de maniobra autorizado por elemento PEP 1.
paths:
  /api/v1/mas-despliegue/presupuesto/margen-pep/{pep1}/margen:
    put:
      summary: Asignación o actualización interactiva del margen de maniobra de un PEP 1
      operationId: actualizarMargenManiobraPep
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
              $ref: '#/components/schemas/ActualizarMargenPepRequest'
      responses:
        '200':
          description: Margen de maniobra actualizado exitosamente y nuevo saldo proyectado retornado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SaldoMargenPepResponse'
        '400':
          description: Formato inválido o monto de margen negativo (MSG-MAS-ERR-074)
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
    ActualizarMargenPepRequest:
      type: object
      required:
        - margen
      properties:
        margen:
          type: number
          format: double
          minimum: 0.00
          description: Monto de margen de tolerancia en Soles (PEN)
          example: 15000.00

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
          example: "2026-11-11T16:30:00Z"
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
          example: "MSG-MAS-ERR-074"
```

---

## 4. Lógica de Dominio y Validaciones de Negocio (Spring Boot 3 / Java 21)

### 4.1 Record DTO de Entrada
```java
package com.telefonica.masdespliegue.presupuesto.domain.dto;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.PositiveOrZero;
import java.math.BigDecimal;

public record ActualizarMargenPepRequestDTO(
    @NotNull(message = "El monto de margen es obligatorio")
    @PositiveOrZero(message = "El monto de margen de maniobra debe ser un valor numérico mayor o igual a cero (MSG-MAS-ERR-074)")
    BigDecimal margen
) {}
```

### 4.2 Servicio Transaccional de Negocio (`RN-MAS-013`)
```java
package com.telefonica.masdespliegue.presupuesto.application.service;

import com.telefonica.masdespliegue.presupuesto.domain.dto.ActualizarMargenPepRequestDTO;
import com.telefonica.masdespliegue.presupuesto.domain.dto.SaldoMargenPepResponseDTO;
import com.telefonica.masdespliegue.presupuesto.domain.entity.Pep1Margen;
import com.telefonica.masdespliegue.presupuesto.domain.exception.RecursoNoEncontradoException;
import com.telefonica.masdespliegue.presupuesto.domain.repository.Pep1MargenRepository;
import com.telefonica.masdespliegue.presupuesto.domain.repository.VistaSaldoMargenPepRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.OffsetDateTime;

@Service
@RequiredArgsConstructor
@Slf4j
public class ActualizarMargenPepService {

    private final Pep1MargenRepository repository;
    private final VistaSaldoMargenPepRepository vistaRepository;

    @Transactional
    public SaldoMargenPepResponseDTO actualizarMargen(String pep1, ActualizarMargenPepRequestDTO dto, String usuarioAutenticado) {
        log.info("Actualizando margen de maniobra para PEP {}: nuevo_margen={}, usuario={}", pep1, dto.margen(), usuarioAutenticado);

        Pep1Margen entidad = repository.findByPep1(pep1)
            .orElseThrow(() -> new RecursoNoEncontradoException("Elemento PEP " + pep1 + " no encontrado en catálogo de márgenes."));

        // RN-MAS-013: Actualización y Trazabilidad inmutable
        entidad.setMargen(dto.margen());
        entidad.setIdUsuarioModificacion(usuarioAutenticado);
        entidad.setFechaModificacion(OffsetDateTime.now());

        repository.save(entidad);
        log.info("Margen de maniobra persistido con éxito en BD para PEP {}", pep1);

        // Retorna DTO consolidado desde la vista analítica con el nuevo saldo proyectado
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
    participant UI as Modal Angular (mdlAddMargenPep)
    participant Gateway as AWS API Gateway (OAuth2 Resource Server)
    participant Ctrl as MargenPepController
    participant Svc as ActualizarMargenPepService
    participant Repo as Pep1MargenRepository
    participant DB as PostgreSQL Aurora Serverless v2

    Operador->>UI: 1. Ingresa margen="15000.00" y hace clic en Guardar
    UI->>UI: 2. Validación reactiva en cliente (Bean Validation @PositiveOrZero)
    UI->>Gateway: 3. PUT /api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/margen + JWT
    Gateway->>Gateway: 4. Valida scope "mas_despliegue:presupuesto:margen_pep:write"
    Gateway->>Ctrl: 5. Enruta petición HTTP PUT con payload
    Ctrl->>Svc: 6. actualizarMargen("P-2026-001", requestDTO, userId)
    Svc->>Repo: 7. findByPep1("P-2026-001")
    Repo->>DB: 8. SELECT * FROM presupuesto.pep1_margen WHERE pep1 = 'P-2026-001'
    DB-->>Repo: 9. Registro encontrado
    Svc->>Repo: 10. save(entidadActualizada)
    Repo->>DB: 11. UPDATE presupuesto.pep1_margen SET margen = 15000.00, fecha_modificacion = NOW(), id_usuario_modificacion = 'CALVARADO' WHERE pep1 = 'P-2026-001'
    DB-->>Repo: 12. 1 fila actualizada (Commit)
    Svc-->>Ctrl: 13. SaldoMargenPepResponseDTO
    Ctrl-->>Gateway: 14. HTTP 200 OK + Payload
    Gateway-->>UI: 15. HTTP 200 OK
    UI->>UI: 16. Cierra modal y emite toast MSG-MAS-SUC-074
    UI->>Operador: 17. Grilla de saldos actualizada con nuevo techo disponible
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
                .requestMatchers(HttpMethod.PUT, "/api/v1/mas-despliegue/presupuesto/margen-pep/*/margen")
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
  * `presupuesto_margen_actualizado_total{pep="P-2026-001"}`: Contador acumulativo de ajustes.
  * `http_server_requests_seconds{uri="/margen-pep/{pep1}/margen"}`: Latencia de actualización.
* **Logging Estructurado JSON:**
  * Traza con severidad `INFO` indicando el monto anterior y nuevo monto asignado.

---

## 8. Estrategia de Pruebas Automatizadas

| Nivel de Prueba | Herramientas | Aseveraciones Clave |
| :--- | :--- | :--- |
| **Unitarias** | JUnit 5 + Mockito en `ActualizarMargenPepServiceTest` | Verificación de rechazo de montos negativos y persistencia con usuario JWT. |
| **Integración REST** | `@SpringBootTest` + `MockMvc` + Testcontainers | Retorno de 200 OK ante PUT válido y 400 Bad Request ante números negativos. |
| **Componentes UI** | Jasmine / Karma en Angular | Validación de recálculo en vivo de la etiqueta de saldo proyectado. |

---

## 9. Manejo de Errores y Excepciones (RFC 7807)

```json
{
  "type": "https://api.telefonica.com/errors/bad-request",
  "title": "Monto de Margen Inválido",
  "status": 400,
  "detail": "El monto de margen de maniobra debe ser un valor numérico mayor o igual a cero.",
  "instance": "/api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/margen",
  "code": "MSG-MAS-ERR-074"
}
```

---

## 10. Plan de Despliegue y Consideraciones de Transición

1. **Pipeline CI/CD:** GitLab CI / GitHub Actions con compresión Docker multi-etapa y despliegue a Amazon EKS.
2. **Flyway Migration:** Aplicación del script DDL `V1.74` para la validación de integridad financiera `CHECK (margen >= 0)`.
3. **Rollback Plan:** Reversión transparente sin impacto transaccional sobre órdenes de compra activas.

