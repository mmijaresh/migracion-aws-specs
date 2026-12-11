# Reglas de Negocio: Dominio Sites Inventory (RN-SIT)

> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Mensajes Oficiales de Referencia:**
> - [`01_glosario/dominios/sites_inventory.md`](../dominios/sites_inventory.md) (`Catálogo Oficial de Mensajes`)  
> **Flujos Oficiales de Referencia:**  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md) (`FLUJO-SIT-BAJA-NR`)  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`)  
> - [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
> - [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`)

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
* **Descripción:** Gobierna la autenticación, autorización y segregación de datos en el dominio Sites Inventory bajo los siguientes principios:
  1. **Segregación Territorial y por Empresa:** El usuario debe contar con un rol activo con permisos sobre el inventario de sitios. Los gestores de Integratel/Telefónica con atribuciones globales pueden consultar y operar la totalidad del inventario, mientras que las empresas colaboradoras (EECC), contratistas y proveedores externos únicamente pueden visualizar u operar aquellos sitios cuya empresa figure en la titularidad de infraestructura.
  2. **Combinación Múltiple de Roles (Multi-Role Support):** Se permite la asignación combinada de múltiples roles para un mismo usuario (mediante componentes multi-select de etiquetas/chips en seguridad). Los privilegios y capacidades funcionales son estrictamente acumulativos a través de la agregación de roles y scopes en el token JWT/claims de sesión.
  3. **Denegación Silenciosa por Filtrado Reactivo en Interfaz:** En componentes de selección de operaciones o módulos masivos (ej: selector desplegable "¿Qué vas a actualizar?" del Importador Masivo), si el usuario no cuenta con el rol o permiso habilitante para una casuística específica, dicha opción **no se renderiza en la lista desplegable** (ocultamiento dinámico sin mensajes de error disruptivos). A nivel de API REST/Backend, toda petición no autorizada se bloquea formalmente con estado `HTTP 403 Forbidden`.
  4. **Restricción Estricta de Edición para Empresas Colaboradoras (Contratistas y Torreras):** Las empresas colaboradoras (contratistas, proveedores y torreras externas) no tienen permisos o accesos para editar información en el sistema a menos que haya sido información original que ellos mismos hayan cargado (como en el flujo de Búsqueda & Saneamiento). Específicamente, tienen prohibida de forma absoluta la edición de Códigos Únicos, celdas (tanto en edición individual como masiva), usuarios, roles y accesos, así como la ejecución de actualizaciones masivas, independientemente de la titularidad del sitio.
* **Tipo:** Seguridad y Autorización RBAC / Bloqueante y Filtrado Reactivo.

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
* **Descripción:** La edición y actualización de la ficha técnica de un sitio existente en el inventario se rige por una matriz de cinco permisos RBAC granulares e independientes:
  1. `Editar código único`: Permiso base requerido para visualizar la acción "Editar Código" en el menú contextual de la fila en la grilla y para modificar los campos generales del sitio (situación del sitio, fecha de tráfico, medio de transmisión, contratos, tipo de estación, etc.).
  2. `Edit fecha baja sitio`: Permiso específico requerido para habilitar la edición del campo **Fecha de baja de sitio**. Si el usuario carece de este permiso explícito, el campo permanece en modo **Solo Lectura** (deshabilitado), impidiendo registrar o alterar la fecha de cese operativo aun contando con los permisos base.
  3. `Editar leyenda de ubicación`: Requerido para habilitar la edición de los controles agrupados en la pestaña **Ubicación** (Departamento, Provincia, Distrito, Centro Poblado, Coordenadas de Latitud/Longitud, etc.). Si el usuario carece de este permiso, la pestaña completa se despliega en modo **Solo Lectura** (campos bloqueados/deshabilitados).
  4. `Editar leyenda de torre`: Requerido para habilitar la edición de los controles agrupados en la pestaña **Torre** (Ubicación de torre, clasificación, tipo de estructura, altura de torre, altura de edificio, mimetizado, fabricante, etc.). Si el usuario carece de este permiso, la pestaña completa se despliega en modo **Solo Lectura** (campos bloqueados/deshabilitados).
  5. `Editar nombre de estación`: Permiso de seguridad sensible requerido específicamente para desbloquear la edición del campo **Nombre de Estación**. Si el usuario no tiene asignado este permiso explícito, el campo permanece en modo **Solo Lectura**, aun cuando cuente con los permisos de edición base y de pestañas.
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
  2. **Sitio con tráfico activo ($\Delta \le 90 \text{ días}$ / 3 meses):** Si la fecha registrada se encuentra dentro de los últimos 3 meses (90 días calendario) respecto a la fecha actual, el componente visual **Badge de Tráfico Móvil** se asocia al estado activo en semáforo verde ("Con tráfico").
  3. **Sitio sin tráfico / inactivo ($\Delta > 90 \text{ días}$ o campo vacío):** Si la fecha de tráfico supera los 3 meses de antigüedad o el campo no registra fecha, el indicador visual conmuta a estado inactivo en color gris o alerta roja ("Sin tráfico").
  4. **Consolidación visual al guardar:** La evaluación dinámica se computa a partir de la fecha ingresada, requiriéndose el guardado exitoso del formulario para consolidar y visualizar la actualización efectiva de estado y color del badge tanto en la ficha como en la grilla principal.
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


## Reglas de Importación Masiva de Códigos Únicos

### `RN-SIT-032`: Validación de Existencia de Código Único y Entidades Gestionadas
* **Descripción:** Todo registro procesado a través del motor de importación masiva debe contener un `Código Único` que exista previamente en la base de datos de Sites Inventory. Asimismo, el sitio debe pertenecer al ámbito de estaciones gestionadas por el módulo de Códigos Únicos:
  1. Si el `Código Único` no existe en la base de datos de inventario, la fila es marcada con estado `ERROR` en la grilla de validación del Paso 2, registrando la observación descriptiva mediante el mensaje `MSG-SIT-ERR-014` (*"No se pudo procesar ya que no existe o pertenece a BYS"*).
  2. Si el `Código Único` corresponde a un sitio o candidato perteneciente exclusivamente al flujo de Búsqueda y Saneamiento (`B&S` / `BYS`) que aún no ha sido formalizado en el inventario activo de Códigos Únicos, la fila es rechazada con el mismo mensaje `MSG-SIT-ERR-014`.
  3. No se permite la creación o inserción de nuevos códigos únicos a través del importador masivo; su alcance se limita estrictamente a la actualización de atributos de sitios preexistentes.
* **Tipo:** Integridad referencial backend / Validación bloqueante por registro.

### `RN-SIT-033`: Validación Estricta contra Catálogos Maestros Oficiales
* **Descripción:** Los valores textuales y categóricos ingresados en las columnas del archivo cargado deben coincidir de forma unívoca y exacta con los valores parametrizados en los catálogos maestros oficiales del sistema (disponibles en la descarga de catálogos del Paso 1):
  1. La validación normaliza espacios en blanco pero exige concordancia exacta con la denominación oficial del catálogo (ej: `OUTDOOR`, `INDOOR`, `GREENFIELD`, `ROOFTOP`, `Autosoportada`, `Monopolo`, etc.).
  2. No se admiten abreviaciones no homologadas, términos coloquiales ni errores tipográficos (ej: si se ingresa `INDOR` en lugar de `INDOOR`, la fila es rechazada con estado `ERROR`).
  3. Al detectarse una discrepancia, la grilla del Paso 2 muestra la observación en formato: `"{Nombre Columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_ingresado}"` (`MSG-SIT-ERR-015`).
* **Tipo:** Validación de integridad semántica y conformidad contra catálogo maestro.

### `RN-SIT-034`: Obligatoriedad de Identificadores y Atributos Mandatorios por Entidad
* **Descripción:** En la estructura de datos procesada para las 24 casuísticas de importación masiva, aplican las siguientes reglas transversales de obligatoriedad:
  1. **Ineludibilidad del Identificador de Sitio:** La columna `Codigo Único` es transversalmente obligatoria e ineludible en todas las plantillas; no puede estar vacía, nula ni deseleccionada en el mapeo de columnas.
  2. **Regla de Inspección Técnica Condicional:** Siempre que el formato o plantilla de una entidad contenga las columnas `Tipo inspección` y `Fecha inspección`, ambos atributos son **estrictamente obligatorios** junto con el `Codigo Único`. Si alguno de los dos campos viene vacío, la fila es rechazada en el Paso 2 con `MSG-SIT-ERR-016`.
  3. **Edición Parcial con Campos Opcionales:** Si la plantilla de la entidad no contiene columnas de inspección técnica, el `Codigo Único` es el **único valor obligatorio**; los demás atributos de la entidad son opcionales para permitir la actualización parcial y puntual de datos maestros (por ejemplo, en *Leyenda de ubicación*, es válido modificar exclusivamente el distrito informando únicamente `Codigo Único`, `Distrito`, `Tipo inspección` y `Fecha inspección`, sin requerir llenar departamento, provincia o msnm).
  4. **Excepción de Formatos Compactos (2 Columnas):** En aquellas plantillas o entidades pequeñas conformadas por únicamente dos columnas (`Codigo Único` + atributo destino, ej: *Nombre de estación*, *Fecha de baja de sitio*, *Última fecha de tráfico*), la segunda columna debe llenarse por completo de manera obligatoria.
  5. **Notificación de Error:** Si una fila presenta una celda vacía o con solo espacios en blanco en una columna mandatoria activa en el mapeo, el registro se clasifica como `ERROR` en el Paso 2 con la observación: `"{Nombre Columna} - Este campo es obligatorio"` (`MSG-SIT-ERR-016`).
* **Tipo:** Validación de obligatoriedad estructural por celda y columna.

### `RN-SIT-035`: Procesamiento Parcial Seguro y Tolerancia a Fallos en Lote
* **Descripción:** La ejecución de la importación y actualización masiva en el Paso 3 opera bajo un principio de tolerancia a fallos y procesamiento parcial seguro:
  1. Al presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", el sistema procesa y persiste exclusivamente aquellos registros cuyo estado de validación previo en el Paso 2 haya sido `OK`.
  2. Los registros que mantengan el estado `ERROR` son omitidos y excluidos automáticamente del lote de actualización, impidiendo que una falla puntual aborte el procesamiento del resto de registros válidos.
  3. La base de datos aplica persistencia aislada a nivel de transacción por bloque o por registro válido, garantizando que los registros correctos queden actualizados con estado final `ACTUALIZADO CORRECTAMENTE` y emitiendo el mensaje `MSG-SIT-SUC-003`.
* **Tipo:** Comportamiento transaccional / Tolerancia a fallos y resiliencia en operaciones masivas.

### `RN-SIT-036`: Auditoría Integral y Trazabilidad Histórica de Importación Masiva
* **Descripción:** Cada modificación de atributos persistida mediante el motor de importación masiva debe generar un registro de auditoría en la bitácora histórica del sitio:
  1. El origen o canal de modificación debe etiquetarse explícitamente como `"IMPORTACIÓN MASIVA"` en la descripción de la acción del log.
  2. Si la generación del log de auditoría falla durante la persistencia de un registro, dicho registro ejecuta rollback transaccional inmediato (`MSG-SIT-ERR-013`), preservando la integridad y la no repudición de los datos del inventario.
* **Tipo:** Auditoría y trazabilidad regulatoria / Seguridad de la información.

### `RN-SIT-037`: Consistencia y Coherencia de Estado y Operatividad en Lote
* **Descripción:** Regula la consistencia semántica entre el estado administrativo del sitio (`Estado Global`), su disponibilidad operativa (`Operatividad Global`) y los atributos de ciclo de vida (Fecha de baja, tipo y fecha de inspección) durante la actualización masiva bajo la casuística "Estado y operatividad global":
  1. **Exclusión de Búsqueda y Saneamiento:** Si el Código Único no existe en el inventario o corresponde a un sitio originado en el flujo de Búsqueda y Saneamiento (BYS) aún no formalizado en Códigos Únicos, la fila es rechazada con el mensaje `MSG-SIT-ERR-014`.
  2. **Condiciones para Estado Inactivo (`Estado Global = Inactivo` / `0`):**
     - La `Fecha de baja de sitio` es estrictamente obligatoria en el archivo. Si viene vacía o nula, se rechaza el registro con `MSG-SIT-ERR-020` (*"Estado global del sitio: revise la fecha de baja de sitio en el template"*).
     - En estaciones de Capa Móvil (sitios con estaciones EBC o HBTS), el sitio debe encontrarse en estado de requerimiento de alta 'trunco-implementacion' o 'finalizado-implementacion'. De no cumplirlo, se rechaza la fila con `MSG-SIT-ERR-019` (*"Estado global del sitio: revise el estado de requerimiento de alta(capa movil) la fecha de baja de sitio o reubicación"*).
     - La `Operatividad Global` se fuerza automáticamente a 'Inoperativo' (`0`).
  3. **Condiciones para Estado Activo (`Estado Global = Activo` / `1`):**
     - La `Fecha de baja de sitio` debe encontrarse estrictamente vacía en la plantilla. Si contiene una fecha en el archivo, se rechaza con `MSG-SIT-ERR-020` (*"Estado global del sitio: revise la fecha de baja de sitio en el template"*).
     - El sitio en el inventario no debe registrar previamente una fecha de baja persistida. Si el sistema detecta que el sitio ya posee fecha de baja, se rechaza con `MSG-SIT-ERR-021` (*"Estado global del sitio: revise la fecha de baja de sitio en el sistema"*).
     - En estaciones de Capa Móvil, el sitio requiere mantener estado de requerimiento de alta 'trunco-implementacion' o 'finalizado-implementacion' y no haber sido reubicado.
  4. **Incompatibilidad Operativa Estricta:** Un sitio no puede encontrarse administrativamente `Inactivo` y operativamente `Operativo` en simultáneo. Si la fila especifica `Operatividad Global = Operativo` (`1`) y `Estado Global = Inactivo` (`0`), el registro es rechazado emitiendo el mensaje `MSG-SIT-ERR-022` (*"Operatividad global del sitio: revise el estado y la operatividad del sitio"*). Toda condición de operatividad activa exige un estado administrativo activo.
  5. **Validación de Fechas y Catálogos de Inspección:** El `Tipo de inspección` debe corresponder a un valor válido del catálogo oficial (`RN-SIT-033`). La `Fecha de inspección` debe registrarse en formato de fecha válido y encontrarse comprendida entre el año 1990 (`1990-01-01`) y la fecha actual de operación (no se permiten fechas de inspección futuras).
* **Tipo:** Integridad semántica, validación de ciclo de vida e incompatibilidad de estados / Backend.

### `RN-SIT-038`: Reversión Condicional de Baja y Jerarquía de Códigos Similares
* **Descripción:** Gobierna la anulación y reversión de fechas de baja registradas en el inventario bajo la casuística masiva "Fecha de baja de sitio" cuando en el archivo se especifica el valor textual `'NULL'`:
  1. **Restricción por Reubicación Previa:** Si el Código Único registra antecedentes de reubicación formal (asociación a un código único anterior), el sistema prohíbe la anulación de la baja, emitiendo el mensaje `MSG-SIT-ERR-024` (*"Revise si el codigo único ha sido reubicado"*).
  2. **Jerarquía Taxonómica de Códigos Similares:** En aquellos sitios que compartan infraestructura física y mantengan relación de agrupación o códigos similares bajo una misma familia taxonómica, la facultad de revertir o anular la fecha de baja queda restringida de manera exclusiva al **Código Único Principal**:
     - Si el Código Único procesado forma parte de una agrupación de códigos similares pero no posee el atributo de nodo principal, el sistema rechaza la reversión con el mensaje `MSG-SIT-ERR-023` (*"El codigo unico tiene codigos unicos similares pero este codigo no es el codigo unico principal"*).
  3. **Efecto de la Reversión Aprobada:** Si el registro satisface ambas condiciones de negocio, el sistema limpia la fecha de baja del sitio en el inventario, habilitando la reactivación administrativa según los procedimientos estándar.
* **Tipo:** Integridad referencial taxonómica y control de ciclo de vida / Backend.

### `RN-SIT-039`: Cascada Automática de Inactivación por Baja de Sitio
* **Descripción:** Establece la propagación atómica de estados durante la asignación masiva de una fecha de cese de operaciones bajo la casuística "Fecha de baja de sitio" con fecha válida:
  1. **Condición de Capa Móvil:** Para sitios móviles (estaciones EBC o HBTS), la asignación de baja exige que el estado de requerimiento de alta se encuentre formalizado en 'trunco-implementacion' o 'finalizado-implementacion'.
  2. **Cascada Automática de Estados:** Al registrarse de forma exitosa una `Fecha de baja de sitio`, el sistema ejecuta una transición forzada y sincronizada en el inventario:
     - El `Estado Global` del sitio conmuta automáticamente a **`Inactivo`** (`0`).
     - La `Operatividad Global` del sitio conmuta automáticamente a **`Inoperativo`** (`0`).
  3. **Inmutabilidad de la Transición:** No se permite disociar la asignación de una fecha de baja de la inoperatividad y cese administrativo del sitio; la propagación es obligatoria y se persiste en la misma unidad transaccional junto a la bitácora de auditoría (`RN-SIT-036`).
* **Tipo:** Transición automática de estados y cascada operativa de ciclo de vida.

### `RN-SIT-040`: Desduplicación Inteligente y Priorización Temporal de Tráfico
* **Descripción:** Determina el tratamiento determinístico de filas repetidas y actualización de tráfico bajo la casuística masiva "Última fecha de tráfico" (`last-trafic-date`):
  1. **Desduplicación Heurística por Marca Temporal:** Si el archivo cargado contiene múltiples filas con el mismo `Código Único` pero con diferentes fechas de tráfico, el algoritmo no interrumpe el procesamiento ni marca error de duplicidad; en su lugar, agrupa los registros por Código Único y selecciona automáticamente la fecha más reciente (`max(fecha)`), descartando los registros anteriores o desactualizados del mismo lote.
  2. **Limpieza o Reseteo de Tráfico:** El sistema reconoce el valor textual `'NULL'` en la columna de fecha como instrucción explícita de limpieza, permitiendo blanquear el atributo de última fecha de tráfico en el inventario.
  3. **Segmentación Transaccional Resiliente:** La verificación de existencia en inventario (`RN-SIT-032`) y la persistencia de las fechas calculadas se ejecutan en bloques transaccionales segmentados (chunks de 500 registros) para optimizar el rendimiento y garantizar la consistencia en lotes de alta volumetría.
* **Tipo:** Algoritmo de desduplicación temporal y optimización de procesamiento en lote.

### `RN-SIT-041`: Restricción Anti-Colisión en Reubicaciones y Códigos Anteriores
* **Descripción:** Asegura la consistencia topológica y la integridad genealógica del inventario en la vinculación masiva de antecedentes de infraestructura bajo la casuística "Código anterior y reubicado":
  1. **Exclusión de Búsqueda y Saneamiento (BYS):** Los sitios originados a través del flujo de Búsqueda y Saneamiento que mantengan código de seguimiento BYS no formalizado en el inventario activo de Códigos Únicos quedan estrictamente excluidos de este proceso, emitiendo el mensaje `MSG-SIT-ERR-014` (*"No se pudo procesar ya que no existe o pertenece a BYS"*).
  2. **Reglas para Código Anterior:**
     - Debe existir previamente en el catálogo de códigos únicos activos del sistema.
     - **Unicidad de Vinculación en Inventario:** No puede encontrarse previamente asociado como código anterior de ningún otro sitio registrado en el sistema. De detectarse colisión, la fila se rechaza con `MSG-SIT-ERR-025` (*"Codigo unico anterior ya esta asociado a un codigo unico en el sistema "*).
     - **Unicidad en Archivo:** No puede figurar repetido en la columna de código anterior dentro del mismo archivo procesado (`count > 1`). Si se repite, se rechaza con `MSG-SIT-ERR-026` (*"Codigo unico anterior repetido en la columna"*).
     - **Prohibición de Autorreferencia:** El código anterior no puede ser idéntico al Código Único de la fila en evaluación. Si coinciden, se rechaza con `MSG-SIT-ERR-027` (*"Codigo unico es el mismo que el codigo unico anterior, porfavor corrija"*).
  3. **Reglas para Código Reubicado:**
     - Debe existir previamente en el catálogo oficial de códigos únicos.
     - **Unicidad de Vinculación en Inventario:** No puede encontrarse previamente asociado como código reubicado a otro registro en el sistema. Si existe colisión, se rechaza con `MSG-SIT-ERR-028` (*"Codigo unico reubicado ya esta asociado a un codigo unico anterior en el sistema "*).
     - **Unicidad en Archivo:** No puede figurar repetido en la columna de código reubicado dentro del archivo cargado (`count > 1`). Si se repite, se rechaza con `MSG-SIT-ERR-029` (*"Codigo unico reubicado repetido en la columna"*).
     - **Prohibición de Autorreferencia:** El código reubicado no puede ser idéntico al Código Único de la fila en evaluación. Si coinciden, se rechaza con `MSG-SIT-ERR-030` (*"Codigo unico es el mismo que el codigo unico reubicado, porfavor corrija"*).
* **Tipo:** Integridad referencial topológica, validación anti-colisión y anti-autorreferencia / Backend.

### `RN-SIT-042`: Identificación Dual y Planificación Temporal de Master Plan
* **Descripción:** Regula la asignación masiva de fechas de planificación estratégica bajo la casuística "Fecha de master plan":
  1. **Resolución de Identidad Dual:** El motor de importación admite la localización del registro objetivo mediante dos mecanismos de identificación alternativos:
     - Por `Código Único` estándar de inventario.
     - Por `Código de Seguimiento BYS`, correspondiente al expediente del módulo de Búsqueda y Saneamiento.
     - Si la búsqueda se realiza mediante código de seguimiento y dicho identificador no existe en el sistema, la fila se rechaza con el mensaje descriptivo `MSG-SIT-ERR-031` (*"Codigo seguimiento - No procesado ya que no existe el codigo de seguimiento"*).
  2. **Horizonte Temporal Prospectivo:** A diferencia de las fechas de inspección o puesta en servicio que exigen registro de eventos pasados o contemporáneos, la `Fecha de Master Plan` corresponde a un hito de planificación y proyección de despliegue. Por tanto, se admiten fechas a partir del `01/01/1990` sin límite temporal superior, facultando la carga de fechas futuras de despliegue y encendido.
  3. **Blanqueo de Planificación:** Se reconoce el valor textual `'null'` en la columna de fecha para blanquear o restablecer el valor del Master Plan en la ficha del sitio.
* **Tipo:** Resolución polimórfica de entidades y validación temporal de planificación / Backend.

### `RN-SIT-043`: Validación Numérica Decimal de Coordenadas WGS84
* **Descripción:** Los valores suministrados para los atributos de geolocalización `latitud` y `longitud` deben corresponder estrictamente al estándar WGS84 en formato numérico decimal:
  1. **Patrón Regex Obligatorio:** Tanto la latitud como la longitud deben cumplir con la expresión regular `/^-?\d+\.\d+$/` (ejemplo: `-14.958982`, `-75.123456`).
  2. **Formatos Prohibidos:** Se prohíben de forma estricta formatos basados en grados, minutos y segundos (GMS, ej: `12°04'30"S`), separadores decimales basados en coma (`,`) o valores alfanuméricos.
  3. **Control de Errores Específicos:**
     - Si el valor de latitud no es numérico o no cumple la sintaxis decimal, la fila se clasifica como `ERROR` en el Paso 2 con el mensaje `MSG-SIT-ERR-032` (*"El valor de latitud no es correcto, porfavor revise: {latitud_value}"*) o `MSG-SIT-ERR-033` (*"El campo latitud debe tener el formato correcto (ejemplo: -14.958982)."*).
     - Si el valor de longitud no es numérico o no cumple la sintaxis decimal, la fila se clasifica como `ERROR` con el mensaje `MSG-SIT-ERR-034` (*"El valor de longitud no es correcto, porfavor revise: {longitud_value}"*) o `MSG-SIT-ERR-035` (*"El campo longitud debe tener el formato correcto (ejemplo: -14.958982)."*).
* **Tipo:** Validación sintáctica y matemática de geolocalización / Backend.

### `RN-SIT-044`: Integridad Territorial Jerárquica en Cascada (Ubigeo)
* **Descripción:** La estructura político-administrativa (Ubigeo) declarada en la plantilla para la casuística "Leyenda de ubicación" debe respetar de manera estricta la jerarquía territorial nacional:
  1. **Validación de Departamento:** El valor ingresado en `departamento` debe coincidir (insensible a mayúsculas/minúsculas tras normalización de espacios) con un departamento registrado en el catálogo oficial de ubigeo. Si no coincide, se rechaza con `MSG-SIT-ERR-015` (*"Departamento - El valor no coincide con nuestro catalogo, por favor verifique: {department_value}"*).
  2. **Consistencia de Provincia:** No basta con que la provincia exista en el catálogo nacional general; debe pertenecer topológicamente al departamento especificado en la misma fila. De existir discordancia, la fila se marca con `ERROR` emitiendo el mensaje `MSG-SIT-ERR-037` (*"No existe la provincia para ese departamento, porfavor verifique"*).
  3. **Consistencia de Distrito:** El distrito especificado debe pertenecer obligatoriamente a la provincia informada. De no coincidir la relación de pertenencia distrital, se rechaza la fila con `MSG-SIT-ERR-038` (*"No existe el distrito para esa provincia, porfavor verifique "*).
  4. **Consistencia de Centro Poblado (si se declara):** Si la columna `Centro Poblado` contiene un valor, dicho centro poblado debe existir en el catálogo nacional y pertenecer al distrito especificado. Si no pertenece, se rechaza con `MSG-SIT-ERR-039` (*"No existe el centro poblado para ese distrito, porfavor verifique "*).
* **Tipo:** Integridad referencial jerárquica y validación topológica territorial / Backend.

### `RN-SIT-045`: Resolución Automática de Centro Poblado por Georreferenciación (Fallback)
* **Descripción:** Algoritmo de resolución espacial inteligente para centros poblados bajo la casuística "Leyenda de ubicación":
  1. **Condición de Disparo:** Aplica cuando la columna `Centro Poblado` se encuentra vacía o nula en la fila cargada, pero se suministran coordenadas geográficas válidas (`latitud` y `longitud` conforme a `RN-SIT-043`) junto a un `distrito` válido (`RN-SIT-044`), o cuando el sitio en inventario ya cuenta con coordenadas georreferenciadas.
  2. **Mecanismo de Georreferenciación:** El sistema ejecuta internamente una consulta espacial de proximidad (cálculo de distancia mínima respecto a la capa de polígonos/puntos de centros poblados del distrito) para inferir y resolver de manera determinística el identificador del Centro Poblado correspondiente.
  3. **Asignación y Persistencia:** El centro poblado resuelto se asocia automáticamente a la ficha del sitio sin interrumpir el proceso de importación masiva ni marcar error en el Paso 2.
* **Tipo:** Lógica algorítmica espacial / Asignación automática por georreferenciación.

### `RN-SIT-046`: Rango Temporal de Inspección Técnica
* **Descripción:** En la actualización masiva de atributos físicos bajo la casuística "Leyenda de ubicación", la columna `Fecha de inspección` se somete a validación de coherencia cronológica:
  1. **Formato:** La fecha debe registrarse en formato válido `d/m/Y` (día/mes/año).
  2. **Rango Temporal Permitido:** La fecha debe ser mayor o igual al `01/01/1990` y menor o igual a la fecha actual del sistema. Se prohíben estrictamente fechas futuras.
  3. **Tratamiento de Error:** Si la fecha no cumple el formato o se encuentra fuera del rango permitido, se rechaza la fila con estado `ERROR` en el Paso 2 emitiendo el mensaje `MSG-SIT-ERR-040` (*"Fecha inspección - El valor de fecha no es correcto: {inspectiondate_value}"*).
* **Tipo:** Validación temporal y consistencia histórica / Backend.

### `RN-SIT-047`: Persistencia y Auditoría de Datos de Inspección
* **Descripción:** Toda actualización masiva que altere atributos físicos o territoriales de ubicación ejecuta un registro específico en la bitácora técnica de inspecciones:
  1. **Campos Registrados:** Se crea un registro en la entidad de inspecciones almacenando: `codigo_unico`, `tipo_inspeccion`, `fecha_inspeccion`, `usuario` del usuario en sesión y `fuente = 'actualizacion_masiva_codigos_unicos'`.
  2. **Transaccionalidad:** Esta inserción se ejecuta en la misma transacción de actualización del sitio. Si la persistencia del registro de inspección falla, se ejecuta rollback del registro garantizando consistencia absoluta (`MSG-SIT-ERR-013`).
* **Tipo:** Auditoría técnica especializada y persistencia transaccional / Backend.

### `RN-SIT-048`: Calificación de Influencia Penitenciaria (INPE/MTC)
* **Descripción:** Regula la clasificación regulatoria de afectación por recintos carcelarios bajo la casuística "Alrededor penitenciarios":
  1. **Valores Admitidos:** La columna "Alrededor penitenciarios" acepta los valores normalizados `'SI'` y `'NO'` (o vacío para indicar ausencia de restricción).
  2. **Propósito Regulatorio:** Determina si la estación de telecomunicaciones se encuentra ubicada dentro del radio de influencia y restricción de radiofrecuencia establecido por el Ministerio de Justicia / INPE y fiscalizado por el MTC.
* **Tipo:** Clasificación regulatoria y normalización de atributos técnicos / Backend.

### `RN-SIT-049`: Integridad Cronológica de Fechas Contractuales y Vigencia
* **Descripción:** Regula la coherencia temporal de las fechas de inicio y fin de contrato en las plantillas masivas de actualización inmobiliaria y contractual:
  1. **Formato:** Ambas fechas deben expresarse en formato calendario válido `DD/MM/YYYY` (o `d/m/Y`).
  2. **Límite Inferior:** Ninguna fecha contractual puede ser anterior al año 1990 (`01/01/1990`). Si se ingresa una fecha previa o con formato inválido, la fila se rechaza en el Paso 2 con `MSG-SIT-ERR-045`.
  3. **Consistencia Cronológica:** La `Fecha de Fin de Contrato` debe ser cronológicamente posterior a la `Fecha de Inicio de Contrato` ($\text{Fecha Fin} > \text{Fecha Inicio}$). Si la fecha de fin es anterior o igual a la fecha de inicio, la fila se marca como `ERROR` con `MSG-SIT-ERR-044`.
* **Tipo:** Validación temporal y consistencia de vigencia contractual / Backend.

### `RN-SIT-050`: Coherencia Económica en Modalidades de Arrendamiento con Renta
* **Descripción:** En todas las modalidades contractuales categorizadas "Con Renta" (Infraestructura con Renta, Piso con Renta, Subarrendamiento con Renta, Espacio Adicional con Renta, y Servidumbre de Paso con condición onerosa):
  1. **Obligatoriedad del Monto:** Es mandatorio especificar el `Monto de Renta`. Dicho monto debe ser un valor numérico decimal estrictamente mayor a cero ($\text{Monto} > 0.00$). Se prohíben valores negativos, cero (`0.00`) o caracteres no numéricos. De infringirse, la fila se rechaza en el Paso 2 con `MSG-SIT-ERR-042`.
  2. **Obligatoriedad y Normalización de Moneda:** Es mandatorio declarar el `Tipo de Moneda`, el cual debe pertenecer al catálogo oficial de divisas autorizadas: Soles (`PEN`) o Dólares Americanos (`USD`). Si la celda viene vacía o con una divisa no soportada, se rechaza con `MSG-SIT-ERR-043`.
  3. **Inmutabilidad en Esquemas Sin Renta:** En las casuísticas definidas como "Sin Renta", el sistema fija automáticamente la condición económica como no onerosa, deshabilitando la obligatoriedad de monto y moneda en la validación.
* **Tipo:** Validación económica y consistencia de negocio financiero / Backend.

### `RN-SIT-051`: Consistencia Numérica en Plazos Contractuales y Días de Preaviso
* **Descripción:** Define la consistencia en el registro de los compromisos de permanencia y plazos de notificación:
  1. **Plazo de Contrato:** El campo `Plazo de Contrato (Años)` debe registrar un número entero mayor o igual a cero ($\text{Plazo} \ge 0$). No se admiten decimales ni valores negativos.
  2. **Días de Preaviso:** El campo `Límite de Días / Preaviso` debe ser un valor numérico entero no negativo ($\text{Preaviso} \ge 0$), representando los días mínimos exigidos contractualmente para notificar la rescisión o renovación antes del vencimiento.
* **Tipo:** Validación numérica e integridad de parámetros contractuales / Backend.

### `RN-SIT-052`: Validación contra Catálogos Homologados de Arrendadores y Clasificación de Terceros
* **Descripción:** Garantiza el gobierno de datos en las razones sociales y categorías jurídicas de los propietarios o arrendadores:
  1. **Razón Social / Arrendador:** El valor ingresado en la columna `Razón Social` debe coincidir de manera exacta con el catálogo corporativo de empresas de infraestructura y torreras homologadas (ej: ATC, Telxius, SBA Torres, Torres Unidas, etc.). Si el valor ingresado no figura en el maestro, se rechaza la fila con `MSG-SIT-ERR-046`.
  2. **Clasificación del Tercero:** El campo `Clasificación del Tercero` debe pertenecer de forma estricta a los tipos autorizados en el catálogo maestro oficial (`Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`). Si se especifica un valor ajeno al catálogo, se rechaza con `MSG-SIT-ERR-048`.
* **Tipo:** Validación de integridad semántica contra catálogo corporativo / Backend.

### `RN-SIT-053`: Coherencia entre Tipo de Adquisición y Condiciones de Disolución Contractual
* **Descripción:** Valida la congruencia jurídica entre la modalidad de tenencia física y el régimen de disolución:
  1. **Catálogo de Disolución:** El campo `Disolución Contractual` o `Tipo de Plazo` debe registrar un valor válido del catálogo oficial (`Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso con penalidad`, `Plazo no forzoso con penalidad`). De no coincidir, se rechaza con `MSG-SIT-ERR-047`.
  2. **Congruencia con Tipo de Adquisición:** Si el `Tipo de Adquisición` es `Propio`, no pueden aplicarse términos de disolución forzosa con penalidad por arrendamiento a terceros. Las modalidades de penalidad aplican exclusivamente a acuerdos con arrendadores externos u operadores.
* **Tipo:** Regla de consistencia contractual cruzada / Backend.

### `RN-SIT-054`: Restricción Inmobiliaria por Instalación en Vía Pública y Dominio Público
* **Descripción:** Regula los atributos inmobiliarios y de renta cuando el sitio celular se encuentra emplazado sobre bienes de dominio público:
  1. **Declaración en Vía Pública:** En la casuística de Términos Contractuales, el selector `Instalación en Vía Pública` acepta los valores `'Sí'` y `'No'`.
  2. **Condición de Dominio Público:** Si `Instalación en Vía Pública = 'Sí'`, el régimen inmobiliario del piso y la titularidad se regularizan bajo condiciones de ocupación de vía pública (sujeto a autorizaciones municipales directas y ordenanzas locales), no permitiéndose cánones de arrendamiento privado sobre el predio a personas naturales o jurídicas privadas.
* **Tipo:** Regla legal y regulatoria inmobiliaria / Backend.

### `RN-SIT-055`: Segregación de Perfiles y Roles RBAC para Gestión Contractual e Inmobiliaria
* **Descripción:** Gobierna el control de acceso en el selector del Paso 1 del importador masivo entre los perfiles autorizados:
  1. **Perfil Contratos:** Autorizado con acceso exclusivo a la casuística `"Términos contractuales, disolución e instalación en vía pública"`.
  2. **Perfil Operaciones:** Autorizado para las casuísticas de titulares y componentes físicos con y sin renta: `"Propietario de infraestructura con/sin renta"`, `"Propietario de piso con/sin renta"`, `"Propietario de piso subarrendamiento con/sin renta"`, `"Propietario de espacio adicional con/sin renta"` y `"Propietario de servidumbre de paso"`.
  3. **Combinación Múltiple de Roles:** Se permite la asignación simultánea de múltiples roles para un mismo usuario (ej: `Contratos` y `Operaciones`, o `Administrador` con control total), acumulando los privilegios en la sesión/JWT para habilitar las casuísticas correspondientes.
  4. **Denegación Silenciosa por Filtrado Reactivo en Selector:** Si el usuario no cuenta con el rol habilitante para una opción determinada, dicha opción **no aparece en la lista desplegable** del selector "¿Qué vas a actualizar?". A nivel de backend/API REST, todo intento no autorizado es rechazado con `HTTP 403 Forbidden` (`MSG-SIT-ERR-049`).
  5. **Inexistencia de Perfiles Bypass:** No existen perfiles no documentados como 'Superadministrador' o 'Soporte Técnico'; el acceso se rige estrictamente por la matriz oficial de `permisos_perfiles.md`.
