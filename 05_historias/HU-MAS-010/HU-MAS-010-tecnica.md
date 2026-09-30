---
id: HU-MAS-010-tecnica
title: Especificación Técnica -- Atención Masiva de Solicitudes de Orden de Compra por GETEC
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-003
  - RN-MAS-023
  - RN-MAS-024
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  file_processing: Apache POI Streaming (SXSSF / SAX)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-MAS-010 -- Especificación Técnica
## Atención Masiva de Solicitudes de Orden de Compra por GETEC

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el microservicio para la ingesta, validación y confirmación masiva de Órdenes de Compra generadas en SAP ERP, reemplazando el controlador legacy `C_registro_oc_solicitud_masivo.php`.
El backend implementa un procesamiento por lotes con streaming en memoria (Apache POI SAX), validación de negocio reactiva, persistencia ACID atómica en PostgreSQL Aurora y emisión de eventos de dominio a través de Kafka MSK.

```
            [ Angular 17+ Client (GETEC) ]
                          │
                          ▼ (HTTPS / Multipart Form)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
            [ ms-mas-despliegue-obras ]
             ├── SolicitudOcMasivaController
             ├── SolicitudOcExcelParser (Streaming SAX)
             ├── SolicitudOcValidationEngine
             └── SolicitudOcAsignacionService
                  │                  │
                  ▼                  ▼
        [ PostgreSQL Aurora ]   [ Kafka MSK Topic ]
        - solicitud_orden_compra  hublean.mas-despliegue.
        - itemplan                orden-compra-atendida.v1
        - po_mano_obra
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-mas-despliegue-obras` | Despliegue en ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/mas-despliegue/solicitudes-oc` | Prefijo estandarizado CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS contra IdP corporativo |
| **Scope Requerido** | `SCOPE_mas-despliegue:solicitud-oc:atender-masivo` | RBAC exclusivo para `ROLE_GETEC` (`planestrategia_controlador`) |
| **Topic Kafka** | `hublean.mas-despliegue.orden-compra-atendida.v1` | Partición por `itemplan`, replicación 3, retención 7 días |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Rollback total de lote en transacción `@Transactional`. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Falla de publicación: Enrutamiento a Outbox pattern en base de datos. | `500 Internal Server Error` |
| **Límite de Heap POI** | `jvm.memory.used < 80%` | Prevención OOM: Si el archivo excede 50MB o 10k filas, descarta con error. | `413 Payload Too Large` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{SolicitudOcMasivaController}: code--> 200:message->Lote pre-procesado o asignado exitosamente.`
2. `{ExcelParserService}: code--> 400:message->El archivo cargado no cumple con la estructura de columnas requerida.`
3. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
4. `{SecurityService}: code--> 403:message->El usuario carece de perfil planestrategia_controlador o scope GETEC.`
5. `{SolicitudValidationEngine}: code--> 422:message->MSG-MAS-030: Tolerancia de costo excedida (> 1.00 PEN).`
6. `{SolicitudValidationEngine}: code--> 409:message->MSG-MAS-031: La Orden de Compra ya se encuentra asignada a otro Itemplan.`
7. `{SolicitudValidationEngine}: code--> 422:message->MSG-MAS-003: Datos obligatorios incompletos en fila procesada.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### 5.1 Endpoint: Exportar Plantilla de Solicitudes Pendientes
* **Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc/formato-exportacion`
* **Produces:** `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* **Seguridad:** `Bearer <JWT>`

### 5.2 Endpoint: Pre-procesar Archivo de Obras
* **Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc/pre-procesar`
* **Consumes:** `multipart/form-data`
* **Produces:** `application/json`
* **Body Form:** `file`: Binary (`.xlsx` / `.xls`, máx. 50 MB)

