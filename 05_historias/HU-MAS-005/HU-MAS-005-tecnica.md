---
id: HU-MAS-005
title: "Especificación Técnica: Motor de Banderas Móvil con Integración Site Inventory"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-005 -- Especificación Técnica: Motor de Banderas y Adaptador Site Inventory

> **Microservicio:** `ms-subproyectos-mas-despliegue`  
> **Integración:** `ms-sitios-inventory` (Puerto/Adaptador Hexagonal)  
> **Última Actualización:** 2026-10-07  

---

## 1. Contrato REST OpenAPI

```http
PUT /api/v1/mas/subproyectos/movil/{id}/banderas
Content-Type: application/json
Body: {
  "codigoSitioHabilitado": true,
  "tipoPresupuestoOpex": false,
  "sisego": true,
  "ocBolsa": false
}
→ 200 OK: SubproyectoMovilDTO con banderas actualizadas
```

---

## 2. Modelo Relacional (DDL PostgreSQL)

```sql
-- Columnas de banderas en tabla principal
ALTER TABLE subproyectos_movil ADD COLUMN IF NOT EXISTS
    flg_codigo_sitio BOOLEAN NOT NULL DEFAULT FALSE,
    flg_opex BOOLEAN NOT NULL DEFAULT FALSE,
    flg_sisego BOOLEAN NOT NULL DEFAULT FALSE,
    flg_oc_bolsa BOOLEAN NOT NULL DEFAULT FALSE;
```

---

## 3. Arquitectura Hexagonal – Integración Site Inventory (`RN-MAS-012`)

```
Puerto (Dominio):    SiteInventoryPort
  └── método: validarSitio(codigoSitio: String): SiteInventoryResult

Adaptador (Infra):   SiteInventoryHttpAdapter
  └── Feign Client → GET /api/v1/sitios/{codigoSitio} en ms-sitios-inventory
  └── Circuit Breaker con Resilience4j (timeout: 3s, retries: 2)
  └── Fallback: lanzar SiteInventoryException → MSG-MAS-ERR-008
```

**Comportamiento en tiempo de registro de obra (ms-obras-mas-despliegue):**
1. Lee `flg_codigo_sitio` del subproyecto.
2. Si `TRUE` → invoca `SiteInventoryPort.validarSitio(codigoSitio)`.
3. Si sitio no existe o servicio no responde → bloquea con `MSG-MAS-012`.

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
    participant SiteMS as ms-sitios-inventory

    Admin->>UI: Activa switch "Código Sitio" y guarda banderas
    UI->>GW: PUT /api/v1/mas/subproyectos/movil/42/banderas
    GW->>MS: Validar scope write
    MS->>DB: UPDATE flg_codigo_sitio = TRUE
    MS->>DB: INSERT auditoria delta (EDICION flg_codigo_sitio)
    DB-->>MS: OK
    MS-->>UI: 200 OK

    Note over MS,SiteMS: En registro de obra posterior (HU-MAS-001)
    MS->>SiteMS: GET /api/v1/sitios/LI01234
    alt Sitio Válido
        SiteMS-->>MS: 200 OK datos del sitio
        MS-->>UI: Obra registrada correctamente
    else Sitio Inválido o Servicio No Responde
        SiteMS-->>MS: 404 / Timeout
        MS-->>UI: 409 Conflict MSG-MAS-012
    end
```

---

## 5. Mensajería

- `MSG-MAS-012`: Código de sitio no encontrado en Site Inventory o servicio no responde.
- `MSG-MAS-ERR-008`: Error al comunicar con el servicio de Site Inventory.
- `MSG-MAS-013`: Subproyecto configurado como OC Bolsa (mensaje informativo).
- `MSG-MAS-INF-002` / `MSG-MAS-INF-003`: Modalidad contable OPEX / CAPEX establecida.
