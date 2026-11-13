---
id: HU-MAS-013
title: "Especificación Técnica: Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: 2026-11-11
---

# HU-MAS-013 -- Especificación Técnica: Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-ANUL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md)

---

## 1. Alcance General y Arquitectura Cloud Target

El componente implementa la solución Cloud-Native para la sub-consola administrativa de importación, pre-validación y atención masiva de solicitudes de Anulación de Posición de Orden de Compra (OC) para proyectos financiados con presupuesto de capital (**CAPEX**) en Más Despliegue.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / Dropzone 2 Col)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / @Transactional| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents / Async Event| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Arquitectura modular con Standalone Components, Reactive Forms y Angular Signals. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de memoria heap. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de baja de compras bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_anulacion`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de obra móvil.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_anulacion')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/anulaciones/atender-lote")
public ResponseEntity<RespuestaAtencionAnulacionDTO> atenderLoteAnulacion(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudAtencionAnulacionDTO request) {
    // Procesamiento transaccional atómico
}
```

---

## 3. Matriz de Endpoints REST (OpenAPI 3.0 Contract)

| Método | Ruta Endpoint | Descripción y Función Técnica | Código HTTP Éxito | Códigos HTTP Error |
|---|---|---|:---:|:---:|
| `GET` | `/api/v1/mas-despliegue/orden-compra/anulaciones/formato` | Genera y descarga el archivo plantilla Excel `solicitud_oc.xls` de 2 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`). | `200 OK` (binary/octet-stream) | `401`, `403` |
| `POST` | `/api/v1/mas-despliegue/orden-compra/anulaciones/pre-validar` | Recibe el archivo multipart Excel ($\le 5\text{ MB}$), parsea celdas y valida en memoria las reglas `RN-MAS-024`. | `200 OK` (JSON) | `400`, `401`, `403`, `422` |
| `POST` | `/api/v1/mas-despliegue/orden-compra/anulaciones/atender-lote` | Ejecuta la transacción atómica `@Transactional` para actualizar solicitudes a `ATENDIDO` (`2`) y regularizar el expediente en `planobra`. | `200 OK` (JSON) | `400`, `401`, `403`, `409`, `500` |

---

## 4. Payloads JSON Representativos

### 4.1 Endpoint Pre-Validación (`POST .../pre-validar`)
#### Respuesta Exitosa (HTTP 200 OK):
```json
{
  "timestamp": "2026-11-11T16:15:00Z",
  "codigoRespuesta": "MSG-MAS-ANL-VAL-001",
  "resumen": {
    "totalRegistros": 3,
    "totalValidos": 2,
    "totalObservados": 1
  },
  "filas": [
    {
      "filaIndice": 1,
      "codigoSolicitud": "SOC-2026-000789",
      "ordenCompra": "4500918234",
      "itemplan": "26-1920000088",
      "estadoFila": "VALIDO",
      "observacion": "OK",
      "aptoParaProcesar": true
    },
    {
      "filaIndice": 2,
      "codigoSolicitud": "SOC-2026-000790",
      "ordenCompra": "4500918235",
      "itemplan": "26-1920000089",
      "estadoFila": "VALIDO",
      "observacion": "OK",
      "aptoParaProcesar": true
    },
    {
      "filaIndice": 3,
      "codigoSolicitud": "SOC-2026-000791",
      "ordenCompra": "4500918236",
      "itemplan": null,
      "estadoFila": "OBSERVADO",
      "observacion": "SOLICITUD NO RECONOCIDA",
      "aptoParaProcesar": false
    }
  ]
}
```

### 4.2 Endpoint Atender Lote (`POST .../atender-lote`)
#### Request Body:
```json
{
  "loteId": "LOT-ANUL-20261111-0042",
  "solicitudes": [
    {
      "codigoSolicitud": "SOC-2026-000789",
      "ordenCompra": "4500918234"
    },
    {
      "codigoSolicitud": "SOC-2026-000790",
      "ordenCompra": "4500918235"
    }
  ]
}
```

#### Response Exitosa (HTTP 200 OK):
```json
{
  "timestamp": "2026-11-11T16:18:22Z",
  "codigoRespuesta": "MSG-MAS-SUC-007",
  "mensaje": "Operación exitosa: Se atendieron exitosamente 2 solicitudes de anulación de Orden de Compra.",
  "totalAtendidas": 2,
  "obrasAfectadas": [
    {
      "itemplan": "26-1920000088",
      "codigoSolicitud": "SOC-2026-000789",
      "ordenCompra": "4500918234",
      "estadoOcAnulaPos": "ATENDIDO",
      "estadoPlan": "EN OBRA"
    },
    {
      "itemplan": "26-1920000089",
      "codigoSolicitud": "SOC-2026-000790",
      "ordenCompra": "4500918235",
      "estadoOcAnulaPos": "ATENDIDO",
      "estadoPlan": "EN OBRA"
    }
  ]
}
```

---

## 5. Modelo Relacional y DDL PostgreSQL

```sql
-- 1. Actualización de Estado de Solicitudes de Anulación (tipo_solicitud = 4)
-- solicitud_orden_compra: Transita a estado = 2 (ATENDIDO) registrando auditoría
UPDATE solicitud_orden_compra
SET estado = 2,
    usuario_valida = :usuarioValida,
    fecha_valida = CURRENT_TIMESTAMP,
    version = version + 1
