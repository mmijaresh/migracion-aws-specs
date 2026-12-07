---
id: HU-PAN-013
title: Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-007
  - RN-PAN-019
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

# HU-PAN-013 -- Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre

> **Épica Madre:** `HL-PAN-003` Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura + Descarga Segura Cloud Storage)  
> **Flujo de Proceso Oficial:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Validador Técnico / Gestor Pangea, Empresa Colaboradora (EECC) o Auditor Técnico / Jefatura de Obra.
* **Quiero:** Disponer de una bandeja especializada de consulta histórica y auditoría operativa en solo lectura (**"VALIDACIÓN"**) que liste de forma paginada las obras hijas en etapa de pre-liquidación técnica (`Pre-Liquidado`), exponiendo su trazabilidad hacia la Obra Madre (`Item plan Madre` e `IPM Nombre`), `Nombre Plan`, `Subproyecto`, `EECC`, `Estado Obra`, el nivel de validación técnica alcanzado (`Estado Nivel`: `PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2` o `RECHAZADO`), el costo total consolidado (`Total` en Soles sumando las órdenes de pedido vigentes `MAT + MO` y excluyendo órdenes canceladas o anuladas), un indicador interactivo de alerta de quiebre histórico con despliegue del motivo, usuario y fecha del rechazo, descargas directas de evidencias de pruebas de estación y actas oficiales desde almacenamiento cloud, accesos directos a los modales transversales de Bitácora de Situaciones (`HU-PAN-012`), Evidencia de Campo (`HU-PAN-010`), Detalle General de Partidas y Observación (`HU-PAN-014`), además de buscador rápido y exportación a Excel, CSV y PDF; excluyendo terminantemente toda acción operativa de mutación legacy (validación de nivel, rechazo con retorno a obra, carga de actas/archivos, edición de observaciones o cotizaciones).
* **Para:** Centralizar la supervisión y auditoría técnica de las obras en pre-liquidación en una consola transparente, ágil e inmutable, garantizando la consistencia de los costos reportados y la trazabilidad de quiebres sin generar escrituras ni alteraciones accidentales en el repositorio histórico.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo Itemplan Hijo listado en la bandeja de validación expone explícitamente el código (`Item plan Madre`) y denominación (`IPM Nombre`) de su Obra Madre rectora, o un guion (`-`) cuando no registre vínculo.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La consulta de la bandeja, inspección de alertas de quiebre, apertura de modales y descarga de pruebas o actas son 100% de solo lectura e idempotentes. Se suprimen terminantemente las acciones mutativas legacy: validar nivel, rechazar con retroceso a `En Obra`, cargar actas, editar observaciones, subir evidencias comprimidas, validar archivos individualmente o editar cotizaciones.
* **`RN-PAN-006` [Cálculo Financiero / Consistencia]:** El importe exhibido en la columna `Total` equivale a la sumatoria de los montos finales de las Órdenes de Pedido vigentes de Materiales (`MAT`) y Mano de Obra (`MO`) asociadas al Itemplan, excluyendo estrictamente las órdenes en estado cancelado o anulado.
* **`RN-PAN-007` [Auditoría / Clasificación]:** Cada obra exhibe su nivel técnico (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2` o `RECHAZADO`). Si registra quiebre histórico activo, se presenta el indicador interactivo de alerta detallando el motivo del rechazo, usuario responsable y fecha de ocurrencia.
* **`RN-PAN-019` [Consulta Bandeja de Validación]:** Expone únicamente obras hijas en estado `Pre-Liquidado` en modalidad de solo lectura con trazabilidad madre/hija, cálculo consolidado (`RN-PAN-006`), estados por niveles y quiebres (`RN-PAN-007`), descarga directa de pruebas de estación y actas oficiales desde almacenamiento cloud cuando existan, exportación de grilla y enlaces hacia los modales de auditoría (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`).
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios de Empresa Colaboradora (`EECC`) solo visualizan y descargan sustentos de las obras pre-liquidadas asignadas a su contrata. Los perfiles centrales de validación y auditoría disponen de visibilidad nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-019`: *"No se registran obras en proceso de validación técnica en el repositorio histórico."*
  * `MSG-PAN-020`: *"El archivo de prueba técnica o acta de obra solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  * `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_VALIDADOR_PANGEA`, `ROLE_GESTOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scopes requeridos: `pangeaco:validaciones:read` y `pangeaco:evidencias:read`.
  * Segregación multitenant obligatoria por `idEmpresaColab` del JWT (`RN-GLO-002`) aplicada a nivel de consulta SQL, exportación y descarga de archivos S3; acceso a Amazon S3 exclusivo vía **IRSA** (`s3:GetObject`, `s3:HeadObject`).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/validaciones-obra` — Listado paginado server-side de obras en estado `Pre-Liquidado` (`itemplan`, `idSubProyecto`, `idEstadoNivel`, `search`, `page`, `size`, `sort`). Retorna `MSG-PAN-019` si el conjunto es vacío.
  * `GET /api/v1/pangeaco/validaciones-obra/{itemplan}/documentos/{tipoDocumento}/descarga` — Verifica existencia en S3 vía `HeadObject` (`404 / MSG-PAN-020` si ausente) y genera `Pre-signed GET URL` (TTL 300 s, `Content-Disposition: attachment`) para `PRUEBAS_ESTACION` o `ACTA_OBRA`.
  * `GET /api/v1/pangeaco/validaciones-obra/exportar` — Exportación en streaming (`format=XLSX|CSV|PDF`) respetando filtros activos, `RN-PAN-006` y `RN-GLO-002`.
  * Reutilización desde columna `Acción`: `HU-PAN-010` (`/evidencias`), `HU-PAN-012` (`/bitacora-situaciones`) y `HU-PAN-014` (`/detalle-partidas`, `/observacion`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.itemplan`, `pangeaco.itemplan_madre`, `pangeaco.proyecto`, `pangeaco.subproyecto`, `pangeaco.empresa_colab`, `pangeaco.estado_plan`, `pangeaco.itemplan_validacion`, `pangeaco.estado_nivel_validacion`, `pangeaco.itemplan_quiebre`, `pangeaco.orden_pedido`, `pangeaco.estado_po`.
