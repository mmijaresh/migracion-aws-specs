---
id: HU-PAN-011
title: "Especificación Técnica (SDD): Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-017
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-011 -- Especificación Técnica (SDD): Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura — Zero Side-Effects on Read)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3, el modelo de lectura en Amazon Aurora PostgreSQL 16 (Read Replica), las reglas de validación geográfica de coordenadas y el componente host Angular 17+ (`DetalleConsultaObraComponent`) para proyectar la **Ficha Técnica**, la **Última Bitácora**, las **Observaciones/Alertas de Quiebre** y el **Visor Cartográfico Interactivo** de un Itemplan Hijo dentro de `ms-pangeaco-query`, alineado al flujo oficial `FLUJO-PAN-002`.

### 1.1 Responsabilidades Principales
1. **Consulta Integral de Obra Hija (`GET /api/v1/pangeaco/itemplans/{itemplan}/detalle-integral`):**
   - Validar el formato estricto de `itemplan` mediante `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")` (13 caracteres, `400 Bad Request`).
   - Cargar la obra desde `pangeaco.itemplan` haciendo `JOIN` con `itemplan_madre`, `proyecto`, `subproyecto`, `estado_plan` y `empresa_colab`. Si no existe $\rightarrow$ `404 Not Found` (`MSG-PAN-001`).
   - Aplicar segregación multitenant (`RN-GLO-002`): si el JWT posee `ROLE_EECC`, verificar estrictamente `itemplan.id_empresa_colab == jwt.empresaColabId`; ante discrepancia $\rightarrow$ `403 Forbidden` (`MSG-ERR-001`).
   - Resolver la **última bitácora** mediante consulta indexada `ORDER BY fecha_registro DESC, id_bitacora DESC LIMIT 1` sobre `pangeaco.itemplan_bitacora_situacion` + `catalogo_situacion` (si no hay filas, proyectar `descripcion: "Sin situaciones registradas"`).
   - Resolver la **observación de validación técnica** (`pangeaco.itemplan_validacion_observacion`) y el **quiebre activo** (`pangeaco.itemplan_quiebre`, exponiendo `hasQuiebre: true` y `comentarioRechazo` solo cuando exista quiebre vigente).
   - Validar territorialmente las coordenadas (`latitud`, `longitud`): verificar no nulas, finitas, distintas de `0.0` y dentro de la envolvente geográfica nacional del Perú (`latitud ∈ [-18.50, 0.10]` y `longitud ∈ [-81.50, -68.50]`). Si incumplen $\rightarrow$ retornar `ubicacion.coordenadasValidas = false`, `ubicacion.mapaNoticeCode = "MSG-PAN-015"` y `ubicacion.mapaNoticeMessage` sin fallar la respuesta (`HTTP 200 OK`).
   - Calcular `pestanaActivaPorDefecto` (`LICENCIA`, `EN_OBRA`, `LIQUIDADO` o `TERMINADO`) a partir de `estado_plan.codigo` para sincronizar el contenedor anfitrión de `HU-PAN-012`.
2. **Garantía Física de Inmutabilidad (`RN-PAN-005`):**
   - Toda la capa de servicio opera bajo `@Transactional(readOnly = true)` contra el **Reader Endpoint** de Aurora PostgreSQL con el rol de base de datos `pangea_readonly` (exclusivamente privilegios `SELECT`), haciendo técnicamente imposible reproducir la anomalía legacy de actualización silenciosa hacia `TERMINADO`.