* **Tipo:** Control de acceso RBAC y segregación de funciones / Seguridad.

### `RN-SIT-056`: Precondición de Estación Celular Activa para Actualización de Leyenda de Estación
* **Descripción:** Regula la precondición mandatoria de topología física para procesar registros bajo la casuística masiva "Leyenda de estación":
  1. El `Código Único` procesado debe contar con al menos una estación celular física (EBC o HBTS) activa registrada en el inventario.
  2. Sitios sin estaciones celulares vinculadas o que correspondan a predios vacíos no son procesables bajo esta casuística; la fila es rechazada en el Paso 2 con el mensaje `MSG-SIT-ERR-050` (*"No existen estaciones registradas para este código único en el inventario."*).
  3. Asimismo, si el código único no existe en el inventario activo o pertenece exclusivamente al flujo preliminar de Búsqueda y Saneamiento (BYS) sin código único formalizado, la fila es rechazada con `MSG-SIT-ERR-014`.
* **Tipo:** Integridad referencial y validación de precondición física / Backend.

### `RN-SIT-057`: Obligatoriedad de Puesta en Servicio (PES) y Exclusión de Trunco en Finalización de Implementación
* **Descripción:** Establece los requisitos mandatorios de coherencia para la transición al estado final de obra bajo la casuística "Leyenda de estación":
  1. Si el campo `Estado de Requerimiento de Alta` se establece en `'Finalizado Implementación'`:
     - Es **estrictamente obligatorio** ingresar una `Fecha Puesta en Servicio (PES)` válida en formato `DD/MM/YYYY` (`RN-SIT-049`). Si se omite o viene vacía, la fila se marca con `ERROR` emitiendo `MSG-SIT-ERR-051` (*"Fecha puesta en servicio no corresponde con el estado de requerimiento de alta: Para estado Finalizado Implementación la fecha es obligatoria."*).
     - Está **terminantemente prohibido** consignar una `Fecha Trunco` en el archivo; de venir informada, se rechaza la fila con `MSG-SIT-ERR-052`.
     - Si el sitio ya registraba previamente una `Fecha Trunco` en el inventario, el sistema bloquea el paso a 'Finalizado Implementación' emitiendo `MSG-SIT-ERR-054` (*"El código único tiene registrado una Fecha trunco, por favor verifique antes de finalizar la implementación."*), requiriendo desvincularla explícitamente con `'NULL'` de ser procedente.
  2. El registro de la fecha PES certifica que la obra civil e instalación de radio está concluida y radiando tráfico comercial.
* **Tipo:** Validación de coherencia de ciclo de vida e incompatibilidad de hitos terminales / Backend.

### `RN-SIT-058`: Exclusión Mutua de Hitos Terminales (PES vs. Trunco) y Restricciones de Trunco en Despliegue
* **Descripción:** Gobierna la incompatibilidad absoluta entre la puesta en servicio y la cancelación de proyectos bajo la casuística "Leyenda de estación":
  1. **Exclusión Mutua Estricta:** Un sitio no puede encontrarse simultáneamente puesto en servicio y truncado. Los campos `Fecha Puesta en Servicio (PES)` y `Fecha Trunco` son mutuamente excluyentes en el archivo y en la base de datos.
  2. **Transición a Estados Trunco (`Trunco Implementación` o `Trunco BYS`):**
     - Es **estrictamente obligatorio** registrar una `Fecha Trunco` válida en formato `DD/MM/YYYY`. De no consignarse, se rechaza con `MSG-SIT-ERR-056` (*"Fecha trunco requerida: Debe consignar una fecha válida de trunco para este estado."*).
     - Está **terminantemente prohibido** ingresar una `Fecha Puesta en Servicio (PES)` en la misma fila; de infringirse, se rechaza con `MSG-SIT-ERR-052` (*"Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco."*).
     - Si el sitio ya tenía registrada previamente una `Fecha Puesta en Servicio (PES)` en el sistema, se bloquea la transición a estado trunco emitiendo `MSG-SIT-ERR-053` (*"El código único tiene registrado una Fecha puesta en servicio, por favor verifique antes de truncar el sitio."*), salvo anulación previa explícita mediante el valor textual `'NULL'`.
* **Tipo:** Lógica de transición de estado e incompatibilidad de hitos / Backend.

### `RN-SIT-059`: Prioridad de Baja de Sitio (Global) sobre Estado Trunco de Despliegue
* **Descripción:** Establece la precedencia del cese de operaciones general frente al desistimiento de obras:
  1. Si un Código Único registra una `Fecha de Baja Global` de sitio activa en el inventario (estado inactivo/desmantelado según `RN-SIT-028` y `RN-SIT-037`), se bloquea de forma estricta la asignación de cualquier estado de trunco (`Trunco Implementación` o `Trunco BYS`).
  2. En caso de detectarse esta colisión, la fila se clasifica como `ERROR` en el Paso 2 emitiendo el mensaje `MSG-SIT-ERR-055` (*"El código único tiene registrado una fecha de Baja de Site (global), por favor verifique."*).
  3. Esta regla salvaguarda la trazabilidad de estaciones desmanteladas, evitando que un requerimiento de despliegue sobreescriba la condición de baja definitiva del predio.
* **Tipo:** Precedencia de estados y jerarquía de ciclo de vida / Backend.

### `RN-SIT-060`: Restricción de Hitos Terminales en Estados Iniciales o en Curso de Despliegue
* **Descripción:** Regula la prohibición de registrar fechas terminales en fases intermedias de obra bajo la casuística "Leyenda de estación":
  1. Cuando el campo `Estado de Requerimiento de Alta` registre valores correspondientes a fases preliminares o en ejecución (tales como `Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`, `Inicio de implementación`, etc.):
     - **No se permite** consignar una `Fecha Puesta en Servicio (PES)` activa.
     - **No se permite** consignar una `Fecha Trunco` activa.
  2. Si el archivo incluye alguna de estas fechas para un estado en curso, la fila se rechaza con el mensaje `MSG-SIT-ERR-060` (*"Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso."*).
* **Tipo:** Integridad de secuencia operativa y coherencia de estados / Backend.

### `RN-SIT-061`: Validación y Obligatoriedad Condicional de Inspección Técnica en Leyenda de Estación
* **Descripción:** Define la obligatoriedad y los criterios de validez técnica para avalar las modificaciones de ciclo de vida bajo la casuística "Leyenda de estación":
  1. **Obligatoriedad Condicional:** Siempre que se actualice el `Estado de Requerimiento de Alta`, la `Fecha Puesta en Servicio (PES)` o la `Fecha Trunco`, los campos `Tipo de Inspección` y `Fecha de Inspección` adquieren carácter **estrictamente obligatorio** en la plantilla para avalar la veracidad técnica de la modificación.
  2. **Validación de Tipo de Inspección:** El valor ingresado en `Tipo de Inspección` debe pertenecer al catálogo oficial homologado (`Gabinete`, `Campo`, etc.). De no coincidir o venir vacío, se rechaza con `MSG-SIT-ERR-059` (*"Tipo de inspección requerido: Debe seleccionar un tipo de inspección homologado."*) o `MSG-SIT-ERR-015`.
  3. **Validación de Fecha de Inspección:** La `Fecha de Inspección` debe cumplir el formato `DD/MM/YYYY`, no puede ser anterior al año 1990 (`01/01/1990`) ni posterior a la fecha actual de operación del sistema (`current_date`). De no cumplirlo, la fila se rechaza con `MSG-SIT-ERR-058` (*"Fecha de inspección inválida: La fecha no puede ser futura ni anterior al año 1990."*) o `MSG-SIT-ERR-040`.
* **Tipo:** Validación condicional, conformidad de catálogo y consistencia temporal / Backend.

### `RN-SIT-062`: Trazabilidad y Auditoría de Hitos de Despliegue y Puesta en Servicio
* **Descripción:** Garantiza el registro inmutable de las operaciones masivas sobre el ciclo de vida de despliegue:
  1. Toda actualización exitosa de la fecha PES, fecha trunco o estado de requerimiento de alta genera un registro atómico en la bitácora de auditoría histórica del sitio y en la tabla de inspecciones técnicas (`RN-SIT-047`).
  2. La entrada registra: `codigo_unico`, `usuario` autenticado, `timestamp`, `fuente = 'IMPORTACIÓN MASIVA - LEYENDA ESTACIÓN'`, los valores anteriores y nuevos del estado de requerimiento, PES y trunco, así como los datos de la inspección técnica de respaldo.
  3. Si la persistencia del log de auditoría o de la inspección falla, la transacción ejecuta un rollback total (`MSG-SIT-ERR-013`), asegurando no repudio y consistencia integral.
* **Tipo:** Auditoría y trazabilidad regulatoria / Seguridad y no repudio.

### `RN-SIT-063`: Auto-exclusión en Selección de Códigos Similares
* **Descripción:** En el formulario de edición de código único, dentro del selector predictivo múltiple de "Códigos Únicos Similares", el sistema no debe permitir bajo ninguna circunstancia seleccionar ni asociar el mismo código único que se encuentra actualmente en edición (autorreferencia prohibida). El código en edición queda automáticamente excluido del listado de sugerencias de autocompletado y, si se intenta forzar su vinculación, el sistema bloquea el guardado emitiendo el mensaje `MSG-SIT-ERR-062` (*"No es posible vincular el mismo código que se encuentra en edición."*).
* **Tipo:** Validación de formulario y backend / Integridad referencial anti-autorreferencia.

### `RN-SIT-064`: Exclusión Mutua de Agrupaciones de Códigos Similares Preexistentes
* **Descripción:** Todo código único del inventario puede pertenecer como máximo a un único grupo o familia de códigos similares (relación disjunta y mutuamente excluyente). El selector predictivo de códigos similares debe filtrar y excluir de la lista de sugerencias aquellos códigos únicos que ya se encuentren asociados a otro grupo preexistente. Si por concurrencia o manipulación se intenta vincular un código ya agrupado, el backend rechaza la persistencia y emite el mensaje `MSG-SIT-ERR-061` (*"El código único {codigo_seleccionado} ya pertenece a otro grupo de códigos similares y no puede ser seleccionado."*).
* **Tipo:** Validación backend e integridad referencial / Exclusión mutua de clusters.

### `RN-SIT-065`: Unicidad del Nodo Rector en Agrupación de Códigos Similares
* **Descripción:** Dentro de un grupo de códigos similares, solo puede existir un único código principal activo a la vez (`parent = true` / nodo rector). Al activar el switch "Principal" en el código en edición, este asume de manera exclusiva la jerarquía rectora sobre todo el grupo. No se permite la coexistencia de múltiples códigos principales dentro de la misma agrupación. Si el grupo ya contaba previamente con un código principal y se designa uno nuevo, la jerarquía rectora se transfiere de forma atómica al nuevo código seleccionado.
* **Tipo:** Regla de jerarquía estructural y unicidad / Backend.

### `RN-SIT-066`: Cascada Automática de Inactividad e Inoperatividad por Designación de Código Principal
* **Descripción:** Al guardar una configuración de códigos similares donde el código en edición queda designado como "Principal" (`switch Principal = ON`), el sistema ejecuta de manera inmediata, síncrona y automática una actualización en cascada sobre todos los demás códigos únicos similares pertenecientes al grupo:
  1. Actualiza su `Estado Global` a `Inactivo`.
  2. Actualiza su `Operatividad Global` a `Inoperativo`.
  Justificación operativa: Se asume que únicamente el código principal es el que mantiene tráfico activo, equipos radiantes y operaciones comerciales en el sitio físico, quedando los homónimos o secundarios desprovistos de tráfico operativo para evitar duplicidades de inventario. Previo a persistir, el sistema solicita confirmación mediante el diálogo modal `MSG-SIT-CNF-003`.
* **Tipo:** Transición de estado en cascada automática / Backend y Transaccional.

### `RN-SIT-067`: Modificación Individual y Reactivación por Excepción de Códigos Secundarios
* **Descripción:** La asignación de inactividad e inoperatividad automática a los códigos secundarios (`RN-SIT-066`) no bloquea de forma permanente su edición posterior. Si por contingencia técnica, adenda contractual, migración gradual o necesidad operativa un gestor autorizado requiere reactivar o hacer operativo alguno de los códigos secundarios del grupo, podrá acceder a la edición individual de dicho código secundario y modificar libremente sus campos `Estado Global` y/u `Operatividad Global`. Esta modificación individual no desvincula al código del grupo de similares ni revoca la condición de principal del nodo rector.
* **Tipo:** Flexibilidad operativa y gestión de excepciones / Formulario y Backend.

### `RN-SIT-068`: Consistencia Transaccional y Sincronización Bidireccional del Grupo de Similares
* **Descripción:** La relación de similitud entre códigos únicos es recíproca, reflexiva y bidireccional a nivel de persistencia. Al vincular el Código A con los Códigos B y C designando a A como Principal:
  1. La relación persiste de forma atómica para todos los integrantes del grupo en la misma transacción.
  2. Al consultar o editar cualquiera de los códigos secundarios (ej: B o C), la interfaz visualiza automáticamente que forman parte del grupo: el switch "Principal" se muestra apagado (OFF) y en lugar del selector abierto se despliega el contenedor informativo "CODIGOS UNICOS SIMILARES" con el badge azul destacando que A es su código principal.
* **Tipo:** Integridad relacional bidireccional y consistencia transaccional / Backend.

### `RN-SIT-069`: Diferenciación Visual de Jerarquía mediante Badges en Grilla y Detalle
* **Descripción:** En cualquier interfaz donde se visualicen los códigos de una agrupación de similares (específicamente en la columna "Código Únicos" de la grilla principal `/uniquecodes`, en los modales de edición y en la ficha de detalle de sitio):
  1. **Código Principal:** Se resalta visualmente mediante un Badge con relleno de color azul sólido (`badge-primary`).
  2. **Códigos Secundarios (No Principales):** Se visualizan mediante Badges con estilo outline/neutro, fondo transparente y borde definido (`badge-outline`).
* **Tipo:** Especificación de interfaz visual y jerarquía gráfica / Frontend.

### `RN-SIT-070`: Control de Acceso y Permiso para Gestión de Códigos Únicos Similares
* **Descripción:** La visualización e interacción con el switch "Codigo único similar", el switch "Principal" y el selector múltiple de códigos similares en el formulario de edición de código único están restringidas exclusivamente a usuarios con rol `Gestor de Despliegue Móvil` o `Gestor de Homologación de Accesos` que posean en su token JWT el permiso explícito `Editar codigos unicos similares`. De no contar con este permiso:
  - Si el sitio no tiene similares: los controles de similares no se renderizan o permanecen ocultos.
  - Si el sitio ya pertenece a un grupo de similares: los controles se muestran estrictamente en modo solo lectura (`read-only`), emitiendo `MSG-SIT-ERR-009` en caso de intento de modificación no autorizada.
* **Tipo:** Seguridad y Autorización RBAC / Condición de visibilidad y edición.

### `RN-SIT-071`: Obligatoriedad de Selección al Habilitar Códigos Similares
* **Descripción:** Si el usuario activa el toggle switch "Codigo único similar" (`ON`), se vuelve mandatorio asociar al menos un (1) código único similar en el selector múltiple. Si el usuario intenta guardar el formulario manteniendo el switch activo pero con el selector de similares vacío (sin ningún chip/tag seleccionado), el sistema bloquea la persistencia y emite el mensaje de validación `MSG-SIT-ERR-063` (*"Debe seleccionar al menos un código similar si la opción 'Código único similar' está habilitada."*).
* **Tipo:** Validación obligatoria de formulario / Frontend y Backend.

### `RN-SIT-072`: Visibilidad y Condicionalidad del Selector de Código Único Anterior en Reubicación
* **Descripción:** En el formulario modal de edición de código único (pestaña Resumen, sección ESTACIÓN GENERAL), el control selector `Código unico (Anterior)` es de visibilidad condicional estricta:
  1. **Estado OFF:** Por defecto, el switch `Reubicación` se encuentra apagado (`OFF`); en este estado, el selector `Código unico (Anterior)` permanece oculto y no computable para validaciones.
  2. **Estado ON:** Al activar el switch `Reubicación` (`ON`), el sistema despliega de forma dinámica e inmediata el campo selector `Código unico (Anterior)`, el cual adquiere condición de **estrictamente obligatorio**.
  3. **Desactivación reactiva:** Si el usuario desactiva nuevamente el switch `Reubicación` (`OFF`), el selector se oculta inmediatamente y cualquier valor previamente seleccionado se limpia y anula en memoria.
  4. Si se intenta guardar el formulario con el switch activo y el selector de código anterior vacío, el guardado se bloquea emitiendo `MSG-SIT-ERR-064`.
* **Tipo:** Comportamiento reactivo de formulario y validación condicional / Frontend y Backend.

### `RN-SIT-073`: Búsqueda Sensitiva y Restricción Anti-Autorreferencia en Reubicación
* **Descripción:** El selector `Código unico (Anterior)` implementa búsqueda predictiva (autocomplete / combobox) sobre el inventario de códigos únicos activos y disponibles:
  1. **Búsqueda predictiva:** A partir del tipeo de caracteres, el sistema consulta dinámicamente y despliega las coincidencias sugeridas en tiempo real.
  2. **Anti-autorreferencia obligatoria:** El sistema no debe permitir bajo ninguna circunstancia seleccionar como código anterior al mismo código único que se encuentra actualmente en edición (autorreferencia circular prohibida). El código en edición queda automáticamente filtrado y excluido de las sugerencias del buscador.
  3. Si por manipulación o fallo de cliente se intenta enviar el mismo código en edición como código anterior, el backend rechaza la persistencia y emite `MSG-SIT-ERR-065`.
* **Tipo:** Validación de integridad referencial anti-autorreferencia / Backend.

### `RN-SIT-074`: Exclusión de Códigos Previamente Reubicados como Sitios Anteriores (Anti-Colisión)
* **Descripción:** Un código único no puede ser asociado como "Código Anterior" si ya fue registrado previamente como sitio anterior en otra reubicación dentro del inventario del sistema:
  1. La relación de sustitución por reubicación es estrictamente unívoca en el origen: un sitio físico sustituido no puede ser reubicado hacia múltiples sitios receptores distintos.
  2. El componente selector predictivo debe filtrar y excluir del catálogo sugerido a aquellos códigos únicos que ya cuenten con una asociación como sitio anterior activo.
  3. Si por concurrencia o manipulación se intenta vincular un código ya reubicado, el backend aborta la transacción emitiendo `MSG-SIT-ERR-066`.
* **Tipo:** Integridad relacional y validación anti-colisión / Backend.

### `RN-SIT-075`: Cascada Transaccional de Inactivación e Inoperatividad Automática del Sitio Anterior
* **Descripción:** Al ejecutarse el guardado exitoso de la reubicación desde el código único receptor, el sistema aplica de manera atómica, síncrona y transaccional los siguientes cambios sobre el sitio anterior seleccionado:
  1. **En el Código Receptor (Sitio Vigente en Edición):** Se consolida como el código activo que absorbe la reubicación, manteniendo su `Estado Global = 'ACTIVO'` y su `Operatividad Global = 'OPERATIVO'`, persistiendo la referencia externa de su código anterior (`codigo_unico_anterior = {codigo_seleccionado}`).
  2. **En el Código Anterior (Sitio Sustituido):**
     - Su `Estado Global` pasa automáticamente a `'INACTIVO'` (indicador semafórico visual cambia a color rojo).
     - Su `Operatividad Global` pasa automáticamente a `'INOPERATIVO'` (switch apagado).
     - Se vincula el destino mediante el registro `codigo_unico_reubicado = {codigo_receptor}`.
  3. **Atomicidad y Rollback:** Ambas actualizaciones deben ejecutarse dentro de la misma transacción en base de datos. Si la actualización del código anterior falla, se aplica rollback total a toda la operación y se emite el mensaje `MSG-SIT-ERR-067`.
  4. **Confirmación Previa:** Previo a disparar la persistencia, el sistema presenta un modal de advertencia (`MSG-SIT-CNF-004`) notificando al usuario sobre el impacto en cascada hacia el sitio anterior.
* **Tipo:** Transición de estado en cascada automática y atomicidad transaccional / Backend.

### `RN-SIT-076`: Trazabilidad Cruzada y Microtexto Informativo en Sitio Anterior
* **Descripción:** Garantiza la trazabilidad cruzada visible entre ambos sitios tras formalizarse la reubicación:
  1. En el formulario modal de edición y en la ficha de detalle del código anterior sustituido, se expone en la sección ESTACIÓN GENERAL un microtexto informativo fijo situado directamente sobre el switch `Reubicación`: `"Codigo único reubicado en: {CODIGO_RECEPTOR}"` (`MSG-SIT-INF-007`).
  2. En dicho código anterior, el switch `Reubicación` permanece en estado apagado (`OFF`) y deshabilitado para evitar que un sitio ya reubicado pueda ser re-asociado o manipulado sin una liberación técnica previa.
  3. En la grilla principal de inventario (`/uniquecodes`), el código anterior refleja de inmediato `Estado Global: Inactivo` y `Operatividad Global: Inoperativo`.
* **Tipo:** Trazabilidad e integridad de interfaz visual / Frontend y Backend.

### `RN-SIT-077`: Control de Acceso y Permisos RBAC para Reubicación de Código Único
* **Descripción:** La visualización, habilitación y procesamiento de la reubicación y asociación de código anterior en el formulario de edición de código único están restringidas por RBAC:
  1. El usuario debe poseer el rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador`.
  2. El token JWT del usuario debe incluir obligatoriamente los dos permisos operativos específicos:
     - `Editar Codigo Unico`
     - `Editar Codigo Unico Anterior`
  3. Si el usuario cuenta con `Editar Codigo Unico` pero carece de `Editar Codigo Unico Anterior`, el switch `Reubicación` se muestra deshabilitado o el campo selector de código anterior permanece bloqueado en modo solo lectura.
  4. Si el usuario intenta forzar la invocación del endpoint backend sin los scopes correspondientes, la solicitud es rechazada con código HTTP 403 y el mensaje `MSG-SIT-ERR-009`.
* **Tipo:** Seguridad, Gobernanza y Autorización RBAC / Bloqueante.

### `RN-SIT-078`: Permisos de Acceso y Autorización para Exportación de Códigos Únicos
* **Descripción:** La exportación del inventario de Códigos Únicos en formatos Excel (.xlsx) y CSV comprimido (.zip) está restringida por RBAC a usuarios con un rol operativo/gestor activo (ej: `DESPLIEGUE_MOVIL_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `GESTOR_OPERACIONES_SITES`) que cuenten con el permiso explícito `Visualizar Codigo Unico` o `Exportar Codigo Unico`. Asimismo, aplica la regla `RN-SIT-005` de segregación por empresa: los gestores corporativos de Integratel/Telefónica pueden exportar la totalidad del inventario, mientras que contratistas o empresas colaboradoras externas únicamente recibirán en el reporte aquellos sitios cuya empresa figure en la titularidad de infraestructura.
* **Tipo:** Seguridad, Gobernanza y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-079`: Consistencia e Integridad Relacional 1 a 1 entre Resumen y Propietarios
* **Descripción:** Tanto en el archivo Excel (.xlsx) como en el paquete comprimido (.zip) con archivos CSV, la estructura del reporte debe mantener estricta consistencia relacional uno a uno (1:1) fila por fila entre el bloque "Resumen" (45 atributos técnicos, geográficos y operativos) y el bloque "Propietarios" (48 atributos contractuales, legales y de suministros). Cada registro de ambos bloques debe estar unívocamente correlacionado mediante el campo clave común `Codigo Unico`. El orden de las filas debe ser idéntico y determinístico en ambas hojas/archivos para permitir cruces directos en herramientas de análisis offline.
* **Tipo:** Integridad de Datos y Contrato de Exportación / Backend.

### `RN-SIT-080`: Respeto Estricto de Criterios y Filtros Dinámicos en la Exportación
* **Descripción:** La generación del reporte debe delimitar su conjunto de datos en función del estado de consulta activo en la grilla del usuario al momento del clic de exportación:
  1. **Sin filtros activos:** Si el usuario no ha aplicado filtros, el sistema exporta el universo completo de sitios autorizados según su perfil (aprox. 17,920 registros en inventario).
  2. **Con filtros activos:** Si el usuario aplicó filtros dinámicos (ej: Tipo de estación, rango de fechas de tráfico, bandera de renta, estado o condición de operatividad), el reporte exporta única y exclusivamente el subconjunto de registros coincidentes.
  3. **Resultado vacío:** Si los filtros aplicados no arrojan registros, el sistema no genera archivos vacíos; emite la notificación informativa `MSG-SIT-INF-001` indicando que no existen registros para exportar.
* **Tipo:** Comportamiento Funcional y Filtrado de Datos / Frontend y Backend.

### `RN-SIT-081`: Empaquetamiento Comprimido (ZIP) y Dualidad de Archivos CSV
* **Descripción:** La acción "Descargar CSV" accesible desde el menú de opciones adicionales (`•••`) debe empaquetar de forma obligatoria y automatizada exactamente dos archivos CSV independientes dentro de un único contenedor comprimido estándar ZIP (`.zip`):
  1. `reporte-codigos-unicos-resumen.csv` (con las 45 columnas del bloque Resumen).
  2. `reporte-codigos-unicos-propietarios.csv` (con las 48 columnas del bloque Propietarios).
  Esta regla evita la apertura de múltiples ventanas emergentes y descargas paralelas no sincronizadas en el navegador del cliente, garantizando la compresión eficiente del payload de datos.
* **Tipo:** Especificación de Formato de Salida y Empaquetamiento / Backend.

### `RN-SIT-082`: Generación Streaming Asíncrona y Rendimiento ante Volúmenes Masivos
* **Descripción:** Debido a la alta volumetría del inventario de sitios (>17,000 registros con 93 atributos consolidados), el backend debe implementar lectura por cursores/streaming o procesamiento paginado optimizado con compresión en memoria/disco temporal, evitando cargar la totalidad del dataset en heap memory para no provocar caídas por `OutOfMemoryError` ni bloqueos de concurrencia. El frontend debe mostrar una notificación inmediata de inicio de generación (`MSG-SIT-INF-002`) sin congelar la interfaz del usuario.
* **Tipo:** Rendimiento, Escalabilidad y Resiliencia / Arquitectura Backend.

### `RN-SIT-083`: Confirmación Obligatoria y Desvinculación Explícita de Códigos Similares
* **Descripción:** Controla el proceso de desvinculación de un código único respecto a un grupo o cluster de similares preexistente:
  1. **Comportamiento As-Is:** Al desactivar el switch "Codigo único similar" (`OFF`), el sistema no emitía advertencia previa y al persistir solo mostraba la notificación toast genérica `"El código unico se ha actualizado correctamente."` (`MSG-SIT-SUC-001`).
  2. **Comportamiento To-Be (Confirmación Obligatoria):** Si el código único en edición ya pertenecía previamente a un grupo de similares y el usuario desactiva el switch interactivo "Codigo único similar" (`OFF`), la interfaz frontend debe interceptar la acción y desplegar un diálogo modal de alerta y confirmación (`MSG-SIT-CNF-005`): *"¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."*
  3. **Cancelación:** Si el usuario presiona "Cancelar", el switch retorna automáticamente a su estado activo (`ON`) y la agrupación se preserva intacta.
  4. **Confirmación y Persistencia:** Si el usuario presiona "Confirmar", el switch queda en estado `OFF`, se ocultan los selectores dependientes y, al hacer clic en "GUARDAR", el backend ejecuta la desvinculación atómica del código respecto a la agrupación. Si el código desvinculado actuaba como nodo rector ("Principal"), el sistema remueve la jefatura del grupo requiriendo una posterior reasignación rectora si aún subsisten dos o más miembros.
* **Tipo:** Intervención preventiva de interfaz (Poka-Yoke), integridad relacional y confirmación modal / Frontend y Backend.

### `RN-SIT-084`: Control de Acceso y Permisos RBAC para el Módulo Cell Inventory
* **Descripción:** El acceso a la vista general de inventario de celdas (`Cell Inventory`) está restringido exclusivamente a usuarios con perfiles operativos, de planificación de radiofrecuencia o gestores de red que cuenten con el permiso explícito `Visualizar Celdas` (o scope equivalente en el token JWT/claims de sesión). Si el usuario no cuenta con dicho permiso, el ítem "Cell Inventory" en el menú de navegación lateral (sidebar) no se renderiza. Ante intentos de invocación directa a la ruta o a las APIs REST asociadas, el backend deniega la solicitud con código `HTTP 403 Forbidden` y el mensaje `MSG-SIT-ERR-069`. Aplica adicionalmente la regla `RN-SIT-005` de segregación por empresa para la visualización de celdas de infraestructura propia o compartida.
* **Tipo:** Seguridad y Autorización RBAC / Bloqueante y Filtrado Reactivo.

### `RN-SIT-085`: Filtrado Bajo Demanda y Disparo Explícito de Consulta de Celdas
* **Descripción:** La ejecución de búsquedas sobre el inventario de celdas opera estrictamente bajo demanda manual:
  1. La modificación o ingreso de datos en los campos de texto (`Celda`, `Código Único`, `Nombre Estación`, `Nombre Nodo`) o la selección en listas desplegables (`Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario`, `Subtipo`, `Ordenar por`) **no** dispara consultas asíncronas automáticas ni recargas en tiempo real de la tabla de datos.
  2. La consulta hacia el backend únicamente se ejecuta cuando el usuario presiona explícitamente el botón **"FILTRAR"** o cuando presiona la tecla `Enter` desde los campos de búsqueda directa.
  3. Si la búsqueda con los criterios ingresados no arroja resultados coincidentes, la grilla se vacía y se presenta el mensaje informativo `MSG-SIT-INF-009`.
* **Tipo:** Comportamiento Funcional y Optimización de Rendimiento / Frontend y Backend.

### `RN-SIT-086`: Dinamismo y Persistencia de Filtros Avanzados (+ MÁS)
* **Descripción:** Controla el despliegue dinámico y la persistencia del panel de búsqueda multicriterio:
  1. Por defecto, en la carga inicial de la pantalla solo se presentan visibles los filtros fijos: `Celda` y `Código Único` (este último provisto con icono interactivo 'X' para borrado rápido).
  2. Al presionar el botón **"+ MÁS"**, se despliega un menú desplegable con casillas de verificación (checkboxes) que permite al usuario incorporar dinámicamente uno o varios filtros adicionales: `Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)` y `Ordenar por`.
  3. Los controles activados se incorporan al panel de cabecera y permanecen visibles y activos durante toda la sesión de navegación del usuario, conservando los valores digitados o seleccionados hasta que el usuario desmarque manualmente la casilla en el menú "+ MÁS" o presione el botón "LIMPIAR".
* **Tipo:** Comportamiento de Interfaz de Usuario y Persistencia de Estado / Frontend.

### `RN-SIT-087`: Paginación Estándar y Conteo General en Grilla de Celdas
* **Descripción:** La grilla de datos de Cell Inventory implementa paginación fija en bloques de **20 registros por página**:
  1. En la carga inicial y tras cada ejecución del botón "FILTRAR", la tabla se posiciona en la página 1 y expone un contador numérico con el total general de registros coincidentes en el inventario.
  2. La navegación se realiza a través de un paginador numérico que incluye controles de desplazamiento anterior (`<`), página siguiente (`>`) y saltos por bloque numérico de páginas.
  3. El desplazamiento horizontal (scroll horizontal) permite visualizar las 42 columnas técnicas y de configuración de radiofrecuencia sin distorsionar el diseño de la grilla.
* **Tipo:** Estándar de Presentación y Paginación / Frontend y Backend.

### `RN-SIT-088`: Exportación Dual en Formato CSV (Reporte de Celdas y Reporte GEO)
* **Descripción:** La exportación del inventario de celdas se ejecuta de manera independiente a través de dos botones de acción masiva en cabecera:
  1. **Botón "REPORTE DE CELDAS":** Genera un archivo en formato CSV especializado y optimizado.
  2. **Botón "REPORTE GEO":** Genera un archivo en formato CSV especializado y optimizado.
  3. **Delimitación por Filtros Activos:**
     - Si no hay filtros aplicados, la exportación descarga el universo completo de celdas autorizadas en el inventario.
     - Si existen filtros activos en pantalla, la descarga se circunscribe únicamente al subconjunto de celdas coincidentes con los filtros aplicados.
     - Si no existen registros para los filtros ingresados, no se genera un archivo vacío y se emite la notificación `MSG-SIT-INF-009`.
  4. **Notificación:** Al iniciar el procesamiento de la descarga, el sistema emite el mensaje informativo `MSG-SIT-INF-010` o `MSG-SIT-INF-011` según corresponda. Si ocurre una falla en el streaming, emite `MSG-SIT-ERR-071` o `MSG-SIT-ERR-072`.
* **Tipo:** Comportamiento Funcional y Contrato de Exportación / Backend.

### `RN-SIT-089`: Navegación Contextual hacia Formulario de Edición de Celda
* **Descripción:** Cada fila de la grilla dispone de una columna `Acción` con menú desplegable (`⋮`):
  1. Al seleccionar la opción **"Editar celda"** (ícono de lápiz), el sistema debe capturar de forma unívoca el identificador `Cód. Celda` del registro seleccionado y abrir la ventana modal o formulario de edición técnica de parámetros de la celda.
  2. Esta acción requiere que el usuario cuente con el permiso explícito `"Editar celdas"` (o rol `"Editor Celdas"`). **Control Poka-Yoke de UI:** Si no posee dicho permiso, la opción **no se renderiza en el menú contextual de la grilla**, evitando aperturas innecesarias y eliminando el mensaje de error genérico del sistema legacy (*"Algo salió mal, por favor intente nuevamente."*). A nivel de backend, todo intento de mutación no autorizada se deniega formalmente con `HTTP 403 Forbidden`.
* **Tipo:** Navegación Contextual y Trazabilidad Operativa / Frontend.

### `RN-SIT-090`: Trazabilidad y Consulta de Historial de Auditoría (Ver Log) de Celda
* **Descripción:** Al seleccionar la opción **"Ver Log"** (ícono de reloj) en el menú contextual de una fila:
  1. El sistema recupera y despliega cronológicamente (desde el evento más reciente al más antiguo) la bitácora de auditoría técnica asociada al `Cód. Celda`.
  2. La bitácora debe reflejar: fecha y hora de la modificación, identificador y nombre del usuario responsable, atributo o parámetro técnico modificado, valor anterior y nuevo valor asignado.
  3. Si la celda no registra modificaciones posteriores a su creación inicial, se presenta el mensaje informativo `MSG-SIT-INF-012`.
* **Tipo:** Auditoría y Trazabilidad de Cambios / Backend.

### `RN-SIT-091`: Restablecimiento Completo de Criterios de Búsqueda (Limpiar Filtros)
* **Descripción:** Al presionar el botón **"LIMPIAR"**:
  1. Se restablecen a blanco (vacíos) todos los campos de texto de filtrado (`Celda`, `Código Único`, `Nombre Estación`, `Nombre Nodo`).
  2. Se reinician los selectores desplegables a su valor predeterminado ("Todos" o vacío).
  3. Se recarga la consulta base de la grilla de celdas desde la página 1 con la totalidad de registros autorizados del inventario.
  4. Los filtros avanzados que hayan sido incorporados a través del menú "+ MÁS" permanecen visibles en la cabecera pero en estado limpio/blanqueado.
* **Tipo:** Comportamiento Funcional de Interfaz / Frontend.





## Reglas de Importación y Actualización Masiva de Celdas

### `RN-SIT-092`: Validación Estructural y Límite de Archivo CSV
* **Descripción:** En la Fase 1 del Motor Transaccional, el archivo a importar debe cumplir las siguientes precondiciones:
  1. Formato mandatorio CSV separado por comas.
  2. Presencia obligatoria de fila de encabezados para el mapeo.
  3. Tamaño del archivo no mayor a 10 MB.
  Si el archivo supera este peso, está corrupto o carece de cabeceras, el motor rechaza el archivo y despliega `MSG-SIT-ERR-073` o `MSG-SIT-ERR-074`.
* **Tipo:** Validación estructural de entrada / Frontend y Backend.

### `RN-SIT-093`: Enrutamiento Operativo y Permisos de Ejecución (RBAC)
* **Descripción:** El selector "Tipo de importación" ofrece 18 esquemas operativos que se habilitan reactivamente según el permiso RBAC del usuario en sesión:
  - `Crear Celda`: Habilita la operación "Crear celdas".
  - `Crear Frecuencia`: Habilita la operación "Crear frecuencias".
  - `Eliminar Celda`: Habilita la operación "Eliminar celdas".
  - `Editar Celda`: Habilita las 15 operaciones de "Editar celdas" (sectores, bandas, eNodeB, etc.).
  Si el usuario no cuenta con el permiso respectivo, la opción no se lista.
* **Tipo:** Control de Acceso RBAC / Condición de visibilidad.

### `RN-SIT-094`: Identificadores Principales Obligatorios
* **Descripción:** Todo registro procesado en el motor de importación exige un identificador base preexistente en la BD para ejecutar su validación y persistencia:
  1. **Operaciones de Alta (Crear):** Exige obligatoriamente el `Código Único` (que debe existir en el inventario de sitios).
  2. **Operaciones de Edición/Baja:** Exige obligatoriamente el `Código de Celda` (que debe existir en el inventario de celdas).
  De no encontrarse en BD, se marca con error de inexistencia `MSG-SIT-ERR-077`.
* **Tipo:** Integridad referencial backend / Validación bloqueante.

### `RN-SIT-095`: Orquestación de Validación y Procesamiento Parcial (Core Engine)
* **Descripción:** El motor procesa el lote aplicando un principio de **No Bloqueo** y tolerancia a fallos:
  1. En el Paso 2 (Mapeo y Validación), se evalúa cada fila contra las reglas de negocio sin persistir en BD, marcándolas con badge "OK" o "ERROR".
  2. En el Paso 3, el usuario puede avanzar y confirmar la ejecución incluso si existen errores.
  3. El motor ejecuta la persistencia atómica únicamente de los registros en estado "OK", omitiendo de manera segura las filas erróneas para su posterior corrección (exportables vía Excel).
* **Tipo:** Política de procesamiento transaccional en lote / Resiliencia.

### `RN-SIT-096`: Restricciones de Longitud y Rangos Numéricos Estandarizados
* **Descripción:** Los datos ingresados están sujetos a validación tipológica estricta:
  - **Rangos Numéricos:** Tilt mecánico y eléctrico `[-999.99, 999.99]`; Altura de antena `[-999.99, 999.99]`; Azimuth `[0, 4294967295]`; Longitud de jumper `[0, 65535]`; Pérdida de conector y Potencia `[-999.99, 999.99]`; LAC/TAC `[-32768, 32767]`. Si se excede, devuelve `MSG-SIT-ERR-075`.
  - **Límites de Longitud:** Código de cruce `< 32`; Nombre de nodo `< 128`; ARFCN `<= 200`. Si se excede, devuelve `MSG-SIT-ERR-076`.
* **Tipo:** Validación matemática y de longitud / Backend.

### `RN-SIT-097`: Validaciones Condicionales por Tecnología
* **Descripción:** La completitud de datos está condicionada a la tecnología declarada (validada contra el catálogo maestro):
  - **LTE:** Obliga el ingreso de Sector Lógico, EUTRAN, eNodeB y rango de banda LTE.
  - **UMTS:** Obliga el ingreso de Portadora válida (en catálogo) y CI/SAC.
  - **GSM:** Obliga el ingreso de CI/SAC.
  Las discrepancias contra el catálogo maestro se observan según `RN-SIT-033`.
* **Tipo:** Lógica condicional de negocio / Validación de integridad de red.

### `RN-SIT-098`: Cálculos Derivados Automáticos Post-Validación
* **Descripción:** Tras la validación exitosa de los parámetros de entrada y previamente a la persistencia, el backend deduce automáticamente atributos derivados:
  1. **PIRE (Potencia Efectiva Irradiada):** Calculada como `Potencia + Ganancia - Pérdida`.
  2. **Amplitud Beam y Ganancia Antena:** Extraídos de forma automática del modelo de antena.
  3. **Aproximación de Frecuencia:** Si la frecuencia reportada no coincide con exactitud, se aplica un algoritmo heurístico al valor paramétrico más cercano del catálogo del modelo de antena.
* **Tipo:** Autocálculo de negocio y enriquecimiento de datos.

### `RN-SIT-099`: Atribución de Origen Carga Masiva
* **Descripción:** Todo registro (celda) creado exitosamente a través del flujo de Alta Masiva en el Motor Transaccional debe persistirse automáticamente con el atributo de auditoría `origen = "carga masiva"`.
* **Tipo:** Regla de Auditoría / Backend.

### `RN-SIT-100`: Cálculos Automáticos de Ingeniería RF (Amplitud Beam y Ganancia)
* **Descripción:** La relación entre la frecuencia de servicio y el modelo de antena define el ancho de haz y la ganancia válidos. Si la frecuencia del registro cae dentro de uno de los rangos de frecuencia del modelo de antena, el backend deduce automáticamente los valores correspondientes de *Amplitud Beam* y *Ganancia de la antena*. Adicionalmente, se calcula automáticamente la Potencia Efectiva Irradiada (PIRE) como: `Potencia aplicada + Ganancia de antena - Pérdida de conector`.
* **Tipo:** Regla de Negocio Core / Autocálculo en Backend.

### `RN-SIT-101`: Aproximación por Límites de Frecuencia
* **Descripción:** Si el catálogo de rangos del modelo de antena no tiene coincidencia exacta con la frecuencia enviada para el cálculo de Amplitud Beam y Ganancia (RN-SIT-100), el backend admite y aplica una aproximación por cercanía al valor paramétrico más cercano dentro de los límites válidos. Si aún así no logra asociar una coincidencia razonable, devuelve un valor nulo equivalente y exige revisión del catálogo o dato de entrada.
* **Tipo:** Algoritmo Heurístico de Negocio / Backend.

### `RN-SIT-102`: Casuísticas de Rechazo por Fila en Alta Masiva
* **Descripción:** Una fila de alta de celda será rechazada (marcada con ERROR y omitida de persistencia) en las siguientes casuísticas concurrentes:
  1. Ausencia o no existencia del `Código Único` en la base de datos de sitios.
  2. Incumplimiento de dependencias tecnológicas (Ej: LTE sin EUTRAN o sin Sector Lógico; UMTS sin Número de Portadora).
  3. Inconsistencia o ausencia en cualquiera de los catálogos vinculados (Banda Frecuencia, Número Portadora, Modelo Jumper, Modelo Antena, Tecnología, Controlador, Modelo Equipo, Subtipo EBC).
  4. Tipos de datos incompatibles o valores numéricos fuera de los rangos especificados en la matriz funcional.
* **Tipo:** Validaciones Agrupadas de Dominio / Backend.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío en Edición Masiva
* **Descripción:** En el proceso de edición masiva, cualquier campo editable que se reciba en blanco o vacío dentro del archivo CSV **NO borra ni sobreescribe** el dato preexistente en la base de datos para la celda indicada. El sistema conservará el valor original.
* **Tipo:** Regla de Persistencia / Integridad de Datos.

### `RN-SIT-104`: Política de No Vaciado de Atributos por Valor Vacío o "null"
* **Descripción:** En la edición masiva de celdas no existe el vaciado o limpieza de atributos preexistentes. Si en el archivo CSV un campo editable se envía en blanco, vacío o con el valor literal `"null"` / `"NULL"`, el sistema no altera el dato registrado previamente en base de datos para dicha celda, limitándose a omitir la actualización de ese atributo y preservando íntegro su valor anterior.
* **Tipo:** Comportamiento Funcional / Tratamiento de Datos y Preservación.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios Detectados
* **Descripción:** Durante el Paso 2 (Validación), si una fila contiene un código de celda válido pero el backend determina que ninguno de sus valores informados difiere del estado actual en base de datos, el sistema la marca como procesada sin cambios relevantes, evitando transacciones redundantes.
* **Tipo:** Optimización de Rendimiento / Backend.

### `RN-SIT-106`: Disparadores de Recálculo Automático de RF en Edición Masiva
* **Descripción:** Si en la edición masiva se actualiza al menos uno de los siguientes atributos críticos (`Banda de Frecuencia`, `Modelo de Antena`, `Potencia` o `Pérdida de Conector`), el backend debe obligatoriamente recalcular y actualizar en la celda: Amplitud Beam, Ganancia de antena y PIRE (Potencia + Ganancia - Pérdida de Conector).
* **Tipo:** Regla de Negocio Core / Recálculos Dinámicos.

### `RN-SIT-107`: Casuísticas de Rechazo Exclusivas de Edición Masiva
* **Descripción:** Una fila de edición será rechazada (estado ERROR) de manera inmediata si concurre alguna de las siguientes causas: Código de Celda inexistente en la BD, Código de Celda nulo/vacío en la plantilla, o el envío de valores que incumplan los rangos numéricos y/o no existan en los catálogos correspondientes.
* **Tipo:** Validaciones Agrupadas de Dominio / Backend.

### `RN-SIT-108`: Aislamiento de Atributos en Edición Segmentada (Sectores)
* **Descripción:** La operación masiva "Editar celdas: Sector Físico y Sector Lógico" tiene alcance de escritura exclusivo sobre los campos `Sector Físico` y `Sector Lógico`. Todos los demás atributos de la celda (antena, potencia, tilt, azimut, tecnología, etc.) deben permanecer estrictamente intactos en la base de datos.
* **Tipo:** Regla de Persistencia de Datos / Backend.

### `RN-SIT-109`: Validación Estricta de Tipo Numérico (Sectores)
* **Descripción:** Los campos `Sector Físico` y `Sector Lógico` exigen valores numéricos enteros. Si en el archivo se ingresa cualquier valor con caracteres alfabéticos, símbolos, o formato decimal, la fila será rechazada con error de tipo inválido.
* **Tipo:** Validación de Tipo de Dato / Backend.

### `RN-SIT-110`: Restricción de Vaciado Condicionado por Tecnología (Sector Lógico)
* **Descripción:** El uso de la instrucción `"null"` para vaciar el campo `Sector Lógico` está permitido únicamente si la celda destino opera bajo tecnología GSM o UMTS. Si la celda opera en tecnología LTE, el sistema debe rechazar la orden de vaciado, ya que el sector lógico es un atributo estructural mandatorio para dicha tecnología.
* **Tipo:** Lógica Condicional de Negocio / Backend.

### `RN-SIT-111`: Validación Estricta de Catálogos (Banda y Portadora)
* **Descripción:** Los valores enviados para `Banda Frecuencia` y `Número Portadora` deben coincidir exactamente con los registros activos en los catálogos maestros del sistema. Caso contrario, la fila es rechazada.
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-112`: Dependencia Condicional con Tecnología (UMTS)
* **Descripción:** Para las celdas cuya tecnología base sea UMTS, el campo `Número Portadora` es estructuralmente mandatorio. Si el archivo intenta vaciarlo enviando el literal `"null"`, la operación es rechazada. En GSM o LTE el vaciado sí está permitido.
* **Tipo:** Lógica Condicional de Negocio / Backend.

