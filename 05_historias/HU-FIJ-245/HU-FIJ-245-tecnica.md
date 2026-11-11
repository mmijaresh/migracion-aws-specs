---
id: HU-FIJ-245
title: "Especificación Técnica: Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-245 — Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional PostgreSQL, eventos asíncronos Apache Kafka y diagramas de secuencia para el componente de creación de Peticiones de Trabajo (PTR) y cotización de partidas técnicas de Planta Interna (`/creacionPTR` y `/detalleIP`), correspondiente al Hito 9.2 de Planta Interna bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica monolítica legacy contenida en `controllers/cf_plantaInterna/C_detalle_planta_interna.php::cotizarEstacionPin`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, con frontend reactivo en **Angular 18+ (LTS)** y mensajería distribuida sobre **Amazon MSK (Apache Kafka)**. Implementa la persistencia atómica de la cabecera de PTR, el desglose granular de partidas, el cálculo algorítmico verificado de Mano de Obra y Materiales, la autogeneración del código unívoco correlativo institucional y la emisión del evento de dominio para encolado en la Bandeja de Aprobación PIN.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Seguridad y Autenticación:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Broker de Eventos:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Caché Distribuida:** Amazon ElastiCache for Redis (catálogos maestros y tarifarios).
* **Trazabilidad y Métricas:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    cotizacion:
      id-tipo-planta: 2
      area-default: "MO_PIN"
      estacion-default: "PIN"
      correlativo-prefijo: "2026-"
      catalogo-page-size-default: 5
      catalogo-max-page-size: 50
  kafka:
    topics:
      ptr-creada: "telecom.fija.planta_interna.ptr.v1"
spring:
  datasource:
    hikari:
      maximum-pool-size: 25
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
  jpa:
    open-in-view: false
    properties:
      hibernate.jdbc.batch_size: 50
      hibernate.order_inserts: true
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.write` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia de escritura > 1000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica secundaria con failover automático. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación JWKS con AWS Cognito. (Severidad: Alta). | Reintentar sincronización JWKS con backoff exponencial. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Broker MSK no confirma ACK en timeout de 3000 ms. (Severidad: Media). | Almacenar evento en Dead Letter Queue (DLQ) local en Aurora y reintentar. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Conexión caída a cluster ElastiCache. (Severidad: Baja). | Degradar a consulta directa sobre tabla de tarifario en Aurora DB. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El proceso de creación y cotización de PTR opera como una transacción atómica bajo aislamiento `READ_COMMITTED` garantizando la consistencia financiera:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST /obras/{itemplan}/estaciones/PIN/ptrs}} \text{Spring Security (Write Scope)} \xrightarrow{\text{Validar EECC + Estado}}$$
$$\implies \text{CommandService} \xrightarrow{\text{Cálculo + Insert Header + Batch Insert Detail}} \text{Aurora Master}$$
$$\implies \text{Commit Transaccional} \xrightarrow{\text{Kafka Producer}} \text{PtrCreadaEvent} \longrightarrow \text{HTTP 201 Created}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-722: Acceso denegado: No cuenta con permisos para formular cotizaciones de PTR.`
* `Validación Cantidad`: code--> `400`:message->`MSG-FIJ-727: Debe ingresar una cantidad mayor a cero para las partidas seleccionadas.`
* `Validación Partidas`: code--> `400`:message->`MSG-FIJ-728: Debe seleccionar al menos una actividad del catálogo para generar la cotización de la PTR.`
* `Creación Conforme`: code--> `201`:message->`MSG-FIJ-726: Operación exitosa: Se generó la PTR [CÓDIGO_PTR] para el Itemplan [CÓDIGO_ITEMPLAN] correctamente.`
* `Obra No Encontrada`: code--> `404`:message->`El Itemplan especificado no existe en el maestro general de obras.`
* `Conflicto de Estado`: code--> `409`:message->`El Itemplan no se encuentra en estado PRE-DISEÑO (ID 1) ni en DISEÑO (ID 2) con cotización rechazada desde Bandeja de Aprobación PIN, o ya registra una PTR concurrente activa.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/ptrs` | `POST` | `fija:cotizacion_pin:write` | Persistencia atómica de la cabecera de PTR, transición de Itemplan a `DISEÑO` (`ID 2`), desglose de partidas, recálculo algorítmico y emisión de evento Kafka. |
| `/api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/catalogo-actividades` | `GET` | `fija:cotizacion_pin:write` o `read` | Consulta paginada y filtrada del catálogo de actividades técnicas de Planta Interna con baremos y costos de kit. |
| `/api/v1/fija/planta-interna/obras/{itemplan}/detalle` | `GET` | `fija:cotizacion_pin:write` o `read` | Proporciona el resumen maestro de la obra, stepper de 7 etapas de PTR/Estación y tarjetas técnicas para `/detalleIP`. |

