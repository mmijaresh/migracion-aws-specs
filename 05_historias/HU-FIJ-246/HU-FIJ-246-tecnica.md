---
id: HU-FIJ-246
title: "Especificación Técnica: Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-246 — Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna

## 1. Alcance General y Propósito del Componente

La presente especificación técnica establece el diseño arquitectural Cloud-Native, contratos OpenAPI 3.0, modelo de datos relacional PostgreSQL, estrategias de indexación y diagramas de secuencia para el microservicio de consulta, filtrado multicriterio y exportación de Órdenes de Trabajo (PTR / PO) rechazadas de Planta Interna (`/bandejaRechazados`), enmarcado en la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este componente desacopla y moderniza la lógica monolítica legacy contenida en `controllers/cf_plantaInterna/C_bandeja_rechazadas.php` (`index`, `filtrarTablaRechazadas`), migrándola hacia un servicio de lectura optimizado (CQRS Query-side) implementado en **Spring Boot 3 (Java 21 LTS)** sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)** con réplica de lectura dedicada, caché distribuida en **Amazon ElastiCache for Redis** para catálogos maestros y frontend reactivo en **Angular 18+ (LTS)**. Garantiza la normalización algorítmica del código numérico crudo de estado `01` a la insignia de negocio `RECHAZADA`, la erradicación del input residual en blanco y la protección de accesos mediante Spring Security OAuth2 Resource Server bajo políticas de Segregación de Funciones (SoD).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Microservicio:** `fija-planta-interna-service`
* **Plataforma de Cómputo:** AWS ECS Fargate (Linux x86_64, tareas contenerizadas sin servidor).
* **Motor de Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con clúster Multi-AZ y réplica de lectura (*Reader Instance*).
* **Gestión de Identidad y Acceso:** AWS Cognito / Spring Security OAuth2 Resource Server con validación JWKS y ABAC.
* **Caché Distribuida:** Amazon ElastiCache for Redis 7.x (Cluster Mode habilitado) para amortiguar catálogos maestros de filtros.
* **Trazabilidad y Observabilidad:** AWS CloudWatch Logs, AWS X-Ray, OpenTelemetry Tracer, Micrometer Prometheus.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
server:
  port: 8080
  servlet:
    context-path: /

spring:
  application:
    name: fija-planta-interna-service
  datasource:
    url: jdbc:postgresql://${DB_READER_HOST:localhost}:5432/fija_db?currentSchema=fija
    username: ${DB_USER:usr_fija_app}
    password: ${DB_PASSWORD}
    driver-class-name: org.postgresql.Driver
    hikari:
      pool-name: HikariPool-FijaRechazadasReader
      maximum-pool-size: 30
      minimum-idle: 10
      idle-timeout: 300000
      max-lifetime: 1800000
      connection-timeout: 20000
      read-only: true
  jpa:
    open-in-view: false
    show-sql: false
    properties:
      hibernate:
        format_sql: false
        jdbc:
          fetch_size: 50
  data:
    redis:
      host: ${REDIS_HOST:localhost}
      port: ${REDIS_PORT:6379}
      timeout: 2000ms
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: https://cognito-idp.${AWS_REGION}.amazonaws.com/${COGNITO_USER_POOL_ID}
          jwk-set-uri: https://cognito-idp.${AWS_REGION}.amazonaws.com/${COGNITO_USER_POOL_ID}/.well-known/jwks.json