### 5.3 Endpoint: Confirmar Asignación Masiva
* **Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc/asignar-masivo`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Response 200 OK: Pre-procesamiento de Archivo
```json
{
  "totalFilas": 2,
  "filasValidas": 1,
  "filasConError": 1,
  "detalles": [
    {
      "codigoSolicitud": "2026-06-02586",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoWeb": 2742.14,
      "costoSap": 2742.14,
      "moneda": "PEN",
      "valido": true,
      "observacion": "OK"
    },
    {
      "codigoSolicitud": "2026-06-02587",
      "cesta": "CESTA-88413",
      "ordenCompra": "4500918235",
      "costoWeb": 1500.00,
      "costoSap": 1520.00,
      "moneda": "PEN",
      "valido": false,
      "observacion": "Inconsistencia en Costo SAP: Discrepancia mayor a 1.00 PEN (MSG-MAS-030)"
    }
  ]
}
```

### 6.2 Request Body: Asignación Masiva
```json
{
  "solicitudes": [
    {
      "codigoSolicitud": "2026-06-02586",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoSap": 2742.14
    }
  ]
}
```

### 6.3 Response 200 OK: Asignación Masiva Confirmada
```json
{
  "codigo": "MSG-MAS-SUC-004",
  "mensaje": "Se asignaron exitosamente las Órdenes de Compra a 1 obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA.",
  "totalAtendidas": 1,
  "fechaAtencion": "2026-09-30T15:30:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (Aurora PostgreSQL)** | Tablas `solicitud_orden_compra`, `itemplan`, `po_mano_obra` | Batch update atómico dentro de transacción `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.mas-despliegue.orden-compra-atendida.v1` | Publicación de eventos por cada obra transicionada a `EN OBRA`. | Eventual (Outbox) |
| **S3 Storage** | Bucket temporal | Almacenamiento volátil del archivo Excel durante el procesamiento (TTL 2 horas). | Consistencia fuerte |

---

## 8. Modelo de Datos PostgreSQL DDL

```sql
-- Esquema: mas_despliegue

-- Índices de optimización para validaciones de unicidad y búsqueda de solicitudes
CREATE UNIQUE INDEX IF NOT EXISTS uq_itemplan_orden_compra 
    ON mas_despliegue.itemplan(orden_compra) 
    WHERE orden_compra IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_sol_oc_codigo_solicitud 
    ON mas_despliegue.solicitud_orden_compra(codigo_solicitud);

-- Tabla de Auditoría de Cargas Masivas de Compra
CREATE TABLE IF NOT EXISTS mas_despliegue.auditoria_carga_masiva_oc (
    id_carga BIGSERIAL PRIMARY KEY,
    nombre_archivo VARCHAR(150) NOT NULL,
    total_registros INT NOT NULL,
    registros_exitosos INT NOT NULL,
    registros_fallidos INT NOT NULL,
    usuario_operador VARCHAR(80) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    correlation_id UUID NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador GETEC (Frontend)
    participant API as SolicitudOcMasivaController
    participant Parser as ExcelParserService (SAX)
    participant Engine as SolicitudValidationEngine
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Operador->>API: POST .../solicitudes-oc/pre-procesar (multipart file)
    API->>Parser: parsearExcel(inputStream)
    Parser-->>API: Listado DTO de Filas

    loop Por cada Fila del Archivo
        API->>Engine: validarFila(filaDto)
        Engine->>DB: Consultar solicitud y validar estado PENDIENTE
        Engine->>DB: Validar unicidad de Orden de Compra (RN-MAS-024)
        Engine->>Engine: Evaluar tolerancia de costo PEN/USD (RN-MAS-023)
        Engine-->>API: Fila evaluada (Valida: true / false, Observacion)
    end

    API-->>Operador: 200 OK (Detalle de Pre-visualización)

    Operador->>API: POST .../solicitudes-oc/asignar-masivo {solicitudesValidas}
    
    rect rgb(245, 243, 255)
        Note over API,DB: Transacción Atómica en Lote
        API->>DB: UPDATE solicitud_orden_compra SET estado = 'ATENDIDO', oc = ?, cesta = ?
        API->>DB: UPDATE itemplan SET estado_plan = 'EN OBRA', orden_compra = ?
        API->>DB: UPDATE po_mano_obra SET estado = 'APROBADO', orden_compra = ?
        API->>DB: INSERT INTO auditoria_carga_masiva_oc (...)
    end

    loop Por cada Itemplan transicionado a EN OBRA
        API->>MSK: Publish Event (ORDEN_COMPRA_ATENDIDA)
    end

    API-->>Operador: 200 OK (MSG-MAS-SUC-004: Obras en EN OBRA)
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Eficiencia en Procesamiento de Archivos (FastData / CoE Arquitectura):**
   - Uso obligatorio de parser SAX en modo streaming (`StreamingSheetReader`) para evitar acumular instancias POI en memoria RAM, previniendo micro-pausas por Garbage Collector.
2. **CoE Seguridad y DevSecOps:**
   - Inspección del magic number en cabecera binaria del archivo para asegurar integridad MIME type (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
   - Ejecución con usuario de servicio en base de datos con privilegios mínimos (DML sobre esquema `mas_despliegue`).
3. **CoE Observabilidad:**
   - Publicación de métricas Micrometer: `batch_oc_records_processed_total`, `batch_oc_processing_duration_seconds`.

---

## 11. Quality Gates Técnicos

* [x] Validación de unicidad de Orden de Compra soportada por índice único parcial en PostgreSQL.
* [x] Procesamiento de archivos Excel libre de fugas de memoria y protegido contra ataques Zip-Bomb.
* [x] Contrato OpenAPI 3.0 estructurado con códigos RFC 7807 para errores de fila.
