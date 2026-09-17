---
id: HU-FIJ-003
title: "Especificación Técnica: Configuración de Parámetros de Ingeniería y Catálogo de 28 Estaciones"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-016
  - RN-FIJ-021
  - RN-FIJ-027
  - RN-FIJ-028
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-003 — Especificación Técnica: Configuración de Parámetros de Ingeniería y Catálogo de 28 Estaciones

> **Microservicio:** `ms-subproyectos-fija`  
> **Bounded Context:** `mantenimiento_subproyectos`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / Angular Material Chips & Stepper |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / Hibernate Validator |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
PUT /api/v1/fija/subproyectos/{id}/parametros-ingenieria
Authorization: Bearer {JWT}
Content-Type: application/json

Request Body:
{
  "tipoPlanta": "PLANTA_EXTERNA",
  "tiempoSla": "60 days",
  "promotor": "TECNOLOGIA",
  "realizaDiseno": true,
  "tipoComplejidad": "ALTA",
  "capa": "FIJA",
  "factorMedicion": "CTO",
  "costoUnitarioMo": 1450.50,
  "estacionesIds": [1, 5, 20, 26]
}

Response:
→ 200 OK: SubproyectoIngenieriaResponseDTO
→ 409 Conflict: MSG-FIJ-027 (Candado de POs activas al desvincular)
  {
    "codigo": "RN-FIJ-027",
    "mensaje": "No se puede eliminar la estacion 'DISEÑO', ya que existen obras con más de 1 PO asociada."
  }
```

```http
GET /api/v1/fija/catalogos/estaciones
Authorization: Bearer {JWT}
→ 200 OK: List<EstacionCatalogoDTO> (las 28 estaciones oficiales)
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE TABLE estaciones_fija (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    descripcion VARCHAR(100) NOT NULL,
    requiere_licencia BOOLEAN DEFAULT FALSE,
    estado VARCHAR(20) DEFAULT 'ACTIVO'
);

-- Tabla intermedia relación Subproyecto <-> Estaciones
CREATE TABLE subproyecto_estaciones_fija (
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_fija(id),
    estacion_id INT NOT NULL REFERENCES estaciones_fija(id),
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (subproyecto_id, estacion_id)
);

-- Atributos de ingeniería en la entidad subproyectos_fija
ALTER TABLE subproyectos_fija
    ADD COLUMN IF NOT EXISTS realiza_diseno BOOLEAN DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS tipo_complejidad VARCHAR(30) DEFAULT 'MEDIA',
    ADD COLUMN IF NOT EXISTS factor_medicion VARCHAR(30) DEFAULT 'SIN FACTOR DE MEDICION',
    ADD COLUMN IF NOT EXISTS costo_unitario_mo NUMERIC(12, 2) DEFAULT 0.00;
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

    Gestor->>UI: Modifica parámetros y presiona Guardar
    UI->>GW: PUT /api/v1/fija/subproyectos/42/parametros-ingenieria
    GW->>MS: Validar token JWT Bearer
    MS->>DB: SELECT estaciones desvinculadas con PO activas (RN-FIJ-027)
    alt Existen POs activas en estaciones removidas
        DB-->>MS: 1 o más órdenes encontradas
        MS-->>UI: 409 Conflict (MSG-FIJ-027)
        UI-->>Gestor: Muestra alerta de bloqueo de desvinculación
    else Validación exitosa
        MS->>DB: UPDATE subproyectos_fija y merge subproyecto_estaciones_fija
        MS->>DB: Inyectar kit de actividades automáticas (RN-FIJ-028)
        MS->>MSK: Publicar evento pe.com.telefonica.fija.subproyecto.ingenieria-actualizada
        DB-->>MS: Commit transaccional
        MS-->>UI: 200 OK SubproyectoIngenieriaResponseDTO
        UI-->>Gestor: Muestra mensaje de éxito y pasa a Tab 2
    end
```
