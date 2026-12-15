---
id: HU-PAN-011
title: Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo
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
  - RN-PAN-017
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

# HU-PAN-011 -- Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo

> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura + Visor Cartográfico Georreferenciado)  
> **Flujo de Proceso Oficial:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea / Supervisor Técnico, Ingeniero de Campo / Supervisor de Planta Externa, Gestor de Empresa Colaboradora (EECC) o Auditor Técnico / Control de Calidad.
* **Quiero:** Disponer de una pantalla dedicada de **Detalle Consulta Individual** invocada desde la columna de acciones de la bandeja principal (`HU-PAN-007`) mediante la acción **"Ingresar"**, que presente en modalidad estrictamente de solo lectura la **Ficha Técnica** con los datos maestros del Itemplan Hijo (código de obra, fecha de registro, fecha de último estado, nombre del plan, subproyecto, estado actual, cantidad/factor planificado, fase, fecha de inicio y fecha prevista de ejecución), una tarjeta destacada con la **Descripción última bitácora** (acompañada de la observación de validación técnica y del comentario de rechazo/quiebre cuando existan), un **Panel de Ubicación** con métricas geográficas (latitud, longitud, proveedor, zonal y código central) junto a un visor cartográfico interactivo centrado automáticamente en las coordenadas registradas de la obra con marcador y zoom urbano (desplegando el estado vacío `MSG-PAN-015` cuando carezca de coordenadas válidas), y sirviendo como contenedor anfitrión para la sección inferior **"Gestionar Obra"** con las pestañas del ciclo de vida (`HU-PAN-012`); garantizando absoluta idempotencia sin efectos secundarios de escritura ni geolocalización basada en el dispositivo del usuario.
* **Para:** Centralizar la supervisión técnica, cronológica y espacial de cada obra en una sola vista de alta fidelidad, corroborar el emplazamiento físico real del inmueble, preservar la inmutabilidad del repositorio histórico y erradicar la anomalía del sistema anterior donde la consulta de una obra ejecutaba transiciones automáticas silenciosas de estado.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo Itemplan Hijo consultado en detalle conserva su trazabilidad inequívoca hacia la Obra Madre rectora bajo su identificador único de 13 caracteres (`YY-XXXXXXXXXX`).
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La apertura de la vista de Detalle Consulta Individual y la consulta de sus paneles son operaciones 100% de solo lectura e idempotentes. Bajo ninguna circunstancia debe dispararse la transición automática silenciosa de estado a `TERMINADO` ni ninguna escritura en base de datos, y se suprimen todos los controles legacy de edición de PO, carga de expedientes, registro de comprobantes o cancelación de obra.
* **`RN-PAN-017` [Visualización Integral y Georreferenciación]:** La pantalla expone los datos maestros de la obra, la descripción de la última situación de bitácora (normalizando ausencia como `"Sin situaciones registradas"`), observaciones técnicas y alertas condicionales de quiebre/rechazo, junto al visor cartográfico posicionado exclusivamente en las coordenadas registradas de la obra (`Latitud`, `Longitud`) con zoom urbano (`14-16`). Ante coordenadas ausentes o fuera de rango territorial admisible, sustituye el visor cartográfico por el aviso `MSG-PAN-015` sin bloquear la ficha técnica y prohíbe usar la geolocalización del dispositivo del usuario.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Los usuarios de una Empresa Colaboradora (`EECC`) solo pueden consultar el detalle técnico y ubicación de obras asignadas a su contrata. Los perfiles centrales de supervisión, ingeniería y auditoría poseen cobertura nacional.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-015`: *"Las coordenadas geográficas no se encuentran registradas para esta obra o presentan valores no válidos para su geolocalización."*
  * `MSG-PAN-001`: *"No se encontró la obra solicitada o el código de Itemplan no existe en el repositorio histórico."*
  * `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."*
  * `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_SUPERVISOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scope requerido: `pangeaco:itemplans:read`.
  * Validación obligatoria multitenant (`RN-GLO-002`) sobre `itemplan.id_empresa_colab` contra el claim JWT `empresaColabId` para `ROLE_EECC` (protección contra acceso directo por URL).
  * Clave API de Google Maps JS gestionada vía configuración segura de entorno frontend con restricción estricta de HTTP Referrer (cero secretos en código fuente ni en respuestas backend).
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/itemplans/{itemplan}/detalle-integral` — Retorna `infoObra`, `ultimaBitacora`, `observacionValidacion`, `quiebre`, `ubicacion` (incluyendo validación territorial de coordenadas y `mapaNoticeCode: "MSG-PAN-015"` cuando sean inválidas/nulas) y `pestanaActivaPorDefecto` (`200 OK`, `400 Bad Request`, `401/403`, `404 Not Found`, `504 Gateway Timeout`, `500 Internal Server Error`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (exclusivamente `SELECT` con rol `pangea_readonly`): `pangeaco.itemplan`, `pangeaco.itemplan_madre`, `pangeaco.proyecto`, `pangeaco.subproyecto`, `pangeaco.estado_plan`, `pangeaco.empresa_colab`, `pangeaco.itemplan_bitacora_situacion`, `pangeaco.catalogo_situacion`, `pangeaco.itemplan_validacion_observacion`, `pangeaco.itemplan_quiebre`.
* **Eventos Asíncronos:** Sin publicación de eventos Kafka (`RN-PAN-005`, lectura pura sin efectos secundarios).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-011 @smoke @happy_path
Scenario: Visualización integral de Ficha Técnica, última bitácora y mapa georreferenciado
  Given el usuario autenticado visualiza la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo "25-5592500056" cuenta con coordenadas válidas (-12.104796807737209, -77.02197521925275) y última bitácora "Terminado con Potencia"
  When pulsa la acción "Ingresar" en la fila del Itemplan "25-5592500056"
  Then se despliega la pantalla "DETALLE CONSULTA" en modalidad estrictamente de solo lectura
  And el panel "Info. Obra" muestra los datos maestros completos, fechas y estado "CERTIFICADO"
  And la tarjeta "Descripción última bitácora" muestra "Terminado con Potencia"
  And el visor cartográfico posiciona el marcador en (-12.104796807737209, -77.02197521925275) con zoom urbano sin solicitar geolocalización del dispositivo
  And la sección inferior "Gestionar Obra" habilita las pestañas "Licencia", "En Obra", "Liquidado" y "Terminado"

@HU-PAN-011 @happy_path @empty_coordinates
Scenario: Obra sin coordenadas válidas renderiza ficha completa y aviso MSG-PAN-015 en el mapa
  Given el Itemplan Hijo "25-5592500088" no registra coordenadas geográficas válidas
  When el usuario ingresa a su pantalla "DETALLE CONSULTA"
  Then el panel "Info. Obra" y la última bitácora se muestran completos
  And las métricas "Latitud" y "Longitud" exponen guion "-"
  And el contenedor del mapa despliega el aviso informativo oficial "MSG-PAN-015" sin errores de consola

@HU-PAN-011 @negative @security
Scenario: Denegación de acceso directo a detalle de obra de otra Empresa Colaboradora
  Given el usuario posee rol "ROLE_EECC" asignado a "CONTRATA_A"
  And el Itemplan Hijo "25-5592500056" pertenece a "CONTRATA_B"
  When intenta consultar el detalle de "25-5592500056" mediante URL directa o API
  Then el sistema rechaza la consulta con HTTP 403 Forbidden y mensaje oficial "MSG-ERR-001"

@HU-PAN-011 @negative @readonly_invariant
Scenario: Inmutabilidad garantizada al consultar obra sin disparar cambios automáticos de estado
  Given el Itemplan Hijo "25-5592500077" se encuentra en estado "PRE-LIQUIDADO"
  When el usuario abre la pantalla "DETALLE CONSULTA"
  Then el sistema proyecta los datos históricos sin ejecutar escrituras en base de datos
  And el estado del Itemplan "25-5592500077" permanece inalterado en "PRE-LIQUIDADO"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Latencia del endpoint `/detalle-integral` $< 250\text{ ms}$ en $p95$; carga inicial del visor cartográfico $< 1.5\text{ s}$; timeout preventivo 9 s en Aurora y 10 s en API Gateway (`MSG-PAN-005`).
* **Inmutabilidad y Seguridad:** Rol de base de datos Aurora exclusivo `SELECT`, `@Transactional(readOnly = true)`, cero uso de `navigator.geolocation`, validación estricta de patrón de Itemplan (`MSG-PAN-009`) y segregación multitenant `RN-GLO-002`.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-011-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-017`, `RN-GLO-002` y mensajes `MSG-PAN-015`, `MSG-PAN-001`, `MSG-PAN-009`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed, verificación CoE completada y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-011-funcional.md](HU-PAN-011-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-011-funcional.html](HU-PAN-011-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-011-tecnica.md](HU-PAN-011-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-011-tecnica.html](HU-PAN-011-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png) y [detalle_consulta_individual_gestion_obra_pangeaco.png](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)
