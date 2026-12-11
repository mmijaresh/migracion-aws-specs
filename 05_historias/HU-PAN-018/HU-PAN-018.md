---
id: HU-PAN-018
title: Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto
epic: HL-PAN-005 Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-002
  - HU-PAN-004
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-011
  - RN-PAN-012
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

# HU-PAN-018 -- Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto

> **Épica Madre:** `HL-PAN-005` Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre / Aprobación de Acta — Modo estricto Solo Lectura)  
> **Flujo de Proceso Oficial:** [consulta_aprobacion_acta.md](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md) (`FLUJO-PAN-005`)  
> **Microservicio Target:** `ms-pangeaco-query`  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Administrador Pangea / Auditor de Gobernanza, o Aprobador por Rol en Subproyecto (`Jefe EECC`, `Jefe de Obra` o `Gerente`).
* **Quiero:** Visualizar la consola tabular `APROBACIÓN DE ACTA - ITEM MADRE` estructurada en 14 columnas técnico-contables y de gobernanza de firmas (`Acción`, `Itemplan`, `Solicitud`, `Proyecto`, `Subproyecto`, `EECC`, `Orden Compra`, `Costo Total`, `Estado Firma`, `Transaccion`, `Estado Sol.`, `Ceco`, `Cuenta` y `Área Funcional`), provista de buscador rápido en tabla, modal de filtrado multicriterio (`Itemplan`, `Proyecto` / `Subproyecto` y `Estado de Firma`), selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y acciones por fila para consultar Obras Hijas (`HU-PAN-002`) —con acceso en cascada a Evidencias de Campo (`HU-PAN-010`)— y descargar el PDF del Acta Oficial (`HU-PAN-006`); operando con visibilidad segmentada según rol y subproyecto (`RN-PAN-011`) y al 100% en modalidad de solo lectura.
* **Para:** Auditar el cumplimiento del circuito multinivel de firmas digitales de las actas de certificación de Obras Madre en la nueva plataforma cloud, garantizando visibilidad global al perfil Administrador, segregación por jurisdicción a los roles operativos e inmutabilidad absoluta de las firmas históricas.

---

## 2. Reglas de Negocio (RN)

* **`RN-PAN-001` [Integridad Jerárquica]:** Desde cada fila de aprobación de acta de Obra Madre se habilita la consulta directa de sus Obras Hijas vinculadas (`HU-PAN-002`) y sus evidencias técnicas (`HU-PAN-010`).
* **`RN-PAN-002` [Certificación Económica Centralizada]:** La bandeja expone los datos financieros y contables consolidados a nivel de Obra Madre (`Orden Compra`, `Costo Total`, `Ceco`, `Cuenta`, `Área Funcional`).
* **`RN-PAN-003` [Gobernanza Multinivel]:** El campo `Estado Firma` refleja la progresión jerárquica en las etapas de firma digital (`PENDIENTE EECC` $\rightarrow$ `ATENDIDO EECC` $\rightarrow$ `ATENDIDO SUPERVISOR` $\rightarrow$ `ATENDIDO JEFE OBRA` $\rightarrow$ `ATENDIDO GERENTE`, o `RECHAZADO`).
* **`RN-PAN-005` [Invariante Read-Only / Bloqueante]:** La consulta de la bandeja, el filtrado y la exportación son 100% de solo lectura e idempotentes; quedan suprimidos los botones de validación individual, validación masiva automática (`Validar all`) y rechazo/cancelación de firma.
* **`RN-PAN-008` [Articulación de Certificación OC]:** Esta bandeja permite auditar solicitudes de `CERTIFICACION OC` en todas sus etapas de firma (incluidas pendientes o completas), articulándose con las bandejas administrativas (`HU-PAN-015` y `HU-PAN-016`) donde solo ingresan al completar la firma del Gerente.
* **`RN-PAN-011` [Visibilidad por Rol, Subproyecto y Etapa / Bloqueante]:** Consulta exclusivamente solicitudes de transacción `CERTIFICACION OC`. El perfil **Administrador / Auditoría Global** visualiza el 100% de solicitudes y etapas sin requerir asignación individual por subproyecto; los perfiles operativos visualizan los subproyectos asignados a su rol y etapa (`Jefe EECC` $\rightarrow$ Etapa 1; `Jefe de Obra` $\rightarrow$ Etapa 2; `Gerente` $\rightarrow$ Etapa 4, además del histórico firmado de sus subproyectos). Un usuario sin subproyectos asignados recibe `0` registros de forma segura (`MSG-PAN-025`).
* **`RN-PAN-012` [Disponibilidad y Descarga Segura de Acta]:** La acción `Descargar acta` se habilita únicamente cuando la Obra Madre cuenta con documento de acta registrado en almacenamiento cloud (`HU-PAN-006`).
* **`RN-GLO-001` [Estados Observables]:** Tanto `Estado Firma` como `Estado Sol.` se exhiben como etiquetas informativas de auditoría histórica sin transiciones manuales.
* **`RN-GLO-002` [Seguridad / Bloqueante RBAC]:** Exige token JWT válido y permisos vigentes; ante sesión expirada o falta de autorización bloquea con `MSG-ERR-001`.
* **Mensajería Oficial Asociada:**
  * `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."*
  * `MSG-PAN-025`: *"No existen actas de certificación registradas para los criterios o subproyectos asignados a su rol."*
  * `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
  * `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  * `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos (`RN-PAN-011` + `RN-GLO-002`):**
  * OAuth2 / OIDC Bearer JWT (`Authorization: Bearer <token>`).
  * Scope requerido: `pangeaco:aprobacion-acta:read`.
  * Roles autorizados: `ROLE_PANGEA_ADMIN`, `ROLE_AUDITOR_PANGEA`, `ROLE_FIRMANTE_N1_EECC` (Rol 3), `ROLE_JEFE_OBRA_TOP` / `ROLE_FIRMANTE_N3_JEFE_TDP` (Rol 2), `ROLE_GERENTE_TOP` / `ROLE_FIRMANTE_N4_GERENTE_TDP` (Rol 1).
  * Resolución server-side de visibilidad (`AprobacionActaVisibilityResolver`): `ROLE_PANGEA_ADMIN` (`idPerfil = 1`) / `ROLE_AUDITOR_PANGEA` omiten el cruce operativo con `usuario_x_rol`/`rol_x_subproyecto` (corrigiendo el defecto legacy de tabla vacía); los roles operativos se acotan obligatoriamente a sus subproyectos asignados en `pangeaco.usuario_x_rol` $\bowtie$ `pangeaco.rol_x_subproyecto`.
