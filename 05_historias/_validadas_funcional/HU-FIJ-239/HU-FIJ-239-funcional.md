---
id: HU-FIJ-239
title: "Especificación Funcional: Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-OP-03
  - RN-FIJ-OP-04
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-239 — Validación de Cronograma, Alta Transaccional y Confirmación de Itemplan Hijo

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Capturar los datos operativos del formulario (Empresa Eléctrica, Nombre estructurado del Plan y Fecha de Inicio), verificando reactivamente que la fecha programada no sea retroactiva frente al sistema (`RN-FIJ-OP-03`), para procesar el guardado definitivo que autogenera el código unívoco de 10 dígitos con prefijo de fase activa (`[FASE]-[10 DÍGITOS]`) en estado PRE-REGISTRO y lo envía automáticamente a DISEÑO (`RN-FIJ-OP-04`), desplegando una ventana modal con check verde de confirmación y conteo de registros correctos.
* **Para:** Concluir formalmente el alta del tramo físico de obra pública garantizando la coherencia de cronogramas, la asignación de identificadores canónicos no colisionables y la inicialización correcta del ciclo constructivo en estado DISEÑO para su inmediata cotización y formulación de ingeniería técnica de detalle.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el flujo de despliegue de Red Fija para Obras Públicas, la creación del tramo de obra física (Itemplan Hijo) culmina con la captura de metadatos de cronograma y comerciales, y la asignación del identificador alfanumérico que gobernará la trazabilidad del proyecto durante toda su vida útil.

A diferencia del expediente macro (ItemPlan Madre), el cual se inicializa y liquida formalmente en estado de registro de ingeniería, **el código del Itemplan Hijo se genera técnicamente en estado `PRE-REGISTRO` y es enviado de forma inmediata y automática al estado `DISEÑO`** (`RN-FIJ-OP-04`). Este pase automático es el catalizador que habilita la visibilidad de la obra en las bandejas operativas para la elaboración de la ingeniería de detalle, el costeo y la posterior adjudicación de órdenes de compra (OC) de Mano de Obra y Materiales.

Adicionalmente, el sistema exige garantizar que los compromisos de fecha en vía pública no posean desfases temporales con fechas pasadas (`RN-FIJ-OP-03`), proporcionando un mecanismo visual claro de confirmación con check verde para el operador.

