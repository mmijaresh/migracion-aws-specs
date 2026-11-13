---
id: HU-MAS-032
title: "Especificación Técnica: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-032 -- Especificación Técnica: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Calidad.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa el servicio transaccional para la validación, conciliación y resolución de solicitudes de **Edición de Orden de Compra OPEX** (`tipo_solicitud = 2`) en Más Despliegue. Ejecuta una operación atómica ACID sobre el clúster principal de **Amazon Aurora PostgreSQL**, garantizando la consistencia financiera entre el costo cotizado original y el monto liquidado devuelto en campo (`RN-MAS-006`). La transacción conmuta la solicitud al estado **`ATENDIDO`** (`id_estado = 2`), actualiza el costo de la obra en `planobra`, y evalúa la existencia de solicitudes de certificación en espera (`tipo_solicitud = 3` e `id_estado = 4`), promoviéndolas automáticamente a `id_estado = 1` (`PENDIENTE`) en cumplimiento estricto de la regla `RN-MAS-008`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(MatDialog mdlValidarEdicionOpex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|@Transactional READ_COMMITTED| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    DBWriter -->|1. UPDATE Solicitud Edicion (estado=2)| SolTable["itemplan_solicitud_orden_compra"]
    DBWriter -->|2. UPDATE Costo SAP| ObraTable["planobra"]
    DBWriter -->|3. UPDATE Solicitud Certificacion (estado=4 -> 1)| CertTable["itemplan_solicitud_orden_compra (RN-MAS-008)"]
    DBWriter -->|4. INSERT Auditoria| AuditTable["log_auditoria_transaccional (RN-GLO-001)"]
    MS -->|ValidacionEdicionOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Diálogo modal interactivo (`MatDialog`), notificación reactiva (`MatSnackBar`) y gestión de estados con Signals. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial con Virtual Threads para procesamiento I/O de alta concurrencia. |
| **Gestión Transaccional** | Spring Data JPA / Hibernate 6.5 (`@Transactional`) | Aislamiento `READ_COMMITTED` y bloqueo optimista con control de versiones para evitar carreras concurrentes. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Transacciones ACID directas sobre el nodo Writer con réplica sincronizada. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_transaccional`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de resoluciones administrativas. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:validate_edition`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:validate_edition')")
@PutMapping(value = "/api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/validar-edicion",
            consumes = MediaType.APPLICATION_JSON_VALUE,
            produces = MediaType.APPLICATION_JSON_VALUE)
public ResponseEntity<ValidacionEdicionOpexResponseDto> validarEdicionOpex(
        @AuthenticationPrincipal Jwt jwt,
        @PathVariable("codigoSolicitud") @Pattern(regexp = "^20\\d{2}-\\d{2}-\\d{5}$") String codigoSolicitud,
        @RequestBody @Valid ValidarEdicionOpexRequestDto requestDto,
        HttpServletRequest request) {
    String username = jwt.getClaimAsString("preferred_username");
    String clientIp = request.getRemoteAddr();
    return ResponseEntity.ok(edicionOpexService.validarEdicionSolicitud(codigoSolicitud, requestDto, username, clientIp));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Escritura)** | `db.primary` | Liveness / Readiness | Conexión activa al nodo Writer Aurora ($< 20\text{ ms}$). | Failover automático multi-AZ gestionado por Aurora. |
| **Integridad Transaccional** | `tx.manager` | Readiness | Disponibilidad del Transaction Manager de Spring. | Rechazo preventivo HTTP 503 con alerta crítica DevOps. |
| **Concurrencia Optimista** | `jpa.optimisticLocks` | Performance | Tasa de colisiones $< 0.1\%$. | Registro en métricas y reintento transparente en frontend. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente o Estado Distinto a PENDIENTE:**  
  `{ValidadorSolicitud}: code--> 400:message-> "La solicitud especificada no se encuentra en estado PENDIENTE de edición."`
