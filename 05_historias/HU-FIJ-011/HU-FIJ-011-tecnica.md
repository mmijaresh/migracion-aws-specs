---
id: HU-FIJ-011
title: "Especificación Técnica: Interfaz de Captura, Modo Mantenimiento y Cupos Preventivos"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-011 — Especificación Técnica: Interfaz de Captura y Cupos Preventivos

> **Microservicio:** `ms-obras-fija`  
> **Bounded Context:** `gestion_obras`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / HTTP Interceptors / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Redis (Mantenimiento) |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/modulo/estado-mantenimiento
Authorization: Bearer {JWT}
→ 200 OK: { "enMantenimiento": false, "mensaje": null }
```

```http
GET /api/v1/fija/proyectos/elegibles
Authorization: Bearer {JWT}
→ 200 OK: List<ProyectoComboDTO>
  [ { "id": 1, "nombre": "HFC", "conRuta": false, "esHfc": true } ]
```

```http
GET /api/v1/fija/subproyectos/por-proyecto/{proyectoId}
Authorization: Bearer {JWT}
→ 200 OK: List<SubproyectoComboDTO>
  [ { "id": 42, "nombre": "FTTH LIMA SUR", "slaDias": 60, "factorMedicion": "CTO" } ]
```

```http
GET /api/v1/fija/subproyectos/{id}/cupo?fase=2026
Authorization: Bearer {JWT}
→ 200 OK: { "fase": 2026, "cantPlanificada": 100, "cantRegistrada": 45, "disponible": true }
→ 200 OK: { "fase": 2026, "cantPlanificada": 100, "cantRegistrada": 100, "disponible": false }
```

---

## 3. Modelo de Cache y Configuración

```sql
-- Bandera de mantenimiento en PostgreSQL o Redis
CREATE TABLE configuracion_modulos_fija (
    modulo VARCHAR(50) PRIMARY KEY,
    en_mantenimiento BOOLEAN DEFAULT FALSE,
    mensaje_bloqueo TEXT,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(80)
);

INSERT INTO configuracion_modulos_fija (modulo, en_mantenimiento, mensaje_bloqueo)
VALUES ('REGISTRO_OBRAS', FALSE, 'El modulo de registro de obras se encuentra temporalmente en mantenimiento.')
ON CONFLICT (modulo) DO NOTHING;
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS_OBRAS as ms-obras-fija
    participant MS_SUB as ms-subproyectos-fija
    participant REDIS as Redis Cache

    Gestor->>UI: Navega a Registro de Obra
    UI->>GW: GET /api/v1/fija/modulo/estado-mantenimiento
    GW->>MS_OBRAS: Consulta estado
    MS_OBRAS->>REDIS: GET fija:mantenimiento:registro_obras
    REDIS-->>MS_OBRAS: false
    MS_OBRAS-->>UI: 200 OK { enMantenimiento: false }
    UI->>GW: GET /api/v1/fija/proyectos/elegibles
    GW-->>UI: 200 OK List Proyectos
    Gestor->>UI: Selecciona Proyecto y Subproyecto
    UI->>GW: GET /api/v1/fija/subproyectos/42/cupo?fase=2026
    GW->>MS_SUB: Consulta cupo
    MS_SUB-->>UI: 200 OK { disponible: true, cantPlanificada: 100, cantRegistrada: 45 }
    UI-->>Gestor: Habilita botón de avance y calcula Fecha Prevista con SLA
```
