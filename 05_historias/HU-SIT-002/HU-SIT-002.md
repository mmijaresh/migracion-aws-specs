---
id: HU-SIT-002
title: Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Sites Inventory
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
status: DoR_Ready
priority: Medium
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-SIT-002 -- Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Implementación / Gestor de Operaciones autenticado
* **Quiero:** Acceder a la información detallada de un sitio específico a partir de la grilla de Códigos Únicos mediante la opción "Ver Detalle", navegando de forma reactiva entre sus pestañas de Información Básica, Torre, Propietario / Infraestructura y Actividades
* **Para:** Consultar, auditar y validar los atributos técnicos maestros, datos del soporte estructural e historial de intervenciones y documentos del sitio en modo solo lectura, garantizando la integridad de los datos sin riesgo de alteración accidental antes de emitir órdenes de trabajo o aprobaciones de mantenimiento

## 2. Reglas de Negocio (RN)
* `RN-SIT-005` [Seguridad / Control de Acceso]: Permisos de Acceso, Segregación y Confidencialidad por Empresa. El usuario debe contar con rol activo y permisos de lectura sobre el inventario (`Sites Inventory`). Los contratistas externos y colaboradores solo pueden consultar sitios donde su empresa figure como propietaria de infraestructura o contrata asignada.
* `RN-SIT-009` [Bloqueante / Integridad]: Validación de Existencia de Código Único en Consulta. Si el parámetro de ruta en la URL no existe en el inventario o se encuentra dado de baja definitiva sin registro histórico disponible, el sistema bloquea la carga, emite el mensaje `MSG-SIT-ERR-004` y ofrece el retorno al listado general.
* `RN-SIT-024` [Comportamiento UI / Estado Reactivo]: Navegación Reactiva y Persistencia de Contexto por Pestañas. La alternancia entre las pestañas de la ficha técnica (Información Básica, Torre, Propietario, Actividades) se realiza sin recargar la página completa (SPA), manteniendo en memoria el contexto del sitio consultado.
* `RN-SIT-025` [Auditoría / Trazabilidad]: Auditoría de Acceso y Consulta de Ficha Técnica. Todo acceso y visualización de la ficha técnica de un sitio se registra en la bitácora de auditoría interna (usuario, timestamp UTC, IP origen, código consultado y pestañas visualizadas) para fines de gobernanza corporativa.
* `RN-SIT-026` [Seguridad / Control Documental]: Autorización de Sección Documental en Pestaña Actividades. En la pestaña 'Actividades', la subsección 'Registro de actividades' opera como visor de solo lectura mostrando el estado `MSG-SIT-INF-003` ("Sin datos registrados.") al no contar con eventos asociados. La subsección 'Documentos' valida la capacidad RBAC `Ver Documentos`; si el usuario no la posee, el sistema bloquea el área y despliega `MSG-SIT-WRN-001` ("Usted no tiene permisos para ver esta sección").

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol `ROLE_SITE_INVENTORY_VIEWER`, `ROLE_SITE_INVENTORY_ADMIN` o `ROLE_CONTRATISTA` con scope `sites_inventory:sites:read`. Extracción automática del `companyId` del token JWT para aplicar la restricción de segregación empresarial (`RN-SIT-005`). Para la sección documental en la pestaña de actividades, se evalúa el scope complementario `sites_inventory:documents:read` (`RN-SIT-026`).
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/sitios/{codigoUnico}` -> Retorna `200 OK` con el agregado técnico del sitio (datos maestros, ubicación, soporte estructural y titularidad), `404 Not Found` (`MSG-SIT-ERR-004`) si el sitio no existe, o `403 Forbidden` (`MSG-ERR-001`) si el contratista intenta consultar un sitio fuera de su jurisdicción.
  * `GET /api/v1/sitios/{codigoUnico}/actividades` -> Retorna `200 OK` con el resumen de actividades del sitio (lista vacía con señal informativa `MSG-SIT-INF-003` en el estado As-Is) y la metadata de disponibilidad documental sujeta a permisos.
* **Modelo Relacional (DDL SQL):**
  * Tablas involucradas: `sitios` (cabecera maestra), `torres_sitio` (especificaciones estructurales), `infraestructuras_sitio` (titularidad y servicios) y `auditorias_consulta_sitio` (trazabilidad de accesos).
  * Índices: `idx_sitios_codigo_unico` (Unique).
* **Eventos Asíncronos / Observabilidad:**
  * Operación síncrona de lectura protegida. Registro asíncrono de eventos de auditoría mediante log estructurado y publicación opcional a tópico Kafka `sites-audit-events`. Trazabilidad distribuida mediante cabecera HTTP `X-Correlation-Id`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-002 @smoke @happy_path
Scenario: Consulta exitosa de ficha técnica de sitio desde grilla de Códigos Únicos
  Given el usuario con rol "ROLE_SITE_INVENTORY_VIEWER" se encuentra en la grilla de Códigos Únicos
  When despliega el menú de acciones de la fila correspondiente al sitio "AR00863"
  And selecciona la opción "Ver Detalle"
  Then el sistema navega a la ruta "/uniquecodes/AR00863"
  And muestra la pestaña "Información Básica" activa con los datos maestros del sitio en modo solo lectura
  And los campos Código Único "AR00863", Nombre Estación "OCONA_REEM", Estado Global "ACTIVO" y Operatividad "OPERATIVO" están visibles

@HU-SIT-002 @tabs @navigation
Scenario: Navegación reactiva entre pestañas de la ficha técnica sin recarga de página
  Given el usuario se encuentra visualizando la ficha técnica del sitio "AR00863"
  When hace clic en la pestaña "Torre"
  Then el sistema despliega el tipo de torre "Autosoportada", altura "30.00 m" y titularidad "Propiedad Integratel" sin recargar la página
  When hace clic en la pestaña "Propietario"
  Then visualiza al Propietario del Servicio "TDP" y Propietario de Infraestructura "INTEGRATEL"
  When hace clic en la pestaña "Actividades"
  Then visualiza el contenedor "Registro de actividades" con el mensaje informativo "Sin datos registrados."
  And la sección "Documentos" evalúa los permisos del usuario sin recargar la página completa

@HU-SIT-002 @security @documentos
Scenario: Restricción de acceso al contenedor Documentos por falta de permisos RBAC
  Given el usuario autenticado no cuenta con el permiso "Ver Documentos"
  When ingresa a la pestaña "Actividades" de la ficha técnica
  Then la sección "Registro de actividades" muestra el mensaje "Sin datos registrados."
  And la sección "Documentos" muestra el mensaje "Usted no tiene permisos para ver esta sección"

@HU-SIT-002 @negative @not_found
Scenario: Intento de consulta de un Código Único inexistente
  Given el usuario autenticado ingresa directamente a la ruta "/uniquecodes/SITIO_INEXISTENTE"
  When el sistema valida la existencia del código en la base de datos
  Then el backend retorna el código de respuesta HTTP 404 Not Found
  And la interfaz despliega el mensaje de error "El sitio con Código Único SITIO_INEXISTENTE no existe o no se encuentra disponible en el inventario."
  And presenta un enlace para volver a la grilla general de Códigos Únicos

@HU-SIT-002 @security @segregation
Scenario: Restricción de acceso a sitio de empresa no autorizada para usuario contratista
  Given un usuario autenticado con rol "ROLE_CONTRATISTA" de la empresa "CONTRATA_NORTE"
  When intenta acceder a la ficha técnica del sitio "AR00863" cuya infraestructura pertenece a "INTEGRATEL"
  Then el backend responde con código HTTP 403 Forbidden
  And la interfaz bloquea el acceso mostrando mensaje de error de permisos no concedidos
```

## 5. Trazabilidad y Dependencias
* **Macroproceso / Flujo:** Sites Inventory / Gestión de Inventario de Sitios Físicos (`02_contexto/flujos/sites_inventory/`).
* **Prerrequisito Funcional:** `HU-SIT-001` (Consulta y Listado de Códigos Únicos en Grilla).
* **Dependencias Cross-Domain:** `usuarios` (Autenticación JWT, validación de roles y claim `companyId`).
* **Estado:** Listo para Desarrollo (DoR cumplido).

