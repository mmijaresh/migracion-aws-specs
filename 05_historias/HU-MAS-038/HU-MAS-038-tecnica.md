---
id: HU-MAS-038
title: "Especificación Técnica: Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-038 -- Especificación Técnica: Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Integración SAP.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/liberarSolicitudRobotRPA`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio transaccional para la confirmación del dictamen de liberación financiera y reasignación de PEP en solicitudes de **Orden de Compra CAPEX** en estado de quiebre (`flg_presupuesto_oc IN (1, 2)`) en Más Despliegue. Ejecuta una transacción atómica ACID con aislamiento `READ_COMMITTED` sobre el nodo Writer de **Amazon Aurora PostgreSQL**, realizando:
1. Comprobación de existencia de la obra y solicitud en quiebre presupuestal activo (`RN-MAS-024`).
2. Actualización de `pep1` en `planobra` y derivación automática de `pep2` con el sufijo `-001` si la acción seleccionada es reasignación (`accion == 'S'`), validando formato estricto bajo regex `^P-[0-9]{4}-[0-9]{2}-[0-9]{4}-[0-9]{5}$` (`RN-MAS-010`).
3. Limpieza de la bandera de quiebre (`flg_presupuesto_oc = NULL`), registrando el usuario y marca temporal de resolución.
4. **Sincronización Transaccional (`RN-MAS-008`):** Si la obra registra solicitudes de edición acopladas a una certificación en espera (`tipo_solicitud = 3`), promueve de forma atómica la certificación al estado `PENDIENTE` (`id_estado = 1`), restableciendo su circuito de aprobación y firmas.
5. Inserción inmutable de la traza de auditoría en `log_auditoria_transaccional` (`RN-GLO-001`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlLiberarSolicitud)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Validate Action & Formats| Validator["Bean Validation + Regex PEP"]
    MS -->|2. @Transactional Commit (ACID)| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    DBWriter -->|UPDATE Planobra (pep1, pep2, flg=NULL)| PlanTable["planobra"]
    DBWriter -->|UPDATE Solicitud Certificacion (RN-MAS-008)| SolTable["itemplan_solicitud_orden_compra"]
    DBWriter -->|INSERT Auditoria| AuditTable["log_auditoria_transaccional (RN-GLO-001)"]
    MS -->|LiberarQuiebreCapexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Forms / Angular Material | Modal interactivo (`MatDialog`), formulario reactivo con validadores condicionales y máscara de entrada. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio empresarial con Virtual Threads para I/O concurrente no bloqueante. |
| **Gestión Transaccional** | Spring Data JPA / Hibernate 6.5 (`@Transactional`) | Nivel de aislamiento `READ_COMMITTED` y rollback automático ante cualquier fallo de persistencia. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Persistencia ACID directa sobre nodo Writer con integridad referencial e índices btree. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_transaccional`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de dictámenes y cambios de PEP. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:liberar`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Evaluación y dictamen de liberación.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Aprobación y reasignación de fondos de capital.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`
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
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/orden-compra/capex/quiebre/liberar")
                .hasAuthority("SCOPE_mas_despliegue:quiebres_capex:liberar")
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
  title: API de Liberación de Quiebres CAPEX - Más Despliegue
  description: Servicio transaccional para la liberación presupuestal y reasignación de PEP en órdenes CAPEX.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/capex/quiebre/liberar:
    post:
      summary: Dictaminar liberación de solicitud en quiebre CAPEX
      description: Levanta la marca de quiebre, opcionalmente actualiza la PEP 1 y autoderiva la PEP 2, y promueve certificaciones acopladas.
      operationId: liberarQuiebreCapex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LiberarQuiebreCapexRequest'
      responses:
        '200':
          description: Solicitud liberada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LiberarQuiebreCapexResponse'
        '400':
          description: Formulario inválido o formato de PEP 1 incorrecto.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Falta de scope o permisos insuficientes.
        '404':
          description: Solicitud u obra no encontrada.
components:
  schemas:
    LiberarQuiebreCapexRequest:
      type: object
      required:
        - codigoSolicitud
        - itemplan
        - accion
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-2026-00458"
        itemplan:
          type: string
          pattern: '^[0-9]{10}$'
          example: "2601004589"
        accion:
          type: string
          enum: [S, P]
          description: "S: Cambiar PEP (requiere newPep1), P: Liberar manteniendo PEP actual"
          example: "S"
        newPep1:
          type: string
          pattern: '^P-[0-9]{4}-[0-9]{2}-[0-9]{4}-[0-9]{5}$'
          example: "P-2026-01-1002-00001"
    LiberarQuiebreCapexResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-2026-00458"
        itemplan:
          type: string
          example: "2601004589"
        estadoOperativo:
          type: string
          example: "LIBERADO"
        pep1Asignada:
          type: string
          example: "P-2026-01-1002-00001"
        pep2Asignada:
          type: string
          example: "P-2026-01-1002-00001-001"
        certificacionPromovida:
          type: boolean
          example: true
        usuarioLibera:
          type: string
          example: "ANALISTA_GETEC_USER"
        fechaLibera:
          type: string
          format: date-time
          example: "2026-11-11T14:50:00Z"
        mensaje:
          type: string
          example: "La solicitud SOL-2026-00458 de la obra 2601004589 ha sido liberada exitosamente."
    ErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-MAS-QBR-004"
        mensaje:
          type: string
          example: "Debe ingresar una pep1 para guardar."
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
import jakarta.validation.constraints.Pattern;

public record LiberarQuiebreCapexRequest(
    @NotBlank(message = "El código de solicitud es obligatorio")
    String codigoSolicitud,

    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{10}$", message = "El Itemplan debe contener exactamente 10 dígitos numéricos")
    String itemplan,

    @NotBlank(message = "Debe seleccionar una acción para guardar.")
    @Pattern(regexp = "^[SP]$", message = "La acción debe ser 'S' (Cambiar PEP) o 'P' (Liberar PEP actual)")
    String accion,

    @Pattern(regexp = "^P-[0-9]{4}-[0-9]{2}-[0-9]{4}-[0-9]{5}$", message = "Formato de PEP 1 inválido (P-0000-00-0000-00000)")
    String newPep1
) {}
```