3. **Georreferenciación Limpia en Frontend (Angular 17+):**
   - Prohibición explícita de invocar `navigator.geolocation` en el navegador. El componente de mapa utiliza exclusivamente `ubicacion.latitud` y `ubicacion.longitud` retornadas por `ms-pangeaco-query` con nivel de zoom urbano por defecto `15` (rango permitido `14-16`).

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── DetalleConsultaItemplanController.java
├── service/
│   ├── DetalleConsultaQueryService.java
│   └── CoordenadaTerritorialValidator.java
├── repository/
│   ├── ItemplanDetalleReadRepository.java
│   ├── BitacoraSituacionReadRepository.java
│   ├── ObservacionValidacionReadRepository.java
│   └── QuiebreItemplanReadRepository.java
├── model/
│   ├── ItemplanReadEntity.java
│   ├── BitacoraSituacionReadEntity.java
│   ├── ObservacionValidacionReadEntity.java
│   └── QuiebreItemplanReadEntity.java
├── dto/
│   └── response/
│       ├── DetalleIntegralItemplanResponseDTO.java
│       ├── InfoObraDTO.java
│       ├── UltimaBitacoraDTO.java
│       ├── QuiebreObraDTO.java
│       └── UbicacionObraDTO.java
├── security/
│   └── TenantSecurityContextExtractor.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación de `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless, HPA sobre CPU/latencia. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Servicio Cartográfico (Frontend)** | Google Maps JavaScript API (`@angular/google-maps`) | Carga asíncrona lazy del script con API Key restringida por HTTP Referrer en AWS Secrets/SSM + pipeline CI/CD; controles de zoom, paneo y vista Mapa/Satélite. |
| **Frontend Microfrontend** | Angular 17+ (`DetalleConsultaObraComponent`) | Standalone Component con Angular Signals, layout responsivo en 2 columnas + contenedor anfitrión de pestañas `HU-PAN-012`, cero uso de `navigator.geolocation`. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados con `X-Correlation-Id`, métricas de latencia `/detalle-integral` y conteo de obras con `MSG-PAN-015`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Verifica disponibilidad del proceso JVM.
* `GET /actuator/health/readiness` — Verifica disponibilidad del pool HikariCP contra Aurora Read Replica (`SELECT 1`).
* `GET /actuator/prometheus` — Expone percentiles $p50/p95/p99$ de `GET /detalle-integral` y métricas de `coordenadas_invalidas_total`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login corporativo (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:itemplans:read` o usuario `ROLE_EECC` intenta consultar obra de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + auditoría de seguridad en CloudWatch. |
| **`PAN-MASK-400`** | `400` | Path param `itemplan` incumple `^\d{2}-\d{10}$` | `MSG-PAN-009` | Validación `@Pattern` en capa Controller antes de tocar Aurora. |
| **`PAN-IP-404`** | `404` | Código de Itemplan Hijo no existe en `pangeaco.itemplan` | `MSG-PAN-001` | Vista controlada en Angular con botón de retorno a `HU-PAN-007`. |
| **`PAN-MAP-200`** | `200` | Coordenadas nulas o fuera del rango territorial (`lat/lng`) | `MSG-PAN-015` | Degradación elegante: entrega ficha completa con `coordenadasValidas: false` y aviso `MSG-PAN-015`. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de consulta y opción de reintento manual. |
| **`PAN-INT-500`** | `500` | Error no controlado de infraestructura o conectividad BD | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '25-559' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso multitenant denegado al detalle del Itemplan 25-5592500056 para usuario EECC.`
* `ms-pangeaco-query: code--> 404:message->MSG-PAN-001: No se encontró el Itemplan 25-9999999999 en el repositorio histórico.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar detalle integral del Itemplan 25-5592500056.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al proyectar ficha técnica del Itemplan 25-5592500056.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación y Seguridad:** API Gateway valida firma JWT y expiración; Spring Security verifica scope `pangeaco:itemplans:read` y roles autorizados. `DetalleConsultaItemplanController` valida la máscara `^\d{2}-\d{10}$`.
2. **Lectura Consolidada en Read Replica (`DetalleConsultaQueryService`):**
   - Bajo `@Transactional(readOnly = true)`, ejecuta una consulta proyectada (DTO projection) sobre `itemplan`, `itemplan_madre`, `proyecto`, `subproyecto`, `estado_plan` y `empresa_colab`.
   - Valida existencia (`404 / MSG-PAN-001`) y pertenencia multitenant EECC (`403 / MSG-ERR-001`).
   - En consultas indexadas ligeras (o `LEFT JOIN LATERAL` único en PostgreSQL 16), obtiene: (i) la situación más reciente en `itemplan_bitacora_situacion`, (ii) la última observación en `itemplan_validacion_observacion` y (iii) el registro de quiebre activo en `itemplan_quiebre`.
3. **Validación Territorial de Coordenadas (`CoordenadaTerritorialValidator`):**
   - Evalúa que `latitud` y `longitud` sean decimales válidos dentro de la envolvente del territorio peruano (`-18.50 <= latitud <= 0.10`, `-81.50 <= longitud <= -68.50`).
   - Si son válidas: `coordenadasValidas = true`, `zoomSugerido = 15`, `mapaNoticeCode = null`.
   - Si no son válidas o son nulas: `coordenadasValidas = false`, `latitud = null`, `longitud = null`, `mapaNoticeCode = "MSG-PAN-015"`.