fija:
  planta-interna:
    rechazadas:
      id-tipo-planta: 2
      estado-rechazado: "01"
      estado-normalizado: "RECHAZADA"
      default-page-size: 15
      max-page-size: 100
      cache-ttl-filtros-horas: 12
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.read` | `DataSourceHealthIndicator` | `UP` | Conexión rechazada o latencia de consulta > 800 ms. (Severidad: Crítica). | Redirigir temporalmente lecturas al nodo primario (Master) mientras CloudWatch alerta al equipo SRE. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de AWS Cognito o validación de claves fallida. (Severidad: Alta). | Aplicar caché local de JWKS con fallback de 15 minutos e reintentos exponenciales. |
| `cache.redis` | `RedisHealthIndicator` | `UP` | Cluster Redis inalcanzable o tiempo de respuesta > 200 ms. (Severidad: Media). | Bypass de caché (*Circuit Breaker* abierto) consultando directamente las tablas maestras de Aurora DB. |
| `diskSpace` | `DiskSpaceHealthIndicator` | `UP` | Espacio libre en disco efímero Fargate < 1 GB. (Severidad: Media). | Limpieza de archivos temporales de exportación y alerta preventiva. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El microservicio implementa una arquitectura desacoplada orientada al alto rendimiento de lectura (Query Side), atendiendo la concurrencia de los gestores técnicos de Redes TDP:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /rechazadas?filtros...}} \text{API Gateway} \xrightarrow{\text{OAuth2 JWT Verification}} \text{Security Filter}$$
$$\implies \text{RechazadasController} \xrightarrow{\text{RechazadasQueryService}} \text{Spring Data JPA Criteria / Index Scan} \longrightarrow \text{Aurora Reader}$$
$$\implies \text{Normalización DTO ('01'}\rightarrow\text{'RECHAZADA')} \longrightarrow \text{HTTP 200 OK (PageResponseDto)}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-731: Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.`
* `Validación Parámetros`: code--> `400`:message->`Los parámetros de paginación o filtrado no cumplen con la especificación OpenAPI.`
* `Consulta Conforme`: code--> `200`:message->`Consulta ejecutada exitosamente retornando registros paginados normalizados.`
* `Error Interno`: code--> `500`:message->`Ha ocurrido un error inesperado al procesar la consulta en el servidor.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas de Negocio |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/rechazadas` | `GET` | `fija:po_rechazadas:read` | Consulta paginada y filtrada multicriterio de órdenes de trabajo rechazadas en Planta Interna. |
| `/api/v1/fija/planta-interna/rechazadas/filtros` | `GET` | `fija:po_rechazadas:read` | Consulta consolidada de catálogos maestros para los 6 selectores de cabecera con caché Redis. |
| `/api/v1/fija/planta-interna/rechazadas/exportar` | `GET` | `fija:po_rechazadas:read` | Descarga estructurada en streaming de la relación de órdenes rechazadas filtradas en formato Excel (.xlsx) o CSV UTF-8. |

### 5.1 Parámetros de Consulta para `GET /api/v1/fija/planta-interna/rechazadas`

| Parámetro | Tipo | Requerido | Valor por Defecto | Descripción y Validaciones |
|---|---|:---:|:---:|---|
| `idSubproyecto` | Long | No | null | Identificador del subproyecto técnico de Planta Interna. |
| `idEmpresaColab` | Long | No | null | Identificador de la Empresa Colaboradora (contratista). |
| `idZonal` | Long | No | null | Identificador de la demarcación zonal operativa. |
| `mesPrevisto` | Integer | No | null | Mes cronológico de ejecución prevista (rango válido: 1 a 12). |
| `idArea` | String | No | null | Área presupuestal técnica. Valores permitidos: `MO_PIN`, `MAT_PIN`. |
| `idUsuario` | Long | No | null | Identificador del usuario gestor asignado. |
| `search` | String | No | null | Cadena de búsqueda dinámica en texto libre sobre columnas PTR, Itemplan, Subproyecto o EECC. Sanitizado contra inyección SQL. |
| `page` | Integer | No | 0 | Índice de paginación zero-based ($\ge 0$). |
| `size` | Integer | No | 15 | Cantidad de registros por página (valores permitidos: 15, 30, 45, 100). |
| `sort` | String | No | `fecPrevista,desc` | Campo y dirección de ordenamiento (`columna,asc` o `columna,desc`). |