### 4.2 Response DTO
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.time.OffsetDateTime;

public record LiberarQuiebreCapexResponse(
    String codigoSolicitud,
    String itemplan,
    String estadoOperativo,
    String pep1Asignada,
    String pep2Asignada,
    boolean certificacionPromovida,
    String usuarioLibera,
    OffsetDateTime fechaLibera,
    String mensaje
) {}
```

---

## 5. Modelo de Datos y Script DDL / Transaccional (Amazon Aurora PostgreSQL)

```sql
-- 1. Actualización de Planobra (Limpieza de quiebre y opcional cambio de PEP)
UPDATE planobra
SET pep1 = CASE WHEN :accion = 'S' THEN :newPep1 ELSE pep1 END,
    pep2 = CASE WHEN :accion = 'S' THEN CONCAT(:newPep1, '-001') ELSE pep2 END,
    flg_presupuesto_oc = NULL,
    usuario_libera_quiebre = :usuario,
    fecha_libera_quiebre = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan;

-- 2. Sincronización de Certificación Concurrente (RN-MAS-008)
UPDATE itemplan_solicitud_orden_compra
SET id_estado = 1,
    fecha_modificacion = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan
  AND tipo_solicitud = 3
  AND id_estado = 4; -- Estado detenido esperando edición

-- 3. Registro de Auditoría Inmutable (RN-GLO-001)
INSERT INTO log_auditoria_transaccional (
    id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
) VALUES (
    gen_random_uuid(), 'planobra', :itemplan,
    CASE WHEN :accion = 'S' THEN 'LIBERAR_Y_CAMBIAR_PEP_CAPEX' ELSE 'LIBERAR_PEP_ACTUAL_CAPEX' END,
    jsonb_build_object(
        'codigoSolicitud', :codigoSolicitud,
        'accion', :accion,
        'newPep1', :newPep1,
        'newPep2', CASE WHEN :accion = 'S' THEN CONCAT(:newPep1, '-001') ELSE NULL END
    ),
    :usuario, CURRENT_TIMESTAMP
);
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.request.LiberarQuiebreCapexRequest;
import com.telefonica.masdespliegue.ordencompra.dto.response.LiberarQuiebreCapexResponse;
import com.telefonica.masdespliegue.ordencompra.entity.Planobra;
import com.telefonica.masdespliegue.ordencompra.exception.BusinessRuleException;
import com.telefonica.masdespliegue.ordencompra.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.ordencompra.repository.ItemplanSolicitudOrdenCompraRepository;
import com.telefonica.masdespliegue.ordencompra.repository.LogAuditoriaTransaccionalRepository;
import com.telefonica.masdespliegue.ordencompra.repository.PlanobraRepository;
import com.telefonica.masdespliegue.ordencompra.service.LiberarQuiebreCapexService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;
import java.util.UUID;

