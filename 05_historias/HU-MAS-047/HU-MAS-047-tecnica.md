---
id: HU-MAS-047
title: "Especificación Técnica: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-047 -- Especificación Técnica: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/cancelarSolicitudQuiebreDespliegue`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar la anulación unitaria y desvinculación administrativa de solicitudes de Orden de Compra **OPEX** (gasto corriente) en condición de quiebre presupuestal (`flg_presupuesto_oc IN (1, 2, 3)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer):

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` para evitar colisiones con procesos concurrentes.
2. **Cancelación Unitaria de Solicitud:** Actualiza a estado `CANCELADO` (`estado = 3`, motivo `'LIBERADO POR CANCELAR SOLICITUD'`) la solicitud de compra indicada, registrando al usuario responsable y timestamp (`RN-MAS-028`).
3. **Auditoría Inmutable:** Registra la traza en `tb_log_quiebres_oc`, asentando el Itemplan, código de solicitud, identificador del supervisor, tipo de acción `'LIBERADO POR CANCELAR SOLICITUD'` y observación (`RN-GLO-001`).
4. **Preservación de Ciclo de Vida y Limpieza:** Actualiza `planobra` restableciendo la marca de quiebre (`flg_presupuesto_oc = NULL`), pero **preservando de forma íntegra el estado macro del Itemplan** (`id_estado_plan`), reintegrando la obra a su flujo operativo regular (`RN-MAS-024`, `RN-GLO-001`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlConfirmarCancelacionOpex)"] -->|POST /api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. UPDATE orden_compra_solicitud (estado=3)| UpdateSol["Cancelar Solicitud Unitaria (RN-MAS-028)"]
        UpdateSol -->|3. INSERT tb_log_quiebres_oc| InsertLog["Auditoría Inmutable (RN-GLO-001)"]
        InsertLog -->|4. UPDATE planobra (flg_presupuesto=NULL)| UpdatePlan["Limpieza de Marca Preservando Estado (RN-MAS-024, RN-GLO-001)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|CancelarSolicitudQuiebreOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms Confirmation | Modal de confirmación en dos pasos y protección de doble clic. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista (`LockModeType.PESSIMISTIC_WRITE`) y mutaciones atómicas en una única conexión Writer. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de claims y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`tb_log_quiebres_oc`) | Registro inmutable de trazabilidad conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:cancelar_solicitud`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil exclusivo para cancelar compromisos presupuestales en quiebre OPEX.
* **Claims JWT Evaluados:**
  * `iss`: Emisor verificado de AWS Cognito User Pool.
  * `sub` / `preferred_username`: Identificador unívoco del supervisor para auditoría.
  * `custom:segmento`: Debe corresponder a `"MAS_DESPLIEGUE"`.
  * `custom:nivel_atribucion`: Debe corresponder a `"SUPERVISOR"`.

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
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud")
                    .hasAuthority("SCOPE_mas_despliegue:quiebres_opex:cancelar_solicitud")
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
  title: API de Gestión y Cancelación de Quiebres OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue para anulación unitaria de solicitudes en quiebre.
paths:
  /api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud:
    post:
      summary: Cancelar atómicamente una solicitud de OC OPEX en quiebre
      description: |
        Transiciona la solicitud a estado CANCELADO (3), asienta la auditoría inmutable
        con tipo 'LIBERADO POR CANCELAR SOLICITUD' y limpia la marca de quiebre en planobra
        preservando el estado macro del ciclo de vida del Itemplan.
      operationId: cancelarSolicitudQuiebreOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:quiebres_opex:cancelar_solicitud
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CancelarSolicitudQuiebreOpexRequestDto'
      responses:
        '200':
          description: Solicitud cancelada exitosamente y obra liberada de la marca de quiebre.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CancelarSolicitudQuiebreOpexResponseDto'
        '400':
          description: Datos de entrada inválidos o faltantes.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '403':
          description: Acceso denegado por privilegios insuficientes.
        '404':
          description: Solicitud u obra no encontrada.
        '409':
          description: Conflicto de estado operativo.
        '500':
          description: Error interno de procesamiento transaccional.

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.gesosis.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:quiebres_opex:cancelar_solicitud: Permiso para cancelar solicitudes OPEX en quiebre.

  schemas:
    CancelarSolicitudQuiebreOpexRequestDto:
      type: object
      required:
        - itemplan
        - codigoSolicitud
      properties:
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0004455667"
        codigoSolicitud:
          type: string
          example: "2026-09-00213"
        justificacion:
          type: string
          maxLength: 250
          example: "Solicitud duplicada por error en cotización original"

    CancelarSolicitudQuiebreOpexResponseDto:
      type: object
      properties:
        success:
          type: boolean
          example: true
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-047"
        mensaje:
          type: string
          example: "La solicitud 2026-09-00213 ha sido cancelada exitosamente y la obra 26-0004455667 fue liberada de la contingencia OPEX."
        itemplan:
          type: string
          example: "26-0004455667"
        codigoSolicitud:
          type: string
          example: "2026-09-00213"
        estadoSolicitud:
          type: integer
          example: 3
        estadoSolicitudDesc:
          type: string
          example: "CANCELADO"
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T15:35:00Z"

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
import jakarta.validation.constraints.Size;

