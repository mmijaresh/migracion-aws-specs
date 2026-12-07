---
id: HU-PAN-015
title: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX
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

# HU-PAN-015 -- Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX

> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor Administrativo / Analista de Finanzas OPEX o Auditor Interno / Control Financiero.
* **Quiero:** Visualizar una bandeja tabular especializada en solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) de Obras Madre bajo presupuesto **OPEX**, estructurada en 28 columnas técnico-contables (`Ceco`, `Cuenta`, `Área funcional`, `Linea opex`, trazabilidad SAP `SolPed`, `Orden Compra`, `Cod. Certificacion`, `Contrato Marco`, `Código de material` y cálculo de equivalencia `P`, `Q`, `P*Q`), provista de buscador rápido, modal de filtrado por código de Obra Madre, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y disparadores de solo lectura por fila para consultar el detalle de posiciones SAP (`HU-PAN-017`) y, en filas de `CERTIFICACION OC`, inspeccionar obras hijas (`HU-PAN-002`) y descargar el acta oficial (`HU-PAN-006`).
* **Para:** Asegurar la transparencia, trazabilidad contable y disponibilidad permanente del histórico financiero OPEX de Obras Madre en la nueva plataforma cloud, eliminando el riesgo de modificaciones accidentales sobre órdenes de compra o certificaciones cerradas y agilizando las auditorías financieras con SAP.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad Jerárquica]:** Toda solicitud listada expone el código de su Obra Madre rectora (`Item plan Madre`) y, en transacciones de certificación, habilita la consulta de sus Obras Hijas vinculadas (`HU-PAN-002`).
* **`RN-PAN-002` [Certificación Económica Centralizada]:** Las transacciones de orden de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`) y sus importes (`Costo Total`, `Costo Sap`, `SolPed`, `Orden Compra`, `Cod. Certificacion`) se consolidan sobre la Obra Madre.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La carga de la bandeja OPEX, el filtrado por Obra Madre y la exportación son 100% de solo lectura e idempotentes; quedan suprimidos todos los controles legacy de validación manual, atención de solicitudes, reversión a pendiente y carga masiva de archivos Excel.
* **`RN-PAN-008` [Gobernanza / Bloqueante de Visibilidad]:** Las solicitudes cuya transacción sea `CERTIFICACION OC` únicamente se proyectan en la bandeja cuando han completado satisfactoriamente el circuito de firmas digitales del acta (`Firma Completada / Atendido Gerente`).
* **`RN-PAN-009` [Cálculo Financiero `P`, `Q` y `P*Q`]:** El `Costo Total` (`P*Q`) equivale a la sumatoria de los costos de mano de obra de las posiciones asociadas; `P` es el preciario unitario de la Obra Madre y `Q` se calcula como `ROUND(Costo Total / P, 2)`, retornando `0.00` si `P` es cero o nulo.
* **`RN-PAN-010` [Segregación Presupuestaria OPEX]:** La bandeja filtra exclusivamente subproyectos con presupuesto **OPEX**, exponiendo las 4 columnas contables operativas obligatorias: `Ceco`, `Cuenta`, `Área funcional` y `Linea opex` (preservando filas históricas aunque `Linea opex` no tenga valor).
* **`RN-PAN-021` [Acciones Contextuales]:** Todas las filas habilitan `Ver Detalle` (`HU-PAN-017`); exclusivamente las filas de tipo `CERTIFICACION OC` habilitan `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`, condicionado a existencia de acta según `RN-PAN-012`).
* **`RN-GLO-001` [Estados Observables]:** Los estados administrativos (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`) se exponen únicamente como dato histórico auditable.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** El acceso exige token JWT válido y permisos vigentes; ante sesión expirada o falta de autorización responde `MSG-ERR-001`.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-023`: *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_FINANZAS_OPEX`, `ROLE_GESTOR_ADMIN_PANGEA`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:solicitudes-oc-opex:read`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=OPEX&itemplanMadre=...&search=...&page=0&size=20&sort=...` — Retorna listado paginado de las 28 columnas OPEX aplicando `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, sanitización de `itemplanMadre` (eliminación de guiones bajos residuales) y corrección de formato real de minutos en `fechaCreacion` (ISO-8601 UTC). Retorna `MSG-PAN-023` cuando no hay coincidencias.
  * `GET /api/v1/pangeaco/solicitudes-oc-madre/export?tipoPresupuesto=OPEX&format=xlsx|csv|pdf&itemplanMadre=...&search=...&columns=...` — Descarga en streaming (`StreamingResponseBody`) de la sábana contable OPEX respetando filtros y columnas visibles.
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.solicitud_orden_compra`, `pangeaco.solicitud_orden_compra_posicion`, `pangeaco.itemplan_madre`, `pangeaco.subproyecto`, `pangeaco.proyecto`, `pangeaco.empresa_colaboradora`, `pangeaco.linea_opex` (`LEFT JOIN`), `pangeaco.estado_firma`.
* **Almacenamiento Cloud y Eventos:**
  * Amazon S3: Delegado exclusivamente al flujo reutilizado `HU-PAN-006` al pulsar `Descargar acta` en filas `CERTIFICACION OC`.
  * Eventos Kafka: Sin emisión de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-015 @smoke @happy_path
