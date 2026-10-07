---
id: HU-MAS-008
title: "Especificación Técnica: Cotización de Obra y Registro de PO de Mano de Obra"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-008 -- Especificación Técnica: Cotización y PO de Mano de Obra en Estación Móvil

> **Microservicio:** `ms-obras-mas-despliegue`  
> **Bounded Context:** `cotizacion_obras`  
> **Última Actualización:** 2026-10-07  

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / File Upload |
| Backend | Spring Boot 3 / Java 21 / Apache POI (XLSX) |
| BD | PostgreSQL 15+ (Aurora) |
| Eventos | Apache Kafka / Amazon MSK |

---

## 2. Contrato REST OpenAPI

```http
GET /api/v1/mas/obras?estadoPlan=REGISTRADO&proveedorId={id}
→ 200 OK: Page<ObrasConsultaDTO>

GET /api/v1/mas/obras/{codigoItemplan}/detalle
→ 200 OK: ItemplanDetalleDTO (estado, estaciones, subopciones MAT/MO)

GET /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/partidas/exportar
→ 200 OK: application/vnd.openxmlformats (partidas.xlsx filtradas por contrato)

POST /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/procesar
  Content-Type: multipart/form-data (archivo xlsx, max 50MB)
→ 200 OK: { "partidas": [...], "totalCotizacion": 15420.50 }
→ 422: MSG-MAS-022 (partidas inválidas)

POST /api/v1/mas/obras/{codigoItemplan}/estacion/MOVIL/mo/crear-po
→ 201 Created: { "codigoPO": "PO-2026-00412", "estado": "EN_APROBACION" }
→ 409 Conflict: MSG-MAS-021 (PO activa preexistente)
```

---

## 3. Modelo Relacional (DDL PostgreSQL)

```sql
CREATE TABLE pos_mano_obra (
    id BIGSERIAL PRIMARY KEY,
    itemplan_id BIGINT NOT NULL REFERENCES itemplans(id),
    codigo_po VARCHAR(30) UNIQUE NOT NULL,
    estado_po VARCHAR(30) DEFAULT 'ACTIVA',
    monto_total NUMERIC(15,2) NOT NULL,
    contrato_marco_id BIGINT NOT NULL,
    contrata_id BIGINT NOT NULL,
    created_by VARCHAR(80),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE pos_mano_obra_partidas (
    id BIGSERIAL PRIMARY KEY,
    po_id BIGINT NOT NULL REFERENCES pos_mano_obra(id),
    codigo_partida VARCHAR(30) NOT NULL,
    descripcion TEXT,
    costo NUMERIC(15,4) NOT NULL,
    baremo NUMERIC(8,4) NOT NULL DEFAULT 1,
    cantidad_ingresada NUMERIC(10,2) NOT NULL,
    total_fila NUMERIC(15,2) GENERATED ALWAYS AS
        (costo * baremo * cantidad_ingresada) STORED,
    situacion VARCHAR(20) DEFAULT 'CONFORME'
);

-- Índice de unicidad para validación RN-MAS-018
CREATE INDEX idx_po_itemplan_activa ON pos_mano_obra
    (itemplan_id) WHERE estado_po != 'CANCELADO';
```

**Consulta de Unicidad (`RN-MAS-018`):**
```sql
SELECT COUNT(*) FROM pos_mano_obra
WHERE itemplan_id = ? AND estado_po != 'CANCELADO';
-- Si > 0 → 409 Conflict MSG-MAS-021
```

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Contrata ROLE_EECC
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora
    participant Kafka as Apache MSK

    EECC->>UI: Consulta obras en estado REGISTRADO
    UI->>GW: GET /api/v1/mas/obras?estadoPlan=REGISTRADO
    GW->>MS: Filtrar por proveedorId del token JWT
    MS->>DB: SELECT itemplans WHERE estado=REGISTRADO AND proveedor=?
    DB-->>MS: Lista de obras
    MS-->>UI: 200 OK lista obras

    EECC->>UI: Hace clic en Detalle → MO_MOVIL
    UI->>GW: GET /api/v1/mas/obras/26-1920000036/detalle
    MS-->>UI: ItemplanDetalleDTO con estaciones y estado

    EECC->>UI: Presiona 1) Exportar Partidas
    UI->>GW: GET /exportar (.xlsx partidas autorizadas por contrato)
    MS->>DB: Filtra partidas por contratomarco_id y contrata_id
    MS-->>UI: Descarga partidas.xlsx

    EECC->>UI: Sube archivo xlsx completado y presiona 2) Procesar
    UI->>GW: POST /procesar (multipart)
    MS->>MS: Valida partidas vs catálogo contrato (RN-MAS-019)
    MS->>MS: Calcula total_fila = costo * baremo * cantidad
    MS-->>UI: 200 OK tabla procesada con totalizador

    EECC->>UI: Confirma y presiona 3) Crear PO
    UI->>GW: POST /crear-po
    MS->>MS: Verificar unicidad PO activa (RN-MAS-018)
    MS->>DB: INSERT pos_mano_obra y partidas
    MS->>DB: UPDATE itemplans SET estado = EN_APROBACION
    MS->>MS: Verificar Itemplan Bolsa (RN-MAS-020)
    alt Itemplan Bolsa en REGISTRADO y primer hijo
        MS->>DB: UPDATE itemplans_bolsa SET estado = EN_APROBACION
        MS--)Kafka: Publish pe.com.telefonica.mas.itemplan.bolsa.promoted
    end
    MS--)Kafka: Publish pe.com.telefonica.mas.po.created
    MS-->>UI: 201 Created codigoPO
    UI-->>EECC: MSG-MAS-SUC-002 con código PO
```

---

## 5. Lógica de Transición Idempotente Itemplan Bolsa (`RN-MAS-020`)

```sql
-- Verifica si el Itemplan Bolsa debe transicionar (solo la primera vez)
SELECT ib.id, ib.estado FROM itemplans ib
WHERE ib.id = (SELECT itemplan_madre_id FROM itemplans WHERE id = ?)
  AND ib.estado = 'REGISTRADO';

-- Si hay resultado (estado = REGISTRADO) → transicionar a EN_APROBACION
-- Si no hay resultado (ya en otro estado) → no hacer nada (idempotencia)
```

---

## 6. Eventos Kafka

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.mas.po.created",
  "source": "ms-obras-mas-despliegue",
  "data": {
    "codigoPO": "PO-2026-00412",
    "codigoItemplan": "26-1920000036",
    "montoTotal": 15420.50,
    "estadoNuevo": "EN_APROBACION"
  }
}
```
