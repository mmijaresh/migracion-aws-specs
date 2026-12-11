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

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-05  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó y confirmó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-044`  
  *(✅ Dato Entregado — perteneciente a la Épica Madre `HL-SIT-003`: Gestión Integral de Búsqueda y Saneamiento de Sitios `FLUJO-SIT-BYS`).*
- **Título de la Historia:** Creación Individual de Requerimiento de Alta por Reubicación con Vinculación de Sitio Anterior  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras  
  *(✅ Identificado en los flujos oficiales `FLUJO-SIT-BYS` y `FLUJO-SIT-BAJA-R` y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 1: `Gestión de Requerimiento de Alta` $\rightarrow$ Sub-pestaña `Crear Requerimiento de Alta` (Modalidad `Reubicación`)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Ingeniero de Planificación de Red (`Planificador` / Planning - Integratel) con permiso de creación de requerimiento de alta por reubicación, en articulación con el Administrador de Contratos / Inmobiliaria (`Designador` / `Administrador` - Integratel) que recibe el requerimiento en estado `Por asignar` para la Etapa 2 (`HU-SIT-046`)  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Registrar un Requerimiento de Alta de sitio bajo la modalidad **`Reubicación`** vinculando el **Código Único (Anterior)** del sitio activo a reemplazar, seleccionando el **Motivo de reubicación**, el **Argumento de reubicación** y el **Departamento**, pre-cargando sugeridamente el nombre de estación con sufijo **`_REEM`** (`<Nombre_Anterior>_REEM`) —manteniendo habilitado el ingreso libre y el Banco de Nombres— y generando de manera inmediata el **Código Único de reemplazo** en estado **`Inactivo`** / **`Inoperativo`** junto con el código de requerimiento **`REQ-ALTA-REUB-YYYY&MM-ID`**  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Asegurar la trazabilidad de punta a punta entre el sitio saliente en proceso de baja/desmontaje y el nuevo sitio entrante desde la Etapa 1 de Búsqueda y Saneamiento, tanto si el requerimiento se registra manualmente por excepción desde el formulario de B&S (habilitado mediante permiso de rol/parametrización) como si nace automáticamente desde el módulo de Baja de Sitio con Reubicación (`R`)  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia implementa la variante especializada de **Reubicación** en la **Etapa 1: Requerimiento de Alta (`REQ-ALTA`)** del flujo **`FLUJO-SIT-BYS`** (`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`) y su punto de articulación con el flujo **`FLUJO-SIT-BAJA-R`** (`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md` — Baja de Sitio con Reubicación):

  1. **Coexistencia de Canales de Entrada (Creación Manual Parametrizada por Rol/Configuración + Disparo Automático desde Baja de Sitio):**
     - En la versión As-Is del formulario `REQUERIMIENTO DE ALTA`, la opción **`Reubicación`** dentro del selector **`Origen de alta de sitio *`** se encontraba temporalmente oculta/deshabilitada para la creación manual directa, bajo la premisa de que toda reubicación nacería desde el módulo independiente de **Baja de Sitio con Reubicación (`R`)** (`HU-SIT-063` / `FLUJO-SIT-BAJA-R`).
     - En la especificación **To-Be validada**, la opción **`Reubicación`** en el selector **`Origen de alta de sitio *`** queda **habilitada mediante permiso de rol / parametrización funcional**, permitiendo registrar **altas manuales por excepción** desde el formulario de Búsqueda y Saneamiento en paralelo al **disparo automático** originado desde el módulo de **Baja de Sitio con Reubicación (`R`)**.
  2. **Activación de la Variante `Reubicación` en el Formulario:**
     - Cuando el usuario autorizado accede a **`Búsqueda y Saneamiento`** $\rightarrow$ **`Requerimiento de Alta`** $\rightarrow$ **`Crear`** y selecciona **`Reubicación`** en el campo **`Origen de alta de sitio *`**, el formulario despliega dinámicamente un bloque adicional de cuatro (4) campos específicos de vinculación e identificación geográfica:
       1. **`Código unico (Anterior)`** (Búsqueda predictiva asíncrona de sitios en estado **`Activo`**, obligatoria, acompañada de un ícono informativo `ⓘ` con tooltip de ayuda).
       2. **`Motivo de reubicación *`** (Selector desplegable alimentado por el catálogo oficial de motivos de reubicación, obligatorio en interfaz).
       3. **`Argumento de reubicación`** (Área de texto libre multilínea, opcional).
       4. **`Departamento *`** (Selector desplegable con búsqueda del catálogo oficial de departamentos del Perú, obligatorio tanto en interfaz como en servidor para determinar el prefijo departamental del nuevo Código Único de reemplazo).
  3. **Secuencia Funcional Paso a Paso:**
     - **Paso 1 — Selección del Origen `Reubicación`, Vinculación del Sitio Anterior y Pre-carga Sugerida de `<Nombre_Anterior>_REEM`:**
       - Al elegir **`Reubicación`** en **`Origen de alta de sitio *`**, el sistema muestra los campos **`Código unico (Anterior)`**, **`Motivo de reubicación *`**, **`Argumento de reubicación`** y **`Departamento *`**.
       - Al posicionar el cursor sobre el ícono de información (`ⓘ`) situado en la esquina superior derecha del campo **`Código unico (Anterior)`**, el sistema muestra el mensaje emergente (tooltip): *"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"*.
       - A medida que el usuario digita caracteres en **`Código unico (Anterior)`**, el sistema ejecuta una búsqueda asíncrona filtrando únicamente sitios del inventario cuyo **Estado Global** sea **`Activo`**, mostrando las opciones en formato `<Código Único> - <Nombre Estación>`.
       - Al seleccionar un **`Código unico (Anterior)`** de la lista, el sistema **pre-carga sugeridamente** en el campo **`Nombre estación *`** el nombre de la estación anterior concatenado con el sufijo **`_REEM`** (`<Nombre_Anterior>_REEM`, ej. `TITA_REEM`, `GRANADOS_REEM`), manteniendo habilitada la edición libre por parte del usuario o su reemplazo mediante el **Banco de Nombres** (`GENERAR NOMBRES`).
     - **Paso 2 — Registro del Motivo, Argumento y Departamento:**
       - El usuario selecciona un valor en **`Motivo de reubicación *`** entre las cinco (5) opciones vigentes del catálogo: `Iniciativa Torrero`, `Operatividad`, `Señal`, `Venta de Locales`, `Contractual`.
       - Opcionalmente, ingresa el sustento detallado en **`Argumento de reubicación`**.
       - Selecciona obligatoriamente el **`Departamento *`** donde se ubicará el sitio de reemplazo (ej. `LIMA`, `AREQUIPA`, `CUSCO`, `LA LIBERTAD`, `AMAZONAS`, etc.), dato indispensable para que el sistema genere de inmediato el **Código Único de reemplazo** con su prefijo departamental de 2 letras (`RN-SIT-001`).
     - **Paso 3 — Configuración Técnica, Nombre de Estación y Coordenadas Probables:**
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
     - **Paso 4 — Carga de Archivos de Sustento (Opcional para `Reubicación`):**
       - A diferencia de `Plan de Obras`, los archivos **`Presentación del sitio (ppt, pptx) **`** y **`Datos del sitio (xlsx, xls) **`** son **opcionales** cuando el origen es **`Reubicación`**. Si el usuario decide adjuntarlos, el sistema valida su formato (`.ppt`/`.pptx` y `.xlsx`/`.xls`) y que su peso no supere los **10 MB**.
     - **Paso 5 — Confirmación, Creación Transaccional del Req. Alta y Generación Inmediata del Código Único de Reemplazo:**
       - Al presionar **`GUARDAR`**, el sistema valida los campos obligatorios (incluyendo **`Departamento *`**, **`Código unico (Anterior)`** y **`Motivo de reubicación *`**), la nomenclatura y unicidad del **`Nombre estación *`**, la existencia del **`Código unico (Anterior)`** en el inventario y que dicho sitio anterior no posea ya otra reubicación activa en curso.
       - Si todas las validaciones son exitosas, el sistema ejecuta en una única transacción atómica:
         1. **Creación del Requerimiento de Alta por Reubicación:** Genera el registro con el código autogenerado **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`, `REQ-ALTA-REUB-2026&05-1069`) y estado inicial **`Por asignar`**.
         2. **Consumo del Banco de Nombres:** Si el **`Nombre estación *`** provino del banco de nombres disponibles, actualiza su estado a **Usado**.
         3. **Generación Inmediata del Código Único de Reemplazo (`RN-SIT-001`, `RN-SIT-002`, `RN-SIT-013`, `RN-SIT-019`):** A diferencia de los orígenes `Plan de Obras` y `Plan Regulatorio` (donde el Código Único recién nace en la Etapa 3 - Gestión de Búsqueda), para el origen **`Reubicación`** el sistema **genera inmediatamente en la Etapa 1 el nuevo Código Único de reemplazo** en el Inventario Maestro de Sitios:
            - Calcula el nuevo código único concatenando el prefijo de 2 letras del **`Departamento *`** seleccionado más el correlativo numérico de 5 dígitos (ej. `AM00566` para Amazonas, `LI12028` para Lima, `LL01538` para La Libertad).
            - Inicializa el nuevo Código Único con **Estado Global = `Inactivo`**, **Operatividad Global = `Inoperativo`**, **Estado de Requerimiento de Alta = `por-asignar`** y **Origen = `busqueda-saneamiento`** (modalidad `reubicacion`).
            - Vincula de forma bidireccional el nuevo Código Único de reemplazo con el **Código Único (Anterior)** y con el **Requerimiento de Alta de B&S** recién creado.
       - El sistema muestra en pantalla la notificación de éxito `"Los datos se han guardado correctamente."` junto con la notificación visible que informa el nuevo **`Código Único` de reemplazo** generado y el código **`REQ-ALTA-REUB-YYYY&MM-ID`**, redirigiendo a la bandeja **`LISTADO DE REQUERIMIENTOS DE ALTA`**.

