---
id: HU-PAN-018
title: "Especificación Técnica (SDD): Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto"
epic: HL-PAN-005 Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-002
  - HU-PAN-004
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-011
  - RN-PAN-012
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-018 -- Especificación Técnica (SDD): Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define el contrato REST OpenAPI 3.0.3 para la bandeja paginada y exportable de 14 columnas **APROBACIÓN DE ACTA - ITEM MADRE**, el motor de resolución de visibilidad server-side por rol, subproyecto y etapa de firma (`RN-PAN-011`) sobre Amazon Aurora PostgreSQL 16 (Read Replica), y la integración Angular 17+ (`BandejaAprobacionActaComponent`) con los flujos transversales de Obras Hijas (`HU-PAN-002`), Evidencias de Campo en segundo nivel (`HU-PAN-010`) y descarga de Acta Oficial en S3 (`HU-PAN-006`) en `ms-pangeaco-query`.

### 1.1 Responsabilidades Principales
1. **Bandeja Paginada de Aprobación de Actas (`GET /api/v1/pangeaco/aprobaciones-acta-madre`):**
   - Exige token JWT OIDC válido con scope `pangeaco:aprobacion-acta:read` (`RN-GLO-002`).
   - Restringe obligatoriamente el universo a transacciones de certificación: `soc.tipo_solicitud = 'CERTIFICACION OC'`.
   - Resuelve la visibilidad en servidor mediante `AprobacionActaVisibilityResolver` (`RN-PAN-011`):
     * **Perfil Administrador (`ROLE_PANGEA_ADMIN` / `idPerfil = 1`) o Auditoría Global (`ROLE_AUDITOR_PANGEA`):** Omite el filtro operativo de `usuario_x_rol` / `rol_x_subproyecto`, proyectando el 100% de solicitudes `CERTIFICACION OC` en cualquier etapa de firma (`1..6`) y subproyecto (corrigiendo el defecto legacy que retornaba tabla vacía cuando un administrador no figuraba inscrito como aprobador de un subproyecto).
     * **Perfiles Operativos (`Jefe EECC` Rol 3, `Jefe de Obra` Rol 2, `Gerente` Rol 1):** Aplica `EXISTS` obligatorio contra `pangeaco.usuario_x_rol uxr JOIN pangeaco.rol_x_subproyecto rxs ON uxr.id_rol = rxs.id_rol` filtrado por `uxr.id_usuario = :jwtUserId AND rxs.id_subproyecto = ipm.id_subproyecto`, combinando la etapa activa del rol (`Rol 3` $\rightarrow$ `id_estado_firma = 1`, `Rol 2` $\rightarrow$ `id_estado_firma = 2`, `Rol 1` $\rightarrow$ `id_estado_firma = 4`) y el histórico completado (`id_estado_firma = 5`) de sus subproyectos asignados. Cualquier intento de consultar un `idSubProyecto` ajeno retorna `0` registros (`MSG-PAN-025`) sin filtrar información de otras áreas.
   - Calcula `costoTotal` como `COALESCE(SUM(pos.costo_mo), 0.00)` en `BigDecimal` escala 2 (`HALF_UP`), expone `tieneActa` (`ipm.ruta_acta_s3 IS NOT NULL AND ipm.ruta_acta_s3 <> ''`) y proyecta las 14 columnas oficiales (`itemplanMadre`, `codigoSolicitud`, `proyecto`, `subproyecto`, `empresaColab`, `ordenCompra`, `costoTotal`, `idEstadoFirma`, `etapaFirmaDesc`, `tipoSolicitudDesc`, `estadoSolicitudDesc`, `ceco`, `cuenta`, `areaFuncional`).
   - Soporta filtros multicriterio del modal (`itemplanMadre`, `idProyecto`, `idSubProyecto`, `idEstadoFirma`), búsqueda libre (`search`), ordenamiento por lista blanca (`sort`) y paginación (`page`, `size`).
   - Si no existen registros elegibles $\rightarrow$ retorna `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-025"`.
