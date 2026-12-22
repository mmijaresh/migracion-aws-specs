---
id: "HU-FIJ-044"
title: "Especificación Técnica: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-044 — Especificación Técnica: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getConsultaCotizacionInd` (Permiso DB `185`, Padre `230`, controlador `cf_cotizacion/C_consulta_cotizacion_individual`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-044.md](HU-FIJ-044.md) | [HU-FIJ-044-funcional.md](HU-FIJ-044-funcional.md)

---

## 1. Alcance General Técnico

Implementar los endpoints de catálogos, consulta histórica multicriterio paginada (10 filtros / 25 columnas) y exportación tabular streaming (`XLSX` / `CSV`) para la consola **`CONSULTA SISEGO`**, cumpliendo estrictamente los siguientes principios de diseño:

1. **Arquitectura 100% Solo Lectura y Depuración TO-BE (`RN-GLO-001`, `RN-GLO-002`):** Todas las consultas corren bajo `@Transactional(readOnly = true)` contra **Amazon Aurora PostgreSQL Reader Endpoint**. Se **elimina definitivamente** cualquier endpoint `PUT`/`PATCH`/`POST` de actualización o reasignación de EECC; el DTO de respuesta **no** expone banderas ni acciones de edición de contratista.
2. **Aislamiento ABAC Server-Side por Contrata (`RN-FIJ-017`):** Cuando el token JWT porta `custom:tipo_actor == "EECC"`, el controlador impone obligatoriamente `effectiveEeccId = jwt.getClaim("custom:eecc_id")` ignorando cualquier parámetro `eeccId` manipulado en query string (mitigación IDOR).
3. **Validación Cronológica y Enumeraciones Cerradas:** El validador de solicitud exige `fechaInicio <= fechaFin` (retornando `HTTP 400` con `MSG-FIJ-854`), `situacion` $\in$ `{PDT_COTIZACION, PDT_APROBACION, APROBADOS, PDT_CONFIRMACION}` y `statusBandejaConfirmacion` $\in$ `{VALIDADO, RECHAZADO}`.
4. **Consistencia de `ITEMPLAN` y Disponibilidad de Adjuntos (`RN-FIJ-001`):** La proyección retorna `itemplan` desde `LEFT JOIN fija.planobra` únicamente cuando `estado = 'APROBADO'` (nulo en estados previos) y calcula en servidor `tieneAdjuntosDescargables = (estado != 'PDT COTIZACIÓN' && flg_tiene_adjuntos == true)` para gobernar la visibilidad de `btnDescargarAdjuntos`.
5. **Homologación TO-BE y Exportación Streaming Segura (`RN-FIJ-019`):** Tanto el contrato JSON (`metrosTendidoAereo`, `metrosTendidoSubterraneo`, 6 rubros de costo) como las cabeceras de exportación `.xlsx` (`SXSSFWorkbook`) y `.csv` UTF-8 aplican la ortografía corregida (`METROS TENDIDO AÉREO`, `METROS TENDIDO SUBTERRÁNEO`, `USUARIO ENVÍO COTIZACIÓN`, `FECHA ENVÍO COTIZACIÓN`) y sanitización contra *CSV/Excel Formula Injection*.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | Microservicio `ms-fija-cotizacion`, contenedores Temurin 21 distroless, autoscaling HPA por CPU y latencia $p95$. |
| **API Gateway** | Amazon API Gateway + AWS WAF | Terminación TLS 1.3, validación JWT OAuth2 / OIDC, rate limiting y reglas gestionadas OWASP. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x (Reader Endpoint) | Lecturas paginadas y exportaciones streaming sobre *Read Replica* (`@Transactional(readOnly = true)`), migraciones Flyway. |
| **Mensajería Kafka** | Amazon MSK (Apache Kafka 3.7+) | Esta historia **no publica eventos de mutación**; consume/consulta el estado consolidado por `fija.websmart.sisego-solicitado.v1`, `fija.cotizacion.sisego-enviada.v1`, `fija.cotizacion.sisego-validada.v1` y `fija.websmart.sisego-respuesta.v1`. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-cotizaciones-prod`) | Referenciado únicamente para verificar el indicador `flg_tiene_adjuntos`; la descarga física `.zip` pertenece a `HU-FIJ-311`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId`, métricas `fija.consulta_sisego.query.duration` y `fija.consulta_sisego.export.count`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Estado del proceso JVM y disponibilidad de hilos Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/contenedor en Amazon EKS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP contra Amazon Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del target group ALB hasta restablecer conectividad DB. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Disponibilidad del endpoint JWKS del IdP OAuth2 corporativo | `503 Service Unavailable` | Uso de caché JWKS vigente y alerta automática a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

