---
id: HU-PAN-006
title: Descarga y Visualización de Documentos de Actas Oficiales de Obra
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
  - RN-PAN-012
  - RN-GLO-002
  - RN-GLO-005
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

# HU-PAN-006 -- Descarga y Visualización de Documentos de Actas Oficiales de Obra

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Custodia Documental Cloud)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras / Control de Despliegue Pangea, Gestor de Empresa Colaboradora (EECC), Jefatura de Obra / Gerencia o Auditor Técnico / Control de Calidad.
* **Quiero:** Disponer en la bandeja principal de Obras Madre (`HU-PAN-001`) de una acción directa de descarga que permita obtener el archivo del Acta Oficial de Obra (en formato `.pdf` o archivo comprimido histórico `.zip` / `.rar`) custodiado en el repositorio de almacenamiento cloud, con validación automática de disponibilidad que habilite el control únicamente cuando la obra posea acta emitida o exhiba un estado deshabilitado ("Sin Acta") con tooltip explicativo (`MSG-PAN-003`), ejecutando descarga directa al equipo local con nomenclatura normalizada `Acta_{codigo_obra_madre}.{ext}` sin modal de previsualización intermedia y bajo estricto control multitenant.
* **Para:** Proporcionar acceso inmediato, seguro e inmutable al sustento legal y contractual de culminación de obras en AWS, eliminando trámites manuales de solicitud de expedientes y garantizando cero efectos colaterales sobre el repositorio cloud y los registros operativos.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-002` [Certificación / Integridad]:** El Acta Oficial de Obra se consolida y emite exclusivamente sobre la Obra Madre (`M-EXT-YY-MM-XXX`) como respaldo contractual de todas sus obras hijas.
* **`RN-PAN-003` [Gobernanza / Aprobación Multinivel]:** El documento oficial descargable corresponde al expediente formal generado tras completarse la cadena jerárquica de firmas multinivel (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`).
* **`RN-PAN-005` [Bloqueante / Invariante Read-Only]:** La consulta de disponibilidad y la descarga del documento de acta son 100% de solo lectura e idempotentes, sin alterar el estado de la obra ni modificar el archivo custodiado.
* **`RN-PAN-012` [Bloqueante / Disponibilidad Documental]:** La acción de descarga directa está condicionada a la existencia formal del acta en el repositorio cloud. En obras sin acta emitida (ej. `REGISTRADO` o `LIQUIDADO`), el control se exhibe deshabilitado ("Sin Acta") con tooltip `MSG-PAN-003`. Para obras con acta, la descarga opera directamente preservando el formato original (`.pdf`, `.zip`, `.rar`) sin modal intermedio.
* **`RN-GLO-002` [Bloqueante / Seguridad RBAC]:** Los usuarios de Empresa Colaboradora (`EECC`) solo pueden descargar actas de Obras Madre pertenecientes a su contrata; cualquier intento sobre otra contrata es bloqueado con `MSG-ERR-001`. Los perfiles centrales, jefatura, gerencia y auditoría tienen acceso a nivel nacional.
* **`RN-GLO-005` [Gobernanza / Circuito de Firmas]:** El expediente de acta oficial descargable exige la conformidad previa de todas las instancias del circuito jerárquico de firmas digitales autorizadas.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."*
  * `MSG-PAN-003`: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."*
  * `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar o descargar el documento de acta de esta obra."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_JEFE_OBRA_TOP`, `ROLE_GERENTE_TOP`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:actas:read` (o `pangeaco:obras-madre:read`).
  * Validación obligatoria de propiedad multitenant (`RN-GLO-002`) sobre `pangeaco.itemplan_madre.id_empresa_colab`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` — Verifica permisos RBAC/EECC, confirma registro de acta y existencia física vía S3 `HeadObject`, y retorna una `Pre-signed GET URL` de Amazon S3 con TTL de 300 segundos y cabecera forzada `Content-Disposition: attachment; filename="Acta_{itemplanMadre}.{ext}"` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.documento_acta_madre`.
* **Almacenamiento Cloud (Amazon S3):**
  * Bucket `telecom-pangeaco-actas-<env>-us-east-1` con Block Public Access, cifrado SSE-S3 y rol IAM IRSA restringido a `s3:GetObject` y `s3:HeadObject`.
* **Eventos Asíncronos:**
  * Operación 100% de consulta/descarga sin publicación de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-006 @smoke @happy_path
Scenario: Descarga directa del documento oficial de Acta de Obra Madre
  Given el usuario autenticado visualiza la bandeja principal de Obras Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" posee un acta oficial en formato ".pdf" custodiada en almacenamiento cloud
  When presiona el botón "Descargar Acta" en la fila de "M-EXT-24-12-001"
  Then el sistema despliega la notificación temporal "MSG-PAN-007"
  And inicia la descarga directa del archivo "Acta_M-EXT-24-12-001.pdf" sin abrir ningún modal de previsualización intermedia
  And el usuario permanece en la bandeja principal preservando sus filtros activos

@HU-PAN-006 @happy_path @legacy_format
Scenario: Descarga directa de expediente histórico comprimido (.zip / .rar)
  Given la Obra Madre "M-EXT-23-08-014" posee un acta histórica almacenada en formato ".zip"
  When el usuario presiona el botón "Descargar Acta"
  Then el sistema descarga directamente el archivo "Acta_M-EXT-23-08-014.zip" preservando su extensión original de forma transparente

@HU-PAN-006 @negative @disabled_state
Scenario: Botón deshabilitado "Sin Acta" para Obra Madre sin acta oficial emitida
  Given la Obra Madre "M-EXT-24-11-020" se encuentra en estado "REGISTRADO" sin acta oficial emitida
  When el usuario visualiza la fila en la bandeja principal y posiciona el cursor sobre el control de descarga
  Then el botón se muestra deshabilitado con el indicador "Sin Acta"
  And despliega el tooltip explicativo "MSG-PAN-003" impidiendo la ejecución de una descarga fallida

@HU-PAN-006 @negative @s3_unavailable
Scenario: Alerta informativa cuando el archivo de acta no se encuentra disponible en almacenamiento cloud
  Given la Obra Madre "M-EXT-24-12-001" figura con acta registrada pero el objeto no está disponible en Amazon S3
  When el usuario presiona el botón "Descargar Acta"
  Then el servicio retorna HTTP 404 Not Found con código "MSG-PAN-008"
  And la interfaz despliega la notificación de advertencia "MSG-PAN-008" sin interrumpir la navegación en la bandeja

@HU-PAN-006 @negative @security
Scenario: Bloqueo multitenant para usuario EECC al intentar descargar acta de Obra Madre ajena
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And la Obra Madre "M-EXT-24-12-001" pertenece a "CONTRATA_B"
  When intenta solicitar la descarga del documento de acta de "M-EXT-24-12-001"
  Then el sistema deniega la operación con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Generación de URL prefirmada S3 $< 250\text{ ms}$ en $p95$ (cero proxy de binarios en JVM); timeout preventivo de API Gateway en 10 s (`MSG-PAN-005`) y SDK S3 en 5 s.
* **Inmutabilidad y Seguridad Cloud:** Bucket S3 privado (Block Public Access + SSE-S3), permisos IAM estrictamente `s3:GetObject` y `s3:HeadObject`, URL prefirmada con vigencia máxima de 300 segundos, sanitización de `Content-Disposition` y control multitenant obligatorio (`RN-GLO-002`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-006-input.md` auditado, descarga directa sin modal confirmada, reglas `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-PAN-012`, `RN-GLO-002`, `RN-GLO-005` y mensajes (`MSG-PAN-007`, `MSG-PAN-003`, `MSG-PAN-008`, `MSG-ERR-001`, `MSG-PAN-005`) verificados en el SSOT.
* **DoD Checklist:** Escenarios BDD automatizados en verde, pruebas de integración con LocalStack/S3 Mock aprobadas, escaneo SonarQube sin vulnerabilidades críticas (Quality Gate Passed) y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-006-funcional.md](HU-PAN-006-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-006-funcional.html](HU-PAN-006-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-006-tecnica.md](HU-PAN-006-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-006-tecnica.html](HU-PAN-006-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
