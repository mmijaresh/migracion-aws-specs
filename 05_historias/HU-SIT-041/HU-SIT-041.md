---
id: HU-SIT-041
title: "Creación Individual y Múltiple Dinámica de Controladores"
epic: "Gestión de Catálogo Maestro de Controladores de Red Móvil"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-040
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-206
  - RN-SIT-212
  - RN-SIT-213
  - RN-SIT-214
  - RN-SIT-215
  - RN-SIT-216
  - RN-SIT-217
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-041 -- Creación Individual y Múltiple Dinámica de Controladores

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de despliegue móvil, planificador de red o administrador técnico de Sites Inventory que cuente con el permiso oficial **`Crear controladores`** (claim `sites:controllers:create`).
* **Quiero:** Registrar de forma individual o en lote múltiple dinámico nuevos controladores de red móvil (nodos BSC para 2G y RNC para 3G) mediante una ventana modal interactiva (`CREAR CONTROLADOR(ES)`), permitiendo adicionar hasta 50 filas con el botón `AGREGAR`, ingresar nombres con caracteres alfanuméricos, espacios, guiones medios y guiones bajos, y eliminar o limpiar filas de forma controlada.
* **Para:** Mantener actualizado y homologado el catálogo maestro nacional de controladores de telecomunicaciones, habilitando su inmediata disponibilidad para la sectorización y asignación técnica en celdas individuales y cargas masivas con garantía de persistencia atómica, unicidad estricta y trazabilidad de auditoría de usuario.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-206` [Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)]:**
  - El botón `CREAR CONTROLADOR` en la cabecera de la bandeja solo se renderiza si el usuario posee asignado el permiso explícito `Crear controladores` (código legacy 119, claim `sites:controllers:create`).
  - La invocación directa al endpoint de creación por usuarios no autorizados responde `HTTP 403 Forbidden` con el mensaje oficial `MSG-SIT-ERR-145`.
* **`RN-SIT-212` [Obligatoriedad y Limpieza del Nombre de Controlador en Creación]:**
  - Ninguna fila enviada al presionar `GUARDAR` puede tener el campo `Nombre controlador` vacío o compuesto únicamente por espacios en blanco.
  - El sistema ejecuta saneamiento automático de espacios marginales (`trim()`). Si se detecta alguna fila en blanco, detiene el envío, resalta el campo en rojo y emite `MSG-SIT-ERR-149`: *"El nombre del controlador es obligatorio."*.
* **`RN-SIT-213` [Cardinalidad Mínima, Límite de Lote y Gestión Dinámica de Filas en Modal]:**
  - El modal se inicializa con 1 fila vacía.
  - El botón `AGREGAR` inserta una nueva fila editable al final del listado hasta un tope máximo de **50 filas por lote / transacción** (`controladores.length <= 50`). Al alcanzar las 50 filas, el botón `AGREGAR` se deshabilita preventivamente en frontend.
  - Al presionar el botón de papelera existiendo 2 o más filas, dicha fila se remueve inmediatamente de la memoria del formulario sin alterar las demás.
  - **Comportamiento en Fila Única:** Si solo existe una fila en pantalla (`controladores.length == 1`), el botón de papelera permanece habilitado y al presionarlo **limpia el texto del input** dejándolo en blanco.
  - **Cierre Directo sin Confirmación:** Si el usuario pulsa el botón de cierre en cruz (`✕`) o hace clic fuera del modal (backdrop), la ventana modal se cierra de forma directa descartando los cambios sin requerir diálogo interactivo de confirmación (`MSG-SIT-CNF-008` queda descartado por definición funcional).
  - Cardinalidad mínima obligatoria: al menos un controlador válido (`controladores.length >= 1`).
* **`RN-SIT-214` [Unicidad Intra-Petición de Controladores en el Modal]:**
  - No se permite el ingreso de nombres repetidos dentro del mismo lote del modal.
  - El frontend compara los valores normalizados (`toUpperCase().trim()`); si identifica duplicidad, cancela el submit, resalta los campos afectados y emite `MSG-SIT-ERR-150`: *"No puede ingresar nombres de controladores duplicados en el mismo registro."*.
* **`RN-SIT-215` [Unicidad Global en Catálogo Maestro de Controladores]:**
  - El nombre del controlador debe ser único en el catálogo maestro (`tbl_controladores`).
  - La verificación es insensible a mayúsculas/minúsculas y espacios extremos (`LOWER(TRIM(nombre)) = LOWER(TRIM(:nombre))`).
  - Si colisiona con un registro existente (incluso inactivo), el backend responde `HTTP 409 Conflict` con `MSG-SIT-ERR-151`: *"El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema."*, manteniendo el modal abierto para corrección.
* **`RN-SIT-216` [Restricciones de Formato, Longitud y Sanitización de Nombres]:**
  - Longitud máxima de 50 caracteres (`VARCHAR(50)`).
  - Se admiten caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `Controlador prueba 1`).
  - El sistema sanitiza contra inyección SQL, HTML o comillas no autorizadas. Formato no válido responde con `MSG-SIT-ERR-153`.
* **`RN-SIT-217` [Atomicidad Transaccional, Auditoría de Usuario, Notificación y Refresco Reactivo]:**
  - La persistencia de múltiples controladores se procesa bajo una única transacción de base de datos relacional `@Transactional(rollbackFor = Exception.class)` (*all-or-nothing*).
  - El backend extrae el username o identificador del usuario autenticado desde el token JWT y lo persiste en la columna de auditoría `created_by` de cada registro.
  - Al completar el guardado exitoso (`HTTP 201 Created`), se despliega la notificación Toast superior `MSG-SIT-SUC-016` (*"Controlador(es) guardado exitosamente"*), el modal se cierra automáticamente y la grilla principal se refresca de inmediato incrementando el contador total (ej: de `Total 181` a `Total 183`).
  - Ante error inesperado, el modal permanece abierto preservando los datos y se muestra `MSG-SIT-ERR-152`.
* **`RN-SIT-005` [Segregación de Datos y Multitenancy Compartido]:**
  - Los controladores representan recursos compartidos en la red celular nacional para Telefónica e Integratel; su alta se rige estrictamente por RBAC.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere autoridad OAuth2/JWT `sites:controllers:create`. Validación mediante `@PreAuthorize("hasAuthority('sites:controllers:create')")`.
* **Endpoint API (OpenAPI 3.0 Contract):**
  * `POST /api/v1/controladores/batch` (201 Created, 400 Bad Request, 403 Forbidden, 409 Conflict, 500 Internal Server Error).
    - Request Body: `CrearControladoresBatchRequestDto` que contiene una lista de nombres con validación Jakarta (`@NotEmpty`, `@Size(min = 1, max = 50)`).
    - Response Body: `ControladoresBatchResponseDto` con la lista de controladores creados, cantidad persistida, usuario creador y timestamp UTC.
* **Persistencia Atómica (Aurora PostgreSQL 16 Serverless v2):**
  - Inserción por lotes (batch insert) sobre `cell_inventory.tbl_controladores` bajo `@Transactional`.
  - Persistencia obligatoria de `nombre`, `estado = 'ACTIVO'`, `created_by = :currentUser` y `created_at = CURRENT_TIMESTAMP`.
* **Event-Driven Architecture (Apache Kafka MSK):**
  - Tópico: `telecom.sites.cellinventory.controladores.v1`.
  - Evento publicado: `ControladoresCreadosBatchEvent` (payload con IDs generados, nombres creados, cantidad, usuario creador y timestamp).
* **Manejo de Cierre Directo (Angular 17+):**
  - El botón `✕` o clic fuera del modal descarta el estado reactivo del formulario directamente sin confirmación interactiva.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-041 @smoke @batch @happy_path
Scenario: Registro exitoso en lote de dos nuevos controladores con refresco reactivo de grilla
  Given el usuario autenticado cuenta con el permiso oficial "Crear controladores"
  And se encuentra en la pantalla de Controladores con "Total 181"
  When hace clic sobre el botón "CREAR CONTROLADOR"
  Then se despliega la ventana modal "CREAR CONTROLADOR(ES)" con una fila inicial editable
  When el usuario ingresa en la primera fila "Controlador prueba 1"
  And hace clic en el botón "AGREGAR"
  And ingresa en la segunda fila "controlador prueba 2"
  And presiona el botón "GUARDAR"
  Then el backend persiste atómicamente ambos registros con estado "ACTIVO" y auditoría created_by
  And publica el evento Kafka "ControladoresCreadosBatchEvent"
  And el sistema despliega el Toast de éxito "Controlador(es) guardado exitosamente" (MSG-SIT-SUC-016)
  And el modal se cierra automáticamente
  And la grilla principal se refresca mostrando ambos controladores en las primeras filas
  And el contador general de paginación se actualiza a "Total 183"

@HU-SIT-041 @validation @empty_row @negative
Scenario: Bloqueo preventivo al intentar guardar con campos vacíos o con solo espacios
  Given el usuario tiene abierto el modal "CREAR CONTROLADOR(ES)"
  When deja la fila en blanco y hace clic en el botón "GUARDAR"
  Then el sistema detiene el submit sin invocar al servidor
  And resalta el campo en rojo mostrando "El nombre del controlador es obligatorio." (MSG-SIT-ERR-149)

@HU-SIT-041 @validation @intra_uniqueness @negative
Scenario: Bloqueo preventivo al ingresar nombres duplicados en el mismo modal
  Given el usuario añade dos filas en el modal "CREAR CONTROLADOR(ES)"
  When ingresa "BSC01_LIM" en la primera fila y "bsc01_lim" en la segunda fila
  And presiona el botón "GUARDAR"
  Then el frontend detecta la colisión case-insensitive dentro del modal
  And cancela el envío mostrando "No puede ingresar nombres de controladores duplicados en el mismo registro." (MSG-SIT-ERR-150)
  And el modal permanece abierto conservando los datos

@HU-SIT-041 @validation @global_uniqueness @negative
Scenario: Rechazo por colisión con un controlador preexistente en base de datos
  Given que ya existe en el catálogo un controlador con nombre "BSC05HLV"
  And el usuario intenta registrar un nuevo controlador ingresando "bsc05hlv"
  When presiona el botón "GUARDAR"
  Then el backend detecta la duplicidad en base de datos y responde HTTP 409 Conflict
  And presenta el mensaje "El controlador 'bsc05hlv' ya se encuentra registrado en el sistema." (MSG-SIT-ERR-151)
  And el modal permanece abierto conservando la información para corrección

@HU-SIT-041 @ui @bulk_limit
Scenario: Deshabilitación del botón AGREGAR al alcanzar el límite de 50 filas
  Given el usuario tiene abierto el modal "CREAR CONTROLADOR(ES)"
  When adiciona filas mediante el botón "AGREGAR" hasta alcanzar 50 filas
  Then el botón "AGREGAR" se deshabilita visualmente impidiendo superar el límite de lote

@HU-SIT-041 @ui @trash_single_row
Scenario: Limpieza de texto al presionar papelera cuando solo existe una fila
  Given el usuario se encuentra con una única fila en el modal y ha escrito "CONTROLADOR_TEMP"
  When hace clic sobre el icono de papelera de dicha fila
  Then la fila no se elimina y el campo de texto se vacía quedando completamente en blanco

@HU-SIT-041 @ui @cancellation
Scenario: Cancelación directa del modal sin diálogo de confirmación
  Given el usuario ha ingresado datos en el modal
  When hace clic en el botón de cierre "✕" o en el fondo bloqueante
  Then el modal se cierra inmediatamente sin mostrar mensajes de confirmación
  And los datos ingresados se descartan sin alterar la base de datos

@HU-SIT-041 @security @rbac @negative
Scenario: Bloqueo de acción para usuario sin permiso de creación
  Given un usuario cuyo perfil no cuenta con el permiso "Crear controladores"
  Then el botón "CREAR CONTROLADOR" no se visualiza en la cabecera
  When intenta invocar directamente el endpoint "POST /api/v1/controladores/batch"
  Then el sistema responde HTTP 403 Forbidden
  And presenta el mensaje "No cuenta con los permisos necesarios para crear controladores." (MSG-SIT-ERR-145)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_listado_controladores.png` (Cabecera de la sección Controladores con el botón destacado `CREAR CONTROLADOR`).
* **Referencia Visual 02:** `assets/modal_crear_controlador.png` (Modal inicial vacío `CREAR CONTROLADOR(ES)` con subtítulo Controladores, botón AGREGAR, fila única con label `Nombre controlador` y botón papelera).
* **Referencia Visual 03:** `assets/modal_crear_controlador_2.png` (Modal con dos filas agregadas y diligenciadas: `Controlador prueba 1` y `controlador prueba 2`).
* **Referencia Visual 04:** `assets/crear_controlador_guardado_satisfactorio.png` (Toast de éxito `Controlador(es) guardado exitosamente`, modal cerrado y grilla con registros nuevos y contador `Total 183`).

