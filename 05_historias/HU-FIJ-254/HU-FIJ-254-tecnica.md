---
id: HU-FIJ-254
title: "Especificación Técnica: Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-254 — Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC

## 1. Alcance General y Propósito del Componente

La presente especificación técnica formaliza la arquitectura backend, los contratos REST OpenAPI 3.0, el modelo de datos relacional para **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, la orquestación transaccional en **Spring Boot 3 (Java 21 LTS)**, la emisión de eventos asíncronos mediante **Amazon MSK (Apache Kafka)** y el circuito de integración downstream con **SAP ERP (vía ROBOTOC / GETEC)** para la capacidad resolutiva de dictamen de validación en la Bandeja de Validación de Planta Interna (`/bandejaValidacion`).

Este microservicio desacopla y moderniza la lógica procedimental legacy alojada en `controllers/cf_plantaInterna/C_bandeja_validacion.php` (específicamente los métodos `aprobarValidacionPIN` y `rechazarValidacionPIN`). Implementa una transacción atómica ACID (`@Transactional`) con control de concurrencia optimista (`@Version`) que:
1. Valida de forma estricta los privilegios RBAC (Permiso DB ID `99` y scope `fija:validacion_pin:write`), aplicando la política de Segregación de Funciones (SoD) que bloquea el acceso a cualquier perfil de empresa colaboradora o contratista EECC (`RN-GLO-001`).
2. Verifica que la obra se encuentre en estado `Pre Liquidado` (ID numérico interno `9`) bajo `RN-FIJ-001` y pertenezca a Planta Interna (`idTipoPlanta = 2`, `RN-FIJ-015`).
3. En el circuito de **Aprobación**: transiciona el Itemplan al estado irreversible `Terminado` (ID numérico interno `4`, `RN-FIJ-002`) y ejecuta la evaluación financiera de `RN-FIJ-003`:
   - Si $\text{Monto Liquidado Final} \neq \text{Monto Cotizado Inicial}$ (Caso con Variación): inserta simultáneamente la **Solicitud de EDICIÓN OC** (tipo 2, estado `PENDIENTE`) y la **Solicitud de CERTIFICACIÓN OC** (tipo 3, estado `EN ESPERA ACTA`).
   - Si $\text{Monto Liquidado Final} = \text{Monto Cotizado Inicial}$ (Caso sin Variación): inserta directamente la **Solicitud de CERTIFICACIÓN OC** (tipo 3, estado `EN ESPERA ACTA`).
