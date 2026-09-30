---
id: HU-MAS-012-tecnica
title: Especificación Técnica -- Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-011
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-027
  - RN-MAS-028
  - RN-MAS-029
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-MAS-012 -- Especificación Técnica
## Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la auditoría técnica, dictamen de liquidación y bifurcación concurrente de solicitudes de compra (Edición de OC y Certificación de OC), refactorizando el controlador legacy `ejectutarValidacion`.
Se implementa una máquina de estados determinista gobernada por Spring Boot 3 y persistida de forma atómica en Amazon Aurora PostgreSQL, eliminando llamadas síncronas cURL y publicando eventos a Kafka MSK.

```
            [ Angular 17+ Client (Gestor Validador) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
            [ ms-mas-despliegue-obras ]
             ├── ObraValidacionController
             ├── ObraValidacionService
             ├── BifurcacionSolicitudEngine
             └── SapBudgetCheckClient
                  │                  │
                  ▼                  ▼
        [ PostgreSQL Aurora ]   [ Kafka MSK Topic ]
        - itemplan              hublean.mas-despliegue.
        - solicitud_orden_compra  obra-validada.v1
        - po_mano_obra
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-mas-despliegue-obras` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/mas-despliegue/obras` | Prefijo unificado OpenAPI |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scope Requerido** | `SCOPE_mas-despliegue:obra:validar` | Restringido a `ROLE_GESTOR_INTEGRATEL` |
| **Topic Kafka** | `hublean.mas-despliegue.obra-validada.v1` | Partición por `itemplan`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Rollback transaccional completo. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Error de evento: Derivación a Outbox en BD. | `500 Internal Server Error` |
| **SAP Budget Client** | `sapBudgetService: UP` | Si no responde en CAPEX, deriva a quiebre presupuestal preventivo. | `502 Bad Gateway` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{ObraValidacionController}: code--> 200:message->Validación procesada y solicitudes bifurcadas con éxito.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece de rol ROLE_GESTOR_INTEGRATEL o scope necesario.`
4. `{AuditoriaEvidenciaValidator}: code--> 422:message->MSG-MAS-035: No se puede validar la obra sin haber descargado previamente las evidencias.`
5. `{SolicitudPendienteValidator}: code--> 409:message->MSG-MAS-036: La obra registra solicitudes de edición pendientes sin atender.`
6. `{SapBudgetValidator}: code--> 409:message->Falta de presupuesto en PEP 1 SAP para cubrir la adenda de edición.`
7. `{QuiebrePorcentajeValidator}: code--> 422:message->MSG-MAS-038: El incremento de costo excede el porcentaje de tolerancia contractual.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Dictamen de Validación de Obra
* **Ruta:** `POST /api/v1/mas-despliegue/obras/{itemplan}/validacion`
* **Consumes:** `application/json`
* **Produces:** `application/json`

#### Parámetros:
| Parámetro | Ubicación | Tipo | Obligatorio | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| `itemplan` | Path | String | Sí | Código único de la obra (ej: `26-1920000015`). |
| `accion` | Body | String Enum (`APROBAR`, `RECHAZAR`) | Sí | Dictamen resolutivo del gestor. |
| `motivoRechazo` | Body | String | No | Obligatorio si `accion == RECHAZAR`. |

---

## 6. Payloads JSON

### 6.1 Request: Dictamen de Validación
```json
{
  "accion": "APROBAR",
  "motivoRechazo": null
}
```

### 6.2 Response 200 OK: Con Edición (Estado TERMINADO)
```json
{
  "codigo": "MSG-MAS-SUC-006",
  "mensaje": "Obra validada exitosamente. Se generó solicitud de Edición de OC y solicitud de Certificación.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "PRE-LIQUIDADO",
  "estadoNuevo": "TERMINADO",
  "solicitudEdicionId": 78901,
  "solicitudCertificacionId": 78902,
  "fechaValidacion": "2026-09-30T16:15:00Z"
}
```

### 6.3 Response 200 OK: Sin Edición (Estado EN CERTIFICACIÓN)
```json
{
  "codigo": "MSG-MAS-SUC-006",
  "mensaje": "Obra validada exitosamente sin discrepancia. Transiciona directamente a EN CERTIFICACIÓN.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "PRE-LIQUIDADO",
  "estadoNuevo": "EN CERTIFICACION",
  "solicitudCertificacionId": 78903,
  "fechaValidacion": "2026-09-30T16:15:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (Aurora PostgreSQL)** | Tablas `solicitud_orden_compra`, `itemplan`, `po_mano_obra` | Inserción múltiple atómica `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `obra-validada.v1` | Publicación de evento de dominio para consumo de Site Inventory. | Eventual (Outbox) |
| **S3 Storage** | Bucket de evidencias | Generación de enlace de descarga auditado mediante pre-signed URL. | Consistencia fuerte |

---

## 8. Modelo de Datos PostgreSQL DDL

```sql
-- Esquema: mas_despliegue

-- Tabla de Auditoría de Descarga de Evidencias (Candado de calidad)
CREATE TABLE IF NOT EXISTS mas_despliegue.auditoria_revision_evidencia (
    id_revision BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL REFERENCES mas_despliegue.itemplan(itemplan),
    usuario_validador VARCHAR(80) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    fecha_descarga TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_rev_evid_itemplan 
    ON mas_despliegue.auditoria_revision_evidencia(itemplan, usuario_validador);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (Frontend)
    participant API as ObraValidacionController
    participant Svc as ObraValidacionService
    participant SAP as SapBudgetClient
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST .../validacion {accion: "APROBAR"}
    API->>Svc: ejecutarValidacion(itemplan, APROBAR, gestorUser)
    
    Svc->>DB: Verificar auditoria_revision_evidencia (RN-MAS-027)
    DB-->>Svc: Evidencias Auditadas: SÍ

    Svc->>DB: Consultar si monto final != monto inicial OC (RN-MAS-006)
    DB-->>Svc: Requiere Edición: SÍ (Diferencia detectada)

    Svc->>SAP: validarPresupuestoPep1(itemplan, montoIncremento)
    SAP-->>Svc: Saldo PEP: DISPONIBLE

    rect rgb(245, 243, 255)
        Note over Svc,DB: Transacción Atómica de Bifurcación
        Svc->>DB: INSERT INTO solicitud_orden_compra (tipo: 2, PENDIENTE)
        Svc->>DB: INSERT INTO solicitud_orden_compra (tipo: 3, EN_ESPERA_ACTA)
        Svc->>DB: UPDATE itemplan SET estado_plan = 'TERMINADO'
        Svc->>DB: UPDATE po_mano_obra SET estado_validacion = 'VALIDADO'
    end

    Svc->>MSK: Publish Event (OBRA_VALIDADA_TERMINADA)
    Svc-->>API: 200 OK (Solicitudes creadas)
    API-->>Gestor: 200 OK (MSG-MAS-SUC-006: Obra en TERMINADO)
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Eliminación Total de Bypasses Legacy:**
   - Se suprime formalmente la exención del usuario `265` (`idUsuario != 265`). Toda validación sin excepción requiere revisión de evidencia registrada.
2. **CoE Seguridad y DevSecOps:**
   - Prohibición de concatenación dinámica SQL; uso de Repositorios Spring Data JPA con parámetros nombrados.
   - Auditoría transaccional estricta con registro de IP de origen y JWT subject.
3. **CoE FastData y Fast-Track:**
   - Desacoplamiento de llamadas hacia Site Inventory mediante Kafka MSK, reduciendo el tiempo de respuesta del endpoint de 4.2s a menos de 650 ms.

---

## 11. Quality Gates Técnicos

* [x] Inserción atómica concurrente de solicitudes de compra (Tipo 2 y Tipo 3) verificada en base de datos.
* [x] Candado de calidad por revisión previa de evidencias validado mediante pruebas unitarias.
* [x] Manejo de excepciones RFC 7807 para quiebres presupuestales y violaciones de estado.
