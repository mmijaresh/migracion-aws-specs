---
id: HU-SIT-033
title: "Edición Individual de Parámetros de Celda en Cell Inventory"
epic: "Gestión y Consulta Individual de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-089
  - RN-SIT-161
  - RN-SIT-162
  - RN-SIT-163
  - RN-SIT-164
  - RN-SIT-165
  - RN-SIT-166
  - RN-SIT-167
status: Validado_Funcional
priority: High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
---

# HU-SIT-033 -- Edición Individual de Parámetros de Celda en Cell Inventory

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Editor de Celdas (usuario interno de Integratel / Telefónica / TDP con rol operativo o técnico de Radiofrecuencia que posea el permiso explícito asignado `Editar celdas` / scope `sites:cells:write` en Sites Inventory).
* **Quiero:** Acceder a la opción de edición individual desde la grilla principal de Cell Inventory (`HU-SIT-013`), abrir una ventana modal interactiva con la información técnica y de configuración actual precargada de la celda seleccionada, modificar uno, varios o todos sus atributos (operativos, radioeléctricos, de equipamiento y cableado), y confirmar el guardado atómico mediante un diálogo de confirmación interactivo.
* **Para:** Mantener actualizado el inventario técnico de las celdas de la red celular corporativa ante optimizaciones de cobertura, cambios de hardware o mantenimiento correctivo, garantizando la integridad de datos con los catálogos maestros y el Código Único del sitio portante, preservando la trazabilidad histórica inmutable sin afectar a otras celdas del nodo ni degradar el servicio.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-005` [Seguridad y Segregación por Empresa - Bloqueante]:**
  - Los gestores globales de Telefónica / Integratel tienen acceso irrestricto a la gestión de inventario a nivel nacional.
  - Las empresas colaboradoras (contratistas, proveedores y torreras externas) **no tienen permisos ni accesos para editar celdas bajo ninguna circunstancia** (ni de forma individual ni masiva), sin importar la titularidad del sitio portante. Su capacidad de edición se circunscribe estrictamente a información original cargada por ellos en procesos específicos como Búsqueda & Saneamiento.
* **`RN-SIT-089` [Navegación Contextual y Mecanismo Poka-Yoke de UI]:**
  - En la grilla de Cell Inventory (`HU-SIT-013`), la opción *"Editar celda"* dentro del menú contextual de fila (`⋮`) solo se renderiza activa si el usuario cuenta en su sesión con el permiso explícito `Editar celdas` (`RN-SIT-161`).
  - Para usuarios sin permiso, la opción se oculta de la interfaz, previniendo aperturas infructuosas y bloqueos tardíos al intentar guardar.
* **`RN-SIT-161` [Control de Acceso y Autorización RBAC en Backend - Bloqueante]:**
  - La invocación del endpoint de actualización individual (`PUT /api/v1/celdas/{codigoCelda}`) exige el claim de autorización `sites:cells:write` (Permission ID legacy: `Editar celdas`).
  - Si un usuario no autorizado intenta enviar la petición directamente a la API, el microservicio bloquea la solicitud respondiendo `HTTP 403 Forbidden` con el mensaje oficial `MSG-SIT-ERR-114`: *"No cuenta con los permisos necesarios para modificar esta celda."*.
* **`RN-SIT-162` [Integridad Referencial con Código Único Mandatoria]:**
  - Toda celda debe encontrarse vinculada unívocamente a un Código Único de sitio válido y activo en el catálogo maestro de emplazamientos físicos.
  - Si el Código Único seleccionado no existe o se encuentra inactivo/baja, el sistema rechaza el guardado con `HTTP 422 Unprocessable Entity` y el mensaje `MSG-SIT-ERR-117`: *"El código único o catálogo seleccionado no se encuentra activo en el inventario."*.
* **`RN-SIT-163` [Validación Estricta contra Catálogos Maestros Homologados]:**
  - Los valores seleccionados en los campos de lista desplegable (`Banda Frecuencia`, `Número Portadora`, `Tecnología`, `Subtipo EBC`, `Modelo Antena`, `Modelo Equipo`, `Modelo Jumper`, `Controlador`) deben coincidir estrictamente con los catálogos técnicos vigentes de Cell Inventory.
  - Si un valor no coincide con el catálogo activo, la validación se detiene y emite `MSG-SIT-ERR-117`.
* **`RN-SIT-164` [Validación de Formatos, Tipos de Datos y Rangos Operativos RF]:**
  - `Azimuth`: Valor numérico entero o decimal en rango angular estricto de `[0 a 360]` grados. Fuera de este rango emite `MSG-SIT-ERR-118`: *"El valor de Azimut debe encontrarse en el rango de 0 a 360 grados."*.
  - `Tilt Mecánico` y `Tilt Eléctrico`: Numérico decimal en rango operativo permitido `[-999.99 a 999.99]`.
  - `Potencia`: Numérico decimal en Watts o dBm en rango `[-999.99 a 999.99]`.
  - `Altura Antena`: Numérico decimal estrictamente mayor a `0.00` metros.
  - `Pérdida Conector`: Numérico decimal en rango `[-999.99 a 999.99]` dB.
  - `Longitud Jumper`: Numérico entero mayor o igual a `0` metros.
  - `Sector Físico`: Numérico entero positivo mayor a `0`.
  - Discrepancias de tipo numérico emiten `MSG-SIT-ERR-116`: *"El valor ingresado en {nombre_campo} debe ser un valor numérico válido."*.
* **`RN-SIT-165` [Obligatoriedad Condicionada por Tecnología y Atributos Opcionales]:**
  - **Obligatoriedad por Tecnología:**
    * Para tecnología `LTE`: Mandatorio ingresar `Enode B`, `Eutran`, `Cell ID` y `Lac Tac`.
    * Para tecnología `UMTS`: Mandatorio ingresar `Número Portadora` y `Cell ID`.
    * Para tecnología `GSM`: Mandatorio ingresar `Cell ID` y `Lac Tac`.
    * Para tecnología `NR` (5G): Mandatorio ingresar `Cell ID` y `Eutran`.
  - **Flexibilidad Homologada (Campos Opcionales en todas las tecnologías):**
    * `Controlador`: Campo opcional en todas las tecnologías (GSM, UMTS, LTE, NR). Admite valor nulo o vacío; cuenta con botón de deselección `(X)` en la interfaz.
    * `Sector Lógico`: Campo opcional en todas las tecnologías. Admite valor nulo o vacío; no existe relación de dependencia estricta con el número colocado en los sectores físicos.
  - Si falta algún campo obligatorio condicionado por la tecnología seleccionada, el formulario resalta los campos afectados y emite `MSG-SIT-ERR-115`: *"Los campos marcados con asterisco (*) son obligatorios. Por favor verifique la información."*.
* **`RN-SIT-166` [Validación Temporal de Fecha de Creación]:**
  - El campo `Fecha Creación` debe cumplir la sintaxis estándar de calendario peruano `DD/MM/YYYY`.
  - No se permite ingresar fechas futuras que excedan la fecha actual del sistema.
* **`RN-SIT-167` [Atomicidad Transaccional, Confirmación y Refresco Reactivo]:**
  - **Confirmación Interactiva Previa:** Al hacer clic en el botón `GUARDAR` (el cual permanece habilitado permitiendo modificar 1, varios o todos los datos) y superar las validaciones locales de frontend, el sistema despliega obligatoriamente el diálogo modal de confirmación `MSG-SIT-CNF-011`: *"¿Está seguro de que desea guardar los cambios de la celda {codigo_celda}?"*.
  - **Atomicidad Backend:** La actualización se ejecuta bajo una única transacción de base de datos relacional `@Transactional(rollbackFor = Exception.class)`. Si alguna regla falla, se aplica rollback total.
  - **Notificación y Cierre:** Tras confirmarse el guardado (`HTTP 200 OK`), se despliega una notificación flotante (toast) con fondo blanco, bordes verdes y checkmark verde con el mensaje oficial `MSG-SIT-SUC-012`: *"La celda se ha actualizado correctamente."*, la modal se cierra automáticamente y la grilla de celdas refresca reactivamente la fila modificada sin recarga de página.
  - **Trazabilidad de Cambios:** El microservicio registra automáticamente el evento de auditoría en la tabla `auditoria_celdas`, almacenando la instantánea de valores antiguos, valores nuevos, usuario autenticado (`updated_by` desde JWT) y fecha/hora exacta.
  - **Descarte de Modificaciones:** Si el usuario pulsa el botón de cierre `(X)`, hace clic en el backdrop o presiona la tecla `Esc` habiendo modificado datos sin guardar (formulario en estado *dirty*), se despliega el diálogo de confirmación preventiva `MSG-SIT-CNF-001`: *"¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario."*.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere token OAuth2/JWT Bearer emitido por el Identity Provider corporativo (Cognito / Keycloak) con scope `sites:cells:write`. El usuario debe poseer perfil interno corporativo (exclusión total de roles `EECC`).
* **Microservicio Target:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `GET /api/v1/celdas/{codigoCelda}` -> Recupera el detalle completo de los 26 parámetros de la celda para precarga del formulario modal.
    * Respuestas: `HTTP 200 OK`, `HTTP 403 Forbidden` (`MSG-SIT-ERR-114`), `HTTP 404 Not Found` (`MSG-SIT-ERR-070`).
  * `PUT /api/v1/celdas/{codigoCelda}` -> Procesa la actualización atómica de los parámetros de la celda.
    * Respuestas: `HTTP 200 OK` (`MSG-SIT-SUC-012`), `HTTP 400 Bad Request` (`MSG-SIT-ERR-115`, `MSG-SIT-ERR-116`, `MSG-SIT-ERR-118`), `HTTP 403 Forbidden` (`MSG-SIT-ERR-114`), `HTTP 404 Not Found` (`MSG-SIT-ERR-070`), `HTTP 422 Unprocessable Entity` (`MSG-SIT-ERR-117`), `HTTP 500 Internal Server Error`.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla impactada principal: `celdas` (actualiza columnas de radiofrecuencia, hardware, cableado, estado operativo, `updated_by` y `updated_at`).
  * Tabla de auditoría: `auditoria_celdas` (registra fila inmutable con `codigo_celda`, `usuario_modificador`, `tipo_evento: ACTUALIZACION`, `valores_anteriores: JSONB`, `valores_nuevos: JSONB`, `fecha_modificacion: CURRENT_TIMESTAMP`).
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.eventos.v1`.
  * Evento: `com.telecom.sites.CeldaActualizadaEvent` (publica el identificador de celda, código único, usuario responsable y delta de parámetros modificados para sincronización con sistemas satélites y GIS).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-033 @smoke @happy_path @edicion_celda
