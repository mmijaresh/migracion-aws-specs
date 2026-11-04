---
id: HU-SIT-041
title: Creación Individual y Múltiple Dinámica de Controladores
epic: Gestión de Catálogo Maestro de Controladores de Red Móvil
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
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el levantamiento funcional y validada en capturas de pantalla As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o decisiones funcionales pendientes de precisión por el analista funcional.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-041`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la visualización de controladores `HU-SIT-040`).*
- **Título de la Historia:** Creación Individual y Múltiple Dinámica de Controladores.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras.  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Maestros de Red Celular / Submódulo "CONTROLADORES" (Ruta base: `/cell-inventory/controllers/`).  
  *(✅ Módulo indicado en el borrador).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario inicia sesión y accede al menú lateral izquierdo, haciendo clic en la sección **"CELL INVENTORY"** para desplegarla.
  2. Selecciona la opción **"CONTROLADORES"**.  
  *(✅ Entregado en el levantamiento).*
- **Rol de Usuario (Como):** Gestor de Despliegue Móvil (`DESPLIEGUE_MOVIL_GESTOR`), Administrador Técnico de Inventario (`SOPORTE | Administrador`) o Controlador de Red (`PLANESTRATEGICA_CONTROLADOR`), contando con el permiso específico `Crear controladores` y `Visualizar controladores` (`RN-SIT-206`).  
  *(✅ Perfiles y permiso específico confirmados).*
- **Acción / Necesidad (Quiero):** Poder crear y dar de alta uno o varios controladores (elementos de red como BSC o RNC) de manera simultánea en el catálogo maestro a través de un modal dinámico interactivo con filas agregables y removibles.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Mantener actualizado el catálogo de controladores de red para que puedan ser asociados a las celdas, sectores y estaciones de radiodifusión celular a nivel nacional, facilitando la gestión de conectividad lógica y topológica de las tecnologías móviles (GSM, UMTS, LTE, NR) sin inconsistencias de inventario.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Los controladores de red móvil representan los nodos maestros de telecomunicaciones a los que se subordinan jerárquicamente las estaciones base (BTS en 2G, NodeB en 3G, eNodeB en 4G) y sus respectivas celdas de radiodifusión:
  - **BSC (Base Station Controller):** Equipamiento de control para tecnologías 2G / GSM encargado de la asignación de canales de radio, control de potencia y handovers.
  - **RNC (Radio Network Controller):** Equipamiento de control para tecnologías 3G / UMTS que gobierna la gestión de recursos de radio (RRM), cifrado y movilidad.
  
  Para registrar nuevas celdas en el inventario o regularizar configuraciones existentes a través de la interfaz web o mediante el importador masivo (`HU-SIT-017` a `HU-SIT-032`), es un prerrequisito indispensable que los controladores se encuentren previamente registrados y homologados en el catálogo maestro de Cell Inventory. Actualmente existen 181 controladores registrados en el catálogo. La capacidad de registro dinámico múltiple permite a los administradores dar de alta lotes completos de nuevos controladores (ej: por despliegue de una nueva zona o modernización tecnológica) en una única interacción sin tener que abrir y guardar modales repetidamente.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales válidas y perfil autorizado (`RN-SIT-005`, `RN-SIT-206`).
  2. En el menú lateral izquierdo, hace clic en la sección `CELL INVENTORY`.
  3. Selecciona la opción `CONTROLADORES`.
  4. El sistema carga la pantalla principal de controladores, mostrando la barra superior con el filtro de búsqueda por nombre, el botón `FILTRAR`, el botón principal `CREAR CONTROLADOR`, y la grilla paginada con el inventario actual de controladores (`Total 181`).

- **Paso posterior en la operación (✅ Entregado):**  
  1. **Disponibilidad Inmediata para Asociación de Celdas:** Los nuevos controladores registrados quedan habilitados de forma inmediata en las listas desplegables del formulario de alta y edición individual de celdas (`HU-SIT-013`).
  2. **Validación en Importador Masivo:** El motor de validación de carga masiva de Cell Inventory reconoce de inmediato los nuevos nombres de controlador sin arrojar errores de catálogo (`MSG-SIT-ERR-099`).
  3. **Mantenimiento Técnico Posterior:** Los registros quedan incorporados en la grilla maestra de controladores (`HU-SIT-040`), permitiendo su posterior consulta, filtrado o edición técnica individual a través de la acción `Editar controlador` (`HU-SIT-042`).

- **Flujo de Interacción Paso a Paso (✅ Entregado):**  
  1. **Disparo de la Acción:**  
     - En la cabecera superior derecha de la sección de controladores, el usuario pulsa el botón primario `CREAR CONTROLADOR` (botón fucsia/magenta con texto en blanco).
  2. **Apertura de la Ventana Modal (`CREAR CONTROLADOR(ES)`):**  
     - El sistema despliega un panel modal centrado con overlay de oscurecimiento de fondo.
     - Estructura del modal:
       * Encabezado superior con el título en mayúsculas: `CREAR CONTROLADOR(ES)`.
       * Botón de cierre en cruz (`✕`) en la esquina superior derecha.
       * Subtítulo de sección: `Controladores`.
       * Botón secundario azul `AGREGAR` alineado a la derecha del subtítulo.
       * Una primera fila inicial por defecto que contiene: una caja de texto editable con label `Nombre controlador` y un botón cuadrado azul con ícono de papelera blanca (`🗑️`) para eliminación.
       * Pie del modal con el botón primario azul `GUARDAR` (acompañado de ícono de disquete) alineado a la esquina inferior derecha.
  3. **Ingreso y Adición Dinámica de Filas:**  
     - El usuario sitúa el foco en el campo de texto de la primera fila y digita el nombre del controlador (por ejemplo: `Controlador prueba 1`). Admite caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (`RN-SIT-216`).
     - Si requiere registrar controladores adicionales en la misma operación, hace clic en el botón `AGREGAR`.
     - El sistema inserta de inmediato una nueva fila editable debajo de la existente, con su respectivo campo `Nombre controlador` y su botón de papelera.
     - El usuario digita el nombre del segundo controlador (por ejemplo: `controlador prueba 2`).
     - Este ciclo puede repetirse para incorporar hasta un tope máximo de **50 filas por lote / transacción** (`RN-SIT-213`). Al alcanzar las 50 filas, el botón `AGREGAR` se deshabilita preventivamente en frontend.
  4. **Eliminación / Descarte de Filas y Comportamiento de Cierre:**  
     - Si el usuario añadió una fila por error o decide descartar determinado registro antes de confirmar, presiona el botón de papelera de la fila específica:
       * Si existen 2 o más filas en pantalla, el sistema remueve inmediatamente dicha fila de la lista visual en memoria sin afectar el contenido de las restantes (`RN-SIT-213`).
       * Si solo existe una fila en pantalla (`controladores.length == 1`), el botón de papelera permanece habilitado y al presionarlo **limpia el texto del input** dejándolo en blanco (`RN-SIT-213`).
     - Si el usuario decide cancelar la operación y presiona el botón de cierre en cruz (`✕`) o hace clic fuera del modal (backdrop), el sistema **cierra directamente la ventana modal** descartando los cambios en memoria sin solicitar confirmación interactiva (`MSG-SIT-CNF-008` queda descartado por definición funcional).
  5. **Confirmación, Guardado y Persistencia Atómica:**  
     - El usuario pulsa el botón principal `GUARDAR`.
     - **Validación Frontend:** El cliente valida que ninguna fila esté en blanco (`RN-SIT-212`), que el formato y longitud sean válidos (máx. 50 caracteres alfanuméricos, espacios, guiones o guiones bajos - `RN-SIT-216`), y que no existan nombres duplicados entre las filas del modal (`RN-SIT-214`).
     - **Envío y Persistencia:** El frontend despacha la petición al microservicio `ms-cell-inventory`. El backend valida claims JWT (`RN-SIT-206`), formato/longitud (`RN-SIT-216`), unicidad insensible a mayúsculas/minúsculas contra la base de datos (`RN-SIT-215`), extrae el usuario autenticado desde el token JWT para persistir el campo de auditoría `created_by` y persiste la totalidad de los controladores bajo una transacción atómica `@Transactional` (`RN-SIT-217`).
  6. **Notificación de Éxito y Refresco Reactivo:**  
     - Al recibir respuesta exitosa (`HTTP 201 Created`), el sistema despliega en la parte superior central una notificación flotante (toast) con fondo blanco, bordes verdes y check circular verde con el mensaje oficial `MSG-SIT-SUC-016`: *"Controlador(es) guardado exitosamente"*.
     - La ventana modal se cierra automáticamente y se resetea su estado.
     - La grilla principal actualiza su consulta inmediatamente en segundo plano, incorporando los nuevos controladores en los primeros lugares de la lista y actualizando el contador total en el paginador (por ejemplo, incrementando de `Total 181` a `Total 183` registros).

- **Premisa de Estado Operativo:**  
  Todo controlador registrado a través de este flujo nace obligatoriamente con estado lógico `ACTIVO` en la base de datos de inventario, quedando disponible de inmediato para operaciones en red celular.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### A. Vista Principal (Grilla de Controladores - Contexto de Invocación)

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Breadcrumb** | Texto / Enlace | No | Renderiza la ruta jerárquica: `Inicio / Cell Inventory`. | ✅ [Dato Entregado]. |
| **Header de Usuario** | Cabecera global | No | Muestra el usuario activo y rol (`SOPORTE \| Administrador`), acceso a configuración y notificaciones. | ✅ [Dato Entregado]. |
| **Filtro Nombre** | Input de texto | No | Permite ingresar un criterio de búsqueda por texto (placeholder: *"Nombre"*) para filtrar controladores. | ✅ [Dato Entregado]. |
| **Botón FILTRAR** | Botón secundario (Azul) | No | Ejecuta la consulta filtrada sobre el catálogo (`RN-SIT-207`). | ✅ [Dato Entregado]. |
| **Botón CREAR CONTROLADOR** | Botón primario (Fucsia/Magenta) | **Sí** | Ubicado en la cabecera superior derecha. Abre la ventana modal `CREAR CONTROLADOR(ES)`. | ✅ Requiere permiso específico `Crear controladores` (ID legacy: `119`). Si el usuario no tiene permiso, se oculta de UI (`RN-SIT-206`). |
| **Columna Acción** | Menú desplegable (`⋮`) | No | Menú contextual por fila con opción `Editar controlador` (`HU-SIT-042`). | ✅ [Dato Entregado]. |
| **Columna Nombre** | Texto plano | No | Denominación del controlador (ej: `BSC05HLV`, `RNC21HTR`). | ✅ [Dato Entregado]. |
| **Paginación y Contador** | Barra de navegación | No | Paginador numérico con botones `<` y `>`, mostrando el indicador `Total [N]`. Se incrementa reactivamente tras la creación (ej: de 181 a 183). | ✅ [Dato Entregado]. |

---

### B. Ventana Modal de Creación (`CREAR CONTROLADOR(ES)`)

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Título del Modal** | Encabezado H3 | No | Muestra el texto fijo `CREAR CONTROLADOR(ES)` en mayúsculas negrita. | ✅ [Dato Entregado]. |
| **Botón Cerrar (`✕`)** | Botón de acción (Icono) | No | Ubicado en la esquina superior derecha; descarta los cambios en curso y cierra el modal sin persistir. | ✅ **[Confirmado]:** Se cierra directamente. Si hay texto escrito en alguna fila, el modal se descarta y cierra de inmediato sin solicitar diálogo interactivo de confirmación (`MSG-SIT-CNF-008` queda descartado por definición funcional). |
| **Subtítulo Sección** | Etiqueta / Encabezado H4 | No | Muestra el texto fijo `Controladores` que agrupa el bloque de filas dinámicas. | ✅ [Dato Entregado]. |
| **Botón AGREGAR** | Botón secundario (Azul) | No | Ubicado a la derecha del subtítulo `Controladores`. Cada clic inserta una nueva fila editable al final del listado en el modal. | ✅ **[Confirmado]:** Permite añadir filas dinámicas hasta un límite máximo de **50 filas por lote / transacción** (bulk limit). Al alcanzar 50 filas, el botón `AGREGAR` se deshabilita preventivamente (`RN-SIT-213`). |
| **Input `Nombre controlador` (por fila)** | Campo de texto interactivo | **Sí** | Campo individual por fila para digitar la denominación del controlador (ej: `Controlador prueba 1`, `BSC15LIM`, `BSC_01-HLV`). | ✅ **[Confirmado]:** Obligatorio no vacío (`RN-SIT-212`). Unicidad intra-modal (`RN-SIT-214`) y unicidad global en BD (`RN-SIT-215`). Longitud máx. 50 caracteres (`VARCHAR(50)`), admite alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (`RN-SIT-216`). Errores asociados: `MSG-SIT-ERR-149`, `MSG-SIT-ERR-153`. |
| **Botón Eliminar Fila (`🗑️`)** | Botón de acción con icono de papelera | Condicional | Ubicado al costado derecho de cada input de texto. En múltiples filas elimina el registro; en fila única limpia el texto. | ✅ **[Confirmado]:** Si existen 2 o más filas, remueve inmediatamente la fila seleccionada. Si solo queda 1 fila en pantalla, permanece habilitado y al presionarlo **limpia el texto del input** dejándolo en blanco (`RN-SIT-213`). |
| **Botón GUARDAR** | Botón primario (Azul con icono de disquete) | **Sí** | Ubicado en la esquina inferior derecha. Valida la totalidad de filas y despacha la petición de guardado transaccional al backend. | ✅ [Dato Entregado]. Dispara validaciones síncronas de frontend. Si falla, resalta los inputs y emite error; si pasa, envía petición batch con auditoría de usuario (`RN-SIT-217`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - Modificación o actualización de controladores existentes (cubierto en la historia de edición individual `HU-SIT-042`).
> - Importación masiva de controladores mediante archivo Excel / CSV (los controladores se gestionan exclusivamente mediante este modal interactivo o scripts de migración).
> - Asociación directa de celdas a controladores dentro de este modal (la asignación se realiza desde la vista/formulario de celdas `HU-SIT-013`).
> - Baja lógica o eliminación definitiva de controladores del catálogo maestro (requiere flujo técnico especializado de desmantelamiento de red).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Catálogo de reglas de negocio oficial ubicado en [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md))*

| Código Oficial | Nombre de la Regla | Condición Funcional / Criterio de Aceptación | ⚠️ Qué falta precisar por el Funcional / Estado |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-206`** | **Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)** | El botón `CREAR CONTROLADOR` solo se renderiza si el usuario tiene asignado el permiso explícito `Crear controladores` (ID legacy: `119`). Si no tiene el permiso, el botón se oculta. El backend valida el claim JWT y bloquea peticiones no autorizadas con `HTTP 403 Forbidden` (`MSG-SIT-ERR-145`). | ✅ [Dato Entregado]. Confirmado en matriz de permisos. |
| **`RN-SIT-212`** | **Obligatoriedad y Limpieza del Nombre de Controlador en Creación** | Ninguna fila enviada al guardar puede tener el campo `Nombre controlador` vacío o compuesto únicamente por espacios en blanco. El sistema aplica automáticamente `trim()`. Si alguna fila está vacía, se bloquea el guardado con `MSG-SIT-ERR-149`. | ✅ [Dato Entregado]. Homologa `RN-CTRL-001`. |
| **`RN-SIT-213`** | **Cardinalidad Mínima, Límite de Lote y Gestión Dinámica de Filas en Modal** | El modal se inicializa con 1 fila vacía. Al presionar `AGREGAR` se adiciona una nueva fila editable hasta un límite máximo de **50 filas por lote / transacción**. Al presionar la papelera de una fila existiendo 2 o más, se elimina de la lista en memoria; si solo existe 1 fila, limpia el texto del input. El modal se cierra directamente al presionar `✕` sin diálogo de confirmación. Debe existir al menos un controlador válido (`controladores.length >= 1`). | ✅ **[Confirmado]:** Homologa `RN-CTRL-002`. Límite de 50 filas confirmado, papelera en fila única limpia input y cierre directo sin confirmación modal. |
| **`RN-SIT-214`** | **Unicidad Intra-Petición de Controladores en el Modal** | No se permite el ingreso de nombres repetidos dentro del mismo lote del modal. El frontend compara los valores normalizados (`toUpperCase().trim()`); si detecta duplicidad, cancela el submit y emite `MSG-SIT-ERR-150`. | ✅ [Dato Entregado]. Homologa `RN-CTRL-003`. |
| **`RN-SIT-215`** | **Unicidad Global en Catálogo Maestro de Controladores** | El nombre del controlador debe ser único en la tabla de controladores de base de datos. Se valida de forma insensible a mayúsculas y minúsculas (`LOWER(TRIM(nombre))`). Si existe colisión, el backend rechaza con `HTTP 409 Conflict` y mensaje `MSG-SIT-ERR-151`. | ✅ [Dato Entregado]. Homologa `RN-CTRL-004`. |
| **`RN-SIT-216`** | **Restricciones de Formato, Longitud y Sanitización de Nombres** | El nombre admite un máximo de 50 caracteres (`VARCHAR(50)`). Se admiten caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (ej: `BSC_01-HLV`, `RNC-01_HTR`). Debe sanitizarse contra caracteres especiales vulnerables (comillas, HTML, SQL). Si no cumple el formato, se emite `MSG-SIT-ERR-153`. | ✅ **[Confirmado]:** Homologa `RN-CTRL-005`. Se admiten guiones y guiones bajos en la denominación. |
| **`RN-SIT-217`** | **Atomicidad Transaccional, Auditoría de Usuario, Notificación y Refresco Reactivo** | La persistencia de múltiples controladores se ejecuta bajo una única transacción `@Transactional` (*all-or-nothing*). Se extrae el usuario autenticado del token JWT para persistir el campo de auditoría `created_by`. Ante éxito (`HTTP 201`), se despliega toast `MSG-SIT-SUC-016`, el modal se cierra y la grilla se refresca reactivamente incrementando el contador total. Si ocurre error inesperado, el modal permanece abierto preservando los datos y se muestra `MSG-SIT-ERR-152`. | ✅ **[Confirmado]:** Homologa `RN-CTRL-006` y `RN-CTRL-007`. Auditoría de usuario en `created_by` confirmada. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Catálogo oficial de mensajes en [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md))*

