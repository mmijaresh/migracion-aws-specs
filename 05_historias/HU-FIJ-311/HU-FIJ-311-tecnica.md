---
id: "HU-FIJ-311"
title: "Especificación Técnica: Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO"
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
  - "RN-FIJ-015"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
---

# HU-FIJ-311 — Especificación Técnica: Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Spring Boot 3 / Java 21), Frontend (Angular 18+), QA Automation y DevSecOps.  
> **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS)  
> **Ruta Legacy de Referencia:** `/getConsultaCotizacionInd` (Permiso DB `185`, Padre `230`, controlador `cf_cotizacion/C_consulta_cotizacion_individual::descargarAdjuntos`)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-311.md](HU-FIJ-311.md) | [HU-FIJ-311-funcional.md](HU-FIJ-311-funcional.md)

---

## 1. Alcance General Técnico

Implementar en `ms-fija-cotizacion` los endpoints de descarga segura en formato `.zip` de sustentos documentales desde Amazon S3 y de lectura de metadatos cartográficos para la vista **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO`), garantizando:

1. **Seguridad OAuth2 + ABAC Anti-IDOR (`RN-GLO-001`, `RN-FIJ-017`):** API Gateway y `@PreAuthorize` validan `custom:segmento == "FIJA"` y scope `SCOPE_fija:consulta_sisego:read` / `SCOPE_fija:admin:soporte` (TDP) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC). Para usuarios EECC se contrasta `cotizacion.id_empresa_colab == custom:eecc_id` antes de emitir cualquier descarga S3 o devolver coordenadas de pre-diseño (`403` `MSG-FIJ-852`).
2. **Empaquetado / Descarga Segura `.zip` desde Amazon S3 (`RN-FIJ-015`):** El endpoint `GET .../consulta/{codigoCl}/adjuntos-zip` verifica en `fija.cotizacion_adjunto` la existencia de los objetos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`). Si no hay adjuntos retorna `HTTP 404 Not Found` (`MSG-FIJ-855`); si existen, entrega una Presigned URL efímera (TTL `120 s`) sobre el paquete consolidado en `telecom-fija-evidencias-prod` (o streaming `ZipOutputStream` directo al cliente sin almacenar temporales en disco).
3. **Metadatos y Capas Cartográficas (`GET .../consulta/{codigoCl}/prediseno`):** Retorna en solo lectura los 8 campos superiores, los 4 indicadores de facilidad (`codigoFacilidad`, `tipo`, `hilosDisponibles`, `ubicacionCto`) y los endpoints/GeoJSON de las 4 capas (`SITIOS_ARQUEOLOGICOS`, `VIAS_METROPOLITANAS`, `DISTRITOS_RESTRICTIVOS`, `AREAS_NATURALES`) para su renderizado en Google Maps Angular.

---

## 2. Datos de Infraestructura, Cloud AWS y Kafka

| Componente | Especificación Target AWS | Configuración / Detalle |
| :--- | :--- | :--- |
| **Compute** | Amazon EKS / ECS Fargate | `ms-fija-cotizacion` (Spring Boot 3.3+, Java 21 LTS Virtual Threads), streaming de memoria acotada para ZIP. |
| **API Gateway** | Amazon API Gateway + AWS WAF | TLS 1.3, validación JWT Cognito/IdP y rate limiting por usuario. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x | *Reader Endpoint* (`@Transactional(readOnly = true)`) sobre `fija.cotizacion_sisego`, `fija.cotizacion_adjunto` y `fija.cotizacion_prediseno`. |
| **Almacenamiento S3** | Amazon S3 (`telecom-fija-evidencias-prod`) | Cifrado SSE-S3, *Block Public Access*, Presigned URL TTL `120 s` o streaming autenticado de `PERFIL`, `SISEGO COTIZADO` y `KMZ`. |
| **Servicios Externos** | Google Maps JavaScript API | API Key restringida por HTTP Referrer de dominios corporativos, provisionada vía configuración segura sin credenciales en código fuente. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Propagación de `X-Correlation-Id` / `traceId` y métricas `fija.consulta_sisego.zip.descargas`, `fija.consulta_sisego.prediseno.duracion`. |

---

## 3. Tabla de Errores de Salud (`/actuator/health`)

