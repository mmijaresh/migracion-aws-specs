---
id: "HU-FIJ-310"
title: "Especificación Técnica: Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-310 — Especificación Técnica: Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getConsultaCotizacionInd` (Permiso DB `185`, Padre `230`, controlador `cf_cotizacion/C_consulta_cotizacion_individual::getLogCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-310.md](HU-FIJ-310.md) | [HU-FIJ-310-funcional.md](HU-FIJ-310-funcional.md)

---

## 1. Alcance General Técnico

Implementar en `ms-fija-cotizacion` el endpoint de lectura cronológica ascendente para el modal **`LOG COTIZACIÓN`** (7 columnas) en `CONSULTA SISEGO`, garantizando:

1. **Seguridad OAuth2 + ABAC Anti-IDOR (`RN-GLO-001`, `RN-FIJ-017`):** API Gateway y `@PreAuthorize` exigen `custom:segmento == "FIJA"` y scope `SCOPE_fija:consulta_sisego:read` / `SCOPE_fija:admin:soporte` (TDP) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC). Cuando `custom:tipo_actor == "EECC"`, el servicio verifica obligatoriamente en `fija.cotizacion_sisego` que `id_empresa_colab == custom:eecc_id`; ante discrepancia retorna `HTTP 403 Forbidden` (`MSG-FIJ-852`).
2. **Consulta Cronológica Indexada (`RN-FIJ-013`):** Ejecuta lectura `@Transactional(readOnly = true)` sobre Amazon Aurora Reader consultando `fija.log_cotizacion_ind` con `ORDER BY fecha_registro ASC, id_log ASC` (usando índice compuesto) y calculando o exponiendo `fecha_anterior` cuando aplica, tolerando nulos en `estado`, `usuario_edito`, `fecha_anterior` y `comentario`.
3. **Inmutabilidad Append-Only:** No se expone ninguna operación de modificación o borrado sobre `fija.log_cotizacion_ind`.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | `ms-fija-cotizacion` (Spring Boot 3.3+, Java 21 LTS Virtual Threads), HPA por latencia `p95`. |
| **API Gateway** | Amazon API Gateway + AWS WAF | TLS 1.3, validación JWT Cognito/IdP y rate limiting por usuario. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x | *Reader Endpoint* (`@Transactional(readOnly = true)`), índice compuesto `(codigo_cl, fecha_registro ASC)` en `fija.log_cotizacion_ind`. |
| **Mensajería Kafka** | Amazon MSK (Consumidor indirecto) | Operación 100% de lectura; la tabla de log es poblada por eventos previos (`SISEGO WEB`, envío EECC, confirmación/rechazo TDP). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId` y métrica `fija.consulta_sisego.log.duracion`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Proceso JVM / Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Todas las excepciones se serializan en RFC 7807 (`application/problem+json`) bajo la premisa `{Servicio}: code--> {code}:message->{message}`:

1. **Seguridad y ABAC EECC (`RN-GLO-001`, `RN-FIJ-017`):**
   * `AuthFilter: code--> MSG-FIJ-851:message->Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones.` (`HTTP 401 Unauthorized`)
   * `ConsultaSisegoSecurityGuard: code--> MSG-FIJ-852:message->Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego.` (`HTTP 403 Forbidden`)
2. **Consulta Cronológica (`GET .../consulta/{codigoCl}/log`):**
   * Valida formato `codigoCl` (`^CL-\d{4,10}$` -> `400` si es inválido) y existencia en `fija.cotizacion_sisego` (`404` si no existe).
   * Verifica propiedad ABAC (`custom:eecc_id`) cuando el actor es EECC.
   * Retorna `200 OK` con `movimientos` ordenados ascendentemente (`ORDER BY fecha_registro ASC, id_log ASC`) y las 7 columnas exactas (`codigo`, `estado`, `usuario`, `fecha`, `usuarioEdito`, `fechaAnterior`, `comentario`).
3. **Fallo Técnico de Consulta:**
   * `ConsultaSisegoLogService: code--> MSG-FIJ-856:message->Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/log` | `fija:consulta_sisego:read`, `fija:admin:soporte` (TDP) o `fija:eecc_consulta_sisego:read` (EECC) | Path: `codigoCl` (`String`, patrón `^CL-\d{4,10}$`, obligatorio) | `200 OK` (`LogCotizacionResponseDto` con `List<LogCotizacionItemDto>`) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Bitácora Cronológica Ascendente (7 Columnas)

```json
{
  "codigoCl": "CL-387494",
  "totalMovimientos": 3,
  "movimientos": [
    {
      "codigo": "CL-387494",
      "estado": "SISEGO SOLICITA COTIZACIÓN",
      "usuario": "SISEGO WEB",
      "fecha": "2026-11-19 16:53:56",
      "usuarioEdito": null,
      "fechaAnterior": null,
      "comentario": null
    },
    {
      "codigo": "CL-387494",
      "estado": "SE ENVIO COTIZACIÓN",
      "usuario": "CHRISTIAN DEIMIS GUTIERREZ",
      "fecha": "2026-11-23 10:15:12",
      "usuarioEdito": null,
      "fechaAnterior": "2026-11-19 16:53:56",
      "comentario": "Cotización validada y remitida a Sisego Web"
    },
    {
      "codigo": "CL-387494",
      "estado": null,
      "usuario": "SISEGO WEB",
      "fecha": "2026-11-23 11:02:44",
      "usuarioEdito": null,
      "fechaAnterior": "2026-11-23 10:15:12",
      "comentario": null
    }
  ]
}
```

### 6.2 Errores RFC 7807 (`403`, `500`)

```json
// 403 Forbidden (Anti-IDOR EECC — MSG-FIJ-852)
{
  "type": "https://api.integratel.pe/errors/acceso-denegado",
  "title": "Acceso denegado",
  "status": 403,
  "code": "MSG-FIJ-852",
  "detail": "Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."
}

