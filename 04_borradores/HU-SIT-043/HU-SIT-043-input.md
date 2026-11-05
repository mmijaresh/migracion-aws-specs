---
id: HU-SIT-043
title: Creación Individual de Requerimiento de Alta Estándar (Plan de Obras, Plan Regulatorio y Plan Easy Macro)
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-063
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-024
  - RN-GLO-002
  - RN-GLO-006
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Levantado y Auditado  
> **Dominio:** `sites_inventory` (Sub-contexto: `busqueda_y_saneamiento`)  
> **Épica / Historia Madre:** `HL-SIT-003` — Gestión del Ciclo de Vida de Búsqueda y Saneamiento de Sitios (B&S)  
> **Flujo de Proceso Relacionado:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS` — Fase 1: Planificación / Creación Req. Alta)  
> **Fecha de Levantamiento:** 2026-11-05  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en los insumos funcionales, capturas de pantalla o verificada directamente en el comportamiento del sistema actual (As-Is) y grabación de sesión.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o discrepancias funcionales detectadas en el sistema actual que el analista funcional debe confirmar antes de pasar a `05_historias/`.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-043`  
  *(✅ Asignado según la descomposición oficial de la Épica `HL-SIT-003`).*
- **Título de la Historia:** Creación Individual de Requerimiento de Alta Estándar (Plan de Obras, Plan Regulatorio y Plan Easy Macro)  
  *(✅ Delimitado a los tres orígenes de alta estándar; la variante por origen `Reubicación` se gestiona de forma independiente en `HU-SIT-044`).*
- **Sistema Origen (Legacy):** Site Inventory.  
  *(✅ Identificado en el levantamiento funcional).*
- **Módulo Funcional y Ruta de Navegación:**  
  - **Path de Interfaz:** `/search-sanitation/#!` (Endpoint de creación: `POST /bs/requerimiento-altas`).  
  - **Menú Lateral Izquierdo:** `SITE INVENTORY` $\rightarrow$ `BUSQUEDA & SANEAMIENTO`.  
  - **Breadcrumb Superior:** `Inicio / Busqueda & Saneamiento`.  
  - **Stepper Horizontal de 8 Etapas:** Etapa activa `1. GESTIÓN DE REQUERIMIENTO DE ALTA`.  
  - **Sub-pestaña Activa:** `CREAR REQUERIMIENTO DE ALTA`.
- **Rol de Usuario (Como):** Usuario autenticado con rol **`Planificador`** o **`Administrador`** que cuente con los permisos de seguridad **`Visualizar Codigo Unico Bs`** y **`Crear Req. Alta`**.  
  *(✅ Verificado en la validación de sesión y permisos del sistema actual).*
- **Acción / Necesidad (Quiero):** Registrar de manera individual un nuevo Requerimiento de Alta de sitio para los orígenes estándar (**`Plan de Obras`**, **`Plan Regulatorio`** o **`Plan Easy Macro`**), ingresando o autogenerando un nombre único de estación bajo las reglas de nomenclatura vigentes, seleccionando el proyecto, el tipo de estación (`EBC` con su subtipo celular o `HBTS` con opción de asociar un Código Único de Banda Base), la ubicación geográfica probable (incluyendo dirección y ubigeo cuando el origen es `Plan Easy Macro`), los parámetros físicos/RF de búsqueda (altura ideal, radio, proveedor/vendor y frecuencias) y adjuntando los documentos técnicos de sustento (`Presentación del sitio` en formato `.ppt/.pptx` y `Datos del sitio` en formato `.xlsx/.xls`).  
  *(✅ Definido a partir de las capturas de pantalla, validaciones de interfaz/servidor y flujo `FLUJO-SIT-BYS`).*
- **Valor / Beneficio (Para):** Iniciar formalmente la **Fase 1 (Planificación)** del ciclo de vida de Búsqueda y Saneamiento (B&S), generando de forma automática un **Código de Requerimiento de Alta** único con estructura `REQ-ALTA-PLAN-YYYY&MM-ID` e inicializando el requerimiento en estado **`Por asignar`** dentro del listado de requerimientos de alta, desde donde posteriormente podrá ser seleccionado y enviado a la Etapa 2 (`HU-SIT-046`).  
  *(✅ Alineado con `RN-SIT-019`, `RN-SIT-020` y el flujo oficial `FLUJO-SIT-BYS`).*

---

## 2. Contexto Operativo y Flujo del Proceso

### 2.1 Contexto Actual del Negocio (✅ Entregado)
El proceso de **Búsqueda y Saneamiento (B&S)** comprende 8 etapas secuenciales para la adquisición, saneamiento legal, electrificación y puesta en servicio de nuevos emplazamientos de telecomunicaciones. Todo el flujo se inicia en la **Etapa 1: Gestión de Requerimiento de Alta**, donde el equipo de Planificación (`Planificador`) registra la necesidad de cobertura o capacidad para un nuevo sitio a través de los planes estándar de despliegue (**Plan de Obras**, **Plan Regulatorio** o **Plan Easy Macro**), estableciendo la ubicación probable, el radio de búsqueda, la configuración de radiofrecuencia requerida y los documentos técnicos preliminares.

### 2.2 Paso Previo y Secuencia de Operación (✅ Entregado y Verificado)
1. **Ingreso al Módulo y Control de Acceso por Rol:**  
   - El usuario autenticado ingresa a la ruta `/search-sanitation/#!` desde el menú lateral `SITE INVENTORY` $\rightarrow$ `BUSQUEDA & SANEAMIENTO`.  
   - El sistema presenta el stepper horizontal con las **8 etapas del proceso B&S**:
     1. `1. GESTIÓN DE REQUERIMIENTO DE ALTA`
     2. `2. RECEPCIÓN Y DESIGNACIÓN DE SITIO`
     3. `3. GESTIÓN DE BÚSQUEDA`
     4. `4. GESTIÓN DE PROYECTO`
     5. `5. GESTIÓN DE ADMINISTRATIVA`
     6. `6. GESTIÓN DE ENTREGA DE OBRA`
     7. `7. GESTIÓN DE ENERGÍA`
     8. `8. GESTIÓN DE IMPLEMENTACIÓN`
   - Dentro de la Etapa 1 (`1. GESTIÓN DE REQUERIMIENTO DE ALTA`), el sistema muestra dos sub-pestañas: `CREAR REQUERIMIENTO DE ALTA` y `LISTADO DE REQUERIMIENTOS DE ALTA`.  
   - **Habilitación del Formulario:** El sistema verifica si el usuario autenticado posee el rol **`Planificador`** o **`Administrador`** (y el permiso `Crear Req. Alta`). Si no posee dicho rol, todos los controles del formulario y el botón `Guardar` permanecen deshabilitados (`disabled`) y la sub-pestaña de creación se bloquea.
