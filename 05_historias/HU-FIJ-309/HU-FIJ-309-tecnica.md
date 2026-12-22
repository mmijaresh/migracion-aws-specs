---
id: "HU-FIJ-309"
title: "Especificación Técnica: Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO"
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
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-309 — Especificación Técnica: Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getConsultaCotizacionInd` (Permiso DB `185`, Padre `230`, controlador `cf_cotizacion/C_consulta_cotizacion_individual::getDetalleCotizacion`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-309.md](HU-FIJ-309.md) | [HU-FIJ-309-funcional.md](HU-FIJ-309-funcional.md)

---

## 1. Alcance General Técnico

Implementar en `ms-fija-cotizacion` el endpoint de lectura optimizada de la ficha técnica ampliada de 33 campos agrupados en 4 bloques (`CENTRAL OTRO OPERADOR`, `DATOS SISEGO`, `DATOS FORMULARIO COTIZACIÓN` y `Datos Extra`) para el modal `DETALLE COTIZACIÓN` de `CONSULTA SISEGO`, garantizando:

1. **Acceso Dual OAuth2 + ABAC Anti-IDOR (`RN-GLO-001`, `RN-FIJ-017`):** API Gateway y `@PreAuthorize` validan `custom:segmento == "FIJA"` y scope `SCOPE_fija:consulta_sisego:read` / `SCOPE_fija:admin:soporte` (TDP) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC). Cuando `custom:tipo_actor == "EECC"`, el servicio contrasta obligatoriamente `cotizacion.id_empresa_colab == jwt.custom:eecc_id`; ante discrepancia retorna `HTTP 403 Forbidden` (`MSG-FIJ-852`).
2. **Lectura Consolidada en Aurora Reader (`@Transactional(readOnly = true)`):** Una sola consulta indexada por `codigo_cl` une `fija.cotizacion_sisego`, `fija.cotizacion_analisis` (campos de `Datos Extra`) y `fija.empresacolab`, devolviendo `null` limpio en atributos aún no poblados (ej. estado `PDT COTIZACIÓN`) sin arrojar `NullPointerException`.
3. **Reutilización Modular Frontend (Angular 18+):** El componente `DetalleCotizacionAmpliadoDialogComponent` compone el visor base de 3 secciones (`HU-FIJ-297`) más el panel condicional `pnlDatosExtra` (4 campos), gestionado con Angular Signals.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | `ms-fija-cotizacion` (Spring Boot 3.3+, Java 21 LTS Virtual Threads), HPA por latencia `p95`. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT Cognito/IdP y rate limiting por usuario. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x | *Reader Endpoint* (`@Transactional(readOnly = true)`), índice único por `codigo_cl` en `fija.cotizacion_sisego` y FK en `fija.cotizacion_analisis`. |
| **Mensajería Kafka** | Amazon MSK (Sin publicación) | Consulta pura de solo lectura; lee estado sincronizado previamente por eventos de solicitud y cotización Sisego. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, métrica `fija.consulta_sisego.detalle.duracion` y conteo de rechazos ABAC `403`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM / Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Todas las excepciones se serializan en RFC 7807 (`application/problem+json`) bajo la premisa `{Servicio}: code--> {code}:message->{message}`:

1. **Seguridad y ABAC EECC (`RN-GLO-001`, `RN-FIJ-017`):**
   * `AuthFilter: code--> MSG-FIJ-851:message->Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones.` (`HTTP 401 Unauthorized`)
   * `ConsultaSisegoSecurityGuard: code--> MSG-FIJ-852:message->Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego.` (`HTTP 403 Forbidden`, incluye validación anti-IDOR de `custom:eecc_id` para usuarios EECC).
2. **Validación de Formato y Existencia (`GET .../consulta/{codigoCl}/detalle`):**
   * Valida formato de `codigoCl` (`^CL-\d{4,10}$`); si es inválido retorna `HTTP 400 Bad Request` (`ERR-FIJ-400`).
   * Si el `codigoCl` no existe en `fija.cotizacion_sisego`, retorna `HTTP 404 Not Found` (`ERR-FIJ-404`).
   * Si existe y pasa ABAC, mapea los 33 campos agrupados en 4 DTOs anidados (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`, `datosExtra`) con `HTTP 200 OK`.
