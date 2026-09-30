---
id: HU-MAS-011-tecnica
title: Especificación Técnica -- Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-010
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-025
  - RN-MAS-026
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  object_storage: Amazon S3
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-MAS-011 -- Especificación Técnica
## Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la liquidación técnico-económica de obras de +Despliegue, desacoplando los controladores legacy `actualizarPo` e `ingresarEvidenciaLiquiTransp`.
El servicio se divide en dos capacidades REST: la actualización transaccional de partidas de Mano de Obra (con recálculo de baremo) y la carga de evidencias digitales hacia Amazon S3, culminando en la promoción atómica a `PRE-LIQUIDADO` y la emisión del evento Kafka correspondiente.

```
                [ Angular 17+ Client (EECC) ]
                              │
                    ┌─────────┴─────────┐
                    │ (Partidas JSON)   │ (Multipart Evidencia)
                    ▼                   ▼
         [ CotizacionPoController ]   [ ObraEvidenciaController ]
                    │                   │
                    └─────────┬─────────┘
                              ▼
                [ ObraLiquidacionService ]
                 ├── PartidaBaremoCalculator
                 ├── S3ObjectStorageClient
                 └── ItemplanTransitionEngine
                      │                  │
                      ▼                  ▼
            [ PostgreSQL Aurora ]   [ Kafka MSK Topic ]
            - po_mano_obra          hublean.mas-despliegue.
            - po_mano_obra_detalle  obra-preliquidada.v1
            - obra_evidencia
            - itemplan
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-mas-despliegue-obras` | Despliegue en ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/mas-despliegue/obras` | Estándar OpenAPI corporativo |
| **Almacenamiento S3** | `s3://hublean-evidencias-prod` | Cifrado KMS, versionamiento activo, Lifecycle 5 años |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS con claims de contrata |
| **Scope Requerido** | `SCOPE_mas-despliegue:obra:liquidar` | RBAC para `ROLE_EECC` |
| **Topic Kafka** | `hublean.mas-despliegue.obra-preliquidada.v1` | Particionado por clave `itemplan`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Rollback de transacción de partidas. | `503 Service Unavailable` |
| **Amazon S3 Client** | `s3.status: UP` | Falla de subida: No se marca evidencia ni avanza de estado. | `502 Bad Gateway` |
| **Kafka MSK Broker** | `kafka.status: UP` | Error de evento: Registro en tabla Outbox para reintento. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{CotizacionPoController}: code--> 200:message->Partidas liquidadas y total recalculado exitosamente.`
2. `{ObraEvidenciaController}: code--> 200:message->Archivo de evidencia subido y obra transicionada a PRE-LIQUIDADO.`
3. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
4. `{SecurityService}: code--> 403:message->El usuario carece de rol ROLE_EECC o no está asignado a la obra.`
5. `{LiquidacionValidator}: code--> 422:message->MSG-MAS-032: El costo final de la PO debe ser mayor a cero.`
6. `{EvidenciaValidator}: code--> 413:message->MSG-MAS-033: El archivo supera el tamaño máximo permitido de 10 MB.`
7. `{EvidenciaValidator}: code--> 415:message->Formato de archivo no soportado (solo ZIP, PDF, Office).`
8. `{OpexValidator}: code--> 409:message->MSG-MAS-034: La obra OPEX posee órdenes de compra de equipos pendientes.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### 5.1 Endpoint: Liquidación de Partidas PO Mano de Obra
* **Ruta:** `PUT /api/v1/mas-despliegue/obras/{itemplan}/pos/{idPo}/partidas-liquidacion`
* **Consumes:** `application/json`
* **Produces:** `application/json`

### 5.2 Endpoint: Carga de Archivo de Evidencias
* **Ruta:** `POST /api/v1/mas-despliegue/obras/{itemplan}/estaciones/{idEstacion}/evidencias`
* **Consumes:** `multipart/form-data`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request: Liquidar Partidas PO MO
```json
{
  "partidas": [
    {
      "codigoPartida": "MO-01-0024",
      "cantidadFinal": 3.00,
      "accion": "ACTUALIZAR"
    },
    {
      "codigoPartida": "MO-02-0010",
      "cantidadFinal": 1.00,
      "accion": "AGREGAR"
    }
  ]
}
```

### 6.2 Response 200 OK: Liquidar Partidas
```json
{
  "codigo": "MSG-MAS-SUC-005",
  "mensaje": "Partidas de PO de Mano de Obra liquidadas exitosamente.",
  "itemplan": "26-1920000015",
  "idPo": "PO-MO-88412",
  "montoInicial": 2742.14,
  "montoFinal": 3120.50,
  "requiereEdicionOc": true
}
```