| Probe / Indicador | Endpoint | Dependencia Verificada | Código HTTP en Fallo | Acción de Orquestador / Remediación |
| :--- | :--- | :--- | :---: | :--- |
| **Liveness** | `GET /actuator/health/liveness` | Proceso JVM / Spring Boot | `503 Service Unavailable` | Reinicio automático del pod/tarea en EKS/ECS. |
| **Readiness** | `GET /actuator/health/readiness` | Pool HikariCP Aurora PostgreSQL Reader | `503 Service Unavailable` | Retiro temporal del balanceador ALB hasta restablecer DB. |
| **S3 Storage** | `GET /actuator/health/s3` | Conectividad IAM Role / HeadBucket S3 | `503 Service Unavailable` | Alerta a CoE Plataforma y degradación controlada de descargas `.zip`. |
| **Auth / JWKS** | `GET /actuator/health/jwks` | Llaves públicas OAuth2 / OIDC | `503 Service Unavailable` | Uso temporal de caché JWKS vigente y alerta a CoE Seguridad. |

---

## 4. Narrativa Técnica y Premisas de Respuesta

Todas las excepciones se serializan en RFC 7807 (`application/problem+json`) bajo la premisa `{Servicio}: code--> {code}:message->{message}`:

1. **Seguridad y ABAC EECC (`RN-GLO-001`, `RN-FIJ-017`):**
   * `AuthFilter: code--> MSG-FIJ-851:message->Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones.` (`HTTP 401 Unauthorized`)
   * `ConsultaSisegoSecurityGuard: code--> MSG-FIJ-852:message->Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego.` (`HTTP 403 Forbidden`)
2. **Descarga Documental `.zip` (`GET .../consulta/{codigoCl}/adjuntos-zip`):**
   * Valida formato de `codigoCl` (`^CL-\d{4,10}$`), pertenencia ABAC EECC y presencia de adjuntos en `fija.cotizacion_adjunto`.
   * Si no existen adjuntos o no se hallan en S3: `AdjuntosSisegoService: code--> MSG-FIJ-855:message->No se encontraron archivos adjuntos disponibles para descargar en esta cotización.` (`HTTP 404 Not Found`).
   * Si existen: retorna `200 OK` con `presignedUrl` (`TTL 120 s`), `fileName` (`CL-387494_adjuntos.zip`) y lista `archivosIncluidos` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`).
3. **Consulta de Pre-Diseño (`GET .../consulta/{codigoCl}/prediseno`):**
   * Valida pertenencia ABAC EECC y retorna `200 OK` con los 8 campos superiores, los 4 indicadores de facilidad (tolerando `null` en `hilosDisponibles` y `ubicacionCto`) y el catálogo de las 4 capas geográficas.
4. **Fallo Técnico de Descarga o Consulta:**
   * `ConsultaSisegoAdjuntosService: code--> MSG-FIJ-856:message->Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente.` (`HTTP 500 Internal Server Error`).

---

## 5. Matriz de Endpoints OpenAPI 3.0 y Parámetros

| Método | Ruta REST | Scope Requerido | Parámetros Path | Respuesta Exitosa |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/adjuntos-zip` | `fija:consulta_sisego:read`, `fija:admin:soporte` (TDP) o `fija:eecc_consulta_sisego:read` (EECC) | Path: `codigoCl` (`String`, patrón `^CL-\d{4,10}$`, obligatorio) | `200 OK` (`AdjuntosZipDownloadDto` con `presignedUrl`, `fileName`, `expiresInSeconds: 120`) |
| `GET` | `/api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/prediseno` | `fija:consulta_sisego:read`, `fija:admin:soporte` (TDP) o `fija:eecc_consulta_sisego:read` (EECC) | Path: `codigoCl` (`String`, patrón `^CL-\d{4,10}$`, obligatorio) | `200 OK` (`PreDisenoOptimalRouteDto` — 8 campos + 4 indicadores + 4 capas) |

---

## 6. Payloads JSON de Contrato (200, 401, 403, 404, 500)

### 6.1 `200 OK` — Descarga `.zip` y Metadatos `OPTIMAL ROUTE`

