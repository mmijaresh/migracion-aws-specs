# Reglas de Negocio: Dominio Sites Inventory (RN-SIT)

> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Mensajes Oficiales de Referencia:**
> - [`01_glosario/dominios/sites_inventory.md`](../dominios/sites_inventory.md) (`Catálogo Oficial de Mensajes`)  
> **Flujos Oficiales de Referencia:**  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md) (`FLUJO-SIT-BAJA-NR`)  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`)  
> - [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)

---

## Reglas generales de codigos unicos

### `RN-SIT-001`: Validación de generación de código único
* **Descripción:** El `Código Único` del sitio se genera automaticamente en base a un prefijo de dos letras que indica el departamento donde se encuentra ubicado el sitio (ex: LI(LIMA), TU(TUMBES), LL(LA LIIBERTAD), MD(MADRE DE DIOS), etc) y seguido de numero correlativo consecutivo sin espacio (ej: `LI00001`).  El codigo no se genera si no se envia como parametro de entrada el departamento o este no exista en el catalogo maestro de departamentos, en ese caso devuelve el mensaje `MSG-SIT-ERR-001`.
* **Tipo:** Validacion backend.

### `RN-SIT-002`: Situacion de un código único
* **Descripción:** Un codigo unico tiene el campo `Estado Global` que puede ser `Activo` o `Inactivo` y tambien el campo `Operatividad Global` que puede ser `Operativo` o `Inoperativo`. Un código único puede estar `Activo` e `Inoperativo` lo que indica que la instalación física existe o existen equipos presentes, pero el servicio no está activo en ese momento.  Un código único puede estar  `Activo` e `Operativo` lo que indica que la instalación física existe y el servicio está operativo en ese momento.  Un código único puede estar  `Inactivo` e `Inoperativo` lo que indica que la instalación física no existe y el servicio no está activo en ese momento es decir que se a retirado el sitio por completo. En el registro de un sitio manualmente, el sitio solo nace como activo y operativo si el estado de requerimiento de alta esta marcado con la opcion de "Finalizado implementacion" y con una fecha puesta en servicio valida.
* **Tipo:** Validación.

### `RN-SIT-003`: Sustento Técnico Obligatorio para Reubicación
* **Descripción:** Al solicitar la baja bajo la casuística de reubicación, la carga del archivo de sustento técnico es estrictamente obligatoria. Si no carga el archivo devolvera el mensaje `MSG-SIT-ERR-012`.
  * Formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`.
  * Tamaño máximo: **10 MB** (10,485,760 bytes).
* **Tipo:** Validación obligatoria de formulario y backend.

### `RN-SIT-004`: Inoperatividad Automática por Reubicación
* **Descripción:** Al activar la casilla o switch de "Reubicación", la *Operatividad Global* del sitio pasa automáticamente a `INOPERATIVO` en la solicitud y en el registro resultante.
* **Tipo:** Regla de transición de estado automática.

### `RN-SIT-005`: Permisos de Acceso, Segregación y Confidencialidad del Inventario por Empresa
* **Descripción:** El usuario debe contar con un rol activo con permisos de lectura sobre el inventario de sitios (`Sites Inventory`). Asimismo, el acceso a la información de los sitios está delimitado por la pertenencia del usuario: los gestores de Integratel con atribuciones globales pueden consultar la totalidad del inventario, mientras que las empresas colaboradoras, contratistas y proveedores externos únicamente pueden visualizar la información de aquellos sitios cuya empresa esté asociada al campo de propietario de infraestructura.
* **Tipo:** Seguridad y Autorización RBAC / Bloqueante.

### `RN-SIT-006`: Identificación Unívoca de Nombre de Estación
* **Descripción:** Todo sitio registrado en el inventario debe estar asociada a un Código Único y nombre de estación irrepetible bajo la nomenclatura corporativa oficial. Si el nombre digitado ya existe, se rechaza la persistencia con `MSG-SIT-ERR-007`.

### `RN-SIT-007`: Independencia entre Estado Administrativo y Operatividad
* **Descripción:** La condición administrativa del sitio (`Estado Global`) es independiente de su disponibilidad técnica (`Operatividad Global`). Un sitio formalmente constituido o activo administrativamente puede encontrarse en condición inoperativa debido a mantenimiento, desmontaje en curso, siniestro o suspensión de operaciones.

