---
id: HU-MAS-052
title: "Especificación Técnica: Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-052 -- Especificación Técnica: Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/delPepBolsa`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para la baja lógica (*Soft Delete*) de **Bolsas Presupuestales PEP** vinculadas a inversiones **CAPEX** en Más Despliegue. Expone una mutación controlada sobre **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Principio de Inmutabilidad Física (`RN-GLO-001`):** Queda terminantemente prohibida la invocación de sentencias SQL `DELETE` sobre la entidad `bolsa_pep`. La remoción operativa se ejecuta mediante una actualización de estado:
   $$\text{UPDATE bolsa\_pep SET estado} = 2, \text{fecha\_cancela} = \text{CURRENT\_TIMESTAMP}, \text{usuario\_cancela} = :userSession \text{ WHERE id} = :id \text{ AND estado} = 1$$
2. **Consistencia Concurrente Optimista:** El filtro condicional `WHERE id = :id AND estado = 1` previene colisiones y condiciones de carrera (*race conditions*); si la bolsa ya fue dada de baja por otra sesión o proceso concurrente, el número de filas afectadas es $0$ y el microservicio retorna HTTP 409 Conflict o 404 Not Found con el código de negocio `MSG-MAS-ERR-003`.
3. **Auditoría Forense Integrada:** Dentro del mismo ciclo transaccional `@Transactional(isolation = Isolation.READ_COMMITTED)`, se inserta el evento histórico en la tabla `auditoria_bolsa_pep` detallando el ID de la bolsa, la acción ejecutada (`INACTIVAR_BOLSA_PEP`), el usuario autenticado y la fecha y hora exacta del servidor.
4. **Seguridad Stateless OAuth2:** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:delete')")`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlConfirmarInactivacionBolsa)"] -->|PATCH /bolsas-pep/{id}/inactivar| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación Bearer JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph Transaction ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. Ejecutar Soft Delete Condicional| UpdateDB["UPDATE bolsa_pep SET estado = 2 WHERE id = :id AND estado = 1"]
        UpdateDB -->|Rows affected == 0| ThrowErr["Throw EntityNotFoundException (MSG-MAS-ERR-003)"]
        UpdateDB -->|Rows affected == 1| AuditLog["2. INSERT INTO auditoria_bolsa_pep"]
    end
    
    AuditLog -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|BolsaPepInactivadaResponseDto (200 OK)| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / MatDialog Modal | Diálogo modal liviano de confirmación con deshabilitado reactivo de acciones. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio reactivo con Virtual Threads (`Loom`), arquitectura hexagonal y Spring Data JDBC / JPA. |
| **Persistencia Relacional** | Amazon Aurora PostgreSQL 15+ | Transacciones ACID directas sobre nodo Writer con control de concurrencia a nivel de fila. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de claims y scopes granulares. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:presupuesto:bolsa_pep:delete`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`
* **Regla de Filtrado ABAC:** El usuario debe poseer el claim de contexto `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "CAPEX"`.

### 2.2 Configuración Spring Security 6.3
```java
@Bean
public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
    return http
        .csrf(AbstractHttpConfigurer::disable)
        .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(HttpMethod.PATCH, "/api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}/inactivar")
                .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:delete")
            .requestMatchers(HttpMethod.DELETE, "/api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}")
                .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:delete")
            .anyRequest().authenticated()
        )
        .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
        .build();
}
```

---

## 3. Contratos REST y Especificación OpenAPI 3.0

### 3.1 Endpoint de Inactivación Lógica (Soft Delete)
* **Método y Rutas Admitidas:**
  * Canónica: `PATCH /api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}/inactivar`
  * Alias RESTful: `DELETE /api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}`
* **Path Variable:** `id` (`Long`, obligatorio): Identificador numérico de la bolsa en la tabla `bolsa_pep`.
* **Headers:**
  * `Authorization: Bearer <JWT>`
  * `X-Correlation-Id: <UUID>`
* **Respuestas:**
  * `200 OK`: Bolsa inactivada satisfactoriamente.
  * `404 Not Found` / `409 Conflict`: Bolsa inexistente o ya inactiva (`MSG-MAS-ERR-003`).
  * `403 Forbidden`: Scope o rol insuficiente.

