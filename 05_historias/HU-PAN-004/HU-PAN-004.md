---
id: HU-PAN-004
title: Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-007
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

# HU-PAN-004 -- Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría de Gobernanza)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea (Administrador / Supervisor), Jefatura de Obra / Gerencia, Gestor de Empresa Colaboradora (EECC) o Auditor de Procesos / Auditoría Externa.
* **Quiero:** Desplegar desde la bandeja principal de Obras Madre (`HU-PAN-001`) una ventana modal interactiva e inmutable titulada **"LOG APROBACIÓN DE ACTA"** que exhiba la relación cronológica de todas las instancias del circuito de aprobación y firmas digitales del acta de la Obra Madre seleccionada (identificando código de obra madre, código de solicitud de certificación, nombre completo del firmante, estado de firma en la cadena jerárquica y fecha y hora exacta de registro), con búsqueda rápida en tiempo real, selector de visibilidad de columnas, ordenamiento tabular, exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y paginación interna.
* **Para:** Garantizar la transparencia, trazabilidad forense y gobernanza del proceso de certificación económica de obras en AWS, verificando que cada acta cumpla estrictamente con la cadena secuencial de firmas multinivel (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`) antes de comprometer liquidaciones contractuales, bajo una arquitectura 100% de solo lectura que impide adulteraciones.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-002` [Certificación / Integridad]:** La formalización y suscripción de actas de certificación económica se centraliza exclusivamente a nivel de la Obra Madre (`M-EXT-YY-MM-XXX`). La bitácora vincula cada evento de firma con su código de solicitud de certificación macro (`OP-YYYY-MM-XXXXX`).
* **`RN-PAN-003` [Gobernanza / Auditoría]:** Las actas de Obra Madre exigen y exhiben en su bitácora la cadena secuencial de aprobaciones multinivel (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`) con las estampas temporales y los nombres completos de los firmantes responsables.
* **`RN-PAN-005` [Bloqueante / Invariante Read-Only]:** La apertura del modal, el filtrado local/paginado y la exportación de registros son operaciones 100% de solo lectura e idempotentes. Queda prohibida la emisión de nuevas firmas, edición, anulación o carga de actas escaneadas desde esta vista.
* **`RN-GLO-002` [Bloqueante / Seguridad RBAC]:** Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida en el servidor que la Obra Madre pertenezca a su contrata antes de exponer la bitácora de firmas; caso contrario bloquea el acceso con `MSG-ERR-001`. Los perfiles de gestión, jefatura, gerencia y auditoría cuentan con visibilidad nacional.
* **`RN-GLO-005` [Gobernanza / Secuencia Jerárquica]:** La cronología exhibida debe permitir auditar el cumplimiento estricto del circuito jerárquico de firmas digitales sin salto no autorizado de niveles previos para las actas que culminaron su ciclo.
* **`RN-GLO-007` [Trazabilidad / Matriz de Estados]:** Los eventos del ciclo de vida de firma exponen la matriz oficial de estados (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`) con estampas temporales coherentes por nivel atendido.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-027`: *"La Obra Madre seleccionada no registra solicitudes de certificación ni eventos en el circuito de aprobación de actas."*
  * `MSG-PAN-003`: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar la trazabilidad de actas de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_JEFE_OBRA_TOP`, `ROLE_GERENTE_TOP`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:obras-madre:read`.
  * Validación obligatoria de propiedad multitenant (`RN-GLO-002`) sobre `pangeaco.itemplan_madre.id_empresa_colab`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta` — Consulta paginada con búsqueda (`search`) y ordenamiento dinámico (`sort`) sobre la bitácora de firmas (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta/export` — Exportación en streaming (`format=xlsx|csv|pdf`) respetando filtro `search`, ordenamiento y columnas visibles seleccionadas (`200 OK` binario, `400`, `403`, `404`, `504`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.solicitud_orden_compra`, `pangeaco.firma_digital_madre`, `pangeaco.estado_firma`.
* **Eventos Asíncronos:**
  * Operación 100% de consulta sin emisión de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-004 @smoke @happy_path
Scenario: Visualización completa del circuito multinivel de firmas de un Acta de Obra Madre
  Given el usuario autenticado visualiza la bandeja principal de Obras Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" registra el circuito de firmas completo para la solicitud "OP-2024-12-00005"
  When presiona el botón "Ver log Aprobación de acta" en la fila de "M-EXT-24-12-001"
  Then se despliega el modal "LOG APROBACIÓN DE ACTA" con el subtítulo "ItemPlan: M-EXT-24-12-001"
  And exhibe las 5 columnas de solo lectura: "ITEMPLAN", "CÓDIGO", "NOMBRE", "ESTADO" y "FECHA"
  And lista las instancias de firma ("PENDIENTE EECC", "ATENDIDO EECC", "ATENDIDO JEFE OBRA", "ATENDIDO GERENTE") con sus firmantes y fechas exactas
  And muestra el contador de registros y los controles de paginación y cierre

@HU-PAN-004 @happy_path @toolbar
Scenario: Búsqueda rápida, visibilidad de columnas y exportación multiformato en el modal
  Given el modal "LOG APROBACIÓN DE ACTA" de la Obra Madre "M-EXT-24-12-001" está abierto con 4 registros
  When el usuario escribe "HAROLD LOPEZ" en el campo "Buscar registros..."
  Then la tabla filtra dinámicamente mostrando únicamente el evento correspondiente a "HAROLD LOPEZ"
  And al ocultar una columna mediante "Visibilidad de Columna" y presionar "Excel", "CSV" o "PDF" el archivo descargado respeta los registros filtrados y columnas visibles

@HU-PAN-004 @negative @empty
Scenario: Obra Madre sin solicitudes de certificación ni eventos de aprobación despliega MSG-PAN-027
  Given la Obra Madre "M-EXT-24-01-000" existe pero aún no inicia trámite de certificación ni registra firmas
  When el usuario presiona el botón "Ver log Aprobación de acta"
  Then el servicio retorna HTTP 200 OK con lista vacía y código "MSG-PAN-027"
  And el modal despliega el mensaje informativo oficial "MSG-PAN-027"

@HU-PAN-004 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre bitácora de actas de Obra Madre ajena
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And la Obra Madre "M-EXT-24-12-001" pertenece a "CONTRATA_B"
  When intenta consultar el log de aprobación de acta de "M-EXT-24-12-001"
  Then el sistema deniega la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Tiempo de respuesta de consulta $< 250\text{ ms}$ en $p95$; exportación multiformato en streaming $< 2\text{ s}$; timeout preventivo de API Gateway en 10 s (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Conexión BD con rol exclusivamente `SELECT` sobre Aurora Read Replica, validación RBAC/EECC obligatoria en servidor, supresión total de controles de firma, carga documental o anulación en interfaz.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-004-input.md` auditado, reglas `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-GLO-002`, `RN-GLO-005`, `RN-GLO-007` y mensajería oficial (`MSG-PAN-027`, `MSG-PAN-003`, `MSG-PAN-005`, `MSG-ERR-001`) alineados con el SSOT.
* **DoD Checklist:** Escenarios BDD automatizados en verde, escaneo SonarQube sin vulnerabilidades críticas (Quality Gate Passed), cumplimiento CoE verificado y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-004-funcional.md](HU-PAN-004-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-004-funcional.html](HU-PAN-004-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-004-tecnica.md](HU-PAN-004-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-004-tecnica.html](HU-PAN-004-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)
