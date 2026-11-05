---
id: HU-SIT-044
title: "Creación Individual de Requerimiento de Alta por Reubicación con Vinculación de Sitio Anterior"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-043
  - HU-SIT-063
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-GLO-002
  - RN-GLO-006
status: Draft
priority: High
---

# Input Brief Funcional: HU-SIT-044 - Creación Individual de Requerimiento de Alta por Reubicación con Vinculación de Sitio Anterior

## 1. Identificación del Requerimiento
- **Código de la Historia:** `HU-SIT-044`
- **Épica Padre:** `HL-SIT-003` — Gestión Integral de Búsqueda y Saneamiento de Sitios (`FLUJO-SIT-BYS`)
- **Título Propuesto:** Creación Individual de Requerimiento de Alta por Reubicación con Vinculación de Sitio Anterior
- **Dominio (Bounded Context):** `sites_inventory` (Sub-contexto: `busqueda_y_saneamiento` — Etapa 1: Requerimiento de Alta)
- **Flujo de Proceso Vinculado:**
  - `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`)
  - `02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md` (`FLUJO-SIT-BAJA-R`)
- **Actor Principal:**
  - **Ingeniero de Planificación de Red (Planning / Plan de Obras - Integratel):** Actor encargado de registrar requerimientos de alta por reubicación de estaciones existentes o de administrar los requerimientos generados desde el proceso de Baja de Sitio con Reubicación (`R`).
- **Actores Secundarios:**
  - **Administrador de Contratos / Inmobiliaria (Integratel):** Recibe el requerimiento en estado **`Por asignar`** en la bandeja `LISTADO DE REQUERIMIENTOS DE ALTA` para su posterior asignación en la Etapa 2 (`HU-SIT-046`), donde se genera el código de seguimiento con prefijo **`CSR-`**.
- **Objetivo de Negocio (Narrativa Agile):**
  - **Como** Ingeniero de Planificación de Red (Planning) de Integratel,
  - **Quiero** registrar un Requerimiento de Alta de sitio bajo la modalidad **`Reubicación`** vinculando el **Código Único (Anterior)** del sitio activo a reemplazar, seleccionando el **Motivo de reubicación**, el **Argumento de reubicación** y el **Departamento**, y generando de manera inmediata el **Código Único de reemplazo** en estado **`Inactivo`** / **`Inoperativo`** junto con el código de requerimiento **`REQ-ALTA-REUB-YYYY&MM-ID`**,
  - **Para** asegurar la trazabilidad de punta a punta entre el sitio saliente en proceso de baja/desmontaje y el nuevo sitio entrante desde la Etapa 1 de Búsqueda y Saneamiento, tanto si el requerimiento se registra manualmente desde el formulario de B&S como si nace automáticamente desde el módulo de Baja de Sitio con Reubicación (`R`).

---

## 2. Contexto Operativo y Alcance del Proceso

### 2.1 Ubicación en el Flujo E2E y Dualidad del Canal de Entrada (As-Is / To-Be)
Esta historia implementa la variante especializada de **Reubicación** en la **Etapa 1: Requerimiento de Alta (`REQ-ALTA`)** del flujo **`FLUJO-SIT-BYS`** y su punto de articulación con el flujo **`FLUJO-SIT-BAJA-R`** (Baja de Sitio con Reubicación):

1. **Coexistencia de Canales de Entrada (Creación Manual Parametrizada por Rol/Configuración + Disparo Automático desde Baja de Sitio):**
   - En la versión As-Is del formulario `REQUERIMIENTO DE ALTA`, la opción **`Reubicación`** dentro del selector **`Origen de alta de sitio *`** se encontraba temporalmente oculta/deshabilitada para la creación manual directa, bajo la premisa de que toda reubicación nacería desde el módulo independiente de **Baja de Sitio con Reubicación (`R`)** (`HU-SIT-063` / `FLUJO-SIT-BAJA-R`).
   - En la especificación **To-Be validada**, la opción **`Reubicación`** en el selector **`Origen de alta de sitio *`** queda **habilitada mediante permiso de rol / parametrización funcional**, permitiendo registrar **altas manuales por excepción** desde el formulario de Búsqueda y Saneamiento en paralelo al **disparo automático** originado desde el módulo de **Baja de Sitio con Reubicación (`R`)**.
2. **Activación de la Variante `Reubicación` en el Formulario:**
   - Cuando el usuario autorizado accede a **`Búsqueda y Saneamiento`** $\rightarrow$ **`Requerimiento de Alta`** $\rightarrow$ **`Crear`** y selecciona **`Reubicación`** en el campo **`Origen de alta de sitio *`**, el formulario despliega dinámicamente un bloque adicional de cuatro (4) campos específicos de vinculación e identificación geográfica:
     1. **`Código unico (Anterior)`** (Búsqueda predictiva asíncrona de sitios en estado **`Activo`**, obligatoria, acompañada de un ícono informativo `ⓘ` con tooltip de ayuda).
     2. **`Motivo de reubicación *`** (Selector desplegable alimentado por el catálogo oficial de motivos de reubicación, obligatorio en interfaz).
     3. **`Argumento de reubicación`** (Área de texto libre multilínea, opcional).
     4. **`Departamento *`** (Selector desplegable con búsqueda del catálogo oficial de departamentos del Perú, obligatorio tanto en interfaz como en servidor para determinar el prefijo departamental del nuevo Código Único de reemplazo).

### 2.2 Secuencia Funcional Paso a Paso
1. **Selección del Origen `Reubicación`, Vinculación del Sitio Anterior y Pre-carga Sugerida de `<Nombre_Anterior>_REEM`:**
   - Al elegir **`Reubicación`** en **`Origen de alta de sitio *`**, el sistema muestra los campos **`Código unico (Anterior)`**, **`Motivo de reubicación *`**, **`Argumento de reubicación`** y **`Departamento *`**.
   - Al posicionar el cursor sobre el ícono de información (`ⓘ`) situado en la esquina superior derecha del campo **`Código unico (Anterior)`**, el sistema muestra el mensaje emergente (tooltip): *"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"*.
   - A medida que el usuario digita caracteres en **`Código unico (Anterior)`**, el sistema ejecuta una búsqueda asíncrona filtrando únicamente sitios del inventario cuyo **Estado Global** sea **`Activo`**, mostrando las opciones en formato `<Código Único> - <Nombre Estación>`.
   - Al seleccionar un **`Código unico (Anterior)`** de la lista, el sistema **pre-carga sugeridamente** en el campo **`Nombre estación *`** el nombre de la estación anterior concatenado con el sufijo **`_REEM`** (`<Nombre_Anterior>_REEM`, ej. `TITA_REEM`, `GRANADOS_REEM`), manteniendo habilitada la edición libre por parte del usuario o su reemplazo mediante el **Banco de Nombres** (`GENERAR NOMBRES`).
