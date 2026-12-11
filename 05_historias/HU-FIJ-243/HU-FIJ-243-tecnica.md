---
id: HU-FIJ-243
title: "Especificación Técnica: Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-243 — Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo de persistencia relacional en Amazon Aurora PostgreSQL, servicios backend basados en Spring Boot 3 (Java 21 LTS) y componentes frontend en Angular 18+ para la consulta, filtrado reactivo aditivo y descarga segura de archivos de sustento técnico preliminar en la Bandeja de Cotización de Planta Interna (`/bandejaCotizacion`), bajo la Épica Madre **HL-133** y el Bounded Context **Planta Interna** (`FL-FIJ-RT-BANDEJACOTIZACION`).

Este microservicio reemplaza la lógica monolítica implementada en PHP CodeIgniter (`C_bandeja_cotizacion.php`), migrando las consultas no estructuradas y la generación de HTML desde el servidor hacia un esquema desacoplado con paginación optimizada a nivel de base de datos (15 registros por página), seguridad basada en atributos (ABAC) con aislamiento forzado de contratas (`RN-FIJ-017`) y generación de URLs prefirmadas temporales en Amazon S3 para la descarga de evidencias documentales sin saturar el canal transaccional.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`) desplegado en multi-AZ con Auto Scaling reactivo basado en consumo de CPU y latencia HTTP.
* **Base de Datos Transaccional:** Amazon Aurora Serverless v2 (PostgreSQL 15+ con escalado elástico entre 0.5 y 16 ACUs).
* **Gestor de Identidad y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server con validación de JWT y evaluación de claims ABAC.
* **Almacenamiento de Evidencias:** Amazon Simple Storage Service (Amazon S3) en bucket privado `fija-documentos-evidencias-pin-prod` con cifrado SSE-KMS y políticas de retención.
* **Broker de Mensajería:** Amazon Managed Streaming for Apache Kafka (AWS MSK) para auditoría de consultas y descargas.
* **Observabilidad y Trazabilidad:** AWS CloudWatch Logs & Metrics, Micrometer Prometheus y AWS X-Ray para rastreo distribuido de llamadas API.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
spring:
  application:
    name: fija-planta-interna-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/${DB_NAME:fija_db}?currentSchema=fija_planta_interna,fija_catalogo
    username: ${DB_USER:fija_app}
    password: ${DB_PASSWORD}
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: https://cognito-idp.${AWS_REGION:us-east-1}.amazonaws.com/${COGNITO_USER_POOL_ID}

fija:
  planta-interna:
    cotizacion:
      default-page-size: 15
      max-page-size: 100
      s3:
        bucket-evidencias: fija-documentos-evidencias-pin-prod
        presigned-url-expiration-minutes: 15
    kafka:
      topic-auditoria: fija.planta_interna.cotizaciones.v1
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.postgresql` | `DataSourceHealthIndicator` | `UP` | Error de conexión JDBC o latencia de ping > 1000 ms. (Severidad: Crítica). | Alertar a CloudWatch, reintentar vía pool Hikari y conmutar a réplica de lectura. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Imposibilidad de refrescar JWKS de Cognito o timeout de red > 2000 ms. (Severidad: Alta). | Servir desde caché local temporal con backoff exponencial. |
| `storage.s3` | `S3BucketHealthIndicator` | `UP` | Fallo de permisos IAM `s3:GetObject` en bucket de evidencias. (Severidad: Media). | Notificar a DevOps; rechazar solicitudes de URL prefirmada con código HTTP 503. |
| `messaging.kafka` | `KafkaHealthIndicator` | `UP` | Conexión interrumpida con brokers MSK por más de 30 segundos. (Severidad: Media). | Buffer local en memoria y reintento asíncrono con Dead Letter Queue (DLQ). |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El componente implementa una arquitectura desacoplada y orientada al dominio con las siguientes premisas fundamentales:

1. **Aislamiento Mandatorio por Contrata (ABAC):**
   * El interceptor de seguridad analiza los claims del token JWT emitido por Cognito.
   * Si el usuario cuenta con el rol `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`), el contexto de seguridad extrae el atributo `custom:eecc_id`.
   * El backend inyecta forzosamente la condición `po.id_empresa_colab = :eeccId` en la consulta JPA / Criteria API, haciendo imposible la visualización de obras ajenas en cumplimiento estricto de `RN-FIJ-017`.
   * Si un usuario EECC intenta enviar un `eeccId` distinto por query parameter, el valor es descartado y sustituido por el claim criptográficamente firmado del token.

