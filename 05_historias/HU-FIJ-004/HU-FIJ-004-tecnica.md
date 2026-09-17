---
id: HU-FIJ-004
title: "Especificación Técnica: Motor de Banderas de Automatización Operativa y Reglas de Negocio"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-013
  - RN-FIJ-014
  - RN-FIJ-015
  - RN-FIJ-026
  - RN-FIJ-029
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-004 — Especificación Técnica: Motor de Banderas de Automatización Operativa

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / Material Slide-Toggle / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Camunda BPM (RPA) |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
PATCH /api/v1/fija/subproyectos/{id}/banderas-automatizacion
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "aprobacionVrAutomatica": true,
  "adjudicacionAutomatica": true,
  "paquetizado": false,
  "esOpex": true,
  "robotOc": true,
  "validacionSirope": false
}

Response:
→ 200 OK: SubproyectoBanderasResponseDTO
  {
    "id": 42,
    "aprobacionVrAutomatica": true,
    "adjudicacionAutomatica": true,
    "paquetizado": false,
    "esOpex": true,
    "robotOc": true,
    "validacionSirope": false,
    "updatedAt": "2026-09-17T14:40:00Z"
  }
→ 400 Bad Request: Error en payload de banderas
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
ALTER TABLE subproyectos_fija
    ADD COLUMN IF NOT EXISTS aprobacion_vr_automatica BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS adjudicacion_automatica BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS es_opex BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS robot_oc BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS validacion_sirope BOOLEAN DEFAULT TRUE;

CREATE INDEX idx_subproy_fija_flags 
    ON subproyectos_fija(es_opex, robot_oc, validacion_sirope);
```

---

## 4. Eventos Asíncronos (Apache MSK)

**Topic:** `pe.com.telefonica.fija.subproyecto.banderas-actualizadas.v1`  
**Payload (CloudEvents 1.0 JSON):**

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.fija.subproyecto.banderas-actualizadas",
  "source": "/ms-subproyectos-fija",
  "id": "e8a9b7c2-4f3a-4a88-9123-abcdef789012",
  "time": "2026-09-17T14:40:00Z",
  "datacontenttype": "application/json",
  "data": {
    "subproyectoId": 42,
    "aprobacionVrAutomatica": true,
    "adjudicacionAutomatica": true,
    "esOpex": true,
    "robotOc": true,
    "validacionSirope": false,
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
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Modifica switches de banderas y pulsa Guardar
    UI->>GW: PATCH /api/v1/fija/subproyectos/42/banderas-automatizacion
    GW->>MS: Validar token JWT RBAC
    MS->>DB: UPDATE subproyectos_fija SET flags... WHERE id = 42
    MS->>DB: INSERT INTO subproyectos_fija_auditoria (delta banderas)
    MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.banderas-actualizadas
    DB-->>MS: Commit exitoso
    MS-->>UI: 200 OK SubproyectoBanderasResponseDTO
    UI-->>Gestor: Muestra MSG-FIJ-026 y confirma guardado
```