* **Endpoints API (OpenAPI 3.0.3 — `ms-pangeaco-query`):**
  * `GET /api/v1/pangeaco/aprobaciones-acta-madre` — Consulta paginada de las 14 columnas filtrando `tipo_solicitud = 'CERTIFICACION OC'` con filtros opcionales (`itemplanMadre`, `idProyecto`, `idSubProyecto`, `idEstadoFirma`, `search`, `page`, `size`, `sort`). Retorna `MSG-PAN-025` cuando no existen registros elegibles.
  * `GET /api/v1/pangeaco/aprobaciones-acta-madre/export` — Exportación streaming (`xlsx`, `csv`, `pdf`) de las 13 columnas de datos aplicando idéntica segregación `RN-PAN-011`.
  * **Endpoints Transversales Reutilizados:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas` (`HU-PAN-002`), `GET /api/v1/pangeaco/itemplans/{itemplan}/evidencias` (`HU-PAN-010`) y `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta` (`HU-PAN-006`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16 — Read Replica / `@Transactional(readOnly = true)`):**
  * Tablas consultadas exclusivamente vía `SELECT` (rol `pangea_readonly`): `pangeaco.solicitud_orden_compra`, `pangeaco.solicitud_orden_compra_posicion`, `pangeaco.itemplan_madre`, `pangeaco.subproyecto`, `pangeaco.proyecto`, `pangeaco.empresa_colaboradora`, `pangeaco.estado_firma`, `pangeaco.usuario_x_rol`, `pangeaco.rol_x_subproyecto`, `pangeaco.documento_acta_madre`.
* **Almacenamiento Cloud y Eventos:**
  * Amazon S3: Delegado a `HU-PAN-006` (descarga de Acta PDF) y `HU-PAN-010` (evidencias de obras hijas).
  * Eventos Kafka: Sin emisión de eventos de dominio (`RN-PAN-005`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-PAN-018 @smoke @happy_path
Scenario: Visibilidad global de la bandeja APROBACIÓN DE ACTA para el perfil Administrador
  Given el usuario con rol "ROLE_PANGEA_ADMIN" está autenticado con scope "pangeaco:aprobacion-acta:read"
  And no figura inscrito como aprobador operativo en ningún subproyecto específico
  When navega a "Aprobación Acta > Bandeja Aprobación Acta"
  Then el sistema invoca "GET /api/v1/pangeaco/aprobaciones-acta-madre" retornando HTTP 200 OK
  And despliega todas las solicitudes de "CERTIFICACION OC" en todas sus etapas de firma con las 14 columnas oficiales (RN-PAN-011)
  And confirma la ausencia total de botones de validación individual, "Validar all" o rechazo de firma (RN-PAN-005)

@HU-PAN-018 @happy_path @rbac
Scenario: Visibilidad segmentada por rol y subproyecto para aprobador operativo
  Given el usuario autenticado posee perfil operativo "Jefe de Obra" asignado únicamente al subproyecto "LIMPIEZA"
  When consulta la bandeja "APROBACIÓN DE ACTA - ITEM MADRE"
  Then visualiza exclusivamente las solicitudes de "CERTIFICACION OC" del subproyecto "LIMPIEZA" correspondientes a su etapa e histórico (RN-PAN-011)
  And no visualiza actas pertenecientes a subproyectos no asignados

@HU-PAN-018 @happy_path @reuse
Scenario: Inspección en cascada de Obras Hijas, Evidencias y Descarga de Acta desde la bandeja
  Given la bandeja despliega una solicitud "CERTIFICACION OC" con acta registrada
  When el usuario selecciona "Ver itemplans hijos"
  Then se abre el modal reutilizado "ITEMPLANS HIJAS" (HU-PAN-002) permitiendo abrir "Evidencia" (HU-PAN-010) en segundo nivel sin perder el contexto de la bandeja
  When selecciona "Descargar acta"
  Then visualiza "MSG-PAN-007" y descarga el archivo PDF oficial desde almacenamiento cloud (HU-PAN-006)

@HU-PAN-018 @negative @empty
Scenario: Estado vacío oficial MSG-PAN-025 para usuario operativo sin subproyectos asignados o filtros sin coincidencias
  Given un usuario operativo autenticado sin subproyectos asignados en la matriz de gobernanza
  When accede a la bandeja "APROBACIÓN DE ACTA - ITEM MADRE"
  Then el sistema retorna HTTP 200 OK con lista vacía y despliega el mensaje oficial "MSG-PAN-025" sin exponer registros de otras áreas

@HU-PAN-018 @negative @security
Scenario: Rechazo de acceso por sesión expirada o falta de permisos
  Given un usuario sin token válido o sin el scope "pangeaco:aprobacion-acta:read"
  When intenta consultar o exportar la bandeja de aprobación de actas
  Then el sistema responde HTTP 401/403 y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA / Performance:** Consulta paginada `GET /api/v1/pangeaco/aprobaciones-acta-madre` $< 300\text{ ms}$ en $p95$; timeout preventivo 9 s en Aurora Read Replica y 10 s en API Gateway (`MSG-PAN-005`); exportación streaming sin desbordamiento de memoria.
* **Gobernanza y Seguridad:** Segregación server-side estricta (`RN-PAN-011`) imposible de evadir manipulando parámetros `idSubProyecto` en cliente; supresión definitiva de acciones de firma digital individual o masiva (`RN-PAN-005`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend (JUnit 5 + Testcontainers PostgreSQL) y frontend (Angular) $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-PAN-018-input.md` auditado; reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-011`, `RN-PAN-012`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-025`, `MSG-PAN-008`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT; flujo `FLUJO-PAN-005` verificado.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube Quality Gate Passed sin vulnerabilidades críticas/altas, lineamientos CoE verificados y despliegue validado en Staging.

---

## Documentos Relacionados y Trazabilidad

* 📄 **Especificación Funcional Detallada:** [HU-PAN-018-funcional.md](HU-PAN-018-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [HU-PAN-018-funcional.html](HU-PAN-018-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [HU-PAN-018-tecnica.md](HU-PAN-018-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [HU-PAN-018-tecnica.html](HU-PAN-018-tecnica.html)
* 🔄 **Flujo Oficial de Proceso:** [consulta_aprobacion_acta.md](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md)
* 📊 **Matriz del Dominio:** [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv)
* 📁 **Evidencia Visual Local:** [administrativo_aprobacion_acta_bandeja_pangeaco.png](assets/administrativo_aprobacion_acta_bandeja_pangeaco.png)