4. En el circuito de **Rechazo**: desestima la preliquidación técnica e invalida el expediente, revirtiendo el Itemplan al estado operativo `En Obra` (ID numérico interno `3`) para que la contrata subsane metrados o evidencias en campo.
5. Asienta en ambos flujos la traza inmutable en la bitácora `log_planobra` (`RN-GLO-002`) y publica eventos de dominio en Apache Kafka para la ingesta asíncrona por sistemas satélites y RPA de compras.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`) en VPC privada multizona (Multi-AZ).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con réplica de escritura primaria (Writer Instance) para persistencia atómica.
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server con validación de tokens JWT mediante clave pública asimétrica (JWKS).
* **Broker de Mensajería y Eventos:** Amazon MSK (Managed Streaming for Apache Kafka) con cifrado TLS en tránsito y autenticación IAM / mTLS.
* **Trazabilidad y Observabilidad:** AWS CloudWatch Logs, AWS X-Ray Tracer y OpenTelemetry para distributed tracing.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    validacion:
      id-tipo-planta-default: 2
      estado-preliquidado-id: 9
      estado-terminado-id: 4
      estado-en-obra-id: 3
      tipo-solicitud-edicion-oc: 2
      tipo-solicitud-certificacion-oc: 3
      estado-solicitud-pendiente: "PENDIENTE"
      estado-solicitud-espera-acta: "EN ESPERA ACTA"
    kafka:
      topic-validaciones: "telecom.fija.planta_interna.validaciones.v1"
      enabled: true
spring:
  datasource:
    url: jdbc:postgresql://${DB_AURORA_WRITER_HOST:localhost}:5432/db_fija_redes?currentSchema=fija
    username: ${DB_AURORA_USER:fija_app}
    password: ${DB_AURORA_PASSWORD:fija_secret}
    hikari:
      pool-name: HikariPool-FijaValidacionesRW
      maximum-pool-size: 20
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
      auto-commit: false
  jpa:
    open-in-view: false
    show-sql: false
    properties:
      hibernate:
        default_schema: fija
        jdbc.batch_size: 25
        order_inserts: true
        order_updates: true
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: https://cognito-idp.${AWS_REGION:us-east-1}.amazonaws.com/${COGNITO_USER_POOL_ID:us-east-1_example}
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.writer` | `DataSourceHealthIndicator` | `UP` | Conexión rechazada a Writer Instance o latencia > 500 ms. (Severidad: Crítica). | Failover automático de Aurora Multi-AZ y reconexión en pool HikariCP. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de Cognito. (Severidad: Alta). | Reintentar consulta de llaves con backoff exponencial y fallback a caché JWKS local. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Clúster MSK inalcanzable para publicación de eventos. (Severidad: Media). | Buffer temporal transaccional en tabla outbox relacional (`outbox_eventos`). |
| `diskSpace` | `DiskSpaceHealthIndicator` | `UP` | Espacio en disco en contenedor Fargate < 10%. (Severidad: Alta). | Alerta CloudWatch y reciclaje de tareas ECS por auto-scaling. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El microservicio procesa dos operaciones transaccionales atómicas aseguradas por Spring Security y autorizadas bajo el estándar OAuth2:

