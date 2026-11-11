---
id: HU-FIJ-241
title: "Especificación Técnica: Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-241 — Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece el diseño de arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional PostgreSQL transaccional, eventos Apache Kafka y diagramas de secuencia para el servicio de dictamen resolutivo aprobatorio de cotizaciones de Planta Interna (`/aprobInterna`), correspondiente al Hito 9.3 de Planta Interna bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la rama transaccional aprobatoria legacy contenida en `controllers/cf_plantaInterna/C_aprobacion_interna.php::asignarGrafoInterna` (rama `estado = 1`), migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)** y frontend reactivo en **Angular 18+ (LTS)**. Garantiza la ejecución atómica bajo el estándar ACID de:
1. Validación algorítmica de no duplicidad de solicitudes de OC activas en trámite (`MSG-FIJ-713`).
2. Congelamiento inmutable de los montos evaluados de Mano de Obra y Materiales.
3. Generación automática y cronológica del código correlativo anual de la Solicitud de Creación de OC (ej. `2026-06-02159`).
4. Inserción de la Solicitud de OC en estado `PENDIENTE` en `fija.solicitud_orden_compra` e `fija.itemplan_x_solicitud_oc`.
5. Conservación del estado canónico del Itemplan en `DISEÑO` (ID `2`), marcando la cotización/PTR como aprobada con montos congelados.
6. Registro inmutable de auditoría transaccional en `fija.log_planobra` y publicación asíncrona de evento de negocio en Amazon MSK.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Transaccional:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Identidad y OAuth2:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Broker de Eventos Asíncronos:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Observabilidad y Trazabilidad:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    aprobacion:
      id-tipo-planta: 2
      id-estado-diseno: 2
      estado-solicitud-creada: "PENDIENTE"
      formato-solicitud-oc: "yyyy-MM-#####"
      modulo-origen: "PLANTA_INTERNA"
      timeout-transaccion-ms: 5000
kafka:
  topics:
    cotizacion-dictaminada: "telecom.fija.planta_interna.cotizacion_dictaminada.v1"
spring:
  datasource:
    hikari:
      maximum-pool-size: 25
      minimum-idle: 10
      idle-timeout: 300000
      connection-timeout: 10000
  jpa:
    open-in-view: false
    properties:
      hibernate:
        jdbc:
          batch_size: 25
        order_inserts: true
        order_updates: true
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.write` | `DataSourceHealthIndicator` | `UP` | Conexión de escritura caída o latencia > 500 ms. (Severidad: Crítica). | Failover automático de nodo primario Aurora a réplica en multi-AZ. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de AWS Cognito. (Severidad: Alta). | Reintento con backoff exponencial y uso de claves cacheadas. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Timeout de publicación en topic de eventos > 3000 ms. (Severidad: Media). | Buffer local en cola de contingencia (DLQ) sin abortar transacción DB. |
| `service.correlativo` | `CorrelativoGeneratorHealthCheck` | `UP` | Error de acceso a secuencia correlativa de solicitudes. (Severidad: Alta). | Alerta inmediata al pool de soporte y bloqueo preventivo de peticiones. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El endpoint de dictamen implementa una arquitectura transaccional atómica bajo el patrón Command (CQS):

$$\text{Angular 18} \xrightarrow{\text{POST /dictamen (APROBAR)}} \text{API Gateway} \xrightarrow{\text{Validar JWT + Scope fija:aprobacion_pin:write}} \text{DictamenService}$$
$$\implies \text{Aurora Master (SELECT FOR UPDATE)} \xrightarrow{\text{Validar RN-FIJ-002}} \text{INSERT Solicitud OC + UPDATE ptr_planta_interna + INSERT log_planobra}$$
$$\implies \text{Commit ACID} \xrightarrow{\text{Kafka Producer (Event)}} \text{HTTP 200 OK (Solicitud Generada)}$$

### Premisas Técnicas y Respuestas HTTP Normalizadas
* `Autenticación`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización y SoD`: code--> `403`:message->`MSG-FIJ-711: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`
* `Conflicto de Duplicidad`: code--> `409`:message->`MSG-FIJ-713: El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite.`
* `Transacción Exitosa`: code--> `200`:message->`MSG-FIJ-716: Cotización de Planta Interna aprobada con éxito. Solicitud de OC generada: {cod_solicitud}.`
* `Error de Parámetros`: code--> `400`:message->`Petición inválida: el formato del Itemplan o la acción indicada es incorrecta.`
* `Error Transaccional`: code--> `500`:message->`Error interno al procesar el dictamen de aprobación en base de datos.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` | `POST` | `fija:aprobacion_pin:write` | Procesa el dictamen de la cotización. Para la rama aprobatoria, valida no existencia de solicitud previa, congela costos, genera solicitud de OC en estado PENDIENTE, mantiene el Itemplan en DISEÑO (ID 2) con cotización aprobada y registra auditoría. |

