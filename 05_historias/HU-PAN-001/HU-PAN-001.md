---
id: HU-PAN-001
title: Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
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

# HU-PAN-001 -- Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio

> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Dominio / Bounded Context:** `pangeaco` (Modo estricto Solo Lectura / Auditoría Histórica)  
> **Flujo de Proceso Oficial:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Obras Pangea (Administrador), Gestor de Empresa Colaboradora (EECC) o Auditor de Procesos / Auditoría Externa.
* **Quiero:** Visualizar de forma centralizada una bandeja tabular de Obras Madre (`Itemplan Madre`) con soporte de paginación server-side (25 registros por página por defecto) y búsqueda rápida en tiempo real, aplicar filtros multicriterio (código de obra madre con coincidencia parcial y autocompletado, proyecto, subproyecto dependiente y estados múltiples), gestionar la visibilidad de columnas, exportar los resultados en múltiples formatos (PDF, Excel, CSV, Copiar, Imprimir) y contar con disparadores de solo lectura en cada fila para auditar obras hijas (`HU-PAN-002`), log de estados (`HU-PAN-003`), firmas de actas (`HU-PAN-004`), log de solicitudes OC (`HU-PAN-005`) y descarga de acta oficial (`HU-PAN-006`).
* **Para:** Disponer de un punto de acceso unificado, performante y seguro para la auditoría técnica y financiera del histórico de despliegues de telecomunicaciones de PangeaCo en AWS, garantizando cero alteración de datos históricos y optimizando los tiempos de localización de información contractual y operativa.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad / Jerarquía]:** Todo registro en la bandeja principal corresponde a una Obra Madre (`M-EXT-YY-MM-XXX`). La grilla expone el conteo consolidado de obras hijas asociadas y provee el disparador de solo lectura hacia su desglose jerárquico (`HU-PAN-002`) sin alterar la relación de integridad histórica.
* **`RN-PAN-002` [Cálculo / Certificación]:** La información económica exhibida en las columnas `MONTO`, `ORDEN COMPRA`, `ESTADO OC` y `SOLICITUD` consolida los valores a nivel de la Obra Madre rectora, reflejando su estado contractual integral.
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** Toda operación de carga inicial, búsqueda multicriterio, filtrado rápido, ordenamiento, paginación y exportación es 100% de solo lectura e idempotente. Queda terminantemente prohibida cualquier mutación en el repositorio de datos o transición automática de estado al consultar.
* **`RN-GLO-001` [Visualización / Ciclo de Vida]:** Los estados visualizados corresponden al ciclo de vida histórico observable (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`), presentándose como etiquetas informativas de solo lectura sin permitir transiciones manuales desde esta bandeja.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el backend inyecta obligatoriamente la segregación por su contrata mostrando únicamente las obras asociadas a su empresa. Los perfiles corporativos y de auditoría (Gestor Pangea, Administrador, Auditoría Interna y Auditoría Externa) acceden con visibilidad nacional irrestricta. Ante sesión expirada o falta de permisos retornar `MSG-ERR-001`.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-PAN-028`: *"La búsqueda sin filtros puede demorar unos segundos adicionales al paginar grandes volúmenes de datos históricos."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:**
  * Autenticación OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Roles RBAC autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_GESTOR_PANGEA`, `ROLE_EECC`, `ROLE_AUDITOR_PANGEA`.
  * Scopes OAuth2 requeridos: `pangeaco:obras-madre:read`, `pangeaco:obras-madre:export`.
  * Segregación multitenant obligatoria (`RN-GLO-002`): el claim `empresaColabId` del JWT restringe la consulta cuando el rol es `ROLE_EECC`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/obras-madre` — Consulta paginada server-side (default `size=25`, `page=0`) con filtros opcionales `itemplanMadre`, `idProyecto`, `idSubProyecto`, `estados`, `search`, `sort` (Respuestas: `200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `504 Gateway Timeout`, `500 Internal Server Error`).
  * `GET /api/v1/pangeaco/catalogos/proyectos` — Catálogo maestro de proyectos para el modal de filtros (`200 OK`).
  * `GET /api/v1/pangeaco/catalogos/proyectos/{idProyecto}/subproyectos` — Catálogo dependiente de subproyectos por proyecto (`200 OK`, `404 Not Found`).
  * `GET /api/v1/pangeaco/obras-madre/export` — Exportación en streaming (`format=XLSX|CSV|PDF`) respetando los filtros activos y segregación RBAC (`200 OK`, `400 Bad Request`, `504 Gateway Timeout`).
* **Modelo Relacional (Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas (solo lectura): `pangeaco.itemplan_madre`, `pangeaco.itemplan`, `pangeaco.proyecto`, `pangeaco.subproyecto`, `pangeaco.estado_plan`, `pangeaco.empresa_colab`, `pangeaco.solicitud_orden_compra`, `pangeaco.acta_obra_madre`.
* **Eventos Asíncronos (Amazon MSK / Kafka):**
  * No emite eventos de mutación de negocio (`RN-PAN-005`). Opcionalmente publica trazas de auditoría de exportación masiva en el tópico `telecom.pangeaco.auditoria.v1` bajo estándar CloudEvents v1.0 (`com.telecom.pangeaco.consulta.exportada`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-001 @smoke @happy_path
Scenario: Carga inicial exitosa de la bandeja principal de Obras Madre con paginación server-side
  Given el usuario autenticado posee el rol "ROLE_GESTOR_PANGEA" con scope "pangeaco:obras-madre:read"
  And existen registros históricos de Obras Madre en el repositorio
  When navega a "Menú Principal > Gestión de Obra Madre > Consulta Itemplan Madre"
  Then el sistema precarga automáticamente el histórico ordenado cronológicamente con paginación server-side de 25 registros por página
  And despliega las 16 columnas de la grilla principal con acciones estrictamente de solo lectura
  And no realiza ninguna modificación en los datos ni cambia el estado de las obras consultadas

@HU-PAN-001 @happy_path @filters
Scenario: Aplicación de filtros multicriterio combinados con catálogo dependiente
  Given el usuario visualiza la bandeja principal de Consulta Itemplan Madre
  When abre el modal "Filtrar" y selecciona el proyecto "PLAN 2024"
  Then el selector dependiente de Subproyecto se habilita y carga los subproyectos de "PLAN 2024"
  When selecciona el subproyecto "LIMPIEZA", el código parcial "M-EXT-24-12" y los estados "TERMINADO" y "CERTIFICADO"
  And presiona el botón "Aceptar"
  Then el sistema cierra el modal y refresca la grilla únicamente con las Obras Madre coincidentes
  And actualiza el contador total de registros filtrados y la paginación

@HU-PAN-001 @security @rbac
Scenario: Segregación multitenant automática para usuario de Empresa Colaboradora (EECC)
  Given el usuario autenticado posee el rol "ROLE_EECC" vinculado exclusivamente a la contrata "CONTRATA_A"
  When consulta la bandeja principal de Obras Madre sin filtros o aplicando filtros de proyecto
  Then el sistema restringe obligatoriamente el resultado a las Obras Madre pertenecientes a "CONTRATA_A"
  And oculta cualquier Obra Madre perteneciente a otras empresas colaboradoras

@HU-PAN-001 @negative @validation
Scenario: Consulta sin coincidencias despliega mensaje oficial de estado vacío
  Given el usuario abre el modal de filtros multicriterio
  When ingresa el código inexistente "M-EXT-99-99-999" y presiona "Aceptar"
  Then el sistema retorna una lista vacía con HTTP 200 OK
  And muestra el estado vacío informativo con el mensaje oficial "MSG-PAN-001"

@HU-PAN-001 @negative @timeout
Scenario: Gestión preventiva de timeout ante consulta masiva de larga duración
  Given el usuario ejecuta una consulta histórica sin filtros acotados que supera el umbral de 10 segundos
  When el servicio excede el tiempo máximo de respuesta configurado
  Then el sistema interrumpe la consulta de forma segura con HTTP 504 Gateway Timeout
  And notifica al usuario el mensaje oficial "MSG-PAN-005" sugiriendo acotar los filtros

@HU-PAN-001 @negative @security
Scenario: Bloqueo de acceso por sesión expirada o falta de permisos
  Given el usuario posee un token JWT expirado o carece del scope "pangeaco:obras-madre:read"
  When intenta acceder a la bandeja de Consulta Itemplan Madre
  Then el sistema deniega el acceso retornando HTTP 401 o 403 según corresponda
  And muestra el mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Tiempo de respuesta de consulta paginada $< 300\text{ ms}$ en $p95$ (para consultas filtradas) y timeout preventivo de $10\text{ s}$ en API Gateway. Paginación estricta en servidor (`page`, `size`, default `25`). Exportación en streaming sin bloqueo de base de datos (`READ COMMITTED` / Read Replica).
* **Seguridad y Cumplimiento CoE:** TLS 1.3 obligatorio, validación JWT RS256 en API Gateway y Spring Security, segregación multitenant inalterable en backend (`RN-GLO-002`), cero exposición de SQL o stack traces en respuestas de error.
* **Observabilidad:** Propagación obligatoria de header `X-Correlation-Id`, métricas Micrometer/OpenTelemetry y monitoreo de salud en `/actuator/health`.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Input funcional validado (`HU-PAN-001-input.md`), flujo `FLUJO-PAN-001` aprobado, reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-GLO-001` y `RN-GLO-002` catalogadas en SSOT, evidencias As-Is disponibles.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades críticas (Quality Gate Passed), cumplimiento de lineamientos CoE (API, Seguridad, Observabilidad, FrontEnd), PR aprobado y desplegado en ambiente Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-001-funcional.md](HU-PAN-001-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-001-funcional.html](HU-PAN-001-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-001-tecnica.md](HU-PAN-001-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-001-tecnica.html](HU-PAN-001-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencias Visuales Locales:** [assets/listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
