---
id: HU-MAS-048
title: "Especificación Técnica: Liberación Administrativa Directa de Solicitud en Quiebre OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-048 -- Especificación Técnica: Liberación Administrativa Directa de Solicitud en Quiebre OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/liberarQuiebreAdmOpex`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar la liberación administrativa acelerada ("fast-track") de solicitudes de Orden de Compra **OPEX** (gasto corriente) en condición de quiebre presupuestal (`flg_presupuesto_oc IN (1, 2, 3)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` para evitar colisiones con procesos automáticos de compras.
2. **Liberación y Limpieza Atómica:** Actualiza `planobra` restableciendo la marca de quiebre (`flg_presupuesto_oc = NULL`), marcando `flg_liberacion = 1` y asentando al supervisor y timestamp de atención conforme a `RN-MAS-024`.
3. **Auditoría Inmutable:** Registra la traza en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'` (`RN-MAS-028`, `RN-GLO-001`).
4. **Preservación de Ciclo de Vida:** Mantiene intacto el estado de ciclo de vida del Itemplan (`id_estado_plan`), derivando la solicitud a la consola de atención masiva OPEX (`/upMasiOcMenOpex`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlConfirmarLiberacionAdminOpex)"] -->|POST /api/v1/mas-despliegue/opex/quiebres/liberar-administrativo| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. UPDATE planobra (flg_presupuesto=NULL, flg_liberacion=1)| UpdatePlan["Levantar Quiebre y Marcar Liberación (RN-MAS-024)"]
        UpdatePlan -->|3. INSERT log_bandeja_quiebre| InsertLog["Auditoría Inmutable ADMINISTRATIVO (RN-MAS-028, RN-GLO-001)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|LiberarQuiebreAdmOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms Confirmation | Modal de confirmación directa y protección contra doble click. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista (`LockModeType.PESSIMISTIC_WRITE`) y mutaciones atómicas en una única conexión Writer. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de claims y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_bandeja_quiebre`) | Registro inmutable de trazabilidad conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:liberar_admin`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`
  * `ROLE_JEFATURA_GETEC`
* **Claims JWT Evaluados:**
  * `iss`: Emisor verificado de AWS Cognito User Pool.
  * `sub` / `preferred_username`: Identificador unívoco del supervisor para auditoría.
  * `custom:segmento`: Debe corresponder a `"MAS_DESPLIEGUE"`.
  * `custom:nivel_atribucion`: Debe corresponder a `"SUPERVISOR"` o `"JEFATURA"`.

### 2.2 Política de Seguridad en Spring Security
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
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/opex/quiebres/liberar-administrativo")
                    .hasAuthority("SCOPE_mas_despliegue:quiebres_opex:liberar_admin")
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
  title: API de Gestión y Liberación Administrativa de Quiebres OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue para liberación directa ejecutiva de solicitudes en quiebre.
paths:
  /api/v1/mas-despliegue/opex/quiebres/liberar-administrativo:
    post:
      summary: Liberar administrativamente de forma directa una solicitud de OC OPEX en quiebre
      description: |
        Limpia la marca de quiebre en planobra, setea flg_liberacion = 1 y asienta la auditoría
        inmutable en log_bandeja_quiebre con comentario 'ADMINISTRATIVO'.
      operationId: liberarQuiebreAdmOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:quiebres_opex:liberar_admin
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LiberarQuiebreAdmOpexRequestDto'
      responses:
        '200':
          description: Solicitud liberada administrativamente con éxito.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LiberarQuiebreAdmOpexResponseDto'
        '400':
          description: Datos de entrada inválidos o faltantes.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '403':
          description: Acceso denegado por falta de scope o privilegios insuficientes.
        '404':
          description: Obra o solicitud no encontrada.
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
            mas_despliegue:quiebres_opex:liberar_admin: Permiso para liberación administrativa de quiebres OPEX.

  schemas:
    LiberarQuiebreAdmOpexRequestDto:
      type: object
      required:
        - itemplan
        - codigoSolicitud
      properties:
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0005566778"
        codigoSolicitud:
          type: string
          example: "2026-10-00199"

    LiberarQuiebreAdmOpexResponseDto:
      type: object
      properties:
        success:
          type: boolean
          example: true
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-048"
        mensaje:
          type: string
          example: "La solicitud 2026-10-00199 de la obra 26-0005566778 fue liberada administrativamente con éxito."
        itemplan:
          type: string
          example: "26-0005566778"
        codigoSolicitud:
          type: string
          example: "2026-10-00199"
        flgLiberacion:
          type: integer
          example: 1
        flgPresupuestoOc:
          type: integer
          nullable: true
          example: null
        tipoAccion:
          type: string
          example: "ADMINISTRATIVO"
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T15:40:00Z"

    ErrorResponseDto:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-MAS-QBO-009"
        mensaje:
          type: string
          example: "No se encontró el código de solicitud o Itemplan."
        timestamp:
          type: string
          format: date-time
```

---

## 4. Modelos de Datos DTOs (Java 21 Records / Lombok)

```java
package com.telefonica.gesosis.obras.dto.request;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;

public record LiberarQuiebreAdmOpexRequestDto(
    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido (ej. 26-0005566778)")
    String itemplan,

    @NotBlank(message = "El código de solicitud es obligatorio")
    String codigoSolicitud
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

import java.time.Instant;

public record LiberarQuiebreAdmOpexResponseDto(
    boolean success,
    String codigoMensaje,
    String mensaje,
    String itemplan,
    String codigoSolicitud,
    Integer flgLiberacion,
    Integer flgPresupuestoOc,
    String tipoAccion,
    Instant timestamp
) {}
```

---

## 5. Entidades JPA y Esquema DDL de Base de Datos (PostgreSQL)

### 5.1 Entidad JPA `LogBandejaQuiebreEntity`
```java
package com.telefonica.gesosis.obras.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.Instant;

@Entity
@Table(name = "log_bandeja_quiebre")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LogBandejaQuiebreEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_log")
    private Long idLog;

    @Column(name = "itemplan", length = 13, nullable = false)
    private String itemplan;

    @Column(name = "id_solicitud", length = 50, nullable = false)
    private String idSolicitud;

    @Column(name = "id_usuario", length = 50, nullable = false)
    private String idUsuario;

    @Column(name = "fecha_registro", nullable = false)
    private Instant fechaRegistro;

    @Column(name = "tipo", length = 50, nullable = false)
    private String tipo; // 'LIBERADO'

    @Column(name = "modulo", length = 50, nullable = false)
    private String modulo; // 'MAS DESPLIEGUE'

    @Column(name = "comentario", length = 250, nullable = false)
    private String comentario; // 'ADMINISTRATIVO'
}
```

### 5.2 Esquema DDL Relacional (Amazon Aurora PostgreSQL 15+)
```sql
-- Bitácora histórica general de operaciones en bandeja de quiebres
CREATE TABLE IF NOT EXISTS log_bandeja_quiebre (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(13) NOT NULL,
    id_solicitud VARCHAR(50) NOT NULL,
    id_usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tipo VARCHAR(50) NOT NULL,
    modulo VARCHAR(50) NOT NULL,
    comentario VARCHAR(250) NOT NULL,
    CONSTRAINT fk_log_bandeja_quiebre_planobra FOREIGN KEY (itemplan) REFERENCES planobra(itemplan)
);

CREATE INDEX IF NOT EXISTS idx_log_bandeja_quiebre_itemplan ON log_bandeja_quiebre(itemplan);
CREATE INDEX IF NOT EXISTS idx_log_bandeja_quiebre_solicitud ON log_bandeja_quiebre(id_solicitud);
```

---

## 6. Lógica Transaccional y Reglas de Negocio en Capa de Servicio

```java
package com.telefonica.gesosis.obras.service.impl;

import com.telefonica.gesosis.obras.dto.request.LiberarQuiebreAdmOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.LiberarQuiebreAdmOpexResponseDto;
import com.telefonica.gesosis.obras.entity.LogBandejaQuiebreEntity;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.exception.ResourceNotFoundException;
import com.telefonica.gesosis.obras.repository.LogBandejaQuiebreRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.LiberarQuiebreAdmOpexService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;

@Slf4j
@Service
@RequiredArgsConstructor
public class LiberarQuiebreAdmOpexServiceImpl implements LiberarQuiebreAdmOpexService {

    private static final String TIPO_LIBERADO = "LIBERADO";
    private static final String MODULO_MAS_DESPLIEGUE = "MAS DESPLIEGUE";
    private static final String COMENTARIO_ADMINISTRATIVO = "ADMINISTRATIVO";

    private final PlanobraRepository planobraRepository;
    private final LogBandejaQuiebreRepository logBandejaQuiebreRepository;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public LiberarQuiebreAdmOpexResponseDto liberarAdministrativo(LiberarQuiebreAdmOpexRequestDto request) {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando liberación administrativa OPEX para solicitud: {} de obra: {} por supervisor: {}",
            request.codigoSolicitud(), request.itemplan(), username);

        // 1. Bloqueo pesimista del Itemplan
        PlanobraEntity obra = planobraRepository.findByItemplanForUpdate(request.itemplan())
            .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-009", "No se encontró el Itemplan: " + request.itemplan()));

        // 2. Limpiar marca de quiebre y marcar condición de liberación en planobra (RN-MAS-024)
        obra.setFlgPresupuestoOc(null);
        obra.setFlgLiberacion(1);
        obra.setUsuarioLiberacion(username);
        obra.setFechaLiberacion(Instant.now());
        obra.setFechaModificacion(Instant.now());
        obra.setUsuarioModificacion(username);
        planobraRepository.save(obra);

        // 3. Asentar traza inmutable en log_bandeja_quiebre (RN-MAS-028, RN-GLO-001)
        LogBandejaQuiebreEntity logAudit = LogBandejaQuiebreEntity.builder()
            .itemplan(request.itemplan())
            .idSolicitud(request.codigoSolicitud())
            .idUsuario(username)
            .fechaRegistro(Instant.now())
            .tipo(TIPO_LIBERADO)
            .modulo(MODULO_MAS_DESPLIEGUE)
            .comentario(COMENTARIO_ADMINISTRATIVO)
            .build();
        logBandejaQuiebreRepository.save(logAudit);

        log.info("Liberación administrativa OPEX completada exitosamente para obra: {}", request.itemplan());

        return new LiberarQuiebreAdmOpexResponseDto(
            true,
            "MSG-MAS-SUC-048",
            String.format("La solicitud %s de la obra %s fue liberada administrativamente con éxito.",
                request.codigoSolicitud(), request.itemplan()),
            request.itemplan(),
            request.codigoSolicitud(),
            1,
            null,
            COMENTARIO_ADMINISTRATIVO,
            Instant.now()
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as Supervisor Finanzas (ROLE_ADMIN_FINANCIERO_QUIEBRES)
    participant UI as Consola Quiebres OPEX (Angular 18+)
    participant MS as ms-obras-mas-despliegue (Spring Boot 3)
    participant DB as Amazon Aurora PostgreSQL (Writer)

    Supervisor->>UI: 1. Clic en Liberar Administrativo (icnAccionLiberarAdmOpex)
    UI->>UI: 2. Despliega modal mdlConfirmarLiberacionAdminOpex
    Supervisor->>UI: 3. Clic en btnEjecutarLiberacionAdminOpex
    UI->>MS: 4. POST /api/v1/mas-despliegue/opex/quiebres/liberar-administrativo (JWT, payload)
    
    MS->>MS: 5. Valida scope mas_despliegue:quiebres_opex:liberar_admin
    MS->>DB: 6. BEGIN Transaction (Isolation.READ_COMMITTED)
    MS->>DB: 7. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE
    DB-->>MS: 8. Retorna entidad bloqueada
    
    MS->>DB: 9. UPDATE planobra SET flg_presupuesto_oc = NULL, flg_liberacion = 1 WHERE itemplan = ?
    MS->>DB: 10. INSERT INTO log_bandeja_quiebre (tipo='LIBERADO', modulo='MAS DESPLIEGUE', comentario='ADMINISTRATIVO')
    
    MS->>DB: 11. COMMIT Transaction
    DB-->>MS: 12. Transacción confirmada
    MS-->>UI: 13. HTTP 200 OK (LiberarQuiebreAdmOpexResponseDto: MSG-MAS-SUC-048)
    UI->>UI: 14. Cierra modal y muestra notificación Toast
    UI->>UI: 15. Actualiza grilla excluyendo la solicitud liberada
```

---

## 8. Pruebas Automatizadas y Estrategia de Testing (TDD)

```java
package com.telefonica.gesosis.obras.service;

import com.telefonica.gesosis.obras.dto.request.LiberarQuiebreAdmOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.LiberarQuiebreAdmOpexResponseDto;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.repository.LogBandejaQuiebreRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.impl.LiberarQuiebreAdmOpexServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;

import java.util.Optional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class LiberarQuiebreAdmOpexServiceTest {

    @Mock private PlanobraRepository planobraRepository;
    @Mock private LogBandejaQuiebreRepository logBandejaQuiebreRepository;

    @InjectMocks private LiberarQuiebreAdmOpexServiceImpl liberacionService;

    @Test
    @DisplayName("Debe liberar administrativamente, limpiar marca de quiebre y registrar log con comentario ADMINISTRATIVO")
    void testLiberarAdministrativoExitoso() {
        SecurityContextHolder.getContext().setAuthentication(
            new UsernamePasswordAuthenticationToken("jefatura.finanzas", "n/a")
        );

        String itemplan = "26-0005566778";
        String solicitud = "2026-10-00199";
        LiberarQuiebreAdmOpexRequestDto request = new LiberarQuiebreAdmOpexRequestDto(itemplan, solicitud);

        PlanobraEntity obraMock = PlanobraEntity.builder()
            .itemplan(itemplan)
            .idEstadoPlan(22)
            .flgPresupuestoOc(1)
            .build();

        when(planobraRepository.findByItemplanForUpdate(itemplan)).thenReturn(Optional.of(obraMock));

        LiberarQuiebreAdmOpexResponseDto response = liberacionService.liberarAdministrativo(request);

        assertThat(response.success()).isTrue();
        assertThat(response.flgLiberacion()).isEqualTo(1);
        assertThat(response.flgPresupuestoOc()).isNull();
        assertThat(response.tipoAccion()).isEqualTo("ADMINISTRATIVO");

        verify(logBandejaQuiebreRepository, times(1)).save(any());
        verify(planobraRepository, times(1)).save(argThat(entity -> 
            entity.getFlgPresupuestoOc() == null && entity.getFlgLiberacion() == 1
        ));
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas CloudWatch

### 9.1 Logging Estructurado en Formato JSON
```json
{
  "timestamp": "2026-11-11T15:40:00.080Z",
  "level": "INFO",
  "logger": "com.telefonica.gesosis.obras.service.impl.LiberarQuiebreAdmOpexServiceImpl",
  "message": "Liberación administrativa OPEX completada exitosamente para obra: 26-0005566778",
  "context": {
    "itemplan": "26-0005566778",
    "codigoSolicitud": "2026-10-00199",
    "usuario": "jefatura.finanzas",
    "tipoAccion": "ADMINISTRATIVO",
    "executionTimeMs": 22
  }
}
```

### 9.2 Métricas de CloudWatch
| Métrica | Namespace | Tipo | Propósito |
|---|---|---|---|
| `LiberacionAdmOpexSuccessCount` | `GESOSIS/MasDespliegue/Quiebres` | Counter | Número de liberaciones administrativas OPEX ejecutadas. |
| `LiberacionAdmOpexLatency` | `GESOSIS/MasDespliegue/Quiebres` | Latency (p95, p99) | Latencia transaccional del servicio fast-track. |

---

## 10. Trazabilidad y Dependencias de Arquitectura

* **Componente Invocador:** `Consola Quiebres OPEX` (Angular 18+).
* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md).
* **Módulo Receptor:** [`Atención Masiva de Compras OPEX (HU-MAS-016)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-016/HU-MAS-016.md).
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

