---
id: HU-SIT-042
title: "Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular"
epic: "Gestión de Catálogo Maestro de Controladores de Red Móvil"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-040
  - HU-SIT-041
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-206
  - RN-SIT-216
  - RN-SIT-218
  - RN-SIT-219
  - RN-SIT-220
  - RN-SIT-221
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-042 -- Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de despliegue móvil, planificador de red o administrador técnico de Sites Inventory que cuente con el permiso oficial **`Editar controladores`** (claim `sites:controllers:edit`).
* **Quiero:** Seleccionar un controlador existente desde el listado maestro de controladores de red móvil y modificar su denominación descriptiva mediante una ventana modal interactiva (`Editar controlador`), permitiendo corregir el texto con caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`), y descartar los cambios en memoria de forma directa al cerrar.
* **Para:** Corregir errores tipográficos, normalizar nomenclaturas ante cambios de topología o vendor (nodos BSC para 2G y RNC para 3G), y mantener actualizado y homologado el catálogo maestro nacional de controladores de telecomunicaciones sin romper la integridad referencial de las celdas asociadas, garantizando persistencia atómica, unicidad estricta y trazabilidad de auditoría de usuario.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-206` [Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)]:**
  - La opción `Editar controlador` dentro del menú flotante de acciones de fila (`⋮`) solo se renderiza activa si el usuario posee asignado el permiso explícito `Editar controladores` (código legacy 118, claim `sites:controllers:edit`).
  - Si el usuario no cuenta con dicho permiso, la opción se oculta de la interfaz. La invocación directa al endpoint de actualización por usuarios no autorizados responde `HTTP 403 Forbidden` con el mensaje oficial `MSG-SIT-ERR-146`.
