---
id: HU-FIJ-017
title: "Especificación Técnica: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-040
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-017 — Especificación Técnica: Territorio, Contratista y Tipología Coax/FO

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / Reactive Forms / RxJS `switchMap` / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Java 21 LTS / Spring Data JPA |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| **Streaming** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |
| **Cache de Catálogos** | Redis 7+ (ElastiCache) con TTL de 24 horas |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Consulta de Contratistas por Territorio Macro

```http
GET /api/v1/fija/oim/territorios/{idTerritorio}/eecc
Authorization: Bearer {JWT}
```

#### Parámetros de Ruta:
- `idTerritorio`: Identificador numérico del territorio macro (ej. `1` para Lima Norte).

#### Respuesta `200 OK`:
```json
[
  {
    "id": 10,
    "nombre": "COBRA PERU S.A.",
    "ruc": "20251458963",
    "contratoActivo": true,
    "tipoContrato": "OIM_MANTENIMIENTO"
  },
  {
    "id": 12,
    "nombre": "LITEYCA DEL PERU",
    "ruc": "20334589124",
    "contratoActivo": true,
    "tipoContrato": "OIM_MANTENIMIENTO"
  }
]
```

### 2.2 Validación Tecnológica de Subproyecto (Coaxial vs Fibra Óptica)

```http
GET /api/v1/fija/oim/subproyectos/{subproyectoId}/tecnologia-red
Authorization: Bearer {JWT}
```

#### Respuesta `200 OK`:
```json
{
  "subproyectoId": 501,
  "nombre": "ATENCION CORTES FO LIMA",
  "hasFibraOptica": true,
  "hasCoaxial": false,
  "actividadesPermitidas": [
    "FUSION_OPTICA",
    "INSTALACION_MUFA",
    "MEDICION_OTDR",
    "TENDIDO_ADSS"
  ]
}
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Catálogo de macro-territorios O&M
CREATE TABLE territorios_oim (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Relación de contratos marco entre contratistas y territorios O&M
CREATE TABLE contratas_territorio_oim (
    id SERIAL PRIMARY KEY,
    territorio_id INT NOT NULL REFERENCES territorios_oim(id),
    eecc_id INT NOT NULL,
    tipo_mantenimiento VARCHAR(50) NOT NULL DEFAULT 'PLANTA_EXTERNA',
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uk_contrata_territorio UNIQUE (territorio_id, eecc_id)
);

CREATE INDEX idx_contratas_territorio ON contratas_territorio_oim(territorio_id, activo);

-- Inspección de estaciones tecnológicas asociadas a subproyectos
CREATE TABLE subproyecto_estaciones_tecnologicas (
    id SERIAL PRIMARY KEY,
    subproyecto_id INT NOT NULL,
    tipo_estacion VARCHAR(30) NOT NULL, -- 'FIBRA_OPTICA', 'COAXIAL', 'ENERGIA'
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE INDEX idx_subproyecto_estacion ON subproyecto_estaciones_tecnologicas(subproyecto_id);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Registrador
    participant UI as Angular SPA
    participant GW as AWS API Gateway
    participant MS as ms-obras-fija
    participant Cache as Redis Cache
    participant DB as PostgreSQL Aurora

    Gestor->>UI: Selecciona Territorio Macro en dropdown
    UI->>GW: GET /api/v1/fija/oim/territorios/{idTerritorio}/eecc
    GW->>MS: Reenvía petición con token JWT
    MS->>Cache: GET oim:territorio:{id}:eecc
    alt Cache Hit
        Cache-->>MS: Retorna lista de contratas en JSON
    else Cache Miss
        MS->>DB: SELECT eecc_id FROM contratas_territorio_oim WHERE territorio_id = ? AND activo = TRUE
        DB-->>MS: Lista de registros
        MS->>Cache: SETEX oim:territorio:{id}:eecc 86400
    end
    MS-->>GW: 200 OK List<ContratistaDTO>
    GW-->>UI: 200 OK
    UI-->>Gestor: Despliega empresas colaboradoras habilitadas

    Gestor->>UI: Selecciona Subproyecto O&M
    UI->>GW: GET /api/v1/fija/oim/subproyectos/{id}/tecnologia-red
    GW->>MS: Reenvía validación tecnológica
    MS->>DB: SELECT tipo_estacion FROM subproyecto_estaciones_tecnologicas WHERE subproyecto_id = ?
    DB-->>MS: [FIBRA_OPTICA]
    MS-->>GW: 200 OK { hasFO: true, hasCoaxial: false }
    GW-->>UI: 200 OK
    UI-->>Gestor: Habilita catálogo de partidas de empalme y reflectometría OTDR
```
