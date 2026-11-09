---
id: HU-SIT-040
title: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores
epic: Gestión de Catálogo Maestro de Controladores de Red Móvil
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-037
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-206
  - RN-SIT-207
  - RN-SIT-208
  - RN-SIT-209
  - RN-SIT-210
  - RN-SIT-211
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

- **Código / ID de Historia:** `HU-SIT-040`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la trilogía de catálogo de modelos de antenas y frecuencias `HU-SIT-037`, `HU-SIT-038` y `HU-SIT-039`).*
- **Título de la Historia:** Visualización, Búsqueda y Navegación del Listado Maestro de Controladores.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras.  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Red Móvil / Submódulo "CONTROLADORES" (Ruta base: `/cell-inventory/controllers/`).  
  *(✅ Módulo indicado en el borrador).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario accede al menú lateral izquierdo y localiza la sección **"CELL INVENTORY"** (resaltada en color morado oscuro al expandirse).
  2. Dentro de las opciones del submenú desplegable, hace clic en **"CONTROLADORES"** (opciones hermanas en el módulo: *Modelo Antenas*, *Importador Masivo*, *Repositorio Reportes*).  
  *(✅ Entregado en el levantamiento).*
- **Rol de Usuario (Como):** Usuario autenticado que cuente con un rol o perfil que contenga al menos uno de los permisos oficiales: **`Editar controladores`** o **`Crear controladores`** (tales como `Administrador` o roles técnicos autorizados), conforme a la matriz oficial de perfiles y permisos RBAC (`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`).  
  *(✅ Confirmado por el analista funcional: el acceso al catálogo de controladores no está abierto a consulta general ni a contratistas/auditores externos en solo lectura; está restringido estrictamente a perfiles que posean el permiso "Editar controladores" o "Crear controladores").*
- **Acción / Necesidad (Quiero):** Visualizar el listado consolidado de controladores de red móvil registrados en el catálogo maestro, realizar búsquedas y filtros por nombre, y navegar a través de una tabla paginada que ofrezca acceso directo a la edición individual y a la creación de nuevos controladores.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Garantizar la disponibilidad, homologación y consulta rápida del catálogo de controladores de telecomunicaciones (equipos BSC para tecnologías 2G/GSM y RNC para tecnologías 3G/UMTS), permitiendo su correcta asignación técnica a las celdas y sectores celulares a nivel nacional sin inconsistencias ni duplicidades.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la arquitectura de la red celular de telecomunicaciones gestionada en Sites Inventory, los controladores representan los nodos maestros de red que gobiernan la señalización, los canales de radio y el traspaso (handover) entre múltiples estaciones base y celdas. Principalmente se componen de dos grandes familias tecnológicas:
  - **BSC (Base Station Controller):** Controladores para tecnologías 2G / GSM (ejemplos homologados en inventario: `BSC05HLV`, `BSC09HLV`, `BSC14HSI`, `BSC13HSI`, `BSC11HSI`, `BSC01HAR`, `BSC02HAR`, `BSC03HLV`).
  - **RNC (Radio Network Controller):** Controladores para tecnologías 3G / UMTS (ejemplos homologados en inventario: `RNC21HTR`, `RNC03HAR`, `RNC15HSI`, `RNC08HLV`, `RNCAQP01`).
  
  Para que los ingenieros de planificación, optimización y gestores de despliegue móvil puedan asociar correctamente cada celda a su nodo de control en la red, el catálogo maestro de controladores debe mantenerse homologado, centralizado y de alta disponibilidad. La vista de listado constituye el punto de entrada operativo para auditar la existencia de un controlador, revisar su código oficial y acceder a sus opciones de mantenimiento. El catálogo consolidado registra actualmente 181 controladores activos a nivel nacional.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y token JWT debidamente firmado con los claims de autorización requeridos (`RN-SIT-005`, `RN-SIT-206`).
  2. En el menú de navegación lateral izquierdo, el usuario despliega la sección "CELL INVENTORY".
  3. Dentro del submenú desplegado, hace clic en "CONTROLADORES".
  4. El sistema carga la vista principal renderizando el breadcrumb `Inicio / Cell Inventory`.

