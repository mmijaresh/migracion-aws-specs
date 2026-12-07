---
id: HU-PAN-007
title: Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-007
  - RN-PAN-013
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: Amazon Aurora PostgreSQL 16 (Read Replica)
  event_broker: Amazon MSK (Apache Kafka)
  object_storage: Amazon S3
---

# HU-PAN-007 -- Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Control de Despliegue, Gestor de Empresa Colaboradora (EECC), Jefatura de Obra / Supervisión Técnica o Auditor de Operaciones / Control Financiero.
* **Quiero:** Disponer de una consola centralizada de consulta de Obras Hijas (`Itemplan`) con grilla tabular de alto desempeño basada en paginación del lado del servidor (*Server-Side*, bloque inicial de 10 registros y opciones 10/25/50/100), buscador rápido global y modal de filtros multicriterio (Código Itemplan con máscara de 13 caracteres, Proyecto, Subproyecto dependiente y Estados múltiples), que exhiba el vínculo obligatorio con la Obra Madre (`ITEM PLAN(M)` y `NOMBRE PLAN(M)`), indicadores de alerta de quiebre activo con tooltip explicativo, estado operativo y fecha de registro ordenable, e integre disparadores de solo lectura por fila hacia los modales de auditoría rápida (`HU-PAN-008`, `HU-PAN-009`, `HU-PAN-010`) y la vista de detalle individual con georreferenciación (`HU-PAN-011` / `HU-PAN-012`), aplicando segregación multitenant obligatoria por Empresa Colaboradora.
* **Para:** Brindar acceso inmediato, fluido y seguro al universo histórico de obras de despliegue en todo el territorio nacional sin sobrecargar el navegador por volúmenes masivos, garantizando cero efectos secundarios sobre los registros históricos (100% solo lectura) y total confidencialidad comercial entre empresas colaboradoras.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo Itemplan Hijo existe vinculado contractualmente a su Obra Madre y debe exponer obligatoriamente en la grilla las columnas `ITEM PLAN(M)` y `NOMBRE PLAN(M)` para garantizar la trazabilidad jerárquica macro.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** Toda consulta paginada, aplicación de filtros, búsqueda rápida y apertura de vistas o modales subordinados es 100% idempotente y de solo lectura; queda prohibida cualquier mutación de datos, cancelación de obra o pase automático de estado.
* **`RN-PAN-007` [Visualización Operativa / Quiebre]:** Cuando un Itemplan Hijo registra un quiebre técnico activo, la columna `ITEM PLAN` antepone un indicador destacado de alerta que muestra en un tooltip contextual el motivo del quiebre y las observaciones registradas.
* **`RN-PAN-013` [Rendimiento / Paginación Server-Side y Filtros]:** La bandeja opera mediante paginación del lado del servidor con tamaños de bloque `10`, `25`, `50` y `100` (por defecto `10`), retorna el total general y el total filtrado de registros, soporta ordenamiento por columnas y valida en el modal de filtros la máscara de 13 caracteres (`99-9999999999`, caso contrario retorna `MSG-PAN-009`), el encadenamiento Proyecto $\rightarrow$ Subproyecto y la selección múltiple de Estados del Plan.
* **`RN-GLO-001` [Ciclo de Vida Observable]:** Los estados observables expuestos en el selector múltiple y en la columna `ESTADO` responden al catálogo oficial del ciclo de vida de obra (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`).
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC Multitenant]:** Los usuarios con perfil de Empresa Colaboradora (`EECC`) solo pueden consultar obras hijas asignadas a su contrata; cualquier intento de acceder a información de otra contrata es denegado con `MSG-ERR-001`. Los roles centrales y de auditoría tienen visibilidad nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar obras de la empresa colaboradora seleccionada."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_AUDITOR_PANGEA`, `ROLE_EECC`.
  * Scope requerido: `pangeaco:itemplans:read`.
  * Segregación multitenant forzada en servidor (`RN-GLO-002`) sobre `itemplan.id_empresa_colab` a partir del claim JWT `empresaColabId` para `ROLE_EECC`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/itemplans` — Consulta paginada server-side (`page=0`, `size=10`, filtros `itemplan`, `idProyecto`, `idSubProyecto`, `estados`, `search`, `sort`) retornando `recordsTotal`, `recordsFiltered` y arreglo `data` con `hasQuiebre` y `quiebreDetalle` (`200 OK`, `400 Bad Request`, `401/403`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/catalogos/proyectos` — Catálogo maestro de proyectos para autocompletado del modal de filtros.
  * `GET /api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` — Catálogo dependiente en cascada de subproyectos.
  * `GET /api/v1/pangeaco/catalogos/estados-plan` — Catálogo oficial de estados para selección múltiple.
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (exclusivamente `SELECT`): `pangeaco.itemplan`, `pangeaco.itemplan_madre`, `pangeaco.proyecto`, `pangeaco.subproyecto`, `pangeaco.empresa_colab`, `pangeaco.estado_plan`, `pangeaco.itemplan_quiebre`.
* **Eventos Asíncronos:**
  * Operación 100% de lectura sin publicación de eventos de dominio en Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-007 @smoke @happy_path
Scenario: Carga inicial paginada server-side con 10 registros por página y vínculo a Obra Madre
  Given que el usuario con rol "ROLE_GESTOR_PANGEA" tiene sesión activa
  When ingresa a la opción "Gestión de Obra > Consulta de Itemplan"
  Then el sistema consulta al servidor la primera página con tamaño "10" registros por defecto
  And muestra la grilla con columnas de acción de solo lectura, "ITEM PLAN", "ITEM PLAN(M)", "NOMBRE PLAN(M)", "NOMBRE PLAN", "SUBPROYECTO", "CANTIDAD", "PROVEEDOR", "ESTADO" y "FECHA REGISTRO"
  And presenta el resumen cuantitativo con el rango mostrado, total filtrado y total general

@HU-PAN-007 @happy_path @filters
Scenario: Filtrado multicriterio combinado con Proyecto, Subproyecto dependiente y Estados múltiples
  Given que el usuario abre el modal "Filtrar" desde la bandeja de Consulta de Itemplan
  When selecciona el proyecto "Cableado de Edificios", el subproyecto dependiente "FTTH Edificios" y los estados "EN OBRA" y "TERMINADO"
  And pulsa el botón "Aceptar"
  Then el modal se cierra y el servidor retorna únicamente los Itemplans Hijos que cumplen todos los criterios
  And la grilla se posiciona en la página 1 actualizando el contador de registros filtrados

@HU-PAN-007 @happy_path @quiebre
Scenario: Visualización de alerta de quiebre activo y tooltip descriptivo en columna ITEM PLAN
  Given que el Itemplan Hijo "24-0000000001" registra un quiebre técnico activo con motivo y observación
  When aparece en los resultados de la grilla principal
  Then la columna "ITEM PLAN" antepone el indicador destacado de alerta junto al código "24-0000000001"
  And al posicionar el cursor sobre el indicador se despliega el tooltip con el motivo del quiebre y las observaciones

@HU-PAN-007 @negative @validation
Scenario: Validación de formato de máscara de 13 caracteres para Código Itemplan
  Given que el usuario ha abierto el modal de filtros multicriterio
  When ingresa el código incompleto "24-00012" en el campo "Código Itemplan" e intenta confirmar con "Aceptar"
  Then el sistema bloquea la ejecución de la búsqueda
  And despliega el mensaje oficial de validación "MSG-PAN-009"

@HU-PAN-007 @negative @empty
Scenario: Consulta sin coincidencias despliega estado vacío oficial MSG-PAN-001
  Given que no existen Itemplans Hijos que coincidan con el código "24-9999999999"
  When el usuario aplica el filtro y pulsa "Aceptar"
  Then el servidor responde HTTP 200 OK con lista vacía y total filtrado en cero
  And la grilla muestra el mensaje oficial "MSG-PAN-001"

@HU-PAN-007 @negative @security
Scenario: Aislamiento multitenant obligatorio para usuario de Empresa Colaboradora (EECC)
  Given que el usuario autenticado posee rol "ROLE_EECC" asignado a la contrata "COBRA PERU S.A."
  When consulta la bandeja principal o intenta filtrar por un Itemplan perteneciente a otra contrata
  Then el servidor aplica obligatoriamente el filtro de pertenencia a "COBRA PERU S.A."
  And deniega cualquier intento forzado de acceso a obras ajenas con HTTP 403 Forbidden y "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Tiempo de respuesta backend $< 300\text{ ms}$ en $p95$ para consultas paginadas server-side sobre históricos masivos; timeout preventivo de 10 s (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Conexión contra Amazon Aurora Read Replica con rol exclusivo `SELECT`, segregación multitenant obligatoria extraída del JWT (`RN-GLO-002`) y supresión total de controles legacy de mutación (`Cancelar Itemplan`, `Mandar a diseño`, alta masiva).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-007-input.md` auditado, flujo `FLUJO-PAN-002` aprobado, reglas `RN-PAN-001/005/007/013` y `RN-GLO-001/002` catalogadas en SSOT y mensajes `MSG-PAN-001/005/009` + `MSG-ERR-001` validados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades críticas/altas (Quality Gate Passed), contratos OpenAPI 3.0.3 y lineamientos CoE verificados, desplegado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-007-funcional.md](HU-PAN-007-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-007-funcional.html](HU-PAN-007-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-007-tecnica.md](HU-PAN-007-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-007-tecnica.html](HU-PAN-007-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png) | [modal_log_estados_itemplan_gestion_obra_pangeaco.png](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)
