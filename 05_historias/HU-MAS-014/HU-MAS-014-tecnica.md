---
id: HU-MAS-014
title: "Especificación Técnica: Atención Masiva en Lote de Certificación de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-014 -- Especificación Técnica: Atención Masiva en Lote de Certificación de Orden de Compra CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-CERT`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola administrativa de descarga de plantilla, pre-validación sintáctica/negocio en memoria y atención masiva de solicitudes de **Certificación de Orden de Compra (OC)** para obras móviles financiadas con **CAPEX** en Más Despliegue.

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
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms, Signals reactivos y Guards de autorización. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de memoria heap y formato de texto estricto. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de certificación bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_certificacion`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de Más Despliegue.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_certificacion')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/certificaciones/atender-lote")
public ResponseEntity<RespuestaAtencionCertificacionDTO> atenderLoteCertificacion(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudAtencionCertificacionDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(certificacionService.procesarLoteCertificacion(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos** | `db` (HikariPool) | Liveness / Readiness | Conexión activa a Aurora PostgreSQL ($< 50\text{ ms}$). | 503 Service Unavailable; conmutar a réplica de lectura si aplica. |
| **Kafka Broker** | `kafka` | Readiness | Metadata handshake con brokers MSK. | Encolado en dead-letter local y retry con backoff exponencial. |
| **Almacenamiento Temporal** | `diskSpace` | Liveness | Espacio en `/tmp` $> 2\text{ GB}$ para subida de archivos multipart. | Alerta inmediata a DevOps y rechazo controlado con HTTP 507. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Validación de 10 Dígitos numéricos (`RN-MAS-CRT-001`):**  
  `{ValidadorFormato}: code--> 422:message-> "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"`
* **Validación de Sustento de Firmas de Acta (`RN-MAS-008`):**  
  `{EvaluadorEstado}: code--> 409:message-> "SOLICITUD EN ESPERA DE ACTA"`
* **Detección de Quiebre Presupuestal Activo:**  
  `{EvaluadorQuiebre}: code--> 409:message-> "Tiene una solicitud en quiebre"`
* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "SOLICITUD NO RECONOCIDA"`

---

## 5. Matriz de Endpoints y Parámetros (OpenAPI 3.0)

| Método HTTP | Ruta del Endpoint | Parámetros / Body | Códigos HTTP Retornados | Descripción Operativa |
|---|---|---|---|---|
| `GET` | `/api/v1/mas-despliegue/orden-compra/certificaciones/formato` | Ninguno | `200 OK`, `401`, `403` | Genera y descarga el template oficial Excel `solicitud_oc.xls` de 2 columnas preformateadas en texto. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/certificaciones/pre-validar` | `multipart/form-data` (`file`) | `200 OK`, `400 Bad Request`, `413 Payload Too Large`, `422 Unprocessable` | Parsea el archivo Excel en memoria, ejecuta validaciones por fila y retorna resumen y lista detallada. |
| `POST` | `/api/v1/mas-despliegue/orden-compra/certificaciones/atender-lote` | JSON `SolicitudAtencionCertificacionDTO` | `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `409 Conflict`, `500 Error` | Ejecuta la transacción atómica `@Transactional`, actualiza solicitudes a `ATENDIDO`, obras a `CERTIFICADO` y publica eventos Kafka. |

---

## 6. Payloads de Petición y Respuesta JSON

### 6.1 Petición de Pre-validación (`POST .../pre-validar`)
Enviado como `multipart/form-data` con el campo `file` que contiene el archivo `.xls` o `.xlsx`.

### 6.2 Respuesta de Pre-validación Exitosa (`200 OK`)
```json
{
  "totalRegistros": 3,
  "totalValidos": 2,
  "totalObservados": 1,
  "filas": [
    {
      "filaNumero": 1,
      "codigoSolicitud": "SOC-2026-001001",
      "codigoCertificacion": "1000456789",
      "estado": "OK",
      "observacion": "OK",
      "esValido": true
    },
    {
      "filaNumero": 2,
      "codigoSolicitud": "SOC-2026-001002",
      "codigoCertificacion": "12345",
      "estado": "ERROR",
      "observacion": "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS",
      "esValido": false
    },
    {
      "filaNumero": 3,
      "codigoSolicitud": "SOC-2026-001003",
      "codigoCertificacion": "1000456790",
      "estado": "OK",
      "observacion": "OK",
      "esValido": true
    }
  ]
}
```

