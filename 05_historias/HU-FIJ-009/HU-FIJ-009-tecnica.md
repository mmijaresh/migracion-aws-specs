---
id: HU-FIJ-009
title: "Especificación Técnica: Matriz y Parametrización de Actividades Operativas por Subproyecto"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-028
  - RN-FIJ-032
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-009 — Especificación Técnica: Matriz de Actividades por Subproyecto

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_proyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / DataTables / Angular Material Dialog / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/subproyectos/{id}/actividades?page=0&size=15
Authorization: Bearer {JWT}
→ 200 OK: Page<SubproyectoActividadDTO>
  {
    "content": [
      {
        "id": 1,
        "subproyectoId": 42,
        "subproyectoNombre": "ADECUACIONES MIGRACION URA SALAVERRY",
        "actividadId": 2,
        "actividadDescripcion": "Desmontaje de Rack Newton"
      }
    ],
    "totalElements": 6,
    "totalPages": 1
  }
```

```http
POST /api/v1/fija/subproyectos/{id}/actividades
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "actividadId": 2
}

Response:
→ 201 Created: SubproyectoActividadDTO
→ 409 Conflict: MSG-FIJ-ERR-009 ("La actividad técnica seleccionada ya se encuentra asociada")
```

```http
DELETE /api/v1/fija/subproyectos/{subproyectoId}/actividades/{actividadId}
Authorization: Bearer {JWT}
→ 204 No Content
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE actividades_tecnicas_fija (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    descripcion VARCHAR(200) NOT NULL,
    codigo_baremo VARCHAR(50),
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

CREATE TABLE subproyecto_actividades_fija (
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_fija(id) ON DELETE CASCADE,
    actividad_id INT NOT NULL REFERENCES actividades_tecnicas_fija(id) ON DELETE RESTRICT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(80),
    PRIMARY KEY (subproyecto_id, actividad_id)
);

CREATE INDEX idx_subproy_act_lookup ON subproyecto_actividades_fija(subproyecto_id);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Ingeniería
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Selecciona actividad y pulsa Guardar
    UI->>GW: POST /api/v1/fija/subproyectos/42/actividades
    GW->>MS: Validar token JWT RBAC
    MS->>DB: SELECT COUNT(*) FROM subproyecto_actividades_fija WHERE subproyecto_id = 42 AND actividad_id = 2
    alt Actividad ya asociada
        DB-->>MS: Conteo > 0
        MS-->>UI: 409 Conflict (MSG-FIJ-ERR-009)
    else Registro nuevo
        MS->>DB: INSERT INTO subproyecto_actividades_fija (subproyecto_id, actividad_id)
        MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.actividad-asociada
        DB-->>MS: Commit
        MS-->>UI: 201 Created SubproyectoActividadDTO
        UI-->>Gestor: Muestra MSG-FIJ-032 y actualiza grilla
    end
```
