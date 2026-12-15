---
id: HU-PAN-009
title: Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-015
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

# HU-PAN-009 -- Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Técnico-Económica)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Control de Costos, Gestor de Empresa Colaboradora (EECC) o Auditor Técnico / Supervisor de Obra.
* **Quiero:** Disponer de una interfaz modal interactiva (**"ESTACIONES"**) invocada desde la columna de acciones de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`) mediante **"Ver Estaciones"**, que permita seleccionar la estación técnica configurada (por defecto Fibra Óptica `FO`) y presente dos paneles paralelos diferenciados para **Órdenes de Pedido de Materiales (`MAT`)** y **Órdenes de Pedido de Mano de Obra (`MO`)** en formato de tarjetas colapsables con código de PO, estado operativo, empresa colaboradora responsable y monto total en Soles (`S/.`); y que mediante la acción **"Ver Detalle"** abra un modal secundario (**"DETALLE PO"**) con dos pestañas 100% de solo lectura: **`LOG PO`** (cronología ascendente de estados con Estado, Fecha y Usuario) y **`DETALLE`** (desglose técnico-económico diferenciado por partidas baremadas para `MO` o materiales con unidad de medida para `MAT`, con subtotales y total general en Soles).
* **Para:** Garantizar la transparencia técnico-económica y la auditoría expedita del presupuesto operativo asignado a cada obra hija en AWS, desglosando costos entre materiales y mano de obra y verificando la evolución histórica de cada orden de pedido sin riesgo de alteraciones accidentales ni acciones mutativas sobre datos contractuales.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-002` [Certificación / Consolidación]:** La orden de pedido (`PO`) sustenta el detalle técnico-económico operativo de la obra hija, mientras que la consolidación contractual y las órdenes de compra SAP permanecen gobernadas a nivel de la Obra Madre.
* **`RN-PAN-004` [Cálculo / Presentación Diferenciada]:** En la pestaña **`DETALLE`** de una PO, el sistema adapta columnas y fórmulas según su naturaleza:
  * Para **Mano de Obra (`MO`)**: exhibe `Código`, `Partida`, `Baremo`, `Precio`, `Cantidad Inicial`, `Cantidad Final` y `Total`, calculando cada subtotal como `Baremo * Precio * Cantidad Final`.
  * Para **Materiales (`MAT`)**: exhibe `Material`, `Descripción`, `UDM`, `Precio`, `Cantidad Inicial`, `Cantidad Final` y `Total`, calculando cada subtotal como `Precio * Cantidad Final`.
  * El `TOTAL: S/.` al pie corresponde a la sumatoria exacta de los subtotales de la orden formateada a 2 decimales.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura del modal de estaciones, la expansión/colapso de tarjetas y la consulta del modal `DETALLE PO` (pestañas `LOG PO` y `DETALLE`) son operaciones 100% de solo lectura e idempotentes. Se suprimen terminantemente las acciones legacy de edición, cancelación, alta manual de PO y modificación de partidas.
* **`RN-PAN-015` [Visualización / Auditoría en Estaciones]:** La consulta de una estación técnica clasifica las POs en dos paneles paralelos (`MAT` a la izquierda y `MO` a la derecha). Cada tarjeta muestra código de orden, estado operativo, EECC y monto total, habilitando el modal secundario `DETALLE PO` con las pestañas `LOG PO` y `DETALLE`.
* **`RN-GLO-001` [Estandarización Tabular y Ciclo de Vida]:** Las tablas de `LOG PO` y `DETALLE` aplican formato estandarizado, orden cronológico ascendente por fecha en la bitácora de PO (`REGISTRADO` $\rightarrow$ `VALIDADO` $\rightarrow$ `CERTIFICADO`) y formato numérico monetario con dos decimales.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios con rol de Empresa Colaboradora (`EECC`) únicamente visualizan estaciones y órdenes de pedido pertenecientes a su contrata asignada. Los perfiles centrales de Pangea, supervisión y auditoría tienen visibilidad nacional completa.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-011`: *"La estación seleccionada no cuenta con órdenes de pedido (PO) registradas en el repositorio histórico."*
  * `MSG-PAN-012`: *"La orden de pedido seleccionada no registra transiciones de estado en su bitácora histórica (Log PO)."*
  * `MSG-PAN-013`: *"La orden de pedido seleccionada no registra desglose de partidas ni materiales asociados."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scopes requeridos: `pangeaco:itemplans:read` y `pangeaco:ordenes-pedido:read`.
  * Validación obligatoria de aislamiento multitenant (`RN-GLO-002`) sobre `itemplan.id_empresa_colab` y `orden_pedido.id_empresa_colab`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/estaciones` — Retorna las estaciones técnicas de la obra hija (por defecto `FO`) con sus órdenes de pedido agrupadas en `ordenesMat` y `ordenesMo` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/ordenes-pedido/{codigoPo}` — Retorna el detalle completo de una PO discriminando `tipoArea` (`MAT` o `MO`), `logEstados` ordenado ascendentemente, `itemsDetalle` con cálculos exactos `BigDecimal` (`RN-PAN-004`) y `costoTotalGeneral` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan`, `pangeaco.estacion`, `pangeaco.orden_pedido`, `pangeaco.estado_po`, `pangeaco.orden_pedido_log_estado`, `pangeaco.orden_pedido_detalle_mo`, `pangeaco.orden_pedido_detalle_mat`, `pangeaco.empresa_colab`.
