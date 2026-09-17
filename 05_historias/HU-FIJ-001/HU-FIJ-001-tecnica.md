---
id: HU-FIJ-001
title: "Especificación Técnica: Bandeja de Gestión de Subproyectos Fija"
domain: fija
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-001 — Especificación Técnica: Bandeja de Gestión de Subproyectos Fija

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / DataTables / File-Saver |
| Backend | Spring Boot 3 / Java 21 / Apache POI / iText PDF |
| BD | PostgreSQL 15+ (Aurora) |
| Auth | JWT Bearer / Spring Security |

---

## 2. Contrato REST OpenAPI

```http
GET /api/v1/fija/subproyectos?proyectoId={id}&search={text}&page=0&size=10
Authorization: Bearer {JWT}
→ 200 OK: Page<SubproyectoFijaResumenDTO>
   { content: [...], totalElements, totalPages, pageable }

GET /api/v1/fija/subproyectos/exportar?format={pdf|xlsx|csv}&proyectoId={id}&search={text}
→ 200 OK: application/octet-stream (archivo binario)
→ 500: MSG-FIJ-ERR-001
```

### SubproyectoFijaResumenDTO

```json
{
  "id": 42,
  "proyecto": "PLANTA EXTERNA",
  "subproyecto": "FTTH LIMA NORTE",
  "tipoPlanta": "PLANTA_EXTERNA",
  "paquetizado": false,
  "tiempoSla": "60 days",
  "capa": "FIJA",
  "gerencia": "GR LIMA",
  "promotor": "TECNOLOGIA",
  "supervisorTdp": "Carlos Perez",
  "jefeTdp": "Maria Gomez",
  "gerenteTdp": "Luis Vargas",
  "estado": "ACTIVO"
}
```

---

## 3. Modelo Relacional (DDL PostgreSQL)

```sql
CREATE TABLE proyectos_fija (
    id BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(200) NOT NULL UNIQUE,
    estado VARCHAR(20) DEFAULT 'ACTIVO',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE subproyectos_fija (
    id BIGSERIAL PRIMARY KEY,
    proyecto_id BIGINT NOT NULL REFERENCES proyectos_fija(id),
    nombre VARCHAR(200) NOT NULL,
    tipo_planta VARCHAR(30) NOT NULL CHECK (tipo_planta IN ('PLANTA_INTERNA','PLANTA_EXTERNA','AMBOS')),
    paquetizado BOOLEAN DEFAULT FALSE,
    tiempo_sla VARCHAR(20) NOT NULL,
    capa VARCHAR(50) NOT NULL,
    gerencia VARCHAR(100),
    promotor VARCHAR(50),
    supervisor_tdp_id BIGINT,
    jefe_tdp_id BIGINT,
    gerente_tdp_id BIGINT,
    estado VARCHAR(20) DEFAULT 'ACTIVO',
    created_by VARCHAR(80),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uq_subproyecto_fija UNIQUE (proyecto_id, nombre)
);

-- Índice para búsqueda textual reactiva
CREATE INDEX idx_subproy_fija_search
    ON subproyectos_fija USING gin(to_tsvector('spanish', nombre || ' ' || coalesce(capa,'') || ' ' || coalesce(promotor,'')));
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

    Gestor->>UI: Accede a Mantenimiento Subproyectos Fija
    UI->>GW: GET /fija/subproyectos?page=0&size=10
    GW->>MS: Validar JWT Bearer RBAC
    MS->>DB: SELECT con paginación y búsqueda full-text
    DB-->>MS: Page SubproyectoFija
    MS-->>UI: 200 OK Page DTO

    Gestor->>UI: Aplica filtros y presiona Exportar Excel
    UI->>GW: GET /fija/subproyectos/exportar?format=xlsx
    MS->>MS: Apache POI genera .xlsx
    MS-->>UI: 200 OK application/octet-stream
    UI-->>Gestor: Descarga automática del archivo
```

---

## 5. Lógica de Exportación Multiformato

| Formato | Librería | Mime Type |
| :--- | :--- | :--- |
| PDF | iText 8 (Java) | `application/pdf` |
| XLSX | Apache POI | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
| CSV | OpenCSV / Writer | `text/csv; charset=UTF-8` |