- **Paso posterior en la operación (✅ Entregado):**  
  Desde esta bandeja de consulta, el usuario puede desencadenar las siguientes acciones operativas:
  1. **Disparo de Edición Individual:** Al presionar la opción contextual `Editar controlador` desde el menú de fila (`⋮`), el sistema abre el modal/formulario de edición técnica del controlador seleccionado (futura historia `HU-SIT-042`).
  2. **Disparo de Creación:** Al presionar el botón primario de cabecera `CREAR CONTROLADOR`, el sistema inicia el flujo para dar de alta un nuevo equipo en el catálogo maestro (futura historia `HU-SIT-041`).
  3. **Habilitación de Asignación en Celdas:** Los controladores verificados en esta bandeja quedan inmediatamente disponibles en las listas desplegables del formulario de celdas (`HU-SIT-013`) y en las validaciones de carga masiva de Cell Inventory (`HU-SIT-017` a `HU-SIT-032`).

- **Flujo Operativo Paso a Paso (✅ Entregado):**  
  1. **Carga Inicial y Renderizado de Grilla:** Al ingresar a la ruta `/cell-inventory/controllers/`, el sistema valida los privilegios del usuario (`RN-SIT-206`) y consulta el catálogo maestro activo (`RN-SIT-210`). El backend retorna los primeros 10 registros ordenados alfabéticamente de forma ascendente (`RN-SIT-208`, `RN-SIT-209`), y la interfaz renderiza la tabla junto con el contador total consolidado (`Total 181`).
  2. **Búsqueda y Filtrado por Nombre:**
     - En el bloque superior de cabecera, el usuario interactúa con el campo de texto `Nombre`.
     - Ingresa un criterio de búsqueda (ej: un código específico como `BSC05HLV`, o un prefijo tecnológico/regional como `BSC`, `RNC`, `HLV`, `HAR`, `HSI`).
     - Presiona el botón secundario azul `FILTRAR`.
     - El sistema envía la petición al backend aplicando coincidencia parcial insensible a mayúsculas/minúsculas (`RN-SIT-207`), actualiza la grilla con los resultados coincidentes y reinicia el paginador a la página 1.
     - Si el usuario borra el contenido del campo y pulsa `FILTRAR`, la grilla restaura el catálogo completo.
  3. **Navegación y Paginación:**
     - El usuario navega a través de las páginas disponibles utilizando los botones numéricos (`1`, `2`, `3`, `4`, `5`, `6` ... `19`) o los botones de navegación anterior (`←`) y siguiente (`→`).
     - La tabla actualiza de manera reactiva el bloque de 10 registros correspondiente a la página seleccionada.
  4. **Menú Contextual de Acciones por Fila:**
     - En cada fila de la grilla, en la columna `Acción`, el usuario hace clic sobre el botón de tres puntos verticales (`⋮`).
     - Se despliega un popover flotante con las acciones habilitadas para dicho registro.
     - La opción visible es `Editar controlador` (acompañada con ícono de lápiz).
     - Al pulsar `Editar controlador`, el sistema abre el modal de edición correspondiente preservando el identificador del controlador.
     - Si el usuario hace clic fuera del menú o pulsa `Escape`, el menú se cierra automáticamente (`RN-SIT-211`).
  5. **Disparo de Alta de Nuevo Controlador:**
     - En la cabecera superior derecha, el usuario con perfil autorizado pulsa el botón primario `CREAR CONTROLADOR` para abrir el modal de creación.

