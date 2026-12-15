---
id: HU-PAN-008
title: Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-014
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: Amazon Aurora PostgreSQL 16 (Read Replica)
  event_broker: Amazon MSK (Apache Kafka)
  object_storage: Amazon S3
---

# HU-PAN-008 -- Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Forense)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Control de Despliegue, Gestor de Empresa Colaboradora (EECC) o Auditor de Operaciones / Control Financiero.
* **Quiero:** Disponer de una ventana modal interactiva e inmutable titulada **"LOG DE ESTADOS"**, disparada desde la columna de acciones de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`), que exhiba en **orden cronológico ascendente** (desde el estado inicial `REGISTRADO` hasta el estado más reciente, incluyendo eventuales retornos históricos por reprocesos) la relación completa de transiciones de estado del Itemplan Hijo seleccionado, mostrando estado alcanzado, fecha y hora exacta, usuario responsable en mayúsculas, motivo estandarizado (con guion `-` cuando no aplique causal formal) y comentarios registrados (o `-` si no existen), con paginación ligera de **10 registros por página** y cierre rápido sin perder los filtros ni la paginación de la bandeja de origen.
* **Para:** Garantizar la transparencia, gobernanza y trazabilidad forense del avance operativo de cada obra hija en AWS, proporcionando evidencia inalterable del responsable y momento exacto de cada cambio bajo una arquitectura 100% de solo lectura y facilitando auditorías de certificación y resolución de controversias contractuales.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** El log de estados audita exclusivamente el ciclo de vida operativo de la entidad Obra Hija (`YY-XXXXXXXXXX`, 13 caracteres) vinculada unívocamente a su Obra Madre rectora. La cabecera exhibe inequívocamente el código de la obra hija consultada sin mezclar eventos de obras madre ni de otros dominios.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura del modal, la navegación entre páginas del historial y el cierre de la ventana son operaciones 100% de solo lectura e idempotentes. Queda terminantemente prohibida cualquier mutación, edición/eliminación de registros históricos, cambio manual de estado, cancelación o pase a diseño.
* **`RN-PAN-014` [Trazabilidad / Presentación]:** El modal de Log de Estados presenta la cronología inalterable de transiciones ordenadas de forma **ascendente** (desde `REGISTRADO` hasta el estado más reciente), exponiendo estado alcanzado, marca temporal exacta (`YYYY-MM-DD HH:mm:ss`), usuario responsable en mayúsculas, motivo estandarizado (`-` cuando no aplique causal formal) y comentarios u observaciones (o `-` si están vacíos), con paginación ligera de **10 registros por página**.
* **`RN-GLO-001` [Secuencia / Auditoría del Ciclo de Vida]:** Las transiciones expuestas permiten verificar el cumplimiento del ciclo de vida oficial de la obra hija (`REGISTRADO` $\rightarrow$ `DISEÑO` $\rightarrow$ `EN LICENCIA` $\rightarrow$ `EN APROBACIÓN` $\rightarrow$ `EN OBRA` $\rightarrow$ `LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `CERTIFICADO` o `CANCELADO`, contemplando retornos históricos de `LIQUIDADO` a `EN OBRA` por observaciones técnicas).
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida en servidor que el Itemplan Hijo pertenezca a su propia contrata antes de desplegar su bitácora. Los perfiles centrales de Pangea, supervisión y auditoría tienen visibilidad nacional completa.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-010`: *"El Itemplan seleccionado no registra transiciones de estado en la bitácora histórica."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:itemplans:read`.
  * Validación obligatoria de tenant (`RN-GLO-002`) sobre `itemplan.id_empresa_colab`.
* **Endpoint API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/log-estados` — Consulta paginada ligera (`page=0`, `size=10` por defecto, máximo `50`), ordenada determinísticamente por `fecha_actualizacion ASC, id_log ASC`, con normalización de `usuario` en mayúsculas y `motivo`/`comentario` vacíos hacia `"-"` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan`, `pangeaco.itemplan_log_estado`, `pangeaco.estado_plan`, `pangeaco.motivo_cambio_estado`.
* **Eventos Asíncronos:**
  * Operación 100% de consulta sin publicación de eventos de dominio en Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-008 @smoke @happy_path
Scenario: Visualización cronológica ascendente del Log de Estados de un Itemplan Hijo
  Given el usuario autenticado visualiza la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo "25-5592500061" registra transiciones históricas incluyendo retorno de "LIQUIDADO" a "EN OBRA" hasta "CERTIFICADO"
  When presiona el botón "Ver Log" en la fila del Itemplan "25-5592500061"
  Then se despliega el modal "LOG DE ESTADOS" mostrando el subtítulo "ItemPlan: 25-5592500061"
  And lista las transiciones en orden cronológico ascendente desde "REGISTRADO" hasta el estado más reciente
  And exhibe las 5 columnas de solo lectura: "ESTADO", "FECHA", "USUARIO", "MOTIVO" y "COMENTARIO"
  And muestra el identificador de usuario en mayúsculas y normaliza con un guion "-" los motivos y comentarios sin valor registrado

@HU-PAN-008 @happy_path @pagination
Scenario: Paginación ligera de 10 registros por página y retorno limpio a la bandeja principal
  Given el Itemplan Hijo "25-5592500061" posee 13 eventos históricos en su bitácora de estados
  When el usuario abre el modal "LOG DE ESTADOS"
  Then la página 1 exhibe los primeros 10 registros en orden cronológico ascendente
  And al avanzar a la página 2 exhibe los 3 registros restantes preservando la secuencia temporal
  And al pulsar "Cerrar" retorna a la bandeja principal (HU-PAN-007) manteniendo intactos sus filtros y paginación

@HU-PAN-008 @negative @empty
Scenario: Itemplan Hijo sin eventos en la bitácora histórica despliega MSG-PAN-010
  Given el Itemplan Hijo "22-2111100000" existe en el sistema pero no registra transiciones en la bitácora
  When el usuario abre el modal "LOG DE ESTADOS"
  Then el servicio retorna HTTP 200 OK con lista vacía y código "MSG-PAN-010"
  And el modal despliega el mensaje informativo oficial "MSG-PAN-010"

@HU-PAN-008 @negative @security
Scenario: Bloqueo de acceso multitenant para usuario EECC sobre Itemplan Hijo de otra contrata
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And el Itemplan Hijo "25-5592500061" pertenece a "CONTRATA_B"
  When intenta consultar el log de estados de "25-5592500061"
  Then el sistema deniega la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia de consulta $< 200\text{ ms}$ en $p95$; timeout preventivo de 9 s en Aurora y 10 s en API Gateway (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Usuario BD con privilegio exclusivo `SELECT` sobre Aurora Read Replica, validación obligatoria RBAC/EECC en backend y ausencia total de controles transaccionales de escritura, cancelación o cambio de estado en UI.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-008-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-014`, `RN-GLO-001`, `RN-GLO-002`, paginación 10/pág., normalización con guion `-` y mensaje `MSG-PAN-010` verificados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-008-funcional.md](HU-PAN-008-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-008-funcional.html](HU-PAN-008-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-008-tecnica.md](HU-PAN-008-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-008-tecnica.html](HU-PAN-008-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [modal_log_estados_itemplan_gestion_obra_pangeaco.png](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png) y [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
