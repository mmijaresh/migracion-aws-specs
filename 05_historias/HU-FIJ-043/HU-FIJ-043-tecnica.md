---
id: "HU-FIJ-043"
title: "Especificación Técnica: Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-043 — Especificación Técnica: Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getValidarCotizacionPex` (Permiso DB `420`, Padre `230`, controlador `cf_cotizacion_smart/C_validar_cotizacion_pex::index`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-043.md](HU-FIJ-043.md) | [HU-FIJ-043-funcional.md](HU-FIJ-043-funcional.md)

---

## 1. Alcance General Técnico

Implementar en `ms-fija-cotizacion` los endpoints de carga directa paginada de 15 columnas (sin panel de filtros superiores), descarga de evidencias `.zip` desde Amazon S3, exportación tabular streaming (`XLSX` / `CSV`) y dictámenes transaccionales homologados TO-BE de **Devolución** (rollback a `REGISTRAR COTIZACIÓN`) y **Rechazo** con motivo obligatorio para **`VALIDAR COTIZACIÓN MAYORISTA`**, garantizando:

1. **Exclusividad TDP vía OAuth2 + ABAC (`RN-GLO-001`):** API Gateway y Spring Security (`@PreAuthorize`) exigen `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y scope `SCOPE_fija:validar_cotizacion_mayorista:write` o `SCOPE_fija:admin:soporte` (7 perfiles internos TDP). Todo token con `custom:tipo_actor == "EECC"` se bloquea con HTTP `403 Forbidden` (`MSG-FIJ-842`).
2. **Enrutamiento Exclusivo `PROYECTO = MAYORISTA` (`RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`):** La consulta paginada sobre Aurora Reader (`@Transactional(readOnly = true)`) filtra estrictamente `pr.flg_mayorista = TRUE`, `p.id_estado_plan = 1` (`Pre Registro`), `c.situacion = 'PENDIENTE DE APROBACIÓN'` y `c.etapa = 4`, incluyendo `duracion_dias` (`DURACIÓN`), `tipoPresupuesto` (`CAPEX` | `OPEX` para encaminar el modal `HU-FIJ-308`), `montoTotal = montoMo + montoMat` (`BigDecimal` escala 2) y `tieneEvidencia`.
3. **Descarga Segura de Evidencia `.zip` (`Amazon S3`):** El endpoint `GET .../validacion/{itemplan}/evidencia-zip` verifica previamente que el `itemplan` pertenezca a `MAYORISTA` y emite una **Presigned URL S3** efímera (TTL `120 s`, `ResponseContentDisposition: attachment`) o stream autenticado sobre el bucket cifrado SSE-S3 `telecom-fija-evidencias-prod`, sin exponer rutas internas ni credenciales AWS.
4. **Dictámenes Transaccionales TO-BE Homologados (`RN-FIJ-017`, `RN-FIJ-020`, `RN-GLO-002`):** Los endpoints `POST .../devolver` y `POST .../rechazar` operan sobre Aurora Writer (`@Transactional`), exigen `@NotBlank` en `motivo` (`MSG-FIJ-845`), validan mediante bloqueo optimista (`version`) que la cotización siga en `PENDIENTE DE APROBACIÓN`, registran el sustento en `fija.log_cotizacion_red` (alimentando `Historial de acciones` y `Consulta Cotización Red`), escriben el evento CloudEvents v1.0 en `fija.outbox_event` para Kafka MSK y retornan `MSG-FIJ-847` incluyendo el código `itemplan`.
5. **Exportación Tabular Streaming Segura:** Generación streaming (`SXSSFWorkbook` para `.xlsx` y CSV UTF-8) excluyendo las columnas interactivas (`EVIDENCIA` y `ACCIONES`) y neutralizando celdas contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Java 21 LTS con Virtual Threads habilitados), imagen Eclipse Temurin 21 distroless, autoscaling HPA por CPU y latencia `p95`. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 (Cognito / IdP corporativo), rate limiting por usuario/IP y reglas gestionadas AWS WAF. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x | *Reader Endpoint* para consulta directa de grilla y exportación (`@Transactional(readOnly = true)`); *Writer Endpoint* para `POST /devolver` y `POST /rechazar` (`@Transactional`). Migraciones controladas con Flyway 10.x. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-evidencias-prod`) | Cifrado en reposo SSE-S3, *Block Public Access* habilitado, descarga vía Presigned URL (TTL 120 s) sobre clave `/evidencias/cotizacion/<año>/<mes>/<itemplan>_evidencia.zip`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Patrón *Transactional Outbox* (`fija.outbox_event`) bajo estándar **CloudEvents v1.0**. Tópicos emitidos: `telecom.fija.cotizacion-mayorista.devuelta.v1` y `telecom.fija.cotizacion-mayorista.rechazada.v1`. DLT: `telecom.fija.cotizacion-mayorista.eventos.v1.dlt`. Consume indirectamente proyecciones de `telecom.fija.cotizacion-red.enviada-validacion.v1` (`HU-FIJ-302`). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, logs JSON estructurados y métricas `fija.validar_cotizacion_mayorista.consulta.duracion`, `fija.validar_cotizacion_mayorista.evidencia.descargas`, `fija.validar_cotizacion_mayorista.dictamen.total`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL (Reader y Writer) | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **S3 Storage** | `GET /actuator/health/s3` | Conectividad IAM Role / HeadBucket sobre `telecom-fija-evidencias-prod` | `503 Service Unavailable` | Alerta operativa a CoE Plataforma y degradación controlada de descargas `.zip`. |
| **Kafka MSK** | `GET /actuator/health/kafka` | Disponibilidad de brokers Amazon MSK para relay Outbox | `503 Service Unavailable` | Retención segura de eventos pendientes en `fija.outbox_event` hasta recuperación del clúster. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza todas las trazas y excepciones bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Validación de Sesión, RBAC y Exclusividad TDP (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-FIJ-841:message->Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión.` (`HTTP 401 Unauthorized`)
   * `TdpMayoristaSecurityGuard: code--> MSG-FIJ-842:message->Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista.` (`HTTP 403 Forbidden`)
   * El guard evalúa explícitamente `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"` además del scope JWT, bloqueando cualquier token de EECC.
2. **Carga Directa Paginada (`GET /api/v1/fija/cotizaciones-mayorista/validacion`):**
   * Sin filtros superiores: recibe opcionalmente `search` (para `"Buscar registros..."`), `page` (default `0`), `size` en `{15, 30, 45, -1}` (`-1` = `Todo`, acotado por `MAX_UNPAGED_ROWS = 5000`) y `sort` (default `fechaEnvioValidacion,desc`).
   * Si `size` es inválido retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Si no hay registros pendientes retorna `HTTP 200 OK` con `content: []`, `totalElements: 0` y `emptyMessage: "Ningún dato disponible en esta tabla"` (`MSG-FIJ-843`).
3. **Descarga de Evidencia `.zip` (`GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/evidencia-zip`):**
   * Valida existencia del `itemplan` en proyecto `MAYORISTA` y presencia de `s3_evidencia_key`. Si no existe el expediente o no posee archivo adjunto retorna `HTTP 404 Not Found` (`ERR-FIJ-404`).
4. **Devolución (`POST .../devolver`) y Rechazo (`POST .../rechazar`) Homologados TO-BE (`RN-FIJ-017`, `RN-FIJ-020`):**
   * `MotivoValidator: code--> MSG-FIJ-845:message->Debe ingresar un motivo.` (`HTTP 400 Bad Request` cuando `motivo` es nulo, vacío o solo espacios en blanco tras `trim`, o supera 500 caracteres).
   * Valida que el `itemplan` exista bajo `flg_mayorista = TRUE` (`HTTP 404 Not Found` si no existe o pertenece a otro proyecto).
   * Valida estado vigente `PENDIENTE DE APROBACIÓN` (`etapa = 4`) y versión optimista: si otro gestor ya procesó la obra retorna `HTTP 409 Conflict` (`ERR-FIJ-409`).
   * **Devolver:** Actualiza `situacion = 'DEVUELTO'`, `etapa = 2`, `flg_derivado_eecc = TRUE`, inserta `accion = 'DEVUELTO'` con `comentario = motivo` y `usuario = jwt.preferred_username` en `fija.log_cotizacion_red`, y encola `telecom.fija.cotizacion-mayorista.devuelta.v1` en `fija.outbox_event`.
   * **Rechazar:** Actualiza `situacion = 'RECHAZADO'`, `etapa = 4`, inserta `accion = 'RECHAZADO'` con `comentario = motivo` en `fija.log_cotizacion_red`, y encola `telecom.fija.cotizacion-mayorista.rechazada.v1` en `fija.outbox_event`.
   * Respuesta exitosa: `HTTP 200 OK` con `messageCode: "MSG-FIJ-847"` y `message: "Operación Exitosa: Se registró la acción sobre el ItemPlan <itemplan>."`.
5. **Fallo Técnico No Controlado:**
   * `ValidarCotizacionMayoristaService: code--> ERR-FIJ-500:message->No fue posible procesar la operación en Validar Cotización Mayorista.` (`HTTP 500 Internal Server Error`, registrando `traceId` en CloudWatch sin exponer trazas de pila).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido (`custom:tipo_actor == 'TDP'`) | Parámetros Query / Path / Body | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-mayorista/validacion` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Query: `search` (`String`, opcional), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`, default `fechaEnvioValidacion,desc`) | `200 OK` (`PageResponse<ValidarCotizacionMayoristaItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/evidencia-zip` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Path: `itemplan` (`String`, obligatorio) | `200 OK` (`EvidenciaDownloadResponseDto` con `presignedUrl`, `fileName`, `expiresInSeconds: 120`) |
| `GET` | `/api/v1/fija/cotizaciones-mayorista/validacion/export` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Query: `search` (`String`, opcional), `format` (`XLSX`\|`CSV`, obligatorio) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |
| `POST` | `/api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/devolver` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Path: `itemplan`; Body JSON: `{ "motivo": "String (1..500)", "version": Long }` | `200 OK` (`DictamenMayoristaResponseDto` con `MSG-FIJ-847`) |
| `POST` | `/api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/rechazar` | `fija:validar_cotizacion_mayorista:write` o `fija:admin:soporte` | Path: `itemplan`; Body JSON: `{ "motivo": "String (1..500)", "version": Long }` | `200 OK` (`DictamenMayoristaResponseDto` con `MSG-FIJ-847`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 409, 500)

### 6.1 Respuesta `200 OK` — Carga Directa Paginada de 15 Columnas (Ejemplos Corroborados)

```json
{
  "content": [
    {
      "itemplan": "26-1232225098",
      "montoMo": 20089.00,
      "montoMat": 11195.00,
      "montoTotal": 31284.00,
      "duracion": 0.00,
      "proyecto": "MAYORISTA",
      "subProyecto": "HL MAYORISTA CAPEX",
      "tipoPresupuesto": "CAPEX",
      "eecc": "LARI",
      "jefatura": "CHIMBOTE",
      "region": "NOR CENTRO",
      "estadoPlan": "Pre Registro",
      "fechaEnvio": "2026-11-04",
      "fechaEnvioDisplay": "04/11/2026",
      "usuarioEnvio": "grodriguez",
      "tieneEvidencia": true,
      "version": 3
    },
    {
      "itemplan": "26-1782480052",
      "montoMo": 1415.00,
      "montoMat": 0.00,
      "montoTotal": 1415.00,
      "duracion": 0.00,
      "proyecto": "MAYORISTA",
      "subProyecto": "HL MAYORISTA OPEX",
      "tipoPresupuesto": "OPEX",
      "eecc": "TECHTRONIC",
      "jefatura": "TARAPOTO",
      "region": "NOR ORIENTE",
      "estadoPlan": "Pre Registro",
      "fechaEnvio": "2026-08-04",
      "fechaEnvioDisplay": "04/08/2026",
      "usuarioEnvio": "CGUTIERREZ4",
      "tieneEvidencia": true,
      "version": 1
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 2,
  "totalPages": 1,
  "emptyMessage": null
}
```

### 6.2 Request y Respuesta `200 OK` — Devolución / Rechazo Homologado TO-BE (`POST .../devolver` o `.../rechazar`)

```json
{
  "motivo": "Falta adjuntar archivo de metrados de fibra óptica y sustento fotográfico actualizado.",
  "version": 3
}
```

```json
{
  "itemplan": "26-1232225098",
  "accionEjecutada": "DEVUELTO",
  "situacionActual": "DEVUELTO",
  "motivoRegistrado": "Falta adjuntar archivo de metrados de fibra óptica y sustento fotográfico actualizado.",
  "usuarioDictamen": "mgestor_tdp",
  "fechaDictamen": "2026-12-21T16:55:00Z",
  "messageCode": "MSG-FIJ-847",
  "message": "Operación Exitosa: Se registró la acción sobre el ItemPlan 26-1232225098."
}
```

### 6.3 Respuesta `400 Bad Request` — Motivo Vacío en Devolución o Rechazo (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/validation-error",
  "title": "Validación de Datos Obligatorios",
  "status": 400,
  "detail": "Debe ingresar un motivo.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion/26-1232225098/devolver",
  "code": "MSG-FIJ-845",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

### 6.4 Respuesta `401 Unauthorized` y `403 Forbidden` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Caducada",
  "status": 401,
  "detail": "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion",
  "code": "MSG-FIJ-841",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion",
  "code": "MSG-FIJ-842",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

### 6.5 Respuesta `404 Not Found` y `409 Conflict` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/not-found",
  "title": "Expediente Mayorista No Encontrado",
  "status": 404,
  "detail": "El ItemPlan 26-9999999999 no existe en el proyecto MAYORISTA o no registra archivo de evidencia adjunto.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion/26-9999999999/evidencia-zip",
  "code": "ERR-FIJ-404",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

```json
{
  "type": "https://api.integratel.pe/errors/conflict",
  "title": "Conflicto de Estado Concurrente",
  "status": 409,
  "detail": "La cotización del ItemPlan 26-1232225098 ya fue dictaminada por otro usuario o cambió de estado.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion/26-1232225098/rechazar",
  "code": "ERR-FIJ-409",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

### 6.6 Respuesta `500 Internal Server Error` (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible procesar la operación en Validar Cotización Mayorista.",
  "instance": "/api/v1/fija/cotizaciones-mayorista/validacion",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T16:55:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka MSK y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Envío a Validación (`HU-FIJ-302`) → HubLean** | Entrada previa | Aurora Write + Kafka `telecom.fija.cotizacion-red.enviada-validacion.v1` | Persiste `situacion = 'PENDIENTE DE APROBACIÓN'`, `etapa = 4`, `duracion_dias`, `usuario_envio_eecc`, `fecha_envio_validacion` y `s3_evidencia_key`. Al tener `pr.flg_mayorista = TRUE`, ingresa automáticamente a `VALIDAR COTIZACIÓN MAYORISTA`. |
| **Amazon S3 (`telecom-fija-evidencias-prod`) → Browser** | Descarga `.zip` | Presigned URL GET (TTL 120 s) | Valida acceso TDP + pertenencia `MAYORISTA` antes de firmar URL temporal sobre `s3_evidencia_key` con cifrado SSE-S3. |
| **Devolución (`POST .../devolver`) → Kafka MSK** | Salida asíncrona | Aurora Writer + *Transactional Outbox* → `telecom.fija.cotizacion-mayorista.devuelta.v1` | Cambia `situacion = 'DEVUELTO'`, `etapa = 2`, `flg_derivado_eecc = TRUE`, asienta motivo en `fija.log_cotizacion_red` y habilita la obra nuevamente en `REGISTRAR COTIZACIÓN` (`/reCoti`). |
| **Rechazo (`POST .../rechazar`) → Kafka MSK** | Salida asíncrona | Aurora Writer + *Transactional Outbox* → `telecom.fija.cotizacion-mayorista.rechazada.v1` | Cambia `situacion = 'RECHAZADO'`, asienta motivo en `fija.log_cotizacion_red`, retira la fila de la bandeja y actualiza la proyección de `Consulta Cotización Red`. |
| **HubLean → Browser (Exportación)** | Salida streaming | `GET .../validacion/export?format=XLSX\|CSV` | Genera binario en memoria acotada sin persistir en S3; exporta las 13 columnas de datos (excluyendo `EVIDENCIA` y `ACCIONES`) aplicando sanitización anti *Formula Injection*. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway `V43__cotizacion_mayorista_validacion.sql`)

```sql
CREATE TABLE IF NOT EXISTS fija.proyecto (
    id_proyecto              INTEGER PRIMARY KEY,
    proyecto_desc            VARCHAR(150) NOT NULL,
    flg_mayorista            BOOLEAN NOT NULL DEFAULT FALSE,
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.subproyecto (
    id_subproyecto           INTEGER PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    subproyecto_desc         VARCHAR(180) NOT NULL,
    tipo_presupuesto         VARCHAR(10) NOT NULL DEFAULT 'CAPEX'
        CHECK (tipo_presupuesto IN ('CAPEX', 'OPEX')),
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab         INTEGER PRIMARY KEY,
    empresa_colab_desc       VARCHAR(120) NOT NULL,
    estado                   VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan                 VARCHAR(30) PRIMARY KEY,
    id_proyecto              INTEGER NOT NULL REFERENCES fija.proyecto(id_proyecto),
    id_subproyecto           INTEGER NOT NULL REFERENCES fija.subproyecto(id_subproyecto),
    id_empresa_colab         INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    jefatura                 VARCHAR(60) NOT NULL,
    region                   VARCHAR(60) NOT NULL,
    id_estado_plan           SMALLINT NOT NULL,               -- 1 = 'Pre Registro'
    estado_plan_desc         VARCHAR(40) NOT NULL DEFAULT 'Pre Registro',
    fecha_creacion           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_creacion         VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red        BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    monto_mo                 NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat                NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total              NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    duracion_dias            NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    situacion                VARCHAR(35) NOT NULL DEFAULT 'SIN EVIDENCIA'
        CHECK (situacion IN ('SIN EVIDENCIA', 'CON EVIDENCIA', 'PENDIENTE DE APROBACIÓN', 'APROBADO', 'DEVUELTO', 'RECHAZADO')),
    etapa                    SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa BETWEEN 1 AND 4),
    flg_derivado_eecc        BOOLEAN NOT NULL DEFAULT FALSE,
    s3_evidencia_key         VARCHAR(512) NULL,
    evidencia_nombre         VARCHAR(255) NULL,
    fecha_envio_validacion   TIMESTAMP WITHOUT TIME ZONE NULL,
    usuario_envio_eecc       VARCHAR(80) NULL,
    version                  BIGINT NOT NULL DEFAULT 0,       -- Bloqueo optimista @Version
    fecha_modificacion       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_modificacion     VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                   BIGSERIAL PRIMARY KEY,
    itemplan                 VARCHAR(30) NOT NULL REFERENCES fija.planobra(itemplan),
    accion                   VARCHAR(40) NOT NULL,            -- 'ENVIO DE COTIZACION', 'DEVUELTO', 'APROBADO', 'RECHAZADO'
    usuario                  VARCHAR(120) NOT NULL,
    comentario               TEXT NULL,
    fecha_registro           TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.outbox_event (
    id_event                 UUID PRIMARY KEY,
    aggregate_type           VARCHAR(80) NOT NULL,            -- 'COTIZACION_MAYORISTA'
    aggregate_id             VARCHAR(50) NOT NULL,            -- itemplan
    topic                    VARCHAR(160) NOT NULL,
    event_type               VARCHAR(160) NOT NULL,
    payload                  JSONB NOT NULL,
    status                   VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at               TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    published_at             TIMESTAMP WITHOUT TIME ZONE NULL
);

CREATE INDEX IF NOT EXISTS idx_proyecto_mayorista
    ON fija.proyecto (flg_mayorista) WHERE flg_mayorista = TRUE;

CREATE INDEX IF NOT EXISTS idx_cot_mayorista_pendiente
    ON fija.cotizacion_red (situacion, etapa, fecha_envio_validacion DESC)
    WHERE situacion = 'PENDIENTE DE APROBACIÓN' AND etapa = 4;

CREATE INDEX IF NOT EXISTS idx_log_cot_red_itemplan_fecha
    ON fija.log_cotizacion_red (itemplan, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_outbox_pending
    ON fija.outbox_event (status, created_at ASC) WHERE status = 'PENDING';
```

### 8.2 Consulta SQL Base de la Bandeja Directa `VALIDAR COTIZACIÓN MAYORISTA`

```sql
SELECT
    p.itemplan,
    c.monto_mo AS montoMo,
    c.monto_mat AS montoMat,
    c.monto_total AS montoTotal,
    c.duracion_dias AS duracion,
    pr.proyecto_desc AS proyecto,
    sp.subproyecto_desc AS subProyecto,
    sp.tipo_presupuesto AS tipoPresupuesto,
    ec.empresa_colab_desc AS eecc,
    p.jefatura,
    p.region,
    p.estado_plan_desc AS estadoPlan,
    c.fecha_envio_validacion::date AS fechaEnvio,
    TO_CHAR(c.fecha_envio_validacion, 'DD/MM/YYYY') AS fechaEnvioDisplay,
    COALESCE(c.usuario_envio_eecc, le.usuario) AS usuarioEnvio,
    (c.s3_evidencia_key IS NOT NULL) AS tieneEvidencia,
    c.version
FROM fija.planobra p
INNER JOIN fija.cotizacion_red c ON c.itemplan = p.itemplan
INNER JOIN fija.proyecto pr ON pr.id_proyecto = p.id_proyecto
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = p.id_subproyecto
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = p.id_empresa_colab
LEFT JOIN LATERAL (
    SELECT l.usuario
    FROM fija.log_cotizacion_red l
    WHERE l.itemplan = p.itemplan
      AND l.accion = 'ENVIO DE COTIZACION'
    ORDER BY l.fecha_registro DESC
    LIMIT 1
) le ON c.usuario_envio_eecc IS NULL
WHERE p.id_estado_plan = 1
  AND pr.flg_mayorista = TRUE
  AND c.situacion = 'PENDIENTE DE APROBACIÓN'
  AND c.etapa = 4
  AND (:search IS NULL OR (
        p.itemplan ILIKE '%' || :search || '%'
     OR sp.subproyecto_desc ILIKE '%' || :search || '%'
     OR ec.empresa_colab_desc ILIKE '%' || :search || '%'
     OR p.jefatura ILIKE '%' || :search || '%'
     OR p.region ILIKE '%' || :search || '%'
     OR COALESCE(c.usuario_envio_eecc, le.usuario) ILIKE '%' || :search || '%'
  ))
ORDER BY c.fecha_envio_validacion DESC, p.itemplan ASC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "contiene"
    PROYECTO ||--o{ PLANOBRA : "clasifica MAYORISTA"
    SUBPROYECTO ||--o{ PLANOBRA : "define CAPEX u OPEX"
    EMPRESACOLAB ||--o{ PLANOBRA : "ejecuta contrata"
    PLANOBRA ||--|| COTIZACION_RED : "posee cotizacion"
    PLANOBRA ||--o{ LOG_COTIZACION_RED : "audita historial"
    COTIZACION_RED ||--o{ OUTBOX_EVENT : "emite eventos"

    PROYECTO {
        int id_proyecto PK
        varchar proyecto_desc
        boolean flg_mayorista
        varchar estado
    }

    SUBPROYECTO {
        int id_subproyecto PK
        int id_proyecto FK
        varchar subproyecto_desc
        varchar tipo_presupuesto
        varchar estado
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
        varchar estado
    }

    PLANOBRA {
        varchar itemplan PK
        int id_proyecto FK
        int id_subproyecto FK
        int id_empresa_colab FK
        varchar jefatura
        varchar region
        smallint id_estado_plan
        varchar estado_plan_desc
    }

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan FK
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        numeric duracion_dias
        varchar situacion
        smallint etapa
        boolean flg_derivado_eecc
        varchar s3_evidencia_key
        timestamp fecha_envio_validacion
        varchar usuario_envio_eecc
        bigint version
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        varchar itemplan FK
        varchar accion
        varchar usuario
        text comentario
        timestamp fecha_registro
    }

    OUTBOX_EVENT {
        uuid id_event PK
        varchar aggregate_type
        varchar aggregate_id
        varchar topic
        jsonb payload
        varchar status
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP - Exclusivo)
    participant UI as Angular 18 SPA (/getValidarCotizacionPex)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader / Writer)
    participant S3 as Amazon S3 (SSE-S3)
    participant MSK as Amazon MSK (Kafka)

    Note over TDP,DB: 1. Acceso Exclusivo TDP y Carga Directa sin Panel de Filtros
    TDP->>UI: Accede a VALIDAR COTIZACIÓN MAYORISTA
    UI->>GW: GET /api/v1/fija/cotizaciones-mayorista/validacion?page=0&size=15 (JWT)
    GW->>MS: Valida JWT, scope y custom:tipo_actor == TDP
    alt Token EECC o sin permiso 420
        MS-->>GW: 403 Forbidden (MSG-FIJ-842)
        GW-->>UI: 403 Forbidden
        UI-->>TDP: Alerta bloqueo de acceso (MSG-FIJ-842)
    else Gestor TDP Autorizado
        MS->>DB: SELECT 15 columnas (flg_mayorista = TRUE, Pre Registro, readOnly = true)
        DB-->>MS: Registros MAYORISTA CAPEX/OPEX con DURACIÓN, FECHA ENVIO y USUARIO ENVIO
        MS-->>UI: 200 OK (PageResponse)
        UI-->>TDP: Renderiza grilla directa (EVIDENCIA, 13 datos, ACCIONES | 15 Registros)

        opt 2. Descarga de Evidencia .zip (Columna EVIDENCIA)
            TDP->>UI: Clic en btnVerEvidencia (itemplan)
            UI->>GW: GET /validacion/{itemplan}/evidencia-zip
            GW->>MS: Valida TDP y existencia en MAYORISTA
            MS->>S3: Genera Presigned URL GET (TTL 120s)
            S3-->>MS: URL firmada SSE-S3
            MS-->>UI: 200 OK (presignedUrl)
            UI->>S3: Descarga directa de archivo .zip
        end

        opt 3. Devolución (Rollback) o Rechazo Homologado TO-BE (Columna ACCIONES)
            TDP->>UI: Acciona Devolver o Rechazar, ingresa motivo obligatorio y confirma
            UI->>GW: POST /validacion/{itemplan}/devolver o /rechazar { motivo, version }
            GW->>MS: Valida JWT TDP y @NotBlank motivo (si vacío -> 400 MSG-FIJ-845)
            MS->>DB: TX Writer: Actualiza cotizacion_red + INSERT log_cotizacion_red + INSERT outbox_event
            DB-->>MS: Commit ACID exitoso
            MS-->>UI: 200 OK (MSG-FIJ-847 con código ITEM PLAN)
            UI-->>TDP: Retira fila reactivamente y muestra confirmación MSG-FIJ-847
            MS->>MSK: Relay Outbox publica CloudEvent (devuelta.v1 / rechazada.v1)
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con Exclusividad TDP y Dictámenes Homologados (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-mayorista/validacion")
@RequiredArgsConstructor
public class ValidarCotizacionMayoristaController {

    private final ValidarCotizacionMayoristaService service;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:validar_cotizacion_mayorista:write', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP' "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA'")
    public ResponseEntity<PageResponse<ValidarCotizacionMayoristaItemDto>> listarPendientes(
            @RequestParam(required = false) String search,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @RequestParam(defaultValue = "fechaEnvioValidacion,desc") String sort) {
        return ResponseEntity.ok(service.listarPendientesMayorista(search, page, size, sort));
    }

    @GetMapping("/{itemplan}/evidencia-zip")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:validar_cotizacion_mayorista:write', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<EvidenciaDownloadResponseDto> obtenerEvidenciaZip(@PathVariable String itemplan) {
        return ResponseEntity.ok(service.generarUrlEvidenciaZip(itemplan));
    }

    @PostMapping("/{itemplan}/devolver")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:validar_cotizacion_mayorista:write', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<DictamenMayoristaResponseDto> devolver(
            @PathVariable String itemplan,
            @Valid @RequestBody DictamenMotivoRequestDto request,
            @AuthenticationPrincipal Jwt jwt) {
        String usuarioTdp = jwt.getClaimAsString("preferred_username");
        return ResponseEntity.ok(service.devolverCotizacion(itemplan, request, usuarioTdp));
    }

    @PostMapping("/{itemplan}/rechazar")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:validar_cotizacion_mayorista:write', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<DictamenMayoristaResponseDto> rechazar(
            @PathVariable String itemplan,
            @Valid @RequestBody DictamenMotivoRequestDto request,
            @AuthenticationPrincipal Jwt jwt) {
        String usuarioTdp = jwt.getClaimAsString("preferred_username");
        return ResponseEntity.ok(service.rechazarCotizacion(itemplan, request, usuarioTdp));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps:** Doble validación de exclusividad TDP (`custom:tipo_actor == "TDP"` en API Gateway y `@PreAuthorize` en Spring Security); emisión de Presigned URLs S3 de corta duración (120 s) sin credenciales estáticas (uso de IRSA en EKS); sanitización del campo `motivo` contra inyección XSS y neutralización de *CSV/Excel Formula Injection* en exportaciones.
* **Gobierno API:** Contratos versionados `/api/v1/...`, payloads estrictamente `camelCase`, documentación OpenAPI 3.0 publicada en Backstage y respuestas de error estandarizadas bajo RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON correlacionados vía `X-Correlation-Id` / `traceId` registrando `itemplan`, `usuarioTdp`, `accion` (`DEVUELTO`/`RECHAZADO`) y latencia de operación, sin registrar tokens ni datos personales sensibles.
* **CoE Integración / Resiliencia:** Uso obligatorio de *Transactional Outbox* (`fija.outbox_event`) garantizando atomicidad entre Aurora PostgreSQL y Amazon MSK, con enrutamiento a DLT `telecom.fija.cotizacion-mayorista.eventos.v1.dlt` tras agotamiento de reintentos con *exponential backoff*.

---

## 11. Quality Gates Técnicos

- [x] Consultas de grilla y exportaciones ejecutadas sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`) filtrando `pr.flg_mayorista = TRUE`.
- [x] Pruebas de seguridad ABAC validando que cualquier token con `custom:tipo_actor == "EECC"` recibe HTTP `403 Forbidden` (`MSG-FIJ-842`) en los 5 endpoints.
- [x] Pruebas de integración verificando que `POST .../devolver` y `POST .../rechazar` bloquean `motivo` vacío (`HTTP 400`, `MSG-FIJ-845`), controlan concurrencia optimista (`HTTP 409`), persisten en `fija.log_cotizacion_red` + `fija.outbox_event` y retornan `MSG-FIJ-847` con el `itemplan`.
- [x] Validación de descarga `.zip` mediante S3 Presigned URL efímera con cifrado SSE-S3 y exportación `.xlsx`/`.csv` UTF-8 sin *Formula Injection*.
- [x] Cobertura unitaria/integración `>= 85%`, contrato OpenAPI 3.0 válido y 0 vulnerabilidades críticas o altas en SonarQube / SAST.