@Slf4j
@Service
@RequiredArgsConstructor
public class LiberarQuiebreCapexServiceImpl implements LiberarQuiebreCapexService {

    private final PlanobraRepository planobraRepository;
    private final ItemplanSolicitudOrdenCompraRepository solicitudRepository;
    private final LogAuditoriaTransaccionalRepository auditoriaRepository;

    private static final String ACCION_CAMBIAR_PEP = "S";
    private static final int TIPO_CERTIFICACION = 3;
    private static final int ESTADO_PENDIENTE = 1;
    private static final int ESTADO_DETENIDO_ESPERANDO_EDICION = 4;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public LiberarQuiebreCapexResponse liberarQuiebre(LiberarQuiebreCapexRequest request) {
        String currentUser = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando dictamen de liberación CAPEX para solicitud: {} e Itemplan: {} por usuario: {}",
            request.codigoSolicitud(), request.itemplan(), currentUser);

        Planobra obra = planobraRepository.findByItemplan(request.itemplan())
            .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBR-008", "No se encontró el código de solicitud o Itemplan."));

        // Validación de PEP si la opción es 'S'
        String newPep1 = obra.getPep1();
        String newPep2 = obra.getPep2();

        if (ACCION_CAMBIAR_PEP.equalsIgnoreCase(request.accion())) {
            if (request.newPep1() == null || request.newPep1().isBlank()) {
                throw new BusinessRuleException("MSG-MAS-QBR-004", "Debe ingresar una pep1 para guardar.");
            }
            newPep1 = request.newPep1().trim();
            newPep2 = newPep1 + "-001"; // Derivación automática de PEP 2 base (RN-MAS-010)
            obra.setPep1(newPep1);
            obra.setPep2(newPep2);
        }

        // Limpieza de condición de quiebre (RN-MAS-024)
        obra.setFlgPresupuestoOc(null);
        obra.setUsuarioLiberaQuiebre(currentUser);
        obra.setFechaLiberaQuiebre(OffsetDateTime.now());
        planobraRepository.save(obra);

        // Regla de sincronización con certificación acoplada (RN-MAS-008)
        boolean certPromovida = false;
        var solCertOpt = solicitudRepository.findByItemplanAndTipoSolicitudAndIdEstado(
            request.itemplan(), TIPO_CERTIFICACION, ESTADO_DETENIDO_ESPERANDO_EDICION);

        if (solCertOpt.isPresent()) {
            var cert = solCertOpt.get();
            cert.setIdEstado(ESTADO_PENDIENTE);
            cert.setFechaModificacion(OffsetDateTime.now());
            solicitudRepository.save(cert);
            certPromovida = true;
            log.info("Solicitud de certificación {} promovida automáticamente a PENDIENTE según RN-MAS-008", cert.getCodigoSolicitud());
        }

        // Auditoría inmutable (RN-GLO-001)
        String accionAudit = ACCION_CAMBIAR_PEP.equalsIgnoreCase(request.accion()) 
            ? "LIBERAR_Y_CAMBIAR_PEP_CAPEX" : "LIBERAR_PEP_ACTUAL_CAPEX";

        auditoriaRepository.registrarAuditoria(
            UUID.randomUUID(),
            "planobra",
            request.itemplan(),
            accionAudit,
            currentUser,
            String.format("{\"solicitud\":\"%s\",\"accion\":\"%s\",\"pep1\":\"%s\",\"pep2\":\"%s\",\"certPromovida\":%b}",
                request.codigoSolicitud(), request.accion(), newPep1, newPep2, certPromovida)
        );

        log.info("Solicitud: {} e Itemplan: {} liberadas exitosamente de quiebre CAPEX", request.codigoSolicitud(), request.itemplan());

