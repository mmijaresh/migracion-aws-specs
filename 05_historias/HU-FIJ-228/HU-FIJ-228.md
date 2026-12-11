---
id: HU-FIJ-228
title: "Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatTable / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  object_storage: "AWS S3 (Cartas Oficiales PDF)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-228 — Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-228` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Bandeja de Habilitación Presupuestal (`/getSolHabiPres`) |
| **Flujo Origen** | `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) / Controlador de Planificación (FinOps) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL` (ID `406`) |
| **Scope OAuth2** | `fija:habilitacion_presupuestal:read` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) o Controlador de Planificación con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Consultar y filtrar las solicitudes de habilitación presupuestal asociadas a los expedientes de Itemplan Madre bajo la premisa de carga inicial vacía y selección obligatoria del estado presupuestal (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`), visualizando la grilla oficial de 20 columnas con paginación a 15 filas, controles utilitarios y acceso a la descarga de la carta oficial en formato PDF,
* **Para:** Auditar el avance del trámite financiero de las obras públicas macro, optimizar el consumo de datos evitando consultas masivas no deseadas, y disponer de una consola centralizada para gobernar la transición presupuestal hacia la emisión de órdenes de compra.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`112`, `130`, `145`, `132`, `151`, `126`, `106`, `149`). De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `406`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido terminantemente el acceso a la gestión presupuestal interna, PEPs y montos reservados. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad | **Trazabilidad y Auditoría Transaccional:** Toda consulta, filtrado o descarga de carta oficial en PDF registra inmutablemente usuario, IP y marca temporal de acceso en bitácora de auditoría. | N/A |
| `RN-FIJ-015` | Ciclo de Vida | **Nacimiento Automático de Solicitud en PENDIENTE:** Al completarse el alta de un Itemplan Madre (`HU-FIJ-226`), el sistema genera automáticamente una solicitud presupuestal en estado `PENDIENTE` vinculada al código `M-AA-MM-XXX`. | N/A |
| `RN-FIJ-016` | Optimización / Bloqueante | **Obligatoriedad de Selección de Estado en Consulta:** La bandeja no realiza precarga indiscriminada al ingresar (muestra 0 entries). Es estrictamente obligatorio seleccionar un `ESTADO` (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`) para consultar (`MSG-FIJ-677`). | `MSG-FIJ-677` |
| `RN-FIJ-020` | Calidad de Datos | **Gobierno de Obras Elegibles en Estado Registrado:** La gestión presupuestal aplica exclusivamente a obras madre con viabilidad técnica vigente, restringiendo la vista a expedientes en estado `Registrado` (excluyendo cancelados). | N/A |

### Mensajería Oficial Vinculada
* `MSG-FIJ-677` [Bloqueante]: *"Debe seleccionar un Estado para consultar registros."*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:habilitacion_presupuestal:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:read')")` en el controlador REST.
* **Filtro Territorial ABAC:** Si el usuario pertenece a perfiles zonales (`TERRITORIO_INGENIERIA_GESTOR`), se evalúa el claim `custom:jefatura`.

### 3.2 Contrato REST OpenAPI 3.0

```http
GET /api/v1/obras-publicas/habilitacion-presupuestal?estado={estado}&codigoSolicitud={sol}&itemplanMadre={ip}&page=0&size=15
Authorization: Bearer <JWT>
Accept: application/json
```

#### Query Parameters:
* `estado` *(String, obligatorio)*: Estado de la solicitud (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`). Si falta, retorna `400 Bad Request` con `MSG-FIJ-677`.
* `codigoSolicitud` *(String, opcional)*: Código de solicitud presupuestal (`SHP-YYYY-MM-XXXXX`).
* `itemplanMadre` *(String, opcional)*: Código canónico de obra madre (`M-AA-MM-XXX`).
* `page` *(Integer, default: 0)*: Índice de página base 0.
* `size` *(Integer, default: 15)*: Tamaño de página (fijo por defecto en 15).

#### Response DTOs (Java 21 Records):
```java
public record HabilitacionPresupuestalPageResponseDTO(
    List<SolicitudHabilitacionPresupuestalItemDTO> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean isLast
) {}

public record SolicitudHabilitacionPresupuestalItemDTO(
    Long id,
    String codigoSolicitud,
    String transaccion,
    String pep1,
    String itemplanMadre,
    String cui,
    String estadoIpMadre,
    String ordenCompra,
    LocalDate fechaEmisionOc,
    String nombreCliente,
    String subproyecto,
    BigDecimal monto,
    String numeroCarta,
    String prioridad,
    Instant fechaSolicitud,
    String estadoSolicitud,
    String usuarioSolicitud,
    String usuarioGestion,
    Instant fechaGestion,
    String usuarioAtencion,
    Instant fechaAtencion,
    String rutaCartaPdf,
    boolean tieneCartaPdf
) {}
```

#### Endpoint para Descarga de Carta PDF:
```http
GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/carta-url
Authorization: Bearer <JWT>
Accept: application/json
```
Retorna URL pre-firmada de Amazon S3 (`200 OK`) con caducidad de 15 minutos:
```json
{
  "codigoSolicitud": "SHP-2026-10-00004",
  "itemplanMadre": "M-26-10-016",
  "nombreArchivo": "Carta_M-26-10-016.pdf",
  "presignedUrl": "https://bucket-obras-publicas-cartas.s3.amazonaws.com/cartas/M-26-10-016/Carta_M-26-10-016.pdf?X-Amz-Security-Token=...",
  "expiresAt": "2026-10-19T18:45:00Z"
}
```

### 3.3 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Consulta paginada y filtrada de solicitudes presupuestales (20 columnas oficiales)
SELECT 
    shp.id AS id,
    shp.codigo_solicitud AS codigo_solicitud,
    shp.transaccion AS transaccion,
    shp.pep1 AS pep1,
    im.itemplan_madre AS itemplan_madre,
    im.cui AS cui,
    im.estado AS estado_ip_madre,
    im.orden_compra AS orden_compra,
    im.fecha_emision_oc AS fecha_emision_oc,
    im.nombre_cliente AS nombre_cliente,
    sp.subproyecto_desc AS subproyecto,
    im.monto AS monto,
    im.numero_carta AS numero_carta,
    im.prioridad AS prioridad,
    shp.fecha_solicitud AS fecha_solicitud,
    shp.estado AS estado_solicitud,
    shp.usuario_solicitud AS usuario_solicitud,
    shp.usuario_gestion AS usuario_gestion,
    shp.fecha_gestion AS fecha_gestion,
    shp.usuario_atencion AS usuario_atencion,
    shp.fecha_atencion AS fecha_atencion,
    im.ruta_carta_pdf AS ruta_carta_pdf,
    CASE WHEN im.ruta_carta_pdf IS NOT NULL THEN TRUE ELSE FALSE END AS tiene_carta_pdf
FROM solicitud_habilitacion_presupuestal shp
JOIN itemplan_madre im ON shp.id_itemplan_madre = im.id
JOIN subproyecto sp ON im.subproyecto_id = sp.id
WHERE shp.estado = :estado
  AND im.estado = 'Registrado' -- Regla RN-FIJ-020
  AND (:codigoSolicitud IS NULL OR shp.codigo_solicitud ILIKE :codigoSolicitud || '%')
  AND (:itemplanMadre IS NULL OR im.itemplan_madre = :itemplanMadre)
ORDER BY shp.fecha_solicitud DESC
LIMIT :limit OFFSET :offset;

-- Conteo total para paginación
SELECT COUNT(shp.id)
FROM solicitud_habilitacion_presupuestal shp
JOIN itemplan_madre im ON shp.id_itemplan_madre = im.id
WHERE shp.estado = :estado
  AND im.estado = 'Registrado'
  AND (:codigoSolicitud IS NULL OR shp.codigo_solicitud ILIKE :codigoSolicitud || '%')
  AND (:itemplanMadre IS NULL OR im.itemplan_madre = :itemplanMadre);
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-228 @smoke @happy_path
Escenario: Carga inicial vacía y consulta exitosa al seleccionar estado obligatorio
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 406 y scope "fija:habilitacion_presupuestal:read"
  Cuando accede a la ruta de la bandeja "/getSolHabiPres"
  Entonces la grilla se inicializa vacía mostrando "Showing 0 to 0 of 0 entries"
  Cuando selecciona el estado "PENDIENTE" en el control "cboEstado" y presiona el botón "btnConsultar"
  Entonces el microservicio backend retorna las solicitudes presupuestales pendientes
  Y la grilla renderiza sus 20 columnas oficiales mostrando SOLICITUD, TRANSACCION, PEP1, IP MADRE, CUI, ESTADO IP MADRE, ORDEN DE COMPRA, FECHA DE EMISION DE OC, NOMBRE CLIENTE, SUBPROYECTO, MONTO, NUMERO DE CARTA, PRIORIDAD, FECHA SOLICITUD, ESTADO SOLICITUD, USUARIO SOLICITUD, USUARIO GESTION, FECHA GESTION, USUARIO ATENCION y FECHA ATENCION
  Y el paginador fija la visualización en 15 filas por página
  Y las filas en estado PENDIENTE muestran el ícono de check para gestionar y el ícono de descarga de carta PDF

@HU-FIJ-228 @happy_path @filter_optional
Escenario: Filtrado específico por código de Itemplan Madre con estado seleccionado
  Dado que el Gestor se encuentra en la bandeja "/getSolHabiPres"
  Cuando selecciona el estado "GESTIONADO" en "cboEstado", ingresa el código "M-26-10-016" en "txtItemplan" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta acotada en servidor
  Y renderiza únicamente la solicitud presupuestal vinculada a la obra madre "M-26-10-016" en estado GESTIONADO
  Y muestra disponibles los íconos de ver comentario y herramienta de liquidación

@HU-FIJ-228 @negative @validation_state
Escenario: Bloqueo de consulta por omisión del selector obligatorio de estado
  Dado que el usuario se encuentra en la bandeja "/getSolHabiPres" con el selector "cboEstado" sin valor seleccionado
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema bloquea el envío de la petición al servidor
  Y despliega la notificación de advertencia oficial "MSG-FIJ-677": "Debe seleccionar un Estado para consultar registros."
  Y mantiene la grilla en su estado previo sin recargar

@HU-FIJ-228 @happy_path @download_pdf
Escenario: Descarga exitosa de carta oficial PDF desde la columna de solicitud
  Dado que se visualiza una solicitud presupuestal en la grilla que cuenta con carta PDF adjunta
  Cuando el Gestor presiona el ícono "icnDescargarCarta" en la columna SOLICITUD
  Entonces el sistema obtiene una URL pre-firmada segura y descarga en el navegador el archivo oficial de sustento del Itemplan Madre

@HU-FIJ-228 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de Contratista (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/getSolHabiPres"
  Cuando el enrutador y el interceptor de seguridad evalúan los privilegios del token JWT
  Entonces deniegan el acceso aplicando la política SoD y RN-FIJ-001
  Y retornan el error HTTP 403 Forbidden impidiendo la visualización de la bandeja presupuestal
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta para la consulta paginada de 15 registros menor a 500 ms ($p95$). Generación de URL pre-firmada para descarga de PDF menor a 250 ms ($p95$).
* **Optimización de Base de Datos:** Índices compuestos en PostgreSQL Aurora: `idx_shp_estado_fecha (estado, fecha_solicitud DESC)` e `idx_shp_madre (id_itemplan_madre)`.
* **Cero Consulta Inicial:** Impide peticiones automáticas `SELECT` sin filtro de estado, reduciendo el 100% de la carga innecesaria en el inicio de sesión.
* **Seguridad Documental:** Descarga de PDF mediante URLs pre-firmadas temporales (15 min) en Amazon S3, evitando exposición pública del bucket.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de obligatoriedad de estado (`RN-FIJ-016`), exclusión de EECC (`RN-FIJ-001`) y estado Registrado (`RN-FIJ-020`) homologadas en SSOT.
- [x] Contrato REST OpenAPI formalizado con paginación y 20 columnas.
- [x] Flujo macro `FL-FIJ-RT-BANSOLHABPRE` en estado `APROBADO`.
- [x] 5 Escenarios BDD Gherkin automatizables en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio y servicio con Mockito/JUnit 5 (cobertura $\ge 85\%$).
- [ ] Pruebas de integración con `@SpringBootTest` y PostgreSQL Testcontainers.
- [ ] Verificación de los 5 escenarios BDD automatizados en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Aprobación en ambiente de Staging por el Gestor TDP y Controlador FinOps.