### Parámetros del Endpoint
* **Path Parameter:**
  * `itemplan` (String, Obligatorio): Código unívoco del plan de obra. Validación estricta por expresión regular: `^[0-9]{2}-[0-9]{10}$` (ej. `26-6993469121`).
* **Request Headers:**
  * `Authorization: Bearer {jwt_token}` (Obligatorio).
  * `Content-Type: application/json` (Obligatorio).
  * `X-Correlation-Id: {uuid}` (Opcional, inyectado por API Gateway).

---

## 6. Esquema de Payloads JSON

### 6.1 Request Payload: POST /cotizaciones/{itemplan}/dictamen

```json
{
  "accion": "APROBAR",
  "observaciones": null
}
```

### 6.2 Response 200 OK: Aprobación Exitosa (`MSG-FIJ-716`)

```json
{
  "codigoSolicitudOc": "2026-06-02159",
  "itemplan": "26-6993469121",
  "montoMo": 2830.00,
  "montoMat": 1450.00,
  "montoTotal": 4280.00,
  "estado": "PENDIENTE",
  "idEstadoPlan": 2,
  "descripcionEstadoPlan": "DISEÑO",
  "fechaRegistro": "2026-11-09T14:40:00Z",
  "mensaje": "MSG-FIJ-716: Cotización de Planta Interna aprobada con éxito. Solicitud de OC generada: 2026-06-02159."
}
```

### 6.3 Response 409 Conflict: Solicitud Previa en Trámite (`MSG-FIJ-713`)