### 6.3 Response 200 OK: Carga de Evidencias y Transición
```json
{
  "codigo": "MSG-MAS-SUC-005",
  "mensaje": "Evidencias registradas correctamente. Avance de obra al 100%. Obra transicionó a PRE-LIQUIDADO.",
  "itemplan": "26-1920000015",
  "nuevoEstado": "PRE-LIQUIDADO",
  "porcentajeAvance": 100,
  "s3Key": "evidencias/mas-despliegue/26-1920000015-1.zip",
  "fechaRegistro": "2026-09-30T16:00:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Amazon S3** | Bucket `hublean-evidencias-prod` | `PutObject` con metadatos y hash SHA-256. | Fuerte (S3 Read-After-Write) |
| **Aurora PostgreSQL** | Tablas `po_mano_obra`, `obra_evidencia`, `itemplan` | Transacción atómica `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `obra-preliquidada.v1` | Evento de dominio publicado tras confirmación completa. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL

```sql
-- Esquema: mas_despliegue

CREATE TABLE IF NOT EXISTS mas_despliegue.obra_evidencia (
    id_evidencia BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL REFERENCES mas_despliegue.itemplan(itemplan),
    id_estacion INT NOT NULL,
    nombre_archivo_original VARCHAR(255) NOT NULL,
    s3_key VARCHAR(500) NOT NULL,
    content_type VARCHAR(100) NOT NULL,
    tamanio_bytes BIGINT NOT NULL,
    sha256_hash VARCHAR(64) NOT NULL,
    usuario_registro VARCHAR(80) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_evidencia_itemplan 
    ON mas_despliegue.obra_evidencia(itemplan);

-- Detalle de partidas liquidadas en PO
ALTER TABLE mas_despliegue.po_mano_obra
    ADD COLUMN IF NOT EXISTS costo_final_mo NUMERIC(14, 4) NULL,
    ADD COLUMN IF NOT EXISTS flg_discrepancia_oc BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS fecha_liquidacion TIMESTAMP WITH TIME ZONE NULL;

ALTER TABLE mas_despliegue.itemplan
    ADD COLUMN IF NOT EXISTS flg_solicitud_edic INT NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS porcentaje_avance INT NOT NULL DEFAULT 0;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Contratista EECC (Frontend)
    participant API as ObraLiquidacionController
    participant S3 as Amazon S3 Client
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Contrata->>API: PUT .../partidas-liquidacion {partidas}
    API->>DB: Validar y actualizar detalle PO Mano de Obra
    API->>DB: Recalcular Costo Final MO con Baremo
    DB-->>API: Total Final: S/ 3,120.50 (Discrepancia detectada)
    API-->>Contrata: 200 OK (PO Liquidada)

    Contrata->>API: POST .../evidencias (multipart file ZIP)
    API->>API: Validar formato, peso <= 10 MB y hash SHA-256
    API->>S3: PutObject(s3Key: 26-1920000015-1.zip)
    S3-->>API: 200 OK (S3 ETag)

    rect rgb(245, 243, 255)
        Note over API,DB: Transacción Atómica de Cierre
        API->>DB: INSERT INTO obra_evidencia (...)
        API->>DB: UPDATE itemplan SET estado_plan = 'PRE-LIQUIDADO', porcentaje_avance = 100
        API->>DB: UPDATE po_mano_obra SET estado = 'LIQUIDADO'
    end

    API->>MSK: Publish Event (OBRA_PRELIQUIDADA)
    API-->>Contrata: 200 OK (MSG-MAS-SUC-005: Obra en PRE-LIQUIDADO)
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Gestión Segura de Objetos en S3:**
   - Cifrado en reposo server-side `aws:kms` con clave administrada por el cliente (CMK).
   - Generación de pre-signed URLs con expiración de 15 minutos para descargas controladas en auditoría.
2. **CoE Seguridad y DevSecOps:**
   - Escaneo antimalware en bucket S3 mediante Amazon GuardDuty para archivos subidos.
   - Cero trust en cabeceras HTTP; validación de permisos a nivel de token JWT y membresía contractual.
3. **CoE Observabilidad:**
   - Métricas de duración de subida S3 y recálculo de baremo en Micrometer.

---

## 11. Quality Gates Técnicos

* [x] S3 multipart upload configurado con control estricto de cuotas y hashes SHA-256.
* [x] Cálculo de baremo financiero ejecutado con precisión `BigDecimal(14, 4)`.
* [x] Transición a `PRE-LIQUIDADO` condicionada al commit exitoso en BD y S3.