        return new LiberarQuiebreCapexResponse(
            request.codigoSolicitud(),
            request.itemplan(),
            "LIBERADO",
            newPep1,
            newPep2,
            certPromovida,
            currentUser,
            obra.getFechaLiberaQuiebre(),
            String.format("La solicitud %s de la obra %s ha sido liberada exitosamente.", request.codigoSolicitud(), request.itemplan())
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
    participant UI as Angular 18+ (mdlLiberarSolicitud)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL

    Analista->>UI: Clic en icnAccionLiberar
    UI->>UI: Desplegar modal mdlLiberarSolicitud
    Analista->>UI: Selecciona opción "CAMBIAR PEP" e ingresa newPep1
    Analista->>UI: Clic en btnAceptarLiberar
    UI->>UI: Activar spnProcesandoLiberacion
    UI->>GW: POST /quiebre/liberar (LiberarQuiebreCapexRequest)
    GW->>GW: Validar JWT & Scope: mas_despliegue:quiebres_capex:liberar
    GW->>MS: Enrutar payload con claims ABAC
    MS->>DB: Iniciar Transacción (@Transactional)
    MS->>DB: UPDATE planobra SET pep1 = ?, pep2 = ?, flg_presupuesto_oc = NULL
    alt Existe Certificación Acoplada (RN-MAS-008)
        MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 1 WHERE tipo = 3
    end
    MS->>DB: INSERT INTO log_auditoria_transaccional (RN-GLO-001)
    DB-->>MS: Commit Exitoso
    MS-->>GW: 200 OK (LiberarQuiebreCapexResponse)
    GW-->>UI: 200 OK JSON
    UI->>UI: Cerrar diálogo modal & Actualizar grilla de quiebres
    UI->>Analista: Mostrar tstNotificacionQuiebres (MSG-MAS-SUC-038)
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `BusinessRuleException` | `400 BAD_REQUEST` | "Debe ingresar una pep1 para guardar." | Resalta el campo `txtNuevaPep1` en rojo dentro del modal. |
| `ResourceNotFoundException` | `404 NOT_FOUND` | "No se encontró el código de solicitud o Itemplan." | Alerta modal informando inconsistencia de clave primaria. |
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: falta de scope o privilegios insuficientes." | Redirección a pantalla 403 con mensaje `MSG-MAS-QBR-002`. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/capex/quiebre/liberar",status="200"}`
  * `quiebres_capex_liberados_total{accion="S"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:50:00.180Z",
    "level": "INFO",
    "traceId": "c3d4e5f6a7b80920",
    "spanId": "fedcba9876543210",
    "service": "ms-obras-mas-despliegue",
    "class": "LiberarQuiebreCapexServiceImpl",
    "message": "Solicitud liberada de quiebre exitosamente",
    "codigoSolicitud": "SOL-2026-00458",
    "itemplan": "2601004589",
    "accion": "S",
    "newPep1": "P-2026-01-1002-00001",
    "certificacionPromovida": true,
    "usuario": "ANALISTA_GETEC_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = QuiebreCapexLiberarController.class)
class QuiebreCapexLiberarControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private LiberarQuiebreCapexService service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:quiebres_capex:liberar")
    void liberarQuiebre_ExitosoConNuevaPep_Retorna200Ok() throws Exception {
        LiberarQuiebreCapexResponse response = new LiberarQuiebreCapexResponse(
            "SOL-2026-00458", "2601004589", "LIBERADO",
            "P-2026-01-1002-00001", "P-2026-01-1002-00001-001",
            true, "ANALISTA_GETEC_USER", OffsetDateTime.now(),
            "La solicitud SOL-2026-00458 de la obra 2601004589 ha sido liberada exitosamente."
        );

        Mockito.when(service.liberarQuiebre(Mockito.any())).thenReturn(response);

        mockMvc.perform(post("/api/v1/mas-despliegue/orden-compra/capex/quiebre/liberar")
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {
                        "codigoSolicitud": "SOL-2026-00458",
                        "itemplan": "2601004589",
                        "accion": "S",
                        "newPep1": "P-2026-01-1002-00001"
                    }
                    """))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.codigoSolicitud").value("SOL-2026-00458"))
            .andExpect(jsonPath("$.estadoOperativo").value("LIBERADO"))
            .andExpect(jsonPath("$.certificacionPromovida").value(true));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Pipeline CI/CD:** GitLab CI / GitHub Actions con compresión de imágenes OCI distroless, análisis SonarQube con Quality Gate A (cobertura $\ge 80\%$) y escaneo de vulnerabilidades Trivy sin hallazgos High/Critical.
* **Despliegue EKS:** Pods balanceados en múltiples zonas de disponibilidad con réplicas gestionadas por Horizontal Pod Autoscaler (HPA) con umbral de CPU al 70%.
* **Gestión de Secretos:** Integración con AWS Secrets Manager mediante External Secrets Operator (ESO) para credenciales dinámicas de Aurora PostgreSQL.