2. **Exportación Multiformato en Streaming (`GET /api/v1/pangeaco/aprobaciones-acta-madre/export`):**
   - Reaplica en servidor exactamente la misma segregación `RN-PAN-011` y filtros activos, escribiendo en streaming (`xlsx` Apache POI SXSSF, `csv` UTF-8 con BOM, `pdf` OpenPDF) sobre la lista blanca de las 13 columnas exportables (excluyendo la columna de acciones).
   - `Copiar` (Clipboard API) e `Imprimir` (`window.print()`) operan en Angular sobre la proyección visible.
3. **Inspección en Cascada y Reutilización DRY (Angular 17+):**
   - Gestiona la superposición limpia de dos niveles de modales (`BandejaAprobacionActaComponent` $\rightarrow$ `ModalItemplansHijasComponent` (`HU-PAN-002`) $\rightarrow$ `ModalEvidenciasItemplanComponent` (`HU-PAN-010`)) sin perder filtros ni página activa.
   - Invoca `DocumentoActaDownloadService` (`HU-PAN-006`) cuando `tieneActa === true`, notificando `MSG-PAN-007` al iniciar o `MSG-PAN-008` ante HTTP 404 en S3.
4. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Exclusivo `GET`, `@Transactional(readOnly = true)` sobre Aurora Read Replica con rol `pangea_readonly` (`SELECT-only`). Eliminación total de endpoints legacy de firma individual (`/validar`), firma masiva (`/validarAll`) o rechazo de actas.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── AprobacionActaBandejaController.java
├── security/
│   └── AprobacionActaVisibilityResolver.java
├── service/
│   ├── AprobacionActaBandejaService.java
│   └── AprobacionActaExportService.java
├── repository/
│   └── AprobacionActaBandejaReadRepository.java
├── dto/
│   └── response/
│       ├── AprobacionActaPageResponseDTO.java
│       └── AprobacionActaItemDTO.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x (Framework GENESIS), imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | Amazon S3 (`telecom-pangeaco-actas-prod`, `telecom-pangeaco-evidencias-prod`) | Delegado vía `HU-PAN-006` (Pre-signed URL TTL 300 s para Actas) y `HU-PAN-010` (Evidencias de Obras Hijas). |
| **Frontend Microfrontend** | Angular 17+ (`BandejaAprobacionActaComponent`) | Standalone Component con Signals, tabla de 14 columnas, modal `Filtrar` dependiente (Proyecto $\rightarrow$ Subproyecto + Estado Firma), exportación y pila de modales limpia (2 niveles). |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E, métricas por modo de visibilidad (`ADMIN_GLOBAL` vs `ROL_SUBPROYECTO`) y conteo de `MSG-PAN-025`. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Sonda de actividad del contenedor JVM.
* `GET /actuator/health/readiness` — Verifica pool HikariCP contra Aurora Read Replica (`SELECT 1`).
* `GET /actuator/prometheus` — Métricas de latencia p95, consultas por perfil (`ADMIN` vs `OPERATIVO`) y estados vacíos `MSG-PAN-025`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:aprobacion-acta:read` o perfil no habilitado | `MSG-ERR-001` | `@PreAuthorize` en Controller + auditoría en CloudWatch. |
| **`PAN-VAL-400`** | `400` | `idEstadoFirma` fuera de rango (`1..6`), `page < 0`, `size > 100`, `sort`/`columns` fuera de allowlist o `format` inválido | Error de validación | `@Validated` + lista blanca estricta contra SQL Injection. |
| **`PAN-S3-404`** *(delegado)* | `404` | Archivo de acta ausente en S3 o enlace caducado (`HU-PAN-006`) | `MSG-PAN-008` | Aviso controlado en UI sin interrumpir la bandeja. |
| **`PAN-TIMEOUT-504`** | `504` | Consulta o exportación excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de query en Aurora y aviso al usuario. |
| **`PAN-INT-500`** | `500` | Excepción técnica no controlada en BD o motor de exportación | Error interno controlado | Registro con `correlationId` y respuesta sanitizada. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 401:message->MSG-ERR-001: Token JWT expirado o ausente en consulta de bandeja Aprobación de Actas.`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Usuario sin scope pangeaco:aprobacion-acta:read al consultar bandeja Aprobación de Actas.`
* `ms-pangeaco-query: code--> 400:message->PAN-VAL-400: Parámetro idEstadoFirma o columns inválido en exportación de Aprobación de Actas.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar bandeja de aprobación de actas para userId=412.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al generar reporte streaming de Aprobación de Actas.`

### 4.2 Flujo Técnico de Ejecución
1. **Resolución de Visibilidad Server-Side (`RN-PAN-011`):**
   - `AprobacionActaVisibilityResolver` inspecciona los claims y authorities del JWT (`userId`, `roles`, `scopes`).
   - Si el usuario posee `ROLE_PANGEA_ADMIN` o `ROLE_AUDITOR_PANGEA`, marca `VisibilityScope.GLOBAL`.
   - En caso contrario, consulta las asignaciones activas en `pangeaco.usuario_x_rol` y `pangeaco.rol_x_subproyecto` obteniendo los pares `(id_subproyecto, id_rol)` del usuario. Si la lista está vacía, retorna inmediatamente `HTTP 200 OK` con `content: []` y `metadata.noticeCode = "MSG-PAN-025"` sin ejecutar la consulta pesada principal (optimización FinOps + seguridad por diseño).
2. **Consulta SQL Read-Only sobre Aurora (`RN-PAN-003`, `RN-PAN-008`, `RN-PAN-011`):**
   - Ejecuta `SELECT` sobre `pangeaco.solicitud_orden_compra soc` unido a `itemplan_madre ipm`, `subproyecto sp`, `proyecto pr`, `empresa_colaboradora ec`, `estado_firma ef` y agregación de `solicitud_orden_compra_posicion pos` para calcular `costo_total`.
   - Filtro invariante: `soc.tipo_solicitud = 'CERTIFICACION OC'`.
   - En modo `ROL_SUBPROYECTO`, aplica predicado seguro sobre los subproyectos asignados y etapas habilitadas (`(id_rol = 3 AND soc.id_estado_firma = 1) OR (id_rol = 2 AND soc.id_estado_firma = 2) OR (id_rol = 1 AND soc.id_estado_firma = 4) OR soc.id_estado_firma = 5`).
   - Sanitiza `itemplanMadre` (eliminando guiones bajos residuales) y `ordenCompra` (limpiando caracteres de control).
3. **Transformación DTO y Manejo de Estado Vacío:**
   - Retorna las 14 columnas + booleano `tieneActa` (`RN-PAN-012`). Si `totalElements == 0`, pobla `metadata.noticeCode = "MSG-PAN-025"`.
4. **Exportación Streaming:**
   - `AprobacionActaExportService` reutiliza exactamente la especificación `AprobacionActaVisibilityResolver` y genera `xlsx`/`csv`/`pdf` en `StreamingResponseBody` validando `columns` contra la lista blanca de las 13 columnas de datos.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/aprobaciones-acta-madre` | `pangeaco:aprobacion-acta:read` | Consulta paginada de las 14 columnas de la bandeja de Aprobación de Actas con visibilidad `RN-PAN-011` (`MSG-PAN-025` si vacío). |