### 3.2 Especificación OpenAPI 3.0 (YAML)
```yaml
openapi: 3.0.3
info:
  title: API de Inactivación de Bolsas PEP CAPEX - Más Despliegue
  version: 1.0.0
  description: Servicio transaccional para la baja lógica de contenedores presupuestales PEP.
paths:
  /api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}/inactivar:
    patch:
      summary: Inactivación lógica (Soft Delete) de una bolsa PEP activa
      operationId: inactivarBolsaPep
      parameters:
        - name: id
          in: path
          required: true
          description: Identificador único de la bolsa PEP en base de datos.
          schema:
            type: integer
            format: int64
            example: 1045
      responses:
        '200':
          description: Bolsa PEP inactivada correctamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/BolsaPepInactivadaResponseDto'
        '404':
          description: La bolsa especificada no existe o ya se encuentra inactiva.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '403':
          description: Scope insuficiente para ejecutar la baja lógica.
components:
  schemas:
    BolsaPepInactivadaResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-SUC-052
        mensaje:
          type: string
          example: La bolsa PEP P-2026-02-4433 para el subproyecto FTTH_SUR fue inactivada correctamente.
        idBolsa:
          type: integer
          format: int64
          example: 1045
        nuevoEstado:
          type: integer
          example: 2
        fechaCancelacion:
          type: string
          format: date-time
        usuarioCancelador:
          type: string
          example: calvarado
    ErrorResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-ERR-003
        mensaje:
          type: string
          example: No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva.
        timestamp:
          type: string
          format: date-time
```

---

## 4. DTOs y Modelos de Dominio (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.LocalDateTime;

public final class BolsaPepInactivacionDto {

    public record BolsaPepInactivadaResponseDto(
        String codigoMensaje,
        String mensaje,
        Long idBolsa,
        Integer nuevoEstado,
        LocalDateTime fechaCancelacion,
        String usuarioCancelador
    ) {}

    public record ErrorResponseDto(
        String codigoMensaje,
        String mensaje,
        LocalDateTime timestamp
    ) {}
}
```

---

## 5. Lógica Transaccional, Algoritmo de Negocio y Reglas Técnicas

### 5.1 Servicio de Aplicación (`BolsaPepInactivacionService`)
```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.presupuesto.dto.BolsaPepInactivacionDto.*;
import com.telefonica.masdespliegue.presupuesto.exception.BolsaPepNotFoundOrInactiveException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.sql.Timestamp;
import java.time.LocalDateTime;

@Service
public class BolsaPepInactivacionService {

    private final JdbcTemplate jdbcTemplate;

