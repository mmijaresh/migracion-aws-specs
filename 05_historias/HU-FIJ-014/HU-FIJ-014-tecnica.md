---
id: HU-FIJ-014
title: "Especificación Técnica: Formalización de Obra, Sustentos (40 MB), Código Itemplan y Bifurcación"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-014 — Especificación Técnica: Formalización de Obra y Bifurcación de Estados

> **Microservicio:** `ms-obras-fija`  
> **Bounded Context:** `gestion_obras`

---

## 1. Stack Tecnológico

| Capa | Tecnología |
| :--- | :--- |
| Frontend | Angular 17+ / Reactive Forms / Ngx-Dropzone / Tailwind |
| Backend | Spring Boot 3 / Java 21 / Spring Data JPA / AWS SDK S3 |
| Storage Binarios | Amazon S3 (Bucket cifrado SSE-KMS, lifecycle 7 años) |
| Base de Datos | PostgreSQL 15+ (Amazon Aurora Multi-AZ) |
| Event Streaming | Apache MSK (Kafka 3.5+) |
| Autenticación | OAuth2 / JWT Bearer con Spring Security |

---

## 2. Contratos REST OpenAPI

```http
POST /api/v1/fija/itemplans
Authorization: Bearer {JWT}
Content-Type: multipart/form-data

Partes del Request:
- data: application/json (ItemplanRegistroRequestDTO)
  {
    "proyectoId": 1,
    "subproyectoId": 42,
    "centralId": 105,
    "eeccId": 1,
    "empresaElectricaId": 2,
    "indicador": "5655",
    "nombrePlan": "5655 - LINCE",
    "requiereCotizacion": false,
    "latitud": -12.086400,
    "longitud": -77.032500,
    "fechaInicio": "2026-10-01",
    "fase": 2026
  }
- file: application/octet-stream (Max 40 MB)

Response:
→ 201 Created: ItemplanCreadoResponseDTO
  {
    "itemplan": "26-3510900001",
    "estadoInicial": "PRE-REGISTRO",
    "mensaje": "MSG-FIJ-038",
    "createdAt": "2026-09-17T15:00:00Z"
  }
→ 413 Payload Too Large: MSG-FIJ-038C ("Archivo de sustento excede 40 MB")
→ 409 Conflict: MSG-FIJ-023 ("Cupo preventivo agotado")
```

---

## 3. Modelo Relacional y DDL (PostgreSQL Aurora)

```sql
CREATE SEQUENCE seq_itemplan_correlativo START 1 INCREMENT 1;

CREATE TABLE itemplans_fija (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(15) NOT NULL UNIQUE, -- Formato YY-XXXXXXXXXX
    proyecto_id BIGINT NOT NULL,
    subproyecto_id BIGINT NOT NULL,
    central_id INT NOT NULL,
    zonal_id INT NOT NULL,
    eecc_id INT NOT NULL,
    empresa_electrica_id INT,
    indicador VARCHAR(50) NOT NULL,
    nombre_plan VARCHAR(255) NOT NULL,
    requiere_cotizacion BOOLEAN DEFAULT FALSE,
    latitud NUMERIC(10, 7) NOT NULL,
    longitud NUMERIC(10, 7) NOT NULL,
    fase INT NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_prevista DATE NOT NULL,
    estado VARCHAR(30) NOT NULL,
    sustento_s3_url VARCHAR(500) NOT NULL,
    sustento_s3_size BIGINT NOT NULL CHECK (sustento_s3_size <= 41943040), -- 40 MB
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(80) NOT NULL
);

CREATE INDEX idx_itemplans_fija_lookup ON itemplans_fija(itemplan, subproyecto_id, estado);
```

---

## 4. Eventos Asíncronos (Apache MSK)

**Topic:** `pe.com.telefonica.fija.obra.registrada.v1`  
**Payload (CloudEvents 1.0 JSON):**

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.fija.obra.registrada",
  "source": "/ms-obras-fija",
  "id": "f9a1b2c3-4d5e-6f7a-8b9c-0123456789ab",
  "time": "2026-09-17T15:00:00Z",
  "datacontenttype": "application/json",
  "data": {
    "itemplan": "26-3510900001",
    "subproyectoId": 42,
    "estadoInicial": "PRE-REGISTRO",
    "fase": 2026,
    "eeccId": 1,
    "usuario": "aguerrero"
  }
}
```

---

## 5. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-obras-fija
    participant S3 as Amazon S3
    participant DB as PostgreSQL Aurora
    participant MSK as Apache MSK

    Gestor->>UI: Adjunta sustento (25 MB) y presiona "Guardar e Iniciar Obra"
    UI->>UI: Validar archivo <= 40 MB
    UI->>GW: POST /api/v1/fija/itemplans (multipart/form-data)
    GW->>MS: Validar token JWT RBAC
    MS->>S3: Upload archivo a s3://telefonica-fija-sustentos/2026/...
    MS->>MS: Generar código YY-XXXXXXXXXX y evaluar bifurcación (RN-FIJ-038)
    MS->>DB: INSERT INTO itemplans_fija con estado inicial
    MS->>DB: UPDATE subproyecto_fases_fija SET cantidad_registrada = cantidad_registrada + 1
    MS->>MSK: Publicar evento pe.com.telefonica.fija.obra.registrada
    DB-->>MS: Commit
    MS-->>UI: 201 Created { itemplan: "26-3510900001", estadoInicial: "PRE-REGISTRO" }
    UI-->>Gestor: Despliega MSG-FIJ-038 con código y estado emitido
```