### 6.3 Petición de Atención Masiva (`POST .../atender-lote`)
```json
{
  "registros": [
    {
      "codigoSolicitud": "SOC-2026-001001",
      "codigoCertificacion": "1000456789"
    },
    {
      "codigoSolicitud": "SOC-2026-001003",
      "codigoCertificacion": "1000456790"
    }
  ]
}
```

### 6.4 Respuesta de Atención Masiva Exitosa (`200 OK`)
```json
{
  "codigoRespuesta": 0,
  "mensaje": "Operación exitosa: Se atendieron exitosamente 2 solicitudes de certificación y las obras transicionaron a estado CERTIFICADO.",
  "totalAtendidas": 2,
  "timestamp": "2026-11-11T12:00:00Z"
}
```

### 6.5 Respuesta de Error de Negocio / Conflicto (`409 Conflict`)
```json
{
  "codigoError": "ERR_SOLICITUD_ESPERA_ACTA",
  "mensaje": "SOLICITUD EN ESPERA DE ACTA",
  "detalle": "La solicitud SOC-2026-001005 no cuenta con el 100% de firmas digitales suscritas en el acta de certificación (RN-MAS-008).",
  "timestamp": "2026-11-11T12:00:01Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Entidad / Canal | Destino / Tópico | Evento / Operación | Garantía de Entrega | Payload / Estándar |
|---|---|---|---|---|
| **Base de Datos** | PostgreSQL Aurora Multi-AZ | Transacción Atómica `@Transactional(isolation = READ_COMMITTED)` | ACID estricto / Row-Level Lock | Actualización en tablas `solicitud_orden_compra` y `planobra`. |
| **Kafka MSK** | `telecom.mas-despliegue.orden-compra.certificacion-atendida.v1` | Evento de Certificación de Obra | At-least-once con idempotencia por `codigoSolicitud` | CloudEvents 1.0 JSON con `id`, `source`, `type`, `time`, `data`. |
| **Auditoría** | Tabla `log_seguimiento_sol_oc_rpa` | Registro de Trazabilidad | Synchronous insert dentro de la transacción | Detalle de usuario ejecutor, fecha/hora y acción. |

### Contrato CloudEvents 1.0 para Kafka
```json
{
  "specversion": "1.0",
  "id": "evt-cert-84f93a10-2b15-4f32-8412-0941bc4a1122",
  "source": "/ms-obras-mas-despliegue/atencion-certificacion",
  "type": "pe.com.telefonica.mas.ordencompra.certificacion_atendida",
  "datacontenttype": "application/json",
  "time": "2026-11-11T12:00:00Z",
  "data": {
    "codigoSolicitud": "SOC-2026-001001",
    "itemplan": "26-000001-001",
    "codigoCertificacion": "1000456789",
    "idEstadoPlan": 23,
    "estadoPlanDesc": "CERTIFICADO",
    "usuarioValida": "carlos.alvarado",
    "tipoPresupuesto": "CAPEX"
  }
}
```

---

## 8. Modelo Relacional PostgreSQL Aurora (DDL SQL)

```sql
-- Actualización masiva de la solicitud de certificación
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    codigo_certificacion = :codigoCertificacion,
    usuario_valida = :usuarioValidador,
    fecha_valida = CURRENT_TIMESTAMP
WHERE codigo_solicitud = :codigoSolicitud
  AND tipo_solicitud = 3 -- CERTIFICACION
  AND estado = 1; -- PENDIENTE

-- Transición definitiva de la obra al estado CERTIFICADO
UPDATE planobra
SET 
    idEstadoPlan = 23, -- CERTIFICADO
    codigo_certificacion = :codigoCertificacion,
    fecha_certifica = CURRENT_TIMESTAMP,
    estado_oc_certi = 'ATENDIDO'
WHERE itemplan = :itemplan;