2. **Selección del Origen de Alta y Proyecto:**  
   - El usuario selecciona el **Origen de alta de sitio \*** entre las opciones estándar: `Plan de Obras`, `Plan Regulatorio` o `Plan Easy Macro`.  
   - Selecciona el **Año Proyecto** (obligatorio para `Plan de Obras` y `Plan Regulatorio`) y el **Nombre Proyecto \*\*** (obligatorio para `Plan de Obras`, alimentado desde el catálogo de proyectos de B&S gestionado en `HU-SIT-063`).
3. **Campos Adicionales de Ubicación cuando el Origen es `Plan Easy Macro`:**  
   - Al seleccionar **`Plan Easy Macro`**, el formulario despliega dinámicamente cuatro controles adicionales de localización antes del tipo de estación:
     - **Dirección** (campo de texto libre).
     - **Departamento \*** (lista desplegable de Departamentos).
     - **Provincia \*\*** (lista desplegable dependiente del Departamento).
     - **Distrito \*\*** (lista desplegable dependiente de la Provincia).
4. **Configuración del Tipo de Estación y Campos Dinámicos:**  
   - El usuario selecciona el **Tipo de estacion \*** (`EBC` o `HBTS`):
     - Si selecciona **`EBC`**, el sistema despliega debajo el selector dependiente **Subtipo** (`MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`), el cual es exigido por el servidor al guardar una estación `EBC`.
     - Si selecciona **`HBTS`**, el sistema oculta el subtipo y despliega el buscador asíncrono **Código unico (Banda Base)**, permitiendo buscar y asociar de manera **opcional** un Código Único existente y en estado `Activo` dentro del inventario general de sitios.
5. **Definición o Generación Automática del Nombre de Estación:**  
   - El usuario puede digitar manualmente el **Nombre estación \*** (el cual se valida en tiempo real mediante el endpoint `/uniquecode/validation-station-name` verificando que cumpla las reglas de caracteres, guiones bajos y máximo 4 términos, además de unicidad global) o presionar el botón **`GENERAR NOMBRES`** (*"Click para generar un nombre."*).  
   - Al pulsar **`GENERAR NOMBRES`**, el sistema invoca `/bs/generar-nombre-estacion`, obtiene un nombre aleatorio libre desde el **Banco de Nombres de Estación** (ej. `COMIDA_TRADICIONAL`, `LUZ_CITADINA`, `LUNA_LUMINOSA`) y lo asigna automáticamente al campo **Nombre estación \*** disparando su validación.
6. **Ingreso de Coordenadas Probables y Parámetros RF:**  
   - El usuario ingresa la **Latitud probable \*** (ej. `-12.654654`) y la **Longitud probable \*** (ej. `-12.456456`) en grados decimales negativos con punto decimal (`.`).  
   - Ingresa la **Altura ideal \*** (obligatoria en todos los orígenes) y el **Radio (m) \*\*** (obligatorio cuando el origen es `Plan de Obras`).  
   - Selecciona el **Proveedor (Vendor) de Equipamiento RF** (obligatorio, mostrando los proveedores `ERICSSON`, `NOKIA` y `HUAWEI`) y las **Frecuencias** en el selector múltiple (obligatorio seleccionar al menos una opción cuando el origen es `Plan de Obras`).
7. **Carga de Archivos de Sustento y Guardado:**  
   - El usuario selecciona los archivos **Presentación del sitio (ppt, pptx) \*\*** (máx. `10 MB`) y **Datos del sitio (xlsx, xls) \*\*** (máx. `10 MB`). Ambos archivos son obligatorios cuando el origen es `Plan de Obras` y opcionales para `Plan Regulatorio` y `Plan Easy Macro`.  
   - Al presionar **`Guardar`**, el sistema muestra el indicador `"Cargando..."`, ejecuta las validaciones de formulario y de servidor (`POST /bs/requerimiento-altas`), almacena los archivos, retira definitivamente del Banco de Nombres el nombre de estación utilizado, genera el **Código de Requerimiento de Alta** con formato `REQ-ALTA-PLAN-YYYY&MM-ID` (ej. `REQ-ALTA-PLAN-2026&11-1135`), inicializa el requerimiento en estado **`Por asignar`**, despliega la notificación `"Los datos se han guardado correctamente."` y limpia el formulario.

### 2.3 Paso Posterior en la Operación (✅ Entregado y Corregido)
- Una vez guardado el registro, el nuevo Requerimiento de Alta se visualiza en la sub-pestaña **`LISTADO DE REQUERIMIENTOS DE ALTA`** (`HU-SIT-045`) con el **Estado de req. alta** igual a **`Por asignar`**, mostrando sus columnas operativas (`Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Latitud Probable`, `Logitud Probable`, `Cod. Seguimiento` vacío, `Estado de req. alta`, `Etapa de alta` vacía, `Fecha creación` y `Usuario creación`) y habilitando su casilla de selección (checkbox) al inicio de la fila.
- **Transición hacia la Etapa 2:** El Requerimiento de Alta **no** pasa automáticamente a la Etapa 2 al crearse; recién se dirige a la Etapa 2 (**`2. RECEPCIÓN Y DESIGNACIÓN DE SITIO`**, `HU-SIT-046`) cuando el usuario en la bandeja **`LISTADO DE REQUERIMIENTOS DE ALTA`** selecciona uno o más requerimientos mediante sus casillas de verificación (checkboxes) y hace clic en el botón **`ASIGNAR SELECCIONADOS`**, acción que redirige a la Etapa 2 para realizar la recepción y designación de tipo de construcción y empresa torrera.

