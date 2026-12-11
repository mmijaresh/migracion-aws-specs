---
id: HU-MAS-021
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-010
  - HU-MAS-012
successor_stories:
  - HU-MAS-022
  - HU-MAS-023
  - HU-MAS-024
  - HU-MAS-025
  - HU-MAS-026
  - HU-MAS-027
  - HU-MAS-028
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-021 -- Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Proyectos de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`), Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica (`ROLE_GETEC`)
* **Quiero:** Acceder a una consola centralizada de consulta con filtros relacionales (Estado de solicitud, Promotores con segmentación B2B, Gerencia, Código de Solicitud y Código Itemplan), ejecutar búsquedas dinámicas y visualizar la grilla paginada de solicitudes de Orden de Compra CAPEX con sus atributos financieros, estado de tramitación, indicadores visuales de transacción y herramientas de ordenamiento y búsqueda en tiempo real
* **Para:** Supervisar de forma integral el parque de solicitudes de Orden de Compra bajo gasto de capital (CAPEX) en Más Despliegue, garantizando el aislamiento de datos corporativos de promotores B2B (`RN-GLO-003`) y facilitando la identificación inmediata de solicitudes pendientes de creación, edición, certificación, anulación o desvío a quiebres para su atención downstream.

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Identificador Único y Trazabilidad de Solicitud de OC]: Toda solicitud de orden de compra cuenta con un código correlativo único anual (`YYYY-MM-XXXXX`) y referencia estrictamente a un único Itemplan base.
* `RN-GLO-003` [Gobernanza de Acceso RBAC para Promotores B2B]:
  - Si el usuario cuenta con el claim `custom:b2b_access == "ONLY_B2B"`, el selector de promotores se fija de forma bloqueada en el promotor B2B y la consulta devuelve exclusivamente solicitudes asociadas a dicho promotor.
  - Si el usuario cuenta con el claim `custom:b2b_access == "ALL_EXCEPT_B2B"`, el promotor B2B es excluido de la lista desplegable y ninguna solicitud B2B es retornada en la consulta.
  - Si el usuario cuenta con `custom:b2b_access == "UNRESTRICTED"`, tiene acceso irrestricto a todos los promotores.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional y Consulta]: Toda consulta y visualización de expedientes financieros y contractuales registra la identidad del usuario, IP de origen y marca temporal en los logs de auditoría estructurados.
* `RN-GLO-002` [Control de Concurrencia y Consistencia]: La bandeja refleja el estado en tiempo real de las solicitudes para prevenir colisiones operativas en la atención individual concurrente.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:read`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:b2b_access`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/catalogos` → Devuelve los catálogos de filtros: estados transaccionales, gerencias y promotores (segmentados dinámicamente según el claim `custom:b2b_access`) (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/capex/consultar` → Consulta paginada y filtrada multicriterio de solicitudes de OC CAPEX. Recibe criterios de búsqueda (`estado`, `idsPromotor`, `idGerencia`, `codigoSolicitud`, `itemplan`, `page`, `size`, `sort`) e inyecta la restricción B2B en la consulta JPA. Retorna `Page<SolicitudOcCapexResumenDTO>` (200 OK / 400 Bad Request / 403 Forbidden).
* **Modelo Relacional (DDL SQL):**
  * Consulta optimizada mediante join entre `solicitud_orden_compra`, `planobra`, `promotores`, `gerencia`, `subproyecto` y `empresa_colaboradora`.
  * Creación de índices compuestos para optimizar tiempos de respuesta $< 250\text{ ms}$: `idx_sol_oc_capex_filtro` sobre `(tipo_presupuesto, estado, fecha_creacion DESC)` e `idx_sol_oc_itemplan` sobre `(itemplan)`.
* **Observabilidad y Métricas:**
  * Métricas Micrometer: `http.server.requests` taggeadas con `uri=/api/v1/mas-despliegue/orden-compra/capex/consultar`.
  * Tracing distribuido OpenTelemetry con inyección de cabeceras W3C (`traceparent`).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-021 @smoke @happy_path
Scenario: Consulta general conforme con filtros combinados en bandeja de OC CAPEX
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read" está autenticado en HubLean
  And accede a la bandeja de gestión de Órdenes de Compra CAPEX
  When selecciona el estado "PENDIENTE", la gerencia "GERENCIA DE DESPLIEGUE" y pulsa "btnConsultar"
  Then el backend procesa la consulta relacional con paginación
  And despliega en "tblSolicitudesOcCapex" las solicitudes coincidentes con sus atributos completos
  And asigna a cada fila sus badges de estado y transacción correspondientes
  And habilita los botones de acción contextuales según la tipología y estado de la solicitud

@HU-MAS-021 @security @rbac @b2b
Scenario: Restricción de visibilidad para usuario con perfil exclusivo B2B
  Given el usuario autenticado posee el claim "custom:b2b_access == ONLY_B2B"
  When se inicializa la consola de gestión de OC CAPEX
  Then el control "cboPromotores" se fija automáticamente en el promotor B2B y permanece bloqueado
  And la grilla muestra exclusivamente registros pertenecientes al promotor B2B
  And ninguna solicitud corporativa estándar es visible ni consultable en la bandeja (RN-GLO-003)

@HU-MAS-021 @security @rbac @b2b
Scenario: Exclusión de datos de promotores B2B para usuario corporativo estándar
  Given el usuario autenticado posee el claim "custom:b2b_access == ALL_EXCEPT_B2B"
  When despliega las opciones del selector "cboPromotores"
  Then la opción del promotor B2B no está presente en la lista desplegable
  And al ejecutar la consulta, el backend excluye estrictamente cualquier registro vinculado al promotor B2B

@HU-MAS-021 @query @itemplan
Scenario: Búsqueda directa por código de Itemplan específico
  Given el operador ingresa un código de Itemplan existente ("26-4220000002") en "txtItemplan"
  When pulsa "btnConsultar" o presiona la tecla Enter
  Then el sistema recupera la solicitud vinculada a dicha obra
  And despliega en la grilla el código de solicitud, número de OC, Cesta, PEP 2 e importes financieros

@HU-MAS-021 @query @no_results
Scenario: Presentación de grilla ante consulta sin registros coincidentes
  Given el operador ingresa criterios de búsqueda que no corresponden a ninguna solicitud registrada
  When pulsa el botón "btnConsultar"
  Then la grilla "tblSolicitudesOcCapex" no despliega filas de datos
  And visualiza el mensaje informativo "No se encontraron solicitudes de Orden de Compra para los criterios ingresados." (MSG-MAS-ADM-011)

@HU-MAS-021 @alternative @reset
Scenario: Restablecimiento de filtros de búsqueda a valores predeterminados
  Given el analista ha configurado múltiples filtros en la bandeja
  When pulsa el botón "btnLimpiarFiltros"
  Then todos los controles de filtro se restablecen a su estado inicial
  And la grilla ejecuta automáticamente una nueva consulta con la configuración predeterminada
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 250\text{ ms}$ en $p95$ para consultas paginadas de 50 registros sobre un volumen de $100,000$ solicitudes.
* **Manejo de Errores y Seguridad:** Respeto estricto del estándar OAuth2 con Scope `mas_despliegue:orden_compra_capex:read`. Validación de claims ABAC para la segregación estricta de datos B2B.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-003`, `RN-GLO-001`, `RN-GLO-002`, `RN-GLO-003`), contratos OpenAPI formalizados y aislamiento estricto de Bounded Context.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