* **`RN-SIT-216` [Restricciones de Formato, Longitud y Sanitización de Nombres de Controladores]:**
  - La denominación del controlador admite un máximo de 50 caracteres (`VARCHAR(50)`).
  - Se autoriza el uso de caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1`).
  - El sistema sanitiza contra secuencias de inyección SQL, etiquetas HTML o comillas no autorizadas. Si excede la longitud permitida o contiene caracteres inválidos, se emite `MSG-SIT-ERR-153`.
* **`RN-SIT-218` [Obligatoriedad, Limpieza y Descarte Directo de Nombre en Edición]:**
  - El campo `Nombre controlador` dentro del modal no puede ser nulo, quedar vacío ni componerse exclusivamente por espacios en blanco.
  - El sistema ejecuta saneamiento automático de espacios marginales (`trim()`). Si se detecta el campo en blanco al intentar presionar `Guardar`, detiene el envío, resalta el campo en rojo y emite `MSG-SIT-ERR-149`: *"El nombre del controlador es obligatorio."*.
  - **Cierre Directo sin Confirmación:** Si el usuario pulsa el botón de cierre en cruz (`✕`), la tecla `Escape` o hace clic fuera del modal (backdrop), la ventana modal se cierra de forma directa descartando los cambios en memoria sin solicitar confirmación interactiva (`MSG-SIT-CNF-009` queda formalmente descartado por definición funcional).
* **`RN-SIT-219` [Validación de Unicidad en Modificación Excluyendo Registro Propio]:**
  - El nombre modificado no debe existir previamente en otro registro del catálogo maestro (evaluación insensible a mayúsculas/minúsculas y normalizada con trim).
  - La consulta de validación excluye expresamente el identificador propio del controlador en edición (`WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(:nuevoNombre)) AND id_controlador <> :idControlador`).
  - **Tolerancia a Sin Cambios:** Si el usuario guarda manteniendo la misma denominación (o solo ajustó espacios marginales), el sistema no genera error de colisión y completa la operación normalmente.
  - **Momento de Evaluación On-Submit:** La validación de unicidad en base de datos se evalúa exclusivamente al presionar el botón `Guardar` (on-submit), sin requerir validación asíncrona preventiva en tiempo real ni debounce en `onBlur`. Si colisiona con otro registro, el backend responde `HTTP 409 Conflict` con `MSG-SIT-ERR-151`: *"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."*.
* **`RN-SIT-220` [Integridad Referencial y Preservación de Clave Primaria en Edición]:**
  - La edición actualiza exclusivamente el atributo descriptivo `nombre` del controlador en la tabla maestra, permaneciendo estrictamente inalterable la clave primaria (`id_controlador`).
  - Todas las relaciones de clave foránea existentes hacia las tablas de celdas (`cell_inventory`), sectores, portadoras y estaciones se mantienen intactas, reflejando la nueva denominación de forma inmediata en todas las consultas relacionales del sistema.
* **`RN-SIT-221` [Persistencia, Auditoría, Cierre Automático y Refresco Reactivo en Edición]:**
  - Al presionar `Guardar` con datos válidos, el botón entra en estado deshabilitado y despliega un indicador transitorio con el texto *"Cargando..."* (`MSG-SIT-INF-023`).
  - El backend actualiza la marca temporal `updated_at` (`CURRENT_TIMESTAMP`) y extrae el identificador o username del usuario autenticado desde el token JWT para persistirlo en `updated_by`.
  - Al completarse exitosamente la persistencia (`HTTP 200 OK`):
    * Se despliega la notificación Toast superior central `MSG-SIT-SUC-017`: *"Controlador guardado exitosamente"*.
    * La ventana modal se cierra de forma automática.
    * La tabla principal de controladores actualiza reactivamente la celda de la fila modificada sin recargar la página completa (`window.location.reload()` prohibido) y manteniendo la página actual del paginador.
  - Si ocurre un fallo de base de datos o timeout (`HTTP 500`), el modal permanece abierto preservando el texto digitado y se emite `MSG-SIT-ERR-154`.
* **`RN-SIT-005` [Segregación de Datos y Multitenancy Compartido]:**
  - Los controladores representan recursos compartidos en la red celular nacional para Telefónica e Integratel; su edición se rige estrictamente por permisos RBAC.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere autoridad OAuth2/JWT `sites:controllers:edit`. Validación en backend mediante `@PreAuthorize("hasAuthority('sites:controllers:edit')")`.
* **Endpoint API (OpenAPI 3.0 Contract):**
  * `PUT /api/v1/controladores/{id}` (200 OK, 400 Bad Request, 403 Forbidden, 404 Not Found, 409 Conflict, 500 Internal Server Error).
    - Path Parameter: `id` (Long, ID inmutable del controlador).
    - Request Body: `ActualizarControladorRequestDto` (`nombre` con validación `@NotBlank`, `@Size(max = 50)`, `@Pattern(regexp = "^[a-zA-Z0-9_/\\-\\s]{1,50}$")`).
    - Response Body: `ControladorResponseDto` (`idControlador`, `nombre`, `estado`, `updatedBy`, `updatedAt`).
* **Persistencia Atómica (Aurora PostgreSQL 16 Serverless v2):**
  - Actualización atómica sobre `cell_inventory.tbl_controladores` bajo `@Transactional(rollbackFor = Exception.class)`.
  - Sentencia de verificación: `SELECT EXISTS (SELECT 1 FROM cell_inventory.tbl_controladores WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(:nombre)) AND id_controlador <> :id)`.
  - Sentencia de actualización: `UPDATE cell_inventory.tbl_controladores SET nombre = :nombre, updated_by = :currentUser, updated_at = CURRENT_TIMESTAMP WHERE id_controlador = :id`.
* **Event-Driven Architecture (Apache Kafka MSK):**
  - Tópico: `telecom.sites.cellinventory.controladores.v1`.
  - Evento publicado: `ControladorActualizadoEvent` (payload con `idControlador`, `nombreAnterior`, `nombreNuevo`, `updatedBy`, `timestamp`). Clave de partición: `idControlador`.
* **Frontend Reactivo (Angular 17+):**
  - Formulario reactivo `FormGroup` con control `nombre` inicializado con el valor de la fila.
  - Descarte directo en memoria sin confirmación al hacer clic en `✕`, backdrop o pulsar tecla `Escape`.
  - Refresco puntual del elemento en el DataSource de la grilla sin emitir nueva petición HTTP de listado general ni alterar la paginación activa.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-042 @smoke @edit @happy_path
Scenario: Edición exitosa de la denominación de un controlador con refresco reactivo
  Given el usuario autenticado cuenta con el permiso oficial "Editar controladores"
  And se encuentra en la pantalla de Controladores visualizando la fila del controlador "BSC05HLV"
  When hace clic sobre el menú de acciones de la fila "⋮"
  And selecciona la opción "Editar controlador"
  Then se despliega la ventana modal "Editar controlador" con el campo "Nombre controlador" precargado con "BSC05HLV"
  When el usuario modifica el texto ingresando "BSC05_HLV_MOD"
  And presiona el botón "Guardar"
  Then el botón entra en estado deshabilitado mostrando "Cargando..." (MSG-SIT-INF-023)
  And el backend actualiza el registro con el nuevo nombre y auditoría updated_by desde el token JWT
  And publica el evento Kafka "ControladorActualizadoEvent"
  And el sistema despliega el Toast de éxito "Controlador guardado exitosamente" (MSG-SIT-SUC-017)
  And el modal se cierra automáticamente
  And la grilla principal actualiza reactivamente el nombre a "BSC05_HLV_MOD" en la misma fila sin recargar la página

@HU-SIT-042 @edit @no_change @happy_path
Scenario: Guardado sin cambios nominales permitiendo completar la operación
  Given el usuario abre el modal de edición para el controlador "BSC05HLV"
  When mantiene el mismo nombre "BSC05HLV" sin modificaciones
  And presiona el botón "Guardar"
  Then el backend verifica la unicidad excluyendo el propio identificador
  And la operación concluye exitosamente desplegando "Controlador guardado exitosamente" (MSG-SIT-SUC-017)
  And el modal se cierra automáticamente

@HU-SIT-042 @validation @empty_field @negative
Scenario: Bloqueo preventivo al intentar guardar con el campo vacío o con solo espacios
  Given el usuario tiene abierto el modal "Editar controlador"
  When borra el texto del campo "Nombre controlador" y presiona "Guardar"
  Then el sistema detiene el submit sin invocar al servidor
  And resalta el campo en rojo mostrando "El nombre del controlador es obligatorio." (MSG-SIT-ERR-149)
  And el modal permanece abierto conservando el foco

@HU-SIT-042 @validation @duplicate_name @negative
Scenario: Rechazo por colisión con el nombre de otro controlador preexistente
  Given que existe en el catálogo otro controlador registrado con el nombre "BSC09HLV"
  And el usuario está editando el controlador "BSC05HLV"
  When modifica el nombre ingresando "bsc09hlv"
  And presiona el botón "Guardar"
  Then el backend detecta la colisión case-insensitive excluyendo el ID propio
  And responde HTTP 409 Conflict con el mensaje "Ya existe un controlador registrado con el nombre 'bsc09hlv'." (MSG-SIT-ERR-151)
  And el modal permanece abierto conservando los datos digitados para su corrección

@HU-SIT-042 @validation @invalid_format @negative
Scenario: Bloqueo al ingresar caracteres no permitidos o exceder 50 caracteres
  Given el usuario está editando un controlador
  When ingresa un nombre con caracteres prohibidos "BSC#01?TEST" o superior a 50 caracteres
  And presiona el botón "Guardar"
  Then el sistema detiene el envío mostrando "El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)." (MSG-SIT-ERR-153)

@HU-SIT-042 @ui @cancellation
Scenario: Cancelación directa del modal sin diálogo de confirmación interactivo
  Given el usuario ha modificado el texto en el modal de edición
  When hace clic en el botón de cierre "✕", presiona la tecla Escape o hace clic fuera del modal
  Then el modal se cierra de inmediato sin desplegar diálogos de confirmación
  And los cambios no guardados se descartan en memoria sin alterar el catálogo

@HU-SIT-042 @security @rbac @negative
Scenario: Ocultamiento de la opción y bloqueo por falta de permiso de edición
  Given un usuario cuyo perfil no cuenta con el permiso "Editar controladores"
  When despliega el menú de acciones "⋮" de cualquier fila
  Then la opción "Editar controlador" no se visualiza en el menú contextual
  When intenta invocar directamente el endpoint "PUT /api/v1/controladores/5"
  Then el sistema responde HTTP 403 Forbidden con el mensaje "No cuenta con los permisos necesarios para editar controladores." (MSG-SIT-ERR-146)
```

