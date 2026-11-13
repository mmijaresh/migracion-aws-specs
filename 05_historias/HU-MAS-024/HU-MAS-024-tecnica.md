---
id: HU-MAS-024
title: "Especificación Técnica: Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-024 -- Especificación Técnica: Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa el servicio transaccional para la liquidación contable individual de solicitudes de **Certificación de Orden de Compra (OC)** financiadas con presupuesto **CAPEX** en Más Despliegue. Valida que el Acta de Certificación cuente con el 100% de firmas digitales formalmente suscritas (`idEstadoFirma = 5`) conforme a `RN-MAS-008` y verifica la suficiencia de saldo presupuestal en la bolsa PEP 2 de la obra conforme a `RN-MAS-023`. Tras verificar las premisas, persiste atómicamente la transición a estado `ATENDIDO` (`estado = 2`), asigna el número oficial de certificación contable de SAP (`nro_certificacion`), actualiza el balance presupuestal y despacha un evento CloudEvents 1.0 para auditoría y facturación de la contratista.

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
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de certificación contable bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:certify`
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:certify')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/certificacion/procesar")
public ResponseEntity<RespuestaCertificacionCapexDTO> procesarCertificacionCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudProcesarCertificacionCapexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(certificacionCapexService.certificarIndividual(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; rechazo preventivo de transacciones. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en Outbox pattern local y reintento con backoff exponencial. |
| **Consumo de Memoria** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ en tareas Fargate. | Auto-escalado horizontal de réplicas y alertas en CloudWatch. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "SOLICITUD NO RECONOCIDA"`
* **Acta con Firmas Digitales Incompletas (`idEstadoFirma != 5`):**  
  `{ValidadorFirmas}: code--> 409:message-> "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."`
* **Saldo Presupuestal Insuficiente en Bolsa PEP 2:**  
  `{ValidadorBolsaPep}: code--> 409:message-> "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción."`
* **Solicitud Ya Certificada o Cancelada:**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD ATENDIDA / CANCELADA"`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Certificación Individual de OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la liquidación contable y asignación de código de certificación en órdenes de compra CAPEX.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/certificacion/procesar:
    post:
      summary: Procesa y confirma la certificación individual de una orden de compra CAPEX
      operationId: certificarSolicitudIndividualCapex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:certify"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudCertificacionCapex'
      responses:
        '200':
          description: Certificación exitosa y código contable asignado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaCertificacionCapex'
        '400':
          description: Formato inválido del código de certificación
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC
        '404':
          description: Solicitud de certificación no encontrada
        '409':
          description: Conflicto por firmas incompletas (MSG-MAS-ADM-012) o saldo insuficiente en PEP 2 (MSG-MAS-ADM-010)

components:
  schemas:
    SolicitudCertificacionCapex:
      type: object
      required:
        - codigoSolicitud
        - codigoCertificacion
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00089"
          pattern: '^20\d{2}-\d{2}-\d{5}$'
        codigoCertificacion:
          type: string
          example: "CERT-2026-8899"
          pattern: '^[A-Z0-9-]{6,25}$'
        observacion:
          type: string
          maxLength: 255
          nullable: true
          example: "Certificación contable por cierre conforme de obra."

    RespuestaCertificacionCapex:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00089"
        itemplan:
          type: string
          example: "24-001234-CAPEX"
        nroCertificacion:
          type: string
          example: "CERT-2026-8899"
        estado:
          type: string
          example: "ATENDIDO"
        montoCertificado:
          type: number
          format: double
          example: 14250.80
        elementoPep2:
          type: string
          example: "P-2026-LIMA-001.2"
        fechaCertificacion:
          type: string
          format: date-time
          example: "2026-11-11T17:30:00.000Z"
        usuarioCertificador:
          type: string
          example: "ADMIN_OC_USER"
        mensaje:
          type: string
          example: "Se certificó la solicitud de Orden de Compra exitosamente con el código CERT-2026-8899."

  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_capex:certify: Permiso para liquidar y certificar solicitudes de OC CAPEX
```

---

## 6. Modelado de Datos y DDL SQL (Amazon Aurora PostgreSQL)

```sql
-- DDL Transaccional para la Certificación Individual de OC CAPEX (RN-MAS-008 / RN-MAS-023)

BEGIN;

