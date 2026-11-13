---
id: HU-MAS-034
title: "Especificación Técnica: Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-034 -- Especificación Técnica: Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Datos.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 6: Validación de Anulación de Posición OC)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/validarAnulacionOcOpex`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio transaccional para la confirmación formal y baja administrativa de solicitudes de **Anulación de Posición de Orden de Compra OPEX** (`tipo_solicitud = 4`) en Más Despliegue. Ejecuta una transacción atómica ACID con aislamiento `READ_COMMITTED` sobre el nodo Writer de **Amazon Aurora PostgreSQL**, realizando:
1. Comprobación de existencia de la solicitud con `tipo_solicitud = 4` y estado `PENDIENTE` (`id_estado = 1`).
2. Control de concurrencia optimista (`@Version`) para impedir actualizaciones simultáneas (`RN-GLO-002`).
3. Actualización de la solicitud al estado **`ATENDIDO`** (`id_estado = 2`), registrando el usuario ejecutor y la marca temporal de resolución.
4. Registro de la baja de la posición en el maestro de obra (`planobra`), desafectando los compromisos presupuestales imputados al Centro de Costos y Cuenta Contable.
5. Inserción de la traza de auditoría inmutable en `log_auditoria_transaccional` (`RN-GLO-001`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(MatDialog mdlConfirmarAnulacionOpex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Validate State (id_estado=1, tipo=4)| SolCheck["itemplan_solicitud_orden_compra"]
    MS -->|2. @Transactional Commit (ACID)| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    DBWriter -->|UPDATE Solicitud (estado=2, user, date)| SolTable["itemplan_solicitud_orden_compra"]
    DBWriter -->|UPDATE Planobra (posicion baja)| PlanobraTable["planobra"]
    DBWriter -->|INSERT Auditoría| AuditTable["log_auditoria_transaccional (RN-GLO-001)"]
    MS -->|AnulacionPosicionOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material 18 | Diálogo modal interactivo (`MatDialog`), componente reactivo y notificación Toast. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`) para I/O concurrente no bloqueante. |
| **Gestión Transaccional** | Spring Data JPA / Hibernate 6.5 (`@Transactional`) | Nivel de aislamiento `READ_COMMITTED` y bloqueo optimista (`@Version`) contra condiciones de carrera. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora Multi-AZ) | Persistencia transaccional ACID en nodo Writer con integridad referencial. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_transaccional`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de bajas administrativas. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:cancel_position`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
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
                .requestMatchers(HttpMethod.PUT, "/api/v1/mas-despliegue/orden-compra/opex/solicitud/*/anular-posicion")
                .hasAuthority("SCOPE_mas_despliegue:orden_compra_opex:cancel_position")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 3. Contrato de API REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Órdenes de Compra OPEX - Más Despliegue
  description: Servicio de confirmación y baja de posiciones de Orden de Compra OPEX.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/anular-posicion:
    put:
      summary: Confirmar la anulación de la posición de Orden de Compra OPEX
      description: Valida que la solicitud sea de tipo 4 en estado PENDIENTE, ejecuta la baja en el maestro de obra y transita la solicitud a ATENDIDO.
      operationId: anularPosicionOcOpex
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código único de la solicitud de anulación de posición OPEX.
          schema:
            type: string
            example: "SOL-OPEX-2026-0089"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AnularPosicionOpexRequest'
      responses:
        '200':
          description: Anulación de posición confirmada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AnularPosicionOpexResponse'
        '400':
          description: Estado de solicitud inválido o tipo de solicitud incorrecto.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Scope insuficiente o perfil no autorizado.
        '404':
          description: Solicitud de orden de compra no encontrada.
        '409':
          description: Conflicto de concurrencia optimista detectado.
components:
  schemas:
    AnularPosicionOpexRequest:
      type: object
      required:
        - itemplan
        - version
      properties:
        itemplan:
          type: string
          pattern: '^[0-9]{10}$'
          example: "2601004589"
        version:
          type: integer
          description: Número de versión de concurrencia optimista.
          example: 1
        motivoBaja:
          type: string
          maxLength: 250
          example: "Desistimiento de requerimiento operativo por replanificación de zona."
    AnularPosicionOpexResponse:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "SOL-OPEX-2026-0089"
        itemplan:
          type: string
          example: "2601004589"
        estadoAnterior:
          type: string
          example: "PENDIENTE"
        estadoNuevo:
          type: string
          example: "ATENDIDO"
        usuarioValida:
          type: string
          example: "ADMIN_OC_USER"
        fechaValida:
          type: string
          format: date-time
          example: "2026-11-11T14:35:00Z"
        mensaje:
          type: string
          example: "Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."
    ErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: "ERR-MAS-005"
        mensaje:
          type: string
          example: "La solicitud ya fue procesada o no se encuentra en estado pendiente."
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

public record AnularPosicionOpexRequest(
    @NotBlank(message = "El Itemplan es obligatorio")
    @Pattern(regexp = "^[0-9]{10}$", message = "El Itemplan debe contener exactamente 10 dígitos numéricos")
    String itemplan,

    @NotNull(message = "El número de versión es obligatorio para el control de concurrencia")
    Integer version,

    @Size(max = 250, message = "El motivo de baja no debe superar los 250 caracteres")
    String motivoBaja
) {}
```

### 4.2 Response DTO
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.time.OffsetDateTime;

public record AnularPosicionOpexResponse(
    String codigoSolicitud,
    String itemplan,
    String estadoAnterior,
    String estadoNuevo,
    String usuarioValida,
    OffsetDateTime fechaValida,
    String mensaje
) {}
```

---

## 5. Modelo de Datos y Script DDL / Transaccional (Amazon Aurora PostgreSQL)

### 5.1 Estructuras de Datos Existentes
```sql
-- Tabla principal de solicitudes de órdenes de compra
CREATE TABLE IF NOT EXISTS itemplan_solicitud_orden_compra (
    id_solicitud BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(30) NOT NULL UNIQUE,
    itemplan VARCHAR(10) NOT NULL,
    tipo_solicitud SMALLINT NOT NULL, -- 1: Creación, 2: Anulación OC, 3: Certificación, 4: Anulación Posición
    id_estado SMALLINT NOT NULL DEFAULT 1, -- 1: PENDIENTE, 2: ATENDIDO, 3: CANCELADO
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_valida VARCHAR(50),
    fecha_valida TIMESTAMP WITH TIME ZONE,
    version INTEGER NOT NULL DEFAULT 0,
    CONSTRAINT fk_sol_planobra FOREIGN KEY (itemplan) REFERENCES planobra(itemplan)
);

CREATE INDEX IF NOT EXISTS idx_sol_oc_tipo_estado 
ON itemplan_solicitud_orden_compra (tipo_solicitud, id_estado);

-- Tabla de log de auditoría transaccional inmutable (RN-GLO-001)
CREATE TABLE IF NOT EXISTS log_auditoria_transaccional (
    id_auditoria BIGSERIAL PRIMARY KEY,
    id_transaccion UUID NOT NULL,
    entidad VARCHAR(50) NOT NULL,
    codigo_referencia VARCHAR(50) NOT NULL,
    accion VARCHAR(50) NOT NULL,
    detalle JSONB NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_audit_ref_fecha 
ON log_auditoria_transaccional (codigo_referencia, fecha_registro DESC);
```

### 5.2 Query Transaccional Atómica (ACID)
```sql
-- 1. Actualización con control optimista de versión (RN-GLO-002)
UPDATE itemplan_solicitud_orden_compra
SET id_estado = 2,
    usuario_valida = :usuarioValida,
    fecha_valida = CURRENT_TIMESTAMP,
    version = version + 1
WHERE codigo_solicitud = :codigoSolicitud
  AND tipo_solicitud = 4
  AND id_estado = 1
  AND version = :version;

-- 2. Registro de la baja de posición en maestro de obra
UPDATE planobra
SET posicion_oc_opex_estado = 'ANULADA',
    fecha_modificacion = CURRENT_TIMESTAMP,
    usuario_modificacion = :usuarioValida
WHERE itemplan = :itemplan;

-- 3. Inserción de traza de auditoría inmutable (RN-GLO-001)
INSERT INTO log_auditoria_transaccional (
    id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
) VALUES (
    gen_random_uuid(),
    'itemplan_solicitud_orden_compra',
    :codigoSolicitud,
    'ANULACION_POSICION_OC_OPEX',
    jsonb_build_object(
        'accion', 'BAJA_POSICION',
        'itemplan', :itemplan,
        'estadoAnterior', 'PENDIENTE',
        'estadoNuevo', 'ATENDIDO',
        'motivoBaja', :motivoBaja
    ),
    :usuarioValida,
    CURRENT_TIMESTAMP
);
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.request.AnularPosicionOpexRequest;
import com.telefonica.masdespliegue.ordencompra.dto.response.AnularPosicionOpexResponse;
import com.telefonica.masdespliegue.ordencompra.entity.ItemplanSolicitudOrdenCompra;
import com.telefonica.masdespliegue.ordencompra.exception.BusinessRuleException;
import com.telefonica.masdespliegue.ordencompra.exception.ConcurrencyConflictException;
import com.telefonica.masdespliegue.ordencompra.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.ordencompra.repository.ItemplanSolicitudOrdenCompraRepository;
import com.telefonica.masdespliegue.ordencompra.repository.LogAuditoriaTransaccionalRepository;
import com.telefonica.masdespliegue.ordencompra.repository.PlanobraRepository;
import com.telefonica.masdespliegue.ordencompra.service.AnularPosicionOpexService;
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
public class AnularPosicionOpexServiceImpl implements AnularPosicionOpexService {

    private final ItemplanSolicitudOrdenCompraRepository solicitudRepository;
    private final PlanobraRepository planobraRepository;
    private final LogAuditoriaTransaccionalRepository auditoriaRepository;

    private static final int TIPO_ANULACION_POSICION = 4;
    private static final int ESTADO_PENDIENTE = 1;
    private static final int ESTADO_ATENDIDO = 2;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public AnularPosicionOpexResponse anularPosicion(String codigoSolicitud, AnularPosicionOpexRequest request) {
        String currentUser = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando anulación de posición OPEX para solicitud: {} por usuario: {}", codigoSolicitud, currentUser);

        ItemplanSolicitudOrdenCompra solicitud = solicitudRepository.findByCodigoSolicitud(codigoSolicitud)
            .orElseThrow(() -> new ResourceNotFoundException("Solicitud no encontrada: " + codigoSolicitud));

        // Validación de tipo y estado
        if (solicitud.getTipoSolicitud() != TIPO_ANULACION_POSICION) {
            throw new BusinessRuleException("MSG-MAS-ERR-005", "La solicitud no corresponde a una Anulación de Posición de OC OPEX");
        }
        if (solicitud.getIdEstado() != ESTADO_PENDIENTE) {
            throw new BusinessRuleException("MSG-MAS-ERR-005", "La solicitud ya fue procesada o no se encuentra en estado pendiente");
        }

        // Control de bloqueo optimista (RN-GLO-002)
        if (!solicitud.getVersion().equals(request.version())) {
            throw new ConcurrencyConflictException("El registro fue modificado por otro usuario. Por favor recargue la bandeja.");
        }

        // Actualización de estado en solicitud
        solicitud.setIdEstado(ESTADO_ATENDIDO);
        solicitud.setUsuarioValida(currentUser);
        solicitud.setFechaValida(OffsetDateTime.now());
        solicitudRepository.save(solicitud);

        // Registro de baja de posición en maestro de obra
        planobraRepository.anularPosicionOpex(request.itemplan(), currentUser);

        // Auditoría inmutable (RN-GLO-001)
        auditoriaRepository.registrarAuditoria(
            UUID.randomUUID(),
            "itemplan_solicitud_orden_compra",
            codigoSolicitud,
            "ANULACION_POSICION_OC_OPEX",
            currentUser,
            String.format("{\"itemplan\":\"%s\",\"estadoNuevo\":\"ATENDIDO\",\"motivo\":\"%s\"}",
                request.itemplan(), request.motivoBaja() != null ? request.motivoBaja() : "")
        );

        log.info("Posición OPEX anulada exitosamente para solicitud: {} e Itemplan: {}", codigoSolicitud, request.itemplan());

        return new AnularPosicionOpexResponse(
            codigoSolicitud,
            request.itemplan(),
            "PENDIENTE",
            "ATENDIDO",
            currentUser,
            solicitud.getFechaValida(),
            "Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador (ROLE_ADMIN_OC)
    participant UI as Angular 18+ (MatDialog)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL

    Operador->>UI: Clic en icnAnularPosicionOc
    UI->>UI: Desplegar mdlConfirmarAnulacionOpex
    Operador->>UI: Clic en btnConfirmarAnulacion
    UI->>UI: Activar spnProcesandoAnulacion
    UI->>GW: PUT /solicitud/{codigoSolicitud}/anular-posicion (JWT Bearer)
    GW->>GW: Validar JWT & Scope: mas_despliegue:orden_compra_opex:cancel_position
    GW->>MS: Enrutar petición con claims ABAC
    MS->>DB: SELECT * FROM itemplan_solicitud_orden_compra WHERE codigo_solicitud = ?
    DB-->>MS: Retorna registro (tipo=4, id_estado=1, version=1)
    MS->>MS: Verificar versión optimista y estado PENDIENTE
    alt Conflicto de Versión o Estado Inválido
        MS-->>GW: 409 Conflict / 400 Bad Request
        GW-->>UI: Error payload
        UI->>Operador: Notificar error en pantalla
    else Validación Exitosa
        MS->>DB: Iniciar Transacción (@Transactional)
        MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 2, version = version + 1
        MS->>DB: UPDATE planobra SET posicion_oc_opex_estado = 'ANULADA'
        MS->>DB: INSERT INTO log_auditoria_transaccional
        DB-->>MS: Commit Exitoso
        MS-->>GW: 200 OK (AnularPosicionOpexResponse)
        GW-->>UI: 200 OK JSON
        UI->>UI: Cerrar diálogo modal & Actualizar fila a ATENDIDO
        UI->>Operador: Mostrar tstNotificacionAnulacion (MSG-MAS-SUC-016)
    end
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `ResourceNotFoundException` | `404 NOT_FOUND` | "Solicitud no encontrada: {codigoSolicitud}" | Alerta tipo Toast notificando que la solicitud ya no existe. |
| `BusinessRuleException` | `400 BAD_REQUEST` | "La solicitud ya fue procesada o no se encuentra en estado pendiente" | Cierra el diálogo y refresca la grilla automáticamente. |
| `ConcurrencyConflictException` | `409 CONFLICT` | "El registro fue modificado por otro usuario. Por favor recargue la bandeja." | Muestra alerta informativa y recarga el registro en la grilla. |
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: credenciales insuficientes o falta de scope" | Redirección a pantalla de acceso no autorizado. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/anular-posicion",status="200"}`
  * `orden_compra_posicion_anulada_total{tipo="OPEX",resultado="SUCCESS"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:35:00.125Z",
    "level": "INFO",
    "traceId": "c4b12f67e8910111",
    "spanId": "9f8e7d6c5b4a3210",
    "service": "ms-obras-mas-despliegue",
    "class": "AnularPosicionOpexServiceImpl",
    "message": "Posicion OPEX anulada exitosamente",
    "codigoSolicitud": "SOL-OPEX-2026-0089",
    "itemplan": "2601004589",
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = AnularPosicionOpexController.class)
class AnularPosicionOpexControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private AnularPosicionOpexService service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:orden_compra_opex:cancel_position")
    void anularPosicion_Exitoso_Retorna200Ok() throws Exception {
        AnularPosicionOpexResponse response = new AnularPosicionOpexResponse(
            "SOL-OPEX-2026-0089", "2601004589", "PENDIENTE", "ATENDIDO",
            "ADMIN_OC_USER", OffsetDateTime.now(),
            "Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."
        );

        Mockito.when(service.anularPosicion(Mockito.eq("SOL-OPEX-2026-0089"), Mockito.any()))
            .thenReturn(response);

        mockMvc.perform(put("/api/v1/mas-despliegue/orden-compra/opex/solicitud/SOL-OPEX-2026-0089/anular-posicion")
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {
                        "itemplan": "2601004589",
                        "version": 1,
                        "motivoBaja": "Replanificación de zona"
                    }
                    """))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.codigoSolicitud").value("SOL-OPEX-2026-0089"))
            .andExpect(jsonPath("$.estadoNuevo").value("ATENDIDO"));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Pipeline CI/CD:** GitLab CI / GitHub Actions ejecutando análisis SonarQube (Quality Gate A, cobertura de tests $\ge 80\%$) y escaneo de vulnerabilidades Trivy en la imagen OCI distroless.
* **Despliegue EKS:** Pods balanceados en múltiples zonas de disponibilidad con HPA configurado según uso de CPU (umbral 70%) y memoria.
* **Políticas IAM:** Rol IAM de servicio (IRSA) con acceso exclusivo al clúster Aurora Writer mediante autenticación IAM Database Authentication y Secrets Manager para credenciales cifradas con KMS.

