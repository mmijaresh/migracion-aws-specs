---
id: HU-MAS-046
title: "Especificación Técnica: Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-046 -- Especificación Técnica: Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/devolverObraQuiebreOpex`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST transaccional para ejecutar la devolución dictaminada (rollback operativo y financiero) de una obra financiada bajo la modalidad de gasto corriente **OPEX** retenida en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2, 3)`). La operación garantiza consistencia **ACID** estricta en **Amazon Aurora PostgreSQL** (nodo Writer), resolviendo condiciones de orfandad y desincronización de solicitudes:

1. **Bloqueo Pesimista del Registro:** Ejecuta `SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE` para evitar colisiones concurrentes con procesos batch o de certificación.
2. **Cancelación Sincronizada de Solicitudes:** Actualiza a estado `CANCELADO` (`estado = 3`, `"CANCELADO DESDE QUIEBRE"`) la solicitud de compra activa vinculada al quiebre y cualquier solicitud complementaria o concurrente (ej. cancelación mutua entre solicitudes de certificación tipo 3 y de edición tipo 2) conforme a `RN-MAS-028`.
3. **Auditoría Inmutable:** Registra el dictamen de devolución en `tb_log_devoluciones_obra`, almacenando el Itemplan, código de solicitud, identificador del analista, origen `5`, comentario de justificación y timestamp con timezone (`RN-GLO-001`).
4. **Retorno de Ciclo de Vida y Limpieza:** Actualiza `planobra` retrotrayendo `id_estado_plan` desde `22` (`EN CERTIFICACIÓN`) hacia `9` (`PRE-LIQUIDADO`) y restableciendo la marca de quiebre (`flg_presupuesto_oc = NULL`), reintegrando la obra a la bandeja de validación técnica (`RN-MAS-005`, `RN-MAS-024`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlDevolucionObraOpex)"] -->|POST /api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph ACID ["Transacción Atómica @Transactional (Isolation.READ_COMMITTED)"]
        MS -->|1. SELECT ... FOR UPDATE| Lock["Pessimistic Lock en planobra"]
        Lock -->|2. UPDATE orden_compra_solicitud (estado=3)| UpdateSol["Cancelar Solicitud Activa y Hermana (RN-MAS-028)"]
        UpdateSol -->|3. INSERT tb_log_devoluciones_obra (origen=5)| InsertLog["Bitácora Inmutable de Auditoría (RN-GLO-001)"]
        InsertLog -->|4. UPDATE planobra (id_estado_plan=9, flg_presupuesto=NULL)| UpdatePlan["Retorno a PRE-LIQUIDADO (RN-MAS-005, RN-MAS-024)"]
    end
    
    ACID -->|Commit Exitoso| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    MS -->|RollbackObraOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms Modal | Diálogo modal con validación reactiva de comentario y bloqueo de doble submit. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y control transaccional declarativo. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Bloqueo pesimista (`LockModeType.PESSIMISTIC_WRITE`) y mutaciones atómicas en una única conexión Writer. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de `sub`/`preferred_username` y scopes granulares. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`tb_log_devoluciones_obra`) | Registro inmutable de trazabilidad conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:rollback`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil exclusivo para dictaminar la devolución y cancelación de compromisos presupuestales en quiebre OPEX.
* **Claims JWT Evaluados:**
  * `iss`: Emisor verificado de AWS Cognito User Pool.
  * `sub` / `preferred_username`: Identificador unívoco del analista para la auditoría inmutable.
  * `custom:segmento`: Debe corresponder a `"MAS_DESPLIEGUE"`.
  * `custom:tipo_financiamiento`: Debe incluir o permitir `"OPEX"`.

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
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado")
                    .hasAuthority("SCOPE_mas_despliegue:quiebres_opex:rollback")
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
  title: API de Gestión y Rollback de Quiebres OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue para devolución de obras OPEX a pre-liquidación.
paths:
  /api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado:
    post:
      summary: Ejecutar devolución y rollback de obra OPEX a estado pre-liquidado
      description: |
        Cancela la solicitud activa de quiebre y su solicitud hermana vinculada, registra
        la traza en la bitácora histórica y retrotrae el Itemplan al estado PRE-LIQUIDADO (9).
      operationId: rollbackObraOpexPreliquidado
      security:
        - OAuth2Bearer:
            - mas_despliegue:quiebres_opex:rollback
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RollbackObraOpexRequestDto'
      responses:
        '200':
          description: Devolución transaccional ejecutada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RollbackObraOpexResponseDto'
        '400':
          description: Datos de entrada inválidos o longitud de justificación insuficiente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponseDto'
        '403':
          description: Acceso denegado por falta de scope o permisos insuficientes.
        '404':
          description: Obra o solicitud de compra no encontrada.
        '409':
          description: Conflicto de concurrencia o estado no elegible para rollback.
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
            mas_despliegue:quiebres_opex:rollback: Permiso para rollback de obras OPEX en quiebre.

  schemas:
    RollbackObraOpexRequestDto:
      type: object
      required:
        - itemplan
        - codigoSolicitud
        - comentario
      properties:
        itemplan:
          type: string
          pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0004455667"
        codigoSolicitud:
          type: string
          example: "2026-08-00543"
        comentario:
          type: string
          minLength: 10
          maxLength: 512
          example: "Falta de saldo proyectado en Línea OPEX de la fase. Se devuelve para re-liquidación"

    RollbackObraOpexResponseDto:
      type: object
      properties:
        success:
          type: boolean
          example: true
        codigoMensaje:
          type: string
          example: "MSG-MAS-SUC-046"
        mensaje:
          type: string
          example: "La obra 26-0004455667 fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."
        itemplan:
          type: string
          example: "26-0004455667"
        idEstadoPlan:
          type: integer
          example: 9
        estadoPlanDesc:
          type: string
          example: "PRE-LIQUIDADO"
        solicitudesCanceladas:
          type: array
          items:
            type: string
          example: ["2026-08-00543", "2026-08-00542"]
        timestamp:
          type: string
          format: date-time
          example: "2026-11-11T15:30:00Z"

    ErrorResponseDto:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-MAS-QBO-008"
        mensaje:
          type: string
          example: "Debe Ingresar un comentario!"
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

public record RollbackObraOpexRequestDto(
    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$", message = "Formato de Itemplan inválido (ej. 26-0004455667)")
    String itemplan,

    @NotBlank(message = "El código de solicitud es obligatorio")
    String codigoSolicitud,

    @NotBlank(message = "{MSG-MAS-QBO-008}")
    @Size(min = 10, max = 512, message = "La justificación debe contener entre 10 y 512 caracteres")
    String comentario
) {}
```