- **Notificación Flotante de Éxito (Toast Superior):**
  - **`MSG-SIT-SUC-016`**: `"Controlador(es) guardado exitosamente"`  
    *(Notificación visual emergente con fondo blanco, bordes verdes y check circular verde desplegada en la parte superior central de la pantalla tras confirmarse la persistencia atómica en el backend - `RN-SIT-217`, homologa `MSG-SUC-001`).*

- **Validaciones en Formulario / En Línea:**
  - **`MSG-SIT-ERR-149`**: `"El nombre del controlador es obligatorio."`  
    *(Desplegado debajo del campo o como alerta modal cuando el usuario intenta presionar `GUARDAR` existiendo filas vacías o con puros espacios - `RN-SIT-212`, homologa `MSG-VAL-001`).*
  - **`MSG-SIT-ERR-150`**: `"No puede ingresar nombres de controladores duplicados en el mismo registro."`  
    *(Desplegado en el modal cuando se detectan dos o más filas con la misma denominación de controlador - `RN-SIT-214`, homologa `MSG-VAL-002`).*
  - **`MSG-SIT-ERR-153`**: `"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."`  
    *(Validación de formato o exceso de longitud sobre el nombre del controlador - `RN-SIT-216`).*

- **Mensajes de Error Backend / Bloqueo:**
  - **`MSG-SIT-ERR-151`**: `"El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema."`  
    *(Rechazo por colisión de unicidad al existir previamente el controlador en la base de datos de Cell Inventory - `RN-SIT-215`, homologa `MSG-ERR-001`).*
  - **`MSG-SIT-ERR-152`**: `"Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente."`  
    *(Error general ante fallos de conexión, excepción transaccional o caída del servicio backend - `RN-SIT-217`, homologa `MSG-ERR-002`).*
  - **`MSG-SIT-ERR-145`**: `"No cuenta con los permisos necesarios para crear controladores."`  
    *(Respuesta HTTP 403 Forbidden cuando el usuario intenta forzar la acción sin el permiso ID 119 - `RN-SIT-206`).*