### 2.4 Alcance Excluido — Frontera con otras Historias de la Épica `HL-SIT-003` (✅ Entregado)
Para garantizar el aislamiento modular y evitar solapamientos funcionales, **NO forman parte del alcance de `HU-SIT-043`**:
- **Variante de Creación por Origen `Reubicación`:** La selección de `Reubicación` en el combo de origen y sus campos específicos (`Código unico (Anterior)`, `Motivo de reubicación *`, `Argumento de reubicación` y `Departamento *`) se especifican exclusivamente en **`HU-SIT-044`**.
- **Bandeja `LISTADO DE REQUERIMIENTOS DE ALTA`, Selección para Asignar y Acciones de Fila:** La consulta paginada del listado, filtros, el botón `ASIGNAR SELECCIONADOS` y las acciones del menú de fila (`⋮`: *Editar*, *Eliminar*, *Truncar* y *Asociar Código Único*) se especifican en **`HU-SIT-045`**.
- **Recepción y Designación de Sitio (Etapa 2):** La recepción de los requerimientos seleccionados y la designación de Torrero y tipo de construcción se especifican en **`HU-SIT-046`**.
- **Importación Masiva de Requerimientos de Alta:** El flujo de carga masiva en 3 pasos mediante archivo `.csv` se especifica en **`HU-SIT-061`**.
- **Mantenimiento del Catálogo de Proyectos B&S:** El CRUD maestro de proyectos que alimenta el selector `Nombre Proyecto **` se especifica en **`HU-SIT-063`**.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Estructura de Navegación Superior y Sub-pestañas

| Componente de Interfaz | Tipo de Control | Comportamiento Funcional | Estado / Verificación |
| :--- | :--- | :--- | :--- |
| **Breadcrumb Superior** | Ruta de navegación | Muestra `Inicio / Busqueda & Saneamiento`. | ✅ Verificado en captura. |
| **Stepper de 8 Etapas B&S** | Barra de progreso / Pestañas numeradas (`1` a `8`) | Muestra las 8 fases del ciclo de vida B&S. Al ingresar a `/search-sanitation/#!`, se posiciona en `1. GESTIÓN DE REQUERIMIENTO DE ALTA`. | ✅ Verificado en captura y grabación. |
| **Sub-pestaña `CREAR REQUERIMIENTO DE ALTA`** | Pestaña secundaria | Presenta el formulario de registro individual de Requerimiento de Alta. Los controles del formulario solo se habilitan si el usuario tiene rol `Planificador` o `Administrador`. | ✅ Verificado en formulario y backend. |
| **Sub-pestaña `LISTADO DE REQUERIMIENTOS DE ALTA`** | Pestaña secundaria | Conmuta la vista hacia la bandeja de consulta, selección (`ASIGNAR SELECCIONADOS`) y gestión de requerimientos creados (`HU-SIT-045`). | ✅ Verificado en captura. |

---

### 3.2 Matriz Detallada de Campos del Formulario `CREAR REQUERIMIENTO DE ALTA`

