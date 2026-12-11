---
id: HU-PAN-005
title: Historial de Solicitudes y Certificaciones de Órdenes de Compra
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-010
  - RN-GLO-002
  - RN-GLO-004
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

# HU-PAN-005 -- Historial de Solicitudes y Certificaciones de Órdenes de Compra

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Financiera)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor Administrativo / Control Financiero, Jefatura de Obra / Gerencia, Gestor de Empresa Colaboradora (EECC) o Auditor Financiero / Auditoría Interna.
* **Quiero:** Desplegar desde la bandeja principal de Obras Madre (`HU-PAN-001`) una ventana modal interactiva e inmutable titulada **"LOG SOLICITUD OC"** que exhiba la relación cronológica de todas las solicitudes de Orden de Compra asociadas a la Obra Madre seleccionada (código de solicitud, tipo de solicitud, estado de atención, fecha de registro, fecha de validación, centro de costos, cuenta contable, área funcional, monto valorizado y código de certificación), incorporando búsqueda rápida en tiempo real, selector de visibilidad de columnas, ordenamiento tabular, exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y paginación interna.
* **Para:** Proporcionar transparencia, gobernanza y trazabilidad forense al ciclo financiero y presupuestario de las obras en AWS, permitiendo verificar importes comprometidos, imputaciones contables y códigos de certificación bajo una arquitectura 100% de solo lectura que impide alteraciones operativas accidentales.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-002` [Certificación / Integridad]:** Las solicitudes de orden de compra y las certificaciones financieras macro se consolidan centralizadamente sobre la Obra Madre (`M-EXT-YY-MM-XXX`). El modal expone todas las transacciones financieras asociadas a dicha entidad rectora.
* **`RN-PAN-005` [Bloqueante / Invariante Read-Only]:** La apertura del modal, el filtrado en tiempo real, el ordenamiento, la paginación y la exportación multiformato son operaciones 100% de solo lectura e idempotentes. Se excluye toda creación, edición, validación manual o anulación de solicitudes de orden de compra.
* **`RN-PAN-008` [Gobernanza / Filtro de Negocio]:** Las solicitudes de tipo `CERTIFICACION` expuestas en el historial corresponden únicamente a trámites que completaron satisfactoriamente el circuito multinivel de firmas del acta de obra.
* **`RN-PAN-010` [Contable / Segregación OPEX vs. CAPEX]:** Las solicitudes de obras con presupuesto operativo (OPEX) exponen obligatoriamente sus dimensiones de imputación (`CECO`, `CUENTA` y `AREA FUNCIONAL`); en proyectos de inversión (CAPEX) o cuando no aplique imputación OPEX, dichos campos exhiben el valor asignado o un guion informativo (`-`).
* **`RN-GLO-002` [Bloqueante / Seguridad RBAC]:** Los usuarios de Empresa Colaboradora (`EECC`) solo pueden consultar el historial de órdenes de compra de las Obras Madre asignadas a su contrata; cualquier intento sobre otra contrata es bloqueado con `MSG-ERR-001`. Los perfiles de gestión administrativa, jefatura, gerencia y auditoría tienen visibilidad nacional completa.
* **`RN-GLO-004` [Integración / Referencia Histórica]:** Los códigos de certificación expuestos corresponden a transacciones contables consolidadas e integradas de forma asíncrona con el sistema económico corporativo (SAP / RPA).
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-006`: *"La Obra Madre seleccionada no registra solicitudes de orden de compra ni certificaciones en el repositorio histórico."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el historial de órdenes de compra de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_GESTOR_FINANCIERO`, `ROLE_JEFE_OBRA_TOP`, `ROLE_GERENTE_TOP`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:obras-madre:read`.
  * Validación obligatoria de propiedad multitenant (`RN-GLO-002`) sobre `pangeaco.itemplan_madre.id_empresa_colab`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc` — Consulta paginada, filtrable (`search`) y ordenable (`sort`) del historial de solicitudes OC (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc/export` — Exportación en streaming (`format=xlsx|csv|pdf`) respetando filtro `search`, ordenamiento `sort` y columnas visibles (`columns`) (`200 OK` binario, `400`, `403`, `404`, `504`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.subproyecto`, `pangeaco.solicitud_orden_compra`.
* **Eventos Asíncronos:**
  * Operación 100% de consulta histórica sin publicación de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-005 @smoke @happy_path
Scenario: Visualización completa del historial de solicitudes y certificaciones OC de una Obra Madre
  Given el usuario autenticado visualiza la bandeja principal de Obras Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" registra 3 solicitudes OC de tipo "CREACION", "EDICION" y "CERTIFICACION"
  When presiona el botón "Ver log OC" en la fila de "M-EXT-24-12-001"
  Then se despliega el modal "LOG SOLICITUD OC" con el subtítulo "ItemPlan: M-EXT-24-12-001"
  And exhibe las 10 columnas de solo lectura: "CÓDIGO", "TIPO SOLICITUD", "ESTADO", "FECHA REGISTRO", "FECHA VALIDACIÓN", "CECO", "CUENTA", "AREA FUNCIONAL", "MONTO" y "CÓDIGO DE CERTIFICACIÓN"
  And lista las solicitudes "OP-2024-12-00005", "OP-2024-12-00004" y "OP-2024-12-00001" con sus montos valorizados y el código de certificación "5044767364"
  And muestra el contador de registros, la paginación interna y el botón "Cerrar"

@HU-PAN-005 @happy_path @toolbar
Scenario: Búsqueda rápida, selector de visibilidad de columnas y exportación multiformato
  Given el modal "LOG SOLICITUD OC" de la Obra Madre "M-EXT-24-12-001" está abierto con 3 registros
  When el usuario escribe "CERTIFICACION" en el campo "Buscar registros..."
  Then la grilla filtra dinámicamente mostrando únicamente la solicitud "OP-2024-12-00005"
  And al ocultar columnas mediante "Visibilidad de Columna" y presionar "Excel", "CSV" o "PDF" el archivo descargado contiene únicamente las filas filtradas y columnas visibles

@HU-PAN-005 @negative @empty
Scenario: Obra Madre sin solicitudes de orden de compra despliega MSG-PAN-006
  Given la Obra Madre "M-EXT-24-01-000" existe pero no registra solicitudes de orden de compra en el repositorio histórico
  When el usuario presiona el botón "Ver log OC"
  Then el servicio retorna HTTP 200 OK con lista vacía y código "MSG-PAN-006"
  And el modal despliega el mensaje informativo oficial "MSG-PAN-006"

@HU-PAN-005 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre historial OC de Obra Madre ajena
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And la Obra Madre "M-EXT-24-12-001" pertenece a "CONTRATA_B"
  When intenta consultar el log de solicitudes OC de "M-EXT-24-12-001"
  Then el sistema deniega la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Tiempo de respuesta de consulta $< 250\text{ ms}$ en $p95$; exportación multiformato en streaming $< 2\text{ s}$; timeout preventivo de API Gateway en 10 s (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Conexión BD con rol exclusivamente `SELECT` sobre Aurora Read Replica, validación RBAC/EECC obligatoria en servidor, supresión total de formularios de alta, edición, validación de costos o anulación de OC.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-005-input.md` auditado, reglas `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-010`, `RN-GLO-002`, `RN-GLO-004` y mensajería oficial (`MSG-PAN-006`, `MSG-PAN-005`, `MSG-ERR-001`) verificados en el SSOT.
* **DoD Checklist:** Escenarios BDD automatizados en verde, escaneo SonarQube sin vulnerabilidades críticas (Quality Gate Passed), cumplimiento CoE verificado y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-005-funcional.md](HU-PAN-005-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-005-funcional.html](HU-PAN-005-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-005-tecnica.md](HU-PAN-005-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-005-tecnica.html](HU-PAN-005-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png](assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png)