### 2.1 Matriz de Componentes de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `frmDatosOperativos` | Formulario Reactivo | Sí | Contenedor que agrupa la sección inferior de captura y acción. | Gestiona el estado de validez de campos mandatorios y submit. |
| `cboEmpresaElectrica` | Selector Desplegable | Sí | Catálogo de distribuidoras eléctricas (ej: `ENEL`, `LUZ DEL SUR`, `ELECTRO ORIENTE`). Evento `onSelect`. | Carga asíncrona de concesionarias vigentes. Campo requerido (`MSG-FIJ-704`). |
| `txtNombrePlan` | Cuadro de Texto | Sí | Denominación estructurada del tramo de obra. Evento `onInput`. | Formato obligatorio concatenado: `[Cod Madre] - [Distrito] - [Texto libre]`. Requerido. |
| `dtpFechaInicio` | Selector de Fecha / DatePicker | Sí | Fecha programada para el inicio de trabajos en campo. Evento `onChange`. | **Validación de Cronograma (`RN-FIJ-OP-03`):** Debe ser $\ge$ fecha actual del sistema. Si es retroactiva, bloquea con `MSG-FIJ-701`. |
| `txtFechaPrevistaEjecucion` | Cuadro de Texto / Fecha | Sí | Fecha estimada de término de la obra. | **Bloqueado (solo lectura).** Proyectada reactivamente sumando el SLA técnico del subproyecto a la fecha de inicio. |
| `txtFase` | Cuadro de Texto | Sí | Muestra el año operativo fiscal en curso (ej: `2026`). | **Bloqueado (solo lectura).** Determina el prefijo del código autogenerado (`26-`). |
| `btnGuardarDatos` | Botón Primario de Acción | Sí | Dispara la validación global y persistencia transaccional. Evento `onClick`. | Ejecuta compuertas de cronograma y consistencia de contratas. Muestra `spnGuardando` durante el guardado. |
| `spnGuardando` | Indicador de Carga | No | Spinner de progreso visual durante la persistencia. | Activo desde el clic en `btnGuardarDatos` hasta la respuesta del servidor. |
| `mdlConfirmacionExito` | Diálogo Modal Emergente | No | Pop-up modal con **check verde** que confirma el alta exitosa (`RN-FIJ-OP-04`). | Se despliega tras la respuesta exitosa del servidor. Bloquea el fondo con backdrop estático. |
| `lblTituloExito` | Etiqueta de Texto | No | Despliega el título con el código creado (`MSG-FIJ-703`). | Texto institucional: `"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"` (ej: `26-1549101018`). |
| `lblSubtituloExito` | Etiqueta de Texto | No | Despliega el conteo de transacciones exitosas. | Texto: `"Registros correctos: 1"`. |
| `btnOkModal` | Botón Primario en Modal | Sí | Cierra la modal y reinicia el formulario o redirige. Evento `onClick`. | Cierra `mdlConfirmacionExito` y resetea los controles para un nuevo registro. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** La ejecución del guardado exige token JWT con permiso de escritura de obras públicas (`fija:registro_itemplan_op:write`). La ausencia de credenciales emite `MSG-FIJ-691` o `MSG-FIJ-692`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** El alta de la obra almacena de forma inmutable el usuario del Gestor TDP creador, la estampa de tiempo precisa, las coordenadas geográficas, la central telefónica y el vínculo indeleble hacia el ItemPlan Madre.
* **`RN-FIJ-001` (Control de Acceso por Módulo y SoD):** Prohibición terminante a usuarios con rol de contrata externa (`TERRITORIO_INGENIERIA_CONTRATAS`) para ejecutar el alta o registro de nuevas obras.
* **`RN-FIJ-002` (Trazabilidad y Auditoría de Estados de Obra):** Toda transición de estado generada durante el alta se documenta cronológicamente en la bitácora de auditoría.
* **`RN-FIJ-018` (Principio de Desacoplamiento Madre vs. Hijo):** El Itemplan Hijo hereda la filiación de Obras Públicas pero se desvincula presupuestalmente de los expedientes de ingeniería de la madre, naciendo con el propósito exclusivo de ejecutar las obras físicas de campo (Mano de Obra y Materiales).
* **`RN-FIJ-OP-03` (Cronograma No Retroactivo):** La `FECHA DE INICIO` ingresada debe ser **estrictamente mayor o igual a la fecha actual del sistema** (**Fecha Inicio** $\ge$ **Fecha Actual**). Si el Gestor ingresa una fecha anterior o inválida, el sistema bloquea inmediatamente la transacción mostrando la alerta modal:
  > *"Verificar la fecha ingresada"* (`MSG-FIJ-701`).
* **`RN-FIJ-OP-04` (Estructura Canónica, Estado Inicial y Pase a DISEÑO):** Superadas las validaciones de cronograma y consistencia de contratas, el sistema realiza:
  1. La autogeneración del código de obra bajo la estructura canónica `[FASE]-[10 DÍGITOS]` (ej: `26-1549101018`).
  2. La creación inicial del registro en estado **`PRE-REGISTRO`**.
  3. El envío automático e inmediato de la obra al estado **`DISEÑO`** (listo para cotización y diseño técnico).
  4. La apertura de una ventana modal emergente con **ícono de check verde**:
     * Título principal: *"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"*
     * Subtítulo: *"Registros correctos: 1"*
     * Botón de acción: *"OK"* (`MSG-FIJ-703`).

### 3.2 Mensajería Oficial del Sistema

