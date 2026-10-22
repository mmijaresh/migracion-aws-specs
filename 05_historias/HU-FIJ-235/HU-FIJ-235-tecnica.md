---
id: HU-FIJ-235
title: "Especificación Técnica: Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-235 — Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre

## 1. Alcance General y Propósito del Componente

La presente especificación técnica norma la arquitectura Cloud-Native de los servicios backend y componentes frontend encargados de proveer la inspección profunda de obras macro (hijos, órdenes de compra y bitácoras de movimientos y firmas) y la transacción de **cancelación controlada con doble candado operativo** en el dominio **Fija** y bounded context **Obras Públicas** (`HL-133`).

El sistema reemplaza las funciones legacy `hijosItemMadre`, `openModalLogOP`, `openModalLogOcObraPub` y `cancelarIPM` del controlador `controllers/cf_itemplan_madre/C_bandeja_consulta.php`, consolidándolas en el microservicio `fija-obras-publicas-service` bajo **Spring Boot 3 (Java 21 LTS)**, base de datos relacional **PostgreSQL 15+ en Amazon Aurora Serverless v2**, mensajería asíncrona mediante **Apache Kafka (AWS MSK)** e integración transaccional hacia **SAP ERP**.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-obras-publicas-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Broker de Eventos:** Amazon Managed Streaming for Apache Kafka (AWS MSK).
  * Topic: `fija.obras-publicas.itemplan-madre-cancelado.v1` (Particiones: 3, Replicación: 3, Retención: 7 días).
* **Almacenamiento de Archivos:** Amazon S3 (`s3-fija-obras-publicas-docs-prod`).
* **Gestor de Identidad y Seguridad:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Trazabilidad Distribuida:** AWS X-Ray y OpenTelemetry SDK.

### Variables de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    cancelacion:
      require-all-children-cancelled: true
      block-on-active-oc: true
    documentos:
      max-file-size-mb: 40
      allowed-extensions: "xls,xlsx"
kafka:
  topics:
    itemplan-madre-cancelado: "fija.obras-publicas.itemplan-madre-cancelado.v1"
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.obras_publicas` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 3000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica de lectura. |
| `kafka.msk.cluster` | `KafkaHealthIndicator` | `UP` | Pérdida de conectividad con brokers MSK. (Severidad: Alta). | Almacenar transacciones en tabla Outbox local. |
| `sap.erp.client` | `SapClientHealthIndicator` | `UP` | Timeout en gateway SAP RFC/REST > 5000 ms. (Severidad: Alta). | Encolar solicitud de anulación en cola de reintentos DLQ. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El proceso de cancelación e inspección técnica opera bajo el principio de verificación preventiva e integridad referencial:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /validar-cancelacion}} \text{Spring Boot 3} \xrightarrow{\text{Dual Lock Check}} \text{Aurora DB}$$
$$\text{Cliente Angular 18} \xrightarrow{\text{POST /cancelar}} \text{@Transactional} \begin{cases} \text{UPDATE itemplan\_madre (CANCELADO)} \\ \text{INSERT solicitud\_orden\_compra (Tipo 4 SAP)} \\ \text{PUBLISH Kafka Event (Outbox Pattern)} \end{cases}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Bloqueo Hijos Activos`: code--> `409`:message->`MSG-FIJ-694: No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!`
* `Bloqueo OC Pendiente`: code--> `409`:message->`MSG-FIJ-693: No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención.`
* `Validación Parámetros`: code--> `400`:message->`MSG-FIJ-695: Debe seleccionar un motivo e ingresar un comentario para cancelar el ItemPlan Madre.`
* `Cancelación Conforme`: code--> `200`:message->`MSG-FIJ-696: El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC.`

---

## 5. Matriz de Endpoints y Parámetros

