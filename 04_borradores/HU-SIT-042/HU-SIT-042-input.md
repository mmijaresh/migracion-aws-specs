---
id: HU-SIT-042
title: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular
epic: Gestión de Catálogo Maestro de Controladores de Red Móvil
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

- **Código / ID de Historia:** `HU-SIT-042`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la consulta/visualización `HU-SIT-040` y la creación dinámica múltiple `HU-SIT-041`).*
- **Título de la Historia:** Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional y normalización de catálogo).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy).  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Maestros de Red Celular / Submódulo "CONTROLADORES" (Ruta base: `/cell-inventory/controllers/`).  
  *(✅ Módulo indicado en el levantamiento funcional).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario autenticado accede al menú lateral izquierdo y localiza la sección **"CELL INVENTORY"** (resaltada en púrpura al expandirse).
  2. Dentro de las opciones del submenú desplegado, hace clic en **"CONTROLADORES"** (opciones complementarias del módulo: *Importador Masivo*, *Modelo Antenas*, *Repositorio Reportes*).  
  *(✅ Confirmado en la navegación del sistema).*
- **Rol de Usuario (Como):** Gestor de Despliegue Móvil (`DESPLIEGUE_MOVIL_GESTOR`), Administrador Técnico de Inventario (`SOPORTE | Administrador`) o Planificador/Controlador (`PLANESTRATEGICA_CONTROLADOR`), contando con el permiso específico `Editar controladores` (Permission ID legacy: `118`) y permisos de lectura en Cell Inventory (`RN-SIT-206`).  
  *(✅ Perfiles y permiso específico confirmados).*
- **Acción / Necesidad (Quiero):** Seleccionar un controlador existente desde el listado maestro de controladores y modificar su denominación mediante una ventana modal interactiva de edición individual.  
  *(✅ Enunciado provisto en el requerimiento funcional).*
- **Valor / Beneficio (Para):** Corregir errores tipográficos, ajustar denominaciones ante cambios de topología o vendor, y mantener homologado el catálogo de controladores (BSC / RNC) sin romper la integridad referencial ni la trazabilidad histórica de las celdas y sectores que operan vinculados a dicho controlador en la red móvil nacional.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la arquitectura de telefonía móvil gestionada por Sites Inventory, los controladores (Base Station Controllers - **BSC** para tecnologías GSM/2G y Radio Network Controllers - **RNC** para tecnologías UMTS/3G) representan nodos lógicos de concentración a los cuales se vinculan jerárquicamente las estaciones base (BTS/NodeB), sus sectores de radiodifusión y las celdas de cobertura celular.  
  La actualización y mantenimiento de sus denominaciones en el catálogo maestro es indispensable para:
  1. Corregir desfases de nomenclatura operativa y homologar el inventario corporativo frente a los sistemas de gestión de red de los operadores y vendors (OSS/EMS como Ericsson, Huawei, Nokia).
  2. Garantizar la coherencia nominal en los reportes regulatorios entregados ante el Ministerio de Transportes y Comunicaciones (MTC).
  3. Permitir la reasignación descriptiva sin alterar las relaciones de base de datos relacionales ya consolidadas.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales válidas y un rol que cuente con el permiso `Editar controladores` (ID: 118) y acceso de lectura a Cell Inventory (`RN-SIT-005`, `RN-SIT-206`).
  2. En el menú lateral izquierdo, hace clic en la sección `CELL INVENTORY`.
  3. En las opciones desplegadas, selecciona el submódulo `CONTROLADORES`.
  4. La pantalla principal carga la grilla maestra con las columnas `Acción` y `Nombre`, el buscador por nombre, el botón `FILTRAR`, el botón `CREAR CONTROLADOR` y el paginador con el consolidado total de registros (`Total 181` en la captura As-Is).
  5. El usuario ubica en la grilla el controlador específico cuya denominación requiere corregir (por ejemplo, `BSC05HLV`), ya sea utilizando el filtro de texto o navegando entre las páginas numéricas (`HU-SIT-040`).

