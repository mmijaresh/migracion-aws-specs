---
id: HU-FIJ-231
title: "Carga Automática y Consulta de ItemPlan Madre para Validación Técnica"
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
  frontend: "Angular 18+ (LTS / Signals / Angular Material Table)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-231 — Carga Automática y Consulta de ItemPlan Madre para Validación Técnica

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-231` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Bandeja de Validación de ItemPlan Madre (`/banIMadreVali`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP), Gestor de Ingeniería, Jefe de Ingeniería TDP |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE` (ID `299`) |
| **Scope OAuth2** | `fija:validacion_itemplan_madre:read` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Acceder a la bandeja de validación técnica `/banIMadreVali` para visualizar automáticamente todos los ItemPlan Madre que se encuentran en fase de diseño con hijos en estado "Diseño Ejecutado", disponiendo de filtro puntual por código maestro (`M-AA-MM-XXX`), paginación a 15 filas, controles utilitarios y acceso al modal de evaluación mediante el ícono de organigrama `Ver ItemPlan Hijos`,
* **Para:** Identificar de forma inmediata y proactiva las obras públicas macro que requieren dictamen técnico de viabilidad constructiva e ingeniería, agilizando el flujo de trabajo previo al compromiso de órdenes de compra.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`130`, `145`, `132`, `151`, `126`, `106`, `149`). De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `299`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido terminantemente el acceso a la bandeja evaluadora `/banIMadreVali` bajo política SoD. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría de Acceso:** Toda consulta ejecutada registra en bitácora inmutable: usuario consultante, marca temporal UTC y parámetros de filtro aplicados. | N/A |
| `RN-FIJ-015` | Filtro / Negocio | **Condición de Ingreso Automática a la Bandeja:** La bandeja lista automáticamente al cargar la pantalla aquellos ItemPlan Madre en fase de diseño cuyos Itemplan hijos se encuentran en estado `Diseño Ejecutado`. | `MSG-FIJ-681` |
| `RN-FIJ-016` | Persistencia | **Persistencia en Bandeja ante Rechazos:** Un ItemPlan Madre permanece listado en `/banIMadreVali` mientras no cuente con aprobación plena del 100% de sus hijos y frentes; los rechazos parciales no retiran la obra de la bandeja. | N/A |
| `RN-FIJ-020` | Estándar de Datos | **Parámetros Fijos y Nomenclatura Canónica:** La columna `PROYECTO` muestra inmutablemente el valor literal `OBRAS PUBLICAS` y el código maestro cumple la estructura canónica `M-AA-MM-XXX`. | N/A |

### Mensajería Oficial Vinculada
* `MSG-FIJ-681` [Error]: *"Hubo problemas al mostrar datos solicitados"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:validacion_itemplan_madre:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:read')")` en el controlador REST.

### 3.2 Contrato REST OpenAPI 3.0

```http
GET /api/v1/obras-publicas/validacion-itemplan-madre?itemplanMadre={itemplanMadre}&page={page}&size={size}&sort={sort}
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Parámetros Query:
* `itemplanMadre` (opcional, string): Código maestro canónico para búsqueda puntual (ej: `M-26-10-016`).
* `page` (opcional, integer, default: `0`): Índice de página para paginación.
* `size` (opcional, integer, default: `15`): Cantidad de registros por página (15, 25, 50, 100).
* `sort` (opcional, string, default: `fechaRecepcion,desc`): Criterio de ordenamiento.

#### Response Body DTO (Java 21 Record):
```java
public record PagedResponse<T>(
    List<T> content,
    int page,
    int size,
    long totalElements,
    int totalPages,
    boolean last
) {}

public record ItemplanMadreValidacionDTO(
    String itemplanMadre,
    Integer itemplanHijos,
    String nombre,
    String proyecto,
    String subProyecto,
    String prioridad,
    BigDecimal monto,
    String solicitud,
    String ordenCompra,
    String eecc,
    String encargado,
    String numeroCarta,
    LocalDate fechaRecepcion
) {}
```

### 3.3 Consulta SQL de Alta Performance (PostgreSQL Aurora)

```sql
SELECT 
    im.itemplan_madre,
    COUNT(ih.itemplan) AS itemplan_hijos,
    im.nombre_proyecto AS nombre,
    'OBRAS PUBLICAS' AS proyecto,
    sp.subproyecto_desc AS sub_proyecto,
    CASE WHEN im.flg_prioridad = 1 THEN 'SI' ELSE 'NO' END AS prioridad,
    im.monto_presupuestal AS monto,
    shp.codigo_solicitud AS solicitud,
    socm.codigo_oc AS orden_compra,
    e.empresa_colab_desc AS eecc,
    u.nombre_completo AS encargado,
    im.numero_carta,
    im.fecha_recepcion