| Endpoint | Método | Seguridad / Scope | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/obras-publicas/itemplan-madre/{id}/validar-cancelacion` | `GET` | `fija:consulta_itemplan_madre:cancel` | Pre-flight check de doble candado: verifica si todos los hijos están cancelados y si existen OC activas. |
| `/api/v1/obras-publicas/itemplan-madre/{id}/cancelar` | `POST` | `fija:consulta_itemplan_madre:cancel` | Transacción atómica de cancelación, registro de anulación ante SAP y emisión de evento Kafka. |
| `/api/v1/obras-publicas/itemplan-madre/{id}/hijos` | `GET` | `fija:consulta_itemplan_madre:read` | Retorna el listado paginado de obras hijas vinculadas y consolidado de partidas MO/MAT. |
| `/api/v1/obras-publicas/itemplan-madre/{id}/log-oc` | `GET` | `fija:consulta_itemplan_madre:read` | Retorna el historial de solicitudes de OC tramitadas con causales de quiebre o rechazo. |
| `/api/v1/obras-publicas/itemplan-madre/{id}/log-movimientos` | `GET` | `fija:consulta_itemplan_madre:read` | Retorna las líneas de tiempo de cambios de estado y las 4 firmas de certificación. |

---

## 6. Esquema de Payloads JSON

### 6.1 Pre-Flight Check: GET /validar-cancelacion (HTTP 200 OK)

```json
{
  "itemplanMadre": "M-26-08-067",
  "elegibleCancelacion": true,
  "hijosTotal": 3,
  "hijosCancelados": 3,
  "solicitudesOcActivas": 0,
  "requiereAnulacionSap": true
}
```

### 6.2 Pre-Flight Check: Error por Hijos Activos (HTTP 409 Conflict - `RN-FIJ-020`)

```json
{
  "timestamp": "2026-10-19T23:25:00Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-FIJ-694",
  "message": "No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!",
  "detalles": {
    "hijosActivos": [
      { "itemplan": "26-00123-01", "estado": "En Obra" }
    ]
  }
}
```

### 6.3 Pre-Flight Check: Error por Solicitud OC Pendiente (HTTP 409 Conflict - `RN-FIJ-020`)

```json
{
  "timestamp": "2026-10-19T23:25:00Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-FIJ-693",
  "message": "No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención.",
  "detalles": {
    "solicitudOcId": "SOL-2026-00451",
    "tipoSolicitud": "EDICION_OC",
    "estado": "PENDIENTE"
  }
}
```

### 6.4 Request: POST /cancelar (HTTP POST)

```json
{
  "idMotivo": 12,
  "comentario": "Se cancela obra por modificación de traza municipal y desistimiento de la entidad solicitante"
}
```

### 6.5 Response 200 OK: POST /cancelar (Cancelación Confirmada)

```json
{
  "itemplanMadre": "M-26-08-067",
  "estado": "CANCELADO",
  "anulacionOcGenerada": true,
  "codigoSolicitudAnulacion": "SOL-ANUL-2026-0089",
  "code": "MSG-FIJ-696",
  "message": "El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."
}
```

---

## 7. Matriz de Sincronización e Integraciones

| Canal / Entidad | Modo | Protocolo | Propósito y Criterio de Consistencia |
|---|:---:|:---:|---|
| `itemplan_madre` | Síncrono | JDBC / PostgreSQL | Conmutación del estado a `CANCELADO` y estampa de modificación. |
| `solicitud_orden_compra_madre` | Síncrono | JDBC / PostgreSQL | Generación de solicitud de anulación Tipo 4 ante SAP ERP. |
| `bitacora_cancelacion_madre` | Síncrono | JDBC / PostgreSQL | Registro de auditoría inmutable (`RN-GLO-002`). |
| `Kafka MSK` | Asíncrono | Kafka Producer / Outbox | Notificación a subsistemas downstream (`itemplan-madre-cancelado.v1`). |
| `SAP ERP Gateway` | Asíncrono | RFC / REST | Tramitación de anulación de compromisos presupuestales en SAP. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Tabla de Bitácora Inmutable de Cancelaciones de ItemPlan Madre
CREATE TABLE IF NOT EXISTS fija_obras_publicas.bitacora_cancelacion_madre (
    id_cancelacion BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL REFERENCES fija_obras_publicas.itemplan_madre(itemplan_madre),
    id_motivo INT NOT NULL,
    motivo VARCHAR(150) NOT NULL,
    comentario TEXT NOT NULL,
    usuario_cancelacion VARCHAR(100) NOT NULL,
    perfil_usuario VARCHAR(100) NOT NULL,
    ip_origen VARCHAR(45) NOT NULL,
    solicitud_anulacion_oc VARCHAR(50),
    fecha_cancelacion TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_bitacora_canc_ipm ON fija_obras_publicas.bitacora_cancelacion_madre(itemplan_madre);

-- Tabla de Trazabilidad Histórica de Estados (Log OP)
CREATE TABLE IF NOT EXISTS fija_obras_publicas.log_itemplan_madre_estado (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL,
    estado_anterior VARCHAR(30) NOT NULL,
    estado_nuevo VARCHAR(30) NOT NULL,
    usuario VARCHAR(100) NOT NULL,
    fecha_transicion TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    comentarios TEXT
);

CREATE INDEX IF NOT EXISTS idx_log_ipm_estado ON fija_obras_publicas.log_itemplan_madre_estado(itemplan_madre);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Frontend Angular (HubLean)
    participant Gateway as API Gateway (Kong / AWS)
    participant Backend as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL
    participant Kafka as Apache Kafka (MSK)
    participant SAP as SAP ERP Gateway

    Note over Gestor,SAP: Fase 1: Pre-Flight Check de Doble Candado
    Gestor->>UI: Clic en ícono rojo de cancelar en fila Registrado
    UI->>Gateway: GET /api/v1/obras-publicas/itemplan-madre/{id}/validar-cancelacion
    Gateway->>Backend: Validar token JWT y scope fija:consulta_itemplan_madre:cancel
    Backend->>DB: Consultar si existen hijos con estado != 'CANCELADO'
    Backend->>DB: Consultar si existen solicitudes OC activas fuera de quiebre
    
    alt Existen Hijos Activos
        DB-->>Backend: count(hijos_activos) > 0
        Backend-->>UI: HTTP 409 Conflict (MSG-FIJ-694)
        UI-->>Gestor: Toast bloqueante: "No puede cancelar porque tiene hijos sin cancelar!!"
    else Existe Solicitud OC Pendiente
        DB-->>Backend: count(solicitudes_pendientes) > 0
        Backend-->>UI: HTTP 409 Conflict (MSG-FIJ-693)
        UI-->>Gestor: Toast bloqueante: "Solicitud de OC pendiente de atención"
    else Doble Candado Conforme (Elegible)
        Backend-->>UI: HTTP 200 OK { elegibleCancelacion: true }
        UI-->>Gestor: Abre modal mdlCancelarItemplanMadre (Motivo y Comentario)
        
        Note over Gestor,SAP: Fase 2: Confirmación y Transacción Atómica
        Gestor->>UI: Selecciona motivo, ingresa sustento y presiona Confirmar
        UI->>Gateway: POST /api/v1/obras-publicas/itemplan-madre/{id}/cancelar
        Gateway->>Backend: Enrutar petición autenticada
        
        rect rgb(20, 25, 40)
            Note over Backend,DB: Transacción Atómica @Transactional
            Backend->>DB: UPDATE itemplan_madre SET estado = 'CANCELADO', fecha_modificacion = NOW()
            Backend->>DB: INSERT INTO bitacora_cancelacion_madre (...)
            Backend->>DB: INSERT INTO log_itemplan_madre_estado (...)
            opt Tenía Orden de Compra Aprobada
                Backend->>DB: INSERT INTO solicitud_orden_compra_madre (tipo = 4, estado = 'PENDIENTE')
                Backend->>SAP: Enviar Solicitud Anulación Tipo 4
            end
            Backend->>Kafka: Publicar fija.obras-publicas.itemplan-madre-cancelado.v1
        end
        
        Backend-->>Gateway: HTTP 200 OK (MSG-FIJ-696)
        Gateway-->>UI: HTTP 200 OK
        UI-->>Gestor: Notificación de éxito MSG-FIJ-696 y actualiza fila a CANCELADO (4 botones)
    end
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API & Transaccionalidad:** Cumplimiento de idempotencia en peticiones de cancelación, control de errores mediante estándar RFC 7807 (`ProblemDetail`) y uso de Outbox Pattern para garantizar consistencia eventual entre base de datos y Kafka MSK.
* **CoE Seguridad & DevSecOps:**
  * Control estricto SoD: roles de contratista (`TERRITORIO_INGENIERIA_CONTRATAS`) tienen bloqueado el endpoint de cancelación en API Gateway y en método Spring con `@PreAuthorize`.
  * Sanitización de texto en comentarios de cancelación contra inyecciones XSS y SQL.
* **CoE Observabilidad:**
  * Métricas personalizadas en Micrometer: `fija_obras_publicas_cancelaciones_total` etiquetadas por motivo y usuario.
  * Trazabilidad distribuida con OpenTelemetry propagando `traceId` hacia eventos Kafka y registros de auditoría.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contratos OpenAPI definidos para validación previa y cancelación atómica.
  - [x] DDL de PostgreSQL Aurora diseñado para bitácoras inmutables de auditoría.
  - [x] Diagrama de secuencia E2E con participantes Cloud, DB, Kafka y SAP.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias (JUnit 5 + Mockito) $\ge 85\%$.
  - [ ] Pruebas de integración de doble candado validadas en Testcontainers.
  - [ ] Análisis SonarQube con 0 vulnerabilidades bloqueantes o críticas.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