public record CancelarSolicitudQuiebreOpexRequestDto(
    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido (ej. 26-0004455667)")
    String itemplan,

    @NotBlank(message = "El código de solicitud es obligatorio")
    String codigoSolicitud,

    @Size(max = 250, message = "La justificación no puede exceder los 250 caracteres")
    String justificacion
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

import java.time.Instant;

public record CancelarSolicitudQuiebreOpexResponseDto(
    boolean success,
    String codigoMensaje,
    String mensaje,
    String itemplan,
    String codigoSolicitud,
    Integer estadoSolicitud,
    String estadoSolicitudDesc,
    Instant timestamp
) {}
```

---

## 5. Entidades JPA y Esquema DDL de Base de Datos (PostgreSQL)

### 5.1 Entidad JPA `LogQuiebreOcEntity`
```java
package com.telefonica.gesosis.obras.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.Instant;

@Entity
@Table(name = "tb_log_quiebres_oc")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LogQuiebreOcEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_log_quiebre")
    private Long idLogQuiebre;

    @Column(name = "itemplan", length = 13, nullable = false)
    private String itemplan;

    @Column(name = "id_solicitud", length = 50, nullable = false)
    private String idSolicitud;

    @Column(name = "id_usuario", length = 50, nullable = false)
    private String idUsuario;

    @Column(name = "fecha_registro", nullable = false)
    private Instant fechaRegistro;

    @Column(name = "tipo_accion", length = 50, nullable = false)
    private String tipoAccion; // 'LIBERADO POR CANCELAR SOLICITUD'

    @Column(name = "observacion", length = 250)
    private String observacion;
}
```

### 5.2 Esquema DDL Relacional (Amazon Aurora PostgreSQL 15+)
```sql
-- Bitácora inmutable de auditoría para seguimiento de quiebres de Orden de Compra
CREATE TABLE IF NOT EXISTS tb_log_quiebres_oc (
    id_log_quiebre BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(13) NOT NULL,
    id_solicitud VARCHAR(50) NOT NULL,
    id_usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tipo_accion VARCHAR(50) NOT NULL, -- 'LIBERADO POR CANCELAR SOLICITUD'
    observacion VARCHAR(250),
    CONSTRAINT fk_log_quiebre_planobra FOREIGN KEY (itemplan) REFERENCES planobra(itemplan)
);

CREATE INDEX IF NOT EXISTS idx_log_quiebre_itemplan ON tb_log_quiebres_oc(itemplan);
CREATE INDEX IF NOT EXISTS idx_log_quiebre_solicitud ON tb_log_quiebres_oc(id_solicitud);
```

---

## 6. Lógica Transaccional y Reglas de Negocio en Capa de Servicio

```java
package com.telefonica.gesosis.obras.service.impl;

import com.telefonica.gesosis.obras.dto.request.CancelarSolicitudQuiebreOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.CancelarSolicitudQuiebreOpexResponseDto;
import com.telefonica.gesosis.obras.entity.LogQuiebreOcEntity;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.exception.BusinessRuleException;
import com.telefonica.gesosis.obras.exception.ResourceNotFoundException;
import com.telefonica.gesosis.obras.repository.LogQuiebreOcRepository;
import com.telefonica.gesosis.obras.repository.OrdenCompraSolicitudRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.CancelarSolicitudQuiebreOpexService;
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
public class CancelarSolicitudQuiebreOpexServiceImpl implements CancelarSolicitudQuiebreOpexService {