WHERE codigo_solicitud = :codigoSolicitud
  AND tipo_solicitud = 4
  AND estado = 1;

-- 2. Regularización del Expediente en planobra (RN-MAS-DOM-001)
-- IMPORTANTE: No se modifica idEstadoPlan ni se transiciona a 'Obra Trunca'
UPDATE planobra
SET estado_oc_anula_pos = 'ATENDIDO',
    solicitud_oc_anula_pos = :codigoSolicitud
WHERE itemplan = (
    SELECT itemplan 
    FROM itemplan_x_solicitud_oc 
    WHERE codigo_solicitud = :codigoSolicitud 
    LIMIT 1
);

-- 3. Registro en Bitácora Transaccional
INSERT INTO log_seguimiento_sol_oc_rpa (
    codigo_solicitud,
    itemplan,
    tipo_accion,
    orden_compra,
    usuario,
    fecha_registro,
    payload_resumen
) VALUES (
    :codigoSolicitud,
    :itemplan,
    'ATENCION MASIVA ANULACION',
    :ordenCompra,
    :usuarioValida,
    CURRENT_TIMESTAMP,
    jsonb_build_object('estadoPrevio', 1, 'nuevoEstado', 2, 'origen', 'upMasiOcAnul')
);
```

---

## 6. Sincronización y Eventos Asíncronos Kafka

### 6.1 Evento Kafka: Anulación Atendida
* **Tópico:** `telecom.mas-despliegue.orden-compra.anulacion-atendida.v1`
* **Partition Key:** `itemplan`
* **Esquema CloudEvents 1.0 JSON:**
```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.mas.ordencompra.anulacion_atendida",
  "source": "/servicios/ms-obras-mas-despliegue",
  "id": "evt-882b-31a1-b51c-991823716254",
  "time": "2026-11-11T16:18:22Z",
  "datacontenttype": "application/json",
  "data": {
    "itemplan": "26-1920000088",
    "codigoSolicitud": "SOC-2026-000789",
    "ordenCompra": "4500918234",
    "tipoSolicitud": 4,
    "estadoSolicitud": 2,
    "estadoOcAnulaPos": "ATENDIDO",
    "usuarioValidador": "felix.chavarry",
    "fechaAtencion": "2026-11-11T16:18:22Z"
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Analista GETEC (ROLE_GETEC)
    participant UI as Angular 18+ (/atencion-masiva-anulacion-oc-capex)
    participant GW as API Gateway (OAuth2 / TLS 1.3)
    participant MS as ms-obras-mas-despliegue (Spring Boot 3)
    participant DB as Amazon Aurora PostgreSQL
    participant MSK as Amazon MSK (Apache Kafka)

    Note over User,UI: Fase 1: Descarga y Carga de Archivo
    User->>UI: Clic en "Descargar Formato"
    UI->>GW: GET .../anulaciones/formato
    GW->>MS: Proxy forward con JWT
    MS-->>UI: Retorna plantilla binaria 'solicitud_oc.xls' (2 columnas)
    User->>UI: Sube archivo completado (fupArchivoExcel) y pulsa "btnSubirArchivo"

    Note over UI,MS: Fase 2: Pre-Validación en Memoria
    UI->>GW: POST .../anulaciones/pre-validar (multipart)
    GW->>MS: Parseo con Apache POI (Streaming)
    loop Por cada fila del Excel
        MS->>DB: Consulta solicitud, estado, tipo y quiebre
        DB-->>MS: Retorna registro de solicitud
        MS->>MS: Valida tipo = 4, estado = 1 y ausencia de quiebres (RN-MAS-024)
        MS->>MS: Dictamina fila: VALIDO (OK) u OBSERVADO
    end
    MS-->>UI: Retorna DTO con resumen (válidos, observados) y grilla
    UI-->>User: Renderiza grilla con badges verdes y rojos

    Note over User,MS: Fase 3: Persistencia Transaccional Atómica
    User->>UI: Clic en "btnProcesar" y confirma en modal
    UI->>GW: POST .../anulaciones/atender-lote (JSON válidos)
    GW->>MS: Inicia transacción @Transactional(Isolation.READ_COMMITTED)
    MS->>DB: UPDATE solicitud_orden_compra SET estado = 2, usuario_valida, fecha_valida
    MS->>DB: UPDATE planobra SET estado_oc_anula_pos = 'ATENDIDO', solicitud_oc_anula_pos
    MS->>DB: INSERT INTO log_seguimiento_sol_oc_rpa (...)
    DB-->>MS: Commit exitoso
    MS->>MSK: Publica CloudEvent pe.com.telefonica.mas.ordencompra.anulacion_atendida
    MS-->>UI: 200 OK con MSG-MAS-SUC-007 y total de solicitudes atendidas
    UI-->>User: Despliega toast de confirmación y recarga estado inicial
```

---

## 8. Tabla de Errores de Salud y Observabilidad Actuator

### 8.1 Endpoints de Monitoreo (`Spring Boot Actuator`)
| Endpoint | Tipo | Función / Parámetro Monitoreado |
|---|---|---|
| `/actuator/health` | Liveness / Readiness | Estado de conexión al cluster Aurora PostgreSQL, broker Kafka y espacio en disco. |
| `/actuator/metrics/orden_compra.anulaciones.atendidas` | Counter | Conteo incremental de solicitudes de anulación atendidas exitosamente en lote. |
| `/actuator/metrics/orden_compra.anulaciones.fallidas` | Counter | Conteo de filas rechazadas con desglose por tag `motivo` (`solicitud_no_reconocida`, `quiebre_activo`, `ya_atendida`). |
| `/actuator/prometheus` | Prometheus Scrape | Exportación de métricas para dashboards en Grafana. |

---

## 9. Manejo de Transaccionalidad y Concurrencia

* **Aislamiento:** `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`.
* **Idempotencia:** Si una solicitud dentro del lote ya fue atendida por otro proceso concurrente, el query condicional `WHERE estado = 1` previene escrituras dobles.
* **Control de Dominio:** Garantiza que el expediente de la obra no transiciona a obra trunca, respetando la máquina de estados de Más Despliegue.

---

## 10. Calidad de Código, DevSecOps y Gobernanza CoE

* **Validación Multipart Segura:** El controlador valida el MIME-type y magic bytes para rechazar scripts maliciosos.
* **SonarQube Quality Gate:**
  * Cobertura de pruebas unitarias y de integración $\ge 85\%$.
  * Duplicación de código $< 3\%$.
  * 0 Vulnerabilidades críticas o de seguridad (OWASP Top 10).
* **Logging Estructurado:** Logs emitidos en formato JSON enriquecidos con `traceId` y `spanId` W3C para observabilidad en AWS CloudWatch.

---

## 11. Quality Gates Técnicos y Criterios DoD

- [x] Contratos OpenAPI 3.0 definidos con DTOs inmutables.
- [x] Script DDL PostgreSQL para actualización de solicitudes y expediente en `planobra`.
- [x] Diagrama de secuencia E2E generado en sintaxis Mermaid nativa blindada.
- [x] Eventos Kafka formalizados bajo el estándar CloudEvents 1.0.
- [x] Pruebas unitarias con JUnit 5 / Mockito y pruebas de persistencia con Testcontainers PostgreSQL.

