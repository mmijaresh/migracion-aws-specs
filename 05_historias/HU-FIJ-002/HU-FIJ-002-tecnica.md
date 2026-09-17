---
id: HU-FIJ-002
title: "Especificación Técnica: Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-021
  - RN-FIJ-022
  - RN-FIJ-025
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-002 — Especificación Técnica: Ciclo de Vida y Auditoría Delta de Subproyectos Fija

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / RxJS / Angular Material Modal / Tailwind CSS |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Hibernate Envers |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
PATCH /api/v1/fija/subproyectos/{id}/inactivar
Authorization: Bearer {JWT}
Content-Type: application/json

Response:
→ 200 OK: SubproyectoCicloVidaResponseDTO
  {
    "id": 42,
    "nombre": "FTTH LIMA SUR",
    "estado": "INACTIVO",
    "updatedAt": "2026-09-17T14:30:00Z",
    "updatedBy": "aguerrero"
  }
→ 400 Bad Request: MSG-FIJ-022
→ 404 Not Found: MSG-FIJ-ERR-404
```

```http
PATCH /api/v1/fija/subproyectos/{id}/reactivar
Authorization: Bearer {JWT}
Content-Type: application/json

Response:
→ 200 OK: SubproyectoCicloVidaResponseDTO
  {
    "id": 42,
    "nombre": "FTTH LIMA SUR",
    "estado": "ACTIVO",
    "updatedAt": "2026-09-17T14:35:00Z",
    "updatedBy": "aguerrero"
  }
```

```http
GET /api/v1/fija/subproyectos/{id}/auditoria?page=0&size=20
Authorization: Bearer {JWT}

Response:
→ 200 OK: Page<SubproyectoAuditoriaDTO>
  {
    "content": [
      {
        "id": 1052,
        "subproyectoId": 42,
        "fecha": "2026-09-17T14:30:00Z",
        "usuario": "aguerrero",
        "accion": "INACTIVACION",
        "campoModificado": "estado",
        "valorAnterior": "ACTIVO",
        "valorNuevo": "INACTIVO"
      }
    ],
    "totalElements": 1,
    "totalPages": 1
  }
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
-- Bitácora inmutable de cambios delta
CREATE TABLE subproyectos_fija_auditoria (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_fija(id),
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_modificacion VARCHAR(80) NOT NULL,
    accion VARCHAR(30) NOT NULL CHECK (accion IN ('CREACION','MODIFICACION','INACTIVACION','REACTIVACION')),
    campo_modificado VARCHAR(100) NOT NULL,
    valor_anterior TEXT,
    valor_nuevo TEXT,
    ip_origen VARCHAR(45)
);

CREATE INDEX idx_subproy_audit_fk ON subproyectos_fija_auditoria(subproyecto_id, fecha_modificacion DESC);
```

---

## 4. Eventos Asíncronos (Apache MSK)

**Topic:** `pe.com.telefonica.fija.subproyecto.ciclo-vida.v1`  
**Payload (CloudEvents 1.0 JSON):**

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.fija.subproyecto.inactivado",
  "source": "/ms-subproyectos-fija",
  "id": "c7a8b9e1-2f3a-4a88-8123-abcdef123456",
  "time": "2026-09-17T14:30:00Z",
  "datacontenttype": "application/json",
  "data": {
    "subproyectoId": 42,
    "nombre": "FTTH LIMA SUR",
    "estadoAnterior": "ACTIVO",
    "nuevoEstado": "INACTIVO",
    "usuario": "aguerrero"
  }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as API Gateway (Ocelot/Kong)
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Clic en "Inactivar" y confirma MSG-CNF-022
    UI->>GW: PATCH /api/v1/fija/subproyectos/42/inactivar
    GW->>MS: Validar token JWT y rol RBAC (RN-GLO-002)
    MS->>DB: SELECT * FROM subproyectos_fija WHERE id = 42 FOR UPDATE
    DB-->>MS: Estado actual = ACTIVO
    MS->>DB: UPDATE subproyectos_fija SET estado = 'INACTIVO', updated_at = NOW()
    MS->>DB: INSERT INTO subproyectos_fija_auditoria (delta estado ACTIVO->INACTIVO)
    MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.inactivado
    DB-->>MS: Commit transaccional
    MS-->>UI: 200 OK SubproyectoCicloVidaResponseDTO
    UI-->>Gestor: Muestra MSG-SUC-022 y actualiza estado visual en grilla
```
