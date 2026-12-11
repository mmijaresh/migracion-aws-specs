---
id: HU-MAS-004
title: "Especificación Técnica: Parametrización Técnica y Cupos de Fase de Subproyecto Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-004 -- Especificación Técnica: Parametrización y Control de Cupos por Fase Anual

> **Microservicio:** `ms-subproyectos-mas-despliegue`  
> **Bounded Context:** `mantenimiento_subproyectos_movil`  
> **Última Actualización:** 2026-10-07  

---

## 1. Contrato REST OpenAPI

```http
PUT /api/v1/mas/subproyectos/movil/{id}/datos
Content-Type: application/json
Body: {
  "proyectoId": 14,
  "nombreSubproyecto": "5G NR Área Lima Norte",
  "tipoPlanta": "ENERGIA",
  "tiempoSla": "60 days",
  "promotor": "TECNOLOGIA",
  "estacionIds": [101, 205, 318],
  "cupoFaseActual": 120
}
→ 200 OK: SubproyectoMovilDTO actualizado
→ 422 Unprocessable Entity: MSG-MAS-ERR-007 (cupo < registrado)

GET /api/v1/mas/subproyectos/movil/{id}/fases-cupos
→ 200 OK: List<FaseCupoDTO> (lista de fases con cantPlanificada y cantRegistrada)
```

---

## 2. Modelo Relacional (DDL PostgreSQL)

```sql
CREATE TABLE subproyectos_movil_cupos_fase (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_movil(id),
    fase_anio INT NOT NULL,
    cant_planificada INT NOT NULL DEFAULT 0 CHECK (cant_planificada >= 0),
    cant_registrada INT NOT NULL DEFAULT 0,
    es_fase_activa BOOLEAN DEFAULT FALSE,
    CONSTRAINT uq_cupo_subproyecto_fase UNIQUE (subproyecto_id, fase_anio)
);

-- Índice para consulta de capacidad en tiempo real
CREATE INDEX idx_cupo_activa ON subproyectos_movil_cupos_fase
    (subproyecto_id, es_fase_activa) WHERE es_fase_activa = TRUE;
```

**Validación pre-persistencia de cupo:**
```sql
-- Regla RN-MAS-014: cant_planificada >= cant_registrada
SELECT cant_registrada FROM subproyectos_movil_cupos_fase
WHERE subproyecto_id = ? AND es_fase_activa = TRUE;
-- Si cupoNuevo < cantRegistrada → 422 + MSG-MAS-ERR-007
```

---

## 3. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Admin Despliegue
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-mas
    participant DB as PostgreSQL Aurora

    Admin->>UI: Abre modal Tab 1 y modifica parámetros técnicos y cupo 2026
    UI->>GW: PUT /api/v1/mas/subproyectos/movil/42/datos
    GW->>MS: Validar scope write
    MS->>MS: Validar RN-MAS-001 y RN-MAS-014
    alt Cupo inválido (menor que registrado)
        MS-->>UI: 422 Unprocessable Entity MSG-MAS-ERR-007
    else Datos válidos
        MS->>DB: UPDATE subproyectos_movil (parámetros técnicos)
        MS->>DB: UPDATE subproyectos_movil_cupos_fase SET cant_planificada = ?
        MS->>DB: INSERT auditoria delta
        DB-->>MS: OK
        MS-->>UI: 200 OK SubproyectoMovilDTO actualizado
        UI-->>Admin: Cierra modal y actualiza fila en grilla
    end
```

---

## 4. Lógica de Bloqueo de Capacidad en ms-obras-mas-despliegue

Al crear un Itemplan (`HU-MAS-001`), el servicio ejecuta:

```sql
SELECT (cant_planificada - cant_registrada) AS cupo_disponible
FROM subproyectos_movil_cupos_fase
WHERE subproyecto_id = ? AND es_fase_activa = TRUE;
-- Si cupo_disponible <= 0 → 422 + MSG-MAS-014
```

Si aprueba, incrementa `cant_registrada` en la misma transacción de registro de obra.