Scenario: Carga inicial de la bandeja OPEX con las 28 columnas contables y cálculo P*Q
  Given el usuario con rol "ROLE_FINANZAS_OPEX" está autenticado con scope "pangeaco:solicitudes-oc-opex:read"
  When accede al módulo "Orden de Compra > Solicitud OC Item Madre"
  Then el sistema invoca "GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=OPEX" retornando HTTP 200 OK
  And despliega únicamente solicitudes de subproyectos OPEX con las 28 columnas oficiales incluyendo "Ceco", "Cuenta", "Área funcional", "Linea opex", "P", "Q" y "P*Q" (RN-PAN-010)
  And verifica que "Q" equivale a "ROUND(Costo Total / P, 2)" y "0.00" cuando "P" sea cero o nulo (RN-PAN-009)
  And confirma la ausencia total de controles de validación manual, edición de Costo SAP o carga de Excel (RN-PAN-005)

@HU-PAN-015 @happy_path @filter @governance
Scenario: Filtrado por Obra Madre OPEX y exclusión de certificaciones sin firma completa
  Given la Obra Madre OPEX "M-EXT-24-06-001" tiene solicitudes de "CREACION OC", "EDICION OC", una "CERTIFICACION OC" con firma completada y otra "CERTIFICACION OC" con firma pendiente
  When el usuario abre el modal "FILTRAR", ingresa "M-EXT-24-06-001_" y pulsa "Aceptar"
  Then el sistema sanitiza el guion bajo residual y consulta "M-EXT-24-06-001"
  And despliega únicamente las solicitudes elegibles excluyendo la "CERTIFICACION OC" sin firma completada (RN-PAN-008)
  And habilita "Ver itemplans hijos" y "Descargar acta" exclusivamente en la fila "CERTIFICACION OC" (RN-PAN-021)

@HU-PAN-015 @negative @empty
Scenario: Filtrado por código de Obra Madre CAPEX o inexistente en la bandeja OPEX
  Given el usuario se encuentra en la bandeja "Solicitud OC Item Madre" (OPEX)
  When filtra por el código de Obra Madre CAPEX "M-EXT-24-10-002"
  Then el sistema retorna HTTP 200 OK con lista vacía y despliega el mensaje oficial "MSG-PAN-023"

@HU-PAN-015 @negative @security
Scenario: Rechazo de acceso por sesión expirada o falta de permisos
  Given un usuario sin token válido o sin el scope "pangeaco:solicitudes-oc-opex:read"
  When intenta consultar la bandeja OPEX o su servicio de exportación
  Then el sistema deniega el acceso retornando HTTP 401/403 y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta paginada `GET /api/v1/pangeaco/solicitudes-oc-madre?tipoPresupuesto=OPEX` $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora PostgreSQL Read Replica y 10 s en API Gateway (`MSG-PAN-005`); exportación streaming sin desbordamiento de memoria.
* **Precisión Financiera e Integridad Temporal:** Cálculos `Costo Total`, `P`, `Q` y `P*Q` ejecutados en `BigDecimal` (escala 2, `HALF_UP`) con protección contra división por cero (`NULLIF`); `fechaCreacion` serializada en ISO-8601 UTC corrigiendo el defecto legacy de formato de minutos.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (JUnit 5 + Testcontainers PostgreSQL) y frontend (Angular) $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-015-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, `RN-PAN-021`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-023`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT; flujo `FLUJO-PAN-004` verificado.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed sin vulnerabilidades críticas/altas, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-015-funcional.md](HU-PAN-015-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-015-funcional.html](HU-PAN-015-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-015-tecnica.md](HU-PAN-015-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-015-tecnica.html](HU-PAN-015-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencia Visual Local:** [administrativo_orden_compra_solicitud_opex_pangeaco.png](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)