4. **Renderizado en Angular 17+ (`DetalleConsultaObraComponent`):**
   - Proyecta el panel `Info. Obra` (formateando estampas ISO-8601 UTC a `America/Lima`), tarjeta `Descripción última bitácora`, bloques condicionales `Observación` y `Comentario de rechazo`.
   - Si `ubicacion.coordenadasValidas === true`, inicializa `<google-map>` centrado en `{ lat, lng }` con marcador en la obra; si es `false`, renderiza el contenedor vacío con `MSG-PAN-015` sin cargar el SDK cartográfico (optimización FinOps de cuota Google Maps API).
   - Monta el componente hijo de pestañas (`HU-PAN-012`) pasándole `itemplan` y `pestanaActivaPorDefecto`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/itemplans/{itemplan}/detalle-integral` | `pangeaco:itemplans:read` | Obtiene la Ficha Técnica maestra, última bitácora, observación técnica, alerta de quiebre, ubicación georreferenciada validada y pestaña inicial del ciclo de vida en modo 100% solo lectura. |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| `X-Correlation-Id` | Header | `UUID` | No | Identificador de traza distribuida E2E. |
| `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")` — Código de 13 caracteres de la obra hija. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `infoObra.itemplan` | `string` | `"25-5592500056"` | Código identificador de la obra hija. |
| `infoObra.itemplanMadre` | `string` | `"M-EXT-24-10-002"` | Código de la Obra Madre rectora (`RN-PAN-001`). |
| `infoObra.fechaRegistro` | `string` | `"2025-03-26T15:53:42Z"` | Estampa de alta original ISO-8601 UTC. |
| `infoObra.fechaUltimoEstado` | `string` | `"2025-04-01T21:53:55Z"` | Estampa de última transición operativa ISO-8601 UTC. |
| `infoObra.nombrePlan` | `string` | `"Halcones III(Oled Inmobiliaria)-SURQUILLO"` | Denominación de la obra o `null` (UI muestra `"-"`). |
| `infoObra.proyecto` | `string` | `"PLAN 2024"` | Nombre del proyecto asociado. |
| `infoObra.subproyecto` | `string` | `"CABLEADO DE EDIFICIOS (CV)"` | Subproyecto específico de la obra. |
| `infoObra.estadoPlan` | `string` | `"CERTIFICADO"` | Estado operativo vigente de la obra. |
| `infoObra.cantidad` | `integer` | `50` | Factor planificado (accesos/departamentos). |
| `infoObra.fase` | `string` | `"2025"` | Año o fase de despliegue. |
| `infoObra.fechaInicio` | `string` | `"2025-03-26"` | Fecha de inicio (`YYYY-MM-DD`) o `null`. |
| `infoObra.fechaPrevEjecucion` | `string` | `"2025-04-25"` | Fecha prevista de ejecución (`YYYY-MM-DD`) o `null`. |
| `ultimaBitacora.tieneRegistros` | `boolean` | `true` | Indica si existen situaciones registradas en bitácora. |
| `ultimaBitacora.descripcion` | `string` | `"Terminado con Potencia"` | Última situación reportada o `"Sin situaciones registradas"`. |
| `ultimaBitacora.fechaRegistro` | `string` | `"2025-03-31T19:10:00Z"` / `null` | Estampa de la última situación reportada. |
| `observacionValidacion` | `string` | `"Validación conforme."` / `null` | Observación técnica registrada en supervisión. |
| `quiebre.hasQuiebre` | `boolean` | `false` | Bandera de quiebre/rechazo activo. |
| `quiebre.comentarioRechazo` | `string` | `null` | Motivo/comentario de rechazo si `hasQuiebre = true`. |
| `ubicacion.latitud` | `number` | `-12.104796807737209` / `null` | Coordenada decimal de latitud validada o `null`. |
| `ubicacion.longitud` | `number` | `-77.02197521925275` / `null` | Coordenada decimal de longitud validada o `null`. |
| `ubicacion.coordenadasValidas` | `boolean` | `true` | Resultado de la validación territorial (`RN-PAN-017`). |
| `ubicacion.zoomSugerido` | `integer` | `15` | Nivel de zoom urbano por defecto (`14-16`). |
| `ubicacion.proveedor` | `string` | `"PANGEA"` | Razón social o nombre comercial de la EECC. |
| `ubicacion.zonal` | `string` | `"LIMA METROPOLITANA"` / `null` | Zonal geográfica asignada. |
| `ubicacion.codigoCentral` | `string` | `"CENTRAL SURQUILLO"` / `null` | Central o nodo ancla vinculado. |
| `ubicacion.mapaNoticeCode` | `string` | `null` / `"MSG-PAN-015"` | Código de aviso cuando `coordenadasValidas = false`. |
| `ubicacion.mapaNoticeMessage` | `string` | `null` / `"Las coordenadas..."` | Texto oficial de `MSG-PAN-015` cuando aplica. |
| `pestanaActivaPorDefecto` | `string` | `"TERMINADO"` | Pestaña inicial recomendada (`LICENCIA`, `EN_OBRA`, `LIQUIDADO`, `TERMINADO`) para `HU-PAN-012`. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Detalle Integral Exitoso con Coordenadas Válidas (`HTTP 200 OK`)