| `GET` | `/api/v1/pangeaco/aprobaciones-acta-madre/export` | `pangeaco:aprobacion-acta:read` | Exportación streaming (`xlsx`, `csv`, `pdf`) respetando visibilidad `RN-PAN-011`, filtros y columnas visibles. |
| `GET` *(reutilizado)* | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` | `pangeaco:obras-madre:read` | Modal transversal de Obras Hijas (`HU-PAN-002`) y acceso en cascada a Evidencias (`HU-PAN-010`). |
| `GET` *(reutilizado)* | `/api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` | `pangeaco:actas:read` / `pangeaco:obras-madre:read` | Descarga segura de PDF de Acta Oficial vía S3 Pre-signed URL (`HU-PAN-006`). |

### 5.2 Parámetros de Entrada

| Parámetro | Ubicación | Tipo | Oblig. | Default | Validación / Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Authorization` | Header | `string` | **Sí** | — | `Bearer <JWT>` corporativo vigente. |
| `X-Correlation-Id` | Header | `UUID` | No | Autogenerado | Identificador de trazabilidad distribuida E2E. |
| `itemplanMadre` | Query | `string` | No | `null` | Código de Obra Madre (`@Size(max=30)`). Sanitiza guiones bajos residuales. |
| `idProyecto` | Query | `integer` | No | `null` | Identificador de proyecto del catálogo. |
| `idSubProyecto` | Query | `integer` | No | `null` | Identificador de subproyecto (validado contra asignación del usuario en perfiles operativos). |
| `idEstadoFirma` | Query | `integer` | No | `null` | Etapa de firma (`1` a `6`: `1` Pendiente EECC, `2` Atendido EECC, `3` Atendido Supervisor, `4` Atendido Jefe Obra, `5` Atendido Gerente, `6` Rechazado). |
| `search` | Query | `string` | No | `null` | Búsqueda libre rápida (`@Size(max=100)`). |
| `page` / `size` | Query | `integer` | No | `0` / `20` | `page >= 0`, `size` entre `10` y `100` (solo endpoint JSON). |
| `sort` | Query | `string` | No | `fechaRegistro,desc` | Allowlist de columnas ordenables + `asc|desc`. |
| `format` | Query | `enum` | **Sí** *(export)* | — | `xlsx`, `csv` o `pdf` (solo `/export`). |
| `columns` | Query | `string` | No *(export)* | Todas (13) | Lista CSV validada de columnas visibles exportables. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `visibilityScope` | `string` | `"GLOBAL"` / `"ROL_SUBPROYECTO"` | Modo de visibilidad aplicado en servidor (`RN-PAN-011`). |
| `content[].itemplanMadre` | `string` | `"M-EXT-24-06-001"` | Columna 02: `Itemplan`. |
| `content[].codigoSolicitud` | `string` | `"OP-2024-11-00010"` | Columna 03: `Solicitud`. |
| `content[].proyecto` | `string` | `"PLAN 2024"` | Columna 04: `Proyecto`. |
| `content[].subproyecto` | `string` | `"LIMPIEZA"` | Columna 05: `Subproyecto`. |
| `content[].empresaColab` | `string` | `"PANGEA"` | Columna 06: `EECC`. |
| `content[].ordenCompra` | `string` | `"9405409490"` / `null` | Columna 07: `Orden Compra`. |
| `content[].costoTotal` | `number` | `72581.52` | Columna 08: `Costo Total` (`BigDecimal` escala 2). |
| `content[].idEstadoFirma` | `integer` | `5` | Código numérico de la etapa de firma (`1..6`). |
| `content[].etapaFirmaDesc` | `string` | `"ATENDIDO GERENTE"` | Columna 09: `Estado Firma`. |
| `content[].tipoSolicitudDesc` | `string` | `"CERTIFICACION OC"` | Columna 10: `Transaccion`. |
| `content[].estadoSolicitudDesc` | `string` | `"ATENDIDO"` | Columna 11: `Estado Sol.`. |
| `content[].ceco` | `string` | `"55005151"` / `null` | Columna 12: `Ceco`. |
| `content[].cuenta` | `string` | `"6220104000"` / `null` | Columna 13: `Cuenta`. |
| `content[].areaFuncional` | `string` | `"90030030"` / `null` | Columna 14: `Área Funcional`. |
| `content[].tieneActa` | `boolean` | `true` | Controla visibilidad de la acción `Descargar acta` (`RN-PAN-012`). |
| `page` | `object` | `{number:0, size:20, totalElements:12, totalPages:1}` | Metadatos de paginación. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-025"` / `null` | Código oficial cuando `content` está vacío. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Respuesta Exitosa Bandeja Aprobación de Actas (`HTTP 200 OK`)