- **Flujo de Interacción Paso a Paso (As-Is) (✅ Entregado):**  
  1. **Ubicación del Registro:** El usuario localiza en la grilla la fila correspondiente al controlador a modificar (ej. `BSC05HLV`).
  2. **Apertura del Menú Contextual:** En la columna `Acción`, el usuario hace clic sobre el botón de tres puntos verticales (`⋮`) de dicha fila.
  3. **Selección de la Acción:** Se despliega un menú flotante tipo popover donde el usuario hace clic en la opción `Editar controlador` (acompañada visualmente por un ícono de lápiz de edición).
  4. **Despliegue del Modal de Edición:** El sistema abre una ventana modal emergente centrada titulada `Editar controlador`, la cual contiene:
     - Botón de cierre en cruz (`✕`) en la esquina superior derecha para cancelar la operación.
     - Campo de texto editable denominado `Nombre controlador` (identificador en formulario DOM legacy: `controladores.0.txtcontrolador`), precargado con el nombre vigente del controlador seleccionado (`BSC05HLV`).
     - Botón de acción principal `Guardar` (con ícono representativo de persistencia).
  5. **Modificación del Dato y Descarte Directo:**  
     - El usuario edita el texto en la caja de texto (por ejemplo, ajustando el nombre a una denominación estandarizada o corrigiendo caracteres erróneos). Se admiten caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (`RN-SIT-216`).
     - Si el usuario decide cancelar la operación y presiona el botón de cierre en cruz (`✕`), la tecla `Escape` o hace clic fuera del modal (*click-outside*), el sistema **cierra directamente la ventana modal** descartando los cambios en memoria sin solicitar diálogo interactivo de confirmación (`MSG-SIT-CNF-009` queda descartado por definición funcional).
  6. **Confirmación y Envío:** El usuario hace clic en el botón `Guardar`.
  7. **Transición, Validación y Feedback Operativo:**
     - El botón de guardado se deshabilita y el sistema muestra un indicador de procesamiento / estado de carga transitorio (*"Cargando..."*, `MSG-SIT-INF-023`).
     - **Validación en Cliente:** Se valida que el campo no se encuentre en blanco tras aplicar trim (`RN-SIT-218`) y cumpla con el formato y longitud máxima permitida de 50 caracteres (`RN-SIT-216`).
     - **Validación de Unicidad y Persistencia en Backend:** La validación de unicidad contra el catálogo maestro (excluyendo el propio identificador del controlador) se evalúa de forma síncrona en el submit al presionar `Guardar` (`RN-SIT-219`), sin requerir validación asíncrona preventiva en *onBlur*. El backend valida claims JWT (`RN-SIT-206`), persiste la marca temporal `updated_at` y el usuario modificador `updated_by` desde el token JWT.
     - **Respuesta Exitosa:** Al completarse exitosamente la persistencia (`HTTP 200 OK`):
       * Se despliega una notificación flotante (toast) en la cabecera superior central con el mensaje de confirmación: *"Controlador guardado exitosamente"* (`MSG-SIT-SUC-017`).
       * La ventana modal se cierra de forma automática.
       * La tabla principal de controladores se refresca de forma reactiva, actualizando el nuevo nombre en la celda de la fila intervenida sin recargar la página completa (`window.location.reload()` prohibido) y manteniendo la página actual del paginador (`RN-SIT-221`).

- **Paso posterior en la operación (✅ Entregado):**  
  1. **Propagación Relacional Inmediata:** Todas las celdas, sectores, portadoras y estaciones asociadas a dicho controlador en `Cell Inventory` reflejan de forma automática la denominación actualizada a través de la clave foránea relacional (`id_controlador`), sin alterar IDs ni requerir migraciones de datos (`RN-SIT-220`).
  2. **Formularios de Celdas:** El selector desplegable de controladores en el alta y edición individual de celdas (`HU-SIT-013`) expone el nuevo nombre de forma inmediata.
  3. **Importación Masiva:** El validador del Importador Masivo (`HU-SIT-014`) reconoce el nuevo nombre como parte del catálogo válido de controladores.
  4. **Exportaciones y Reportes:** Los reportes técnicos y regulatorios de celdas y georreferenciación descargados desde Cell Inventory o Repositorio Reportes reflejan la nueva nomenclatura.