3. **Fallo Técnico de Consulta:**
   * `ConsultaSisegoDetalleService: code--> MSG-FIJ-856:message->Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/detalle` | `fija:consulta_sisego:read`, `fija:admin:soporte` (TDP) o `fija:eecc_consulta_sisego:read` (EECC) | Path: `codigoCl` (`String`, patrón `^CL-\d{4,10}$`, obligatorio) | `200 OK` (`DetalleCotizacionAmpliadoDto` — 4 secciones / 33 campos) |

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 404, 500)

### 6.1 Respuesta `200 OK` — Ficha Técnica Ampliada (33 Campos en 4 Secciones)

```json
{
  "codigoCl": "CL-484223",
  "estado": "APROBADO",
  "centralOtroOperador": {
    "nodoOtroOperadorFlag": "NO",
    "nodoOtroOperador": null
  },
  "datosSisego": {
    "operador": "INTEGRATEL",
    "tipoDiseno": "UM Edificio",
    "tipoEnlace": "TDP - CLIENTE",
    "accesoCliente": "AEREO",
    "tendidoExterno": "MIXTO",
    "duracionDias": 105,
    "nombreEstudio": "ESTUDIO FO PRINCIPAL",
    "tipoCliente": "EDIFICIO MONOCLIENTE",
    "clasificacion": "ESTUDIO ESPECIAL GRIS",
    "nombreEbc": null
  },
  "datosFormularioCotizacion": {
    "nodoPrincipal": "CANT-CANTA",
    "nodoRespaldo": null,
    "facilidadesRed": "CANT",
    "cantidadCto": 1,
    "nombreEstacionCodigoUnico": "NO ENCONTRADO",
    "tipoEstacion": "MDF",
    "metrosTendidoAereo": 180.00,
    "metrosTendidoSubterraneo": 45.00,
    "metrosCanalizacion": 20.00,
    "cantidadCamarasNuevas": 1,
    "cantidadPostesNuevos": 2,
    "cantidadPostesApoyo": 4,
    "cantidadAperturaCamara": 2,
    "requiereSeia": "NO",
    "requiereAprobMmlMtc": "NO",
    "requiereAprobInc": "NO",
    "comentario": "Acometida aérea verificada en campo"
  },
  "datosExtra": {
    "distanciaMarcada": "225.40 m",
    "usaViasMetropolitanas": "NO",
    "enviadoBandejaContrata": "SI",
    "detallesTipoRedDiseno": "FTTH / GPON Corporativo"
  }
}
```

### 6.2 Errores RFC 7807 (`401`, `403`, `404`, `500`)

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
  "type": "https://api.integratel.pe/errors/error-consulta-detalle",
  "title": "Error al consultar detalle",
  "status": 500,
  "code": "MSG-FIJ-856",
  "detail": "Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."
}
```

---

## 7. Matriz de Sincronización (Aurora PostgreSQL / Lectura Histórica)

| Fuente / Tabla | Rol en `HU-FIJ-309` | Modo de Acceso | Observaciones |
| :--- | :--- | :---: | :--- |
| `fija.cotizacion_sisego` | Secciones 1, 2 y 3 (29 campos) + `id_empresa_colab` para ABAC | Reader (`readOnly = true`) | Búsqueda directa por índice único `codigo_cl`. |
| `fija.cotizacion_analisis` | Sección 4 `Datos Extra` (4 campos de pre-diseño y enrutamiento) | Reader (`LEFT JOIN`) | Tolera ausencia de fila en registros históricos o `PDT COTIZACIÓN`. |

---

## 8. Modelo de Datos PostgreSQL Aurora (DDL y ERD Mermaid)

### 8.1 DDL de Soporte y Consulta (PostgreSQL 16.x — Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_analisis (
    id_analisis                BIGSERIAL PRIMARY KEY,
    codigo_cl                  VARCHAR(20) NOT NULL UNIQUE REFERENCES fija.cotizacion_sisego(codigo_cl),
    distancia_marcada          VARCHAR(60),
    usa_vias_metropolitanas    VARCHAR(10),
    enviado_bandeja_contrata   VARCHAR(10),
    detalles_tipo_red_diseno   VARCHAR(200),
    updated_at                 TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cotizacion_sisego_cl_eecc
    ON fija.cotizacion_sisego (codigo_cl, id_empresa_colab);
```

