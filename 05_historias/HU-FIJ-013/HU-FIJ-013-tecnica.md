---
id: HU-FIJ-013
title: "Especificación Técnica: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-036
  - RN-FIJ-037
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-013 — Especificación Técnica: Cascada Reactiva Territorial y Gobernanza EECC

> **Microservicio:** `ms-obras-fija`  
> **Bounded Context:** `gestion_obras`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / RxJS Debounce & SwitchMap |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/ubicaciones/centrales/{idCentral}/zonal
Authorization: Bearer {JWT}

Response:
→ 200 OK: CentralTerritorioDTO
  {
    "idCentral": 105,
    "nombreCentral": "LINCE",
    "idZonal": 1,
    "nombreZonal": "LIMA",
    "idJefatura": 1,
    "nombreJefatura": "LIMA"
  }
```

```http
GET /api/v1/fija/eecc/disponibles?idCentral=105&idSubproyecto=42
Authorization: Bearer {JWT}

Response:
→ 200 OK: List<EmpresaColaboradoraComboDTO>
  [
    { "id": 1, "nombre": "COBRA", "titular": true, "habilitada": true },
    { "id": 2, "nombre": "COMFICA", "titular": false, "habilitada": true },
    { "id": 11, "nombre": "RESTRINGIDA", "titular": false, "habilitada": false }
  ]
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE zonales_fija (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL UNIQUE,
    id_jefatura INT NOT NULL CHECK (id_jefatura IN (1, 2)), -- 1: Lima, 2: Provincia
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

ALTER TABLE centrales_fija
    ADD COLUMN IF NOT EXISTS id_zonal INT REFERENCES zonales_fija(id);

CREATE TABLE central_eecc_fija (
    central_id INT NOT NULL REFERENCES centrales_fija(id),
    eecc_id INT NOT NULL,
    es_titular BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (central_id, eecc_id)
);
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

    Gestor->>UI: Selecciona Central "LINCE"
    UI->>GW: GET /api/v1/fija/ubicaciones/centrales/105/zonal
    GW->>MS: Validar token JWT RBAC
    MS->>DB: Consulta Zonal y Jefatura por Central ID
    DB-->>MS: Zonal = LIMA, Jefatura = 1
    MS-->>UI: 200 OK CentralTerritorioDTO
    UI->>GW: GET /api/v1/fija/eecc/disponibles?idCentral=105&idSubproyecto=42
    MS->>DB: Consulta EECC asociadas y evalúa flag zona (RN-FIJ-037)
    DB-->>MS: Lista de EECC (ID 11 deshabilitada)
    MS-->>UI: 200 OK List EECC
    UI-->>Gestor: Pre-selecciona EECC titular y fija Zonal en solo lectura
```