- **Paso previo en la operación (✅ Entregado):**  
  1. **Canal Manual (por Excepción en B&S):** El Ingeniero de Planificación de Red (`Planificador`) con permiso de rol habilitado ingresa a **`Búsqueda y Saneamiento`** $\rightarrow$ Etapa 1: **`Gestión de Requerimiento de Alta`** $\rightarrow$ sub-pestaña **`CREAR REQUERIMIENTO DE ALTA`** y selecciona **`Reubicación`** en **`Origen de alta de sitio *`** (contando previamente con el sitio activo en el Inventario Maestro de Códigos Únicos `HU-SIT-001` y los catálogos base de `HU-SIT-043`).
  2. **Canal Automático (desde Baja de Sitio con Reubicación `R`):** El operador registra y aprueba la solicitud de **Baja de Sitio con Reubicación (`R`)** (`HU-SIT-063` / `FLUJO-SIT-BAJA-R`), la cual invoca transaccionalmente la creación automática del Requerimiento de Alta con origen `Reubicación` (`REQ-ALTA-REUB-YYYY&MM-ID`) y de su Código Único de reemplazo.

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez registrado el requerimiento **`REQ-ALTA-REUB-YYYY&MM-ID`** en estado **`Por asignar`**, este se visualiza en la bandeja **`LISTADO DE REQUERIMIENTOS DE ALTA`** (`HU-SIT-045`) indicando `Reubicacion` en el origen de alta (ej. registros `REQ-ALTA-REUB-2025&02-624` `TITA_REEM`, `REQ-ALTA-REUB-2025&02-623` `GRANADOS_REEM`, `REQ-ALTA-REUB-2025&02-621` `MUELLE_PISCO_REEM`, `REQ-ALTA-REUB-2025&02-620` `SAN_ROQUE_REEM`). A continuación, el usuario con rol **Administrador de Contratos / Inmobiliaria (`Designador` / `Administrador`)** selecciona el registro mediante la casilla de verificación y pulsa **`ASIGNAR SELECCIONADOS`**, dando inicio a la **Etapa 2: Recepción y Designación de Sitio (`HU-SIT-046`)**, donde el sistema generará el código de seguimiento con prefijo **`CSR-`** (`CSR-TOR-NUEVO-...` o `CSR-TOR-COLO-...`) en lugar del prefijo `CSA-`.

