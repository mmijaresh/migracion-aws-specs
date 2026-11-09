---
id: HU-SIT-038
title: "Creación Individual de Modelos de Antenas con Frecuencias Técnicas"
epic: "Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-037
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-190
  - RN-SIT-191
  - RN-SIT-192
  - RN-SIT-193
  - RN-SIT-194
  - RN-SIT-195
  - RN-SIT-196
status: Validado_Funcional
priority: High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-038 -- Creación Individual de Modelos de Antenas con Frecuencias Técnicas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, ingeniero de radiofrecuencia (RF), planificador de red o administrador técnico de Sites Inventory que posea en su perfil el permiso oficial **`Crear Modelo Antenas`** (claim `sites:antenna-models:create`).
* **Quiero:** Registrar un nuevo modelo de antena en el catálogo maestro mediante un formulario modal interactivo (`CREAR MODELO DE ANTENA`), capturando sus datos generales (denominación técnica, proveedor homologado y tipología) y configurando de forma dinámica una o múltiples filas de frecuencias técnicas (frecuencia inferior y superior en MHz, apertura de haz vertical y horizontal en grados sexagesimales, y ganancias mínima y máxima en dBi).
* **Para:** Mantener homologado y actualizado el inventario nacional de modelos de antena para su inmediata asignación en celdas y sectores móviles, permitiendo el cálculo automatizado en backend de parámetros de radiación (PIRE, ganancia y haz) requeridos por el MTC y los planes de expansión de cobertura celular, con validación atómica y prevención de duplicados.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-190` [Control de Acceso y Autorización RBAC para Creación de Modelos]:**
  - La acción de creación exige que el token JWT del usuario contenga el permiso oficial `Crear Modelo Antenas` (ID: 109, claim `sites:antenna-models:create`).
  - Aplica indistintamente a personal interno de Telefónica/Integratel y a colaboradores externos (`EECC`/contratistas) autorizados cuyo perfil disponga de este privilegio.
  - Si el usuario carece del permiso, el botón `CREAR MODELO ANTENA` no se renderiza en la cabecera; invocaciones directas al endpoint responden con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-139`.
* **`RN-SIT-191` [Obligatoriedad y Restricciones de Atributos Generales]:**
  - Los campos generales `Nombre`, `Proveedor` y `Tipo` son obligatorios.
  - `Nombre`: Máximo 100 caracteres alfanuméricos. Si queda vacío al intentar guardar, resalta en rojo con `MSG-SIT-ERR-130`: *"El nombre es requerido"*.
  - `Proveedor`: Selección obligatoria entre los 25 fabricantes homologados. Si no se selecciona, resalta en rojo con `MSG-SIT-ERR-131`: *"El proveedor es requerido"*.
  - `Tipo`: Selección obligatoria entre las 6 tipologías homologadas. Si no se selecciona, resalta en rojo con `MSG-SIT-ERR-132`: *"El tipo es requerido"*.
* **`RN-SIT-192` [Cardinalidad Mínima y Dinamismo de Filas de Frecuencia]:**
  - Todo modelo de antena debe contener al menos una fila de frecuencia técnica completa (`frecuencias.length >= 1`).
  - Al abrir el modal, se presenta automáticamente una primera fila vacía editable.
  - El botón `AGREGAR` añade una nueva fila al final del arreglo sin borrar los datos previos.
  - El botón de papelera elimina la fila correspondiente. Si solo existe 1 fila en el formulario, el botón de papelera permanece deshabilitado (Poka-Yoke) para impedir dejar el modelo sin frecuencias (`MSG-SIT-ERR-134`).
* **`RN-SIT-193` [Formato y Precisión de Parámetros de Radiofrecuencia]:**
  - Los 6 parámetros numéricos por fila (`Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi`, `Ganancia Máxima dBi`) son mandatorios y aceptan valores numéricos positivos con hasta 5 decimales.
  - Si algún campo queda vacío o contiene caracteres inválidos, se resalta en rojo con `MSG-SIT-ERR-133`: *"Ingrese un valor numérico válido"*.
  - Se permite explícitamente ingresar el valor `0` en las ganancias dBi para representar ganancias mínimas no especificadas o nulas.