### `RN-SIT-113`: Recálculo Automático Derivado por Cambio de Banda
* **Descripción:** La modificación de la `Banda Frecuencia` acciona el algoritmo de recálculo RF sobre la antena actual:
  1) Se reevalúa la **Amplitud de haz (horizontal y vertical)**.
  2) Se obtiene la nueva **Ganancia** según la curva de la antena para la nueva banda.
  3) Se recalcula el **PIRE** mediante la fórmula: `Potencia + Ganancia calculada - Pérdida de conector`.
  Si la frecuencia exacta no existe en el modelo de antena, se aproxima al límite operativo más cercano.
* **Tipo:** Algoritmo de Ingeniería / Backend.

### `RN-SIT-114`: Aislamiento de Atributos en Edición de Frecuencia
* **Descripción:** La operación masiva "Editar celdas: Banda Frecuencia y Número Portadora" tiene alcance de escritura exclusivo sobre los campos indicados y los campos derivados calculados. Los demás parámetros configurados (potencia, azimut, tilt, equipo, jumper, sectores) permanecen estrictamente intactos.
* **Tipo:** Regla de Persistencia de Datos / Backend.

### `RN-SIT-115`: Reglas de Rango Estricto para Parámetros Físicos y Lógicos
* **Descripción:** En la edición masiva, los campos `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena` deben ser números que no superen el límite técnico de `999.99` (admitiendo decimales). Para los campos `EUTRAN`, `Cell ID` y `Azimuth`, el sistema valida números enteros hasta un valor máximo de `999999999` (para el Azimuth no se aplica restricción de ángulo geográfico de 0° a 360°). Cualquier valor que supere estos límites máximos o presente formatos incompatibles conlleva al rechazo de la fila (`MSG-SIT-ERR-075`).
* **Tipo:** Validación de Rango / Backend.

### `RN-SIT-116`: Validación de Tipos Numéricos en Parámetros Físicos
* **Descripción:** Se prohíbe el uso de caracteres de texto, comas en lugar de puntos decimales o símbolos especiales en todos los campos de este bloque. `EUTRAN`, `Cell ID` y `Azimuth` exigen números enteros. `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena` exigen números decimales con delimitador de punto.
* **Tipo:** Validación de Tipo de Dato / Backend.

### `RN-SIT-117`: Consistencia de Vaciado Condicionado en Edición Física
* **Descripción:** El uso de la instrucción `"null"` para vaciar valores solo es permitido si el campo no es mandatorio para la tecnología configurada en la celda (ej. EUTRAN en celdas no LTE). Celdas vacías (en blanco) en el CSV no aplican vaciado, sino que preservan el valor actual en BD.
* **Tipo:** Lógica Condicional de Negocio / Backend.

### `RN-SIT-118`: Independencia de Cálculos RF en Edición Física
* **Descripción:** La actualización masiva de parámetros de orientación física (Azimuth) o inclinación (Tilts) no modifica la ganancia nominal ni la potencia irradiada (PIRE) de la antena. Por consiguiente, esta operación no dispara rutinas de recálculo sobre dichas variables.
* **Tipo:** Regla de Arquitectura y Cálculos / Backend.

### `RN-SIT-119`: Validación Estricta de Catálogo de Jumpers
* **Descripción:** En operaciones masivas, el valor informado para `Modelo Jumper` debe existir de forma exacta y activa en el catálogo maestro de Modelos de Jumper. En caso contrario, se rechaza la fila.
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-120`: Validación de Unidad, Rango Máximo y Redondeo para Longitud de Jumper (As-Is)
* **Descripción:** En la edición masiva de cableado jumper, la `Longitud Jumper` se gestiona bajo los siguientes criterios operativos:
  1. **Unidad de Medida:** La magnitud está expresada en metros.
  2. **Límite Máximo Permitido:** El sistema valida números positivos hasta un límite máximo técnico de `9999.99` metros. No existen advertencias ni restricciones operativas por longitudes superiores a 30 metros. Valores mayores a 9999.99 conllevan al rechazo de la fila (`MSG-SIT-ERR-075`).
  3. **Admisión de Decimales y Política de Redondeo:** Si en el archivo se ingresan valores con decimales, el sistema aplica redondeo numérico estándar hacia el entero más cercano: redondea hacia arriba si la parte decimal es mayor o igual a `0.5` (ej: `3.5 m` $\rightarrow$ `4 m`) y redondea hacia abajo si es menor a `0.5` (ej: `3.2 m` $\rightarrow$ `3 m`).
* **Tipo:** Validación de Rango Numérico y Transformación / Backend.

### `RN-SIT-121`: Independencia de Parámetros de Radiofrecuencia (Jumpers)
* **Descripción:** La modificación o actualización de las especificaciones del cableado jumper (modelo homologado y longitud física) no afecta los valores de potencia ni modelo de antena, por consiguiente, el sistema **no dispara recálculos automáticos** de PIRE, haz, ni ganancia.
* **Tipo:** Regla de Arquitectura y Cálculos / Backend.

### `RN-SIT-122`: Validación de Rango y Preservación por Cero o "null" en Pérdida de Conector (As-Is)
* **Descripción:** En la edición masiva de pérdida de conector:
  1. **Rango de Actualización (> 0):** Para actualizar el valor, el número ingresado debe ser estrictamente mayor a `0` y menor o igual al límite máximo técnico de `999.99` dB (admitiendo decimales mediante punto).
  2. **Tratamiento de Cero, Vacío o "null":** Si en el archivo se ingresa `0`, se envía en blanco o se especifica `"null"`, el sistema asume que no se realiza ninguna modificación sobre la celda y preserva el valor preexistente en base de datos.
  3. **Error por Exceso de Rango:** Si el valor ingresado supera el límite de `999.99`, la fila es rechazada en la grilla de verificación con el mensaje: *"Valor fuera de rango permitido: 999.99"* (`MSG-SIT-ERR-075`).
* **Tipo:** Validación de Rango Numérico y Preservación / Backend.

### `RN-SIT-123`: Impacto Obligatorio en Cálculos de Radiofrecuencia (Backend)
* **Descripción:** La modificación del campo `Pérdida Conector` altera directamente la ecuación de balance de enlace (`PIRE = Potencia + Ganancia de Antena - Pérdida de Conector`). El sistema debe recalcular el valor de PIRE, así como revalidar los parámetros derivados de amplitud de haz y ganancia de antena asociados a la celda.
* **Tipo:** Regla de Arquitectura y Cálculos / Backend.

### `RN-SIT-124`: Aislamiento Total en Pérdida de Conector
* **Descripción:** La actualización masiva de la pérdida de conector está aislada operativamente. Ningún otro parámetro de la celda (potencia, azimut, tilts, modelo de antena, equipo, sectores) debe sufrir modificaciones por esta transacción, más allá de los recálculos derivados definidos en la `RN-SIT-123`.
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-125`: Catálogo Bivalente y Efecto de Baja por Estado "Fuera de Servicio" (As-Is)
* **Descripción:** En la gestión y edición masiva del ciclo de vida de celdas, el catálogo de `Estado Servicio` es bivalente y consta exclusivamente de dos estados oficiales: `"En servicio"` y `"Fuera de servicio"`.
  1. **Estado Inicial:** Toda celda registrada nace en estado `"En servicio"`.
  2. **Efecto de Transición a "Fuera de servicio":** Cuando una celda se actualiza al estado `"Fuera de servicio"` (ya sea a través del Importador Masivo o desde el modal "Editar celda"), el sistema ejecuta la baja del registro, haciendo que desaparezca de la grilla principal de `Cell Inventory`. No existen estados intermedios ni servicios adicionales dependientes que requieran alertas.
  3. **Validación de Catálogo:** Si se informa un valor que no corresponda a uno de estos dos estados, la fila es rechazada (`MSG-SIT-ERR-090`).
* **Tipo:** Validación de Catálogo, Ciclo de Vida y Transición de Baja / Backend.

### `RN-SIT-126`: Validación Estructural y Permisividad de Fechas Pasadas y Futuras (As-Is)
* **Descripción:** El campo `Fecha Creación / Puesta Serv.` debe cumplir con el formato estructurado `DD/MM/AAAA` y ser una fecha cronológicamente válida en el calendario. El sistema opera bajo una política temporal permisiva: no bloquea ni restringe fechas de puesta en servicio futuras ni pasadas, admitiendo cualquier fecha anterior, igual o posterior a la fecha actual sin emitir advertencias de activación programada.
* **Tipo:** Validación de Formato y Política Temporal Permisiva / Backend.

### `RN-SIT-127`: Prohibición de vaciado en Estado de Servicio
* **Descripción:** A diferencia de otros campos donde el token `"null"` limpia el valor, una celda no puede existir sin un `Estado de Servicio`. Por ende, el envío explícito de `"null"` o su equivalente en este campo está terminantemente prohibido y ocasiona rechazo en la validación.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-128`: Independencia Operacional (Estado y Fecha)
* **Descripción:** La actualización masiva del ciclo de vida operativo (estado de servicio y fecha de puesta en marcha) es un proceso netamente administrativo y no altera los parámetros técnicos de la celda, por lo que **no se recalcula** PIRE, haz ni ganancia.
* **Tipo:** Regla de Aislamiento y Arquitectura / Backend.

### `RN-SIT-129`: Control Estricto de Longitud de Cadena (Código Cruce)
* **Descripción:** El campo `Código Cruce` tiene una limitante funcional y técnica de tamaño. Admite cualquier valor numérico, alfabético, alfanumérico, caracteres especiales y espacios sin restricción de formato estandarizado ni exigencia de unicidad entre celdas (múltiples celdas pueden compartir el mismo código de cruce). La cadena informada no puede superar la longitud máxima de 31 caracteres. Si el valor tiene 32 o más caracteres, la fila se rechaza con error de longitud excedida.
* **Tipo:** Validación de Longitud y Formato / Backend.

### `RN-SIT-130`: Independencia Funcional de Código de Cruce
* **Descripción:** La modificación o vaciado del campo de correlación (`Código Cruce`) tiene cero impacto sobre los cálculos de potencia, coberturas, frecuencias ni catálogos operativos. Su uso es estrictamente referencial o de integración externa.
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-131`: Validación Estricta de Catálogo de Antenas
* **Descripción:** El modelo de antena informado en la carga masiva debe existir obligatoriamente como un registro activo en el catálogo maestro de antenas homologadas. Si no existe, se rechaza la fila.
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-132`: Prohibición de Vaciado en Modelo de Antena
* **Descripción:** Toda celda debe contar operativamente con un modelo físico de radiación asignado. No se permite enviar de manera explícita el valor `"null"` para vaciar el campo.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-133`: Recálculos Automáticos Derivados en Backend (Modelo Antena)
* **Descripción:** El cambio del modelo de antena detona obligatoriamente el recálculo y actualización de los parámetros técnicos derivados para la celda afectada (amplitud del haz, ganancia de antena y recálculo total del PIRE: `Potencia + G. Ant. - P. Con`). El sistema no emite alertas si el rango de frecuencias del nuevo modelo no cubre la banda actual de la celda (aplica el cambio directamente) ni requiere identificadores de puerto/sub-antena para antenas multibanda.
* **Tipo:** Regla de Arquitectura y Cálculos Complejos / Backend.

### `RN-SIT-134`: Control Estricto de Longitud y Formato Permisivo (Nombre Nodo)
* **Descripción:** El campo `Nombre Nodo` admite texto libre (valores numéricos, alfabéticos, alfanuméricos, caracteres especiales y espacios) sin forzar mayúsculas ni restringir caracteres especiales, y sin exigir coincidencia contra el nombre del sitio en Códigos Únicos. Tiene una limitante técnica de tamaño: la cadena no puede superar la longitud máxima de 127 caracteres. Si el valor tiene 128 o más caracteres, la fila se rechaza con error de longitud excedida.
* **Tipo:** Validación de Longitud y Formato / Backend.

### `RN-SIT-135`: Prohibición de Vaciado en Nombre Nodo
* **Descripción:** Toda celda debe pertenecer o referenciar a un nombre de nodo. No se permite enviar de manera explícita el valor `"null"` para vaciar el campo.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-136`: Aislamiento Técnico (Nombre Nodo)
* **Descripción:** La modificación del nombre descriptivo del nodo no altera el sector, banda, modelo de antena, potencia ni cálculos de ingeniería (PIRE, haz, ganancia).
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-137`: Validación Estricta de Catálogos (Tecnología y Controlador)
* **Descripción:** Si la `Tecnología` informada no existe en el catálogo maestro (ej. GSM, UMTS, LTE), se rechaza la fila. Asimismo, si el `Controlador` informado no existe en el catálogo maestro (ej. BSC, RNC), se rechaza la fila. El sistema no valida que la celda cuente previamente con los atributos mandatorios de la nueva tecnología (ej. Sector Lógico o EUTRAN) ni valida coherencia entre la tecnología y el tipo de controlador (no existe restricción relacional entre ambos atributos en el sistema actual).
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-138`: Prohibición de Vaciado en Tecnología
* **Descripción:** La tecnología es un atributo cardinal de la celda; se prohíbe el envío de `"null"` para este campo.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-139`: Vaciado Condicional en Controlador
* **Descripción:** Enviar `"null"` en el campo `Controlador` sí está permitido, dado que aplica para celdas donde el control es distribuido (ej. LTE/eNodeB o 5G/gNodeB).
* **Tipo:** Regla de Negocio / Backend.

### `RN-SIT-140`: Validación de Rango (LAC/TAC)
* **Descripción:** El campo `LAC/TAC` admite valores numéricos tanto positivos como negativos. Su rango permitido es estrictamente `[-9999.99 a 9999.99]`. Valores que excedan este límite o fuera de rango son rechazados con error de validación.
* **Tipo:** Validación de Rango / Backend.

### `RN-SIT-141`: Validación de Rango y Unidad de Medida (Potencia)
* **Descripción:** El campo `Potencia` representa la potencia de transmisión expresada directamente en **dBm** (sin conversión automática de unidades). Admite valores decimales o enteros tanto positivos como negativos dentro del rango `[-999.99 a 999.99] dBm`. Valores fuera de este rango son rechazados.
* **Tipo:** Validación de Rango y Formato / Backend.

### `RN-SIT-142`: Formato Libre de Identificador (eNodeB)
* **Descripción:** El campo `eNodeB` (`Enode B`) admite formato libre (alfanumérico o numérico) sin restricción rígida de tipo entero. Si se informa, se actualiza en la celda correspondiente.
* **Tipo:** Validación de Formato / Backend.

### `RN-SIT-143`: Recálculo de PIRE por Actualización de Potencia
* **Descripción:** Al actualizarse el campo `Potencia`, el backend reevalúa automáticamente la ecuación de balance (`PIRE = Nueva Potencia + Ganancia de Antena - Pérdida de Conector`). Se actualiza el valor de PIRE registrado en la celda y se confirma la consistencia de los parámetros de radiación derivados.
* **Tipo:** Regla de Negocio Crítica / Backend.

### `RN-SIT-144`: Prohibición de Vaciado en eNodeB para Tecnología LTE
* **Descripción:** Si la celda destino pertenece activamente a una tecnología LTE, el envío explícito del valor `"null"` para vaciar el campo `eNodeB` está prohibido y la fila debe ser rechazada.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-145`: Validación Estricta de Catálogo de Equipos (Modelo Equipo)
* **Descripción:** Todo `Modelo Equipo` informado debe encontrarse activo en el catálogo maestro del sistema. Si el valor enviado no coincide, la fila es rechazada. El sistema no valida coherencia entre el fabricante o modelo de equipo y la tecnología móvil de la celda, y la actualización opera de manera puntual e independiente por código de celda (sin sincronizar forzosamente a las demás celdas del mismo nodo físico).
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-146`: Prohibición de Vaciado en Modelo Equipo
* **Descripción:** Se prohíbe el vaciado mediante el valor explícito `"null"`, dado que toda celda requiere asociarse a un equipo base de hardware.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-147`: Aislamiento Técnico (Modelo Equipo)
* **Descripción:** La modificación del modelo de equipo no altera antenas, potencias, tilt, azimut, banda, sectores ni cálculos de radiofrecuencia (PIRE).
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-148`: Control de Longitud Máxima y Permisividad de Formato (ARFCN)
* **Descripción:** El campo `ARFCN` admite texto libre (valores numéricos enteros, decimales, negativos, alfabéticos, alfanuméricos y espacios) con una extensión máxima de hasta 200 caracteres. El sistema no valida concordancia matemática ni relación alguna entre el valor informado de ARFCN y la banda de frecuencia activa de la celda. Si el valor supera los 200 caracteres, la fila se rechaza con error de longitud excedida.
* **Tipo:** Validación de Longitud y Formato / Backend.

### `RN-SIT-149`: Preservación y Vaciado Condicional (ARFCN)
* **Descripción:** El envío de un campo vacío en el archivo CSV preserva el ARFCN original registrado en base de datos. El envío explícito del valor `"null"` limpia el canal asignado a la celda en base de datos.
* **Tipo:** Regla de Negocio / Backend.

### `RN-SIT-150`: Aislamiento de Atributos (ARFCN)
* **Descripción:** La actualización del canal de radiofrecuencia (ARFCN) no modifica bandas, antenas, potencias, azimuth, tilts ni cálculos de ingeniería (PIRE).
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-151`: Validación Estricta de Catálogo de Subtipos EBC
* **Descripción:** El valor enviado para el campo `Subtipo (EBC)` debe coincidir exactamente con una entrada activa en el catálogo maestro de Subtipos (ej. Macro, Micro, Pico, DAS). Si no coincide, la fila es rechazada. El sistema no valida coherencia entre el subtipo EBC y la tipología de estructura física del sitio, y la actualización opera estrictamente por código de celda (no de nodo), permitiendo subtipos heterogéneos entre celdas que conviven en el mismo nodo físico o Código Único.
* **Tipo:** Validación de Catálogo / Backend.

### `RN-SIT-152`: Prohibición de Vaciado en Subtipo EBC
* **Descripción:** Se prohíbe el vaciado explícito mediante el envío de `"null"`, dado que toda celda requiere una clasificación de subtipo EBC asignada obligatoriamente.
* **Tipo:** Regla de Integridad de Datos / Backend.

### `RN-SIT-153`: Aislamiento Técnico (Subtipo EBC)
* **Descripción:** La modificación del subtipo EBC (clasificación tipológica) no altera potencias, azimut, tilt, modelos de antena, sectores ni cálculos de radiofrecuencia.
* **Tipo:** Regla de Aislamiento / Backend.

### `RN-SIT-154`: Control de Permisos Específicos (Eliminación de Celdas)
* **Descripción:** La acción de eliminación requiere obligatoriamente que el usuario posea el permiso de "Eliminación de Celdas" o equivalente en el sistema. De no tenerlo, el backend bloquea la solicitud y no procesa el archivo.
* **Tipo:** Regla de Seguridad / Backend.

### `RN-SIT-155`: Comportamiento Transaccional y Parcial (Eliminación)
* **Descripción:** La eliminación opera por fila. Si un archivo contiene celdas existentes y celdas inexistentes, se procede con la eliminación de las válidas y se reporta el rechazo de las inválidas.
* **Tipo:** Regla de Ejecución Parcial / Backend.

### `RN-SIT-156`: Política de Baja Lógica (Soft Delete) e Independencia de Tráfico
* **Descripción:** La eliminación de celdas se ejecuta estrictamente mediante baja lógica (*soft delete*), preservando la integridad referencial, el histórico de configuraciones y la auditoría en base de datos. En el flujo masivo (Paso 3) no se requiere ventana modal de confirmación crítica adicional, dado que el acceso a la opción está gobernado por el permiso RBAC restrictivo del perfil del usuario (`RN-SIT-154`). Asimismo, el sistema no bloquea la eliminación por tráfico activo ni tickets de avería abiertos en sistemas integrados, ya que los parámetros de tráfico, operatividad y estado de implementación residen y se gestionan a nivel del Código Único (sitio), para el cual las celdas actúan como insumos de alimentación independientes.
* **Tipo:** Regla de Integridad de Datos y Operaciones / Backend.

### `RN-SIT-157`: Control de Permisos (Creación de Frecuencias)
* **Descripción:** La operación de alta masiva de frecuencias exige que el usuario posea el permiso de backend "Creación de Frecuencias". De no contar con él, la petición es rechazada sin procesamiento.
* **Tipo:** Regla de Seguridad / Backend.

### `RN-SIT-158`: Consistencia Lógica de Frecuencias (Inf < Sup) y Rango Numérico
* **Descripción:** Se valida que la magnitud ingresada para `Frecuencia Inferior` sea estrictamente menor a la magnitud de `Frecuencia Superior`. El sistema admite valores numéricos negativos y decimales en el rango `[-9999.99 a 9999.99]` en todos los campos de frecuencias, anchos de haz y ganancias. Asimismo, el sistema tolera el solapamiento (*overlapping*) y el registro de datos idénticos de frecuencia para un mismo modelo de antena sin emitir alertas ni bloqueos.
* **Tipo:** Validación Lógica / Backend.

### `RN-SIT-159`: Consistencia Lógica de Ganancias (Min <= Max)
* **Descripción:** Si se informa el valor opcional de `Ganancia Mínima`, el sistema valida que este sea menor o igual al valor de `Ganancia Máxima`. Admite valores numéricos negativos y decimales dentro del rango `[-9999.99 a 9999.99]`.
* **Tipo:** Validación Lógica / Backend.

### `RN-SIT-160`: Impacto en Motor de Cálculos y Tolerancia de Overlapping
* **Descripción:** Los rangos registrados alimentan el maestro técnico de radiofrecuencia, permitiendo al sistema derivar automáticamente el ancho de haz, ganancia nominal y calcular la PIRE durante el alta y edición de celdas según su modelo de antena y banda operativa. El sistema tolera el registro de solapamientos o datos idénticos de frecuencia, ancho de haz y ganancia para un mismo modelo de antena sin restricciones de unicidad ni bloqueos de concurrencia.
* **Tipo:** Regla de Arquitectura de Datos / Transversal.

---

## Reglas de Edición Individual de Celdas (Cell Inventory)

### `RN-SIT-161`: Control de Acceso y Autorización para Edición de Celda Individual
* **Descripción:** La modificación de parámetros de una celda individual en el inventario requiere obligatoriamente que el usuario posea un rol activo con el permiso específico `Editar celdas` (o scope equivalente en seguridad). Este permiso está reservado de manera estricta a perfiles internos de Integratel / Telefónica / TDP. Conforme a `RN-SIT-005`, las empresas colaboradoras (contratistas y torreras externas) tienen prohibida la edición de celdas de forma absoluta, incluso en sitios portantes bajo su titularidad de infraestructura. Si el usuario carece de dicho permiso, el sistema bloquea preventivamente la acción en el frontend (no apertura del formulario modal o controles deshabilitados) y el backend deniega cualquier solicitud con estado `HTTP 403 Forbidden` y el mensaje de error `MSG-SIT-ERR-114`. *(Homologa RN-CEL-001).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-162`: Integridad Referencial con Código Único en Edición de Celda
* **Descripción:** Toda celda editada debe estar estrictamente vinculada a un registro válido y activo en el maestro de Códigos Únicos de infraestructura (`codigo_unico`). No se permite la persistencia de celdas con identificadores huérfanos, desvinculados o asociados a sitios que no existan en el inventario. De no existir o estar inactivo el código único, se rechaza la transacción con `MSG-SIT-ERR-117`. *(Homologa RN-CEL-002).*
* **Tipo:** Integridad Referencial de Datos / Backend.

### `RN-SIT-163`: Validación de Catálogos Activos y Vigentes
* **Descripción:** Los valores seleccionados en los campos de catálogo maestro: `Banda Frecuencia`, `Número Portadora`, `Modelo Antena`, `Modelo Equipo`, `Modelo Jumper`, `Subtipo (EBC)` y `Controlador` deben corresponder a registros activos y vigentes en sus respectivos maestros de datos (`catalogo_campos_cell_inventory.md`). Si se envía un valor inexistente, inactivo o revocado, la transacción se cancela y se notifica con `MSG-SIT-ERR-117`. *(Homologa RN-CEL-003).*
* **Tipo:** Validación de Catálogos Maestros / Backend.

### `RN-SIT-164`: Validación de Tipos de Datos, Formatos y Rangos Numéricos en Parámetros RF
* **Descripción:** Los atributos técnicos de radiofrecuencia e infraestructura física están sujetos a validación estricta de tipo de dato y rango operativo:
  1. `Azimuth`: Valor numérico entero o decimal en rango angular estricto de `[0 a 360]` grados. Fuera de este rango devuelve `MSG-SIT-ERR-118`.
  2. `Tilt Mecánico` y `Tilt Eléctrico`: Valores numéricos decimales en rango de `[-999.99 a 999.99]`.
  3. `Potencia`: Valor numérico decimal positivo en Watts/dBm en rango `[-999.99 a 999.99]`.
  4. `Altura Antena`: Valor numérico decimal estrictamente positivo mayor a 0 metros.
  5. `Pérdida Conector`: Valor numérico decimal en dB en rango `[-999.99 a 999.99]`.
  6. `Longitud Jumper`: Valor numérico entero/decimal en metros positivo (`[0 a 65535]`).
  7. `Sector Físico`: Valor numérico entero positivo.
  8. `ARFCN`: Valor numérico entero o alfanumérico que no exceda 200 caracteres.
  De recibirse un formato no numérico en estos campos, el sistema rechaza la operación con `MSG-SIT-ERR-116`. *(Homologa RN-CEL-004).*
* **Tipo:** Validación de Tipos y Rangos Operativos / Frontend y Backend.