- 🚫 **Mensaje de Confirmación Descartado:**
  - **`MSG-SIT-CNF-008`**: `[Descartado por definición funcional]` - `"¿Está seguro de que desea salir? Se perderán los controladores no guardados."`  
    *(El analista funcional confirmó que el modal de creación se descarta y cierra directamente al pulsar el botón `✕` o backdrop sin desplegar diálogo interactivo de confirmación - `RN-SIT-213`).*

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Acceso y Botón "CREAR CONTROLADOR" en Grilla Principal
* **Archivo local:** [`assets/vista_listado_controladores.png`](assets/vista_listado_controladores.png)  
* **Ruta de origen / Backup:** `02_contexto/sites_inventory/flujos/cell-inventory/crear_controladores/vista_listado_controladores.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la vista general de la sección `CONTROLADORES` dentro de `CELL INVENTORY`:
  1. Breadcrumb: `Inicio / Cell Inventory`.
  2. Cabecera con filtro de texto `Nombre`, botón secundario azul `FILTRAR`, y el botón primario fucsia `CREAR CONTROLADOR` ubicado a la derecha.
  3. Grilla de inventario con dos columnas: `Acción` (botón con menú de tres puntos verticales `⋮`) y `Nombre` (códigos de controladores como `BSC05HLV`, `BSC09HLV`, `RNC21HTR`, etc.).
  4. Barra de paginación numérica inferior con contador de estado inicial: `Total 181`.

---

### Referencia Visual 02: Modal Inicial de Creación de Controlador
* **Archivo local:** [`assets/modal_crear_controlador.png`](assets/modal_crear_controlador.png)  
* **Ruta de origen / Backup:** `02_contexto/sites_inventory/flujos/cell-inventory/crear_controladores/modal_crear_controlador.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal superpuesta titulada `CREAR CONTROLADOR(ES)` en su estado inicial recién abierto:
  1. Título centrado `CREAR CONTROLADOR(ES)` y botón de cierre `✕` en la esquina superior derecha.
  2. Subtítulo de sección `Controladores` con el botón azul `AGREGAR` contiguo.
  3. Fila única inicial que contiene: campo de texto con label `Nombre controlador` y botón azul con icono de papelera (`🗑️`) para descarte.
  4. Botón azul primario `GUARDAR` con icono de disquete en la esquina inferior derecha.

