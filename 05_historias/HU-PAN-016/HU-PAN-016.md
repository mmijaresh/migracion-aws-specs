---
id: HU-PAN-016
title: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-005
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-010
  - RN-PAN-021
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

# HU-PAN-016 -- Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX

> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor Administrativo / Analista de Finanzas e Inversión CAPEX o Auditor Interno / Control de Inversiones SAP.
* **Quiero:** Acceder mediante autorización específica de gestión de órdenes de compra CAPEX a una bandeja tabular de 26 columnas que liste exclusivamente las solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) de Obras Madre bajo presupuesto **CAPEX**, exponiendo sus elementos de inversión `PEP1` y `PEP2`, trazabilidad SAP (`SolPed`, `Orden Compra`, `Cod. Certificacion`, `Contrato Marco`, `Código de material`) y equivalencia financiera (`P`, `Q`, `P*Q`), provista de buscador rápido, modal de filtrado por código de Obra Madre, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y acciones contextuales por fila para consultar posiciones SAP (`HU-PAN-017`) y, en filas `CERTIFICACION OC`, revisar Obras Hijas (`HU-PAN-002`) y descargar el acta oficial (`HU-PAN-006`), operando al 100% en modalidad de solo lectura.
* **Para:** Proveer control y trazabilidad financiera sobre la ejecución de presupuestos de capital (`CAPEX`) e imputaciones `PEP` de las Obras Madre históricas en AWS, protegiendo el acceso mediante permisos específicos y garantizando cero alteraciones de registros cerrados.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad Jerárquica]:** Toda solicitud CAPEX expone el código de su Obra Madre rectora (`Item plan Madre`) y, en transacciones de certificación, habilita la consulta de sus Obras Hijas vinculadas (`HU-PAN-002`).
* **`RN-PAN-002` [Certificación Económica Centralizada]:** Las transacciones SAP (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`) y sus importes (`Costo Total`, `Costo Sap`, `SolPed`, `Orden Compra`, `Cod. Certificacion`) se consolidan sobre la Obra Madre.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La consulta, el filtrado y la exportación de la bandeja CAPEX son 100% de solo lectura e idempotentes; quedan suprimidos todos los controles legacy de atención manual de creación/edición/certificación OC, reversión a pendiente y carga masiva de Excel.
* **`RN-PAN-008` [Gobernanza / Bloqueante de Visibilidad]:** Las solicitudes de tipo `CERTIFICACION OC` únicamente se proyectan cuando completaron el circuito de firmas digitales del acta (`Firma Completada / Atendido Gerente`).
* **`RN-PAN-009` [Cálculo Financiero `P`, `Q` y `P*Q`]:** El `Costo Total` (`P*Q`) suma los costos de mano de obra de sus posiciones; `P` es el preciario contractual de la Obra Madre CAPEX y `Q = ROUND(Costo Total / P, 2)` retornando `0.00` si `P` es cero o nulo.
* **`RN-PAN-010` [Segregación Presupuestaria y Permiso CAPEX / Bloqueante]:** Exige permiso específico de acceso CAPEX tanto en interfaz como en servicio, filtra exclusivamente subproyectos de presupuesto **CAPEX** y expone las columnas de elementos de inversión `PEP1` y `PEP2` (en reemplazo de las 4 columnas OPEX).
* **`RN-PAN-021` [Acciones Contextuales]:** Todas las filas muestran `Ver Detalle` (`HU-PAN-017`); exclusivamente `CERTIFICACION OC` habilita `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`, condicionado a existencia de acta según `RN-PAN-012`).
* **`RN-GLO-001` [Estados Observables]:** Los estados administrativos (`ATENDIDO`, `PENDIENTE`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`) se presentan en modo informativo de solo lectura.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Usuarios sin el permiso/scope CAPEX o con sesión vencida reciben bloqueo inmediato con `MSG-ERR-001`.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-023`: *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (Doble Barrera Frontend + Backend):**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_FINANZAS_CAPEX`, `ROLE_GESTOR_OC_CAPEX`, `ROLE_AUDITOR_INVERSIONES`.
  * Scope estricto obligatorio: `pangeaco:solicitudes-oc-capex:read` (validado mediante Angular Route Guard `capexAccessGuard` y `@PreAuthorize` en Spring Boot; HTTP `403 Forbidden` + `MSG-ERR-001` ante ausencia).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX&itemplanMadre=...&search=...&page=0&size=20&sort=...` — Retorna listado paginado de las 26 columnas CAPEX (`pep1`, `pep2`) aplicando `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, saneamiento de caracteres de control/ocultos en `solpedCesta` y `ordenCompra`, y formato ISO-8601 UTC para fechas. Retorna `MSG-PAN-023` cuando no hay coincidencias.
  * `GET /api/v1/pangeaco/solicitudes-oc-madre/export?tipoPresupuesto=CAPEX&format=xlsx|csv|pdf&itemplanMadre=...&search=...&columns=...` — Descarga streaming (`StreamingResponseBody`) de la sábana CAPEX respetando filtros y columnas visibles.
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.solicitud_orden_compra`, `pangeaco.solicitud_orden_compra_posicion`, `pangeaco.itemplan_madre`, `pangeaco.subproyecto`, `pangeaco.proyecto`, `pangeaco.empresa_colaboradora`, `pangeaco.estado_firma`.
* **Almacenamiento Cloud y Eventos:**
  * Amazon S3: Delegado exclusivamente a `HU-PAN-006` al descargar el acta en filas `CERTIFICACION OC`.
  * Eventos Kafka: Sin publicación de eventos (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-016 @smoke @happy_path
Scenario: Acceso autorizado y visualización de las 26 columnas CAPEX con PEP1, PEP2 y fórmula P*Q
  Given el usuario con rol "ROLE_FINANZAS_CAPEX" está autenticado con scope "pangeaco:solicitudes-oc-capex:read"
  When accede al módulo "Orden de Compra > Solicitud OC Item Madre CAPEX"
  Then el sistema invoca "GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX" retornando HTTP 200 OK
  And despliega únicamente solicitudes CAPEX con las 26 columnas oficiales incluyendo "PEP1", "PEP2", "SolPed", "Orden Compra", "P", "Q" y "P*Q" (RN-PAN-010)
  And verifica que "SolPed" y "Orden Compra" se presentan limpios de caracteres ocultos y "Q" equivale a "ROUND(Costo Total / P, 2)" (RN-PAN-009)
  And confirma la ausencia total de controles de validación, edición de Costo SAP o carga masiva Excel (RN-PAN-005)

@HU-PAN-016 @happy_path @filter @governance
Scenario: Filtrado por Obra Madre CAPEX y acciones contextuales en Certificación OC
  Given la Obra Madre CAPEX "M-EXT-24-10-002" registra transacciones "CREACION OC", "EDICION OC" y "CERTIFICACION OC" con firma completa y acta
  When el usuario filtra "M-EXT-24-10-002" en el modal "FILTRAR" y pulsa "Aceptar"
  Then visualiza los registros ordenados con "PEP1" igual a "P-0055-24-1460-00001"
  And habilita "Ver itemplans hijos" (HU-PAN-002) y "Descargar acta" (HU-PAN-006) exclusivamente en "CERTIFICACION OC" (RN-PAN-021)

@HU-PAN-016 @negative @security
Scenario: Bloqueo de acceso a bandeja CAPEX para usuario sin permiso específico CAPEX
  Given un usuario autenticado con permiso OPEX pero sin el scope "pangeaco:solicitudes-oc-capex:read"
  When intenta navegar a "Solicitud OC Item Madre CAPEX" o consumir "GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX"
  Then el sistema bloquea la petición retornando HTTP 403 Forbidden y presenta el mensaje oficial "MSG-ERR-001" (RN-PAN-010)

@HU-PAN-016 @negative @empty
Scenario: Filtrado por Obra Madre OPEX o inexistente en bandeja CAPEX
  Given el usuario autorizado se encuentra en la bandeja CAPEX
  When filtra por el código de Obra Madre OPEX "M-EXT-24-06-001"
  Then el sistema retorna HTTP 200 OK con lista vacía y despliega el mensaje oficial "MSG-PAN-023"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta paginada `GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=CAPEX` $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora PostgreSQL Read Replica y 10 s en API Gateway (`MSG-PAN-005`).
* **Seguridad CAPEX e Integridad de Datos:** Control de acceso reforzado en Angular Guard y Spring Security (`pangeaco:solicitudes-oc-capex:read`), limpieza automática de caracteres ocultos en `SolPed`/`Orden Compra` y aritmética `BigDecimal` (`HALF_UP`) con protección contra división por cero.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (JUnit 5 + Testcontainers PostgreSQL) y frontend (Angular) $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-016-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, `RN-PAN-021`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-023`, `MSG-ERR-001`, `MSG-PAN-005` validados contra SSOT; flujo `FLUJO-PAN-004` verificado.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed sin vulnerabilidades críticas/altas, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-016-funcional.md](HU-PAN-016-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-016-funcional.html](HU-PAN-016-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-016-tecnica.md](HU-PAN-016-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-016-tecnica.html](HU-PAN-016-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencia Visual Local:** [administrativo_orden_compra_solicitud_capex_pangeaco.png](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)
