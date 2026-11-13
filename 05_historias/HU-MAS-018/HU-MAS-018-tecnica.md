---
id: HU-MAS-018
title: "Especificación Técnica: Atención Masiva en Lote de Edición de Orden de Compra OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-018 -- Especificación Técnica: Atención Masiva en Lote de Edición de Orden de Compra OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-DEV-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola administrativa de descarga de plantilla, pre-validación sintáctica/negocio en memoria y atención masiva de solicitudes de **Edición de Orden de Compra (OC)** para obras financiadas con gasto operativo (**OPEX**) en Más Despliegue, incluyendo la conciliación de adendas de costo SAP asignadas a Centros de Costo (CECO), actualización en el maestro de obras y la sincronización automática del circuito de certificación contable retenido conforme a `RN-MAS-008`.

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
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de edición OPEX bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:atender_edicion_opex`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas (CECO / OPEX).
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de Más Despliegue.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_edicion_opex')")
@PostMapping("/api/v1/obras/ordenes-compra/opex/edicion/procesar-lote")
public ResponseEntity<RespuestaProcesamientoEdicionOpexDTO> procesarLoteEdicionOpex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudProcesamientoEdicionOpexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(edicionOpexService.procesarLoteEdicionOpex(request, username));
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
* **Tipo de Presupuesto Inválido (No OPEX):**  
  `{EvaluadorPresupuesto}: code--> 400:message-> "SOLICITUD NO PERTENECE AL PRESUPUESTO OPEX"`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Atención Masiva de Edición de OC OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para descarga de formato, validación en memoria y atención de adendas de costo OPEX.
paths:
  /api/v1/obras/ordenes-compra/opex/edicion/plantilla:
    get:
      summary: Descarga de plantilla Excel de 3 columnas para edición masiva OPEX
      operationId: descargarPlantillaEdicionOpex
      responses:
        '200':
          description: Archivo binario Excel con cabeceras predefinidas
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC

  /api/v1/obras/ordenes-compra/opex/edicion/validar-lote:
    post:
      summary: Pre-validación en memoria de archivo Excel cargado
      operationId: validarLoteEdicionOpex
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [archivo]
              properties:
                archivo:
                  type: string
                  format: binary
      responses:
        '200':
          description: Resultado de pre-validación con balance y grilla de previsualización
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaValidacionLoteOpex'
        '400':
          description: Archivo corrupto o cabeceras inválidas

  /api/v1/obras/ordenes-compra/opex/edicion/procesar-lote:
    post:
      summary: Ejecución transaccional atómica del lote de adendas OPEX validadas
      operationId: procesarLoteEdicionOpex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudProcesamientoEdicionOpex'
      responses:
        '200':
          description: Resultado de la ejecución con resumen de afectaciones y sincronizaciones
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaProcesamientoEdicionOpex'

components:
  schemas:
    RespuestaValidacionLoteOpex:
      type: object
      properties:
        totalRegistros:
          type: integer
          example: 25
        totalConformes:
          type: integer
          example: 23
        totalObservados:
          type: integer
          example: 2
        detalles:
          type: array
          items:
            $ref: '#/components/schemas/FilaValidacionOpex'

    FilaValidacionOpex:
      type: object
      properties:
        fila:
          type: integer
          example: 2
        codigoSolicitud:
          type: string
          example: "SOL-ED-OPEX-2026-0044"
        ordenCompra:
          type: string
          example: "4500987654"
        costoSap:
          type: number
          format: double
          example: 45800.50
        itemplan:
          type: string
          example: "24-001234-OPEX"
        estado:
          type: string
          enum: [CONFORME, OBSERVADO]
          example: "CONFORME"
        motivoObservacion:
          type: string
          nullable: true
          example: null

    SolicitudProcesamientoEdicionOpex:
      type: object
      required: [registros]
      properties:
        registros:
          type: array
          items:
            type: object
            required: [codigoSolicitud, ordenCompra, costoSap]
            properties:
              codigoSolicitud:
                type: string
                example: "SOL-ED-OPEX-2026-0044"
              ordenCompra:
                type: string
                example: "4500987654"
              costoSap:
                type: number
                format: double
                example: 45800.50

    RespuestaProcesamientoEdicionOpex:
      type: object
      properties:
        codigoTransaccion:
          type: string
          format: uuid
        totalProcesados:
          type: integer
          example: 23
        totalCertificacionesSincronizadas:
          type: integer
          example: 5
        mensaje:
          type: string
          example: "Lote de edición OPEX procesado exitosamente."
```

---

## 6. Modelado de Datos y DDL SQL (Amazon Aurora PostgreSQL)