2. **Consulta Paginada y Rendimiento:**
   * La consulta ejecuta una paginación en base de datos mediante `LIMIT` y `OFFSET` calculados a partir de los parámetros `page` (cero indexado) y `size` (por defecto 15).
   * La consulta de conteo (`COUNT(*)`) utiliza índices B-Tree compuestos en `(id_empresa_colab, id_estado_plan)` para resolver el total de registros en $< 25\text{ ms}$.

3. **Descarga de Evidencias Técnicas Asíncrona (S3 Presigned URLs):**
   * El servicio no transmite los bytes del archivo a través de la API Gateway ni del backend.
   * Al pulsar el enlace de descarga, el endpoint `GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/evidencia-url` genera un enlace prefirmado `GET` de Amazon S3 con una vigencia estricta de 15 minutos, delegando la descarga directa del archivo al cliente sin consumo de ancho de banda en Fargate.

### Premisas Técnicas y Códigos de Respuesta Normalizados

* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-722: Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN.`
* `Sesión EECC Inválida`: code--> `422`:message->`MSG-FIJ-721: Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada.`
* `Evidencia Inexistente`: code--> `404`:message->`MSG-FIJ-725: El archivo de evidencia técnica no se encuentra disponible para descarga.`
* `Búsqueda Exitosa`: code--> `200`:message->`Consulta paginada procesada conforme.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Permitidos | Parámetros de Entrada | Código Respuesta | Propósito Técnico |
|---|:---:|---|---|:---:|---|
| `/api/v1/fija/planta-interna/cotizaciones` | `GET` | `fija:cotizacion_pin:read` | `subproyectoId` (int, opcional), `zonalId` (int, opcional), `mesPrevisto` (int, opcional), `usuarioId` (int, opcional), `q` (string, opcional), `page` (int, def: 0), `size` (int, def: 15), `sort` (string, def: fechaInicio,asc) | 200 OK, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 422 Unprocessable | Retorna la colección paginada de obras PIN en estado `PRE-DISEÑO` (1) o `DISEÑO` (2) con cotización/PTR rechazada, aplicando filtros aditivos y aislamiento ABAC. |
| `/api/v1/fija/planta-interna/cotizaciones/catalogos-filtros` | `GET` | `fija:cotizacion_pin:read` | Ninguno | 200 OK, 401 Unauthorized, 403 Forbidden | Retorna los catálogos maestros para poblar los selectores superiores (`cboSubproyecto`, `cboZonal`, `cboMesPrevisto`, `cboUsuario`). |
| `/api/v1/fija/planta-interna/cotizaciones/{itemplan}/evidencia-url` | `GET` | `fija:cotizacion_pin:read` | `itemplan` (path, string, obligatorio) | 200 OK, 404 Not Found, 403 Forbidden | Genera una URL prefirmada temporal de Amazon S3 (TTL 15 min) para la descarga del archivo de sustento técnico preliminar. |

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET /api/v1/fija/planta-interna/cotizaciones

```json
{
  "content": [
    {
      "itemplan": "26-9913427334",
      "proyecto": "APAGADOS 2026",
      "subproyecto": "OBRAS CAPEX CT CERCADO REDES IP",
      "nombre": "VILLA EL SALVADOR - MIRAFLORES - VSU0-VILLA EL SALVADOR",
      "mdfNodo": "VSU0-VILLA EL SALVADOR",
      "zonal": "LIMA ESTE",
      "eecc": "DOMINION",
      "idEmpresaColab": 8,
      "fechaInicio": "2026-08-17",
      "fechaPrevistaEjecucion": "2026-11-15",
      "estado": "PRE-DISEÑO",
      "idEstadoPlan": 1,
      "adelantoFecha": "NO",
      "tieneEvidenciaPreliminar": true,
      "nombreArchivoEvidencia": "sustento_tecnico_preliminar_vsu0.pdf"
    },
    {
      "itemplan": "26-9913427335",
      "proyecto": "APAGADOS 2026",
      "subproyecto": "OBRAS CAPEX CT CERCADO REDES IP",
      "nombre": "SAN JUAN - SALA BANDA ANCHA - SJU0-SAN JUAN",
      "mdfNodo": "SJU0-SAN JUAN",
      "zonal": "LIMA ESTE",
      "eecc": "DOMINION",
      "idEmpresaColab": 8,
      "fechaInicio": "2026-08-20",
      "fechaPrevistaEjecucion": "2026-11-30",
      "estado": "PRE-DISEÑO",
      "idEstadoPlan": 1,
      "adelantoFecha": "NO",
      "tieneEvidenciaPreliminar": false,
      "nombreArchivoEvidencia": null
    }
  ],
  "pageable": {
    "pageNumber": 0,
    "pageSize": 15,
    "sort": {
      "sorted": true,
      "unsorted": false,
      "empty": false
    }
  },
  "totalElements": 48,
  "totalPages": 4,
  "last": false,
  "first": true,
  "numberOfElements": 2,
  "empty": false
}
```

