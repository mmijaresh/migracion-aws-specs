---
id: HU-MAS-006
title: "Especificación Técnica: Gobernanza de Firmas Digitales Móvil"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-006 -- Especificación Técnica: Gobernanza de Firmas Digitales y Matriz de Firmantes

> **Microservicio:** `ms-subproyectos-mas-despliegue` (configuración)  
> **Consumidor en Certificación:** `ms-certificacion-mas`  
> **Última Actualización:** 2026-10-07  

---

## 1. Contrato REST OpenAPI

```http
PUT /api/v1/mas/subproyectos/movil/{id}/firmas
Content-Type: application/json
Body: {
  "permiteEecc": true,
  "gerenteTdpId": 201,
  "jefeTdpId": 145,
  "supervisorTdpId": 178,
  "firmantesEecc": [
    { "empresaId": 11, "jefeEeccId": 89 },
    { "empresaId": 14, "jefeEeccId": 95 }
  ]
}
→ 200 OK: Configuración persistida
→ 422 Unprocessable Entity: MSG-MAS-ERR-009 (firmantes TDP incompletos)

GET /api/v1/usuarios?rol=ROLE_GERENTE_TDP&activo=true   → Catálogo gerentes
GET /api/v1/usuarios?rol=ROLE_JEFE_TDP&activo=true      → Catálogo jefes TDP
GET /api/v1/usuarios?rol=ROLE_SUPERVISOR_TDP&activo=true → Catálogo supervisores
GET /api/v1/usuarios?rol=ROLE_JEFE_EECC&activo=true     → Catálogo jefes contrata
```

---

## 2. Modelo Relacional (DDL PostgreSQL)

```sql
ALTER TABLE subproyectos_movil ADD COLUMN IF NOT EXISTS
    permite_firma_eecc BOOLEAN DEFAULT TRUE,
    gerente_tdp_id BIGINT,
    jefe_tdp_id BIGINT,
    supervisor_tdp_id BIGINT;

CREATE TABLE subproyectos_movil_firmantes_eecc (
    id BIGSERIAL PRIMARY KEY,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyectos_movil(id),
    empresa_id BIGINT NOT NULL,
    jefe_eecc_id BIGINT NOT NULL,
    estado VARCHAR(20) DEFAULT 'ACTIVO',
    created_by VARCHAR(80),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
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
    participant UserMS as ms-usuarios
    participant DB as PostgreSQL Aurora

    Admin->>UI: Accede a Tab 2 Firmas del Sub-Proyecto
    UI->>GW: GET /api/v1/usuarios?rol=ROLE_GERENTE_TDP
    GW->>UserMS: Catálogo gerentes activos
    UserMS-->>UI: Lista de gerentes
    Admin->>UI: Selecciona firmantes y guarda
    UI->>GW: PUT /api/v1/mas/subproyectos/movil/42/firmas
    GW->>MS: Validar scope firmas write
    MS->>MS: Validar gerente, jefe TDP y supervisor obligatorios
    alt Firmantes incompletos
        MS-->>UI: 422 MSG-MAS-ERR-009
    else Completos
        MS->>DB: UPDATE subproyectos_movil (permite_firma_eecc, firmantes TDP)
        MS->>DB: UPSERT subproyectos_movil_firmantes_eecc
        MS->>DB: INSERT auditoria delta
        MS-->>UI: 200 OK
        UI-->>Admin: Configuración guardada
    end
```

---

## 4. Consumo por Servicio de Certificación

`ms-certificacion-mas` al generar el Acta de Certificación:
1. Consulta `GET /api/v1/mas/subproyectos/movil/{id}/firmas`.
2. Si `permite_firma_eecc = TRUE`: construye cadena con Jefe EECC → Supervisor → Jefe TDP → Gerente.
3. Si `permite_firma_eecc = FALSE`: omite Jefe EECC; cadena inicia en Supervisor → Jefe TDP → Gerente.
4. Notifica a cada firmante por Kafka topic `telefonica.mas.firmas.pendiente.v1`.
