---
id: HU-FIJ-008
title: "Especificación Técnica: Inspección y Trazabilidad de Subproyectos y Capacidad por Fase"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-008 — Especificación Técnica: Inspección de Subproyectos y Capacidad por Fase

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_proyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Angular Material Dialog / RxJS |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/proyectos/{id}/subproyectos-fases
Authorization: Bearer {JWT}

Response:
→ 200 OK: List<SubproyectoFaseDetalleDTO>
  [
    {
      "subproyectoId": 42,
      "nombreSubproyecto": "FTTH LIMA SUR",
      "fase": 2026,
      "cantidadPlanificada": 100,
      "cantidadRegistrada": 100,
      "saturado": true
    },
    {
      "subproyectoId": 43,
      "nombreSubproyecto": "FTTH LIMA NORTE",
      "fase": 2026,
      "cantidadPlanificada": 150,
      "cantidadRegistrada": 42,
      "saturado": false
    }
  ]
→ 404 Not Found: Proyecto no encontrado
```

---

## 3. Modelo de Consulta SQL (PostgreSQL Aurora)

```sql
SELECT 
    s.id AS subproyecto_id,
    s.nombre AS nombre_subproyecto,
    sf.fase,
    sf.cantidad_planificada,
    sf.cantidad_registrada,
    (sf.cantidad_registrada >= sf.cantidad_planificada) AS saturado
FROM subproyectos_fija s
JOIN subproyecto_fases_fija sf ON s.id = sf.subproyecto_id
WHERE s.proyecto_id = :proyectoId
ORDER BY s.nombre ASC, sf.fase DESC;
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Planificador Fija
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora

    Gestor->>UI: Clic en "Ver Subproyectos" en fila de proyecto
    UI->>GW: GET /api/v1/fija/proyectos/10/subproyectos-fases
    GW->>MS: Validar token JWT Bearer
    MS->>DB: Ejecutar consulta join subproyectos + fases
    DB-->>MS: Lista de tuplas (subproyecto, fase, cupos)
    MS-->>UI: 200 OK List<SubproyectoFaseDetalleDTO>
    UI-->>Gestor: Abre modal con desglose y resalta cupos saturados
```
