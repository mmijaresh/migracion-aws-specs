---
id: HU-MAS-016
title: "Especificación Técnica: Atención Masiva en Lote de Creación de Orden de Compra OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-016 -- Especificación Técnica: Atención Masiva en Lote de Creación de Orden de Compra OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-CRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola administrativa de descarga de plantilla, pre-validación sintáctica/negocio en memoria y atención masiva de solicitudes de **Creación de Orden de Compra (OC)** para obras móviles imputadas a gasto operativo (**OPEX**) en Más Despliegue, incluyendo la validación de unicidad de OCs, asignación de costos y cestas, forzado invariable de la posición `1` (`RN-MAS-016`), transición de obras a **`EN OBRA`** (`idEstadoPlan = 3`) y notificación asíncrona a Sites Inventory.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / File Dropzone)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / @Transactional| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|CloudEvents / Async Event| MSK["Amazon MSK<br>(Apache Kafka Broker)"]
    MS -->|HTTP REST Client / Webhook| SitesInv["Sites Inventory Service<br>(Gestión de Desmontajes / Bajas)"]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms, Signals reactivos y directivas estructurales de autorización. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de memoria heap y formato de texto estricto. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de creación OPEX bajo estándar CloudEvents 1.0. |
| **Integración HTTP** | Spring WebClient / Http Interfaces | Cliente no bloqueante con Circuit Breaker Resilience4j para integración con Sites Inventory. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_creacion_opex`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de Más Despliegue.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_creacion_opex')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/opex/creacion/procesar")
public ResponseEntity<RespuestaAtencionCreacionOpexDTO> procesarLoteCreacionOpex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudAtencionCreacionOpexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(creacionOpexService.procesarLoteCreacionOpex(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; rechazo preventivo de peticiones transaccionales. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en dead-letter local y retry con backoff exponencial. |
| **Sites Inventory API** | `sitesInventoryHealth` | Readiness | Ping endpoint / mock check de disponibilidad. | Degradar a notificación asíncrona vía Outbox Pattern. |
| **Almacenamiento Temporal** | `diskSpace` | Liveness | Espacio en `/tmp` $> 2\text{ GB}$ para subida de archivos multipart. | Alerta inmediata a DevOps y rechazo controlado con HTTP 507. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Validación de Celdas Vacías:**  
  `{ValidadorPayload}: code--> 422:message-> "DEBE INGRESAR CODIGO / OC / COSTO SAP"`
* **Validación de 10 Dígitos Numéricos en OC (`RN-MAS-024`):**  
  `{ValidadorFormatoOC}: code--> 422:message-> "LA OC DEBE TENER 10 DÍGITOS"`
* **Detección de Duplicidad en Lote:**  
  `{ValidadorLote}: code--> 409:message-> "ORDEN DE COMPRA REPETIDA!!"`
* **Detección de OC ya Asignada en Base de Datos:**  
  `{ConsultorRepositorio}: code--> 409:message-> "LA OC YA SE ENCUENTRA EN UN ITEMPLAN"`
* **Detección de Quiebre Presupuestal Activo:**  
  `{EvaluadorQuiebre}: code--> 409:message-> "Tiene una solicitud en quiebre"`

---

## 5. Matriz de Endpoints y Parámetros (OpenAPI 3.0)

| Método HTTP | Ruta del Endpoint | Parámetros / Body | Códigos HTTP Retornados | Descripción Operativa |
|---|---|---|---|---|
| `GET` | `/api/v1/mas-despliegue/orden-compra/opex/creacion/plantilla` | Ninguno | `200 OK`, `401`, `403` | Genera y descarga el template oficial Excel `formato_carga_sol_opex.xls` de 4 columnas preformateadas en texto. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/opex/creacion/validar` | `multipart/form-data` (`file`) | `200 OK`, `400 Bad Request`, `413 Payload Too Large`, `422 Unprocessable` | Parsea el archivo Excel en memoria, ejecuta validaciones por fila y retorna resumen y lista detallada. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/opex/creacion/procesar` | JSON `SolicitudAtencionCreacionOpexDTO` | `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `409 Conflict`, `500 Error` | Ejecuta la transacción atómica `@Transactional`, actualiza solicitudes a `ATENDIDO`, obras a `EN OBRA`, fija posición 1 y publica eventos. |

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
      "codigoSolicitud": "SOC-2026-000111",
      "cesta": "CST-9001",
      "ordenCompra": "4500123456",
      "costoSap": 15400.00,
      "estado": "OK",
      "observacion": "OK",
      "esValido": true
    },
    {
      "filaNumero": 2,
      "codigoSolicitud": "SOC-2026-000112",
      "cesta": "CST-9002",
      "ordenCompra": "45001234",
      "costoSap": 8500.00,
      "estado": "ERROR",
      "observacion": "LA OC DEBE TENER 10 DÍGITOS",
      "esValido": false
    },
    {
      "filaNumero": 3,
      "codigoSolicitud": "SOC-2026-000113",
      "cesta": "CST-9003",
      "ordenCompra": "4500123457",
      "costoSap": 12000.00,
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
      "codigoSolicitud": "SOC-2026-000111",
      "cesta": "CST-9001",
      "ordenCompra": "4500123456",
      "costoSap": 15400.00
    },
    {
      "codigoSolicitud": "SOC-2026-000113",
      "cesta": "CST-9003",
      "ordenCompra": "4500123457",
      "costoSap": 12000.00
    }
  ]
}
```

### 6.4 Respuesta de Procesamiento Exitoso (`200 OK`)
```json
{
  "codigoRespuesta": 0,
  "mensaje": "Se procesaron satisfactoriamente 2 solicitudes de creación de OC OPEX.",
  "totalProcesadas": 2,
  "obrasTransicionadas": ["26-0110100001", "26-0110100003"],
  "timestamp": "2026-11-11T12:00:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka, Sites Inventory y Base de Datos

| Entidad / Canal | Destino / Tópico | Evento / Operación | Garantía de Entrega | Payload / Estándar |
|---|---|---|---|---|
| **Base de Datos** | PostgreSQL Aurora Multi-AZ | Transacción Atómica `@Transactional(isolation = READ_COMMITTED)` | ACID estricto / Row-Level Lock | Actualización en `itemplan_solicitud_orden_compra` y `planobra`. |
| **Sites Inventory** | `/api/v1/sites-inventory/movimientos/desmontaje` | Notificación de Desmontaje / Baja | At-least-once vía Circuit Breaker / Retry | JSON con `itemplan`, `codigoSite`, `tipoMovimiento`. |
| **Kafka MSK** | `telecom.mas-despliegue.orden-compra.creacion-opex-atendida.v1` | Evento de Creación de OC OPEX | At-least-once con idempotencia por `codigoSolicitud` | CloudEvents 1.0 JSON con `id`, `source`, `type`, `time`, `data`. |
| **Auditoría** | Tabla `log_seguimiento_sol_oc_rpa` | Registro de Trazabilidad | Synchronous insert dentro de la transacción | Detalle de usuario ejecutor, fecha/hora y acción. |

### Contrato CloudEvents 1.0 para Kafka
```json
{
  "specversion": "1.0",
  "id": "evt-cre-opx-88a102b1-5f32-4412-8412-0941bc4a9911",
  "source": "/ms-obras-mas-despliegue/atencion-creacion-opex",
  "type": "pe.com.telefonica.mas.ordencompra.creacion_opex_atendida",
  "datacontenttype": "application/json",
  "time": "2026-11-11T12:00:00Z",
  "data": {
    "codigoSolicitud": "SOC-2026-000111",
    "itemplan": "26-0110100001",
    "ordenCompra": "4500123456",
    "cesta": "CST-9001",
    "costoSap": 15400.00,
    "idEstadoPlan": 3,
    "estadoPlanDesc": "EN OBRA",
    "posicion": 1,
    "tipoPresupuesto": "OPEX",
    "usuarioValida": "carlos.alvarado"
  }
}
```

---

## 8. Modelo Relacional PostgreSQL Aurora (DDL SQL)

```sql
-- 1. Actualización de solicitudes de creación OPEX a ATENDIDO (2)
UPDATE itemplan_solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    cesta = :cesta,
    orden_compra = :ordenCompra,
    costo_sap = :costoSap,
    usuario_valida = :usuarioValidador,
    fecha_valida = CURRENT_TIMESTAMP
WHERE codigo_solicitud = :codigoSolicitud
  AND tipo_solicitud = 1 -- CREACION
  AND estado = 1; -- PENDIENTE

-- 2. Transición definitiva de la obra al estado EN OBRA (idEstadoPlan = 3)
UPDATE planobra
SET 
    idEstadoPlan = 3, -- EN OBRA
    estado_sol_oc = 'ATENDIDO',
    orden_compra = :ordenCompra,
    cesta = :cesta,
    costo_sap = :costoSap,
    posicion = 1 -- RN-MAS-016: Posición invariable 1
WHERE itemplan = :itemplan;

-- 3. Aprobación y actualización de PTRs de Planta Interna vinculadas
UPDATE ptr_planta_interna
SET 
    id_estado_ptr = 2, -- APROBADO
    usuario_valida = :usuarioValidador,
    fecha_valida = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan
  AND id_estado_ptr = 1;

-- 4. Registro en log de auditoría
INSERT INTO log_seguimiento_sol_oc_rpa (
    codigo_solicitud,
    itemplan,
    tipo_solicitud,
    estado_anterior,
    estado_nuevo,
    orden_compra,
    cesta,
    costo_sap,
    usuario_registro,
    fecha_registro,
    tipo_accion
) VALUES (
    :codigoSolicitud,
    :itemplan,
    1,
    1,
    2,
    :ordenCompra,
    :cesta,
    :costoSap,
    :usuarioValidador,
    CURRENT_TIMESTAMP,
    'ATENCION MASIVA CREACION OPEX'
);
```

### Índices de Rendimiento Requeridos
```sql
CREATE INDEX IF NOT EXISTS idx_itemplan_sol_oc_creacion ON itemplan_solicitud_orden_compra (tipo_solicitud, estado);
CREATE INDEX IF NOT EXISTS idx_planobra_oc ON planobra (orden_compra);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant FE as Angular 18+ (Consola Masiva OPEX)
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL
    participant SitesInv as Sites Inventory Service
    participant KFK as Amazon MSK (Kafka)

    Note over GETEC,FE: Fase 1: Descarga de Plantilla Oficial OPEX
    GETEC->>FE: 1. Clic en "btnDescargarFormato"
    FE->>GW: 2. GET .../creacion/plantilla
    GW->>MS: 3. Valida Scope mas_despliegue:orden_compra:atender_creacion_opex
    MS->>MS: 4. Genera Excel modelo con celdas de texto (4 columnas)
    MS-->>GW: 5. Retorna stream binario application/vnd.ms-excel
    GW-->>FE: 6. 200 OK (formato_carga_sol_opex.xls)
    FE-->>GETEC: 7. Descarga en navegador

    Note over GETEC,FE: Fase 2: Carga y Pre-validación en Memoria
    GETEC->>FE: 8. Arrastra archivo completado y pulsa "btnSubirArchivo"
    FE->>GW: 9. POST .../creacion/validar (multipart/form-data)
    GW->>MS: 10. Forward payload
    MS->>MS: 11. Parseo SXSSF de filas en memoria
    loop Por cada fila del Excel
        MS->>MS: 12. Valida presencia de campos y formato 10 dígitos (RN-MAS-024)
        MS->>DB: 13. SELECT solicitud y planobra (tipo = 1, estado = 1)
        DB-->>MS: 14. Retorna registro de solicitud y quiebre
        MS->>MS: 15. Valida ausencia de quiebres y no duplicidad en lote
        MS->>DB: 16. SELECT COUNT(1) FROM planobra WHERE orden_compra = :oc
        DB-->>MS: 17. Retorna conteo de coincidencias
        MS->>MS: 18. Dictamina fila: VALIDO (OK) u OBSERVADO
    end
    MS-->>GW: 19. 200 OK con DTO de pre-visualización y métricas
    GW-->>FE: 20. Retorna JSON
    FE-->>GETEC: 21. Renderiza grilla con badges verde/rojo y contadores

    Note over GETEC,FE: Fase 3: Confirmación y Persistencia Atómica
    GETEC->>FE: 22. Clic en "btnProcesar" y confirma modal
    FE->>GW: 23. POST .../creacion/procesar (JSON array de válidos)
    GW->>MS: 24. Forward con JWT
    activate MS
    Note over MS,DB: Inicio de Transacción @Transactional
    MS->>DB: 25. UPDATE itemplan_solicitud_orden_compra (estado = 2, OC, Cesta, Costo SAP)
    MS->>DB: 26. UPDATE planobra (idEstadoPlan = 3 EN OBRA, posicion = 1)
    MS->>DB: 27. UPDATE ptr_planta_interna (id_estado_ptr = 2)
    MS->>DB: 28. INSERT INTO log_seguimiento_sol_oc_rpa (...)
    DB-->>MS: 29. Transacción confirmada (COMMIT)
    opt Notificación a Sites Inventory si tiene desmontaje
        MS->>SitesInv: 30. POST /api/v1/sites-inventory/movimientos/desmontaje
        SitesInv-->>MS: 31. 200 OK
    end
    MS->>KFK: 32. Publica CloudEvent pe.com.telefonica.mas.ordencompra.creacion_opex_atendida
    deactivate MS
    MS-->>GW: 33. Retorna 200 OK (MSG-MAS-SUC-001)
    GW-->>FE: 34. Retorna respuesta exitosa
    FE-->>GETEC: 35. Despliega toast de éxito y resetea consola
```

---

## 10. Políticas de Seguridad, RBAC y DevSecOps

* **Manejo de Cargas Multipart:** Límite máximo de $10\text{ MB}$, sanitización de nombres de archivo y rechazo estricto de ejecutables o scripts enmascarados.
* **Aislamiento de Sesión:** Validación criptográfica de firma JWT y expiración mediante JWKS del Identity Provider (Keycloak / AWS Cognito).
* **Manejo de Errores DevSecOps:** Ningún stacktrace o traza SQL es expuesta al cliente; todas las excepciones heredan de `GlobalExceptionHandler` retornando payloads RFC 7807 (`ProblemDetails`).

---

## 11. Quality Gates Técnicos (DoR / DoD)

* **Definition of Ready (DoR):**
  - [x] Contratos OpenAPI 3.0 definidos y validados para creación OPEX.
  - [x] Modelo relacional DDL e índices optimizados para validaciones de unicidad de OC.
  - [x] Tópico Kafka catalogado en el schema registry corporativo.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias $\ge 85\%$ en Spring Boot y Angular.
  - [x] Pruebas de integración `@DataJpaTest` y `@SpringBootTest` con Testcontainers ejecutadas en verde (incluyendo simulación WireMock de Sites Inventory).
  - [x] Análisis SonarQube sin fallos de seguridad (Quality Gate Passed).