-- 1. Bloqueo pesimista y verificación de precondiciones (firmas digitales y estado)
SELECT 
    soc.id_solicitud,
    soc.codigo_solicitud,
    soc.itemplan,
    soc.monto_solicitud,
    po.pep2,
    dof.id_estado_firma
FROM solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN detalle_obra_firmas dof ON po.itemplan = dof.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.tipo_solicitud = 3 -- Certificación Contable
  AND soc.estado = 1         -- PENDIENTE
FOR UPDATE OF soc;

-- 2. Verificación de saldo en bolsa presupuestal PEP 2 (RN-MAS-023)
-- (Si saldo_disponible < monto_solicitud se aborta y se lanza QuiebrePresupuestalException)
SELECT saldo_disponible 
FROM planobra_bolsa 
WHERE codigo_pep = :codigo_pep2
FOR UPDATE;

-- 3. Actualización de la solicitud de certificación a ATENDIDO (2)
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    nro_certificacion = :codigo_certificacion,
    usuario_valida = :usuario_ejecutor,
    fecha_valida = NOW(),
    observacion_valida = :observacion,
    updated_at = NOW()
WHERE 
    codigo_solicitud = :codigo_solicitud
    AND tipo_solicitud = 3
    AND estado = 1;

-- 4. Actualización del consumo presupuestal en la bolsa PEP 2
UPDATE planobra_bolsa
SET 
    monto_consumido = monto_consumido + :monto_solicitud,
    saldo_disponible = saldo_disponible - :monto_solicitud,
    fec_ult_consumo = NOW(),
    updated_at = NOW()
WHERE 
    codigo_pep = :codigo_pep2;

-- 5. Registro inmutable de auditoría transaccional (RN-GLO-001)
INSERT INTO log_auditoria_orden_compra (
    id_log,
    codigo_solicitud,
    itemplan,
    tipo_evento,
    nro_certificacion,
    monto_liquidado,
    usuario_registro,
    fecha_registro
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    :itemplan,
    'CERTIFICACION_INDIVIDUAL_CAPEX',
    :codigo_certificacion,
    :monto_solicitud,
    :usuario_ejecutor,
    NOW()
);