* **`RN-SIT-194` [Consistencia Lógica y Validación Preventiva de Rangos RF]:**
  - Regla física de frecuencias: `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior` (`frecuencia_superior > frecuencia_inferior`). En caso de inconsistencia, resalta con `MSG-SIT-ERR-135`.
  - Regla directiva de ganancias: `Ganancia Máxima dBi` debe ser mayor o igual que `Ganancia Mínima dBi` (`ganancia_maxima_dbi >= ganancia_minima_dbi`). En caso de inconsistencia, resalta con `MSG-SIT-ERR-136`.
  - **Bloqueo Preventivo en Frontend:** Todas las validaciones de obligatoriedad y consistencia física se ejecutan en cliente de forma síncrona al hacer clic en `GUARDAR`, bloqueando el envío si existen errores.
* **`RN-SIT-195` [Unicidad de Denominación de Modelo (On-Submit)]:**
  - El `Nombre` del modelo debe ser unívoco en el catálogo maestro (`tbl_modelo_antenas`).
  - La verificación de unicidad es insensible a mayúsculas/minúsculas (case-insensitive) y aplica eliminación de espacios marginales (`trim()`).
  - **Evaluación On-Submit:** La validación de unicidad se evalúa exclusivamente al hacer clic sobre el botón `GUARDAR`. Si ya existe un modelo con dicho nombre, el backend responde `HTTP 409 Conflict` con `MSG-SIT-ERR-137`, conservando los datos en el modal para su corrección.
* **`RN-SIT-196` [Atomicidad Transaccional, Notificación y Refresco]:**
  - La persistencia en base de datos es atómica (`@Transactional`): registra la cabecera en `tbl_modelo_antenas` y sus $N$ frecuencias hijas en `tbl_modelo_antena_frecuencias` en una única transacción. Ante cualquier error, ejecuta rollback total.
  - Tras la persistencia exitosa, el backend retorna `HTTP 201 Created`. El frontend emite una notificación Toast superior de éxito `MSG-SIT-SUC-014` (*"Modelo de antena guardado con éxito"*), cierra el modal automáticamente y refresca la grilla principal mostrando el nuevo modelo en la primera posición (`created_at DESC`).
* **`RN-SIT-005` [Segregación de Datos y Multitenancy Compartido]:**
  - El catálogo de modelos de antena es un recurso nacional compartido entre Telefónica e Integratel; la creación queda gobernada por el permiso RBAC `Crear Modelo Antenas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere claim OAuth2/JWT `sites:antenna-models:create` (Permission ID: `Crear Modelo Antenas`). Validación mediante `@PreAuthorize("hasAuthority('sites:antenna-models:create')")`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/antenas/modelos` (201 Created, 400 Bad Request, 403 Forbidden, 409 Conflict, 500 Internal Server Error).
    - Request Body: `CrearModeloAntenaRequestDto` con validaciones Jakarta `@NotBlank`, `@NotNull`, `@Size(max = 100)`, `@Valid` y `@NotEmpty` para la lista de frecuencias.
    - Response Body: `ModeloAntenaResponseDto` con identificadores generados y metadatos.
* **Persistencia Atómica (Aurora PostgreSQL 16 Serverless v2):**
  - Inserción en `cell_inventory.tbl_modelo_antenas` (retorna `id_modelo_antena`).
  - Inserción por lotes (batch insert) en `cell_inventory.tbl_modelo_antena_frecuencias` vinculando la clave foránea.
* **Event-Driven Architecture (Apache Kafka MSK):**
  - Tópico: `telecom.sites.cellinventory.antenas.v1`.
  - Evento publicado: `ModeloAntenaCreadoEvent` (payload con datos del modelo, frecuencias hijas, usuario creador y timestamp UTC).
* **Manejo de Cierre Directo (Angular 17+):**
  - El botón `X` o clic fuera del modal descarta el formulario directamente sin confirmación preventiva, restableciendo el estado del componente.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-038 @smoke @creation @happy_path