### `RN-SIT-008`: Hitos Operativos de Puesta en Servicio y Tráfico
* **Descripción:** Un sitio en etapas previas (búsqueda, saneamiento o construcción) puede existir en el inventario antes de entrar en servicio o cursar tráfico. El inventario reconoce válidamente sitios que aún no cuentan con fecha de tráfico o fecha de puesta en servicio (P.E.S.).

### `RN-SIT-009`: Validación de Existencia de Código Único en Consulta
* **Descripción:** Si el parámetro de ruta en la URL (ej: `/uniquecodes/{codigo_unico}`) no existe en la base de datos de Sites Inventory o no se encuentra disponible, el sistema debe impedir la carga de la ficha de detalle, retornar un mensaje de error controlado `MSG-SIT-ERR-004` ("Sitio no encontrado") y proveer navegación de retorno hacia la grilla general de Códigos Únicos.
* **Tipo:** Validación backend / Excepción controlada de consulta.

### `RN-SIT-010`: Navegación Reactiva y Persistencia de Contexto por Pestañas
* **Descripción:** El cambio entre pestañas (Información Básica, Torre, Propietario / Infraestructura, Actividades) debe realizarse de forma reactiva y asíncrona sin recargar la página completa (SPA/Microfrontend). El contexto del sitio consultado (código único y atributos maestros cargados en memoria) debe persistir durante la navegación activa del usuario.
* **Tipo:** Comportamiento funcional frontend / Persistencia de estado en sesión.

### `RN-SIT-011`: Auditoría de Acceso y Consulta de Ficha Técnica
* **Descripción:** Todo acceso y visualización de la ficha técnica de un sitio debe quedar registrado en los logs de auditoría interna de la plataforma, capturando identificador de usuario, timestamp, dirección IP, código único consultado y secciones visitadas para fines de trazabilidad operativa y seguridad.
* **Tipo:** Auditoría y trazabilidad / Seguridad.

### `RN-SIT-012`: Control de Acceso y Permiso de Creación de Código Único
* **Descripción:** La acción de crear un nuevo sitio mediante el botón "NUEVO" en la barra de acciones superior de la grilla de Códigos Únicos está restringida exclusivamente a usuarios con un rol operativo/gestor que posean el permiso explícito `crear codigo unico`. Si el usuario no cuenta con dicho permiso, el botón "NUEVO" no se renderiza en la interfaz.*
* **Tipo:** Seguridad y Autorización RBAC / Condición de visibilidad.

### `RN-SIT-013`: Formato Decimal de Coordenadas Geográficas
* **Descripción:** Los campos de coordenadas geográficas `Latitud` y `Longitud` exigen formato numérico decimal con separador de punto (`.`), admitiendo valores con signo negativo (ej: `-13.123456`, `-8.12345645`). No se admiten comas (`,`) ni separadores de miles; de ingresarse un formato incorrecto, el sistema bloquea el guardado y emite el mensaje `MSG-SIT-ERR-006`.
* **Tipo:** Validación de sintaxis y formato / Formulario y Backend.

### `RN-SIT-014`: Cascada Jerárquica Geográfica
* **Descripción:** La selección territorial opera bajo estricta dependencia jerárquica en cascada:
  1. `Provincia` depende del `Departamento` seleccionado (catálogo oficial de 25 departamentos y 196 provincias).
  2. `Distrito` depende de la `Provincia` seleccionada (1,874 distritos).
  3. `Centro Poblado` depende del `Distrito` seleccionado, consumiendo el maestro relacional oficial de alta volumetría.
  Al cambiar un nivel superior en la jerarquía, se limpian y reinicializan automáticamente los selectores subordinados.
* **Tipo:** Comportamiento funcional en cascada / Integridad referencial.

### `RN-SIT-015`: Autocálculo Territorial de Ubigeo y Tipo de Zona
* **Descripción:** Al completarse la selección del `Centro Poblado`, el sistema resuelve y autocalcula automáticamente en modo solo lectura:
  - `Código Ubigeo`: Identificador oficial estandarizado de 10 dígitos numéricos (ej: `2403010001`).
  - `Tipo de zona`: Clasificación territorial categórica (`URBANA` o `RURAL`) derivada de la cartografía oficial del UBIGEO.
  El usuario no puede editar manualmente estos valores calculados.
* **Tipo:** Autocálculo de negocio / Integridad de datos territoriales.

