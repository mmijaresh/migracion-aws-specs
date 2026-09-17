---
id: HU-FIJ-007
title: "Especificación Técnica: Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-030
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-007 — Especificación Técnica: Maestro de Proyectos Fija

> **Microservicio:** `ms-subproyectos-fija` (Módulo Proyectos)  
> **Bounded Context:** `mantenimiento_proyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / DataTables / Angular Material Dialog & Select / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Apache POI / iText PDF |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
GET /api/v1/fija/proyectos?page=0&size=15&search={term}
Authorization: Bearer {JWT}
→ 200 OK: Page<ProyectoFijaResumenDTO>
  {
    "content": [
      {
        "id": 10,
        "nombre": "PLANTA EXTERNA FO",
        "tiposCentral": ["MDF", "NODO"],
        "tiposLabel": ["CENTRAL"],
        "gerencias": ["Despliegue y Modernización", "PEX"],
        "estado": "ACTIVO"
      }
    ],
    "totalElements": 198,
    "totalPages": 14,
    "size": 15,
    "number": 0
  }
```

```http
POST /api/v1/fija/proyectos
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "nombre": "EXPANSION FTTH 2026",
  "tiposCentral": ["MDF", "NODO"],
  "tiposLabel": ["CENTRAL"],
  "gerenciasIds": [1, 8],
  "estado": "ACTIVO"
}

Response:
→ 201 Created: ProyectoFijaDetalleDTO
→ 400 Bad Request: MSG-FIJ-030 ("Nombre duplicado o inválido")
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE proyectos_fija (
    id BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(200) NOT NULL,
    estado VARCHAR(20) DEFAULT 'ACTIVO' CHECK (estado IN ('ACTIVO','INACTIVO')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT uq_proyectos_fija_nombre UNIQUE (nombre)
);

CREATE TABLE proyecto_tipos_central_fija (
    proyecto_id BIGINT NOT NULL REFERENCES proyectos_fija(id) ON DELETE CASCADE,
    tipo_central VARCHAR(30) NOT NULL CHECK (tipo_central IN ('MDF','NODO','EBC')),
    PRIMARY KEY (proyecto_id, tipo_central)
);

CREATE TABLE proyecto_tipos_label_fija (
    proyecto_id BIGINT NOT NULL REFERENCES proyectos_fija(id) ON DELETE CASCADE,
    tipo_label VARCHAR(30) NOT NULL CHECK (tipo_label IN ('CENTRAL','TROBA')),
    PRIMARY KEY (proyecto_id, tipo_label)
);

CREATE TABLE proyecto_gerencias_fija (
    proyecto_id BIGINT NOT NULL REFERENCES proyectos_fija(id) ON DELETE CASCADE,
    gerencia_id INT NOT NULL,
    PRIMARY KEY (proyecto_id, gerencia_id)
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
    participant MS as ms-subproyectos-fija
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Completa datos de proyecto y pulsa Guardar
    UI->>GW: POST /api/v1/fija/proyectos
    GW->>MS: Validar token JWT RBAC
    MS->>DB: SELECT COUNT(*) FROM proyectos_fija WHERE UPPER(nombre) = UPPER(?)
    alt Nombre ya existe
        DB-->>MS: Conteo > 0
        MS-->>UI: 400 Bad Request (MSG-FIJ-030)
    else Nombre único
        MS->>DB: INSERT INTO proyectos_fija (nombre, estado)
        MS->>DB: INSERT INTO proyecto_tipos_central_fija, label y gerencias
        MS->>MSK: Publicar evento pe.com.telefonica.fija.proyecto.creado
        DB-->>MS: Commit
        MS-->>UI: 201 Created ProyectoFijaDetalleDTO
        UI-->>Gestor: Muestra MSG-FIJ-031 y refresca DataTable a 15 filas
    end
```
