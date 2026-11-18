---
id: HU-MAS-010
title: "Especificación Técnica: Atención Masiva en Lote de Creación de Orden de Compra CAPEX"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-11-18
---

# HU-MAS-010 -- Especificación Técnica: Atención Masiva en Lote de Creación de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-CRE`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md)

---

## 1. Alcance General y Arquitectura Cloud Target

El componente implementa la solución Cloud-Native para la sub-consola administrativa de importación, pre-validación y atención masiva de solicitudes de creación de Orden de Compra (OC) para proyectos financiados con presupuesto de capital (**CAPEX**) en Más Despliegue.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / File Dropzone)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / @Transactional| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents / Async Event| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
    MS -->|Outbound Webhook / HTTP| SitesInv["Sites Inventory Service<br>(Desmontaje / Baja de Sitio)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Arquitectura modular con Standalone Components, Reactive Forms y Angular Signals. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de memoria heap. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de cambio de estado de obra bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_creacion`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con atribución de supervisión técnica.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_creacion')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/creaciones/atender-lote")
public ResponseEntity<RespuestaAtencionLoteDTO> atenderLoteCreacion(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudAtencionLoteDTO request) {
    // Procesamiento transaccional
}
```

---

## 3. Matriz de Endpoints REST (OpenAPI 3.0 Contract)

| Método | Ruta Endpoint | Descripción y Función Técnica | Código HTTP Éxito | Códigos HTTP Error |
|---|---|---|:---:|:---:|
| `GET` | `/api/v1/mas-despliegue/orden-compra/creaciones/formato` | Genera y descarga el archivo plantilla Excel `solicitud_oc.xls` con cabeceras protegidas. | `200 OK` (binary/octet-stream) | `401`, `403` |
| `POST` | `/api/v1/mas-despliegue/orden-compra/creaciones/pre-validar` | Recibe el archivo multipart Excel ($\le 5\text{ MB}$), parsea celdas y valida en memoria las reglas `RN-MAS-023` y `RN-MAS-024`. | `200 OK` (JSON) | `400`, `401`, `403`, `422` |
| `POST` | `/api/v1/mas-despliegue/orden-compra/creaciones/atender-lote` | Ejecuta la transacción atómica `@Transactional` para actualizar solicitudes, promover obras a `EN OBRA` y disparar integraciones. | `200 OK` (JSON) | `400`, `401`, `403`, `409`, `500` |

---

## 4. Payloads JSON Representativos

### 4.1 Endpoint Pre-Validación (`POST .../pre-validar`)
#### Respuesta Exitosa (HTTP 200 OK):
```json
{
  "timestamp": "2026-11-11T14:30:00Z",
  "codigoRespuesta": "MSG-MAS-CRE-VAL-001",
  "resumen": {
    "totalRegistros": 3,
    "totalValidos": 2,
    "totalObservados": 1
  },
  "filas": [
    {
      "filaIndice": 1,
      "codigoSolicitud": "SOC-2026-000123",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoSap": 12500.50,
      "costoWeb": 12500.00,
      "moneda": "PEN",
      "diferenciaCosto": 0.50,
      "estadoFila": "VALIDO",
      "observacion": "OK",
      "aptoParaProcesar": true
    },
    {
      "filaIndice": 2,
      "codigoSolicitud": "SOC-2026-000124",
      "cesta": "CESTA-88413",
      "ordenCompra": "4500918235",
      "costoSap": 8500.00,
      "costoWeb": 8200.00,
      "moneda": "USD",
      "diferenciaCosto": 300.00,
      "estadoFila": "VALIDO",
      "observacion": "OK - EXENCION_USD",
      "aptoParaProcesar": true
    },
    {
      "filaIndice": 3,
      "codigoSolicitud": "SOC-2026-000125",
      "cesta": "CESTA-88414",
      "ordenCompra": "4500918236",
      "costoSap": 15000.00,
      "costoWeb": 14500.00,
      "moneda": "PEN",
      "diferenciaCosto": 500.00,
      "estadoFila": "OBSERVADO",
      "observacion": "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO",
      "aptoParaProcesar": false
    }
  ]
}
```

### 4.2 Endpoint Atender Lote (`POST .../atender-lote`)
#### Request Body:
```json
{
  "loteId": "LOT-20261111-0091",
  "solicitudes": [
    {
      "codigoSolicitud": "SOC-2026-000123",
      "cesta": "CESTA-88412",
      "ordenCompra": "4500918234",
      "costoSap": 12500.50
    },
    {
      "codigoSolicitud": "SOC-2026-000124",
      "cesta": "CESTA-88413",
      "ordenCompra": "4500918235",
      "costoSap": 8500.00
    }
  ]
}
```

#### Response Exitosa (HTTP 200 OK):
```json
{
  "timestamp": "2026-11-11T14:32:10Z",
  "codigoRespuesta": "MSG-MAS-SUC-004",
  "mensaje": "Se asignaron exitosamente las Órdenes de Compra a 2 obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA.",
  "totalAtendidas": 2,
  "obrasAfectadas": [
    {
      "itemplan": "26-1920000045",
      "codigoSolicitud": "SOC-2026-000123",
      "ordenCompra": "4500918234",
      "nuevoEstadoPlan": "EN OBRA",
      "posicion": 1,
      "notificacionSitesInventory": false
    },
    {
      "itemplan": "26-1920000046",
      "codigoSolicitud": "SOC-2026-000124",
      "ordenCompra": "4500918235",
      "nuevoEstadoPlan": "EN OBRA",
      "posicion": 1,
      "notificacionSitesInventory": true
    }
  ]
}
```

#### Response Error - Bloqueo de Unicidad OC (HTTP 409 Conflict):
```json
{
  "timestamp": "2026-11-11T14:33:00Z",
  "status": 409,
  "error": "Conflict",
  "codigoError": "MSG-MAS-CRE-004",
  "mensaje": "LA OC YA SE ENCUENTRA EN UN ITEMPLAN",
  "detalles": {
    "ordenCompra": "4500918234",
    "itemplanExistente": "25-1820000999"
  },
  "path": "/api/v1/mas-despliegue/orden-compra/creaciones/atender-lote"
}
```

---

## 5. Modelo Relacional y DDL PostgreSQL

```sql
-- 1. Tabla de Solicitudes de Orden de Compra (CAPEX)
CREATE TABLE IF NOT EXISTS solicitud_orden_compra (
    id BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(20) NOT NULL UNIQUE,
    tipo_solicitud INT NOT NULL DEFAULT 1, -- 1: Creación, 2: Edición, 3: Certificación, 4: Anulación
    estado INT NOT NULL DEFAULT 1,         -- 1: Pendiente, 2: Atendido, 3: Cancelado, 4: Espera
    cesta VARCHAR(20),
    orden_compra VARCHAR(10),
    costo_sap NUMERIC(15,2),
    flg_presupuesto_oc INT DEFAULT 0,     -- 0: Normal, 1/2/3: Quiebre activo
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_valida VARCHAR(50),
    fecha_valida TIMESTAMP WITH TIME ZONE,
    version INT NOT NULL DEFAULT 0,
    CONSTRAINT chk_longitud_oc CHECK (orden_compra IS NULL OR LENGTH(orden_compra) = 10)
);