FROM itemplan_madre im
INNER JOIN subproyecto sp ON im.id_subproyecto = sp.id_subproyecto
LEFT JOIN empresa_colaboradora e ON im.id_empresa_colab = e.id_empresa_colab
LEFT JOIN usuario u ON im.id_usuario_responsable = u.id_usuario
LEFT JOIN solicitud_habilitacion_presupuestal shp ON im.itemplan_madre = shp.itemplan_madre
LEFT JOIN solicitud_orden_compra_madre socm ON im.itemplan_madre = socm.itemplan_madre
INNER JOIN itemplan_hijo ih ON im.itemplan_madre = ih.itemplan_madre
WHERE im.estado = 'En Diseño'
  AND ih.estado = 'Diseño Ejecutado'
  AND (:itemplanMadre IS NULL OR im.itemplan_madre = :itemplanMadre)
GROUP BY 
    im.itemplan_madre, im.nombre_proyecto, sp.subproyecto_desc, 
    im.flg_prioridad, im.monto_presupuestal, shp.codigo_solicitud, 
    socm.codigo_oc, e.empresa_colab_desc, u.nombre_completo, 
    im.numero_carta, im.fecha_recepcion
ORDER BY im.fecha_recepcion DESC
LIMIT :limit OFFSET :offset;
```

---

## Sección 4: Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-231 @smoke @happy_path @auto_load
Característica: Carga Automática y Consulta de ItemPlan Madre para Validación Técnica

  Escenario: Carga inicial automática de expedientes pendientes de validación técnica
    Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 299 y scope "fija:validacion_itemplan_madre:read"
    Cuando accede a la ruta de la bandeja "/banIMadreVali"
    Entonces el sistema ejecuta la consulta automática inicial sin requerir interacción previa del usuario
    Y renderiza la grilla de datos mostrando los ItemPlan Madre en fase de diseño con hijos en estado "Diseño Ejecutado"
    Y la tabla despliega sus 14 columnas oficiales: Acciones, ITEMPLAN MADRE, ITEMPLAN HIJOS, NOMBRE, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA y FECHA DE RECEPCIÓN
    Y la primera columna muestra el ícono interactivo de organigrama "Ver ItemPlan Hijos"
    Y el paginador fija la visualización en 15 registros por página

  @happy_path @filter
  Escenario: Filtrado puntual por código canónico de ItemPlan Madre
    Dado que el Gestor se encuentra en la bandeja "/banIMadreVali"
    Cuando ingresa el código "M-26-10-016" en el campo "txtItemplanMadre" y presiona el botón "btnConsultar"
    Entonces el microservicio backend retorna exclusivamente el expediente coincidente
    Y la grilla actualiza sus filas mostrando únicamente la obra "M-26-10-016" con su conteo de hijos y metadatos asociados

  @happy_path @open_modal_hijos
  Escenario: Apertura del modal de hijos mediante ícono de organigrama
    Dado que el Gestor visualiza un expediente en la grilla principal
    Cuando presiona el ícono de organigrama "icnVerHijos" en la columna Acciones
    Entonces el sistema captura el código de la obra madre
    Y abre el diálogo modal "mdlItemplanHijos" ("ITEMPLAN HIJOS DEL ITEMPLAN MADRE") para iniciar la evaluación técnica

  @negative @error_consulta
  Escenario: Manejo de error ante fallo de comunicación con el backend
    Dado que ocurre una indisponibilidad temporal en el microservicio backend al consultar la bandeja
    Cuando el componente intenta cargar la grilla
    Entonces el sistema captura la excepción
    Y despliega la alerta de error oficial "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"

  @security @forbidden
  Escenario: Bloqueo de acceso por segregación de funciones a Empresa Colaboradora (EECC)
    Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/banIMadreVali"
    Cuando el interceptor de seguridad evalúa los permisos del token JWT
    Entonces deniega el acceso aplicando la política SoD y RN-FIJ-001
    Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja evaluadora
```

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Matriz de Trazabilidad Funcional y Técnica

| Elemento Funcional | Componente UI | Contrato Técnico / BD | Regla de Negocio / Mensaje |
| :--- | :--- | :--- | :--- |
| Acceso a bandeja `/banIMadreVali` | `pnlBandejaValidacion` | `fija:validacion_itemplan_madre:read` | `RN-GLO-001`, `RN-FIJ-001` |
| Carga automática inicial | `tblItemplanMadreVali` | `GET /.../validacion-itemplan-madre` | `RN-FIJ-015` |
| Búsqueda por código macro | `txtItemplanMadre` / `btnConsultar` | Query param `itemplanMadre` | `RN-FIJ-020` |
| Despliegue de 14 columnas | Columnas 1 a 14 de tabla | `ItemplanMadreValidacionDTO` | `RN-FIJ-020` |
| Ícono Ver ItemPlan Hijos | `icnVerHijos` (Columna 1) | Apertura `#modalItemplanHijos` | Delegado a `HU-FIJ-232` |
| Paginación predeterminada | `cboPaginacion` | `page=0&size=15` | Estándar UI HubLean |
| Manejo de error de carga | Toast / Banner de error | Interceptor HTTP | `MSG-FIJ-681` |

### 5.2 Control de Versiones

| Versión | Fecha | Autor | Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI | Arquitecto de Software & Analista CoE | Especificación unificada oficial generada para aprobadores según estándar unificado Docs-as-Code. |
