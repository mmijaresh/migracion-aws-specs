---
id: HU-MAS-017
title: "Especificación Técnica: Atención Masiva en Lote de Edición de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-017 -- Especificación Técnica: Atención Masiva en Lote de Edición de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-DEV`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola administrativa de descarga de plantilla, pre-validación sintáctica/negocio en memoria y atención masiva de solicitudes de **Edición de Orden de Compra (OC)** para obras móviles financiadas con **CAPEX** en Más Despliegue, incluyendo la conciliación de adendas de costo SAP, actualización en el maestro de obras y la sincronización automática del circuito de certificación contable retenido conforme a `RN-MAS-008`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / File Dropzone)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / @Transactional| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents / Async Event| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms, Signals reactivos y directivas estructurales de autorización. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de memoria heap y formato de texto estricto. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de edición CAPEX bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_edicion_capex`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de Más Despliegue.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_edicion_capex')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/edicion/procesar")
public ResponseEntity<RespuestaAtencionEdicionCapexDTO> procesarLoteEdicionCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudAtencionEdicionCapexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(edicionCapexService.procesarLoteEdicionCapex(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; rechazo preventivo de peticiones transaccionales. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en dead-letter local y retry con backoff exponencial. |
| **Almacenamiento Temporal** | `diskSpace` | Liveness | Espacio en `/tmp` $> 2\text{ GB}$ para subida de archivos multipart. | Alerta inmediata a DevOps y rechazo controlado con HTTP 507. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "SOLICITUD NO RECONOCIDA"`
* **Detección de Quiebre Presupuestal Activo:**  
  `{EvaluadorQuiebre}: code--> 409:message-> "Tiene una solicitud en quiebre"`
* **Solicitud Huérfana o Múltiple:**  
  `{ValidadorItemplan}: code--> 422:message-> "SOLICITUD SIN ITMEPLAN / CON MAS DE 1 ITEMPLAN ASOCIADO"`
* **Solicitud Ya Atendida o Cancelada:**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD ATENDIDA / CANCELADA"`

---

## 5. Matriz de Endpoints y Parámetros (OpenAPI 3.0)

| Método HTTP | Ruta del Endpoint | Parámetros / Body | Códigos HTTP Retornados | Descripción Operativa |
|---|---|---|---|---|
| `GET` | `/api/v1/mas-despliegue/orden-compra/capex/edicion/plantilla` | Ninguno | `200 OK`, `401`, `403` | Genera y descarga el template oficial Excel `solicitud_oc.xls` de 3 columnas preformateadas en texto. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/capex/edicion/validar` | `multipart/form-data` (`file`) | `200 OK`, `400 Bad Request`, `413 Payload Too Large`, `422 Unprocessable` | Parsea el archivo Excel en memoria, ejecuta validaciones por fila y retorna resumen y lista detallada. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/capex/edicion/procesar` | JSON `SolicitudAtencionEdicionCapexDTO` | `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `409 Conflict`, `500 Error` | Ejecuta la transacción atómica `@Transactional`, actualiza solicitudes de edición a `ATENDIDO`, obras con nuevo costo y sincroniza certificaciones retenidas. |

---

## 6. Payloads de Petición y Respuesta JSON

### 6.1 Petición de Pre-validación (`POST .../validar`)
Enviado como `multipart/form-data` con el campo `file` que contiene el archivo `.xls` o `.xlsx`.

### 6.2 Respuesta de Pre-validación Exitosa (`200 OK`)
```json
{
  "totalFilas": 3,
  "filasValidas": 2,
  "filasObservadas": 1,
  "filas": [
    {
      "filaNumero": 1,
      "codigoSolicitud": "SOC-2026-000456",
      "ordenCompra": "4500123456",
      "costoSap": 18500.00,
      "estado": "OK",
      "observacion": "OK",
      "esValido": true
    },
    {
      "filaNumero": 2,
      "codigoSolicitud": "SOC-2026-000457",
      "ordenCompra": "4500123457",
      "costoSap": 9200.00,
      "estado": "ERROR",
      "observacion": "Tiene una solicitud en quiebre",
      "esValido": false
    },
    {
      "filaNumero": 3,
      "codigoSolicitud": "SOC-2026-000458",
      "ordenCompra": "4500123458",
      "costoSap": 14300.00,
      "estado": "OK",
      "observacion": "OK",
      "esValido": true
    }
  ]
}
```

### 6.3 Petición de Procesamiento Masivo (`POST .../procesar`)
```json
{
  "registros": [
    {
      "codigoSolicitud": "SOC-2026-000456",
      "ordenCompra": "4500123456",
      "costoSap": 18500.00
    },
    {
      "codigoSolicitud": "SOC-2026-000458",
      "ordenCompra": "4500123458",
      "costoSap": 14300.00
    }
  ]
}
```

### 6.4 Respuesta de Procesamiento Exitoso (`200 OK`)
```json
{
  "codigoRespuesta": 0,
  "mensaje": "Se procesaron satisfactoriamente 2 solicitudes de edición de OC CAPEX.",
  "totalProcesadas": 2,
  "certificacionesSincronizadas": 1,
  "timestamp": "2026-11-11T12:00:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Entidad / Canal | Destino / Tópico | Evento / Operación | Garantía de Entrega | Payload / Estándar |
|---|---|---|---|---|
| **Base de Datos** | PostgreSQL Aurora Multi-AZ | Transacción Atómica `@Transactional(isolation = READ_COMMITTED)` | ACID estricto / Row-Level Lock | Actualización en `solicitud_orden_compra` y `planobra`. |
| **Kafka MSK** | `telecom.mas-despliegue.orden-compra.edicion-capex-atendida.v1` | Evento de Edición de OC CAPEX | At-least-once con idempotencia por `codigoSolicitud` | CloudEvents 1.0 JSON con `id`, `source`, `type`, `time`, `data`. |
| **Auditoría** | Tabla `log_seguimiento_sol_oc_rpa` | Registro de Trazabilidad | Synchronous insert dentro de la transacción | Detalle de usuario ejecutor, fecha/hora y acción. |

### Contrato CloudEvents 1.0 para Kafka
```json
{
  "specversion": "1.0",
  "id": "evt-edc-cpx-77a102b1-5f32-4412-8412-0941bc4a8822",
  "source": "/ms-obras-mas-despliegue/atencion-edicion-capex",
  "type": "pe.com.telefonica.mas.ordencompra.edicion_capex_atendida",
  "datacontenttype": "application/json",
  "time": "2026-11-11T12:00:00Z",
  "data": {
    "codigoSolicitud": "SOC-2026-000456",
    "itemplan": "26-0110100050",
    "ordenCompra": "4500123456",
    "costoSapNuevo": 18500.00,
    "tipoPresupuesto": "CAPEX",
    "estadoOcDev": "ATENDIDO",
    "usuarioValida": "carlos.alvarado"
  }
}
```

---

## 8. Modelo Relacional PostgreSQL Aurora (DDL SQL)

```sql
-- 1. Actualización de solicitudes de edición CAPEX a ATENDIDO (2)
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    costo_sap = :costoSap,
    usuario_valida = :usuarioValidador,
    fecha_valida = CURRENT_TIMESTAMP
WHERE codigo_solicitud = :codigoSolicitud
  AND tipo_solicitud = 2 -- EDICION
  AND estado = 1; -- PENDIENTE

-- 2. Actualización del costo de obra y bandera de edición en el maestro
UPDATE planobra
SET 
    costo_sap = :costoSap,
    estado_oc_dev = 'ATENDIDO',
    solicitud_oc_dev = :codigoSolicitud
WHERE itemplan = :itemplan;

-- 3. Sincronización automática de certificaciones retenidas por adenda (RN-MAS-008)
UPDATE solicitud_orden_compra
SET 
    estado = CASE 
        WHEN :idEstadoFirma = 5 THEN 1 -- PENDIENTE (firmas completas)
        ELSE 5                          -- EN ESPERA DE ACTA (firmas pendientes)
    END,
    fecha_modificacion = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan
  AND tipo_solicitud = 3 -- CERTIFICACION
  AND estado = 4;        -- EN ESPERA DE EDICION

-- 4. Registro en log de auditoría
INSERT INTO log_seguimiento_sol_oc_rpa (
    codigo_solicitud,
    itemplan,
    tipo_solicitud,
    estado_anterior,
    estado_nuevo,
    orden_compra,
    costo_sap,
    usuario_registro,
    fecha_registro,
    tipo_accion
) VALUES (
    :codigoSolicitud,
    :itemplan,
    2,
    1,
    2,
    :ordenCompra,
    :costoSap,
    :usuarioValidador,
    CURRENT_TIMESTAMP,
    'ATENCION MASIVA EDICION CAPEX'
);
```

### Índices de Rendimiento Requeridos
```sql
CREATE INDEX IF NOT EXISTS idx_sol_oc_edicion ON solicitud_orden_compra (tipo_solicitud, estado);
CREATE INDEX IF NOT EXISTS idx_sol_oc_itemplan_cert ON solicitud_orden_compra (itemplan, tipo_solicitud, estado);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant FE as Angular 18+ (Consola Edición CAPEX)
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL
    participant KFK as Amazon MSK (Kafka)

    Note over GETEC,FE: Fase 1: Descarga de Plantilla Oficial
    GETEC->>FE: 1. Clic en "btnDescargarFormato"
    FE->>GW: 2. GET .../edicion/plantilla
    GW->>MS: 3. Valida Scope mas_despliegue:orden_compra:atender_edicion_capex
    MS->>MS: 4. Genera Excel modelo con celdas de texto (3 columnas)
    MS-->>GW: 5. Retorna stream binario application/vnd.ms-excel
    GW-->>FE: 6. 200 OK (solicitud_oc.xls)
    FE-->>GETEC: 7. Descarga en navegador

    Note over GETEC,FE: Fase 2: Carga y Pre-validación en Memoria
    GETEC->>FE: 8. Arrastra archivo completado y pulsa "btnSubirArchivo"
    FE->>GW: 9. POST .../edicion/validar (multipart/form-data)
    GW->>MS: 10. Forward payload
    MS->>MS: 11. Parseo SXSSF de filas en memoria
    loop Por cada fila del Excel
        MS->>DB: 12. SELECT solicitud y planobra WHERE codigo_solicitud = :cod
        DB-->>MS: 13. Retorna datos de solicitud (tipo = 2, estado, quiebre)
        MS->>MS: 14. Valida ausencia de quiebres y unicidad de Itemplan (cant = 1)
        MS->>MS: 15. Dictamina fila: VALIDO (OK) u OBSERVADO
    end
    MS-->>GW: 16. 200 OK con DTO de pre-visualización y métricas
    GW-->>FE: 17. Retorna JSON
    FE-->>GETEC: 18. Renderiza grilla con badges verde/rojo y contadores

    Note over GETEC,FE: Fase 3: Persistencia y Sincronización RN-MAS-008
    GETEC->>FE: 19. Clic en "btnProcesar" y confirma modal
    FE->>GW: 20. POST .../edicion/procesar (JSON válidos)
    GW->>MS: 21. Inicia transacción @Transactional(Isolation.READ_COMMITTED)
    loop Por cada solicitud válida
        MS->>DB: 22. UPDATE solicitud_orden_compra (estado = 2, costo_sap)
        MS->>DB: 23. UPDATE planobra (estado_oc_dev = 'ATENDIDO', costo_sap)
        MS->>DB: 24. SELECT certificacion vinculada (tipo = 3, estado = 4) y firmas
        opt Si existe certificación retenida
            MS->>DB: 25. UPDATE certificacion (estado = 1 si firmas completas, 5 si faltan)
        end
    end
    MS->>DB: 26. INSERT INTO log_seguimiento_sol_oc_rpa (...)
    DB-->>MS: 27. Commit exitoso
    MS->>KFK: 28. Publica CloudEvent pe.com.telefonica.mas.ordencompra.edicion_capex_atendida
    MS-->>GW: 29. Retorna 200 OK (MSG-MAS-SUC-002)
    GW-->>FE: 30. Retorna respuesta exitosa
    FE-->>GETEC: 31. Despliega toast de éxito y resetea consola
```

---

## 10. Políticas de Seguridad, RBAC y DevSecOps

* **Manejo de Cargas Multipart:** Límite máximo de $10\text{ MB}$, sanitización de nombres de archivo y rechazo estricto de ejecutables o scripts enmascarados.
* **Aislamiento de Sesión:** Validación criptográfica de firma JWT y expiración mediante JWKS del Identity Provider (Keycloak / AWS Cognito).
* **Manejo de Errores DevSecOps:** Ningún stacktrace o traza SQL es expuesta al cliente; todas las excepciones heredan de `GlobalExceptionHandler` retornando payloads RFC 7807 (`ProblemDetails`).

---

## 11. Quality Gates Técnicos (DoR / DoD)

* **Definition of Ready (DoR):**
  - [x] Contratos OpenAPI 3.0 definidos y validados para edición CAPEX.
  - [x] Modelo relacional DDL e índices optimizados para desbloqueo de certificaciones vinculadas.
  - [x] Tópico Kafka catalogado en el schema registry corporativo.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias $\ge 85\%$ en Spring Boot y Angular.
  - [x] Pruebas de integración `@DataJpaTest` y `@SpringBootTest` con Testcontainers ejecutadas en verde (incluyendo lógica de cascada a certificaciones).
  - [x] Análisis SonarQube sin fallos de seguridad (Quality Gate Passed).