```json
{
  "visibilityScope": "GLOBAL",
  "content": [
    {
      "itemplanMadre": "M-EXT-24-06-001",
      "codigoSolicitud": "OP-2024-11-00010",
      "proyecto": "PLAN 2024",
      "subproyecto": "LIMPIEZA",
      "empresaColab": "PANGEA",
      "ordenCompra": "9405409490",
      "costoTotal": 72581.52,
      "idEstadoFirma": 5,
      "etapaFirmaDesc": "ATENDIDO GERENTE",
      "tipoSolicitudDesc": "CERTIFICACION OC",
      "estadoSolicitudDesc": "ATENDIDO",
      "ceco": "55005151",
      "cuenta": "6220104000",
      "areaFuncional": "90030030",
      "tieneActa": true
    },
    {
      "itemplanMadre": "M-EXT-24-10-002",
      "codigoSolicitud": "OP-2025-03-00002",
      "proyecto": "PLAN 2024",
      "subproyecto": "CABLEADO DE EDIFICIOS (CV)",
      "empresaColab": "PANGEA",
      "ordenCompra": "9405619703",
      "costoTotal": 954534.10,
      "idEstadoFirma": 4,
      "etapaFirmaDesc": "ATENDIDO JEFE OBRA",
      "tipoSolicitudDesc": "CERTIFICACION OC",
      "estadoSolicitudDesc": "EN ESPERA DE ACTA",
      "ceco": null,
      "cuenta": null,
      "areaFuncional": null,
      "tieneActa": false
    }
  ],
  "page": {
    "number": 0,
    "size": 20,
    "totalElements": 2,
    "totalPages": 1
  },
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Sin Coincidencias o Sin Subproyectos Asignados (`HTTP 200 OK` — `MSG-PAN-025`)

```json
{
  "visibilityScope": "ROL_SUBPROYECTO",
  "content": [],
  "page": {
    "number": 0,
    "size": 20,
    "totalElements": 0,
    "totalPages": 0
  },
  "metadata": {
    "noticeCode": "MSG-PAN-025",
    "noticeMessage": "No existen actas de certificación registradas para los criterios o subproyectos asignados a su rol."
  }
}
```

### 7.3 Error de Autorización (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T06:25:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente.",
  "correlationId": "e5f6a7b8-5555-4666-8777-888899990000",
  "path": "/api/v1/pangeaco/aprobaciones-acta-madre"
}
```