### 5.2 Parámetros para `GET /api/v1/fija/planta-interna/rechazadas/exportar`
* Incluye los mismos parámetros de filtrado multicriterio detallados en la Sección 5.1.
* `format` (String, Obligatorio): Formato del archivo generado. Valores válidos: `xlsx`, `csv`.
* Headers de respuesta:
  * `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (para `format=xlsx`)
  * `Content-Type: text/csv; charset=UTF-8` (para `format=csv`)
  * `Content-Disposition: attachment; filename="ptrs_rechazadas_pin_YYYYMMDD_HHmmss.[xlsx|csv]"`

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: `GET /api/v1/fija/planta-interna/rechazadas`

```json
{
  "content": [
    {
      "codigoPtr": "2019-25060013",
      "itemplan": "19-2520600013",
      "subproyecto": "ADECUACIONES INDOOR/OUTDOOR",
      "idSubproyecto": 142,
      "zonal": "ICA",
      "idZonal": 8,
      "empresaColaboradora": "LARI",
      "idEmpresaColab": 23,
      "area": "MO_PIN",
      "fecPrevista": "2020-01-01",
      "valorMat": 0.00,
      "valorMo": 129.57,
      "total": 129.57,
      "codigoEstado": "01",
      "estado": "RECHAZADA",
      "usuarioGestor": "jrodriguez",
      "permiteEdicion": true
    },
    {
      "codigoPtr": "2019-26110103",
      "itemplan": "19-2611100110",
      "subproyecto": "VIDEO DIGITAL",
      "idSubproyecto": 189,
      "zonal": "LIMA OESTE",
      "idZonal": 1,
      "empresaColaboradora": "COBRA",
      "idEmpresaColab": 14,
      "area": "MO_PIN",
      "fecPrevista": "2019-12-28",
      "valorMat": 4168.50,
      "valorMo": 453.50,
      "total": 4622.00,
      "codigoEstado": "01",
      "estado": "RECHAZADA",
      "usuarioGestor": "mgallegos",
      "permiteEdicion": true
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
  "totalElements": 2,
  "totalPages": 1,
  "last": true,
  "first": true,
  "numberOfElements": 2,
  "empty": false
}
```

### 6.2 Response 200 OK: `GET /api/v1/fija/planta-interna/rechazadas/filtros`

```json
{
  "subproyectos": [
    { "id": 142, "nombre": "ADECUACIONES INDOOR/OUTDOOR", "codigo": "PIN-ADEC" },
    { "id": 189, "nombre": "VIDEO DIGITAL", "codigo": "PIN-VDIG" }
  ],
  "empresasColaboradoras": [
    { "id": 14, "nombre": "COBRA", "ruc": "20100138241" },
    { "id": 23, "nombre": "LARI", "ruc": "20258193811" },
    { "id": 35, "nombre": "DOMINION", "ruc": "20381948291" }
  ],
  "zonales": [
    { "id": 1, "nombre": "LIMA OESTE" },
    { "id": 2, "nombre": "LIMA ESTE" },
    { "id": 8, "nombre": "ICA" }
  ],
  "meses": [
    { "numero": 1, "nombre": "Enero" },
    { "numero": 2, "nombre": "Febrero" },
    { "numero": 12, "nombre": "Diciembre" }
  ],
  "areas": [
    { "codigo": "MO_PIN", "descripcion": "Mano de Obra PIN" },
    { "codigo": "MAT_PIN", "descripcion": "Materiales PIN" }
  ]
}
```

### 6.3 Response 403 Forbidden: Fallo de Segregación de Funciones (SoD)

```json
{
  "type": "https://api.telecom.com/errors/forbidden",
  "title": "Acceso Denegado por Política SoD",
  "status": 403,
  "detail": "Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.",
  "instance": "/api/v1/fija/planta-interna/rechazadas",
  "code": "MSG-FIJ-731",
  "timestamp": "2026-11-09T17:40:00Z"
}
```

### 6.4 Response 400 Bad Request: Parámetro Inválido

```json
{
  "type": "https://api.telecom.com/errors/bad-request",
  "title": "Parámetro de Solicitud Inválido",
  "status": 400,
  "detail": "El parámetro 'mesPrevisto' debe ser un valor entero entre 1 y 12.",
  "instance": "/api/v1/fija/planta-interna/rechazadas",
  "code": "MSG-GLO-002",
  "timestamp": "2026-11-09T17:40:00Z"
}
```

---

## 7. Matriz de Sincronización S3, Kafka y Base de Datos

| Canal / Recurso | Tipo de Integración | Mecanismo y Patrón | Garantía de Entrega y Consistencia |
|---|---|---|---|
| `db.aurora.reader` | Lectura Relacional | Conexión directa a través de réplica de lectura Aurora con pool HikariCP. Consultas de solo lectura bajo aislamiento `READ_COMMITTED`. | Consistencia eventual respecto al nodo primario con latencia de réplica $< 20\text{ ms}$. |
| `cache.redis` | Caché en Memoria | Patrón *Cache-Aside* con serialización JSON para los catálogos de filtros de cabecera (`filtros:pin:rechazadas`). TTL: 12 horas. | Invalidación mediante evento de actualización de catálogos maestros o expiración temporal automática. |
| `export.streaming` | Descarga de Archivos | Procesamiento reactivo por bloques (*streaming*) directamente hacia el `HttpServletResponse` mediante Apache POI (SXSSFWorkbook) y OpenCSV. | Cero retención en almacenamiento S3; generación efímera en memoria para evitar saturación de disco. |
| `telemetry.cloudwatch` | Observabilidad | Publicación asíncrona de métricas de consulta, conteo de exportaciones y latencia de endpoints vía Micrometer Prometheus. | No bloqueante para el hilo HTTP principal. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

A continuación se especifica la estructura relacional y los índices compuestos B-Tree optimizados para responder a la consulta multicriterio de órdenes rechazadas en menos de $300\text{ ms}$:

```sql
-- Schema institucional de Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla de Cabecera de Órdenes de Trabajo de Planta Interna
CREATE TABLE IF NOT EXISTS fija.ptr_planta_interna (
    codigo_ptr VARCHAR(20) NOT NULL,
    itemplan VARCHAR(13) NOT NULL,
    id_subproyecto INTEGER NOT NULL,
    id_zonal INTEGER NOT NULL,
    id_empresa_colab INTEGER NOT NULL,
    id_area VARCHAR(10) NOT NULL DEFAULT 'MO_PIN',
    id_tipo_planta SMALLINT NOT NULL DEFAULT 2, -- 2: Planta Interna (PIN)
    fec_prevista DATE NOT NULL,
    mes_previsto SMALLINT GENERATED ALWAYS AS (EXTRACT(MONTH FROM fec_prevista)::SMALLINT) STORED,
    valor_material NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    valor_mo NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    total_ptr NUMERIC(14, 2) GENERATED ALWAYS AS (valor_material + valor_mo) STORED,
    estado_ptr VARCHAR(4) NOT NULL DEFAULT '01', -- '01': Rechazada
    usuario_registro VARCHAR(50) NOT NULL,
    usuario_asignado VARCHAR(50),
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    fecha_modificacion TIMESTAMPTZ,
    CONSTRAINT pk_ptr_planta_interna PRIMARY KEY (codigo_ptr),
    CONSTRAINT fk_ptr_planobra FOREIGN KEY (itemplan) REFERENCES fija.planobra(itemplan),
    CONSTRAINT fk_ptr_subproyecto FOREIGN KEY (id_subproyecto) REFERENCES fija.subproyecto(id),
    CONSTRAINT fk_ptr_zonal FOREIGN KEY (id_zonal) REFERENCES fija.zonal(id),
    CONSTRAINT fk_ptr_empresa_colab FOREIGN KEY (id_empresa_colab) REFERENCES fija.empresa_colaboradora(id),
    CONSTRAINT chk_total_coherente CHECK (total_ptr = valor_material + valor_mo)
);

-- Índices B-Tree compuestos para optimización de consulta multicriterio
-- 1. Índice primario de la bandeja de rechazadas: filtra por tipo de planta PIN y estado '01'
CREATE INDEX IF NOT EXISTS idx_ptr_pin_rechazadas_compuesto
ON fija.ptr_planta_interna (id_tipo_planta, estado_ptr, fec_prevista DESC)
WHERE id_tipo_planta = 2 AND estado_ptr = '01';

-- 2. Índice para acelerar filtros de subproyecto y contrata sobre órdenes rechazadas
CREATE INDEX IF NOT EXISTS idx_ptr_pin_rechazadas_filtros
ON fija.ptr_planta_interna (id_subproyecto, id_empresa_colab, id_zonal)
WHERE id_tipo_planta = 2 AND estado_ptr = '01';

-- 3. Índice para búsqueda rápida por texto en código de PTR e Itemplan
CREATE INDEX IF NOT EXISTS idx_ptr_pin_busqueda_trigram
ON fija.ptr_planta_interna USING gin (codigo_ptr gin_trgm_ops, itemplan gin_trgm_ops);

-- Comentarios de documentación técnica
COMMENT ON TABLE fija.ptr_planta_interna IS 'Cabecera de Peticiones de Trabajo (PTR) de Planta Interna';
COMMENT ON COLUMN fija.ptr_planta_interna.estado_ptr IS 'Código de estado interno: 01 representa RECHAZADA';
COMMENT ON COLUMN fija.ptr_planta_interna.total_ptr IS 'Importe total autogenerado: valor_material + valor_mo';
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

El siguiente diagrama detalla la interacción extremo a extremo entre el cliente web, los filtros de seguridad, el microservicio backend, la capa de caché y la réplica de base de datos Aurora:

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Angular 18 (Bandeja Rechazadas)
    participant GW as AWS API Gateway
    participant Sec as Spring Security (OAuth2 / ABAC)
    participant Ctrl as RechazadasController
    participant Svc as RechazadasQueryService
    participant Redis as Redis Cache
    participant DB as Aurora PostgreSQL (Reader)

    Gestor->>UI: Accede a /bandejaRechazados
    UI->>GW: GET /api/v1/fija/planta-interna/rechazadas/filtros
    GW->>Sec: Validar Bearer JWT y Scope fija:po_rechazadas:read
    Sec-->>GW: Token Válido (Claims TDP Conformes)
    GW->>Ctrl: GET .../rechazadas/filtros
    Ctrl->>Redis: GET "filtros:pin:rechazadas"
    alt Catálogo en Caché (Cache Hit)
        Redis-->>Ctrl: Retorna DTO de Filtros JSON
    else Catálogo no en Caché (Cache Miss)
        Ctrl->>DB: Consultar Subproyectos PIN, EECC, Zonales
        DB-->>Ctrl: Resultados maestros
        Ctrl->>Redis: SETEX "filtros:pin:rechazadas" 43200 (12h)
    end
    Ctrl-->>UI: 200 OK (Catálogos para selectores 2x3)

    UI->>GW: GET /api/v1/fija/planta-interna/rechazadas?page=0&size=15
    GW->>Sec: Validar Permisos y Claims
    Sec-->>GW: Autorizado
    GW->>Ctrl: GET .../rechazadas (Params: default)
    Ctrl->>Svc: consultarPtrsRechazadas(filtrosDto, pageable)
    Svc->>DB: SELECT * FROM fija.ptr_planta_interna WHERE id_tipo_planta=2 AND estado_ptr='01' ORDER BY fec_prevista DESC LIMIT 15
    DB-->>Svc: Retorna filas de órdenes (código 01)
    Svc->>Svc: Mapear a DTO normalizando estado_ptr '01' -> 'RECHAZADA'
    Svc-->>Ctrl: PageResponseDto[PtrRechazadaDto]
    Ctrl-->>UI: 200 OK (JSON con 12 columnas normalizadas)
    UI-->>Gestor: Renderiza grilla limpia con badge "RECHAZADA" y botones de acción

    opt Intento de Acceso por Empresa Colaboradora (SoD)
        actor Contrata as Operador EECC
        Contrata->>UI: Intenta acceder a /bandejaRechazados
        UI->>GW: GET /api/v1/fija/planta-interna/rechazadas
        GW->>Sec: Evaluar Claims: custom:tipo_usuario == 'CONTRATA'
        Sec-->>GW: Acceso Denegado (Violación SoD)
        GW-->>UI: 403 Forbidden (MSG-FIJ-731)
        UI-->>Contrata: Muestra pantalla de error de acceso
    end
```

---

## 10. Consideraciones Técnicas CoE y DevSecOps

### 10.1 CoE Gobierno API
* **Nomenclatura y Contratos:** Todos los identificadores JSON y DTOs utilizan convención `camelCase`. Las rutas siguen el estándar REST pluralizado en minúsculas con guiones (`/planta-interna/rechazadas`).
* **Paginación Estandarizada:** Implementa `Pageable` con índice base cero (`page=0`), tamaño de página acotado (`size` máximo 100) y metadatos de paginación normalizados (`totalElements`, `totalPages`, `last`, `first`).
* **Manejo Centralizado de Errores:** Las respuestas de error adoptan la especificación RFC 7807 (*Problem Details for HTTP APIs*) administrada mediante `@RestControllerAdvice`.

### 10.2 CoE Seguridad y Segregación de Funciones
* **Defensa en Profundidad:** Validación en dos capas:
  1. *Perimetral:* En AWS API Gateway mediante JWT Authorizer comprobando la firma criptográfica y expiración.
  2. *Aplicativa:* En Spring Security mediante la anotación `@PreAuthorize("hasAuthority('fija:po_rechazadas:read')")` y evaluación programática del claim institucional `custom:tipo_usuario == 'INTERNO_TDP'`.
* **Protección contra Inyección:** Todas las consultas dinámicas en Spring Data JPA emplean `CriteriaBuilder` con parámetros enlazados (*binding parameters*), imposibilitando la inyección SQL en el buscador de texto rápido.

### 10.3 Lineamiento DevSecOps y Calidad de Código
* **Escaneo Estático de Seguridad (SAST):** Análisis continuo con SonarQube. El código debe superar el Quality Gate institucional con cero vulnerabilidades críticas o altas y cero *hotspots* de seguridad sin auditar.
* **Escaneo de Contenedores y Dependencias:** Verificación automatizada con Trivy en el pipeline de GitLab CI/CD. La imagen base es distroless (`gcr.io/distroless/java21-debian12`) minimizando la superficie de ataque.

### 10.4 CoE Observabilidad y Trazabilidad
* **Logging Estructurado:** Logs en formato JSON con inyección automática de `traceId` y `spanId` compatibles con AWS X-Ray y OpenTelemetry para correlación distribuida.
* **Métricas de Rendimiento:** Exposición de métricas de tiempo de consulta de grilla y latencia de base de datos bajo el prefijo `fija.planta_interna.rechazadas.query.time` en `/actuator/prometheus`.

---

## 11. Quality Gates Técnicos y Criterios de Aceptación

### 11.1 Checklist Definition of Ready (DoR) Técnico
* [x] Contratos OpenAPI 3.0 definidos para consulta paginada, catálogos y exportación.
* [x] Modelo DDL en PostgreSQL Aurora diseñado con índices B-Tree compuestos para optimización de latencia $< 300\text{ ms}$.
* [x] Políticas RBAC y SoD formalizadas con Permiso DB ID 103 y exclusión estricta de contratistas.
* [x] Configuración de Spring Boot 3 y variables de entorno documentadas en YAML.

### 11.2 Checklist Definition of Done (DoD) Técnico
* [x] Código de servicios y controladores implementado en Java 21 con Spring Boot 3.
* [x] Pruebas unitarias con JUnit 5 y Mockito alcanzando cobertura de líneas $\ge 85\%$.
* [x] Pruebas de integración con Testcontainers (PostgreSQL y Redis) en verde.
* [x] Escaneo SonarQube superado con calificación "Quality Gate Passed".
* [x] Pipeline de CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
