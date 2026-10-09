---
id: HU-SIT-011
title: "Edición Individual de Código Único para Asociación de Reubicación de Sitio"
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
  - RN-SIT-072
  - RN-SIT-073
  - RN-SIT-074
  - RN-SIT-075
  - RN-SIT-076
  - RN-SIT-077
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

# HU-SIT-011 -- Edición Individual de Código Único para Asociación de Reubicación de Sitio

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Reubicador, Administrador) con capacidades "Editar Codigo Unico" y "Editar Codigo Unico Anterior" (`Edit Codigo anterior` — `RN-SIT-077`) según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Reubicador` o `Administrador` que cuente con las capacidades oficiales `Editar Codigo Unico` y `Editar Codigo Unico Anterior` (`Edit Codigo anterior` — `RN-SIT-077`).
* **Quiero:** Marcar un código único receptor como una reubicación desde el formulario de edición individual y asociarle mediante búsqueda predictiva el código único del sitio anterior que está siendo reemplazado.
* **Para:** Garantizar la trazabilidad del traslado y sustitución física de la infraestructura, asegurando que el código original pase automáticamente a estado Inactivo e Inoperativo, y que ambos sitios mantengan referencia cruzada en sus fichas técnicas sin duplicidad de inventario activo.

## 2. Reglas de Negocio (RN)
* `RN-SIT-002` [Validación]: El Estado Global puede ser `Activo`/`Inactivo` y la Operatividad Global `Operativo`/`Inoperativo`.
* `RN-SIT-005` [Seguridad]: El usuario debe poseer una sesión válida y pertenecer a un perfil autorizado para acceder y modificar el inventario de sitios.
* `RN-SIT-027` [Seguridad]: Evalúa el permiso `Editar Codigo Unico` para habilitar el modal de edición de atributos en `/uniquecodes`.
* `RN-SIT-072` [Bloqueante / Condicional]: El selector `Código unico (Anterior)` es de visibilidad condicional estricta: visible y obligatorio solo si el switch `Reubicación = ON`. Si se apaga (`OFF`), el selector se oculta y limpia. Si se intenta guardar en `ON` sin valor, bloquea con `MSG-SIT-ERR-064`.
* `RN-SIT-073` [Bloqueante]: Búsqueda sensitiva predictiva sobre inventario. Prohíbe terminantemente seleccionar como código anterior al mismo código en edición (anti-autorreferencia circular). Bloquea con `MSG-SIT-ERR-065`.
* `RN-SIT-074` [Bloqueante]: Un código único no puede ser seleccionado como sitio anterior si ya se encuentra registrado como anterior en otra reubicación del inventario (anti-colisión). Bloquea con `MSG-SIT-ERR-066`.
* `RN-SIT-075` [Transición / Cascada]: Al guardar en el receptor, el código anterior pasa atómica y síncronamente a `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`. Rollback total si falla con `MSG-SIT-ERR-067`. Previo a persistir, exige confirmación modal `MSG-SIT-CNF-004`.
* `RN-SIT-076` [Presentación]: En la ficha técnica y formulario del código anterior, se expone sobre el switch `Reubicación` el microtexto fijo: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"` (`MSG-SIT-INF-007`). El switch queda en `OFF` y bloqueado.
* `RN-SIT-077` [Seguridad / RBAC]: Requiere rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador`, y permisos `Editar Codigo Unico` (`sites:uniquecodes:write`) y `Editar Codigo Unico Anterior` (`sites:uniquecodes:edit-anterior`). Rechaza con HTTP 403 y `MSG-SIT-ERR-009` si carece de ellos.
* `RN-GLO-002` [Seguridad]: Registro inmutable de auditoría transaccional de reubicación con usuario, timestamp y valores cruzados.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere scopes JWT `sites:uniquecodes:write` y `sites:uniquecodes:edit-anterior`.
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/sitios/{codigoReceptor}/reubicacion/candidatos-anteriores` -> Búsqueda predictiva con filtros anti-autorreferencia (`RN-SIT-073`) y anti-colisión (`RN-SIT-074`). (200 OK: `List<SitioCandidatoAnteriorDto>`).
  * `PUT /api/v1/sitios/{codigoReceptor}/reubicacion` -> Persistencia transaccional de la relación, enlace cruzado bidireccional y cascada de inactividad/inoperatividad sobre el sitio anterior (`RN-SIT-075`). (200 OK: `MSG-SIT-SUC-005`).