| # | Etiqueta en Interfaz | Tipo de Componente | Obligatoriedad | Fuente de Datos / Catálogo / Regla de Formato | Comportamiento Funcional y Dinámico | Estado / Observación |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| **1** | **Origen de alta de sitio \*** | Lista desplegable (`Select`) | **Sí (`*`)** | Catálogo cerrado de orígenes de alta en B&S. En alcance de `HU-SIT-043`:<br>1. `Plan de Obras` (`plan-obras`)<br>2. `Plan Regulatorio` (`plan-regulatorio`)<br>3. `Plan Easy Macro` (`plan-easy-macro`)<br>*(Nota: La opción `Reubicación` se aborda en `HU-SIT-044`).* | Determina qué campos condicionales (`**`) son obligatorios al guardar y despliega los campos adicionales de dirección y ubigeo cuando se elige `Plan Easy Macro`. Placeholder: `Selecciona una opción`. | ✅ Verificado en capturas y código del formulario. |
| **2** | **Año Proyecto** | Lista desplegable (`Select`) | **Condicional** | Años de proyecto parametrizados en el sistema (`2024`, `2025`, `2026`, `2027`, `2029`, `2030`). Placeholder: `Selecciona una opción`. | **Obligatorio** cuando el origen es **`Plan de Obras`** o **`Plan Regulatorio`** (emite alerta `"El Año Proyecto es obligatorio"`). **Opcional** cuando el origen es **`Plan Easy Macro`**. | ✅ Verificado en validación del formulario. |
| **3** | **Nombre Proyecto \*\*** | Lista desplegable con búsqueda (`Select` searchable) | **Condicional (`**`)** | Catálogo de Proyectos de B&S activos (`GET /bs/project`, gestionado en `HU-SIT-063`, ej. `Plan 171`, `Plan 173`, `Plan 2025`, `Plan 2026`). Placeholder: `Selecciona una opción`. | **Obligatorio** únicamente cuando el origen es **`Plan de Obras`** (emite alerta `"El Nombre Proyecto es obligatorio"`). **Opcional** para `Plan Regulatorio` y `Plan Easy Macro`. | ✅ Verificado en validación del formulario. |
| **4** | **Dirección** *(Dinámico en `Plan Easy Macro`)* | Caja de texto (`Text Input`) | **Opcional** *(Visible solo en `Plan Easy Macro`)* | Texto libre descriptivo de la dirección física propuesta. | Se despliega dinámicamente al costado de `Nombre Proyecto **` únicamente cuando se selecciona **`Plan Easy Macro`**. | ✅ Verificado en captura de `Plan Easy Macro`. |
| **5** | **Departamento \*** *(Dinámico en `Plan Easy Macro`)* | Lista desplegable (`Select` searchable) | **Sí (`*`)** *(Visible en `Plan Easy Macro`)* | Catálogo de Departamentos (`/departments`). Placeholder: `Selecciona una opción`. | Se despliega dinámicamente cuando el origen es **`Plan Easy Macro`**. Al seleccionarse un departamento, filtra el catálogo de Provincias dependientes. | ✅ Verificado en captura de `Plan Easy Macro`.<br>⚠️ **Ver Nota de Alineación Backend** en Sección 3.4. |
| **6** | **Provincia \*\*** *(Dinámico en `Plan Easy Macro`)* | Lista desplegable (`Select` searchable) | **Condicional (`**`)** *(Visible en `Plan Easy Macro`)* | Catálogo de Provincias dependiente del Departamento seleccionado. Placeholder: `Selecciona una opción`. | Se despliega dinámicamente cuando el origen es **`Plan Easy Macro`**. Al seleccionarse una provincia, filtra el catálogo de Distritos dependientes. | ✅ Verificado en captura de `Plan Easy Macro`.<br>⚠️ Confirmar si `Provincia **` y `Distrito **` son obligatorios siempre que se elija `Plan Easy Macro`. |
| **7** | **Distrito \*\*** *(Dinámico en `Plan Easy Macro`)* | Lista desplegable (`Select` searchable) | **Condicional (`**`)** *(Visible en `Plan Easy Macro`)* | Catálogo de Distritos dependiente de la Provincia seleccionada. Placeholder: `Selecciona una opción`. | Se despliega dinámicamente cuando el origen es **`Plan Easy Macro`**. | ✅ Verificado en captura de `Plan Easy Macro`. |
| **8** | **Tipo de estacion \*** | Lista desplegable (`Select`) | **Sí (`*`)** | Catálogo de Tipos de Estación (`/stations-types`, filtrado a `ID = 1` y `ID = 2`):<br>- `EBC`<br>- `HBTS`<br>Placeholder: `Selecciona una opción`. | **Obligatorio** en todos los orígenes (`"El tipo de la estación es obligatorio"`). Actúa como disparador dinámico:<br>- Si se selecciona **`EBC`**, despliega el selector **Subtipo**.<br>- Si se selecciona **`HBTS`**, oculta el subtipo y despliega el buscador **Código unico (Banda Base)**. | ✅ Verificado en formulario y backend. |
| **9** | **Subtipo** *(Dinámico cuando Tipo = `EBC`)* | Lista desplegable dependiente (`Select`) | **Sí** *(cuando Tipo = `EBC`)* | Catálogo de Subtipos de estación (`/stations-types-subtypes/1`):<br>`MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`. Placeholder: `Selecciona una opción`. | Solo es visible cuando **Tipo de estacion \*** es **`EBC`**. El servidor valida que sea un subtipo válido de `EBC` (`"El subtipo de estación no es válido."`). | ✅ Verificado en formulario, grabación y backend. |
| **10** | **Código unico (Banda Base)** *(Dinámico cuando Tipo = `HBTS`)* | Buscador asíncrono limpiable (`Select` searchable & clearable) | **No (Opcional)** *(cuando Tipo = `HBTS`)* | Consulta asíncrona al inventario de Códigos Únicos en estado `Activo` (`siteState = 1`). Placeholder: `Selecciona una opción`. | Solo es visible cuando **Tipo de estacion \*** es **`HBTS`**. Su selección es **opcional**; si el usuario informa un Código Único, el sistema verifica que exista en el inventario y que su estado sea `Activo`. | ✅ Confirmado y verificado en código del formulario y backend. |
| **11** | **Nombre estación \*** | Caja de texto (`Text Input`) | **Sí (`*`)** | Cadena sujeta a validación de estructura (`/uniquecode/validation-station-name`) y unicidad global (`RN-SIT-006`):<br>- Solo letras (`a-z`, `A-Z`, `ñ`, `Ñ`), números (`0-9`) y guion bajo (`_`).<br>- No puede iniciar ni terminar con `_`, ni tener `__` consecutivos.<br>- Máximo **4 términos** separados por `_`, sin términos repetidos.<br>- Términos prohibidos: `ADMIN`, `ROOT`, `SYSTEM`.<br>- Si tiene 1 término: solo letras.<br>- Si tiene 2 a 4 términos: los términos intermedios solo admiten letras (sin números) y el último término debe ser solo letras o solo números. | Permite digitar manualmente el nombre de la estación o autocompletarlo mediante el botón **`Generar nombres`**. Se valida al enviar el formulario y contra el inventario general y B&S para evitar duplicados. | ✅ Verificado íntegramente en la regla de validación del sistema. |
| **12** | **Generar nombre de estación** (`Generar nombres` / `GENERAR NOMBRES`) | Botón de acción secundaria con indicador de carga (`Spinner`) | **No (Asistente opcional)** | Invoca `GET /bs/generar-nombre-estacion` sobre el **Banco de Nombres de Estación** disponibles. Leyenda adjunta: *"Click para generar un nombre."* | Mientras consulta muestra un spinner y deshabilita el botón. Al responder `HTTP 200`, escribe el nombre aleatorio en **Nombre estación \*** y ejecuta su validación. **Efecto al Guardar:** El nombre utilizado se elimina definitivamente del Banco de Nombres para no ser reutilizado. | ✅ Verificado en formulario y servicio de guardado. |
| **13** | **Latitud probable \*** | Caja de texto numérica (`TextField` con `inputMode="numeric"`) | **Sí (`*`)** | Valor numérico decimal negativo con separador de punto (`.`), ej. `-12.654654`. | **Obligatorio** en todos los orígenes (`"La latitud probable es obligatoria"` / `"Ingrese un valor numérico válido"`). | ✅ Verificado en formulario y grabación. |
| **14** | **Longitud probable \*** | Caja de texto numérica (`TextField` con `inputMode="numeric"`) | **Sí (`*`)** | Valor numérico decimal negativo con separador de punto (`.`), ej. `-12.456456`. | **Obligatorio** en todos los orígenes (`"La longitud probable es obligatoria"` / `"Ingrese un valor numérico válido"`). | ✅ Verificado en formulario y grabación. |
| **15** | **Altura ideal \*** | Caja de texto numérica (`TextField`) | **Sí (`*`)** | Valor numérico expresado en metros (ej. `20`, `24`, `30`). | **Obligatorio** en todos los orígenes (`"La altura ideal es obligatoria"` / `"Ingrese un valor numérico válido"`). | ✅ Verificado en formulario y grabación. |
| **16** | **Radio (m) \*\*** | Caja de texto numérica (`TextField`) | **Condicional (`**`)** | Valor numérico expresado en metros (ej. `5`, `50`, `100`). | **Obligatorio** únicamente cuando el origen es **`Plan de Obras`** (emite alerta `"El radio es obligatorio"`). **Opcional** para `Plan Regulatorio` y `Plan Easy Macro` (si se deja vacío, el servidor almacena `0`). | ✅ Verificado en formulario y servicio de guardado. |
| **17** | **Proveedor (Vendor) de Equipamiento RF** | Lista desplegable asíncrona limpiable (`AsyncSelectCustom`) | **Sí** | Empresas de tipo `Proveedor` (`id_tipo_empresa = 2`), filtradas en el formulario a las 3 opciones:<br>- `ERICSSON`<br>- `NOKIA`<br>- `HUAWEI`<br>Placeholder: `Selecciona una opción`. | **Obligatorio** en todos los orígenes mediante validación de esquema (`"El Proveedor es obligatorio"`). | ✅ Verificado en el esquema de validación y filtro `loadVendors` del formulario. |
| **18** | **Frecuencias** | Lista desplegable de selección múltiple (`SelectMultiple` searchable) | **Condicional** | Combinaciones `Tecnología - Frecuencia` (`GET /bs/frequencysTecnology`):<br>`GSM - 850`, `GSM - 900`, `GSM - 1900`, `UMTS - 850`, `UMTS - 1900`, `LTE - 2100`, `LTE - 700`, `LTE - 900`, `LTE - 1900`, `LTE - 850` (incluyendo sufijo de meta-nombre si existe). Placeholder: `Seleccione...`. | **Obligatorio** cuando el origen es **`Plan de Obras`** (`"Debes seleccionar al menos una frecuencia"`).En el validador del servidor también se verifica su presencia al persistir el requerimiento. | ✅ Verificado en formulario y backend.<br>⚠️ **Ver Nota de Alineación Backend** en Sección 3.4 para `Plan Regulatorio` y `Plan Easy Macro`. |
| **19** | **Presentación del sitio (ppt, pptx) \*\*** | Selector de archivo (`TextFile`) | **Condicional (`**`)** | Extensiones permitidas: `.ppt`, `.pptx`. Tamaño máximo: **`10 MB`** (`10,485,760` bytes). Leyenda: `(.ppt,.pptx) (10MB máx)`. | **Obligatorio** cuando el origen es **`Plan de Obras`** (`"Porfavor cargue/suba su archivo de Presentación del sitio"`). **Opcional** para `Plan Regulatorio` y `Plan Easy Macro`. Si se adjunta un archivo en cualquier origen, valida extensión (`"Formato no soportado"`) y peso (`"El archivo es muy grande"`). | ✅ Verificado en formulario y backend. |
| **20** | **Datos del sitio (xlsx, xls) \*\*** | Selector de archivo (`TextFile`) | **Condicional (`**`)** | Extensiones permitidas: `.xlsx`, `.xls`. Tamaño máximo: **`10 MB`** (`10,485,760` bytes). Leyenda: `(.xlsx,.xls) (10MB máx)`. | **Obligatorio** cuando el origen es **`Plan de Obras`** (`"Porfavor cargue/suba su archivo de Datos del sitio"`). **Opcional** para `Plan Regulatorio` y `Plan Easy Macro`. Si se adjunta un archivo en cualquier origen, valida extensión (`"Formato no soportado"`) y peso (`"El archivo es muy grande"`). | ✅ Verificado en formulario y backend. |
| **21** | **Guardar** | Botón de acción primaria (`Submit`) | **N/A** | Deshabilitado si el usuario no tiene rol `Planificador` o `Administrador`, o mientras se procesa el envío (`disableForm`). | Ejecuta las validaciones de esquema y condicionales por origen, envía la petición `multipart/form-data` a `POST /bs/requerimiento-altas`, muestra el toast `"Los datos se han guardado correctamente."` y limpia todos los campos del formulario (`reset`). | ✅ Verificado en código del formulario. |