```json
{
  "infoObra": {
    "itemplan": "25-5592500056",
    "itemplanMadre": "M-EXT-24-10-002",
    "fechaRegistro": "2025-03-26T15:53:42Z",
    "fechaUltimoEstado": "2025-04-01T21:53:55Z",
    "nombrePlan": "Halcones III(Oled Inmobiliaria)-SURQUILLO",
    "proyecto": "PLAN 2024",
    "subproyecto": "CABLEADO DE EDIFICIOS (CV)",
    "estadoPlan": "CERTIFICADO",
    "cantidad": 50,
    "fase": "2025",
    "fechaInicio": "2025-03-26",
    "fechaPrevEjecucion": "2025-04-25"
  },
  "ultimaBitacora": {
    "tieneRegistros": true,
    "descripcion": "Terminado con Potencia",
    "fechaRegistro": "2025-03-31T19:10:00Z"
  },
  "observacionValidacion": null,
  "quiebre": {
    "hasQuiebre": false,
    "comentarioRechazo": null
  },
  "ubicacion": {
    "latitud": -12.104796807737209,
    "longitud": -77.02197521925275,
    "coordenadasValidas": true,
    "zoomSugerido": 15,
    "proveedor": "PANGEA",
    "zonal": "LIMA METROPOLITANA",
    "codigoCentral": "CENTRAL SURQUILLO",
    "mapaNoticeCode": null,
    "mapaNoticeMessage": null
  },
  "pestanaActivaPorDefecto": "TERMINADO"
}
```

### 7.2 Detalle Integral con Coordenadas Inválidas o Ausentes (`HTTP 200 OK` — `MSG-PAN-015`)

```json
{
  "infoObra": {
    "itemplan": "25-5592500088",
    "itemplanMadre": "M-EXT-24-10-002",
    "fechaRegistro": "2025-03-20T14:00:00Z",
    "fechaUltimoEstado": "2025-03-22T18:30:00Z",
    "nombrePlan": "Edificio Norte - LOS OLIVOS",
    "proyecto": "PLAN 2024",
    "subproyecto": "CABLEADO DE EDIFICIOS (CV)",
    "estadoPlan": "EN OBRA",
    "cantidad": 32,
    "fase": "2025",
    "fechaInicio": "2025-03-21",
    "fechaPrevEjecucion": "2025-04-20"
  },
  "ultimaBitacora": {
    "tieneRegistros": false,
    "descripcion": "Sin situaciones registradas",
    "fechaRegistro": null
  },
  "observacionValidacion": null,
  "quiebre": {
    "hasQuiebre": false,
    "comentarioRechazo": null
  },
  "ubicacion": {
    "latitud": null,
    "longitud": null,
    "coordenadasValidas": false,
    "zoomSugerido": null,
    "proveedor": "COBRA PERU S.A.",
    "zonal": "LIMA NORTE",
    "codigoCentral": null,
    "mapaNoticeCode": "MSG-PAN-015",
    "mapaNoticeMessage": "Las coordenadas geográficas no se encuentran registradas para esta obra o presentan valores no válidos para su geolocalización."
  },
  "pestanaActivaPorDefecto": "EN_OBRA"
}
```

