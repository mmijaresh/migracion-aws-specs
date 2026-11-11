---
id: HU-FIJ-247
title: "Especificación Técnica: Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-247 — Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos REST OpenAPI 3.0, modelo relacional PostgreSQL, integración con Amazon S3 mediante URLs prefirmadas, mensajería asíncrona Apache Kafka y diagramas de secuencia para el componente de edición y reconfiguración de partidas sobre Peticiones de Trabajo (PTR / PO) rechazadas de Planta Interna (`/bandejaRechazados/editar`), correspondiente a la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica transaccional legacy contenida en `controllers/cf_plantaInterna/C_bandeja_rechazadas.php::editarPtr`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, con frontend reactivo en **Angular 18+ (LTS)**, almacenamiento de evidencias técnicas en **Amazon S3** mediante carga directa prefirmada y eventos de dominio sobre **Amazon MSK (Apache Kafka)**. Implementa la persistencia atómica de la nueva composición de partidas, recálculo algorítmico verificado de Mano de Obra y Materiales, validación bloqueante de sustento probatorio y comentario justificativo (`RN-FIJ-016`), formalización de la Solicitud de Exceso en base de datos y emisión del evento para su tramitación downstream (`HU-FIJ-248`).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+, esquema `fija`).
* **Gestor de Identidad y Acceso:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Almacenamiento de Documentos:** Amazon S3 (Bucket: `s3://telecom-fija-evidencias-prod/sustentos/pin/`).
* **Broker de Mensajería:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Caché de Tarifarios:** Amazon ElastiCache for Redis (catálogo de actividades de PIN).
* **Observabilidad y Telemetría:** AWS CloudWatch, AWS X-Ray, OpenTelemetry Tracer, Actuator Metrics.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    rechazadas:
      permiso-db-id: 103
      id-tipo-planta: 2
      duracion-presigned-url-segundos: 900
      tamano-maximo-sustento-bytes: 26214400 # 25 MB
      mimes-permitidos:
        - "application/pdf"
        - "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        - "application/zip"
        - "image/png"
        - "image/jpeg"
  aws:
    s3:
      bucket-sustentos: "telecom-fija-evidencias-prod"
      prefijo-pin: "sustentos/pin/"
  kafka:
    topics:
      ptr-modificada-exceso: "telecom.fija.planta_interna.excesos.v1"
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
| `db.aurora.write` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 1000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica secundaria con failover automático. |
| `storage.s3` | `S3HealthIndicator` | `UP` | Falla al verificar conectividad con bucket `telecom-fija-evidencias-prod`. (Severidad: Alta). | Notificar a CloudWatch; degradar temporalmente a buffer temporal en EBS antes de reintentar. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión con endpoint JWKS de AWS Cognito. (Severidad: Alta). | Reintentar sincronización con backoff exponencial. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Broker MSK no confirma ACK en 3000 ms. (Severidad: Media). | Encolar mensaje en tabla outbox transaccional en Aurora para reprocesamiento asíncrono. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Conexión interrumpida con ElastiCache. (Severidad: Baja). | Degradar a consulta directa en tabla `fija.actividad_catalogo_pin` en Aurora. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El flujo técnico de modificación de una PTR rechazada involucra dos etapas coordinadas: la carga segura del sustento técnico y la transacción atómica de persistencia:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST .../sustento/presigned-url}} \text{Spring Boot} \xrightarrow{\text{Generar URL Prefirmada S3}} \text{Amazon S3}$$
$$\text{Cliente Angular 18} \xrightarrow{\text{PUT Directo de Archivo}} \text{Amazon S3 (Bucket de Sustentos)}$$
$$\text{Cliente Angular 18} \xrightarrow{\text{POST .../ptr/{ptr}/partidas}} \text{Spring Boot (Validar S3 Key + RBAC + Estado '01')}$$
$$\implies \text{CommandService} \xrightarrow{\text{Batch Update Partidas + Insert Solicitud Exceso + Outbox Log}} \text{Aurora Master}$$
$$\implies \text{Commit Transaccional} \xrightarrow{\text{Publicar Evento MSK}} \text{PtrModificadaExcesoEvent} \longrightarrow \text{HTTP 200 OK}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad OAuth2`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización RBAC`: code--> `403`:message->`MSG-FIJ-731: Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.`
* `Validación Sustento/Comentario`: code--> `400`:message->`MSG-FIJ-734: Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo.`
* `Validación Formulario`: code--> `400`:message->`MSG-FIJ-704: Debe completar todos los campos obligatorios del formulario`
* `Guardado Exitoso`: code--> `200`:message->`MSG-FIJ-735: Solicitud de exceso generada exitosamente con código [CÓDIGO_SOLICITUD].`
* `Orden No Encontrada`: code--> `404`:message->`La PTR especificada no existe o no se encuentra en estado rechazado.`
* `Conflicto Transaccional`: code--> `409`:message->`La PTR fue modificada concurrentemente o el Itemplan cambió de estado operativo.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/ptr/{ptr}/partidas` | `GET` | `fija:po_rechazadas:read` o `write` | Consulta de la composición actual de partidas de la PTR rechazada con precios base, baremos, cantidades y costos calculados. |
| `/api/v1/fija/planta-interna/ptr/{ptr}/catalogo-actividades` | `GET` | `fija:po_rechazadas:read` o `write` | Consulta paginada y filtrada del catálogo de 34 actividades de Planta Interna con baremos y kits de materiales. |
| `/api/v1/fija/planta-interna/ptr/{ptr}/sustento/presigned-url` | `POST` | `fija:po_rechazadas:write` | Generación de URL prefirmada de Amazon S3 con vigencia de 15 minutos para la carga directa del documento técnico probatorio. |
| `/api/v1/fija/planta-interna/ptr/{ptr}/partidas` | `POST` | `fija:po_rechazadas:write` | Actualización atómica de partidas, verificación de existencia del objeto en S3, recálculo de montos, inserción de solicitud de exceso y auditoría. |