* **Eventos Asíncronos:**
  * Operación 100% de lectura; no publica ni consume eventos en Apache Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-009 @smoke @happy_path
Scenario: Visualización de Estación FO con paneles paralelos MAT y MO y acceso a Detalle PO de Mano de Obra
  Given el usuario autenticado visualiza la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo "25-5592500061" registra la estación "FO" con la PO de Mano de Obra "2025-551300061" en estado "CERTIFICADO" por S/. 3,611.10
  When presiona "Ver Estaciones" en la fila del Itemplan "25-5592500061"
  Then se despliega el modal "ESTACIONES" con subtítulo "ItemPlan: 25-5592500061" y estación "FO" activa por defecto
  And exhibe los paneles paralelos "MAT" y "MO" con la tarjeta colapsable de la PO "2025-551300061"
  When el usuario pulsa "Ver Detalle" sobre la tarjeta de la PO "2025-551300061"
  Then se despliega el modal "DETALLE PO" con subtítulo "PO: 2025-551300061" y las pestañas "LOG PO" y "DETALLE" en modo estrictamente solo lectura
  And en "DETALLE" muestra las columnas de Mano de Obra con la partida "PANG-CABLEADO-1", Baremo 1.00, Precio 240.74, Cantidad Final 15.00 y Total S/. 3,611.10

@HU-PAN-009 @happy_path @materiales
Scenario: Desglose diferenciado de Orden de Pedido de Materiales (MAT) y auditoría en pestaña LOG PO
  Given el usuario tiene abierto el modal "ESTACIONES" con una PO de Materiales "2025-551300099"
  When pulsa "Ver Detalle" en la tarjeta de la PO "2025-551300099"
  Then la pestaña "DETALLE" muestra las columnas de Materiales ("Material", "Descripción", "UDM", "Precio", "Cantidad Inicial", "Cantidad Final", "Total") aplicando Precio * Cantidad Final
  And al seleccionar la pestaña "LOG PO" visualiza la cronología ascendente de estados con las columnas "ESTADO", "FECHA" y "USUARIO"

@HU-PAN-009 @negative @empty
Scenario: Estación técnica sin Órdenes de Pedido registradas despliega MSG-PAN-011
  Given el Itemplan Hijo "25-5592500099" se encuentra en etapa preliminar sin órdenes de pedido generadas en su estación "FO"
  When el usuario presiona "Ver Estaciones" para dicha obra hija
  Then el modal "ESTACIONES" despliega el mensaje informativo oficial "MSG-PAN-011" sin botones de alta manual ni edición

@HU-PAN-009 @negative @security
Scenario: Bloqueo de acceso multitenant para usuario EECC sobre estaciones u órdenes de pedido de otra contrata
  Given el usuario posee rol "ROLE_EECC" perteneciente a "CONTRATA_A"
  And el Itemplan Hijo "25-5592500061" y su PO "2025-551300061" pertenecen a "CONTRATA_B"
  When intenta consultar las estaciones de "25-5592500061" o el detalle directo de "2025-551300061"
  Then el sistema deniega la operación con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia de consulta $< 250\text{ ms}$ en $p95$ para `/estaciones` y `/ordenes-pedido/{codigoPo}`; timeout preventivo de 9 s en Aurora y 10 s en API Gateway (`MSG-PAN-005`).
* **Precisión Monetaria e Inmutabilidad:** Cálculos de subtotales y total general mediante `BigDecimal` (`RoundingMode.HALF_UP`, escala 2), usuario de base de datos con permiso exclusivo `SELECT` sobre Aurora Read Replica y supresión total de controles mutativos legacy en UI.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-009-input.md` auditado; reglas `RN-PAN-002`, `RN-PAN-004`, `RN-PAN-005`, `RN-PAN-015`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-011`, `MSG-PAN-012`, `MSG-PAN-013` verificados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-009-funcional.md](HU-PAN-009-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-009-funcional.html](HU-PAN-009-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-009-tecnica.md](HU-PAN-009-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-009-tecnica.html](HU-PAN-009-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [modal_estaciones_itemplan_gestion_obra_pangeaco.png](assets/modal_estaciones_itemplan_gestion_obra_pangeaco.png), [modal_detalle_po_gestion_obra_pangeaco.png](assets/modal_detalle_po_gestion_obra_pangeaco.png), [modal_detalle_log_po_gestion_obra_pangeaco.png](assets/modal_detalle_log_po_gestion_obra_pangeaco.png) y [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