    private static final int ESTADO_SOLICITUD_CANCELADO = 3;
    private static final String TIPO_ACCION_CANCELAR = "LIBERADO POR CANCELAR SOLICITUD";

    private final PlanobraRepository planobraRepository;
    private final OrdenCompraSolicitudRepository solicitudRepository;
    private final LogQuiebreOcRepository logQuiebreRepository;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public CancelarSolicitudQuiebreOpexResponseDto cancelarSolicitud(CancelarSolicitudQuiebreOpexRequestDto request) {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando cancelación de solicitud OPEX: {} para obra: {} por: {}", 
            request.codigoSolicitud(), request.itemplan(), username);

        // 1. Bloqueo pesimista del Itemplan
        PlanobraEntity obra = planobraRepository.findByItemplanForUpdate(request.itemplan())
            .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-009", "No se encontró el Itemplan: " + request.itemplan()));

        // 2. Transicionar solicitud a CANCELADO (3)
        String motivo = request.justificacion() != null && !request.justificacion().isBlank()
            ? request.justificacion()
            : TIPO_ACCION_CANCELAR;

        int updated = solicitudRepository.cancelarSolicitud(
            request.codigoSolicitud(), ESTADO_SOLICITUD_CANCELADO, username, motivo
        );
        if (updated == 0) {
            throw new ResourceNotFoundException("MSG-MAS-QBO-009", "No se encontró la solicitud de compra o ya fue atendida.");
        }

        // 3. Registrar auditoría inmutable
        LogQuiebreOcEntity logAudit = LogQuiebreOcEntity.builder()
            .itemplan(request.itemplan())
            .idSolicitud(request.codigoSolicitud())
            .idUsuario(username)
            .fechaRegistro(Instant.now())
            .tipoAccion(TIPO_ACCION_CANCELAR)
            .observacion(request.justificacion())
            .build();
        logQuiebreRepository.save(logAudit);

        // 4. Limpiar bandera de quiebre en planobra PRESERVANDO su idEstadoPlan (RN-MAS-024, RN-GLO-001)
        obra.setFlgPresupuestoOc(null);
        obra.setFechaModificacion(Instant.now());
        obra.setUsuarioModificacion(username);
        planobraRepository.save(obra);

        log.info("Cancelación completada exitosamente para solicitud: {}. Obra liberada de quiebre.", request.codigoSolicitud());