2. **Registro del Motivo, Argumento y Departamento:**
   - El usuario selecciona un valor en **`Motivo de reubicación *`** entre las cinco (5) opciones vigentes del catálogo:
     - `Iniciativa Torrero`
     - `Operatividad`
     - `Señal`
     - `Venta de Locales`
     - `Contractual`
   - Opcionalmente, ingresa el sustento detallado en **`Argumento de reubicación`**.
   - Selecciona obligatoriamente el **`Departamento *`** donde se ubicará el sitio de reemplazo (ej. `LIMA`, `AREQUIPA`, `CUSCO`, `LA LIBERTAD`, `AMAZONAS`, etc.), dato indispensable para que el sistema genere de inmediato el **Código Único de reemplazo** con su prefijo departamental de 2 letras (`RN-SIT-001`).
3. **Configuración Técnica, Nombre de Estación y Coordenadas Probables:**
   - El usuario completa los datos del requerimiento:
     - **`Año Proyecto`** y **`Nombre Proyecto **`** (Opcionales para el origen `Reubicación`).
     - **`Tipo de estacion *`** (`EBC` o `HBTS`):
       - Si selecciona **`EBC`**, se habilita el campo dependiente **`Subtipo`** (`MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`).
       - Si selecciona **`HBTS`**, se habilita el campo dependiente **`Código unico (Banda Base)`** (búsqueda asíncrona de sitios activos).
     - **`Nombre estación *`**: Parte con el valor pre-cargado sugeridamente `<Nombre_Anterior>_REEM` al haber elegido el `Código unico (Anterior)` (misma convención aplicada cuando nace automáticamente desde Baja de Sitio con Reubicación `R`), pero el usuario puede modificarlo mediante **ingreso libre** o generar un nombre disponible desde el **Banco de Nombres** pulsando **`GENERAR NOMBRES`** tras seleccionar **`Generar nombre de estación`** (`1 Nombre`, `2 Nombres` o `3 Nombres`).
     - **`Latitud probable *`** y **`Longitud probable *`** (Obligatorias en formato decimal negativo con punto `.`).
     - **`Altura ideal *`** (Obligatoria en interfaz, valor numérico positivo).
     - **`Radio (m) **`** (Opcional para `Reubicación`; obligatorio únicamente para `Plan de Obras`).
     - **`Proveedor (Vendor) de Equipamiento RF`** (Obligatorio en interfaz: `ERICSSON`, `NOKIA`, `HUAWEI`).
     - **`Frecuencias`** (Selector múltiple opcional para `Reubicación`).
4. **Carga de Archivos de Sustento (Opcional para `Reubicación`):**
   - A diferencia de `Plan de Obras`, los archivos **`Presentación del sitio (ppt, pptx) **`** y **`Datos del sitio (xlsx, xls) **`** son **opcionales** cuando el origen es **`Reubicación`**.
   - Si el usuario decide adjuntarlos, el sistema valida su formato (`.ppt`/`.pptx` y `.xlsx`/`.xls`) y que su peso no supere los **10 MB**.
