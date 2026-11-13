---
id: HU-MAS-020
title: "Especificación Técnica: Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-020 -- Especificación Técnica: Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-TOPENCERT-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola administrativa de descarga de plantilla, pre-validación sintáctica/negocio en memoria y transición masiva de solicitudes de **Certificación de Orden de Compra (OC)** retenidas en `EN ESPERA DE ACTA` (`estado = 5`) hacia el estado `PENDIENTE` (`estado = 1`) para obras y servicios imputados a gasto operativo (**OPEX**) en Más Despliegue.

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
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms, Signals reactivos y Guards de autorización por scope. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo corporativo Genesis, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura y aislamiento transaccional `READ_COMMITTED`. |
| **Procesamiento Excel** | Apache POI 5.2.x (SXSSF streaming) | Lectura eficiente de streams binarios XLS/XLSX con bajo consumo de heap y validación de tipos de celda. |
| **Broker de Mensajería** | Apache Kafka (Amazon MSK) | Desacoplamiento asíncrono para eventos de transición bajo estándar CloudEvents 1.0. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra:transitar_actas_opex`
* **Roles RBAC Autorizados:**
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_SOPORTE_N2`: Soporte Técnico de Nivel 2 / Administrador de Certificación.
  * `ROLE_ADMIN_DESPLIEGUE`: Administrador con perfil de control de Más Despliegue.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Desacoplamiento Legacy y Directivas Backend
En el aplicativo legacy, esta operación dependía de una comprobación estática en PHP para el nombre de usuario `'hub lean soporte 2'`. En la arquitectura target moderna, esto se desacopla completamente mediante Spring Security y RBAC:

```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:transitar_actas_opex')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/opex/transicion-actas/procesar")
public ResponseEntity<RespuestaTransicionActasOpexDTO> procesarTransicionActasOpex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody SolicitudTransicionActasOpexDTO request) {
    String username = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(transicionActasOpexService.procesarTransicionActasOpexLote(request, username));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos Aurora** | `db` | Conectividad JDBC HikariCP | Query `SELECT 1` responde en $< 100\text{ ms}$ | Alerta PagerDuty crítica; rechaza peticiones con HTTP 503 Service Unavailable. |
| **Apache Kafka Broker** | `kafka` | Metadata ping cluster MSK | Brokers accesibles y metadata de tópicos sincronizada | Buffer transitorio local / reintento con backoff exponencial. |
| **Disco / Almacenamiento** | `diskSpace` | Espacio libre en volumen `/tmp` | Espacio disponible $> 2048\text{ MB}$ para procesamiento multipart | Limpieza reactiva de temporales; alerta advertencia al 80% de capacidad. |

---

## 4. Matriz de Endpoints y Contratos de Integración (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API Transición Masiva de Solicitudes a Pendiente OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio encargado de la descarga de plantillas, pre-validación en memoria y regularización en lote de solicitudes OPEX en espera de acta a estado pendiente.
paths:
  /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/plantilla:
    get:
      summary: Descargar plantilla oficial de transición de actas OPEX
      description: Emite un stream binario de formato Excel (.xls) con la cabecera preconfigurada CODIGO SOLICITUD.
      operationId: descargarPlantillaTransicionActasOpex
      responses:
        '200':
          description: Archivo Excel generado correctamente.
          content:
            application/vnd.ms-excel:
              schema:
                type: string
                format: binary
        '403':
          description: Scope insuficiente o perfil no autorizado.
        '500':
          description: Error interno al generar el archivo.

  /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/validar:
    post:
      summary: Pre-validar archivo de transición de actas OPEX en memoria
      description: Parsea el archivo Excel cargado e inspecciona en memoria el estado y la integridad referencial de cada solicitud OPEX.
      operationId: validarArchivoTransicionActasOpex
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required:
                - archivo
              properties:
                archivo:
                  type: string
                  format: binary
                  description: Archivo Excel (.xls o .xlsx) de hasta 10 MB.
      responses:
        '200':
          description: Pre-validación ejecutada satisfactoriamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaPrevalidacionOpexDTO'
        '400':
          description: Archivo corrupto, vacío o formato no admisible.
        '422':
          description: Estructura de cabeceras incorrecta en el archivo.

  /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/procesar:
    post:
      summary: Ejecutar transición masiva de solicitudes OPEX al estado PENDIENTE
      description: Actualiza transaccionalmente en base de datos las solicitudes conformes al estado PENDIENTE (1).
      operationId: procesarTransicionActasOpex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SolicitudTransicionActasOpexDTO'
      responses:
        '200':
          description: Lote OPEX transicionado satisfactoriamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RespuestaTransicionActasOpexDTO'
        '400':
          description: Array de solicitudes vacío o nulo.
        '409':
          description: Conflicto de concurrencia o cambio de estado durante la confirmación.

components:
  schemas:
    RespuestaPrevalidacionOpexDTO:
      type: object
      properties:
        totalFilas:
          type: integer
          example: 30
        filasValidas:
          type: integer
          example: 28
        filasObservadas:
          type: integer
          example: 2
        detalleFilas:
          type: array
          items:
            $ref: '#/components/schemas/FilaValidacionOpexDTO'

    FilaValidacionOpexDTO:
      type: object
      properties:
        numeroFila:
          type: integer
          example: 2
        codigoSolicitud:
          type: string
          example: "SOC-2026-000888"
        itemplan:
          type: string
          example: "26-0220200080"
        esValido:
          type: boolean
          example: true
        observacion:
          type: string
          example: "OK"
        codigoMensaje:
          type: string
          example: "MSG-MAS-TOP-000"

    SolicitudTransicionActasOpexDTO:
      type: object
      required:
        - codigosSolicitud
      properties:
        codigosSolicitud:
          type: array
          items:
            type: string
            example: "SOC-2026-000888"

    RespuestaTransicionActasOpexDTO:
      type: object
      properties:
        codigoRespuesta:
          type: string
          example: "MSG-MAS-SUC-007"
        mensaje:
          type: string
          example: "Se transicionaron satisfactoriamente 28 solicitudes de certificación OPEX al estado PENDIENTE."
        totalProcesadas:
          type: integer
          example: 28
        fechaProceso:
          type: string
          format: date-time
          example: "2026-11-11T12:28:00Z"
```