COMMIT;
```

---

## 7. Event-Driven Architecture: Eventos Kafka y CloudEvents 1.0

### Contrato CloudEvents 1.0 JSON
* **Tópico:** `telecom.mas-despliegue.orden-compra.certificada-capex.v1`
* **Partition Key:** `data.itemplan`

```json
{
  "specversion": "1.0",
  "id": "b1a2c3d4-5678-90ab-cdef-1234567890ab",
  "source": "/ms-obras-mas-despliegue/orden-compra/capex",
  "type": "telecom.mas-despliegue.orden-compra.certificada-capex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T17:30:00.000Z",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "codigoSolicitud": "2026-03-00089",
    "itemplan": "24-001234-CAPEX",
    "tipoPresupuesto": "CAPEX",
    "nroCertificacion": "CERT-2026-8899",
    "montoCertificado": 14250.80,
    "elementoPep2": "P-2026-LIMA-001.2",
    "idEstadoFirma": 5,
    "usuarioCertificador": "ADMIN_OC_USER",
    "fechaCertificacion": "2026-11-11T17:30:00.000Z"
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

    Note over Analista,Kafka: Fase 1: Solicitud de Certificación
    Analista->>Analista: Clic en icnCertificarSolicitud en fila de grilla
    Analista->>Analista: Desplegar modal mdlCertificarSolicitud y auditar montos
    Analista->>Analista: Digitar txtCodigoCertificacion (ej. CERT-2026-8899)
    Analista->>APIGW: POST /api/v1/mas-despliegue/orden-compra/capex/certificacion/procesar (JSON + JWT)
    APIGW->>MS: Forward request con claims validados

    Note over Analista,Kafka: Fase 2: Ejecución Transaccional Atómica
    MS->>DB: Consultar solicitud y verificar idEstadoFirma = 5 (RN-MAS-008)
    alt Firmas Incompletas (idEstadoFirma != 5)
        DB-->>MS: idEstadoFirma = 3 (Firmas pendientes)
        MS-->>APIGW: 409 Conflict (MSG-MAS-ADM-012)
        APIGW-->>Analista: 409 Error "Acta no cuenta con el 100% de firmas digitales"
    else Firmas Completas (idEstadoFirma = 5)
        MS->>DB: Consultar disponibilidad en bolsa presupuestal PEP 2 (RN-MAS-023)
        alt Saldo Insuficiente en Bolsa PEP 2
            DB-->>MS: saldo_disponible < monto_solicitud
            MS-->>APIGW: 409 Conflict (MSG-MAS-ADM-010)
            APIGW-->>Analista: 409 Error "Sin saldo presupuestal suficiente en PEP 2"
        else Saldo Presupuestal Suficiente
            critical Bloque Transaccional @Transactional
                MS->>DB: UPDATE solicitud_orden_compra SET estado = 2, nro_certificacion = :codigo
                MS->>DB: UPDATE planobra_bolsa SET saldo_disponible = saldo_disponible - :monto
                MS->>DB: INSERT INTO log_auditoria_orden_compra
            end
            MS->>Kafka: Publish telecom.mas-despliegue.orden-compra.certificada-capex.v1
            Kafka-->>MS: Ack Broker (RecordMetadata)
            MS-->>APIGW: 200 OK (RespuestaCertificacionCapex)
            APIGW-->>Analista: 200 OK (Cerrar modal, emitir MSG-MAS-SUC-009 y actualizar grilla)
        end
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Certificación Conforme (Happy Path)** | `CertificacionCapexService` | `UPDATE solicitud_orden_compra SET estado = 2, nro_certificacion = :codigo` | Solicitud pasa a ATENDIDO, código contable grabado y evento Kafka despachado. |
| **E2: Bloqueo por Firmas Incompletas (RN-MAS-008)** | `ValidadorFirmasActaService` | `WHERE dof.id_estado_firma = 5` | Lanza `IncompleteDigitalSignaturesException` con HTTP 409 Conflict y `MSG-MAS-ADM-012`. |
| **E3: Bloqueo por Saldo Insuficiente (RN-MAS-023)** | `ControlPresupuestalPepService` | `saldo_disponible >= monto_solicitud` | Lanza `InsufficientBudgetException` con HTTP 409 Conflict y `MSG-MAS-ADM-010`. |
| **E4: Código Contable Vacío o Inválido** | Bean Validation (`@Valid`) | `@Pattern(regexp = "^[A-Z0-9-]{6,25}$")` | Error de validación en request body con HTTP 400 Bad Request. |
| **E5: Conflicto de Concurrencia** | Bloqueo Optimista / Row Lock | `WHERE codigo_solicitud = :codigo AND estado = 1` | Si `rowsAffected == 0`, se lanza `SolicitudStateConflictException` (409 Conflict). |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.capex.certificacion_individual.count` (Tag: `resultado=[EXITO|ERROR_FIRMAS|ERROR_SALDO]`).
  * `mas_despliegue.oc.capex.certificacion_individual.monto_liquidado` (DistributionSummary).
  * `mas_despliegue.oc.capex.certificacion_individual.latencia.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T17:30:00.120Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.CertificacionCapexService",
    "message": "Solicitud de certificacion atendida exitosamente",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "codigoSolicitud": "2026-03-00089",
    "itemplan": "24-001234-CAPEX",
    "nroCertificacion": "CERT-2026-8899",
    "montoCertificado": 14250.80,
    "elementoPep2": "P-2026-LIMA-001.2",
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Ingrese un código de certificación válido."` | El código de certificación está en blanco o contiene caracteres inválidos. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:certify."` | El token JWT carece de los privilegios o rol RBAC correspondiente. |
| **404 Not Found** | `SolicitudNotFoundException` | `"SOLICITUD NO RECONOCIDA"` | El código de solicitud no existe en la base de datos de Más Despliegue. |
| **409 Conflict** | `IncompleteDigitalSignaturesException` | `"No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas."` | El Acta vinculada no tiene `idEstadoFirma = 5` (RN-MAS-008). |
| **409 Conflict** | `InsufficientBudgetException` | `"La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción."` | El elemento PEP 2 no cuenta con saldo disponible para cubrir la liquidación (RN-MAS-023). |
| **409 Conflict** | `SolicitudStateConflictException` | `"SOLICITUD ATENDIDA / CANCELADA"` | La solicitud ya se encuentra en un estado final. |
| **500 Internal Server Error** | `TransactionSystemException` | `"Error transaccional al certificar la orden de compra."` | Fallo de conexión o violación de integridad referencial; rollback atómico ejecutado. |