5. **Confirmación, Creación Transaccional del Req. Alta y Generación Inmediata del Código Único de Reemplazo:**
   - Al presionar **`GUARDAR`**, el sistema valida los campos obligatorios (incluyendo **`Departamento *`**, **`Código unico (Anterior)`** y **`Motivo de reubicación *`**), la nomenclatura y unicidad del **`Nombre estación *`** y la existencia del **`Código unico (Anterior)`** en el inventario.
   - Si todas las validaciones son exitosas, el sistema ejecuta en una única transacción atómica:
     1. **Creación del Requerimiento de Alta por Reubicación:** Genera el registro con el código autogenerado **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`, `REQ-ALTA-REUB-2026&05-1069`) y estado inicial **`Por asignar`**.
     2. **Consumo del Banco de Nombres:** Si el **`Nombre estación *`** provino del banco de nombres disponibles, actualiza su estado a **Usado**.
     3. **Generación Inmediata del Código Único de Reemplazo (`RN-SIT-001`, `RN-SIT-002`, `RN-SIT-013`, `RN-SIT-019`):** A diferencia de los orígenes `Plan de Obras` y `Plan Regulatorio` (donde el Código Único recién nace en la Etapa 3 - Gestión de Búsqueda), para el origen **`Reubicación`** el sistema **genera inmediatamente en la Etapa 1 el nuevo Código Único de reemplazo** en el Inventario Maestro de Sitios:
        - Calcula el nuevo código único concatenando el prefijo de 2 letras del **`Departamento *`** seleccionado más el correlativo numérico de 5 dígitos (ej. `AM00566` para Amazonas, `LI12028` para Lima, `LL01538` para La Libertad).
        - Inicializa el nuevo Código Único con **Estado Global = `Inactivo`**, **Operatividad Global = `Inoperativo`**, **Estado de Requerimiento de Alta = `por-asignar`** y **Origen = `busqueda-saneamiento`** (modalidad `reubicacion`).
        - Vincula de forma bidireccional el nuevo Código Único de reemplazo con el **Código Único (Anterior)** y con el **Requerimiento de Alta de B&S** recién creado.
   - El sistema muestra en pantalla la notificación de éxito `"Los datos se han guardado correctamente."` junto con la notificación visible que informa el nuevo **`Código Único` de reemplazo** generado y el código **`REQ-ALTA-REUB-YYYY&MM-ID`**, redirigiendo a la bandeja **`LISTADO DE REQUERIMIENTOS DE ALTA`**.

### 2.3 Paso Subsiguiente en el Flujo (Conexión con Etapa 2 - Asignación con Prefijo `CSR-`)
- Una vez registrado el requerimiento **`REQ-ALTA-REUB-YYYY&MM-ID`** en estado **`Por asignar`**, este se visualiza en la bandeja **`LISTADO DE REQUERIMIENTOS DE ALTA`** indicando `Reubicacion` en la columna **`ORIGEN DE ALTA`** (ej. registros `REQ-ALTA-REUB-2025&02-624` `TITA_REEM`, `REQ-ALTA-REUB-2025&02-623` `GRANADOS_REEM`, `REQ-ALTA-REUB-2025&02-621` `MUELLE_PISCO_REEM`, `REQ-ALTA-REUB-2025&02-620` `SAN_ROQUE_REEM`).
- El usuario con rol **Administrador de Contratos / Inmobiliaria** selecciona el registro mediante la casilla de verificación y pulsa **`ASIGNAR SELECCIONADOS`**, dando inicio a la **Etapa 2: Asignación (`HU-SIT-046`)**, donde el sistema generará el código de seguimiento con prefijo **`CSR-`** (`CSR-TOR-NUEVO-...` o `CSR-TOR-COLO-...`) en lugar del prefijo `CSA-`.

### 2.4 Alcance y Fronteras (Out of Scope de `HU-SIT-044`)
- **Dentro del alcance de `HU-SIT-044`:**
  - Creación individual de Requerimiento de Alta con origen **`Reubicación`** (`REQ-ALTA-REUB-YYYY&MM-ID`).
  - Despliegue dinámico y validación de los campos **`Código unico (Anterior)`** (sitios activos), **`Motivo de reubicación *`**, **`Argumento de reubicación`** y **`Departamento *`**.
  - Generación automática e inmediata del **Código Único de reemplazo** en el inventario maestro en estado **`Inactivo`** / **`Inoperativo`** vinculado al sitio anterior y al requerimiento de B&S.
  - Condiciones de obligatoriedad diferenciadas respecto a `Plan de Obras` (archivos `.ppt`/`.xlsx`, `Año Proyecto`, `Nombre Proyecto **` y `Radio (m) **` pasan a ser opcionales).
- **Fuera del alcance de `HU-SIT-044` (Cubierto en historias hermanas):**
  - Creación individual para orígenes `Plan de Obras` y `Plan Regulatorio` (`HU-SIT-043`).
  - Carga masiva por archivo Excel y edición de requerimientos en estado `Por asignar` (`HU-SIT-045`).
  - Bandeja de listado, filtros avanzados, exportación y selección para asignación en Etapa 2 (`HU-SIT-046`).
  - Bandeja y solicitud del proceso de Baja de Sitio con Reubicación (`R`) y sus 4 fases de desmontaje (`HU-SIT-063` a `HU-SIT-066`).

---

## 3. Especificación de Interfaz, Matriz de Campos y Comportamiento Condicional

### 3.1 Estructura Visual del Formulario (`REQUERIMIENTO DE ALTA` — Modalidad `Reubicación`)
La pantalla presenta el encabezado **`REQUERIMIENTO DE ALTA`**, un botón superior derecho **`LISTAR`** para retornar a la bandeja principal, y una tarjeta central con una grilla de tres (3) columnas que incorpora la fila dinámica de **Reubicación** inmediatamente debajo de la primera fila:

1. **Fila 1:** `Origen de alta de sitio *` (`Reubicación`) | `Año Proyecto` | `Nombre Proyecto **`
2. **Fila 2 (Dinámica exclusiva de `Reubicación`):** `Código unico (Anterior)` (con ícono `ⓘ`) | `Motivo de reubicación *` | `Argumento de reubicación`
3. **Fila 3 (Dinámica de `Reubicación` + Estación):** `Departamento *` | `Tipo de estacion *` | *(Columna 3 condicional: `Subtipo` si es `EBC` / `Código unico (Banda Base)` si es `HBTS`)*
4. **Fila 4:** `Nombre estación *` | `Generar nombre de estación` (`1 Nombre`, `2 Nombres`, `3 Nombres`) + Botón **`GENERAR NOMBRES`**
5. **Fila 5:** `Latitud probable *` | `Longitud probable *` | `Altura ideal *`
6. **Fila 6:** `Radio (m) **` | `Proveedor (Vendor)` | `Frecuencias`
7. **Fila 7:** Zona de carga `Presentación del sitio (ppt, pptx) **` | Zona de carga `Datos del sitio (xlsx, xls) **`
8. **Nota informativa al pie del formulario:**
   - `* Campos obligatorios`
   - `** Campos obligatorios por origen Plan de Obras`
9. **Barra de acción inferior centrada:** Botón primario **`GUARDAR`**.

### 3.2 Matriz Detallada de Campos para Origen `Reubicación`

| # | Etiqueta en UI | Tipo de Componente | Obligatoriedad en `Reubicación` | Catálogo / Fuente de Datos | Reglas de Validación, Formato y Comportamiento |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Origen de alta de sitio \*** | Selector desplegable (`Select`) | **Obligatorio (`*`)** | Catálogo: `Plan de Obras`, `Plan Regulatorio`, `Reubicación` *(opción habilitada por permiso de rol / parametrización para altas manuales por excepción en paralelo al disparo automático desde Baja de Sitio)* | Al seleccionar **`Reubicación`**, despliega dinámicamente los campos #4, #5, #6 y #7, y convierte en opcionales los campos marcados con `**`. Mensaje si vacío: `"El origen es obligatorio."` |
| 2 | **Año Proyecto** | Selector desplegable (`Select`) | **Opcional** | Rango numérico de años desde `2010` hasta `2030` | Opcional cuando el origen es `Reubicación`. Si se envía con valor, debe ser numérico válido. |
| 3 | **Nombre Proyecto \*\*** | Selector desplegable con búsqueda (`Select` buscable) | **Opcional** | Catálogo maestro de Proyectos de B&S | Opcional cuando el origen es `Reubicación` (solo es obligatorio para `Plan de Obras`). |
| 4 | **Código unico (Anterior)** | Selector asíncrono con búsqueda y limpieza (`Async Select` + ícono `ⓘ`) | **Obligatorio** | Inventario Maestro de Sitios filtrado por **Estado Global = `Activo`** | **Exclusivo de `Reubicación`.** Muestra ícono `ⓘ` con tooltip: *"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"*. Busca sitios activos por coincidencia de código único o nombre de estación (`<Código Único> - <Nombre Estación>`). Al seleccionar un sitio, **pre-carga sugeridamente** `<Nombre_Anterior>_REEM` en `Nombre estación *`. Valida que el sitio exista en el inventario. Mensaje en UI: `"El código unico es obligatorio."` / Mensaje de existencia: `"No existe el codigo unico para reubicacion: <id>"`. |
| 5 | **Motivo de reubicación \*** | Selector desplegable (`Select`) | **Obligatorio (`*`)** en creación manual UI | Catálogo de Motivos de Reubicación: `Iniciativa Torrero`, `Operatividad`, `Señal`, `Venta de Locales`, `Contractual` | **Exclusivo de `Reubicación`.** Permite clasificar la causa raíz del traslado del sitio. Mensaje si vacío en UI: `"El motivo de reubicacion es obligatorio."` *(En creación automática desde Baja de Sitio puede nacer vacío y exigirse al editar el requerimiento)*. |
| 6 | **Argumento de reubicación** | Área de texto multilínea (`TextArea`) | **Opcional** | Texto libre ingresado por el usuario | **Exclusivo de `Reubicación`.** Permite detallar la justificación técnica, comercial o legal de la reubicación. |
| 7 | **Departamento \*** | Selector desplegable con búsqueda (`Select` buscable) | **Obligatorio (`*`)** | Catálogo oficial de Departamentos (`AMAZONAS`, `ANCASH`, `APURIMAC`, `AREQUIPA`, `AYACUCHO`, `CAJAMARCA`, `CALLAO`, `CUSCO`, `HUANCAVELICA`, `HUANUCO`, `ICA`, `JUNIN`, `LA LIBERTAD`, `LAMBAYEQUE`, `LIMA`, `LORETO`, `MADRE DE DIOS`, `MOQUEGUA`, `PASCO`, `PIURA`, `PUNO`, `SAN MARTIN`, `TACNA`, `TUMBES`, `UCAYALI`) | **Exclusivo de `Reubicación` en Etapa 1.** Obligatorio tanto en validación de formulario en cliente como en servidor (`"El departamento es obligatorio."`). Determina el prefijo geográfico de 2 letras (`RN-SIT-001`, ej. `LI` para Lima/Callao, `AM` para Amazonas, `LL` para La Libertad) con el que el sistema genera inmediatamente el **Código Único de reemplazo** al guardar el requerimiento. |
| 8 | **Tipo de estacion \*** | Selector desplegable (`Select`) | **Obligatorio (`*`)** | Catálogo de Tipos de Estación: `EBC`, `HBTS` | Controla la aparición condicional de `Subtipo` (si es `EBC`) o `Código unico (Banda Base)` (si es `HBTS`). Al cambiar su valor, limpia ambos campos dependientes. Mensaje si vacío: `"El tipo de estación es obligatorio."` |
| 9 | **Subtipo** | Selector desplegable (`Select`) | **Condicional (Visible si `Tipo de estacion *` = `EBC`)** | Catálogo de Subtipos de Estación: `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA` | Solo se renderiza en pantalla cuando `Tipo de estacion *` es **`EBC`**. |
| 10 | **Código unico (Banda Base)** | Selector asíncrono con búsqueda y limpieza (`Async Select`) | **Condicional (Visible si `Tipo de estacion *` = `HBTS`)** | Inventario Maestro de Sitios filtrado por **Estado Global = `Activo`** | Solo se renderiza en pantalla cuando `Tipo de estacion *` es **`HBTS`**. Permite buscar por texto predictivo un sitio activo y vincularlo como estación Banda Base. |
| 11 | **Nombre estación \*** | Campo de texto (`Input Text`) con validación en tiempo real | **Obligatorio (`*`)** | Pre-cargado sugeridamente con `<Nombre_Anterior>_REEM` al seleccionar el `Código unico (Anterior)` (o heredado desde Baja de Sitio), editable por **ingreso libre** o reemplazable desde el **Banco de Nombres** | Valida en tiempo real (`debounce` de 500 ms) formato (`RN-SIT-006`) y unicidad global en B&S e Inventario de Códigos Únicos. Si el nombre es inválido o duplicado, bloquea el guardado. Mensajes: `"El nombre planning es obligatorio"`, `"El nombre estación ya se encuentra registrado."` |
| 12 | **Generar nombre de estación** | Selector desplegable (`Select`) | **Opcional (Auxiliar)** | Opciones: `1 Nombre`, `2 Nombres`, `3 Nombres` | Define la cantidad de palabras a concatenar con guion bajo (`_`) al pulsar el botón **`GENERAR NOMBRES`**. |
| 13 | **Botón `GENERAR NOMBRES`** | Botón de acción secundaria | **Opcional (Auxiliar)** | Servicio aleatorio del Banco de Nombres Disponibles | Consulta nombres disponibles no utilizados en la tabla maestra de nombres ni registrados en B&S/Códigos Únicos y rellena automáticamente el campo `Nombre estación *`. Si no se seleccionó cantidad, muestra alerta: `"Por favor, seleccione un valor de la lista antes de generar nombres"`. |
| 14 | **Latitud probable \*** | Campo de texto numérico (`Input Text`) | **Obligatorio (`*`)** | Ingreso manual (Coordenada geográfica decimal negativa) | Debe ser un número decimal negativo usando punto (`.`) como separador decimal (ej. `-12.0453`). Mensajes: `"La latitud probable es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser negativo"`, `"Use punto (.) como separador decimal, no coma (,)"`. |
| 15 | **Longitud probable \*** | Campo de texto numérico (`Input Text`) | **Obligatorio (`*`)** | Ingreso manual (Coordenada geográfica decimal negativa) | Debe ser un número decimal negativo usando punto (`.`) como separador decimal (ej. `-77.0311`). Mensajes: `"La longitud probable es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser negativo"`, `"Use punto (.) como separador decimal, no coma (,)"`. |
| 16 | **Altura ideal \*** | Campo de texto numérico (`Input Text`) | **Obligatorio (`*`)** en UI | Ingreso manual (Metros) | Debe ser un valor numérico positivo (ej. `30`, `24`). Mensajes en UI: `"La altura ideal es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser positivo"`, `"Use punto (.) como separador decimal, no coma (,)"`. |
| 17 | **Radio (m) \*\*** | Campo de texto numérico (`Input Text`) | **Opcional** | Ingreso manual (Radio de búsqueda en metros) | Opcional cuando el origen es `Reubicación` (solo es obligatorio para `Plan de Obras`). Si se ingresa un valor, debe ser numérico positivo con punto decimal. |
| 18 | **Proveedor (Vendor)** | Selector desplegable (`Select`) | **Obligatorio (`*`)** en UI | Catálogo de Proveedores RF: `ERICSSON`, `NOKIA`, `HUAWEI` | Identifica el fabricante de equipamiento de radiofrecuencia proyectado. Mensaje si vacío en UI: `"El Proveedor es obligatorio"`. |
| 19 | **Frecuencias** | Selector múltiple (`Multi-Select` con chips) | **Opcional** | Catálogo de Frecuencias / Tecnologías (`1900`, `2100`, `2600`, `700`, `850`, `900`, `3500`, `5G NSA`, etc.) | Permite seleccionar múltiples bandas de frecuencia. En el formulario de creación su obligatoriedad aplica solo para `Plan de Obras`, siendo opcional en `Reubicación`. |
| 20 | **Presentación del sitio (ppt, pptx) \*\*** | Zona de carga de archivo (`Dropzone` / `File Input`) | **Opcional** | Archivo local del usuario (`.ppt`, `.pptx`), máx. `10 MB` | Opcional cuando el origen es `Reubicación`. Si se adjunta, valida extensión (`.ppt`, `.pptx`) y tamaño máximo (`10 MB`). Permite descargar o eliminar el archivo cargado antes de guardar. Mensajes: `"Formato no soportado"`, `"El archivo es muy grande"`. |
| 21 | **Datos del sitio (xlsx, xls) \*\*** | Zona de carga de archivo (`Dropzone` / `File Input`) | **Opcional** | Archivo local del usuario (`.xlsx`, `.xls`), máx. `10 MB` | Opcional cuando el origen es `Reubicación`. Si se adjunta, valida extensión (`.xlsx`, `.xls`) y tamaño máximo (`10 MB`). Permite descargar o eliminar el archivo cargado antes de guardar. Mensajes: `"Formato no soportado"`, `"El archivo es muy grande"`. |
| 22 | **Código de Requerimiento de Alta** | Autogenerado por el sistema al guardar | **Autogenerado (`Sistema`)** | Secuencia transaccional del sistema | Se genera al persistir el registro con la estructura **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`). |
| 23 | **Estado del Requerimiento de Alta** | Autogenerado por el sistema al guardar | **Autogenerado (`Sistema`)** | Catálogo de Estados de Req. Alta | Todo requerimiento nuevo nace invariablemente en estado **`Por asignar`** (`RN-SIT-020`). |
| 24 | **Código Único de Reemplazo (Nuevo)** | Autogenerado por el sistema al guardar | **Autogenerado (`Sistema`)** | Secuencia correlativa por Departamento (`RN-SIT-001`) | **Exclusivo de `Reubicación` en Etapa 1:** Al guardar el requerimiento, el sistema crea inmediatamente el nuevo Código Único en el Inventario Maestro (ej. `AM00566`, `LI12028`) con **Estado Global = `Inactivo`**, **Operatividad Global = `Inoperativo`**, vinculado al `Código unico (Anterior)` y al `Requerimiento de Alta`. |