### `RN-SIT-016`: Dependencia y Bloqueo de Mimetizado de Torre
* **Descripción:** El selector secundario `Mimetizado` depende estrictamente del valor seleccionado en `Mimetizado tipo`:
  - Si `Mimetizado tipo` = `NO REQUIERE` -> El selector `Mimetizado` se bloquea o fija automáticamente en su única opción válida: `NO APLICA`.
  - Si `Mimetizado tipo` = `2 A 5 METROS` -> Habilita únicamente: *Antenas dentro de cercos perimétricos, integradas en fachadas, dentro de paneles de lamas, dentro de estructuras prismáticas*.
  - Si `Mimetizado tipo` = `5 A 10 METROS` -> Habilita únicamente: *Antenas mimetizadas con radomos, tanque de agua, fachada, mástiles tubulares y antenas trisector*.
  - Si `Mimetizado tipo` = `MAS DE 10 METROS` -> Habilita únicamente: *Mimetizaciones naturales, uso de postes y antenas trisector*.
  - Si `Mimetizado tipo` = `PROVEEDOR DE INFRAESTRUCTURA PASIVA` -> Habilita únicamente: *Tipo iglesia, panel publicitario, tanque elevado, monopolos, tri-tower*. *(Ref. técnica: RN-SIT-TOR-001).*
* **Tipo:** Validación condicional / Cascada de infraestructura estructural.

### `RN-SIT-017`: Habilitación Condicional de Clasificación de Tercero
* **Descripción:** En la pestaña Propietario, en cualquiera de los componentes evaluados (`Infraestructura`, `Piso`, `Servidumbre de Paso`, `Suministro Eléctrico`), el campo selector `Clasificación tercero` se mantiene deshabilitado e inactivo por defecto. Se activa y vuelve visible/mandatorio únicamente cuando el campo `Tipo de Adquisición` del respectivo componente es seleccionado con el valor `Tercero`. Sus opciones son: *Persona Natural, Persona Jurídica, Organismo Gubernamental, Sector Defensa, Comunidad*. Si se selecciona otro tipo de adquisición, el campo se oculta/limpia. *(Ref. técnica: RN-SIT-OWN-001).*
* **Tipo:** Regla de activación condicional de formulario.

### `RN-SIT-018`: Validación Integral Multi-pestaña Transversal al Guardar
* **Descripción:** Al presionar el botón "GUARDAR", el sistema ejecuta la validación síncrona de obligatoriedad y formato de todos los campos mandatorios distribuidos a lo largo de las tres pestañas (`Resumen`, `Torre` y `Propietario`). Si existe al menos un campo obligatorio vacío o inválido en cualquier pestaña:
  1. Se bloquea la persistencia y la llamada al servicio de creación.
  2. Se emite el mensaje global de alerta `MSG-SIT-ERR-005`.
  3. Se señalan visualmente con borde rojo y texto de advertencia los controles infractores dentro de cada pestaña respectiva.
  No se permite el guardado parcial ni inconsistente. *(Ref. técnica: RN-SIT-VAL-002).*
* **Tipo:** Validación integral de negocio / Bloqueante de persistencia.

