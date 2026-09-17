---
id: HU-FIJ-021
title: "Especificación Técnica: Registro de Itemplan O&M Sin Restricción de Zona"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-039
  - RN-FIJ-040
  - RN-FIJ-045
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-021 — Especificación Técnica: Registro O&M Sin Restricción de Zona

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / Standalone Forms / RxJS / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Java 21 LTS / Spring Security |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Serverless v2 Multi-AZ) |
| **Event Streaming** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |
| **Monitoreo & Logs** | Amazon CloudWatch / AWS X-Ray Tracing |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Catálogo Nacional de Contratistas No Zonal O&M

```http
GET /api/v1/fija/oim/eecc/catalogo-no-zonal
Authorization: Bearer {JWT}
```

#### Respuesta `200 OK`:
```json
[
  { "id": 10, "nombre": "COBRA PERU S.A.", "activo": true, "habilitada": true },
  { "id": 12, "nombre": "LITEYCA DEL PERU", "activo": true, "habilitada": true },
  { "id": 15, "nombre": "CAM PERU S.R.L.", "activo": true, "habilitada": true },
  { "id": 11, "nombre": "CONTRATA RESTRINGIDA", "activo": false, "habilitada": false }
]
```

### 2.2 Delimitación Geográfica de Territorios O&M

```http
GET /api/v1/fija/oim/territorios/delimitacion
Authorization: Bearer {JWT}
```

#### Respuesta `200 OK`:
```json
[
  { "territorioId": 1, "nombre": "TERRITORIO 1 - LIMA METROPOLITANA", "zonales": ["LIMA_NORTE", "LIMA_CENTRO"] },
  { "territorioId": 2, "nombre": "TERRITORIO 2 - LIMA SUR Y BALNEARIOS", "zonales": ["LIMA_SUR"] },
  { "territorioId": 3, "nombre": "TERRITORIO 3 - PROVINCIAS STC", "zonales": ["NORTE", "SUR", "CENTRO", "ORIENTE"] }
]
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Extensión de auditoría territorial para O&M
ALTER TABLE itemplans_fija
    ADD COLUMN IF NOT EXISTS asignacion_libre_oim BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS eecc_territorial_sugerida_id INT;

-- Registro de trazabilidad geográfica de asignación No Zonal O&M
CREATE TABLE itemplan_log_territorial_oim (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL,
    territorio_id INT NOT NULL,
    eecc_territorial_id INT NOT NULL,
    eecc_asignada_id INT NOT NULL,
    modalidad VARCHAR(30) NOT NULL DEFAULT 'NO_ZONAL',
    justificacion VARCHAR(255),
    usuario VARCHAR(80) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_itemplan_log_territorial ON itemplan_log_territorial_oim(itemplan);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor O&M (Permiso 405)
    participant UI as Angular SPA
    participant GW as AWS API Gateway
    participant MS as ms-obras-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Clic en "Registro O&M - Sin Restricción de Zona"
    UI->>GW: GET /api/v1/fija/oim/eecc/catalogo-no-zonal
    GW->>MS: Forward request con Bearer Token
    MS->>DB: SELECT * FROM contratas WHERE activo = TRUE AND id != 11
    DB-->>MS: Lista nacional de empresas colaboradoras
    MS-->>GW: 200 OK List<ContratistaDTO>
    GW-->>UI: 200 OK
    UI-->>Gestor: Despliega catálogo nacional libre en el combo

    Gestor->>UI: Selecciona contrata nacional y confirma creación
    UI->>GW: POST /api/v1/fija/oim/itemplans (con asignacionLibreOim = true)
    GW->>MS: Validar reglas de O&M (PEX/STC, tipificación, umbrales)
    MS->>DB: INSERT INTO itemplans_fija (asignacion_libre_oim = TRUE, ...)
    MS->>DB: INSERT INTO itemplan_log_territorial_oim (...)
    MS->>MSK: Publicar evento pe.com.telefonica.fija.oim.alta-no-zonal
    DB-->>MS: Commit transaccional
    MS-->>UI: 201 Created { itemplan, estado }
    UI-->>Gestor: Mensaje MSG-FIJ-045A con confirmación de alta No Zonal
```
