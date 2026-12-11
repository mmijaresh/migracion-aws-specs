---
id: HU-FIJ-006
title: "Especificación Técnica: Gobernanza del Circuito de Firmas Digitales"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-006 — Especificación Técnica: Gobernanza del Circuito de Firmas Digitales

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Angular Material Multi-select & Chips / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Bouncy Castle (Certificados) |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/subproyectos/{id}/circuito-firmas
Authorization: Bearer {JWT}
→ 200 OK: SubproyectoCircuitoFirmasDTO
  {
    "subproyectoId": 42,
    "permiteFirmaEecc": true,
    "niveles": [
      { "nivel": 1, "rol": "JEFE_EECC", "obligatorio": true },
      { "nivel": 2, "rol": "SUPERVISOR", "usuariosIds": [101, 102] },
      { "nivel": 3, "rol": "JEFE_TDP", "usuariosIds": [201] },
      { "nivel": 4, "rol": "GERENTE", "usuariosIds": [301] }
    ]
  }
```

```http
PUT /api/v1/fija/subproyectos/{id}/circuito-firmas
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "permiteFirmaEecc": false,
  "firmantes": [
    { "rol": "SUPERVISOR", "usuariosIds": [101, 102] },
    { "rol": "JEFE_TDP", "usuariosIds": [201] },
    { "rol": "GERENTE", "usuariosIds": [301] }
  ]
}

Response:
→ 200 OK: SubproyectoCircuitoFirmasDTO
→ 400 Bad Request: MSG-FIJ-ERR-007 ("Debe asignar al menos un usuario por nivel obligatorio")
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
ALTER TABLE subproyectos_fija
    ADD COLUMN IF NOT EXISTS permite_firma_eecc BOOLEAN DEFAULT TRUE;

CREATE TABLE subproyecto_firmantes_fija (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_fija(id),
    nivel INT NOT NULL CHECK (nivel BETWEEN 1 AND 4),
    rol VARCHAR(50) NOT NULL CHECK (rol IN ('JEFE_EECC','SUPERVISOR','JEFE_TDP','GERENTE')),
    usuario_id BIGINT NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_subproy_firmante UNIQUE (subproyecto_id, nivel, usuario_id)
);

CREATE INDEX idx_subproy_firmantes ON subproyecto_firmantes_fija(subproyecto_id, nivel);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Configura firmantes y pulsa Guardar
    UI->>GW: PUT /api/v1/fija/subproyectos/42/circuito-firmas
    GW->>MS: Validar token JWT RBAC
    MS->>MS: Validar que existan firmantes en Supervisor, Jefe y Gerente
    alt Validación falla
        MS-->>UI: 400 Bad Request (MSG-FIJ-ERR-007)
    else Validación exitosa
        MS->>DB: UPDATE subproyectos_fija SET permite_firma_eecc = ...
        MS->>DB: Reemplazar registros en subproyecto_firmantes_fija
        MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.firmas-configuradas
        DB-->>MS: Commit
        MS-->>UI: 200 OK SubproyectoCircuitoFirmasDTO
        UI-->>Gestor: Mensaje de confirmación en pantalla
    end
```