### Parámetros para `POST /api/v1/fija/planta-interna/ptr/{ptr}/sustento/presigned-url`
* `ptr` (Path, String, Obligatorio): Código alfanumérico identificador de la orden (ej. `2019-25060013`).
* Request Body (JSON, Obligatorio): Objeto `SolicitarPresignedUrlRequestDto` con `nombreArchivo`, `mimeType` y `tamanoBytes`.

### Parámetros para `POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas`
* `ptr` (Path, String, Obligatorio): Código de la PTR en estado rechazado (`01`).
* Request Body (JSON, Obligatorio): Objeto `GuardarPartidasPtrRequestDto` con `partidas` (lista de `PartidaEdicionDto`), `s3KeySustento`, `nombreArchivoSustento` y `comentarioJustificacion`.

---

## 6. Esquema de Payloads JSON

### 6.1 Request Body: POST /api/v1/fija/planta-interna/ptr/{ptr}/sustento/presigned-url

```json
{
  "nombreArchivo": "sustento_replanteo_pin.pdf",
  "mimeType": "application/pdf",
  "tamanoBytes": 2048576
}
```

### 6.2 Response Body (200 OK): POST .../sustento/presigned-url

```json
{
  "uploadUrl": "https://telecom-fija-evidencias-prod.s3.amazonaws.com/sustentos/pin/2019-25060013/f89a1c2e-4b3d-4e9f-9a1b.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256...",
  "s3Key": "sustentos/pin/2019-25060013/f89a1c2e-4b3d-4e9f-9a1b.pdf",
  "expiracionSegundos": 900
}
```

### 6.3 Request Body: POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas

```json
{
  "s3KeySustento": "sustentos/pin/2019-25060013/f89a1c2e-4b3d-4e9f-9a1b.pdf",
  "nombreArchivoSustento": "sustento_replanteo_pin.pdf",
  "comentarioJustificacion": "Ampliación de MDF por requerimiento de capacidad en sala técnica",
  "partidas": [
    {
      "idActividad": 101,
      "descripcionActividad": "TECHNICAL SITE SURVEY RESIDENCIAL",
      "precioBase": 45.77,
      "baremo": 3.0,
      "precioKit": 0.00,
      "cantidad": 1
    },
    {
      "idActividad": 103,
      "descripcionActividad": "AMPLIACION MDF",
      "precioBase": 45.77,
      "baremo": 11.0,
      "precioKit": 2828.57,
      "cantidad": 4
    }
  ]
}
```