- **Premisa de Estado Operativo (✅ Entregado):**  
  - **Visibilidad de la opción `Reubicación`:** Habilitada en el selector `Origen de alta de sitio *` mediante permiso de rol / parametrización funcional para altas manuales por excepción, en coexistencia con el disparo automático desde Baja de Sitio con Reubicación (`R`).
  - **Condición del Sitio Anterior (`Código unico (Anterior)`):** Solo se pueden buscar y seleccionar sitios del Inventario Maestro que se encuentren en **Estado Global = `Activo`** y que no mantengan ya otro proceso de reubicación activo/en curso en B&S.
  - **Estado de nacimiento del Requerimiento y del Sitio de Reemplazo:** Todo Requerimiento de Alta por Reubicación nace en estado **`Por asignar`** (`REQ-ALTA-REUB-YYYY&MM-ID`) y genera inmediatamente en Etapa 1 su **Código Único de reemplazo** en el inventario maestro con **Estado Global = `Inactivo`**, **Operatividad Global = `Inoperativo`** y **Estado de Req. Alta = `por-asignar`**.

### Diagrama de Flujo Operativo (Mermaid)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Requerimiento de Alta por Reubicación"]) --> EntryChannel{"¿Canal de ingreso<br>de la Reubicación?"}

    %% Canal 1: Creación Manual por Excepción en B&S
    EntryChannel -- "1. Manual en B&S<br>(Permiso de Rol / Parametrización)" --> SelectOrigin["Seleccionar Origen de alta = 'Reubicación'<br>y desplegar bloque de 4 campos dinámicos"]
    SelectOrigin --> SelectPrevCU["Buscar y seleccionar Código unico (Anterior)<br>filtrado por Estado Global = 'Activo'"]
    SelectPrevCU --> PreloadName["Pre-cargar sugeridamente Nombre estación *<br>con '<Nombre_Anterior>_REEM'<br>(Editable por ingreso libre o Banco de Nombres)"]
    PreloadName --> FillRelocData["Seleccionar Motivo de reubicación *,<br>Argumento (opcional), Departamento *,<br>Tipo estación *, Coordenadas *, Altura * y Proveedor *"]
    FillRelocData --> ClickSave["Pulsar botón GUARDAR"]

    %% Canal 2: Disparo Automático desde Baja de Sitio (R)
    EntryChannel -- "2. Disparo Automático<br>desde Baja de Sitio (FLUJO-SIT-BAJA-R)" --> AutoPayload["Heredar datos del sitio activo en baja:<br>Código unico (Anterior), Departamento,<br>Tipo estación, Coordenadas y '<Nombre_Anterior>_REEM'"]
    AutoPayload --> ValidateRules

    ClickSave --> ValidateRules{"¿Cumple campos obligatorios,<br>formato/unicidad RN-SIT-006 y<br>sitio anterior activo sin colisión?"}
    ValidateRules -- "No" --> ShowErrors["Mostrar mensajes de validación en línea / alerta<br>y bloquear registro"] --> FillRelocData

    ValidateRules -- "Sí" --> AtomicTx["Ejecutar Transacción Atómica:<br>1. Crear Req. Alta 'REQ-ALTA-REUB-YYYY&MM-ID' en 'Por asignar'<br>2. Marcar nombre como 'Usado' en Banco (si aplica)<br>3. Crear inmediatamente Código Único de reemplazo<br>(Prefijo Depto + 5 dígitos) en estado Inactivo / Inoperativo"]
    AtomicTx --> ShowSuccess["Mostrar en pantalla notificación de éxito +<br>Nuevo Código Único de reemplazo +<br>REQ-ALTA-REUB-YYYY&MM-ID"]
    ShowSuccess --> GoToList(["👉 Redirigir a LISTADO DE REQUERIMIENTOS DE ALTA<br>(Listo para ASIGNAR SELECCIONADOS -> Etapa 2 CSR-)"])