---

### Referencia Visual 03: Modal Dinámico con Múltiples Filas Agregadas
* **Archivo local:** [`assets/modal_crear_controlador_2.png`](assets/modal_crear_controlador_2.png)  
* **Ruta de origen / Backup:** `02_contexto/sites_inventory/flujos/cell-inventory/crear_controladores/modal_crear_controlador_2.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la interacción dinámica tras presionar el botón `AGREGAR`:
  1. Dos filas de controladores activas y diligenciadas:
     - Fila 1: `Controlador prueba 1` con su respectivo botón de papelera.
     - Fila 2: `controlador prueba 2` con su respectivo botón de papelera.
  2. Distribución visual uniforme de campos en lista vertical expandible.

---

### Referencia Visual 04: Guardado Satisfactorio, Notificación Toast y Refresco de Grilla
* **Archivo local:** [`assets/crear_controlador_guardado_satisfactorio.png`](assets/crear_controlador_guardado_satisfactorio.png)  
* **Ruta de origen / Backup:** `02_contexto/sites_inventory/flujos/cell-inventory/crear_controladores/crear_controlador_guardado_satisfactorio.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el resultado exitoso de la operación de guardado:
  1. Notificación flotante (toast) en la parte superior central con fondo blanco, bordes verdes y check verde que indica: `Controlador(es) guardado exitosamente`.
  2. Cierre automático del modal de creación.
  3. Actualización de la grilla principal mostrando los dos nuevos controladores (`Controlador prueba 1` y `controlador prueba 2`) en las primeras posiciones de la lista.
  4. Actualización del contador general de registros en la paginación, incrementándose de `Total 181` a `Total 183`.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH / Ruta en Sistema Actual:** `/cell-inventory/controllers/`  