---

## 5. Matriz de Trazabilidad y Calidad

| Elemento Funcional / Técnico | Identificador Oficial | Implementación en Solución |
| :--- | :--- | :--- |
| **Control de Acceso RBAC** | `RN-SIT-206` / `MSG-SIT-ERR-146` | Permiso ID 118, claim JWT `sites:controllers:edit`, bloqueo HTTP 403. |
| **Formato y Longitud** | `RN-SIT-216` / `MSG-SIT-ERR-153` | Alfanuméricos, espacios, guiones medios, guiones bajos y barras (`/`), máx 50 chars. |
| **Obligatoriedad y Descarte**| `RN-SIT-218` / `MSG-SIT-ERR-149` | Validación no vacío tras trim, cierre directo por ✕ / Escape sin confirmación. |
| **Unicidad Excluyendo Propio**| `RN-SIT-219` / `MSG-SIT-ERR-151` | Evaluación on-submit excluyendo ID actual, case-insensitive, HTTP 409 Conflict. |
| **Integridad Referencial** | `RN-SIT-220` | Clave primaria inmutable, FKs de celdas y sectores preservadas al 100%. |
| **Persistencia y Refresco** | `RN-SIT-221` / `MSG-SIT-SUC-017` | Toast de éxito, cierre de modal, refresco puntual de fila sin reload total. |
| **Evidencia Visual 01** | `assets/vista_listado_controladores.png` | Bandeja maestra de controladores As-Is con registros y paginador Total 181. |
| **Evidencia Visual 02** | `assets/vista_listado_controladores_con_boton_acciones_desplegado.png` | Popover con botón de tres puntos `⋮` y opción `✏️ Editar controlador`. |

