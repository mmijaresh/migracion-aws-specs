---
id: HU-TIC-001
title: Bandeja Principal de Tickets, Filtros Multicriterio y Alcance de Visibilidad
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-004
  - RN-TIC-009
  - RN-TIC-010
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-11-18  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-001`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Bandeja Principal de Tickets, Filtros Multicriterio y Alcance de Visibilidad  
  *(✅ Título oficial validado en la Matriz del Dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Listado Principal de Tickets)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Solicitante (Gestor de Obra / Gestor TDP)**: Para consultar los tickets de incidencia o requerimiento que he reportado (o aquellos dentro de mi alcance asignado), verificar su estado actual y dar seguimiento al tiempo transcurrido de atención.  
  - Como **Analista de Tickets**: Para supervisar de forma centralizada la bandeja de tickets entrantes y en curso según las reglas de visibilidad o alcance global, filtrarlos por múltiples criterios y acceder a las acciones de triaje, observación o cierre.  
  - Como **Especialista de Soporte (Usuario Asignado)**: Para localizar rápidamente los tickets derivados a mi bandeja de trabajo (mediante el filtro *Solo mis asignados* y filtros taxonómicos) y gestionar su atención técnica dentro de los acuerdos de nivel de servicio (SLA).  
  *(✅ Roles verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Visualizar y operar la Bandeja Principal de Tickets con paginación, ordenamiento, búsqueda rápida por texto, personalización de columnas visibles, copiado rápido de código y título al portapapeles, cálculo dinámico del tiempo transcurrido desde la aprobación, aplicación automática del alcance de visibilidad por usuario/jerarquía y un panel desplegable con 8 filtros multicriterio (incluyendo la cascada *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*).  
  *(✅ Elicitado a partir de las capturas reales de la bandeja y las reglas verificadas del dominio).*
- **Valor / Beneficio (Para):** Contar con una consola única, ordenada y gobernada por reglas de visibilidad jurisdiccional que permita controlar el ciclo de vida operativo de los tickets de soporte, reducir los tiempos de localización de incidencias o requerimientos y monitorear el cumplimiento de los tiempos de atención desde su aprobación.  
  *(✅ Beneficio operativo y de gobernanza establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la operación diaria del ecosistema de gestión de obras y despliegue, los usuarios operativos reportan incidencias y requerimientos sobre los distintos paneles (*BUCLE - PEXT*, *BUCLE - PINT*, *+DESPLIEGUE*, *SITE INVENTORY*, *PANGEA*, *VALIDACIÓN DIGITAL*, entre otros). La **Bandeja Principal de Tickets** constituye el núcleo de entrada de la épica `HL-TIC-001`, donde convergen solicitantes, analistas de triaje y especialistas de soporte. Actualmente, esta bandeja resuelve dos necesidades críticas antes de cualquier acción transaccional: primero, aplica automáticamente las **Reglas de Visibilidad de Tickets** (`RN-TIC-010`) para que cada actor visualice únicamente sus propios tickets creados o los pertenecientes a los módulos y submódulos autorizados a su usuario, rol o permiso; y segundo, expone la grilla paginada de 13 columnas con el cálculo en línea del **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`) y un panel de **8 filtros combinables** con dependencia jerárquica en cascada (`RN-TIC-004`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma con credenciales corporativas válidas y permisos activos (`HU-USR-001`, `RN-GLO-002`), o ingresa mediante acceso federado desde la plataforma de obras, y selecciona en el menú lateral izquierdo la sección **Soporte** $\rightarrow$ opción **Ticket** (o es redirigido automáticamente a esta bandeja tras registrar un nuevo ticket en `HU-TIC-002`).
- **Paso posterior en la operación (✅ Entregado):**  
  A partir de los registros localizados en la bandeja, el usuario puede:
  1. Navegar al formulario de alta mediante el botón **Crear Ticket** o editar un ticket existente desde el menú `+Acciones > Editar` (`HU-TIC-002`).
  2. Abrir el modal de vista rápida o la ficha detallada, descarga de adjuntos y muro de comentarios con menciones mediante el ícono de vista o el menú `+Acciones > Ver` y `Ver Comentarios` (`HU-TIC-003`).
  3. Ejecutar el triaje de aprobación (individual o masiva), rechazo o asignación a especialista mediante los iconos de acción rápida de la fila (`HU-TIC-004`).
  4. Iniciar atención técnica, terminar atención a revisión, observar o cerrar/dar por atendido el ticket (`HU-TIC-005`).
  5. Apelar un ticket rechazado (`CERRADO`) o apelar la conformidad de un ticket finalizado (`ATENDIDO`) para reabrirlo a `SOLICITADO` (`HU-TIC-006`).
  6. Ejecutar la baja lógica de un ticket en estado `SOLICITADO` (`+Acciones > Borrar`) o exportar el reporte tabular mediante **Exportar Tickets** (`HU-TIC-007`).
  7. Consultar la línea de tiempo de cambios de estado del ticket mediante `+Acciones > Ver Movimientos` (`HU-TIC-008`).

- **Premisa de Estado Operativo:**  
  La bandeja carga y exhibe tickets en cualquiera de los 9 estados del ciclo de vida del dominio (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO` y `ELIMINADO`), ordenados por defecto por identificador (`Id`) de forma descendente (mostrando los más recientes primero) y aplicando de manera obligatoria en cada consulta el filtro de visibilidad por creador y/o alcance jerárquico (`RN-TIC-010`). Los botones e iconos de acción de cada fila se habilitan u ocultan dinámicamente según el estado actual del ticket y los permisos del rol autenticado.

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón Cabecera: Crear Ticket** | Botón de acción primario | No | Ubicado en la esquina superior derecha de la pantalla; redirige al formulario de creación de un nuevo ticket (`HU-TIC-002`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Botón Cabecera: Exportar Tickets** | Botón de acción secundario | No | Ubicado en la franja superior de la tarjeta de la tabla; dispara la exportación del reporte de tickets (`HU-TIC-007`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Buscador Rápido (`Buscar`)** | Campo de texto con ícono de lupa | No | Permite buscar por coincidencia parcial de texto sobre las columnas buscables de la grilla (`Codigo`, `Naturaleza`, `Titulo`, `Usuario creación`, `Panel`, `Modulo` y `Submodulo`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Botón Desplegable de Filtros (Ícono Embudo)** | Botón con insignia contadora (`0`, `1`, ...) | No | Muestra la cantidad de filtros activos y al hacer clic despliega el panel flotante **Filtros** con los 8 criterios de búsqueda avanzada. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png`). |
| **Selector de Columnas Visibles (Ícono Columnas)** | Botón desplegable de configuración de grilla | No | Ubicado a la derecha del ícono de filtros; permite al usuario mostrar u ocultar columnas de la tabla (como la columna `Adjuntos`, que inicia oculta por defecto). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` El ícono de 3 columnas es visible en las capturas, pero no hay captura del menú desplegado mostrando las columnas `Adjuntos` y `Tiempo Transcurrido`. Confirmar si `Tiempo Transcurrido` debe ser siempre visible por defecto en la nueva interfaz. |
| **Filtro 1.A: Panel** | Lista desplegable (`Todos`) | No | Primer nivel de la cascada taxonómica (`RN-TIC-004`). Lista los paneles activos (ej. `*+DESPLIEGUE*`, `*BUCLE - PEXT*`, `*BUCLE - PINT*`, `*SITE INVENTORY*`). Al cambiar su valor, limpia y recarga automáticamente el selector `Modulo` y reinicia `Submodulo`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png` y verificado con `RN-TIC-004`). |
| **Filtro 1.B: Modulo** | Lista desplegable dependiente (`Todos`) | No | Segundo nivel de la cascada taxonómica (`RN-TIC-004`). Carga únicamente los módulos activos pertenecientes al `Panel` seleccionado, ordenados por su secuencia configurada. Al cambiar, limpia y recarga el selector `Submodulo`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png` y verificado con `RN-TIC-004`). |
| **Filtro 1.C: Submodulo** | Lista desplegable dependiente (`Todos`) | No | Tercer nivel de la cascada taxonómica (`RN-TIC-004`). Carga únicamente los submódulos activos pertenecientes al `Modulo` seleccionado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png` y verificado con `RN-TIC-004`). |
| **Filtro 2: Naturaleza** | Lista desplegable (`Todos`) | No | Filtra los tickets por su naturaleza o tipo primario (`INCIDENCIA` o `REQUERIMIENTO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png`). |
| **Filtro 3: Estado** | Lista desplegable (`Todos`) | No | Filtra los tickets por su estado operativo dentro del ciclo de vida (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si al ingresar sin filtro de `Estado` se deben seguir incluyendo los tickets en estado `ELIMINADO` o si estos deben ocultarse por defecto salvo que el usuario filtre explícitamente por `ELIMINADO`. |
| **Filtro 4: Sla** | Lista desplegable (`Todos`) | No | Filtra los tickets según la política de Acuerdo de Nivel de Servicio asociada (ej. `Nivel A`, `Nivel B`, `Nivel C`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png`). |
| **Filtro 5: Usuario Asignado** | Lista desplegable con búsqueda (`Todos`) | No | Permite filtrar los tickets asignados a un especialista de soporte específico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar con el funcional si este selector debe listar únicamente a usuarios con rol de especialista de soporte (`Usuario Asignado`) o a todo el padrón de usuarios. |
| **Filtro 6: Usuario Creación** | Lista desplegable con búsqueda (`Todos`) | No | Permite filtrar los tickets según el usuario solicitante que los registró. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si para un usuario con restricción de ver solo sus propios tickets (`RN-TIC-010`) este filtro debe ocultarse o fijarse bloqueado con su propio nombre. |
| **Filtro 7: Solo mis asignados** | Casilla de verificación (Checkbox) | No | Al marcarse, acota inmediatamente la bandeja para mostrar únicamente los tickets en los cuales el usuario autenticado figura como especialista asignado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png`). |
| **Filtro 8: Rango de Fechas (`Desde` / `Hasta`)** | Selectores de fecha (`dd/mm/aaaa`) | No | Filtra los tickets por su fecha de creación desde la fecha inicial (`Desde`) hasta la fecha final (`Hasta`, la cual se pre-carga por defecto con la fecha actual del día). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Precisar el mensaje o comportamiento visual cuando el usuario selecciona una fecha `Desde` mayor que la fecha `Hasta`. |
| **Acción en Panel de Filtros: Resetear los filtros** | Enlace de acción rápida | No | Ubicado en la esquina superior derecha del panel **Filtros**; limpia todos los criterios seleccionados y restablece la consulta por defecto de la bandeja. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_filtros_ticketera.png`). |
| **Grilla: Casilla de Selección por Fila y Cabecera** | Casilla de verificación (Checkbox) | No | Permite seleccionar múltiples filas para acciones masivas (`Aprobar` en `HU-TIC-004` o `Exportar` en `HU-TIC-007`). Solo es seleccionable en filas cuyo estado sea `SOLICITADO` (`RN-TIC-005`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`: habilitada en filas `SOLICITADO` y oculta en `ATENDIDO` y `CERRADO`). |
| **Grilla: Iconos de Acción Rápida y Menú `+Acciones`** | Botones de ícono contextuales + Menú desplegable | No aplica | Muestra a la izquierda de cada fila los disparadores rápidos según estado/permiso (Aprobar, Rechazar, Asignar, Atender, Terminar atención, Observar, Cerrar, Apelar, Ver, Borrar) y el botón desplegable `+Acciones` con `Editar`, `Ver`, `Borrar`, `Ver Movimientos` y `Ver Comentarios`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png` y `assets/soporte_ticket_listado_menu_acciones_ticketera.png`). |
| **Grilla Columna 01: `Id`** | Texto numérico ordenable | Solo lectura | Identificador numérico correlativo interno del ticket (ej. `2244`, `2243`). La bandeja se ordena por defecto por esta columna de forma descendente. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Grilla Columna 02: `Codigo`** | Texto alfanumérico ordenable, buscable y copiable | Solo lectura | Muestra el código único correlativo diario del ticket con formato `TYYYYMMDD-NNNNNN` (ej. `T20261116-000012`). Al hacer clic sobre el código, lo copia al portapapeles y muestra el aviso *"Codigo copiado"*. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Grilla Columna 03: `Naturaleza`** | Texto en mayúsculas buscable | Solo lectura | Muestra la clasificación primaria del ticket: `INCIDENCIA` o `REQUERIMIENTO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Grilla Columna 04: `Estado`** | Insignia (Badge) con color dinámico | Solo lectura | Exhibe el estado actual del ticket (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`) aplicando el color de fondo y color de texto parametrizados en el catálogo de estados (`HU-TIC-012`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Grilla Columna 05: `Titulo`** | Texto descriptivo buscable y copiable | Solo lectura | Muestra el resumen o asunto del ticket (ej. `NO HAY DATOS EN LOG FIRMA DIGITAL`). Al hacer clic sobre el texto, lo copia al portapapeles y muestra el aviso *"Titulo copiado"*. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png`). |
| **Grilla Columna 06: `Fecha creación`** | Fecha y hora ordenable (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Estampa de fecha y hora exacta en que se registró el ticket (ej. `2026-11-16 19:23:13`). Permite ordenamiento ascendente y descendente. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 07: `Usuario creación`** | Texto buscable | Solo lectura | Nombre completo del usuario solicitante que creó el ticket (ej. `YORDANA CRISTINA MALDONADO`, `LUIS TORRES`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 08: `Usuario asignado`** | Texto informativo | Solo lectura | Nombre del especialista de soporte asignado para atender el ticket (ej. `Andrew Ipanaque`). Se muestra en blanco cuando el ticket aún no ha sido asignado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 09: `Panel`** | Texto en mayúsculas buscable | Solo lectura | Nombre de la plataforma o macro-dominio de Nivel 1 al que pertenece el ticket (ej. `+DESPLIEGUE`, `BUCLE - PEXT`, `BUCLE - PINT`, `SITE INVENTORY`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 10: `Modulo`** | Texto en mayúsculas buscable | Solo lectura | Nombre del proceso o módulo de Nivel 2 dentro del panel (ej. `CERTIFICACION DE OBRA`, `LICENCIA`, `VALIDACION DE OBRA`, `BUSQUEDA Y SANEAMIENTO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 11: `Submodulo`** | Texto buscable | Solo lectura | Nombre de la casuística o submódulo de Nivel 3 asociado al ticket (ej. `PROBLEMA DE DATOS`, `PROBLEMA CON WORKFLOW`, `PROBLEMA DE ACCESO`, `Gestión Administrativa`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_2_ticketera.png`). |
| **Grilla Columna 12: `Adjuntos`** | Texto numérico (Columna ocultable por defecto) | Solo lectura | Muestra la cantidad total de archivos adjuntos asociados al ticket a lo largo de su ciclo de vida. Inicia oculta por defecto y puede activarse desde el selector de columnas. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` No aparece en las capturas por estar oculta por defecto en la configuración inicial de la tabla. Confirmar si debe mantenerse oculta por defecto o visible. |
| **Grilla Columna 13: `Tiempo Transcurrido`** | Texto calculado dinámicamente | Solo lectura | Muestra el tiempo transcurrido desde la aprobación (`EN ATENCIÓN`) o asignación directa (`ASIGNADO`) del ticket hasta su último movimiento (si ya está `ATENDIDO`) o hasta el momento actual (si sigue en atención), conforme a la regla `RN-TIC-009`. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` La barra de desplazamiento horizontal en `assets/soporte_ticket_listado_2_ticketera.png` corta la vista en la columna `Submodulo`. Confirmar el formato textual exacto deseado para unidades de días, horas, minutos y segundos, y si debe añadirse semáforo visual cuando supere el tiempo objetivo de resolución de la política SLA. |
| **Paginación y Selector `por página`** | Controles de paginación e indicador de registros | Solo lectura | Muestra la leyenda *"Se muestran de X a Y de Z resultados"*, el selector desplegable `por página` (valor por defecto: `10`) y la barra numerada de páginas con botones de avance y retroceso. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png` y `assets/soporte_ticket_listado_2_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - El formulario y la lógica transaccional de **Creación y Edición de Ticket**, asignación inicial de SLA, etiquetas y carga de archivos adjuntos (cubierto en `HU-TIC-002`).
> - El modal y pantalla de **Ficha Detallada del Ticket**, descarga de adjuntos, bitácora de comentarios de proceso y chat colaborativo con menciones `@usuario` (cubierto en `HU-TIC-003`).
> - La ejecución transaccional y modales de **Triaje**: Aprobar individual/masivo, Rechazar y Asignar a especialista (cubierto en `HU-TIC-004`).
> - La ejecución transaccional y modales de **Atención Técnica**: Iniciar atención, Terminar atención a revisión, Observar y Cerrar/Atender (cubierto en `HU-TIC-005`).
> - La ejecución transaccional y modales de **Apelación de Rechazo y Apelación de Atención** (cubierto en `HU-TIC-006`).
> - La ejecución de la **Baja Lógica (`Borrar`) y la generación/descarga del archivo de Exportación de Tickets** (cubierto en `HU-TIC-007`).
> - La bandeja y línea de tiempo del **Log de Movimientos** (`HU-TIC-008`) y el CRUD administrador de **Reglas de Visibilidad de Tickets** (`HU-TIC-009`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-004`** | **Dependencia Jerárquica Estricta en Cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)** | En el panel de filtros de la bandeja principal, los selectores taxonómicos operan en cascada estricta: la selección de un `Panel` limpia y recarga únicamente los `Módulos` activos pertenecientes a dicho panel ordenados por su secuencia configurada, y la selección de un `Módulo` limpia y recarga únicamente los `Submódulos` pertenecientes a dicho módulo. | ✅ Validado en el catálogo oficial de reglas y en la captura del panel de filtros. |
| **`RN-TIC-009`** | **Algoritmo de Cálculo de Tiempo Transcurrido desde Aprobación** | El indicador `Tiempo Transcurrido` de cada fila se calcula tomando como fecha de inicio el movimiento en que el ticket pasó a `EN ATENCIÓN` (o a `ASIGNADO` si fue asignado directamente sin pasar por `EN ATENCIÓN`), y como fecha de corte la fecha de su último movimiento si el ticket ya alcanzó el estado `ATENDIDO`, o la fecha y hora actual del sistema si continúa en curso. | ⚠️ Confirmar si ante una **Apelación de Atención** (`HU-TIC-006`, que reabre un ticket `ATENDIDO` de vuelta a `SOLICITADO` y luego vuelve a aprobarse a `EN ATENCIÓN`), el cálculo debe tomar la primera aprobación histórica, la última aprobación tras la reapertura o acumular únicamente los tramos activos de atención. |
| **`RN-TIC-010`** | **Filtrado de Visibilidad de Bandeja de Tickets por Creador y por Reglas de Alcance Jerárquico** | La consulta de la bandeja principal aplica automáticamente el alcance del usuario autenticado combinando (mediante disyunción inclusiva cuando coexistan ambas condiciones): 1) Si el usuario posee la restricción de visualizar únicamente sus propios tickets creados, se filtra por su identificador de creador; 2) Si existen Reglas de Visibilidad activas que coincidan con el usuario, con alguno de sus roles o con alguno de sus permisos asignados, el sistema resuelve la lista de submódulos autorizados (incluyendo todos los submódulos hijos de los módulos autorizados) y filtra la bandeja por dichos submódulos. Si no tiene restricción de creador ni reglas específicas configuradas, visualiza el universo general según su rol de soporte. | ⚠️ Confirmar si un Especialista de Soporte que tiene reglas de visibilidad por Submódulo configuradas también debe ver siempre en su bandeja los tickets que le hayan sido asignados directamente (`Usuario asignado`), incluso si pertenecieran a un submódulo fuera de su regla habitual. |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | Los estados presentados en la columna `Estado` reflejan fielmente la situación actual alcanzada por el ticket dentro de su máquina de estados oficial, gobernando de manera determinista qué controles de selección y qué acciones de fila se muestran habilitados en la grilla. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Todo acceso a la Bandeja Principal de Tickets exige sesión autenticada activa y validación de los roles y permisos del usuario (`Solicitante`, `Analista de Tickets`, `Especialista de Soporte`) provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - Aviso flotante de copiado rápido al portapapeles al hacer clic sobre la celda `Codigo` o `Titulo` de la grilla: *"Codigo copiado"* / *"Titulo copiado"*.  
  *(Para el resto de la consulta de bandeja no aplica mensaje modal de guardado por tratarse de operaciones de lectura y filtrado).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación propio en `HU-TIC-001`; los modales de confirmación de triaje, atención, apelación y borrado corresponden a las historias `HU-TIC-004` a `HU-TIC-007`).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."*
  - `MSG-TIC-008`: *"Únicamente los tickets que se encuentran en estado SOLICITADO pueden ser dados de baja o seleccionados para aprobación masiva."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir en el catálogo oficial un mensaje de validación específico cuando el usuario ingrese en el panel de filtros una fecha `Desde` posterior a la fecha `Hasta` (ej. *"La fecha inicial 'Desde' no puede ser mayor que la fecha final 'Hasta' en el filtro de búsqueda."*).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Principal de Tickets — Vista Inicial, Buscador, Acciones por Fila y Primer Bloque de Columnas
* **Archivo local:** [`assets/soporte_ticket_listado_1_ticketera.png`](assets/soporte_ticket_listado_1_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla principal **Tickets > Listado** con el menú lateral izquierdo ubicado en **Soporte > Ticket**. En la esquina superior derecha aparece el botón **Crear Ticket** y dentro del contenedor de la grilla el botón **Exportar Tickets**, el buscador rápido **Buscar**, el botón de **Filtros** con contador (`0`) y el selector de columnas. La tabla presenta las casillas de selección por fila (habilitadas únicamente en los tickets con estado `SOLICITADO` y ausentes en `ATENDIDO` y `CERRADO`), los iconos de acción rápida contextuales, el botón desplegable **+Acciones** y las primeras 5 columnas de datos: `Id` (ordenado descendentemente desde `2244` hasta `2235`), `Codigo` (`T20261116-000012` a `T20261116-000003`), `Naturaleza` (`INCIDENCIA`, `REQUERIMIENTO`), `Estado` (insignias coloreadas para `SOLICITADO`, `ATENDIDO`, `CERRADO`) y `Titulo`. En el pie de tabla se observa el resumen *"Se muestran de 1 a 10 de 2,244 resultados"*, el selector `por página` en `10` y la paginación numerada (`1` a `225`).
* **Comportamiento esperado en el nuevo sistema:** Conservar la totalidad de capacidades de consulta, búsqueda, ordenamiento, paginación, selección restringida a `SOLICITADO` e insignias dinámicas de estado dentro del nuevo estándar visual corporativo.

### Referencia Visual 02: Bandeja Principal de Tickets — Desplazamiento Horizontal y Segundo Bloque de Columnas Taxonómicas y de Usuarios
* **Archivo local:** [`assets/soporte_ticket_listado_2_ticketera.png`](assets/soporte_ticket_listado_2_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la continuación horizontal de la misma grilla principal de tickets, evidenciando las siguientes 6 columnas visibles: `Fecha creación` (con formato `AAAA-MM-DD HH:mm:ss` y control de ordenamiento), `Usuario creación` (nombre completo del solicitante), `Usuario asignado` (nombre del especialista asignado o vacío si aún no se asigna), `Panel` (ej. `+DESPLIEGUE`, `BUCLE - PEXT`, `BUCLE - PINT`, `SITE INVENTORY`), `Modulo` (ej. `CERTIFICACION DE OBRA`, `LICENCIA`, `VALIDACION DE OBRA`, `REGISTRO DE ITEMPLAN`, `BUSQUEDA Y SANEAMIENTO`) y `Submodulo` (ej. `PROBLEMA DE DATOS`, `PROBLEMA CON WORKFLOW`, `PROBLEMA DE ACCESO`, `Gestión Administrativa`).
* **Comportamiento esperado en el nuevo sistema:** Mantener las columnas de trazabilidad de creación, asignación y taxonomía de 3 niveles, integrando además la visualización fluida de las columnas `Adjuntos` y `Tiempo Transcurrido`.

### Referencia Visual 03: Panel Desplegable con los 8 Filtros Multicriterio y Opción de Reseteo
* **Archivo local:** [`assets/soporte_ticket_listado_filtros_ticketera.png`](assets/soporte_ticket_listado_filtros_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel flotante **Filtros** desplegado al accionar el botón de embudo, con el enlace superior derecho **Resetear los filtros** y los 8 criterios de filtrado distribuidos en filas: 1) Cascada `Panel` (`Todos`), `Modulo` (`Todos`) y `Submodulo` (`Todos`); 2) `Naturaleza` (`Todos`), `Estado` (`Todos`) y `Sla` (`Todos`); 3) `Usuario Asignado` (`Todos`), `Usuario Creación` (`Todos`) y la casilla de verificación `Solo mis asignados`; y 4) Rango de fechas con los selectores `Desde` (`dd/mm/aaaa`) y `Hasta` (precargado con `17/11/2026`).
* **Comportamiento esperado en el nuevo sistema:** Replicar los 8 filtros multicriterio garantizando la recarga reactiva en cascada estricta *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo* (`RN-TIC-004`) y el reseteo integral en un clic.

### Referencia Visual 04: Menú Contextual `+Acciones` Desplegado por Fila
* **Archivo local:** [`assets/soporte_ticket_listado_menu_acciones_ticketera.png`](assets/soporte_ticket_listado_menu_acciones_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la bandeja de tickets operada con un perfil de soporte (`soporte3`) y el menú desplegable **+Acciones** abierto sobre un ticket en estado `SOLICITADO`, listando las 5 opciones de navegación y operación por fila: `Editar`, `Ver`, `Borrar` (resaltado en tono de alerta, disponible únicamente en estado `SOLICITADO`), `Ver Movimientos` y `Ver Comentarios`.
* **Comportamiento esperado en el nuevo sistema:** Proveer en cada fila los disparadores contextuales hacia las vistas y modales de las historias `HU-TIC-002` a `HU-TIC-008`, respetando estrictamente las reglas de visibilidad de cada acción según el estado del ticket y los permisos del usuario autenticado.

### Referencia Visual 05: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se define un rediseño de distribución para evitar el desplazamiento horizontal excesivo en las 13 columnas de la grilla.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets`  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-001`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md) (`FLUJO-TIC-SOP-BANDEJA`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 1, `HU-TIC-001`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-004`, `RN-TIC-009`, `RN-TIC-010`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