### 3.3 Matriz Comparativa de Obligatoriedad para `Reubicación`: Creación Manual UI vs. Regla de Servidor vs. Creación Automática desde Baja de Sitio

| Campo | Creación Manual en UI (`Reubicación`) | Regla de Creación en Servidor (`Reubicación`) | Creación Automática desde Baja de Sitio (`FLUJO-SIT-BAJA-R`) | Edición Posterior del Req. Alta (`Reubicación`) |
| :--- | :---: | :---: | :---: | :---: |
| `Origen de alta de sitio *` (`Reubicación`) | **Obligatorio** (Habilitado por permiso de rol / parametrización) | **Obligatorio** | **Automático (`Reubicación`)** | **Obligatorio** (Solo lectura / fijo) |
| `Código unico (Anterior)` | **Obligatorio** | **Obligatorio** | **Automático** (Sitio dado de baja) | **Obligatorio** |
| `Motivo de reubicación *` | **Obligatorio** | Opcional al nacer desde Baja de Sitio | Nacido vacío (`null`) desde Baja de Sitio | **Obligatorio** |
| `Argumento de reubicación` | Opcional | Opcional | Opcional | Opcional |
| `Departamento *` | **Obligatorio** | **Obligatorio** | **Automático** (Heredado del sitio anterior) | **Obligatorio** |
| `Tipo de estacion *` | **Obligatorio** | **Obligatorio** | **Automático** (Heredado del sitio anterior) | **Obligatorio** |
| `Nombre estación *` | **Obligatorio** (Pre-carga sugerida `<Nombre_Anterior>_REEM` + ingreso libre / Banco de Nombres) | **Obligatorio** | **Automático** (`<Nombre_Anterior>_REEM`) | **Obligatorio** |
| `Latitud probable *` / `Longitud probable *` | **Obligatorio** | **Obligatorio** | **Automático** (Heredadas del sitio anterior) | **Obligatorio** |
| `Altura ideal *` | **Obligatorio** en UI | Opcional en servidor | Opcional (`null`) | **Obligatorio** en UI |
| `Proveedor (Vendor)` | **Obligatorio** en UI | Opcional en servidor | Opcional (`null`) | **Obligatorio** en UI |
| `Año Proyecto` / `Nombre Proyecto **` / `Radio (m) **` | Opcional | Opcional | Opcional | Opcional |
| `Presentación del sitio **` / `Datos del sitio **` | Opcional | Opcional | Opcional | Opcional |