* `MSG-FIJ-703`: Título: *"Se ha creado con éxito el ITEMPLAN [CÓDIGO]"* / Subtexto: *"Registros correctos: 1"* (Ventana modal con check verde de confirmación exitosa).
* `MSG-FIJ-701`: *"Verificar la fecha ingresada"* (Alerta modal bloqueante ante fecha retroactiva o inválida).
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"* (Alerta por campos mandatorios incompletos).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Caducidad del token de sesión).
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* (Falta de autorización de escritura).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Validación de Cronograma, Persistencia y Confirmación

```mermaid
flowchart TD
    Start(["🟢 Inicio: Georreferenciación resuelta en HU-FIJ-238"]) --> FillData["Gestor completa datos operativos:<br>• Empresa Eléctrica<br>• Nombre del Plan<br>• Fecha de Inicio"]
    
    FillData --> CalcDate["Calcular reactivamente txtFechaPrevistaEjecucion según SLA"]
    CalcDate --> ClickSave["Gestor hace clic en botón azul 'Guardar Datos'"]
    
    ClickSave --> ValidateFields{"¿Campos obligatorios completos?"}
    ValidateFields -->|No| WarnFields["⚠️ Alerta: MSG-FIJ-704<br>'Debe completar todos los campos obligatorios'"]
    WarnFields --> EndErr(["🔴 Fin: Formulario Pendiente"])
    
    ValidateFields -->|Sí| CheckDate{"¿Fecha Inicio >= Fecha Actual?<br>(RN-FIJ-OP-03)"}
    CheckDate -->|No: Retroactiva| AlertDate["⚠️ Alerta Modal: MSG-FIJ-701<br>'Verificar la fecha ingresada'"]
    AlertDate --> EndErr
    
    CheckDate -->|Sí: Conforme| CheckRoute{"¿Modalidad Estándar (/getRegItemOp)?"}
    
    CheckRoute -->|Sí| CheckEecc{"¿EECC Hijo == EECC Madre?<br>(RN-FIJ-OP-01)"}
    CheckEecc -->|No| AlertEecc["⚠️ Alerta Modal: MSG-FIJ-702<br>'La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.'"]
    AlertEecc --> EndErr
    
    CheckEecc -->|Sí| ProcessCreation["Iniciar persistencia transaccional (spnGuardando activo)"]
    CheckRoute -->|No: Sin Restricción| ProcessCreation
    
    ProcessCreation --> GenCode["⚙️ Autogenerar Código Canónico:<br>[FASE]-[10 DÍGITOS] (ej: 26-1549101018)"]
    GenCode --> InsertPreReg["💾 Persistir registro en estado PRE-REGISTRO"]
    InsertPreReg --> UpdateDiseno["🔄 Actualizar y enviar automáticamente a estado DISEÑO (RN-FIJ-OP-04)"]
    
    UpdateDiseno --> ShowModal["✅ Desplegar Modal con Check Verde (MSG-FIJ-703):<br>'Se ha creado con éxito el ITEMPLAN [CÓDIGO]'<br>'Registros correctos: 1'"]
    ShowModal --> ClickOk["Gestor presiona botón 'OK'"]
    ClickOk --> ResetForm["Limpiar formulario y preparar para nuevo registro"]
    ResetForm --> EndSuccess(["🟢 Fin: Obra Creada y Enviada a DISEÑO"])
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual del Panel de Datos Operativos (`frmDatosOperativos`)

La sección inferior del formulario de registro se distribuye de forma armónica en una disposición de dos columnas para los metadatos y una barra de acciones de cierre:

1. **Fila 1 (Concesión y Denominación):**
   * **Selector `cboEmpresaElectrica`:** Menú desplegable interactivo con las distribuidoras autorizadas (`ENEL`, `LUZ DEL SUR`, `ELECTRO ORIENTE`, `ELECTRONORTE`, etc.). Muestra placeholder *"Seleccione Empresa Eléctrica"*.
   * **Campo `txtNombrePlan`:** Cuadro de texto amplio. Se pre-estructura automáticamente con `[Código Madre] - [Distrito] - ` y permite al gestor redactar la descripción del tramo físico (ej: `M-26-10-016 - MIRAFLORES - TRAMO COLECTOR 01`).

2. **Fila 2 (Cronograma de Obra y Fase):**
   * **Selector `dtpFechaInicio`:** Componente de selección de fecha con calendario emergente (DatePicker). El componente restringe visualmente las fechas anteriores al día en curso.
   * **Campo `txtFechaPrevistaEjecucion`:** Cuadro de solo lectura con fondo atenuado. Al seleccionar la fecha de inicio, calcula al instante la fecha estimada proyectando los días de SLA técnico del subproyecto.
   * **Campo `txtFase`:** Cuadro bloqueado de solo lectura que presenta el año operativo en curso (ej: `2026`).

3. **Barra de Acciones Inferior:**
   * Botón primario azul `btnGuardarDatos` (*"Guardar Datos"*), centrado o alineado a la derecha, con ícono de disco o guardar. Al pulsarlo, se deshabilita temporalmente y muestra el indicador giratorio `spnGuardando`.

### 5.2 Ventana Modal de Confirmación Exitosa (`mdlConfirmacionExito`)

Al completarse el guardado, la interfaz despliega una ventana modal interactiva superpuesta:
* **Cabecera Visual:** Círculo verde con animación de check SVG corporativo (`stroke-dasharray`).
* **Título Principal (`lblTituloExito`):** Tipografía destacada en negrita: `"Se ha creado con éxito el ITEMPLAN 26-1549101018"`.
* **Subtítulo Informativo (`lblSubtituloExito`):** Texto en gris oscuro: `"Registros correctos: 1"`.
* **Botón de Acción (`btnOkModal`):** Botón azul ancho con la leyenda `"OK"`. Al pulsarlo, cierra la ventana modal y restablece el formulario en su estado inicial limpio.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Alta Exitosa de Itemplan Hijo en Modalidad Estándar
1. El gestor TDP ha completado la filiación de la madre `M-26-10-016` y la georreferenciación en Miraflores con contrata coincidente `DOMINION`.
2. En la sección de datos operativos, selecciona `ENEL` en `cboEmpresaElectrica`.
3. Ingresa en `txtNombrePlan` el texto `M-26-10-016 - MIRAFLORES - TRAMO 01`.
4. Selecciona en `dtpFechaInicio` una fecha programada (ej: dentro de 5 días hábiles).
5. El sistema calcula inmediatamente la fecha prevista de ejecución sumando 30 días de SLA.
6. El gestor hace clic en el botón azul `Guardar Datos`.
7. El sistema verifica que la fecha no es retroactiva y que la contrata coincide con la de la madre.
8. El backend genera el código `26-1549101018` en estado `PRE-REGISTRO` y lo envía automáticamente a `DISEÑO`.
9. Se despliega la ventana modal emergente con check verde: *"Se ha creado con éxito el ITEMPLAN 26-1549101018"*, *"Registros correctos: 1"*.
10. El gestor presiona `OK` y la pantalla queda lista para una nueva gestión.

### Escenario 2: Intento de Guardado con Fecha de Inicio Retroactiva (`RN-FIJ-OP-03`)
1. El gestor completa los campos de la obra e ingresa por error una fecha de inicio correspondiente a la semana pasada.
2. Hace clic en el botón `Guardar Datos`.
3. El frontend y backend interceptan la anomalía antes de emitir cualquier inserción en base de datos.
4. El sistema despliega la alerta modal de advertencia:
   > *"Verificar la fecha ingresada"* (`MSG-FIJ-701`).
5. La transacción no se efectúa y los datos ingresados se mantienen en pantalla para que el operador seleccione una fecha válida.

### Escenario 3: Omisión de Campos Obligatorios
1. El gestor intenta presionar directamente el botón `Guardar Datos` sin seleccionar la empresa eléctrica distribuidora.
2. El sistema detecta el campo mandatorio pendiente.
3. Resalta en rojo el borde de `cboEmpresaElectrica` y despliega el mensaje de aviso:
   > *"Debe completar todos los campos obligatorios del formulario"* (`MSG-FIJ-704`).
4. La petición al servidor se cancela de forma inmediata.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-239 @smoke @happy_path
Escenario: Alta exitosa de Itemplan Hijo generado en PRE-REGISTRO y enviado a DISEÑO
  Dado que el Gestor de Integratel ha completado la filiación de un ItemPlan Madre en estado "Registrado"
  Y ha georreferenciado la obra de forma consistente con la contrata asignada
  Y selecciona la empresa eléctrica "ENEL" en "cboEmpresaElectrica"
  Y define una fecha de inicio igual o posterior a la fecha actual del sistema en "dtpFechaInicio"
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

@HU-FIJ-239 @security @sod
Escenario: Bloqueo de guardado para contratas externas
  Dado que una entidad externa con rol "TERRITORIO_INGENIERIA_CONTRATAS" intenta disparar la acción de guardado
  Cuando el sistema verifica las autorizaciones de escritura
  Entonces rechaza la solicitud emitiendo "MSG-FIJ-692"
  Y no permite la persistencia de la obra
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Rutas Legacy:** `/getRegItemOp` (Permiso 284) y `/getRegItemOp?zona=true` (Permiso 423).
* **Controlador Legacy:** `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::createplanobraop`.
* **Comportamiento As-Is Identificado:**
  * En la versión legacy, el guardado ejecutaba múltiples queries directas sin bloque transaccional atómico, generando ocasionalmente desincronización entre el código aleatorio y las tablas de detalle.
  * La ventana modal era un pop-up simple de SweetAlert que no garantizaba la actualización del estado de memoria en navegadores modernos.
* **Mejora To-Be Implementada:**
  * Transacción ACID atómica en Spring Boot 3 que asegura la creación en `PRE-REGISTRO` y transición inmediata a `DISEÑO`.
  * Integración de `MatDialog` desacoplado en Angular 18+ con check animado SVG y accesibilidad WCAG 2.1 AA.
  * Bloqueo anti-doble clic en el botón de submit para impedir solicitudes concurrentes.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-GETREGITEMOP` (Registro de Itemplan Obras Públicas).
