---
id: HU-MAS-026
title: "Especificación Técnica: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-026 -- Especificación Técnica: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa los servicios para la consulta de motivos de suspensión y la derivación transaccional de órdenes de compra con incidencias presupuestales o técnicas hacia la **Bandeja de Quiebres Capex**. Verifica que el subproyecto no posea la directiva institucional de no-rechazo activa conforme a lineamientos de gobernanza, persiste atómicamente la tipificación del motivo y el sustento argumental en el maestro de obras (`planobra`), registra la traza histórica en `log_bandeja_quiebre` y despacha un evento CloudEvents 1.0 a través de Apache Kafka para notificar al equipo de Finanzas y Control Presupuestal.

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
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms con contador de caracteres dinámico, Signals reactivos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo con Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de desvío a quiebres bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:divert_quiebre`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:divert_quiebre')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/quiebre/derivar")
public ResponseEntity<RespuestaDerivacionQuiebreCapexDTO> derivarQuiebreCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudDerivacionQuiebreCapexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(quiebreCapexService.derivarQuiebreIndividual(request, username));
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
* **Subproyecto con Directiva de No-Rechazo Activa:**  
  `{ValidadorPoliticaSubproyecto}: code--> 422:message-> "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."`
* **Motivo Inexistente o Inactivo:**  
  `{ValidadorCatalogo}: code--> 400:message-> "Debe seleccionar un motivo válido del catálogo."`
* **Solicitud Ya Atendida o Cancelada:**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD ATENDIDA / CANCELADA"`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Quiebres de OC CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la obtención de motivos tipificados y derivación de órdenes de compra a la Bandeja de Quiebres Capex.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/quiebre/motivos:
    get:
      summary: Retorna el catálogo oficial de motivos de quiebre activos
      operationId: listarMotivosQuiebreCapex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:divert_quiebre"]
      responses:
        '200':
          description: Lista de motivos de quiebre tipificados
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/MotivoQuiebreDTO'

  /api/v1/mas-despliegue/orden-compra/capex/quiebre/derivar:
    post:
      summary: Suspende y deriva una solicitud de OC a la Bandeja de Quiebres Capex
      operationId: derivarSolicitudQuiebreCapex
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:divert_quiebre"]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudDerivacionQuiebreCapex'
      responses:
        '200':
          description: Derivación exitosa hacia la Bandeja de Quiebres Capex
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaDerivacionQuiebreCapex'
        '400':
          description: Datos de entrada incompletos o comentario menor al límite requerido
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC
        '404':
          description: Solicitud de orden de compra no encontrada
        '409':
          description: Conflicto de estado concurrente
        '422':
          description: Política de no-rechazo activa en el subproyecto (MSG-MAS-ADM-006)

components:
  schemas:
    MotivoQuiebreDTO:
      type: object
      properties:
        idMotivo:
          type: integer
          example: 12
        descripcion:
          type: string
          example: "SIN SALDO EN BOLSA PEP 2"
        activo:
          type: boolean
          example: true

    SolicitudDerivacionQuiebreCapex:
      type: object
      required:
        - codigoSolicitud
        - idMotivoQuiebre
        - comentarioQuiebre
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
          pattern: '^20\d{2}-\d{2}-\d{5}$'
        idMotivoQuiebre:
          type: integer
          minimum: 1
          example: 12
        comentarioQuiebre:
          type: string
          minLength: 15
          maxLength: 500
          example: "Se requiere ampliación de presupuesto PEP 2 en Finanzas por exceso de partidas."

    RespuestaDerivacionQuiebreCapex:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00045"
        itemplan:
          type: string
          example: "24-001234-CAPEX"
        idMotivoQuiebre:
          type: integer
          example: 12
        descripcionMotivo:
          type: string
          example: "SIN SALDO EN BOLSA PEP 2"
        fechaDerivacion:
          type: string
          format: date-time
          example: "2026-11-11T18:00:00.000Z"
        usuarioDerivador:
          type: string
          example: "GESTOR_DESPLIEGUE_USER"
        mensaje:
          type: string
          example: "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Capex."

  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_capex:divert_quiebre: Permiso para suspender y derivar solicitudes a quiebres