El microservicio estandariza el registro de trazas y el manejo de excepciones bajo `{Servicio}: code--> {code}:message->{message}`, encapsulando errores HTTP en **RFC 7807 (`application/problem+json`)**:

1. **Autenticación y Autorización OAuth2 / ABAC:**
   * `AuthFilter: code--> MSG-FIJ-851:message->Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones.` (`HTTP 401 Unauthorized`)
   * `SecurityGuard: code--> MSG-FIJ-852:message->Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego.` (`HTTP 403 Forbidden`)
2. **Validación de Rango Cronológico y Parámetros:**
   * Si `fechaInicio != null && fechaFin != null && fechaInicio.isAfter(fechaFin)`:
     `ConsultaSisegoValidator: code--> MSG-FIJ-854:message->La Fecha Inicio no puede ser mayor a la Fecha Fin.` (`HTTP 400 Bad Request`)
   * Si `situacion` o `statusBandejaConfirmacion` contienen un valor fuera de catálogo: `HTTP 400 Bad Request` (`ERR-FIJ-400`).
3. **Consulta Histórica Paginada (25 Columnas):**
   * En sesiones `EECC`, sobrescribe `eeccId` con `custom:eecc_id` y verifica `custom:segmento == "FIJA"`.
   * Cuando no existen registros coincidentes:
     `ConsultaSisegoQueryService: code--> MSG-FIJ-853:message->No se encontraron cotizaciones de Sisegos que coincidan con los filtros seleccionados.` (`HTTP 200 OK` con `content: []`, `totalElements: 0`, `messageCode: "MSG-FIJ-853"`).
4. **Exportación Tabular Streaming (`.xlsx` / `.csv`):**
   * Reutiliza la misma `Specification` de la consulta para garantizar paridad 1:1 (excluyendo la columna interactiva `ACCIÓN`, exportando las 24 columnas de datos con las cabeceras normalizadas TO-BE).
   * Ante error técnico en consulta o streaming:
     `ConsultaSisegoExportService: code--> MSG-FIJ-856:message->Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Query | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/catalogos` | `fija:consulta_sisego:read`, `fija:eecc_consulta_sisego:read` o `fija:admin:soporte` | Ninguno (fija lista de EECC a su propia contrata si `custom:tipo_actor == "EECC"`) | `200 OK` (`CatalogosConsultaSisegoResponse`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta` | `fija:consulta_sisego:read`, `fija:eecc_consulta_sisego:read` o `fija:admin:soporte` | `sisego` (`String`), `codigoCotizacion` (`String`), `subProyectoId` (`Long`), `situacion` (`PDT_COTIZACION`\|`PDT_APROBACION`\|`APROBADOS`\|`PDT_CONFIRMACION`), `eeccId` (`Long`), `jefatura` (`String`), `statusBandejaConfirmacion` (`VALIDADO`\|`RECHAZADO`), `itemplan` (`String`), `fechaInicio` (`YYYY-MM-DD`), `fechaFin` (`YYYY-MM-DD`), `search` (`String`), `page` (`int`, default `0`), `size` (`int`, `15`\|`30`\|`45`\|`-1`), `sort` (`String`) | `200 OK` (`PageResponse<ConsultaSisegoItemDto>`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/export` | `fija:consulta_sisego:read`, `fija:eecc_consulta_sisego:read` o `fija:admin:soporte` | Mismos 10 filtros + `search` + `format` (`XLSX`\|`CSV`) | `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` o `text/csv; charset=UTF-8`) |

> **Nota de Depuración TO-BE (`RN-GLO-002`):** No existe ni debe registrarse ningún endpoint `PUT`/`PATCH` bajo `/api/v1/fija/cotizaciones-sisego/consulta` para editar la EECC.

---

## 6. Payloads JSON de Contrato (200, 400, 401, 403, 500)

