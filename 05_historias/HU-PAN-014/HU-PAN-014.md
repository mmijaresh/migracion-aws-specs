---
id: HU-PAN-014
title: Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-013
  - HU-PAN-010
  - HU-PAN-012
applicable_business_rules:
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-020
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

# HU-PAN-014 -- Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación

> **Épica Madre:** `HL-PAN-003` Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Validador Técnico / Gestor Pangea, Empresa Colaboradora (EECC) o Auditor Técnico / Jefatura de Obra.
* **Quiero:** Disponer de dos modales especializados de auditoría técnica accesibles directamente desde las filas de la Bandeja de Validación de Obras (`HU-PAN-013`):
  1. **Modal "Detalle General" de Partidas:** Que despliegue de forma estructurada y paginada todas las partidas de Mano de Obra (`MO`) asociadas a las órdenes de pedido vigentes de la obra (excluyendo órdenes canceladas o anuladas), detallando `Nro`, `Itemplan`, `Código PO`, `Código Partida`, `Partida`, `Baremo`, `Precio`, `Cantidad`, `Cantidad Ejec. Efectiva`, `Cantidad Ejec. No Efectiva` y `Total` en Soles (`Baremo * Precio * Cantidad`), con buscador interno, paginador y estado vacío oficial (`MSG-PAN-021`).
  2. **Modal "OBSERVACIÓN" de Validación:** Que exponga en un área de texto estrictamente de solo lectura el comentario técnico registrado en bandeja sobre la obra identificada en la cabecera, o el estado vacío informativo oficial (`MSG-PAN-022`) cuando no registre observaciones históricas.
  Todo ello bajo estricta idempotencia y excluyendo terminantemente cualquier control legacy de edición de cotizaciones, modificación de partidas/cantidades, validación individual o guardado/edición de observaciones.