### 3.4 Definiciones Funcionales To-Be Validadas (Alineación As-Is $\rightarrow$ To-Be)
Los siguientes cinco (5) lineamientos funcionales han sido validados para estandarizar el comportamiento To-Be de la historia `HU-SIT-044`:

1. **Definición 1 — Coexistencia del Canal Manual (por Permiso de Rol / Parametrización) y del Disparo Automático desde Baja de Sitio:**
   - La opción **`Reubicación`** dentro del selector **`Origen de alta de sitio *`** en el formulario de creación de Búsqueda y Saneamiento queda **habilitada mediante permiso de rol / parametrización funcional**, permitiendo registrar **altas manuales por excepción** en paralelo al disparo automático originado desde el módulo de **Baja de Sitio con Reubicación (`R`)** (`HU-SIT-063` / `FLUJO-SIT-BAJA-R`).
2. **Definición 2 — Validación Obligatoria en Cliente y Servidor del Campo `Departamento *`:**
   - La validación del formulario en cliente exige obligatoriamente el campo **`Departamento *`** cuando **`Origen de alta de sitio *`** es **`Reubicación`**, mostrando en línea el mensaje `"El departamento es obligatorio."` antes de enviar la petición, en total alineación con la regla del servidor que utiliza dicho departamento para generar inmediatamente el **Código Único de reemplazo**.