---

## 5. Modelo Físico de Base de Datos (DDL PostgreSQL 15+)

```sql
-- Script DDL para actualización y auditoría de transición masiva de solicitudes OPEX
-- Esquema: operaciones_mas_despliegue

-- 1. Actualización atómica en lote sobre solicitud_orden_compra (itemplan_solicitud_orden_compra)
-- Se actualizan únicamente aquellas solicitudes en estado 5 de tipo 3 (Certificación) OPEX
UPDATE operaciones_mas_despliegue.solicitud_orden_compra
SET 
    estado = 1, -- PENDIENTE
    usuario_to_pndte = :username,
    fecha_to_pndte = CURRENT_TIMESTAMP
WHERE codigo_solicitud IN (:codigosSolicitudList)
  AND estado = 5 -- EN ESPERA DE ACTA
  AND tipo_solicitud = 3 -- Certificación
  AND tipo_presupuesto = 'OPEX';

-- 2. Registro inmutable en bitácora de auditoría
INSERT INTO operaciones_mas_despliegue.log_seguimiento_sol_oc_rpa (
    codigo_solicitud,
    estado_anterior,
    estado_nuevo,
    usuario_registro,
    fecha_registro,
    tipo_accion,
    observacion
)
SELECT 
    s.codigo_solicitud,
    5,
    1,
    :username,
    CURRENT_TIMESTAMP,
    'TRANSICION_MASIVA_ACTAS_OPEX_A_PENDIENTE',
    'Transición administrativa masiva OPEX a estado PENDIENTE por regularización de actas digitales (RN-MAS-008, RN-MAS-010)'
FROM operaciones_mas_despliegue.solicitud_orden_compra s
WHERE s.codigo_solicitud IN (:codigosSolicitudList)
  AND s.estado = 1;

-- 3. Índices de optimización para validación masiva en lote OPEX
CREATE INDEX IF NOT EXISTS idx_sol_oc_opex_codigo_estado 
ON operaciones_mas_despliegue.solicitud_orden_compra (codigo_solicitud, estado, tipo_presupuesto);
```