- **Premisa de Estado Operativo:**  
  - El usuario debe poseer el permiso `Editar controladores` (ID: 118); de lo contrario, la opción en el menú contextual se oculta o permanece deshabilitada (`RN-SIT-206`), y cualquier invocación directa a la API retorna `HTTP 403 Forbidden` (`MSG-SIT-ERR-146`).
  - El registro del controlador debe existir en el catálogo maestro y encontrarse en estado `ACTIVO` (`RN-SIT-210`).
  - La clave primaria del registro (`id_controlador`) es inmutable; la edición afecta exclusivamente el atributo descriptivo de nombre (`RN-SIT-220`).
  - ✅ **[Confirmado]:** Si el usuario modifica el texto y presiona el botón de cierre (`✕`), la tecla `Escape` o hace clic fuera del modal (*click-outside*), el sistema **cierra directamente descartando los cambios** en memoria sin solicitar confirmación preventiva. El mensaje `MSG-SIT-CNF-009` queda formalmente descartado.

- 🚫 **Fuera de Alcance para esta HU:**  
  - Creación de nuevos controladores (funcionalidad cubierta de forma atómica en `HU-SIT-041`).
  - Eliminación física o baja lógica de controladores desde este modal (no existe botón de borrado de controlador en este flujo).
  - Reasignación masiva de celdas hacia un controlador diferente (cubierta en los flujos de gestión de celdas del Importador Masivo).
  - Modificación de atributos de infraestructura física (dirección IP, vendor, slots de tarjetas, puertos de conectividad E1/STM-1 o interfaces Ethernet).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### A. Grilla Base y Disparador de Edición

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Breadcrumb** | Texto / Navegación | No | Muestra la ruta jerárquica de navegación: `Inicio / Cell Inventory`. | ✅ [Dato Entregado]. Estático / Informativo. |
| **Cabecera de Usuario** | Header global | No | Despliega el identificador de usuario activo, perfil (`SOPORTE \| Administrador`), acceso a configuración y notificaciones. | ✅ [Dato Entregado]. Componente transversal del layout. |
| **Filtro Nombre** | Input de texto | No | Permite ingresar un criterio de búsqueda textual (placeholder: *"Nombre"*) para filtrar el catálogo de controladores (`RN-SIT-207`). | ✅ [Dato Entregado]. |
| **Botón FILTRAR** | Botón secundario (Azul) | No | Ejecuta la consulta filtrada sobre la grilla según el texto ingresado. Restablece la paginación a la página 1 (`RN-SIT-207`). | ✅ [Dato Entregado]. |
| **Botón CREAR CONTROLADOR** | Botón primario (Fucsia/Magenta) | No | Abre el modal dinámico de creación múltiple de controladores (`HU-SIT-041`). Requiere permiso ID: 119. | ✅ [Dato Entregado]. Fuera del alcance de esta HU. |
| **Columna Acción (Menú `⋮`)** | Botón desplegable por fila | No | Botón con ícono de tres puntos verticales. Al pulsarlo, despliega un menú flotante con las acciones disponibles para la fila (`RN-SIT-211`). | ✅ [Dato Entregado]. Un control interactivo por registro. |
| **Opción "Editar controlador"** | Ítem de menú contextual | **Sí** | Ítem dentro del menú desplegable, acompañado por ícono de lápiz. Al hacer clic, abre la ventana modal `Editar controlador` precargando los datos de la fila. | ✅ Requiere permiso específico `Editar controladores` (ID: 118). Si el usuario no tiene el permiso, la opción se oculta (`RN-SIT-206`). |
| **Columna Nombre** | Texto plano | No | Presenta la denominación vigente del controlador registrado (ej: `BSC05HLV`, `RNC21HTR`, `BSC14HSI`). | ✅ [Dato Entregado]. Corresponde al dato a modificar. |
| **Paginación y Contador** | Barra de paginación numérica | No | Barra inferior con botones anterior (`←`), siguiente (`→`), páginas intermedias con elipsis y etiqueta con el total consolidado (ej: `Total 181`) (`RN-SIT-208`). | ✅ [Dato Entregado]. Mantiene la página activa tras guardar. |