Scenario: Actualización individual exitosa de parámetros de celda con confirmación
  Given el usuario autenticado con rol interno "OPERACIONES_RF" y permiso "Editar celdas" se encuentra en la grilla de Cell Inventory
  When hace clic en el botón de opciones contextuales (⋮) de la celda "C000193381"
  And selecciona la opción "Editar celda"
  Then el sistema abre la ventana modal con el título "EDITAR CELDA C000193381"
  And precarga los 26 valores vigentes de la celda en sus respectivos campos
  When el usuario modifica el campo "Azimuth" al valor "225"
  And cambia el campo "Potencia" al valor "45.00"
  And presiona el botón "GUARDAR"
  Then el frontend valida los datos en pantalla
  And despliega el diálogo modal de confirmación con el mensaje "MSG-SIT-CNF-011"
  When el usuario confirma la acción presionando "Aceptar" en el diálogo
  Then el backend procesa la actualización atómica bajo la transacción de base de datos
  And retorna status HTTP 200 OK con payload de confirmación
  And el sistema despliega el toast superior con el mensaje "MSG-SIT-SUC-012" ("La celda se ha actualizado correctamente.")
  And la ventana modal se cierra automáticamente
  And la fila de la celda "C000193381" en la grilla principal actualiza sus valores reactivamente sin recargar la página

