---
id: HU-PAN-002
title: Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: Amazon Aurora PostgreSQL 16 (Read Replica)
  event_broker: Amazon MSK (Apache Kafka)
  object_storage: Amazon S3 (Pre-signed URLs)
---

# HU-PAN-002 -- Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Histórica)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea (Supervisor Técnico / Administrador), Gestor de Empresa Colaboradora (EECC) o Auditor de Procesos / Auditoría Externa.
* **Quiero:** Desplegar desde la bandeja principal de Obras Madre (`HU-PAN-001`) una ventana modal interactiva de solo lectura con paginación interna de 10 registros por página que muestre el desglose jerárquico de todos los Itemplans Hijos vinculados (código, fecha de registro, estado, cantidad, precio unitario y monto), incluya el acumulador económico dinámico al pie (*"Sumatoria de terminados"* o *"Sumatoria de certificados"* cuando la totalidad de hijas estén certificadas) y permita abrir un visor secundario para auditar y descargar individualmente cada archivo de evidencia técnica y fotográfica de campo desde almacenamiento cloud.
* **Para:** Garantizar la transparencia, integridad y trazabilidad técnica del despliegue de telecomunicaciones en AWS, permitiendo corroborar el sustento físico y documental de cada intervención en campo bajo una arquitectura 100% de solo lectura, paginación optimizada y cero impacto sobre datos históricos.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo registro desplegado en el modal corresponde estrictamente a Itemplans Hijos vinculados a la Obra Madre seleccionada (`M-EXT-YY-MM-XXX`). La cabecera exhibe de forma inequívoca el código de la Obra Madre rectora y no se admiten obras huérfanas.
* **`RN-PAN-002` [Cálculo / Certificación Económica y Acumulador Dinámico]:** El acumulador al pie del modal consolida dinámicamente los montos sobre la totalidad de las obras hijas de la Obra Madre:
  1. Si existen obras hijas en estado `TERMINADO`, suma los montos de dichas obras con la leyenda *"Sumatoria de terminados"*.
  2. Si la **totalidad** de las obras hijas de la Obra Madre se encuentra en estado `CERTIFICADO`, suma los montos de todas las certificadas con la leyenda *"Sumatoria de certificados"*.
  3. Si existen estados mixtos sin completar la totalidad en `CERTIFICADO` ni registrar obras en estado `TERMINADO`, el acumulador expone `0.00`.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La consulta de obras hijas, la paginación interna (10 registros por página), el cálculo del acumulador y la consulta/descarga unitaria de evidencias son operaciones 100% de solo lectura e idempotentes. Se excluye toda carga, edición, validación técnica o descarga masiva ZIP.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Si el usuario pertenece a una Empresa Colaboradora (`EECC`), el sistema verifica obligatoriamente que la Obra Madre pertenezca a su contrata antes de exponer sus hijas y evidencias. Los roles de supervisión (Gestor Pangea, Administrador y Auditoría) acceden con visibilidad nacional completa.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-002`: *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."*
  * `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-014`: *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scopes requeridos: `pangeaco:obras-madre:read`, `pangeaco:evidencias:read`.
  * Verificación de propiedad tenant (`RN-GLO-002`): si el usuario es `ROLE_EECC`, valida `itemplan_madre.id_empresa_colab == jwt.empresaColabId`; de lo contrario responde `HTTP 403 Forbidden` (`MSG-ERR-001`).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` — Consulta paginada interna (`page=0`, `size=10` por defecto) + objeto resumen `acumulador` calculado sobre el universo completo de hijas de la Obra Madre (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias` — Listado de metadatos de evidencias de campo del Itemplan Hijo (`200 OK`, `401/403`, `404 Not Found`).
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias/{evidenciaId}/descarga` — Verifica existencia del objeto en Amazon S3 (`HeadObject`) y genera Pre-signed URL temporal (TTL 5 min) para descarga unitaria segura (`200 OK`, `401/403`, `404 Not Found` con `MSG-PAN-004`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.itemplan`, `pangeaco.estado_plan`, `pangeaco.evidencia_itemplan`, `pangeaco.usuario`.
* **Almacenamiento Cloud y Eventos:**
  * Amazon S3 bucket de solo lectura `telecom-pangeaco-evidencias-<env>` (Block Public Access + SSE-S3 + Pre-signed GET URLs).
  * Sin mutaciones ni eventos transaccionales de negocio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-002 @smoke @happy_path
Scenario: Visualización paginada de Itemplans Hijas con acumulador dinámico en estado CERTIFICADO
  Given el usuario autenticado visualiza la bandeja de Obras Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" cuenta con 5 Itemplans Hijas, todas en estado "CERTIFICADO" sumando S/. 5,686.71
  When presiona el botón "Ver Itemplans Hijas" en la fila de "M-EXT-24-12-001"
  Then se despliega el modal "ITEMPLANS HIJAS" mostrando "ItemPlan: M-EXT-24-12-001"
  And presenta las 7 columnas en modo solo lectura con paginación interna de 10 registros por página
  And exhibe al pie el acumulador "TOTAL: S/. 5,686.71" acompañado de la leyenda "Sumatoria de certificados"

@HU-PAN-002 @happy_path @accumulator
Scenario: Cálculo del acumulador dinámico cuando existen obras hijas en estado TERMINADO
  Given la Obra Madre "M-EXT-24-10-002" tiene 61 Itemplans Hijas con 20 en estado "TERMINADO" sumando S/. 12,450.00
  When el usuario abre el modal de Itemplans Hijas y navega a la página 2 (10 registros por página)
  Then el modal conserva el acumulador global "S/. 12,450.00" con la leyenda "Sumatoria de terminados"
  And no altera el monto acumulado al cambiar de página

@HU-PAN-002 @happy_path @evidence
Scenario: Consulta y descarga unitaria de evidencia fotográfica desde almacenamiento cloud
  Given el usuario tiene abierto el modal de Itemplans Hijas de "M-EXT-24-12-001"
  When pulsa el botón "Evidencia" en la fila del Itemplan Hijo "24-5521390639"
  Then se abre el modal secundario "Evidencia — ItemPlan: 24-5521390639" con los metadatos de auditoría
  And no muestra controles de carga (uploader), validación ni descarga masiva ZIP
  When presiona el botón "Descarga" de un archivo existente en S3
  Then el sistema genera un enlace temporal seguro y descarga individualmente el archivo al navegador

@HU-PAN-002 @negative @empty
Scenario: Obra Madre sin Itemplans Hijas asociadas despliega MSG-PAN-002
  Given la Obra Madre "M-EXT-24-12-099" no posee Itemplans Hijas registradas
  When el usuario abre el modal de Itemplans Hijas
  Then el sistema muestra el mensaje informativo oficial "MSG-PAN-002" y acumulador en "0.00"

@HU-PAN-002 @negative @storage
Scenario: Evidencia no disponible en almacenamiento cloud retorna MSG-PAN-004 sin romper el modal
  Given el Itemplan Hijo "24-5521390639" tiene un registro de evidencia cuyo objeto no existe en S3
  When el usuario solicita la descarga unitaria de dicho archivo
  Then el sistema responde HTTP 404 Not Found y muestra el mensaje oficial "MSG-PAN-004"
  And mantiene operativo el visor secundario de evidencias

@HU-PAN-002 @negative @security
Scenario: Bloqueo de acceso multitenant para usuario EECC sobre Obra Madre ajena
  Given el usuario autenticado posee rol "ROLE_EECC" de la contrata "CONTRATA_A"
  And la Obra Madre "M-EXT-24-12-001" pertenece a "CONTRATA_B"
  When intenta consultar directamente las hijas o evidencias de "M-EXT-24-12-001"
  Then el sistema rechaza la operación con HTTP 403 Forbidden y mensaje "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia de consulta de hijas $< 250\text{ ms}$ en $p95$, generación de Pre-signed URL $< 150\text{ ms}$ en $p95$, timeout preventivo 10 s.
* **Seguridad Cloud:** Bucket S3 privado con Block Public Access, cifrado SSE-S3, Pre-signed URLs con expiración corta (300 segundos) y validación previa de propiedad EECC antes de firmar.
* **Cobertura TDD:** Pruebas unitarias e integración backend y frontend $\ge 85\%$ (incluyendo los 3 casos del acumulador dinámico `RN-PAN-002`).
* **DoR Checklist:** Borrador `HU-PAN-002-input.md` auditado, paginación de 10 registros y descarga unitaria confirmadas por funcional, flujo `FLUJO-PAN-001` y evidencias locales verificadas.
* **DoD Checklist:** Escenarios BDD en verde, SonarQube Quality Gate Passed, validación de S3 Pre-signed URLs en Staging y aprobación de Integratel.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-002-funcional.md](HU-PAN-002-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-002-funcional.html](HU-PAN-002-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-002-tecnica.md](HU-PAN-002-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-002-tecnica.html](HU-PAN-002-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png](assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png)