```

---

## 6. Modelado de Datos y DDL SQL (Amazon Aurora PostgreSQL)

```sql
-- DDL Transaccional para la Derivación a Bandeja de Quiebres CAPEX (RN-MAS-023 / RN-GLO-001)

BEGIN;

-- 1. Bloqueo pesimista y verificación de política de no-rechazo del subproyecto
SELECT 
    soc.id_solicitud,
    soc.codigo_solicitud,
    soc.itemplan,
    soc.estado,
    po.id_subproyecto,
    sp.permite_rechazo
FROM solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.estado = 1 -- PENDIENTE
FOR UPDATE OF soc, po;

-- 2. Si sp.permite_rechazo = FALSE, se lanza PoliticaNoRechazoException (MSG-MAS-ADM-006)

-- 3. Actualización de planobra con el dictamen de quiebre
UPDATE planobra
SET 
    id_motivo_quiebre = :id_motivo_quiebre,
    comentario_quiebre = :comentario_quiebre,
    usuario_rechazo = :usuario_ejecutor,
    fecha_rechazo = NOW(),
    flg_quiebre = 1,
    fec_ult_quiebre = NOW(),
    updated_at = NOW()
WHERE 
    itemplan = :itemplan;

-- 4. Registro histórico en la bitácora de quiebres (log_bandeja_quiebre)
INSERT INTO log_bandeja_quiebre (
    id_log_quiebre,
    itemplan,
    codigo_solicitud,
    id_motivo_quiebre,
    comentario,
    usuario_registro,
    fecha_registro
) VALUES (
    gen_random_uuid(),
    :itemplan,
    :codigo_solicitud,
    :id_motivo_quiebre,
    :comentario_quiebre,
    :usuario_ejecutor,
    NOW()
);

-- 5. Registro inmutable de auditoría transaccional (RN-GLO-001)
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
    'DERIVACION_BANDEJA_QUIEBRES_CAPEX',
    :usuario_ejecutor,
    :comentario_quiebre,
    NOW()
);