### `RN-SIT-020`: Comportamiento Reactivo y Derivación de Estados por Requerimiento de Alta
* **Descripción:** En el registro y alta manual de un Código Único de Sitio, el valor seleccionado en el campo `Estado de Requerimiento de Alta` (sección Estación Móvil) determina de forma reactiva y vinculante la habilitación, obligatoriedad de campos de fecha y la situación administrativa/operativa inicial del sitio:
  1. **Casuística 1 — Estados Preliminares de Gestión y Construcción (`Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`):**
     - **Campos de fecha:** Se deshabilitan y limpian `"Última fecha de tráfico registrado"`, `"Fecha inicial de puesta en servicio"` y `"Fecha de trunco"`. El campo `"Fecha de baja de sitio"` (sección Estación General) permanece deshabilitado.
     - **Situación del sitio:** Se inicializa invariablemente como `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`.
  2. **Casuística 2 — Conclusión de Obra / Puesta en Operación (`Finalizado implementación`):**
     - **Campos de fecha:** Se habilita `"Última fecha de tráfico registrado"` (opcional) y se habilita `"Fecha inicial de puesta en servicio"` con carácter **estrictamente obligatorio**. Si se intenta guardar sin este campo, el sistema bloquea la persistencia con `MSG-SIT-ERR-008`. Los campos `"Fecha de trunco"` y `"Fecha de baja de sitio"` permanecen deshabilitados.
     - **Situación del sitio:** Al seleccionar una `Fecha inicial de puesta en servicio` válida, automáticamente el sitio nace con `Estado Global = Activo` y `Operatividad Global = Operativo`.
  3. **Casuística 3 — Arranque de Implementación (`Inicio de implementación`):**
     - **Campos de fecha:** Se habilitan en modo opcional `"Última fecha de tráfico registrado"`, `"Fecha inicial de puesta en servicio"` y `"Fecha de baja de sitio"` (sección Estación General). El campo `"Fecha de trunco"` permanece deshabilitado.
     - **Situación del sitio:** El sitio se inicializa como `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`.
  4. **Casuística 4 — Desistimiento o Interrupción (`Trunco en B&S`, `Trunco en Implementación`):**
     - **Campos de fecha:** Se habilita exclusivamente `"Fecha de trunco"` (opcional/condicional). Se deshabilitan `"Última fecha de tráfico registrado"`, `"Fecha inicial de puesta en servicio"` y `"Fecha de baja de sitio"`.
     - **Situación del sitio:** El sitio se inicializa como `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`.

  | Opción en "Estado de Requerimiento de Alta" | Última Fecha Tráfico Registrado | Fecha Inicial P.E.S. | Fecha Trunco | Fecha Baja de Sitio *(Sec. General)* | Estado Global Resultante | Operatividad Global Resultante |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **`Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`** | ⛔ Deshabilitado | ⛔ Deshabilitado | ⛔ Deshabilitado | ⛔ Deshabilitado | `Inactivo` | `Inoperativo` |
  | **`Finalizado implementación`** | 🔓 Habilitado *(Opcional)* | 🔓 **Habilitado (OBLIGATORIO)** | ⛔ Deshabilitado | ⛔ Deshabilitado | `Activo` *(al registrar P.E.S.)* | `Operativo` *(al registrar P.E.S.)* |
  | **`Inicio de implementación`** | 🔓 Habilitado *(Opcional)* | 🔓 Habilitado *(Opcional)* | ⛔ Deshabilitado | 🔓 Habilitado *(Opcional)* | `Inactivo` | `Inoperativo` |
  | **`Trunco en B&S` / `Trunco en Implementación`** | ⛔ Deshabilitado | ⛔ Deshabilitado | 🔓 Habilitado *(Opcional)* | ⛔ Deshabilitado | `Inactivo` | `Inoperativo` |

* **Tipo:** Lógica de Transición / Reactividad de Formulario y Validación Backend.

### `RN-SIT-024`: Requerimiento Condicional de Estación Móvil según Tipo de Estación
* **Descripción:** En el formulario de creación y actualización de Códigos Únicos de Sitio, la sección/pestaña `Estación Móvil` (que comprende `Estado de Requerimiento de Alta`, `Última Fecha de Tráfico Registrado`, `Fecha Inicial de Puesta en Servicio` y `Fecha Trunco`) es requerida y de llenado obligatorio exclusivamente cuando el campo `Tipo de estación` corresponda a una estación celular móvil: **`EB`** (o **`EBC`** - Estación Base Celular) o **`HBTS`** (Hotzone / Micro BTS). Para cualquier otra tipología de estación (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), la sección `Estación Móvil` no aplica:
  1. **Comportamiento en Frontend:**
     - Si `Tipo de estación` es `EB`/`EBC` o `HBTS`: La pestaña o sección `Estación Móvil` se visualiza habilitada, activa y con carácter obligatorio para su completitud. El selector `Estado de Requerimiento de Alta` es mandatorio y dispara las derivaciones de fechas y estados de `RN-SIT-020`.
     - Si `Tipo de estación` es otro valor: La sección `Estación Móvil` no aplica. Los controles asociados se deshabilitan, limpian y bloquean (o se ocultan), quedando exentos de validación de obligatoriedad al presionar "GUARDAR".
  2. **Comportamiento en Backend:**
     - Si el payload contiene un `Tipo de estación` celular (`EBC` o `HBTS`) y el bloque `estacionMovil` o el campo `estadoRequerimientoAlta` es nulo o vacío, se rechaza la solicitud emitiendo el mensaje `MSG-SIT-ERR-005`.
     - Si el sitio no es de tipo celular, el backend persiste los atributos móviles como valores nulos (`null`), garantizando la integridad de registros fijos o pasivos sin requerir datos celulares.