### `RN-SIT-165`: Obligatoriedad de Identificadores y Parámetros Condicionada por Tecnología
* **Descripción:** La obligatoriedad de los identificadores de red y sectores se encuentra condicionada por la `Tecnología` y `Banda Frecuencia` seleccionadas:
  1. **Tecnología LTE:** Es estrictamente mandatorio el ingreso de `eNodeB`, `Eutran`, `Cell ID`, `Lac Tac` y `Sector Físico`.
  2. **Tecnología UMTS:** Es mandatorio el ingreso de `Número Portadora`, `Cell ID`, `Lac Tac` y `Sector Físico`.
  3. **Tecnología GSM:** Es mandatorio el ingreso de `Cell ID`, `Lac Tac`, `Sector Físico` y `ARFCN`.
  4. **Carácter Opcional de Controlador y Sector Lógico:** Para todas las tecnologías (`GSM`, `UMTS`, `LTE`, `NR/5G`, `1X`, `CAMBIUM`), los campos `Controlador` y `Sector Lógico` son de carácter opcional y admiten valor nulo o vacío tanto en la creación y edición individual como en la importación masiva.
  Asimismo, los campos rotulados con asterisco (`*`) en la interfaz (`Código Cruce`, `Fecha Creación`, etc.) son de diligenciamiento obligatorio. De presentarse omisiones en campos obligatorios, se detiene el guardado con `MSG-SIT-ERR-115`. *(Homologa RN-CEL-005).*
* **Tipo:** Validación Condicional de Arquitectura de Red / Formulario y Backend.

### `RN-SIT-166`: Formato Temporal y Consistencia de Fecha de Creación
* **Descripción:** El campo `Fecha Creación` (o puesta en servicio de la celda) debe ingresarse en formato estándar válido de calendario (`DD/MM/YYYY`). No se admiten fechas que superen la fecha actual del sistema (fechas futuras no permitidas por la operativa) ni fechas inconsistentes con el calendario gregoriano. De incumplirse, se bloquea la persistencia. *(Homologa RN-CEL-006).*
* **Tipo:** Validación Temporal y Calendario / Frontend y Backend.

### `RN-SIT-167`: Atomicidad y Consistencia Transaccional en Edición de Celda
* **Descripción:** La actualización de los 26 parámetros técnicos de la celda debe ejecutarse bajo una transacción atómica única (principio ACID - All-or-Nothing). Si alguna de las validaciones de negocio, integridad de catálogo o persistencia en base de datos falla, la transacción completa se revierte inmediatamente (Rollback) sin generar actualizaciones parciales ni estados corruptos. Tras una persistencia exitosa, se genera la entrada de auditoría y se emite la confirmación `MSG-SIT-SUC-012`. *(Homologa RN-CEL-007).*
* **Tipo:** Integridad Transaccional / Backend.

---

## Reglas de Auditoría y Trazabilidad de Celdas (Cell Inventory - Log de Cambios)

### `RN-SIT-168`: Control de Acceso y Autorización para Visualización del Log de Celdas
* **Descripción:** Solo los usuarios autenticados que cuenten con un rol o perfil con el permiso o acceso explícito asignado `Visualizar Log Auditoria Cell` (como `Administrador` o perfiles de auditoría autorizados en `permisos_perfiles.md`) podrán visualizar y accionar la opción "Ver Log" en el menú contextual de la grilla de celdas y acceder directamente a la ruta `/cell-inventory/logdetails/:codigoCelda`. Los roles de contratistas externos (`TORRERO`, `CONTRATISTA`) carecen de este permiso en la matriz oficial de seguridad y tienen denegado el acceso de forma absoluta. Si el usuario no cuenta con el permiso correspondiente, la opción de menú debe ocultarse preventivamente en frontend y cualquier intento de acceso directo por URL o petición al backend debe ser denegado con código de estado `HTTP 403 Forbidden` y el mensaje de error `MSG-SIT-ERR-121`. *(Homologa RN-SIT-LOG-001).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-169`: Inmutabilidad del Registro de Auditoría de Celdas
* **Descripción:** La bitácora y los eventos de auditoría histórica de celdas son estrictamente de solo lectura e inmutables (Write-Once, Read-Only). Bajo ninguna circunstancia se permite modificar, sobrescribir, depurar o eliminar registros de log desde la interfaz de usuario ni mediante endpoints de servicio estándar. No se habilitan acciones de reversión automática (rollback) directa desde la pantalla de auditoría. *(Homologa RN-SIT-LOG-002).*
* **Tipo:** Integridad de Datos / Trazabilidad y Seguridad.

### `RN-SIT-170`: Ordenamiento Cronológico Descendente por Defecto
* **Descripción:** La visualización de los eventos de auditoría de una celda se presentará ordenada de forma predeterminada en orden cronológico descendente estricto (del evento más reciente al más antiguo, según `timestamp` de ejecución). Cada tarjeta o entrada del historial debe exponer la fecha y hora exacta con precisión de segundos en formato `DD/MM/YYYY HH:mm:ss`, el tipo de acción ejecutada (`creacion`, `actualizacion`, `eliminacion`) y el nombre completo o identificador del usuario que realizó la operación. *(Homologa RN-SIT-LOG-003).*
* **Tipo:** Comportamiento Funcional / Visualización Frontend y Backend.

### `RN-SIT-171`: Cálculo y Visualización Delta en Eventos de Actualización
* **Descripción:** Para eventos de auditoría clasificados como `actualizacion`, el sistema debe calcular y presentar exclusivamente el subconjunto diferencial (cálculo delta) de aquellos atributos técnicos que hayan sufrido modificaciones respecto a su estado inmediatamente anterior, mostrando en paralelo las columnas "Valores antiguos" y "Valores nuevos". Para eventos de tipo `creacion`, la columna "Valores antiguos" se presenta vacía o con comillas vacías (`""`) y la columna "Valores nuevos" detalla la totalidad de los atributos técnicos iniciales persistidos de la celda. *(Homologa RN-SIT-LOG-004).*
* **Tipo:** Lógica de Presentación / Integridad de Trazabilidad.

### `RN-SIT-172`: Paginación Obligatoria a Nivel de Servidor en Log de Celdas
* **Descripción:** La recuperación y consulta de eventos de log de auditoría debe ejecutarse de forma paginada a nivel de servidor (backend pagination) con un tamaño de bloque predeterminado de 10 eventos por página para preservar el rendimiento y optimizar el consumo de red. El componente de paginación inferior debe permitir navegar entre páginas (`<`, `>`, números de página) manteniendo los criterios de filtro aplicados. *(Homologa RN-SIT-LOG-005).*
* **Tipo:** Rendimiento y Optimización / Paginación Backend.

### `RN-SIT-173`: Filtrado Multicriterio Combinado y Acumulativo de Eventos de Log
* **Descripción:** La pantalla de auditoría permite acotar la consulta mediante dos criterios de filtro independientes y acumulativos:
  1. `Usuario`: Requiere ingresar el nombre exacto del usuario a consultar (no soporta autocompletado reactivo). Cuenta con botón individual `(X)` para limpiar el valor.
  2. `Fecha`: Selector de fecha calendario en formato `DD/MM/YYYY`. La validación se restringe únicamente al formato sintáctico de calendario sin bloquear fechas futuras. Cuenta con botón individual `(X)` para limpiar el valor.
  Ambos filtros son opcionales. Al pulsar el botón "FILTRAR" sin parámetros ingresados, el sistema reinicia la consulta y presenta el historial completo paginado. Si la fecha ingresada no cumple la sintaxis válida, se notifica con `MSG-SIT-ERR-120`. Si la búsqueda no arroja registros coincidentes, se presenta el mensaje informativo `MSG-SIT-INF-013`. Asimismo, en la arquitectura To-Be se habilita la exportación a formatos CSV/Excel del historial de eventos consultado. *(Homologa RN-SIT-LOG-006).*
* **Tipo:** Comportamiento Funcional / Filtros y Consulta.

---

## Reglas de Exportación y Descarga de Reportes en Streaming (Cell Inventory)

### `RN-SIT-174`: Delimitador, Codificación y Formato de Salida para Reportes CSV de Cell Inventory
* **Descripción:** La generación y exportación de los archivos planos correspondientes al "Reporte de Celdas" y al "Reporte Geo" se rige por un estándar técnico estricto de interoperabilidad:
  1. **Formato y Codificación:** Archivo plano `.csv` codificado en `UTF-8` sin BOM para garantizar compatibilidad con caracteres especiales (tildes, eñes, comillas).
  2. **Delimitador de Campos:** Separador obligatorio mediante pleca vertical (`|`). Queda terminantemente prohibido el uso de comas (`,`), puntos y comas (`;`) o tabuladores (`\t`).
  3. **Delimitador de Texto (Quoting):** Las cadenas de texto que contengan espacios, comillas o caracteres especiales deben encapsularse entre comillas dobles (`"..."`). Si una cadena contiene comillas dobles internas, deben escaparse duplicándolas (`""`).
  4. **Fila de Encabezados:** La primera fila del archivo debe contener exactamente la lista de nombres de columnas homologadas en el orden posicional establecido (41 columnas para Celdas, 58 columnas para Geo).
  5. **Formato de Campos Tipo Fecha:** Los campos de fecha contenidos en el interior de los reportes (ej. `Fecha Crea.`) deben formatearse obligatoriamente bajo el estándar peruano `DD/MM/YYYY` (ej: `08/10/2026`) para garantizar compatibilidad y consumo directo por parte de los usuarios.
  6. **Compresión:** La entrega por streaming se realiza en archivo plano `.csv` directo sin compresión gzip adicional (conforme al comportamiento del sistema actual As-Is).
  *(Homologa RN-CELL-001).*
* **Tipo:** Estándar Técnico de Exportación y Formato de Salida / Backend.

### `RN-SIT-175`: Sensibilidad a Filtros Dinámicos y Alcance de Datos Exportados
* **Descripción:** La extracción de registros para ambos reportes responde dinámicamente al estado de consulta activo en la grilla de Cell Inventory:
  1. **Exportación con Filtros Activos:** Si el usuario ha ejecutado una búsqueda (por ejemplo, Código Único, Nombre Estación, Nombre Nodo o filtros avanzados) y presiona "FILTRAR", el reporte descargará única y exclusivamente el subconjunto de celdas que coinciden con dicho criterio (ejemplo: si el filtro retorna 12 celdas de un total nacional, el archivo CSV contendrá exactamente esas 12 filas de datos más la cabecera).
  2. **Exportación Masiva sin Filtros:** Si el usuario no ha ingresado ningún criterio de filtrado (o pulsa "LIMPIAR"), los botones de descarga procesarán y exportarán la totalidad del inventario nacional de celdas registradas y activas (más de 119,000 registros).
  3. **Resultado Vacío:** Si los filtros aplicados no retornan ninguna celda en el inventario, no se inicia la descarga del archivo plano y el sistema despliega la notificación informativa `MSG-SIT-INF-009` (*"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."*).
  *(Homologa RN-CELL-002).*
* **Tipo:** Lógica de Consulta y Alcance de Datos / Frontend y Backend.

### `RN-SIT-176`: Generación y Descarga Continua en Streaming HTTP (Chunked Transfer)
* **Descripción:** Requerimiento no funcional de arquitectura y desempeño para salvaguardar la estabilidad de la plataforma:
  1. **Transferencia en Streaming (Chunked Transfer Encoding):** La consulta y serialización de los datos debe procesarse mediante streaming continuo HTTP directo desde la base de datos hacia el flujo de salida de la respuesta HTTP, sin cargar previamente el dataset completo en la memoria RAM del servidor de aplicaciones (`heap memory`).
  2. **Prevención de Bloqueo en Servidor y Cliente:** El mecanismo de streaming debe permitir transmitir más de 119,000 registros de forma progresiva, garantizando que el navegador inicie la recepción y escritura del archivo inmediatamente, eliminando timeouts de conexión (HTTP 504 Gateway Timeout), bloqueos del hilo principal del navegador o caídas por OutOfMemoryError (OOM) en el backend.
  3. **Tratamiento de Errores en Streaming:** Si ocurre una desconexión prematura, falla de red o error de lectura en la base de datos durante la transmisión en streaming, la conexión debe cerrarse de forma controlada y el sistema debe notificar al usuario mediante el mensaje de error `MSG-SIT-ERR-122` (*"No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos."*).
  *(Homologa RN-CELL-003).*
* **Tipo:** Arquitectura, Rendimiento No Funcional y Resiliencia / Backend.

### `RN-SIT-177`: Segregación, Independencia y Nomenclatura Temporal de Reportes
* **Descripción:** Gobierna la operación independiente de los dos botones de extracción y sus convenciones de nombrado:
  1. **Independencia Operacional:** El botón "REPORTE DE CELDAS" y el botón "REPORTE GEO" son completamente independientes y no bloquean la ejecución mutua. Cada acción dispara una petición asíncrona propia sin alterar la vista actual de la grilla ni interrumpir las consultas del usuario.
  2. **Feedback Visual Inmediato:** Al accionar cualquiera de los dos botones de reporte, el sistema despliega de forma inmediata una notificación no intrusiva tipo Toast con el texto oficial `MSG-SIT-INF-014` (*"Se está descargando"*), brindando confirmación visual al operador y deshabilitando temporalmente el botón presionado durante 3 segundos para prevenir clics dobles o redundantes.
  3. **Patrón de Nomenclatura:** Los archivos descargados deben generarse con nombres determinísticos estructurados según la fecha del sistema en formato `DD-MM-YYYY`:
     - Reporte de Celdas: `reporte-celdas-DD-MM-YYYY.csv` (ej: `reporte-celdas-12-10-2026.csv`).
     - Reporte Geo: `reporte-geo-DD-MM-YYYY.csv` (ej: `reporte-geo-12-10-2026.csv`).
  *(Homologa RN-CELL-004).*
* **Tipo:** Comportamiento Funcional, Experiencia de Usuario y Nomenclatura / Frontend y Backend.

### `RN-SIT-178`: Control de Acceso y Autorización RBAC para Descarga de Reportes Celulares
* **Descripción:** La descarga de reportes técnicos y geográficos de celdas está sujeta al control de acceso basado en roles y permisos de Sites Inventory:
  1. **Permiso Específico:** Requiere que el usuario autenticado cuente en su token JWT con el permiso explícito `Visualizar Celdas` o `Exportar Celdas`.
  2. **Perfiles Habilitados:** Los roles autorizados incluyen `DESPLIEGUE_MOVIL_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, Administrador del Sistema y Personal de Soporte Técnico Especializado.
  3. **Segregación por Empresa:** De acuerdo con la regla `RN-SIT-005`, los usuarios de Integratel y Telefónica acceden a la totalidad del inventario nacional, mientras que usuarios de contratistas externos o torreras solo reciben en su archivo aquellas celdas vinculadas a sitios bajo su titularidad de servicio o infraestructura.
  4. **Denegación de Acceso:** Si un usuario sin privilegios intenta invocar directamente el endpoint de streaming o vulnerar la UI, el sistema responde con `HTTP 403 Forbidden` y el mensaje de error `MSG-SIT-ERR-123` (*"No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory."*).
  *(Homologa RN-CELL-005).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

---

## Reglas de Respaldo Automático Mensual y Repositorio de Reportes (Cell Inventory)

### `RN-SIT-179`: Ejecución Automática Programada a Cierre de Mes (Snapshot Batch)
* **Descripción:** La extracción y respaldo consolidado de los reportes celulares a nivel nacional se ejecuta de manera totalmente desatendida y automática el último día calendario de cada mes a las 23:59:59 (hora local del sistema, zona horaria Perú - America/Lima).
  1. **Disparador Desatendido:** Un mecanismo de calendarización en la nube (Cloud Scheduler / Cron Job) invoca de forma orquestada el servicio batch de respaldo histórico sin requerir intervención humana.
  2. **Alcance de los Datasets:** El proceso genera dos archivos consolidados independientes que cubren la totalidad del inventario nacional:
     - **Snapshot Reporte de Celdas:** 41 columnas técnicas, delimitadas por pleca (`|`), codificación UTF-8 sin BOM (conforme al estándar `RN-SIT-174`).
     - **Snapshot Reporte Geo:** 58 columnas (celdas + atributos geográficos y de torre), delimitadas por pleca (`|`), codificación UTF-8 sin BOM (conforme al estándar `RN-SIT-174`).
  3. **Registro de Metadatos:** Al finalizar la generación y transferencia de cada archivo, el sistema registra una fila en la tabla de control de snapshots (`id_snapshot`, `periodo`, `tipo_reporte`, `nombre_archivo`, `ruta_storage`, `total_registros`, `tamano_bytes`, `checksum_hash`, `fecha_ejecucion`, `estado`), quedando disponible inmediatamente para consulta y descarga en la pantalla "Repositorio Reportes".
  *(Homologa RN-SNAP-001).*
* **Tipo:** Automatización Batch y Calendarización / Backend.

### `RN-SIT-180`: Inmutabilidad, Versionado y Protección WORM en Almacenamiento Cloud
* **Descripción:** Los archivos de snapshot depositados en el almacenamiento de objetos en la nube (Amazon S3 / Cloud Storage) quedan sujetos a políticas de estricta inmutabilidad y versionado tipo WORM (*Write Once, Read Many*):
  1. **Estructura Jerárquica de Almacenamiento:** Los snapshots se organizan determinísticamente bajo la ruta:
     `snapshots/cell-inventory/{YYYY}/{MM}/`
     - Reporte de Celdas: `snapshots/cell-inventory/{YYYY}/{MM}/report-cells-{DD}-{MM}-{YYYY}.csv`
     - Reporte Geo: `snapshots/cell-inventory/{YYYY}/{MM}/report-cells-geo-{DD}-{MM}-{YYYY}.csv`
  2. **Bloqueo contra Sobrescritura y Borrado:** El bucket y las carpetas de destino tienen activadas políticas de *Object Lock* / retención legal que impiden la modificación, sobreescritura o eliminación fortuita o intencionada de los archivos generados, garantizando la fidelidad histórica requerida para auditorías corporativas y regulatorias.
  3. **Integridad Criptográfica (Checksum):** Durante la carga se calcula y persiste un hash criptográfico (SHA-256 / MD5) para certificar que el archivo almacenado en el repositorio cloud no ha sufrido corrupción o alteración posterior.
  *(Homologa RN-SNAP-002).*
* **Tipo:** Seguridad, Almacenamiento Cloud e Integridad de Datos / Backend.

### `RN-SIT-181`: Descarga Desacoplada y Segura mediante URLs Prefirmadas (Presigned URLs)
* **Descripción:** La descarga de los reportes históricos desde la vista "Repositorio Reportes" opera bajo un modelo de arquitectura desacoplada y de cero sobrecarga transaccional:
  1. **Generación de Enlaces Temporales:** Al hacer clic en el botón "DESCARGAR" de una fila en la grilla, el backend valida los permisos del usuario y emite una URL prefirmada segura de corta duración (vigencia de 15 minutos / 900 segundos, confirmada por el funcional como suficiente para conexiones con ancho de banda limitado).
  2. **Descarga Directa desde Almacenamiento Cloud:** El navegador del usuario descarga el archivo CSV directamente desde el Object Storage (Amazon S3 / Cloud Storage) a través de la URL prefirmada, sin consumir memoria RAM (`heap`) ni ancho de banda del servidor de aplicaciones backend.
  3. **Expiración y Enlace Vencido:** Si la URL expira antes de completarse o iniciarse la descarga, el sistema bloquea el acceso directo y notifica al usuario con el mensaje `MSG-SIT-ERR-124` (*"El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente."*).
  4. **Feedback de Descarga:** Al iniciar la descarga, el sistema despliega una notificación flotante (Toast) con el mensaje oficial `MSG-SIT-SUC-013` (*"Iniciando descarga del respaldo correspondiente al periodo {periodo}..."*).
  *(Homologa RN-SNAP-003).*
* **Tipo:** Arquitectura, Rendimiento No Funcional y Seguridad / Frontend y Backend.

### `RN-SIT-182`: Política de Retención Histórica y Ciclo de Vida de Snapshots
* **Descripción:** Se establece una política de ciclo de vida de datos y retención histórica en el repositorio de reportes:
  1. **Plazo Mínimo de Disponibilidad Operativa:** Todos los snapshots mensuales de celdas y geo deben permanecer disponibles para consulta y descarga inmediata en la vista "Repositorio Reportes" durante un período mínimo de **36 meses (3 años)** desde su fecha de corte.
  2. **Transición de Capas de Almacenamiento (Tiering):** Cumplidos los 12 meses, los archivos pueden transicionar automáticamente a capas de almacenamiento de acceso poco frecuente (ej. S3 Standard-IA) garantizando descarga en segundos sin afectar la experiencia del usuario.
  3. **Preservación Regulatoria:** Cumplidos los 36 meses, los snapshots pueden migrar a almacenamiento de archivo de largo plazo (Glacier / Deep Archive) según lineamientos de gobernanza de TI, manteniendo el registro de metadatos en la base de datos operativa.
  *(Homologa RN-SNAP-004).*
* **Tipo:** Gobernanza de Datos y Ciclo de Vida / Almacenamiento Cloud.

### `RN-SIT-183`: Tolerancia a Fallos, Reintentos Exponenciales y Alertas de Observabilidad
* **Descripción:** La ejecución batch de fin de mes cuenta con mecanismos de alta disponibilidad y tolerancia a fallos:
  1. **Política de Reintentos Automáticos:** Ante interrupciones de conectividad, caídas temporales de red o indisponibilidad del storage cloud, el job batch implementa hasta 3 reintentos automáticos con retroceso exponencial (*exponential backoff* de 5, 15 y 30 minutos).
  2. **Registro de Estado Fallido:** Si los 3 reintentos fracasan, el snapshot se registra con estado `FALLIDO` en la tabla de control, y el sistema expone el mensaje `MSG-SIT-ERR-125` (*"El reporte solicitado se encuentra en proceso de sincronización o no está disponible."*) ante intentos de acceso.
  3. **Alerta Crítica a Observabilidad:** En caso de falla definitiva, el sistema emite inmediatamente una alerta crítica (vía CloudWatch, SNS, Slack o correo de soporte) hacia el equipo de monitoreo y soporte L2/L3 con el código de error, periodo y traza técnica para intervención manual antes del inicio del siguiente ciclo operativo.
  *(Homologa RN-SNAP-005).*
* **Tipo:** Resiliencia, Tolerancia a Fallos y Monitoreo / Backend.

### `RN-SIT-184`: Control de Acceso y Autorización RBAC a la Bandeja de Repositorio de Reportes
* **Descripción:** La consulta y descarga de respaldos históricos en la pantalla "Repositorio Reportes" está sujeta al control de acceso granular de Sites Inventory:
  1. **Roles y Perfiles Autorizados:** Todo rol o perfil que tenga asignado el permiso oficial `Visualizar Repositorio Reportes` (por ejemplo: `Administrador`, `Visualizador Repositorio Reportes CU` o roles homologados en IAM corporativo).
  2. **Permiso/Acceso Requerido:** Requiere el permiso oficial **`Visualizar Repositorio Reportes`** (código 101 en catálogo oficial de permisos) presente en los scopes del token JWT.
  3. **Alcance y Segregación:** Rige para todo usuario que cuente con dicho permiso, ya sea personal interno corporativo o colaboradores externos (contratistas/torreras) a quienes se les haya asignado dicho rol. Usuarios que intenten invocar la vista o endpoints del repositorio sin este permiso son rechazados con estado `HTTP 403 Forbidden` y el mensaje de error `MSG-SIT-ERR-126`.
* **Tipo:** Seguridad y Autorización RBAC / Bloqueante.

---

## Reglas de Catálogo de Modelos de Antenas y Frecuencias (Cell Inventory)

### `RN-SIT-185`: Control de Acceso y Autorización RBAC al Catálogo de Modelos de Antenas
* **Descripción:** El acceso a la vista "MODELO ANTENAS" en el submódulo Cell Inventory está restringido a usuarios autenticados con permisos específicos de consulta sobre el catálogo técnico de antenas:
  1. **Roles y Perfiles Autorizados:** Todo rol o perfil que tenga asignado el permiso oficial `Visualizar Modelo Antenas` (código 100 en la matriz oficial de perfiles y permisos RBAC, por defecto en perfil `Administrador` o roles homologados en IAM corporativo).
  2. **Permiso/Acceso Requerido:** Requiere el permiso oficial **`Visualizar Modelo Antenas`** presente en los claims del token JWT. Aplica a cualquier usuario (personal interno, colaboradores externos [EECC] o contratistas) cuyo perfil cuente con este privilegio.
  3. **Denegación de Acceso:** Si un usuario no cuenta con el permiso correspondiente, la opción de menú "MODELO ANTENAS" se oculta en la navegación. Si el usuario intenta forzar la navegación directa a la URL `/cell-inventory/antenna-models` o invocar el endpoint REST de consulta, el backend responde con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-128`.
  *(Homologa RN-ANT-001).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-186`: Criterio de Búsqueda y Filtrado Dinámico de Modelos de Antenas
* **Descripción:** Gobierna la consulta y filtrado del catálogo de modelos de antenas sobre la grilla principal:
  1. **Campos de Filtrado:** El formulario de búsqueda provee tres criterios opcionales:
     - `Nombre`: Búsqueda textual parcial o exacta (coincidencia tipo `LIKE %valor%` insensible a mayúsculas/minúsculas) sobre la nomenclatura técnica del modelo de antena.
     - `Proveedor Antena`: Selector desplegable de selección única basado en el catálogo maestro de proveedores homologados (`proveedor_antenas`, ej: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`).
     - `Tipo Antena`: Selector desplegable de selección única basado en el catálogo maestro de tipos de antena (`tipo_antenas`, ej: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`).
  2. **Carácter Opcional y Consulta General:** Los filtros no son obligatorios. Si los tres campos se encuentran vacíos y se carga la vista o se pulsa "FILTRAR", el sistema retorna el listado completo de modelos de antenas registrados en la base de datos (ej: 133 registros distribuidos en 14 páginas de 10 registros).
  3. **Ordenamiento Inicial por Defecto:** Los resultados de la consulta se presentan ordenados cronológicamente por fecha de creación descendente (`created_at DESC`), ubicando en primer lugar los modelos más recientemente incorporados.
  4. **Actualización de Grilla y Totalizador:** Al pulsar el botón "FILTRAR", el sistema evalúa la combinación de criterios mediante operadores lógicos `AND`, actualizando el contenido de la grilla de datos y recalculando reactivamente el contador de páginas y el totalizador general (ej: `de un total de 18`). Si la consulta no retorna coincidencias, se despliega el mensaje informativo `MSG-SIT-INF-017`.
  5. **Disparo Exclusivo por Botón y Encabezados Estáticos:** La acción de filtrado requiere pulsar obligatoriamente el botón "FILTRAR" (la tecla `Enter` en el input de texto no acciona el filtrado automáticamente). Asimismo, ninguna columna de la grilla principal (`Nombre`, `Proveedor`, `Tipo`, `Fecha Creación`) implementa ordenamiento dinámico (sort) al hacer clic en el encabezado; los encabezados son estáticos y la tabla conserva el orden cronológico descendente por fecha de creación.
  *(Homologa RN-ANT-002).*
* **Tipo:** Comportamiento Funcional y Filtrado de Datos / Frontend y Backend.

### `RN-SIT-187`: Limpieza y Reseteo Selectivo de Filtros de Antenas
* **Descripción:** Cada control selector de filtro en la cabecera permite su deselección o blanqueo independiente:
  1. **Botón de Borrado Individual (`X`):** Los campos desplegables "Proveedor Antena" y "Tipo Antena" disponen de un botón interactivo de limpieza (`X`) que permite anular el valor seleccionado sin reiniciar ni alterar el resto de los filtros aplicados.
  2. **Limpieza del Campo Nombre:** El campo de texto "Nombre" permite eliminar su contenido manualmente o mediante control de borrado nativo.
  3. **Persistencia del Estado Filtrado:** La eliminación de un filtro individual en la interfaz no dispara una recarga automática de la grilla hasta que el usuario pulse nuevamente el botón "FILTRAR", garantizando predictibilidad en la interacción y evitando peticiones intermedias innecesarias al backend.
  *(Homologa RN-ANT-003).*
* **Tipo:** UX / Comportamiento de Interfaz Frontend.

### `RN-SIT-188`: Integridad Relacional y Consulta de Frecuencias Asociadas por Modelo
* **Descripción:** Gobierna la asociación técnica y consulta en modal de las frecuencias de radiofrecuencia configuradas para cada modelo de antena:
  1. **Relación de Dominio 1 a N:** Todo modelo de antena técnica homologada puede tener asociado uno o múltiples rangos de frecuencias operativas (`modelo_antena_frecuencias`) en función de sus bandas y haces de radiación.
  2. **Consulta Aislada y Parametrizada:** Al accionar la opción "Ver Frecuencias" desde el menú contextual (`⋮`) de una fila de la grilla principal, el sistema abre la ventana modal "Tabla de frecuencias" y ejecuta una consulta filtrada estrictamente por el identificador único del modelo (`modelo_antena_id = :id`).
  3. **Paginación y Ordenamiento Interno:** La grilla modal despliega los registros de frecuencias paginados de 10 en 10, ordenados de forma ascendente por el valor de `Frecuencia Inferior`. Si el modelo no cuenta con frecuencias asociadas, se visualiza el mensaje `MSG-SIT-INF-020`.
  4. **Independencia de Navegación:** El cierre del modal mediante el botón "CERRAR" o icono de cierre no altera el estado de la tabla principal de modelos ni resetea la página actual o los filtros previamente ingresados.
  *(Homologa RN-ANT-004).*
* **Tipo:** Integridad Referencial y Consulta Relacional / Frontend y Backend.

### `RN-SIT-189`: Formato, Tratamiento de Valores Nulos y Renderizado de Ganancia Mínima en Frecuencias
* **Descripción:** Regula la precisión numérica y la representación visual de los parámetros de radiofrecuencia en la tabla modal de frecuencias:
  1. **Formato Numérico Decimal Estricto:** Los parámetros `Frecuencia Inferior` (MHz), `Frecuencia Superior` (MHz), `Ancho Haz Vertical` (°), `Ancho Haz Horizontal` (°), `Ganancia Minima dBi` (dBi) y `Ganancia Máxima dBi` (dBi) deben representarse con dos decimales (ej: `690.00`, `15.50`, `68.00`).
  2. **Tratamiento de Valores Nulos en Ganancia Mínima:** Si un rango de frecuencia no cuenta con ganancia mínima parametrizada en la base de datos (`ganancia_minima_dbi IS NULL` o no aplica según la hoja técnica del fabricante), la interfaz de usuario debe renderizar un guion plano (`-`) en lugar de representar un valor cero (`0.00`), texto `null`, `undefined` o celda vacía.
  3. **Consistencia de Rango:** La cota inferior (`frecuencia_inferior`) debe ser estrictamente menor que la cota superior (`frecuencia_superior`).
  *(Homologa RN-ANT-005).*
* **Tipo:** Regla de Formato y Presentación de Datos / UI y Backend.

