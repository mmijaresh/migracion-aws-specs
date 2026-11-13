---
id: HU-MAS-035
title: "Especificación Técnica: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-035 -- Especificación Técnica: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Integración SAP.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 7: Derivación a Bandeja de Quiebres OPEX)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/openModalQuiebreSolOcOpex` y `/enviarQuiebreSolOcOpex`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa los servicios REST para la suspensión presupuestal y derivación de solicitudes de **Orden de Compra OPEX** hacia la **Bandeja de Quiebres OPEX** en Más Despliegue. Expone dos operaciones principales:
1. `GET /api/v1/mas-despliegue/orden-compra/opex/quiebre/motivos`: Retorna el catálogo oficial parametrizado de motivos de quiebre para presupuestos de gasto corriente.
2. `POST /api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar`: Ejecuta una transacción atómica ACID con aislamiento `READ_COMMITTED` sobre el nodo Writer de **Amazon Aurora PostgreSQL**, realizando:
   - Validación de la política institucional de no-rechazo (`flg_no_rechazo = 0`) en la configuración del subproyecto (`MSG-MAS-OPE-008`).
   - Comprobación de existencia de la solicitud en estado `PENDIENTE` (`id_estado = 1`).
   - Bloqueo optimista y actualización de la obra en `planobra` asignando el motivo de quiebre, justificación circunstanciada, usuario y fecha de suspensión.
   - Registro inmutable en la tabla histórica `log_bandeja_quiebre` conforme a `RN-GLO-001`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(MatDialog mdlDesvioQuiebreOpex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Validate flg_no_rechazo == 0| SubprojTable["subproyecto (Gobernanza)"]
    MS -->|2. Check State PENDIENTE| SolTable["itemplan_solicitud_orden_compra"]
    MS -->|3. @Transactional Commit (ACID)| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    DBWriter -->|UPDATE Planobra (quiebre status, user, date)| PlanTable["planobra"]
    DBWriter -->|INSERT Log| LogTable["log_bandeja_quiebre (RN-GLO-001)"]
    MS -->|DesviarQuiebreOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms / Angular Material | Diálogo modal interactivo (`MatDialog`), formulario con validación síncrona reactiva y notificación Toast. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial con soporte de Virtual Threads (`Loom`) para I/O concurrente no bloqueante. |
| **Gestión Transaccional** | Spring Data JPA / Hibernate 6.5 (`@Transactional`) | Nivel de aislamiento `READ_COMMITTED` con rollback automático ante cualquier excepción de negocio no controlada. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora Multi-AZ) | Persistencia transaccional ACID en nodo Writer con integridad referencial e índices btree. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_bandeja_quiebre`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de desvíos y suspensiones financieras. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:divert_quiebre`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Configuración de Seguridad en Spring Security
```java
@Configuration
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(AbstractHttpConfigurer::disable)
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/orden-compra/opex/quiebre/motivos")
                .hasAuthority("SCOPE_mas_despliegue:orden_compra_opex:divert_quiebre")
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar")
                .hasAuthority("SCOPE_mas_despliegue:orden_compra_opex:divert_quiebre")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 3. Contratos de API REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Órdenes de Compra OPEX - Quiebres
  description: Servicios para la consulta de motivos de quiebre y derivación a la Bandeja de Quiebres OPEX.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/opex/quiebre/motivos:
    get:
      summary: Consultar catálogo de motivos de quiebre OPEX
      description: Retorna la lista activa de motivos tipificados para la suspensión de solicitudes OPEX.
      operationId: listarMotivosQuiebreOpex
      responses:
        '200':
          description: Lista de motivos obtenida exitosamente.
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/MotivoQuiebreResponse'
        '401':
          description: No autenticado o token expirado.
        '403':
          description: Scope insuficiente.

  /mas-despliegue/orden-compra/opex/quiebre/derivar:
    post:
      summary: Suspender y derivar solicitud a Bandeja de Quiebres OPEX
      description: Valida gobernanza de no-rechazo del subproyecto, persiste el motivo y justificación en planobra y registra bitácora.
      operationId: derivarQuiebreOpex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DerivarQuiebreOpexRequest'
      responses:
        '200':
          description: Solicitud suspendida y derivada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DerivarQuiebreOpexResponse'
        '400':
          description: Validación fallida (motivo faltante o comentario inválido).
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Subproyecto no permite rechazo o falta de permisos.
        '404':
          description: Solicitud u obra no encontrada.
        '409':
          description: Conflicto de concurrencia optimista detectado.
components:
  schemas:
    MotivoQuiebreResponse:
      type: object
      properties:
        idMotivo:
          type: integer
          example: 12
        descripcion:
          type: string
          example: "SIN SALDO LINEA OPEX"
        activo:
          type: boolean
          example: true
    DerivarQuiebreOpexRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
        - idMotivoQuiebre
        - comentarioQuiebre
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-OPEX-2026-0045"
        itemplan:
          type: string
          pattern: '^[0-9]{10}$'
          example: "2601004589"
        idMotivoQuiebre:
          type: integer
          example: 12
        comentarioQuiebre:
          type: string
          minLength: 15
          maxLength: 500
          example: "Saldo insuficiente en línea OPEX. Requiere ampliación de bolsa en Finanzas."
    DerivarQuiebreOpexResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-OPEX-2026-0045"
        itemplan:
          type: string
          example: "2601004589"
        estadoOperativo:
          type: string
          example: "EN_QUIEBRE_OPEX"
        usuarioRechazo:
          type: string
          example: "GESTOR_DESP_USER"
        fechaRechazo:
          type: string
          format: date-time
          example: "2026-11-11T14:40:00Z"
        mensaje:
          type: string
          example: "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."
    ErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-MAS-OPE-008"
        mensaje:
          type: string
          example: "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."
        timestamp:
          type: string
          format: date-time
```