// 500 Internal Server Error (MSG-FIJ-856)
{
  "type": "https://api.integratel.pe/errors/error-consulta-log",
  "title": "Error al consultar log cronológico",
  "status": 500,
  "code": "MSG-FIJ-856",
  "detail": "Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."
}
```

---

## 7. Matriz de Sincronización (Aurora PostgreSQL / Bitácora Inmutable)

| Fuente / Tabla | Rol en `HU-FIJ-310` | Modo de Acceso | Observaciones |
| :--- | :--- | :---: | :--- |
| `fija.cotizacion_sisego` | Verificación de existencia y propiedad `id_empresa_colab` (ABAC) | Reader (`readOnly = true`) | Bloquea IDOR en perfiles EECC. |
| `fija.log_cotizacion_ind` | Fuente append-only de los 7 campos cronológicos | Reader (`ORDER BY fecha_registro ASC`) | Lectura indexada de baja latencia (`< 150 ms`). |

---

## 8. Modelo de Datos PostgreSQL Aurora (DDL y ERD Mermaid)

### 8.1 DDL de Bitácora Inmutable (PostgreSQL 16.x — Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.log_cotizacion_ind (
    id_log           BIGSERIAL PRIMARY KEY,
    codigo_cl        VARCHAR(20) NOT NULL REFERENCES fija.cotizacion_sisego(codigo_cl),
    estado           VARCHAR(80),
    usuario          VARCHAR(120) NOT NULL,
    fecha_registro   TIMESTAMPTZ NOT NULL,
    usuario_edito    VARCHAR(120),
    fecha_anterior   TIMESTAMPTZ,
    comentario       TEXT
);

CREATE INDEX IF NOT EXISTS idx_log_cot_ind_cl_fecha
    ON fija.log_cotizacion_ind (codigo_cl, fecha_registro ASC, id_log ASC);
```

### 8.2 Diagrama Entidad-Relación (ERD Mermaid)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "asigna contrata"
    COTIZACION_SISEGO ||--o{ LOG_COTIZACION_IND : "registra hitos cronologicos"

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }
    COTIZACION_SISEGO {
        varchar codigo_cl PK
        varchar itemplan
        int id_empresa_colab FK
        varchar estado
    }
    LOG_COTIZACION_IND {
        bigint id_log PK
        varchar codigo_cl FK
        varchar estado
        varchar usuario
        timestamp fecha_registro
        varchar usuario_edito
        timestamp fecha_anterior
        text comentario
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP / Usuario EECC
    participant UI as Angular 18 SPA (CONSULTA SISEGO)
    participant GW as AWS API Gateway
    participant MS as ms-fija-cotizacion
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Clic en btnVerLogCotizacion sobre CL-387494
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/consulta/CL-387494/log (JWT)
    GW->>MS: Valida JWT, Scope y custom:segmento == FIJA
    MS->>DB: SELECT id_empresa_colab FROM fija.cotizacion_sisego WHERE codigo_cl = 'CL-387494'
    alt Usuario EECC y id_empresa_colab != custom:eecc_id
        MS-->>UI: 403 Forbidden (MSG-FIJ-852)
    else Autorizado (TDP o misma EECC)
        MS->>DB: SELECT 7 columnas FROM fija.log_cotizacion_ind ORDER BY fecha_registro ASC
        DB-->>MS: Lista cronológica ascendente
        MS-->>UI: 200 OK (LogCotizacionResponseDto)
        UI-->>User: Renderiza modal LOG COTIZACIÓN (7 columnas) -> X / Cerrar
    end
```

---

## 10. Consideraciones de Gobernanza CoE

* **CoE Seguridad:** Verificación anti-IDOR obligatoria sobre `custom:eecc_id`; inmutabilidad *append-only* a nivel de roles de base de datos para la bitácora; escape seguro de `comentario` contra XSS.
* **Gobierno API:** Contrato RESTful `/api/v1/.../log`, camelCase JSON y RFC 7807.
* **CoE Observabilidad:** Trazas OpenTelemetry con `X-Correlation-Id` y alertas sobre latencias `p95 > 150 ms`.

---

## 11. Quality Gates Técnicos y Control de Cambios

### 11.1 Checklist de Calidad Técnica
- [x] Endpoint `GET .../consulta/{codigoCl}/log` con los 7 campos exactos (`codigo`, `estado`, `usuario`, `fecha`, `usuarioEdito`, `fechaAnterior`, `comentario`).
- [x] Índice compuesto `(codigo_cl, fecha_registro ASC, id_log ASC)` y control ABAC anti-IDOR.
- [x] ERD y Diagrama de Secuencia E2E en Mermaid nativo validados.
- [x] Cero rutas absolutas en enlaces.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Arquitecto Docs-as-Code) | Generación inicial oficial de la especificación técnica `HU-FIJ-310` alineada a `ms-fija-cotizacion`, Aurora PostgreSQL Reader y lineamientos CoE. |