### `RN-SIT-190`: Control de Acceso y Autorización RBAC para Creación de Modelos de Antenas
* **Descripción:** La habilitación del botón de acción y el procesamiento de solicitudes para crear nuevos modelos de antenas en el catálogo de Cell Inventory están sujetos a permisos explícitos de seguridad:
  1. **Roles y Perfiles Autorizados:** Todo rol o perfil que tenga asignado el permiso oficial `Crear Modelo Antenas` (código 44 en la matriz oficial de perfiles y permisos RBAC, por defecto en perfil `Administrador` o roles homologados en IAM corporativo). Aplica a cualquier usuario (personal interno o colaboradores externos [EECC] / contratistas) que cuente con dicho permiso en sus credenciales.
  2. **Permisos Requeridos:** Requiere el permiso oficial **`Crear Modelo Antenas`** presente en los claims del token de autenticación JWT.
  3. **Comportamiento en UI y Backend:** Si el usuario no cuenta con el permiso `Crear Modelo Antenas`, el botón "CREAR MODELO ANTENA" no se renderiza en la vista principal `/cell-inventory/antenna-models`. Si se intenta forzar la invocación mediante llamada API directa al endpoint `POST /api/v1/antenna-models`, el microservicio `ms-cell-inventory` rechaza la petición respondiendo con estado `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-139`.
  *(Homologa RN-ANT-000 / RBAC).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-191`: Obligatoriedad y Restricciones de Atributos Generales del Modelo de Antena
* **Descripción:** Para registrar un modelo de antena en el catálogo maestro, los tres campos de la cabecera son estrictamente mandatorios:
  1. **Nombre:** Denominación alfanumérica comercial o técnica del modelo (ej: `Antena xyz`, `AAU5356`, `ATR4518R25v06`). No se permiten valores nulos ni cadenas compuestas únicamente por espacios en blanco. Si se omite o queda en blanco al pulsar guardar, se bloquea la persistencia y se muestra en línea el mensaje `MSG-SIT-ERR-130`.
  2. **Proveedor Antena:** Identificador del fabricante o proveedor homologado. Debe seleccionarse obligatoriamente de la lista cerrada provista por el catálogo maestro (`proveedor_antenas`, 25 registros homologados: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`, etc.). Si se mantiene en el placeholder por defecto *"Selecciona una opción"*, se resalta en rojo y se muestra `MSG-SIT-ERR-131`.
  3. **Tipo Antena:** Tipología o clasificación técnica de la antena. Debe seleccionarse obligatoriamente del catálogo cerrado (`tipo_antenas`, 6 tipologías: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`). Si se omite, se resalta en rojo y se muestra `MSG-SIT-ERR-132`.
  *(Homologa RN-ANT-001).*
* **Tipo:** Validación de Formulario e Integridad de Datos / Frontend y Backend.

### `RN-SIT-192`: Cardinalidad Mínima y Comportamiento Dinámico de Frecuencias Asociadas
* **Descripción:** Regula la cardinalidad y operatividad de la sección dinámica de parámetros de radiofrecuencia:
  1. **Cardinalidad Mínima Obligatoria:** Todo modelo de antena debe contar con al menos una fila de frecuencias técnicas debidamente diligenciada (`frecuencias.length >= 1`).
  2. **Estado Inicial del Formulario:** Al abrir el modal de creación, el sistema inicializa automáticamente la grilla con exactamente una fila en blanco con sus 6 campos editables listos para captura.
  3. **Inserción Dinámica de Filas:** El usuario puede pulsar el botón secundario `AGREGAR` ubicado en la cabecera de la sección para incorporar nuevas filas editables al final de la colección, permitiendo modelar antenas multi-banda o multi-haz.
  4. **Eliminación y Poka-Yoke de Interfaz:** Cada fila dispone de un botón de acción con icono de papelera. Al accionarlo, se remueve la fila correspondiente del arreglo. Como mecanismo de prevención de errores (Poka-Yoke), si solo existe una fila en pantalla, el botón de eliminar debe deshabilitarse o bloquearse para impedir que el usuario deje el arreglo en cero elementos. Si por manipulación externa se envía una petición con arreglo vacío, el backend detiene la transacción y emite `MSG-SIT-ERR-134`.
  *(Homologa RN-ANT-002).*
* **Tipo:** Validación de Negocio y Cardinalidad Relacional / Frontend y Backend.

### `RN-SIT-193`: Formato y Precisión Numérica de Parámetros de Radiofrecuencia
* **Descripción:** Los parámetros de radiofrecuencia asociados a cada fila de frecuencia deben cumplir especificaciones numéricas rigurosas:
  1. **Campos Numéricos Obligatorios:** `Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi` y `Ganancia Máxima dBi` son mandatorios en cada fila registrada.
  2. **Tipo de Dato y Formato:** Se admiten exclusivamente valores numéricos mayores o iguales a cero, enteros o decimales con una precisión de hasta 5 decimales (ej: `12`, `15.6`, `0.12345`). El único separador decimal admitido es el punto (`.`).
  3. **Restricción de Entrada:** Se prohíben caracteres alfabéticos, comas, espacios intermedios, números negativos o símbolos especiales. Ante valores inválidos o campos vacíos al intentar guardar, la interfaz resalta el campo con borde rojo y despliega en línea el mensaje oficial `MSG-SIT-ERR-133`.
  *(Homologa RN-ANT-003).*
* **Tipo:** Validación de Tipos de Datos y Precisión Numérica / UI y Backend.

### `RN-SIT-194`: Consistencia Lógica y Validación de Límites en Rangos de Radiofrecuencia
* **Descripción:** Asegura la coherencia técnica de los rangos de operación de radiofrecuencia antes de autorizar la persistencia:
  1. **Consistencia de Rango de Frecuencia:** En cada fila, el valor de `Frecuencia Superior` debe ser estrictamente mayor que la `Frecuencia Inferior` (`frecuencia_superior > frecuencia_inferior`). Si se ingresa un valor igual o menor, el sistema detiene el proceso de guardado y emite `MSG-SIT-ERR-135`.
  2. **Consistencia de Cotas de Ganancia:** El valor de `Ganancia Máxima dBi` debe ser mayor o igual a la `Ganancia Mínima dBi` (`ganancia_maxima_dbi >= ganancia_minima_dbi`). Se permite ingresar `0` para representar ganancia no especificada o nula sin bloqueos restrictivos entre valores. En caso de discrepancia lógica estricta, se notifica el error `MSG-SIT-ERR-136`.
  3. **Bloqueo Preventivo en Frontend:** Estas reglas se evalúan mediante bloqueo preventivo en el frontend antes de disparar el submit (impidiendo enviar el formulario si hay errores) y son refrendadas obligatoriamente por el backend en la capa de servicios del microservicio.
  *(Homologa RN-ANT-004).*
* **Tipo:** Coherencia Lógica de Parámetros y Validación de Negocio / Frontend y Backend.

### `RN-SIT-195`: Unicidad de Denominación del Modelo de Antena en el Catálogo Maestro
* **Descripción:** Garantiza que no existan modelos duplicados que generen ambigüedad operativa en la asignación de antenas a celdas o en los cálculos automatizados de ingeniería de radio:
  1. **Restricción de Unicidad:** El campo `Nombre` del modelo de antena debe ser estrictamente único en la tabla `cell_inventory_db_dev.modelo_antenas`.
  2. **Normalización Previa:** La validación se evalúa aplicando eliminación de espacios periféricos (`trim()`) y comparación insensible a mayúsculas y minúsculas (`UPPER(TRIM(nombre))`).
  3. **Momento de Evaluación de Unicidad:** La validación de unicidad de nombre se evalúa exclusivamente al dar clic en el botón "GUARDAR" (evento on-submit), no de forma asíncrona en onBlur. Si el nombre ingresado ya se encuentra registrado en el catálogo, el backend aborta la operación respondiendo con código de error `HTTP 409 Conflict` y despliega la notificación `MSG-SIT-ERR-137`.
  *(Homologa RN-ANT-005).*
* **Tipo:** Integridad de Catálogo y Restricción de Unicidad / Backend Bloqueante.

### `RN-SIT-196`: Atomicidad Transaccional, Cierre Automático y Refresco de Grilla
* **Descripción:** Regula el ciclo de persistencia y la experiencia de usuario posterior a la creación de un nuevo modelo:
  1. **Atomicidad Transaccional:** La inserción de la cabecera en `modelo_antenas` y de la colección de frecuencias en `modelo_antena_frecuencias` se ejecuta dentro de un único bloque transaccional `@Transactional(rollbackFor = Exception.class)`. Si cualquiera de las inserciones falla, se ejecuta un rollback total garantizando que no queden modelos huérfanos sin frecuencias ni frecuencias sin modelo asociado.
  2. **Notificación y Cierre Automático:** Tras una persistencia confirmada por el backend (`HTTP 201 Created`), el sistema despliega una notificación Toast de éxito con el mensaje `MSG-SIT-SUC-014` (*"Modelo de antena guardado con éxito"*) y procede al cierre inmediato y automático de la ventana modal sin requerir clics adicionales.
  3. **Refresco Reactivo de Grilla:** La grilla principal de modelos de antenas (`/cell-inventory/antenna-models`) se actualiza asíncronamente en segundo plano, incorporando el nuevo registro en la primera fila de la primera página (ordenamiento cronológico `created_at DESC`), con todos sus atributos visuales listos para consulta o edición.
  4. **Tolerancia a Fallos:** En caso de falla transaccional o error de comunicación, el modal permanece abierto preservando íntegramente los datos y frecuencias capturadas, desplegando el mensaje de error `MSG-SIT-ERR-138` para permitir al usuario corregir o reintentar sin pérdida de información.
  *(Homologa RN-ANT-006).*
* **Tipo:** Transaccionalidad Backend y Reactividad UX / Frontend y Backend.

### `RN-SIT-197`: Control de Acceso y Autorización RBAC para Edición de Modelos de Antenas
* **Descripción:** La acción de modificar atributos de modelos de antenas y sus frecuencias técnicas está sujeta a control de acceso granular de seguridad:
  1. **Roles Autorizados:** `DESPLIEGUE_MOVIL_GESTOR`, `SOPORTE | Administrador` y administradores de ingeniería de red.
  2. **Permisos Requeridos:** Requiere el claim o permiso explícito `Editar modelo antena` (o `Editar Modelo Antenas`) y `Visualizar Modelo Antenas` en el token JWT.
  3. **Comportamiento en UI y Backend:** Si el usuario no cuenta con el permiso `Editar modelo antena`, la opción "Editar modelo antena" dentro del menú contextual de acciones (`⋮`) de la grilla no se renderiza o se muestra deshabilitada. Si se intenta invocar directamente el endpoint REST de actualización (`PUT /api/v1/antenna-models/{id}`), el backend rechaza la petición respondiendo con estado `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-140`.
  *(Homologa RN-ANT-000 / RBAC).*
* **Tipo:** Seguridad y Control de Acceso RBAC / Bloqueante.

### `RN-SIT-198`: Precarga de Datos Existentes y Comportamiento del Drawer/Modal de Edición
* **Descripción:** Regula la recuperación y precarga de los atributos vigentes del modelo de antena seleccionado:
  1. **Apertura de Panel de Edición:** Al seleccionar la opción "Editar modelo antena" en la columna Acción, el sistema abre el modal o drawer lateral titulado `EDITAR MODELO DE ANTENA` con botón de cierre `✕` en la esquina superior derecha.
  2. **Precarga de Atributos Generales:** El formulario carga automáticamente los datos vigentes del modelo:
     - `Nombre`: Texto comercial/técnico actual (ej: "Antena xyz").
     - `Proveedor`: Valor actualmente seleccionado en la lista desplegable (ej: "HUAWEI", "ANDREW").
     - `Tipo`: Tipología técnica actualmente seleccionada (ej: "SECTORIAL X/Y/Z").
  3. **Precarga de Matriz de Frecuencias:** Se consultan y renderizan en pantalla todas las filas de frecuencias asociadas al modelo (`modelo_antena_frecuencias`), desplegando sus 6 parámetros técnicos numéricos (Frecuencia Inferior, Frecuencia Superior, Ancho Haz Vertical, Ancho Haz Horizontal, Ganancia Mínima dBi, Ganancia Máxima dBi).
  4. **Control de Existencia:** Si el modelo especificado por identificador no existe en la base de datos o fue eliminado por una operación concurrente, el backend retorna `HTTP 404 Not Found` y se despliega `MSG-SIT-ERR-141`.
* **Tipo:** Comportamiento Funcional y Carga de Datos / Frontend y Backend.

### `RN-SIT-199`: Obligatoriedad y Validación de Atributos Generales en Edición
* **Descripción:** Los datos principales del modelo de antena deben mantenerse consistentes durante cualquier modificación:
  1. **Campos Mandatorios:** `Nombre`, `Proveedor` y `Tipo` son estrictamente obligatorios y no admiten valores nulos ni cadenas vacías.
  2. **Validación de Nombre:** Si el usuario vacía el campo de texto `Nombre`, el control se bordea en color rojo y despliega en línea el mensaje `MSG-SIT-ERR-130` (*"El nombre es requerido"*).
  3. **Validación de Proveedor:** Si se anula la selección del catálogo de proveedores, el control se resalta en rojo con el mensaje `MSG-SIT-ERR-131` (*"El proveedor es requerido"*).
  4. **Validación de Tipo:** Si se anula la selección del tipo de antena, el control se resalta en rojo con el mensaje `MSG-SIT-ERR-132` (*"El tipo es requerido"*).
  *(Homologa RN-ANT-001).*
* **Tipo:** Validación de Formulario e Integridad de Datos / Frontend y Backend.

### `RN-SIT-200`: Cardinalidad Mínima y Reconciliación Dinámica de Frecuencias
* **Descripción:** Regula la gestión de la colección de frecuencias técnicas asociadas al modelo durante el flujo de edición:
  1. **Cardinalidad Mínima Obligatoria:** Todo modelo debe conservar al menos un rango de frecuencia registrado (`frecuencias.length >= 1`). No se permite guardar con cero frecuencias.
  2. **Edición en Línea:** El usuario puede modificar los valores numéricos de cualquiera de las filas de frecuencias precargadas.
  3. **Adición Dinámica de Filas:** Al presionar el botón secundario `AGREGAR` (a la derecha de la sección Frecuencias), se inserta una nueva fila editable al final del arreglo con los 6 campos numéricos vacíos.
  4. **Eliminación y Poka-Yoke:** Cada fila cuenta con un botón de eliminación (ícono de papelera). Si solo queda una fila en pantalla, el botón de eliminar debe deshabilitarse para impedir que el usuario deje el arreglo vacío. Si se fuerza el envío con cero frecuencias, el sistema rechaza la transacción con `MSG-SIT-ERR-134`.
  *(Homologa RN-ANT-002).*
* **Tipo:** Validación de Negocio y Cardinalidad Relacional / Frontend y Backend.

### `RN-SIT-201`: Formato y Precisión Numérica de Parámetros de Radiofrecuencia en Edición
* **Descripción:** Asegura que todos los parámetros de radiofrecuencia modificados o agregados cumplan los estándares de ingeniería:
  1. **Campos Numéricos Mandatorios:** En cada fila, los 6 parámetros (`Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima dBi`, `Ganancia Máxima dBi`) son obligatorios.
  2. **Tipo de Dato y Formato:** Se admiten exclusivamente valores numéricos enteros o decimales con precisión de hasta 5 decimales, mayores o iguales a cero, con el punto (`.`) como único separador decimal válido.
  3. **Detección de Error:** Si en cualquier fila se ingresa un valor no numérico, vacío o incompleto al intentar guardar, el campo correspondiente se resalta con borde rojo y se despliega en línea el mensaje oficial `MSG-SIT-ERR-133` (*"Ingrese un valor numérico válido"*).
  *(Homologa RN-ANT-003).*
* **Tipo:** Validación de Formatos y Tipos de Datos / UI y Backend.

### `RN-SIT-202`: Consistencia Lógica y Validación de Límites en Rangos de Radiofrecuencia
* **Descripción:** Garantiza la viabilidad técnica y física de las modificaciones en los rangos de radiofrecuencia:
  1. **Consistencia de Banda de Frecuencia:** En cada fila de frecuencia (tanto existente como agregada), el valor de `Frecuencia Superior` debe ser estrictamente mayor que el de `Frecuencia Inferior` (`frecuencia_superior > frecuencia_inferior`). Ante incumplimiento, se detiene la persistencia y se emite `MSG-SIT-ERR-135`.
  2. **Consistencia de Cotas de Ganancia:** El valor de `Ganancia Máxima dBi` debe ser mayor o igual a la `Ganancia Mínima dBi` (`ganancia_maxima_dbi >= ganancia_minima_dbi`). Se permite ingresar valor `0` para indicar ganancia no especificada o nula. Ante discrepancia lógica, se emite `MSG-SIT-ERR-136`.
  3. **Momento de Validación On-Submit:** Las validaciones de consistencia de rangos y obligatoriedad se evalúan en el cliente al presionar el botón "GUARDAR" (on-submit, no en onBlur) y se refrendan obligatoriamente en la capa de servicios backend.
  *(Homologa RN-ANT-004).*
* **Tipo:** Coherencia Lógica de Parámetros y Validación de Negocio / Frontend y Backend.

### `RN-SIT-203`: Unicidad de Denominación de Modelo en Modificación (Exclusión de Registro Propio)
* **Descripción:** Asegura que la edición del nombre del modelo no genere colisiones en el catálogo maestro:
  1. **Evaluación de Unicidad con Exclusión:** El `Nombre` modificado debe ser único en la tabla `cell_inventory_db_dev.modelo_antenas`, excluyendo expresamente de la validación el identificador propio del registro en edición (`WHERE UPPER(TRIM(nombre)) = UPPER(TRIM(:nombre)) AND id != :idActual`).
  2. **Conservación de Denominación:** Si el usuario no altera el nombre original del modelo, la operación no dispara conflicto de duplicidad y continúa normalmente.
  3. **Momento de Evaluación de Unicidad:** La validación de unicidad de nombre se evalúa exclusivamente al dar clic en el botón "GUARDAR" (evento on-submit), no en onBlur. Si el nombre ingresado coincide con otro modelo preexistente en la base de datos, el backend responde `HTTP 409 Conflict` y despliega la notificación `MSG-SIT-ERR-137`.
  *(Homologa RN-ANT-005).*
* **Tipo:** Integridad de Catálogo y Restricción de Unicidad / Backend Bloqueante.

### `RN-SIT-204`: Integridad Referencial y Restricciones frente a Celdas Operativas Vinculadas
* **Descripción:** Gobierna las restricciones de actualización cuando el modelo de antena modificado se encuentra vinculado a celdas operativas activas en el inventario celular:
  1. **Actualización de Información General:** La modificación de `Nombre`, `Proveedor` o `Tipo` de antena es permitida y se propaga en cascada informativa a las referencias de celdas sin alterar sus enlaces de radiofrecuencia.
  2. **Impacto de Modificación de Frecuencias:** Cualquier reajuste en los valores de haz vertical/horizontal o ganancias de una frecuencia vinculada impacta en los cálculos teóricos de cobertura y PIRE (`CalcularGananciaAntena` y `CalcularAmplitudBeam`) en las celdas asignadas.
  3. **Verificación de Uso en Botón Papelera y Desbloqueo por Reasignación:** La verificación de uso de la frecuencia se ejecuta en caliente al presionar el ícono de papelera (eliminar frecuencia). Si la frecuencia está asignada a celdas operativas activas, el sistema bloquea su eliminación emitiendo `MSG-SIT-ERR-142`. No obstante, la eliminación queda habilitada previa reasignación de dichas celdas a otra banda o modelo en el inventario celular; una vez desvinculadas las celdas, se permite la supresión de la frecuencia.
  *(Homologa RN-ANT-006).*
* **Tipo:** Integridad Referencial y Consistencia Operativa / Backend Bloqueante.

### `RN-SIT-205`: Atomicidad Transaccional de la Actualización, Cierre Automático y Refresco de Grilla
* **Descripción:** Regula la persistencia transaccional y la experiencia de usuario tras la edición del modelo:
  1. **Atomicidad Transaccional:** La actualización de la cabecera del modelo en `modelo_antenas` y la reconciliación integral de sus frecuencias (actualización de existentes, inserción de nuevas filas añadidas mediante `AGREGAR` y baja/eliminación de filas removidas) se ejecuta bajo una única transacción de base de datos `@Transactional(rollbackFor = Exception.class)`. Ante cualquier fallo, se ejecuta un rollback total garantizando la consistencia de los datos.
  2. **Notificación de Éxito:** Al confirmarse la persistencia por el backend (`HTTP 200 OK`), el sistema despliega una notificación toast o modal de éxito con el mensaje oficial `MSG-SIT-SUC-015` (*"El modelo de antena ha sido actualizado correctamente."*).
  3. **Cierre Automático y Refresco de Grilla:** El modal o drawer de edición se cierra automáticamente y la grilla principal de `Modelo Antenas` se refresca en segundo plano reflejando de inmediato los cambios aplicados en la fila correspondiente, preservando la página y filtros de navegación del usuario.
  4. **Tolerancia a Fallos:** En caso de error de red o fallo de base de datos, el modal permanece abierto preservando los datos modificados para que el usuario pueda corregir o reintentar, notificando el error `MSG-SIT-ERR-143` (*"Ocurrió un error al actualizar el modelo de antena. Intente nuevamente."*).
  *(Homologa RN-ANT-007).*
* **Tipo:** Transaccionalidad Backend y Reactividad UX / Frontend y Backend.

## Reglas de Catálogo de Controladores (Cell Inventory)

### `RN-SIT-206`: Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)
* **Descripción:** El acceso a la vista, navegación y acciones operativas sobre el catálogo maestro de controladores de red móvil se rige por un esquema de autorización granular basado en roles (RBAC) y claims JWT:
  1. **Permiso de Lectura y Visualización:** Para acceder a la ruta `/cell-inventory/controllers` y visualizar la grilla de controladores, el usuario debe contar con un rol autorizado (`DESPLIEGUE_MOVIL_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `SOPORTE | Administrador`) y la capacidad funcional `Visualizar controladores` (o capacidad homóloga `cell-catalogos-rf`). En caso de carecer de este permiso, el sistema deniega el acceso con `HTTP 403 Forbidden` y despliega la notificación `MSG-SIT-ERR-144`.
  2. **Permiso de Creación de Controladores:** El botón primario de cabecera `CREAR CONTROLADOR` solo se renderiza si el usuario posee asignado el permiso explícito `Crear controladores` (ID permiso legacy: `119`). Si el usuario no tiene dicha capacidad, el botón se oculta de la interfaz. Si se intenta forzar la acción por endpoint directo, el backend responde `HTTP 403 Forbidden` con `MSG-SIT-ERR-145`.
  3. **Permiso de Edición de Controladores:** La opción `Editar controlador` dentro del menú contextual de fila (`⋮`) solo se despliega activa y visible si el usuario cuenta con el permiso `Editar controladores` (ID permiso legacy: `118`). En caso de no contar con el permiso, la opción se oculta o deshabilita en el menú emergente. Si se invoca el endpoint directo de edición sin autorización, el backend bloquea la petición con `HTTP 403 Forbidden` y emite `MSG-SIT-ERR-146`.
  *(Homologa RN-CTRL-001).*
* **Tipo:** Seguridad, Autorización RBAC y Visibilidad de Controles / Frontend y Backend.

### `RN-SIT-207`: Criterio de Búsqueda y Filtrado Parcial de Controladores
* **Descripción:** Gobierna la lógica de consulta y filtrado de la grilla de controladores a través del campo de búsqueda de cabecera:
  1. **Coincidencia Parcial e Insensible a Mayúsculas/Minúsculas:** El término ingresado en el campo `Nombre` se evalúa mediante coincidencia parcial (operador SQL `ILIKE '%' || TRIM(:nombre) || '%'`), permitiendo localizar controladores tanto por coincidencia exacta (ej: `BSC05HLV`, `RNC21HTR`) como por prefijos tecnológicos o regionales (ej: `BSC`, `RNC`, `HLV`, `HAR`, `HSI`).
  2. **Normalización y Sanitización:** El sistema ejecuta automáticamente el saneamiento de la cadena eliminando espacios en blanco al inicio y al final (`trim`). Si se ingresan caracteres especiales no autorizados o patrones susceptibles a inyección SQL, el sistema rechaza la petición con `MSG-SIT-ERR-148`.
  3. **Consulta Sin Filtros (Reset Implícito):** Si el campo `Nombre` se encuentra vacío o solo contiene espacios al pulsar el botón `FILTRAR`, el backend ejecuta la consulta global del catálogo sin cláusulas restrictivas de nombre, retornando el inventario completo consolidado.
  4. **Reinicio de Paginación:** Cada ejecución exitosa del filtrado restablece de forma obligatoria el puntero de navegación a la página 1 (`currentPage = 1`).
  5. **Comportamiento ante Búsqueda Vacía:** Si la consulta con filtro aplicado no arroja ninguna coincidencia, el cuerpo de la grilla reemplaza las filas por el mensaje informativo central `MSG-SIT-INF-021` (*"No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado."*), deshabilitando la navegación de páginas y mostrando `Total 0`.
  6. **Disparo Exclusivo por Botón:** La acción de búsqueda requiere presionar obligatoriamente el botón "FILTRAR". La pulsación de la tecla `Enter` en el input de texto no dispara el filtrado de forma automática.
  *(Homologa RN-CTRL-002).*
* **Tipo:** Lógica de Consulta, Filtrado y Feedback UX / Frontend y Backend.

### `RN-SIT-208`: Paginación Estándar y Conteo Consolidado de Controladores
* **Descripción:** Establece los parámetros de paginación y optimización de rendimiento para la consulta del catálogo de controladores:
  1. **Tamaño de Página Fijo:** La grilla opera con un tamaño de página estándar de 10 registros por vista (`pageSize = 10`), garantizando tiempos de carga óptimos y renderizado liviano.
  2. **Resolución en Base de Datos:** La paginación se delega obligatoriamente al motor de base de datos relacional mediante cláusulas `LIMIT 10 OFFSET :offset`, donde `offset = (pagina - 1) * 10`. Está terminantemente prohibido traer todo el dataset a memoria del cliente para paginar en frontend.
  3. **Conteo Total Consolidado:** La respuesta del servicio backend retorna obligatoriamente la lista de 10 registros correspondientes a la página solicitada junto con el total consolidado de coincidencias (`totalCount`), permitiendo al componente visual calcular el total de páginas (`totalPages = ceil(totalCount / 10)`) y desplegar la etiqueta informativa inferior (ej: `Total 181`).
  4. **Controles de Navegación y Estados Límite:**
     - El botón de retroceso (`←`) se deshabilita si el usuario se encuentra en la página 1.
     - El botón de avance (`→`) se deshabilita si el usuario se encuentra en la última página.
     - Se soportan saltos directos a páginas numéricas intermedias y a la última página mediante elipsis (`...`).
  5. **Manejo de Estados de Carga y Errores:** Durante la recuperación de datos, la tabla despliega un indicador visual o skeleton (`MSG-SIT-INF-022`). Si el servicio backend falla o excede el tiempo de respuesta, se cancela la carga y se despliega `MSG-SIT-ERR-147`.
  *(Homologa RN-CTRL-003).*
* **Tipo:** Paginación, Rendimiento y UX / Frontend y Backend.

### `RN-SIT-209`: Ordenamiento Predeterminado por Nombre de Controlador
* **Descripción:** Asegura la predictibilidad y estabilidad del listado durante la navegación entre páginas:
  1. **Criterio de Ordenamiento Base:** La consulta del catálogo de controladores se ejecuta por defecto con ordenamiento alfabético ascendente sobre la denominación técnica del equipo (`ORDER BY c.nombre ASC`).
  2. **Estabilidad Paginada:** El ordenamiento lexicográfico ascendente garantiza que el particionamiento de datos entre páginas sea determinista, evitando que un mismo controlador se repita o se omita al transicionar entre páginas.
  3. **Encabezados Estáticos:** La columna "Nombre" presenta encabezado estático sin ordenamiento dinámico (sort) al hacer clic.
  *(Homologa RN-CTRL-004).*
* **Tipo:** Ordenamiento e Integridad de Consulta / Backend.

### `RN-SIT-210`: Integridad de Catálogo y Consulta Exclusiva de Controladores Activos
* **Descripción:** Preserva la consistencia operativa del inventario celular garantizando que solo equipos vigentes sean consultables y asignables:
  1. **Filtrado Lógico de Estado Activo:** La consulta a la tabla maestra de controladores incluye obligatoriamente la condición de vigencia lógica activa (`WHERE c.estado = 'ACTIVO'` o equivalente en el modelo de datos de Sites Inventory).
  2. **Exclusión de Equipos Obsoletos:** Los controladores que hayan sido descontinuados, apagados físicamente o marcados como inactivos quedan automáticamente excluidos de la vista de listado, impidiendo que sean seleccionados para nuevas asignaciones de celdas o sectores celulares en el submódulo Cell Inventory.
  *(Homologa RN-CTRL-005).*
* **Tipo:** Integridad de Datos y Regla de Negocio / Backend.

### `RN-SIT-211`: Comportamiento del Menú Contextual de Fila y Cierre Automático (Click-Outside)
* **Descripción:** Define la ergonomía y control de estados de la interfaz de usuario para el botón de acciones por registro:
  1. **Despliegue Contextual:** Al hacer clic en el botón de tres puntos verticales (`⋮`) de la columna `Acción`, se abre un popover flotante posicionado relativo a la fila seleccionada, conteniendo las opciones habilitadas según los privilegios del usuario (`RN-SIT-206`).
  2. **Cierre Automático por Clic Externo (Click-Outside):** Si el usuario hace clic en cualquier área fuera del popover abierto o pulsa la tecla `Escape`, el menú contextual debe cerrarse inmediatamente sin disparar ninguna acción.
  3. **Exclusividad de Menú Abierto:** Solo puede existir un único menú contextual abierto simultáneamente en toda la grilla. Si el usuario hace clic en el botón de acciones de otra fila, el menú previo se cierra automáticamente y se abre el correspondiente a la nueva fila seleccionada.
  *(Homologa RN-CTRL-006).*
* **Tipo:** Comportamiento de Interfaz de Usuario (UX) / Frontend.


### `RN-SIT-212`: Obligatoriedad y Limpieza del Nombre de Controlador en Creación
* **Descripción:** Ninguna fila enviada al guardar en el modal de creación puede tener el campo `Nombre controlador` vacío o compuesto únicamente por espacios en blanco:
  1. **Limpieza Previa (Trim):** El sistema aplica automáticamente la eliminación de espacios en blanco al inicio y al final de la cadena de texto (`trim`).
  2. **Validación Preventiva y Bloqueo:** Si el usuario intenta presionar `GUARDAR` existiendo una o más filas vacías o con espacios en blanco, el sistema detiene el submit, resalta el campo afectado en estado de error visual y despliega el mensaje de validación `MSG-SIT-ERR-149` (*"El nombre del controlador es obligatorio."*).
  *(Homologa RN-CTRL-001).*
* **Tipo:** Validación de Formulario y Backend Bloqueante / Frontend y Backend.

### `RN-SIT-213`: Cardinalidad Mínima, Límite de Lote y Gestión Dinámica de Filas en Modal
* **Descripción:** Regula el comportamiento del listado dinámico de controladores dentro de la ventana modal:
  1. **Estado Inicial:** Al abrir el modal `CREAR CONTROLADOR(ES)`, se inicializa con una única fila editable vacía (`controladores.length = 1`).
  2. **Adición Dinámica de Filas y Tope Máximo (Bulk Limit):** Al presionar el botón secundario `AGREGAR`, el sistema inserta una nueva fila editable con su respectivo campo de texto y botón de eliminación, posicionándola al final de la lista. Se establece un límite máximo de **50 filas por lote / transacción** (`controladores.length <= 50`); al alcanzar las 50 filas, el botón `AGREGAR` se deshabilita preventivamente en frontend.
  3. **Eliminación / Descarte de Filas:** Al hacer clic en el botón con ícono de papelera de una fila específica existiendo 2 o más filas en pantalla, dicha fila se remueve inmediatamente del listado en memoria del formulario sin alterar los valores ingresados en las demás filas.
  4. **Comportamiento de Papelera en Fila Única:** Si solo existe una fila en pantalla (`controladores.length == 1`), el botón con ícono de papelera permanece habilitado y al presionarlo **limpia el texto del input** dejándolo en blanco (en lugar de eliminar la fila o no realizar acción).
  5. **Cierre Directo y Descarte:** Si el usuario pulsa el botón de cierre en cruz (`✕`) o hace clic fuera del modal (backdrop) existiendo texto digitado en los campos, la ventana modal se cierra de forma directa descartando los cambios sin requerir diálogo interactivo de confirmación (`MSG-SIT-CNF-008` queda descartado por definición funcional).
  6. **Cardinalidad Mínima:** Para procesar la persistencia atómica, debe existir al menos un controlador válido diligenciado (`controladores.length >= 1`).
  *(Homologa RN-CTRL-002).*
* **Tipo:** Comportamiento de Interfaz (UX) y Validación Funcional / Frontend.

### `RN-SIT-214`: Unicidad Intra-Petición de Controladores en el Modal
* **Descripción:** Previene la duplicidad de registros dentro del mismo lote antes de enviar la solicitud a la capa de persistencia:
  1. **Validación Preventiva en Cliente:** Al presionar el botón `GUARDAR`, el frontend compara los nombres normalizados (`toUpperCase().trim()`) de todas las filas activas en el modal.
  2. **Detección de Colisiones:** Si se identifican dos o más filas con el mismo nombre, el sistema cancela el envío, resalta los inputs duplicados y emite el mensaje de validación `MSG-SIT-ERR-150` (*"No puede ingresar nombres de controladores duplicados en el mismo registro."*).
  *(Homologa RN-CTRL-003).*
* **Tipo:** Validación Preventiva de Negocio / Frontend.

### `RN-SIT-215`: Unicidad Global en Catálogo Maestro de Controladores
* **Descripción:** Garantiza que no existan colisiones de nombres con controladores previamente registrados en la base de datos de Cell Inventory:
  1. **Insensibilidad a Mayúsculas/Minúsculas:** La unicidad del nombre del controlador se valida en backend de forma estricta e insensible a mayúsculas y minúsculas (case-insensitive) aplicando limpieza de espacios extremos (`LOWER(TRIM(nombre)) = LOWER(TRIM(:nombre))`).
  2. **Rechazo por Duplicado Preexistente:** Si cualquiera de los controladores ingresados ya existe en la tabla de controladores (incluso si está inactivo), el backend rechaza la persistencia con código `HTTP 409 Conflict` o `HTTP 422 Unprocessable Entity` y retorna el mensaje oficial `MSG-SIT-ERR-151` (*"El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema."*).
  *(Homologa RN-CTRL-004).*
* **Tipo:** Integridad de Datos y Validación Backend Bloqueante / Backend.

### `RN-SIT-216`: Restricciones de Formato, Longitud y Sanitización de Nombres de Controladores
* **Descripción:** Define las restricciones técnicas y sintácticas para la nomenclatura de controladores:
  1. **Longitud Máxima:** La denominación del controlador admite un máximo de 50 caracteres (`VARCHAR(50)`).
  2. **Estructura Estándar de Nomenclatura:** Los controladores responden convencionalmente a códigos de equipamiento móvil y nodo (ej: prefijos `BSC` para GSM/2G, `RNC` para UMTS/3G, `BE` o nomenclaturas zonales como `BSC05HLV`, `RNC21HTR`, `RNCAQP01`).
  3. **Juego de Caracteres Permitidos:** Se admiten caracteres alfanuméricos, espacios, guiones medios (`-`), guiones bajos (`_`) y barras (`/`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `BSC/01`, `Controlador prueba 1`). Se sanitiza obligatoriamente contra secuencias de inyección SQL, etiquetas HTML o comillas no autorizadas. Si el valor ingresado excede los 50 caracteres o contiene caracteres inválidos, se emite `MSG-SIT-ERR-153` (*"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."*).
  *(Homologa RN-CTRL-005 y RN-CTRL-012).*
* **Tipo:** Regla Técnica de Formato y Seguridad / Frontend y Backend.

### `RN-SIT-217`: Atomicidad Transaccional, Auditoría de Usuario, Notificación y Refresco Reactivo
* **Descripción:** Gobierna la transacción de inserción en base de datos y la reactividad de la interfaz tras el guardado:
  1. **Persistencia Atómica (All-or-Nothing):** La creación de múltiples controladores ingresados en el modal se procesa bajo una única transacción de base de datos relacional `@Transactional(rollbackFor = Exception.class)`. Si cualquiera de los controladores falla en validación de integridad o base de datos, se aborta la transacción completa y no se persiste ningún registro.
  2. **Auditoría de Creación y Trazabilidad de Usuario:** Durante la persistencia en la base de datos relacional (`cat_controladores`), el backend extrae el identificador o username del usuario autenticado a partir del token JWT de sesión y lo persiste en el campo de auditoría `created_by`, junto con la marca de tiempo `created_at` (`CURRENT_TIMESTAMP`).
  3. **Notificación Flotante de Éxito:** Ante respuesta satisfactoria del backend (`HTTP 201 Created` o `HTTP 200 OK`), se despliega en la parte superior central una notificación toast con fondo blanco, bordes verdes y check circular verde con el mensaje oficial `MSG-SIT-SUC-016` (*"Controlador(es) guardado exitosamente"*).
  4. **Cierre Automático y Limpieza de Estado:** El modal de creación se cierra automáticamente y reinicia su estado a una única fila en blanco.
  5. **Refresco Reactivo de Grilla:** La tabla principal de controladores se actualiza inmediatamente en segundo plano, incorporando los nuevos controladores creados en la parte superior de la lista y recalculando el total general de registros (ej: incrementando de 181 a 183 registros).
  6. **Manejo de Errores Inesperados:** Si ocurre una excepción interna de base de datos o fallo de red, el modal permanece abierto preservando los datos digitados para evitar pérdida de trabajo y se despliega `MSG-SIT-ERR-152` (*"Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente."*).
  *(Homologa RN-CTRL-006 y RN-CTRL-007).*
* **Tipo:** Transaccionalidad Backend y Reactividad UX / Frontend y Backend.

### `RN-SIT-218`: Obligatoriedad y Limpieza del Nombre de Controlador en Edición
* **Descripción:** Gobierna la validación de presencia y saneamiento del campo `Nombre controlador` (identificador en formulario: `controladores.0.txtcontrolador`) dentro del modal interactivo `Editar controlador`:
  1. **Obligatoriedad Mandatoria:** El campo no puede ser nulo, quedar vacío ni componerse exclusivamente por espacios en blanco.
  2. **Saneamiento Automático (Trim):** El sistema aplica automáticamente la eliminación de espacios en blanco al inicio y al final de la cadena de texto (`trim`).
  3. **Bloqueo Preventivo y Validación Visual:** Si el usuario borra el contenido e intenta hacer clic en `Guardar` con el campo vacío o con solo espacios, se bloquea la solicitud antes de disparar la petición a la API, el input se resalta en estado de error visual y se despliega el mensaje de validación en línea `MSG-SIT-ERR-149` (*"El nombre del controlador es obligatorio."*).
  4. **Cierre Directo y Descarte sin Confirmación:** Si el usuario pulsa el botón de cierre en cruz (`✕`), la tecla `Escape` o hace clic fuera del modal (*click-outside*), la ventana modal se cierra de forma directa descartando cualquier modificación no guardada sin solicitar diálogo interactivo de confirmación (`MSG-SIT-CNF-009` queda formalmente descartado por definición funcional).
  *(Homologa RN-CTRL-010).*
* **Tipo:** Validación de Formulario y Backend Bloqueante / Frontend y Backend.

### `RN-SIT-219`: Validación de Unicidad en Modificación Excluyendo Registro Propio
* **Descripción:** Asegura que la denominación modificada del controlador no genere duplicidad ni colisión en el catálogo maestro:
  1. **Exclusión del Identificador Propio:** La validación de unicidad en base de datos comprueba que no exista otro registro en el catálogo con el mismo nombre, excluyendo expresamente el identificador propio del controlador en edición (`WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(:nuevoNombre)) AND id_controlador <> :idControlador`).
  2. **Insensibilidad a Mayúsculas/Minúsculas (Case-Insensitive):** La evaluación es insensible a mayúsculas y minúsculas y normaliza espacios en blanco externos.
  3. **Tolerancia a Sin Cambios (No-Op de Unicidad):** Si el usuario abre el modal de edición y presiona `Guardar` manteniendo el mismo nombre original (o modificando únicamente espacios externos que son saneados con trim), la validación no genera falso positivo por duplicidad y permite la operación de guardado.
  4. **Momento de Evaluación On-Submit:** La validación de duplicidad contra la base de datos se evalúa exclusivamente al hacer clic en el botón `Guardar` (evento on-submit), no requiriéndose validación asíncrona preventiva en tiempo real ni debounce al desenfocar (*onBlur*) el input.
  5. **Rechazo por Colisión con Tercero:** Si el nuevo nombre coincide con el de otro controlador existente en el catálogo, la operación se bloquea en backend con código `HTTP 409 Conflict` (o `HTTP 422 Unprocessable Entity`) y se emite el mensaje de error oficial `MSG-SIT-ERR-151` (*"Ya existe un controlador registrado con el nombre '{nombre_controlador}'."*).
  *(Homologa RN-CTRL-011).*
* **Tipo:** Integridad de Datos y Validación Backend Bloqueante / Backend.

### `RN-SIT-220`: Integridad Referencial y Preservación de Clave Primaria en Edición
* **Descripción:** Garantiza la estabilidad relacional de todo el inventario de radiofrecuencia celular ante modificaciones nominales:
  1. **Inmutabilidad de la Clave Primaria:** La operación de edición actualiza estrictamente el atributo descriptivo `nombre` del controlador en la tabla maestra, permaneciendo estrictamente inalterable la clave primaria (`id_controlador` / `id_controller`).
  2. **Preservación de Vínculos Relacionales (FK):** Todas las relaciones de clave foránea existentes hacia las tablas de celdas (`cell_inventory`), sectores, portadoras, frecuencias y estaciones base vinculadas al controlador permanecen intactas, garantizando que ninguna celda pierda su asociación topológica.
  3. **Propagación Relacional Inmediata:** Toda consulta, reporte, ficha técnica o proceso batch que consuma el catálogo de controladores reflejará la nueva denominación de forma inmediata a través del vínculo relacional, sin requerir migraciones de datos o scripts de sincronización masiva.
  *(Homologa RN-CTRL-013).*
* **Tipo:** Integridad Referencial y Modelo de Datos / Backend.