        return new CancelarSolicitudQuiebreOpexResponseDto(
            true,
            "MSG-MAS-SUC-047",
            String.format("La solicitud %s ha sido cancelada exitosamente y la obra %s fue liberada de la contingencia OPEX.",
                request.codigoSolicitud(), request.itemplan()),
            request.itemplan(),
            request.codigoSolicitud(),
            ESTADO_SOLICITUD_CANCELADO,
            "CANCELADO",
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

    Supervisor->>UI: 1. Clic en Cancelar Solicitud (icnAccionCancelarSolicitudOpex)
    UI->>UI: 2. Despliega modal mdlConfirmarCancelacionOpex
    Supervisor->>UI: 3. Opcionalmente redacta justificación
    Supervisor->>UI: 4. Clic en btnConfirmarCancelacionOpex
    UI->>MS: 5. POST /api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud (JWT, payload)
    
    MS->>MS: 6. Valida scope mas_despliegue:quiebres_opex:cancelar_solicitud
    MS->>DB: 7. BEGIN Transaction (Isolation.READ_COMMITTED)
    MS->>DB: 8. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE
    DB-->>MS: 9. Retorna entidad bloqueada
    
    MS->>DB: 10. UPDATE orden_compra_solicitud SET estado = 3, motivo = ? WHERE codigo = ?
    MS->>DB: 11. INSERT INTO tb_log_quiebres_oc (itemplan, tipo_accion='LIBERADO POR CANCELAR SOLICITUD')
    MS->>DB: 12. UPDATE planobra SET flg_presupuesto_oc = NULL WHERE itemplan = ?
    
    MS->>DB: 13. COMMIT Transaction
    DB-->>MS: 14. Transacción confirmada
    MS-->>UI: 15. HTTP 200 OK (CancelarSolicitudQuiebreOpexResponseDto: MSG-MAS-SUC-047)
    UI->>UI: 16. Cierra modal y muestra notificación Toast
    UI->>UI: 17. Actualiza grilla excluyendo la solicitud cancelada
```

---

## 8. Pruebas Automatizadas y Estrategia de Testing (TDD)

```java
package com.telefonica.gesosis.obras.service;

import com.telefonica.gesosis.obras.dto.request.CancelarSolicitudQuiebreOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.CancelarSolicitudQuiebreOpexResponseDto;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.repository.LogQuiebreOcRepository;
import com.telefonica.gesosis.obras.repository.OrdenCompraSolicitudRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.impl.CancelarSolicitudQuiebreOpexServiceImpl;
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
class CancelarSolicitudQuiebreOpexServiceTest {

    @Mock private PlanobraRepository planobraRepository;
    @Mock private OrdenCompraSolicitudRepository solicitudRepository;
    @Mock private LogQuiebreOcRepository logQuiebreRepository;

    @InjectMocks private CancelarSolicitudQuiebreOpexServiceImpl cancelacionService;

    @Test
    @DisplayName("Debe cancelar solicitud unitaria, registrar log y limpiar flg_presupuesto_oc preservando idEstadoPlan")
    void testCancelarSolicitudExitoso() {
        SecurityContextHolder.getContext().setAuthentication(
            new UsernamePasswordAuthenticationToken("supervisor.finanzas", "n/a")
        );

        String itemplan = "26-0004455667";
        String solicitud = "2026-09-00213";
        CancelarSolicitudQuiebreOpexRequestDto request = new CancelarSolicitudQuiebreOpexRequestDto(
            itemplan, solicitud, "Solicitud duplicada"
        );

        PlanobraEntity obraMock = PlanobraEntity.builder()
            .itemplan(itemplan)
            .idEstadoPlan(22)
            .flgPresupuestoOc(1)
            .build();

        when(planobraRepository.findByItemplanForUpdate(itemplan)).thenReturn(Optional.of(obraMock));
        when(solicitudRepository.cancelarSolicitud(eq(solicitud), eq(3), eq("supervisor.finanzas"), anyString())).thenReturn(1);

        CancelarSolicitudQuiebreOpexResponseDto response = cancelacionService.cancelarSolicitud(request);

        assertThat(response.success()).isTrue();
        assertThat(response.estadoSolicitud()).isEqualTo(3);
        assertThat(response.codigoSolicitud()).isEqualTo(solicitud);

        verify(logQuiebreRepository, times(1)).save(any());
        verify(planobraRepository, times(1)).save(argThat(entity -> 
            entity.getFlgPresupuestoOc() == null && entity.getIdEstadoPlan() == 22 // Estado preservado
        ));
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas CloudWatch

### 9.1 Logging Estructurado en Formato JSON
```json
{
  "timestamp": "2026-11-11T15:35:00.100Z",
  "level": "INFO",
  "logger": "com.telefonica.gesosis.obras.service.impl.CancelarSolicitudQuiebreOpexServiceImpl",
  "message": "Cancelación completada exitosamente para solicitud: 2026-09-00213. Obra liberada de quiebre.",
  "context": {
    "itemplan": "26-0004455667",
    "codigoSolicitud": "2026-09-00213",
    "estadoSolicitud": 3,
    "usuario": "supervisor.finanzas",
    "executionTimeMs": 28
  }
}
```

### 9.2 Métricas de CloudWatch
| Métrica | Namespace | Tipo | Propósito |
|---|---|---|---|
| `CancelacionSolicitudOpexSuccessCount` | `GESOSIS/MasDespliegue/Quiebres` | Counter | Número de cancelaciones unitarias de solicitudes OPEX. |
| `CancelacionSolicitudOpexLatency` | `GESOSIS/MasDespliegue/Quiebres` | Latency (p95, p99) | Tiempo de ejecución de la anulación transaccional. |

---

## 10. Trazabilidad y Dependencias de Arquitectura

* **Componente Invocador:** `Consola Quiebres OPEX` (Angular 18+).
* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md).
* **Módulo Complementario:** [`Liberación Presupuestal OPEX (HU-MAS-044)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md).
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