---

### 3.3 Matriz Exacta de Obligatoriedad según Origen de Alta Estándar

| Campo del Formulario | Origen: `Plan de Obras` | Origen: `Plan Regulatorio` | Origen: `Plan Easy Macro` | Regla de Validación Verificada |
| :--- | :---: | :---: | :---: | :--- |
| **Origen de alta de sitio \*** | **Obligatorio** | **Obligatorio** | **Obligatorio** | Validado siempre en formulario y servidor. |
| **Año Proyecto** | **Obligatorio** | **Obligatorio** | Opcional | Exigido en el envío para `Plan de Obras` y `Plan Regulatorio` (`"El Año Proyecto es obligatorio"`). |
| **Nombre Proyecto \*\*** | **Obligatorio** | Opcional | Opcional | Exigido en el envío únicamente para `Plan de Obras` (`"El Nombre Proyecto es obligatorio"`). |
| **Dirección** | *(No visible)* | *(No visible)* | Opcional | Visible únicamente cuando se selecciona `Plan Easy Macro`. |
| **Departamento \*** | *(No visible)* | *(No visible)* | **Obligatorio (`*`)** | Visible y marcado con `*` cuando se selecciona `Plan Easy Macro`. |
| **Provincia \*\*** y **Distrito \*\*** | *(No visible)* | *(No visible)* | **Condicional (`**`)** | Visibles y dependientes en cascada cuando se selecciona `Plan Easy Macro`. |
| **Tipo de estacion \*** (`EBC` / `HBTS`) | **Obligatorio** | **Obligatorio** | **Obligatorio** | Validado siempre en formulario y servidor. |
| **Subtipo** | **Obligatorio si `EBC`** | **Obligatorio si `EBC`** | **Obligatorio si `EBC`** | Visible y exigido únicamente cuando `Tipo de estacion *` = `EBC`. |
| **Código unico (Banda Base)** | **Opcional si `HBTS`** | **Opcional si `HBTS`** | **Opcional si `HBTS`** | Visible solo cuando `Tipo de estacion *` = `HBTS`; no es obligatorio. |
| **Nombre estación \*** | **Obligatorio** | **Obligatorio** | **Obligatorio** | Validación de nomenclatura (máx. 4 términos con `_`) y unicidad global. |
| **Latitud probable \*** y **Longitud probable \*** | **Obligatorio** | **Obligatorio** | **Obligatorio** | Numérico decimal negativo obligatorio en todos los orígenes. |
| **Altura ideal \*** | **Obligatorio** | **Obligatorio** | **Obligatorio** | Numérico obligatorio en todos los orígenes. |
| **Radio (m) \*\*** | **Obligatorio** | Opcional (`0` por defecto) | Opcional (`0` por defecto) | Exigido únicamente para `Plan de Obras` (`"El radio es obligatorio"`). |
| **Proveedor (Vendor) de Equipamiento RF** | **Obligatorio** | **Obligatorio** | **Obligatorio** | Exigido por validación de esquema en todos los orígenes (`"El Proveedor es obligatorio"`). |
| **Frecuencias** | **Obligatorio** | Opcional en UI / Requerido en Servidor | Opcional en UI / Requerido en Servidor | En UI solo se exige en `Plan de Obras`, pero el servidor actual valida su presencia en todos los orígenes. |
| **Presentación del sitio (ppt, pptx) \*\*** | **Obligatorio** | Opcional | Opcional | Exigido únicamente para `Plan de Obras` (máx. `10 MB`). |
| **Datos del sitio (xlsx, xls) \*\*** | **Obligatorio** | Opcional | Opcional | Exigido únicamente para `Plan de Obras` (máx. `10 MB`). |

---

### 3.4 ⚠️ Puntos de Alineación Funcional/Técnica para el Sistema To-Be