### 6.4 Response Body (200 OK): POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas

```json
{
  "codigoRespuesta": "MSG-FIJ-735",
  "mensaje": "Solicitud de exceso generada exitosamente con código EXC-PIN-2026-004128.",
  "codigoPtr": "2019-25060013",
  "codigoSolicitudExceso": "EXC-PIN-2026-004128",
  "resumenEconomico": {
    "montoMoPrevio": 129.57,
    "montoMatPrevio": 0.00,
    "totalPrevio": 129.57,
    "montoMoNuevo": 2143.45,
    "montoMatNuevo": 11314.28,
    "totalNuevo": 13457.73,
    "montoExceso": 13328.16
  },
  "fechaRegistro": "2026-11-09T22:20:00Z"
}
```

### 6.5 Response Body (400 Bad Request): Omisión de Sustento o Comentario

```json
{
  "codigoError": "MSG-FIJ-734",
  "mensaje": "Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo.",
  "timestamp": "2026-11-09T22:20:05Z",
  "detalles": [
    {
      "campo": "s3KeySustento",
      "error": "El archivo de sustento técnico no puede ser nulo ni vacío."
    },
    {
      "campo": "comentarioJustificacion",
      "error": "La justificación debe contener al menos 10 caracteres significativos."
    }
  ]
}
```

### 6.6 Response Body (403 Forbidden): Perfil No Autorizado

```json
{
  "codigoError": "MSG-FIJ-731",
  "mensaje": "Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.",
  "timestamp": "2026-11-09T22:20:10Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

* **Sincronización con Amazon S3:**
  1. El cliente Angular solicita la URL prefirmada al microservicio mediante `POST .../sustento/presigned-url`.
  2. Spring Boot valida permisos y tipo MIME y genera una URL firmada de S3 con vigencia de 15 minutos (`X-Amz-Expires=900`) y restricción de `content-length-range`.
  3. Angular sube el archivo directamente a S3 mediante una petición HTTP `PUT`.
  4. Al recibir `POST .../partidas`, el microservicio valida via S3 HeadObject que el archivo exista en S3, que su tamaño coincida y que no esté vacío.
* **Consistencia Transaccional ACID en PostgreSQL:**
  * La actualización de las partidas de la PTR, el recálculo de importes consolidados en `fija.ptr_planta_interna`, la inserción de metadatos en `fija.sustento_ptr_archivo`, la creación de la Solicitud de Exceso en `fija.solicitud_exceso` y el registro de bitácora en `fija.log_planobra` se ejecutan dentro de una única transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)`.
* **Outbox Pattern y Emisión hacia Apache Kafka:**
  * Dentro de la misma transacción relacional, se persiste un registro de evento en la tabla `fija.outbox_events`. Un componente scheduler (`OutboxPublisher`) lee los eventos pendientes y los despacha al tópico `telecom.fija.planta_interna.excesos.v1` de Amazon MSK garantizando entrega *at-least-once*.

---

## 8. Modelo de Datos Relacional PostgreSQL Aurora

