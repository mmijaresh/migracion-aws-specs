---
id: "HU-FIJ-239"
title: "Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-GETREGITEMOP"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-237"
  - "HU-FIJ-238"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-OP-03"
  - "RN-FIJ-OP-04"
legacy_reference:
  routes:
    - "/getRegItemOp"
    - "/getRegItemOp?zona=true"
  permission_db_id:
    standard: 284
    unrestricted: 423
  endpoint: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::createplanobraop"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-239`  
> **Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-239` (✅ Entregado)
* **Título de la Historia:** Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Registro de Itemplan OP (`/getRegItemOp` y `/getRegItemOp?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Capturar la empresa eléctrica concesionaria, el nombre estructurado de la obra y la fecha de inicio programada, validando que dicha fecha no sea retroactiva frente al sistema (`RN-FIJ-OP-03`), para disparar el guardado definitivo que autogenera el código canónico de 10 dígitos (`[FASE]-[10 DÍGITOS]`) en estado PRE-REGISTRO y lo envía automáticamente a DISEÑO (vinculado a su ItemPlan Madre previamente en "Registrado"), desplegando una ventana modal de confirmación con check verde y conteo de registros correctos, (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el alta del tramo físico de obra pública garantizando la coherencia de cronogramas, la asignación de identificadores unívocos no colisionables y la inicialización correcta del ciclo de vida del hijo (generación en PRE-REGISTRO y pase automático a DISEÑO) para su cotización y diseño técnico. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Alta en modalidad estándar con restricción de zona (`Permiso 284`).
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Alta en modalidad estándar.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Alta jefatural estándar.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Alta operativa en ambas rutas (`284` y `423`).
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de ingeniería en ruta estándar.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`) / `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Super-usuarios operativos con acceso a ambas modalidades (`284` y `423`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las contratas colaboradoras carecen de acceso a la transacción de guardado y alta (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:registro_itemplan_op:write`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** El botón `btnGuardarDatos` evalúa `*hasPermission="'fija:registro_itemplan_op:write'"`. Muestra spinner reactivo `spnGuardando` e inhabilita el botón durante la persistencia.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/obras-publicas/itemplan-hijo` resguardado mediante anotación `@PreAuthorize("hasAuthority('fija:registro_itemplan_op:write')")`. En caso de éxito retorna `HTTP 201 Created` con payload `{ itemplan: "[CODIGO]", status: "OK", count: 1 }`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La creación del Itemplan Hijo representa el punto de partida físico de los tramos constructivos de Obras Públicas. A diferencia del ItemPlan Madre (que nace y se procesa formalmente en estado `Registrado`), el **código del Itemplan Hijo se genera técnicamente en estado `PRE-REGISTRO` y se envía automáticamente a `DISEÑO`**, hito que lo habilita para el ingreso a las bandejas de cotización y formulación de ingeniería técnica de detalle.
* **Paso previo en la operación:** Filiación del ItemPlan Madre (`HU-FIJ-237`) y georreferenciación con resolución de EECC (`HU-FIJ-238`).
* **Paso posterior en la operación:** Una vez confirmado el alta mediante el pop-up de check verde, el Itemplan Hijo queda registrado y enviado a `DISEÑO`, habilitándose para el módulo de cotización y diseño.
* **Premisas de Estado:** La fecha de inicio debe ser $\ge$ fecha actual (`RN-FIJ-OP-03`). Todos los campos obligatorios deben encontrarse diligenciados. El código generado adopta el prefijo de fase activa (`26-`).
* 🚫 **Fuera de Alcance:** La filiación del subproyecto y madre (`HU-FIJ-237`), la georreferenciación en mapa (`HU-FIJ-238`), y la posterior cotización o emisión de órdenes de compra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `dtp`, `btn`, `mdl`, `lbl`, `spn`, `frm`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmDatosOperativos` | Formulario Reactivo | Sí | Agrupa controles de captura comercial, cronograma y submit. | Gestiona el estado de validez y submit reactivo. | ✅ Entregado |
| `cboEmpresaElectrica` | Selector Desplegable | Sí | Catálogo de distribuidoras eléctricas (ej: `ENEL`, `LUZ DEL SUR`, `ELECTRO ORIENTE`). Evento `onSelect`. | Carga asíncrona de empresas eléctricas vigentes. Requerido (`MSG-FIJ-704`). | ✅ Entregado |
| `txtNombrePlan` | Cuadro de Texto | Sí | Denominación formal del tramo de obra. Evento `onInput`. | Formato obligatorio concatenado: `[Cod Madre] - [Distrito] - [Texto libre]`. Requerido. | ✅ Entregado |
| `dtpFechaInicio` | Selector de Fecha / DatePicker | Sí | Fecha programada para el inicio de actividades. Evento `onChange`. | **Validación de Cronograma (`RN-FIJ-OP-03`):** Debe ser $\ge$ fecha actual del sistema. Si es anterior, bloquea y muestra `MSG-FIJ-701`. | ✅ Entregado |
| `txtFechaPrevistaEjecucion` | Cuadro de Texto / Fecha | Sí | Fecha estimada de culminación técnica. | **Bloqueado (solo lectura).** Calculada automáticamente sumando los días de SLA técnico del subproyecto a la fecha de inicio. | ✅ Entregado |
| `txtFase` | Cuadro de Texto | Sí | Muestra el año operativo fiscal en curso (ej: `2026`). | **Bloqueado (solo lectura).** Determina el prefijo del código autogenerado (`26-`). | ✅ Entregado |
| `btnGuardarDatos` | Botón Primario de Acción | Sí | Dispara la validación global y persistencia transaccional. Evento `onClick`. | Ejecuta compuertas de cronograma y consistencia de contratas. Muestra `spnGuardando` durante la petición. | ✅ Entregado |
| `mdlConfirmacionExito` | Diálogo Modal Emergente | No | Pop-up modal con **check verde** que confirma el alta exitosa (`RN-FIJ-OP-04`). | Se despliega tras recibir HTTP 201 exitoso del backend. Bloquea el fondo (backdrop estático). | ✅ Entregado |
| `lblTituloExito` | Etiqueta de Texto | No | Despliega el título con el código creado (`MSG-FIJ-703`). | Texto: `"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"` (ej: `26-1549101018`). | ✅ Entregado |
| `lblSubtituloExito` | Etiqueta de Texto | No | Despliega el conteo de transacciones exitosas. | Texto: `"Registros correctos: 1"`. | ✅ Entregado |
| `btnOkModal` | Botón Primario en Modal | Sí | Cierra la modal y limpia el formulario o redirige. Evento `onClick`. | Cierra `mdlConfirmacionExito` y resetea el formulario para nuevo registro. | ✅ Entregado |
| `spnGuardando` | Spinner de Progreso | No | Indicador visual de persistencia transaccional en backend. | Activo desde el clic en `btnGuardarDatos` hasta la recepción de la respuesta del servidor. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Token JWT vigente con scope `fija:registro_itemplan_op:write`. | Seguridad |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El Itemplan Hijo se crea con auditoría inmutable de usuario, fecha y vínculo al ItemPlan Madre. | Auditoría |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | Prohibición absoluta a contratas (EECC) de interactuar con el guardado de obras públicas. | SoD |
| `RN-FIJ-018` | Desacoplamiento Madre vs. Hijo | El Itemplan Hijo asume la ejecución física de obra (Mano de Obra y Materiales). | Modelo de Dominio |
| `RN-FIJ-OP-03` | Cronograma No Retroactivo | La `FECHA DE INICIO` ingresada debe ser estrictamente mayor o igual a la fecha en curso del sistema. Si es anterior, bloquea emitiendo `MSG-FIJ-701`. | Validación Bloqueante |
| `RN-FIJ-OP-04` | Estructura Canónica, Estado Inicial y Pase a DISEÑO | El código adopta la estructura `[FASE]-[10 DÍGITOS]` (ej: `26-1549101018`). **El código se genera en estado `PRE-REGISTRO` y se envía automáticamente a `DISEÑO`**. Al completarse, despliega modal interactiva con check verde (`MSG-FIJ-703`). | Generación / Estado |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**
  * `MSG-FIJ-703`: Título: `"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"` / Subtexto: `"Registros correctos: 1"` (Modal con check verde tras persistencia exitosa).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-701`: `"Verificar la fecha ingresada"` (Disparado si la fecha de inicio es anterior a la fecha actual o inválida).
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Disparado si faltan campos obligatorios).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento no autorizado).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`dtpFechaInicio` (Selector de Fecha y Control de Cronograma):**
  * *Función Operativa:* Captura la fecha prevista de inicio de los trabajos en campo.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar en el calendario interactivo.
  * *Validación y Reglas Asociadas:* Validador sincrónico `minDate = currentDate`. Si se intenta enviar una fecha anterior, interrumpe el guardado y despliega la alerta modal `MSG-FIJ-701` (*"Verificar la fecha ingresada"*).
  * *Feedback Visual al Usuario:* Al ingresar fecha válida, calcula automáticamente en tiempo real la `txtFechaPrevistaEjecucion` según los días de SLA técnico configurados.

* **`btnGuardarDatos` (Botón de Acción Transaccional):**
  * *Función Operativa:* Ejecuta la cadena de validaciones sincrónicas y asíncronas y solicita la creación de la obra al backend.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Verifica campos obligatorios (`MSG-FIJ-704`), no retroactividad de fecha (`RN-FIJ-OP-03`) y consistencia de contrata (`RN-FIJ-OP-01` en ruta estándar).
  * *Feedback Visual al Usuario:* Botón con spinner `spnGuardando`, cambiando a estado deshabilitado para prevenir clics duplicados.

* **`mdlConfirmacionExito` (Ventana Modal de Confirmación con Check Verde):**
  * *Función Operativa:* Brinda certeza visual y retroalimentación inmediata al Gestor con el identificador de obra generado.
  * *Evento / Acción Disparadora:* Respuesta HTTP 201 exitosa del servidor.
  * *Validación y Reglas Asociadas:* Presenta el código autogenerado con formato `[FASE]-[10 DÍGITOS]` e ícono SVG/vectorial con animación de check verde. El registro genera su código en estado **`PRE-REGISTRO`** y se envía automáticamente a **`DISEÑO`**.
  * *Feedback Visual al Usuario:* Modal emergente centrada con backdrop oscuro que bloquea clics externos. Al pulsar `btnOkModal`, resetea el formulario o redirige a la consola de consulta.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Sección final del formulario. Los campos de cronograma y empresa eléctrica se presentan en disposición horizontal simétrica, finalizando en la barra de acciones inferior con el botón destacado `btnGuardarDatos`.
* **Manejo de Estado Reactivo:** Integración del formulario reactivo general. El cálculo de la fecha prevista se efectúa mediante un Angular Signal computado derivado del control `dtpFechaInicio`. La apertura de `mdlConfirmacionExito` utiliza el servicio `MatDialog`.
* **Flujo de Interacción:**
  1. El gestor selecciona la Empresa Eléctrica y redacta el texto complementario del Nombre del Plan.
  2. Selecciona la Fecha de Inicio en el datepicker; el sistema proyecta inmediatamente la Fecha Prevista de Ejecución.
  3. Hace clic en el botón azul `Guardar Datos`.
  4. El sistema valida el cronograma y consistencia de contrata; si detecta error de fecha, despliega modal con *"Verificar la fecha ingresada"*.
  5. Si todo es conforme, genera el código en estado `PRE-REGISTRO`, lo envía automáticamente a `DISEÑO`, emite el modal emergente con check verde mostrando *"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"*, y al hacer clic en `OK` concluye la operación.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-239 @smoke @happy_path
Escenario: Alta exitosa de Itemplan Hijo generado en PRE-REGISTRO y enviado a DISEÑO
  Dado que el Gestor de Integratel ha completado la filiación de un ItemPlan Madre en estado "Registrado"
  Y ha georreferenciado la obra de forma consistente con la contrata asignada
  Y selecciona la empresa eléctrica "ENEL"
  Y define una fecha de inicio igual o posterior a la fecha actual del sistema
  Cuando hace clic en el botón azul "btnGuardarDatos"
  Entonces el sistema valida que la fecha no sea retroactiva
  Y autogenera un código unívoco de 10 dígitos con el prefijo de fase activa "26-XXXXXXXXXX" en estado "PRE-REGISTRO"
  Y envía automáticamente el nuevo Itemplan Hijo al estado "DISEÑO"
  Y despliega la ventana modal "mdlConfirmacionExito" con check verde
  Y muestra el título "Se ha creado con éxito el ITEMPLAN 26-XXXXXXXXXX" y el subtítulo "Registros correctos: 1"

@HU-FIJ-239 @negative @business_rule
Escenario: Bloqueo de alta por ingreso de fecha de inicio retroactiva
  Dado que el Gestor intenta registrar la obra con una fecha de inicio anterior a la fecha actual del sistema
  Cuando hace clic en el botón "btnGuardarDatos"
  Entonces el sistema bloquea inmediatamente la transacción antes de invocar la persistencia
  Y despliega la alerta modal "MSG-FIJ-701": "Verificar la fecha ingresada"
  Y no genera ningún registro en base de datos manteniendo el formulario en pantalla

@HU-FIJ-239 @negative @validation
Escenario: Bloqueo por omisión de campos requeridos
  Dado que el Gestor deja sin seleccionar la empresa eléctrica o no ingresa el nombre de la obra
  Cuando intenta presionar "btnGuardarDatos"
  Entonces el sistema resalta los controles vacíos con alerta visual de obligatoriedad
  Y muestra el mensaje de validación "MSG-FIJ-704": "Debe completar todos los campos obligatorios del formulario"
  Y desactiva temporalmente el guardado hasta su completitud
```