    public BolsaPepInactivacionService(JdbcTemplate jdbcTemplate) {
        this.jdbcTemplate = jdbcTemplate;
    }

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public BolsaPepInactivadaResponseDto inactivarBolsa(Long idBolsa, String username) {
        LocalDateTime now = LocalDateTime.now();
        Timestamp timestampCancel = Timestamp.valueOf(now);

        // 1. Obtener datos descriptivos antes de actualizar para mensaje oficial
        String sqlSelect = """
            SELECT b.pep1, s.subproyecto_desc 
            FROM bolsa_pep b 
            INNER JOIN subproyecto s ON b.id_subproyecto = s.id 
            WHERE b.id = ? AND b.estado = 1
        """;

        var datosBolsa = jdbcTemplate.query(sqlSelect, (rs, rowNum) -> new String[]{
            rs.getString("pep1"),
            rs.getString("subproyecto_desc")
        }, idBolsa);

        if (datosBolsa.isEmpty()) {
            throw new BolsaPepNotFoundOrInactiveException(
                "MSG-MAS-ERR-003", 
                "No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva."
            );
        }

        String pep1 = datosBolsa.get(0)[0];
        String subproyectoDesc = datosBolsa.get(0)[1];

        // 2. Ejecutar Soft Delete Condicional (RN-GLO-001)
        String sqlUpdate = """
            UPDATE bolsa_pep 
            SET estado = 2, 
                fecha_cancela = ?, 
                usuario_cancela = ? 
            WHERE id = ? AND estado = 1
        """;

        int rowsAffected = jdbcTemplate.update(sqlUpdate, timestampCancel, username, idBolsa);

        if (rowsAffected == 0) {
            throw new BolsaPepNotFoundOrInactiveException(
                "MSG-MAS-ERR-003", 
                "No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva."
            );
        }

        // 3. Registrar Evento en Auditoría Inmutable
        String sqlAudit = """
            INSERT INTO auditoria_bolsa_pep (
                accion, cantidad_registros, usuario, fecha, detalle
            ) VALUES ('INACTIVAR_BOLSA_PEP', 1, ?, ?, ?)
        """;
        jdbcTemplate.update(sqlAudit, username, timestampCancel, 
            "Inactivación lógica de bolsa PEP ID " + idBolsa + " (PEP1: " + pep1 + ")");

        return new BolsaPepInactivadaResponseDto(
            "MSG-MAS-SUC-052",
            String.format("La bolsa PEP %s para el subproyecto %s fue inactivada correctamente.", pep1, subproyectoDesc),
            idBolsa,
            2,
            now,
            username
        );
    }
}
```

---

## 6. Modelo de Datos y Script DDL (PostgreSQL Aurora)

```sql
-- =============================================================================
-- DDL: Actualización Soft Delete y Auditoría sobre bolsa_pep
-- Motor: PostgreSQL 15+ (Amazon Aurora)
-- =============================================================================

-- Actualización lógica obligatoria (Queda prohibido el DELETE físico)
-- Ejemplo de ejecución parametrizada:
UPDATE bolsa_pep 
SET estado = 2, 
    fecha_cancela = CURRENT_TIMESTAMP, 
    usuario_cancela = :usuarioSession
WHERE id = :idBolsa 
  AND estado = 1;

-- Registro de Auditoría Inmutable
INSERT INTO auditoria_bolsa_pep (
    accion, cantidad_registros, usuario, fecha, detalle
) VALUES (
    'INACTIVAR_BOLSA_PEP', 
    1, 
    :usuarioSession, 
    CURRENT_TIMESTAMP, 
    CONCAT('Inactivación lógica de bolsa PEP ID ', :idBolsa)
);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant UI as Angular 18 (mdlConfirmarInactivacionBolsa)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as BolsaPepInactivacionController
    participant Service as BolsaPepInactivacionService
    participant DB as Aurora PostgreSQL (Writer)

    Operador->>UI: 1. Clic en icono papelera (icnAccionEliminarBolsa) en fila ID 1045
    UI->>UI: 2. Renderiza modal de confirmación con datos de bolsa
    Operador->>UI: 3. Clic en "Confirmar Inactivación" (btnConfirmarInactivacionBolsa)
    UI->>UI: 4. Muestra spinner de espera spnInactivandoBolsa
    UI->>APIGW: 5. PATCH /api/v1/mas-despliegue/presupuesto/bolsas-pep/1045/inactivar
    APIGW->>APIGW: 6. Valida Bearer JWT y Scope mas_despliegue:presupuesto:bolsa_pep:delete
    APIGW->>Ctrl: 7. Reenvía solicitud con claims de usuario
    Ctrl->>Service: 8. inactivarBolsa(1045, username)
    activate Service
    Service->>DB: 9. BEGIN TRANSACTION (READ_COMMITTED)
    Service->>DB: 10. SELECT pep1, subproyecto FROM bolsa_pep WHERE id = 1045 AND estado = 1
    DB-->>Service: 11. Retorna datos de bolsa activa
    Service->>DB: 12. UPDATE bolsa_pep SET estado = 2, fecha_cancela = NOW(), usuario_cancela = ? WHERE id = 1045 AND estado = 1
    DB-->>Service: 13. Rows affected = 1
    Service->>DB: 14. INSERT INTO auditoria_bolsa_pep (accion, id_bolsa, usuario, fecha)
    Service->>DB: 15. COMMIT TRANSACTION
    deactivate Service
    Service-->>Ctrl: 16. BolsaPepInactivadaResponseDto (MSG-MAS-SUC-052)
    Ctrl-->>APIGW: 17. HTTP 200 OK con payload de confirmación
    APIGW-->>UI: 18. Respuesta exitosa JSON
    UI->>UI: 19. Cierra modal y actualiza badge de fila a INACTIVO
    UI->>Operador: 20. Notificación Toast verde de éxito
