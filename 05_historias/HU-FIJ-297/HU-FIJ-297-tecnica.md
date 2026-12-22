---
id: "HU-FIJ-297"
title: "Especificación Técnica: Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-297 — Especificación Técnica: Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getBandejaValidCotizacion` (Permiso DB `187`, Padre `230`, controlador `cf_cotizacion/C_bandeja_validacion_cotizacion::getDetalleCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-297.md](HU-FIJ-297.md) | [HU-FIJ-297-funcional.md](HU-FIJ-297-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de consulta de detalle de solo lectura (3 secciones / 29 atributos exactos) y empaquetado documental en streaming `.zip` de los 3 sustentos de cotización (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`) dentro de `ms-fija-cotizacion`, garantizando:

1. **Seguridad OAuth2 + ABAC SoD Exclusivo TDP (`RN-GLO-001`, `RN-GLO-002` / `SOD-FIJ-001`):** Autorización estricta exigiendo `SCOPE_fija:cotizacion_sisego:validate` (o `SCOPE_fija:admin:soporte`), `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Toda petición de perfiles `EECC` se rechaza con HTTP `403 Forbidden` (`MSG-FIJ-792`).
2. **Consulta Consolidada de 29 Atributos (`@Transactional(readOnly = true)`):** Lectura optimizada en Aurora PostgreSQL Reader ensamblando en un solo `JOIN` los datos de `fija.cotizacion_sisego`, `fija.cotizacion_sisego_ficha_tecnica`, `fija.cotizacion_sisego_detalle`, `fija.estacion_base` y `fija.central_mdf`, serializados en 3 bloques explícitos (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`) tolerando valores `null`.
3. **Empaquetado Streaming `.zip` desde Amazon S3 (`RN-FIJ-015`):** Recuperación de metadatos desde `fija.cotizacion_sisego_adjunto` (`PERFIL`, `SISEGO_COTIZADO`, `RUTAS_KMZ`), verificación previa de existencia en S3 (`HeadObject`) antes de abrir la respuesta HTTP (permitiendo retornar HTTP `404 Not Found` en RFC 7807 con `MSG-FIJ-855` cuando no existen adjuntos), y empaquetado al vuelo vía `StreamingResponseBody` + `ZipOutputStream` (buffer acotado de `32 KB`, sin uso de disco temporal ni carga completa en heap).
4. **Alineación CoE Gobierno de API — Gestión Multimedia (Doc. 21):** Dado que cada adjunto puede alcanzar hasta `40 MB` (`HU-FIJ-034`, hasta `120 MB` combinados), el servicio opera mediante streaming directo por ALB/API Gateway HTTP API (o soporta negociación opcional `?delivery=presigned` cuando el tamaño agregado supera los límites de payload de un API Gateway REST estándar), sanitizando los nombres de entrada ZIP contra *Zip-Slip* (`../`, caracteres de control) y validando `estado_escaneo != 'INFECTED'` (GuardDuty Malware Protection for S3).

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` (Eclipse Temurin 21 distroless, Virtual Threads habilitados para I/O streaming S3). |
| **API Gateway / Ingress** | Amazon API Gateway + AWS WAF / ALB | Terminación TLS 1.3, validación JWT OAuth2, rate limiting y Security Headers CoE (`HSTS`, `CSP`, `X-Content-Type-Options: nosniff`, `Cache-Control: no-store` en descargas). |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Consultas de detalle y metadatos de adjuntos bajo `@Transactional(readOnly = true)` sobre *Read Replica*. |
| **Object Storage** | Amazon S3 (`telecom-fija-cotizaciones-<env>-us-east-1`) | Block Public Access activado, cifrado `SSE-S3` / `SSE-KMS`, acceso exclusivamente vía IAM Role (`s3:GetObject`, `s3:HeadObject`) y escaneo GuardDuty S3. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consulta la proyección poblada por `telecom.fija.cotizacion-sisego-enviada.v1` (`HU-FIJ-034`) bajo CloudEvents v1.0. |
| **Observabilidad** | OpenTelemetry + CloudWatch / New Relic | Propagación `X-Correlation-Id` / `traceId`, métricas Micrometer (`fija.validacion_cotizacion.detalle.duracion`, `fija.validacion_cotizacion.zip.duracion`, `fija.validacion_cotizacion.zip.bytes`, `fija.validacion_cotizacion.zip.vacio.total`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader Endpoint | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Storage S3** | `GET /actuator/health/s3` | Conectividad e IAM `HeadBucket` contra `telecom-fija-cotizaciones-<env>-us-east-1` | `503 Service Unavailable` | Alerta P2 a CoE Cloud/NOC; el detalle de 29 campos continúa operativo degradando controladamente descargas `.zip`. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC para validar claims SoD | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza los logs estructurados y respuestas de error bajo la premisa `{Servicio}: code--> {code}:message->{message}`, serializadas en RFC 7807 (`application/problem+json`) alineado al catálogo de errores del CoE Gobierno de API (`SEC1001`, `SVC1013`, `SVC0003`, `SVC1006`, `SVR1000`):

1. **Validación de Sesión OAuth2 y Bloqueo SoD (`SOD-FIJ-001`):**
   * `AuthFilter: code--> MSG-FIJ-791:message->Su sesión ha caducado. Ingrese nuevamente para continuar.` (`HTTP 401`, `exceptionId: SEC1001`).
   * `SodSecurityGuard: code--> MSG-FIJ-792:message->Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.` (`HTTP 403`, `exceptionId: SVC1013`).
2. **Consulta del Modal `"DETALLE COTIZACIÓN"` (29 Campos):**
   * Valida formato de `codigoCl` (`^CL-\d{4,10}$`); en formato inválido responde `HTTP 400 Bad Request` (`SVC0003`).
   * Si no existe el registro `codigoCl`: `ValidacionDetalleQueryService: code--> ERR-FIJ-404:message->No se encontró la cotización solicitada.` (`HTTP 404`, `exceptionId: SVC1006`).
   * Retorna `200 OK` con las 3 estructuras (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`), preservando `null` en campos opcionales sin error.