- **Ruta de Menú:** Menú Lateral > `Cell Inventory` > `Controladores`  
- **Permisos de Seguridad Asociados:**  
  - `Crear controladores` (habilita botón `CREAR CONTROLADOR`).  
  - `Visualizar controladores` (Lectura de catálogo y renderizado de grilla).  
- **Épica Relacionada:** Cell Inventory / Catálogos Maestros de Red Celular  
- **Flujo de Proceso Oficial Relacionado:** [`02_contexto/flujos/sites_inventory/gestion_controladores.md`](../../02_contexto/flujos/sites_inventory/gestion_controladores.md) (`FLUJO-SIT-CTRL-001`)  
- **Tablas y Entidades de Base de Datos Relacionadas:**  
  - `controladores` / `cat_controladores`:  
    - `id` (BIGINT / BIGSERIAL, Primary Key autoincremental).  
    - `nombre` (VARCHAR(50), Not Null, Unique, almacena la denominación del controlador; ej: `BSC05HLV`, `RNC21HTR`, `BSC_01-HLV`).  
    - `estado` (VARCHAR(20), Not Null, Default `'ACTIVO'`).  
    - `created_by` (VARCHAR(100), Not Null, almacena el identificador o username del usuario creador extraído del token JWT de sesión para fines de auditoría técnica).  
    - `created_at` (TIMESTAMP WITH TIME ZONE, Default `CURRENT_TIMESTAMP`).  
    - `updated_at` (TIMESTAMP WITH TIME ZONE, Default `CURRENT_TIMESTAMP`).  
  - `celdas` (Columna `controlador` que referencia el nombre de controlador homologado en este catálogo).  
