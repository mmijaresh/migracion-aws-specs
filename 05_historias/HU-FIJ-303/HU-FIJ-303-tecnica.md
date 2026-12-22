---
id: "HU-FIJ-303"
title: "Especificación Técnica: Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-303 — Especificación Técnica: Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/reCoti` — `controllers/cf_cotizacion/C_registrar_cotizacion.php::getHistorico` (Permiso DB `114`, Padre `230`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-303.md](HU-FIJ-303.md) | [HU-FIJ-303-funcional.md](HU-FIJ-303-funcional.md)

---

## 1. Alcance General Técnico

Exponer y homologar dentro de `ms-fija-cotizacion` el endpoint de solo lectura `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` consumido por el modal **`Historial de acciones`** (`mdlHistorialAcciones`) desde **`REGISTRAR COTIZACION`** (`/reCoti`) y compartido con **`Consulta Cotización Red`** (`HU-FIJ-299`), garantizando:

1. **Consulta Inmutable de Solo Lectura (`@Transactional(readOnly = true)`):** Enrutamiento exclusivo hacia **Amazon Aurora PostgreSQL Reader Endpoint**, ordenando los eventos cronológicamente de forma descendente (`fecha_accion DESC, id_log DESC`) con marca temporal formateada en zona `America/Lima` bajo estándar 24 horas (`dd/MM/yyyy HH:mm:ss`, sin `AM/PM`).
2. **Homologación de Catálogo de Eventos con `COTIZADO` (TO-BE) (`RN-GLO-002`):** Exponer de forma íntegra las 4 columnas exactas (`fecha`, `usuario`, `accion`, `comentario`) incluyendo `ENVIO A EECC`, `ACTUALIZACION DE MONTO`, el nuevo evento TO-BE **`COTIZADO`** (asentado al pulsar `Guardar` en `HU-FIJ-300`), `DEVOLUCION DE COTIZACION`, `APROBACION DE COTIZACION`, `ENVIO DE COTIZACION` y `RECHAZO DE COTIZACION`.
3. **Enforcing ABAC Anti-IDOR en Servidor (`RN-GLO-001`):** Validación de scopes OAuth2/JWT de `/reCoti` (`SCOPE_fija:registro_cotizacion_red:write`, `SCOPE_fija:eecc_registro_cotizacion_red:write`, `SCOPE_fija:admin:soporte`, además de los scopes de lectura de `HU-FIJ-299`) y contraste obligatorio de `cotizacion_red.id_empresa_colab == jwt.getClaim("custom:eecc_id")` cuando `custom:tipo_actor == "EECC"`, bloqueando con `HTTP 403 Forbidden` (`MSG-GLO-002`) cualquier intento de lectura sobre un ItemPlan de otra contrata.
4. **Componente Angular Reutilizable (`MatDialog` + Signals):** Un único componente modal compartido entre `/reCoti` (`HU-FIJ-303`) y `/bandejaCotizacionRed` (`HU-FIJ-299`) que preserva íntegramente el estado de la grilla `HU-FIJ-040` al abrir y cerrar, manejando errores de red con `MSG-FIJ-076` y listas vacías con la fila informativa `"Sin registros"`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion` sobre Eclipse Temurin 21 distroless (Spring Boot 3.3+ / Java 21 LTS, Virtual Threads habilitados). |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 / OIDC (Cognito / IdP corporativo), rate limiting por usuario/cliente y propagación de `X-Correlation-Id`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Lecturas `@Transactional(readOnly = true)` sobre *Read Replica* consultando `fija.cotizacion_red` y `fija.log_cotizacion_red` con índice compuesto `(itemplan, fecha_accion DESC, id_log DESC)`. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**. Consulta el historial persistido transaccionalmente y sincronizado vía patrón Outbox en `telecom.fija.cotizacion-red.eventos.v1` (`com.telecom.fija.cotizacion_red.cotizado`, derivación `ENVIO A EECC`, actualizaciones de monto y dictámenes de validación) con tópico de descarte `telecom.fija.cotizacion-red.eventos.v1.dlt`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Trazas distribuidas (`X-Correlation-Id`, `traceId`) y métricas Micrometer (`fija.cotizacion_red.historial.latencia`, `fija.cotizacion_red.historial.errores`, `fija.cotizacion_red.historial.abac_denegado`). |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Virtual Threads Spring Boot 3 | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer conectividad DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad de llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza las trazas y errores bajo la premisa `{Servicio}: code--> {code}:message->{message}` encapsulada en RFC 7807 (`application/problem+json`):

1. **Seguridad OAuth2 y Aislamiento ABAC (`RN-GLO-001`):**
   * `AuthFilter: code--> MSG-GLO-001:message->Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.` (`HTTP 401 Unauthorized`)
   * `SecurityGuard: code--> MSG-GLO-002:message->Acceso denegado. No dispone de los privilegios requeridos para esta operación.` (`HTTP 403 Forbidden` — aplica por ausencia de scope autorizado o cuando `custom:tipo_actor == "EECC"` intenta consultar un `itemplan` con `id_empresa_colab != custom:eecc_id`).
2. **Validación de Entrada y Existencia del Expediente:**
   * Valida formato corporativo de `itemplan` (`^[0-9]{2}-[0-9]{10}$`). Si es inválido o vacío retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Si el `itemplan` no existe en `fija.cotizacion_red`, retorna `HTTP 404 Not Found` (`MSG-FIJ-001`).
3. **Recuperación de Bitácora Cronológica (`RN-GLO-002`):**
   * Ejecuta consulta de solo lectura sobre `fija.log_cotizacion_red` ordenada por `fecha_accion DESC, id_log DESC`, formateando `fecha` en zona `America/Lima` (`dd/MM/yyyy HH:mm:ss`).
   * Si la obra existe pero no posee movimientos previos, retorna `HTTP 200 OK` con `totalMovimientos: 0` y `movimientos: []` (el frontend renderiza la fila neutral `"Sin registros"`).
   * Ante timeout, fallo de conexión DB o excepción no controlada: `HistorialCotizacionService: code--> MSG-FIJ-076:message->No se pudo obtener el historial.` (`HTTP 500 Internal Server Error` RFC 7807).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scopes Requeridos (Homologado `/reCoti` + `/bandejaCotizacionRed`) | Parámetros Path / Headers | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-red/{itemplan}/historial` | `fija:registro_cotizacion_red:write`, `fija:eecc_registro_cotizacion_red:write`, `fija:admin:soporte` *(y scopes de lectura de `HU-FIJ-299`: `fija:consulta_cotizacion_red:read`, `fija:eecc_consulta_cotizacion_red:read`)* | Path: `itemplan` (`String`, patrón `^[0-9]{2}-[0-9]{10}$`, ej. `26-1384871482`); Headers: `Authorization: Bearer <jwt>`, `X-Correlation-Id` | `200 OK` (`HistorialCotizacionRedResponse`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Bitácora con Evento TO-BE `COTIZADO` y Valores Reales Corroborados

```json
{
  "itemplan": "26-1384871482",
  "situacionActual": "CON EVIDENCIA",
  "totalMovimientos": 3,
  "movimientos": [
    {
      "fecha": "17/11/2026 14:12:09",
      "usuario": "CARLOS MENDOZA LOPEZ",
      "accion": "COTIZADO",
      "comentario": "Cotizacion registrada por partidas (MO: 29521.12, MAT: 0.00, TOTAL: 29521.12) con evidencia adjunta."
    },
    {
      "fecha": "17/11/2026 13:50:37",
      "usuario": "JOSE GARAYCOCHEA GARAYCOCHEA",
      "accion": "ENVIO A EECC",
      "comentario": "Se cambio la cotizacion a EECC."
    },
    {
      "fecha": "17/11/2026 13:50:37",
      "usuario": "JOSE GARAYCOCHEA GARAYCOCHEA",
      "accion": "ACTUALIZACION DE MONTO",
      "comentario": "Actualizacion de monto MO/MAT y duracion."
    }
  ]
}
```

### 6.2 Respuesta `400 Bad Request` — Identificador `itemplan` Malformado (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-itemplan",
  "title": "Identificador de ItemPlan inválido",
  "status": 400,
  "detail": "El parámetro 'itemplan' no cumple el formato corporativo esperado (XX-XXXXXXXXXX).",
  "instance": "/api/v1/fija/cotizaciones-red/INVALIDO/historial",
  "code": "ERR-FIJ-400",
  "timestamp": "2026-12-21T17:45:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Caducada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/historial",
  "code": "MSG-GLO-001",
  "timestamp": "2026-12-21T17:45:05Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Sin Scope o Acceso Cruzado entre EECC (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado. No dispone de los privilegios requeridos para esta operación.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/historial",
  "code": "MSG-GLO-002",
  "timestamp": "2026-12-21T17:45:10Z"
}
```

### 6.5 Respuesta `404 Not Found` — ItemPlan Inexistente (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/itemplan-not-found",
  "title": "ItemPlan no encontrado",
  "status": 404,
  "detail": "El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.",
  "instance": "/api/v1/fija/cotizaciones-red/26-9999999999/historial",
  "code": "MSG-FIJ-001",
  "timestamp": "2026-12-21T17:45:15Z"
}
```

