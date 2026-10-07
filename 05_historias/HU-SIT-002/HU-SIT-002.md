---
id: HU-SIT-002
title: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-SIT-002 -- Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 (`Operaciones`, `Administrador`, `Planning`, `Legal`, `Implementador`, `Contratista (EECC)`) con capacidad oficial `"Visualizar Codigo Unico"` según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Operaciones`, `Administrador`, `Planning`, `Legal`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"`
* **Quiero:** Acceder a la ficha de información detallada de una estación específica desde la grilla de Códigos Únicos mediante la acción "Ver Detalle", navegando de forma reactiva entre las pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades
* **Para:** Auditar y validar los atributos técnicos maestros, especificaciones del soporte estructural, condiciones contractuales e historial de intervenciones del sitio en modo solo lectura, garantizando la integridad de la información antes de planificar intervenciones u órdenes de trabajo

## 2. Reglas de Negocio (RN)
* `RN-SIT-005` [Bloqueante / Seguridad]: Segregación y confidencialidad por empresa. Si el usuario pertenece a una empresa colaboradora o contratista externo, el acceso a la ficha de detalle se valida contra la titularidad de infraestructura del sitio; de pertenecer a otra empresa, se restringe el acceso con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`). En la pestaña Actividades, la visualización de la sección 'Documentos' exige adicionalmente la capacidad `Ver Documentos`.
* `RN-SIT-009` [Validación]: Existencia de Código Único en consulta. Si el código único especificado en el parámetro de ruta de la URL no existe en el inventario o se encuentra inactivo sin autorización, el sistema bloquea la carga de la ficha, emite el mensaje de error `MSG-SIT-ERR-004` ("Sitio no encontrado") y permite retornar a la grilla general.
* `RN-SIT-010` [Comportamiento Frontend]: Navegación reactiva y persistencia de contexto por pestañas. El intercambio entre las cuatro pestañas (Información Básica, Torre, Propietario y Actividades) se ejecuta asíncronamente en cliente sin recargar la página completa, conservando en memoria el contexto del sitio consultado.
* `RN-SIT-011` [Auditoría / Seguridad]: Auditoría de consulta de ficha técnica. Todo acceso a la ficha técnica registra traza de auditoría con identificador de usuario, timestamp, IP y código consultado.
* `RN-GLO-002` [Seguridad]: Prerrequisito de autenticación JWT y rol activo para el consumo de la API de consulta de detalle.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol con scope `sites_inventory:sites:read`. Para la subsección documental en Actividades se valida el scope `sites_inventory:documents:read`. Extracción del `companyId` del token JWT para verificar titularidad si el rol es de contratista.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/sitios/{codigoUnico}` -> Retorna la ficha técnica completa consolidada (`200 OK` con `SitioDetalleDTO`), `400 Bad Request` (`MSG-ERR-012`), `403 Forbidden` (`MSG-SIT-ERR-009`), `404 Not Found` (`MSG-SIT-ERR-004`), `500 Internal Server Error` (`MSG-SIT-ERR-002`).
  * `GET /api/v1/sitios/{codigoUnico}/actividades` -> Consulta asíncrona de bitácora de intervenciones del sitio (`200 OK` con lista de actividades o lista vacía con `MSG-SIT-INF-003`).
* **Modelo Relacional (DDL SQL):**
  * Tablas consultadas: `sitios`, `torres_sitio`, `propietarios_sitio`, `actividades_sitio`, `empresas`.
  * Índices relacionales: `idx_sitios_codigo_unico` en `sitios(codigo_unico)`, `idx_torres_sitio_id` en `torres_sitio(sitio_id)`, `idx_propietarios_sitio_id` en `propietarios_sitio(sitio_id)`.
* **Eventos Asíncronos / Observabilidad:**
  * Publicación de evento de auditoría en Kafka: tópico `telecom.auditoria.operaciones.v1` con payload `ConsultaDetalleSitioEvent`.
  * Métrica Micrometer: `sites.detail.latency` etiquetada por código de departamento.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-SIT-002 @smoke @happy_path
Scenario: Acceso exitoso a la ficha de detalle de un sitio desde la grilla
  Given el usuario con permiso "Visualizar Codigo Unico" se encuentra en la grilla de Códigos Únicos
  When hace clic en la acción "Ver Detalle" de la fila correspondiente al sitio "TU00112"
  Then el sistema navega a la ruta "/uniquecodes/TU00112"
  And presenta la pestaña "Información Básica" activa por defecto mostrando Estado "ACTIVO" y Operatividad "OPERATIVO"
  And todos los campos de información general, ubicación y fechas se despliegan en modo solo lectura

@HU-SIT-002 @happy_path
Scenario: Navegación reactiva entre pestañas de detalle sin recarga de página
  Given el usuario visualiza la ficha técnica del sitio "TU00112" en la pestaña "Información Básica"
  When hace clic en la pestaña "Torre"
  Then la interfaz conmuta reactivamente a la vista estructural mostrando tipo de torre "Autosoportada" y altura "30.00" metros
  And no se produce una recarga completa del navegador (SPA)
  When hace clic en la pestaña "Propietario"
  Then visualiza las 6 subsecciones contractuales con sus razones sociales y vigencias en modo solo lectura

@HU-SIT-002 @security @validation
Scenario: Restricción de acceso a documentos en pestaña Actividades por falta de permiso
  Given el usuario autenticado cuenta con el permiso "Visualizar Codigo Unico" pero no tiene asignado el permiso "Ver Documentos"
  When navega a la pestaña "Actividades" de la ficha técnica
  Then la sección "Registro de actividades" muestra el indicador "Sin datos registrados."
  And la subsección "Documentos" bloquea el visor de archivos y muestra el mensaje de restricción "Usted no tiene permisos para ver esta sección"

@HU-SIT-002 @negative @validation
Scenario: Intento de consulta de un código único inexistente
  Given el usuario ingresa directamente por URL a "/uniquecodes/COD_INEXISTENTE"
  When el frontend solicita la información al microservicio backend
  Then el backend responde con código HTTP 404 Not Found
  And la interfaz despliega el mensaje de error controlado "MSG-SIT-ERR-004"
  And muestra un enlace de retorno seguro a la grilla general de Códigos Únicos

@HU-SIT-002 @security @negative
Scenario: Bloqueo de consulta de sitio ajeno a la empresa colaboradora
  Given un usuario de la contrata "EECC_SUR" intenta consultar el detalle del sitio "TU00112" cuyo titular es "TDP"
  When se ejecuta la petición GET al backend
  Then el servicio intercepta el identificador de empresa del token JWT
  And rechaza la solicitud retornando HTTP 403 Forbidden con el mensaje "MSG-SIT-ERR-009"

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta de consulta de detalle $< 250\text{ ms}$ en $p95$. Renderizado reactivo de cambio de pestaña en frontend $< 50\text{ ms}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y componentes Angular $\ge 85\%$.
* **DoR Checklist:** Reglas `RN-SIT-005`, `RN-SIT-009`, `RN-SIT-010`, `RN-SIT-011` y `RN-GLO-002` formalizadas en glosario; catálogo de mensajes `MSG-SIT` validado; capturas de referencia As-Is inspeccionadas para las 4 pestañas; contratos OpenAPI y esquema relacional estructurados.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas en verde; verificación de no-edición (solo lectura estricto) en interfaz; control de acceso RBAC por claims de JWT verificado; SonarQube sin fallos bloqueantes; PR aprobado y desplegado en Staging.