```

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1. Estructura Visual del Formulario (`REQUERIMIENTO DE ALTA` — Modalidad `Reubicación`)
La pantalla presenta el encabezado **`REQUERIMIENTO DE ALTA`**, un botón superior derecho **`LISTAR`** para retornar a la bandeja principal, y una tarjeta central con una grilla de tres (3) columnas que incorpora la fila dinámica de **Reubicación** inmediatamente debajo de la primera fila:

1. **Fila 1:** `Origen de alta de sitio *` (`Reubicación`) | `Año Proyecto` | `Nombre Proyecto **`
2. **Fila 2 (Dinámica exclusiva de `Reubicación`):** `Código unico (Anterior)` (con ícono `ⓘ`) | `Motivo de reubicación *` | `Argumento de reubicación`
3. **Fila 3 (Dinámica de `Reubicación` + Estación):** `Departamento *` | `Tipo de estacion *` | *(Columna 3 condicional: `Subtipo` si es `EBC` / `Código unico (Banda Base)` si es `HBTS`)*
4. **Fila 4:** `Nombre estación *` (pre-cargado sugeridamente con `<Nombre_Anterior>_REEM`) | `Generar nombre de estación` (`1 Nombre`, `2 Nombres`, `3 Nombres`) + Botón **`GENERAR NOMBRES`**
5. **Fila 5:** `Latitud probable *` | `Longitud probable *` | `Altura ideal *`
6. **Fila 6:** `Radio (m) **` | `Proveedor (Vendor)` | `Frecuencias`
7. **Fila 7:** Zona de carga `Presentación del sitio (ppt, pptx) **` | Zona de carga `Datos del sitio (xlsx, xls) **`
8. **Nota informativa al pie del formulario:**
   - `* Campos obligatorios`
   - `** Campos obligatorios por origen Plan de Obras`
9. **Barra de acción inferior centrada:** Botón primario **`GUARDAR`**.

### 3.2. Matriz Detallada de Campos para Origen `Reubicación`

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **1. `Origen de alta de sitio *`** | Selector desplegable (`Select`) | **Sí (`*`)** | Catálogo: `Plan de Obras`, `Plan Regulatorio`, `Reubicación` *(opción habilitada por permiso de rol / parametrización para altas manuales por excepción en paralelo al disparo automático desde Baja de Sitio)*. Al seleccionar **`Reubicación`**, despliega dinámicamente los campos #4, #5, #6 y #7, y convierte en opcionales los campos marcados con `**`. Mensaje si vacío: `"El origen es obligatorio."` | ✅ Dato entregado y confirmado por el funcional. |
| **2. `Año Proyecto`** | Selector desplegable (`Select`) | No | Rango numérico de años desde `2010` hasta `2030`. Opcional cuando el origen es `Reubicación`. Si se envía con valor, debe ser numérico válido. | ✅ Dato entregado. |
| **3. `Nombre Proyecto **`** | Selector desplegable con búsqueda (`Select` buscable) | No | Catálogo maestro de Proyectos de B&S. Opcional cuando el origen es `Reubicación` (solo es obligatorio para `Plan de Obras`). | ✅ Dato entregado. |
| **4. `Código unico (Anterior)`** | Selector asíncrono con búsqueda y limpieza (`Async Select` + ícono `ⓘ`) | **Sí** | **Exclusivo de `Reubicación`.** Muestra ícono `ⓘ` con tooltip: *"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"*. Busca sitios en **Estado Global = `Activo`** por coincidencia de código único o nombre de estación (`<Código Único> - <Nombre Estación>`). Al seleccionar un sitio, **pre-carga sugeridamente** `<Nombre_Anterior>_REEM` en `Nombre estación *`. Valida existencia en el inventario. Mensajes: `"El código unico es obligatorio."` / `"No existe el codigo unico para reubicacion: <id>"`. | ✅ Dato entregado y confirmado por el funcional. |
| **5. `Motivo de reubicación *`** | Selector desplegable (`Select`) | **Sí (`*`)** en creación manual UI | **Exclusivo de `Reubicación`.** Catálogo oficial de 5 motivos: `Iniciativa Torrero`, `Operatividad`, `Señal`, `Venta de Locales`, `Contractual`. Permite clasificar la causa raíz del traslado del sitio. Mensaje si vacío en UI: `"El motivo de reubicacion es obligatorio."` *(En creación automática desde Baja de Sitio puede nacer vacío y exigirse al editar el requerimiento)*. | ✅ Dato entregado. |
| **6. `Argumento de reubicación`** | Área de texto multilínea (`TextArea`) | No | **Exclusivo de `Reubicación`.** Texto libre ingresado por el usuario para detallar la justificación técnica, comercial o legal de la reubicación. | ✅ Dato entregado. |
| **7. `Departamento *`** | Selector desplegable con búsqueda (`Select` buscable) | **Sí (`*`)** | **Exclusivo de `Reubicación` en Etapa 1.** Catálogo oficial de 25 Departamentos (`AMAZONAS`, `ANCASH`, `APURIMAC`, `AREQUIPA`, `AYACUCHO`, `CAJAMARCA`, `CALLAO`, `CUSCO`, `HUANCAVELICA`, `HUANUCO`, `ICA`, `JUNIN`, `LA LIBERTAD`, `LAMBAYEQUE`, `LIMA`, `LORETO`, `MADRE DE DIOS`, `MOQUEGUA`, `PASCO`, `PIURA`, `PUNO`, `SAN MARTIN`, `TACNA`, `TUMBES`, `UCAYALI`). Obligatorio tanto en validación de formulario en cliente como en servidor (`"El departamento es obligatorio."`). Determina el prefijo geográfico de 2 letras (`RN-SIT-001`) con el que se genera inmediatamente el **Código Único de reemplazo** al guardar. | ✅ Dato entregado y confirmado por el funcional. |
| **8. `Tipo de estacion *`** | Selector desplegable (`Select`) | **Sí (`*`)** | Catálogo de Tipos de Estación: `EBC`, `HBTS`. Controla la aparición condicional de `Subtipo` (si es `EBC`) o `Código unico (Banda Base)` (si es `HBTS`). Al cambiar su valor, limpia ambos campos dependientes. Mensaje si vacío: `"El tipo de estación es obligatorio."` | ✅ Dato entregado. |
| **9. `Subtipo`** | Selector desplegable (`Select`) | Condicional (Visible si `Tipo de estacion *` = `EBC`) | Catálogo de Subtipos de Estación: `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`. Solo se renderiza en pantalla cuando `Tipo de estacion *` es **`EBC`**. | ✅ Dato entregado. |
| **10. `Código unico (Banda Base)`** | Selector asíncrono con búsqueda y limpieza (`Async Select`) | Condicional (Visible si `Tipo de estacion *` = `HBTS`) | Inventario Maestro de Sitios filtrado por **Estado Global = `Activo`**. Solo se renderiza cuando `Tipo de estacion *` es **`HBTS`**. Permite buscar por texto predictivo un sitio activo y vincularlo como estación Banda Base. | ✅ Dato entregado. |
| **11. `Nombre estación *`** | Campo de texto (`Input Text`) con validación en tiempo real | **Sí (`*`)** | Al seleccionar el `Código unico (Anterior)` se **pre-carga sugeridamente** con `<Nombre_Anterior>_REEM` (o se hereda desde Baja de Sitio), manteniendo habilitado tanto el **ingreso/edición libre** como su reemplazo desde el **Banco de Nombres**. Valida en tiempo real (`debounce` de 500 ms) formato (`RN-SIT-006`) y unicidad global en B&S e Inventario de Códigos Únicos. Mensajes: `"El nombre planning es obligatorio"`, `"El nombre estación ya se encuentra registrado."` | ✅ Dato entregado y confirmado por el funcional. |
| **12. `Generar nombre de estación`** | Selector desplegable (`Select`) | No (Auxiliar) | Opciones: `1 Nombre`, `2 Nombres`, `3 Nombres`. Define la cantidad de palabras a concatenar con guion bajo (`_`) al pulsar el botón **`GENERAR NOMBRES`**. | ✅ Dato entregado. |
| **13. Botón `GENERAR NOMBRES`** | Botón de acción secundaria | No (Auxiliar) | Servicio aleatorio del Banco de Nombres Disponibles. Consulta nombres disponibles no utilizados ni registrados en B&S/Códigos Únicos y rellena automáticamente el campo `Nombre estación *`. Si no se seleccionó cantidad, muestra alerta: `"Por favor, seleccione un valor de la lista antes de generar nombres"`. | ✅ Dato entregado. |
| **14. `Latitud probable *`** | Campo de texto numérico (`Input Text`) | **Sí (`*`)** | Coordenada geográfica decimal negativa usando punto (`.`) como separador decimal (ej. `-12.0453`). Mensajes: `"La latitud probable es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser negativo"`, `"Use punto (.) como separador decimal, no coma (,)"`. | ✅ Dato entregado. |
| **15. `Longitud probable *`** | Campo de texto numérico (`Input Text`) | **Sí (`*`)** | Coordenada geográfica decimal negativa usando punto (`.`) como separador decimal (ej. `-77.0311`). Mensajes: `"La longitud probable es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser negativo"`, `"Use punto (.) como separador decimal, no coma (,)"`. | ✅ Dato entregado. |
| **16. `Altura ideal *`** | Campo de texto numérico (`Input Text`) | **Sí (`*`)** en UI | Valor numérico positivo en metros (ej. `30`, `24`). Mensajes en UI: `"La altura ideal es obligatoria"`, `"Ingrese un valor numérico válido"`, `"El número debe ser positivo"`, `"Use punto (.) como separador decimal, no coma (,)"`. | ✅ Dato entregado. |
| **17. `Radio (m) **`** | Campo de texto numérico (`Input Text`) | No | Radio de búsqueda en metros. Opcional cuando el origen es `Reubicación` (solo es obligatorio para `Plan de Obras`). Si se ingresa un valor, debe ser numérico positivo con punto decimal. | ✅ Dato entregado. |
| **18. `Proveedor (Vendor)`** | Selector desplegable (`Select`) | **Sí (`*`)** en UI | Catálogo de Proveedores RF: `ERICSSON`, `NOKIA`, `HUAWEI`. Identifica el fabricante de equipamiento de radiofrecuencia proyectado. Mensaje si vacío en UI: `"El Proveedor es obligatorio"`. | ✅ Dato entregado. |
| **19. `Frecuencias`** | Selector múltiple (`Multi-Select` con chips) | No | Catálogo de Frecuencias / Tecnologías (`1900`, `2100`, `2600`, `700`, `850`, `900`, `3500`, `5G NSA`, etc.). Permite seleccionar múltiples bandas de frecuencia. En el formulario de creación su obligatoriedad aplica solo para `Plan de Obras`, siendo opcional en `Reubicación`. | ✅ Dato entregado. |
| **20. `Presentación del sitio (ppt, pptx) **`** | Zona de carga de archivo (`Dropzone` / `File Input`) | No | Archivo local del usuario (`.ppt`, `.pptx`), máx. `10 MB`. Opcional cuando el origen es `Reubicación`. Si se adjunta, valida extensión y tamaño máximo (`10 MB`). Permite descargar o eliminar el archivo cargado antes de guardar. Mensajes: `"Formato no soportado"`, `"El archivo es muy grande"`. | ✅ Dato entregado. |
| **21. `Datos del sitio (xlsx, xls) **`** | Zona de carga de archivo (`Dropzone` / `File Input`) | No | Archivo local del usuario (`.xlsx`, `.xls`), máx. `10 MB`. Opcional cuando el origen es `Reubicación`. Si se adjunta, valida extensión y tamaño máximo (`10 MB`). Permite descargar o eliminar el archivo cargado antes de guardar. Mensajes: `"Formato no soportado"`, `"El archivo es muy grande"`. | ✅ Dato entregado. |
| **22. `Código de Requerimiento de Alta`** | Autogenerado por el sistema al guardar | Automático (`Sistema`) | Se genera al persistir el registro con la estructura **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`) y se muestra en pantalla al finalizar el guardado. | ✅ Dato entregado y confirmado por el funcional. |
| **23. `Estado del Requerimiento de Alta`** | Autogenerado por el sistema al guardar | Automático (`Sistema`) | Todo requerimiento nuevo nace invariablemente en estado **`Por asignar`** (`RN-SIT-020`). | ✅ Dato entregado. |
| **24. `Código Único de Reemplazo (Nuevo)`** | Autogenerado por el sistema al guardar | Automático (`Sistema`) | **Exclusivo de `Reubicación` en Etapa 1:** Al guardar el requerimiento, el sistema crea inmediatamente el nuevo Código Único en el Inventario Maestro (ej. `AM00566`, `LI12028`) con **Estado Global = `Inactivo`**, **Operatividad Global = `Inoperativo`**, vinculado al `Código unico (Anterior)` y al `Requerimiento de Alta`, y lo muestra siempre en pantalla junto al código `REQ-ALTA-REUB-YYYY&MM-ID`. | ✅ Dato entregado y confirmado por el funcional. |
| **25. Botón `GUARDAR`** | Botón Primario (Submit) | **Sí** | Ejecuta las validaciones de campos obligatorios, nomenclatura/unicidad de estación y existencia/disponibilidad del sitio anterior, dispara la transacción atómica de creación y redirige al listado. | ✅ Dato entregado. |

