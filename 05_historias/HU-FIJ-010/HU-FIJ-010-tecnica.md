---
id: HU-FIJ-010
title: "Especificación Técnica: Gobernanza, Edición Inline y Padrón de Firmantes EECC por Ámbitos"
domain: fija
bounded_context: padron_firmantes_eecc
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
  - RN-FIJ-033
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-010 — Especificación Técnica: Padrón de Firmantes EECC por Ámbitos

> **Microservicio:** `ms-subproyectos-fija` (Módulo Firmantes EECC)  
> **Bounded Context:** `padron_firmantes_eecc`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / DataTables / Inline Cell Editing / Reactive Forms / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Hibernate Validator |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/firmantes-eecc?page=0&size=15&search={term}
Authorization: Bearer {JWT}
→ 200 OK: Page<FirmanteEeccResumenDTO>
  {
    "content": [
      {
        "id": 105,
        "usuarioId": 501,
        "responsable": "Carlos Mendoza",
        "usuario": "cmendoza",
        "eeccId": 1,
        "eeccNombre": "COBRA",
        "tipoPlanta": "PLANTA_EXTERNA",
        "despliegue": true,
        "operaciones": true,
        "calidadRed": false,
        "estado": "ACTIVO"
      }
    ],
    "totalElements": 48,
    "totalPages": 4
  }
```

```http
PUT /api/v1/fija/firmantes-eecc/{id}
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "eeccId": 1,
  "tipoPlanta": "PLANTA_EXTERNA",
  "despliegue": true,
  "operaciones": true,
  "calidadRed": false,
  "estado": "ACTIVO"
}

Response:
→ 200 OK: FirmanteEeccResumenDTO
→ 400 Bad Request: MSG-FIJ-ERR-010 ("Firmante ACTIVO debe tener al menos un ámbito seleccionado")
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE firmantes_eecc_fija (
    id BIGSERIAL PRIMARY KEY,
    usuario_id BIGINT NOT NULL,
    eecc_id INT NOT NULL,
    tipo_planta VARCHAR(30) NOT NULL CHECK (tipo_planta IN ('PLANTA_EXTERNA','PLANTA_INTERNA','AMBOS')),
    despliegue BOOLEAN DEFAULT FALSE,
    operaciones BOOLEAN DEFAULT FALSE,
    calidad_red BOOLEAN DEFAULT FALSE,
    estado VARCHAR(20) DEFAULT 'ACTIVO' CHECK (estado IN ('ACTIVO','INACTIVO')),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(80),
    CONSTRAINT uq_firmante_eecc UNIQUE (usuario_id, eecc_id, tipo_planta),
    CONSTRAINT chk_firmante_activo_ambito CHECK (
        estado = 'INACTIVO' OR (despliegue = TRUE OR operaciones = TRUE OR calidad_red = TRUE)
    )
);

CREATE INDEX idx_firmantes_eecc_search ON firmantes_eecc_fija(eecc_id, tipo_planta, estado);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador de Red Fija
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Admin->>UI: Modifica controles inline en fila y pulsa Guardar
    UI->>GW: PUT /api/v1/fija/firmantes-eecc/105
    GW->>MS: Validar token JWT RBAC
    MS->>MS: Validar regla RN-FIJ-033 (al menos 1 ámbito si ACTIVO)
    alt Validación falla
        MS-->>UI: 400 Bad Request (MSG-FIJ-ERR-010)
    else Validación exitosa
        MS->>DB: UPDATE firmantes_eecc_fija SET eecc_id=?, tipo_planta=?, despliegue=?, ... WHERE id = 105
        MS->>MSK: Publicar evento pe.com.telefonica.fija.firmante-eecc.actualizado
        DB-->>MS: Commit
        MS-->>UI: 200 OK FirmanteEeccResumenDTO
        UI-->>Admin: Muestra MSG-FIJ-033 y bloquea fila en modo lectura
    end
```
