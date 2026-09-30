---
id: HU-MAS-009-tecnica
title: Especificación Técnica -- Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: validacion_cotizacion
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-008
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-002
  - RN-MAS-013
  - RN-MAS-021
  - RN-MAS-022
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-MAS-009 -- Especificación Técnica
## Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña los componentes backend y contratos API para la evaluación y decisión formal de cotizaciones de obras de +Despliegue (`validar` / `Rechazar`).
El servicio se implementa dentro del microservicio `ms-mas-despliegue-obras`, desacoplando la lógica legacy embebida en PHP CodeIgniter (`asignarGrafoInterna`) hacia una arquitectura orientada a eventos en Spring Boot 3, persistencia en Amazon Aurora PostgreSQL y eventos publicados a Apache Kafka (AWS MSK).

```
                [ Angular 17+ Client ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
            [ ms-mas-despliegue-obras ]
            (Spring Boot 3.3 / Java 21)
             ├── CotizacionDecisionController
             ├── CotizacionDecisionService
             ├── FastTrackRoutingStrategy
             └── SapBudgetValidationClient
                  │                  │
                  ▼                  ▼
        [ PostgreSQL Aurora ]   [ Kafka MSK Topic ]
        - itemplan              hublean.mas-despliegue.
        - po_mano_obra          cotizacion-decidida.v1
        - solicitud_orden_compra
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-mas-despliegue-obras` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Namespace / Context Path** | `/api/v1/mas-despliegue` | Estándar corporativo CoE Gobierno API |
| **Mecanismo Auth** | OAuth2 Resource Server | Validación de firma JWT mediante JWKS emitido por IdP |
| **Scope JWT Requerido** | `SCOPE_mas-despliegue:cotizacion:decision` | RBAC restringido a `ROLE_GESTOR_INTEGRATEL` |
| **Cluster Kafka** | AWS MSK Provisioned / IAM Auth | Protocolo SASL_SSL / TLS 1.3 |
| **Topic Kafka** | `hublean.mas-despliegue.cotizacion-decidida.v1` | Particionado por clave `itemplan`, factor de replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente Dependiente | Indicador en HealthCheck | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Todas las transacciones se detienen con rollback. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Falla de publicación: El evento se deriva a buffer local / Outbox pattern. | `500 Internal Server Error` |
| **SAP Budget Client** | `sapBudgetService.status: UP` | Si no responde en validación CAPEX, deriva a quiebre presupuestal preventivo. | `502 Bad Gateway` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{CotizacionDecisionController}: code--> 200:message->Solicitud de decisión procesada exitosamente.`
2. `{CotizacionDecisionService}: code--> 400:message->Formato de decisión inválido o falta de motivo de rechazo requerido.`
3. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
4. `{SecurityService}: code--> 403:message->El usuario carece del rol ROLE_GESTOR_INTEGRATEL o scope necesario.`
5. `{ItemplanValidationService}: code--> 404:message->El Itemplan especificado no existe en el sistema.`
6. `{ContratoMarcoValidator}: code--> 422:message->MSG-MAS-025: El proveedor asignado no cuenta con un Contrato Marco activo o vigente.`
7. `{MontoMinimoValidator}: code--> 422:message->MSG-MAS-026: El monto total de la cotización es inferior al umbral mínimo requerido (S/ 30.00).`
8. `{PresupuestoSapClient}: code--> 409:message->MSG-MAS-027: Disponibilidad presupuestal insuficiente en elemento PEP o bolsa asignada.`
9. `{LockingService}: code--> 409:message->Conflicto de concurrencia: La obra ya está siendo procesada por otro gestor.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Decisión de Cotización
* **Ruta:** `POST /api/v1/mas-despliegue/obras/{itemplan}/cotizacion/decision`
* **Consumes:** `application/json`
* **Produces:** `application/json`