### 8.2 Diagrama Entidad-Relación (ERD Mermaid)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "asigna contrata (ABAC)"
    COTIZACION_SISEGO ||--o| COTIZACION_ANALISIS : "extiende Datos Extra (4 campos)"
    PLANOBRA ||--o| COTIZACION_SISEGO : "vincula obra al aprobar"

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }
    COTIZACION_SISEGO {
        varchar codigo_cl PK
        varchar itemplan FK
        int id_empresa_colab FK
        varchar nodo_otro_operador_flag
        varchar operador
        varchar tipo_diseno
        varchar nodo_principal
        numeric metros_tendido_aereo
        text comentario
        varchar estado
    }
    COTIZACION_ANALISIS {
        bigint id_analisis PK
        varchar codigo_cl FK
        varchar distancia_marcada
        varchar usa_vias_metropolitanas
        varchar enviado_bandeja_contrata
        varchar detalles_tipo_red_diseno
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

    User->>UI: Clic en btnVerDetalleCotizacion sobre CL-484223
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/consulta/CL-484223/detalle (JWT)
    GW->>MS: Valida JWT, Scope (read) y custom:segmento == FIJA
    MS->>DB: SELECT 29 campos (cotizacion_sisego) LEFT JOIN 4 campos (cotizacion_analisis)
    DB-->>MS: Registro encontrado con id_empresa_colab
    alt Usuario EECC y id_empresa_colab != custom:eecc_id
        MS-->>UI: 403 Forbidden (MSG-FIJ-852)
    else Autorizado (TDP o misma EECC)
        MS-->>UI: 200 OK (DetalleCotizacionAmpliadoDto — 4 secciones / 33 campos)
        UI-->>User: Renderiza modal DETALLE COTIZACIÓN en solo lectura -> botón Cerrar
    end
```

---

## 10. Consideraciones de Gobernanza CoE

* **CoE Seguridad:** Control ABAC obligatorio a nivel de recurso (`codigoCl` vs. `custom:eecc_id`) previniendo vulnerabilidades OWASP API1 (Broken Object Level Authorization / IDOR); escape seguro de cadenas en `COMENTARIO`.
* **Gobierno API:** Endpoint RESTful de solo lectura (`/api/v1/.../detalle`), payloads JSON camelCase y RFC 7807.
* **CoE Observabilidad:** Traza distribuida con `X-Correlation-Id` y alertas sobre picos de `403` o latencia superior a `200 ms` en Reader.

---

## 11. Quality Gates Técnicos y Control de Cambios

### 11.1 Checklist de Calidad Técnica
- [x] Contrato OpenAPI 3.0 con los 33 campos estructurados en 4 secciones (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`, `datosExtra`).
- [x] Protección anti-IDOR EECC (`custom:eecc_id`) y lectura exclusiva en Aurora Reader.
- [x] DDL, ERD y Diagrama de Secuencia E2E en Mermaid nativo validados.
- [x] Cero rutas absolutas en enlaces.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Arquitecto Docs-as-Code) | Generación inicial oficial de la especificación técnica `HU-FIJ-309` alineada a `ms-fija-cotizacion`, Aurora PostgreSQL Reader y lineamientos CoE. |