$$\text{Angular 18 HTTP POST} \xrightarrow{\text{Bearer JWT}} \text{Spring Security Filter (Valida Scope fija:validacion\_pin:write + Permiso DB 99)}$$
$$\implies \text{ABAC SoD Check: SI Perfil } \in \{127, 107\} \xrightarrow{\text{HTTP 403 Forbidden: MSG-FIJ-754}} \text{Abort}$$
$$\implies \text{Validación Transaccional: Buscar Itemplan con PESSIMISTIC\_WRITE Lock en Aurora}$$
$$\implies \text{Validar id\_estado\_plan == 9 (PRE-LIQUIDADO) + id\_tipo\_planta == 2 (PIN)}$$
$$\begin{cases} \mathbf{POST\ aprobrar:} & \text{Update id\_estado\_plan = 4 (TERMINADO)} \longrightarrow \text{Evaluar: Monto Liq } \neq \text{ Monto Cotizado} \\ & \begin{cases} \text{Con Variación:} & \text{Insert Solicitud EDICION (2, PENDIENTE) + Insert Solicitud CERT (3, EN ESPERA ACTA)} \\ \text{Sin Variación:} & \text{Insert Solicitud CERTIFICACION (3, EN ESPERA ACTA)} \end{cases} \\ \mathbf{POST\ rechazar:} & \text{Update id\_estado\_plan = 3 (En Obra)} \longrightarrow \text{Invalidar preliquidación} \end{cases}$$
$$\implies \text{Insert Audit Log en log\_planobra (RN-GLO-002)} \xrightarrow{\text{Commit Transacción Aurora}} \text{Publish Kafka Domain Event}$$
$$\implies \text{HTTP 200 OK Response DTO} \longrightarrow \text{Angular MatDialog Dismiss + Toast Notification + Grid Row Remove}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-754: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`
* `Parámetros Inválidos`: code--> `400`:message->`Formato de Itemplan inválido o payload malformado.`
* `Recurso No Encontrado`: code--> `404`:message->`El Itemplan especificado no existe en el sistema.`
* `Conflicto de Estado`: code--> `409`:message->`El Itemplan no se encuentra en estado Pre Liquidado (ID 9). Estado actual incompatible.`
* `Aprobación Conforme`: code--> `200`:message->`MSG-FIJ-752: La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas.`
* `Rechazo Conforme`: code--> `200`:message->`MSG-FIJ-753: La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra.`
* `Falla Interna`: code--> `500`:message->`Error interno al procesar la validación en base de datos.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar` | `POST` | `fija:validacion_pin:write` | Procesa el dictamen de aprobación: transiciona el Itemplan a `Terminado` (4), inserta solicitudes de OC bajo `RN-FIJ-003` y asienta auditoría. |
| `/api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar` | `POST` | `fija:validacion_pin:write` | Procesa el dictamen de rechazo: desestima la preliquidación, revierte el Itemplan a `En Obra` (3) y registra auditoría. |

### Parámetros de Ruta (Path Parameters)
* `itemplan` (Path, String, Requerido, pattern: `^\d{2}-\d{10}$`): Código alfanumérico unívoco de la obra de Red Fija (ej. `25-5476731912`).

---

## 6. Payloads JSON Canónicos

### 6.1 Endpoint: `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar`

#### Payload de Solicitud (Request Body)
```json
{
  "comentario": "Conformidad técnica y documental verificada en sala MDF conforme a protocolos reflectométricos.",
  "idUsuarioValidador": 110
}
```

#### Payload de Éxito (Response 200 OK - Caso Con Variación)
```json
{
  "itemplan": "25-5476731912",
  "estadoAnterior": "Pre Liquidado",
  "estadoNuevo": "Terminado",
  "idEstadoPlan": 4,
  "huboVariacion": true,
  "montoCotizado": 35000.00,
  "montoLiquidado": 39491.60,
  "solicitudesOcGeneradas": [
    {
      "codigoSolicitud": "SOL-ED-2026-000451",
      "tipoSolicitud": "EDICION_OC",
      "idTipoSolicitud": 2,
      "estadoSolicitud": "PENDIENTE",
      "monto": 39491.60
    },
    {
      "codigoSolicitud": "SOL-CERT-2026-000892",
      "tipoSolicitud": "CERTIFICACION_OC",
      "idTipoSolicitud": 3,
      "estadoSolicitud": "EN ESPERA ACTA",
      "monto": 39491.60
    }
  ],
  "fechaValidacion": "2026-11-09T18:15:30Z",
  "mensaje": "La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."
}
```

#### Payload de Éxito (Response 200 OK - Caso Sin Variación)
```json
{
  "itemplan": "25-5843130906",
  "estadoAnterior": "Pre Liquidado",
  "estadoNuevo": "Terminado",
  "idEstadoPlan": 4,
  "huboVariacion": false,
  "montoCotizado": 3817.00,
  "montoLiquidado": 3817.00,
  "solicitudesOcGeneradas": [
    {
      "codigoSolicitud": "SOL-CERT-2026-000893",
      "tipoSolicitud": "CERTIFICACION_OC",
      "idTipoSolicitud": 3,
      "estadoSolicitud": "EN ESPERA ACTA",
      "monto": 3817.00
    }
  ],
  "fechaValidacion": "2026-11-09T18:15:30Z",
  "mensaje": "La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."
}
```

---

### 6.2 Endpoint: `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar`

#### Payload de Solicitud (Request Body)
```json
{
  "motivoRechazo": "Metrados discrepantes en partida de empalme 23109-6 y ausencia de panel fotográfico en rack de transmisión.",
  "idUsuarioValidador": 110
}
```

#### Payload de Éxito (Response 200 OK)
```json
{
  "itemplan": "25-5476731912",
  "estadoAnterior": "Pre Liquidado",
  "estadoNuevo": "En Obra",
  "idEstadoPlan": 3,
  "fechaRechazo": "2026-11-09T18:15:30Z",
  "mensaje": "La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."
}
```

---

### 6.3 Payloads de Error Canónicos (RFC 7807 Problem Details)

#### Conflicto de Estado (Response 409 Conflict)
```json
{
  "type": "https://api.telecom.pe/errors/estado-incompatible",
  "title": "Conflicto en Estado de Obra",
  "status": 409,
  "detail": "El Itemplan 25-5476731912 se encuentra en estado 'Terminado' (ID 4). Solo es posible validar obras en estado 'Pre Liquidado' (ID 9).",
  "instance": "/api/v1/fija/planta-interna/validaciones/25-5476731912/aprobar",
  "errorCode": "RN-FIJ-001",
  "timestamp": "2026-11-09T18:15:30Z"
}
```

#### Acceso Denegado por Segregación de Funciones SoD (Response 403 Forbidden)
```json
{
  "type": "https://api.telecom.pe/errors/acceso-denegado-sod",
  "title": "Acceso Prohibido por Política SoD",
  "status": 403,
  "detail": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel. Perfiles de contratas EECC no pueden dictaminar validaciones.",
  "instance": "/api/v1/fija/planta-interna/validaciones/25-5476731912/aprobar",
  "errorCode": "MSG-FIJ-754",
  "timestamp": "2026-11-09T18:15:30Z"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Destino / Canal | Tipo de Operación | Evento / Entidad | Mecanismo de Sincronización | Garantía de Entrega |
|---|---|---|---|---|
| **Aurora PostgreSQL** | `UPDATE` / `INSERT` | Tablas `planobra`, `solicitud_orden_compra`, `log_planobra` | Transacción ACID con lock pesimista en base de datos. | Consistencia fuerte inmediata (Write-Committed). |
| **Amazon MSK (Kafka)** | `PUBLISH` | Evento `com.telecom.fija.obra_aprobada` | Kafka Producer con `acks=all` y serialización JSON. | At-least-once con idempotencia habilitada (`enable.idempotence=true`). |
| **Amazon MSK (Kafka)** | `PUBLISH` | Evento `com.telecom.fija.solicitud_oc_generada` | Notifica a ROBOTOC / GETEC para sincronización de compras ante SAP. | At-least-once con deduplicación por `codigo_solicitud`. |
| **Amazon MSK (Kafka)** | `PUBLISH` | Evento `com.telecom.fija.obra_rechazada` | Sincroniza auditoría interna y modelos de lectura (read-models) de bandejas; sin emisión de notificaciones a usuarios EECC (consulta directa en plataforma). | At-least-once. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- =============================================================================
-- ESQUEMA: fija (Red Fija - Planta Interna)
-- TABLAS AFECTADAS POR EL DICTAMEN DE VALIDACIÓN (HU-FIJ-254)
-- =============================================================================

SET search_path TO fija, public;

-- 1. Tabla Maestra de Obras (Actualización de Estado)
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    id_subproyecto INTEGER NOT NULL,
    id_central INTEGER NOT NULL,
    id_zonal INTEGER NOT NULL,
    id_empresa_colab INTEGER NOT NULL,
    id_tipo_planta INTEGER NOT NULL DEFAULT 2, -- 2: Planta Interna (PIN)
    id_estado_plan INTEGER NOT NULL DEFAULT 1,  -- 1: PRE-DISEÑO, 9: PRE-LIQUIDADO, 4: TERMINADO, 3: EN OBRA
    monto_cotizado_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_cotizado_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_cotizado_total NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_liquidado_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_liquidado_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_liquidado_total NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    fecha_pre_liquidacion TIMESTAMP WITH TIME ZONE,
    fecha_termino TIMESTAMP WITH TIME ZONE,
    fecha_valida TIMESTAMP WITH TIME ZONE,
    usuario_valida VARCHAR(50),
    version BIGINT NOT NULL DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_planobra_pin_estado ON fija.planobra(id_tipo_planta, id_estado_plan);

-- 2. Tabla de Solicitudes de Orden de Compra (Inserción en Aprobación)
CREATE TABLE IF NOT EXISTS fija.solicitud_orden_compra (
    id_solicitud BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(30) UNIQUE NOT NULL,
    id_tipo_solicitud INTEGER NOT NULL, -- 1: Creación, 2: Edición, 3: Certificación
    id_estado_solicitud VARCHAR(30) NOT NULL, -- 'PENDIENTE', 'EN ESPERA ACTA', 'ATENDIDO'
    monto NUMERIC(14,2) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_creacion VARCHAR(50) NOT NULL,
    observacion TEXT,
    id_solicitud_padre BIGINT REFERENCES fija.solicitud_orden_compra(id_solicitud),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_solicitud_oc_codigo ON fija.solicitud_orden_compra(codigo_solicitud);
CREATE INDEX IF NOT EXISTS idx_solicitud_oc_estado ON fija.solicitud_orden_compra(id_tipo_solicitud, id_estado_solicitud);

-- 3. Tabla Relacional Itemplan - Solicitud de Orden de Compra
CREATE TABLE IF NOT EXISTS fija.itemplan_solicitud_orden_compra (
    itemplan VARCHAR(20) NOT NULL REFERENCES fija.planobra(itemplan),
    id_solicitud BIGINT NOT NULL REFERENCES fija.solicitud_orden_compra(id_solicitud),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (itemplan, id_solicitud)
);

-- 4. Tabla Inmutable de Bitácora de Auditoría (log_planobra)
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL REFERENCES fija.planobra(itemplan),
    id_estado_plan_origen INTEGER,
    id_estado_plan_destino INTEGER NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    origen VARCHAR(100) NOT NULL DEFAULT 'Bandeja Validación PIN',
    comentario TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_log_planobra_itemplan ON fija.log_planobra(itemplan, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular 18 (Validación PIN)
    participant GW as AWS API Gateway / Kong
    participant Ctrl as ValidacionPinController
    participant Svc as ValidacionPinService
    participant DB as Amazon Aurora PostgreSQL
    participant MSK as Amazon MSK (Apache Kafka)
    participant SAP as ROBOTOC / SAP ERP

    Note over Gestor,UI: 1. Dictamen Resolutivo de Validación
    alt Caso A: Dictamen APROBAR (Ícono Check)
        Gestor->>UI: Clic en btnAprobarObra en grilla
        UI-->>Gestor: Despliega mdlConfirmacionAprobacion (Cabecera Roja)
        Gestor->>UI: Clic en btnConfirmarAprobacion ("Aceptar")
        UI->>GW: POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar
        GW->>Ctrl: Enruta con Bearer JWT (Valida Scope fija:validacion_pin:write)
        Ctrl->>Svc: aprobarValidacion(itemplan, requestDto, authUser)
        
        Svc->>DB: SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE
        DB-->>Svc: Retorna registro (Valida id_estado_plan == 9)
        
        Svc->>DB: UPDATE planobra SET id_estado_plan = 4 (TERMINADO), fecha_termino = NOW()
        
        alt Si Monto Liquidado != Monto Cotizado (Con Variación)
            Svc->>DB: INSERT INTO solicitud_orden_compra (tipo=2 EDICION, estado='PENDIENTE')
            Svc->>DB: INSERT INTO solicitud_orden_compra (tipo=3 CERTIFICACION, estado='EN ESPERA ACTA')
            Svc->>DB: INSERT INTO itemplan_solicitud_orden_compra (asocia solicitudes)
        else Si Monto Liquidado == Monto Cotizado (Sin Variación)
            Svc->>DB: INSERT INTO solicitud_orden_compra (tipo=3 CERTIFICACION, estado='EN ESPERA ACTA')
            Svc->>DB: INSERT INTO itemplan_solicitud_orden_compra (asocia solicitud)
        end
        
        Svc->>DB: INSERT INTO log_planobra (itemplan, origen=9, destino=4, usuario, NOW())
        DB-->>Svc: Commit de Transacción ACID Exitosa
        
        Svc->>MSK: Publish Event com.telecom.fija.obra_aprobada
        Svc->>MSK: Publish Event com.telecom.fija.solicitud_oc_generada
        MSK-->>SAP: Ingesta asíncrona de solicitudes para ROBOTOC
        
        Svc-->>Ctrl: AprobarValidacionResponseDto (200 OK)
        Ctrl-->>GW: HTTP 200 OK (MSG-FIJ-752)
        GW-->>UI: HTTP 200 OK
        UI-->>Gestor: Cierra modal, toast de éxito y remueve fila de la grilla

    else Caso B: Dictamen RECHAZAR (Ícono Tacho)
        Gestor->>UI: Clic en btnRechazarObra en grilla
        UI-->>Gestor: Despliega mdlConfirmacionRechazo (Alerta Naranja '!')
        Gestor->>UI: Clic en btnConfirmarRechazo ("SI")
        UI->>GW: POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar
        GW->>Ctrl: Enruta con Bearer JWT
        Ctrl->>Svc: rechazarValidacion(itemplan, requestDto, authUser)
        
        Svc->>DB: SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE
        DB-->>Svc: Retorna registro (Valida id_estado_plan == 9)
        
        Svc->>DB: UPDATE planobra SET id_estado_plan = 3 (En Obra), updated_at = NOW()
        Svc->>DB: INSERT INTO log_planobra (itemplan, origen=9, destino=3, motivo, usuario, NOW())
        DB-->>Svc: Commit de Transacción ACID Exitosa
        
        Svc->>MSK: Publish Event com.telecom.fija.obra_rechazada
        Note over DB,MSK: Evento interno de auditoría y read-model; sin notificación automática a EECC (la contrata consulta en su bandeja)
        
        Svc-->>Ctrl: RechazarValidacionResponseDto (200 OK)
        Ctrl-->>GW: HTTP 200 OK (MSG-FIJ-753)
        GW-->>UI: HTTP 200 OK
        UI-->>Gestor: Cierra modal, toast de advertencia y retira fila de la bandeja
    end
```

---

## 10. Lineamientos CoE y Consideraciones de Arquitectura Cloud

* **Gobierno de API REST:** Cumplimiento de especificación OpenAPI 3.0 con identificadores semánticos en minúsculas y guiones medios (kebab-case). Respuestas de excepción normalizadas bajo estándar RFC 7807 (`application/problem+json`).
* **CoE Seguridad y DevSecOps:**
  * Evaluación de claims de seguridad: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
  * Bloqueo preventivo en gateway y en controlador con `@PreAuthorize("hasAuthority('fija:validacion_pin:write')")`.
  * Escaneo automático de dependencias en pipeline CI/CD (OWASP Dependency-Check, Trivy y SonarQube).
* **CoE Observabilidad y Resiliencia:**
  * Métricas operativas exportadas vía Micrometer a Prometheus/CloudWatch: `fija.validaciones.aprobadas.count`, `fija.validaciones.rechazadas.count`, `fija.solicitudes_oc.generadas.count`.
  * Trazabilidad distribuida con OpenTelemetry inyectando `traceId` y `spanId` en cada log emitido.

---

## 11. Quality Gates Técnicos

* **Cobertura de Pruebas Unitarias y de Integración:** Cobertura de código fuente $\ge 85\%$ evaluada mediante Jacoco sobre controladores, servicios y repositorios.
* **Pruebas de Transaccionalidad:** Verificación de atomicidad mediante `@DataJpaTest` y contenedores Testcontainers PostgreSQL simulando fallos en la generación de solicitudes OC para asegurar rollback completo.
* **Control de Calidad SonarQube:** Cero vulnerabilidades (Security Hotspots = 0), cero bugs y deuda técnica $< 5\%$.
* **Validación de Entregables:** Verificación Poka-Yoke de cero tags HTML en Markdown, cero tabuladores y diagramas Mermaid compilados sin errores de sintaxis.