3. **Empaquetado y Descarga Documental `.zip` (`RN-FIJ-015`):**
   * Consulta las filas activas de `fija.cotizacion_sisego_adjunto` (`PERFIL`, `SISEGO_COTIZADO`, `RUTAS_KMZ`) y verifica disponibilidad física en S3 mediante `HeadObject`.
   * Si no existen adjuntos registrados o disponibles en S3: `AdjuntosZipDownloadService: code--> MSG-FIJ-855:message->No se encontraron archivos adjuntos disponibles para descargar en esta cotización.` (`HTTP 404 Not Found`, `exceptionId: SVC1006`).
   * Si existen adjuntos válidos (y no marcados como `INFECTED`), emite `HTTP 200 OK` con `Content-Type: application/zip`, `Content-Disposition: attachment; filename="adjuntos_<codigoCl>.zip"` y `X-Content-Type-Options: nosniff`, agrupando cada archivo bajo prefijo sanitizado (`PERFIL_<nombre>`, `SISEGO_COTIZADO_<nombre>`, `RUTAS_KMZ_<nombre>`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope / Política ABAC | Parámetros Path / Headers | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/detalle` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` + `segmento=FIJA` | Path `codigoCl` (regex `^CL-\d{4,10}$`, ej. `CL-441180`), Header `Authorization: Bearer <JWT>`, `X-Correlation-Id` | `200 OK` (`DetalleCotizacionValidacionResponse` con 3 secciones / 29 campos) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/adjuntos-zip` | `fija:cotizacion_sisego:validate` o `fija:admin:soporte` + `tipo_actor=TDP` + `segmento=FIJA` | Path `codigoCl` (regex `^CL-\d{4,10}$`), Header `Authorization: Bearer <JWT>`, `X-Correlation-Id` | `200 OK` (`application/zip`, `Content-Disposition: attachment; filename="adjuntos_{codigoCl}.zip"`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Detalle de Cotización (3 Secciones / 29 Campos Corroborados)

```json
{
  "codigoCl": "CL-487642",
  "codigoSisego": "2026-12-385651",
  "estado": "PDT CONFIRMACIÓN",
  "centralOtroOperador": {
    "nodoOtroOperadorFlag": "NO",
    "nodoOtroOperador": null
  },
  "datosSisego": {
    "operador": null,
    "tipoDiseno": "CREACIÓN NAP",
    "tipoEnlace": "TDP - CLIENTE",
    "accesoCliente": "AEREO",
    "tendidoExterno": "MIXTO",
    "duracion": 75,
    "nombreEstudio": "ESTUDIO FO PRINCIPAL",
    "tipoCliente": "EDIFICIO MONOCLIENTE",
    "clasificacion": "ESTUDIO ESPECIAL GRIS",
    "nombreEbc": "VALLECITO_AREQUIPA"
  },
  "datosFormularioCotizacion": {
    "nodoPrincipal": "ARAR-AREQUIPA PRX",
    "nodoRespaldo": "ARAR-AREQUIPA PRX",
    "facilidadesRed": "AR00259",
    "cantCto": 1,
    "nombreEstacionCodigoUnico": "VALLECITO - AR00259",
    "tipoEstacion": "EBC",
    "metroTendidoAereo": 700,
    "metroTendidoSubterraneo": 500,
    "metroCanalizacion": 0,
    "cantCamarasNuevas": 0,
    "cantPostesNuevos": 3,
    "cantPostesApoyo": 0,
    "cantAperturaCamara": 5,
    "requiereSeia": "SI",
    "requiereAprobMmlMtc": "SI",
    "requiereAprobInc": "NO",
    "comentario": null
  },
  "resumenAdjuntos": {
    "cantidadDisponible": 3,
    "tiposPresentes": ["PERFIL", "SISEGO_COTIZADO", "RUTAS_KMZ"]
  }
}
```

### 6.2 Respuesta `400 Bad Request` — Identificador `codigoCl` Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-parameter",
  "title": "Parámetro de ruta inválido",
  "status": 400,
  "detail": "El parámetro 'codigoCl' debe cumplir el formato oficial CL-XXXXXX.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion/INVALIDO/detalle",
  "exceptionId": "SVC0003",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:10:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Expirada (`MSG-FIJ-791`)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Ingrese nuevamente para continuar.",
  "exceptionId": "SEC1001",
  "code": "MSG-FIJ-791",
  "timestamp": "2026-12-21T17:10:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Bloqueo SoD EECC / Sin Permiso (`MSG-FIJ-792`)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden-sod",
  "title": "Acceso Denegado (SOD-FIJ-001)",
  "status": 403,
  "detail": "Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos.",
  "exceptionId": "SVC1013",
  "code": "MSG-FIJ-792",
  "timestamp": "2026-12-21T17:10:00Z"
}
```

### 6.5 Respuesta `404 Not Found` — Sin Adjuntos Disponibles para Descarga ZIP (`MSG-FIJ-855`)

```json
{
  "type": "https://api.integratel.pe/errors/attachments-not-found",
  "title": "Archivos adjuntos no disponibles",
  "status": 404,
  "detail": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización.",
  "instance": "/api/v1/fija/cotizaciones-sisego/validacion/CL-441180/adjuntos-zip",
  "exceptionId": "SVC1006",
  "code": "MSG-FIJ-855",
  "timestamp": "2026-12-21T17:10:00Z"
}
```

### 6.6 Respuesta `500 Internal Server Error`

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "No fue posible consultar el detalle técnico o empaquetar las evidencias en este momento.",
  "exceptionId": "SVR1000",
  "code": "ERR-FIJ-500",
  "timestamp": "2026-12-21T17:10:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Formulario Cotización (`HU-FIJ-034`) → Aurora DB + S3** | Alimentación previa | Transacción + Kafka `telecom.fija.cotizacion-sisego-enviada.v1` | Persiste ficha técnica, los 17 campos en `cotizacion_sisego_detalle` y los 3 objetos (`PERFIL`, `SISEGO_COTIZADO`, `RUTAS_KMZ`) en Amazon S3 con metadatos en `cotizacion_sisego_adjunto`. |
| **Aurora Reader → Angular 18 SPA (`mdlDetalleCotizacion`)** | Lectura síncrona | `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/detalle` | Recupera en un solo `JOIN` los 29 campos solo lectura agrupados en sus 3 secciones sin mutar estado ni disparar eventos. |
| **Amazon S3 → `ms-fija-cotizacion` → Browser (`.zip`)** | Lectura streaming | `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/adjuntos-zip` | Verifica existencia (`HeadObject`) y estado de escaneo limpio; transmite flujos `GetObject` directo a `ZipOutputStream` (`StreamingResponseBody`) sin persistir archivos `.zip` temporales en disco ni en S3. |
| **Dictamen Validación (`HU-FIJ-298`)** | Paso posterior | Transacción independiente | Consumida tras el cierre del modal y la revisión del paquete `.zip` por el Gestor TDP. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Flyway Migration)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_ficha_tecnica (
    id_cotizacion            BIGINT PRIMARY KEY REFERENCES fija.cotizacion_sisego(id_cotizacion),
    flg_nodo_otro_operador   BOOLEAN NOT NULL DEFAULT FALSE,
    nodo_otro_operador       VARCHAR(150) NULL,
    operador                 VARCHAR(120) NULL,
    tipo_enlace              VARCHAR(80) NULL,
    acceso_cliente           VARCHAR(100) NULL,
    tendido_externo          VARCHAR(100) NULL,
    nombre_estudio           VARCHAR(150) NULL,
    tipo_cliente             VARCHAR(100) NULL,
    clasificacion            VARCHAR(120) NULL,
    nombre_ebc               VARCHAR(150) NULL
);