### 7.3 Obra Inexistente (`HTTP 404 Not Found` — `MSG-PAN-001`)

```json
{
  "timestamp": "2026-12-07T05:35:00Z",
  "status": 404,
  "error": "Not Found",
  "code": "MSG-PAN-001",
  "message": "No se encontró la obra solicitada o el código de Itemplan no existe en el repositorio histórico.",
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-1234567890ef",
  "path": "/api/v1/pangeaco/itemplans/25-9999999999/detalle-integral"
}
```

### 7.4 Acceso Multitenant Denegado (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T05:35:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar el detalle de esta obra.",
  "correlationId": "d4e5f6a7-b8c9-0123-def0-4567890123bc",
  "path": "/api/v1/pangeaco/itemplans/25-5592500056/detalle-integral"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Ficha Técnica, Bitácora y Ubicación** | Aurora PG Read Replica (`itemplan`, `itemplan_bitacora_situacion`, `itemplan_quiebre`, `itemplan_validacion_observacion`) | REST JSON hacia Angular (`DetalleConsultaObraComponent`) | `READ-ONLY` | Consulta única con `LEFT JOIN LATERAL` e índices descendentes por fecha; rol `pangea_readonly` impide escrituras. |
| **Visor Cartográfico** | Google Maps JavaScript API (cliente Angular) | Renderizado interactivo en navegador | `CLIENT-ONLY` | Solo invoca carga del mapa cuando `coordenadasValidas === true` (ahorro de cuota FinOps); prohibido `navigator.geolocation`. |
| **Amazon S3 / Eventos Kafka** | N/A | N/A | `NONE` | La vista maestra no manipula binarios ni emite eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
CREATE TABLE IF NOT EXISTS pangeaco.catalogo_situacion (
    id_situacion          INTEGER PRIMARY KEY,
    descripcion           VARCHAR(200) NOT NULL,
    estado_registro       VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_bitacora_situacion (
    id_bitacora           BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    id_situacion          INTEGER NOT NULL REFERENCES pangeaco.catalogo_situacion(id_situacion),
    comentario            TEXT,
    nombre_archivo        VARCHAR(255),
    s3_object_key         VARCHAR(600),
    content_type          VARCHAR(100),
    fecha_registro        TIMESTAMPTZ NOT NULL,
    usuario_registro      VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_validacion_observacion (
    id_observacion        BIGSERIAL PRIMARY KEY,
    itemplan              VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    observacion           TEXT NOT NULL,
    fecha_registro        TIMESTAMPTZ NOT NULL,
    usuario_registro      VARCHAR(150) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_bitacora_itemplan_fecha_desc
    ON pangeaco.itemplan_bitacora_situacion (itemplan, fecha_registro DESC, id_bitacora DESC);

CREATE INDEX IF NOT EXISTS idx_obs_validacion_itemplan_fecha_desc
    ON pangeaco.itemplan_validacion_observacion (itemplan, fecha_registro DESC, id_observacion DESC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN_MADRE ||--o{ ITEMPLAN : "agrupa_hijas (RN-PAN-001)"
    SUBPROYECTO ||--o{ ITEMPLAN : "clasifica"
    ESTADO_PLAN ||--o{ ITEMPLAN : "estado_actual"
    EMPRESA_COLAB ||--o{ ITEMPLAN : "ejecuta (RN-GLO-002)"
    ITEMPLAN ||--o{ ITEMPLAN_BITACORA_SITUACION : "registra_situaciones"
    CATALOGO_SITUACION ||--o{ ITEMPLAN_BITACORA_SITUACION : "tipifica"
    ITEMPLAN ||--o{ ITEMPLAN_VALIDACION_OBSERVACION : "registra_observaciones"
    ITEMPLAN ||--o{ ITEMPLAN_QUIEBRE : "registra_quiebres"

    ITEMPLAN {
        varchar itemplan PK
        varchar itemplan_madre FK
        int id_subproyecto FK
        int id_estado_plan FK
        int id_empresa_colab FK
        varchar nombre_plan
        int cantidad_factor_planificado
        varchar fase
        date fecha_inicio
        date fecha_prev_ejecucion
        timestamptz fecha_registro
        timestamptz fecha_ultimo_estado
        numeric latitud
        numeric longitud
        varchar zonal
        varchar codigo_central
    }
    ITEMPLAN_BITACORA_SITUACION {
        bigint id_bitacora PK
        varchar itemplan FK
        int id_situacion FK
        text comentario
        timestamptz fecha_registro
        varchar usuario_registro
    }
    ITEMPLAN_VALIDACION_OBSERVACION {
        bigint id_observacion PK
        varchar itemplan FK
        text observacion
        timestamptz fecha_registro
    }
    ITEMPLAN_QUIEBRE {
        bigint id_quiebre PK
        varchar itemplan FK
        boolean activo
        text comentario_rechazo
        timestamptz fecha_registro
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Gestor / Ingeniero / EECC / Auditor)
    participant UI as Angular 17+ (DetalleConsultaObraComponent)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as DetalleConsultaQueryService
    participant DB as Aurora PG (Read Replica)
    participant Maps as Google Maps JS API (Browser)

    Usuario->>UI: Clic en "Ingresar" sobre Itemplan 25-5592500056
    UI->>GW: GET /api/v1/pangeaco/itemplans/25-5592500056/detalle-integral
    GW->>Auth: Valida JWT y scope pangeaco:itemplans:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: SELECT proyección integral (itemplan + última bitácora + observación + quiebre)
    alt Itemplan no existe
        DB-->>Svc: Empty
        Svc-->>UI: HTTP 404 Not Found (MSG-PAN-001)
    else EECC no autorizada (RN-GLO-002)
        Svc-->>UI: HTTP 403 Forbidden (MSG-ERR-001)
    else Autorizado
        DB-->>Svc: Datos históricos completos (cero escrituras)
        Svc->>Svc: Valida coordenadas territoriales (RN-PAN-017)
        Svc-->>UI: HTTP 200 OK (infoObra, ultimaBitacora, quiebre, ubicacion, pestanaActivaPorDefecto)
        UI-->>Usuario: Renderiza Ficha Técnica y Última Bitácora
        alt ubicacion.coordenadasValidas == true
            UI->>Maps: Inicializa mapa en (latitud, longitud) con zoom 15 y marcador
            Maps-->>Usuario: Muestra mapa interactivo georreferenciado
        else Coordenadas nulas o fuera de rango
            UI-->>Usuario: Renderiza estado vacío informativo MSG-PAN-015 sin cargar mapa
        end
        UI-->>Usuario: Monta contenedor Gestionar Obra (HU-PAN-012)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad (`CoE Seguridad.md` / `Lineamiento DevSecOps.md`):** Validación JWT + RBAC + segregación EECC (`RN-GLO-002`) sobre el endpoint de detalle para evitar acceso directo por URL (IDOR); rol Aurora exclusivo `SELECT` garantiza físicamente `RN-PAN-005`; API Key de Google Maps restringida por HTTP Referrer y aprovisionada por pipeline sin secretos en el repositorio; prohibición de `navigator.geolocation`.
* **Gobierno de API (`Gobierno API.md`):** Endpoint RESTful canónico `/api/v1/pangeaco/itemplans/{itemplan}/detalle-integral` alineado a `FLUJO-PAN-002`, JSON `camelCase`, ISO-8601 UTC y especificación OpenAPI 3.0.3.
* **CoE FinOps / FrontEnd (`CoE FinOps.md` / `FrontEnd.md`):** Carga diferida (lazy) del SDK de Google Maps únicamente cuando `coordenadasValidas === true` para evitar consumo innecesario de cuota de mapas en obras sin coordenadas; consulta consolidada con `LEFT JOIN LATERAL` evita múltiples roundtrips hacia Aurora.
* **CoE Observabilidad (`CoE Observabilidad.md`):** Trazas OpenTelemetry con `X-Correlation-Id`, patrón `{Servicio}: code--> {code}:message->{message}` y métricas de calidad de georreferenciación (`MSG-PAN-015`).

### 11.2 Checklist DoR / DoD Técnico
- [x] Contrato OpenAPI 3.0.3 `/detalle-integral`, validador territorial de coordenadas (`MSG-PAN-015`), índices descendentes DDL y arquitectura zero-write definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) validando ficha completa, obra sin bitácoras, quiebre activo, coordenadas inválidas/nulas (`MSG-PAN-015`), 404 (`MSG-PAN-001`), bloqueo multitenant (`MSG-ERR-001`) y verificación de cero escrituras SQL con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 250\text{ ms}$.