3. **Definición 3 — Visualización Siempre Activa del Nuevo `Código Único` de Reemplazo y del Código `REQ-ALTA-REUB-YYYY&MM-ID`:**
   - Al guardar exitosamente un Requerimiento de Alta con origen **`Reubicación`**, el sistema muestra siempre en pantalla el nuevo **`Código Único` de reemplazo** generado (ej. `AM00566`, `LI12028`) junto con el código de requerimiento **`REQ-ALTA-REUB-YYYY&MM-ID`**.
4. **Definición 4 — Pre-carga Sugerida de `<Nombre_Anterior>_REEM` en `Nombre estación *` con Conservación de Ingreso Libre y Banco de Nombres:**
   - Al seleccionar un **`Código unico (Anterior)`** en el formulario de creación manual por **`Reubicación`**, el sistema **pre-carga sugeridamente** el campo **`Nombre estación *`** con el nombre de la estación anterior concatenado con el sufijo **`_REEM`** (`<Nombre_Anterior>_REEM`, ej. `TITA_REEM`, `GRANADOS_REEM`), permitiendo a la vez que el usuario lo edite mediante **ingreso libre** o lo reemplace generando un nombre desde el **Banco de Nombres** (`GENERAR NOMBRES`).
5. **Definición 5 — Prevención de Reubicación Duplicada sobre un Mismo `Código unico (Anterior)`:**
   - El sistema valida al guardar que el **`Código unico (Anterior)`** seleccionado no posea ya otro proceso de **Reubicación** activo/en curso en Búsqueda y Saneamiento, evitando la generación duplicada de códigos únicos de reemplazo para una misma estación saliente.

---

## 4. Reglas de Negocio Aplicables

- **`RN-SIT-001` (Generación de Código Único por Departamento):** Todo Código Único se compone de un prefijo de 2 letras correspondiente al Departamento donde se ubica físicamente la estación (siendo `LI` compartido para Lima y Callao, `AM` para Amazonas, `AN` para Áncash, `AP` para Apurímac, `AR` para Arequipa, `AY` para Ayacucho, `CA` para Cajamarca, `CU` para Cusco, `HV` para Huancavelica, `HN` para Huánuco, `IC` para Ica, `JU` para Junín, `LL` para La Libertad, `LA` para Lambayeque, `LO` para Loreto, `MD` para Madre de Dios, `MO` para Moquegua, `PA` para Pasco, `PI` para Piura, `PU` para Puno, `SM` para San Martín, `TA` para Tacna, `TU` para Tumbes y `UC` para Ucayali), seguido de un correlativo numérico de 5 dígitos (ej. `AM00566`, `LI12028`). En la modalidad **`Reubicación`**, este código único de reemplazo se genera **de manera inmediata al registrar el Requerimiento de Alta en la Etapa 1**.
- **`RN-SIT-002` (Estado Inicial del Sitio Creado desde B&S):** Todo Código Único generado automáticamente desde el flujo de Búsqueda y Saneamiento nace invariablemente con **Estado Global = `Inactivo`** y **Operatividad Global = `Inoperativo`**, permaneciendo así hasta culminar las aprobaciones correspondientes.
- **`RN-SIT-005` (Reserva y Consumo de Nombres del Banco):** Al utilizar un nombre generado desde el Banco de Nombres para registrar un Requerimiento de Alta, dicho nombre pasa inmediatamente a condición de **Usado**, impidiendo su reutilización en otros requerimientos o sitios.
- **`RN-SIT-006` (Unicidad y Formato de Nombre de Estación):** El **`Nombre estación *`** no puede duplicarse contra ningún requerimiento existente en Búsqueda y Saneamiento ni contra ningún sitio del Inventario de Códigos Únicos, y debe cumplir las reglas de nomenclatura:
  1. Solo permite letras (`A-Z`), números (`0-9`) y guiones bajos (`_`).
  2. No puede iniciar ni terminar con guion bajo (`_`), ni contener guiones bajos consecutivos (`__`).
  3. Puede tener como máximo **4 términos** separados por guion bajo (`_`).
  4. No puede contener términos repetidos dentro del mismo nombre (ej. `LIMA_LIMA` es inválido).
  5. No puede incluir palabras reservadas prohibidas: `ADMIN`, `ROOT`, `SYSTEM`.
  6. El primer término debe contener únicamente letras. Si el nombre tiene 1 solo término, debe ser solo letras; si tiene de 2 a 4 términos, los términos intermedios deben contener solo letras y el último término puede ser solo letras o solo números (sin mezclar letras y números en el mismo término).