* **Tipo:** Validación condicional de formulario y backend / Reactividad de interfaz.

### `RN-SIT-025`: Comportamiento Reactivo y Habilitación de Clasificación y Tipo de Torre según Ubicación (Indoor / Outdoor)
* **Descripción:** En la pestaña `Torre` del formulario de Códigos Únicos, el campo `Ubicación de torre` determina de forma reactiva la habilitación y obligatoriedad de los atributos estructurales `Clasificación de torre` y `Tipo de torre`:
  1. **Selección `INDOOR`:**
     - Al seleccionar `INDOOR`, los campos `Clasificación de torre` y `Tipo de torre` dejan de ser requeridos; el sistema los deshabilita inmediatamente y limpia/resetea cualquier valor previamente seleccionado.
     - Como consecuencia de la inhabilitación de la clasificación, el campo `Altura de edificio (m)` también queda deshabilitado y limpio (según `RN-SIT-026`).
  2. **Selección `OUTDOOR`:**
     - Al seleccionar `OUTDOOR`, se habilitan nuevamente para su selección tanto `Clasificación de torre` como `Tipo de torre`, adquiriendo carácter mandatorio/obligatorio para completar el registro.
* **Tipo:** Comportamiento reactivo de interfaz / Validación condicional frontend y backend.

### `RN-SIT-026`: Habilitación Condicional, Obligatoriedad y Formato de Altura de Edificio y Altura de Torre
* **Descripción:** En la pestaña `Torre` del formulario de Códigos Únicos, la captura y obligatoriedad de las alturas estructurales se rigen por las siguientes reglas:
  1. **Condicionalidad de `Altura de edificio (m)` según Clasificación:**
     - Si `Clasificación de torre = GREENFIELD`: La altura de edificación no aplica ni es requerida; el sistema deshabilita el campo y limpia/vacía automáticamente su contenido.
     - Si `Clasificación de torre` es **`ROOFTOP`** o **`MOVIL`**: El campo `Altura de edificio (m)` se habilita para edición y pasa a ser **estrictamente obligatorio**. Si el usuario intenta guardar el formulario sin este valor, se bloquea la persistencia con `MSG-SIT-ERR-005`.
     - Si `Ubicación de torre = INDOOR`: Al estar deshabilitada la clasificación (por `RN-SIT-025`), `Altura de edificio (m)` permanece deshabilitada y no requerida.
  2. **Formato Numérico Decimal de Alturas:**
     - Los campos `Altura de torre (m)` y `Altura de edificio (m)` son de tipo numérico expresados en metros, con formato de input decimal (utilizando punto `.` como separador decimal, ej: `30.00`, `12.50`).
     - No se permiten caracteres alfabéticos, símbolos especiales ni comas (`,`); cualquier formato inválido es bloqueado en interfaz y validado en backend.
* **Tipo:** Reactividad de formulario / Validación de obligatoriedad y formato decimal.


## Reglas del Proceso de Búsqueda y Saneamiento (B&S)

### `RN-SIT-019`: Estructura del Código de Seguimiento
* **Descripción:** Todo candidato asignado a un Torrero genera un Código de Seguimiento con la siguiente taxonomía:
  $$\text{[Prefijo]}-\text{[TipoAdquisición]}-\text{[Año\&Mes]}-\text{[ID]}-\text{[Candidato]}$$
  - **Prefijos:** `CSA` para Plan Móvil (Obras / Regulatorio); `CSR` para Plan de Reubicaciones.
  - **Tipo de Adquisición:** `TOR-COLO` (Coubicación en torre existente); `TOR-NUEVO` (BTS / Construcción nueva).
  - **Candidato:** Dígito numérico correlativo (`1`, `2`, `3`...).
* **Tipo:** Nomenclatura / Jerarquía de Candidatos.

### `RN-SIT-021`: Independencia Dual de Energía AC/DC en Implementación
* **Descripción:** En el flujo de B&S, los hitos de suministro eléctrico en Corriente Alterna (AC) y Corriente Continua (DC) se gestionan y evalúan de forma paralela e independiente. No obstante, ambas aprobaciones son obligatorias y concurrentes para habilitar la emisión de la Carta de Inicio y el encendido de equipos.
* **Tipo:** Control de proceso y compuerta lógica B&S.