@HU-SIT-033 @security @bloqueo_contratistas_eecc
Scenario: Bloqueo de edición de celdas para usuarios de empresas colaboradoras (EECC)
  Given un usuario autenticado pertenece a una Empresa Colaboradora o contratista externo
  When visualiza la grilla de Cell Inventory
  Then el menú contextual (⋮) de cualquier fila no renderiza la opción "Editar celda" (Poka-Yoke de UI)
  When el usuario intenta despachar directamente un request HTTP "PUT /api/v1/celdas/C000193381" hacia el backend
  Then el microservicio intercepta el token JWT
  And bloquea la operación con status HTTP 403 Forbidden
  And emite el mensaje de error "MSG-SIT-ERR-114" ("No cuenta con los permisos necesarios para modificar esta celda.")

@HU-SIT-033 @validation @azimuth_fuera_de_rango
Scenario: Validación de límite operativo angular en campo Azimuth
  Given el usuario tiene abierta la modal de edición para la celda "C000193381"
  When ingresa el valor "365" en el campo "Azimuth"
  And presiona el botón "GUARDAR"
  Then el sistema cancela el envío de la petición
  And resalta el campo "Azimuth" con contorno de error
  And muestra el mensaje de validación "MSG-SIT-ERR-118" ("El valor de Azimut debe encontrarse en el rango de 0 a 360 grados.")
  And el modal de confirmación "MSG-SIT-CNF-011" no se despliega