```sql
-- Esquema dedicado para dominio Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla 1: Cabecera de la Petición de Trabajo de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(30) PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL,
    id_subproyecto INTEGER NOT NULL,
    id_empresa_colab INTEGER NOT NULL,
    id_zonal INTEGER NOT NULL,
    id_area VARCHAR(10) NOT NULL DEFAULT 'MO_PIN',
    estado_ptr VARCHAR(5) NOT NULL DEFAULT '01', -- '01' = Rechazada
    valor_material NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    fecha_prevista DATE,
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_ptr_pin_itemplan ON fija.ptr_planta_interna(itemplan);
CREATE INDEX IF NOT EXISTS idx_ptr_pin_estado ON fija.ptr_planta_interna(estado_ptr);

-- Tabla 2: Detalle granular de partidas asociadas a la PTR
CREATE TABLE IF NOT EXISTS fija.detalle_ptr_cotizacion (
    id_detalle BIGSERIAL PRIMARY KEY,
    codigo_ptr VARCHAR(30) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr) ON DELETE CASCADE,
    id_actividad INTEGER NOT NULL,
    descripcion_actividad VARCHAR(255) NOT NULL,
    precio_unitario NUMERIC(12, 4) NOT NULL,
    baremo NUMERIC(8, 2) NOT NULL,
    cantidad NUMERIC(10, 2) NOT NULL CHECK (cantidad > 0),
    costo_mo NUMERIC(14, 2) NOT NULL,
    precio_kit NUMERIC(12, 4) NOT NULL DEFAULT 0.00,
    costo_mat NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    total_partida NUMERIC(14, 2) NOT NULL,
    estado_registro VARCHAR(10) NOT NULL DEFAULT 'ACTIVO', -- 'ACTIVO', 'ELIMINADO'
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_detalle_ptr_cod ON fija.detalle_ptr_cotizacion(codigo_ptr);

-- Tabla 3: Registro formal de Solicitud de Exceso derivada
CREATE TABLE IF NOT EXISTS fija.solicitud_exceso (
    id_solicitud BIGSERIAL PRIMARY KEY,
    codigo_solicitud VARCHAR(30) NOT NULL UNIQUE,
    codigo_ptr VARCHAR(30) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr),
    itemplan VARCHAR(20) NOT NULL,
    monto_previo NUMERIC(14, 2) NOT NULL,
    monto_nuevo NUMERIC(14, 2) NOT NULL,
    monto_exceso NUMERIC(14, 2) NOT NULL,
    estado_solicitud VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE_APROBACION',
    usuario_solicitante VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_solexceso_ptr ON fija.solicitud_exceso(codigo_ptr);

-- Tabla 4: Metadatos del archivo de sustento técnico en Amazon S3
CREATE TABLE IF NOT EXISTS fija.sustento_ptr_archivo (
    id_sustento BIGSERIAL PRIMARY KEY,
    codigo_ptr VARCHAR(30) NOT NULL REFERENCES fija.ptr_planta_interna(codigo_ptr),
    id_solicitud BIGINT REFERENCES fija.solicitud_exceso(id_solicitud),
    s3_key VARCHAR(500) NOT NULL,
    s3_bucket VARCHAR(100) NOT NULL,
    nombre_archivo VARCHAR(255) NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    tamano_bytes BIGINT NOT NULL,
    usuario_subida VARCHAR(50) NOT NULL,
    fecha_subida TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabla 5: Bitácora inmutable de trazabilidad (log_planobra)
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL,
    codigo_ptr VARCHAR(30),
    accion VARCHAR(50) NOT NULL, -- 'EDICION_PTR_RECHAZADA_EXCESO'
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    comentario TEXT NOT NULL,
    payload_snapshot JSONB
);

CREATE INDEX IF NOT EXISTS idx_log_planobra_ptr ON fija.log_planobra(codigo_ptr);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Redes (TDP)
    participant UI as Consola Angular 18 (/bandejaRechazados/editar)
    participant GW as Spring Cloud Gateway / Security
    participant Core as Microservicio Planta Interna (Spring Boot 3)
    participant S3 as Amazon S3 (Bucket Sustentos)
    participant DB as Amazon Aurora PostgreSQL (Esquema fija)
    participant MSK as Amazon MSK (Apache Kafka)

    Gestor->>UI: Ingresa a pantalla "EDITAR PTR: 2019-25060013"
    UI->>GW: GET /api/v1/fija/planta-interna/ptr/2019-25060013/partidas
    GW->>Core: Reenvía petición con token JWT verificado
    Core->>DB: Consultar partidas existentes (estado_registro = 'ACTIVO')
    DB-->>Core: Retorna registros (TECHNICAL SITE SURVEY, Total = 129.57)
    Core-->>UI: 200 OK con desglose de partidas
    UI-->>Gestor: Despliega tabla inferior y catálogo superior

    Gestor->>UI: Busca "AMPLIACION MDF", marca CHECK e ingresa CANTIDAD = 4
    UI->>UI: Recálculo reactivo (MO = 2013.88, MAT = 11314.28, TOTAL = 13457.73)
    Gestor->>UI: Pulsa botón "Guardar"
    UI-->>Gestor: Abre diálogo modal "SOLICITUD EXCESO"

    Gestor->>UI: Selecciona archivo "sustento_replanteo_pin.pdf"
    UI->>GW: POST /api/v1/fija/planta-interna/ptr/2019-25060013/sustento/presigned-url
    GW->>Core: Valida scope fija:po_rechazadas:write y tipo MIME
    Core-->>UI: 200 OK con uploadUrl y s3Key
    UI->>S3: PUT directo de archivo binario a URL prefirmada
    S3-->>UI: 200 OK (Carga exitosa en S3)

    Gestor->>UI: Ingresa comentario justificativo y pulsa "Si, generar Solicitud!"
    UI->>GW: POST /api/v1/fija/planta-interna/ptr/2019-25060013/partidas (Payload con s3Key)
    GW->>Core: Delegación de comando transaccional
    Core->>S3: HeadObject (Verificar que s3Key exista y no esté vacío)
    S3-->>Core: 200 OK (Objeto válido)

    Core->>DB: Iniciar Transacción @Transactional
    Core->>DB: Marcar partidas previas como inactivas / actualizar cantidades
    Core->>DB: Insertar nuevas partidas en detalle_ptr_cotizacion
    Core->>DB: Actualizar cabecera en ptr_planta_interna (nuevos MO, MAT y TOTAL)
    Core->>DB: Insertar registro en solicitud_exceso (código EXC-PIN-2026-004128)
    Core->>DB: Insertar metadatos de archivo en sustento_ptr_archivo
    Core->>DB: Insertar auditoría inmutable en log_planobra
    DB-->>Core: Confirmación de COMMIT transaccional

    Core->>MSK: Publicar evento PtrModificadaExcesoEvent en tópico telecom.fija.planta_interna.excesos.v1
    MSK-->>Core: ACK de recepción
    Core-->>UI: 200 OK con código de solicitud MSG-FIJ-735
    UI-->>Gestor: Despliega notificación de éxito y redirige a /bandejaRechazados
```

