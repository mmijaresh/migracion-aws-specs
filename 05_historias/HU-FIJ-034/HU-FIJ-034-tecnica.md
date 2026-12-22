---
id: "HU-FIJ-034"
title: "Especificación Técnica: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-033"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-034 — Especificación Técnica: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getFormCotizacionIndividual` (Permiso DB `182`, Padre `230`, controlador `cf_cotizacion/C_bandeja_cotizacion_individual::getFormCotizacionIndividual`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-034.md](HU-FIJ-034.md) | [HU-FIJ-034-funcional.md](HU-FIJ-034-funcional.md)

---

## 1. Alcance General Técnico

Implementar la API transaccional y el flujo seguro de carga documental para el **Formulario de Cotización Individual de Sisegos** (`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`), cumpliendo estrictamente:

1. **Seguridad OAuth2 + ABAC + SoD (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-017`):** Acceso restringido exclusivamente a `SCOPE_fija:cotizacion_sisego:write` con `custom:segmento == "FIJA"`, `custom:tipo_actor == "EECC"` y verificación en servidor de que `cotizacion.id_empresa_colab == jwt.getClaim("custom:eecc_id")` (prevención OWASP API1 BOLA/IDOR y API5 BFLA).
2. **Recálculo Autoritativo en Servidor y Anti-Mass Assignment (`RN-FIJ-019`):** El backend nunca confía en valores calculados o bloqueados remitidos por el cliente. Siempre impone:
   * `requiereSeia` y `requiereAprobMmlMtc`: ignorados del request (bloqueados en servidor).
   * `costoExpedienteEiaCiraPmea`: forzado a `BigDecimal.ZERO` (`0.00`).
   * `requiereAprobIncPma == true`: `duracionDias = 105` y `costoAdicionalesZonaRural = 25000.00`.
   * `requiereAprobIncPma == false`: `duracionDias` validado `<= 210` (default `210`) y `costoAdicionalesZonaRural = 0.00`.
   * `costoTotal = costoObraCivil + costoMateriales + costoManoObra + costoAdicionalesZonaRural` (escala `2`, `RoundingMode.HALF_UP`).
3. **Gestión Segura de 3 Adjuntos Obligatorios de hasta `40 MB` (`RN-FIJ-015` + Lineamiento CoE Multimedia):**
   * Exige los 3 documentos (`PERFIL`, `SISEGO_COTIZADO`, `RUTAS_KMZ`), cada uno `<= 41,943,040` bytes (`40 MB`).
   * **Alineación CoE Gobierno de API (21 — Gestión de archivos multimedia):** Dado que el lineamiento CoE fija un límite general de `25 MB` para APIs REST comunes (y `2 MB` para altamente transaccionales), mientras el negocio exige hasta `40 MB` por archivo (hasta `120 MB` combinados), la arquitectura soporta **subida directa a Amazon S3 mediante Presigned PUT URLs** (con firma `Content-Length <= 40 MB`, `SHA-256`, `SSE-S3` y UUID aleatorio) como mecanismo óptimo en producción, complementado por el endpoint transaccional `POST /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/enviar` con soporte `multipart/form-data` o referencias S3 verificadas vía `HeadObject`.
   * Validación de *magic bytes* / tipo MIME real (bloqueo estricto de ejecutables `.exe`, `.bat`, `.vbs`, `.cab`, `.scr`, `.ps1`, `.js`, `.sh`) y escaneo antimalware asíncrono (Amazon GuardDuty Malware Protection for S3).
