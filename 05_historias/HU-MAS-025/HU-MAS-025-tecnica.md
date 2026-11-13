---
id: HU-MAS-025
title: "Especificación Técnica: Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-025 -- Especificación Técnica: Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la operación transaccional para la confirmación y baja de solicitudes de **Anulación de Posición de Orden de Compra (OC)** financiadas con **CAPEX** en Más Despliegue. Ejecuta la desafectación administrativa de posiciones de compra que ya no serán ejecutadas en campo, aplicando aislamiento de concurrencia y persistencia atómica en base de datos (`estado = 2` / `ATENDIDO`), registrando la traza de auditoría inmutable (`RN-GLO-001`) y emitiendo un evento asíncrono CloudEvents 1.0 a través de Apache Kafka para informar a los subsistemas de abastecimiento y gestión presupuestal de SAP ERP.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Forms / MatDialog)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|HikariCP / @Transactional Isolation=READ_COMMITTED| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents 1.0 / Async Message| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Signals, Diálogo modal de confirmación con protección anti-doble clic. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo con Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de anulación de posición bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:cancel_position`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:cancel_position')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/anulacion-posicion/confirmar")
public ResponseEntity<RespuestaAnulacionPosicionCapexDTO> confirmarAnulacionPosicionCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudConfirmarAnulacionPosicionCapexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(anulacionCapexService.confirmarAnulacion(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; rechazo preventivo de peticiones transaccionales. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en Outbox pattern local y retry con backoff exponencial. |
| **Consumo de Memoria** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ en contenedores ECS/Fargate. | Auto-escalado horizontal de tareas y alertas en CloudWatch. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "SOLICITUD NO RECONOCIDA"`
* **Solicitud Huérfana sin Obra Relacionada:**  
  `{ValidadorIntegridad}: code--> 422:message-> "Error interno: la solicitud no cuenta con Itemplan asociado."`
* **Solicitud Ya Atendida o Modificada Concurrentemente:**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD ATENDIDA / CANCELADA"`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Anulación de Posición de OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio transaccional para la confirmación de anulación y baja administrativa de posiciones de compra.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/anulacion-posicion/confirmar:
    post:
      summary: Confirma la anulación de posición de una orden de compra CAPEX
      operationId: confirmarAnulacionPosicionCapex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:cancel_position"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudConfirmarAnulacionPosicionCapex'
      responses:
        '200':
          description: Anulación confirmada exitosamente y solicitud atendida
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaAnulacionPosicionCapex'
        '400':
          description: Formato inválido del código de solicitud
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC
        '404':
          description: Solicitud de anulación no encontrada
        '409':
          description: Conflicto concurrente o solicitud previamente atendida
        '422':
          description: Solicitud corrupta sin Itemplan asociado (MSG-MAS-ADM-007)

components:
  schemas:
    SolicitudConfirmarAnulacionPosicionCapex:
      type: object
      required:
        - codigoSolicitud
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00105"
          pattern: '^20\d{2}-\d{2}-\d{5}$'
        motivo:
          type: string
          maxLength: 255
          nullable: true
          example: "Baja de posición por replanteo técnico de zanja."

    RespuestaAnulacionPosicionCapex:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00105"
        itemplan:
          type: string
          example: "24-001234-CAPEX"
        estado:
          type: string
          example: "ATENDIDO"
        fechaAtencion:
          type: string
          format: date-time
          example: "2026-11-11T17:45:00.000Z"
        usuarioAtencion:
          type: string
          example: "ADMIN_OC_USER"
        mensaje:
          type: string
          example: "Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente."

  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_capex:cancel_position: Permiso para confirmar la anulación de posiciones de OC CAPEX
```

---

## 6. Modelado de Datos y DDL SQL (Amazon Aurora PostgreSQL)

```sql
-- DDL Transaccional para la Confirmación de Anulación de Posición de OC CAPEX (RN-MAS-003 / RN-GLO-001)

BEGIN;

-- 1. Bloqueo pesimista para evitar colisiones y asegurar aislamiento de lectura
SELECT 
    soc.id_solicitud,
    soc.codigo_solicitud,
    soc.itemplan,
    soc.tipo_solicitud,
    soc.estado
FROM solicitud_orden_compra soc
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.tipo_solicitud = 4 -- Anulación de Posición de OC
  AND soc.estado = 1         -- PENDIENTE
FOR UPDATE OF soc;

-- 2. Actualización de la solicitud a ATENDIDO (2)
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    usuario_valida = :usuario_ejecutor,
    fecha_valida = NOW(),
    observacion_valida = :motivo_anulacion,
    updated_at = NOW()
WHERE 
    codigo_solicitud = :codigo_solicitud
    AND tipo_solicitud = 4
    AND estado = 1;

-- 3. Registro inmutable de auditoría transaccional (RN-GLO-001)
INSERT INTO log_auditoria_orden_compra (
    id_log,
    codigo_solicitud,
    itemplan,
    tipo_evento,
    usuario_registro,
    observacion,
    fecha_registro
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    :itemplan,
    'ANULACION_POSICION_OC_CAPEX',
    :usuario_ejecutor,
    :motivo_anulacion,
    NOW()
);

COMMIT;
```

---

## 7. Event-Driven Architecture: Eventos Kafka y CloudEvents 1.0

### Contrato CloudEvents 1.0 JSON
* **Tópico:** `telecom.mas-despliegue.orden-compra.posicion-anulada-capex.v1`
* **Partition Key:** `data.itemplan`

```json
{
  "specversion": "1.0",
  "id": "a9b8c7d6-5432-10fe-dcba-9876543210fe",
  "source": "/ms-obras-mas-despliegue/orden-compra/capex",
  "type": "telecom.mas-despliegue.orden-compra.posicion-anulada-capex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T17:45:00.000Z",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "codigoSolicitud": "2026-03-00105",
    "itemplan": "24-001234-CAPEX",
    "tipoSolicitud": 4,
    "tipoPresupuesto": "CAPEX",
    "estado": 2,
    "descripcionEstado": "ATENDIDO",
    "usuarioAtencion": "ADMIN_OC_USER",
    "fechaAtencion": "2026-11-11T17:45:00.000Z",
    "motivo": "Baja de posición por replanteo técnico de zanja."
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

    Note over Analista,Kafka: Fase 1: Disparo y Confirmación
    Analista->>Analista: Clic en icnAnularPosicionOc en fila de grilla
    Analista->>Analista: Desplegar modal mdlConfirmarAnulacion y auditar datos de la obra
    Analista->>Analista: Clic en btnConfirmarAnulacion (con spinner y bloqueo anti-doble clic)
    Analista->>APIGW: POST /api/v1/mas-despliegue/orden-compra/capex/anulacion-posicion/confirmar (JSON + JWT)
    APIGW->>MS: Forward request con claims validados

    Note over Analista,Kafka: Fase 2: Ejecución Transaccional Atómica
    MS->>DB: Consultar solicitud y bloquear registro (FOR UPDATE)
    alt Solicitud Inexistente o Ya Atendida
        DB-->>MS: Fila no encontrada en estado PENDIENTE
        MS-->>APIGW: 409 Conflict ("SOLICITUD ATENDIDA / CANCELADA")
        APIGW-->>Analista: 409 Alerta en pantalla
    else Solicitud Válida en Estado PENDIENTE
        critical Bloque Transaccional @Transactional
            MS->>DB: UPDATE solicitud_orden_compra SET estado = 2, usuario_valida = :usuario, fecha_valida = NOW()
            MS->>DB: INSERT INTO log_auditoria_orden_compra
        end
        MS->>Kafka: Publish telecom.mas-despliegue.orden-compra.posicion-anulada-capex.v1
        Kafka-->>MS: Ack Broker (RecordMetadata)
        MS-->>APIGW: 200 OK (RespuestaAnulacionPosicionCapex)
        APIGW-->>Analista: 200 OK (Cerrar modal, emitir MSG-MAS-SUC-010 y actualizar grilla)
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Anulación Exitosa (Happy Path)** | `AnulacionPosicionCapexService` | `UPDATE solicitud_orden_compra SET estado = 2 WHERE codigo_solicitud = :codigo AND tipo_solicitud = 4` | Solicitud pasa a ATENDIDO, usuario y fecha registrados, evento Kafka emitido. |
| **E2: Cancelación del Diálogo** | Frontend Angular Controller | Evento `btnCancelarAnulacion.onClick` | Diálogo cerrado sin invocar backend; sin mutación de estado. |
| **E3: Conflicto de Concurrencia** | Bloqueo Optimista / Row Lock | `WHERE codigo_solicitud = :codigo AND estado = 1` | Si `rowsAffected == 0`, se lanza `SolicitudStateConflictException` (409 Conflict). |
| **E4: Solicitud Huérfana sin Itemplan** | `ValidadorIntegridadSolicitud` | `WHERE itemplan IS NULL OR itemplan = ''` | Lanza `OrphanRequestException` con código HTTP 422 y `MSG-MAS-ADM-007`. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.capex.anulacion_posicion.count` (Tag: `resultado=[EXITO|ERROR_CONCURRENCIA]`).
  * `mas_despliegue.oc.capex.anulacion_posicion.latencia.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T17:45:00.105Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.AnulacionPosicionCapexService",
    "message": "Solicitud de anulacion de posicion confirmada exitosamente",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "codigoSolicitud": "2026-03-00105",
    "itemplan": "24-001234-CAPEX",
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Formato de solicitud inválido."` | El código de solicitud no cumple con el formato regex esperado. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:cancel_position."` | El usuario carece de los roles o privilegios OAuth2 requeridos. |
| **404 Not Found** | `SolicitudNotFoundException` | `"SOLICITUD NO RECONOCIDA"` | El código de solicitud no existe en la base de datos de Más Despliegue. |
| **409 Conflict** | `SolicitudStateConflictException` | `"SOLICITUD ATENDIDA / CANCELADA"` | La solicitud ya se encuentra en un estado final. |
| **422 Unprocessable Entity** | `OrphanRequestException` | `"Error interno: la solicitud no cuenta con Itemplan asociado."` | Inconsistencia relacional en base de datos (MSG-MAS-ADM-007). |
| **500 Internal Server Error** | `TransactionSystemException` | `"Error transaccional al anular la posición de orden de compra."` | Fallo de conexión o violación de integridad; rollback atómico ejecutado. |