```sql
-- DDL Transaccional para la atención y sincronización de Edición OPEX (RN-MAS-006 / RN-MAS-008)

BEGIN;

-- 1. Actualización del estado de solicitud de edición OPEX a ATENDIDO (2)
UPDATE solicitud_orden_compra
SET 
    estado = 2, -- ATENDIDO
    fecha_atencion = NOW(),
    usuario_atencion = :usuario_ejecutor,
    costo_sap_atendido = :nuevo_costo_sap,
    numero_orden_compra = :orden_compra,
    updated_at = NOW()
WHERE 
    codigo_solicitud = :codigo_solicitud
    AND tipo_solicitud = 2 -- Edición de OC
    AND tipo_presupuesto = 'OPEX'
    AND estado = 1; -- PENDIENTE

-- 2. Sincronización del costo SAP en el maestro de obras (planobra)
UPDATE planobra
SET 
    costo_sap = :nuevo_costo_sap,
    estado_oc_dev = 'ATENDIDO',
    fec_ult_edicion_oc = NOW(),
    updated_at = NOW()
WHERE 
    itemplan = :itemplan;

-- 3. Sincronización automática de certificación retenida por adenda (RN-MAS-008)
-- Caso A: Acta con firmas digitales completas (idEstadoFirma = 5) -> Pasa a PENDIENTE (1)
UPDATE solicitud_orden_compra soc
SET 
    estado = 1, -- PENDIENTE (Habilitada para HU-MAS-015)
    observacion_sincronizacion = 'Desbloqueada automáticamente tras atención de Edición OPEX',
    updated_at = NOW()
FROM planobra po
JOIN detalle_obra_firmas dof ON po.itemplan = dof.itemplan
WHERE 
    soc.itemplan = po.itemplan
    AND soc.itemplan = :itemplan
    AND soc.tipo_solicitud = 3 -- Certificación Contable
    AND soc.estado = 4 -- Retenida por adenda pendiente
    AND dof.id_estado_firma = 5;

-- Caso B: Acta sin firmas completas (idEstadoFirma != 5) -> Pasa a EN ESPERA DE ACTA (5)
UPDATE solicitud_orden_compra soc
SET 
    estado = 5, -- EN ESPERA DE ACTA
    observacion_sincronizacion = 'Pasa a espera de acta tras atención de Edición OPEX',
    updated_at = NOW()
FROM planobra po
LEFT JOIN detalle_obra_firmas dof ON po.itemplan = dof.itemplan
WHERE 
    soc.itemplan = po.itemplan
    AND soc.itemplan = :itemplan
    AND soc.tipo_solicitud = 3 -- Certificación Contable
    AND soc.estado = 4 -- Retenida por adenda pendiente
    AND (dof.id_estado_firma IS NULL OR dof.id_estado_firma != 5);

-- 4. Registro de auditoría
INSERT INTO log_auditoria_orden_compra (
    id_log,
    codigo_solicitud,
    itemplan,
    tipo_evento,
    costo_anterior,
    costo_nuevo,
    usuario_registro,
    fecha_registro
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    :itemplan,
    'ATENCION_EDICION_OPEX',
    :costo_sap_anterior,
    :nuevo_costo_sap,
    :usuario_ejecutor,
    NOW()
);

COMMIT;
```

---

## 7. Event-Driven Architecture: Eventos Kafka y CloudEvents 1.0

### Contrato CloudEvents 1.0 JSON
* **Tópico:** `telecom.mas-despliegue.orden-compra.edicion-atendida-opex.v1`
* **Partition Key:** `data.itemplan`

