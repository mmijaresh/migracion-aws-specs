---
id: HU-MAS-002
title: "Especificación Técnica: API y DataTable de Subproyectos Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-002 -- Especificación Técnica: API y DataTable de Subproyectos Móvil

> **Microservicio:** `ms-subproyectos-mas-despliegue`  
> **Bounded Context:** `mantenimiento_subproyectos_movil`  
> **Última Actualización:** 2026-10-07  

---

## 1. Stack y Arquitectura

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Angular Material DataTable |
| Backend | Spring Boot 3.x / Java 21 |
| Persistencia | PostgreSQL 15+ (Aurora) |
| Exportación | Apache POI (XLSX), iText / JasperReports (PDF), OpenCSV (CSV) |

---

## 2. Contrato REST OpenAPI

```http
GET /api/v1/mas/subproyectos/movil
  ?q={term}          # filtro reactivo LIKE %term%
  &page=0&size=10    # paginación
  &sort=proyecto,asc

→ 200 OK: Page<SubproyectoMovilDTO>
→ 403 Forbidden: MSG-MAS-020 (sin rol ROLE_ADMIN_DESPLIEGUE)

GET /api/v1/mas/subproyectos/movil/exportar/csv   → text/csv; charset=UTF-8-BOM
GET /api/v1/mas/subproyectos/movil/exportar/excel → application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
GET /api/v1/mas/subproyectos/movil/exportar/pdf   → application/pdf (landscape A4)
```

---

## 3. Modelo Relacional (DDL PostgreSQL)

```sql
CREATE TABLE subproyectos_movil (
    id BIGSERIAL PRIMARY KEY,
    proyecto_id BIGINT NOT NULL,
    nombre_subproyecto VARCHAR(200) NOT NULL,
    tipo_planta VARCHAR(80),
    paquetizado BOOLEAN DEFAULT FALSE,
    tiempo_sla VARCHAR(20) CHECK (tiempo_sla IN ('30 days','60 days','90 days')),
    gerencia VARCHAR(100),
    promotor VARCHAR(100),
    supervisor_id BIGINT,
    jefe_tdp_id BIGINT,
    gerente_id BIGINT,
    estado VARCHAR(20) DEFAULT 'ACTIVO',
    created_by VARCHAR(80),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(80),
    updated_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_subproyectos_movil_estado ON subproyectos_movil(estado);
CREATE INDEX idx_subproyectos_movil_proyecto ON subproyectos_movil(proyecto_id);
CREATE INDEX idx_subproyectos_movil_text ON subproyectos_movil
    USING gin(to_tsvector('spanish', nombre_subproyecto));
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Admin Despliegue
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-mas
    participant DB as PostgreSQL Aurora
    participant Export as Export Service

    Admin->>UI: Navega a Mantenimiento → Subproyecto → MÓVIL
    UI->>GW: GET /api/v1/mas/subproyectos/movil?page=0&size=10
    GW->>MS: Validar token ROLE_ADMIN_DESPLIEGUE
    alt Sin Permiso
        MS-->>UI: 403 Forbidden (MSG-MAS-020)
    else Con Permiso
        MS->>DB: SELECT con paginación y filtros
        DB-->>MS: Page<SubproyectoMovilDTO>
        MS-->>UI: 200 OK
        UI-->>Admin: Renderiza DataTable 13 columnas
    end

    Admin->>UI: Ingresa filtro "5G" en buscador
    UI->>GW: GET /api/v1/mas/subproyectos/movil?q=5G&page=0&size=10
    GW->>MS: Query filtrada LIKE %5G%
    DB-->>MS: Registros filtrados
    MS-->>UI: 200 OK dataset filtrado

    Admin->>UI: Presiona "Excel (.xlsx)"
    UI->>GW: GET /api/v1/mas/subproyectos/movil/exportar/excel?q=5G
    GW->>MS: Exportar dataset filtrado
    MS->>Export: Genera .xlsx con Apache POI
    Export-->>MS: Stream binario
    MS-->>UI: application/xlsx
    UI-->>Admin: Descarga automática del archivo
```

---

## 5. Seguridad y Observabilidad

- **RBAC:** Scope `mas-despliegue:subproyectos:read` y `mas-despliegue:subproyectos:export`.
- **Métricas Micrometer:** `mas.subproyectos.movil.query.latency.p99`, `mas.subproyectos.movil.export.count{format}`.
- **Límites:** Los endpoints de exportación aplican rate limiting de 10 req/min por usuario para prevenir abuso.