```json
{
  "timestamp": "2026-11-09T14:40:00Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-FIJ-713",
  "message": "El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

### 6.4 Response 403 Forbidden: Violación SoD o Sin Permiso (`MSG-FIJ-711`)

```json
{
  "timestamp": "2026-11-09T14:40:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-711",
  "message": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

### 6.5 Response 401 Unauthorized: Sesión Caducada (`MSG-FIJ-691`)

```json
{
  "timestamp": "2026-11-09T14:40:00Z",
  "status": 401,
  "error": "Unauthorized",
  "code": "MSG-FIJ-691",
  "message": "Su sesión ha expirado, ingrese nuevamente al sistema.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Verificación Solicitud Previa | Aurora PostgreSQL | Síncrono | `SELECT COUNT(1) FROM fija.solicitud_orden_compra WHERE itemplan = ? AND estado_solicitud = 'PENDIENTE'` | Bloqueante / Aislamiento `READ_COMMITTED` |
| Bloqueo Fila Itemplan | Aurora PostgreSQL | Síncrono | `SELECT * FROM fija.planobra WHERE itemplan = ? FOR UPDATE` | Bloqueo pesimista para evitar carreras concurrentes |
| Creación Solicitud OC | Aurora PostgreSQL | Síncrono | `INSERT INTO fija.solicitud_orden_compra ...` | Atómica / ACID en transacción única |
| Vinculación Obra-Solicitud | Aurora PostgreSQL | Síncrono | `INSERT INTO fija.itemplan_x_solicitud_oc ...` | Consistencia referencial de clave foránea |
| Actualización Cotización / PTR | Aurora PostgreSQL | Síncrono | `UPDATE fija.ptr_planta_interna SET estado_aprobacion = 'APROBADA' WHERE itemplan = ?` | Cotización aprobada conservando Itemplan en `DISEÑO` (`id_estado_plan = 2`) |
| Bitácora Transaccional | Aurora PostgreSQL | Síncrono | `INSERT INTO fija.log_planobra ...` | Trazabilidad obligatoria inmutable (`RN-GLO-002`) |
| Publicación de Evento | Amazon MSK (Kafka) | Asíncrono | `kafkaTemplate.send("telecom.fija.planta_interna.cotizacion_dictaminada.v1", event)` | `acks=all` para tolerancia a fallos |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema para Planta Interna de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla de Solicitudes de Orden de Compra (Cabecera)
CREATE TABLE IF NOT EXISTS fija.solicitud_orden_compra (
    id_solicitud BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(20) NOT NULL UNIQUE,
    itemplan VARCHAR(10) NOT NULL,
    monto_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total NUMERIC(14,2) NOT NULL,
    estado_solicitud VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    tipo_solicitud VARCHAR(20) NOT NULL DEFAULT 'CREACION_OC',
    origen_modulo VARCHAR(50) NOT NULL DEFAULT 'PLANTA_INTERNA',
    id_usuario_creacion VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_atencion_sap TIMESTAMP WITHOUT TIME ZONE,
    orden_compra_sap VARCHAR(20),
    CONSTRAINT fk_solicitud_planobra FOREIGN KEY (itemplan) REFERENCES fija.planobra(itemplan)
);

-- Tabla de Relación Itemplan - Solicitud de OC
CREATE TABLE IF NOT EXISTS fija.itemplan_x_solicitud_oc (
    id_correlativo BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL,
    id_solicitud BIGINT NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_itemplan_solicitud_plan FOREIGN KEY (itemplan) REFERENCES fija.planobra(itemplan),
    CONSTRAINT fk_itemplan_solicitud_sol FOREIGN KEY (id_solicitud) REFERENCES fija.solicitud_orden_compra(id_solicitud)
);

-- Tabla de Bitácora Transaccional Inmutable
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL,
    id_estado_origen INT NOT NULL,
    id_estado_destino INT NOT NULL,
    accion VARCHAR(50) NOT NULL,
    monto_mo NUMERIC(14,2),
    monto_mat NUMERIC(14,2),
    monto_total NUMERIC(14,2),
    codigo_solicitud_oc VARCHAR(20),
    usuario_accion VARCHAR(50) NOT NULL,
    trazabilidad_ip VARCHAR(45),
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Secuencia para código correlativo anual de Solicitud de OC
CREATE SEQUENCE IF NOT EXISTS fija.seq_solicitud_oc_anual START WITH 1 INCREMENT BY 1;

-- Índices de alto rendimiento para validaciones y consultas
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_itemplan_estado ON fija.solicitud_orden_compra (itemplan, estado_solicitud);
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_codigo ON fija.solicitud_orden_compra (codigo_solicitud);
CREATE INDEX IF NOT EXISTS idx_itemplan_solicitud_rel ON fija.itemplan_x_solicitud_oc (itemplan, id_solicitud);
CREATE INDEX IF NOT EXISTS idx_log_planobra_itemplan ON fija.log_planobra (itemplan, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora (PostgreSQL)
    participant Kafka as Amazon MSK (Kafka)
    actor SAP as SAP ERP / ROBOTOC

    Note over Gestor,SAP: 1. Invocación de Validación y Confirmación de Aprobación
    Gestor->>UI: Clic en botón "Validación" ([✔]) en la grilla (btnValidacion)
    UI-->>Gestor: Despliega modal "SELECCIONAR UNA OPCIÓN" (mdlSeleccionarOpcion)
    Gestor->>UI: Clic en botón "Aprobar" (btnAprobar - As-Is: validar)
    UI-->>Gestor: Despliega diálogo confirmación "¿Desea aprobar la cotizacion?" [SI] [NO]
    Gestor->>UI: Clic en botón "SI" (btnConfirmarAprobarSi)
    UI->>UI: Activar spinner (spnProcesandoAprobacion) y deshabilitar botones
    UI->>GW: POST /api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen
    GW->>GW: Validar JWT y Scope fija:aprobacion_pin:write
    GW->>Core: Enviar payload {"accion": "APROBAR"} con Claims de Gestor

    Note over Core,DB: 2. Transacción Atómica en Base de Datos
    Core->>DB: Iniciar transacción @Transactional
    Core->>DB: SELECT COUNT(1) FROM fija.solicitud_orden_compra WHERE itemplan='26-6993469121' AND estado_solicitud='PENDIENTE'
    alt Existe solicitud previa activa
        DB-->>Core: count > 0
        Core-->>GW: HTTP 409 Conflict (MSG-FIJ-713)
        GW-->>UI: HTTP 409 Conflict
        UI-->>Gestor: Muestra alerta de bloqueo MSG-FIJ-713
    else No existe conflicto previo
        DB-->>Core: count = 0 (Conforme)
        Core->>DB: SELECT * FROM fija.planobra WHERE itemplan='26-6993469121' FOR UPDATE
        Core->>DB: Obtener siguiente valor de correlativo (seq_solicitud_oc_anual)
        Core->>DB: INSERT INTO fija.solicitud_orden_compra (codigo, itemplan, monto_total, estado='PENDIENTE')
        Core->>DB: INSERT INTO fija.itemplan_x_solicitud_oc (itemplan, id_solicitud)
        Core->>DB: UPDATE fija.ptr_planta_interna (cotización aprobada; planobra se mantiene en id_estado_plan=2 DISEÑO)
        Core->>DB: INSERT INTO fija.log_planobra (itemplan, estado_origen=2, estado_destino=2, accion='APROBAR_COTIZACION')
        Core->>DB: Commit de transacción
        DB-->>Core: Transacción exitosa persistida

        Note over Core,Kafka: 3. Publicación Asíncrona de Evento
        Core->>Kafka: Emitir CotizacionAprobadaEvent (itemplan, codigoSolicitud, montoTotal)
        Core-->>GW: HTTP 200 OK con código solicitud 2026-06-02159 (MSG-FIJ-716)
        GW-->>UI: HTTP 200 OK
        UI->>UI: Cerrar modales mdlConfirmacionAprobacion y mdlSeleccionarOpcion
        UI-->>Gestor: Desplegar Toast de éxito MSG-FIJ-716 y remover fila de grilla

        Note over Kafka,SAP: 4. Downstream: Atención en SAP ERP por ROBOTOC
        Kafka->>SAP: Ingesta de Solicitud de Creación OC para emisión de pedido de compra
    end
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Automatizadas:** $\ge 85\%$ en pruebas unitarias y de integración (`@SpringBootTest`, `@AutoConfigureMockMvc`, `Testcontainers PostgreSQL`).
* **Calidad de Código y Seguridad:** Cero incidencias críticas en análisis estático SonarQube (Quality Gate A Passed). Análisis de dependencias con OWASP Dependency-Check.
* **SLA de Rendimiento Transaccional:** Latencia de procesamiento de la transacción $< 500\text{ ms}$ en $p95$. Bloqueo de fila liberado en $< 80\text{ ms}$.
* **Validación de Parámetros:** Uso estricto de bean validation `@Valid`, `@Pattern(regexp = "^[0-9]{2}-[0-9]{10}$")` y `@NotNull` en payloads de entrada.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno de APIs (`Gobierno API.md`):** Endpoint REST bajo estándares corporativos, uso del método `POST` para comandos transaccionales, código de respuesta `200 OK` con DTO enriquecido y manejo de errores normalizado según RFC 7807 (`ProblemDetail`).
* **Seguridad y Control SoD (`CoE Seguridad.md`):** Principio de privilegio mínimo con verificación estricta del scope `fija:aprobacion_pin:write`. Bloqueo absoluto a perfiles técnicos de contratas colaboradoras mediante `@PreAuthorize`.
* **Observabilidad (`CoE Observabilidad.md`):** Trazabilidad distribuida con OpenTelemetry, inyección de `X-Correlation-Id` en logs JSON estructurados y registro inmutable en `fija.log_planobra`.
* **DevSecOps (`Lineamiento DevSecOps.md`):** Despliegue automatizado en AWS ECS Fargate mediante contenedor inmutable Docker, escaneo de vulnerabilidades Trivy en pipeline de CI/CD.