1. **Persistencia Completa de Campos de `Plan Easy Macro` en el Servidor:**
   - En la interfaz de usuario para **`Plan Easy Macro`** (ver captura en Sección 6.2), se despliegan los campos **`Dirección`**, **`Departamento *`**, **`Provincia **`** y **`Distrito **`**. Sin embargo, en el validador actual del servidor se omitió incluir `plan-easy-macro` dentro de la lista de orígenes permitidos y solo se guarda `Departamento` cuando el origen es `Reubicación`.
   - ⚠️ **[POR CONFIRMAR]:** Confirmar que en la migración To-Be el servicio backend debe aceptar formalmente el origen `plan-easy-macro` y persistir **`Dirección`**, **`Departamento`**, **`Provincia`** y **`Distrito`**, precisando además si `Provincia **` y `Distrito **` son siempre obligatorios al elegir `Plan Easy Macro`.
2. **Alineación de `Frecuencias` entre Interfaz y Servidor para `Plan Regulatorio` y `Plan Easy Macro`:**
   - En la validación del formulario web, `Frecuencias` solo se exige cuando el origen es `Plan de Obras`, pero el validador del servidor exige `tecnologias_frecuencias` como obligatorio para cualquier origen.
   - ⚠️ **[POR CONFIRMAR]:** Confirmar si el campo **Frecuencias** debe ser obligatorio para todos los orígenes o únicamente para `Plan de Obras`.

---

## 4. Reglas de Negocio Aplicables

| Código RN | Nombre de la Regla | Descripción Funcional Aplicada a `HU-SIT-043` | Fuente / Catálogo |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | Control de Acceso Estricto Basado en Roles y Permisos (RBAC) | El registro de un Requerimiento de Alta está permitido únicamente a usuarios autenticados con rol **`Planificador`** o **`Administrador`** y permiso **`Crear Req. Alta`**. Si el usuario no cumple esta condición, el formulario se mantiene deshabilitado (`disableForm = true`) y cualquier intento de envío muestra `"No tiene permisos para realizar esta acción."` o `"Acción denegada !"`. | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) |
| **`RN-SIT-006`** | Reglas de Estructura, Nomenclatura y Unicidad Global del Nombre de Estación | El campo **Nombre estación \*** debe cumplir obligatoriamente las siguientes reglas de validación:<br>1. **Caracteres permitidos:** Exclusivamente letras (`a-z`, `A-Z`, `ñ`, `Ñ`), dígitos (`0-9`) y guion bajo (`_`). No se admiten espacios, guiones medios (`-`) ni otros símbolos.<br>2. **Uso del guion bajo (`_`):** No puede iniciar ni terminar con `_`, ni contener guiones bajos consecutivos (`__`).<br>3. **Cantidad y unicidad de términos:** Al dividirse por `_`, admite un máximo de **4 términos**, prohibiéndose términos repetidos dentro del mismo nombre.<br>4. **Términos reservados prohibidos:** Ningún término puede ser `ADMIN`, `ROOT` o `SYSTEM` (insensible a mayúsculas/minúsculas).<br>5. **Composición por cantidad de términos:** Si consta de **1 solo término**, debe contener únicamente letras. Si consta de **2 a 4 términos**, los términos intermedios (anteriores al último) no pueden contener números (solo letras), y el **último término** debe estar compuesto exclusivamente por solo letras o exclusivamente por solo números.<br>6. **Unicidad Global:** El nombre no debe existir previamente ni en los Requerimientos de Alta de B&S ni en el Inventario General de Códigos Únicos. | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) |
| **`RN-SIT-013`** | Formato de Coordenadas Geográficas en Grados Decimales | Los campos **Latitud probable \*** y **Longitud probable \*** son obligatorios y exigen valores numéricos decimales negativos utilizando el punto (`.`) como separador decimal (ej. `-12.654654`). | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) |
| **`RN-SIT-019`** | Nomenclatura Oficial del Código de Requerimiento de Alta (`REQ-ALTA-PLAN-YYYY&MM-ID`) | Al persistir exitosamente un Requerimiento de Alta con origen estándar (`Plan de Obras`, `Plan Regulatorio` o `Plan Easy Macro`), el sistema genera automáticamente el código único del requerimiento bajo el formato **`REQ-ALTA-PLAN-YYYY&MM-ID`**, donde `YYYY` es el año de creación, `MM` el mes en dos dígitos e `ID` el correlativo secuencial autogenerado (ej. `REQ-ALTA-PLAN-2026&11-1135`). | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) |
| **`RN-SIT-020`** | Inicialización en Estado `Por asignar` y Pase Manual a Etapa 2 | Todo nuevo Requerimiento de Alta creado nace en estado **`Por asignar`** dentro del `LISTADO DE REQUERIMIENTOS DE ALTA`. Su pase a la Etapa 2 (`2. RECEPCIÓN Y DESIGNACIÓN DE SITIO`) se realiza posteriormente cuando el operador selecciona uno o varios requerimientos en estado `Por asignar` desde el listado y pulsa el botón **`ASIGNAR SELECCIONADOS`**. | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) |
| **`RN-SIT-024`** | Generación Aleatoria y Consumo Definitivo del Banco de Nombres de Estación | El botón **`Generar nombres`** obtiene un nombre aleatorio disponible desde el Banco de Nombres de Estación (`/bs/generar-nombre-estacion`). Al guardarse el Requerimiento de Alta, si el nombre registrado pertenece a dicho banco, el sistema lo elimina definitivamente del banco para evitar que vuelva a ser sugerido. | Regla de dominio B&S verificada en el sistema actual. |
| **`RN-SIT-025`** | Dependencia Dinámica por Tipo de Estación (`EBC` vs. `HBTS`) | 1. Si **Tipo de estacion \*** es **`EBC`**, se despliega y exige seleccionar un **Subtipo** válido (`MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`).<br>2. Si **Tipo de estacion \*** es **`HBTS`**, se despliega el buscador **Código unico (Banda Base)** como campo **opcional**, filtrando únicamente Códigos Únicos en estado **`Activo`**. | Regla de dominio B&S verificada en el sistema actual. |
| **`RN-GLO-002`** | Trazabilidad y Auditoría Transaccional | Toda creación registra automáticamente la fecha y hora exacta (`YYYY-MM-DD HH:mm:ss`), el usuario creador (`req_alta_created_user`) y el evento `creacion` en la bitácora de auditoría. | [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) |
| **`RN-GLO-006`** | Validación de Formato y Peso Máximo en Carga de Archivos (`10 MB`) | Los archivos adjuntos admiten un peso máximo de **`10 MB`** (`10,485,760` bytes):<br>- **Presentación del sitio:** Extensiones `.ppt` o `.pptx` (obligatorio en `Plan de Obras`).<br>- **Datos del sitio:** Extensiones `.xlsx` o `.xls` (obligatorio en `Plan de Obras`). | [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) |