### 6.1 Respuesta `200 OK` — Consulta Histórica Paginada (Ejemplos `PDT COTIZACIÓN` y `APROBADO`)

```json
{
  "content": [
    {
      "codigo": "CL-487462",
      "itemplan": null,
      "sisego": "2026-11-384732",
      "cliente": "VOLCAN COMPANIA MINERA S.A.A.",
      "descripcion": "Habilitación de 02 enlaces IPVPN de 200Mbps y 400Mbps respectivamente, mediante FO desde URA Cerro hasta Chungar.",
      "fechaRegistro": "2026-11-13T11:05:19-05:00",
      "lon": -76.517736,
      "lat": -11.153502,
      "departamento": "Lima",
      "segmento": "Empresas",
      "estado": "PDT COTIZACIÓN",
      "tipoReq": "Fibra Optica",
      "eecc": "LARI",
      "metrosTendidoAereo": null,
      "metrosTendidoSubterraneo": null,
      "costoMat": 0.00,
      "costoMo": 0.00,
      "costoDiseno": null,
      "costoExpSeia": null,
      "costoAdicionalRural": null,
      "costoTotal": null,
      "paquetizado": "NO",
      "usuarioEnvioCotizacion": null,
      "fechaEnvioCotizacion": null,
      "statusBandejaConfirmacion": null,
      "tieneAdjuntosDescargables": false
    },
    {
      "codigo": "CL-484223",
      "itemplan": "26-9910074112",
      "sisego": "2026-08-377607",
      "cliente": "CORPORACION ACEROS AREQUIPA S.A.",
      "descripcion": "Implementación de enlace corporativo dedicado de fibra óptica redundante.",
      "fechaRegistro": "2026-08-18T10:01:32-05:00",
      "lon": -76.810768788889,
      "lat": -12.269118140706,
      "departamento": "Lima",
      "segmento": "Empresas",
      "estado": "APROBADO",
      "tipoReq": "Fibra Optica",
      "eecc": "COBRA",
      "metrosTendidoAereo": 450.00,
      "metrosTendidoSubterraneo": 120.50,
      "costoMat": 4800.00,
      "costoMo": 5063.00,
      "costoDiseno": 350.00,
      "costoExpSeia": 0.00,
      "costoAdicionalRural": 0.00,
      "costoTotal": 10213.00,
      "paquetizado": "NO",
      "usuarioEnvioCotizacion": "GESTOR_SISEGO_TDP",
      "fechaEnvioCotizacion": "2026-08-22T15:40:10-05:00",
      "statusBandejaConfirmacion": "VALIDADO",
      "tieneAdjuntosDescargables": true
    }
  ],
  "page": 0,
  "size": 15,
  "totalElements": 2,
  "totalPages": 1,
  "messageCode": null
}
```

### 6.2 Respuesta `400 Bad Request` — Rango de Fechas Inválido (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/invalid-date-range",
  "title": "Rango de fechas inválido",
  "status": 400,
  "detail": "La Fecha Inicio no puede ser mayor a la Fecha Fin.",
  "instance": "/api/v1/fija/cotizaciones-sisego/consulta",
  "code": "MSG-FIJ-854",
  "timestamp": "2026-12-21T17:00:00Z"
}
```

### 6.3 Respuesta `401 Unauthorized` — Sesión Caducada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/unauthorized",
  "title": "Sesión Expirada",
  "status": 401,
  "detail": "Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones.",
  "code": "MSG-FIJ-851",
  "timestamp": "2026-12-21T17:00:00Z"
}
```