```java
package com.telefonica.gesosis.obras.dto.response;

import java.time.Instant;
import java.util.List;

public record RollbackObraOpexResponseDto(
    boolean success,
    String codigoMensaje,
    String mensaje,
    String itemplan,
    Integer idEstadoPlan,
    String estadoPlanDesc,
    List<String> solicitudesCanceladas,
    Instant timestamp
) {}
```

---

## 5. Entidades JPA y Esquema DDL de Base de Datos (PostgreSQL)

### 5.1 Entidad JPA `PlanobraEntity`
```java
package com.telefonica.gesosis.obras.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.Instant;

@Entity
@Table(name = "planobra")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class PlanobraEntity {

    @Id
    @Column(name = "itemplan", length = 13, nullable = false)
    private String itemplan;

    @Column(name = "id_estado_plan", nullable = false)
    private Integer idEstadoPlan;

    @Column(name = "flg_presupuesto_oc")
    private Integer flgPresupuestoOc;

    @Column(name = "descripcion", length = 1000)
    private String descripcion;

    @Column(name = "fecha_modificacion")
    private Instant fechaModificacion;

    @Column(name = "usuario_modificacion", length = 50)
    private String usuarioModificacion;
}
```

### 5.2 Entidad JPA `LogDevolucionObraEntity`
```java
package com.telefonica.gesosis.obras.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.Instant;

@Entity
@Table(name = "tb_log_devoluciones_obra")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class LogDevolucionObraEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_log_devolucion")
    private Long idLogDevolucion;

    @Column(name = "itemplan", length = 13, nullable = false)
    private String itemplan;

    @Column(name = "id_solicitud", length = 50)
    private String idSolicitud;

    @Column(name = "id_usuario", length = 50, nullable = false)
    private String idUsuario;

    @Column(name = "fecha_registro", nullable = false)
    private Instant fechaRegistro;

    @Column(name = "id_origen", nullable = false)
    private Integer idOrigen; // Origen 5: Rollback desde quiebres OPEX

    @Column(name = "comentario", length = 512, nullable = false)
    private String comentario;
}
```