### 7.4 Timeout Preventivo (`HTTP 504 Gateway Timeout` — `MSG-PAN-005`)

```json
{
  "timestamp": "2026-12-07T06:25:00Z",
  "status": 504,
  "error": "Gateway Timeout",
  "code": "MSG-PAN-005",
  "message": "Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado.",
  "correlationId": "f6a7b8c9-6666-4777-8888-999900001111",
  "path": "/api/v1/pangeaco/aprobaciones-acta-madre"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Bandeja Aprobación de Actas** | Aurora PG Read Replica (`solicitud_orden_compra`, `solicitud_orden_compra_posicion`, `itemplan_madre`, `subproyecto`, `estado_firma`, `usuario_x_rol`, `rol_x_subproyecto`) | REST JSON hacia Angular | `READ-ONLY` | Exclusivo `CERTIFICACION OC` + resolución `GLOBAL` vs `ROL_SUBPROYECTO` (`RN-PAN-011`). |
| **Exportación XLSX / CSV / PDF** | Aurora PG Read Replica (`READ COMMITTED`) | Streaming binario HTTP | `READ-ONLY` | `StreamingResponseBody` replicando visibilidad `RN-PAN-011` y allowlist de 13 columnas. |
| **Obras Hijas y Evidencias** | Contratos `HU-PAN-002` y `HU-PAN-010` | UI Angular + Amazon S3 | `DELEGATED` | Superposición limpia de 2 niveles de modales sin recarga. |
| **Descarga Acta PDF** | Contrato `HU-PAN-006` (Amazon S3 Pre-signed URL) | Descarga navegador | `DELEGATED` | Condicionado a `tieneActa = true` (`RN-PAN-012`). |
| **Eventos Kafka** | N/A | N/A | `NONE` | Bandeja 100% pasiva de solo lectura (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Gobernanza (`RN-PAN-011`)

```sql
-- Matriz de roles de firma digital por usuario y subproyecto (consultada en modo READ-ONLY)
CREATE TABLE IF NOT EXISTS pangeaco.usuario_x_rol (
    id_usuario_rol    BIGSERIAL PRIMARY KEY,
    id_usuario        BIGINT NOT NULL,
    id_rol            INTEGER NOT NULL, -- 1: Gerente, 2: Jefe de Obra, 3: Jefe EECC
    activo            BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS pangeaco.rol_x_subproyecto (
    id_rol_subproyecto BIGSERIAL PRIMARY KEY,
    id_rol             INTEGER NOT NULL,
    id_subproyecto     INTEGER NOT NULL REFERENCES pangeaco.subproyecto(id_subproyecto),
    activo             BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE INDEX IF NOT EXISTS idx_uxr_usuario_rol_activo
    ON pangeaco.usuario_x_rol (id_usuario, id_rol) WHERE activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_rxs_rol_subproyecto_activo
    ON pangeaco.rol_x_subproyecto (id_rol, id_subproyecto) WHERE activo = TRUE;

CREATE INDEX IF NOT EXISTS idx_soc_certificacion_firma_fecha
    ON pangeaco.solicitud_orden_compra (id_estado_firma, fecha_registro DESC)
    WHERE tipo_solicitud = 'CERTIFICACION OC';
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    PROYECTO ||--o{ SUBPROYECTO : "agrupa"
    SUBPROYECTO ||--o{ ITEMPLAN_MADRE : "pertenece"
    SUBPROYECTO ||--o{ ROL_X_SUBPROYECTO : "asigna_gobernanza_rn_pan_011"
    USUARIO_X_ROL }o--|| ROL_X_SUBPROYECTO : "enruta_por_id_rol"
    EMPRESA_COLABORADORA ||--o{ ITEMPLAN_MADRE : "ejecuta"
    ITEMPLAN_MADRE ||--o{ SOLICITUD_ORDEN_COMPRA : "certifica_oc"
    ESTADO_FIRMA ||--o{ SOLICITUD_ORDEN_COMPRA : "marca_etapa_rn_pan_003"
    SOLICITUD_ORDEN_COMPRA ||--o{ SOLICITUD_ORDEN_COMPRA_POSICION : "suma_costo_total"
    ITEMPLAN_MADRE ||--o| DOCUMENTO_ACTA_MADRE : "custodia_pdf_hu_pan_006"

    SOLICITUD_ORDEN_COMPRA {
        varchar codigo_solicitud PK
        varchar itemplan_madre FK
        varchar tipo_solicitud
        varchar estado_solicitud
        varchar orden_compra
        varchar ceco
        varchar cuenta
        varchar area_funcional
        int id_estado_firma FK
        timestamptz fecha_registro
    }
    ESTADO_FIRMA {
        int id_estado_firma PK
        varchar descripcion
    }
    USUARIO_X_ROL {
        bigint id_usuario_rol PK
        bigint id_usuario
        int id_rol
        boolean activo
    }
    ROL_X_SUBPROYECTO {
        bigint id_rol_subproyecto PK
        int id_rol
        int id_subproyecto FK
        boolean activo
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Administrador / Aprobador Operativo
    participant UI as Angular 17+ (BandejaAprobacionActa)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Res as AprobacionActaVisibilityResolver
    participant Svc as AprobacionActaBandejaService
    participant DB as Aurora PG (Read Replica)
    participant S3 as AWS S3 (vía HU-PAN-006)

    Usuario->>UI: Accede a Aprobación Acta > Bandeja Aprobación Acta (o aplica modal Filtrar)
    UI->>GW: GET /api/v1/pangeaco/aprobaciones-acta-madre?idSubProyecto=...&idEstadoFirma=...
    GW->>Res: Valida JWT + scope pangeaco:aprobacion-acta:read
    alt Perfil Administrador / Auditoría Global
        Res->>Svc: VisibilityScope.GLOBAL (sin restricción de subproyecto)
    else Perfil Operativo (Jefe EECC / Jefe Obra / Gerente)
        Res->>DB: SELECT (id_subproyecto, id_rol) de usuario_x_rol JOIN rol_x_subproyecto
        DB-->>Res: Lista de jurisdicción asignada
        Res->>Svc: VisibilityScope.ROL_SUBPROYECTO (o corte rápido MSG-PAN-025 si vacío)
    end
    Svc->>DB: SELECT 14 columnas CERTIFICACION OC + SUM(costo_mo) + estado_firma
    alt Sin actas elegibles
        DB-->>Svc: Lista vacía
        Svc-->>UI: HTTP 200 OK (content: [], noticeCode: MSG-PAN-025)
    else Con actas elegibles
        DB-->>Svc: Filas certificables + tieneActa
        Svc-->>UI: HTTP 200 OK (14 columnas + paginación)
        UI-->>Usuario: Renderiza bandeja en modo solo lectura (RN-PAN-005)
    end

    opt Descarga de Acta PDF (cuando tieneActa = true)
        Usuario->>UI: Clic en "Descargar acta"
        UI->>GW: GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta (HU-PAN-006)
        GW->>S3: HeadObject + Pre-signed GET URL (TTL 300s)
        S3-->>UI: Descarga segura (MSG-PAN-007) o 404 (MSG-PAN-008)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **Gobierno de API:** Recurso REST consolidado `/api/v1/pangeaco/aprobaciones-acta-madre` + `/export`, JSON `camelCase`, reutilización directa de contratos `HU-PAN-002`, `HU-PAN-010` y `HU-PAN-006` sin duplicar servicios.
* **CoE Seguridad / Gobernanza RBAC:** Resolución de visibilidad 100% en servidor (`AprobacionActaVisibilityResolver`) imposible de eludir desde el navegador, corte rápido seguro con `MSG-PAN-025` cuando el usuario operativo no tiene subproyectos asignados, allowlist estricta en `sort`/`columns`, rol Aurora `pangea_readonly` exclusivo `SELECT`, y supresión definitiva de endpoints de firma digital (`RN-PAN-005`).
* **CoE FinOps / Arquitectura:** Índice parcial dedicado `WHERE tipo_solicitud = 'CERTIFICACION OC'` e índices filtrados `WHERE activo = TRUE` sobre `usuario_x_rol` y `rol_x_subproyecto` en Aurora Read Replica para mantener latencia sub-300 ms.
* **CoE Observabilidad:** Propagación de `X-Correlation-Id`, métricas Prometheus por `visibilityScope` y logs estructurados `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (bandeja + exportación streaming + contratos reutilizados `HU-PAN-002`/`006`/`010`), DDL de gobernanza, índices parciales, resolución `RN-PAN-011` y payloads JSON (200, 200 vacío `MSG-PAN-025`, 403 `MSG-ERR-001`, 504 `MSG-PAN-005`) definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando visibilidad global de `ROLE_PANGEA_ADMIN`, segregación estricta de `Rol 1/2/3`, retorno seguro `MSG-PAN-025` sin asignaciones, filtro exclusivo `CERTIFICACION OC` y cero mutaciones con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 300\text{ ms}$.