---

## 10. Consideraciones de Seguridad, Gobernanza CoE y Resiliencia

* **Gobierno de API (Lineamiento CoE):** Todos los contratos se rigen por la especificación OpenAPI 3.0 con identificadores en formato *camelCase*, respuestas de error estandarizadas conforme a RFC 7807 (`ProblemDetail`) y versionamiento explícito en ruta (`/api/v1/`).
* **Seguridad y DevSecOps (CoE Seguridad):**
  * Acceso restringido estrictamente mediante `@PreAuthorize("hasAuthority('fija:po_rechazadas:write')")`.
  * La subida de evidencias hacia S3 no transita por la memoria del backend, eliminando riesgos de denegación de servicio por agotamiento de heap (`OutOfMemoryError`).
  * Validación estricta de extensiones y *magic bytes* en cabecera S3 para prevenir la inserción de ejecutables maliciosos.
* **Observabilidad y Auditoría (CoE Observabilidad):**
  * Registro de trazas distribuidas con correlación de cabeceras `X-Correlation-Id` entre el cliente Angular, Spring Cloud Gateway y el microservicio core.
  * Inserción obligatoria de auditoría inmutable en `fija.log_planobra` con snapshot JSON de las partidas previas vs modificadas.
* **Optimización de Costos y Recursos (CoE FinOps):**
  * Políticas de ciclo de vida en S3 (S3 Lifecycle) para transicionar archivos de sustento a almacenamiento *Glacier Instant Retrieval* transcurridos 90 días desde el cierre del Itemplan.
  * Aurora Serverless v2 configurado con escala mínima de 0.5 ACU durante horarios nocturnos para minimizar consumo ocioso.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:** Contratos OpenAPI 3.0 definidos, modelo relacional DDL PostgreSQL estructurado en esquema `fija`, configuración de S3 Presigned URLs validada y esquema de evento Kafka documentado.
* **DoD Técnico:** Cobertura de pruebas unitarias $\ge 85\%$ (JUnit 5, Mockito), pruebas de integración con Testcontainers (PostgreSQL y LocalStack S3), escaneo SonarQube sin code smells ni vulnerabilidades críticas y diagrama de secuencia Mermaid verificado con sintaxis Poka-Yoke.