### 5.3 Esquema DDL Relacional (Amazon Aurora PostgreSQL 15+)
```sql
-- Bitácora inmutable de auditoría para devoluciones de obra
CREATE TABLE IF NOT EXISTS tb_log_devoluciones_obra (
    id_log_devolucion BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(13) NOT NULL,
    id_solicitud VARCHAR(50),
    id_usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_origen INT NOT NULL, -- 5: Quiebre OPEX
    comentario VARCHAR(512) NOT NULL,
    CONSTRAINT fk_log_devolucion_planobra FOREIGN KEY (itemplan) REFERENCES planobra(itemplan)
);

CREATE INDEX IF NOT EXISTS idx_log_devolucion_itemplan ON tb_log_devoluciones_obra(itemplan);
CREATE INDEX IF NOT EXISTS idx_log_devolucion_fecha ON tb_log_devoluciones_obra(fecha_registro DESC);
```

---

## 6. Lógica Transaccional y Reglas de Negocio en Capa de Servicio

```java
package com.telefonica.gesosis.obras.service.impl;

import com.telefonica.gesosis.obras.dto.request.RollbackObraOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.RollbackObraOpexResponseDto;
import com.telefonica.gesosis.obras.entity.LogDevolucionObraEntity;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.exception.BusinessRuleException;
import com.telefonica.gesosis.obras.exception.ResourceNotFoundException;
import com.telefonica.gesosis.obras.repository.LogDevolucionObraRepository;
import com.telefonica.gesosis.obras.repository.OrdenCompraSolicitudRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.RollbackQuiebreOpexService;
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
public class RollbackQuiebreOpexServiceImpl implements RollbackQuiebreOpexService {

    private static final int ESTADO_PLAN_PRE_LIQUIDADO = 9;
    private static final int ESTADO_PLAN_EN_CERTIFICACION = 22;
    private static final int ESTADO_SOLICITUD_CANCELADO = 3;
    private static final int ORIGEN_QUIEBRE_OPEX = 5;
    private static final String MOTIVO_CANCELACION = "CANCELADO DESDE QUIEBRE";

    private final PlanobraRepository planobraRepository;
    private final OrdenCompraSolicitudRepository solicitudRepository;
    private final LogDevolucionObraRepository logDevolucionRepository;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public RollbackObraOpexResponseDto ejecutarRollbackOpex(RollbackObraOpexRequestDto request) {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando rollback OPEX para obra: {} por usuario: {}", request.itemplan(), username);

        // 1. Bloqueo pesimista del Itemplan
        PlanobraEntity obra = planobraRepository.findByItemplanForUpdate(request.itemplan())
            .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-009", "No se encontró el Itemplan: " + request.itemplan()));

        // Validación de elegibilidad
        if (obra.getFlgPresupuestoOc() == null || obra.getFlgPresupuestoOc() == 0) {
            throw new BusinessRuleException("RN-MAS-024", "La obra no presenta condición de quiebre presupuestal activa.");
        }

        List<String> solicitudesCanceladas = new ArrayList<>();

        // 2. Cancelar solicitud de quiebre activa
        int canceladasActivas = solicitudRepository.cancelarSolicitud(
            request.codigoSolicitud(), ESTADO_SOLICITUD_CANCELADO, username, MOTIVO_CANCELACION
        );
        if (canceladasActivas > 0) {
            solicitudesCanceladas.add(request.codigoSolicitud());
        }

        // 3. Cancelar solicitudes hermanas concurrentes (tipo 2 o 3)
        List<String> hermanas = solicitudRepository.findSolicitudesHermanasPendientes(
            request.itemplan(), request.codigoSolicitud(), List.of(2, 3)
        );
        for (String codHermana : hermanas) {
            solicitudRepository.cancelarSolicitud(codHermana, ESTADO_SOLICITUD_CANCELADO, username, MOTIVO_CANCELACION);
            solicitudesCanceladas.add(codHermana);
        }

        // 4. Asentar registro en bitácora inmutable de auditoría (origen 5)
        LogDevolucionObraEntity logAudit = LogDevolucionObraEntity.builder()
            .itemplan(request.itemplan())
            .idSolicitud(request.codigoSolicitud())
            .idUsuario(username)
            .fechaRegistro(Instant.now())
            .idOrigen(ORIGEN_QUIEBRE_OPEX)
            .comentario(request.comentario())
            .build();
        logDevolucionRepository.save(logAudit);

        // 5. Retrotraer Itemplan a PRE-LIQUIDADO (9) y limpiar quiebre (RN-MAS-005, RN-MAS-024)
        obra.setIdEstadoPlan(ESTADO_PLAN_PRE_LIQUIDADO);
        obra.setFlgPresupuestoOc(null);
        obra.setDescripcion("ROLLBACK DESDE BANDEJA DE QUIEBRES OPEX : " + request.comentario());
        obra.setFechaModificacion(Instant.now());
        obra.setUsuarioModificacion(username);
        planobraRepository.save(obra);

        log.info("Rollback OPEX completado exitosamente para obra: {}. Solicitudes canceladas: {}", 
            request.itemplan(), solicitudesCanceladas);

        return new RollbackObraOpexResponseDto(
            true,
            "MSG-MAS-SUC-046",
            String.format("La obra %s fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas.", request.itemplan()),
            request.itemplan(),
            ESTADO_PLAN_PRE_LIQUIDADO,
            "PRE-LIQUIDADO",
            solicitudesCanceladas,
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
    actor Admin as Administrador Financiero (ROLE_ADMIN_FINANCIERO_QUIEBRES)
    participant UI as Consola Quiebres OPEX (Angular 18+)
    participant MS as ms-obras-mas-despliegue (Spring Boot 3)
    participant DB as Amazon Aurora PostgreSQL (Writer)

    Admin->>UI: 1. Hace clic en icnAccionRollbackOpex
    UI->>UI: 2. Abre modal mdlDevolucionObraOpex
    Admin->>UI: 3. Ingresa justificación en txtComentarioDevolucionOpex
    Admin->>UI: 4. Clic en btnConfirmarDevolucionOpex
    UI->>MS: 5. POST /api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado (Bearer JWT, payload)
    
    MS->>MS: 6. Valida scope mas_despliegue:quiebres_opex:rollback
    MS->>DB: 7. BEGIN Transaction (Isolation.READ_COMMITTED)
    MS->>DB: 8. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE
    DB-->>MS: 9. Retorna entidad bloqueada (Pessimistic Lock)
    
    MS->>DB: 10. UPDATE orden_compra_solicitud SET estado = 3, motivo = 'CANCELADO DESDE QUIEBRE' WHERE codigo = ?
    MS->>DB: 11. UPDATE orden_compra_solicitud SET estado = 3 WHERE itemplan = ? AND tipo IN (2,3) AND estado = 1
    MS->>DB: 12. INSERT INTO tb_log_devoluciones_obra (itemplan, id_origen=5, comentario, ...)
    MS->>DB: 13. UPDATE planobra SET id_estado_plan = 9, flg_presupuesto_oc = NULL WHERE itemplan = ?
    
    MS->>DB: 14. COMMIT Transaction
    DB-->>MS: 15. Transacción confirmada
    MS-->>UI: 16. HTTP 200 OK (RollbackObraOpexResponseDto: MSG-MAS-SUC-046)
    UI->>UI: 17. Cierra modal y muestra notificación Toast
    UI->>UI: 18. Actualiza grilla excluyendo la obra devuelta
```

