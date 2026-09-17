---
id: HU-FIJ-018
title: "Especificación Técnica: Motor de Tipificación Operativa O&M y Reglas de Cotización"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-041
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-018 — Especificación Técnica: Motor de Tipificación O&M y Reglas de Cotización

> **Microservicio Target:** `ms-obras-fija`  
> **Bounded Context:** `operaciones_mantenimiento`

---

## 1. Stack Tecnológico

| Componente | Definición Tecnológica |
| :--- | :--- |
| **Frontend** | Angular 17+ / FormBuilder / ngx-dropzone / Tailwind CSS |
| **Backend** | Spring Boot 3.2+ / Java 21 LTS / Spring Cloud AWS 3.x (S3Client) |
| **Almacenamiento de Archivos** | Amazon S3 con cifrado KMS (`aws:kms`) y políticas de inmutabilidad |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora Serverless v2 Multi-AZ) |
| **Event Streaming** | Apache MSK (Kafka 3.5+) / CloudEvents v1.0 |

---

## 2. Contratos REST (OpenAPI 3.0)

### 2.1 Cálculo Automático de Tarifas de Rutas

```http
POST /api/v1/fija/oim/rutas/calcular-presupuesto
Authorization: Bearer {JWT}
Content-Type: application/json

{
  "subproyectoId": 505,
  "eeccId": 12,
  "cantidadRutas": 4
}
```

#### Respuesta `200 OK`:
```json
{
  "partidaMo": "23109-6",
  "costoUnitarioMo": 350.00,
  "cantidadRutas": 4,
  "totalManoObra": 1400.00,
  "totalMateriales": 520.00,
  "costoTotalEstimado": 1920.00,
  "moneda": "PEN"
}
```

### 2.2 Carga de Expediente de Cotización PDF (Multipart)

```http
POST /api/v1/fija/oim/itemplans/{itemplan}/cotizacion
Authorization: Bearer {JWT}
Content-Type: multipart/form-data

Partes del Request:
- file: binary (cotizacion.pdf, max 25 MB)
- metadata: application/json
  {
    "montoCotizado": 4850.50,
    "moneda": "PEN",
    "eeccId": 10,
    "observaciones": "Reparación de cable FO troncal 48 hilos cortado por maquinaria pesada"
  }
```

#### Respuesta `201 Created`:
```json
{
  "id": 8421,
  "itemplan": "26-00045124",
  "archivoS3Key": "oim/cotizaciones/26-00045124/cotizacion_rev1.pdf",
  "hashSha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "montoCotizado": 4850.50,
  "fechaCarga": "2026-09-17T10:15:30Z"
}
```

---

## 3. Modelo de Datos DDL (PostgreSQL Aurora)

```sql
-- Tipificación operativa del Itemplan O&M
CREATE TYPE tipo_operativo_oim_enum AS ENUM ('ESPECIAL', 'RUTAS', 'ORDINARIO');

CREATE TABLE itemplan_oim_detalle (
    itemplan VARCHAR(15) PRIMARY KEY,
    tipo_operativo tipo_operativo_oim_enum NOT NULL,
    cantidad_rutas INT,
    monto_mano_obra NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_materiales NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    costo_total NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    requiere_cotizacion BOOLEAN NOT NULL DEFAULT FALSE,
    cotizacion_aprobada BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Expedientes digitales de cotizaciones O&M
CREATE TABLE cotizaciones_oim_archivos (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL REFERENCES itemplan_oim_detalle(itemplan),
    s3_key VARCHAR(255) NOT NULL,
    nombre_archivo VARCHAR(150) NOT NULL,
    peso_bytes BIGINT NOT NULL,
    sha256_hash VARCHAR(64) NOT NULL,
    monto_cotizado NUMERIC(14,2) NOT NULL,
    usuario_carga VARCHAR(80) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_cotizaciones_itemplan ON cotizaciones_oim_archivos(itemplan);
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
    participant S3 as Amazon S3
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    alt Proyecto Especial (Daños / Cortes)
        Gestor->>UI: Adjunta archivo cotizacion.pdf y confirma alta
        UI->>GW: POST /api/v1/fija/oim/itemplans/{id}/cotizacion (multipart)
        GW->>MS: Forward multipart request
        MS->>MS: Validar extensión PDF y calcular SHA-256
        MS->>S3: PutObject(bucket, key, fileStream)
        S3-->>MS: 200 OK (ETag confirmada)
        MS->>DB: INSERT INTO cotizaciones_oim_archivos (...)
        MS->>DB: UPDATE itemplan_oim_detalle SET cotizacion_aprobada = TRUE
        MS->>MSK: Publicar pe.com.telefonica.fija.oim.cotizacion-adjunta
        MS-->>UI: 201 Created
        UI-->>Gestor: Confirmación de carga exitosa
    else Rutas de Mantenimiento
        Gestor->>UI: Ingresa Cantidad de Rutas (ej. 4)
        UI->>GW: POST /api/v1/fija/oim/rutas/calcular-presupuesto
        GW->>MS: Forward request
        MS->>MS: Calcular importe MO (Partida 23109-6) y materiales
        MS-->>UI: 200 OK con totales calculados
        UI-->>Gestor: Presenta liquidación en pantalla
    end
```