```json
// GET .../consulta/CL-387494/adjuntos-zip
{
  "codigoCl": "CL-387494",
  "fileName": "CL-387494_adjuntos.zip",
  "presignedUrl": "https://telecom-fija-evidencias-prod.s3.amazonaws.com/sisego/2026/CL-387494_adjuntos.zip?X-Amz-Expires=120",
  "expiresInSeconds": 120,
  "archivosIncluidos": ["PERFIL.pdf", "SISEGO_COTIZADO.xlsx", "RUTAS.kmz"]
}

// GET .../consulta/CL-387494/prediseno
{
  "itemplan": "26-9393066012",
  "proyecto": "SISEGOS",
  "codigoCl": "CL-387494",
  "clasificacion": "ESTUDIO ESPECIAL GRIS",
  "tipoCliente": "EDIFICIO MONOCLIENTE",
  "subproyecto": "EMPRESAS",
  "coordenadaX": -76.97314206821,
  "coordenadaY": -12.085095271936,
  "codigoFacilidad": "MO",
  "tipo": "MDF",
  "hilosDisponibles": null,
  "ubicacionCto": null,
  "capasDisponibles": [
    "SITIOS_ARQUEOLOGICOS",
    "VIAS_METROPOLITANAS",
    "DISTRITOS_RESTRICTIVOS",
    "AREAS_NATURALES"
  ]
}
```

### 6.2 Errores RFC 7807 (`403`, `404`, `500`)

```json
// 404 Not Found (Sin adjuntos disponibles — MSG-FIJ-855)
{
  "type": "https://api.integratel.pe/errors/adjuntos-no-disponibles",
  "title": "Archivos adjuntos no disponibles",
  "status": 404,
  "code": "MSG-FIJ-855",
  "detail": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."
}

// 403 Forbidden (Anti-IDOR EECC — MSG-FIJ-852)
{
  "type": "https://api.integratel.pe/errors/acceso-denegado",
  "title": "Acceso denegado",
  "status": 403,
  "code": "MSG-FIJ-852",
  "detail": "Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."
}
```

---

## 7. Matriz de Sincronización (Aurora PostgreSQL / Amazon S3)

| Fuente / Recurso | Rol en `HU-FIJ-311` | Modo de Acceso | Observaciones |
| :--- | :--- | :---: | :--- |
| `fija.cotizacion_adjunto` + Amazon S3 | Metadatos y objetos `PERFIL`, `SISEGO COTIZADO`, `KMZ` | Reader + S3 Presigned GET | Emitido con TTL `120 s` y `Content-Disposition: attachment`. |
| `fija.cotizacion_prediseno` | Coordenadas X/Y, facilidad, tipo `MDF`, hilos y CTO | Reader (`readOnly = true`) | Soporta valores nulos en `hilos_disponibles` y `ubicacion_cto`. |

---

## 8. Modelo de Datos PostgreSQL Aurora (DDL y ERD Mermaid)

### 8.1 DDL de Adjuntos y Pre-Diseño (PostgreSQL 16.x — Flyway)