* **Para:** Permitir la auditoría física y económica precisa de las cubicaciones efectivas frente a las planificadas y la lectura inalterable de las observaciones de validación, eliminando el riesgo de modificaciones no autorizadas o escrituras secundarias sobre el repositorio histórico.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-004` [Cálculo y Valorización MO]:** En el desglose de partidas de Mano de Obra (`MO`), el sistema calcula y exhibe el importe `Total` en Soles como `Baremo * Precio * Cantidad Final`, redondeado a dos decimales.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura y navegación dentro de ambos modales ("Detalle General" y "OBSERVACIÓN") son 100% de solo lectura e idempotentes. Quedan excluidos terminantemente el botón `"Aceptar"` en observación, campos de texto editables, botón `"Editar Cotización"`, actualización de kits/partidas, edición de cantidades y validaciones individuales.
* **`RN-PAN-006` [Exclusión de POs Canceladas]:** El modal de Detalle General incluye exclusivamente las partidas pertenecientes a Órdenes de Pedido de Mano de Obra (`MO`) vigentes del Itemplan, excluyendo estrictamente órdenes en estado cancelado o anulado.
* **`RN-PAN-020` [Detalle de Partidas Efectivas/No Efectivas y Observaciones]:** Consolida las partidas de `MO` priorizando la cantidad efectiva ajustada (o en su defecto la cantidad efectiva base registrada) junto a la cantidad no efectiva computable, y expone la observación técnica de bandeja en solo lectura; muestra `MSG-PAN-021` cuando no existan partidas y `MSG-PAN-022` cuando no existan observaciones.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios de Empresa Colaboradora (`EECC`) solo pueden consultar las partidas y observaciones de las obras asignadas a su contrata. Los perfiles centrales y de auditoría disponen de visibilidad nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-021`: *"La obra seleccionada no registra órdenes de pedido ni partidas de mano de obra en el repositorio histórico."*
  * `MSG-PAN-022`: *"La obra seleccionada no registra observaciones técnicas de validación en el repositorio histórico."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_VALIDADOR_PANGEA`, `ROLE_GESTOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:validaciones:read`.
  * Segregación multitenant obligatoria por `idEmpresaColab` del JWT (`RN-GLO-002`) y validación de formato de `itemplan` (`^\d{2}-\d{10}$`).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/validaciones-obra/{itemplan}/detalle-partidas` — Lista paginada y filtrable (`search`, `page`, `size`) de partidas de Mano de Obra (`tipo_area = 'MO'`) de POs vigentes (excluyendo `CANCELADO`/`ANULADO` según `RN-PAN-006`) con valorización `BigDecimal` (`RN-PAN-004`) y cantidades efectivas/no efectivas (`RN-PAN-020`). Retorna `MSG-PAN-021` si vacío.
  * `GET /api/v1/pangeaco/validaciones-obra/{itemplan}/observacion` — Retorna la observación técnica de validación en modo solo lectura (`itemplan`, `tieneObservacion`, `descripcionObservacion`, `fechaRegistro`, `usuarioRegistro`). Retorna `MSG-PAN-022` cuando no existe observación registrada.
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.itemplan`, `pangeaco.orden_pedido`, `pangeaco.estado_po`, `pangeaco.orden_pedido_detalle_mo`, `pangeaco.itemplan_validacion_observacion`.
* **Almacenamiento Cloud y Eventos:**
  * Sin interacción con Amazon S3 ni emisión de eventos Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-014 @smoke @happy_path
Scenario: Consulta de Detalle General de Partidas Efectivas y No Efectivas excluyendo POs canceladas
  Given el usuario está autenticado en la Bandeja de Validación (HU-PAN-013)
  And la obra "22-2130726983" posee partidas de Mano de Obra en POs vigentes y una PO anulada
  When pulsa el botón "Ver Detalle de Partidas" de la fila
  Then se despliega el modal "Detalle General" con las 11 columnas oficiales ("Nro", "Itemplan", "Código PO", "Código Partida", "Partida", "Baremo", "Precio", "Cantidad", "Cantidad Ejec. Efectiva", "Cantidad Ejec. No Efectiva" y "Total")
  And cada "Total" corresponde exactamente a "Baremo * Precio * Cantidad" redondeado a dos decimales (RN-PAN-004)
  And las partidas de la PO anulada quedan excluidas (RN-PAN-006)
  And no existen controles de edición de cotización ni modificación de cantidades (RN-PAN-005)

@HU-PAN-014 @happy_path @observacion
Scenario: Lectura inmutable de Observación de Validación en bandeja
  Given la obra "22-2130726983" registra una observación técnica histórica en bandeja
  When el usuario pulsa el botón "Ver Observación"
  Then se despliega el modal "OBSERVACIÓN 22-2130726983" mostrando el comentario íntegro en un área de solo lectura
  And no existen campos editables ni botón "Aceptar" de guardado (RN-PAN-005)

@HU-PAN-014 @negative @empty
Scenario: Estados vacíos oficiales MSG-PAN-021 y MSG-PAN-022
  Given la obra "22-3211100075" no registra partidas de mano de obra ni observaciones de validación
  When el usuario abre el modal "Detalle General"
  Then visualiza el estado vacío oficial "MSG-PAN-021"
  When abre el modal "OBSERVACIÓN"
  Then visualiza el estado vacío oficial "MSG-PAN-022"

@HU-PAN-014 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre partidas u observaciones de otra contrata
  Given el usuario posee rol "ROLE_EECC" asignado a "HF TELECOM"
  When intenta consultar detalle de partidas u observación de una obra perteneciente a "COMFICA"
  Then el sistema deniega la consulta retornando HTTP 403 Forbidden y el mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta de `/detalle-partidas` y `/observacion` $< 250\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora y 10 s en API Gateway (`MSG-PAN-005`).
* **Precisión Financiera e Inmutabilidad:** Cálculos monetarios y cantidades decimales procesados estrictamente con `BigDecimal` (escala 2, `HALF_UP`); rol Aurora exclusivo `SELECT`; cero formularios o botones mutativos legacy.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (Testcontainers PostgreSQL) y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-014-input.md` auditado; reglas `RN-PAN-004`, `RN-PAN-005`, `RN-PAN-006`, `RN-PAN-020`, `RN-GLO-002` y mensajes `MSG-PAN-021`, `MSG-PAN-022`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-014-funcional.md](HU-PAN-014-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-014-funcional.html](HU-PAN-014-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-014-tecnica.md](HU-PAN-014-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-014-tecnica.html](HU-PAN-014-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencia Visual Local:** [listado_bandeja_validacion_gestion_obra_pangeaco.png](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