@HU-SIT-033 @validation @campos_opcionales_controlador_sector_logico
Scenario: Persistencia exitosa con campos opcionales Controlador y Sector Lógico en blanco
  Given el usuario edita la celda "C000193381" con tecnología "LTE"
  When pulsa el botón de borrado (X) en el selector "Controlador" dejándolo vacío
  And borra el contenido del campo "Sector Lógico" dejándolo nulo
  And presiona el botón "GUARDAR"
  Then el formulario valida que dichos campos son opcionales según RN-SIT-165
  And despliega el diálogo modal de confirmación "MSG-SIT-CNF-011"
  When el usuario pulsa "Aceptar"
  Then el backend persiste la celda correctamente con valores nulos en controlador y sector lógico

@HU-SIT-033 @ux @confirmacion_descarte_cambios_dirty
Scenario: Alerta preventiva al intentar cerrar el modal con cambios sin guardar
  Given el usuario tiene abierta la modal de edición de celda
  When modifica el valor del campo "Tilt Eléctrico" de "6.70" a "8.00"
  And presiona la tecla "Escape" o hace clic sobre el backdrop exterior
  Then el sistema intercepta el cierre preventivamente al detectar estado sucio (dirty)
  And despliega el diálogo interactivo con el mensaje "MSG-SIT-CNF-001" ("¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario.")
  When el usuario selecciona "Cancelar" en dicho diálogo
  Then el diálogo se cierra y la modal de edición permanece abierta preservando el valor modificado
```

---

## 5. Requisitos No Funcionales, DoR y DoD

### 5.1 Requisitos No Funcionales (RNF)
* **Rendimiento:** El endpoint `PUT /api/v1/celdas/{codigoCelda}` debe responder en un percentil $P_{95} \le 350\text{ ms}$ bajo una carga concurrente normal de ingenieros de red.
* **Seguridad:** Autenticación mandatoria vía JWT OAuth2 validando claim de permisos `sites:cells:write`. Auditoría inmutable de todas las mutaciones con IP, usuario y deltas JSON.
* **Usabilidad:** Formulario estructurado en 4 fieldsets semánticos con navegación por teclado accesible (tecla Tab, Esc, Enter). Feedback reactivo y prevención de errores mediante Poka-Yoke.

### 5.2 Definición de Preparado (Definition of Ready - DoR)
* [x] Borrador funcional traspasado, auditado y cerrado al 100% por el analista funcional (`04_borradores/HU-SIT-033/HU-SIT-033-input.md`).
* [x] Reglas de negocio catalogadas y consistentes en `01_glosario/reglas_negocio/sites_inventory.md` (`RN-SIT-161` a `RN-SIT-167`).
* [x] Mensajes oficiales asignados en `01_glosario/dominios/sites_inventory.md` (`MSG-SIT-SUC-012`, `MSG-SIT-CNF-001`, `MSG-SIT-CNF-011`, `MSG-SIT-ERR-114` a `118`).
* [x] Evidencias visuales As-Is disponibles en `05_historias/HU-SIT-033/assets/`.

### 5.3 Definición de Terminado (Definition of Done - DoD)
* [ ] Especificación técnica con contratos OpenAPI y DTOs revisada y aprobada por Arquitectura.
* [ ] Pruebas unitarias en Spring Boot con cobertura mínima de código $\ge 85\%$.
* [ ] Pruebas de integración para escenarios de transaccionalidad atómica y control de errores HTTP.
* [ ] Escenarios BDD Gherkin automatizados en Cypress / Cucumber.
* [ ] Verificación de cumplimiento de lineamientos de API Governance y CoE Seguridad.