```

---

## 8. Estrategia de Testing (Unitario y BDD/Gherkin)

### 8.1 Prueba Unitaria con Mockito (JUnit 5)
```java
@ExtendWith(MockitoExtension.class)
class BolsaPepInactivacionServiceTest {

    @Mock
    private JdbcTemplate jdbcTemplate;

    @InjectMocks
    private BolsaPepInactivacionService inactivacionService;

    @Test
    @DisplayName("Debe inactivar lógicamente la bolsa cuando se encuentra en estado ACTIVO")
    void testInactivarBolsaExitosa() {
        when(jdbcTemplate.query(anyString(), any(RowMapper.class), eq(1045L)))
            .thenReturn(List.of(new String[]{"P-2026-02-4433", "FTTH_SUR"}));
        when(jdbcTemplate.update(contains("UPDATE bolsa_pep"), any(Timestamp.class), eq("calvarado"), eq(1045L)))
            .thenReturn(1);

        var response = inactivacionService.inactivarBolsa(1045L, "calvarado");

        assertNotNull(response);
        assertEquals("MSG-MAS-SUC-052", response.codigoMensaje());
        assertEquals(2, response.nuevoEstado());
        assertEquals(1045L, response.idBolsa());
    }

    @Test
    @DisplayName("Debe lanzar excepción si la bolsa ya se encuentra inactiva")
    void testErrorBolsaYaInactiva() {
        when(jdbcTemplate.query(anyString(), any(RowMapper.class), eq(9999L)))
            .thenReturn(Collections.emptyList());

        assertThrows(BolsaPepNotFoundOrInactiveException.class, () -> 
            inactivacionService.inactivarBolsa(9999L, "calvarado")
        );
    }
}
```

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus (Micrometer):**
  * `presupuesto_bolsa_pep_inactivated_total{segmento="MAS_DESPLIEGUE",status="SUCCESS|REJECTED"}`: Contador de bajas lógicas ejecutadas.
  * `presupuesto_bolsa_pep_inactivation_duration_seconds`: Histograma de tiempo de ejecución de la actualización y auditoría.
* **Logging Estructurado (JSON via Logback / CloudWatch):**
  * `INFO`: Inicio de inactivación con `idBolsa` y `usuario`.
  * `WARN`: Intento de inactivación sobre bolsa inexistente o ya inactiva (`MSG-MAS-ERR-003`).
  * `INFO`: Inactivación exitosa indicando `idBolsa`, `pep1` y `durationMs`.
* **Distributed Tracing (AWS X-Ray / OpenTelemetry):** Propagación del encabezado `X-Amzn-Trace-Id` o `traceparent` garantizando observabilidad integral entre API Gateway y la base de datos.

---

## 10. Matriz de Trazabilidad Técnica

| Componente Técnico | Responsabilidad | Entrada / Parámetro | Salida / Efecto Colateral | Regla / Mensaje |
|---|---|---|---|---|
| `BolsaPepInactivacionController` | Exposición REST y control HTTP | `Long idBolsa` | HTTP 200 / HTTP 404 / 409 | `RN-GLO-002` |
| `BolsaPepInactivacionService` | Validación y Soft Delete | `idBolsa`, `username` | `BolsaPepInactivadaResponseDto` | `RN-MAS-010`, `RN-MAS-013` |
| `bolsa_pep` (Aurora DB) | Persistencia y cambio de estado | `estado = 2`, `fecha_cancela` | 1 fila afectada | `RN-GLO-001` |
| `auditoria_bolsa_pep` | Trazabilidad inmutable | Evento `INACTIVAR_BOLSA_PEP` | Inserción histórica | `RN-GLO-001` |
| `mdlConfirmarInactivacionBolsa` | Confirmación en frontend | Clic en fila activa | Diálogo de advertencia | `MSG-MAS-CNF-052` |