### Parámetros de Ruta y Consulta para `POST .../PIN/ptrs`
* `itemplan` (Path, String, Obligatorio): Identificador de 10 caracteres numéricos con guion (regex: `^[0-9]{2}-[0-9]{10}$`).
* Request Body (JSON, Obligatorio): Contrato `CrearPtrRequestDto` con `idArea` y lista de objetos `PartidaCotizacionDto`.

### Parámetros para `GET .../catalogo-actividades`
* `search` (Query, String, Opcional): Texto para filtrado reactivo sobre nombre de actividad.
* `page` (Query, Integer, Default 0): Índice de paginación.
* `size` (Query, Integer, Default 5): Tamaño de página configurable (5, 10, 25, 50).

---

## 6. Esquema de Payloads JSON

### 6.1 Request Body: POST /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/ptrs

```json
{
  "idArea": "MO_PIN",
  "partidas": [
    {
      "idActividad": 105,
      "descripcion": "ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M",
      "precio": 43.19,
      "baremo": 7.50,
      "cantidad": 2,
      "precioKit": 857.61
    }
  ]
}
```

### 6.2 Response 201 Created: POST .../PIN/ptrs

```json
{
  "codigoPtr": "2026-00192837",
  "itemplan": "26-9913427334",
  "idArea": "MO_PIN",
  "estado": "NO APROBADO",
  "idEstado": 1,
  "costoMoTotal": 647.85,
  "costoMatTotal": 1715.22,
  "total": 2363.07,
  "fechaRegistro": "2026-11-09T17:30:00Z",
  "partidas": [
    {
      "idDetalle": 849201,
      "idActividad": 105,
      "partida": "ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M",
      "precio": 43.19,
      "baremo": 7.50,
      "cantidad": 2,
      "costoMo": 647.85,
      "precioKit": 857.61,
      "costoMat": 1715.22,
      "total": 2363.07
    }
  ]
}
```

### 6.3 Response 400 Bad Request: Cantidad Inválida (`MSG-FIJ-727`)

```json
{
  "timestamp": "2026-11-09T17:31:00Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-727",
  "message": "Debe ingresar una cantidad mayor a cero para las partidas seleccionadas.",
  "path": "/api/v1/fija/planta-interna/obras/26-9913427334/estaciones/PIN/ptrs"
}
```

### 6.4 Response 400 Bad Request: Sin Partidas (`MSG-FIJ-728`)

```json
{
  "timestamp": "2026-11-09T17:31:30Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-FIJ-728",
  "message": "Debe seleccionar al menos una actividad del catálogo para generar la cotización de la PTR.",
  "path": "/api/v1/fija/planta-interna/obras/26-9913427334/estaciones/PIN/ptrs"
}
```

### 6.5 Response 403 Forbidden: Sin Scope Autorizado (`MSG-FIJ-722`)