### `RN-SIT-221`: Persistencia, Cierre Automático y Refresco Reactivo de Fila en Edición
* **Descripción:** Define el ciclo de vida del modal de edición, feedback visual y la sincronización reactiva de la grilla principal:
  1. **Feedback Visual de Procesamiento:** Al presionar el botón `Guardar`, el botón entra en estado deshabilitado mostrando un indicador de procesamiento (spinner) o etiqueta transitoria `MSG-SIT-INF-023` (*"Cargando..."*), previniendo envíos duplicados por doble clic.
  2. **Auditoría de Modificación:** Durante la persistencia en `cat_controladores`, el backend registra la marca temporal `updated_at` (`CURRENT_TIMESTAMP`) y extrae el identificador o username del usuario autenticado desde el token JWT para persistirlo en el atributo `updated_by`.
  3. **Notificación Flotante de Éxito:** Al recibir confirmación satisfactoria del backend (`HTTP 200 OK`), se despliega una notificación flotante tipo toast en la cabecera superior central con el mensaje oficial `MSG-SIT-SUC-017` (*"Controlador guardado exitosamente"*).
  4. **Cierre Automático del Modal:** La ventana modal `Editar controlador` se cierra inmediatamente de forma automática sin requerir intervención adicional del usuario.
  5. **Refresco Reactivo de Fila (Sin Recarga Total):** El estado local de la grilla en el frontend actualiza puntualmente el registro intervenido en memoria, reflejando el nuevo nombre en la columna `Nombre` de la fila correspondiente sin recargar la página completa (`window.location.reload()` prohibido) y manteniendo la posición de paginación actual intacta.
  6. **Manejo de Errores y Preservación de Datos:** Si la persistencia falla por error de red o backend (`HTTP 500`), el modal permanece abierto preservando el texto modificado por el usuario, el botón se rehabilita y se despliega la notificación de error `MSG-SIT-ERR-154` (*"Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente."*).
  *(Homologa RN-CTRL-015).*
* **Tipo:** Comportamiento Funcional (UX), Reactividad y Manejo de Errores / Frontend y Backend.

### `RN-SIT-222`: Nomenclatura y Correlativo Secuencial de Código de Celda
* **Descripción:** Al crearse una celda en el sistema (tanto por alta masiva como por registro individual), el backend genera automáticamente un identificador único denominado código de celda. La nomenclatura responde a un correlativo global estricto bajo el formato `C00000000X`, compuesto por el prefijo literal `C` en mayúscula seguido de un número correlativo secuencial de 9 dígitos con relleno de ceros a la izquierda. Este correlativo es de ámbito global e independiente del Código Único de sitio asociado o configurado, habiendo iniciado históricamente desde `C000000001` hasta `C000193381`; la próxima celda que se registre en el sistema será unívocamente `C000193382`.
* **Tipo:** Generación de Identificador Único / Autonumérico Backend.

### `RN-SIT-223`: Asignación Automática por Defecto de Estado de Servicio en Alta Masiva
* **Descripción:** En la creación y alta masiva de celdas de telefonía móvil, el campo Estado de Servicio no forma parte de las columnas de la plantilla de importación. El motor transaccional asigna automáticamente a toda nueva celda persistida el estado operativo `"En servicio"`. Si se requiere modificar el estado de servicio a otro valor del catálogo maestro (ej: `"Desmontado"`, `"En Proyecto"`), dicha actualización debe gestionarse con posterioridad a través del botón de acción `"Editar celda"` en el inventario individual o mediante el proceso masivo en la opción `"Editar celdas: Estado Servicio y Fecha Creación"`.
* **Tipo:** Inicialización de Atributo de Ciclo de Vida / Backend.

### `RN-SIT-224`: Política Permisiva de Duplicidad de Configuración de Celda (As-Is)
* **Descripción:** En el proceso de validación y persistencia de celdas en el sistema As-Is, se permite registrar celdas que compartan la misma combinación técnica de atributos (`Sector Físico`, `Banda Frecuencia`, `Tecnología` y `Código Único`). El motor de validación no emite advertencias, errores ni alertas de duplicidad para esta casuística, procediendo con la creación y asignación de un nuevo código de celda correlativo independiente para cada registro válido.
* **Tipo:** Regla de Negocio y Validación Permisiva / Backend.

### `RN-SIT-225`: Reasignación de Sitio / Código Único en Edición de Celda
* **Descripción:** En la edición masiva de celdas (y en la edición individual), el sistema permite modificar el `Código Único` asociado a una celda existente. El usuario puede informar un `Código Único` distinto al actual, ante lo cual el backend valida que el nuevo identificador exista activamente en el catálogo de sitios y reasigna formalmente la celda al nuevo sitio de infraestructura física.
* **Tipo:** Regla de Negocio / Integridad Referencial y Reasignación.

### `RN-SIT-226`: Alcance de Reporte de Exportación y Auditoría en Mantenimiento
* **Descripción:** La exportación generada desde la previsualización del Importador Masivo (Paso 2 / Paso 3) tiene un alcance netamente transaccional sobre el lote en proceso, incluyendo el identificador de celda, su estado de procesamiento (`OK`, `ERROR`, `ACTUALIZADO`) y la descripción de errores observados; no incluye columnas comparativas históricas de auditoría (*"Valor Anterior"* vs *"Valor Nuevo"*). La trazabilidad histórica completa de cambios comparativos por celda se encuentra desacoplada y se visualiza a través del módulo especializado `MANTENIMIENTO > Seguimiento / Auditoría` mediante los perfiles de soporte y auditoría del sistema.
* **Tipo:** Comportamiento de Reporte y Segregación de Módulos / Frontend y Backend.

### `RN-SIT-227`: Rango Operativo, Tratamiento de Cero y Ajuste Automático (Clamping) en Sectores Físico y Lógico
* **Descripción:** En la actualización masiva de sectores (`Sector Físico` y `Sector Lógico`), los valores válidos corresponden a números enteros dentro del rango operativo `[1 a 255]`:
  1. **Rango Estándar [1 a 255]:** Se persiste el número entero ingresado si se ubica entre 1 y 255.
  2. **Ingreso de Cero (`0`):** Si en el archivo se envía el valor `0`, el sistema **no modifica el valor previo** de la celda en base de datos; actúa de manera equivalente a un campo vacío o nulo, omitiendo el campo y preservando íntegro el dato original preexistente (`RN-SIT-103`).
  3. **Valores Mayores a 255:** Si el valor numérico ingresado supera el límite de 255 (ej: `2133`), el sistema no rechaza la fila, sino que aplica un ajuste automático (*clamping*), registrando de forma automática el valor máximo permitido de `255`.
* **Tipo:** Validación y Transformación de Rango Numérico / Backend.

### `RN-SIT-228`: Política Permisiva de Asignación Homóloga de Sectores por Sitio (As-Is)
* **Descripción:** En el proceso de edición masiva de sectores, el motor no realiza validaciones restrictivas de exclusividad o colisión intra-sitio. El sistema permite asignar a una celda del mismo sitio/nodo un sector físico o lógico idéntico al de otra celda preexistente en dicho sitio (incluso bajo la misma banda de frecuencia), operando bajo el comportamiento permisivo As-Is sin generar alertas ni bloqueos transaccionales.
* **Tipo:** Regla de Negocio y Validación Permisiva / Backend.

### `RN-SIT-229`: Independencia Operativa entre Banda de Frecuencia y Modelo de Antena (As-Is)
* **Descripción:** En la edición masiva (y registro de celdas), el sistema no valida la compatibilidad física ni el rango operativo entre la nueva `Banda Frecuencia` asignada y el `Modelo Antena` preexistente en la celda. El motor no bloquea ni rechaza la actualización si la banda seleccionada cae fuera del espectro o límites operativos de la antena instalada; en caso de no existir correspondencia en el datasheet de la antena, el backend aplica el algoritmo heurístico de aproximación al límite más cercano o asigna nulo a los parámetros derivados sin interrumpir la persistencia de la banda (`RN-SIT-101`).
* **Tipo:** Regla de Negocio y Validación Permisiva / Backend.

### `RN-SIT-230`: Universalidad de Bandas de Frecuencia sin Restricción Tecnológica (As-Is)
* **Descripción:** En el sistema no existen bandas de frecuencia exclusivas o restringidas por tecnología móvil. Toda `Banda Frecuencia` activa y vigente en el catálogo maestro puede ser asociada válidamente a cualquier tecnología registrada en la celda (`LTE`, `GSM`, `UMTS`, `CAMBIUM`, `NR`), sin que el motor de validación restrinja, condicione o rechace la combinación banda-tecnología.
* **Tipo:** Regla de Negocio y Compatibilidad de Catálogo / Backend.

### `RN-SIT-231`: Tolerancias Técnicas y Límites Máximos en Parámetros Físicos y de Identificación Lógica (As-Is)
* **Descripción:** En la edición masiva de parámetros de radio e instalación física de celdas:
  1. **Parámetros Físicos de Antena (`Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena`):** El sistema valida exclusivamente que sean valores numéricos y que no superen el límite técnico de `999.99` (admitiendo decimales mediante punto). No se aplican validaciones restrictivas de ingeniería de radiofrecuencia (ej: no se limita el rango operativo de tilts a [-15°, +15°] ni se restringe la altura de antena).
  2. **Identificadores Lógicos y Orientación (`EUTRAN`, `Cell ID` y `Azimuth`):** El sistema valida que sean números enteros positivos hasta un valor máximo de `999999999`. En particular, para el campo `Azimuth` no se restringe el valor al ángulo geográfico convencional de `[0° a 360°]`, permitiéndose cualquier valor entero hasta `999999999`.
* **Tipo:** Validación de Rango Numérico y Comportamiento Permisivo / Backend.

### `RN-SIT-232`: Unidad en Metros, Límite Máximo y Política de Redondeo de Jumper (As-Is)
* **Descripción:** En la actualización masiva de celdas respecto a cables jumper:
  1. **Unidad Estándar:** La longitud se especifica en metros.
  2. **Tolerancia Máxima:** El motor valida que el valor numérico no supere el límite máximo de `9999.99` metros (sin emitir advertencias de longitud operacional o parcheo por superar 30 metros).
  3. **Regla de Redondeo:** El sistema admite el ingreso de valores decimales en la plantilla, aplicando una conversión de redondeo estándar al entero más cercano: si la fracción decimal es mayor o igual a `0.5` redondea hacia arriba (ej: `3.5 m` $\rightarrow$ `4 m`), y si es menor a `0.5` redondea hacia abajo (ej: `3.2 m` $\rightarrow$ `3 m`).
* **Tipo:** Comportamiento Funcional, Validación y Redondeo / Backend.

### `RN-SIT-233`: Criterios de Actualización, Límite Máximo y Preservación por Cero o "null" en Pérdida de Conector (As-Is)
* **Descripción:** En la actualización masiva de la pérdida de conector de celdas:
  1. **Condición de Actualización (> 0):** Para actualizar el valor de atenuación, el dato ingresado en el archivo debe ser estrictamente mayor a `0` (`> 0`) y encontrarse dentro del límite técnico máximo de `999.99` dB (admitiendo decimales mediante punto).
  2. **Tratamiento de Valor Cero, Vacío o "null":** Si en el archivo se ingresa `0`, un campo vacío (en blanco) o el literal `"null"`, el sistema asume que no se debe realizar ninguna modificación sobre la celda, omitiendo la actualización y preservando intacto el valor original preexistente en base de datos (`RN-SIT-103`, `RN-SIT-104`).
  3. **Rechazo por Exceso de Límite Máximo:** Si el valor ingresado supera el límite de `999.99` dB, el sistema rechaza la fila en la grilla de verificación emitiendo el mensaje de error: *"Valor fuera de rango permitido: 999.99"* (`MSG-SIT-ERR-075`).
* **Tipo:** Validación de Rango Numérico, Tratamiento de Datos y Preservación / Backend.

### `RN-SIT-234`: Ciclo de Vida Bivalente de Celdas y Flexibilidad de Fechas Operacionales (As-Is)
* **Descripción:** En la gestión y actualización del ciclo de vida operativo de celdas:
  1. **Catálogo Bivalente y Efecto de Baja:** Los únicos dos estados oficiales admitidos son `"En servicio"` y `"Fuera de servicio"`. Toda celda nace como `"En servicio"`; al modificarse su estado a `"Fuera de servicio"` (desde la carga masiva o desde el botón de acción "Editar celda"), el registro se elimina lógicamente y desaparece de la vista principal de inventario de celdas.
  2. **Permisividad de Fechas de Puesta en Servicio:** El sistema admite cualquier fecha estructurada `DD/MM/AAAA` cronológicamente válida, ya sea pasada, presente o futura (admitiendo fechas posteriores a la actual sin bloqueos ni requerir workflows de activación programada).
* **Tipo:** Regla de Negocio Core / Ciclo de Vida, Eliminación y Regla Temporal.

### `RN-SIT-235`: Matriz de Decisiones de Validación de Gestión de Búsqueda RF
* **Descripción:** En la evaluación de la propuesta técnica de Búsqueda RF (`Etapa 3.2`), el Especialista RF dispone de tres decisiones mutuamente excluyentes sobre el candidato:
  1. **Aprobar (`Validado` / id 2):** Requiere confirmación interactiva mediante modal. Valida la idoneidad técnica de la propuesta de campo, marca el nacimiento oficial del Código Único en el inventario general y promueve el expediente a la etapa siguiente según el workflow asignado.
  2. **Observar (`Devuelto` / id 3):** Exige el ingreso obligatorio de un motivo técnico descriptivo. Registra la observación en la bitácora histórica y devuelve el requerimiento a la sub-pestaña `REGISTRO` para que la empresa colaboradora efectúe la subsanación correspondiente en `HU-SIT-047`.
  3. **Truncar (`Rechazado` / id 4):** Exige la captura obligatoria de la fecha efectiva de trunco y el motivo o argumento técnico de inviabilidad. Conmuta el estado de validación a `Rechazado` y el estado general del requerimiento y del código de seguimiento a `Trunco en B&S` (id 7), bloqueando permanentemente el candidato para etapas posteriores de B&S.
* **Tipo:** Control de Workflow y Compuerta Lógica de Evaluación / Formulario y Backend.

### `RN-SIT-236`: Generación Automática del Código Único Correlativo en Inventario desde B&S
* **Descripción:** Al emitirse la aprobación de la propuesta RF (`Aprobar`), el sistema ejecuta de forma síncrona y automática la creación del Código Único en el maestro general de inventario:
  1. **Asignación de Correlativo por Departamento:** Consulta la tabla maestra de numeración del departamento donde se emplaza el candidato, obteniendo el prefijo departamental (ej. `LI`, `PI`, `IC`) y el siguiente número correlativo disponible, incrementando de forma atómica el contador. Si el origen es Reubicación (`HU-SIT-044`), se asocia el código pre-reservado con sufijo `_REEM`. Si la numeración departamental estuviese próxima a agotarse, no existe contingencia o alerta preventiva en el sistema (comportamiento idéntico al legacy As-Is).
  2. **Situación Inicial del Sitio:** El nuevo Código Único se inicializa invariablemente como `Estado Global = Inactivo` (`0`) y `Operatividad Global = Inoperativo` (`0`), con atributo de procedencia o source = `busqueda-saneamiento`.
  3. **Heredabilidad de Atributos Técnicos:** El registro maestro en inventario hereda de forma integral los datos recopilados en campo: Nombre de estación, Ubicación, Coordenadas (latitud/longitud decimales), Ubigeo (departamento, provincia, distrito, centro poblado), Altitud M.S.N.M., Ubicación de torre (Indoor/Outdoor), Clasificación de torre (Greenfield/Rooftop), Tipo estructural de torre, Altura de torre, Altura de edificio y Mimetizado.
* **Tipo:** Regla de Negocio Core / Generación de Entidad Maestra y Transición de Inventario.

### `RN-SIT-237`: Estructuración y Límite Máximo de Sectores Físicos por Tecnología
* **Descripción:** En el módulo de Registro de Celdas (`HU-SIT-048`):
  1. **Segmentación por Pestañas:** Cada combinación de Tecnología y Frecuencia asociada al requerimiento de alta cuenta con una pestaña independiente en el Drawer de celdas.
  2. **Límite Físico de Sectores:** Cada tecnología-frecuencia admite como máximo **3 sectores físicos** correlativos (Sector 1, Sector 2 y Sector 3).
  3. **Bloqueo Reactivo por Límite:** Si la grilla ya cuenta con 3 sectores físicos registrados (`sector_fisico >= 3`), el botón `+ Agregar` se deshabilita para nuevos registros y emite una alerta bloqueante: *"Ya ingresó la cantidad máxima de sectores físicos."*.
  4. **Parámetros Radiantes Obligatorios y Restricción de Eliminación:** Cada sector físico exige la captura de `Azimuth` (0° a 360°), `Altura de Antena` (decimal en m), `Tilt Mecánico` (grados con signo), `Tilt Eléctrico` (grados) y `Antena` (comentario/modelo). Los sectores creados únicamente pueden ser editados en sus parámetros radiantes; no se contempla la eliminación individual de sectores físicos (comportamiento idéntico al legacy As-Is).
  5. **Soporte Multi-Portadora:** Para tecnologías con frecuencias divididas en portadoras múltiples (metas como F1, F2), se capturan los mismos parámetros para cada portadora asociada al mismo sector físico de manera agrupada.
* **Tipo:** Validación de Capacidad Física y Estructuración de Red Celular / Formulario y Backend.

### `RN-SIT-238`: Compuerta de Promoción de Etapa según Workflow de Asignación
* **Descripción:** Tras la aprobación de la propuesta de Búsqueda RF:
  1. **Flujo Torrero (`workflow_id == 1`):** El sistema promueve automáticamente el requerimiento a la Etapa 4: **`Gestión de Proyecto`** (`id_etapa_alta = 2`), habilitando en la bandeja de la empresa colaboradora el formulario para la carga del expediente de Anteproyecto (Fotomontaje, Planos, Checklist AP y Póliza).
  2. **Flujo Contratista (`workflow_id == 2`):** El sistema salta la etapa de anteproyecto e inicializa directamente la Etapa 5: **`Gestión Administrativa`** (`id_etapa_alta = 4`), habilitando la gestión de Licencias Municipales, Declaración Jurada, Renta y Contratos.
* **Tipo:** Compuerta Lógica OR de Orquestación E2E / Backend.

### `RN-SIT-239`: Exclusividad Operativa de Gestión de Proyecto para Flujo Torrero
* **Descripción:** La Etapa 4 (`Gestión de Proyecto`) del ciclo de vida de Búsqueda y Saneamiento está reservada con carácter de exclusividad técnica para los requerimientos asignados bajo la modalidad o flujo **Torrero** (`workflow_id == 1`):
  1. **Visibilidad en Bandeja:** En la bandeja de `Gestión de Proyecto` (sub-pestaña `REGISTRO`), únicamente se visualizan y operan aquellos Códigos de Seguimiento cuyo flujo corresponda a Torrero (`CSA-TOR-...` o `CSR-TOR-...`).
  2. **Exclusión de Contratistas:** Los requerimientos asignados a Contratistas (`workflow_id == 2`) no generan registros ni movimientos en esta etapa; su flujo salta directamente de la validación de búsqueda (`HU-SIT-048`) a `Gestión Administrativa` (`HU-SIT-051`), imposibilitando el registro o edición de anteproyectos para dicha tipología.
* **Tipo:** Regla de Negocio / Segregación de Flujo Operativo y Control de Visibilidad.

### `RN-SIT-240`: Composición del Expediente Técnico de Anteproyecto y Obligatoriedad Documental
* **Descripción:** En el formulario de registro de expediente de Anteproyecto (`HU-SIT-049`):
  1. **Archivos Obligatorios en Registro:** Para someter por primera vez el anteproyecto a revisión o registrarlo, es mandatorio adjuntar los siguientes dos documentos técnicos:
     - `Archivo de anteproyecto *` (`plano_arquitectura`): Plano de distribución arquitectónica y diseño estructural propuesto.
     - `Archivo checklist AP *` (`checklist_ap`): Lista de verificación técnica estandarizada de anteproyecto debidamente suscrita.
     Si cualquiera de estos dos archivos no es adjuntado en la creación, el sistema bloquea el guardado mediante validación en cliente (Yup) y backend, emitiendo el mensaje de advertencia: *"Por favor cargue/suba su archivo"*.
  2. **Archivos Opcionales / Complementarios:**
     - `Archivo para Fotomontaje` (`fotomontaje`): Perspectiva visual simulada de integración paisajística y mimetizado del sitio.
     - `Póliza de Seguro` (`poliza_seguro`): Documento de cobertura de seguro de responsabilidad civil o riesgos de obra.
     Ambos archivos pueden cargarse en el registro inicial o actualizarse posteriormente.
  3. **Especificaciones Técnicas de Archivos:** Todo documento adjunto debe cumplir con:
     - Formatos permitidos: `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`.
     - Tamaño máximo por archivo: **10 MB** (10,485,760 bytes). De superarse el tamaño o ingresar un formato no soportado, el sistema bloquea el formulario.
* **Tipo:** Validación Documentaria / Integridad de Expediente y Formatos Permitidos.

### `RN-SIT-241`: Transición de Estado a Pendiente Validación y Bloqueo de Reenvío
* **Descripción:** Al pulsar el botón "FINALIZAR" en el formulario de registro de anteproyecto:
  1. **Persistencia y Transición:** Los archivos cargados son transferidos al almacenamiento centralizado y asociados al expediente del seguimiento; el estado de validación de la etapa conmuta inmediatamente a **`Pendiente Validación`** (`id_estado_validacion = 1`, badge ámbar).
  2. **Bloqueo de Reenvío:** Mientras el expediente permanezca en estado `Pendiente Validación`, el formulario de atención y el botón "FINALIZAR" se inhabilitan para la Empresa Colaboradora Torrero, impidiendo envíos concurrentes o duplicados hasta que el Validador de Integratel emita su dictamen técnico en `HU-SIT-050`.
  3. **Notificación Operativa:** El sistema emite notificación emergente (Toast) confirmando la acción: *"Los datos se han guardado correctamente."* y notificación de sistema: *"Anteproyecto pendiente de validación: Se registró la información de {seguimiento_codigo}"*.
* **Tipo:** Transición de Estado y Control de Concurrencia / Frontend y Backend.

### `RN-SIT-242`: Subsanación Reactiva de Expediente de Anteproyecto Observado
* **Descripción:** Cuando el Validador de Proyectos de Integratel devuelve el expediente con observaciones (`HU-SIT-050`, estado `Devuelto` / `id_estado_validacion = 3`, badge índigo):
  1. **Reactivación del Formulario:** La fila del candidato en la sub-pestaña `REGISTRO` reactiva el botón de atención (`Atender`), permitiendo al usuario de la EECC ingresar nuevamente al formulario.
  2. **Contenedor de Observaciones:** Se despliega en la parte superior del formulario el bloque destacado **`OBSERVACIONES`**, listando el historial completo de observaciones técnicas (`Observación N° {i}`) con su fecha y texto explicativo registrado por el evaluador.
  3. **Descarga y Sustitución de Archivos:** Se muestran los archivos cargados previamente junto con botones interactivos de descarga (`Descargar archivo`). El técnico puede sustituir únicamente los documentos observados adjuntando nuevas versiones válidas.
  4. **Retorno a Evaluación:** Al pulsar "FINALIZAR", el estado de validación retorna a `Pendiente Validación`, reiniciando el ciclo de revisión por Integratel.
* **Tipo:** Regla de Negocio / Workflow de Subsanación y Ciclo de Vida de Revisión.

### `RN-SIT-243`: Evaluación Técnica de Anteproyecto y Dictámenes Operativos
* **Descripción:** En la sub-pestaña `VALIDACIÓN` de Gestión de Proyecto (`HU-SIT-050`), el Gestor de Proyecto / Ingeniero de Planta Externa de Integratel (o roles con permiso `Validar Anteproyecto`, Designador o Administrador) evalúa el expediente documental técnico registrado por la Empresa Colaboradora Torrera, disponiendo de tres compuertas de decisión:
  1. **Aprobar (`Validado` / id 2, badge teal):** Requiere confirmación en modal. Actualiza el estado de validación a `Validado`, registra la aprobación técnica y ejecuta la promoción automática hacia la Etapa 5 (`Gestión Administrativa` en `HU-SIT-051`), emitiendo notificación Toast verde: *"Se Aprobo el anteproyecto con codigo: {seguimiento_codigo}"*.
  2. **Observar (`Devuelto` / id 3, badge índigo):** Requiere el ingreso obligatorio del texto explicativo de observación técnica (`txtobservacion`). Actualiza el estado de validación a `Devuelto`, persiste la observación en la bitácora histórica y reactiva el formulario de atención en la sub-pestaña `REGISTRO` para subsanación por la contrata (`HU-SIT-049`), emitiendo notificación Toast verde: *"Se devolvio el Anteproyecto con codigo: {seguimiento_codigo}"*. El evaluador de Integratel puede registrar observaciones adicionales o consecutivas sobre la misma versión del anteproyecto sin que la contrata haya remitido una nueva versión. La notificación opera de forma puramente reactiva en la bandeja (tal cual el legacy As-Is), sin despacho de correos salientes.
  3. **Truncar (`Rechazado` / id 4, badge rojo):** Requiere el ingreso obligatorio de la fecha de trunco (`fecha_trunco`, con selección de fecha libre sin restricción temporal tal cual el legacy As-Is) y el motivo de trunco (`txtmotivotrunco`). Actualiza el estado de validación a `Rechazado`, conmuta el estado macro del requerimiento a `Trunco en B&S` (id 7), desactiva el candidato en el flujo operativo y registra el evento en la bitácora de truncos, emitiendo notificación Toast verde: *"Se rechazo el anteproyecto con codigo: {seguimiento_codigo}"*.
* **Tipo:** Regla de Negocio / Máquina de Estados y Validación Técnica.

### `RN-SIT-244`: Matriz de Disponibilidad de Acciones según Estado de Validación
* **Descripción:** En la grilla de la sub-pestaña `VALIDACIÓN` de Gestión de Proyecto, las opciones del menú contextual de tres puntos (`⋮`) por cada candidato se habilitan de acuerdo con su estado de validación actual:
  1. **Ver detalle (`ACTION_VISUALIZAR`):** Habilitado en todos los estados. Abre el Drawer/Modal de consulta para inspeccionar los metadatos y descargar los archivos cargados (`plano_arquitectura`, `checklist_ap`, `fotomontaje`, `poliza_seguro`).
  2. **Aprobar (`ACTION_APROBAR`):** Habilitado **únicamente** cuando el estado de validación es `Pendiente Validación` (`id_estado_validacion == 1`). Deshabilitado si ya fue aprobado, devuelto o rechazado.
  3. **Observar (`ACTION_OBSERVAR`):** Habilitado siempre que el estado de validación sea diferente de `Validado` (`id_estado_validacion != 2`), permitiendo formular observaciones sucesivas sobre la misma versión documental sin exigir reenvío previo de la contrata torrera.
  4. **Truncar (`ACTION_TRUNCAR`):** Habilitado cuando el estado de validación no es `Validado` (`id_estado_validacion != 2`) o no cuenta con validación posterior. Si el candidato ya está `Rechazado` (`id == 4`), el menú de opciones se oculta por completo impidiendo acciones adicionales.
* **Tipo:** Control de Interfaz de Usuario y Regla Operativa / Frontend.

### `RN-SIT-245`: Promoción Automática hacia Etapa 5 (Gestión Administrativa)
* **Descripción:** Al completarse la aprobación técnica del anteproyecto (`id_estado_validacion = 2`):
  1. **Inicialización de Etapa Siguiente:** El sistema registra automáticamente en la tabla de movimientos del seguimiento la apertura de la Etapa 4 de seguimiento (`Gestión Administrativa`, que unifica Licencias y Saneamiento/Contratos).
  2. **Habilitación de Licencias:** Desbloquea de forma inmediata el acceso a la sub-pestaña de Licencias en Gestión Administrativa (`HU-SIT-051`), permitiendo a la empresa colaboradora cargar los documentos municipales (FUIT, Licencia) y la Declaración Jurada (D.J.).
  3. **Continuidad del Macro-Estado:** El requerimiento se mantiene en macro-estado `En Proceso B&S` (id 3) y el Código Único continúa en estado `Inactivo` e `Inoperativo` hasta las fases posteriores de certificación y energización.
* **Tipo:** Regla de Transición de Etapa e Integración Transaccional / Backend.

### `RN-SIT-246`: Carga Mandatoria de FUIT y Declaración Jurada en Gestión de Licencias
* **Descripción:** En la bandeja de `Gestión Administrativa` $\rightarrow$ sub-pestaña `REGISTRO` (`HU-SIT-051`), para formalizar el registro inicial del expediente de licencias (`CRUD_REGISTRAR`):
  1. **Documentos Estrictamente Obligatorios:** Es mandatorio adjuntar los archivos correspondientes a:
     - `FUIT *` (Formulario Único de Trámite)
     - `Declaración Jurada *` (D.J. Municipal)
  2. **Documentos Opcionales / Condicionales:** Los 14 archivos restantes agrupados en `ARQUEOLÓGICOS` (PMA, CIRA, PEA), `AERONÁUTICO` (DGAC), `INSTRUMENTO AMBIENTAL` (Ficha EIA, IGA Complementaria, EVAP, SEIA semi desarrollado, SEIA desarrollado, DIA, ITS, PAMA) y `OTROS` (Licencia Municipal, Uso de Derecho de Vías MTC) son de carga facultativa según la tipología y exigencia municipal de la estación.
  3. **Control Bloqueante:** Si el usuario presiona el botón `GUARDAR` omitiendo el FUIT o la Declaración Jurada, el sistema bloquea el envío y resalta el mensaje de validación: *"Porfavor cargue/suba su archivo"*.
* **Tipo:** Regla de Negocio / Calidad Documental y Validación de Formulario (Frontend y Backend).

### `RN-SIT-247`: Generación y Aseguramiento del Código Único Definitivo ante Carga de Declaración Jurada
* **Descripción:** Al registrarse satisfactoriamente el archivo de `Declaración Jurada` (`isuploadfile_declaracion_jurada == true`) en el expediente de Licencias (`HU-SIT-051`), para requerimientos con origen `Plan de Obras` o `Plan Regulatorio`:
  1. **Verificación de Existencia:** El sistema consulta si el candidato ya cuenta con un Código Único formalmente instanciado en el inventario general.
  2. **Generación Transaccional:** Si aún no existe, el servicio central de numeración genera el Código Único definitivo oficial asignando la nomenclatura departamental (`LI...`, `SM...`, etc.), incrementa la secuencia en el catálogo de numeraciones y vincula la tipología de estación (`EBC` / `HBTS`).
  3. **Traslado de Atributos:** Hereda las coordenadas geográficas (latitud, longitud), dirección, ubigeo y parámetros estructurales registrados en la etapa de Búsqueda, registrando el origen de alta como `busqueda-saneamiento`.
  4. **Notificación en Pantalla:** Al retornar el guardado exitoso, la interfaz emite una notificación destacada Toast informando el nuevo código generado: Header: *"Codigo Unico"*, Body: *"{codigo_unico_generado}"*.
* **Tipo:** Regla de Negocio / Integración Transaccional de Dominio y Generación de Código Único.

### `RN-SIT-248`: Validación Inmediata y Habilitación de Saneamiento y Contratos en Gestión Administrativa
* **Descripción:** En la arquitectura funcional de Búsqueda y Saneamiento, a diferencia de las etapas previas (Búsqueda y Anteproyecto) que exigen un flujo asíncrono con aprobación colegiada por un evaluador:
  1. **Aprobación Inmediata de Licencias:** El registro del formulario de Licencias (`HU-SIT-051`) conmuta de forma directa y transaccional el estado de validación del componente a **`Validado`** (`id_estado_validacion = 2`, badge verde), actualizando el movimiento correspondiente en la Etapa 3/5 del workflow.
  2. **Habilitación de Renta y Contratos:** Al quedar la Licencia en estado `Validado`, la bandeja de Gestión Administrativa desbloquea de inmediato el acceso al sub-módulo de Saneamiento Legal, Renta y Contratos (`HU-SIT-052`).
  3. **Edición Posterior Permitida:** Si el candidato se encuentra en estado `Validado`, el usuario de la Empresa Colaboradora mantiene habilitado el botón de edición (`Editar`, icono de lápiz) para actualizar o incorporar cualquiera de los documentos adicionales sin reiniciar el estado a pendiente.
* **Tipo:** Regla de Negocio / Máquina de Estados y Orquestación del Workflow.

### `RN-SIT-249`: Estándar de Formatos y Restricciones Documentales en Licencias y Trámites Municipales
* **Descripción:** Todos los componentes uploader de carga de archivos en el formulario de Licencias de Gestión Administrativa deben acatar estrictamente:
  1. **Extensiones Admitidas:** Únicamente archivos con extensiones `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`.
  2. **Límite de Tamaño:** Máximo **10 MB** (10,485,760 bytes) por archivo individual.
  3. **Validación en Cliente y Servidor:** Si el usuario selecciona un archivo con extensión no autorizada o que supere los 10 MB, el uploader rechaza el archivo mostrando: *"Formato no soportado"* o *"El archivo es muy grande"*.
  4. **Almacenamiento y Nomenclatura:** Los archivos aprobados se renombran unívocamente concatenando el prefijo del documento, el identificador de seguimiento, el código del candidato y un hash aleatorio, almacenándose en el repositorio documental seguro de la nube.
* **Tipo:** Regla de Validación Técnica y Seguridad Documental.

### `RN-SIT-250`: Habilitación Condicionada del Registro de Renta y Contratos en Gestión Administrativa
* **Descripción:** El acceso y despliegue del drawer de atención en la columna `Contratos` de la bandeja de Gestión Administrativa (`HU-SIT-052`) se rige por las siguientes premisas operativas:
  1. **Naturaleza del Componente de Licencias:** El sub-módulo de Licencias (`HU-SIT-051`) opera exclusivamente como un **registro documental** de FUIT y Declaración Jurada. No existe un flujo de validación, observación ni aprobación manual separada para licencias.
  2. **Validación Automática e Inmediata:** En cuanto el usuario de la Empresa Colaboradora registra y guarda los documentos obligatorios en `HU-SIT-051`, el sistema conmuta de forma automática e inmediata la Licencia a estado **`Validado`** (`id_estado_validacion = 2`, badge verde) conforme a `RN-SIT-248`.
  3. **Habilitación Instantánea de Contratos:** La conmutación automática de la Licencia a `Validado` desbloquea de inmediato la opción de registrar Contratos (`HU-SIT-052`), cambiando el icono inactivo por el botón activo de registro (`CRUD_REGISTRAR`).
  4. **Bloqueo Preventivo:** Si la Licencia aún no cuenta con registro previo, la columna `Contratos` permanece inactiva para prevenir la estructuración de acuerdos de renta sin expediente municipal base.
* **Tipo:** Regla de Control de Workflow y Compuerta Lógica Previa.

### `RN-SIT-251`: Parametrización de Términos Contractuales, Plazos por Modalidad y Vía Pública
* **Descripción:** Los términos contractuales del candidato en Gestión Administrativa se gobiernan por las siguientes directivas:
  1. **Tipo de Plazo:** Se establece por defecto en `Plazo forzoso` (bloqueado para edición arbitraria), garantizando la estabilidad operativa del arrendamiento.
  2. **Plazo Automático por Modalidad de Construcción:**
     - Si la modalidad asignada es **Coubicación (`TOR-COLO` / Construcción 2)**: El plazo de vigencia del contrato se autocompleta de forma fija en **5 años**.
     - Si la modalidad asignada es **Sitio Nuevo (`TOR-NUEVO` / Construcción 1)**: El plazo de vigencia del contrato se autocompleta de forma fija en **10 años**.
     - Si la empresa cuenta con un Contrato Marco registrado con plazo parametrizado, se hereda prioritariamente dicho plazo contractual.
     - Para la casuística de **Reubicación (`HU-SIT-044`)**, el plazo contractual forzoso se mantiene tal cual opera en el sistema legacy As-Is.
  3. **Límite de Días (Aviso de Desalojo):** Permite ingresar de forma complementaria el número de días de anticipación con que cualquiera de las partes debe comunicar formalmente la intención de desocupación o resolución del emplazamiento.
  4. **Tipos de Instalación:**
     - `Instalación en Vía Pública`: Indicador que define si el emplazamiento ocupa dominio público, obligando a que la adquisición de piso sea `Tercero` con titular institucional o persona jurídica (prohibiendo persona natural).
     - `Instalación Equipos por Torrero`: Disponible exclusivamente para el Flujo Torrero (`workflow == 1`), definiendo la responsabilidad de montaje e impactando en la liquidación de hitos de implementación posterior (`HU-SIT-058`).