### 3.3. Matriz Comparativa de Obligatoriedad para `Reubicación`: Creación Manual UI vs. Regla de Servidor vs. Creación Automática desde Baja de Sitio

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

### 3.4. Definiciones Funcionales To-Be Validadas (Alineación As-Is $\rightarrow$ To-Be)
Los siguientes cinco (5) lineamientos funcionales han sido validados y confirmados por el Analista Funcional para estandarizar el comportamiento To-Be de la historia `HU-SIT-044`:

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

> 🚫 **Fuera de Alcance para esta HU:**
> - Creación individual para orígenes estándar `Plan de Obras`, `Plan Regulatorio` y `Plan Easy Macro` (cubierto en `HU-SIT-043`).
> - Bandeja de gestión, consulta de detalle, edición de requerimientos, eliminación lógica en estado `Por asignar`, truncamiento temprano en estado `Asignado` y asociación manual de Código Único (cubierto en `HU-SIT-045`).
> - Selección y designación de sitio en Etapa 2 donde se genera el Código de Seguimiento con prefijo `CSR-` (cubierto en `HU-SIT-046`).
> - Bandeja, solicitud y las 4 fases de desmontaje del módulo de Baja de Sitio con Reubicación (`R`) (cubierto en `HU-SIT-063` a `HU-SIT-066`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeo de las reglas del catálogo `01_glosario/reglas_negocio/` y reglas específicas validadas para `HU-SIT-044`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-001`** | **Generación de Código Único por Departamento** | Todo Código Único se compone de un prefijo de 2 letras correspondiente al Departamento donde se ubica físicamente la estación (`LI` compartido para Lima y Callao, `AM` Amazonas, `AN` Áncash, `AP` Apurímac, `AR` Arequipa, `AY` Ayacucho, `CA` Cajamarca, `CU` Cusco, `HV` Huancavelica, `HN` Huánuco, `IC` Ica, `JU` Junín, `LL` La Libertad, `LA` Lambayeque, `LO` Loreto, `MD` Madre de Dios, `MO` Moquegua, `PA` Pasco, `PI` Piura, `PU` Puno, `SM` San Martín, `TA` Tacna, `TU` Tumbes y `UC` Ucayali), seguido de un correlativo numérico de 5 dígitos (ej. `AM00566`, `LI12028`). En la modalidad **`Reubicación`**, este código único de reemplazo se genera **de manera inmediata al registrar el Requerimiento de Alta en la Etapa 1**. | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-002`** | **Estado Inicial del Sitio Creado desde B&S** | Todo Código Único generado automáticamente desde el flujo de Búsqueda y Saneamiento nace invariablemente con **Estado Global = `Inactivo`** y **Operatividad Global = `Inoperativo`**, permaneciendo así hasta culminar las aprobaciones correspondientes. | ✅ Validado. |
| **`RN-SIT-005`** | **Reserva y Consumo de Nombres del Banco** | Al utilizar un nombre generado desde el Banco de Nombres para registrar un Requerimiento de Alta, dicho nombre pasa inmediatamente a condición de **Usado**, impidiendo su reutilización en otros requerimientos o sitios. | ✅ Validado. |
| **`RN-SIT-006`** | **Unicidad y Formato de Nombre de Estación** | El **`Nombre estación *`** (ya sea pre-cargado sugeridamente como `<Nombre_Anterior>_REEM`, ingresado libremente o generado del Banco de Nombres) no puede duplicarse contra ningún requerimiento existente en B&S ni contra ningún sitio del Inventario de Códigos Únicos, y debe cumplir: 1) Solo letras (`A-Z`), números (`0-9`) y guiones bajos (`_`); 2) Sin iniciar ni terminar con `_` ni contener `__`; 3) Máximo **4 términos** separados por `_`; 4) Sin términos repetidos; 5) Sin palabras reservadas (`ADMIN`, `ROOT`, `SYSTEM`); 6) Primer término solo letras; términos intermedios solo letras; último término solo letras o solo números. | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-013`** | **Trazabilidad de Reubicación — Sitio Anterior vs. Nuevo** | Todo requerimiento con origen **`Reubicación`** exige vincular obligatoriamente el **`Código unico (Anterior)`** de un sitio existente en estado **`Activo`** (que no tenga otra reubicación activa en curso) y el **`Motivo de reubicación *`**, dejando enlazados de forma permanente el sitio saliente, el requerimiento de alta (`REQ-ALTA-REUB-YYYY&MM-ID`) y el nuevo Código Único de reemplazo generado. | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-019`** | **Nomenclatura de Códigos de Req. Alta y Seguimiento para Reubicación** | En la **Etapa 1 (Requerimiento de Alta)**, todo requerimiento con origen **`Reubicación`** recibe el código autogenerado con prefijo **`REQ-ALTA-REUB-YYYY&MM-ID`** (ej. `REQ-ALTA-REUB-2026&11-1093`). Al avanzar a la **Etapa 2 (Asignación)**, genera un Código de Seguimiento con prefijo **`CSR-`** (`CSR-TOR-NUEVO-YYYY&MM-ID` o `CSR-TOR-COLO-YYYY&MM-ID`), diferenciándose del prefijo `CSA-` usado en altas nuevas. | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-020`** | **Estado Inicial del Requerimiento de Alta** | Todo Requerimiento de Alta recién creado nace invariablemente en el estado **`Por asignar`**, quedando disponible en la bandeja `LISTADO DE REQUERIMIENTOS DE ALTA` para su asignación en la Etapa 2. | ✅ Validado. |
| **`RN-SIT-024`** | **Validación de Coordenadas Geográficas en B&S** | Los campos **`Latitud probable *`** y **`Longitud probable *`** son obligatorios y deben ingresarse como valores numéricos decimales negativos (correspondientes al hemisferio sur / oeste para el territorio peruano), utilizando exclusivamente el punto (`.`) como separador decimal. | ✅ Validado. |
| **`RN-SIT-025`** | **Restricción de Formato y Tamaño de Archivos Adjuntos en Etapa 1** | Cuando se adjuntan opcionalmente archivos en un requerimiento de **`Reubicación`**, el campo **`Presentación del sitio`** acepta únicamente `.ppt` o `.pptx` y el campo **`Datos del sitio`** acepta únicamente `.xlsx` o `.xls`, con un límite máximo de **10 MB** por archivo. | ✅ Validado. |
| **`RN-GLO-002`** | **Trazabilidad, Auditoría y Control de Rol** | Toda creación de Requerimiento de Alta por Reubicación y del Código Único de reemplazo valida el permiso de rol/parametrización del operador y registra la fecha/hora exacta de creación y el identificador del usuario autenticado que ejecutó la operación. | ✅ Validado y confirmado por el funcional. |
| **`RN-GLO-006`** | **Integridad Transaccional** | El registro del Requerimiento de Alta (`REQ-ALTA-REUB-...`), el consumo del nombre en el Banco de Nombres, la generación inmediata del Código Único de reemplazo en el inventario maestro y el almacenamiento de los archivos adjuntos (si los hubiera) se ejecutan dentro de una misma transacción atómica; ante cualquier fallo, se revierte la operación completa. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito e Información de Códigos Generados:**
  - `MSG-SIT-044-01`: *"Los datos se han guardado correctamente."* (Notificación Toast de éxito al guardar satisfactoriamente el Requerimiento de Alta por Reubicación).
  - `MSG-SIT-044-02`: Encabezado: *"Codigo Unico"* — Cuerpo: *"{codigo_unico_reemplazo} | {req_alta_codigo}"* (Notificación visible obligatoria en pantalla informando el nuevo **Código Único de reemplazo** generado, ej. `AM00566`, junto con el código **`REQ-ALTA-REUB-YYYY&MM-ID`**).

- **Mensajes de Ayuda Contextual y Alertas Operativas (UI):**
  - `MSG-SIT-044-03`: *"En caso que se marque Plan de Reubicación se deberá escribir el código único a reubicar (anterior)"* (Tooltip informativo al pasar el cursor sobre el ícono `ⓘ` del campo `Código unico (Anterior)`).
  - `MSG-SIT-044-13`: *"Por favor, seleccione un valor de la lista antes de generar nombres"* (Alerta al pulsar `GENERAR NOMBRES` sin haber elegido cantidad en `Generar nombre de estación`).

- **Mensajes de Error y Bloqueo (Validación en Cliente y Servidor):**
  - `MSG-SIT-044-04`: *"El origen es obligatorio."* (Campo `Origen de alta de sitio *` vacío al pulsar `GUARDAR`).
  - `MSG-SIT-044-05`: *"El código unico es obligatorio."* (Campo `Código unico (Anterior)` vacío cuando el origen es `Reubicación`).
  - `MSG-SIT-044-06`: *"No existe el codigo unico para reubicacion: {id}"* (Error de negocio en servidor cuando el `Código unico (Anterior)` enviado no existe en el Inventario Maestro de Sitios).
  - `MSG-SIT-044-07`: *"El motivo de reubicacion es obligatorio."* (Campo `Motivo de reubicación *` vacío cuando el origen es `Reubicación`).
  - `MSG-SIT-044-08`: *"El departamento es obligatorio."* (Campo `Departamento *` vacío en validación de cliente o servidor cuando el origen es `Reubicación`).
  - `MSG-SIT-044-09`: *"El tipo de estación es obligatorio."* (Campo `Tipo de estacion *` vacío al pulsar `GUARDAR`).
  - `MSG-SIT-044-10`: *"El nombre planning es obligatorio"* / *"El nombre de estacion es obligatorio."* (Campo `Nombre estación *` vacío al pulsar `GUARDAR`).
  - `MSG-SIT-044-11`: *"El nombre estación ya se encuentra registrado."* (El `Nombre estación *` ya existe en otro Requerimiento de Alta de B&S o en el Inventario de Códigos Únicos).
  - `MSG-SIT-044-12`: *"Solo se permiten letras, números y guiones bajos (_)."* / *"No puede comenzar ni terminar con guion bajo (_)."* / *"No se permiten guiones bajos consecutivos (__)."* / *"Solo se permiten hasta 4 términos separados por guion bajo (_)."* / *"No se permiten términos repetidos."* / *"El nombre contiene palabras no permitidas."* / *"El primer término solo debe contener letras."* (Incumplimiento de reglas de formato `RN-SIT-006` en `Nombre estación *`).
  - `MSG-SIT-044-14`: *"La latitud probable es obligatoria"* / *"La longitud probable es obligatoria"* (Campos de coordenadas vacíos).
  - `MSG-SIT-044-15`: *"Use punto (.) como separador decimal, no coma (,)"* / *"Ingrese un valor numérico válido"* / *"El número debe ser negativo"* (Coordenadas con formato inválido o valor positivo).
  - `MSG-SIT-044-16`: *"La altura ideal es obligatoria"* / *"Ingrese un valor numérico válido"* / *"El número debe ser positivo"* (Campo `Altura ideal *` vacío o con valor no numérico / negativo).
  - `MSG-SIT-044-17`: *"El Proveedor es obligatorio"* (Campo `Proveedor (Vendor)` vacío al pulsar `GUARDAR`).
  - `MSG-SIT-044-18`: *"Formato no soportado"* / *"El archivo es muy grande"* (Archivo opcional cargado en `Presentación del sitio` o `Datos del sitio` con extensión no permitida o peso mayor a 10 MB).

### Tabla Consolidada del Catálogo de Mensajes (`HU-SIT-044`)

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
| `MSG-SIT-044-15` | Validación UI | `Latitud probable *` o `Longitud probable *` con coma decimal, valor positivo o caracteres no numéricos | `"Use punto (.) como separador decimal, no coma (,)"* / `"Ingrese un valor numérico válido"` / `"El número debe ser negativo"` |
| `MSG-SIT-044-16` | Validación UI | Campo `Altura ideal *` vacío o con valor no numérico / negativo | `"La altura ideal es obligatoria"` / `"Ingrese un valor numérico válido"` / `"El número debe ser positivo"` |
| `MSG-SIT-044-17` | Validación UI | Campo `Proveedor (Vendor)` vacío al pulsar `GUARDAR` | `"El Proveedor es obligatorio"` |
| `MSG-SIT-044-18` | Validación UI | Archivo opcional cargado en `Presentación del sitio` o `Datos del sitio` con extensión no permitida o peso mayor a 10 MB | `"Formato no soportado"` / `"El archivo es muy grande"` |