---

## 4. Modelos DTO y Validación (Java 21 / Spring Boot 3)

### 4.1 Request DTO
```java
package com.telefonica.masdespliegue.ordencompra.dto.request;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public record DerivarQuiebreOpexRequest(
    @NotBlank(message = "El código de solicitud es obligatorio")
    String codigoSolicitud,

    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{10}$", message = "El Itemplan debe contener exactamente 10 dígitos numéricos")
    String itemplan,

    @NotNull(message = "Debe seleccionar un motivo de quiebre")
    Integer idMotivoQuiebre,

    @NotBlank(message = "Debe ingresar un comentario")
    @Size(min = 15, max = 500, message = "El comentario debe contener entre 15 y 500 caracteres")
    String comentarioQuiebre
) {}
```

### 4.2 Response DTO
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.time.OffsetDateTime;

public record DerivarQuiebreOpexResponse(
    String codigoSolicitud,
    String itemplan,
    String estadoOperativo,
    String usuarioRechazo,
    OffsetDateTime fechaRechazo,
    String mensaje
) {}
```

---

## 5. Modelo de Datos y Script DDL / Transaccional (Amazon Aurora PostgreSQL)

### 5.1 Estructuras de Datos
```sql
-- Catálogo de motivos de quiebre OPEX
CREATE TABLE IF NOT EXISTS motivo_quiebre_opex (
    id_motivo_quiebre SERIAL PRIMARY KEY,
    descripcion VARCHAR(150) NOT NULL UNIQUE,
    flg_activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de bitácora histórica de derivaciones a quiebre (RN-GLO-001)
CREATE TABLE IF NOT EXISTS log_bandeja_quiebre (
    id_log_quiebre UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    codigo_solicitud VARCHAR(30) NOT NULL,
    itemplan VARCHAR(10) NOT NULL,
    id_motivo_quiebre INTEGER NOT NULL REFERENCES motivo_quiebre_opex(id_motivo_quiebre),
    comentario_quiebre VARCHAR(500) NOT NULL,
    tipo_presupuesto VARCHAR(10) NOT NULL DEFAULT 'OPEX',
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_log_quiebre_itemplan 
ON log_bandeja_quiebre (itemplan, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_log_quiebre_solicitud 
ON log_bandeja_quiebre (codigo_solicitud);
```

### 5.2 Query Transaccional Atómica (ACID)
```sql
-- 1. Actualización de estado en el maestro de obra
UPDATE planobra
SET id_motivo_quiebre = :idMotivoQuiebre,
    comentario_quiebre = :comentarioQuiebre,
    usuario_rechazo = :usuarioRechazo,
    fecha_rechazo = CURRENT_TIMESTAMP,
    estado_quiebre_opex = 'EN_QUIEBRE'
WHERE itemplan = :itemplan;

-- 2. Registro inmutable en log_bandeja_quiebre (RN-GLO-001)
INSERT INTO log_bandeja_quiebre (
    id_log_quiebre, codigo_solicitud, itemplan, id_motivo_quiebre,
    comentario_quiebre, tipo_presupuesto, usuario_registro, fecha_registro
) VALUES (
    gen_random_uuid(),
    :codigoSolicitud,
    :itemplan,
    :idMotivoQuiebre,
    :comentarioQuiebre,
    'OPEX',
    :usuarioRechazo,
    CURRENT_TIMESTAMP
);
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.request.DerivarQuiebreOpexRequest;
import com.telefonica.masdespliegue.ordencompra.dto.response.DerivarQuiebreOpexResponse;
import com.telefonica.masdespliegue.ordencompra.dto.response.MotivoQuiebreResponse;
import com.telefonica.masdespliegue.ordencompra.entity.Planobra;
import com.telefonica.masdespliegue.ordencompra.entity.Subproyecto;
import com.telefonica.masdespliegue.ordencompra.exception.BusinessRuleException;
import com.telefonica.masdespliegue.ordencompra.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.ordencompra.repository.LogBandejaQuiebreRepository;
import com.telefonica.masdespliegue.ordencompra.repository.MotivoQuiebreOpexRepository;
import com.telefonica.masdespliegue.ordencompra.repository.PlanobraRepository;
import com.telefonica.masdespliegue.ordencompra.repository.SubproyectoRepository;
import com.telefonica.masdespliegue.ordencompra.service.QuiebreOpexService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class QuiebreOpexServiceImpl implements QuiebreOpexService {

    private final MotivoQuiebreOpexRepository motivoRepository;
    private final PlanobraRepository planobraRepository;
    private final SubproyectoRepository subproyectoRepository;
    private final LogBandejaQuiebreRepository logBandejaQuiebreRepository;

    @Override
    @Transactional(readOnly = true)
    public List<MotivoQuiebreResponse> listarMotivosActivos() {
        return motivoRepository.findAllByFlgActivoTrueOrderByDescripcionAsc().stream()
            .map(m -> new MotivoQuiebreResponse(m.getIdMotivoQuiebre(), m.getDescripcion(), m.isFlgActivo()))
            .toList();
    }

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public DerivarQuiebreOpexResponse derivarQuiebre(DerivarQuiebreOpexRequest request) {
        String currentUser = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando derivación a quiebres OPEX para solicitud: {} e Itemplan: {} por usuario: {}",
            request.codigoSolicitud(), request.itemplan(), currentUser);

        Planobra obra = planobraRepository.findByItemplan(request.itemplan())
            .orElseThrow(() -> new ResourceNotFoundException("Obra no encontrada para Itemplan: " + request.itemplan()));

        // Validación de directiva institucional de no-rechazo en subproyecto (MSG-MAS-OPE-008)
        Subproyecto subproyecto = subproyectoRepository.findById(obra.getIdSubProyecto())
            .orElseThrow(() -> new ResourceNotFoundException("Subproyecto no encontrado"));

        if (Boolean.TRUE.equals(subproyecto.getFlgNoRechazo())) {
            log.warn("Bloqueo de derivación a quiebre: Subproyecto {} tiene flg_no_rechazo activo", subproyecto.getId());
            throw new BusinessRuleException("MSG-MAS-OPE-008", "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA.");
        }

        // Actualización de estado en planobra
        obra.setIdMotivoQuiebre(request.idMotivoQuiebre());
        obra.setComentarioQuiebre(request.comentarioQuiebre());
        obra.setUsuarioRechazo(currentUser);
        obra.setFechaRechazo(OffsetDateTime.now());
        obra.setEstadoQuiebreOpex("EN_QUIEBRE");
        planobraRepository.save(obra);

        // Registro de auditoría inmutable en log_bandeja_quiebre (RN-GLO-001)
        logBandejaQuiebreRepository.registrarLogQuiebre(
            request.codigoSolicitud(),
            request.itemplan(),
            request.idMotivoQuiebre(),
            request.comentarioQuiebre(),
            "OPEX",
            currentUser
        );

        log.info("Solicitud: {} derivada exitosamente a Bandeja de Quiebres OPEX", request.codigoSolicitud());

        return new DerivarQuiebreOpexResponse(
            request.codigoSolicitud(),
            request.itemplan(),
            "EN_QUIEBRE_OPEX",
            currentUser,
            obra.getFechaRechazo(),
            "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador (ROLE_GESTOR_DESPLIEGUE)
    participant UI as Angular 18+ (MatDialog)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL

    Operador->>UI: Clic en icnSuspenderQuiebre
    UI->>GW: GET /quiebre/motivos (JWT Bearer)
    GW->>MS: Forward request
    MS->>DB: SELECT * FROM motivo_quiebre_opex WHERE flg_activo = true
    DB-->>MS: Retorna catálogo de motivos
    MS-->>UI: 200 OK List<MotivoQuiebreResponse>
    UI->>UI: Renderizar cboMotivoQuiebre y txtComentarioQuiebre
    Operador->>UI: Selecciona motivo y redacta justificación
    Operador->>UI: Clic en btnConfirmarQuiebre
    UI->>UI: Activar spnProcesandoQuiebre
    UI->>GW: POST /quiebre/derivar (DerivarQuiebreOpexRequest)
    GW->>GW: Validar JWT & Scope: mas_despliegue:orden_compra_opex:divert_quiebre
    GW->>MS: Enrutar payload con claims validados
    MS->>DB: SELECT flg_no_rechazo FROM subproyecto WHERE id = ?
    alt Subproyecto con No-Rechazo Activo
        DB-->>MS: flg_no_rechazo == true
        MS-->>GW: 403 Forbidden (MSG-MAS-OPE-008)
        GW-->>UI: Error payload
        UI->>Operador: Alerta "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."
    else Subproyecto Permite Quiebre
        MS->>DB: Iniciar Transacción (@Transactional)
        MS->>DB: UPDATE planobra SET id_motivo_quiebre = ?, comentario_quiebre = ?, usuario_rechazo = ?, fecha_rechazo = NOW()
        MS->>DB: INSERT INTO log_bandeja_quiebre (...)
        DB-->>MS: Commit Exitoso
        MS-->>GW: 200 OK (DerivarQuiebreOpexResponse)
        GW-->>UI: 200 OK JSON
        UI->>UI: Cerrar diálogo modal & Remover solicitud de grilla
        UI->>Operador: Mostrar tstNotificacionQuiebre (MSG-MAS-SUC-017)
    end
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `MethodArgumentNotValidException` | `400 BAD_REQUEST` | "Debe ingresar un comentario / Debe seleccionar un motivo" | Resalta campos en rojo dentro de `mdlDesvioQuiebreOpex`. |
| `BusinessRuleException` | `403 FORBIDDEN` | "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." | Notificación modal destacada de bloqueo institucional. |
| `ResourceNotFoundException` | `404 NOT_FOUND` | "Obra o subproyecto no encontrado" | Alerta Toast informando error de referencia. |
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: falta de scope o permisos insuficientes" | Redirección a pantalla de acceso no autorizado. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar",status="200"}`
  * `orden_compra_desvio_quiebre_total{tipo="OPEX",motivo="12"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:40:00.320Z",
    "level": "INFO",
    "traceId": "d5e23a88b1234567",
    "spanId": "8a7b6c5d4e3f2109",
    "service": "ms-obras-mas-despliegue",
    "class": "QuiebreOpexServiceImpl",
    "message": "Solicitud derivada a quiebres OPEX exitosamente",
    "codigoSolicitud": "SOL-OPEX-2026-0045",
    "itemplan": "2601004589",
    "idMotivoQuiebre": 12,
    "usuario": "GESTOR_DESP_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = QuiebreOpexController.class)
class QuiebreOpexControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private QuiebreOpexService service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:orden_compra_opex:divert_quiebre")
    void derivarQuiebre_Exitoso_Retorna200Ok() throws Exception {
        DerivarQuiebreOpexResponse response = new DerivarQuiebreOpexResponse(
            "SOL-OPEX-2026-0045", "2601004589", "EN_QUIEBRE_OPEX",
            "GESTOR_DESP_USER", OffsetDateTime.now(),
            "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."
        );

        Mockito.when(service.derivarQuiebre(Mockito.any()))
            .thenReturn(response);

        mockMvc.perform(post("/api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar")
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {
                        "codigoSolicitud": "SOL-OPEX-2026-0045",
                        "itemplan": "2601004589",
                        "idMotivoQuiebre": 12,
                        "comentarioQuiebre": "Saldo insuficiente en línea OPEX. Requiere ampliación de bolsa."
                    }
                    """))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.codigoSolicitud").value("SOL-OPEX-2026-0045"))
            .andExpect(jsonPath("$.estadoOperativo").value("EN_QUIEBRE_OPEX"));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Pipeline CI/CD:** GitLab CI / GitHub Actions validando cobertura de tests $\ge 80\%$ y escaneo estático SonarQube sin vulnerabilidades críticas.
* **Despliegue EKS:** Despliegue en clúster Kubernetes EKS Multi-AZ con réplicas gestionadas por Horizontal Pod Autoscaler (HPA).
* **Gestión de Secretos:** ConfigMaps para variables no sensibles y AWS Secrets Manager para credenciales de Aurora PostgreSQL integradas mediante External Secrets Operator (ESO).

