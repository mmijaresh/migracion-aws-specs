---
id: HU-PAN-012
title: Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-011
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-018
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

# HU-PAN-012 -- Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura + Descarga Segura Cloud Storage)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Supervisor Técnico, Especialista de Licencias / Gestor Municipal, Gestor de Empresa Colaboradora (EECC) o Auditor Técnico / Control de Calidad.
* **Quiero:** Disponer en la sección inferior **"Gestionar Obra — Situación actual de la obra"** de la pantalla de Detalle Consulta Individual (`HU-PAN-011`) de una consola modular de solo lectura estructurada en cuatro pestañas correspondientes al ciclo de vida del Itemplan Hijo (**`Licencia`**, **`En Obra`**, **`Liquidado`** y **`Terminado`**), resaltando por defecto la etapa actual sin restringir la auditoría libre entre pestañas; permitiendo en **`Licencia`** consultar las sub-pestañas por estación técnica con su tabla de expedientes municipales, descarga directa del sustento digital y sub-modal de **"Comprobantes de Pago de Licencia"** con descarga segura; en **`En Obra`** visualizar el resumen operativo y abrir el modal **"Bitácora de Situaciones"** con la cronología inalterable de reportes de campo y descarga directa de sus evidencias adjuntas; en **`Liquidado`** revisar el resumen de liquidación y reutilizar la consulta de evidencias de campo (`HU-PAN-010`); y en **`Terminado`** auditar el consolidado de partidas ejecutadas por estación ancla y el costo total acumulado de órdenes de pedido; todo bajo estricta idempotencia y excluyendo cualquier acción de alta, edición, carga de archivos o aprobación legacy.
* **Para:** Centralizar la auditoría documental, municipal y de campo de cada obra en una única consola histórica inmutable, eliminando la pérdida de visibilidad de expedientes y bitácoras y garantizando cero escrituras accidentales en la base de datos.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo Itemplan Hijo auditado en sus pestañas de ciclo de vida preserva su trazabilidad técnica y documental hacia su Obra Madre rectora.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La navegación por las cuatro pestañas, la apertura de los modales de comprobantes y bitácora y la descarga de documentos son 100% de solo lectura e idempotentes. Se excluyen terminantemente botones o formularios legacy de alta/eliminación de entidades, guardado de expedientes, registro o validación manual de comprobantes, formulario `"REGISTRAR BITÁCORA"`, `"Liquidar la Obra"`, edición/recálculo de PO, `"APROBAR PROPUESTA"` y `"OBSERVAR"`.
* **`RN-PAN-018` [Auditoría de Ciclo de Vida y Bitácora]:** La consola selecciona por defecto la pestaña correspondiente al estado actual de la obra manteniendo navegación libre entre `Licencia`, `En Obra`, `Liquidado` y `Terminado`. Despliega estados vacíos oficiales cuando no existen registros (`MSG-PAN-016` en licencias, `MSG-PAN-017` en bitácora de situaciones y `MSG-PAN-018` en comprobantes) y gestiona la indisponibilidad de archivos cloud con `MSG-PAN-004`.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios de una Empresa Colaboradora (`EECC`) solo pueden consultar pestañas, bitácoras y descargar sustentos pertenecientes a obras asignadas a su contrata. Los perfiles centrales y de auditoría acceden a nivel nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-007`: *"Iniciando descarga segura del documento..."*
  * `MSG-PAN-016`: *"La obra seleccionada no registra expedientes de licencias municipales en el repositorio histórico."*
  * `MSG-PAN-017`: *"La obra seleccionada no registra situaciones reportadas en su bitácora de campo."*
  * `MSG-PAN-018`: *"El expediente seleccionado no cuenta con comprobantes de pago de licencias registrados."*
  * `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scopes requeridos: `pangeaco:itemplans:read` y `pangeaco:evidencias:read`.
  * Segregación multitenant (`RN-GLO-002`) y validación anti-IDOR del vínculo `(documentoId, itemplan)` en todos los endpoints y descargas S3; acceso a Amazon S3 exclusivo vía **IRSA** (`s3:GetObject` y `s3:HeadObject`).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query` — Carga diferida por pestaña):**
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/licencias` — Estaciones y expedientes municipales (`MSG-PAN-016` si vacío).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/licencias/{expedienteId}/comprobantes` — Comprobantes de pago del expediente (`MSG-PAN-018` si vacío).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/bitacora-situaciones` — Historial cronológico de situaciones de campo (`MSG-PAN-017` si vacío).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/cierre-partidas` — Consolidado de partidas ejecutadas por estación y `costoTotalActualPo` (excluyendo POs canceladas).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/documentos/{tipoDocumento}/{documentoId}/descarga` — Verificación `HeadObject` en Amazon S3 (`404 / MSG-PAN-004` si ausente) y emisión de `Pre-signed GET URL` (TTL 300 s, `Content-Disposition: attachment`) para `LICENCIA_EXPEDIENTE`, `LICENCIA_COMPROBANTE` o `BITACORA_SITUACION`.
  * Reutilización en pestaña `Liquidado`: `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias` (`HU-PAN-010`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (exclusivamente `SELECT` con rol `pangea_readonly`): `pangeaco.itemplan`, `pangeaco.estacion`, `pangeaco.licencia_entidad`, `pangeaco.licencia_expediente`, `pangeaco.licencia_comprobante`, `pangeaco.itemplan_bitacora_situacion`, `pangeaco.catalogo_situacion`, `pangeaco.orden_pedido`, `pangeaco.orden_pedido_detalle_mo`, `pangeaco.estado_po`.
* **Almacenamiento Cloud y Eventos:**
  * Bucket privado Amazon S3 `telecom-pangeaco-evidencias-<env>-us-east-1` con Block Public Access y SSE-S3. Sin publicación de eventos Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-012 @smoke @happy_path
Scenario: Consulta de Bitácora de Situaciones desde la pestaña En Obra y descarga de evidencia
  Given el usuario visualiza la pantalla "DETALLE CONSULTA" (HU-PAN-011) del Itemplan "25-5592500056"
  When selecciona la pestaña "En Obra" y pulsa la acción "Bitácora de Situaciones"
  Then se despliega el modal "Bitácora de Situaciones" en modalidad estrictamente de solo lectura sin el formulario "REGISTRAR BITÁCORA"
  And muestra las columnas "NRO", "ITEMPLAN", "DESCRIPCIÓN", "COMENTARIO", "EVIDENCIA", "FECHA REGISTRO" y "USUARIO REGISTRO"
  When pulsa "Descargar Evidencia" en una situación con archivo adjunto disponible
  Then el sistema muestra la notificación "MSG-PAN-007" e inicia la descarga directa desde almacenamiento cloud

@HU-PAN-012 @happy_path @licencias_comprobantes
Scenario: Auditoría de expedientes de licencia por estación y consulta de comprobantes de pago
  Given el Itemplan "25-5592500056" posee expedientes municipales en la estación "Fibra Óptica FO" con comprobantes asociados
  When el usuario selecciona la pestaña "Licencia" y pulsa "Abrir Comprobante" en el expediente "608-2022"
  Then se despliega el sub-modal "Comprobantes de Pago de Licencia" con "# Comprobante", "Fecha Emisión", "Monto", "Valida Comp.", "Preliq. Admin." y descarga en solo lectura
  And no existen controles para agregar entidades, editar expedientes ni registrar nuevos comprobantes

@HU-PAN-012 @negative @empty
Scenario: Estados vacíos oficiales cuando la obra no registra licencias, comprobantes ni situaciones
  Given el Itemplan "25-5592500099" no registra expedientes de licencia ni eventos en bitácora de situaciones
  When el usuario consulta la pestaña "Licencia"
  Then visualiza el estado vacío informativo oficial "MSG-PAN-016"
  When consulta el modal "Bitácora de Situaciones" desde "En Obra"
  Then visualiza el estado vacío informativo oficial "MSG-PAN-017"

@HU-PAN-012 @negative @storage
Scenario: Archivo de sustento ausente en almacenamiento cloud retorna MSG-PAN-004
  Given un expediente o evento de bitácora registra archivo adjunto pero el objeto no existe en Amazon S3
  When el usuario pulsa descargar el sustento
  Then el backend retorna HTTP 404 Not Found con código "MSG-PAN-004" y la interfaz muestra la advertencia sin cerrar el modal

@HU-PAN-012 @negative @security
Scenario: Bloqueo multitenant en consulta de pestañas y descargas para usuario EECC de otra contrata
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  When intenta consultar licencias, bitácoras o descargar sustentos de un Itemplan de "CONTRATA_B"
  Then el sistema deniega la operación con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Carga diferida por pestaña $< 250\text{ ms}$ en $p95$; generación de Pre-signed GET URL S3 $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora, 5 s en SDK S3 y 10 s en API Gateway (`MSG-PAN-005`).
* **Seguridad Cloud e Inmutabilidad:** Pre-signed URLs efímeras (TTL 300 s) con `HeadObject` previo y `Content-Disposition: attachment` sanitizado; acceso S3 vía IRSA de solo lectura; rol Aurora exclusivo `SELECT`; cero controles mutativos legacy.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (incluyendo LocalStack S3) y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-012-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-018`, `RN-GLO-002` y mensajes `MSG-PAN-016`, `MSG-PAN-017`, `MSG-PAN-018`, `MSG-PAN-004`, `MSG-PAN-007`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-012-funcional.md](HU-PAN-012-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-012-funcional.html](HU-PAN-012-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-012-tecnica.md](HU-PAN-012-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-012-tecnica.html](HU-PAN-012-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [detalle_consulta_individual_gestion_obra_pangeaco.png](assets/detalle_consulta_individual_gestion_obra_pangeaco.png) y [modal_evidencias_itemplan_gestion_obra_pangeaco.png](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)