* **Acceso Denegado por Carencia de Scope:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_opex:validate_edition."`
* **Error Transaccional de Bloqueo de Datos:**  
  `{GestorTransaccionalAurora}: code--> 500:message-> "Ocurrió un error al persistir la validación de edición. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Validación de Edición de OC OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio transaccional para la validación de adendas de edición OPEX, actualización de costos de obra y liberación en cascada de certificaciones.
paths:
  /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/validar-edicion:
    put:
      summary: Valida la adenda de edición de OC OPEX y actualiza el costo de la obra
      operationId: validarEdicionOpex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_opex:validate_edition"]
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código correlativo unívoco de la solicitud de edición
          schema:
            type: string
            pattern: '^20\d{2}-\d{2}-\d{5}$'
            example: "2026-03-00045"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ValidarEdicionOpexRequestDto'
      responses:
        '200':
          description: Validación exitosa y conciliación procesada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ValidacionEdicionOpexResponseDto'
        '400':
          description: Solicitud en estado no editable o monto inválido
        '401':
          description: Token de autenticación expirado o inválido (MSG-MAS-OPE-001)
        '403':
          description: Acceso no autorizado por falta de scope
        '404':
          description: Solicitud de edición no encontrada
        '500':
          description: Error interno del servidor en la transacción

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_opex:validate_edition: Permiso para validar ediciones de OC OPEX
  schemas:
    ValidarEdicionOpexRequestDto:
      type: object
      required:
        - montoDevuelto
      properties:
        montoDevuelto:
          type: number
          format: double
          description: Nuevo importe liquidado devuelto en campo
          example: 14500.00
        comentario:
          type: string
          maxLength: 255
          description: Observaciones opcionales del operador validador
          example: "Conformidad técnica de variación de partidas de mano de obra"

    ValidacionEdicionOpexResponseDto:
      type: object
      required:
        - codigoSolicitud
        - itemplan
        - nuevoEstadoSolicitud
        - costoActualizadoObra
        - solicitudesCertificacionLiberadas
        - fechaValidacion
        - usuarioValidador
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
        itemplan:
          type: string
          example: "26-4220000002"
        nuevoEstadoSolicitud:
          type: string
          example: "ATENDIDO"
        costoActualizadoObra:
          type: number
          format: double
          example: 14500.00
        solicitudesCertificacionLiberadas:
          type: integer
          example: 1
        fechaValidacion:
          type: string
          format: date-time
          example: "2026-11-11T19:30:00Z"
        usuarioValidador:
          type: string
          example: "ADMIN_OC_USER"
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Transacción Atómica de Validación de Edición de OC OPEX (RN-MAS-006, RN-MAS-008, RN-GLO-001)

BEGIN;

-- 1. Actualización de la solicitud de edición a estado ATENDIDO (2)
UPDATE itemplan_solicitud_orden_compra
SET id_estado = 2,
    usuario_validador = :usuario_ejecutor,
    fecha_validacion = NOW(),
    monto_solicitud = :monto_devuelto
WHERE codigo_solicitud = :codigo_solicitud
  AND id_estado = 1 -- PENDIENTE
  AND tipo_solicitud = 2; -- EDICIÓN OC

-- 2. Actualización del costo de mano de obra en el maestro de la obra
UPDATE planobra
SET costo_sap = :monto_devuelto
WHERE itemplan = (
    SELECT itemplan FROM itemplan_solicitud_orden_compra 
    WHERE codigo_solicitud = :codigo_solicitud
);

-- 3. Liberación en cascada de solicitudes de certificación en espera (RN-MAS-008)
UPDATE itemplan_solicitud_orden_compra
SET id_estado = 1 -- PENDIENTE
WHERE itemplan = (
    SELECT itemplan FROM itemplan_solicitud_orden_compra 
    WHERE codigo_solicitud = :codigo_solicitud
)
  AND tipo_solicitud = 3 -- CERTIFICACIÓN OC
  AND id_estado = 4; -- EN ESPERA DE EDICION

-- 4. Registro inmutable de auditoría transaccional (RN-GLO-001)
INSERT INTO log_auditoria_transaccional (
    id_log_transaccion,
    codigo_solicitud,
    itemplan,
    tipo_operacion,
    usuario_operacion,
    monto_previo,
    monto_nuevo,
    ip_origen,
    fecha_operacion
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    :itemplan,
    'VALIDACION_EDICION_OPEX',
    :usuario_ejecutor,
    :monto_original,
    :monto_devuelto,
    :ip_origen,
    NOW()
);

COMMIT;
```

---