### B. Ventana Modal de Edición (`Editar controlador`)

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Precarga | Validación / Mensaje de Error Asociado | ⚠️ Estado / Definición UX |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Título del Modal** | Encabezado / Header | No | Muestra el texto fijo: `Editar controlador`. | Informativo. | ✅ [Dato Entregado]. |
| **Botón Cerrar (`✕`)** | Botón de control | No | Ubicado en la esquina superior derecha del modal; cancela la operación y cierra la ventana. | Cierra directamente descartando los cambios en memoria, sin solicitar confirmación interactiva (`MSG-SIT-CNF-009` descartado). | ✅ **[Confirmado].** Cierre directo sin diálogo modal de confirmación ante modificaciones no guardadas (`RN-SIT-218`). |
| **Nombre controlador** | Input de texto | **Sí** | Precarga el nombre actual del controlador seleccionado (identificador técnico en DOM: `controladores.0.txtcontrolador`). Permite edición de caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`). Aplica trim automático. | - Si queda vacío: *"El nombre del controlador es obligatorio."* (`MSG-SIT-ERR-149`, `RN-SIT-218`).<br>- Si excede 50 caracteres: *"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."* (`MSG-SIT-ERR-153`, `RN-SIT-216`).<br>- Si coincide con otro registro: *"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."* (`MSG-SIT-ERR-151`, `RN-SIT-219`). | ✅ **[Confirmado].** Admite alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (ej: `BSC_01-HLV`, `BSC/01`). Longitud máx. 50 caracteres. La validación de duplicidad se evalúa exclusivamente al hacer clic en Guardar (on-submit). |
| **Botón Guardar** | Botón primario (Submit) | **Sí** | Despacha la solicitud de actualización al backend. Durante el procesamiento se deshabilita y muestra spinner con texto transitorio *"Cargando..."* (`MSG-SIT-INF-023`). | Valida que el campo no esté vacío, longitud/formato y unicidad on-submit antes del cierre (`RN-SIT-221`). | ✅ Confirmado en flujo operativo. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente desde el catálogo oficial [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md))*

| Código Oficial | Nombre de la Regla | Condición Funcional y Comportamiento | ⚠️ Qué falta precisar / auditar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | El usuario debe poseer una sesión válida y roles autorizados para operar sobre el inventario de telecomunicaciones celulares. | ✅ [Dato Entregado]. Segregación por claims JWT. |
| **`RN-SIT-206`** | **Seguridad, Autorización RBAC y Visibilidad de Controles en Catálogo de Controladores** | La opción `Editar controlador` en el menú contextual de fila (`⋮`) solo se renderiza activa si el usuario cuenta con el permiso explícito `Editar controladores` (Permission ID legacy: `118`). Si el usuario no tiene dicho permiso, la opción se oculta de la interfaz. Si se invoca el endpoint directo de edición sin autorización, el backend bloquea la petición con `HTTP 403 Forbidden` y retorna `MSG-SIT-ERR-146`. | ✅ [Dato Entregado]. Roles habilitados: `DESPLIEGUE_MOVIL_GESTOR`, `SOPORTE \| Administrador`, `PLANESTRATEGICA_CONTROLADOR`. *(Homologa RN-CTRL-014).* |
| **`RN-SIT-216`** | **Restricciones de Formato, Longitud y Sanitización de Nombres de Controladores** | La denominación del controlador admite un máximo de 50 caracteres (`VARCHAR(50)`). Se autoriza el uso de caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (ej. `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1`). Sanitizado contra secuencias de inyección SQL, HTML o comillas. Si excede la longitud o no cumple el formato, se emite `MSG-SIT-ERR-153`. | ✅ **[Confirmado].** Homologa `RN-CTRL-005` y `RN-CTRL-012`. Caracteres especiales (guiones y barras) formalmente autorizados. |
| **`RN-SIT-218`** | **Obligatoriedad, Limpieza y Descarte Directo de Nombre en Edición** | El campo `Nombre controlador` dentro del modal no puede ser nulo, quedar vacío ni contener únicamente espacios en blanco (trim automático). Si queda vacío se emite `MSG-SIT-ERR-149`. Si se pulsa `✕`, tecla `Escape` o click-outside, el modal se cierra directamente descartando cambios sin confirmación interactiva (`MSG-SIT-CNF-009` descartado). | ✅ **[Confirmado].** Homologa `RN-CTRL-010`. Cierre directo sin diálogo modal de confirmación. |
| **`RN-SIT-219`** | **Validación de Unicidad en Modificación Excluyendo Registro Propio** | El nombre modificado no debe existir previamente en otro registro activo del catálogo (case-insensitive, excluyendo propio ID). La validación de duplicidad se evalúa únicamente al hacer clic en `Guardar` (on-submit), sin requerir validación asíncrona preventiva en tiempo real ni debounce en onBlur. Si coincide con otro registro, se bloquea con `HTTP 409 Conflict` y `MSG-SIT-ERR-151`. | ✅ **[Confirmado].** Homologa `RN-CTRL-011`. Validación de duplicidad evaluada on-submit al presionar Guardar. |
| **`RN-SIT-220`** | **Integridad Referencial y Preservación de Clave Primaria en Edición** | La edición actualiza exclusivamente el atributo descriptivo `nombre` del controlador en la tabla maestra, permaneciendo estrictamente inalterable su clave primaria (`id_controlador`). Todas las relaciones de clave foránea existentes hacia las tablas de celdas (`cell_inventory`), sectores, portadoras y estaciones se mantienen intactas, reflejando la nueva denominación de forma inmediata en todas las consultas relacionales del sistema. | ✅ [Dato Entregado]. Garantiza la continuidad e integridad histórica de todo el inventario de radiofrecuencia móvil. *(Homologa RN-CTRL-013).* |
| **`RN-SIT-221`** | **Persistencia, Auditoría, Cierre Automático y Refresco Reactivo en Edición** | Al pulsar `Guardar` con datos válidos, el botón se deshabilita y muestra el indicador transitorio *"Cargando..."* (`MSG-SIT-INF-023`). El backend registra la marca temporal `updated_at` y el usuario modificador `updated_by` desde el token JWT. Tras recibir `HTTP 200 OK`, se despliega la notificación toast de éxito `MSG-SIT-SUC-017` (*"Controlador guardado exitosamente"*), el modal se cierra automáticamente y la grilla maestra actualiza reactivamente la celda de la fila intervenida sin recargar la página completa ni resetear el paginador. Si ocurre un fallo de persistencia o red (`HTTP 500`), el modal permanece abierto preservando el texto digitado y se emite `MSG-SIT-ERR-154`. | ✅ **[Confirmado].** Homologa `RN-CTRL-015`. Auditoría de usuario en `updated_by` confirmada. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mensajes homologados contra [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md))*

- **Notificación Flotante de Éxito (Toast):**
  - **`MSG-SIT-SUC-017`**: *"Controlador guardado exitosamente"*  
    *(Notificación Toast en cabecera superior central, fondo blanco con bordes verdes y check circular verde tras persistencia exitosa. Homologa `MSG-SUC-001` y variante `MSG-SIT-SUC-016`).*

- **Indicador de Procesamiento (Feedback de Carga):**
  - **`MSG-SIT-INF-023`**: *"Cargando..."*  
    *(Feedback visual transitorio / spinner dentro del botón de guardado durante la llamada asíncrona al microservicio. Homologa `MSG-INF-001`).*

- **Validaciones de Formulario / En Línea:**
  - **`MSG-SIT-ERR-149`**: *"El nombre del controlador es obligatorio."*  
    *(Validación en línea al intentar presionar `Guardar` con el input vacío o con solo espacios. Homologa `MSG-VAL-001`).*
  - **`MSG-SIT-ERR-153`**: *"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."*  
    *(Validación en caso de sobrepasar el límite de 50 caracteres o ingresar secuencias no autorizadas. Homologa `MSG-VAL-002`).*

- **Mensajes de Error Backend y Bloqueo:**
  - **`MSG-SIT-ERR-151`**: *"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."*  
    *(Rechazo por colisión de unicidad al existir previamente otro controlador con el mismo nombre en la base de datos. Código HTTP 409 Conflict. Homologa `MSG-ERR-001`).*
  - **`MSG-SIT-ERR-154`**: *"Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente."*  
    *(Notificación toast de error transaccional de base de datos o timeout del servicio backend. Código HTTP 500. Homologa `MSG-ERR-002`).*
  - **`MSG-SIT-ERR-146`**: *"No cuenta con los permisos necesarios para editar controladores."*  
    *(Control de acceso y autorización RBAC denegado ante falta del permiso ID 118. Código HTTP 403 Forbidden. Homologa `MSG-ERR-003`).*

- 🚫 **Mensajes de Confirmación Descartados:**
  - **`MSG-SIT-CNF-009`**: `[Descartado por definición funcional]` - *"¿Está seguro de que desea salir? Se perderán las modificaciones no guardadas en el controlador."*  
    *(El analista funcional confirmó que el modal de edición se descarta y cierra directamente al pulsar el botón `✕`, tecla Escape o por click-outside sin desplegar diálogo interactivo de confirmación - `RN-SIT-218`).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla Principal de Controladores con Datos As-Is
* **Archivo local:** [`assets/vista_listado_controladores.png`](assets/vista_listado_controladores.png)  
  *(Copia de contexto: [`02_contexto/sites_inventory/flujos/cell-inventory/editar_controlador/vista_listado_controladores.png`](../../02_contexto/sites_inventory/flujos/cell-inventory/editar_controlador/vista_listado_controladores.png))*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla general del submódulo `CONTROLADORES` dentro de `CELL INVENTORY`. Se aprecia la cabecera superior con el breadcrumb `Inicio / Cell Inventory`, la barra de búsqueda con el input `Nombre`, el botón secundario `FILTRAR`, el botón primario fucsia `CREAR CONTROLADOR`, y la grilla maestra conteniendo las columnas `Acción` (con botón de tres puntos `⋮` por fila) y `Nombre` (con registros como `BSC05HLV`, `BSC09HLV`, `BSC14HSI`, `RNC21HTR`, etc.), finalizando con la paginación inferior indicando `Total 181`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma composición visual limpia y la navegación reactiva en Angular 17+.

```
+----------------------------------------------------------------------------------------------------+
| Inicio / Cell Inventory                                              SOPORTE | Administrador  ⚙ 🔔 |
|                                                                                                    |
|  +---------------------------+   +---------+   +-------------------+                               |
|  | Nombre                    |   | FILTRAR |   | CREAR CONTROLADOR |                               |
|  +---------------------------+   +---------+   +-------------------+                               |
|                                                                                                    |
|  +--------+-------------------------------------------------------------------------------------+  |
|  | Acción | Nombre                                                                              |  |
|  +--------+-------------------------------------------------------------------------------------+  |
|  |   ⋮    | BSC05HLV                                                                            |  |
|  |   ⋮    | BSC09HLV                                                                            |  |
|  |   ⋮    | BSC14HSI                                                                            |  |
|  |   ⋮    | RNC21HTR                                                                            |  |
|  |   ⋮    | BSC01HAR                                                                            |  |
|  +--------+-------------------------------------------------------------------------------------+  |
|  [←] [ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ] [ 6 ] [...] [ 19 ] [→]   Total 181                              |
+----------------------------------------------------------------------------------------------------+
```

---

### Referencia Visual 02: Menú Contextual de Acciones Desplegado
* **Archivo local:** [`assets/vista_listado_controladores_con_boton_acciones_desplegado.png`](assets/vista_listado_controladores_con_boton_acciones_desplegado.png)  
  *(Copia de contexto: [`02_contexto/sites_inventory/flujos/cell-inventory/editar_controlador/vista_listado_controladores_con_boton_acciones_desplegado.png`](../../02_contexto/sites_inventory/flujos/cell-inventory/editar_controlador/vista_listado_controladores_con_boton_acciones_desplegado.png))*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el estado interactivo al hacer clic sobre el botón de tres puntos verticales (`⋮`) de la columna `Acción` en la fila del controlador `BSC05HLV`. Se despliega un popover flotante posicionado a la izquierda/abajo que expone la opción interactiva:
  - `✏️ Editar controlador`  
  Al hacer clic en esta opción, el sistema activa la carga y apertura del modal de edición individual.
* **Comportamiento esperado en el nuevo sistema:** Popover contextual reactivo con soporte de cierre por clic externo (*click-outside*) y navegación accesible por teclado (`Escape` para cerrar).

```
+----------------------------------------------------------------------------------------------------+
|  +--------+-------------------------------------------------------------------------------------+  |
|  | Acción | Nombre                                                                              |  |
|  +--------+-------------------------------------------------------------------------------------+  |
|  |   ⋮    | BSC05HLV                                                                            |  |
|  +--------------------+                                                                            |
|  | ✏️ Editar controlador|                                                                           |
|  +--------------------+                                                                            |
|  |   ⋮    | BSC09HLV                                                                            |  |
|  |   ⋮    | BSC14HSI                                                                            |  |
+----------------------------------------------------------------------------------------------------+
```

---

### Referencia Visual 03: Diagrama Estructural del Modal de Edición To-Be
* **Tipo de Referencia:** `[Especificación UI Modal - To-Be]`
* **Descripción Funcional:**  
  Representa la arquitectura visual de la ventana modal emergente `Editar controlador` con un único campo de texto editable y el botón de guardado.

```
+-----------------------------------------------------------------------+
|  Editar controlador                                               [✕] |
|-----------------------------------------------------------------------|
|                                                                       |
|  Nombre controlador *                                                 |
|  +-----------------------------------------------------------------+  |
|  | BSC05HLV                                                        |  |
|  +-----------------------------------------------------------------+  |
|  (Microtexto informativo o mensaje de validación si aplica)           |
|                                                                       |
|-----------------------------------------------------------------------|
|                                                          +---------+  |
|                                                          | Guardar |  |
|                                                          +---------+  |
+-----------------------------------------------------------------------+
```

---

## 7. Referencias Documentales y Trazabilidad

- **PATH del Sistema Actual (URL Legacy):** `/cell-inventory/controllers`
- **Módulo / Sección:** `CELL INVENTORY` > `CONTROLADORES`
- **Permiso del Sistema:** `Editar controladores` (Permission ID legacy: `118`), capacidad de visualización del catálogo (`RN-SIT-206`).
- **Roles Autorizados:** `DESPLIEGUE_MOVIL_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `SOPORTE | Administrador`.
- **Microservicio Target en AWS:** `ms-cell-inventory` / `ms-sites-inventory`.
- **Tabla Base de Datos Relacional:** `controladores` (o `cat_controladores` / `cell_controller`). Atributos clave:  
  - `id_controlador` (BIGINT / BIGSERIAL, PK inmutable).  
  - `nombre` (VARCHAR(50), NOT NULL, UNIQUE, admite alfanuméricos, espacios, guiones medios, guiones bajos y barras; ej: `BSC_01-HLV`, `BSC/01`).  
  - `estado` (VARCHAR(20), NOT NULL, Default `'ACTIVO'`).  
  - `created_by` (VARCHAR(100), NOT NULL, auditoría de usuario creador desde JWT).  
  - `created_at` (TIMESTAMP WITH TIME ZONE, Default `CURRENT_TIMESTAMP`).  
  - `updated_by` (VARCHAR(100), auditoría de usuario modificador desde JWT).  
  - `updated_at` (TIMESTAMP WITH TIME ZONE, Default `CURRENT_TIMESTAMP`).
