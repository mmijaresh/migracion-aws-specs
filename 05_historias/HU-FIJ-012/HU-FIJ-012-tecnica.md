---
id: HU-FIJ-012
title: "Especificación Técnica: Georreferenciación WGS84, Geocercado Bounding Box Perú y Detección de Central"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-035
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-012 — Especificación Técnica: Georreferenciación WGS84 y Detección de Central

> **Microservicio:** `ms-obras-fija`  
> **Bounded Context:** `gestion_obras`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Leaflet JS / OpenStreetMap / WGS84 Parser |
| Backend | Spring Boot 3 / Java 21 / Hibernate Spatial / JTS (Java Topology Suite) |
| Base de Datos | PostgreSQL 15+ con Extensión **PostGIS** (Amazon Aurora Multi-AZ) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
POST /api/v1/fija/geolocalizacion/validar-coordenadas
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "latitud": -12.046374,
  "longitud": -77.042793
}

Response:
→ 200 OK:
  {
    "valido": true,
    "dentroDePeru": true,
    "latitud": -12.046374,
    "longitud": -77.042793
  }
→ 422 Unprocessable Entity: MSG-FIJ-035 (Fuera de Bounding Box)
  {
    "codigo": "RN-FIJ-035",
    "mensaje": "Las coordenadas geograficas se encuentran fuera de los limites del territorio nacional del Peru."
  }
```

```http
GET /api/v1/fija/centrales/mas-cercana?lat=-12.046374&lng=-77.042793
Authorization: Bearer {JWT}
→ 200 OK: CentralCercanaDTO
  {
    "idCentral": 105,
    "codigo": "CEN-012",
    "nombre": "CENTRAL LIMA CENTRO",
    "distanciaMetros": 320.45,
    "idZonal": 1,
    "nombreZonal": "LIMA",
    "idJefatura": 10,
    "idEmpresaColaboradora": 3
  }
```

---

## 3. Modelo Espacial y Consulta PostGIS

```sql
-- Extensión espacial
CREATE EXTENSION IF NOT EXISTS postgis;

-- Consulta PostGIS para cálculo de Central más cercana
SELECT 
    c.id, 
    c.codigo, 
    c.nombre, 
    c.id_zonal, 
    c.id_jefatura, 
    c.id_eecc_default,
    ST_Distance(
        c.geom::geography, 
        ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)::geography
    ) AS distancia_metros
FROM centrales_fija c
WHERE c.estado = 'ACTIVO'
ORDER BY c.geom <-> ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)
LIMIT 1;
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA (Leaflet)
    participant GW as API Gateway
    participant MS as ms-obras-fija
    participant DB as PostgreSQL Aurora (PostGIS)

    Gestor->>UI: Suelta pin en mapa interactivo
    UI->>UI: Validar Bounding Box WGS84 localmente (RN-FIJ-035)
    UI->>GW: GET /api/v1/fija/centrales/mas-cercana?lat=-12.04&lng=-77.04
    GW->>MS: Validar token JWT Bearer
    MS->>DB: Consulta PostGIS ST_Distance ordenado por proximidad
    DB-->>MS: Central más cercana + Zonal + EECC
    MS-->>UI: 200 OK CentralCercanaDTO
    UI-->>Gestor: Pre-selecciona Central y actualiza cascada territorial
```
