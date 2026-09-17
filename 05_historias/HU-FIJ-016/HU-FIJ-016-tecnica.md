---
id: HU-FIJ-016
title: "Especificación Técnica: Acceso RBAC Permiso 405 y Filtro de Gerencias O&M"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-039
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-016 — Especificación Técnica: Permiso RBAC 405 y Filtro de Gerencias O&M

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / Standalone Components / Guards funcionales / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Java 21 LTS / Spring Security OAuth2 Resource Server |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Serverless v2 Multi-AZ) |
| **Mensajería** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |
| **Auditoría & Cache** | Redis 7+ (ElastiCache) / Amazon CloudWatch Logs |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Consulta de Gerencias Autorizadas O&M

```http
GET /api/v1/fija/oim/gerencias-elegibles
Authorization: Bearer {JWT}
```

#### Respuesta `200 OK`:
```json
[
  {
    "id": 1,
    "codigo": "GER_PEX",
    "nombre": "Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)",
    "activo": true
  },
  {
    "id": 2,
    "codigo": "GER_STC_LIMA",
    "nombre": "Gerencia de Territorio STC Lima",
    "activo": true
  },
  {
    "id": 3,
    "codigo": "GER_PEX_DESP",
    "nombre": "Gerencia de Planta Externa y Despliegue",
    "activo": true
  }
]
```

### 2.2 Consulta de Proyectos por Gerencia O&M

```http
GET /api/v1/fija/oim/proyectos-elegibles?gerenciaId=1
Authorization: Bearer {JWT}
```

#### Respuesta `200 OK`:
```json
[
  {
    "id": 101,
    "codigo": "OIM_CORTE_FO",
    "nombre": "ATENCION CORTES FIBRA OPTICA LIMA",
    "gerenciaId": 1,
    "estado": "ACTIVO"
  },
  {
    "id": 102,
    "codigo": "OIM_MANT_PREV",
    "nombre": "MANTENIMIENTO PREVENTIVO RED COAXIAL",
    "gerenciaId": 1,
    "estado": "ACTIVO"
  }
]
```

#### Respuesta `403 Forbidden` (Usuario sin Permiso 405):
```json
{
  "timestamp": "2026-09-17T10:00:00Z",
  "status": 403,
  "error": "Forbidden",
  "codigo": "MSG-FIJ-039",
  "mensaje": "Acceso denegado: El usuario no cuenta con el Permiso 405 de Gestión O&M para registrar obras de mantenimiento.",
  "path": "/api/v1/fija/oim/gerencias-elegibles"
}
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Catálogo de gerencias institucionales autorizadas
CREATE TABLE gerencias_institucionales (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    aplica_oim BOOLEAN NOT NULL DEFAULT FALSE,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Inserción de las 3 gerencias autorizadas para O&M (RN-FIJ-039)
INSERT INTO gerencias_institucionales (codigo, nombre, aplica_oim) VALUES
('GER_PEX', 'Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)', TRUE),
('GER_STC_LIMA', 'Gerencia de Territorio STC Lima', TRUE),
('GER_PEX_DESP', 'Gerencia de Planta Externa y Despliegue', TRUE);

-- Auditoría de intentos de acceso al registro O&M
CREATE TABLE audit_accesos_oim (
    id BIGSERIAL PRIMARY KEY,
    usuario_id VARCHAR(50) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    posee_permiso_405 BOOLEAN NOT NULL,
    resultado VARCHAR(20) NOT NULL, -- 'PERMITIDO', 'DENEGADO'
    fecha_evento TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_oim_usuario ON audit_accesos_oim(usuario_id, fecha_evento);
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Registrador
    participant UI as Angular SPA
    participant Guard as RBAC Guard (Permiso 405)
    participant GW as AWS API Gateway
    participant MS as ms-obras-fija
    participant DB as PostgreSQL Aurora

    Gestor->>UI: Clic en opción "Registro de Itemplan O&M"
    UI->>Guard: canActivate() -> Comprobar permiso 405 en JWT
    alt No posee permiso 405
        Guard-->>UI: Acceso denegado (False)
        UI-->>Gestor: Muestra alerta MSG-FIJ-039 y redirige
    else Posee permiso 405
        Guard-->>UI: Acceso autorizado (True)
        UI->>GW: GET /api/v1/fija/oim/gerencias-elegibles
        GW->>MS: Forward request con Bearer Token
        MS->>MS: Validar preAuthorize("hasAuthority('PERM_405')")
        MS->>DB: SELECT * FROM gerencias_institucionales WHERE aplica_oim = TRUE
        DB-->>MS: Retorna 3 gerencias autorizadas
        MS-->>GW: 200 OK [PEX, STC Lima, Planta Externa]
        GW-->>UI: 200 OK
        UI-->>Gestor: Renderiza formulario con dropdown filtrado
    end
```