#### Parámetros de Entrada:
| Parámetro | Ubicación | Tipo | Obligatorio | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| `itemplan` | Path | String (Regex `^\d{2}-\d{10}$`) | Sí | Código único de la obra (ej. `26-1920000015`). |
| `Authorization` | Header | String (`Bearer <JWT>`) | Sí | Token con claim `scp` conteniendo `mas-despliegue:cotizacion:decision`. |
| `X-Correlation-Id` | Header | UUID | Sí | Identificador transversal de observabilidad. |
| `accion` | Body | String Enum (`VALIDAR`, `RECHAZAR`) | Sí | Acción resolutiva seleccionada por el gestor. |
| `motivoRechazo` | Body | String (Max 500 chars) | No | Justificación técnica obligatoria si `accion == RECHAZAR`. |

---

## 6. Payloads JSON

### 6.1 Request Body: Decisión Aprobación (`VALIDAR`)
```json
{
  "accion": "VALIDAR",
  "motivoRechazo": null
}
```

### 6.2 Request Body: Decisión Rechazo (`RECHAZAR`)
```json
{
  "accion": "RECHAZAR",
  "motivoRechazo": "Metrados de cableado y partidas de canalización sobredimensionadas según memoria descriptiva."
}
```

### 6.3 Response 200 OK: Fast-Track (Bolsa / Itemplan Hijo)
```json
{
  "codigo": "MSG-MAS-028",
  "mensaje": "La cotización ha sido aprobada bajo modalidad OC Bolsa / Itemplan Hijo. Se asignó la OC de la bolsa y la obra transicionó directamente a EN OBRA.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "EN APROBACION",
  "estadoNuevo": "EN OBRA",
  "ordenCompra": "4500123456",
  "cesta": "10009876",
  "ruta": "FAST_TRACK",
  "fechaTransaccion": "2026-09-30T15:20:00Z"
}
```

### 6.4 Response 200 OK: Ruta Estándar (Generación Solicitud OC)
```json
{
  "codigo": "MSG-MAS-SUC-003",
  "mensaje": "La cotización del Itemplan 26-1920000015 ha sido validada exitosamente. La obra transiciona al estado PDT. OC.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "EN APROBACION",
  "estadoNuevo": "PDT. OC",
  "solicitudOcId": 54201,
  "ruta": "ESTANDAR",
  "fechaTransaccion": "2026-09-30T15:20:00Z"
}
```

### 6.5 Response 409 Conflict: Quiebre Presupuestal
```json
{
  "timestamp": "2026-09-30T15:20:00Z",
  "status": 409,
  "error": "Conflict / Budget Shortage",
  "codigo": "MSG-MAS-027",
  "mensaje": "Disponibilidad presupuestal insuficiente en la bolsa o elemento PEP asignado para autorizar la cotización. Caso derivado a quiebre presupuestal.",
  "itemplan": "26-1920000015",
  "path": "/api/v1/mas-despliegue/obras/26-1920000015/cotizacion/decision"
}
```

### 6.6 Response 422 Unprocessable Entity: Contrato Inactivo
```json
{
  "timestamp": "2026-09-30T15:20:00Z",
  "status": 422,
  "error": "Unprocessable Entity",
  "codigo": "MSG-MAS-025",
  "mensaje": "No se puede validar la cotización: El proveedor asignado no cuenta con un Contrato Marco activo o vigente.",
  "itemplan": "26-1920000015",
  "path": "/api/v1/mas-despliegue/obras/26-1920000015/cotizacion/decision"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (PostgreSQL)** | Tablas `itemplan`, `po_mano_obra`, `solicitud_orden_compra` | Transacción atómica local `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.mas-despliegue.cotizacion-decidida.v1` | Publicación mediante `TransactionalOutbox` tras commit de BD. | Eventual / At-least-once |
| **SAP ERP / RFC** | Servicio Presupuestal | Consulta síncrona de saldo disponible antes de confirmar la transacción. | Read-only síncrono |

---

## 8. Modelo de Datos PostgreSQL DDL

```sql
-- Esquema: mas_despliegue

