---
id: HU-SIT-010
title: "Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual"
epic: "Gestión y Consulta Individual de Códigos Únicos"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-038
  - RN-SIT-063
  - RN-SIT-064
  - RN-SIT-065
  - RN-SIT-066
  - RN-SIT-067
  - RN-SIT-068
  - RN-SIT-069
  - RN-SIT-070
  - RN-SIT-071
  - RN-SIT-083
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-010 -- Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Operaciones, Implementador, Reubicador, Administrador) que posean el permiso "Editar codigos unicos similares" (`RN-SIT-070`) según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Operaciones`, `Implementador`, `Reubicador` o `Administrador` que posea la capacidad oficial `"Editar codigos unicos similares"` (`RN-SIT-070`).
* **Quiero:** Vincular uno o varios códigos únicos similares a un código único durante la edición individual y definir cuál de ellos actúa como el código principal rector que rige sobre el grupo, o desvincular un código preexistente con confirmación interactiva.
* **Para:** Eliminar discrepancias operativas, evitar duplicidades de inventario y asegurar que solo el código principal concentre el estado activo y el tráfico operativo, dejando a los homónimos o secundarios en estado inactivo e inoperativo de forma controlada y automatizada.

## 2. Reglas de Negocio (RN)
* `RN-SIT-002` [Validación]: El estado de un sitio se descompone en `Estado Global` (Activo/Inactivo) y `Operatividad Global` (Operativo/Inoperativo). Ambos son gobernados en cascada al designar un código rector.
* `RN-SIT-005` [Seguridad]: El usuario debe poseer sesión válida y pertenecer a un perfil autorizado para consultar y editar el inventario de sitios.
* `RN-SIT-027` [Seguridad]: Evalúa el permiso `Editar código único` para desplegar el modal de edición de atributos en la grilla `/uniquecodes`.
* `RN-SIT-038` [Validación]: En clusters taxonómicos de códigos similares, la potestad de revertir una baja de sitio queda reservada exclusivamente al nodo principal (`MSG-SIT-ERR-023`).
* `RN-SIT-063` [Bloqueante]: En el selector múltiple de similares, el sistema no permite bajo ninguna circunstancia seleccionar el mismo código único actualmente en edición (autorreferencia prohibida). Si se fuerza, emite `MSG-SIT-ERR-062`.
* `RN-SIT-064` [Bloqueante]: Un código único solo puede pertenecer a un único grupo de similares. El selector filtra códigos agrupados. Si colisiona, rechaza con `MSG-SIT-ERR-061`.
* `RN-SIT-065` [Transición]: Un grupo de similares solo puede tener un único código principal activo a la vez (`parent = true`). Al marcar Principal, asume la jefatura rectora del cluster de forma atómica.
* `RN-SIT-066` [Transición / Cascada]: Al guardar un código marcado como Principal, los demás códigos del grupo pasan de forma automática a `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`. Previo a persistir, exige confirmación modal `MSG-SIT-CNF-003`.
* `RN-SIT-067` [Operativa]: Un gestor puede acceder a la edición individual de un código secundario y modificar su estado u operatividad sin desvincularlo del grupo de similares.
* `RN-SIT-068` [Transaccional]: La relación de similares es bidireccional, recíproca y atómica. Al persistir el grupo, todos los miembros reflejan la asociación y reconocen al código principal designado.
* `RN-SIT-069` [Presentación]: En grilla y fichas de detalle, el Código Principal se resalta con badge azul sólido (`badge-primary`), mientras que los Códigos Secundarios se visualizan con badge outline neutro de fondo transparente (`badge-outline`).
* `RN-SIT-070` [Seguridad / RBAC]: Requiere el permiso específico `Editar codigos unicos similares` (`sites:uniquecodes:edit-similar`). Sin este permiso, los controles permanecen ocultos o en solo lectura (`MSG-SIT-ERR-009`).
* `RN-SIT-071` [Bloqueante]: Si el switch "Codigo único similar" está activo (`ON`), es mandatorio seleccionar al menos un código en el multiselect. De lo contrario, bloquea con `MSG-SIT-ERR-063`.
* `RN-SIT-083` [Poka-Yoke / Bloqueante]: Si un código asociado a un cluster apaga el switch "Codigo único similar" (`OFF`), el sistema exige confirmación interactiva mediante modal `MSG-SIT-CNF-005` antes de desvincularlo. Si cancela, el toggle regresa a `ON`. Al persistir, el backend desvincula el código atómicamente y emite notificación de éxito (`MSG-SIT-SUC-001`).
* `RN-GLO-002` [Seguridad]: Auditoría inmutable de cambios (usuario, timestamp, IP, valores anteriores y nuevos).

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol `DESPLIEGUE_MOVIL_GESTOR` o `HOMOLOGACION_ACCESOS_GESTOR` y scope JWT `sites:uniquecodes:edit-similar` y `sites:uniquecodes:write`.
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/sitios/{codigoUnico}/similares/disponibles` -> Sugerencias predictivas filtradas excluyendo al sitio actual (`RN-SIT-063`) y a códigos en clusters preexistentes (`RN-SIT-064`). (200 OK: `List<SitioSimilarSugerenciaDto>`).
  * `PUT /api/v1/sitios/{codigoUnico}/similares` -> Persistencia transaccional del cluster, asignación de nodo principal y cascada de inactividad/inoperatividad sobre secundarios (`RN-SIT-065`, `RN-SIT-066`, `RN-SIT-068`). (200 OK: `MSG-SIT-SUC-001` o `MSG-SIT-SUC-004`).
  * `DELETE /api/v1/sitios/{codigoUnico}/similares` -> Desvinculación atómica del código respecto al cluster asociado (`RN-SIT-083`). (200 OK: `MSG-SIT-SUC-001`).