- **Premisas de Estado Operativo y Seguridad (✅ Entregado):**  
  - El acceso a la vista exige rol o perfil con el permiso oficial **`Editar controladores`** o **`Crear controladores`** (`RN-SIT-206` y matriz `permisos_perfiles.md`). Usuarios sin alguno de estos dos permisos reciben denegación `HTTP 403 Forbidden` (`MSG-SIT-ERR-144`).
  - Solo se listan controladores con estado lógico activo en el inventario (`RN-SIT-210`). Equipos dados de baja o descontinuados quedan excluidos de la vista.
  - Si el usuario carece del permiso `Crear controladores` (código 13), el botón `CREAR CONTROLADOR` no se renderiza en pantalla (`RN-SIT-206`).
  - Si el usuario carece del permiso `Editar controladores` (código 56), la opción `Editar controlador` dentro del popover contextual se oculta (`RN-SIT-206`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos / Controles

### 3.1 Cabecera Superior y Bloque de Filtros

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional en el Borrador | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Migas de Pan (Breadcrumbs)** | Enlaces de navegación jerárquica | No | Muestra la ruta de navegación: `Inicio / Cell Inventory`. Permite retorno rápido a la raíz del módulo. | ✅ [Dato Entregado]. |
| **Filtro "Nombre"** | Input de texto (Input Text) | No | Permite ingresar texto libre o nomenclatura alfanumérica del controlador (ej: `BSC05HLV`, `RNC03HAR`, `BSC`, `RNC`). Placeholder visible: *"Nombre"*. Admite caracteres alfanuméricos y borrado rápido. La tecla `Enter` no dispara el filtrado; requiere obligatoriamente hacer clic en el botón "FILTRAR". | ✅ [Dato Entregado y Confirmado por Funcional]. Clic obligatorio en "FILTRAR". |
| **Botón "FILTRAR"** | Botón de acción secundario (Azul corporativo) | No | Ubicado a la derecha del input de nombre. Dispara la consulta al backend aplicando el criterio ingresado. Refresca la grilla, recalcula el totalizador y reinicia a la página 1 (`RN-SIT-207`). | ✅ [Dato Entregado]. |
| **Botón "CREAR CONTROLADOR"** | Botón de acción primario destacado (Fucsia / Magenta) | No | Ubicado en la esquina superior derecha de la cabecera. Dispara el flujo/modal de registro de un nuevo controlador en el catálogo maestro. Visible solo si el usuario cuenta con permiso de creación (`RN-SIT-206`). | ✅ [Dato Entregado]. *(Alcance detallado en HU-SIT-041).* |

---

### 3.2 Grilla Principal (Tabla de Controladores)

- **Densidad y Estilo Visual:** Tabla limpia con fondo blanco y cabecera en tonalidad lila suave / púrpura claro.
- **Paginación Fija:** 10 registros por página (`pageSize = 10`).

| Columna en Tabla | Tipo de Dato / Control | Formato / Visualización | Comportamiento Funcional | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| **Acción** | Botón de acción contextual por fila | Botón con icono de tres puntos verticales (`⋮`) | Al hacer clic, abre un menú flotante contextual (popover) con las operaciones aplicables a la fila seleccionada (`RN-SIT-211`). | ✅ [Dato Entregado]. |
| **Nombre** | Texto plano alfanumérico | Texto estándar alineado a la izquierda (ej: `BSC05HLV`, `BSC09HLV`, `BSC14HSI`, `BSC13HSI`, `BSC11HSI`, `RNC21HTR`, `RNC03HAR`, `BSC01HAR`, `BSC02HAR`, `RNC15HSI`) | Muestra la denominación técnica oficial homologada del equipo controlador de red. Encabezado estático; no realiza ordenamiento interactivo (sort) al hacer clic (`RN-SIT-209`). | ✅ [Dato Entregado y Confirmado por Funcional]. Sin sort en encabezado; orden alfabético ascendente fijo. |

---

### 3.3 Menú Contextual de Fila (Popover de Acciones)

| Opción de Menú | Icono Asociado | Tipo de Disparador | Comportamiento al Accionar | ⚠️ Estado de Auditoría |
| :--- | :---: | :--- | :--- | :--- |
| **"Editar controlador"** | Icono de lápiz (✏️) | Ítem de menú flotante interactivo | Abre el modal / pantalla de edición individual para modificar el nombre del controlador seleccionado (`RN-SIT-206`). No emite advertencias al usuario en caso de que el controlador tenga celdas activas asociadas. | ✅ [Dato Entregado y Confirmado por Funcional]. Acceso directo sin advertencia por celdas activas. *(Alcance detallado en HU-SIT-042).* |

---

### 3.4 Controles de Paginación y Resumen de Grilla

| Control / Elemento | Tipo de Control | Comportamiento Funcional en Pantalla | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- |
| **Botón Flecha Izquierda (`←`)** | Botón de paginación | Regresa a la página inmediata anterior. Se deshabilita automáticamente cuando el usuario se encuentra en la primera página (`Página 1`). | ✅ [Dato Entregado]. |
| **Botones Numéricos de Página** | Botones interactivos numerados | Indican las páginas disponibles en el rango visible (ej: `1`, `2`, `3`, `4`, `5`, `6`). El botón activo se resalta con fondo azul y texto blanco. | ✅ [Dato Entregado]. |
| **Separador Elipsis (`...`)** | Indicador visual | Separa visualmente los números de página cuando el volumen total supera el rango de botones desplegados. | ✅ [Dato Entregado]. |
| **Botón Última Página (ej: `19`)** | Botón numérico terminal | Permite el salto directo a la última página del catálogo de controladores. | ✅ [Dato Entregado]. |
| **Botón Flecha Derecha (`→`)** | Botón de paginación | Avanza a la página inmediata siguiente. Se deshabilita automáticamente cuando el usuario está posicionado en la última página. | ✅ [Dato Entregado]. |
| **Etiqueta Informativa de Total** | Microtexto informativo | Ubicada a la derecha del paginador. Formato: `Total {N}` (ej: `Total 181` en carga inicial completa; `Total 12` con filtro aplicado). Muestra la cantidad consolidada de registros coincidentes (`RN-SIT-208`). | ✅ [Dato Entregado]. |

---

### 3.5 Fuera de Alcance Funcional para esta HU:
- 🚫 Eliminación directa física o masiva de controladores desde la grilla (requiere validación previa estricta de celdas asociadas para evitar orfandad referencial en el inventario).
- 🚫 Edición rápida en línea (*inline editing*) sobre las celdas de la tabla.
- 🚫 Selección múltiple de filas mediante casillas de verificación (*checkboxes*).
- 🚫 El formulario modal de creación de controlador (especificado en la historia complementaria `HU-SIT-041`).
- 🚫 El formulario modal de edición individual de controlador (especificado en la historia complementaria `HU-SIT-042`).
- 🚫 Exportación directa a archivo Excel o CSV desde esta pantalla (la extracción y reportería masiva de Cell Inventory se gestiona a través del submódulo específico de reportes `HU-SIT-036`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeo hacia las reglas oficiales registradas en el catálogo `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-206`** | **Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)** | Acceso a `/cell-inventory/controllers` restringido a usuarios cuyo perfil contenga el permiso oficial `Editar controladores` (código 56) o `Crear controladores` (código 13). Denegación responde `HTTP 403 Forbidden` y `MSG-SIT-ERR-144`. Usuarios de consulta externa o auditoría no acceden a la vista si no poseen estos permisos. El botón `CREAR CONTROLADOR` exige `Crear controladores`. La opción `Editar controlador` exige `Editar controladores`. *(Homologa RN-CTRL-001).* | ✅ Validado y Confirmado por Funcional. Rige para perfiles con permiso "Editar controladores" o "Crear controladores". |
| **`RN-SIT-207`** | **Criterio de Búsqueda y Filtrado Parcial de Controladores** | Búsqueda por campo `Nombre` opera por coincidencia parcial insensible a mayúsculas/minúsculas (`ILIKE '%' || TRIM(:nombre) || '%'`). Requiere clic obligatorio en el botón "FILTRAR" (la tecla Enter no dispara la búsqueda). Sin filtro se retorna el catálogo completo consolidado. Cada filtrado reinicia la paginación a la página 1. Si no hay resultados, se muestra `MSG-SIT-INF-021` y `Total 0`. Patrones no permitidos disparan `MSG-SIT-ERR-148`. *(Homologa RN-CTRL-002).* | ✅ Validado y Confirmado por Funcional. Disparo exclusivo por botón "FILTRAR". |
| **`RN-SIT-208`** | **Paginación Estándar y Conteo Consolidado de Controladores** | Tamaño de página fijo en 10 registros (`pageSize = 10`). Paginación resuelta en base de datos (`LIMIT 10 OFFSET :offset`). Retorna lista paginada y `totalCount` para calcular páginas y etiqueta `Total {N}`. Botones `←` y `→` se deshabilitan en límites. Durante la carga muestra skeleton/spinner (`MSG-SIT-INF-022`). Error de backend responde con `MSG-SIT-ERR-147`. *(Homologa RN-CTRL-003).* | ✅ [Dato Entregado]. |
| **`RN-SIT-209`** | **Ordenamiento Predeterminado por Nombre de Controlador** | La grilla se lista por defecto con ordenamiento alfabético ascendente (`ORDER BY c.nombre ASC`), garantizando consistencia y estabilidad determinista al paginar. Encabezado de columna estático sin ordenamiento interactivo (sort). *(Homologa RN-CTRL-004).* | ✅ Validado y Confirmado por Funcional. Sin ordenamiento sort en encabezados. |
| **`RN-SIT-210`** | **Integridad de Catálogo y Consulta Exclusiva de Controladores Activos** | La consulta filtra estrictamente equipos con vigencia lógica activa (`WHERE c.estado = 'ACTIVO'`), excluyendo controladores descontinuados u obsoletos para evitar asignaciones erróneas en celdas. *(Homologa RN-CTRL-005).* | ✅ [Dato Entregado]. |
| **`RN-SIT-211`** | **Comportamiento del Menú Contextual de Fila y Cierre Automático (Click-Outside)** | Al pulsar el botón `⋮` se despliega el menú contextual de acciones. Clic fuera del popover o tecla `Escape` cierra el menú inmediatamente. Abrir el menú de otra fila cierra automáticamente el menú previo (exclusividad de menú abierto). *(Homologa RN-CTRL-006).* | ✅ [Dato Entregado]. |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | Segregación general de datos, control perimetral por empresa y soporte multi-rol en la plataforma Sites Inventory. | ✅ [Dato Entregado]. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeo hacia los códigos oficiales registrados en el catálogo `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-144`: *"No cuenta con los permisos necesarios para acceder al catálogo de controladores."*  
    *(Control de acceso y autorización RBAC para el módulo de controladores al intentar acceso no autorizado, responde `HTTP 403 Forbidden` - `RN-SIT-206`).*
  - `MSG-SIT-ERR-145`: *"No cuenta con los permisos necesarios para crear controladores."*  
    *(Control de acceso RBAC denegado al invocar la acción de creación de un nuevo controlador sin privilegios - `RN-SIT-206`).*
  - `MSG-SIT-ERR-146`: *"No cuenta con los permisos necesarios para editar controladores."*  
    *(Control de acceso RBAC denegado al intentar abrir o ejecutar la modificación de un controlador - `RN-SIT-206`).*
  - `MSG-SIT-ERR-147`: *"No fue posible cargar el catálogo de controladores. Por favor, verifique su conexión o intente nuevamente más tarde."*  
    *(Error general de consulta asíncrona, timeout o indisponibilidad en la capa de servicios backend de controladores - `RN-SIT-208`).*
  - `MSG-SIT-ERR-148`: *"El término de búsqueda contiene caracteres no válidos."*  
    *(Validación sintáctica preventiva ante caracteres no autorizados o patrones de inyección detectados en el input de búsqueda - `RN-SIT-207`).*

- **Mensajes Informativos y Estados de Carga:**
  - `MSG-SIT-INF-021`: *"No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado."*  
    *(Visualización centrada en el cuerpo de la grilla en sustitución de las filas cuando la consulta con filtros no arroja resultados coincidentes - `RN-SIT-207`).*
  - `MSG-SIT-INF-022`: *"Cargando catálogo de controladores..."*  
    *(Indicador visual de progreso, animación skeleton o spinner centrado en la tabla mientras se resuelve la consulta de datos en el backend - `RN-SIT-208`).*

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Vista General de la Grilla de Controladores
* **Archivo local:** [`assets/vista_listado_controladores.png`](assets/vista_listado_controladores.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla completa del submódulo `CONTROLADORES` dentro de `CELL INVENTORY`:
  1. Breadcrumb superior: `Inicio / Cell Inventory`.
  2. Cabecera con campo de texto `Nombre` (con placeholder indicativo), botón azul secundario `FILTRAR` y botón fucsia primario `CREAR CONTROLADOR` alineado a la derecha.
  3. Grilla de datos con fondo blanco y cabecera en lila suave, mostrando los primeros 10 registros del catálogo con las columnas:
     - `Acción`: Botón circular con icono de tres puntos verticales (`⋮`).
     - `Nombre`: Códigos de controlador (ej: `BSC05HLV`, `BSC09HLV`, `BSC14HSI`, `BSC13HSI`, `BSC11HSI`, `RNC21HTR`, `RNC03HAR`, `BSC01HAR`, `BSC02HAR`, `RNC15HSI`).
  4. Barra de paginación inferior: Navegación de páginas numéricas (`1`, `2`, `3`, `4`, `5`, `6` ... `19`) con botones de avance/retroceso y contador informativo `Total 181` en la esquina inferior derecha.

### Referencia Visual 02: Menú Contextual de Acciones Desplegado
* **Archivo local:** [`assets/vista_listado_controladores_con_boton_acciones_desplegado.png`](assets/vista_listado_controladores_con_boton_acciones_desplegado.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el menú emergente flotante (popover contextual) desplegado al hacer clic en el botón de tres puntos verticales (`⋮`) de la columna `Acción` de una fila específica:
  1. Opción de menú interactiva: **"Editar controlador"**, acompañada de su respectivo ícono gráfico de lápiz de edición.
  2. Posicionamiento contextual anclado a la fila correspondiente.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH / Ruta en Sistema Actual:** `/cell-inventory/controllers`  
- **Ruta de Navegación:** Menú Lateral > `Cell Inventory` > `Controladores`  
- **Permisos de Seguridad Asociados:**  
  - `Visualizar controladores` (Lectura del catálogo y renderizado de grilla).  
  - `Crear controladores` (habilita botón de creación).  
  - `Editar controladores` (habilita opción de edición en popover).  
- **Épica Relacionada:** Cell Inventory / Catálogos Técnicos de Radiodifusión  
- **Tablas y Entidades de Base de Datos Relacionadas:**  
  - `controladores` / `cat_controladores`:  
    - `id` (BIGINT / SERIAL, Primary Key).  
    - `nombre` (VARCHAR(50), Not Null, Unique, ej: `BSC05HLV`, `RNC21HTR`).  
    - `estado` (VARCHAR(20), Default `'ACTIVO'`).  
    - `created_at` (TIMESTAMP).  
    - `updated_at` (TIMESTAMP).  
  - `celdas` (Columna `controlador` que almacena el nombre del controlador asociado a la celda; 181 valores únicos registrados en inventario según [`catalogo_campos_cell_inventory.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md)).  
- **Dependencias Funcionales Directas e Historias Relacionadas:**  
  - `HU-SIT-001`: Consulta de Códigos Únicos y arquitectura base de Sites Inventory.  
  - `HU-SIT-013`: Consulta y edición de inventario de celdas (consumidor directo del catálogo de controladores).  
  - `HU-SIT-037`: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas (catálogo técnico hermano en Cell Inventory).  
  - `HU-SIT-041` *(Siguiente en Roadmap)*: Creación Individual de Controladores en Catálogo Maestro (acción botón `CREAR CONTROLADOR`).  
  - `HU-SIT-042` *(Siguiente en Roadmap)*: Edición Individual de Controladores de Red Celular (acción contextual `Editar controlador`).  
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal de ticket en backlog por el PO / Scrum Master)*.  
- **Figma / UX:** En proceso de homologación con el Design System Corporativo de Telefónica / Integratel.

---

### ✅ Puntos de Auditoría Homologados por el Analista Funcional:
1. **Accionamiento de Búsqueda por Tecla `Enter`:** Confirmado: se tiene que accionar sí o sí el botón "FILTRAR"; presionar la tecla `Enter` en el input no dispara el filtrado de forma automática (`RN-SIT-207`).
2. **Habilitación de Ordenamiento Interactivo (Sort):** Confirmado: no se habilitará ordenamiento interactivo por encabezado de columna; la columna `Nombre` presenta encabezado estático y el orden es alfabético ascendente fijo (`RN-SIT-209`).
3. **Advertencia de Celdas Activas Asociadas:** Confirmado: no se emite advertencia al usuario si el controlador tiene celdas operativas activas asociadas al ingresar a su edición.
4. **Control de Acceso para Consulta Externa o Auditoría:** Confirmado: no se habilita acceso en modo solo lectura para usuarios externos o auditoría; el acceso a la bandeja está reservado exclusivamente a perfiles que posean los permisos oficiales `Editar controladores` o `Crear controladores` (`RN-SIT-206`).
5. **Enriquecimiento de Atributos y Exportación:** Confirmado: se mantiene paridad estricta con el sistema As-Is (sin columnas técnicas adicionales de Vendor/Tecnología ni botones de exportación ad-hoc en esta pantalla).