* **Modelo Relacional (Aurora PostgreSQL DDL):**
  * Modificación sobre tabla `sitios`: columnas `codigo_unico_anterior VARCHAR(10) REFERENCES sitios(codigo_unico)` y `codigo_unico_reubicado VARCHAR(10) REFERENCES sitios(codigo_unico)`.
  * Restricción de unicidad: `uq_sitios_codigo_anterior` para garantizar `RN-SIT-074`.
  * Restricción CHECK anti-autorreferencia: `chk_sitios_no_autoreubicacion` (`codigo_unico != codigo_unico_anterior`).
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.uniquecodes.eventos.v1`.
  * Evento: `com.telecom.sites.SitioReubicacionAsociadaEvent` (notifica a OSS, NOC y Plan de Obras el cese operativo del sitio anterior y la asunción de cobertura del sitio receptor).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-011 @smoke @happy_path
Scenario: Asociación exitosa de reubicación de sitio con cascada de inactividad sobre el anterior
  Given el usuario "calvarado" con rol "DESPLIEGUE_MOVIL_GESTOR" y permiso "Editar Codigo Unico Anterior" tiene sesión activa
  And se encuentra editando el código único receptor "UC00254" en la pestaña "Resumen"
  When activa el switch "Reubicación" a "ON"
  Then el sistema despliega reactivamente el campo selector "Código unico (Anterior)"
  When el usuario escribe "uc00253" y selecciona "UC00253" de las sugerencias
  And presiona el botón "GUARDAR"
  Then el sistema despliega el diálogo modal de confirmación con "MSG-SIT-CNF-004"
  When el usuario pulsa "Confirmar" en el modal
  Then el sistema guarda transaccionalmente la reubicación en base de datos
  And actualiza el código anterior "UC00253" a "Estado Global = Inactivo" y "Operatividad Global = Inoperativo"
  And asocia en "UC00253" la traza "codigo_unico_reubicado = UC00254"
  And emite la notificación Toast "MSG-SIT-SUC-005"
  And en la ficha de "UC00253" se renderiza el microtexto fijo "Codigo único reubicado en: UC00254"

@HU-SIT-011 @negative @anti_autorreferencia
Scenario: Bloqueo de auto-selección del código receptor como código anterior
  Given el usuario se encuentra editando el código receptor "UC00254" con switch "Reubicación" en "ON"
  When escribe "UC00254" en el selector predictivo de código anterior
  Then el sistema no incluye a "UC00254" en las sugerencias del desplegable
  And si se fuerza la inclusión mediante inyección de payload
  Then el backend rechaza la solicitud con HTTP 400 Bad Request y mensaje "MSG-SIT-ERR-065"

@HU-SIT-011 @negative @anti_colision
Scenario: Bloqueo de selección de un código que ya fue reubicado como sitio anterior
  Given el código único "UC00100" ya fue asociado previamente como sitio anterior de "UC00101"
  When el usuario edita el código "UC00254" y busca "UC00100" en el selector de código anterior
  Then el sistema filtra a "UC00100" de las opciones sugeridas
  And si se envía en el guardado, el backend bloquea la transacción con "MSG-SIT-ERR-066"

@HU-SIT-011 @validation @selector_vacio
Scenario: Intento de guardado con switch Reubicación activo y selector de código anterior vacío
  Given el usuario edita el código receptor "UC00254"
  When activa el switch "Reubicación" a "ON"
  And deja el selector "Código unico (Anterior)" vacío
  And presiona el botón "GUARDAR"
  Then el sistema no abre el diálogo de confirmación ni persiste los datos
  And resalta el campo selector en rojo mostrando "MSG-SIT-ERR-064"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta en autocompletado predictivo $< 120\text{ ms}$ en $p95$ con debounce en frontend de $300\text{ ms}$. Persistencia atómica de reubicación y cascada $< 200\text{ ms}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio `RN-SIT-072` a `RN-SIT-077` consolidadas en catálogo oficial, endpoints REST OpenAPI validados, DDL con restricciones de clave foránea y unicidad revisado, contrato de evento Kafka definido.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas satisfactoriamente, análisis estático SonarQube con Quality Gate en verde (0 vulnerabilidades), pruebas de integración con Testcontainers verificando rollback integral ante caídas, validación RBAC certificada.
