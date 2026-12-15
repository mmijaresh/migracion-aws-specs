---
id: HU-PAN-003
title: Trazabilidad Histórica de Transición de Estados de Obra Madre
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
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

# HU-PAN-003 -- Trazabilidad Histórica de Transición de Estados de Obra Madre

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Forense)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea (Supervisor Técnico / Administrador), Gestor de Empresa Colaboradora (EECC) o Auditor de Procesos / Auditoría Externa.
* **Quiero:** Desplegar desde la bandeja principal de Obras Madre (`HU-PAN-001`) una vista modal interactiva e inmutable titulada **"LOG DE ESTADOS"** que exhiba la relación cronológica ascendente de todas las transiciones de estado experimentadas por la Obra Madre seleccionada (desde `REGISTRADO` hasta el estado más reciente), identificando estado alcanzado, fecha y hora exacta, nombre completo del usuario responsable, motivo estandarizado (con guion `-` cuando no aplique causal formal) y comentarios registrados, con paginación ligera de **10 registros por página** y cierre rápido hacia la bandeja de origen.
* **Para:** Garantizar la trazabilidad forense, gobernanza y transparencia del ciclo de vida de despliegue de telecomunicaciones en AWS, proporcionando evidencia inalterable del autor y momento exacto de cada cambio operativo bajo una arquitectura 100% de solo lectura.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** El log de estados audita exclusivamente el ciclo de vida macro de la entidad Obra Madre (`M-EXT-YY-MM-XXX`). La cabecera expone inequívocamente el código de la Obra Madre y no mezcla eventos de obras hijas ni de otros dominios.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura del modal, el recorrido cronológico paginado y el cierre son operaciones 100% de solo lectura e idempotentes. Queda prohibida cualquier edición, eliminación de registros históricos, cambio manual de estado o adición de comentarios extemporáneos.
* **`RN-GLO-001` [Secuencia / Auditoría del Ciclo de Vida]:** Las transiciones se presentan ordenadas cronológicamente de forma **ascendente** (`REGISTRADO` $\rightarrow$ `LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `EN CERTIFICACIÓN` $\rightarrow$ `CERTIFICADO` o `CANCELADO`), permitiendo verificar la conformidad o detectar saltos en la secuencia operativa.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Si el usuario pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que la Obra Madre pertenezca a su contrata antes de exponer su bitácora. Los perfiles corporativos (Gestor Pangea, Administrador y Auditoría) acceden a cualquier Obra Madre a nivel nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-026`: *"La Obra Madre seleccionada no registra transiciones de estado en la bitácora histórica."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:obras-madre:read`.
  * Validación obligatoria de tenant (`RN-GLO-002`) sobre `itemplan_madre.id_empresa_colab`.
* **Endpoint API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-estados` — Consulta paginada ligera (`page=0`, `size=10` por defecto) ordenada por `fecha_registro ASC, id_log ASC` con normalización de `motivo` vacío/nulo hacia `"-"` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.planobra_log`, `pangeaco.estado_plan`, `pangeaco.motivo_cambio_estado`, `pangeaco.usuario`.
* **Eventos Asíncronos:**
  * Operación 100% de consulta sin emisión de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-003 @smoke @happy_path
Scenario: Visualización cronológica ascendente del Log de Estados de una Obra Madre
  Given el usuario autenticado visualiza la bandeja principal de Obras Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-10-002" registra 5 transiciones históricas desde "REGISTRADO" hasta "CERTIFICADO"
  When presiona el botón "Ver log item madre" en la fila de "M-EXT-24-10-002"
  Then se despliega el modal "LOG DE ESTADOS" mostrando el subtítulo "ItemPlan: M-EXT-24-10-002"
  And lista las transiciones en orden cronológico ascendente desde "REGISTRADO" hasta "CERTIFICADO"
  And exhibe las 5 columnas: "ESTADO", "FECHA", "USUARIO", "MOTIVO" y "COMENTARIO"
  And normaliza con un guion "-" las celdas de "MOTIVO" sin causal formal registrada

@HU-PAN-003 @happy_path @pagination
Scenario: Paginación interna de 10 registros en bitácoras históricas extensas
  Given la Obra Madre "M-EXT-24-08-015" posee 14 eventos históricos en su log de estados
  When el usuario abre el modal "LOG DE ESTADOS"
  Then la página 1 exhibe los primeros 10 registros ordenados cronológicamente de forma ascendente
  And al avanzar a la página 2 exhibe los 4 registros restantes preservando la secuencia temporal

@HU-PAN-003 @negative @empty
Scenario: Obra Madre sin eventos en la bitácora histórica despliega MSG-PAN-026
  Given la Obra Madre "M-EXT-24-01-000" existe pero no registra filas en la bitácora de estados
  When el usuario abre el modal "LOG DE ESTADOS"
  Then el servicio retorna HTTP 200 OK con lista vacía y código "MSG-PAN-026"
  And el modal despliega el mensaje oficial "MSG-PAN-026"

@HU-PAN-003 @negative @security
Scenario: Bloqueo de acceso multitenant para usuario EECC sobre Obra Madre ajena
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And la Obra Madre "M-EXT-24-10-002" pertenece a "CONTRATA_B"
  When intenta consultar el log de estados de "M-EXT-24-10-002"
  Then el sistema deniega la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia de consulta $< 200\text{ ms}$ en $p95$, timeout preventivo 10 s (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Usuario BD con privilegio exclusivo `SELECT`, verificación estricta RBAC/EECC en backend, cero controles de escritura o edición en UI.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-003-input.md` auditado, ordenamiento ascendente, estandarización de guion `-` en motivo, paginación 10/pág. y código oficial `MSG-PAN-026` confirmados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, alineación CoE verificada y despliegue en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-003-funcional.md](HU-PAN-003-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-003-funcional.html](HU-PAN-003-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-003-tecnica.md](HU-PAN-003-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-003-tecnica.html](HU-PAN-003-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/modal_log_estados_gestion_obra_madre_pangeaco.png](assets/modal_log_estados_gestion_obra_madre_pangeaco.png)