* **Tipo:** Regla de Negocio / Parametrización Contractual y Clasificación Operativa.

### `RN-SIT-252`: Autocompletado y Gobernanza de Tarifa de Infraestructura desde Preciario de Contrato Marco
* **Descripción:** La fijación del valor de renta de la Infraestructura para empresas torreras se rige por la matriz tarifaria oficial del Contrato Marco:
  1. **Consulta Automática al Preciario:** Cuando el indicativo de renta de Infraestructura es `Con renta` y el tipo de adquisición es `Torrero`, el sistema consulta la matriz de `ValoresRenta` cruzando:
     - Empresa Torrera asignada.
     - Documento de Contrato Marco vigente (`ValoresRentaDocumento`).
     - Modalidad de Construcción (`Nuevo` / `Coubicación`).
     - Clasificación de Torre (`Greenfield` / `Rooftop`).
     - Tipo de Torre y Altura de Torre (o Altura de Edificio para Azoteas).
  2. **Bloqueo de Modificación Arbitraria:** Al hallar coincidencia exacta en el preciario, el campo `Monto` de Infraestructura se autocompleta con el valor contractual pactado (`oferta_final_prov`) y se bloquea contra alteraciones manuales discrecionales.
  3. **Excepciones Contractuales Específicas:** Sitios singulares definidos por la gerencia (ej. estaciones que incluyan `AEROPUERTOJC` o `MEGACENTRO_LAMBAYEQUE`) admiten tarifas excepcionales previamente acordadas.
  4. **Control de Inexistencia:** Si la empresa asignada no cuenta con contrato marco vigente o no existe tarifa definida para las dimensiones estructurales del candidato, el sistema alerta al usuario y restringe la finalización hasta la subsanación del catálogo maestro (`HU-SIT-063`).
* **Tipo:** Regla de Negocio Financiera / Validación de Catálogo y Anti-Discrecionalidad.

### `RN-SIT-253`: Estructuración Económica de Piso, N Coubicados, Monto Neto TDP y Subarrendamiento
* **Descripción:** Las condiciones de arrendamiento predial (Piso) deben cumplir con las siguientes reglas aritméticas y de titularidad:
  1. **Componentes Económicos de Piso:** Si el indicativo es `Con renta`, se exige registrar Tipo de Moneda (`PEN` / `USD`), Monto Bruto de Renta, Periodicidad de Pago (Mensual, Bimestral, Trimestral, Semestral, Anual o Bianual) y la cantidad de `N Coubicados` (entero entre 0 y 3).
  2. **Cálculo y Validación de Monto Neto TDP:** El sistema valida que el Monto Neto atribuible a Telefónica/Integratel guarde estricta relación proporcional con los co-localizados:
     $$\text{Monto Neto TDP} = \frac{\text{Monto Bruto Piso}}{\text{N Coubicados} + 1} \pm 0.05\%$$
     Si el valor ingresado discrepa de la fórmula con una tolerancia mayor al $\pm 0.05\%$, el sistema rechaza el guardado informando la inconsistencia aritmética.
  3. **Reglas de Titularidad y Propietarios:**
     - Selección obligatoria de `Propietario sitio: Torrero` o `Propietario sitio: Tercero`.
     - Si la adquisición es `Tercero`, es mandatorio clasificar el tipo de propietario (`Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa` o `Comunidad`) y registrar al menos una persona o entidad con Nombre, Apellido y Teléfono.
     - Si `Instalación en Vía Pública` está activa: La adquisición en Piso DEBE ser obligatoriamente `Tercero`, la clasificación NO puede ser `Persona Natural` y se debe registrar al menos un representante o entidad pública.
  4. **Subarrendamiento de Piso (`piso_subarrendamiento`):**
     - Si se activa la opción de subarrendamiento, el sistema prohíbe que Piso y Subarrendamiento sean ambos `Con renta` o ambos `Sin renta` (debe existir complementariedad de cesión).
     - Al existir subarrendamiento de piso, la carga del archivo `Contrato Tercero **` adquiere carácter estrictamente obligatorio.
* **Tipo:** Regla de Negocio / Validación Aritmética y Consistencia de Dominio.

### `RN-SIT-254`: Carga Documental Mandatoria, Checklist Torrero y Conmutación a 'Pendiente Validación'
* **Descripción:** La finalización del expediente de Renta y Contratos en Gestión Administrativa está sujeta a la acreditación documental en formato `.pdf` con peso máximo de 10 MB:
  1. **Contrato Individual (\*):** Documento obligatorio de suscripción individual del sitio entre el arrendador y el titular del emplazamiento.
  2. **Contrato Tercero (\*\*):** Documento contractual obligatorio cuando la adquisición proviene de terceros o cuando opera subarrendamiento predial. Si la instalación es en Vía Pública, el uploader se desactiva.
  3. **Checklist Torrero (\*):** Documento técnico-legal de lista de verificación mandatorio con carácter exclusivo para el **Flujo Torrero** (`workflow == 1`).
  4. **Conmutación a 'Pendiente Validación':** Al pulsar el botón **`FINALIZAR`** con todos los requisitos conformes:
     - El componente de Renta y Contratos adquiere el estado **`Pendiente Validación`** (`id_estado_validacion = 1`, badge ámbar).
     - El movimiento de Etapa 4/5 en `detalle_movimientos_bs` se actualiza a `Pendiente Validación`.
     - Se emiten las alertas Toast de confirmación y el candidato queda formalmente encolado para la revisión y dictamen del Gestor Legal de Integratel en la sub-pestaña `VALIDACIÓN` (`HU-SIT-053`).
### `RN-SIT-255`: Dictamen Legal Tripartito en Validación de Saneamiento y Contratos
* **Descripción:** En la consola de `Gestión Administrativa` $\rightarrow$ sub-pestaña `VALIDACIÓN` (`HU-SIT-053`), el especialista de Asesoría Legal o Saneamiento de Integratel (rol `Legal` o `Administrador` con permiso `Validar Contratos`) evalúa integralmente el expediente municipal y contractual. La columna de acción `Estado Contratos` provee tres decisiones operativas:
  1. **Si el estado actual es `Pendiente Validación` (`id_estado_validacion = 1`, badge ámbar):**
     - **`Aprobar` (`ACTION_APROBAR`):** Despliega modal de confirmación (*"¿Esta seguro que desea aprobar?"*). Al confirmar, conmuta el estado de validación a **`Validado`** (`id_estado_validacion = 2`, badge verde), actualiza el macro-estado del requerimiento a **`Finalizado B&S`** y dispara la bifurcación paralela (`RN-SIT-256`).
     - **`Observar` (`ACTION_OBSERVAR`):** Despliega el drawer lateral con el campo `Observación` (`txtobservacion`) de carácter obligatorio. Conmuta el estado de validación a **`Devuelto`** (`id_estado_validacion = 3`, badge morado/índigo) y registra la observación en la bitácora (`RN-SIT-257`).
     - **`Rechazar` (`ACTION_TRUNCAR`):** Despliega el drawer lateral con los campos `Fecha Trunco` y `Motivo de trunco` de carácter obligatorio. Conmuta el estado de validación a **`Rechazado`** (`id_estado_validacion = 4`, badge rojo) y el macro-estado a **`Trunco en B&S`** (`RN-SIT-258`).
  2. **Si el estado actual es `Validado` (`id_estado_validacion = 2`, badge verde):**
     - El menú de opciones de la fila presenta la acción **`Truncar` (`ACTION_TRUNCAR`)** para casuísticas excepcionales de desestimación sobrevenida del sitio. Exige registrar `Fecha Trunco` y `Motivo de trunco`, conmutando el estado a `Rechazado` / `Trunco en B&S`.
  3. **Si el estado actual es `Rechazado` (`id_estado_validacion = 4`, badge rojo):**
     - No se permiten transiciones adicionales de aprobación ni devolución. La fila queda bloqueada permitiendo exclusivamente la opción `Ver detalle` en modo solo lectura (`CRUD_VISUALIZAR`).
* **Tipo:** Regla de Negocio / Máquina de Estados, Gobernanza Legal y Evaluación Tripartita.

### `RN-SIT-256`: Conmutación a 'Finalizado B&S' y Bifurcación Concurrente Paralela hacia Entrega de Obra y Energía
* **Descripción:** Al dictaminar la aprobación (`Aprobar` $\rightarrow$ `Validado`, `id_estado_validacion = 2`) en la evaluación de Gestión Administrativa:
  1. **Transición del Requerimiento:** El registro del candidato (`DetalleSeguimientoBS`) transiciona su macro-estado de requerimiento de alta a **`Finalizado B&S`** (`id_estado_reqalta = 4`).
  2. **Actualización en Inventario de Códigos Únicos:** En el inventario maestro de sitios (`codigos_unicos_inventarios`), el registro asociado al candidato actualiza su atributo `estado_requerimiento_alta = 'finalizado-bs'`, manteniendo invariables sus condiciones operativas en `estado_sitio = 0` (Inactivo) y `operatividad_sitio = 0` (Inoperativo) conforme a `RN-SIT-020`.
  3. **Bifurcación Concurrente (Fork Paralelo):** El sistema inicializa de forma transaccional y en paralelo dos movimientos independientes en el seguimiento:
     - **Gestión de Entrega de Obra (`id_etapa_alta = 9` / Etapa 6):** Habilita la bandeja para que la EECC cargue el expediente y acta LPE (`HU-SIT-054`).
     - **Gestión de Energía (`id_etapa_alta = 10` / Etapa 7):** Habilita la bandeja para la gestión independiente de energía AC (suministro) y energía DC (rectificadores/baterías) (`HU-SIT-055`).
  4. **Compuerta Lógica AND de Sincronización:** Ambas etapas operan de manera desacoplada y simultánea, requiriéndose que tanto Entrega de Obra como Energía (AC y DC) alcancen el estado `Validado` para permitir la promoción final del sitio a `Gestión de Implementación` (`RN-SIT-022`).
* **Tipo:** Regla de Transición de Workflow / Bifurcación Paralela y Sincronización Transaccional.

### `RN-SIT-257`: Registro Mandatorio de Observaciones y Reactivación en Bandeja de Registro
* **Descripción:** Cuando el Gestor Legal dictamina la devolución (`Observar` $\rightarrow$ `Devuelto`, `id_estado_validacion = 3`):
  1. **Captura Obligatoria:** Es mandatorio ingresar el texto descriptivo de la observación legal en el campo `Observación` (`txtobservacion`). El sistema bloquea el envío si el campo se encuentra vacío o con solo espacios en blanco.
  2. **Persistencia en Bitácora:** Se inserta un nuevo registro en la tabla de bitácora de observaciones (`observaciones_bs`) vinculada al identificador del movimiento administrativo, registrando el usuario evaluador, fecha/hora exacta, tipo de validación (`ValidaSaneamiento`) y el estado `Devuelto`.
  3. **Reactivación Operativa de la EECC:**
     - En la sub-pestaña `REGISTRO` de Gestión Administrativa, la fila del candidato actualiza el badge de la columna `Contratos` a **`Devuelto`** (color índigo/morado).
     - Se reactiva el botón de edición (`Editar`, icono de lápiz), permitiendo a la Empresa Colaboradora abrir el drawer de atención, visualizar el panel informativo con borde fucsia (`OBSERVACIONES`) con las instrucciones del Área Legal, modificar las condiciones económicas observadas o reemplazar los archivos contractuales y volver a enviar a `Pendiente Validación`.
* **Tipo:** Regla de Control de Calidad / Auditoría, Trazabilidad y Subsanación Operativa.

### `RN-SIT-258`: Registro Mandatorio de Fecha y Motivo de Trunco para Desistimiento en Saneamiento
* **Descripción:** Al ejecutar la acción `Rechazar` o `Truncar` (`id_estado_validacion = 4`):
  1. **Comportamiento As-Is vs. Requerimiento To-Be:**
     - **Sistema Legacy As-Is:** Al hacer clic en `Truncar` en la fila validada, el sistema despliega directamente el formulario lateral drawer sin advertencia previa.
     - **Sistema To-Be (Requerimiento Nuevo):** Para salvaguardar la continuidad de despliegues y evitar la cancelación accidental de etapas de obra civil y energía en ejecución, se incorpora un diálogo modal de confirmación reforzado previo (`MSG-SIT-WRN-053`) que advierte el impacto colateral antes de abrir o procesar el formulario de trunco.
  2. **Campos Mandatorios en Formulario:** El drawer de atención exige de forma concurrente y obligatoria:
     - `Fecha Trunco` (`fecha_trunco`): Fecha calendario válida que no puede ser posterior a la fecha actual del sistema.
     - `Motivo de trunco` (`txtmotivotrunco`): Detalle circunstanciado que justifica la imposibilidad legal o técnica de proseguir con el sitio (ej. inviabilidad municipal, conflicto de linderos, pretensiones económicas desproporcionadas del propietario).
  3. **Persistencia en Auditoría de Trunco:** Se crea o actualiza el registro en la tabla de candidatos truncos (`trunco_bs`) con `tipo_validacion = 'ValidaSaneamiento'`, vinculándolo al movimiento del candidato.
  4. **Impacto en Macro-Estado y Maestro de Inventario:**
     - El requerimiento de alta conmuta a **`Trunco en B&S`** (`id_estado_reqalta = 7`).
     - En el inventario de Códigos Únicos, se actualiza `fecha_trunco`, el atributo `estado_requerimiento_alta = 'trunco-bs'`, y se preserva `estado_sitio = 0` (Inactivo) y `operatividad_sitio = 0` (Inoperativo) según `RN-SIT-020`.
     - La fila en la bandeja de validación se actualiza con badge rojo **`Rechazado`**, inhabilitando cualquier intento posterior de aprobación o edición.
* **Tipo:** Regla de Negocio / Hito Terminal de Desistimiento e Integridad del Inventario.

### `RN-SIT-259`: Rollback Administrativo de Contingencia para Reversión Controlada de Saneamiento
* **Descripción:** Para situaciones excepcionales de corrección de error material donde un candidato fue validado indebidamente o requiere rehacer la etapa administrativa:
  1. **Naturaleza Operativa y Alcance:** Mecanismo técnico de contingencia y uso interno exclusivo para Administradores o desarrolladores mediante invocación directa al endpoint `/bs/rollback-administrative` (ej. vía Postman o cURL). Sirve únicamente para regularizaciones puntuales en base de datos; **no** envía notificaciones ni correos electrónicos a las Empresas Colaboradoras.
  2. **Parámetro Obligatorio:** Requiere como insumo el `Código de Seguimiento` unívoco del candidato (`seguimiento_codigo`).
  3. **Efectos de Reversión Transaccional:**
     - Reestablece el macro-estado del requerimiento a **`En Proceso B&S`** (`id_estado_reqalta = 3`).
     - Reubica la etapa activa del candidato en **`Gestión Administrativa`** (`id_etapa_alta = 4`).
     - Elimina los movimientos subsiguientes abiertos indebidamente (tales como Etapa 5 de implementación o movimientos de obra/energía).
     - Resetea el estado de validación del movimiento de Gestión Administrativa a `id_estado_validacion = null`.
     - Purga los registros de validación previa en `valida_renta` y `valida_saneamiento`, devolviendo el candidato a su estado previo al registro contractual para permitir una recarga limpia y controlada por la EECC.
* **Tipo:** Regla de Contingencia Operativa / Reversión Transaccional y Auditoría Administrativa.

### `RN-SIT-260`: Carga Obligatoria y Formatos Permitidos del Expediente de Entrega de Obra (LPE)
* **Descripción:** Para la formalización de la culminación física de obras civiles y montaje estructural de la estación:
  1. **Obligatoriedad del Archivo LPE:** Es mandatorio que la Empresa Colaboradora (Torrero o Contratista) adjunte el archivo sustentatorio de la Licencia/Acta de Entrega de Obra (`LPE *`).
  2. **Formatos y Peso Máximo Admitidos:** Los formatos permitidos son estrictamente `.pdf, .doc, .docx, .xls, .xlsx`, con un límite máximo de tamaño de archivo de **10 MB (10,240 KB)**. El sistema rechaza cualquier archivo que sobrepase dicho peso o posea extensiones no contempladas.
  3. **Roles y Permisos Autorizados:** Acción habilitada exclusivamente a usuarios de la Empresa Colaboradora con permisos `Registrar LPE` (cuando el expediente aún no ha sido cargado) o `Editar LPE` (para rectificación o subsanación documental).
  4. **Transición Transaccional de Estado:** Al pulsar `Guardar`:
     - El componente documental de LPE (`valida_lpe`) y el movimiento de `Gestión de Entrega de Obra` (`id_etapa_alta = 9`) conmutan formalmente a estado **`Pendiente Validación`** (`id_estado_validacion = 1`).
     - Si la etapa activa del candidato aún no ha sido promovida a `Gestión Energía`, el sistema reasigna la etapa principal a **`Gestión Entrega de Obra`** (`id_etapa_alta = 9`).
     - El expediente queda automáticamente encolado en la sub-pestaña `VALIDACIÓN` para la inspección y certificación por parte del Gestor de Obra de Integratel.
* **Tipo:** Regla de Integridad Documental / Validación de Carga y Transición de Workflow.

### `RN-SIT-261`: Dictamen Resolutivo Tripartito en Validación de Entrega de Obra (LPE)
* **Descripción:** En la consola de evaluación de la sub-pestaña `VALIDACIÓN`, el Gestor de Obra de Integratel (con permiso `Validar LPE`) dispone de tres acciones resolutivas sobre el expediente LPE en estado `Pendiente Validación`:
  1. **Aprobar (`Validado` / `id_estado_validacion = 2`):**
     - Despliega el diálogo modal de confirmación (*"¿Esta seguro que desea aprobar?"*).
     - Conmuta a **`Validado`** el componente `valida_lpe` y el movimiento de `Gestión de Entrega de Obra`.
     - Dispara la evaluación reactiva de la compuerta lógica concurrente con Gestión de Energía conforme a `RN-SIT-262`.
     - Emite la notificación de éxito: *"Se Aprobo el LPE con código: {seguimiento_codigo}"*.
  2. **Observar (`Devuelto` / `id_estado_validacion = 3`):**
     - Despliega el Drawer lateral `SearchSanitationDeliveryWorkFormObserve`.
     - Exige mandatoriamente el ingreso de observaciones técnicas en el campo `Observación` (`txtobservacion`), bloqueando el envío si está vacío.
     - Conmuta a **`Devuelto`** el componente LPE y el movimiento de entrega de obra.
     - Registra la observación con fecha, usuario y motivo circunstanciado en la bitácora histórica (`observaciones_bs` con `tipo_validacion = 'ValidaLpe'`).
     - Reactiva inmediatamente el botón de edición (`Editar`, icono de lápiz) en la sub-pestaña `REGISTRO` de la EECC, desplegando el panel con borde fucsia (`OBSERVACIONES`) para subsanación.
     - Emite la notificación de éxito: *"Se devolvió el LPE con código: {seguimiento_codigo}"*.
  3. **Truncar (`Rechazado` / `id_estado_validacion = 4`):**
     - Despliega directamente el Drawer lateral `SearchSanitationDeliveryWorkFormTruncate` (manteniendo la interacción directa del sistema legacy As-Is sin diálogo modal de advertencia previa).
     - Exige obligatoriamente la selección de `Fecha Trunco` (`fecha_trunco`, no futura) y la justificación en `Motivo de trunco` (`txtmotivotrunco`).
     - Conmuta a **`Rechazado`** el componente LPE y el movimiento de obra.
     - Transiciona el macro-estado del requerimiento a **`Trunco en B&S`** (`id_estado_reqalta = 7`).
     - Propaga el truncamiento en cascada hacia el frente concurrente de Energía y el inventario maestro según `RN-SIT-263`.
     - Emite la notificación: *"Se trunco con código: {seguimiento_codigo}"*.
* **Tipo:** Regla de Negocio / Calificación y Dictamen Operativo de Aceptación de Obra.

### `RN-SIT-262`: Compuerta Concurrente AND hacia Implementación (Sincronización Obra y Energía)
* **Descripción:** Al dictaminar la aprobación (`Aprobar` $\rightarrow$ `Validado`) del expediente LPE:
  1. **Verificación de la Compuerta Concurrente (Regla To-Be):** Para habilitar la promoción a la etapa siguiente, el sistema exige mandatoriamente que **ambos** frentes de energía (**Energía AC** y **Energía DC**) se encuentren certificados en estado `Validado`.
  2. **Premisa y Salvedad As-Is:** En el sistema legacy As-Is existe una salvedad temporal en código fuente (`UniqueCodeBsController.php#L4671-4680`) que no exigía el formulario DC hasta diciembre de 2026 (bastando AC validado). Para la arquitectura To-Be en AWS se estandariza el requerimiento de ambos frentes (AC y DC en `Validado`); si el negocio requiriese extender o mantener vigente dicha salvedad, deberá confirmarse formalmente en el refinamiento técnico.
  3. **Comportamiento si Energía ya está Validada (Compuerta Satisfecha):**
     - El candidato es promovido automáticamente a la Etapa 8: **`Gestión de Implementación`** (`id_etapa_alta = 5`).
     - El macro-estado del requerimiento conmuta a **`En Proceso de Implementación`** (`id_estado_reqalta = 5`).
     - Se inicializa transaccionalmente el movimiento de `Gestión de Implementación` en `detalle_movimientos_bs`.
     - En el inventario maestro de Códigos Únicos (`codigos_unicos_inventarios`), se actualiza el estado del requerimiento a `'en-proceso-implementacion'`.
  4. **Comportamiento si Energía aún NO está Validada (Espera Asíncrona):**
     - Entrega de Obra consolida su estado en **`Validado`** (`id_estado_validacion = 2`), pero el candidato permanece en macro-estado `Finalizado B&S` hasta que el Gestor de Energía apruebe los expedientes correspondientes en `HU-SIT-056`.
* **Tipo:** Regla de Transición de Workflow / Compuerta Lógica AND de Sincronización Concurrente.

### `RN-SIT-263`: Truncamiento con Propagación en Cascada hacia Energía e Inventario
* **Descripción:** Al dictaminar el truncamiento en la etapa de Entrega de Obra:
  1. **Apertura Directa As-Is:** La acción `Truncar` abre directamente el formulario drawer lateral sin mediar ventanas emergentes de advertencia previa, preservando la experiencia de usuario del sistema legacy As-Is.
  2. **Interrupción Definitiva de B&S:** La inviabilidad constructiva sobrevenida invalida la totalidad del candidato de sitio, no permitiendo continuar con el despliegue.
  3. **Cancelación en Cascada de Energía:** El sistema conmuta automáticamente a estado **`Rechazado`** (`id_estado_validacion = 4`) los componentes de suministro `ValidaAc` y `ValidaDc`, así como el movimiento de `Gestión de Energía` (`id_etapa_alta = 10`), impidiendo gestiones adicionales en dicho frente.
  4. **Persistencia en Auditoría:** Se genera el registro en la bitácora de truncos (`trunco_bs`) con `tipo_validacion = 'ValidaLpe'`, fecha de trunco y motivo detallado.
  5. **Impacto en Inventario Maestro:** En `codigos_unicos_inventarios`, se actualiza la `fecha_trunco` y se preserva el sitio como `Inactivo` e `Inoperativo` (`estado_sitio = 0`, `operatividad_sitio = 0`), quedando el requerimiento formalmente cerrado como `Trunco en B&S`.
* **Tipo:** Regla de Control de Excepción / Propagación Transaccional en Cascada e Integridad de Inventario.

---

## Reglas de Gestión de Energía (B&S Fase 7 - AC y DC)

### `RN-SIT-265`: Registro Independiente y Desacoplado de Suministro AC y Respaldo DC
* **Descripción:** En la etapa 7 de Gestión de Energía:
  1. **Desacoplamiento Operativo:** La Empresa Colaboradora (`Torrero` o `Contratista`) puede registrar de forma asíncrona e independiente la información de **Energía AC** (`SearchSanitationEnergyACForm`) y **Energía DC** (`SearchSanitationEnergyDCForm`). No existe restricción de precedencia entre ambos formularios para su captura inicial.
  2. **Estados de Validación Independientes:** Cada componente mantiene su propio ciclo de vida y estado de validación (`Por atender EECC`, `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`).
  3. **Visualización en Grilla:** La bandeja en la sub-pestaña `REGISTRO` presenta dos columnas de acción independientes (`AC` y `DC`), con indicadores semánticos de estado (chip redondo de color según estado) y botones de acción contextuales (`Atender`, `Editar`, `Visualizar detalle`).
* **Tipo:** Regla de Interfaz de Usuario / Arquitectura de Flujo Operativo Desacoplado.

### `RN-SIT-266`: Parámetros de Suministro Eléctrico AC según Propiedad y Tipo de Energía
* **Descripción:** En el formulario de registro de Energía AC:
  1. **Propiedad de Suministro:** Se selecciona el tipo de propiedad (`Propio`, `Tercero`, etc.).
     - Si es `Tercero`: Se habilita el selector de `Clasificación Tercero` (`Persona Natural`, `Persona Jurídica`). Para persona natural, permite la adición dinámica de múltiples propietarios con `Nombre`, `Apellido` y `Teléfono`.
     - Si es distinto de `Tercero`: Se habilita el selector de `Titularidad` con opciones dependientes.
  2. **Datos Concesionarios y Técnicos:** Se capturan la `Empresa Suministro Eléctrico` (concesionaria distribuidora), `N° de Suministro`, `Tarifa` (ej. BT5B), `Local` y `Potencia Contratada`.
  3. **Tipo de Energía AC (Condicionalidad Dinámica):**
     - Si se selecciona **`Provisional` (1):** Es mandatorio ingresar la `Potencia Entregada AC *` y la `Fecha tentativa de cierre AC *`.
     - Si se selecciona **`Definitiva` (2):** Los campos de potencia entregada y fecha tentativa de cierre quedan ocultos y se persisten automáticamente como `null`.
  4. **Archivo Sustentatorio de Reporte AC:** En el modo de creación (`CRUD_REGISTRAR`), es estrictamente obligatoria la carga del archivo `Reporte AC * (zip)` en formatos `.zip` o `.rar`, con un límite máximo de **20 MB** (20,971,520 bytes). Contiene el Reporte AC, Contrato de Suministro y/o Acta de Instalación de la Concesionaria. En modo edición, el archivo existente puede preservarse o ser reemplazado.
* **Tipo:** Validación Funcional de Formulario y Regla de Negocio Dinámica.

### `RN-SIT-267`: Parámetros Técnicos de Energía DC, Rectificadores y Bancos de Baterías
* **Descripción:** En el formulario de registro de Energía DC:
  1. **Equipamiento de Fuerza:** Se capturan los datos técnicos del sistema rectificador: `Marca`, `Modelo`, `Rectificadores Instalados` (cantidad), `Capacidad instalada (kW)` y `Capacidad máxima (kW)`.
  2. **Bancos de Baterías:** Se selecciona el `Tipo Banco de Baterías` (`Ninguno`, `Litio`, `Plomo Ácido`), la cantidad de `Bancos instalados` y la `Capacidad total banco de baterías (Ah)`.
  3. **Archivo Sustentatorio de Reporte DC:** En el modo de creación (`CRUD_REGISTRAR`), es estrictamente obligatoria la carga del archivo `Reporte DC * (zip)` en formatos `.zip` o `.rar`, con un límite máximo de **20 MB** (20,971,520 bytes). Contiene el Reporte DC, memoria técnica y/o protocolo de pruebas de fuerza y baterías. En modo edición, el archivo existente puede preservarse o ser reemplazado.
* **Tipo:** Validación Funcional de Formulario e Inventario Técnico de Equipamiento.

### `RN-SIT-268`: Transición Reactiva del Macro-Estado a "En inicio de implementación" al Registrar Energía
* **Descripción:** Al completarse y guardarse exitosamente cualquiera de los dos formularios de energía (Energía AC o Energía DC):
  1. **Conmutación del Componente:** El componente registrado transiciona a estado **`Pendiente Validación`** (`id_estado_validacion = 1`, chip ámbar), encolándose para la evaluación del Gestor de Energía de Integratel.
  2. **Transición del Requerimiento:** Si el candidato se encuentra en etapa `Gestión Administrativa` o `Gestión de Entrega de Obra`, su macro-estado conmuta automáticamente a **`En inicio de implementación`** (`id_estado_reqalta = 8`) y la etapa activa pasa a ser `Gestión de Energía` (`id_etapa_alta = 10`), reflejando que el sitio ha entrado efectivamente en fase de energización.
  3. **Preservación en Inventario Maestro:** El Código Único en `codigos_unicos_inventarios` permanece en estado `Inactivo` (0) e `Inoperativo` (0) hasta la validación de implementación (`RN-SIT-020`).
* **Tipo:** Regla de Transición Automática de Estados y Ciclo de Vida del Requerimiento.

### `RN-SIT-269`: Dictamen Resolutivo Tripartito en Validación Dual Independiente de Energía AC y DC
* **Descripción:** En la consola de evaluación de la sub-pestaña `VALIDACIÓN`, el Especialista de Energía de Integratel (con permiso `Validar AC` o `Validar DC`) dispone de tres acciones resolutivas independientes sobre cada componente en estado `Pendiente Validación`:
  1. **Aprobar (`Validado`):**
     - Despliega un diálogo de confirmación: *"¿Esta seguro que desea aprobar?"* con botón *"Aceptar"*.
     - Conmuta a **`Validado`** (`id_estado_validacion = 2`, chip teal) el componente evaluado (`ValidaAc` o `ValidaDc`).
     - Dispara la verificación de compuerta concurrente de energía y sincronización con obra conforme a `RN-SIT-270`.
     - Emite la notificación de éxito: *"Se aprobó el AC con código: {seguimiento_codigo}"* o *"Se aprobó el DC con código: {seguimiento_codigo}"*.
  2. **Observar (`Devuelto`):**
     - Despliega el formulario lateral con el campo mandatorio `Observación *` (`txtobservacion`).
     - Conmuta a **`Devuelto`** (`id_estado_validacion = 3`, chip índigo) el componente observado y el movimiento de `Gestión de Energía` (`detalleMovimientoBs`).
     - Registra la observación en la bitácora de observaciones (`observaciones_bs`) con `tipo_validacion = 'ValidaAc'` o `'ValidaDc'`.
     - Reactiva inmediatamente la edición en la sub-pestaña `REGISTRO` para la Empresa Colaboradora (EECC), desplegando en su formulario el panel `OBSERVACIONES` con los motivos formulados para su subsanación.
     - Emite la notificación de éxito: *"Se devolvió el AC con código: {seguimiento_codigo}"* o *"Se devolvió el DC con código: {seguimiento_codigo}"*.
  3. **Truncar (`Rechazado` / `Trunco en B&S`):**
     - Despliega directamente el formulario lateral drawer (preservando el comportamiento As-Is legacy sin diálogo de advertencia previa) con los campos mandatorios `Fecha Trunco *` (`fecha_trunco`) y `Motivo de trunco *` (`txtmotivotrunco`).
     - Conmuta a **`Rechazado`** (`id_estado_validacion = 4`, chip rojo) ambos componentes de energía (`ValidaAc` y `ValidaDc`) y el movimiento de `Gestión de Energía`.
     - Propagación en cascada: Conmuta el macro-estado del requerimiento a **`Trunco en B&S`** (`id_estado_reqalta = 7`), actualiza la `fecha_trunco` en el inventario maestro de Códigos Únicos (`codigos_unicos_inventarios`), y si existe Entrega de Obra (LPE), también rechaza `valida_lpe` y su movimiento en cascada tal cual opera hoy en día en el sistema legacy.
     - Registra el evento en la bitácora de truncos (`trunco_bs`) con `tipo_validacion = 'ValidaAc'` o `'ValidaDc'`.
     - Emite la notificación de éxito: *"Se trunco con código: {seguimiento_codigo}"*.
* **Tipo:** Regla de Negocio / Workflow Resolutivo y Transición de Estados.

### `RN-SIT-270`: Compuerta Concurrente Dual de Energía y Habilitación hacia Implementación
* **Descripción:** Al dictaminar la aprobación (`Aprobar` $\rightarrow$ `Validado`) de cualquiera de los frentes de energía (AC o DC):
  1. **Verificación Dual de Energía:** Para que la etapa de `Gestión de Energía` (`id_etapa_alta = 10`) alcance el estado `Validado`, se requiere que **ambos** componentes técnicos (**Energía AC** y **Energía DC**) se encuentren certificados en estado `Validado` (`id_estado_validacion = 2`).
  2. **Premisa As-Is y Evolución To-Be (Confirmada por Negocio):** Se confirma la regla estricta de concurrencia dual para la arquitectura To-Be en AWS (ambos frentes AC y DC obligatorios en `Validado`), pero manteniendo la capacidad de habilitar excepciones administrativas mediante parámetro de configuración o lista autorizada para casos especiales que Integratel solicite formalmente.
  3. **Sincronización AND con Entrega de Obra (LPE):**
     - Si al aprobarse el segundo componente de energía, la Etapa 6 `Gestión de Entrega de Obra` (LPE) ya se encuentra en estado `Validado`:
       * El requerimiento es promovido automáticamente a la Etapa 8: **`Gestión de Implementación`** (`id_etapa_alta = 5`).
       * El macro-estado del requerimiento transiciona automáticamente a **`En Proceso de Implementación`** (`id_estado_reqalta = 5`).
       * En el inventario maestro de Códigos Únicos (`codigos_unicos_inventarios`), el estado del requerimiento se actualiza a `'en-proceso-implementacion'`.
       * Se apertura el movimiento para `Gestión de Implementación`, habilitando la carga y validación de Acta de Aceptación (`HU-SIT-057`).
     - Si Entrega de Obra (LPE) aún NO está validada (en curso o con observaciones):
       * Gestión de Energía consolida su estado en `Validado`, pero el candidato permanece en macro-estado `Finalizado B&S` (o `En inicio de implementación`) a la espera de que el Gestor de Obra apruebe el archivo LPE en `HU-SIT-054` (manteniendo la experiencia As-Is sin banners o notificaciones adicionales de espera).
* **Tipo:** Regla de Transición de Workflow / Compuerta Lógica AND de Sincronización Concurrente.

### `RN-SIT-271`: Consulta de Detalle Técnico en Modo Solo Lectura para Validación de Energía
* **Descripción:** En la consola de evaluación de la sub-pestaña `VALIDACIÓN`, la opción `Ver detalle` en las columnas `Estado AC` y `Estado DC`:
  1. **Despliegue de Drawer Lateral de Detalle:** Despliega el panel lateral correspondiente (`SearchSanitationEnergyACDetail` o `SearchSanitationEnergyDCDetail`) en modo estrictamente solo lectura.
  2. **Cabecera Contextual:** Presenta los datos clave del candidato (`SearchSanitationDetailsHeader2`): Código de Seguimiento, Nombre de Estación, Estado de Req. Alta y Etapa Alta Actual.
  3. **Historial de Observaciones:** Si el componente se encuentra en estado `Devuelto` (3), muestra el panel informativo `Observaciones` con la lista cronológica de no conformidades formuladas previamente por Integratel (`observacionb_b_s`).
  4. **Ficha Técnica Completa:** Muestra todos los campos declarados por la EECC (para AC: propiedad, concesionaria, suministro, tarifa, local, potencia, tipo de energía; para DC: marca, modelo, rectificadores, capacidad instalada/máxima, tipo y cantidad de bancos de baterías, capacidad total).
  5. **Descarga de Expediente Sustentatorio:** Proporciona el botón de descarga del archivo adjunto `Reporte de Energía` (.zip/.rar) para su inspección técnica antes de emitir dictamen de aprobación, observación o trunco.
* **Tipo:** Regla de Interfaz de Usuario / Inspección y Auditoría Documental Pre-Aprobación.

---

## Reglas de Gestión de Implementación - Acta de Aceptación (B&S Fase 8.1)