---

## 6. Arquitectura Orientada a Eventos (Apache Kafka / CloudEvents 1.0)

Al confirmarse la persistencia transaccional, el microservicio publica un evento de dominio por cada solicitud transicionada para notificar a los consumidores aguas abajo.

### 6.1 Contrato del Evento CloudEvents 1.0
```json
{
  "specversion": "1.0",
  "id": "evt-8832b091-c1fa-4f2c-9a04-d002b2930f02",
  "source": "/ms-obras-mas-despliegue/transicion-actas-opex",
  "type": "pe.com.telefonica.mas.ordencompra.solicitud_transicionada_pendiente_opex",
  "datacontenttype": "application/json",
  "time": "2026-11-11T12:28:00.150Z",
  "data": {
    "codigoSolicitud": "SOC-2026-000888",
    "itemplan": "26-0220200080",
    "tipoPresupuesto": "OPEX",
    "estadoAnterior": 5,
    "estadoNuevo": 1,
    "descripcionEstado": "PENDIENTE",
    "usuarioRegularizador": "jsoporte2",
    "fechaTransicion": "2026-11-11T12:28:00Z",
    "motivo": "ACTA_OPEX_REGULARIZADA"
  }
}
```

* **Tópico Kafka:** `telecom.mas-despliegue.orden-compra.solicitud-transicionada-pendiente-opex.v1`
* **Partition Key:** `codigoSolicitud`.

---

## 7. Diagramas de Arquitectura y Secuencia Técnica

### 7.1 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Soporte as Analista GETEC / Soporte N2
    participant UI as Angular 18 Frontend
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL
    participant KFK as Apache Kafka (MSK)

    Note over Soporte,UI: Fase 1: Descarga de Plantilla Oficial
    Soporte->>UI: 1. Clic en "btnDescargarFormato"
    UI->>GW: 2. GET /api/v1/.../plantilla (OAuth2 Token)
    GW->>MS: 3. Valida JWT y enruta petición
    MS->>MS: 4. Genera stream SXSSF de 1 columna (CODIGO SOLICITUD)
    MS-->>GW: 5. 200 OK (Stream binario Excel)
    GW-->>UI: 6. Archivo binario
    UI-->>Soporte: 7. Descarga de plantilla solicitud_oc.xls

    Note over Soporte,UI: Fase 2: Pre-Validación en Memoria
    Soporte->>UI: 8. Carga archivo y pulsa "btnSubirArchivo"
    UI->>GW: 9. POST /api/v1/.../validar (multipart/form-data)
    GW->>MS: 10. Valida Scope mas_despliegue:orden_compra:transitar_actas_opex
    MS->>MS: 11. Parseo de celdas con Apache POI
    MS->>DB: 12. SELECT estado, COUNT(itemplan) FROM solicitud_oc WHERE tipo_presupuesto = 'OPEX' GROUP BY ...
    DB-->>MS: 13. Dataset de solicitudes OPEX con estados y cardinalidad
    MS->>MS: 14. Valida: estado == 5 y cant == 1
    MS-->>GW: 15. 200 OK con RespuestaPrevalidacionOpexDTO
    GW-->>UI: 16. JSON con métricas y detalle de filas
    UI-->>Soporte: 17. Grilla con dictamen OK y observaciones

    Note over Soporte,UI: Fase 3: Persistencia Atómica en Lote
    Soporte->>UI: 18. Clic en "btnProcesar" y confirma modal
    UI->>GW: 19. POST /api/v1/.../procesar (JSON con array de códigos)
    GW->>MS: 20. Valida autorización transaccional
    MS->>DB: 21. BEGIN TRANSACTION (READ_COMMITTED)
    MS->>DB: 22. UPDATE solicitud_orden_compra SET estado = 1 WHERE ...
    MS->>DB: 23. INSERT INTO log_seguimiento_sol_oc_rpa ...
    MS->>DB: 24. COMMIT TRANSACTION
    DB-->>MS: 25. Actualización confirmada
    MS->>KFK: 26. Emite CloudEvent solicitud_transicionada_pendiente_opex
    MS-->>GW: 27. 200 OK (MSG-MAS-SUC-007)
    GW-->>UI: 28. Respuesta de éxito
    UI-->>Soporte: 29. Toast verde y habilitación en cola de certificación OPEX