-- Índices de consulta de unicidad y estado
CREATE INDEX IF NOT EXISTS idx_sol_oc_codigo ON solicitud_orden_compra (codigo_solicitud);
CREATE INDEX IF NOT EXISTS idx_sol_oc_orden_compra ON solicitud_orden_compra (orden_compra) WHERE orden_compra IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_sol_oc_estado ON solicitud_orden_compra (estado, tipo_solicitud);

-- 2. Tabla Maestro de Obras (Fragmento de Atributos Impactados)
-- planobra: Al atenderse la creación de OC, transiciona a idEstadoPlan = 3 (EN OBRA)
-- y fija invariable posicion = 1 (RN-MAS-016).
ALTER TABLE planobra ADD COLUMN IF NOT EXISTS posicion INT DEFAULT 1;
ALTER TABLE planobra ADD COLUMN IF NOT EXISTS estado_sol_oc VARCHAR(20);
ALTER TABLE planobra ADD COLUMN IF NOT EXISTS orden_compra VARCHAR(10);
ALTER TABLE planobra ADD COLUMN IF NOT EXISTS cesta VARCHAR(20);

-- Constraint de unicidad global de Orden de Compra sobre obras activas (RN-MAS-024)
CREATE UNIQUE INDEX IF NOT EXISTS uq_planobra_orden_compra_activa 
ON planobra (orden_compra) 
WHERE orden_compra IS NOT NULL AND idEstadoPlan NOT IN (6, 10); -- Excluye Anulados/Cancelados