- **Dependencias Funcionales Directas e Historias Relacionadas:**  
  - `HU-SIT-001`: Consulta de Códigos Únicos y arquitectura base de Sites Inventory.  
  - `HU-SIT-013`: Consulta y edición de inventario de celdas (consumidor del catálogo).  
  - `HU-SIT-040`: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores (pantalla contenedora y disparadora del flujo).  
  - `HU-SIT-041`: (Esta historia) Creación Individual y Múltiple Dinámica de Controladores.  
  - `HU-SIT-042`: *(Roadmap)* Edición Individual de Controladores de Red Celular (acción contextual `Editar controlador`).  
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal de ticket en backlog por el PO / Scrum Master)*.  
- **Figma / UX:** En proceso de homologación con el Design System Corporativo de Telefónica / Integratel.

---

### ✅ Puntos Auditados y Homologados por el Analista Funcional:
1. **Límite Máximo de Filas por Modal (Bulk Limit):** **Confirmado: máx. 50 filas por lote / transacción**. Se fija un límite máximo de hasta 50 filas dinámicas por modal para prevenir sobrecarga de memoria y transacciones excesivamente pesadas en el backend. Al alcanzar las 50 filas, el botón `AGREGAR` se deshabilita preventivamente en frontend (`RN-SIT-213`).
2. **Confirmación al Descartar Cambios (Botón `✕`):** **Confirmado: cierre directo**. Al presionar el botón de cierre en cruz `✕` o el backdrop existiendo texto escrito en una o más filas, el sistema se descarta y cierra directamente sin solicitar diálogo modal de confirmación (`MSG-SIT-CNF-008` queda formalmente descartado).
3. **Comportamiento del Botón de Eliminación en Fila Única:** **Confirmado: limpia el texto del input**. En el sistema actual permanece habilitado pero no ejecutaba acción; para el comportamiento To-Be homologado, cuando solo existe una fila en pantalla (`controladores.length == 1`), el botón de papelera permanece habilitado y al presionarlo **limpia el texto del input** dejándolo vacío (`RN-SIT-213`).
4. **Formato y Normalización de Caracteres Especiales:** **Confirmado: admite caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`)**. Se admiten combinaciones como `BSC_01-HLV`, `RNC-01_HTR`, `Controlador prueba 1`, respetando una longitud máxima de 50 caracteres (`VARCHAR(50)`). El sistema sanitiza contra inyección SQL, HTML y comillas no autorizadas (`RN-SIT-216`).
5. **Auditoría de Creación y Trazabilidad de Usuario:** **Confirmado**. Se extrae el identificador/username del usuario autenticado a partir del token JWT de sesión y se persiste en el campo `created_by` de la tabla `cat_controladores` para garantizar la trazabilidad operativa (`RN-SIT-217`).