```

---

## 8. Estrategia de Testing y Calidad

### 8.1 Cobertura de Pruebas Unitarias e Integración
* **Pruebas Unitarias (JUnit 5 + Mockito):**
  * Validación del parser de Excel ante archivos vacíos, cabeceras incorrectas o formatos dañados.
  * Comprobación del motor de reglas para estados `1`, `2`, `3`, `4` y `5` en contexto OPEX.
  * Verificación del comportamiento del validador de cardinalidad de Itemplan (`cant == 0`, `cant == 1`, `cant > 1`).
  * Validación de la denegación de solicitudes de inversión (CAPEX) en esta consola.
* **Pruebas de Integración (Testcontainers + PostgreSQL):**
  * Verificación de la transacción atómica `@Transactional` ante fallos simulados a mitad de lote (Rollback íntegro).
  * Control de concurrencia simulando dos transiciones simultáneas sobre el mismo expediente.
* **Pruebas de Contrato (Pact / Spring Cloud Contract):**
  * Validación del esquema OpenAPI 3.0 para los DTOs de pre-validación y procesamiento OPEX.

---

## 9. Consideraciones de DevSecOps, Observabilidad y Despliegue

* **Contenerización:** Imagen Docker distroless (`gcr.io/distroless/java21-debian12`) sin shell de root, minimizando la superficie de ataque.
* **Manejo Seguro de Archivos Temporales:** Los archivos multipart se procesan mediante streaming y se eliminan inmediatamente tras la evaluación en memoria; prohibida la persistencia en disco no efímero.
* **Trazabilidad Distribuida:** Inyección de `X-Correlation-ID` y `traceparent` (W3C standard) en logs estructurados JSON para seguimiento E2E en OpenSearch.

---

## 10. Matriz de Riesgos Técnicos y Mitigaciones

| Riesgo Técnico | Impacto | Probabilidad | Estrategia de Mitigación |
|---|:---:|:---:|---|
| **Agotamiento de memoria por archivos Excel sobredimensionados** | Alto | Media | Restricción estricta de tamaño en Spring Boot ($10\text{ MB}$) y lectura mediante streaming SAX/SXSSF. |
| **Colisión concurrente con aprobación manual de firmas** | Medio | Baja | Aislamiento `READ_COMMITTED` con cláusula `WHERE estado = 5` en el UPDATE atómico; si el estado cambió, se ignora la fila. |
| **Mezcla presupuestal accidental de solicitudes CAPEX** | Alto | Baja | Cláusula estricta `AND tipo_presupuesto = 'OPEX'` en las consultas de validación y persistencia (`RN-MAS-010`). |
| **Dependencia de usuario estático en código legacy** | Alto | Resuelto | Eliminación completa de `'hub lean soporte 2'`; autorización gobernada por `ROLE_SOPORTE_N2` y scope JWT. |

---

## 11. Matriz de Trazabilidad Técnica (Legacy vs. To-Be)

| Componente Legacy (CodeIgniter PHP) | Microservicio To-Be (Spring Boot 3) | Capa Arquitectónica |
|---|---|---|
| `controllers/cf_certificacion/C_registro_oc_solicitud_masivo_cert_to_pndte.php` | `TransicionActasOpexController.java` | Controlador REST |
| Método `getExcelPartidasMO()` | `GET /api/v1/.../plantilla` | Generador SXSSF Excel |
| Método `uploadPOMO()` | `POST /api/v1/.../validar` | Validador en Memoria |
| Método `regMasiveOcSol()` | `POST /api/v1/.../procesar` | Servicio Transaccional `@Transactional` |
| Modelo `M_registro_oc_solicitud_masivo_cert_to_pndte.php` | `SolicitudOrdenCompraRepository.java` | Spring Data JPA / JDBC Batch |
| Vistas PHP / jQuery `#data-table` | `transicion-actas-opex.component.ts` | Angular 18+ Standalone |

