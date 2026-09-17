---
id: HU-FIJ-015
title: "Especificación Técnica: Registro de Itemplan Sin Restricción de Zona y Asignación Flexible"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-036
  - RN-FIJ-037
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-015 — Especificación Técnica: Registro Sin Restricción de Zona y Asignación Flexible

> **Microservicio:** `ms-obras-fija`  
> **Bounded Context:** `gestion_obras`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / RxJS / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / AWS SDK S3 |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/eecc/catalogo-flex
Authorization: Bearer {JWT}
→ 200 OK: List<EmpresaColaboradoraComboDTO>
  [
    { "id": 1, "nombre": "COBRA", "habilitada": true },
    { "id": 2, "nombre": "COMFICA", "habilitada": true },
    { "id": 3, "nombre": "DOMINION", "habilitada": true },
    { "id": 11, "nombre": "RESTRINGIDA", "habilitada": false }
  ]
```

```http
POST /api/v1/fija/itemplans
Authorization: Bearer {JWT}
Content-Type: multipart/form-data

Partes del Request:
- data: application/json (ItemplanRegistroRequestDTO)
  {
    "subproyectoId": 42,
    "centralId": 105,
    "eeccId": 3, // Asignación reasignada libremente
    "eeccSugeridaId": 1, // Contrata natural
    "asignacionSinZona": true,
    "indicador": "5655",
    "nombrePlan": "5655 - LINCE",
    "latitud": -12.086400,
    "longitud": -77.032500,
    "fechaInicio": "2026-10-01",
    "fase": 2026
  }
- file: binary (max 40 MB)

Response:
→ 201 Created: ItemplanCreadoResponseDTO
```

---

## 3. Modelo de Auditoría Zonal (PostgreSQL Aurora)

```sql
ALTER TABLE itemplans_fija
    ADD COLUMN IF NOT EXISTS asignacion_sin_zona BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS eecc_natural_id INT;

CREATE TABLE itemplan_log_zonas_fija (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL REFERENCES itemplans_fija(itemplan),
    central_id INT NOT NULL,
    eecc_natural_id INT NOT NULL,
    eecc_asignada_id INT NOT NULL,
    motivo VARCHAR(255),
    usuario VARCHAR(80) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_itemplan_log_zonas ON itemplan_log_zonas_fija(itemplan);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-obras-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Ubica pin en mapa -> detecta Central y sugiere EECC natural
    Gestor->>UI: Despliega selector y reasigna EECC a otra contrata
    UI-->>Gestor: Emite alerta informativa MSG-FIJ-037A
    Gestor->>UI: Completa sustento y confirma "Guardar e Iniciar Obra"
    UI->>GW: POST /api/v1/fija/itemplans (con asignacionSinZona = true)
    GW->>MS: Validar token JWT RBAC
    MS->>DB: INSERT INTO itemplans_fija (asignacion_sin_zona = true)
    MS->>DB: INSERT INTO itemplan_log_zonas_fija (traza de reasignación)
    MS->>MSK: Publicar evento pe.com.telefonica.fija.obra.asignacion-flexible
    DB-->>MS: Commit
    MS-->>UI: 201 Created { itemplan, estadoInicial }
    UI-->>Gestor: Confirmación en pantalla con código emitido
```