### `RN-SIT-022`: Habilitación y Liquidación de Renta por Hito Operativo
* **Descripción:** El área de Contratos y Gestión Predial no puede autorizar, liquidar ni ejecutar desembolsos de renta predial hasta que el candidato alcance el estado formal `Finalizado Implementación` con Acta de Aceptación y P.E.S. registrada.
* **Tipo:** Regla de negocio administrativa / Bloqueante financiero.

### `RN-SIT-023`: Manejo de Rechazos y Estados de Truncado
* **Descripción:** La desaprobación o inviabilidad del candidato deriva automáticamente en estados de interrupción definitiva:
  - `Trunco en B&S`: Aplica si la inviabilidad técnica, predial o municipal ocurre durante las Fases 1 a 6 (Búsqueda hasta Entrega de Obra / LPE).
  - `Trunco Implementación`: Aplica si el rechazo técnico ocurre durante las Fases 7 u 8 (Energía, Acta de Aceptación o Carta de Inicio).
* **Tipo:** Transición de estado automática por excepción.


## Reglas de Edición y Actualización de Código Único

### `RN-SIT-027`: Permisos de Edición Granular (RN-SIT-EDIT-001)
* **Descripción:** La edición y actualización de la ficha técnica de un sitio existente en el inventario se rige por una matriz de cuatro permisos RBAC granulares e independientes:
  1. `Editar código único`: Permiso base requerido para visualizar la acción "Editar Código" en el menú contextual de la fila en la grilla y para modificar los campos generales del sitio (situación del sitio, fechas de tráfico y baja, medio de transmisión, contratos, etc.).
  2. `Editar leyenda de ubicación`: Requerido para habilitar la edición de los controles agrupados en la pestaña **Ubicación** (Departamento, Provincia, Distrito, Centro Poblado, Coordenadas de Latitud/Longitud, etc.). Si el usuario carece de este permiso, la pestaña completa se despliega en modo **Solo Lectura** (campos bloqueados/deshabilitados).
  3. `Editar leyenda de torre`: Requerido para habilitar la edición de los controles agrupados en la pestaña **Torre** (Ubicación de torre, clasificación, tipo de estructura, altura de torre, altura de edificio, mimetizado, fabricante, etc.). Si el usuario carece de este permiso, la pestaña completa se despliega en modo **Solo Lectura** (campos bloqueados/deshabilitados).
  4. `Editar nombre de estación`: Permiso de seguridad sensible requerido específicamente para desbloquear la edición del campo **Nombre de Estación**. Si el usuario no tiene asignado este permiso explícito, el campo permanece en modo **Solo Lectura**, aun cuando cuente con los permisos de edición base y de pestañas.
* **Tipo:** Seguridad y Autorización RBAC / Control de acceso granular a nivel de campo y pestaña.

### `RN-SIT-028`: Baja de Sitio y Cierre Operativo Reactivo (RN-SIT-EDIT-002)
* **Descripción:** La presencia de un valor en el campo `Fecha de baja de sitio` ejerce precedencia de negocio absoluta sobre la situación operativa y administrativa de la estación:
  1. **Ingreso o selección de Fecha de Baja:**
     - Al ingresar o seleccionar por primera vez una fecha válida en `Fecha de baja de sitio` (ej: `10-09-2026`), el sistema transiciona y fuerza reactivamente en pantalla:
       - `Estado Global` $\rightarrow$ Cambia automáticamente a **`Inactivo`**.
       - `Operatividad Global` $\rightarrow$ Cambia automáticamente a **`Inoperativo`**.
     - Ambos selectores (`Estado Global` y `Operatividad Global`) **se deshabilitan y bloquean de inmediato**, impidiendo cualquier modificación manual por parte del usuario, garantizando la regla de negocio de que ningún sitio con fecha de baja puede permanecer activo u operativo.
  2. **Eliminación o limpieza de Fecha de Baja:**
     - Si el usuario borra o limpia el valor del campo `Fecha de baja de sitio`, el sistema **desbloquea y rehabilita inmediatamente** los selectores de `Estado Global` y `Operatividad Global`.
     - El usuario recupera el control interactivo para seleccionar manualmente los estados correspondientes según el criterio técnico-operativo aplicable.