### 6.6 Respuesta `500 Internal Server Error` — Fallo al Recuperar Historial (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/history-fetch-error",
  "title": "Error al obtener el historial de acciones",
  "status": 500,
  "detail": "No se pudo obtener el historial.",
  "instance": "/api/v1/fija/cotizaciones-red/26-1384871482/historial",
  "code": "MSG-FIJ-076",
  "timestamp": "2026-12-21T17:45:20Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Registro Cotización Red (`HU-FIJ-300`, `HU-FIJ-301`, `HU-FIJ-302`) → Aurora Writer + Kafka** | Alimentación previa | Transacción local + *Transactional Outbox* → `telecom.fija.cotizacion-red.eventos.v1` | Asienta inmutablemente en `fija.log_cotizacion_red` los eventos `ACTUALIZACION DE MONTO`, `ENVIO A EECC`, **`COTIZADO` (TO-BE)** y `ENVIO DE COTIZACION`, propagándolos vía MSK hacia proyecciones de consulta. |
| **Validar Cotización Red (`/valCoti`) → Aurora Writer + Kafka** | Alimentación previa | Transacción local + Kafka `telecom.fija.cotizacion-red.dictaminada.v1` | Inserta `DEVOLUCION DE COTIZACION` (con motivo íntegro visible en `/reCoti` al retornar la obra a `DEVUELTO`), `APROBACION DE COTIZACION` y `RECHAZO DE COTIZACION`. |
| **Aurora PostgreSQL Reader → `ms-fija-cotizacion` → Angular SPA** | Lectura síncrona | `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` (`@Transactional(readOnly = true)`) | Consulta directa sobre *Read Replica* ordenada por `fecha_accion DESC, id_log DESC`, con enforcing ABAC `custom:eecc_id` y entrega JSON de las 4 columnas exactas para `mdlHistorialAcciones`. |
| **Amazon S3** | No aplica | N/A | Esta historia no descarga ni escribe objetos binarios en S3 (la descarga ZIP de evidencias pertenece a `HU-FIJ-299`). |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados (Homologado con `HU-FIJ-299` y `HU-FIJ-300`)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_red (
    id_cotizacion_red       BIGSERIAL PRIMARY KEY,
    itemplan                VARCHAR(20) NOT NULL UNIQUE REFERENCES fija.planobra(itemplan),
    id_empresa_colab        INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    estado_plan             VARCHAR(30) NOT NULL DEFAULT 'PRE_REGISTRO',
    etapa_actual            SMALLINT NOT NULL DEFAULT 1
        CHECK (etapa_actual IN (1, 2, 3, 4)),
    custodia_actual         VARCHAR(10) NOT NULL DEFAULT 'TDP'
        CHECK (custodia_actual IN ('TDP', 'EECC')),
    situacion               VARCHAR(30) NOT NULL DEFAULT 'SIN_EVIDENCIA'
        CHECK (situacion IN (
            'SIN_EVIDENCIA', 'CON_EVIDENCIA', 'DEVUELTO',
            'PENDIENTE_APROBACION', 'APROBADO', 'RECHAZADO'
        )),
    monto_mo                NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_mat               NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    monto_total             NUMERIC(14,2) GENERATED ALWAYS AS (monto_mo + monto_mat) STORED,
    fecha_creacion          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    fecha_modificacion      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Bitácora cronológica inmutable homologada entre /reCoti (HU-FIJ-303) y /bandejaCotizacionRed (HU-FIJ-299)
CREATE TABLE IF NOT EXISTS fija.log_cotizacion_red (
    id_log                  BIGSERIAL PRIMARY KEY,
    id_cotizacion_red       BIGINT NOT NULL REFERENCES fija.cotizacion_red(id_cotizacion_red),
    itemplan                VARCHAR(20) NOT NULL,
    accion                  VARCHAR(40) NOT NULL
        CHECK (accion IN (
            'ACTUALIZACION DE MONTO',
            'ENVIO A EECC',
            'COTIZADO',
            'ENVIO DE COTIZACION',
            'DEVOLUCION DE COTIZACION',
            'APROBACION DE COTIZACION',
            'RECHAZO DE COTIZACION'
        )),
    tipo_actor              VARCHAR(10) NOT NULL CHECK (tipo_actor IN ('TDP', 'EECC')),
    usuario_nombre          VARCHAR(120) NOT NULL,
    comentario              TEXT NULL,
    fecha_accion            TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_log_cot_red_itemplan_fecha_desc
    ON fija.log_cotizacion_red (itemplan, fecha_accion DESC, id_log DESC);

CREATE INDEX IF NOT EXISTS idx_cot_red_itemplan_eecc
    ON fija.cotizacion_red (itemplan, id_empresa_colab);
```

### 8.2 Consulta SQL Base (Aurora Reader — Ordenamiento 24h Descendente)

```sql
SELECT
    TO_CHAR(l.fecha_accion AT TIME ZONE 'America/Lima', 'DD/MM/YYYY HH24:MI:SS') AS fecha,
    l.usuario_nombre AS usuario,
    l.accion,
    COALESCE(l.comentario, '') AS comentario
FROM fija.log_cotizacion_red l
INNER JOIN fija.cotizacion_red cr ON cr.id_cotizacion_red = l.id_cotizacion_red
WHERE cr.itemplan = :itemplan
  AND (:eeccId IS NULL OR cr.id_empresa_colab = :eeccId)
ORDER BY l.fecha_accion DESC, l.id_log DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_RED : "asigna contrata"
    PLANOBRA ||--|| COTIZACION_RED : "registra cotizacion"
    COTIZACION_RED ||--o{ LOG_COTIZACION_RED : "audita acciones"

    COTIZACION_RED {
        bigint id_cotizacion_red PK
        varchar itemplan UK
        int id_empresa_colab FK
        varchar estado_plan
        smallint etapa_actual
        varchar custodia_actual
        varchar situacion
        numeric monto_mo
        numeric monto_mat
        numeric monto_total
        timestamptz fecha_modificacion
    }

    LOG_COTIZACION_RED {
        bigint id_log PK
        bigint id_cotizacion_red FK
        varchar itemplan
        varchar accion
        varchar tipo_actor
        varchar usuario_nombre
        text comentario
        timestamptz fecha_accion
    }

    PLANOBRA {
        varchar itemplan PK
        varchar estado_plan
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP (14 perfiles) / Usuario EECC
    participant UI as Angular 18 SPA (/reCoti)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Pulsa btnVerHistorial en columna HISTORIAL (ItemPlan 26-1384871482)
    UI->>UI: Activa spnCargaHistorial
    UI->>GW: GET /api/v1/fija/cotizaciones-red/26-1384871482/historial (Bearer JWT)
    GW->>GW: Valida firma JWT, expiración y tasa WAF
    alt Token expirado o inválido
        GW-->>UI: 401 Unauthorized (MSG-GLO-001)
        UI-->>User: Redirige a autenticación con MSG-GLO-001
    else Token válido
        GW->>MS: Forward autenticado con X-Correlation-Id y claims ABAC
        MS->>MS: Evalúa @PreAuthorize (scopes /reCoti o /bandejaCotizacionRed) y formato itemplan
        MS->>DB: SELECT cotizacion_red (id_cotizacion_red, id_empresa_colab, situacion) [readOnly]
        alt Usuario EECC intenta consultar ItemPlan de otra contrata
            MS-->>GW: 403 Forbidden RFC 7807 (MSG-GLO-002)
            GW-->>UI: 403 Forbidden
            UI-->>User: Oculta spinner y muestra toast MSG-GLO-002
        else Acceso autorizado (TDP o EECC propietaria)
            MS->>DB: SELECT log_cotizacion_red ORDER BY fecha_accion DESC, id_log DESC [readOnly]
            alt Fallo técnico DB o timeout
                DB--xMS: DataAccessException
                MS-->>UI: 500 Internal Server Error RFC 7807 (MSG-FIJ-076)
                UI-->>User: Toast MSG-FIJ-076 sin bloquear grilla principal
            else Consulta exitosa
                DB-->>MS: Lista cronológica 4 columnas (incl. COTIZADO TO-BE, ENVIO A EECC, ACTUALIZACION DE MONTO)
                MS-->>UI: 200 OK (HistorialCotizacionRedResponse)
                UI->>UI: Oculta spnCargaHistorial y abre mdlHistorialAcciones (MatDialog compartido)
                UI-->>User: Muestra tabla 4 columnas (FECHA 24h, USUARIO, ACCIÓN, COMENTARIO)
                User->>UI: Pulsa control X (btnCerrarHistorial)
                UI-->>User: Cierra modal conservando filtros y paginación activos de HU-FIJ-040
            end
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST Homologado con Enforcing ABAC (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-red")
@RequiredArgsConstructor
public class HistorialCotizacionRedController {

    private final HistorialCotizacionRedQueryService historialService;

    @GetMapping("/{itemplan}/historial")
    @PreAuthorize("hasAnyAuthority("
            + "'SCOPE_fija:registro_cotizacion_red:write',"
            + "'SCOPE_fija:eecc_registro_cotizacion_red:write',"
            + "'SCOPE_fija:consulta_cotizacion_red:read',"
            + "'SCOPE_fija:eecc_consulta_cotizacion_red:read',"
            + "'SCOPE_fija:admin:soporte')")
    public ResponseEntity<HistorialCotizacionRedResponse> obtenerHistorial(
            @PathVariable @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$") String itemplan,
            @AuthenticationPrincipal Jwt jwt) {

        boolean isEecc = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"));
        Long effectiveEeccId = isEecc ? jwt.getClaim("custom:eecc_id") : null;

        return ResponseEntity.ok(
                historialService.obtenerHistorialDescendente(itemplan, effectiveEeccId));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE

* **CoE Seguridad / DevSecOps:** Enforcing ABAC obligatorio de `custom:eecc_id` en servidor verificando propiedad de `fija.cotizacion_red` antes de devolver filas de `fija.log_cotizacion_red` (mitigación IDOR sobre `{itemplan}`); validación de formato por expresión regular y ausencia total de SQL dinámico concatenado.
* **Gobierno de API / Genesis:** Contrato REST versionado `/api/v1/fija/cotizaciones-red/{itemplan}/historial` reutilizado entre `/reCoti` (`HU-FIJ-303`) y `/bandejaCotizacionRed` (`HU-FIJ-299`), evitando endpoints duplicados; atributos JSON estrictamente en `camelCase` y errores estandarizados en RFC 7807 (`application/problem+json`).
* **CoE Observabilidad:** Logs estructurados JSON correlacionados mediante `X-Correlation-Id` y `traceId` registrando `itemplan`, `actorType`, `eeccId`, `totalMovimientos` y `latencyMs`, sin volcar tokens ni datos personales sensibles.
* **CoE Frontend (Angular 18+):** Componente `HistorialAccionesDialogComponent` (`MatDialog` + Angular Signals) compartido en librería de dominio `cotizacion` entre `HU-FIJ-303` y `HU-FIJ-299`, inmutable y desacoplado del estado de filtros de `HU-FIJ-040`.

---

## 11. Quality Gates Técnicos

- [x] Consulta ejecutada exclusivamente sobre Amazon Aurora PostgreSQL Reader Endpoint (`@Transactional(readOnly = true)`), sin mutaciones en base de datos ni en S3.
- [x] Prueba de seguridad ABAC validando `HTTP 403 Forbidden` (`MSG-GLO-002`) cuando un usuario EECC intenta invocar `/historial` sobre un `itemplan` perteneciente a otra contrata.
- [x] Prueba de contrato verificando la homologación exacta con `HU-FIJ-299`, el orden descendente (`fecha_accion DESC, id_log DESC`), el formato horario 24h `dd/MM/yyyy HH:mm:ss` y la inclusión del evento TO-BE `COTIZADO` (`HU-FIJ-300`).
- [x] Prueba de resiliencia verificando `HTTP 500` RFC 7807 (`MSG-FIJ-076`) ante falla de base de datos y manejo de lista vacía (`totalMovimientos: 0` → `"Sin registros"`).
- [x] Cobertura unitaria e integración $\ge 85\%$ y 0 vulnerabilidades críticas o altas en SonarQube / SAST.
