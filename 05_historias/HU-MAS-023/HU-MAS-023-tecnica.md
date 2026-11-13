---
id: HU-MAS-023
title: "Especificación Técnica: Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-023 -- Especificación Técnica: Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la lógica transaccional de validación individual de solicitudes de **Edición de Orden de Compra (OC)** para obras financiadas con **CAPEX** en Más Despliegue. La operación concilia en tiempo real el valor de **Costo SAP** frente al costo liquidado en **Web PO**, garantizando que la variación no exceda la tolerancia comercial de S/ 1.00 ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$) conforme a `RN-MAS-006`. Tras validar la tolerancia, persiste atómicamente la transición a estado `ATENDIDO`, actualiza el maestro de obras (`planobra`) y ejecuta la promoción en cascada de solicitudes de certificación contable retenidas por adendas en espera conforme a `RN-MAS-008`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / MatDialog)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|HikariCP / @Transactional Isolation=READ_COMMITTED| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents 1.0 / Async Message| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms con validadores en tiempo real, Signals reactivos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo con Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de edición validada bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:validate_edition`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:validate_edition')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/edicion/validar")
public ResponseEntity<RespuestaValidacionEdicionCapexDTO> validarEdicionOcCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudValidacionEdicionCapexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(edicionCapexService.validarEdicionIndividual(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; bloqueo preventivo de peticiones transaccionales. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en Outbox pattern local y retry asíncrono con backoff exponencial. |
| **Consumo de Memoria** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ en contenedores ECS/Fargate. | Auto-escalado horizontal de tareas y alerta en Datadog / CloudWatch. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "SOLICITUD NO RECONOCIDA"`
* **Diferencia Económica Superior a S/ 1.00:**  
  `{ValidadorTolerancia}: code--> 400:message-> "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."`
* **Solicitud No Apta o Ya Atendida:**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD ATENDIDA / CANCELADA"`
* **Detección de Quiebre Presupuestal Activo:**  
  `{EvaluadorQuiebre}: code--> 409:message-> "Tiene una solicitud en quiebre"`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Conciliación y Validación de Edición de OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio transaccional para la validación individual de adendas de costo de orden de compra frente a SAP ERP.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/edicion/validar:
    post:
      summary: Validación y persistencia transaccional individual de edición de OC CAPEX
      operationId: validarEdicionIndividualCapex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:validate_edition"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudValidacionEdicionCapex'
      responses:
        '200':
          description: Validación exitosa y actualización atómica del maestro de obras
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaValidacionEdicionCapex'
        '400':
          description: Costo SAP inválido o tolerancia de S/ 1.00 superada (MSG-MAS-ADM-002)
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC
        '404':
          description: Solicitud de orden de compra no encontrada
        '409':
          description: Conflicto de estado concurrente o quiebre presupuestal activo

components:
  schemas:
    SolicitudValidacionEdicionCapex:
      type: object
      required:
        - codigoSolicitud
        - costoSap
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
          pattern: '^20\d{2}-\d{2}-\d{5}$'
        costoSap:
          type: number
          format: double
          minimum: 0.01
          example: 14250.80
        observacion:
          type: string
          maxLength: 255
          nullable: true
          example: "Adenda por mayor metrado en canalización zanja."

    RespuestaValidacionEdicionCapex:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
        itemplan:
          type: string
          example: "24-001234-CAPEX"
        estado:
          type: string
          example: "ATENDIDO"
        costoWebPo:
          type: number
          format: double
          example: 14250.00
        costoSapConciliado:
          type: number
          format: double
          example: 14250.80
        diferencia:
          type: number
          format: double
          example: 0.80
        certificacionDesbloqueada:
          type: boolean
          example: true
        codigoSolicitudCertificacion:
          type: string
          nullable: true
          example: "2026-03-00089"
        fechaAtencion:
          type: string
          format: date-time
          example: "2026-11-11T17:15:30.000Z"
        usuarioAtencion:
          type: string
          example: "ADMIN_OC_USER"
        mensaje:
          type: string
          example: "Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra."

  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_capex:validate_edition: Permiso para validar y conciliar solicitudes de edición de OC CAPEX
```

---

## 6. Modelado de Datos y DDL SQL (Amazon Aurora PostgreSQL)

```sql
-- DDL Transaccional para la validación de Edición de OC CAPEX (RN-MAS-006 / RN-MAS-008)

BEGIN;

-- 1. Bloqueo pesimista o select de control para garantizar aislamiento y evitar condiciones de carrera
SELECT 
    soc.id_solicitud,
    soc.codigo_solicitud,
    soc.itemplan,
    soc.tipo_solicitud,
    soc.estado,
    po.costo_unitario_mo AS costo_web_po
FROM solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.tipo_solicitud = 2 -- Edición de OC
  AND soc.estado = 1         -- PENDIENTE
FOR UPDATE OF soc;

-- 2. Actualización de la solicitud de edición a ATENDIDO (2)
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    costo_sap = :nuevo_costo_sap,
    usuario_valida = :usuario_ejecutor,
    fecha_valida = NOW(),
    observacion_valida = :observacion,
    updated_at = NOW()
WHERE 
    codigo_solicitud = :codigo_solicitud
    AND tipo_solicitud = 2
    AND estado = 1;

-- 3. Actualización de costo en el maestro de obras (planobra)
UPDATE planobra
SET 
    costo_sap = :nuevo_costo_sap,
    estado_oc_dev = 'ATENDIDO',
    fec_ult_edicion_oc = NOW(),
    updated_at = NOW()
WHERE 
    itemplan = :itemplan;

-- 4. Promoción automática en cascada de solicitudes de certificación en espera (RN-MAS-008)
UPDATE solicitud_orden_compra
SET 
    estado = 1, -- PENDIENTE (Habilitada para HU-MAS-024)
    observacion_sincronizacion = 'Desbloqueada automáticamente tras validación individual de Edición CAPEX',
    updated_at = NOW()
WHERE 
    itemplan = :itemplan
    AND tipo_solicitud = 3 -- Certificación Contable
    AND estado = 4;        -- EN ESPERA DE EDICION

-- 5. Registro inmutable de auditoría transaccional (RN-GLO-001)
INSERT INTO log_auditoria_orden_compra (
    id_log,
    codigo_solicitud,
    itemplan,
    tipo_evento,
    costo_anterior,
    costo_nuevo,
    diferencia,
    usuario_registro,
    fecha_registro
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    :itemplan,
    'VALIDACION_INDIVIDUAL_EDICION_CAPEX',
    :costo_web_po,
    :nuevo_costo_sap,
    ABS(:nuevo_costo_sap - :costo_web_po),
    :usuario_ejecutor,
    NOW()
);

COMMIT;
```

---

## 7. Event-Driven Architecture: Eventos Kafka y CloudEvents 1.0

### Contrato CloudEvents 1.0 JSON
* **Tópico:** `telecom.mas-despliegue.orden-compra.edicion-validada-capex.v1`
* **Partition Key:** `data.itemplan`

```json
{
  "specversion": "1.0",
  "id": "c7a8b9d0-1234-5678-9abc-def012345678",
  "source": "/ms-obras-mas-despliegue/orden-compra/capex",
  "type": "telecom.mas-despliegue.orden-compra.edicion-validada-capex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T17:15:30.000Z",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "24-001234-CAPEX",
    "tipoPresupuesto": "CAPEX",
    "costoWebPo": 14250.00,
    "costoSapNuevo": 14250.80,
    "diferencia": 0.80,
    "usuarioAtencion": "ADMIN_OC_USER",
    "certificacionDesbloqueada": {
      "aplicoSincronizacion": true,
      "codigoSolicitudCert": "2026-03-00089",
      "nuevoEstado": 1,
      "descripcionEstado": "PENDIENTE"
    }
  }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Administrador OC / GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Master)
    participant Kafka as Amazon MSK (Kafka)

    Note over Analista,Kafka: Fase 1: Validación y Disparo de Edición
    Analista->>Analista: Clic en icnValidarEdicion en fila de grilla
    Analista->>Analista: Desplegar modal mdlValidarEdicion y contrastar lblCostoWebPo
    Analista->>Analista: Digitar txtCostoSap y verificar delta <= S/ 1.00 (RN-MAS-006)
    Analista->>APIGW: POST /api/v1/mas-despliegue/orden-compra/capex/edicion/validar (JSON + JWT)
    APIGW->>MS: Forward request con claims validados

    Note over Analista,Kafka: Fase 2: Ejecución Transaccional Atómica
    MS->>DB: Consultar solicitud y bloquear registro (FOR UPDATE)
    DB-->>MS: Fila encontrada (costo_web_po = 14250.00)
    
    MS->>MS: Verificar abs(costo_sap - costo_web_po) <= 1.00
    alt Diferencia > 1.00
        MS-->>APIGW: 400 Bad Request (MSG-MAS-ADM-002)
        APIGW-->>Analista: 400 Alerta "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."
    else Tolerancia Cumplida (<= 1.00)
        critical Bloque Transaccional @Transactional
            MS->>DB: UPDATE solicitud_orden_compra SET estado = 2 (ATENDIDO)
            MS->>DB: UPDATE planobra SET costo_sap = :nuevo_costo
            MS->>DB: UPDATE solicitud_orden_compra SET estado = 1 WHERE tipo=3 AND estado=4 (RN-MAS-008)
            MS->>DB: INSERT log_auditoria_orden_compra
        end
        MS->>Kafka: Publish telecom.mas-despliegue.orden-compra.edicion-validada-capex.v1
        Kafka-->>MS: Ack Broker (RecordMetadata)
        MS-->>APIGW: 200 OK (RespuestaValidacionEdicionCapex)
        APIGW-->>Analista: 200 OK (Cerrar modal, emitir MSG-MAS-SUC-008 y refrescar grilla)
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Validación Conforme dentro de Tolerancia** | `ValidacionEdicionCapexService` | `abs(request.getCostoSap() - obra.getCostoWebPo()) <= 1.00` | Operación aprobada, solicitud pasa a estado 2 y costo actualizado en `planobra`. |
| **E2: Desbloqueo Cascada RN-MAS-008** | `SincronizacionCertificacionService` | `UPDATE solicitud_orden_compra SET estado = 1 WHERE itemplan=:itemplan AND tipo_solicitud=3 AND estado=4` | Solicitud de certificación transiciona a PENDIENTE (1), quedando lista para HU-MAS-024. |
| **E3: Bloqueo por Discrepancia > S/ 1.00** | `ValidadorToleranciaEconomica` | `abs(request.getCostoSap() - obra.getCostoWebPo()) > 1.00` | Excepción `ToleranceExceededException`, respuesta 400 Bad Request y mensaje `MSG-MAS-ADM-002`. |
| **E4: Formato Inválido de Costo SAP** | Bean Validation (`@Valid`) | `@DecimalMin(value = "0.01")` | Error de validación en request body con código HTTP 400 Bad Request. |
| **E5: Conflicto de Concurrencia** | Bloqueo Optimista / Row Lock | `WHERE codigo_solicitud = :codigo AND estado = 1` | Si `rowsAffected == 0`, se lanza `SolicitudStateConflictException` (409 Conflict). |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.capex.edicion_individual.validaciones.count` (Tag: `resultado=[EXITO|ERROR_TOLERANCIA|ERROR_FORMATO]`).
  * `mas_despliegue.oc.capex.edicion_individual.certificaciones_desbloqueadas.count`.
  * `mas_despliegue.oc.capex.edicion_individual.latencia.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T17:15:30.105Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.ValidacionEdicionCapexService",
    "message": "Solicitud de edicion validada exitosamente",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "24-001234-CAPEX",
    "costoWebPo": 14250.00,
    "costoSapNuevo": 14250.80,
    "diferencia": 0.80,
    "certificacionDesbloqueada": true,
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `ToleranceExceededException` | `"LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."` | La diferencia absoluta entre el Costo SAP ingresado y el costo Web PO excede S/ 1.00. |
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Debe ingresar el costo correctamente."` | El campo de Costo SAP es nulo, negativo o posee más de dos decimales. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:validate_edition."` | El usuario carece de los permisos RBAC o del scope OAuth2 requerido. |
| **404 Not Found** | `SolicitudNotFoundException` | `"SOLICITUD NO RECONOCIDA"` | El identificador de solicitud no existe en la base de datos de Más Despliegue. |
| **409 Conflict** | `SolicitudStateConflictException` | `"SOLICITUD ATENDIDA / CANCELADA"` | La solicitud ya fue atendida por otro operador concurrentemente o no se encuentra en estado PENDIENTE. |
| **409 Conflict** | `QuiebreActivoException` | `"Tiene una solicitud en quiebre"` | La obra tiene un quiebre presupuestal activo que impide mutaciones financieras. |
| **500 Internal Server Error** | `TransactionSystemException` | `"Error transaccional al persistir la validación de edición."` | Fallo de conexión o violación de integridad referencial; rollback atómico ejecutado. |