- **`RN-SIT-013` (Trazabilidad de Reubicación — Sitio Anterior vs. Nuevo):** Todo requerimiento con origen **`Reubicación`** exige vincular obligatoriamente el **`Código unico (Anterior)`** de un sitio existente en estado **`Activo`** y el **`Motivo de reubicación *`**, dejando enlazados de forma permanente el sitio saliente, el requerimiento de alta (`REQ-ALTA-REUB-YYYY&MM-ID`) y el nuevo Código Único de reemplazo generado.
- **`RN-SIT-019` (Nomenclatura de Códigos de Requerimiento de Alta y Seguimiento para Reubicación):**
  - En la **Etapa 1 (Requerimiento de Alta)**, todo requerimiento con origen **`Reubicación`** recibe el código autogenerado con prefijo **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`).
  - Al avanzar a la **Etapa 2 (Asignación)**, el requerimiento de reubicación genera un Código de Seguimiento con prefijo **`CSR-`** (`CSR-TOR-NUEVO-YYYY&MM-ID` o `CSR-TOR-COLO-YYYY&MM-ID`), diferenciándose del prefijo `CSA-` usado en altas nuevas.
- **`RN-SIT-020` (Estado Inicial del Requerimiento de Alta):** Todo Requerimiento de Alta recién creado nace invariablemente en el estado **`Por asignar`**, quedando disponible en la bandeja `LISTADO DE REQUERIMIENTOS DE ALTA` para su asignación en la Etapa 2.
- **`RN-SIT-024` (Validación de Coordenadas Geográficas en B&S):** Los campos **`Latitud probable *`** y **`Longitud probable *`** son obligatorios y deben ingresarse como valores numéricos decimales negativos (correspondientes al hemisferio sur / oeste para el territorio peruano), utilizando exclusivamente el punto (`.`) como separador decimal.
- **`RN-SIT-025` (Restricción de Formato y Tamaño de Archivos Adjuntos en Etapa 1):** Cuando se adjuntan opcionalmente archivos en un requerimiento de **`Reubicación`**, el campo **`Presentación del sitio`** acepta únicamente `.ppt` o `.pptx` y el campo **`Datos del sitio`** acepta únicamente `.xlsx` o `.xls`, con un límite máximo de **10 MB** por archivo.
- **`RN-GLO-002` (Trazabilidad y Auditoría):** Toda creación de Requerimiento de Alta por Reubicación y del Código Único de reemplazo registra la fecha/hora exacta de creación y el identificador del usuario autenticado que ejecutó la operación.
- **`RN-GLO-006` (Integridad Transaccional):** El registro del Requerimiento de Alta (`REQ-ALTA-REUB-...`), el consumo del nombre en el Banco de Nombres, la generación inmediata del Código Único de reemplazo en el inventario maestro y el almacenamiento de los archivos adjuntos (si los hubiera) se ejecutan dentro de una misma transacción atómica; ante cualquier fallo, se revierte la operación completa.

---

## 5. Catálogo de Mensajes Esperados (Validaciones y Confirmaciones)

| Código Referencial | Tipo | Escenario / Condición de Disparo | Texto Exacto del Mensaje en Sistema |
| :--- | :--- | :--- | :--- |
| `MSG-SIT-044-01` | Éxito (Toast) | Guardado exitoso del Requerimiento de Alta por Reubicación | `"Los datos se han guardado correctamente."` |
| `MSG-SIT-044-02` | Info (Notificación visible en pantalla) | Visualización obligatoria en pantalla del nuevo Código Único de reemplazo y del código de requerimiento generados al guardar | Encabezado: `"Codigo Unico"` / Cuerpo: `"<Código Único generado, ej. AM00566> | <REQ-ALTA-REUB-YYYY&MM-ID>"` |
| `MSG-SIT-044-03` | Tooltip Informativo (`ⓘ`) | Al pasar el cursor sobre el ícono `ⓘ` del campo `Código unico (Anterior)` | `"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"` |
| `MSG-SIT-044-04` | Validación UI | Campo `Origen de alta de sitio *` vacío al pulsar `GUARDAR` | `"El origen es obligatorio."` |
| `MSG-SIT-044-05` | Validación UI / Servidor | Campo `Código unico (Anterior)` vacío cuando el origen es `Reubicación` | `"El código unico es obligatorio."` |
| `MSG-SIT-044-06` | Error de Negocio (Servidor) | El `Código unico (Anterior)` enviado no existe en el Inventario Maestro de Sitios | `"No existe el codigo unico para reubicacion: <id>"` |
| `MSG-SIT-044-07` | Validación UI / Servidor | Campo `Motivo de reubicación *` vacío cuando el origen es `Reubicación` | `"El motivo de reubicacion es obligatorio."` |
| `MSG-SIT-044-08` | Validación UI / Servidor | Campo `Departamento *` vacío cuando el origen es `Reubicación` | `"El departamento es obligatorio."` |
| `MSG-SIT-044-09` | Validación UI | Campo `Tipo de estacion *` vacío al pulsar `GUARDAR` | `"El tipo de estación es obligatorio."` |
| `MSG-SIT-044-10` | Validación UI / Servidor | Campo `Nombre estación *` vacío al pulsar `GUARDAR` | `"El nombre planning es obligatorio"` / `"El nombre de estacion es obligatorio."` |
| `MSG-SIT-044-11` | Validación en Tiempo Real / Servidor | El `Nombre estación *` ya existe en otro Requerimiento de Alta de B&S o en el Inventario de Códigos Únicos | `"El nombre estación ya se encuentra registrado."` |
| `MSG-SIT-044-12` | Validación en Tiempo Real (`RN-SIT-006`) | El `Nombre estación *` incumple las reglas de formato (caracteres especiales, guiones bajos inválidos, más de 4 términos, términos repetidos o palabras prohibidas) | `"Solo se permiten letras, números y guiones bajos (_)."` / `"No puede comenzar ni terminar con guion bajo (_)."` / `"No se permiten guiones bajos consecutivos (__)."` / `"Solo se permiten hasta 4 términos separados por guion bajo (_)."` / `"No se permiten términos repetidos."` / `"El nombre contiene palabras no permitidas."` / `"El primer término solo debe contener letras."` |
| `MSG-SIT-044-13` | Alerta UI | Usuario pulsa `GENERAR NOMBRES` sin haber elegido cantidad en `Generar nombre de estación` | `"Por favor, seleccione un valor de la lista antes de generar nombres"` |
| `MSG-SIT-044-14` | Validación UI | Campo `Latitud probable *` o `Longitud probable *` vacío | `"La latitud probable es obligatoria"` / `"La longitud probable es obligatoria"` |
| `MSG-SIT-044-15` | Validación UI | `Latitud probable *` o `Longitud probable *` con coma decimal, valor positivo o caracteres no numéricos | `"Use punto (.) como separador decimal, no coma (,)"` / `"Ingrese un valor numérico válido"` / `"El número debe ser negativo"` |
| `MSG-SIT-044-16` | Validación UI | Campo `Altura ideal *` vacío o con valor no numérico / negativo | `"La altura ideal es obligatoria"` / `"Ingrese un valor numérico válido"` / `"El número debe ser positivo"` |
| `MSG-SIT-044-17` | Validación UI | Campo `Proveedor (Vendor)` vacío al pulsar `GUARDAR` | `"El Proveedor es obligatorio"` |
| `MSG-SIT-044-18` | Validación UI | Archivo opcional cargado en `Presentación del sitio` o `Datos del sitio` con extensión no permitida o peso mayor a 10 MB | `"Formato no soportado"` / `"El archivo es muy grande"` |

---

## 6. Evidencias Visuales y Wireframes del Comportamiento As-Is

### 6.1 Captura de Pantalla 1: Formulario de Creación para Origen `Reubicación`
- **Archivo en Assets:** [`assets/formulario_crear_req_alta_origen_reubicacion_busqueda_saneamiento.png`](assets/formulario_crear_req_alta_origen_reubicacion_busqueda_saneamiento.png)
- **Elementos Validados en la Evidencia Visual:**
  - En la primera fila se observa seleccionado **`Reubicación`** en **`Origen de alta de sitio *`**, junto a **`Año Proyecto`** y **`Nombre Proyecto **`**.
  - En la segunda fila se observa el despliegue dinámico de los tres campos propios de la vinculación:
    1. **`Código unico (Anterior)`** (con el ícono informativo `ⓘ` en la esquina superior derecha del campo y placeholder `Seleccione`).
    2. **`Motivo de reubicación *`** (selector desplegable con placeholder `Seleccione`).
    3. **`Argumento de reubicación`** (área de texto multilínea redimensionable).
  - En la tercera fila se observa el campo dinámico **`Departamento *`** (`Seleccione`) junto a **`Tipo de estacion *`**.
  - En las filas siguientes se visualizan **`Nombre estación *`**, **`Generar nombre de estación`** + botón **`GENERAR NOMBRES`**, **`Latitud probable *`**, **`Longitud probable *`**, **`Altura ideal *`**, **`Radio (m) **`**, **`Proveedor (Vendor)`**, **`Frecuencias`**, las dos zonas de carga de archivos (**`Presentación del sitio (ppt, pptx) **`** y **`Datos del sitio (xlsx, xls) **`**), las leyendas `* Campos obligatorios` / `** Campos obligatorios por origen Plan de Obras` y el botón **`GUARDAR`**.

![Formulario Crear Requerimiento de Alta - Origen Reubicación](assets/formulario_crear_req_alta_origen_reubicacion_busqueda_saneamiento.png)

#### Representación Estructural (Wireframe ASCII — Modalidad `Reubicación`)
```text
+--------------------------------------------------------------------------------------------------+
| REQUERIMIENTO DE ALTA                                                                 [ LISTAR ] |
+--------------------------------------------------------------------------------------------------+
|                                                                                                  |
|  Origen de alta de sitio *             Año Proyecto                  Nombre Proyecto **          |
|  [ Reubicación                     v ] [ Seleccione                v ] [ Seleccione            v ]|
|                                                                                                  |
|  Código unico (Anterior)           (i) Motivo de reubicación *       Argumento de reubicación    |
|  [ Seleccione                      v ] [ Seleccione                v ] [                       ] |
|                                                                        [                       ] |
|                                                                                                  |
|  Departamento *                        Tipo de estacion *            (Condicional: Subtipo /     |
|  [ Seleccione                      v ] [ Seleccione                v ]  Código unico Banda Base) |
|                                                                                                  |
|  Nombre estación *                     Generar nombre de estación                                |
|  [ <Nombre_Anterior>_REEM            ] [ Seleccione                v ] [ GENERAR NOMBRES ]       |
|                                                                                                  |
|  Latitud probable *                    Longitud probable *           Altura ideal *              |
|  [                                   ] [                           ] [                         ] |
|                                                                                                  |
|  Radio (m) **                          Proveedor (Vendor)            Frecuencias                 |
|  [                                   ] [ Seleccione                v ] [ Seleccione            v ]|
|                                                                                                  |
|  Presentación del sitio (ppt, pptx) **            Datos del sitio (xlsx, xls) **                 |
|  +----------------------------------------------+ +--------------------------------------------+ |
|  | [Subir archivo]                              | | [Subir archivo]                            | |
|  +----------------------------------------------+ +--------------------------------------------+ |
|                                                                                                  |
|  * Campos obligatorios                                                                           |
|  ** Campos obligatorios por origen Plan de Obras                                                 |
|                                                                                                  |
|                                           [ GUARDAR ]                                            |
+--------------------------------------------------------------------------------------------------+
```

### 6.2 Captura de Pantalla 2: Visualización de Requerimientos de Reubicación (`REQ-ALTA-REUB-...`) en el Listado de Requerimientos de Alta
- **Archivo en Assets:** [`assets/listado_req_alta_busqueda_saneamiento.png`](assets/listado_req_alta_busqueda_saneamiento.png)
- **Elementos Validados en la Evidencia Visual:**
  - En la grilla de **`LISTADO DE REQUERIMIENTOS DE ALTA`** se visualizan múltiples requerimientos nacidos bajo la modalidad **`Reubicacion`** en estado **`Por asignar`**, listos para ser seleccionados con la casilla de verificación y enviados a la Etapa 2 mediante el botón **`ASIGNAR SELECCIONADOS`**:
    - `REQ-ALTA-REUB-2025&02-624` | Estación: `TITA_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
    - `REQ-ALTA-REUB-2025&02-623` | Estación: `GRANADOS_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
    - `REQ-ALTA-REUB-2025&02-621` | Estación: `MUELLE_PISCO_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
    - `REQ-ALTA-REUB-2025&02-620` | Estación: `SAN_ROQUE_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`