-- 3. Tabla Bitácora de Auditoría Transaccional RPA/Masivo
CREATE TABLE IF NOT EXISTS log_seguimiento_sol_oc_rpa (
    id BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(20) NOT NULL,
    itemplan VARCHAR(20) NOT NULL,
    tipo_accion VARCHAR(50) NOT NULL, -- 'ATENCION MASIVA CREACION'
    orden_compra VARCHAR(10),
    costo_sap NUMERIC(15,2),
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    payload_resumen JSONB
);
```

---

## 6. Sincronización y Eventos Asíncronos Kafka / Webhooks

### 6.1 Evento Kafka: Creación Atendida
* **Tópico:** `telecom.mas-despliegue.orden-compra.creacion-atendida.v1`
* **Partition Key:** `itemplan`
* **Esquema CloudEvents 1.0 JSON:**
```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.mas.ordencompra.creacion_atendida",
  "source": "/servicios/ms-obras-mas-despliegue",
  "id": "evt-771a-49b2-a42e-190284719283",
  "time": "2026-11-11T14:32:10Z",
  "datacontenttype": "application/json",
  "data": {
    "itemplan": "26-1920000045",
    "codigoSolicitud": "SOC-2026-000123",
    "ordenCompra": "4500918234",
    "cesta": "CESTA-88412",
    "costoSap": 12500.50,
    "estadoPlanAnterior": 2,
    "estadoPlanNuevo": 3,
    "posicion": 1,
    "usuarioValidador": "felix.chavarry",
    "fechaAtencion": "2026-11-11T14:32:10Z"
  }
}
```

### 6.2 Integración Webhook: Sites Inventory
Cuando la obra transiciona a `EN OBRA` y posee código de desmontaje (`codigo_desmontaje IS NOT NULL`) o solicitud de baja de sitio, el servicio despacha una petición HTTP asíncrona:
* **Ruta Externa:** `POST /api/v1/sites-inventory/desmontaje/notificar-inicio`
* **Resiliencia:** Retry con Backoff Exponencial (3 intentos: 1s, 2s, 4s) gobernado por Resilience4j.

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Analista GETEC (ROLE_GETEC)
    participant UI as Angular 18+ (/atencion-masiva-creacion-oc-capex)
    participant GW as API Gateway / Spring Cloud Gateway
    participant MS as ms-obras-mas-despliegue (Spring Boot 3)
    participant DB as Amazon Aurora PostgreSQL
    participant Broker as Amazon MSK (Kafka)
    participant ExtSites as Sites Inventory Service

    Note over User,UI: Fase 1: Descarga y Carga de Plantilla
    User->>UI: 1. Clic en "Descargar Formato"
    UI->>GW: 2. GET /api/v1/mas-despliegue/orden-compra/creaciones/formato
    GW->>MS: 3. Reenvía petición con Bearer Token
    MS-->>UI: 4. Retorna stream binario (solicitud_oc.xls)
    User->>UI: 5. Selecciona archivo completado y pulsa "btnSubirArchivo"
    
    Note over UI,MS: Fase 2: Pre-Validación en Memoria
    UI->>GW: 6. POST .../creaciones/pre-validar (multipart/form-data)
    GW->>MS: 7. Parseo con Apache POI streaming
    loop Por cada fila del archivo Excel
        MS->>DB: 8. SELECT solicitud, obra, moneda, flg_quiebre
        DB-->>MS: 9. Datos de solicitud
        MS->>MS: 10. Evalúa RN-MAS-023 (Tolerancia <= 1.00 PEN o exención USD)
        MS->>DB: 11. SELECT COUNT(1) FROM planobra WHERE orden_compra = ?
        DB-->>MS: 12. Conteo de unicidad (RN-MAS-024)
        MS->>MS: 13. Dictamina fila: VALIDO (OK) u OBSERVADO (Mensaje exacto)
    end
    MS-->>UI: 14. 200 OK: DTO con resumen (válidos/observados) y grilla
    UI-->>User: 15. Renderiza tabla interactiva con badges verdes y rojos

    Note over User,MS: Fase 3: Confirmación y Persistencia Transaccional
    User->>UI: 16. Clic en "btnProcesar" (habilita modal mdlConfirmacionProceso)
    User->>UI: 17. Clic en "btnConfirmarModal"
    UI->>GW: 18. POST .../creaciones/atender-lote (JSON solicitudes válidas)
    GW->>MS: 19. Inicia transacción @Transactional(Isolation.READ_COMMITTED)
    MS->>DB: 20. UPDATE solicitud_orden_compra SET estado = 2, oc, cesta, costo_sap
    MS->>DB: 21. UPDATE planobra SET idEstadoPlan = 3, posicion = 1, estado_sol_oc = 'ATENDIDO'
    MS->>DB: 22. UPDATE ptr_planta_interna SET rangoPtr = 2 WHERE ...
    MS->>DB: 23. INSERT INTO log_seguimiento_sol_oc_rpa (...)
    DB-->>MS: 24. Commit atómico exitoso
    MS->>Broker: 25. Publica CloudEvent pe.com.telefonica.mas.ordencompra.creacion_atendida
    opt Si la obra registra desmontaje o baja de sitio
        MS->>ExtSites: 26. POST /api/v1/sites-inventory/...
        ExtSites-->>MS: 27. 200 OK
    end
    MS-->>UI: 28. 200 OK: MSG-MAS-SUC-004 con total de obras atendidas
    UI-->>User: 29. Despliega toast verde de éxito y limpia consola
```