---

## 5. Catálogo de Mensajes Esperados (Éxito, Validación y Error)

### 5.1 Mensajes de Proceso y Notificaciones (Toast / Modal)

| Tipo de Mensaje | Texto Exacto del Mensaje en el Sistema | Condición de Disparo / Contexto en Pantalla |
| :--- | :--- | :--- |
| **Estado de Carga (Toast Loading)** | `Cargando...` | Se muestra inmediatamente al presionar el botón `Guardar` mientras se procesan las validaciones y la petición al servidor. |
| **Éxito en Guardado (Toast Success)** | `Los datos se han guardado correctamente.` | Se muestra en la parte superior central al recibir confirmación exitosa (`HTTP 200`) de `POST /bs/requerimiento-altas`, procediendo a limpiar el formulario. |
| **Error en Generador de Nombres (Toast Error)** | `Hubo un error, inténtelo nuevamente.` | Cuando falla la petición `GET /bs/generar-nombre-estacion` o no existen nombres disponibles en el banco. |
| **Error de Permisos en Cliente (Toast Error)** | `No tiene permisos para realizar esta acción.` | Cuando un usuario sin rol `Planificador` ni `Administrador` intenta ejecutar el guardado. |
| **Error de Autorización `HTTP 403` (Toast Error)** | `Acción denegada !` | Cuando el servidor rechaza la petición con código de estado `HTTP 403 Forbidden`. |
| **Error Inesperado de Red/Servidor (Toast Error)** | `Algo salió mal, por favor intente nuevamente.` | Cuando ocurre una excepción de red o fallo no controlado sin estructura de errores de validación. |

### 5.2 Mensajes de Validación de Campos en Formulario y Servidor

| Campo Evaluado | Texto Exacto del Mensaje de Validación | Condición de Disparo |
| :--- | :--- | :--- |
| **Origen de alta de sitio \*** | `El origen de alta de sitio es obligatorio` / `El origen de alta no es válido.` | Cuando no se selecciona una opción en `Origen de alta de sitio *`. |
| **Año Proyecto** | `El Año Proyecto es obligatorio` | Cuando el origen es `Plan de Obras` o `Plan Regulatorio` y no se selecciona el `Año Proyecto`. |
| **Nombre Proyecto \*\*** | `El Nombre Proyecto es obligatorio` | Cuando el origen es `Plan de Obras` y no se selecciona el `Nombre Proyecto **`. |
| **Tipo de estacion \*** | `El tipo de la estación es obligatorio` | Cuando no se selecciona una opción en `Tipo de estacion *`. |
| **Subtipo (`EBC`)** | `El subtipo de estación no es válido.` | Cuando `Tipo de estacion *` es `EBC` y no se selecciona un subtipo válido. |
| **Código unico (Banda Base) (`HBTS`)** | `El código único (banda base) no se encuentra registrado.` / `El código único (banda base) debe estar en estado Activo.` | Cuando para una estación `HBTS` se envía opcionalmente un Código Único de Banda Base que no existe o no está en estado `Activo`. |
| **Nombre estación \*** *(Obligatoriedad y Unicidad)* | `El nombre planning es obligatorio` / `El nombre de la estación es obligatorio.` / `El nombre estación ya se encuentra registrado.` | Cuando el campo está vacío o cuando el nombre ya existe en B&S o en el Inventario General de Códigos Únicos. |
| **Nombre estación \*** *(Reglas de Nomenclatura)* | - `El nombre contiene caracteres no permitidos.`<br>- `El nombre no puede iniciar ni terminar con guion bajo.`<br>- `No se permiten guiones bajos consecutivos.`<br>- `El nombre puede tener como máximo 4 términos.`<br>- `No se permiten términos repetidos.`<br>- `El nombre contiene términos no permitidos.`<br>- `El nombre debe contener solo letras.`<br>- `Los términos intermedios no pueden contener números.`<br>- `El último término debe ser solo letras o solo números.` | Validaciones ejecutadas por `/uniquecode/validation-station-name` sobre la estructura del nombre de la estación (`RN-SIT-006`). |
| **Latitud probable \*** | `La latitud probable es obligatoria` / `Ingrese un valor numérico válido` | Cuando `Latitud probable *` está vacía o contiene caracteres no numéricos. |
| **Longitud probable \*** | `La longitud probable es obligatoria` / `Ingrese un valor numérico válido` | Cuando `Longitud probable *` está vacía o contiene caracteres no numéricos. |
| **Altura ideal \*** | `La altura ideal es obligatoria` / `Ingrese un valor numérico válido` | Cuando `Altura ideal *` está vacía o contiene caracteres no numéricos. |
| **Radio (m) \*\*** | `El radio es obligatorio` | Cuando el origen es `Plan de Obras` y el campo `Radio (m) **` está vacío. |
| **Proveedor (Vendor) de Equipamiento RF** | `El Proveedor es obligatorio` | Cuando no se selecciona un proveedor en `Proveedor (Vendor) de Equipamiento RF`. |
| **Frecuencias** | `Debes seleccionar al menos una frecuencia` | Cuando el origen es `Plan de Obras` y no se ha seleccionado ninguna frecuencia. |
| **Presentación del sitio (ppt, pptx) \*\*** | - `Porfavor cargue/suba su archivo de Presentación del sitio` *(en `Plan de Obras`)*<br>- `Formato no soportado`<br>- `El archivo es muy grande`<br>- `Archivo presentacion del sitio no válido.` | Cuando falta el archivo en `Plan de Obras`, la extensión no es `.ppt/.pptx` o el tamaño supera `10 MB`. |
| **Datos del sitio (xlsx, xls) \*\*** | - `Porfavor cargue/suba su archivo de Datos del sitio` *(en `Plan de Obras`)*<br>- `Formato no soportado`<br>- `El archivo es muy grande`<br>- `Archivo datos del sitio no válido.` | Cuando falta el archivo en `Plan de Obras`, la extensión no es `.xlsx/.xls` o el tamaño supera `10 MB`. |

---

## 6. Evidencias Visuales y Wireframes Funcionales