### `RN-SIT-272`: Registro Mandatorio de Acta de Aceptación y Expediente Sustentatorio
* **Descripción:** En la Fase 8.1 de Gestión de Implementación (sub-pestaña `REGISTRO DE ACTA DE ACEPTACIÓN`):
  1. **Precondición de Entrada:** El candidato debe haber alcanzado el macro-estado **`En Proceso de Implementación`** (`id_estado_reqalta = 5`) y registrarse activo en la Etapa 8: **`Gestión de Implementación`** (`id_etapa_alta = 5`), habiendo superado concurrentemente la Entrega de Obra (`HU-SIT-054`) y la Validación Dual de Energía AC y DC (`HU-SIT-056`).
  2. **Captura de Fecha sin Restricción Temporal:** Es mandatorio ingresar la `Fecha Acta de Aceptación` (`fecha_acta_aceptacion`) mediante el componente selector de fechas. No se imponen restricciones de rango temporal sobre fechas pasadas o futuras, preservando el comportamiento del sistema legacy. El sistema bloquea el guardado si el control se encuentra sin fecha seleccionada.
  3. **Carga Obligatoria de Archivo Sustentatorio:** En modo registro inicial (`CRUD_REGISTRAR`), es obligatoria la carga del archivo `Acta de Aceptación *` (`formFile_acta_aceptacion`) en formatos permitidos: `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.zip`, `.rar`, con un tamaño máximo permitido de **10 MB** (10,240 KB).
  4. **Modo Edición y Descarga Previa:** Si el expediente fue devuelto con observaciones, se habilita la edición (`CRUD_EDITAR`), permitiendo descargar el archivo previamente subido mediante el botón de descarga (`ButtonDownload`) o reemplazarlo por un nuevo documento subsanado.
  5. **Conmutación Automática a Pendiente Validación:** Al pulsar `GUARDAR` y superarse las validaciones de formulario, el expediente del Acta de Aceptación y el movimiento de Gestión de Implementación transicionan automáticamente a estado **`Pendiente Validación`** (`id_estado_validacion = 1`, semáforo ámbar), inhabilitando la edición a la EECC y encolándose en la bandeja de validación para evaluación de Integratel.
  6. **Notificación de Confirmación:** Se emite el toast de confirmación: *"Los datos se han guardado correctamente."*.
* **Tipo:** Regla de Captura Funcional / Validación de Formulario y Transición de Estados.

### `RN-SIT-273`: Dictamen Resolutivo Tripartito en Validación de Acta de Aceptación
* **Descripción:** En la sub-pestaña `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, el Gestor de Implementación de Integratel (con permiso `Validar Acta Aceptacion`) dispone de tres acciones resolutivas independientes sobre cada expediente en estado `Pendiente Validación`:
  1. **Aprobar (`Validado`):**
     - Despliega un diálogo de confirmación: *"¿Esta seguro que desea aprobar?"* con botón *"Aceptar"*.
     - Conmuta a **`Validado`** (`id_estado_validacion = 2`, semáforo teal/verde azulado) el expediente de Acta de Aceptación y el movimiento de Gestión de Implementación.
     - Aplica de forma inmediata la regla `RN-SIT-274`, liberando el candado bloqueante y habilitando para la Empresa Colaboradora el registro de la Carta de Inicio (`HU-SIT-058`).
     - Emite la notificación de éxito: *"Se aprobó el Acta de Aceptación con código: {seguimiento_codigo}"*.
  2. **Observar (`Devuelto`):**
     - Despliega el panel lateral drawer con el campo mandatorio `Observación *` (`txtobservacion`), con una capacidad máxima estandarizada de **hasta 1000 caracteres**. El sistema bloquea el registro si la observación está vacía.
     - Conmuta a **`Devuelto`** (`id_estado_validacion = 3`, semáforo índigo/morado) el expediente y el movimiento de Gestión de Implementación.
     - Registra la observación en la bitácora de observaciones (`observaciones_bs`) con `tipo_validacion = 'ValidaActaAceptacion'`.
     - Reactiva inmediatamente el botón de edición (`Editar`, icono de lápiz) en la bandeja de `REGISTRO` para la Empresa Colaboradora, desplegando en su formulario el panel informativo con borde fucsia `OBSERVACIONES` con los motivos de devolución formulados para su subsanación.
     - Emite la notificación de éxito: *"Se devolvió el Acta de Aceptación con código: {seguimiento_codigo}"*.
  3. **Truncar (`Rechazado` / `Trunco en Implementación`):**
     - Despliega directamente el drawer lateral de truncamiento (preservando el comportamiento As-Is legacy sin diálogo de advertencia previa) con los campos mandatorios `Fecha Trunco *` (`fecha_trunco`) y `Motivo de trunco *` (`txtmotivotrunco`).
     - Conmuta a **`Rechazado`** (`id_estado_validacion = 4`, semáforo rojo) el expediente de Acta de Aceptación y el movimiento de Gestión de Implementación.
     - Aplica el procedimiento de truncamiento en implementación conforme a `RN-SIT-275`.
* **Tipo:** Regla de Negocio Resolutiva / Control de Calidad y Transición de Estados.

### `RN-SIT-274`: Candado Bloqueante Obligatorio de Acta de Aceptación sobre Carta de Inicio
* **Descripción:** La aprobación formal (`Validado`, `id_estado_validacion = 2`) del Acta de Aceptación constituye un **candado operativo mandatorio y bloqueante** para habilitar la segunda sub-etapa de Gestión de Implementación:
  1. Mientras el Acta de Aceptación se encuentre en estados `Por atender EECC`, `Pendiente Validación` o `Devuelto`, la sub-etapa de **Carta de Inicio** (`HU-SIT-058`) permanece bloqueada para la Empresa Colaboradora, no permitiendo el registro de la fecha de carta de inicio ni la carga de su documento sustentatorio, preservando la experiencia de usuario del sistema legacy sin alertas emergentes previas.
  2. Únicamente cuando el Gestor de Implementación dictamina la aprobación formal (`Validado`) del Acta de Aceptación, el sistema desbloquea operativamente la bandeja y drawer de atención de Carta de Inicio.
* **Tipo:** Regla de Precedencia Operativa / Candado Bloqueante de Workflow B&S.

### `RN-SIT-275`: Truncamiento en Gestión de Implementación y Conmutación a "Trunco en Implementación"
* **Descripción:** Al dictaminarse el truncamiento durante la etapa de Gestión de Implementación (sea en Acta de Aceptación o en Carta de Inicio):
  1. **Captura Mandatoria:** Es obligatorio ingresar la `Fecha Trunco *` y el `Motivo de trunco *`.
  2. **Transición del Macro-Estado:** El requerimiento de alta conmuta a **`Trunco en Implementación`** (`id_estado_reqalta = 8`), diferenciándose formalmente del estado `Trunco en B&S` (que aplica a las Fases 1 a 6).
  3. **Impacto en Inventario Maestro de Códigos Únicos:** En `codigos_unicos_inventarios`, se actualiza la `fecha_trunco`, el atributo `estado_requerimiento_alta` conmuta a `'trunco-implementacion'`, y se fuerza el sitio a `estado_sitio = 1` (`Activo`) y `operatividad_sitio = 0` (`Inoperativo`), preservando la existencia del Código Único creado en Fase 3 pero imposibilitando su puesta en servicio.
  4. **Persistencia en Auditoría:** Se genera el registro en la bitácora de truncos (`trunco_bs`) con `tipo_validacion = 'ValidaActaAceptacion'`, registrando fecha, motivo y usuario autor.
  5. **Notificación de Confirmación:** Se emite el toast de confirmación: *"Se trunco con código: {seguimiento_codigo}"*.
* **Tipo:** Regla de Control de Excepción / Transición Transaccional a Estado Terminal e Integridad de Inventario.

### `RN-SIT-276`: Consulta de Detalle y Descarga de Expediente de Acta de Aceptación en Modo Solo Lectura
* **Descripción:** En la consola de evaluación de la sub-pestaña `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, la opción `Ver detalle` (icono de ojo en menú contextual o acciones de fila):
  1. **Despliegue de Drawer Lateral de Detalle:** Abre el panel lateral `SearchSanitationImplementationAcceptationActDetail` en modo estrictamente informativo (solo lectura).
  2. **Cabecera Contextual del Sitio:** Muestra los datos de identificación del candidato (`SearchSanitationDetailsHeader2`): Código de Seguimiento, Nombre de Estación, Estado de Req. Alta y Etapa Alta Actual.
  3. **Visualización de Atributos:** Despliega el campo `Fecha Acta de Aceptación` formateado en estándar local (`dd/MM/yyyy`).
  4. **Descarga de Expediente Sustentatorio:** Incorpora el botón de descarga (`ButtonDownload`) que permite al evaluador descargar y auditar el archivo original del Acta de Aceptación (`.pdf, .doc, .docx, .xls, .xlsx`) antes de adoptar una decisión de aprobación, observación o trunco.
* **Tipo:** Regla de Interfaz de Usuario / Consulta y Auditoría Documental en Solo Lectura.

### `RN-SIT-277`: Registro de Carta de Inicio, Asignación de Gestor y Carga Documentaria Sustentatoria
* **Descripción:** En la sub-pestaña `REGISTRO DE CARTA DE INICIO` de Gestión de Implementación, la Empresa Colaboradora (`Torrero` o `Contratista`) registra la información mandatoria para la emisión de la Carta de Inicio:
  1. **Fecha Carta de Inicio:** Captura obligatoria de la fecha formal de emisión de la Carta de Inicio a través del componente selector interactivo (`DatePickerCustom`), sin restricciones de fechas pasadas o futuras conforme a la regla del sistema legacy.
  2. **Gestor de Implementación:** Selección obligatoria del usuario responsable desde el catálogo parametrizado de gestores de implementación (`SelectCustom`, endpoint `/bs/implementation-management/start-letter/managers`).
  3. **Carga de Archivo Sustentatorio:** Carga obligatoria del documento de Carta de Inicio (`formFile_acta_inicio`) admitiendo extensiones `.pdf, .doc, .docx, .xls, .xlsx` con un límite máximo estricto de **10 MB** (`RN-GLO-004`). En modo edición, el sistema habilita el botón de descarga del archivo previamente cargado (`ButtonDownload`) y permite su reemplazo.
  4. **Transición de Estado:** Al pulsar el botón `GUARDAR`, se persisten los datos, el estado de validación de la Carta de Inicio (`valida_carta_inicio`) conmuta a **`Pendiente Validación`** (`id_estado_validacion = 1`, semáforo/chip ámbar) y se emite la notificación toast `MSG-SIT-SUC-010`.
* **Tipo:** Regla de Negocio Transaccional / Captura y Validación de Formulario.

### `RN-SIT-278`: Condicionalidad Excluyente entre Fecha de Instalación (Torrero) y Código de Item Plan (+Despliegue)
* **Descripción:** El formulario de Carta de Inicio adapta reactivamente sus controles de captura según el parámetro contractual de responsabilidad de instalación de equipamiento activo pactado en la etapa de Saneamiento (`valida_renta.tipo_instalacion` - flag `instalacion_equipostorrero`):
  1. **Casuística Torrero instala equipos (`instalacion_equipostorrero = true`):**
     - El campo `Item Plan` se oculta completamente de la interfaz.
     - Se visualiza como mandatorio el campo **`Fecha inicio de instalación`** (`DatePickerCustom`), requiriendo que la Empresa Colaboradora defina la fecha prevista de inicio de labores de montaje. Si se intenta guardar sin este valor, se bloquea el envío con `MSG-SIT-ERR-027`.
  2. **Casuística TDP / +Despliegue instala equipos (`instalacion_equipostorrero = false`):**
     - El campo `Fecha inicio de instalación` se oculta completamente de la interfaz.
     - Se visualiza como mandatorio el campo **`Item Plan`** (`TextField`), el cual exige una máscara y validación de formato numérico de obra: `99-9999999999` (dos dígitos de año, guion y diez dígitos correlativos de obra en `+Despliegue`, ej: `26-1231102026`). Si el formato es erróneo o se encuentra vacío, se bloquea con `MSG-SIT-ERR-028` o `MSG-SIT-ERR-029`.
  3. **Integración con +Despliegue para Vía Pública (Comportamiento As-Is Confirmado):** Si la estación corresponde a instalación en Vía Pública (`tipo_instalacion[0] = true`), el sistema consulta el servicio de obras de `+Despliegue` (`Obra21GetItemPlan`) utilizando el Código Único y el Código de Seguimiento, pudiendo autocompletar automáticamente el código de `Item Plan` y el gestor asociado si ya fueron creados previamente en dicho dominio. Dado que la integración con `+Despliegue` no se encuentra concluida al 100%, se preserva la regla no bloqueante del legacy: si la consulta no retorna datos o presenta errores, se permite el ingreso manual del `Item Plan` validando exclusivamente el formato `99-9999999999` sin bloquear el guardado de la Carta de Inicio.
* **Tipo:** Regla de Formulario Reactivo / Condicionalidad Excluyente e Integración Cross-Domain.

### `RN-SIT-279`: Cálculo Automático de Fechas de Inicio de Pago de Renta por Periodo de Gracia (Infraestructura y Piso)
* **Descripción:** El formulario de Carta de Inicio permite capturar los días de gracia pactados contractualmente en los campos numéricos `Periodo de gracia (Infraestructura)` y `Periodo de gracia (Piso)` (admitiendo cantidad en días enteros; si no aplica gracia, se registra valor `0`):
  1. **Cálculo Derivado de Fechas:** Al registrar o actualizar la `Fecha Carta de Inicio`, el sistema computa y persiste automáticamente las fechas efectivas de inicio de devengo de la renta predial para cada componente contractual (`valida_renta`):
     $$\text{Fecha Inicio Pago Infraestructura} = \text{Fecha Carta de Inicio} + \text{Días Gracia Infraestructura}$$
     $$\text{Fecha Inicio Pago Piso} = \text{Fecha Carta de Inicio} + \text{Días Gracia Piso}$$
  2. **Persistencia y Modificación en Edición (Modo Devuelto):** Conforme al comportamiento confirmado del sistema legacy, si el expediente es observado y devuelto por Integratel (`Devuelto`), los campos de periodos de gracia permanecen habilitados para su edición o ajuste por parte de la Empresa Colaboradora, recalculando automáticamente las fechas de inicio de pago al momento de volver a presionar `GUARDAR`. Si el periodo de gracia es `0` o nulo, la fecha de inicio de pago coincide exactamente con la `Fecha Carta de Inicio`. Estas fechas quedan consolidadas como línea base contractual para la posterior liquidación predial que se habilitará tras la puesta en servicio (`RN-SIT-022`).
* **Tipo:** Regla de Cálculo Dinámico / Persistencia Financiera de Contratos.

### `RN-SIT-280`: Transición de Estado de Sitio en Inventario a "Activo" e "Inoperativo" durante Implementación
* **Descripción:** Al completarse el guardado satisfactorio de la Carta de Inicio en `HU-SIT-058`:
  1. **Impacto en Inventario Maestro de Códigos Únicos:** En `codigos_unicos_inventarios`, el registro de la estación celular se actualiza a:
     - `Estado Global (estado_sitio)`: Conmuta o se ratifica en **`Activo`** (`1`), certificando que el sitio cuenta con infraestructura física construida y carta de inicio emitida.
     - `Operatividad Global (operatividad_sitio)`: Permanece o se fuerza en **`Inoperativo`** (`0`), dado que la estación no se encuentra autorizada para irradiar potencia ni cursar tráfico de telecomunicaciones hasta la certificación final con Fecha P.E.S. en `HU-SIT-059`.
  2. **Macro-Estado del Requerimiento de Alta:** Permanece en **`En Proceso de Implementación`** (`id_estado_reqalta = 5`), manteniendo habilitada la sub-etapa de Validación de Carta de Inicio para el Gestor de Integratel.
* **Tipo:** Regla de Transición de Estado Automática / Integridad de Inventario.

### `RN-SIT-281`: Consulta de Detalle de Carta de Inicio en Modo Solo Lectura y Descarga Documental
* **Descripción:** En la consola de la sub-pestaña `REGISTRO DE CARTA DE INICIO` o desde los paneles de consulta histórica, la acción `Visualizar Detalle` (icono de ojo `EyeIcon` en la columna `Carta de inicio`):
  1. **Despliegue de Panel Drawer:** Abre el panel lateral `SearchSanitationImplementationStartLetterDetail` en modo estrictamente informativo (solo lectura).
  2. **Cabecera Contextual del Candidato:** Presenta el bloque superior (`SearchSanitationDetailsHeader2`) con `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Estado Req. Alta` y `Etapa Alta Actual`.
  3. **Visualización de Atributos Registrados:** Despliega los valores en solo lectura:
     - `Item Plan` (si aplicó instalación por TDP) o `Fecha inicio de instalación` en formato `dd/MM/yyyy` (si aplicó instalación por Torrero).
     - Nombre completo del `Gestor de implementación`.
     - `Fecha Carta de Inicio` en formato `dd/MM/yyyy`.
     - `Periodo de gracia (Infraestructura)` y `Periodo de gracia (Piso)` en cantidad de días.
     - `Fecha Puesta en Servicio` en formato `dd/MM/yyyy` (si el expediente ya fue previamente validado en la siguiente etapa).
  4. **Descarga de Expediente Sustentatorio:** Incluye el botón de descarga directa (`ButtonDownload`) que permite obtener el archivo original adjunto de la Carta de Inicio (.pdf, .doc, .docx, .xls, .xlsx).
* **Tipo:** Regla de Interfaz de Usuario / Consulta y Auditoría Documental en Solo Lectura.

### `RN-SIT-282`: Precondición de Evaluación y Filtro de Candidatos en Validación de Carta de Inicio
* **Descripción:** En la consola de la sub-pestaña `VALIDACIÓN CARTA INICIO` de Gestión de Implementación (`SearchSanitationImplementationStartLetterTableValidation`):
  1. **Filtro Estricto de Ingreso:** Solo se listan y admiten evaluación aquellos expedientes de candidato que cumplan concurrentemente:
     - Encontrarse en macro-estado `En Proceso de Implementación` (`id_estado_reqalta = 5`) o posterior.
     - Contar con la etapa previa de Acta de Aceptación debidamente certificada (`valida_acta_aceptacion.id_estado_validacion = 2` — `Validado`, conforme a `RN-SIT-274`).
     - Contar con el registro de Carta de Inicio formalizado por la Empresa Colaboradora (`valida_carta_inicio` existente).
  2. **Bandeja de Trabajo y Filtros:** Permite la búsqueda y filtrado por `Código Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Carta Inicio` (selector con estados: `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`) y `Fecha Puesta Servicio`.
  3. **Visualización de Estados Semánticos:** La grilla presenta el indicador mediante chip de color (`Chip`):
     - `Pendiente Validación` (ámbar): Expediente enviado por la EECC, pendiente del dictamen del Gestor de Integratel.
     - `Devuelto` (índigo / morado): Expediente observado devuelto a la EECC para subsanación.
     - `Validado` (teal / verde): Expediente aprobado formalmente con P.E.S. registrada.
     - `Rechazado` (rojo): Expediente truncado en implementación.
* **Tipo:** Regla de Precondición Operativa / Consola de Validación.

### `RN-SIT-283`: Decisiones Resolutivas del Gestor de Implementación sobre la Carta de Inicio
* **Descripción:** En la consola de `VALIDACIÓN CARTA INICIO`, el Gestor de Implementación de Integratel (con permiso `Validar Carta Inicio`) dispone de un menú contextual de fila (`⋮`) que habilita hasta cuatro acciones según el estado de validación del expediente:
  1. **Ver Detalle (`ACTION_VISUALIZAR`):** Habilitado en todos los estados. Abre el panel lateral drawer `SearchSanitationImplementationStartLetterDetail` en modo solo lectura (`RN-SIT-281`), mostrando todos los datos contractuales, fechas y descarga de la Carta de Inicio.
  2. **Aprobar (`ACTION_APROBAR`):** Habilitado exclusivamente cuando el estado de validación es `Pendiente Validación` (`id_estado_validacion = 1`). Despliega el diálogo modal de confirmación `SearchSanitationImplementationStartLetterFormApprove` (*"¿Esta seguro que desea aprobar?"*) exigiendo obligatoriamente el ingreso de la `Fecha Puesta en Servicio` (`RN-SIT-284`).
  3. **Observar (`ACTION_OBSERVAR`):** Habilitado siempre que el estado no sea `Validado` (`id_estado_validacion != 2`). Abre el panel lateral drawer `SearchSanitationImplementationStartLetterFormObserve` exigiendo el ingreso obligatorio del motivo en `Observación *` (`txtobservacion`). Al confirmar:
     - Conmuta `valida_carta_inicio` y el movimiento de etapa a `Devuelto` (`id_estado_validacion = 3`).
     - Registra una nueva entrada en `observaciones_bs` con tipo `ValidaCartaInicio`.
     - Reactiva la edición para la Empresa Colaboradora en la sub-pestaña `REGISTRO DE CARTA DE INICIO`, desplegando el panel superior de observaciones con los motivos de devolución.
     - Emite la notificación toast `MSG-SIT-SUC-021` (*"Se devolvió la Carta de Inicio con código: {seguimiento_codigo}"*).
  4. **Truncar (`ACTION_TRUNCAR`):** Habilitado si el requerimiento se encuentra en Etapa 5 (`id_etapa_alta = 5`) y el estado no es `Validado`. Exige el permiso de seguridad `Validar Contratos`. Abre el panel lateral drawer `SearchSanitationImplementationFormTruncate` exigiendo `Fecha de trunco *` y `Motivo de trunco *` (`RN-SIT-285`).
* **Tipo:** Regla de Negocio Resolutiva / Control de Flujo de Aprobación.

### `RN-SIT-284`: Obligatoriedad de Fecha de Puesta en Servicio (P.E.S.) y Activación Operativa en Inventario
* **Descripción:** La aprobación de la Carta de Inicio por el Gestor de Implementación representa el hito final de culminación de obra y entrega de servicio:
  1. **Obligatoriedad de Fecha P.E.S.:** En el modal de aprobación `SearchSanitationImplementationStartLetterFormApprove`, el campo `Fecha Puesta en Servicio` (`fecha_puesta_servicio`) es **estrictamente obligatorio**. Si el usuario intenta presionar `Aceptar` sin seleccionar una fecha válida, el sistema bloquea el envío con el mensaje de validación: *"La fecha de puesta en servicio es obligatoria"* (`MSG-SIT-ERR-030`).
  2. **Transición a Finalizado Implementación:** Al persistirse la aprobación exitosa (`HTTP 200`):
     - `valida_carta_inicio.id_estado_validacion` conmuta a **`Validado`** (`2`, chip teal).
     - El macro-estado del requerimiento en `detalle_seguimiento_bs` transiciona a **`Finalizado Implementación`** (`id_estado_reqalta = 6 / 7`).
     - Se registra el movimiento histórico de culminación de etapa en `detalle_movimientos_bs`.
  3. **Activación Operativa en el Maestro de Inventario (`codigos_unicos_inventarios` y `codigos_unicos`):**
     - `fecha_inicial_puesta_servicio` se actualiza con la fecha P.E.S. capturada.
     - `Estado Global (estado_sitio)`: Se ratifica o conmuta a **`1` (`Activo`)**.
     - `Operatividad Global (operatividad_sitio)`: Conmuta de forma automática y definitiva a **`1` (`Operativo`)**.
     - En `codigos_unicos`: `estado_requerimiento_alta` conmuta a **`finalizado-implementacion`**.
  4. **Emisión de Notificación Toast:** Se despliega el mensaje de éxito `MSG-SIT-SUC-020` (*"Se aprobó la Carta de inicio con código: {seguimiento_codigo}"*).
  5. **Habilitación de Liquidación Predial:** A partir de la fecha P.E.S. registrada, se habilita la liquidación y pago efectivo del arrendamiento predial pactado conforme a las fechas calculadas en `RN-SIT-279`.
  6. **Flexibilidad Operativa de Fecha (Comportamiento Legacy Confirmado):** Se mantiene el estándar del sistema legacy, permitiendo capturar cualquier fecha válida seleccionada por el usuario sin bloquear fechas futuras ni exigir validación cruzada cronológica contra la Fecha de Carta de Inicio.
* **Tipo:** Regla Transaccional Crítica / Puesta en Operación e Integridad de Inventario.

### `RN-SIT-285`: Truncamiento en Validación de Carta de Inicio y Preservación de Inventario
* **Descripción:** Si durante la validación de la Carta de Inicio se determina la inviabilidad técnica o abandono de la instalación de la estación celular:
  1. **Permiso Requerido:** Exclusivo para usuarios con perfil autorizado que posean el permiso `Validar Contratos`.
  2. **Campos Mandatorios en Formulario de Trunco (`SearchSanitationImplementationFormTruncate`):**
     - `Fecha de trunco *` (`fecha_trunco`): Obligatoria. Si falta, emite *"La fecha trunco es obligatoria. Agregue una fecha, por favor."* (`MSG-SIT-ERR-031`).
     - `Motivo de trunco *` (`txtmotivotrunco`): Obligatorio. Si falta, emite *"Porfavor ingrese el motivo de trunco"* (`MSG-SIT-ERR-032`).
  3. **Transición y Persistencia:**
     - `id_estado_validacion` en `valida_carta_inicio` y en `detalle_movimientos_bs` conmuta a **`4` (`Rechazado`)**.
     - `id_estado_reqalta` en `detalle_seguimiento_bs` conmuta a **`8` (`Trunco en Implementación`)**.
     - `fecha_trunco` y `motivo_trunco` se persisten en `implementation_managements` y se auditan en `trunco_bs`.
  4. **Preservación de Inventario:** A diferencia del truncado en fases preliminares de B&S, el Código Único de la estación celular en `codigos_unicos_inventarios` permanece como **`Activo`** (`estado_sitio = 1`) pero **`Inoperativo`** (`operatividad_sitio = 0`), guardando su `fecha_trunco` para salvaguardar la existencia física de la infraestructura construida.
  5. **Notificación Toast:** Se emite `MSG-SIT-SUC-022` (*"Se trunco con código: {seguimiento_codigo}"*).
* **Tipo:** Regla de Excepción / Truncado Definitivo y Salvaguarda de Inventario.

### `RN-SIT-286`: Registro y Gestión del Código Real State SAP (IFRS16) — Inactivo As-Is
* **Descripción:** En la etapa final de Gestión de Implementación, el analista financiero o gestor autorizado registraba el identificador corporativo de contrato inmobiliario:
  1. **Consola y Filtro Real State (`indexImplementationManagementRealStateCode`):** Permite filtrar los expedientes en implementación por `Código Seguimiento`, `Nombre Estación`, `Etapa Alta` y `Estado Carga IFRS16` (`Por atender EECC` si no tiene código SAP, o `Cargado` si ya cuenta con valor registrado).
  2. **Captura del Código IFRS16 (`SearchSanitationImplementationRealStateCodeForm`):**
     - Permisos requeridos: `Registrar Codigo Real State` o `Editar Codigo Real State`.
     - Campo obligatorio: `txtcodigo_ifr16` (*"Porfavor ingrese un codigo"* — `MSG-SIT-ERR-033`).
     - Al guardar, persiste en `implementation_managements.codigo_real_state_sap`.
     - Emite notificación toast de éxito `MSG-SIT-SUC-023` (*"Se registro el codigo: {codigo_ifr16}"*).
  3. **Consulta y Exportación:** Permite la consulta de detalle (`showImplementationManagementRealStateCode`) en modo solo lectura (`CRUD_VISUALIZAR`) y la exportación de la matriz consolidada de activos inmobiliarios para conciliación con SAP FI/CO bajo norma internacional IFRS16.
  4. **Formato de Código (Comportamiento Legacy Confirmado):** El campo se mantiene como texto alfanumérico libre obligatorio sin restricciones de formato, longitud fija ni prefijos de máscara, garantizando la compatibilidad directa con los identificadores emitidos por SAP Real State.
  5. **Condición de Estado As-Is (Inactivo / Comentado):** En la interfaz frontend vigente (`SearchSanitationImplementationContainer.tsx#L29`), la sub-pestaña de Real State se encuentra comentada y deshabilitada. Permanece como regla latente/inactiva hasta que el analista funcional valide con las áreas usuarias si se reactiva formalmente para el sistema To-Be o se retira del alcance.
* **Tipo:** Regla de Integración Financiera / Cumplimiento Normativo IFRS16 (Latente / Inactiva As-Is).

### `RN-SIT-287`: Rectificación Documentaria Controlada de Expedientes Validados y Preservación de Estados
* **Descripción:** Regula el reemplazo excepcional y controlado de archivos sustentatorios aprobados a través del módulo de Rectificación Documentaria:
  1. **Condición Ineludible de Validación Previa:** La rectificación o sustitución de documentos está habilitada de manera estricta y exclusiva para aquellos expedientes cuyo estado de evaluación formal figure como `Validado`. Documentos en estado `Pendiente Validación`, `Devuelto`, `Rechazado` o etapas no iniciadas se encuentran excluidos y deben gestionarse a través de sus formularios regulares de etapa.
  2. **Preservación Inmutable del Estado Operativo:** La sustitución de uno o múltiples archivos no modifica el estado del requerimiento de alta, no altera la etapa operativa alcanzada, no invalida la Fecha de Puesta en Servicio registrada ni reinicia el circuito de aprobaciones.
  3. **Exclusiones por Etapa y Estado:**
     - Requerimientos en estado `Trunco en B&S` o `Trunco en Implementación` no admiten rectificación, mostrando el mensaje de restricción: *"No hay acciones disponibles para la Etapa Alta actual."*.
     - Candidatos que se encuentren aún en la etapa preliminar `Gestión Búsqueda` no habilitan acciones de rectificación documental.
  4. **Condicionalidad de Contrato Tercero:** El campo `Contrato Tercero` en Gestión Administrativa solo se despliega y habilita para rectificación cuando el candidato corresponda a predio privado (no vía pública).
  5. **Sustitución en Repositorio Documental:** Al confirmarse el reemplazo de un archivo, el sistema actualiza el nuevo documento en el repositorio institucional, retira la versión previa obsoleta y mantiene la fecha de aprobación original del expediente.
  6. **Perfiles y Permisos Autorizados (RBAC):** Acción restringida exclusivamente a usuarios autorizados con el permiso de regularización documental (*Regularizar documentos BYS*).
* **Tipo:** Regla de Negocio / Integridad Documental y Preservación de Estados.

### `RN-SIT-288`: Gobernanza y Administración del Catálogo de Proyectos B&S
* **Descripción:** Gobierna la creación, edición, unicidad y ciclo de vida de los proyectos parametrizados en el subdominio de Búsqueda y Saneamiento:
  1. **Unicidad y Longitud Mínima del Nombre:** El nombre del proyecto es estrictamente obligatorio, debe contener un mínimo de 3 caracteres alfanuméricos y debe ser unívoco a nivel global en el sistema. No se permite el registro ni actualización con nombres duplicados (independientemente del uso de mayúsculas/minúsculas).
  2. **Inactivación Lógica y Preservación de Trazabilidad (Soft-Delete):** La inactivación de un proyecto no elimina físicamente el registro ni afecta las solicitudes de requerimiento de alta históricas o en curso (`HU-SIT-043`, `HU-SIT-044`, `HU-SIT-045`) asociadas al mismo. Un proyecto en estado `Inactivo` queda inmediatamente excluido de las listas desplegables para nuevas solicitudes de alta, pero permanece visible en la reportería histórica y auditoría E2E (`HU-SIT-060`).
  3. **Inactivación Directa As-Is:** La acción de inactivar un proyecto no evalúa ni restringe la existencia de requerimientos de alta previos o en curso (incluso en estado preliminar `Por asignar`), actuando exclusivamente como filtro restrictivo para nuevos registros futuros, tal como opera en el sistema legacy As-Is.
  4. **Reactivación Controlada:** Un proyecto en estado `Inactivo` puede ser conmutado nuevamente a estado `Activo` en cualquier momento por el usuario autorizado, restituyendo su disponibilidad operativa inmediata en los formularios de registro de requerimientos de alta.
  5. **Segregación y Permisos RBAC:** Operación restringida exclusivamente a usuarios con los permisos correspondientes: `Listar proyectos bs`, `Crear proyectos bs`, `Editar proyectos bs` e `Inactivar proyectos bs`.
* **Tipo:** Regla de Negocio Paramétrica / Integridad Referencial y Ciclo de Vida de Catálogo.

### `RN-SIT-289`: Gobernanza de Contratos Marco por Empresa Torrera y Exclusividad de Vigencia
* **Descripción:** Regula la administración de los instrumentos contractuales marco suscritos entre Integratel y las diferentes empresas colaboradoras torreras:
  1. **Atributos Mandatorios de Configuración Contractual:** El registro o actualización de un Contrato Marco exige de forma estricta:
     - `Empresa Torrera`: Selección obligatoria del catálogo oficial de razones sociales proveedoras.
     - `Fechas de Inicio y Fin Contractual`: Fechas válidas en estándar calendario, donde la `Fecha Fin` debe ser cronológicamente mayor o igual a la `Fecha Inicio`.
     - `Tipo de Construcción`: Selección obligatoria entre `Nuevo` (código 1) o `Existente` (código 2).
     - `Construcción`: Sub-modalidad dependiente del tipo (`BTS` para nuevo; `Coubicación Torrero` para existente).
     - `Plazo Contractual`: Duración pactada en años (numérico entero positivo, máximo 50 años).
     - `Número de Contrato`: Campo alfanumérico administrativo opcional (permite registrar contratos en trámite o suscripción preliminar, tal como opera en el sistema legacy As-Is).
  2. **Evaluación Dinámica de Vigencia Contractual:** El estado de vigencia del contrato se autocalcula de forma reactiva comparando la fecha de fin pactada contra la fecha actual del sistema:
     - Si la fecha actual supera a la `Fecha Fin`, el contrato conmuta a **`No vigente`** (`vigencia_contrato = 0`, badge rojo).
     - Si la fecha actual es menor o igual a la `Fecha Fin`, el contrato se mantiene como **`Vigente`** (`vigencia_contrato = 1`, badge verde).
  3. **Regla de Exclusividad e Inactivación Automática de Similares:** Al guardar o actualizar un Contrato Marco que resulte con condición de vigencia activa (`Vigente`), el sistema ejecuta la inactivación lógica automática (`deleted_at = now()`) de cualquier otro contrato marco registrado previamente para la **misma Empresa Torrera, mismo Tipo de Construcción y misma Construcción**. Se ejecuta de forma transparente en servidor sin interrumpir la operación con avisos modales adicionales, garantizando que no coexistan múltiples contratos marco activos que generen ambigüedad tarifaria para una misma torrera y tipología de despliegue.
  4. **Sincronización en Cascada hacia Valores de Renta:** Al modificarse la sub-modalidad de construcción en el contrato marco, el sistema actualiza de manera automática la asociación de construcción en todas las tarifas del preciario vinculadas a dicho contrato.
  5. **Segregación y Permisos RBAC:** Requiere los permisos específicos `Listar contrato marco`, `Crear contrato marco`, `Editar contrato marco` e `Inactivar contrato marco`.
* **Tipo:** Regla Contractual / Exclusividad de Vigencia y Consistencia Paramétrica.

### `RN-SIT-290`: Administración y Gobernanza del Preciario de Valores de Renta de Contratos Marco
* **Descripción:** Gobierna la estructuración y mantenimiento de las matrices de precios de renta predial y arrendamiento de infraestructura que regulan las liquidaciones económicas de sitios celulares:
  1. **Dependencia Jerárquica Contractual:** Ninguna tarifa o valor de renta puede crearse o persistirse de forma aislada; todo registro debe estar inexorablemente asociado al identificador de un Contrato Marco preexistente y vigente.
  2. **Matriz Multidimensional de Tarificación:** La tarifa se discrimina a partir de la combinación única de:
     - Contrato Marco y Empresa Torrera titular.
     - Modalidad de Construcción (`Nuevo` / `Existente`).
     - Tipo de Torre (catálogo maestro de tipologías estructurales: Autosoportada, Monopolo, Mástil, Ventada, etc.).
     - Clasificación de Torre (catálogo maestro de ubicación: `Greenfield`, `Rooftop`, etc.).
     - Rango de Altura: `Altura Mínima` y `Altura Máxima` en metros, expresadas con precisión de hasta dos decimales no negativos (min 0.00 m), donde la altura máxima debe ser mayor o igual a la altura mínima.
  3. **Condiciones del Monto Ofertado:** El importe de la tarifa (`Monto Oferta Prov`) se expresa de forma estricta y exclusiva en moneda nacional (Soles - PEN), debe ser un número decimal con hasta dos cifras decimales y un valor mínimo de S/. 1.00 (sin soporte para monedas extranjeras).
  4. **Vínculo Vinculante con Etapa de Saneamiento y Renta (`RN-SIT-252`):** Las tarifas registradas y actualizadas en este preciario alimentan directamente el cálculo automático de renta en la etapa de Gestión Administrativa (`HU-SIT-052`), bloqueando cualquier fijación discrecional de montos y garantizando el cumplimiento de los acuerdos marco corporativos.
  5. **Permisos y Perfiles Autorizados:** Exclusivo para usuarios con permisos `Listar valores renta`, `Crear valor renta` o `Editar valor renta` (roles: `Administrador Sites Inventory`, `Gestor Contratos B&S`).
* **Tipo:** Regla de Negocio Financiera / Matriz Tarifaria e Integridad de Precios.


