* **Almacenamiento Cloud y Eventos:**
  * Bucket privado Amazon S3 `telecom-pangeaco-evidencias-<env>-us-east-1` con Block Public Access y SSE-S3. Sin emisión de eventos Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-013 @smoke @happy_path
Scenario: Consulta paginada de la Bandeja de Validación con cálculo consolidado de POs vigentes
  Given el usuario con rol "ROLE_VALIDADOR_PANGEA" está autenticado y accede a "Gestión de Obra > Bandeja Validación de Obras"
  And la obra "22-2130726983" se encuentra en estado "Pre-Liquidado" con nivel "VALIDADO NIVEL 1", dos POs vigentes y una PO cancelada
  When el sistema carga la grilla de validación
  Then muestra la fila con "Itemplan", "Item plan Madre", "Nombre Plan", "IPM Nombre", "Subproyecto", "EECC", "Estado Obra", "Estado Nivel" y "Total"
  And el monto "Total" suma únicamente las POs vigentes (MAT + MO) excluyendo la PO cancelada (RN-PAN-006)
  And no existen botones de validar nivel, rechazar obra, cargar acta ni editar observaciones (RN-PAN-005)

@HU-PAN-013 @happy_path @quiebre
Scenario: Despliegue de alerta de quiebre histórico con motivo, usuario y fecha
  Given la obra "22-2132851309" en la bandeja registra un quiebre histórico activo
  When el usuario inspecciona el indicador de alerta de quiebre en la columna "Acción"
  Then visualiza el motivo detallado del rechazo histórico, el usuario responsable y la fecha del incidente (RN-PAN-007)

@HU-PAN-013 @happy_path @descarga
Scenario: Descarga directa de Evidencia de Pruebas o Acta de Obra desde almacenamiento cloud
  Given la obra "22-2130726983" cuenta con archivo PDF de pruebas de estación disponible en almacenamiento cloud
  When el usuario pulsa "Descargar Evidencia de Pruebas"
  Then el sistema emite el canal seguro de descarga directa del archivo sin alterar el estado de la obra

@HU-PAN-013 @negative @storage
Scenario: Archivo de prueba técnica o acta no disponible en almacenamiento cloud retorna MSG-PAN-020
  Given la obra "22-2130726983" registra referencia de acta pero el archivo no existe en almacenamiento cloud
  When el usuario pulsa "Descargar Acta de Obra"
  Then el sistema retorna HTTP 404 Not Found y muestra el mensaje oficial "MSG-PAN-020"

@HU-PAN-013 @negative @empty
Scenario: Estado vacío informativo cuando no existen obras en validación técnica
  Given el usuario ingresa un criterio en el buscador rápido que no coincide con ninguna obra pre-liquidada
  When la grilla actualiza los resultados
  Then el sistema muestra el estado vacío oficial "MSG-PAN-019"

@HU-PAN-013 @negative @security
Scenario: Segregación multitenant impide a una EECC visualizar o descargar sustentos de otra contrata
  Given el usuario autenticado posee rol "ROLE_EECC" perteneciente a "HF TELECOM"
  When consulta la Bandeja de Validación o intenta descargar el acta de una obra perteneciente a "COMFICA"
  Then la bandeja lista únicamente obras de "HF TELECOM" y el intento directo de descarga retorna HTTP 403 Forbidden con "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta paginada server-side de bandeja $< 300\text{ ms}$ en $p95$; generación de Pre-signed GET URL S3 $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora, 5 s en SDK S3 y 10 s en API Gateway (`MSG-PAN-005`).
* **Seguridad Cloud e Inmutabilidad:** Pre-signed URLs efímeras (TTL 300 s) con `HeadObject` previo y `Content-Disposition: attachment` sanitizado; acceso S3 vía IRSA solo lectura; rol Aurora exclusivo `SELECT`; cero controles mutativos legacy.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (Testcontainers PostgreSQL + LocalStack S3) y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-013-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-006`, `RN-PAN-007`, `RN-PAN-019`, `RN-GLO-002` y mensajes `MSG-PAN-019`, `MSG-PAN-020`, `MSG-PAN-004`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-013-funcional.md](HU-PAN-013-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-013-funcional.html](HU-PAN-013-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-013-tecnica.md](HU-PAN-013-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-013-tecnica.html](HU-PAN-013-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencia Visual Local:** [listado_bandeja_validacion_gestion_obra_pangeaco.png](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