### 6.2 Response 200 OK: GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/evidencia-url

```json
{
  "itemplan": "26-9913427334",
  "nombreArchivo": "sustento_tecnico_preliminar_vsu0.pdf",
  "downloadUrl": "https://fija-documentos-evidencias-pin-prod.s3.us-east-1.amazonaws.com/evidencias/26-9913427334/sustento_tecnico_preliminar_vsu0.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE%2F20261109%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261109T220000Z&X-Amz-Expires=900&X-Amz-SignedHeaders=host&X-Amz-Signature=d2c67293a89e96f1234567890abcdef1234567890abcdef1234567890abcdef",
  "expirationEpochSeconds": 1794273300,
  "duracionMinutos": 15
}
```

### 6.3 Response 422 Unprocessable Entity: Falta de EECC en Sesión (`MSG-FIJ-721`)

```json
{
  "timestamp": "2026-11-09T22:05:00Z",
  "status": 422,
  "error": "Unprocessable Entity",
  "code": "MSG-FIJ-721",
  "message": "Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada.",
  "path": "/api/v1/fija/planta-interna/cotizaciones"
}
```

### 6.4 Response 403 Forbidden: Falta de Permiso DB ID 96 (`MSG-FIJ-722`)

```json
{
  "timestamp": "2026-11-09T22:05:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-722",
  "message": "Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN.",
  "path": "/api/v1/fija/planta-interna/cotizaciones"
}
```

### 6.5 Response 404 Not Found: Archivo de Evidencia No Disponible (`MSG-FIJ-725`)

```json
{
  "timestamp": "2026-11-09T22:05:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-FIJ-725",
  "message": "El archivo de evidencia técnica no se encuentra disponible para descarga.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-9913427334/evidencia-url"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Canal / Recurso | Protocolo / Modo | Entidad o Payload | Propósito Arquitectural |
|---|:---:|---|---|
| Aurora PostgreSQL | JDBC / Síncrono | `planobra`, `evidencia_alta_pin` | Consulta de expedientes, cálculo de paginación y verificación de archivos adjuntos. |
| Amazon S3 API | HTTPS / Síncrono | Presigned URL Signature v4 | Generación segura de URLs efímeras con firma criptográfica (15 min) para descarga directa. |
| AWS MSK (Kafka) | Binario / Asíncrono | `com.telecom.fija.pin.cotizacion.consultada` | Emisión de eventos de auditoría sobre consultas masivas y descargas de sustentos. |

---

## 8. Modelo de Datos PostgreSQL DDL (Amazon Aurora)

```sql
-- Esquema de Catálogos Corporativos
CREATE SCHEMA IF NOT EXISTS fija_catalogo;

-- Esquema Transaccional de Planta Interna
CREATE SCHEMA IF NOT EXISTS fija_planta_interna;

