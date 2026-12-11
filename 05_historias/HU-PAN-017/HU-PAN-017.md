---
id: HU-PAN-017
title: Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-015
  - HU-PAN-016
  - HU-PAN-002
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-012
  - RN-PAN-021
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

# HU-PAN-017 -- Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación

> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor Administrativo / Analista de Finanzas OPEX o CAPEX, o Auditor Financiero / Auditor SAP.
* **Quiero:** Disponer en cada fila de las bandejas administrativas de Solicitudes OC OPEX (`HU-PAN-015`) y CAPEX (`HU-PAN-016`) de la acción `Ver Detalle` que despliegue la ventana modal transversal `DETALLE SOLICITUD` con el desglose tabular de 7 columnas de posiciones SAP (`ITEMPLAN`, `SUBPROYECTO`, `NOMBRE PROYECTO`, `COSTO MO`, `SOLPED`, `OC`, `POSICION`), equipada con buscador rápido, selector de visibilidad de columnas, paginación y exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), e integrar exclusivamente en las filas de tipo `CERTIFICACION OC` las acciones contextuales reutilizables para consultar `Itemplans Hijas` (`HU-PAN-002`) y descargar el `Acta Oficial` (`HU-PAN-006`); operando al 100% en modalidad de solo lectura.
* **Para:** Completar el circuito de auditoría financiera desde la bandeja contable hasta el nivel atómico de posición SAP y sus sustentos documentales de certificación, evitando duplicar desarrollos mediante la reutilización modular (DRY) y garantizando la inmutabilidad absoluta de los registros históricos.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad Jerárquica]:** En las transacciones `CERTIFICACION OC`, la acción contextual `Ver itemplans hijos` enlaza la solicitud financiera de la Obra Madre con las Obras Hijas que sustentan la ejecución física (`HU-PAN-002`).
* **`RN-PAN-002` [Certificación Económica Centralizada]:** El modal `DETALLE SOLICITUD` evidencia el vínculo directo entre la Obra Madre, su subproyecto, el costo de mano de obra de cada posición y los documentos de compra SAP (`SOLPED`, `OC`, `POSICION`).
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura del modal de posiciones, la exportación, la consulta de Obras Hijas y la descarga del acta son 100% de solo lectura e idempotentes; quedan excluidos el modal editable `"ATENDER SOLICITUD"`, la generación dinámica de actas sin firma y cualquier modificación de posiciones o montos.
* **`RN-PAN-008` [Gobernanza / Bloqueante de Visibilidad]:** Toda fila de `CERTIFICACION OC` elegible para auditoría en las bandejas OPEX y CAPEX cuenta con su circuito de firmas digitales completado (`Firma Completada / Atendido Gerente`), habilitando la inspección de posiciones, obras hijas y acta firmada.
* **`RN-PAN-009` [Consistencia Financiera `P*Q`]:** La sumatoria de la columna `COSTO MO` de todas las posiciones desplegadas en `DETALLE SOLICITUD` coincide exactamente con el `Costo Total` (`P*Q`) mostrado en la fila de la bandeja principal.
* **`RN-PAN-012` [Disponibilidad y Descarga Segura de Acta / Bloqueante]:** La acción contextual `Descargar acta` en filas `CERTIFICACION OC` se habilita únicamente cuando la Obra Madre cuenta con documento de acta registrado en almacenamiento cloud y ejecuta la descarga directa mediante canal seguro de solo lectura (`HU-PAN-006`).
* **`RN-PAN-021` [Desglose SAP y Acciones Contextuales]:** Gobierna las 7 columnas obligatorias del modal `DETALLE SOLICITUD` (`ITEMPLAN`, `SUBPROYECTO`, `NOMBRE PROYECTO`, `COSTO MO`, `SOLPED`, `OC`, `POSICION`), su disponibilidad en el 100% de transacciones (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`) y la habilitación exclusiva de `Ver itemplans hijos` y `Descargar acta` en filas `CERTIFICACION OC`.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Exige token JWT vigente y autorización acorde al tipo de presupuesto de la solicitud consultada (`OPEX` o `CAPEX`), impidiendo consultas cruzadas sin permiso (`MSG-ERR-001`).
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."*
  * `MSG-PAN-024`: *"La solicitud de orden de compra seleccionada no registra posiciones detalladas en el repositorio histórico."*
  * `MSG-PAN-002`: *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."*
  * `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Validación presupuestaria contextual contra IDOR (`SolicitudOcPosicionAuthorizer`): si la solicitud pertenece a un subproyecto `OPEX` exige `pangeaco:solicitudes-oc-opex:read`; si pertenece a un subproyecto `CAPEX` exige estrictamente `pangeaco:solicitudes-oc-capex:read` (`HTTP 403 Forbidden` + `MSG-ERR-001` ante intento cruzado).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_FINANZAS_OPEX`, `ROLE_FINANZAS_CAPEX`, `ROLE_GESTOR_ADMIN_PANGEA`, `ROLE_GESTOR_OC_CAPEX`, `ROLE_AUDITOR_PANGEA`, `ROLE_AUDITOR_INVERSIONES`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones` — Retorna el listado paginado de las 7 columnas de posiciones SAP (`itemplanMadre`, `subproyecto`, `nombrePlan`, `costoMo`, `solpedCesta`, `ordenCompra`, `posicion`) más el resumen consolidado `costoTotalPosiciones`. Retorna `MSG-PAN-024` cuando no registra posiciones.
  * `GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones/export` — Exportación streaming (`xlsx`, `csv`, `pdf`) respetando búsqueda, ordenamiento y columnas visibles del modal.
  * **Endpoints Transversales Reutilizados (Solo filas `CERTIFICACION OC`):**
    * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` (`HU-PAN-002`) y `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias` (`HU-PAN-010`).
    * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` (`HU-PAN-006`, S3 Pre-signed URL TTL 300 s).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.solicitud_orden_compra`, `pangeaco.solicitud_orden_compra_posicion`, `pangeaco.itemplan_madre`, `pangeaco.subproyecto`, `pangeaco.proyecto`, `pangeaco.documento_acta_madre`.
* **Almacenamiento Cloud y Eventos:**
  * Amazon S3: Delegado al contrato `HU-PAN-006` para descarga del Acta Oficial y `HU-PAN-010` para evidencias desde el modal de Obras Hijas.
  * Eventos Kafka: Sin publicación de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-017 @smoke @happy_path
Scenario: Apertura del modal DETALLE SOLICITUD con las 7 columnas SAP desde bandeja OPEX o CAPEX
  Given el usuario autenticado visualiza la bandeja de Solicitudes OC OPEX (HU-PAN-015) o CAPEX (HU-PAN-016)
  And la solicitud "OP-2024-06-00002" registra posiciones SAP con suma de "COSTO MO" igual a "196,517.07"
  When presiona el botón "Ver Detalle" en la fila de "OP-2024-06-00002"
  Then el sistema invoca "GET /api/v1/pangeaco/solicitudes-oc-madre/OP-2024-06-00002/posiciones" retornando HTTP 200 OK
  And despliega el modal "DETALLE SOLICITUD" con las 7 columnas oficiales: "ITEMPLAN", "SUBPROYECTO", "NOMBRE PROYECTO", "COSTO MO", "SOLPED", "OC" y "POSICION" (RN-PAN-021)
  And verifica que la suma de "COSTO MO" coincide con el "Costo Total" de la bandeja principal (RN-PAN-009)
  And confirma la ausencia de campos editables de atención OC y botón "Guardar" (RN-PAN-005)

@HU-PAN-017 @happy_path @certification
Scenario: Habilitación de acciones contextuales de Obras Hijas y Descarga de Acta exclusivamente en CERTIFICACION OC
  Given la bandeja muestra una fila "CREACION OC" ("OP-2024-06-00002") y una fila "CERTIFICACION OC" ("OP-2024-11-00010") con acta registrada
  When el auditor inspecciona las acciones disponibles por fila
  Then en "CREACION OC" visualiza únicamente "Ver Detalle"
  And en "CERTIFICACION OC" visualiza "Ver Detalle", "Ver itemplans hijos" y "Descargar acta" (RN-PAN-021)
  When presiona "Ver itemplans hijos" en "OP-2024-11-00010"
  Then se despliega el modal reutilizado "ITEMPLANS HIJAS" (HU-PAN-002) sin recargar la bandeja
  When presiona "Descargar acta" en "OP-2024-11-00010"
  Then se muestra la notificación "MSG-PAN-007" y se descarga directamente el PDF del acta desde almacenamiento cloud (HU-PAN-006)

@HU-PAN-017 @negative @empty
Scenario: Solicitud OC sin posiciones detalladas despliega mensaje oficial MSG-PAN-024
  Given la solicitud histórica "OP-2023-01-00099" no registra posiciones en el repositorio histórico
  When el usuario presiona "Ver Detalle" sobre dicha solicitud
  Then el sistema retorna HTTP 200 OK con lista vacía y despliega el mensaje oficial "MSG-PAN-024" dentro del modal

@HU-PAN-017 @negative @security
Scenario: Bloqueo de consulta cruzada de posiciones CAPEX por usuario sin scope CAPEX
  Given un usuario autenticado posee únicamente scope "pangeaco:solicitudes-oc-opex:read"
  When invoca directamente "GET /api/v1/pangeaco/solicitudes-oc-madre/OP-2025-03-00002/posiciones" correspondiente a una obra CAPEX
  Then el sistema rechaza la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta de posiciones `GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones` $< 250\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora Read Replica y 10 s en API Gateway (`MSG-PAN-005`).
* **Reutilización Modular (DRY) y Seguridad:** Componente modal único compartido entre OPEX y CAPEX; validación estricta de scope presupuestario contra acceso cruzado (IDOR) y limpieza de caracteres de control en `SOLPED`/`OC`.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (JUnit 5 + Testcontainers PostgreSQL) y frontend (Angular) $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-017-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-012`, `RN-PAN-021`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-024`, `MSG-PAN-002`, `MSG-PAN-008`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT; flujo `FLUJO-PAN-004` verificado.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed sin vulnerabilidades críticas/altas, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-017-funcional.md](HU-PAN-017-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-017-funcional.html](HU-PAN-017-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-017-tecnica.md](HU-PAN-017-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-017-tecnica.html](HU-PAN-017-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [administrativo_orden_compra_solicitud_opex_pangeaco.png](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png) | [administrativo_orden_compra_solicitud_capex_pangeaco.png](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)
