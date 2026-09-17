---
id: HU-FIJ-005
title: "Especificación Técnica: Control de Capacidad y Cupos de Obra por Fase Anual"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-005 — Especificación Técnica: Control de Capacidad y Cupos de Obra por Fase Anual

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Material Table / Inline Editing / RxJS |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Redis (Caché Cupos) |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/subproyectos/{id}/cupos-fase
Authorization: Bearer {JWT}
→ 200 OK: List<SubproyectoFaseCupoDTO>
  [
    { "fase": 2024, "cantidadPlanificada": 150, "cantidadRegistrada": 148, "cerrada": true },
    { "fase": 2025, "cantidadPlanificada": 200, "cantidadRegistrada": 195, "cerrada": true },
    { "fase": 2026, "cantidadPlanificada": 250, "cantidadRegistrada": 42, "cerrada": false }
  ]
```

```http
PUT /api/v1/fija/subproyectos/{id}/cupos-fase/{fase}
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "cantidadPlanificada": 300
}

Response:
→ 200 OK: SubproyectoFaseCupoDTO
→ 400 Bad Request: MSG-FIJ-ERR-006 ("Cantidad planificada inferior a registradas")
→ 423 Locked: "Fase cerrada histórica no modificable"
```

```http
GET /api/v1/fija/subproyectos/{id}/cupos-fase/{fase}/disponibilidad
Authorization: Bearer {JWT}
→ 200 OK: { "disponible": true, "cupoRestante": 208, "fase": 2026 }
→ 409 Conflict: MSG-FIJ-023 ("Cupo excedido")
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE subproyecto_fases_fija (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_fija(id),
    fase INT NOT NULL CHECK (fase >= 2000 AND fase <= 2100),
    cantidad_planificada INT NOT NULL CHECK (cantidad_planificada >= 0),
    cantidad_registrada INT NOT NULL DEFAULT 0 CHECK (cantidad_registrada >= 0),
    cerrada BOOLEAN DEFAULT FALSE,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(80),
    CONSTRAINT uq_subproy_fase UNIQUE (subproyecto_id, fase)
);

CREATE INDEX idx_subproy_fases_lookup ON subproyecto_fases_fija(subproyecto_id, fase);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Planificación
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Modifica cupo 2026 a 300 y pulsa Guardar
    UI->>GW: PUT /api/v1/fija/subproyectos/42/cupos-fase/2026
    GW->>MS: Validar JWT Bearer RBAC
    MS->>DB: SELECT * FROM subproyecto_fases_fija WHERE subproyecto_id = 42 AND fase = 2026
    alt 300 < cantidad_registrada
        MS-->>UI: 400 Bad Request (MSG-FIJ-ERR-006)
    else Cupo válido
        MS->>DB: UPDATE subproyecto_fases_fija SET cantidad_planificada = 300
        MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.cupo-fase-actualizado
        DB-->>MS: Commit
        MS-->>UI: 200 OK SubproyectoFaseCupoDTO
        UI-->>Gestor: Mensaje de confirmación y grilla actualizada
    end
```