- ✅ **Estado del Catálogo de Mensajes:** Todos los textos de éxito, notificación de Código Único + `REQ-ALTA-REUB`, ayuda contextual (`ⓘ`) y validaciones de campo se encuentran relevados y confirmados.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario de Creación para Origen `Reubicación`
* **Archivo local:** [`assets/formulario_crear_req_alta_origen_reubicacion_busqueda_saneamiento.png`](assets/formulario_crear_req_alta_origen_reubicacion_busqueda_saneamiento.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  - En la primera fila se observa seleccionado **`Reubicación`** en **`Origen de alta de sitio *`**, junto a **`Año Proyecto`** y **`Nombre Proyecto **`**.
  - En la segunda fila se observa el despliegue dinámico de los tres campos propios de la vinculación:
    1. **`Código unico (Anterior)`** (con el ícono informativo `ⓘ` en la esquina superior derecha del campo y placeholder `Seleccione`).
    2. **`Motivo de reubicación *`** (selector desplegable con placeholder `Seleccione`).
    3. **`Argumento de reubicación`** (área de texto multilínea redimensionable).
  - En la tercera fila se observa el campo dinámico **`Departamento *`** (`Seleccione`) junto a **`Tipo de estacion *`**.
  - En las filas siguientes se visualizan **`Nombre estación *`**, **`Generar nombre de estación`** + botón **`GENERAR NOMBRES`**, **`Latitud probable *`**, **`Longitud probable *`**, **`Altura ideal *`**, **`Radio (m) **`**, **`Proveedor (Vendor)`**, **`Frecuencias`**, las dos zonas de carga de archivos (**`Presentación del sitio (ppt, pptx) **`** y **`Datos del sitio (xlsx, xls) **`**), las leyendas `* Campos obligatorios` / `** Campos obligatorios por origen Plan de Obras` y el botón **`GUARDAR`**.
* **Comportamiento esperado en el nuevo sistema:** Habilitar la opción **`Reubicación`** mediante permiso de rol/parametrización (en coexistencia con el disparo automático desde Baja de Sitio), exigir validación en cliente de **`Departamento *`**, pre-cargar sugeridamente `<Nombre_Anterior>_REEM` en **`Nombre estación *`** al elegir el **`Código unico (Anterior)`** (permitiendo ingreso libre y Banco de Nombres) y mostrar siempre en pantalla el nuevo **Código Único de reemplazo** junto con el código **`REQ-ALTA-REUB-YYYY&MM-ID`**.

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

### Referencia Visual 02: Visualización de Requerimientos de Reubicación (`REQ-ALTA-REUB-...`) en el Listado de Requerimientos de Alta
* **Archivo local:** [`assets/listado_req_alta_busqueda_saneamiento.png`](assets/listado_req_alta_busqueda_saneamiento.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  En la grilla de **`LISTADO DE REQUERIMIENTOS DE ALTA`** se visualizan múltiples requerimientos nacidos bajo la modalidad **`Reubicacion`** en estado **`Por asignar`**, listos para ser seleccionados con la casilla de verificación y enviados a la Etapa 2 mediante el botón **`ASIGNAR SELECCIONADOS`**:
  - `REQ-ALTA-REUB-2025&02-624` | Estación: `TITA_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
  - `REQ-ALTA-REUB-2025&02-623` | Estación: `GRANADOS_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
  - `REQ-ALTA-REUB-2025&02-621` | Estación: `MUELLE_PISCO_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
  - `REQ-ALTA-REUB-2025&02-620` | Estación: `SAN_ROQUE_REEM` | Tipo: `EBC` | Origen de Alta: `Reubicacion` | Estado: `Por asignar`
* **Comportamiento esperado en el nuevo sistema:** Mostrar inmediatamente los requerimientos `REQ-ALTA-REUB-YYYY&MM-ID` en estado `Por asignar` dentro de la bandeja para su posterior selección y envío a la Etapa 2 (`HU-SIT-046`), donde recibirán un código de seguimiento con prefijo `CSR-`.

![Listado de Requerimientos de Alta con registros REQ-ALTA-REUB](assets/listado_req_alta_busqueda_saneamiento.png)

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (si aplica):** Módulo Web de Sites Inventory — Ruta `/search-sanitation/req-alta` (Sub-pestaña `Crear Requerimiento de Alta` — Modalidad `Reubicación`)  
- **Jira / Ticket Origen:** `HL-SIT-003` / `HU-SIT-044`  
- **Figma / UX:** Basado en paridad funcional As-Is validada mediante capturas operativas en `04_borradores/HU-SIT-044/assets/`

### Matriz de Trazabilidad Documental del Repositorio

| Artefacto Relacionado | Ruta / Referencia en el Repositorio | Relación con `HU-SIT-044` |
| :--- | :--- | :--- |
| **Matriz de Procesos del Dominio Sites Inventory** | [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) | Delimitación de la Épica `HL-SIT-003` y alcance de `HU-SIT-044` frente a `HU-SIT-043`, `HU-SIT-045`, `HU-SIT-046` y `HU-SIT-063`. |
| **Flujo Oficial de Proceso B&S** | [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`) | Compuerta de origen `Reubicación`, generación inmediata del Código Único de reemplazo en estado `Inactivo`/`Inoperativo`, nomenclatura `REQ-ALTA-REUB-YYYY&MM-ID` y transición al código de seguimiento `CSR-` en Etapa 2. |
| **Flujo Oficial de Baja de Sitio con Reubicación** | [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`) | Articulación entre el proceso de Baja de Sitio con Reubicación (`R`) y el nacimiento del Requerimiento de Alta por Reubicación en B&S. |
| **Glosario de Dominio Sites Inventory** | [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) | Lenguaje ubicuo de Búsqueda y Saneamiento, motivos de reubicación, estados y catálogo de mensajes oficiales. |
| **Catálogo de Reglas de Negocio Sites Inventory** | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) | Reglas `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-013`, `RN-SIT-019`, `RN-SIT-020`, `RN-SIT-024` y `RN-SIT-025`. |
| **Catálogo de Reglas Globales** | [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) | Reglas `RN-GLO-002` (Auditoría y control de rol) y `RN-GLO-006` (Integridad transaccional y archivos de sustento). |
| **Catálogo de Roles y Permisos Transversales** | [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) | Definición de actores, roles RBAC y parametrización de permisos por perfil. |
| **Historias Predecesoras y Sucesoras Directas** | [`04_borradores/HU-SIT-043/HU-SIT-043-input.md`](../HU-SIT-043/HU-SIT-043-input.md) y [`04_borradores/HU-SIT-045/HU-SIT-045-input.md`](../HU-SIT-045/HU-SIT-045-input.md) | `HU-SIT-043` cubre los orígenes de Plan en Etapa 1; `HU-SIT-045` gobierna la bandeja `LISTADO DE REQUERIMIENTOS DE ALTA` donde se gestionan los registros creados en `HU-SIT-044`. |