-- Inserción en log de auditoría
INSERT INTO log_seguimiento_sol_oc_rpa (
    codigo_solicitud,
    itemplan,
    tipo_solicitud,
    estado_anterior,
    estado_nuevo,
    codigo_certificacion,
    usuario_registro,
    fecha_registro,
    tipo_accion
) VALUES (
    :codigoSolicitud,
    :itemplan,
    3,
    1,
    2,
    :codigoCertificacion,
    :usuarioValidador,
    CURRENT_TIMESTAMP,
    'ATENCION MASIVA CERTIFICACION'
);
```

### Índices de Rendimiento Requeridos
```sql
CREATE INDEX IF NOT EXISTS idx_sol_oc_tipo_estado ON solicitud_orden_compra (tipo_solicitud, estado);
CREATE INDEX IF NOT EXISTS idx_planobra_estado_certi ON planobra (idEstadoPlan, estado_oc_certi);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant FE as Angular 18+ (Consola Masiva)
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Amazon Aurora PostgreSQL
    participant KFK as Amazon MSK (Kafka)

    Note over GETEC,FE: Fase 1: Descarga de Plantilla Oficial
    GETEC->>FE: 1. Clic en "btnDescargarFormato"
    FE->>GW: 2. GET /api/v1/mas-despliegue/orden-compra/certificaciones/formato
    GW->>MS: 3. Valida Scope mas_despliegue:orden_compra:atender_certificacion
    MS->>MS: 4. Genera Excel modelo con celdas de texto
    MS-->>GW: 5. Retorna stream binario application/vnd.ms-excel
    GW-->>FE: 6. 200 OK (solicitud_oc.xls)
    FE-->>GETEC: 7. Descarga en navegador

    Note over GETEC,FE: Fase 2: Carga y Pre-validación en Memoria
    GETEC->>FE: 8. Arrastra archivo completado y pulsa "btnSubirArchivo"
    FE->>GW: 9. POST .../pre-validar (multipart/form-data)
    GW->>MS: 10. Forward payload
    MS->>MS: 11. Parseo SXSSF de filas en memoria
    loop Por cada fila del Excel
        MS->>MS: 12. Valida sintaxis: 10 dígitos numéricos (RN-MAS-CRT-001)
        MS->>DB: 13. SELECT solicitud y planobra WHERE codigo_solicitud = :cod
        DB-->>MS: 14. Retorna estado, flg_presupuesto_oc, idEstadoFirma
        MS->>MS: 15. Valida estado = 1 (PENDIENTE) y firmas completas (RN-MAS-008)
        MS->>MS: 16. Valida ausencia de quiebres presupuestales
    end
    MS-->>GW: 17. 200 OK con DTO de pre-visualización y contadores
    GW-->>FE: 18. Retorna JSON
    FE-->>GETEC: 19. Renderiza grilla con badges verde/rojo y métricas

    Note over GETEC,FE: Fase 3: Confirmación y Persistencia Atómica
    GETEC->>FE: 20. Clic en "btnProcesar" y confirma modal (MSG-MAS-CNF-010)
    FE->>GW: 21. POST .../atender-lote (JSON array de válidos)
    GW->>MS: 22. Forward con JWT
    activate MS
    Note over MS,DB: Inicio de Transacción @Transactional
    MS->>DB: 23. UPDATE solicitud_orden_compra (estado = 2, codigo_certificacion)
    MS->>DB: 24. UPDATE planobra (idEstadoPlan = 23 CERTIFICADO, fecha_certifica)
    MS->>DB: 25. INSERT INTO log_seguimiento_sol_oc_rpa
    DB-->>MS: 26. Transacción confirmada (COMMIT)
    MS->>KFK: 27. Publica CloudEvent pe.com.telefonica.mas.ordencompra.certificacion_atendida
    deactivate MS
    MS-->>GW: 28. 200 OK (MSG-MAS-SUC-008)
    GW-->>FE: 29. Retorna respuesta exitosa
    FE-->>GETEC: 30. Despliega toast de éxito y resetea la consola
```

---

## 10. Políticas de Seguridad, RBAC y DevSecOps

* **Manejo de Cargas Multipart:** Límite máximo de $5\text{ MB}$, sanitización de nombres de archivo y rechazo estricto de ejecutables o scripts enmascarados.
* **Aislamiento de Sesión:** Validación criptográfica de firma JWT y expiración mediante JWKS del Identity Provider (Keycloak / AWS Cognito).
* **Manejo de Errores DevSecOps:** Ningún stacktrace o traza SQL es expuesta al cliente; todas las excepciones heredan de `GlobalExceptionHandler` retornando payloads RFC 7807 (`ProblemDetails`).

---

## 11. Quality Gates Técnicos (DoR / DoD)

* **Definition of Ready (DoR):**
  - [x] Contratos OpenAPI 3.0 definidos y validados.
  - [x] Modelo relacional DDL e índices optimizados para transacciones concurrentes.
  - [x] Tópico Kafka catalogado en el schema registry corporativo.
* **Definition of Done (DoD):**
  - [x] Cobertura de pruebas unitarias $\ge 85\%$ en Spring Boot y Angular.
  - [x] Pruebas de integración `@DataJpaTest` y `@SpringBootTest` con Testcontainers ejecutadas en verde.
  - [x] Análisis SonarQube sin fallos de seguridad (Quality Gate Passed).