COMMIT;
```

---

## 7. Event-Driven Architecture: Eventos Kafka y CloudEvents 1.0

### Contrato CloudEvents 1.0 JSON
* **Tópico:** `telecom.mas-despliegue.orden-compra.derivada-quiebre-capex.v1`
* **Partition Key:** `data.itemplan`

```json
{
  "specversion": "1.0",
  "id": "f5e4d3c2-1234-5678-90ab-cdef12345678",
  "source": "/ms-obras-mas-despliegue/orden-compra/capex",
  "type": "telecom.mas-despliegue.orden-compra.derivada-quiebre-capex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T18:00:00.000Z",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "24-001234-CAPEX",
    "tipoPresupuesto": "CAPEX",
    "idMotivoQuiebre": 12,
    "descripcionMotivo": "SIN SALDO EN BOLSA PEP 2",
    "comentario": "Se requiere ampliación de presupuesto PEP 2 en Finanzas por exceso de partidas.",
    "usuarioDerivador": "GESTOR_DESPLIEGUE_USER",
    "fechaDerivacion": "2026-11-11T18:00:00.000Z"
  }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Despliegue / Admin OC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Master)
    participant Kafka as Amazon MSK (Kafka)

    Note over Gestor,Kafka: Fase 1: Carga de Catálogo y Disparo
    Gestor->>APIGW: GET /api/v1/mas-despliegue/orden-compra/capex/quiebre/motivos (JWT)
    APIGW->>MS: Forward GET /motivos
    MS->>DB: SELECT id_motivo, descripcion FROM catalogo_motivo_quiebre WHERE activo = true
    DB-->>MS: Lista de motivos tipificados
    MS-->>APIGW: 200 OK (MotivosDTO)
    APIGW-->>Gestor: Renderizar cboMotivoQuiebre

    Note over Gestor,Kafka: Fase 2: Confirmación y Derivación Transaccional
    Gestor->>Gestor: Seleccionar motivo y redactar justificación (>= 15 caracteres)
    Gestor->>APIGW: POST /api/v1/mas-despliegue/orden-compra/capex/quiebre/derivar (JSON + JWT)
    APIGW->>MS: Forward request con claims validados

    MS->>DB: Consultar solicitud y verificar política de subproyecto (permite_rechazo)
    alt Política de No-Rechazo Activa (permite_rechazo = false)
        DB-->>MS: permite_rechazo = false
        MS-->>APIGW: 422 Unprocessable Entity (MSG-MAS-ADM-006)
        APIGW-->>Gestor: 422 Alerta "HUBLEAN NO PERMITE RECHAZAR"
    else Política Cumplida (permite_rechazo = true)
        critical Bloque Transaccional @Transactional
            MS->>DB: UPDATE planobra SET id_motivo_quiebre, comentario_quiebre, flg_quiebre = 1
            MS->>DB: INSERT INTO log_bandeja_quiebre
            MS->>DB: INSERT INTO log_auditoria_orden_compra
        end
        MS->>Kafka: Publish telecom.mas-despliegue.orden-compra.derivada-quiebre-capex.v1
        Kafka-->>MS: Ack Broker (RecordMetadata)
        MS-->>APIGW: 200 OK (RespuestaDerivacionQuiebreCapex)
        APIGW-->>Gestor: 200 OK (Cerrar modal, emitir MSG-MAS-SUC-011 y refrescar bandeja)
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Derivación Exitosa (Happy Path)** | `QuiebreCapexService` | `UPDATE planobra SET id_motivo_quiebre = :id, flg_quiebre = 1` | Solicitud derivada a quiebre, traza en bitácora y evento Kafka emitido. |
| **E2: Bloqueo por Comentario Vacío** | Bean Validation (`@Valid`) | `@Size(min = 15, max = 500)` | Error de validación en request con HTTP 400 Bad Request y `MSG-MAS-ADM-004`. |
| **E3: Bloqueo por Omisión de Motivo** | Bean Validation (`@Valid`) | `@NotNull @Min(1)` | Error de validación en request con HTTP 400 Bad Request y `MSG-MAS-ADM-005`. |
| **E4: Bloqueo por Política de No-Rechazo** | `ValidadorPoliticaSubproyecto` | `SELECT permite_rechazo FROM subproyecto` | Lanza `PoliticaNoRechazoException` con HTTP 422 y `MSG-MAS-ADM-006`. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.capex.quiebre_derivaciones.count` (Tag: `motivo=[ID]`, `resultado=[EXITO|BLOQUEO_POLITICA]`).
  * `mas_despliegue.oc.capex.quiebre_latencia.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T18:00:00.115Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.QuiebreCapexService",
    "message": "Solicitud de OC derivada a Bandeja de Quiebres Capex",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "24-001234-CAPEX",
    "idMotivoQuiebre": 12,
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Debe ingresar un comentario válido (mínimo 15 caracteres) y seleccionar un motivo."` | Parámetros obligatorios ausentes en el cuerpo de la petición. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:divert_quiebre."` | El usuario carece de los privilegios o rol RBAC correspondiente. |
| **404 Not Found** | `SolicitudNotFoundException` | `"SOLICITUD NO RECONOCIDA"` | El identificador de solicitud no existe en la base de datos de Más Despliegue. |
| **409 Conflict** | `SolicitudStateConflictException` | `"SOLICITUD ATENDIDA / CANCELADA"` | La solicitud ya se encuentra en un estado final. |
| **422 Unprocessable Entity** | `PoliticaNoRechazoException` | `"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."` | El subproyecto posee directiva institucional que restringe el rechazo o quiebre. |
| **500 Internal Server Error** | `TransactionSystemException` | `"Error transaccional al derivar la solicitud a quiebres."` | Fallo de conexión o violación de integridad; rollback atómico ejecutado. |