CREATE TABLE IF NOT EXISTS fija.estacion_base (
    id_estacion_base         INTEGER PRIMARY KEY,
    codigo_unico             VARCHAR(40) NOT NULL UNIQUE,
    nombre_estacion          VARCHAR(150) NOT NULL,
    tipo_estacion            VARCHAR(40) NOT NULL,
    estado_registro          VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_detalle (
    id_detalle                   BIGSERIAL PRIMARY KEY,
    id_cotizacion                BIGINT NOT NULL UNIQUE REFERENCES fija.cotizacion_sisego(id_cotizacion),
    nodo_principal_codigo        VARCHAR(20) NOT NULL REFERENCES fija.central_mdf(codigo_mdf),
    nodo_respaldo_codigo         VARCHAR(20) NULL REFERENCES fija.central_mdf(codigo_mdf),
    estacion_base_id             INTEGER NULL REFERENCES fija.estacion_base(id_estacion_base),
    facilidades_red              VARCHAR(500) NULL,
    cantidad_cto                 INTEGER NOT NULL DEFAULT 0 CHECK (cantidad_cto >= 0),
    metros_tendido_aereo         NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (metros_tendido_aereo >= 0),
    metros_tendido_subterraneo   NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (metros_tendido_subterraneo >= 0),
    metros_nueva_canalizacion    NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (metros_nueva_canalizacion >= 0),
    cant_camaras_nuevas          INTEGER NOT NULL DEFAULT 0 CHECK (cant_camaras_nuevas >= 0),
    cant_postes_nuevos           INTEGER NOT NULL DEFAULT 0 CHECK (cant_postes_nuevos >= 0),
    cant_postes_apoyo            INTEGER NOT NULL DEFAULT 0 CHECK (cant_postes_apoyo >= 0),
    cant_apertura_camara         INTEGER NOT NULL DEFAULT 0 CHECK (cant_apertura_camara >= 0),
    requiere_seia                VARCHAR(10) NOT NULL DEFAULT 'NO',
    requiere_aprob_mml_mtc       VARCHAR(10) NOT NULL DEFAULT 'NO',
    flg_requiere_aprob_inc_pma   BOOLEAN NOT NULL DEFAULT FALSE,
    duracion_dias                INTEGER NOT NULL CHECK (duracion_dias > 0 AND duracion_dias <= 210),
    tipo_diseno                  VARCHAR(60) NOT NULL,
    comentario                   TEXT NULL,
    fecha_registro               TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego_adjunto (
    id_adjunto               BIGSERIAL PRIMARY KEY,
    id_cotizacion            BIGINT NOT NULL REFERENCES fija.cotizacion_sisego(id_cotizacion),
    tipo_adjunto             VARCHAR(30) NOT NULL
        CHECK (tipo_adjunto IN ('PERFIL', 'SISEGO_COTIZADO', 'RUTAS_KMZ')),
    nombre_original          VARCHAR(255) NOT NULL,
    s3_bucket                VARCHAR(120) NOT NULL,
    s3_key                   VARCHAR(500) NOT NULL UNIQUE,
    content_type             VARCHAR(120) NOT NULL,
    tamano_bytes             BIGINT NOT NULL CHECK (tamano_bytes > 0 AND tamano_bytes <= 41943040),
    sha256_checksum          VARCHAR(64) NOT NULL,
    estado_escaneo           VARCHAR(20) NOT NULL DEFAULT 'CLEAN',
    fecha_carga              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    UNIQUE (id_cotizacion, tipo_adjunto)
);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_adjunto_cot_tipo
    ON fija.cotizacion_sisego_adjunto (id_cotizacion, tipo_adjunto);
```

### 8.2 Consulta SQL Consolidada de 29 Campos

```sql
SELECT
    c.codigo_cl,
    c.codigo_sisego,
    c.estado,
    CASE WHEN ft.flg_nodo_otro_operador THEN 'SI' ELSE 'NO' END AS nodo_otro_operador_flag,
    ft.nodo_otro_operador,
    ft.operador,
    d.tipo_diseno,
    ft.tipo_enlace,
    ft.acceso_cliente,
    ft.tendido_externo,
    d.duracion_dias AS duracion,
    ft.nombre_estudio,
    ft.tipo_cliente,
    ft.clasificacion,
    ft.nombre_ebc,
    mp.codigo_mdf || '-' || mp.descripcion_mdf AS nodo_principal,
    mr.codigo_mdf || '-' || mr.descripcion_mdf AS nodo_respaldo,
    d.facilidades_red,
    d.cantidad_cto AS cant_cto,
    CASE WHEN eb.id_estacion_base IS NOT NULL
         THEN eb.nombre_estacion || ' - ' || eb.codigo_unico
         ELSE NULL END AS nombre_estacion_codigo_unico,
    eb.tipo_estacion,
    d.metros_tendido_aereo AS metro_tendido_aereo,
    d.metros_tendido_subterraneo AS metro_tendido_subterraneo,
    d.metros_nueva_canalizacion AS metro_canalizacion,
    d.cant_camaras_nuevas,
    d.cant_postes_nuevos,
    d.cant_postes_apoyo,
    d.cant_apertura_camara,
    d.requiere_seia,
    d.requiere_aprob_mml_mtc,
    CASE WHEN d.flg_requiere_aprob_inc_pma THEN 'SI' ELSE 'NO' END AS requiere_aprob_inc,
    d.comentario
FROM fija.cotizacion_sisego c
INNER JOIN fija.cotizacion_sisego_ficha_tecnica ft ON ft.id_cotizacion = c.id_cotizacion
INNER JOIN fija.cotizacion_sisego_detalle d ON d.id_cotizacion = c.id_cotizacion
INNER JOIN fija.central_mdf mp ON mp.codigo_mdf = d.nodo_principal_codigo
LEFT JOIN fija.central_mdf mr ON mr.codigo_mdf = d.nodo_respaldo_codigo
LEFT JOIN fija.estacion_base eb ON eb.id_estacion_base = d.estacion_base_id
WHERE c.codigo_cl = :codigoCl;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    COTIZACION_SISEGO ||--|| COTIZACION_SISEGO_FICHA_TECNICA : "contiene datos sisego y otro operador"
    COTIZACION_SISEGO ||--|| COTIZACION_SISEGO_DETALLE : "contiene 17 campos formulario"
    COTIZACION_SISEGO ||--o{ COTIZACION_SISEGO_ADJUNTO : "almacena 3 sustentos S3"
    CENTRAL_MDF ||--o{ COTIZACION_SISEGO_DETALLE : "referencia nodo principal y respaldo"
    ESTACION_BASE ||--o{ COTIZACION_SISEGO_DETALLE : "asocia estacion EBC"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        varchar estado
    }

    COTIZACION_SISEGO_FICHA_TECNICA {
        bigint id_cotizacion PK
        boolean flg_nodo_otro_operador
        varchar nodo_otro_operador
        varchar operador
        varchar tipo_enlace
        varchar acceso_cliente
        varchar tendido_externo
        varchar nombre_estudio
        varchar tipo_cliente
        varchar clasificacion
        varchar nombre_ebc
    }

    COTIZACION_SISEGO_DETALLE {
        bigint id_detalle PK
        bigint id_cotizacion UK
        varchar nodo_principal_codigo FK
        varchar nodo_respaldo_codigo FK
        int estacion_base_id FK
        varchar facilidades_red
        int cantidad_cto
        numeric metros_tendido_aereo
        numeric metros_tendido_subterraneo
        numeric metros_nueva_canalizacion
        int cant_camaras_nuevas
        int cant_postes_nuevos
        int cant_postes_apoyo
        int cant_apertura_camara
        varchar requiere_seia
        varchar requiere_aprob_mml_mtc
        boolean flg_requiere_aprob_inc_pma
        int duracion_dias
        varchar tipo_diseno
        text comentario
    }

    COTIZACION_SISEGO_ADJUNTO {
        bigint id_adjunto PK
        bigint id_cotizacion FK
        varchar tipo_adjunto
        varchar nombre_original
        varchar s3_bucket
        varchar s3_key UK
        bigint tamano_bytes
        varchar sha256_checksum
        varchar estado_escaneo
    }

    CENTRAL_MDF {
        varchar codigo_mdf PK
        varchar descripcion_mdf
        varchar jefatura
    }

    ESTACION_BASE {
        int id_estacion_base PK
        varchar codigo_unico UK
        varchar nombre_estacion
        varchar tipo_estacion
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular 18 SPA (/getBandejaValidCotizacion)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)
    participant S3 as Amazon S3 (SSE-S3)

    Note over Gestor,DB: 1. Auditoría Técnica en Modal DETALLE COTIZACIÓN (29 Campos)
    Gestor->>UI: Clic en btnVerDetalle de la fila CL-487642
    UI->>UI: Activa spnDescargaZip y bloquea backdrop
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/validacion/CL-487642/detalle (JWT)
    GW->>MS: Valida JWT, Scope validate y claims ABAC (tipo_actor == TDP)
    alt Sesión caducada
        MS-->>UI: 401 Unauthorized (MSG-FIJ-791)
    else Usuario EECC o sin permiso (SOD-FIJ-001)
        MS-->>UI: 403 Forbidden (MSG-FIJ-792)
    else Gestor TDP Autorizado
        MS->>DB: SELECT consolidado (cotizacion + ficha_tecnica + detalle + mdf + estacion_base)
        DB-->>MS: 29 atributos técnicos + conteo de adjuntos
        MS-->>UI: 200 OK (DetalleCotizacionValidacionResponse)
        UI-->>Gestor: Abre mdlDetalleCotizacion (3 secciones solo lectura)
        Gestor->>UI: Clic en Cerrar (btnCerrarDetalle)
        UI->>UI: Cierra modal preservando filtros y paginación de HU-FIJ-037
    end

    Note over Gestor,S3: 2. Descarga Empaquetada de Evidencias (.zip)
    Gestor->>UI: Clic en btnDescargarZip de la fila CL-487642
    UI->>UI: Activa spnDescargaZip y deshabilita botón temporalmente
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/validacion/CL-487642/adjuntos-zip (JWT)
    GW->>MS: Valida JWT y SoD TDP (SOD-FIJ-001)
    MS->>DB: SELECT adjuntos activos (PERFIL, SISEGO_COTIZADO, RUTAS_KMZ)
    DB-->>MS: Lista de s3_bucket, s3_key, nombre_original, estado_escaneo
    MS->>S3: HeadObject para confirmar disponibilidad física de objetos
    alt Sin adjuntos registrados o no disponibles en S3
        MS-->>UI: 404 Not Found (MSG-FIJ-855)
        UI-->>Gestor: Despliega tstNotificacionAlerta con MSG-FIJ-855 manteniendo grilla
    else Adjuntos disponibles y limpios
        MS->>S3: GetObject streaming (PERFIL, SISEGO_COTIZADO, RUTAS_KMZ)
        S3-->>MS: Streams binarios cifrados SSE-S3
        MS-->>UI: 200 OK (application/zip via StreamingResponseBody)
        UI-->>Gestor: Descarga adjuntos_CL-487642.zip y desactiva spnDescargaZip
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST con SoD Exclusivo TDP y Streaming ZIP (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-sisego/validacion")
@RequiredArgsConstructor
@Validated
public class ValidacionDetalleAdjuntosController {

    private final ValidacionDetalleQueryService detalleQueryService;
    private final AdjuntosZipDownloadService adjuntosZipService;

    @GetMapping("/{codigoCl}/detalle")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<DetalleCotizacionValidacionResponse> obtenerDetalle(
            @PathVariable @Pattern(regexp = "^CL-\\d{4,10}$") String codigoCl) {

        return ResponseEntity.ok(detalleQueryService.consultarDetalle(codigoCl));
    }

    @GetMapping(value = "/{codigoCl}/adjuntos-zip", produces = "application/zip")
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') "
            + "and authentication.token.claims['custom:segmento'] == 'FIJA' "
            + "and authentication.token.claims['custom:tipo_actor'] == 'TDP'")
    public ResponseEntity<StreamingResponseBody> descargarAdjuntosZip(
            @PathVariable @Pattern(regexp = "^CL-\\d{4,10}$") String codigoCl) {

        List<AdjuntoVerificadoS3> adjuntos = adjuntosZipService.verificarAdjuntosDisponibles(codigoCl);
        StreamingResponseBody stream = outputStream -> adjuntosZipService.empaquetarZipEnStream(adjuntos, outputStream);

        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"adjuntos_" + codigoCl + ".zip\"")
                .header(HttpHeaders.CACHE_CONTROL, "no-store, no-cache, must-revalidate")
                .header("X-Content-Type-Options", "nosniff")
                .contentType(MediaType.parseMediaType("application/zip"))
                .body(stream);
    }
}
```

### 10.2 Consideraciones de Gobierno CoE

* **CoE Seguridad / OWASP API Top 10:** Doble barrera SoD (`SOD-FIJ-001`) en Angular (`*hasPermission`) y Spring Security (`@PreAuthorize` + claims `custom:tipo_actor == 'TDP'` y `custom:segmento == 'FIJA'`); sanitización de `ZipEntry` eliminando rutas relativas (`../`, `/`, `\`) para prevenir *Zip-Slip*; validación de `estado_escaneo != 'INFECTED'` antes de emitir binarios; cabeceras `Cache-Control: no-store` y `X-Content-Type-Options: nosniff`.
* **Gobierno de API — Gestión Multimedia (Doc. 21):** Empaquetado en streaming (`StreamingResponseBody` + `ZipOutputStream`) sobre Virtual Threads Java 21 para evitar picos de memoria ante paquetes de hasta `120 MB` (`3 × 40 MB`). En topologías con API Gateway REST limitado a `10 MB` de payload, desplegar la ruta `/adjuntos-zip` detrás de ALB/Ingress HTTP Streaming o habilitar redirección controlada a URL prefirmada S3 efímera (`<= 60 s`).
* **Gobierno de API — Contratos y Errores:** Rutas RESTful versionadas `/api/v1/...`, DTOs estrictamente `camelCase` y errores homogéneos RFC 7807 con códigos CoE (`SEC1001`, `SVC1013`, `SVC0003`, `SVC1006`, `SVR1000`).
* **CoE Observabilidad:** Trazabilidad distribuida OpenTelemetry (`X-Correlation-Id`), métricas Golden Signals y logs JSON estructurados con `traceId`, `codigoCl`, `userId`, `adjuntosCount` y `totalZipBytes`, sin registrar secretos ni contenido documental.

---

## 11. Quality Gates Técnicos

- [x] Consulta de los 29 campos ejecutada sobre Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`) con tolerancia probada a atributos `null` (`nodoOtroOperador`, `operador`, `nombreEbc`, `comentario`).
- [x] Prueba de seguridad SoD (`SOD-FIJ-001`) verificando que cualquier token con `custom:tipo_actor == "EECC"` recibe HTTP `403 Forbidden` (`MSG-FIJ-792`) en `/detalle` y `/adjuntos-zip`.
- [x] Prueba de descarga `.zip` verificando la inclusión íntegra de `PERFIL`, `SISEGO_COTIZADO` y `RUTAS_KMZ`, sanitización anti *Zip-Slip*, y retorno controlado `HTTP 404` (`MSG-FIJ-855`) cuando faltan adjuntos en BD o S3.
- [x] Prueba de consumo acotado de memoria en streaming `.zip` con 3 archivos de `40 MB` sin escritura en disco temporal.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