Scenario: Registro exitoso de un nuevo modelo de antena con dos frecuencias técnicas
  Given el usuario autenticado cuenta con el permiso oficial "Crear Modelo Antenas"
  And se encuentra en la pantalla de Modelos de Antenas
  When hace clic sobre el botón "CREAR MODELO ANTENA"
  Then se despliega la ventana modal "CREAR MODELO DE ANTENA" con fondo bloqueante
  When el usuario ingresa en Nombre "Antena xyz"
  And selecciona en Proveedor "HUAWEI"
  And selecciona en Tipo "SECTORIAL X/Y/Z"
  And completa la primera fila de frecuencia: Inferior "12", Superior "15", Haz Vert "24", Haz Horiz "24", Gan Min "0", Gan Max "0"
  And hace clic en el botón "AGREGAR"
  And completa la segunda fila: Inferior "15.6", Superior "16", Haz Vert "22", Haz Horiz "22", Gan Min "24", Gan Max "24"
  And presiona el botón "GUARDAR"
  Then el backend persiste atómicamente el modelo y sus dos frecuencias
  And emite el evento Kafka "ModeloAntenaCreadoEvent"
  And el sistema despliega el Toast de éxito "Modelo de antena guardado con éxito" (MSG-SIT-SUC-014)
  And el modal se cierra automáticamente
  And la grilla principal se refresca mostrando "Antena xyz" en la primera fila

@HU-SIT-038 @validation @frontend_blocking @negative
Scenario: Bloqueo preventivo en frontend al intentar guardar con campos obligatorios vacíos
  Given el usuario tiene abierto el modal "CREAR MODELO DE ANTENA"
  When deja todos los campos en blanco y presiona el botón "GUARDAR"
  Then el sistema detiene el submit sin invocar al backend
  And resalta el campo Nombre con el mensaje "El nombre es requerido" (MSG-SIT-ERR-130)
  And resalta el selector Proveedor con "El proveedor es requerido" (MSG-SIT-ERR-131)
  And resalta el selector Tipo con "El tipo es requerido" (MSG-SIT-ERR-132)
  And resalta los campos de frecuencia con "Ingrese un valor numérico válido" (MSG-SIT-ERR-133)

@HU-SIT-038 @validation @rf_logic @negative
Scenario: Validación de consistencia lógica en cotas de frecuencia y ganancias
  Given el usuario diligencia los datos generales del modelo
  When en la fila de frecuencia ingresa Frecuencia Inferior "1800" y Frecuencia Superior "1700"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior." (MSG-SIT-ERR-135)
  When corrige la frecuencia e ingresa Ganancia Mínima "20" y Ganancia Máxima "15"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi." (MSG-SIT-ERR-136)

@HU-SIT-038 @validation @uniqueness @negative
Scenario: Intento de registro con nombre de modelo duplicado
  Given que ya existe en el catálogo un modelo con nombre "AAU5356"
  When el usuario intenta guardar un nuevo modelo ingresando "aau5356"
  And presiona el botón "GUARDAR"
  Then el backend detecta la colisión case-insensitive y responde HTTP 409 Conflict
  And el sistema despliega el mensaje de error "Ya existe un modelo de antena registrado con el nombre especificado: aau5356." (MSG-SIT-ERR-137)
  And el modal permanece abierto conservando los datos diligenciados

@HU-SIT-038 @ui @cancellation
Scenario: Cancelación directa del modal sin confirmación
  Given el usuario tiene abierto el modal y ha ingresado datos parciales
  When hace clic en el botón de cierre "X" o fuera del modal
  Then el modal se cierra inmediatamente sin mostrar diálogos de confirmación
  And los datos ingresados se descartan sin alterar la base de datos

@HU-SIT-038 @security @rbac @negative
Scenario: Bloqueo de acción para usuario sin permiso de creación
  Given un usuario cuyo perfil no cuenta con el permiso "Crear Modelo Antenas"
  Then el botón "CREAR MODELO ANTENA" no se encuentra visible en la cabecera
  When intenta invocar directamente el endpoint "POST /api/v1/antenas/modelos"
  Then el sistema deniega la petición con HTTP 403 Forbidden
  And presenta el mensaje "No cuenta con los permisos necesarios para crear modelos de antenas." (MSG-SIT-ERR-139)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_modelo_antenas_1.png` (Bandeja principal con botón destacado `CREAR MODELO ANTENA` en la cabecera superior derecha).
* **Referencia Visual 02:** `assets/modal_crear_modelo_antena.png` (Modal inicial vacío con campos Nombre, Proveedor, Tipo, sección Frecuencias y botón AGREGAR).
* **Referencia Visual 03:** `assets/modal_crear_modelo_antena_con_datos.png` (Modal con datos diligenciados: `Antena xyz`, `HUAWEI`, `SECTORIAL X/Y/Z` y dos filas de frecuencia configuradas).
* **Referencia Visual 04:** `assets/modal_crear_modelo_antena_validacion_campos_obligatorios.png` (Validación visual reactiva con bordes rojos y mensajes de error en línea al pulsar GUARDAR en blanco).