![Listado de Requerimientos de Alta con registros REQ-ALTA-REUB](assets/listado_req_alta_busqueda_saneamiento.png)

---

## 7. Trazabilidad y Referencias Documentales

| Artefacto / Fuente de Información | Ruta / Referencia en el Repositorio | Propósito en el Levantamiento |
| :--- | :--- | :--- |
| **Matriz de Procesos del Dominio Sites Inventory** | [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) | Delimitación de la Épica `HL-SIT-003` y alcance de `HU-SIT-044` frente a `HU-SIT-043`, `HU-SIT-045`, `HU-SIT-046` y `HU-SIT-063`. |
| **Flujo Oficial de Proceso B&S** | [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`) | Compuerta de origen `Reubicación`, generación inmediata del Código Único de reemplazo en estado `Inactivo`/`Inoperativo`, nomenclatura `REQ-ALTA-REUB-YYYY&MM-ID` y transición al código de seguimiento `CSR-` en Etapa 2. |
| **Flujo Oficial de Baja de Sitio con Reubicación** | [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`) | Articulación entre el proceso de Baja de Sitio con Reubicación (`R`) y el nacimiento del Requerimiento de Alta por Reubicación en B&S. |
| **Glosario de Dominio Sites Inventory** | [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) | Lenguaje ubicuo de Búsqueda y Saneamiento, motivos de reubicación, estados y catálogo de mensajes oficiales. |
| **Catálogo de Reglas de Negocio Sites Inventory** | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) | Reglas `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-013`, `RN-SIT-019`, `RN-SIT-020`, `RN-SIT-024` y `RN-SIT-025`. |
| **Catálogo de Reglas Globales** | [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) | Reglas `RN-GLO-002` (Auditoría) y `RN-GLO-006` (Integridad transaccional y archivos de sustento). |
| **Catálogo de Roles y Permisos Transversales** | [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) | Definición de actores, roles RBAC y parametrización de permisos por perfil. |