```json
{
  "timestamp": "2026-11-09T17:32:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-722",
  "message": "Acceso denegado: No cuenta con permisos para formular cotizaciones de PTR.",
  "path": "/api/v1/fija/planta-interna/obras/26-9913427334/estaciones/PIN/ptrs"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Cabecera PTR | Aurora PostgreSQL Master | Síncrono | `INSERT INTO ptr_planta_interna` | Transaccional ACID (`Isolation.READ_COMMITTED`) |
| Desglose Partidas | Aurora PostgreSQL Master | Síncrono | `INSERT INTO detalle_ptr_cotizacion` (Batch) | Mapeo 1:N vinculado por clave foránea `codigo_ptr` |
| Bitácora Plan Obra | Aurora PostgreSQL Master | Síncrono | `INSERT INTO log_planobra` | Acción `COTIZACION_PTR_REGISTRADA` con usuario y timestamp |
| Catálogo Actividades | Redis ElastiCache / Aurora | Síncrono | `GET / HGETALL` (TTL 30 min) | Caché de tarifario homologado con fallback a BD |
| Evento de Dominio | Apache Kafka (MSK) | Asíncrono | `Producer.send()` con confirmación `acks=all` | Tópico `telecom.fija.planta_interna.ptr.v1` (`PtrCreadaEvent`) |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla general de Obras de Red Fija
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    nombre_plan VARCHAR(255) NOT NULL,
    id_subproyecto INT NOT NULL,
    id_central INT NOT NULL,
    id_zonal INT NOT NULL,
    id_empresa_colab INT NOT NULL,
    id_tipo_planta INT NOT NULL DEFAULT 2,
    id_estado_plan INT NOT NULL DEFAULT 1, -- 1: PRE-DISEÑO (transiciona a 2: DISEÑO al cotizar PTR)
    fecha_inicio DATE,
    fecha_prev_ejec DATE,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_registro VARCHAR(50) NOT NULL
);

-- Catálogo maestro de Actividades y Tarifas PIN
CREATE TABLE IF NOT EXISTS fija.actividad_catalogo_pin (
    id_actividad INT PRIMARY KEY,
    descripcion_actividad VARCHAR(255) NOT NULL,
    baremo NUMERIC(8,2) NOT NULL DEFAULT 1.00,
    costo_kit NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    flg_activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_actualizacion TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Peticiones de Trabajo (PTR) de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    id_area VARCHAR(10) NOT NULL DEFAULT 'MO_PIN',
    rango_ptr VARCHAR(20),
    valor_material NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    estado_ptr INT NOT NULL DEFAULT 1, -- 1: No Aprobado (etapa inicial de PTR pendiente en Aprobación PIN)
    fecha_cotizacion TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_cotizacion VARCHAR(50) NOT NULL
);

-- Tabla de Detalle de Partidas Cotizadas
CREATE TABLE IF NOT EXISTS fija.detalle_ptr_cotizacion (
    id_detalle BIGSERIAL PRIMARY KEY,
    codigo_ptr VARCHAR(20) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr) ON DELETE CASCADE,
    id_actividad INT NOT NULL REFERENCES fija.actividad_catalogo_pin(id_actividad),
    descripcion_actividad VARCHAR(255) NOT NULL,
    precio_unitario NUMERIC(12,2) NOT NULL,
    baremo NUMERIC(8,2) NOT NULL DEFAULT 1.00,
    cantidad INT NOT NULL,
    costo_mo NUMERIC(14,2) NOT NULL,
    precio_kit NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    costo_mat NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    total_partida NUMERIC(14,2) NOT NULL,
    CONSTRAINT chk_cantidad_positiva CHECK (cantidad > 0)
);

-- Bitácora de Auditoría del Plan de Obra
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL,
    actividad VARCHAR(100) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    id_usuario VARCHAR(50) NOT NULL,
    observacion TEXT
);

-- Índices de alto rendimiento
CREATE INDEX IF NOT EXISTS idx_planobra_tipo_estado ON fija.planobra (id_tipo_planta, id_estado_plan);
CREATE INDEX IF NOT EXISTS idx_ptr_itemplan ON fija.ptr_planta_interna (itemplan, estado_ptr);
CREATE INDEX IF NOT EXISTS idx_detalle_ptr_codigo ON fija.detalle_ptr_cotizacion (codigo_ptr);
CREATE INDEX IF NOT EXISTS idx_actividad_catalogo_activo ON fija.actividad_catalogo_pin (flg_activo);
CREATE INDEX IF NOT EXISTS idx_log_planobra_item ON fija.log_planobra (itemplan, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Operador EECC (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora (PostgreSQL)
    participant Kafka as Amazon MSK (Kafka)

    Note over EECC,Kafka: 1. Navegación a Pantalla de Cotización y Carga de Catálogo
    EECC->>UI: Clic en MO_PIN en /detalleIP?item=26-9913427334
    UI->>GW: GET /api/v1/fija/planta-interna/obras/26-9913427334/estaciones/PIN/catalogo-actividades?page=0&size=5
    GW->>GW: Validar JWT y Scope fija:cotizacion_pin:write
    GW->>Core: Reenvía petición autenticada
    Core->>DB: SELECT actividades WHERE flg_activo = TRUE LIMIT 5
    DB-->>Core: Retorna lista de actividades con baremo y costo kit
    Core-->>GW: HTTP 200 OK (Page de Actividades)
    GW-->>UI: HTTP 200 OK
    UI-->>EECC: Despliega catálogo superior y tabla inferior vacía

    Note over EECC,Kafka: 2. Formulación Reactiva en Cliente Angular
    EECC->>UI: Marca CHECK en actividad "ADECUACIONES FIBRA ÓPTICA..."
    UI->>UI: Incorpora partida en FormArray de tabla inferior
    EECC->>UI: Digita CANTIDAD = 2 en txtCantidadPartida
    UI->>UI: Computa reactivamente: COSTO MO (647.85), COSTO MAT (1715.22), TOTAL (2363.07)
    UI-->>EECC: Actualiza fila y totalizador "TOTAL: S/ 2,363.07"

    Note over EECC,Kafka: 3. Guardado, Transacción ACID y Emisión de Evento
    EECC->>UI: Clic en botón "Guardar" (btnGuardarPtr)
    UI->>GW: POST /api/v1/fija/planta-interna/obras/26-9913427334/estaciones/PIN/ptrs (Payload JSON)
    GW->>Core: Invoca endpoint de creación de PTR
    Core->>Core: Validar claims EECC, estado PRE-DISEÑO (1) o DISEÑO (2) con cotización rechazada y partidas > 0
    Core->>Core: Generar código correlativo unívoco "2026-00192837"
    Core->>DB: BEGIN TRANSACTION
    Core->>DB: INSERT INTO fija.ptr_planta_interna (2026-00192837, ...)
    Core->>DB: BATCH INSERT INTO fija.detalle_ptr_cotizacion (...)
    Core->>DB: UPDATE fija.planobra SET id_estado_plan = 2 WHERE itemplan = '26-9913427334' AND id_estado_plan = 1
    Core->>DB: INSERT INTO fija.log_planobra (COTIZACION_PTR_REGISTRADA)
    Core->>DB: COMMIT TRANSACTION
    Core->>Kafka: Emitir PtrCreadaEvent (itemplan, codigoPtr, total)
    Core-->>GW: HTTP 201 Created (Detalle PTR Consolidada)
    GW-->>UI: HTTP 201 Created
    UI->>UI: Redirige navegación a /detalleIP?item=26-9913427334
    UI-->>EECC: Muestra tarjeta PTR "2026-00192837" en etapa "No Aprobado" en MO_PIN
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Unitarias e Integración:** $\ge 85\%$ en Spring Boot 3 (`@WebMvcTest`, `@DataJpaTest`) y frontend Angular 18 (`Karma`, `Jasmine`).
* **Análisis de Vulnerabilidades:** 0 incidencias críticas o bloqueantes en SonarQube (Quality Gate A Passed). Dependencias analizadas con OWASP Dependency-Check.
* **SLA de Rendimiento:** Latencia $p95 < 400\text{ ms}$ en la persistencia transaccional `POST .../ptrs`. Respuesta de consulta de catálogo $< 250\text{ ms}$.
* **Validación de Parámetros:** Validación estricta con `@Valid`, comprobación de metrados `@Min(value = 1)` y verificación de formato de Itemplan `@Pattern(regexp = "^[0-9]{2}-[0-9]{10}$")`.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno API (`Gobierno API.md`):** Nombres de endpoints en sustantivo plural, notación kebab-case, respuestas de error formalizadas según estándar RFC 7807 (`ProblemDetail`).
* **Seguridad (`CoE Seguridad.md`):** Principio de menor privilegio, segregación estricta de funciones SoD (exclusividad de formulación a contratas titulares mediante validación de claim `custom:eecc_id`), tokens JWT firmados asimétricamente vía RS256 por AWS Cognito.
* **Observabilidad (`CoE Observabilidad.md`):** Logs estructurados en JSON con correlation ID (`X-Correlation-Id`), métricas de latencia y volumen de creación de PTRs expuestas en `/actuator/prometheus`.
* **DevSecOps (`Lineamiento DevSecOps.md`):** Pipeline automatizado de escaneo SAST/DAST y despliegue inmutable en contenedores Docker sobre AWS ECS Fargate.