* **Modelo Relacional (Aurora PostgreSQL DDL):**
  * Tablas impactadas: `sitios` (campos `estado_global`, `operatividad_global`), `sitio_similares_grupo` (cluster maestro `id_grupo`, `fecha_creacion`), `sitio_similares_miembros` (`id_grupo`, `codigo_unico`, `es_principal`, `fecha_vinculacion`), `sitios_auditoria_log`.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.uniquecodes.eventos.v1`.
  * Evento: `com.telecom.sites.ClusterSimilaresActualizadoEvent` (notifica a O&M, Inventario de Red y OSS sobre la reasignación de principalidad y códigos secundarios inactivados).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-010 @smoke @happy_path
Scenario: Vinculación exitosa de códigos similares designando código actual como Principal
  Given el usuario "calvarado" con rol "DESPLIEGUE_MOVIL_GESTOR" y permiso "Editar codigos unicos similares" tiene sesión activa
  And se encuentra editando el código único "LI07400" en la pestaña "Resumen"
  When activa el switch "Codigo único similar" a "ON"
  And activa el switch "Principal" a "ON"
  And busca y selecciona en el selector múltiple el código secundario "LI07399"
  And presiona el botón "GUARDAR"
  Then el sistema despliega el diálogo modal de confirmación "MSG-SIT-CNF-003"
  When el usuario confirma la acción en el modal
  Then el sistema persiste la agrupación de forma atómica en base de datos
  And actualiza el estado global de "LI07399" a "Inactivo" y operatividad a "Inoperativo"
  And cierra el modal de edición y emite el Toast "MSG-SIT-SUC-001"
  And en la grilla principal "LI07400" muestra badge azul sólido y "LI07399" muestra badge outline neutro

@HU-SIT-010 @negative @anti_autorreferencia
Scenario: Bloqueo de auto-vinculación del código único en edición
  Given el usuario se encuentra editando el código único "LI07400" con switch "Codigo único similar" en "ON"
  When tipea "LI07400" en el buscador predictivo de códigos similares
  Then el sistema no incluye "LI07400" en las sugerencias del desplegable
  And si se intenta forzar la inclusión mediante inyección de payload
  Then el backend rechaza la solicitud con HTTP 400 Bad Request y mensaje "MSG-SIT-ERR-062"

@HU-SIT-010 @negative @anti_colision
Scenario: Bloqueo de selección de código único perteneciente a otro cluster
  Given el código único "LI00010" ya pertenece a otro grupo de códigos similares activo
  When el usuario edita el código "LI07400" y busca "LI00010" en el multiselect
  Then el sistema filtra a "LI00010" de la lista de sugerencias disponibles
  And si se envía en el request de guardado, el backend bloquea la transacción con código "MSG-SIT-ERR-061"

@HU-SIT-010 @poka_yoke @desvinculacion
Scenario: Alerta preventiva y desvinculación explícita de código de un cluster preexistente
  Given el código único "LI07399" se encuentra actualmente vinculado como similar de "LI07400"
  When el usuario edita "LI07399" y cambia el switch "Codigo único similar" a "OFF"
  Then el sistema intercepta la acción y despliega el diálogo modal interactivo "MSG-SIT-CNF-005"
  When el usuario presiona "Cancelar"
  Then el switch permanece en "ON" y la vinculación se mantiene inalterada
  When el usuario presiona "Confirmar"
  Then el switch cambia a "OFF", se ocultan los selectores dependientes
  When el usuario presiona "GUARDAR"
  Then el backend desvincula atómicamente a "LI07399" del grupo y emite el Toast "MSG-SIT-SUC-001"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta en autocompletado predictivo $< 150\text{ ms}$ en $p95$ con debounce en frontend de $300\text{ ms}$. Persistencia transaccional de cluster con cascada de inactividad $< 250\text{ ms}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend (JUnit 5 / Mockito) y frontend (Karma / Jasmine) $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio `RN-SIT-063` a `RN-SIT-071` y `RN-SIT-083` consolidadas en glosario, endpoints REST especificados con validación OpenAPI, DDL relacional con llaves foráneas e índices de búsqueda, contratos de eventos Kafka diseñados.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas satisfactoriamente, análisis estático SonarQube sin incidencias críticas/bloqueantes, políticas de seguridad RBAC validadas con token JWT, sincronización bidireccional certificada en staging.