4. **Transición ACID con Bloqueo Optimista y Outbox (`RN-FIJ-001`, `RN-FIJ-002`):** Verifica `estado == 'PDT COTIZACIÓN'` con `SELECT ... FOR UPDATE` / `@Version` (evitando doble envío concurrente), actualiza `fija.cotizacion_sisego` a `PDT CONFIRMACIÓN` (manteniendo `band_confirmacion`, `fecha_envio_cotizacion` y `usuario_envio_cotizacion` en `NULL`), registra detalle + adjuntos y escribe el evento en `fija.cotizacion_sisego_outbox` para publicación en Amazon MSK (`fija.cotizacion.sisego-enviada.v1`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Spring Boot 3.3+, Java 21 Virtual Threads, HPA por CPU/latencia). |
| **API Gateway** | Amazon API Gateway + AWS WAF | TLS 1.3 mandatorio, validación JWT OAuth2, Security Headers CoE (`HSTS`, `CSP`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`), rate limiting. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Writer Endpoint) | Transacciones ACID `@Transactional` con bloqueo optimista (`version`) y aislamiento `READ COMMITTED`. |
| **Object Storage** | Amazon S3 (`telecom-fija-cotizaciones-<env>-us-east-1`) | Block Public Access activado, cifrado en reposo `SSE-S3` / `SSE-KMS`, claves con prefijo UUID (`cotizaciones/sisego/<anio>/<mes>/<codigoCl>/<tipo>_<uuid>.<ext>`), escaneo GuardDuty S3. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Tópico `fija.cotizacion.sisego-enviada.v1` (CloudEvents v1.0) vía Transactional Outbox; DLT `fija.cotizacion.sisego-enviada.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + CloudWatch / New Relic / Grafana | Trazas distribuidas (`X-Correlation-Id`, `traceId`), métricas Micrometer (`fija.cotizacion_individual.envio.duracion`, `fija.cotizacion_individual.adjuntos.bytes`, `fija.cotizacion_individual.envio.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado de JVM / hilos virtuales Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/contenedor en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Writer | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer DB. |
| **Storage S3** | `GET /actuator/health/s3` | Conectividad y permisos IAM al bucket S3 de cotizaciones | `503 Service Unavailable` | Bloquea envíos con degradación controlada y alerta a CoE Cloud/NOC. |
| **Kafka Outbox** | `GET /actuator/health/kafka` | Broker Amazon MSK para relay del Transactional Outbox | `200 OK` (DEGRADED interno) | El envío sigue persistiendo en Aurora Outbox y se reintenta al recuperar MSK. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OIDC / IdP corporativo | `503 Service Unavailable` | Uso de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Todas las respuestas de error cumplen RFC 7807 (`application/problem+json`) y trazan internamente `{Servicio}: code--> {code}:message->{message}` (sin exponer rutas físicas de servidor ni stack traces, conforme a CoE Seguridad):

1. **Autenticación y Autorización ABAC:**
   * `AuthFilter: code--> MSG-FIJ-761:message->Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión.` (`HTTP 401`)
   * `SecurityGuard: code--> MSG-FIJ-762:message->Acceso denegado: No cuenta con permisos para registrar o enviar esta cotización individual.` (`HTTP 403`)
2. **Validación de Formulario y Adjuntos:**
   * Campos faltantes, `esEbc == true` sin `estacionBaseId`, `tipoDiseno` fuera de las 13 opciones oficiales o ausencia de alguno de los 3 archivos: `CotizacionIndividualCommandService: code--> MSG-FIJ-764:message->Debe completar los campos obligatorios y adjuntar los archivos PERFIL, SISEGO COTIZADO y RUTAS (KMZ).` (`HTTP 400 Bad Request`).
   * Archivo mayor a `41,943,040` bytes (`40 MB`) o extensión/MIME prohibido: `AdjuntoValidationService: code--> MSG-FIJ-768:message->El archivo seleccionado supera el tamaño máximo permitido de 40 MB por archivo.` (`HTTP 413 Payload Too Large` o `HTTP 400`).
3. **Conflicto de Estado / Concurrencia:**
   * Expediente cuyo estado ya no es `PDT COTIZACIÓN` o conflicto de versión optimista: `CotizacionIndividualCommandService: code--> ERR-FIJ-409:message->La cotización ya no se encuentra en estado PDT COTIZACIÓN o fue enviada previamente.` (`HTTP 409 Conflict`).
4. **Envío Exitoso:**
   * `CotizacionIndividualCommandService: code--> MSG-FIJ-770:message->Cotización enviada exitosamente a la Bandeja de Confirmación.` (`HTTP 200 OK`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Content-Type / Parámetros | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/individual/{codigoCl}` | `fija:cotizacion_sisego:write` | Path `codigoCl` (ej. `CL-480672`) | `200 OK` (`FormularioCotizacionIndividualResponse`: cabecera, catálogos, reglas, tabla de 17 columnas) |
| `POST` | `/api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/adjuntos/presigned-url` | `fija:cotizacion_sisego:write` | `application/json` (`tipoAdjunto`: `PERFIL`\|`SISEGO_COTIZADO`\|`RUTAS_KMZ`, `fileName`, `contentType`, `sizeBytes`, `sha256`) | `200 OK` (`PresignedUploadResponse`: `uploadUrl`, `s3Key`, `expiresInSeconds`) |
| `POST` | `/api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/enviar` | `fija:cotizacion_sisego:write` | `multipart/form-data` (`payload` JSON + `perfil`, `sisegoCotizado`, `rutasKmz` `<= 40 MB` c/u) o `application/json` (con `adjuntosS3Keys` prefirmadas) | `200 OK` (`EnviarCotizacionIndividualResponse` con `estado = "PDT CONFIRMACIÓN"` y `messageCode = "MSG-FIJ-770"`) |

---

## 6. Payloads JSON de Contrato (200, 400, 403, 409, 413, 500)

### 6.1 Request `POST /api/v1/fija/cotizaciones-sisego/individual/CL-480672/enviar` (Parte `payload` JSON)

```json
{
  "version": 1,
  "tipoRedId": 2,
  "nodoPrincipalCodigo": "MOU1",
  "nodoRespaldoCodigo": "SUR2",
  "esEbc": false,
  "estacionBaseId": null,
  "facilidadesRed": "Ducto disponible en Av. El Polo con reserva de 24 hilos FO",
  "cantidadCto": 2,
  "metrosTendidoAereo": 0.00,
  "metrosTendidoSubterraneo": 450.50,
  "metrosNuevaCanalizacion": 35.00,
  "cantCamarasNuevas": 1,
  "cantPostesNuevos": 0,
  "cantPostesApoyo": 0,
  "cantAperturaCamara": 3,
  "requiereAprobIncPma": true,
  "duracionDias": 105,
  "tipoDiseno": "UM_EDIFICIO",
  "costoObraCivil": 12500.00,
  "costoMateriales": 4800.00,
  "costoManoObra": 5063.00,
  "costoExpedienteEiaCiraPmea": 0.00,
  "comentario": "Propuesta validada en visita técnica de campo con acceso canalizado 100%."
}
```

### 6.2 Respuesta `200 OK` — Cotización Enviada a `PDT CONFIRMACIÓN`

```json
{
  "codigoCl": "CL-480672",
  "codigoSisego": "2025-05-359071",
  "estado": "PDT CONFIRMACIÓN",
  "bandConfirmacion": null,
  "fechaEnvioCotizacion": null,
  "usuarioEnvioCotizacion": null,
  "calculosAplicados": {
    "requiereAprobIncPma": true,
    "duracionDias": 105,
    "costoObraCivil": 12500.00,
    "costoMateriales": 4800.00,
    "costoManoObra": 5063.00,
    "costoExpedienteEiaCiraPmea": 0.00,
    "costoAdicionalesZonaRural": 25000.00,
    "costoTotal": 47363.00
  },
  "adjuntos": [
    { "tipo": "PERFIL", "nombreOriginal": "perfil_cl_480672.pdf", "tamanoBytes": 4215800 },
    { "tipo": "SISEGO_COTIZADO", "nombreOriginal": "sisego_cotizado_480672.xlsx", "tamanoBytes": 1850240 },
    { "tipo": "RUTAS_KMZ", "nombreOriginal": "ruta_fo_480672.kmz", "tamanoBytes": 920410 }
  ],
  "messageCode": "MSG-FIJ-770",
  "message": "Cotización enviada exitosamente a la Bandeja de Confirmación.",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.3 Respuesta `400 Bad Request` — Campos Obligatorios o Adjuntos Faltantes (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/validation-error",
  "title": "Datos o adjuntos obligatorios incompletos",
  "status": 400,
  "detail": "Debe completar los campos obligatorios y adjuntar los archivos PERFIL, SISEGO COTIZADO y RUTAS (KMZ).",
  "instance": "/api/v1/fija/cotizaciones-sisego/individual/CL-480672/enviar",
  "code": "MSG-FIJ-764",
  "invalidFields": ["rutasKmz", "tipoDiseno"],
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Violación RBAC / ABAC (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: No cuenta con permisos para registrar o enviar esta cotización individual.",
  "code": "MSG-FIJ-762",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.5 Respuesta `409 Conflict` — Estado Inválido o Envío Concurrente (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/state-conflict",
  "title": "Conflicto de Estado Operativo",
  "status": 409,
  "detail": "El código CL-480672 se encuentra en estado PDT CONFIRMACIÓN y no admite registro ni reenvío.",
  "code": "ERR-FIJ-409",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.6 Respuesta `413 Payload Too Large` — Archivo Excede `40 MB` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/file-too-large",
  "title": "Tamaño de archivo excedido",
  "status": 413,
  "detail": "El archivo seleccionado supera el tamaño máximo permitido de 40 MB por archivo.",
  "code": "MSG-FIJ-768",
  "maxBytesPerFile": 41943040,
  "timestamp": "2026-12-21T16:30:00Z"
}
```

### 6.7 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible registrar el envío de la cotización en este momento.",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:30:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Angular 18 / Backend → Amazon S3** | Escritura cifrada | S3 Presigned PUT URL (o `PutObject` streaming) | Almacena `PERFIL`, `SISEGO_COTIZADO` y `RUTAS_KMZ` (`<= 40 MB` c/u) con prefijo UUID y cifrado `SSE-S3`; si falla el commit DB, se ejecuta compensación (`DeleteObject`) o limpieza por Lifecycle Rule en objetos huérfanos. |
| **ms-fija-cotizacion → Aurora PostgreSQL Writer** | Escritura ACID | `@Transactional` + `@Version` | Actualiza `fija.cotizacion_sisego` (`costo_mat`, `costo_mo`, `estado = 'PDT CONFIRMACIÓN'`, `band_confirmacion = NULL`, `fecha_envio_cotizacion = NULL`, `usuario_envio_cotizacion = NULL`), inserta/actualiza `cotizacion_sisego_detalle`, inserta 3 filas en `cotizacion_sisego_adjunto` e inserta evento en `cotizacion_sisego_outbox`. |
| **Aurora Outbox → Amazon MSK** | Publicación asíncrona | Outbox Relay (CloudEvents v1.0) | Publica `fija.cotizacion.sisego-enviada.v1` (key = `codigo_cl`) consumido por `HU-FIJ-033` (actualización de bandeja) y *Bandeja Validación Cotización Sisegos* (`HU-FIJ-037`). Errores persistentes derivan a `fija.cotizacion.sisego-enviada.v1.dlt`. |
| **Web Smart (No directo)** | Segregado (`RN-FIJ-002`) | Ninguno desde `HU-FIJ-034` | Prohibida la invocación directa a Web Smart desde el envío EECC; la transmisión ocurre únicamente tras la confirmación TDP en `HU-FIJ-298`. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_ficha_tecnica (
    id_cotizacion          BIGINT PRIMARY KEY REFERENCES fija.cotizacion_sisego(id_cotizacion),
    codigo_sisego          VARCHAR(40) NOT NULL,
    id_externo_sisego      VARCHAR(40) NOT NULL,
    cliente                VARCHAR(200) NOT NULL,
    descripcion            TEXT NULL,
    acceso_cliente         VARCHAR(100) NULL,
    tendido_externo        VARCHAR(100) NULL,
    tipo_cliente           VARCHAR(100) NULL,
    nro_pisos              INTEGER NULL,
    departamento           VARCHAR(80) NULL,
    provincia              VARCHAR(80) NULL,
    distrito               VARCHAR(100) NULL,
    direccion              VARCHAR(300) NULL,
    piso                   VARCHAR(30) NULL,
    interior               VARCHAR(50) NULL,
    latitud                NUMERIC(15,12) NULL,
    longitud               NUMERIC(15,12) NULL,
    nombre_estudio         VARCHAR(150) NULL
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_detalle (
    id_detalle                   BIGSERIAL PRIMARY KEY,
    id_cotizacion                BIGINT NOT NULL UNIQUE REFERENCES fija.cotizacion_sisego(id_cotizacion),
    tipo_red_id                  INTEGER NOT NULL,
    nodo_principal_codigo        VARCHAR(20) NOT NULL,
    nodo_respaldo_codigo         VARCHAR(20) NULL,
    flg_ebc                      BOOLEAN NOT NULL DEFAULT FALSE,
    estacion_base_id             INTEGER NULL,
    facilidades_red              VARCHAR(500) NULL,
    cantidad_cto                 INTEGER NOT NULL CHECK (cantidad_cto >= 0),
    metros_tendido_aereo         NUMERIC(12,2) NOT NULL CHECK (metros_tendido_aereo >= 0),
    metros_tendido_subterraneo   NUMERIC(12,2) NOT NULL CHECK (metros_tendido_subterraneo >= 0),
    metros_nueva_canalizacion    NUMERIC(12,2) NOT NULL CHECK (metros_nueva_canalizacion >= 0),
    cant_camaras_nuevas          INTEGER NOT NULL CHECK (cant_camaras_nuevas >= 0),
    cant_postes_nuevos           INTEGER NOT NULL CHECK (cant_postes_nuevos >= 0),
    cant_postes_apoyo            INTEGER NOT NULL CHECK (cant_postes_apoyo >= 0),
    cant_apertura_camara         INTEGER NOT NULL CHECK (cant_apertura_camara >= 0),
    requiere_seia                VARCHAR(10) NULL,
    requiere_aprob_mml_mtc       VARCHAR(30) NULL,
    flg_requiere_aprob_inc_pma   BOOLEAN NOT NULL,
    duracion_dias                INTEGER NOT NULL CHECK (duracion_dias > 0 AND duracion_dias <= 210),
    tipo_diseno                  VARCHAR(40) NOT NULL CHECK (tipo_diseno IN (
        'AP', 'CREACION_AP', 'TRASLADO', 'FIBRA_OSCURA', 'CLUSTER',
        'CLUSTER_DE_EDIFICIO', 'HABILITACION', 'ESTUDIO_DE_CAMPO',
        'UM', 'UM_EDIFICIO', 'OBRA_CIVIL', 'MEDIA_POTENCIA', 'ESTUDIO_KTB'
    )),
    costo_obra_civil             NUMERIC(14,2) NOT NULL CHECK (costo_obra_civil >= 0),
    costo_materiales             NUMERIC(14,2) NOT NULL CHECK (costo_materiales >= 0),
    costo_mano_obra              NUMERIC(14,2) NOT NULL CHECK (costo_mano_obra >= 0),
    costo_expediente_eia_cira    NUMERIC(14,2) NOT NULL DEFAULT 0 CHECK (costo_expediente_eia_cira = 0),
    costo_adicionales_zona_rural NUMERIC(14,2) NOT NULL CHECK (costo_adicionales_zona_rural IN (0, 25000)),
    costo_total                  NUMERIC(14,2) NOT NULL CHECK (costo_total >= 0),
    comentario                   TEXT NULL,
    usuario_registro             VARCHAR(100) NOT NULL,
    fecha_registro               TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    version                      INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_adjunto (
    id_adjunto         BIGSERIAL PRIMARY KEY,
    id_cotizacion      BIGINT NOT NULL REFERENCES fija.cotizacion_sisego(id_cotizacion),
    tipo_adjunto       VARCHAR(30) NOT NULL CHECK (tipo_adjunto IN ('PERFIL', 'SISEGO_COTIZADO', 'RUTAS_KMZ')),
    nombre_original    VARCHAR(255) NOT NULL,
    s3_bucket          VARCHAR(120) NOT NULL,
    s3_key             VARCHAR(500) NOT NULL UNIQUE,
    content_type       VARCHAR(120) NOT NULL,
    tamano_bytes       BIGINT NOT NULL CHECK (tamano_bytes > 0 AND tamano_bytes <= 41943040),
    sha256_checksum    VARCHAR(64) NOT NULL,
    estado_escaneo     VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    usuario_carga      VARCHAR(100) NOT NULL,
    fecha_carga        TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    UNIQUE (id_cotizacion, tipo_adjunto)
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_outbox (
    id_evento          UUID PRIMARY KEY,
    aggregate_id       VARCHAR(30) NOT NULL,
    event_type         VARCHAR(100) NOT NULL,
    payload            JSONB NOT NULL,
    publicado          BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_creacion     TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_adjunto_cot
    ON fija.cotizacion_sisego_adjunto (id_cotizacion);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_outbox_pend
    ON fija.cotizacion_sisego_outbox (publicado, fecha_creacion)
    WHERE publicado = FALSE;
```

### 8.2 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_SISEGO ||--|| COTIZACION_SISEGO_FICHA_TECNICA : "posee ficha inmutable (17 cols)"
    COTIZACION_SISEGO ||--o| COTIZACION_SISEGO_DETALLE : "registra propuesta (24 campos)"
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_ADJUNTO : "adjunta 3 sustentos S3"
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_OUTBOX : "emite evento Kafka"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        int id_empresa_colab FK
        numeric costo_mat
        numeric costo_mo
        varchar estado
        varchar band_confirmacion
        timestamp fecha_envio_cotizacion
        varchar usuario_envio_cotizacion
    }

    COTIZACION_SISEGO_FICHA_TECNICA {
        bigint id_cotizacion PK
        varchar codigo_sisego
        varchar id_externo_sisego
        varchar cliente
        text descripcion
        varchar acceso_cliente
        varchar tendido_externo
        varchar tipo_cliente
        int nro_pisos
        varchar departamento
        varchar provincia
        varchar distrito
        varchar direccion
        varchar piso
        varchar interior
        numeric latitud
        numeric longitud
        varchar nombre_estudio
    }

    COTIZACION_SISEGO_DETALLE {
        bigint id_detalle PK
        bigint id_cotizacion UK
        int tipo_red_id
        varchar nodo_principal_codigo
        varchar nodo_respaldo_codigo
        boolean flg_ebc
        int estacion_base_id
        boolean flg_requiere_aprob_inc_pma
        int duracion_dias
        varchar tipo_diseno
        numeric costo_obra_civil
        numeric costo_materiales
        numeric costo_mano_obra
        numeric costo_expediente_eia_cira
        numeric costo_adicionales_zona_rural
        numeric costo_total
        text comentario
        int version
    }

    COTIZACION_SISEGO_ADJUNTO {
        bigint id_adjunto PK
        bigint id_cotizacion FK
        varchar tipo_adjunto
        varchar nombre_original
        varchar s3_key UK
        bigint tamano_bytes
        varchar sha256_checksum
        varchar estado_escaneo
    }

    COTIZACION_SISEGO_OUTBOX {
        uuid id_evento PK
        varchar aggregate_id
        varchar event_type
        jsonb payload
        boolean publicado
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Angular 18 SPA (/getFormCotizacionIndividual)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant S3 as Amazon S3 (SSE-S3 + GuardDuty)
    participant DB as Aurora PostgreSQL (Writer)
    participant MSK as Amazon MSK (Kafka)

    EECC->>UI: Acciona edición sobre CL-480672 (PDT COTIZACIÓN)
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/individual/CL-480672 (JWT)
    GW->>MS: Valida JWT, SCOPE_write y claims ABAC
    MS->>DB: Consulta cotizacion_sisego + ficha_tecnica (17 cols) + catálogos
    alt EECC distinta o sin scope write
        MS-->>UI: 403 Forbidden (MSG-FIJ-762)
    else Estado != PDT COTIZACIÓN
        MS-->>UI: 409 Conflict (ERR-FIJ-409)
    else Autorizado y PDT COTIZACIÓN
        MS-->>UI: 200 OK (Cabecera, catálogos, tabla 17 cols)
        EECC->>UI: Completa 24 campos (INC(PMA), TIPO DISEÑO, costos) y selecciona 3 archivos <= 40 MB
        UI->>UI: Recalcula reactivamente duración, zona rural y COSTO TOTAL S./
        EECC->>UI: Pulsa ENVIAR COTIZACION y confirma "Sí, guardar los datos" (MSG-FIJ-769)
        opt Subida directa S3 Presigned (Recomendación CoE para > 25 MB)
            UI->>GW: POST /individual/CL-480672/adjuntos/presigned-url (x3)
            GW->>MS: Genera URLs prefirmadas (<= 40 MB, UUID, SSE-S3)
            MS-->>UI: Presigned PUT URLs
            UI->>S3: PUT directo de PERFIL, SISEGO COTIZADO y RUTAS (KMZ)
            S3-->>UI: 200 OK (ETag / SHA-256)
        end
        UI->>GW: POST /api/v1/fija/cotizaciones-sisego/individual/CL-480672/enviar
        GW->>MS: Forward con claims ABAC y payload
        MS->>MS: Valida 3 adjuntos (<= 40 MB, MIME/magic bytes) y recalcula INC(PMA), zona rural y COSTO TOTAL S./
        MS->>S3: Verifica/persiste 3 objetos con SSE-S3
        MS->>DB: TX ACID: UPDATE cotizacion_sisego (PDT CONFIRMACIÓN) + INSERT detalle + 3 adjuntos + outbox
        DB-->>MS: Commit OK
        MS-->>UI: 200 OK (MSG-FIJ-770)
        UI-->>EECC: Muestra diálogo de éxito -> Clic OK -> Redirige a HU-FIJ-033
        MS->>MSK: Outbox Relay publica fija.cotizacion.sisego-enviada.v1 (CloudEvents v1.0)
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Servicio de Recálculo Autoritativo y Envío Transaccional (Java 21)

```java
@Service
@RequiredArgsConstructor
public class CotizacionIndividualCommandService {

    private static final BigDecimal RECARGO_ZONA_RURAL = new BigDecimal("25000.00");
    private static final long MAX_FILE_BYTES = 40L * 1024L * 1024L;

    private final CotizacionSisegoRepository cotizacionRepository;
    private final CotizacionDetalleRepository detalleRepository;
    private final CotizacionAdjuntoRepository adjuntoRepository;
    private final OutboxEventRepository outboxRepository;
    private final S3AdjuntoStorageService s3StorageService;

    @Transactional
    public EnviarCotizacionIndividualResponse enviarCotizacion(
            String codigoCl,
            EnviarCotizacionIndividualRequest req,
            Map<TipoAdjuntoSisego, MultipartFile> adjuntos,
            Jwt jwt) {

        Long eeccIdJwt = jwt.getClaim("custom:eecc_id");
        String actorType = jwt.getClaimAsString("custom:tipo_actor");
        if (!"EECC".equalsIgnoreCase(actorType) || eeccIdJwt == null) {
            throw new ForbiddenDomainException("MSG-FIJ-762");
        }

        CotizacionSisegoEntity cotizacion = cotizacionRepository.findByCodigoClForUpdate(codigoCl)
                .orElseThrow(() -> new ResourceNotFoundException("ERR-FIJ-404"));

        if (!eeccIdJwt.equals(cotizacion.getIdEmpresaColab().longValue())) {
            throw new ForbiddenDomainException("MSG-FIJ-762");
        }
        if (!"PDT COTIZACIÓN".equals(cotizacion.getEstado())) {
            throw new StateConflictException("ERR-FIJ-409");
        }

        validarAdjuntosObligatorios(adjuntos);

        int duracionCalculada = req.requiereAprobIncPma() ? 105 : Math.min(req.duracionDias() != null ? req.duracionDias() : 210, 210);
        BigDecimal costoZonaRural = req.requiereAprobIncPma() ? RECARGO_ZONA_RURAL : BigDecimal.ZERO.setScale(2, RoundingMode.HALF_UP);
        BigDecimal costoExpediente = BigDecimal.ZERO.setScale(2, RoundingMode.HALF_UP);
        BigDecimal costoTotal = req.costoObraCivil()
                .add(req.costoMateriales())
                .add(req.costoManoObra())
                .add(costoZonaRural)
                .setScale(2, RoundingMode.HALF_UP);

        List<CotizacionAdjuntoEntity> adjuntosGuardados = s3StorageService.uploadAndValidateAll(
                cotizacion, adjuntos, jwt.getSubject());

        detalleRepository.save(CotizacionDetalleMapper.toEntity(
                cotizacion, req, duracionCalculada, costoExpediente, costoZonaRural, costoTotal, jwt.getSubject()));
        adjuntoRepository.saveAll(adjuntosGuardados);

        cotizacion.marcarPendienteConfirmacion(req.costoMateriales(), req.costoManoObra());
        cotizacionRepository.save(cotizacion);
        outboxRepository.save(OutboxFactory.cotizacionEnviada(cotizacion, costoTotal));

        return EnviarCotizacionIndividualResponse.ok(cotizacion, duracionCalculada, costoZonaRural, costoTotal, adjuntosGuardados);
    }

    private void validarAdjuntosObligatorios(Map<TipoAdjuntoSisego, MultipartFile> adjuntos) {
        for (TipoAdjuntoSisego tipo : TipoAdjuntoSisego.values()) {
            MultipartFile file = adjuntos.get(tipo);
            if (file == null || file.isEmpty()) {
                throw new ValidationDomainException("MSG-FIJ-764");
            }
            if (file.getSize() > MAX_FILE_BYTES) {
                throw new FileTooLargeDomainException("MSG-FIJ-768");
            }
        }
    }
}
```

### 10.2 Consideraciones de Gobierno CoE

* **Gobierno de API — Gestión de Archivos Multimedia (Doc. 21):** El estándar CoE limita APIs REST comunes a `25 MB`; al requerirse `40 MB` por archivo (`RN-FIJ-015`, hasta `120 MB` totales), se adopta subida directa a Amazon S3 vía **Presigned PUT URLs** con verificación `HeadObject`, validación de *magic bytes* (Apache Tika) para prevenir enmascaramiento de extensiones, bloqueo de ejecutables (`.exe`, `.bat`, `.vbs`, `.cab`, `.scr`, `.ps1`, `.js`, `.sh`), claves S3 con UUID aleatorio fuera de rutas públicas y respuestas de error limpias sin exponer rutas internas.
* **Gobierno de API — Seguridad de APIs (Doc. 23 / OWASP API Top 10):** Mitigación explícita de **API1 BOLA** (`custom:eecc_id == id_empresa_colab`), **API5 BFLA** (`@PreAuthorize` + `custom:tipo_actor == "EECC"`), **API6 Mass Assignment** (recálculo mandatorio en servidor de duración, zona rural, expediente en `0` y costo total), TLS 1.3, rate limiting y Security Headers en API Gateway.
* **CoE Observabilidad (Doc. 04):** Aplicación clasificada de criticidad alta en el flujo comercial B2B (objetivo `99.9%`–`99.99%`), con trazas OpenTelemetry (`X-Correlation-Id`), métricas Golden Signals y logs JSON estructurados libres de datos personales o credenciales.

---

## 11. Quality Gates Técnicos

- [x] Verificación en servidor de `SCOPE_fija:cotizacion_sisego:write`, `custom:tipo_actor == "EECC"`, `custom:eecc_id` y estado vigente `PDT COTIZACIÓN` (pruebas negativas `401`, `403`, `409`).
- [x] Pruebas unitarias de recálculo autoritativo `RN-FIJ-019` verificando que el servidor ignora manipulación cliente de `costoTotal`, `costoAdicionalesZonaRural`, `costoExpedienteEiaCiraPmea`, `requiereSeia` y `requiereAprobMmlMtc`.
- [x] Pruebas de carga y rechazo de archivos adjuntos (`<= 40 MB`, `> 40 MB` → `MSG-FIJ-768`, adjunto faltante → `MSG-FIJ-764`, archivo `.exe` renombrado a `.pdf` rechazado por *magic bytes*).
- [x] Prueba de concurrencia optimista / `SELECT FOR UPDATE` garantizando que dos envíos simultáneos del mismo `CL` no duplican registros ni eventos Outbox.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