-- Actualización de columnas clave en tabla itemplan
ALTER TABLE mas_despliegue.itemplan 
    ADD COLUMN IF NOT EXISTS estado_plan VARCHAR(30) NOT NULL DEFAULT 'REGISTRADO',
    ADD COLUMN IF NOT EXISTS es_oc_bolsa BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS itemplan_madre VARCHAR(30) NULL,
    ADD COLUMN IF NOT EXISTS orden_compra VARCHAR(20) NULL,
    ADD COLUMN IF NOT EXISTS cesta_codigo VARCHAR(20) NULL,
    ADD COLUMN IF NOT EXISTS monto_cotizado_mo NUMERIC(14, 4) NULL,
    ADD COLUMN IF NOT EXISTS contrato_marco VARCHAR(30) NULL,
    ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    ADD COLUMN IF NOT EXISTS updated_by VARCHAR(80) NULL;

-- Tabla de Solicitudes de Orden de Compra (Atención por GETEC)
CREATE TABLE IF NOT EXISTS mas_despliegue.solicitud_orden_compra (
    id_solicitud BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL REFERENCES mas_despliegue.itemplan(itemplan),
    tipo_solicitud INT NOT NULL DEFAULT 1, -- 1: Creación OC, 2: Edición OC, 3: Certificación
    estado_solicitud VARCHAR(30) NOT NULL DEFAULT 'PENDIENTE', -- PENDIENTE, ATENDIDO, RECHAZADO
    monto_solicitado NUMERIC(14, 4) NOT NULL,
    moneda VARCHAR(3) NOT NULL DEFAULT 'PEN',
    pep1_sap VARCHAR(40) NULL,
    ceco VARCHAR(20) NULL,
    fecha_solicitud TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_solicitante VARCHAR(80) NOT NULL,
    orden_compra_asignada VARCHAR(20) NULL,
    cesta_asignada VARCHAR(20) NULL,
    fecha_atencion TIMESTAMP WITH TIME ZONE NULL,
    usuario_atencion VARCHAR(80) NULL,
    CONSTRAINT chk_tipo_solicitud CHECK (tipo_solicitud IN (1, 2, 3)),
    CONSTRAINT chk_estado_solicitud CHECK (estado_solicitud IN ('PENDIENTE', 'ATENDIDO', 'RECHAZADO'))
);

CREATE INDEX IF NOT EXISTS idx_sol_oc_itemplan ON mas_despliegue.solicitud_orden_compra(itemplan);
CREATE INDEX IF NOT EXISTS idx_sol_oc_estado ON mas_despliegue.solicitud_orden_compra(estado_solicitud);