```sql
CREATE TABLE IF NOT EXISTS fija.cotizacion_adjunto (
    id_adjunto       BIGSERIAL PRIMARY KEY,
    codigo_cl        VARCHAR(20) NOT NULL REFERENCES fija.cotizacion_sisego(codigo_cl),
    tipo_documento   VARCHAR(40) NOT NULL CHECK (tipo_documento IN ('PERFIL', 'SISEGO_COTIZADO', 'RUTAS_KMZ', 'PAQUETE_ZIP')),
    nombre_archivo   VARCHAR(255) NOT NULL,
    s3_key           VARCHAR(500) NOT NULL,
    tamano_bytes     BIGINT NOT NULL CHECK (tamano_bytes > 0),
    created_at       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cotizacion_adjunto_cl
    ON fija.cotizacion_adjunto (codigo_cl);

CREATE TABLE IF NOT EXISTS fija.cotizacion_prediseno (
    id_prediseno      BIGSERIAL PRIMARY KEY,
    codigo_cl         VARCHAR(20) NOT NULL UNIQUE REFERENCES fija.cotizacion_sisego(codigo_cl),
    coordenada_x      DOUBLE PRECISION NOT NULL,
    coordenada_y      DOUBLE PRECISION NOT NULL,
    codigo_facilidad  VARCHAR(40),
    tipo_facilidad    VARCHAR(40),
    hilos_disponibles INTEGER,
    ubicacion_cto     VARCHAR(160),
    updated_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### 8.2 Diagrama Entidad-Relación (ERD Mermaid)

```mermaid
erDiagram
    EMPRESACOLAB ||--o{ COTIZACION_SISEGO : "asigna contrata"
    COTIZACION_SISEGO ||--o{ COTIZACION_ADJUNTO : "almacena PERFIL / SISEGO / KMZ"
    COTIZACION_SISEGO ||--o| COTIZACION_PREDISENO : "vincula OPTIMAL ROUTE"

    COTIZACION_SISEGO {
        varchar codigo_cl PK
        varchar itemplan
        int id_empresa_colab FK
        varchar proyecto
        varchar subproyecto
        varchar clasificacion
        varchar tipo_cliente
    }
    COTIZACION_ADJUNTO {
        bigint id_adjunto PK
        varchar codigo_cl FK
        varchar tipo_documento
        varchar nombre_archivo
        varchar s3_key
        bigint tamano_bytes
    }
    COTIZACION_PREDISENO {
        bigint id_prediseno PK
        varchar codigo_cl FK
        double coordenada_x
        double coordenada_y
        varchar codigo_facilidad
        varchar tipo_facilidad
        int hilos_disponibles
        varchar ubicacion_cto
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
    participant S3 as Amazon S3 (SSE-S3)

    opt 1. Descarga de Documentos Adjuntos (.zip)
        User->>UI: Clic en btnDescargarAdjuntos (CL-387494)
        UI->>GW: GET /cotizaciones-sisego/consulta/CL-387494/adjuntos-zip (JWT)
        GW->>MS: Valida JWT, Scope y ABAC EECC (custom:eecc_id)
        MS->>DB: SELECT adjuntos FROM fija.cotizacion_adjunto WHERE codigo_cl = 'CL-387494'
        alt Sin adjuntos
            MS-->>UI: 404 Not Found (MSG-FIJ-855)
        else Adjuntos encontrados
            MS->>S3: Genera Presigned URL GET (TTL 120s, Content-Disposition attachment)
            S3-->>MS: URL firmada
            MS-->>UI: 200 OK (presignedUrl)
            UI->>S3: Descarga directa CL-387494_adjuntos.zip
        end
    end

    opt 2. Apertura de Simulador OPTIMAL ROUTE
        User->>UI: Clic en btnSimuladorOptimalRoute
        UI->>GW: GET /cotizaciones-sisego/consulta/CL-387494/prediseno (JWT)
        GW->>MS: Valida JWT, Scope y ABAC EECC
        MS->>DB: SELECT datos de pre-diseño (coordenadas X/Y, facilidad, tipo MDF)
        DB-->>MS: Metadatos de pre-diseño
        MS-->>UI: 200 OK (PreDisenoOptimalRouteDto)
        UI-->>User: Renderiza DATOS DEL PRE-DISEÑO, Mapa/Satélite y 4 capas
    end
```

---

## 10. Consideraciones de Gobernanza CoE

* **CoE Seguridad / DevSecOps:** Validación ABAC anti-IDOR obligatoria antes de firmar URLs S3; *Block Public Access* y SSE-S3 en el bucket de evidencias; restricción de API Key de Google Maps por HTTP Referrer; prevención de *Path Traversal* en nombres de archivo dentro del `.zip`.
* **Gobierno API:** Contratos RESTful `/api/v1/`, JSON camelCase y RFC 7807.
* **CoE Observabilidad:** Trazabilidad de descargas documentales (auditoría de `sub` + `codigoCl` + `X-Correlation-Id`) en CloudWatch Logs.

---

## 11. Quality Gates Técnicos y Control de Cambios

### 11.1 Checklist de Calidad Técnica
- [x] Endpoints `GET .../adjuntos-zip` (S3 Presigned URL TTL 120 s / `404 MSG-FIJ-855`) y `GET .../prediseno` documentados con contratos completos.
- [x] DDL PostgreSQL, ERD y Diagrama de Secuencia E2E en Mermaid nativo validados.
- [x] Protección anti-IDOR EECC y lineamientos CoE incorporados.
- [x] Cero rutas absolutas en enlaces.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Arquitecto Docs-as-Code) | Generación inicial oficial de la especificación técnica `HU-FIJ-311` alineada a `ms-fija-cotizacion`, Aurora PostgreSQL Reader, Amazon S3 SSE-S3 y lineamientos CoE. |