### 6.4 Respuesta `403 Forbidden` — Sin Autorización o Consulta Cruzada (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/forbidden",
  "title": "Acceso Denegado",
  "status": 403,
  "detail": "Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego.",
  "code": "MSG-FIJ-852",
  "timestamp": "2026-12-21T17:00:00Z"
}
```

### 6.5 Respuesta `500 Internal Server Error` — Error en Consulta o Exportación (RFC 7807)

```json
{
  "type": "https://api.integratel.pe/errors/internal-error",
  "title": "Error Interno del Servidor",
  "status": 500,
  "detail": "Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente.",
  "code": "MSG-FIJ-856",
  "timestamp": "2026-12-21T17:00:00Z"
}
```

---

## 7. Matriz de Sincronización de Sistemas y Origen de Datos

| Sistema / Capa | Dirección | Mecanismo | Regla de Sincronización |
| :--- | :---: | :--- | :--- |
| **Sisego Web / Web Smart → HubLean** | Entrada previa | API / Kafka `fija.websmart.sisego-solicitado.v1` | Registra la solicitud inicial en `fija.cotizacion_sisego` con `estado = 'PDT COTIZACIÓN'`, `itemplan = NULL`, `costo_mat = 0`, `costo_mo = 0`, `flg_tiene_adjuntos = FALSE`. |
| **Cotización Individual (`HU-FIJ-034`) → HubLean** | Actualización previa | Kafka `fija.cotizacion.sisego-enviada.v1` | Pobla metrados (`metros_tendido_aereo`, `metros_tendido_subterraneo`), 6 rubros económicos, `flg_tiene_adjuntos = TRUE` y transiciona a `PDT CONFIRMACIÓN`. |
| **Confirmación Sisegos (`HU-FIJ-298`) → HubLean** | Actualización previa | Kafka `fija.cotizacion.sisego-validada.v1` | Registra `status_bandeja_confirmacion` (`VALIDADO` o `RECHAZADO`), `usuario_envio_cotizacion`, `fecha_envio_cotizacion` y actualiza `estado` (`PDT APROBACIÓN` o devolución). |
| **Web Smart (Aprobación) → HubLean** | Entrada previa | Kafka `fija.websmart.sisego-respuesta.v1` | Crea obra en `fija.planobra`, vincula `itemplan` y conmuta `estado = 'APROBADO'` (`RN-FIJ-001`). |
| **HubLean → Browser (Exportación)** | Salida streaming | `GET /consulta/export?format=XLSX\|CSV` | Genera binario en streaming con cabeceras TO-BE corregidas y sanitización anti *Formula Injection* sin escritura en S3. |

---

## 8. Modelo de Datos Relacional (PostgreSQL Aurora DDL y ERD)

### 8.1 Esquema DDL e Índices Optimizados

```sql
CREATE TABLE IF NOT EXISTS fija.subproyecto (
    id_subproyecto              BIGSERIAL PRIMARY KEY,
    subproyecto_desc            VARCHAR(120) NOT NULL,
    estado_registro             VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.empresacolab (
    id_empresa_colab            INTEGER PRIMARY KEY,
    empresa_colab_desc          VARCHAR(120) NOT NULL,
    estado_registro             VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan                    VARCHAR(30) PRIMARY KEY,
    codigo_cl                   VARCHAR(20) NULL UNIQUE,
    estado_plan                 VARCHAR(40) NOT NULL,
    fecha_creacion              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS fija.cotizacion_sisego (
    id_cotizacion               BIGSERIAL PRIMARY KEY,
    codigo_cl                   VARCHAR(20) NOT NULL UNIQUE,      -- Ej: CL-487462
    codigo_sisego               VARCHAR(40) NOT NULL,             -- Ej: 2026-11-384732
    id_subproyecto              BIGINT NOT NULL REFERENCES fija.subproyecto(id_subproyecto),
    id_empresa_colab            INTEGER NOT NULL REFERENCES fija.empresacolab(id_empresa_colab),
    jefatura                    VARCHAR(60) NOT NULL,
    cliente                     VARCHAR(200) NOT NULL,
    descripcion                 TEXT NULL,
    fecha_registro              TIMESTAMP WITH TIME ZONE NOT NULL,
    longitud                    NUMERIC(15,10) NULL,
    latitud                     NUMERIC(15,10) NULL,
    departamento                VARCHAR(80) NOT NULL,
    segmento                    VARCHAR(60) NOT NULL,
    estado                      VARCHAR(30) NOT NULL
        CHECK (estado IN ('PDT COTIZACIÓN', 'PDT CONFIRMACIÓN', 'PDT APROBACIÓN', 'APROBADO')),
    status_bandeja_confirmacion VARCHAR(20) NULL
        CHECK (status_bandeja_confirmacion IN ('VALIDADO', 'RECHAZADO')),
    tipo_requerimiento          VARCHAR(80) NULL,
    metros_tendido_aereo        NUMERIC(12,2) NULL,
    metros_tendido_subterraneo  NUMERIC(12,2) NULL,
    costo_mat                   NUMERIC(14,2) NOT NULL DEFAULT 0,
    costo_mo                    NUMERIC(14,2) NOT NULL DEFAULT 0,
    costo_diseno                NUMERIC(14,2) NULL,
    costo_exp_seia              NUMERIC(14,2) NULL,
    costo_adicional_rural       NUMERIC(14,2) NULL,
    costo_total                 NUMERIC(14,2) NULL,
    flg_paquetizado             BOOLEAN NOT NULL DEFAULT FALSE,
    flg_tiene_adjuntos          BOOLEAN NOT NULL DEFAULT FALSE,
    usuario_envio_cotizacion    VARCHAR(100) NULL,
    fecha_envio_cotizacion      TIMESTAMP WITH TIME ZONE NULL,
    itemplan                    VARCHAR(30) NULL REFERENCES fija.planobra(itemplan),
    fecha_creacion              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_creacion            VARCHAR(100) NOT NULL,
    fecha_modificacion          TIMESTAMP WITH TIME ZONE NULL,
    estado_registro             VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_consulta_filtros
    ON fija.cotizacion_sisego (estado, status_bandeja_confirmacion, id_empresa_colab, id_subproyecto, jefatura, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_codigo_sisego
    ON fija.cotizacion_sisego (codigo_sisego);

CREATE INDEX IF NOT EXISTS idx_cot_sisego_itemplan
    ON fija.cotizacion_sisego (itemplan) WHERE itemplan IS NOT NULL;
```

### 8.2 Consulta SQL Base de los 10 Filtros y 25 Columnas

```sql
SELECT
    c.codigo_cl AS codigo,
    CASE WHEN c.estado = 'APROBADO' THEN p.itemplan ELSE NULL END AS itemplan,
    c.codigo_sisego AS sisego,
    c.cliente,
    c.descripcion,
    c.fecha_registro AS fechaRegistro,
    c.longitud AS lon,
    c.latitud AS lat,
    c.departamento,
    c.segmento,
    c.estado,
    c.tipo_requerimiento AS tipoReq,
    ec.empresa_colab_desc AS eecc,
    c.metros_tendido_aereo AS metrosTendidoAereo,
    c.metros_tendido_subterraneo AS metrosTendidoSubterraneo,
    c.costo_mat AS costoMat,
    c.costo_mo AS costoMo,
    c.costo_diseno AS costoDiseno,
    c.costo_exp_seia AS costoExpSeia,
    c.costo_adicional_rural AS costoAdicionalRural,
    c.costo_total AS costoTotal,
    CASE WHEN c.flg_paquetizado THEN 'SI' ELSE 'NO' END AS paquetizado,
    c.usuario_envio_cotizacion AS usuarioEnvioCotizacion,
    c.fecha_envio_cotizacion AS fechaEnvioCotizacion,
    c.status_bandeja_confirmacion AS statusBandejaConfirmacion,
    (c.estado <> 'PDT COTIZACIÓN' AND c.flg_tiene_adjuntos) AS tieneAdjuntosDescargables
FROM fija.cotizacion_sisego c
INNER JOIN fija.empresacolab ec ON ec.id_empresa_colab = c.id_empresa_colab
INNER JOIN fija.subproyecto sp ON sp.id_subproyecto = c.id_subproyecto
LEFT JOIN fija.planobra p ON p.itemplan = c.itemplan
WHERE c.estado_registro = 'ACTIVO'
  AND (:sisego IS NULL OR c.codigo_sisego ILIKE '%' || :sisego || '%')
  AND (:codigoCotizacion IS NULL OR c.codigo_cl ILIKE '%' || :codigoCotizacion || '%')
  AND (:subProyectoId IS NULL OR c.id_subproyecto = :subProyectoId)
  AND (:situacion IS NULL OR c.estado = :situacion)
  AND (:eeccId IS NULL OR c.id_empresa_colab = :eeccId)
  AND (:jefatura IS NULL OR c.jefatura = :jefatura)
  AND (:statusConfirmacion IS NULL OR c.status_bandeja_confirmacion = :statusConfirmacion)
  AND (:itemplan IS NULL OR p.itemplan ILIKE '%' || :itemplan || '%')
  AND (:fechaInicio IS NULL OR c.fecha_registro >= :fechaInicio)
  AND (:fechaFin IS NULL OR c.fecha_registro < (:fechaFin + INTERVAL '1 day'))
ORDER BY c.fecha_registro DESC;
```

### 8.3 Diagrama Entidad-Relación (Mermaid ERD)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "asigna contrata"
    SUBPROYECTO ||--o{ COTIZACION_SISEGO : "clasifica"
    PLANOBRA ||--o| COTIZACION_SISEGO : "genera itemplan al aprobar"

    COTIZACION_SISEGO {
        bigint id_cotizacion PK
        varchar codigo_cl UK
        varchar codigo_sisego
        bigint id_subproyecto FK
        int id_empresa_colab FK
        varchar jefatura
        varchar cliente
        timestamp fecha_registro
        numeric longitud
        numeric latitud
        varchar departamento
        varchar segmento
        varchar estado
        varchar status_bandeja_confirmacion
        varchar tipo_requerimiento
        numeric metros_tendido_aereo
        numeric metros_tendido_subterraneo
        numeric costo_mat
        numeric costo_mo
        numeric costo_diseno
        numeric costo_exp_seia
        numeric costo_adicional_rural
        numeric costo_total
        boolean flg_paquetizado
        boolean flg_tiene_adjuntos
        varchar usuario_envio_cotizacion
        timestamp fecha_envio_cotizacion
        varchar itemplan FK
    }

    PLANOBRA {
        varchar itemplan PK
        varchar codigo_cl UK
        varchar estado_plan
        timestamp fecha_creacion
    }

    EMPRESACOLAB {
        int id_empresa_colab PK
        varchar empresa_colab_desc
    }

    SUBPROYECTO {
        bigint id_subproyecto PK
        varchar subproyecto_desc
    }
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor TDP (8 perfiles) / EECC (1 perfil)
    participant UI as Angular 18 SPA (/getConsultaCotizacionInd)
    participant GW as AWS API Gateway + WAF
    participant MS as ms-fija-cotizacion (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Reader)

    User->>UI: Ingresa a CONSULTA SISEGO
    UI->>GW: GET /api/v1/fija/cotizaciones-sisego/consulta/catalogos (JWT)
    GW->>MS: Valida JWT, expiración y scopes read
    alt Sesión caducada o sin scope autorizado
        MS-->>GW: 401 (MSG-FIJ-851) o 403 (MSG-FIJ-852)
        GW-->>UI: Error RFC 7807
        UI-->>User: Bloquea consola mostrando alerta oficial
    else Autorizado
        MS->>DB: Consulta catálogos de filtros (readOnly = true)
        DB-->>MS: Subproyectos, 4 Situaciones, EECC (acotado si EECC), Jefaturas, 2 Status
        MS-->>UI: 200 OK (Renderiza 10 filtros y tabla inicial vacía)
        User->>UI: Ingresa filtros (incluyendo Fecha Inicio / Fecha Fin) y pulsa Consultar
        UI->>UI: Valida dtpFechaInicio <= dtpFechaFin
        alt Fecha Inicio > Fecha Fin
            UI-->>User: Bloquea envío y muestra MSG-FIJ-854
        else Rango válido
            UI->>GW: GET /api/v1/fija/cotizaciones-sisego/consulta?situacion=APROBADOS&page=0&size=15
            GW->>MS: Forward con claims ABAC (custom:tipo_actor, custom:eecc_id)
            MS->>MS: Valida fechaInicio <= fechaFin e impone effectiveEeccId si actor == EECC (RN-FIJ-017)
            MS->>DB: SELECT histórico 25 columnas + LEFT JOIN planobra (readOnly = true)
            DB-->>MS: Dataset paginado (sin capacidades de mutación EECC)
            MS-->>UI: 200 OK (PageResponse con 25 columnas y flag tieneAdjuntosDescargables)
            UI-->>User: Despliega tblConsultaSisego (METROS corregido, sin lápiz EECC)
            opt Exportación Excel o CSV
                User->>UI: Clic en btnExportExcel o btnExportCsv
                UI->>GW: GET /api/v1/fija/cotizaciones-sisego/consulta/export?format=XLSX
                GW->>MS: Forward con mismos filtros y ABAC
                MS->>DB: Stream de resultados filtrados (readOnly = true)
                MS-->>UI: 200 OK (Binario UTF-8 sanitizado con cabeceras TO-BE)
                UI-->>User: Descarga directa de archivo
            end
        end
    end
```

---

## 10. Implementación de Referencia (Java 21 / Spring Boot 3) y Gobierno CoE

### 10.1 Controlador REST Solo Lectura con Enforcing ABAC (Java 21)

```java
@RestController
@RequestMapping("/api/v1/fija/cotizaciones-sisego/consulta")
@RequiredArgsConstructor
public class ConsultaCotizacionSisegoController {

    private final ConsultaSisegoQueryService queryService;
    private final ConsultaSisegoExportService exportService;

    @GetMapping
    @PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_sisego:read', 'SCOPE_fija:eecc_consulta_sisego:read', 'SCOPE_fija:admin:soporte')")
    public ResponseEntity<PageResponse<ConsultaSisegoItemDto>> consultar(
            @Valid ConsultaSisegoFilterRequest filtros,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "15") int size,
            @AuthenticationPrincipal Jwt jwt) {

        if (!"FIJA".equalsIgnoreCase(jwt.getClaimAsString("custom:segmento"))) {
            throw new ForbiddenDomainException("MSG-FIJ-852");
        }
        if (filtros.fechaInicio() != null && filtros.fechaFin() != null
                && filtros.fechaInicio().isAfter(filtros.fechaFin())) {
            throw new InvalidDateRangeException("MSG-FIJ-854");
        }

        boolean isEecc = "EECC".equalsIgnoreCase(jwt.getClaimAsString("custom:tipo_actor"));
        Long effectiveEeccId = isEecc ? jwt.getClaim("custom:eecc_id") : filtros.eeccId();

        return ResponseEntity.ok(
                queryService.consultarHistorico(filtros.withEffectiveEeccId(effectiveEeccId), page, size));
    }
}
```

### 10.2 Consideraciones de Gobierno CoE
* **CoE Seguridad / DevSecOps (`02_contexto/lineamientos_coe/CoE Seguridad/`):** Enforcing ABAC en servidor (`effectiveEeccId` y `custom:segmento == "FIJA"`); reducción de superficie de ataque eliminando el endpoint heredado de actualización de EECC (`RN-GLO-002`); Security Headers (`Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Strict-Transport-Security`); neutralización contra *CSV/Excel Formula Injection* prefijando con apóstrofo valores iniciados en `=`, `+`, `-`, `@`.
* **Gobierno de API (`02_contexto/lineamientos_coe/Gobierno de API/`):** Versionado semántico `/api/v1/...`, especificación OpenAPI 3.0 con enums cerrados, payloads `camelCase`, fechas ISO-8601 y manejo homogéneo de errores RFC 7807 (`application/problem+json`).
* **CoE Observabilidad (`02_contexto/lineamientos_coe/CoE Observabilidad/`):** Logging estructurado JSON con `traceId`, `X-Correlation-Id`, `actorType`, `effectiveEeccId` y latencia, aplicando enmascaramiento para evitar exposición de datos sensibles o tokens JWT en logs.

---

## 11. Quality Gates Técnicos

- [x] Consultas y exportaciones ejecutadas sobre Amazon Aurora PostgreSQL Reader (`@Transactional(readOnly = true)`).
- [x] Verificación explícita de ausencia total de endpoints `PUT`/`PATCH`/`POST` de actualización de EECC en el módulo (`RN-GLO-002`).
- [x] Pruebas de seguridad ABAC validando que una EECC no puede leer ni exportar registros de otra contrata manipulando `eeccId`, y validación HTTP `400` (`MSG-FIJ-854`) para `fechaInicio > fechaFin`.
- [x] Verificación de proyección `itemplan` nula en estados previos a `APROBADO` (`RN-FIJ-001`) y `tieneAdjuntosDescargables = false` en `PDT COTIZACIÓN`.
- [x] Exportación streaming `.xlsx`/`.csv` UTF-8 con cabeceras TO-BE corregidas (`METROS TENDIDO AÉREO`, `METROS TENDIDO SUBTERRÁNEO`) y protección contra *Formula Injection*.
- [x] Cobertura unitaria/integración $\ge 85\%$ y 0 vulnerabilidades críticas/altas en SonarQube / SAST.