---

## 8. Pruebas Automatizadas y Estrategia de Testing (TDD)

```java
package com.telefonica.gesosis.obras.service;

import com.telefonica.gesosis.obras.dto.request.RollbackObraOpexRequestDto;
import com.telefonica.gesosis.obras.dto.response.RollbackObraOpexResponseDto;
import com.telefonica.gesosis.obras.entity.PlanobraEntity;
import com.telefonica.gesosis.obras.repository.LogDevolucionObraRepository;
import com.telefonica.gesosis.obras.repository.OrdenCompraSolicitudRepository;
import com.telefonica.gesosis.obras.repository.PlanobraRepository;
import com.telefonica.gesosis.obras.service.impl.RollbackQuiebreOpexServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;

import java.util.List;
import java.util.Optional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class RollbackQuiebreOpexServiceTest {

    @Mock private PlanobraRepository planobraRepository;
    @Mock private OrdenCompraSolicitudRepository solicitudRepository;
    @Mock private LogDevolucionObraRepository logDevolucionRepository;

    @InjectMocks private RollbackQuiebreOpexServiceImpl rollbackService;

    @Test
    @DisplayName("Debe ejecutar rollback atómico, cancelar solicitudes y retornar estado PRE-LIQUIDADO")
    void testEjecutarRollbackOpexExitoso() {
        SecurityContextHolder.getContext().setAuthentication(
            new UsernamePasswordAuthenticationToken("carlos.alvarado", "n/a")
        );

        String itemplan = "26-0004455667";
        String solicitud = "2026-08-00543";
        RollbackObraOpexRequestDto request = new RollbackObraOpexRequestDto(
            itemplan, solicitud, "Falta de saldo proyectado en Línea OPEX. Se devuelve a contrata"
        );

        PlanobraEntity obraMock = PlanobraEntity.builder()
            .itemplan(itemplan)
            .idEstadoPlan(22)
            .flgPresupuestoOc(1)
            .build();

        when(planobraRepository.findByItemplanForUpdate(itemplan)).thenReturn(Optional.of(obraMock));
        when(solicitudRepository.cancelarSolicitud(eq(solicitud), eq(3), eq("carlos.alvarado"), anyString())).thenReturn(1);
        when(solicitudRepository.findSolicitudesHermanasPendientes(eq(itemplan), eq(solicitud), anyList()))
            .thenReturn(List.of("2026-08-00542"));

        RollbackObraOpexResponseDto response = rollbackService.ejecutarRollbackOpex(request);

        assertThat(response.success()).isTrue();
        assertThat(response.idEstadoPlan()).isEqualTo(9);
        assertThat(response.estadoPlanDesc()).isEqualTo("PRE-LIQUIDADO");
        assertThat(response.solicitudesCanceladas()).containsExactly(solicitud, "2026-08-00542");

        verify(logDevolucionRepository, times(1)).save(any());
        verify(planobraRepository, times(1)).save(argThat(entity -> 
            entity.getIdEstadoPlan() == 9 && entity.getFlgPresupuestoOc() == null
        ));
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas CloudWatch

### 9.1 Logging Estructurado en Formato JSON
```json
{
  "timestamp": "2026-11-11T15:30:00.125Z",
  "level": "INFO",
  "logger": "com.telefonica.gesosis.obras.service.impl.RollbackQuiebreOpexServiceImpl",
  "message": "Rollback OPEX completado exitosamente para obra: 26-0004455667. Solicitudes canceladas: [2026-08-00543, 2026-08-00542]",
  "context": {
    "itemplan": "26-0004455667",
    "codigoSolicitud": "2026-08-00543",
    "idEstadoPlanAnterior": 22,
    "idEstadoPlanNuevo": 9,
    "usuario": "carlos.alvarado",
    "origen": 5,
    "executionTimeMs": 34
  }
}
```

### 9.2 Métricas de CloudWatch
| Métrica | Namespace | Tipo | Propósito |
|---|---|---|---|
| `RollbackOpexSuccessCount` | `GESOSIS/MasDespliegue/Quiebres` | Counter | Número de rollbacks exitosos de obras OPEX a pre-liquidación. |
| `RollbackOpexConflictCount` | `GESOSIS/MasDespliegue/Quiebres` | Counter | Conflictos de concurrencia o intentos en estados incompatibles. |
| `RollbackOpexLatency` | `GESOSIS/MasDespliegue/Quiebres` | Latency (p95, p99) | Tiempo de ejecución de la transacción completa de rollback. |

---

## 10. Trazabilidad y Dependencias de Arquitectura

* **Componente Invocador:** `Consola Quiebres OPEX` (Angular 18+).
* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md).
* **Módulo Consumidor:** [`Bandeja de Validación de Obras (HU-MAS-013)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-013/HU-MAS-013.md).
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

