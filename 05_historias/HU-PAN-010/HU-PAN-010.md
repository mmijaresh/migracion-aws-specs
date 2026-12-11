---
id: HU-PAN-010
title: Consulta y Descarga de Evidencias de Campo del Itemplan Hijo
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-016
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

# HU-PAN-010 -- Consulta y Descarga de Evidencias de Campo del Itemplan Hijo

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura + Descarga Segura Cloud Storage)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Supervisor Técnico, Gestor de Empresa Colaboradora (EECC) o Auditor Técnico / Control de Calidad.
* **Quiero:** Disponer de una interfaz modal interactiva (**"Evidencia"**) invocada desde la columna de acciones de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`) mediante la acción **"Evidencia"** (habilitada para obras hijas no canceladas), que despliegue la tabla de evidencias documentales y fotográficas asociadas a la obra exponiendo correlativo (`#`), acción de descarga directa desde almacenamiento cloud para archivos en su formato original (`.pdf`, `.zip`, `.rar` e imágenes), `Fecha de registro`, `Fecha de actualizacion` (o `-` si no existe modificación), `Usuario` que cargó el archivo en mayúsculas, `U. Validado` y `F. Validado` (o `-` si permanece pendiente), presentando un estado vacío informativo (`MSG-PAN-014`) cuando no existan registros y garantizando un entorno 100% de solo lectura e idempotente sin controles de carga, validación, edición ni eliminación.
* **Para:** Proporcionar acceso ágil, seguro e inmutable a los sustentos documentales y fotográficos de las obras ejecutadas en campo, agilizando la fiscalización y auditoría técnica de liquidación sin riesgo de alterar registros ni archivos originales en la nube.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo Itemplan Hijo reporta su avance físico y evidencias de campo hacia su Obra Madre rectora, preservando la trazabilidad documental inequívoca bajo su código de 13 caracteres (`YY-XXXXXXXXXX`).
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura del modal de evidencias y la descarga directa de cada archivo son operaciones 100% de solo lectura e idempotentes. Se suprimen terminantemente zonas de arrastre/carga de archivos, botones de validación técnica, edición, renombramiento y eliminación lógica o física.
* **`RN-PAN-016` [Auditoría Documental y Disponibilidad Cloud]:** La acción **"Evidencia"** está habilitada para obras hijas en estados activos (no canceladas). El modal expone la tabla de 7 columnas (`#`, `Descarga`, `Fecha de registro`, `Fecha de actualizacion`, `Usuario`, `U. Validado`, `F. Validado`), normalizando con guion (`-`) los metadatos opcionales no informados y desplegando el estado vacío oficial `MSG-PAN-014` cuando no existan archivos vinculados.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios de una Empresa Colaboradora (`EECC`) solo pueden consultar y descargar evidencias pertenecientes a obras asignadas a su contrata. Los perfiles centrales y de auditoría poseen visibilidad y descarga a nivel nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-007`: *"Iniciando descarga segura del documento..."*
  * `MSG-PAN-014`: *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."*
  * `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar o descargar las evidencias de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:evidencias:read`.
  * Validación obligatoria multitenant (`RN-GLO-002`) sobre `itemplan.id_empresa_colab` antes de listar metadatos y antes de firmar cada URL de descarga en Amazon S3.
  * Acceso a Amazon S3 exclusivo vía IAM Role for Service Accounts (**IRSA**) con permisos mínimos `s3:GetObject` y `s3:HeadObject` (sin `PutObject` ni `DeleteObject`).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias` — Retorna la relación cronológica de evidencias con correlativo y metadatos de carga/validación (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `409 Conflict`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga` — Verifica existencia física vía `HeadObject` en Amazon S3 (`404 / MSG-PAN-004` si ausente) y genera una `Pre-signed GET URL` con TTL de **300 segundos** y `Content-Disposition: attachment` (`200 OK`, `400`, `401/403`, `404`, `504`, `500`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan`, `pangeaco.estado_plan`, `pangeaco.evidencia_itemplan`.
* **Almacenamiento Cloud y Eventos:**
  * Bucket privado Amazon S3 `telecom-pangeaco-evidencias-<env>-us-east-1` con Block Public Access y cifrado SSE-S3. Sin publicación de eventos Kafka (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-010 @smoke @happy_path
Scenario: Consulta de evidencias de campo y descarga segura directa desde AWS S3
  Given el usuario autenticado visualiza la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo activo "25-5592500052" cuenta con 1 evidencia cargada por "IVONNE NOELINA" pendiente de validación técnica
  When pulsa la acción "Evidencia" en la fila del Itemplan "25-5592500052"
  Then se despliega el modal "Evidencia" con el subtítulo "25-5592500052" en modo estrictamente solo lectura
  And muestra las 7 columnas: "#", "Descarga", "Fecha de registro", "Fecha de actualizacion", "Usuario", "U. Validado" y "F. Validado"
  And presenta guiones "-" en "U. Validado" y "F. Validado" al permanecer pendiente de validación
  When el usuario pulsa "Descargar Evidencia" en el registro #1
  Then el sistema muestra la notificación "MSG-PAN-007" e inicia la descarga directa conservando el formato original del archivo

@HU-PAN-010 @negative @empty
Scenario: Obra hija sin evidencias registradas despliega estado vacío MSG-PAN-014
  Given el Itemplan Hijo activo "25-5592500099" no posee archivos en el repositorio de evidencias
  When el usuario pulsa la acción "Evidencia"
  Then el modal despliega el estado vacío informativo con el mensaje oficial "MSG-PAN-014" sin controles de carga de archivos

@HU-PAN-010 @negative @storage
Scenario: Archivo de evidencia no disponible en almacenamiento cloud retorna MSG-PAN-004
  Given la evidencia #1 del Itemplan "25-5592500052" registra metadatos pero el objeto fue eliminado o no existe en Amazon S3
  When el usuario pulsa "Descargar Evidencia"
  Then el backend retorna HTTP 404 Not Found con código "MSG-PAN-004"
  And la interfaz muestra la advertencia oficial "MSG-PAN-004" sin cerrar el modal ni exponer errores XML de S3

@HU-PAN-010 @negative @security
Scenario: Denegación de consulta y descarga de evidencias para usuario EECC de otra contrata
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And el Itemplan Hijo "25-5592500052" pertenece a "CONTRATA_B"
  When intenta listar o descargar evidencias de "25-5592500052"
  Then el sistema bloquea la operación con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia de listado $< 200\text{ ms}$ en $p95$ y generación de URL prefirmada S3 $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora, 5 s en SDK S3 y 10 s en API Gateway (`MSG-PAN-005`).
* **Seguridad Cloud e Inmutabilidad:** Pre-signed URLs efímeras (TTL 300 s), sanitización contra header injection en `Content-Disposition`, acceso S3 exclusivo vía IRSA de solo lectura, rol Aurora exclusivo `SELECT` y cero controles de subida/validación en UI.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (incluyendo LocalStack S3) y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-010-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-016`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-004`, `MSG-PAN-014`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, SonarQube Quality Gate Passed, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-010-funcional.md](HU-PAN-010-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-010-funcional.html](HU-PAN-010-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-010-tecnica.md](HU-PAN-010-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-010-tecnica.html](HU-PAN-010-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [modal_evidencias_itemplan_gestion_obra_pangeaco.png](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png) y [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