```json
{
  "specversion": "1.0",
  "id": "e4b3c2a1-0987-4321-bca9-0123456789ab",
  "source": "/ms-obras-mas-despliegue/atencion-oc/opex",
  "type": "telecom.mas-despliegue.orden-compra.edicion-atendida-opex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T16:45:00.000Z",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "codigoSolicitud": "SOL-ED-OPEX-2026-0044",
    "itemplan": "24-001234-OPEX",
    "ordenCompra": "4500987654",
    "costoSapAnterior": 38200.00,
    "costoSapNuevo": 45800.50,
    "diferenciaCosto": 7600.50,
    "tipoPresupuesto": "OPEX",
    "centroCosto": "CECO-LIMA-NORTE-01",
    "usuarioAtencion": "GETEC_ANALISTA",
    "certificacionSincronizada": {
      "aplicoSincronizacion": true,
      "codigoSolicitudCert": "SOL-CERT-2026-0098",
      "nuevoEstado": 1,
      "descripcionEstado": "PENDIENTE"
    }
  }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Master)
    participant Kafka as Amazon MSK (Kafka)

    Note over Analista,Kafka: Fase 1: Descarga y Carga de Archivo
    Analista->>APIGW: GET /api/v1/obras/ordenes-compra/opex/edicion/plantilla (JWT)
    APIGW->>MS: Forward GET /plantilla
    MS-->>Analista: 200 OK (plantilla_edicion_oc_opex.xlsx)

    Analista->>APIGW: POST /api/v1/obras/ordenes-compra/opex/edicion/validar-lote (Multipart)
    APIGW->>MS: Forward POST /validar-lote
    MS->>DB: Consultar solicitudes OPEX (estado = 1, tipo = 2) y quiebres activos
    DB-->>MS: Filas existentes y estado de obras
    MS-->>Analista: 200 OK (Balance de registros: Conformes / Observados)

    Note over Analista,Kafka: Fase 2: Confirmación y Procesamiento Transaccional
    Analista->>APIGW: POST /api/v1/obras/ordenes-compra/opex/edicion/procesar-lote (JSON)
    APIGW->>MS: Forward POST /procesar-lote
    
    critical Bloque Transaccional @Transactional (Isolation = READ_COMMITTED)
        MS->>DB: UPDATE solicitud_orden_compra SET estado = 2 (ATENDIDO)
        MS->>DB: UPDATE planobra SET costo_sap = :nuevo_costo
        MS->>DB: Sincronizar certificaciones retenidas (RN-MAS-008: PENDIENTE o EN ESPERA DE ACTA)
        MS->>DB: INSERT log_auditoria_orden_compra
    end

    MS->>Kafka: Publish telecom.mas-despliegue.orden-compra.edicion-atendida-opex.v1
    Kafka-->>MS: Ack Broker (RecordMetadata)
    MS-->>APIGW: 200 OK (Resumen: Lote procesado y certificaciones sincronizadas)
    APIGW-->>Analista: 200 OK (Renderizar confirmación y balance de éxito)
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Validación Conforme y Procesamiento Atómico** | `ValidacionEdicionOpexService` | Parseo SXSSF + query de existencia de solicitudes y quiebre | Retorna balance con `totalConformes > 0` y habilita botón de proceso. |
| **E1: Sincronización RN-MAS-008 (Firmas Completas)** | `SincronizacionCertificacionService` | `UPDATE solicitud_orden_compra SET estado = 1 WHERE tipo=3 AND estado=4 AND idEstadoFirma=5` | Certificación transiciona a PENDIENTE (1), quedando lista para HU-MAS-015. |
| **E1: Sincronización RN-MAS-008 (Firmas Incompletas)** | `SincronizacionCertificacionService` | `UPDATE solicitud_orden_compra SET estado = 5 WHERE tipo=3 AND estado=4 AND idEstadoFirma!=5` | Certificación transiciona a EN ESPERA DE ACTA (5). |
| **E2: Detección de Quiebres y Observación** | `FiltroQuiebreEvaluator` | `SELECT count(*) FROM solicitud_orden_compra WHERE tipo=1 AND estado=1 AND itemplan=:itemplan` | Fila observada con mensaje: `"Tiene una solicitud en quiebre"`. |
| **E2: Bloqueo Preventivo ante Inconsistencias Totales** | `AtencionEdicionOpexController` | Evaluación de `totalConformes == 0` | Respuesta 400 Bad Request o botón UI deshabilitado. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.opex.edicion.validaciones.count` (Tag: `resultado=[EXITO|ERROR]`).
  * `mas_despliegue.oc.opex.edicion.procesados.count` (Tag: `resultado=ATENDIDO`).
  * `mas_despliegue.oc.opex.edicion.certificaciones_sincronizadas.count` (Tag: `nuevo_estado=[PENDIENTE|EN_ESPERA_ACTA]`).
  * `mas_despliegue.oc.opex.edicion.duracion.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T16:45:00.120Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.EdicionOpexService",
    "message": "Lote de edicion OPEX procesado exitosamente",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "usuario": "GETEC_ANALISTA",
    "totalRegistros": 23,
    "certificacionesSincronizadas": 5
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `InvalidExcelFormatException` | `"Formato de archivo no soportado o columnas inválidas."` | El usuario subió un archivo no Excel o alteró los nombres de cabecera. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra:atender_edicion_opex."` | Token JWT carece del claim o rol RBAC adecuado. |
| **404 Not Found** | `SolicitudNotFoundException` | `"SOLICITUD NO RECONOCIDA"` | El código de solicitud no existe en la base de datos de Más Despliegue. |
| **409 Conflict** | `SolicitudInQuiebreException` | `"Tiene una solicitud en quiebre"` | La obra asociada tiene un quiebre presupuestal pendiente que bloquea adendas. |
| **409 Conflict** | `SolicitudAlreadyProcessedException` | `"SOLICITUD ATENDIDA / CANCELADA"` | La solicitud ya se encuentra en un estado final. |
| **422 Unprocessable Entity** | `InvalidItemplanAssociationException` | `"SOLICITUD SIN ITMEPLAN / CON MAS DE 1 ITEMPLAN ASOCIADO"` | Registro huérfano o inconsistencia relacional de obras. |
| **500 Internal Server Error** | `BatchProcessingException` | `"Error transaccional al procesar el lote de edición OPEX."` | Fallo de conexión o violación de integridad; rollback atómico ejecutado. |