---

## 8. Tabla de Errores de Salud y Observabilidad Actuator

### 8.1 Endpoints de Monitoreo (`Spring Boot Actuator`)
| Endpoint | Tipo | Función / Parámetro Monitoreado |
|---|---|---|
| `/actuator/health` | Liveness / Readiness | Estado de conexión al cluster Aurora PostgreSQL, broker Kafka y espacio en disco. |
| `/actuator/metrics/orden_compra.creaciones.atendidas` | Counter | Conteo incremental de órdenes de compra asignadas exitosamente en lote. |
| `/actuator/metrics/orden_compra.creaciones.fallidas` | Counter | Conteo de filas rechazadas con desglose por tag `motivo` (`costo_excedido`, `quiebre_activo`, `oc_duplicada`). |
| `/actuator/prometheus` | Prometheus Scrape | Exportación de métricas para dashboards en Grafana. |

---

## 9. Manejo de Transaccionalidad y Concurrencia

* **Nivel de Aislamiento:** `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`.
* **Idempotencia y Bloqueo Optimista:** Las entidades implementan campo `@Version private Integer version;` para prevenir modificaciones sucias concurrentes.
* **Garantía Atómica:** Si alguna solicitud dentro del sub-lote a persistir no cumple la condición de estado `PENDIENTE` al momento del update, se aborta la transacción y se retorna `409 Conflict`.

---

## 10. Calidad de Código, DevSecOps y Gobernanza CoE

* **Validación Multipart Segura:** El controlador valida estrictamente los primeros bytes del archivo (Magic Bytes) para verificar que se trate de un archivo Excel auténtico (`application/vnd.ms-excel` / `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`), rechazando ejecutables renombrados.
* **SonarQube Quality Gate:**
  * Cobertura de pruebas unitarias y de integración $\ge 85\%$.
  * Duplicación de código $< 3\%$.
  * 0 Vulnerabilidades críticas o de seguridad (OWASP Top 10).
* **Logging Estructurado:** Logs emitidos en formato JSON enriquecidos con `traceId` y `spanId` W3C para observabilidad en AWS CloudWatch y Datadog.

---

## 11. Quality Gates Técnicos y Criterios DoD

- [x] Contratos OpenAPI 3.0 definidos con DTOs inmutables (Java Records / Lombok `@Value`).
- [x] Script DDL PostgreSQL con constraints de unicidad y verificación de longitud estricta de 10 dígitos para OC.
- [x] Diagrama de secuencia E2E y de arquitectura generados en sintaxis Mermaid nativa blindada.
- [x] Eventos Kafka formalizados bajo el estándar CloudEvents 1.0.
- [x] Pruebas unitarias con JUnit 5 / Mockito y pruebas de persistencia con Testcontainers PostgreSQL.