### 6.1 Evidencia Visual 1: Formulario Estándar `CREAR REQUERIMIENTO DE ALTA`
- **Archivo en Assets:** [`assets/formulario_crear_req_alta_busqueda_saneamiento.png`](assets/formulario_crear_req_alta_busqueda_saneamiento.png)
- **Descripción Funcional de la Captura:**  
  Muestra la vista inicial del formulario en la Etapa **`1. GESTIÓN DE REQUERIMIENTO DE ALTA`** $\rightarrow$ sub-pestaña **`CREAR REQUERIMIENTO DE ALTA`** con los campos base (`Origen de alta de sitio *`, `Año Proyecto`, `Nombre Proyecto **`, `Tipo de estación *`, `Nombre estación *`, botón `GENERAR NOMBRES`, `Latitud probable *`, `Longitud probable *`, `Altura ideal *`, `Radio (m) **`, `Proveedor`, `Frecuencias`, `Presentación del sitio (ppt, pptx) **`, `Datos del sitio (xlsx, xls) **` y botón `GUARDAR`).

### 6.2 Evidencia Visual 2: Formulario con Origen `Plan Easy Macro` Seleccionado
- **Archivo en Assets:** [`assets/formulario_crear_req_alta_plan_easy_macro.png`](assets/formulario_crear_req_alta_plan_easy_macro.png)
- **Descripción Funcional de la Captura:**  
  Muestra el formulario cuando se selecciona **`Plan Easy Macro`** en `Origen de alta de sitio *`, evidenciando la disposición en grilla de 2 columnas y el despliegue dinámico de los campos **`Dirección`**, **`Departamento *`**, **`Provincia **`** y **`Distrito **`**:

```text
+----------------------------------------------------------------------------------------------------------+
|  [ CREAR REQUERIMIENTO DE ALTA ]                    |   LISTADO DE REQUERIMIENTOS DE ALTA                |
+----------------------------------------------------------------------------------------------------------+
|  Origen de alta de sitio *                          |  Año Proyecto                                      |
|  [ Plan Easy Macro                              v ] |  [ Selecciona una opción                       v ] |
|                                                     |                                                    |
|  Nombre Proyecto **                                 |  Dirección                                         |
|  [ Selecciona una opción                        v ] |  [                                               ] |
|                                                     |                                                    |
|  Departamento *                                     |  Provincia **                                      |
|  [ Selecciona una opción                        v ] |  [ Selecciona una opción                       v ] |
|                                                     |                                                    |
|  Distrito **                                        |  Tipo de estacion *                                |
|  [ Selecciona una opción                        v ] |  [ Selecciona una opción                       v ] |
|                                                     |                                                    |
|  Nombre estación *                                  |  Generar nombre de estación                        |
|  [                                                ] |  [ GENERAR NOMBRES ] Click para generar un nombre. |
|                                                     |                                                    |
|  Latitud probable *                                 |  Longitud probable *                               |
|  [                                                ] |  [                                               ] |
|                                                     |                                                    |
|  Altura ideal *                                     |  Radio (m) **                                      |
|  [                                                ] |  [                                               ] |
|                                                     |                                                    |
|  Proveedor (Vendor) de Equipamiento RF              |  Frecuencias                                       |
|  [ Selecciona una opción                        v ] |  [ Seleccione...                               v ] |
|                                                     |                                                    |
|  Presentación del sitio (ppt, pptx) **              |  Datos del sitio (xlsx, xls) **                    |
|  [ Seleccionar archivo | Ningún archivo selecc.   ] |  [ Seleccionar archivo | Ningún archivo selecc.  ] |
|  (.ppt,.pptx) (10MB máx)                            |  (.xlsx,.xls) (10MB máx)                           |
+----------------------------------------------------------------------------------------------------------+
```

### 6.3 Evidencia Visual 3: Bandeja `LISTADO DE REQUERIMIENTOS DE ALTA` y Pase a Etapa 2
- **Archivo en Assets:** [`assets/listado_req_alta_busqueda_saneamiento.png`](assets/listado_req_alta_busqueda_saneamiento.png)
- **Descripción Funcional de la Captura:**  
  Muestra la sub-pestaña **`LISTADO DE REQUERIMIENTOS DE ALTA`** donde se listan los requerimientos recién creados (ej. `REQ-ALTA-PLAN-2026&11-1135` `COMIDA_TRADICIONAL` tipo `HBTS`, `REQ-ALTA-PLAN-2026&11-1134` `LUZ_CITADINA` tipo `EBC`, `REQ-ALTA-PLAN-2026&11-1133` `LUNA_LUMINOSA` tipo `EBC`) con las columnas:
  - Casilla de selección (`Checkbox`, visible únicamente para registros con estado `Por asignar`) y menú de acciones de fila (`⋮`).
  - `Código Req. Alta`
  - `Nombre de Estación`
  - `Tipo de estación`
  - `Latitud Probable`
  - `Logitud Probable`
  - `Cod. Seguimiento` (en blanco mientras está `Por asignar`)
  - `Estado de req. alta` (`Por asignar`)
  - `Etapa de alta` (en blanco mientras está `Por asignar`)
  - `Fecha creación` (formato `YYYY-MM-DD HH:mm:ss`)
  - `Usuario creación`
  - En la parte superior de la tabla se ubica el botón **`ASIGNAR SELECCIONADOS`**, mediante el cual los requerimientos seleccionados con el checkbox son enviados y redirigidos a la Etapa 2 (`2. RECEPCIÓN Y DESIGNACIÓN DE SITIO`, `HU-SIT-046`).

---

## 7. Trazabilidad y Referencias Documentales

| Artefacto / Fuente de Información | Ruta / Referencia en el Repositorio | Propósito en el Levantamiento |
| :--- | :--- | :--- |
| **Matriz de Procesos del Dominio Sites Inventory** | [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) | Delimitación de la Épica `HL-SIT-003` y alcance de `HU-SIT-043` frente a `HU-SIT-044`, `HU-SIT-045`, `HU-SIT-046`, `HU-SIT-061` y `HU-SIT-063`. |
| **Flujo Oficial de Proceso B&S** | [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`) | Secuencia de las 8 fases operativas, matriz RACI y transición inicial al estado `Por asignar`. |
| **Glosario de Dominio Sites Inventory** | [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) | Lenguaje ubicuo de Búsqueda y Saneamiento, estados y catálogo de mensajes oficiales. |
| **Catálogo de Reglas de Negocio Sites Inventory** | [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) | Reglas `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-013`, `RN-SIT-019` y `RN-SIT-020`. |
| **Catálogo de Reglas Globales** | [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) | Reglas `RN-GLO-002` (Auditoría) y `RN-GLO-006` (Carga de archivos de sustento). |
| **Catálogo de Roles y Permisos Transversales** | [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) | Definición de actores, roles RBAC y control de acceso por perfil. |