-- Tabla de Subproyectos
CREATE TABLE IF NOT EXISTS fija_catalogo.subproyecto (
    id_subproyecto SERIAL PRIMARY KEY,
    id_proyecto INT NOT NULL,
    subproyecto_desc VARCHAR(150) NOT NULL,
    codigo_subproyecto VARCHAR(50) NOT NULL UNIQUE,
    tipo_planta VARCHAR(10) DEFAULT 'INTERNA',
    activo BOOLEAN DEFAULT TRUE,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Zonales Operativas
CREATE TABLE IF NOT EXISTS fija_catalogo.zonal (
    id_zonal SERIAL PRIMARY KEY,
    zonal_desc VARCHAR(100) NOT NULL,
    codigo_zonal VARCHAR(20) NOT NULL UNIQUE,
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de Centrales Técnicas (MDF / Nodo)
CREATE TABLE IF NOT EXISTS fija_catalogo.central (
    id_central SERIAL PRIMARY KEY,
    id_zonal INT NOT NULL REFERENCES fija_catalogo.zonal(id_zonal),
    codigo_central VARCHAR(20) NOT NULL UNIQUE,
    nombre_central VARCHAR(150) NOT NULL,
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de Empresas Colaboradoras (EECC)
CREATE TABLE IF NOT EXISTS fija_catalogo.empresa_colaboradora (
    id_empresa_colab SERIAL PRIMARY KEY,
    empresa_colab_desc VARCHAR(150) NOT NULL UNIQUE,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de Obras de Planta Interna (Plan Obra)
CREATE TABLE IF NOT EXISTS fija_planta_interna.planobra (
    itemplan VARCHAR(20) PRIMARY KEY,
    id_subproyecto INT NOT NULL REFERENCES fija_catalogo.subproyecto(id_subproyecto),
    id_central INT NOT NULL REFERENCES fija_catalogo.central(id_central),
    id_empresa_colab INT NOT NULL REFERENCES fija_catalogo.empresa_colaboradora(id_empresa_colab),
    nombre_plan VARCHAR(255) NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_prevista_ejecucion DATE NOT NULL,
    id_estado_plan INT NOT NULL DEFAULT 1, -- 1: PRE-DISEÑO, 2: DISEÑO (re-cotización tras rechazo de cotización/PTR)
    adelanto_fecha VARCHAR(2) DEFAULT 'NO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Evidencias de Alta (Sustento Técnico Preliminar Opcional)
CREATE TABLE IF NOT EXISTS fija_planta_interna.evidencia_alta_pin (
    id_evidencia SERIAL PRIMARY KEY,
    itemplan VARCHAR(20) NOT NULL UNIQUE REFERENCES fija_planta_interna.planobra(itemplan) ON DELETE CASCADE,
    s3_key VARCHAR(500) NOT NULL,
    nombre_archivo VARCHAR(255) NOT NULL,
    tamano_bytes BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices B-Tree para optimización de consultas de bandeja (< 25 ms)
CREATE INDEX IF NOT EXISTS idx_planobra_pin_eecc_estado 
ON fija_planta_interna.planobra(id_empresa_colab, id_estado_plan);

CREATE INDEX IF NOT EXISTS idx_planobra_pin_subproy_zonal 
ON fija_planta_interna.planobra(id_subproyecto, id_central);

CREATE INDEX IF NOT EXISTS idx_planobra_pin_fechas 
ON fija_planta_interna.planobra(fecha_inicio, fecha_prevista_ejecucion);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador EECC / Gestor TDP
    participant UI as Angular 18+ (Bandeja Cotización)
    participant Gateway as AWS API Gateway (Kong / Ocelot)
    participant Backend as Spring Boot 3 (fija-service)
    participant DB as Amazon Aurora PostgreSQL
    participant S3 as Amazon S3 (Bucket Evidencias)
    participant MSK as AWS MSK (Apache Kafka)

    Note over Usuario,UI: 1. Acceso a la Bandeja y Consulta Paginada
    Usuario->>UI: Ingresa a /bandejaCotizacion con filtros activos
    UI->>Gateway: GET /api/v1/fija/planta-interna/cotizaciones?page=0&size=15...
    Gateway->>Gateway: Validar firma JWT y Scope fija:cotizacion_pin:read
    Gateway->>Backend: Reenviar solicitud inyectando claims de usuario

    alt Usuario es Empresa Colaboradora (EECC ID 127)
        Backend->>Backend: Extraer claim custom:eecc_id (RN-FIJ-017)
        Backend->>DB: SELECT * FROM planobra po LEFT JOIN evidencia_alta_pin ev WHERE po.id_empresa_colab = :eeccId AND po.id_estado_plan IN (1, 2) LIMIT 15 OFFSET 0
    else Usuario es Gestor TDP (Supervisión Nacional)
        Backend->>DB: SELECT * FROM planobra po LEFT JOIN evidencia_alta_pin ev WHERE po.id_estado_plan IN (1, 2) AND (filtros opcionales) LIMIT 15 OFFSET 0
    end

    DB-->>Backend: Retorna 15 registros y totalElements = N
    Backend->>MSK: Publicar evento com.telecom.fija.pin.cotizacion.consultada
    Backend-->>Gateway: HTTP 200 OK con PagedModel JSON
    Gateway-->>UI: HTTP 200 OK
    UI-->>Usuario: Renderiza grilla con columna Evidencia, 11 columnas técnicas y VER LOG

    Note over Usuario,S3: 2. Descarga de Archivo de Evidencia Preliminar
    opt Usuario hace clic en ícono de archivo (Columna Evidencia)
        Usuario->>UI: Clic en lnkDescargaEvidencia (Itemplan 26-9913427334)
        UI->>Gateway: GET /api/v1/fija/planta-interna/cotizaciones/26-9913427334/evidencia-url
        Gateway->>Backend: Reenviar con token autenticado
        Backend->>DB: Consultar s3_key en evidencia_alta_pin
        DB-->>Backend: Retorna s3_key y metadata de archivo
        Backend->>S3: Generar Presigned URL (HTTP GET, TTL = 15 min)
        S3-->>Backend: URL firmada temporal
        Backend-->>Gateway: HTTP 200 OK con downloadUrl
        Gateway-->>UI: HTTP 200 OK con URL
        UI->>S3: GET directo a downloadUrl (Descarga nativa en browser)
        S3-->>Usuario: Archivo descargado en cliente
    end

    Note over Usuario,UI: 3. Navegación a Detalle de Obra
    opt Clic en Código ITEMPLAN
        Usuario->>UI: Clic en enlace 26-9913427334
        UI-->>Usuario: Redirección reactiva a /detalleIP?item=26-9913427334 (HU-FIJ-245)
    end
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:**
  * Uso estricto de URI en minúsculas y kebab-case para recursos REST (`/api/v1/fija/planta-interna/cotizaciones`).
  * Respuestas de error estructuradas conforme a la especificación RFC 7807 (`ProblemDetail`) incluyendo código de error interno (`code: MSG-FIJ-XXX`), estampa de tiempo y detalles operativos.
* **CoE Seguridad y DevSecOps:**
  * Aislamiento multitenant a nivel de aplicación: ningún usuario de contrata puede sortear el filtro de `id_empresa_colab` ya que la consulta SQL vincula obligatoriamente el claim criptográfico del token.
  * Los buckets de Amazon S3 mantienen bloqueo de acceso público total (`Block Public Access`), permitiendo el consumo exclusivamente mediante firmas `SigV4` efímeras generadas por el rol IAM de ECS Fargate.
* **CoE Observabilidad:**
  * Registro de logs en formato estructurado JSON con correlación `traceId` y `spanId` compatibles con OpenTelemetry y AWS X-Ray.
  * Métricas Micrometer de conteo y tiempo: `timer("fija.pin.cotizacion.consulta", "perfil", userRole)`.
* **CoE FinOps:**
  * Implementación de paginación obligatoria con tope máximo de 100 registros por llamada (`max-page-size: 100`) para evitar picos de memoria en Fargate y consumo excesivo de I/O en Aurora.
  * Descargas de archivos desacopladas hacia S3 para no saturar el tráfico saliente de las interfaces de red de los contenedores de backend.

---

## 11. Quality Gates Técnicos

* **DoR Técnico (Definition of Ready):**
  - [x] Contrato OpenAPI 3.0 para consulta paginada, catálogos y URL prefirmada documentado.
  - [x] Modelo DDL en PostgreSQL Aurora con esquemas, restricciones e índices B-Tree diseñado.
  - [x] Arquitectura de seguridad ABAC para aislamiento de contratas especificada.
  - [x] Diagrama de secuencia E2E con Mermaid nativo blindado contra errores léxicos.

* **DoD Técnico (Definition of Done):**
  - [ ] Pruebas unitarias de repositorios y controladores con cobertura de código $\ge 85\%$.
  - [ ] Pruebas de integración con Testcontainers (PostgreSQL y LocalStack S3) en verde.
  - [ ] Pruebas de seguridad ABAC verificando que un usuario de EECC A nunca recibe obras de EECC B.
  - [ ] Análisis SonarQube con 0 vulnerabilidades de seguridad y deuda técnica $< 5\%$.
  - [ ] Pipeline CI/CD ejecutado satisfactoriamente y desplegado en ambiente de Staging.