* **Tipo:** Comportamiento reactivo de interfaz / Transición automática de estados y bloqueo condicional.

### `RN-SIT-029`: Cálculo de Vigencia de Tráfico Móvil y Badge Dinámico (RN-SIT-EDIT-003)
* **Descripción:** La vigencia de tráfico de una estación móvil se calcula dinámicamente en tiempo real en base al campo `Fecha última de tráfico registrado` en relación con la fecha del sistema (`current_date`):
  1. **Cálculo de ventana móvil:** Se evalúa la diferencia temporal $\Delta = \text{current\_date} - \text{fecha\_trafico}$.
  2. **Sitio con tráfico activo ($\Delta \le 90 \text{ días}$ / 3 meses):** Si la fecha registrada se encuentra dentro de los últimos 3 meses (90 días calendario) respecto a la fecha actual, el componente visual **Badge de Tráfico Móvil** se muestra en estado activo con semáforo verde ("Con tráfico").
  3. **Sitio sin tráfico / inactivo ($\Delta > 90 \text{ días}$ o campo vacío):** Si la fecha de tráfico supera los 3 meses de antigüedad o el campo no registra fecha, el indicador visual conmuta automáticamente a estado inactivo en color gris o alerta roja ("Sin tráfico").
  4. Este cálculo se actualiza de manera reactiva en el formulario al modificar el datepicker y se computa de forma determinística en backend y vistas de consulta.
* **Tipo:** Regla de cálculo dinámico / Indicador visual reactivo.

### `RN-SIT-030`: Modal Informativo de Guardado Satisfactorio (RN-SIT-EDIT-004)
* **Descripción:** Ninguna operación de edición o actualización de atributos de un sitio debe culminar sin la presentación explícita de un modal informativo de confirmación de guardado exitoso:
  1. Al presionar el botón primario "GUARDAR" y superarse exitosamente todas las validaciones de obligatoriedad y formato (`RN-SIT-018`), el sistema interrumpe el flujo y despliega una ventana modal emergente con el mensaje oficial `MSG-SIT-SUC-002` (*"Los datos han sido guardados satisfactoriamente."*).
  2. El modal requiere que el usuario presione el botón de aceptación (ej. "Aceptar" o "Entendido") para confirmar la lectura de la notificación.
  3. Tras la confirmación del usuario, el modal se cierra, se persisten los cambios de forma definitiva, se actualiza el estado de la entidad y la grilla principal de Códigos Únicos se recarga automáticamente reflejando los nuevos badges de estado, operatividad y tráfico.
* **Tipo:** Interacción de usuario / Diálogo modal de confirmación obligatoria.

### `RN-SIT-031`: Auditoría Transaccional Obligatoria de Edición (RN-SIT-EDIT-005)
* **Descripción:** Toda modificación de atributos efectuada sobre un Código Único debe quedar registrada de forma inmutable, atómica y transaccional en la bitácora de auditoría del sistema:
  1. **Estructura del registro de auditoría:** Por cada atributo modificado, la bitácora debe almacenar:
     - `codigo_unico`: Identificador del sitio (ej: `PI00901`).
     - `usuario_id` y `usuario_nombre`: Identificador y nombre del usuario autenticado que ejecutó la acción.
     - `timestamp`: Marca temporal exacta (fecha y hora en UTC/zona horaria local) de la persistencia.
     - `valores_anteriores`: Valor previo de cada campo alterado (ej: `Estado del sitio: Activo`, `Operatividad: Activo`).
     - `valores_nuevos`: Valor resultante persistido (ej: `Fecha baja: 10-09-2026`, `Estado: Inactivo`, `Operatividad: Inactivo`).
  2. **Atomicidad transaccional:** El guardado de la entidad del sitio y la inserción del log de auditoría deben ejecutarse dentro de la misma transacción de base de datos. Si el registro de auditoría falla, se realiza un rollback estricto de toda la operación, emitiendo el mensaje `MSG-SIT-ERR-013`.
  3. **Visualización en pantalla:** Los registros deben ser consultables desde la pantalla de detalle de log (`/uniquecodes/logdetails/{codigo}`) en orden cronológico descendente, mostrando la comparación lado a lado de valores antiguos versus valores nuevos.
* **Tipo:** Auditoría, integridad y seguridad transaccional / Requisito no funcional de trazabilidad.