## 7. Arquitectura de Implementación del Servicio Backend

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class EdicionOpexServiceImpl implements EdicionOpexService {

    private final SolicitudOcOpexRepository opexRepository;
    private final PlanobraRepository planobraRepository;
    private final AuditoriaTransaccionalRepository auditoriaRepository;

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED)
    public ValidacionEdicionOpexResponseDto validarEdicionSolicitud(
            String codigoSolicitud, ValidarEdicionOpexRequestDto requestDto, String username, String clientIp) {

        // 1. Validar existencia y estado de la solicitud de edición
        SolicitudOcOpexEntity solicitudEdicion = opexRepository.findByCodigoSolicitudAndTipoPresupuesto(codigoSolicitud, "OPEX")
                .orElseThrow(() -> new SolicitudNotFoundException("Solicitud no encontrada: " + codigoSolicitud));

        if (solicitudEdicion.getIdEstado() != 1 || solicitudEdicion.getTipoSolicitud() != TipoSolicitudEnum.EDICION_OC) {
            throw new EstadoInvalidoException("La solicitud no se encuentra en estado PENDIENTE de edición.");
        }

        BigDecimal montoOriginal = solicitudEdicion.getMontoSolicitud();
        BigDecimal montoNuevo = BigDecimal.valueOf(requestDto.getMontoDevuelto());
        String itemplan = solicitudEdicion.getItemplan();

        // 2. Conmutar estado de solicitud a ATENDIDO (RN-GLO-001)
        solicitudEdicion.setIdEstado(2); // ATENDIDO
        solicitudEdicion.setUsuarioValidador(username);
        solicitudEdicion.setFechaValidacion(OffsetDateTime.now());
        solicitudEdicion.setMontoSolicitud(montoNuevo);
        opexRepository.save(solicitudEdicion);

        // 3. Actualizar costo en el maestro de obra planobra (RN-MAS-006)
        PlanobraEntity obra = planobraRepository.findById(itemplan)
                .orElseThrow(() -> new ObraNotFoundException("Obra no encontrada para Itemplan: " + itemplan));
        obra.setCostoSap(montoNuevo);
        planobraRepository.save(obra);

        // 4. Liberación en cascada de solicitudes de certificación en espera (RN-MAS-008)
        int certLiberadas = opexRepository.promoverCertificacionesEnEspera(itemplan);

        // 5. Registro inmutable de auditoría
        auditoriaRepository.registrarAuditoria(
                codigoSolicitud, itemplan, "VALIDACION_EDICION_OPEX", username, montoOriginal, montoNuevo, clientIp);

        log.info("Edicion OPEX validada exitosamente. Solicitud: {}, Obra: {}, Certificaciones liberadas: {}",
                codigoSolicitud, itemplan, certLiberadas);

        return ValidacionEdicionOpexResponseDto.builder()
                .codigoSolicitud(codigoSolicitud)
                .itemplan(itemplan)
                .nuevoEstadoSolicitud("ATENDIDO")
                .costoActualizadoObra(montoNuevo.doubleValue())
                .solicitudesCertificacionLiberadas(certLiberadas)
                .fechaValidacion(solicitudEdicion.getFechaValidacion())
                .usuarioValidador(username)
                .build();
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Administrador OC / GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant Auth as Validador OAuth2 / ABAC
    participant DB as Aurora PostgreSQL (Master)

    Note over Usuario,DB: Fase 1: Envío de Validación y Seguridad
    Usuario->>APIGW: PUT /api/v1/.../solicitud/{id}/validar-edicion (JWT + JSON)
    APIGW->>MS: Forward request con claims validados
    MS->>Auth: Validar scope mas_despliegue:orden_compra_opex:validate_edition
    Auth-->>MS: Autorización confirmada

    Note over MS,DB: Fase 2: Transacción Atómica ACID y Liberación en Cascada
    MS->>DB: BEGIN TRANSACTION (Isolation: READ_COMMITTED)
    MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 2, usuario_validador = :user, fecha_validacion = NOW() WHERE codigo_solicitud = :id
    MS->>DB: UPDATE planobra SET costo_sap = :montoDevuelto WHERE itemplan = :itemplan
    MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 1 WHERE itemplan = :itemplan AND tipo_solicitud = 3 AND id_estado = 4
    MS->>DB: INSERT INTO log_auditoria_transaccional (tipo: VALIDACION_EDICION_OPEX) (RN-GLO-001)
    MS->>DB: COMMIT TRANSACTION
    MS-->>APIGW: 200 OK ValidacionEdicionOpexResponseDto
    APIGW-->>Usuario: 200 OK Notificación MSG-SUC-014 y actualización de fila en grilla
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Validación Exitosa de Edición de OC OPEX (Happy Path)** | `EdicionOpexServiceImpl` | Actualización de estado en `solicitudEdicion` y `costoSap` en `planobra` | Retorna HTTP 200 OK, nuevo estado `ATENDIDO` y mensaje `MSG-MAS-SUC-014`. |
| **E2: Liberación en Cascada de Solicitud de Certificación** | `EdicionOpexServiceImpl` | `promoverCertificacionesEnEspera(itemplan)` | Solicitudes de certificación con `id_estado = 4` conmutan a `id_estado = 1` (`RN-MAS-008`). |
| **E3: Intento de Validación sin Permisos Requeridos** | `JwtSecurityInterceptor` | Verificación de claim `SCOPE_mas_despliegue:orden_compra_opex:validate_edition` | Bloqueo preventivo HTTP 403 Forbidden sin ejecución de la transacción en base de datos. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.opex.edicion.validaciones.count` (Tag: `resultado=[EXITO|ERROR]`).
  * `mas_despliegue.oc.opex.edicion.certificaciones_liberadas.count`.
  * `mas_despliegue.oc.opex.edicion.duracion_tx.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T19:30:00.150Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.EdicionOpexServiceImpl",
    "message": "Solicitud de edicion OPEX validada exitosamente",
    "traceId": "1a23b45018a14de8b1e4599a0e0e1122",
    "spanId": "00e123aa0ca981d2",
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "26-4220000002",
    "montoAnterior": 12000.00,
    "montoConciliado": 14500.00,
    "certificacionesLiberadas": 1,
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `EstadoInvalidoException` | `"La solicitud no se encuentra en estado PENDIENTE de edición."` | Intento de revalidar una solicitud ya atendida o cancelada. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_opex:validate_edition."` | El usuario carece del scope o perfil RBAC necesario. |
| **404 Not Found** | `SolicitudNotFoundException` | `"Hoja de Gestión o Solicitud no válida."` | El código de solicitud no existe en el sistema. |
| **500 Internal Server Error** | `TransactionSystemException` | `"Ocurrió un error al persistir la validación de edición. Intente nuevamente."` | Falla en el commit de base de datos o violación de concurrencia optimista. |