* **Historias Previas Requeridas:**
  * `HU-FIJ-237` (Capacidad 1): Filiación de subproyecto e ItemPlan Madre (paraguas financiero).
  * `HU-FIJ-238` (Capacidad 2): Georreferenciación cartográfica y resolución territorial de contratas.
* **Procesos Sucesivos:**
  * Habilitación inmediata en bandejas de cotización y formulación de diseño técnico (`estado = DISEÑO`).
* **Dependencias de Catálogo Transversal:**
  * Catálogo de empresas eléctricas concesionarias de red fija.
  * Generador de secuencias aleatorias no colisionables para códigos de obra.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Controles y eventos de interfaz normalizados bajo nomenclatura Java/.NET (`frm`, `cbo`, `txt`, `dtp`, `btn`, `mdl`, `lbl`, `spn`).
  - [x] Reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-018`, `RN-FIJ-OP-03`, `RN-FIJ-OP-04` incorporadas.
  - [x] Diagrama Mermaid nativo validado con sintaxis poka-yoke.
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Validación de fecha no retroactiva probada con alerta `MSG-FIJ-701`.
  - [ ] Autogeneración de código canónico `26-XXXXXXXXXX` verificada en ambientes integrados.
  - [ ] Doble ciclo de estado (`PRE-REGISTRO` $\rightarrow$ `DISEÑO`) comprobado en base de datos.
  - [ ] Ventana modal interactiva con check verde (`MSG-FIJ-703`) validada en frontend.