-- Tabla de Auditoría Histórica de Decisiones de Cotización
CREATE TABLE IF NOT EXISTS mas_despliegue.auditoria_cotizacion (
    id_auditoria BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL,
    decision VARCHAR(20) NOT NULL, -- VALIDAR, RECHAZAR
    estado_previo VARCHAR(30) NOT NULL,
    estado_nuevo VARCHAR(30) NOT NULL,
    monto_evaluado NUMERIC(14, 4) NOT NULL,
    ruta_aplicada VARCHAR(30) NOT NULL, -- FAST_TRACK, ESTANDAR, RECHAZO
    motivo_rechazo TEXT NULL,
    usuario_gestor VARCHAR(80) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    correlation_id UUID NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_audit_cotiz_itemplan ON mas_despliegue.auditoria_cotizacion(itemplan);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (Frontend)
    participant API as CotizacionDecisionController
    participant Svc as CotizacionDecisionService
    participant SAP as SapBudgetClient
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /api/v1/mas-despliegue/obras/{itemplan}/cotizacion/decision<br>{accion: "VALIDAR"}
    Note over API: Valida Token JWT, Scope y Parametros

    API->>Svc: procesarDecision(itemplan, decisionDto, gestorUser)
    Svc->>DB: SELECT * FROM itemplan WHERE itemplan = ? FOR UPDATE
    DB-->>Svc: Itemplan Entity (Estado: EN APROBACION)

    alt Decisión == RECHAZAR
        Svc->>DB: UPDATE po_mano_obra SET estado = 'CANCELADO'
        Svc->>DB: UPDATE itemplan SET estado_plan = 'REGISTRADO'
        Svc->>DB: INSERT INTO auditoria_cotizacion (decision: RECHAZAR)
        Svc->>MSK: Publish Event (COTIZACION_RECHAZADA)
        Svc-->>API: Response (200 OK, MSG-MAS-029)
        API-->>Gestor: 200 OK (Obra en REGISTRADO)
    else Decisión == VALIDAR
        Svc->>Svc: Validar Contrato Marco Activo (RN-MAS-022)
        Svc->>Svc: Validar Monto > S/ 30.00
        Svc->>SAP: consultarSaldoPresupuestal(pep1, monto)
        SAP-->>Svc: Saldo Disponible: CONFORME

        alt Ruta Fast-Track (OC Bolsa o Itemplan Hijo - RN-MAS-021)
            Svc->>DB: Obtener OC y Cesta de Itemplan Bolsa
            Svc->>DB: UPDATE itemplan SET estado_plan = 'EN OBRA', orden_compra = ?, cesta = ?
            Svc->>DB: UPDATE po_mano_obra SET estado = 'APROBADO'
            Svc->>DB: INSERT INTO auditoria_cotizacion (ruta: FAST_TRACK)
            Svc->>MSK: Publish Event (COTIZACION_APROBADA_FAST_TRACK)
            Svc-->>API: Response (200 OK, MSG-MAS-028)
            API-->>Gestor: 200 OK (Obra en EN OBRA)
        else Ruta Estándar (Individual)
            Svc->>DB: INSERT INTO solicitud_orden_compra (tipo: 1, estado: 'PENDIENTE')
            Svc->>DB: UPDATE itemplan SET estado_plan = 'PDT. OC'
            Svc->>DB: UPDATE po_mano_obra SET estado = 'APROBADO'
            Svc->>DB: INSERT INTO auditoria_cotizacion (ruta: ESTANDAR)
            Svc->>MSK: Publish Event (COTIZACION_APROBADA_ESTANDAR)
            Svc-->>API: Response (200 OK, MSG-MAS-SUC-003)
            API-->>Gestor: 200 OK (Obra en PDT. OC)
        end
    end
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Gobierno API y Versionamiento:**
   - La API sigue la especificación OpenAPI 3.0 con schema semántico bajo prefijo `/api/v1/mas-despliegue`.
   - Uso obligatorio de camelCase para atributos JSON y snake_case para nombres de columnas SQL.
2. **CoE Seguridad y DevSecOps:**
   - Todo request requiere JWT firmado criptográficamente; no se aceptan cabeceras de usuario en plano.
   - Prevención de inyección SQL mediante el uso mandatorio de Spring Data JPA / Hibernate parameterized queries.
   - Inyección de dependencias gestionada bajo políticas de escaneo de vulnerabilidades SonarQube (Quality Gate A).
3. **CoE Observabilidad y FastData:**
   - Métricas de latencia de decisión y tasas de error expuestas en Micrometer `/actuator/prometheus`.
   - Formato estructurado de logs JSON con correlación OpenTelemetry (`traceId`, `spanId`).

---

## 11. Quality Gates Técnicos

* [x] Contrato OpenAPI 3.0 verificado sin advertencias.
* [x] DDL PostgreSQL compatible con motor Aurora Serverless v2.
* [x] Diagrama de secuencia E2E modelado en Mermaid nativo blindado.
* [x] Manejo de excepciones centralizado con `ProblemDetails` RFC 7807.
