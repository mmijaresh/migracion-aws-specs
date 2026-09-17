---
id: HU-FIJ-019
title: "Especificación Técnica: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-042
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-019 — Especificación Técnica: Máquina de Estados O&M y Auto-Adjudicación

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / RxJS State Machine / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Spring Statemachine / Java 21 LTS |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Serverless v2 Multi-AZ) |
| **Event Streaming** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |
| **Monitoreo & Traza** | AWS X-Ray / Amazon CloudWatch / Micrometer Tracing |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Ejecución Desatendida de Pase a EN OBRA

```http
POST /api/v1/fija/oim/itemplans/{itemplan}/pase-en-obra
Authorization: Bearer {JWT}
Content-Type: application/json

{
  "motivo": "RESTITUCION_URGENTE_CORTE_FO",
  "estacionOrigen": "PLANIFICACION",
  "usuario": "jgestor"
}
```

#### Respuesta `200 OK`:
```json
{
  "itemplan": "26-00045124",
  "estadoAnterior": "PRE-DISENO",
  "nuevoEstado": "EN OBRA",
  "fechaCambioEstado": "2026-09-17T10:30:00Z",
  "autoAdjudicado": true,
  "eeccId": 10,
  "mensaje": "Pase automático ejecutado: El Itemplan 26-00045124 ha sido derivado directamente a estado EN OBRA para la restitución del servicio."
}
```

### 2.2 Auto-Adjudicación Desatendida por SLA

```http
POST /api/v1/fija/oim/itemplans/{itemplan}/auto-adjudicar
Authorization: Bearer {JWT}
Content-Type: application/json

{
  "subproyectoId": 505,
  "eeccId": 12
}
```

#### Respuesta `200 OK`:
```json
{
  "itemplan": "26-00045125",
  "estado": "PRE-DISENO",
  "eeccId": 12,
  "diasSla": 3,
  "fechaLimiteSla": "2026-09-20T23:59:59Z",
  "fechaAdjudicacion": "2026-09-17T10:30:00Z"
}
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Bitácora de transiciones de estado del Itemplan O&M
CREATE TABLE itemplan_estados_historial (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL,
    estado_anterior VARCHAR(30) NOT NULL,
    estado_nuevo VARCHAR(30) NOT NULL,
    tipo_transicion VARCHAR(30) NOT NULL, -- 'DESATENDIDA_AUTO', 'MANUAL', 'APROBACION_COTIZACION'
    usuario VARCHAR(80) NOT NULL,
    comentario TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_historial_itemplan ON itemplan_estados_historial(itemplan, created_at DESC);

-- Parámetros de auto-adjudicación y SLA por subproyecto
CREATE TABLE subproyecto_sla_oim (
    subproyecto_id INT PRIMARY KEY,
    pase_automatico_obra BOOLEAN NOT NULL DEFAULT FALSE,
    requiere_cotizacion BOOLEAN NOT NULL DEFAULT FALSE,
    dias_sla_adjudicacion INT NOT NULL DEFAULT 3,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Registrador
    participant UI as Angular SPA
    participant GW as AWS API Gateway
    participant MS as ms-obras-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Confirma registro de avería urgente
    UI->>GW: POST /api/v1/fija/oim/itemplans
    GW->>MS: Forward request con Bearer Token
    MS->>DB: INSERT INTO itemplans (estado = 'PRE-DISENO')
    MS->>DB: SELECT pase_automatico_obra FROM subproyecto_sla_oim WHERE subproyecto_id = ?
    alt Pase Automático = TRUE (Restitución Urgente)
        DB-->>MS: TRUE
        MS->>DB: UPDATE itemplans SET estado = 'EN OBRA' WHERE itemplan = ?
        MS->>DB: INSERT INTO itemplan_estados_historial (tipo_transicion = 'DESATENDIDA_AUTO', ...)
        MS->>MSK: Publicar evento pe.com.telefonica.fija.oim.obra-iniciada-urgente (CloudEvents)
        DB-->>MS: Commit transaccional
        MS-->>UI: 201 Created { estado: "EN OBRA", autoPase: true }
        UI-->>Gestor: Mensaje MSG-FIJ-042 (Obra en estado EN OBRA)
    else Requiere Cotización = TRUE
        DB-->>MS: FALSE (Requiere Cotización)
        MS->>DB: UPDATE itemplans SET estado = 'PRE-REGISTRO'
        DB-->>MS: Commit
        MS-->>UI: 201 Created { estado: "PRE-REGISTRO" }
        UI-->>Gestor: Obra en espera de aprobación de presupuesto
    end
```
