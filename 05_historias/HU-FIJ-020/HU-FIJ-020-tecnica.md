---
id: HU-FIJ-020
title: "Especificación Técnica: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-043
  - RN-FIJ-044
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-020 — Especificación Técnica: Umbral Financiero y Quiebres SAP

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / Toast Notifications / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Java 21 LTS / Spring WebClient / Resilience4j |
| **Conector ERP** | SAP JCo 3.1+ / Adaptador REST a SAP Gateway BAPI PO |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Serverless v2 Multi-AZ) |
| **Streaming** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Registro de Quiebre Presupuestal SAP

```http
POST /api/v1/fija/oim/itemplans/{itemplan}/quiebre-sap
Authorization: Bearer {JWT}
Content-Type: application/json

{
  "codigoPep": "P-PE-26-OIM-00142",
  "idMotivoQuiebre": 85,
  "montoSolicitado": 1200.00,
  "saldoDisponibleSap": 0.00,
  "codigoRespuestaSap": "SAP_ERR_INSUFFICIENT_FUNDS"
}
```

#### Respuesta `200 OK`:
```json
{
  "itemplan": "26-00045124",
  "estadoQuiebre": "QUIEBRE_PRESUPUESTAL",
  "idMotivoQuiebre": 85,
  "descripcionMotivo": "Falta de Saldo en Bolsa Presupuestal PEP SAP",
  "bloqueaTrabajosCampo": false,
  "fechaRegistro": "2026-09-17T10:45:00Z"
}
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Bitácora de quiebres presupuestales SAP
CREATE TABLE itemplan_quiebres_sap (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL,
    codigo_pep VARCHAR(40) NOT NULL,
    id_motivo_quiebre INT NOT NULL DEFAULT 85,
    descripcion_motivo VARCHAR(200) NOT NULL,
    monto_solicitado NUMERIC(14,2) NOT NULL,
    saldo_sap NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    estado_destrabe VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE', -- 'PENDIENTE', 'DESTRABADO'
    usuario_destrabe VARCHAR(80),
    fecha_destrabe TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_quiebres_itemplan ON itemplan_quiebres_sap(itemplan, estado_destrabe);

-- Auditoría de régimen territorial y omisión de OC
CREATE TABLE itemplan_auditoria_financiera (
    itemplan VARCHAR(15) PRIMARY KEY,
    monto_mano_obra NUMERIC(14,2) NOT NULL,
    umbral_superado BOOLEAN NOT NULL,
    solicitud_oc_enviada BOOLEAN NOT NULL,
    regimen_territorial VARCHAR(30) NOT NULL, -- 'ZONAL_ESTRICTO', 'ASIGNACION_LIBRE'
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
    participant SAP as SAP Gateway ERP
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Confirma creación de obra O&M
    UI->>GW: POST /api/v1/fija/oim/itemplans
    GW->>MS: Forward request
    MS->>DB: INSERT INTO itemplans (...)
    alt Monto Mano de Obra <= 30.00 (RN-FIJ-043)
        MS->>DB: INSERT INTO itemplan_auditoria_financiera (solicitud_oc_enviada = FALSE)
        MS-->>UI: 201 Created (Omite SAP, emite MSG-FIJ-043)
    else Monto Mano de Obra > 30.00
        MS->>SAP: POST /sap/opu/odata/verificar-disponibilidad-pep
        alt Saldo Disponible en SAP
            SAP-->>MS: 200 OK (Saldo suficiente)
            MS->>SAP: POST /sap/opu/odata/crear-solicitud-oc
            SAP-->>MS: 201 Created (PO emitidas)
            MS->>DB: INSERT INTO itemplan_auditoria_financiera (solicitud_oc_enviada = TRUE)
            MS-->>UI: 201 Created (Obra con OC activa)
        else Saldo Insuficiente en SAP (RN-FIJ-044)
            SAP-->>MS: 400 Bad Request (Falta saldo bolsa PEP)
            MS->>DB: INSERT INTO itemplan_quiebres_sap (id_motivo_quiebre = 85, ...)
            MS->>MSK: Publicar pe.com.telefonica.fija.oim.quiebre-presupuestal-sap
            DB-->>MS: Commit transaccional (Sin Rollback de la obra)
            MS-->>UI: 201 Created (Obra creada con marca Quiebre Presupuestal Motivo 85)
            UI-->>Gestor: Alerta informativa MSG-FIJ-044
        end
    end
```
