---
id: HU-MAS-003
title: "Especificación Técnica: Soft Delete, Reactivación y Auditoría Delta de Subproyectos Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-003 -- Especificación Técnica: Soft Delete, Reactivación y Auditoría Delta

> **Microservicio:** `ms-subproyectos-mas-despliegue`  
> **Bounded Context:** `mantenimiento_subproyectos_movil`  
> **Última Actualización:** 2026-10-07  

---

## 1. Contrato REST OpenAPI

```http
PATCH /api/v1/mas/subproyectos/movil/{id}/inactivar
→ 200 OK: { "estado": "INACTIVO" }
→ 409 Conflict: ya está inactivo

PATCH /api/v1/mas/subproyectos/movil/{id}/reactivar
→ 200 OK: { "estado": "ACTIVO" }
→ 409 Conflict: ya está activo

GET /api/v1/mas/subproyectos/movil/{id}/log
  ?page=0&size=20&sort=fechaHora,desc
→ 200 OK: Page<AuditoriaSubproyectoDTO>
```

**DTO de auditoría:**
```json
{
  "fechaHora": "2026-09-17T12:30:00Z",
  "usuarioResponsable": "jperez@integratel.com",
  "accionRealizada": "INACTIVACION",
  "campoModificado": "estado",
  "valorAnterior": "ACTIVO",
  "valorNuevo": "INACTIVO"
}
```

---

## 2. Modelo Relacional (DDL PostgreSQL)

```sql
-- Auditoría delta en tabla separada (patrón Change Data Capture)
CREATE TABLE auditoria_subproyectos_movil (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_movil(id),
    fecha_hora TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_responsable VARCHAR(80) NOT NULL,
    accion VARCHAR(30) NOT NULL
        CHECK (accion IN ('CREACION','EDICION','INACTIVACION','REACTIVACION')),
    campo_modificado VARCHAR(100),
    valor_anterior TEXT,
    valor_nuevo TEXT
);

CREATE INDEX idx_audit_subproy_movil_id ON auditoria_subproyectos_movil(subproyecto_id);
CREATE INDEX idx_audit_subproy_fecha ON auditoria_subproyectos_movil(fecha_hora DESC);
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

    Admin->>UI: Presiona "Inactivar" en subproyecto ACTIVO
    UI-->>Admin: Modal de confirmación MSG-MAS-CNF-003
    Admin->>UI: Confirma la inactivación
    UI->>GW: PATCH /api/v1/mas/subproyectos/movil/42/inactivar
    GW->>MS: Validar token y scope write
    MS->>DB: UPDATE subproyectos_movil SET estado = INACTIVO
    MS->>DB: INSERT INTO auditoria_subproyectos_movil (INACTIVACION)
    DB-->>MS: Transacción exitosa
    MS-->>UI: 200 OK estado INACTIVO
    UI-->>Admin: Muestra MSG-MAS-SUC-003, actualiza badge y deshabilita Editar

    Admin->>UI: Presiona "Ver Log"
    UI->>GW: GET /api/v1/mas/subproyectos/movil/42/log
    GW->>MS: Consultar bitácora paginada
    MS->>DB: SELECT auditoria ORDER BY fecha_hora DESC
    DB-->>MS: Page AuditoriaSubproyectoDTO
    MS-->>UI: 200 OK
    UI-->>Admin: Modal con tabla de auditoría delta
```

---

## 4. Regla de Consistencia Cross-Dominio (`RN-GLO-006`)

Al inactivar un subproyecto, el servicio `ms-obras-mas-despliegue` debe rechazar nuevas creaciones de Itemplans que referencien dicho subproyecto. Implementación recomendada: verificación en el `RegistrarObraUseCase` consultando el estado del subproyecto antes de persistir.

---

## 5. Seguridad y Observabilidad

- **Scope RBAC:** `mas-despliegue:subproyectos:write` y `mas-despliegue:subproyectos:audit:read`.
- **Audit trail:** Tabla `auditoria_subproyectos_movil` cumple con CoE Seguridad para trazabilidad de cambios críticos.
- **Métrica:** `mas.subproyectos.movil.lifecycle.total{accion=INACTIVACION|REACTIVACION}`.