- **Épica / Historias Relacionadas:**
  - [`HU-SIT-040`](../HU-SIT-040/HU-SIT-040-input.md): *Visualización, Búsqueda y Navegación del Listado Maestro de Controladores* (Grilla base y disparador de acción).
  - [`HU-SIT-041`](../HU-SIT-041/HU-SIT-041-input.md): *Creación Individual y Múltiple Dinámica de Controladores* (Alta de registros en catálogo maestro).
  - **`HU-SIT-042`**: *Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular* (Presente especificación).
  - [`HU-SIT-013`](../HU-SIT-013/HU-SIT-013-input.md): *Mantenimiento y Edición Individual de Celdas en Cell Inventory* (Consumo relacional de controladores por celda).
  - [`HU-SIT-014`](../HU-SIT-014/HU-SIT-014-input.md): *Importador Masivo de Celdas y Sectores en Cell Inventory* (Validación de catálogo de controladores en carga masiva).


---

### ✅ Puntos Auditados y Homologados por el Analista Funcional:
1. **Comportamiento al Descartar Cambios (Botón `✕` / Click-Outside / Escape):** **Confirmado: cierre directo**. Si el usuario modificó el texto y presiona `✕`, tecla `Escape` o hace clic fuera del modal, el sistema cierra directamente descartando los cambios sin confirmación interactiva (`MSG-SIT-CNF-009` queda formalmente descartado).
2. **Juego de Caracteres Permitidos en Nombre:** **Confirmado: se autorizan caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`)**. Se admiten denominaciones como `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1` con un máximo de 50 caracteres (`VARCHAR(50)`), sanitizando contra inyección SQL, HTML o comillas (`RN-SIT-216`).
3. **Momento de Validación de Duplicidad:** **Confirmado: al guardar (on-submit)**. La validación de unicidad en base de datos excluyendo el propio ID se evalúa exclusivamente al hacer clic en el botón `Guardar`, sin requerir validación asíncrona preventiva en tiempo real ni debounce al desenfocar (`onBlur`) el input (`RN-SIT-219`).
4. **Auditoría Técnica de Modificación:** **Confirmado**. Durante la persistencia de la edición se actualiza la marca de tiempo `updated_at` y se almacena el usuario modificador `updated_by` extrayéndolo del token JWT de sesión (`RN-SIT-221`).
