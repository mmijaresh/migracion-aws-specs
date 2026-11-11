---
id: HU-FIJ-256
title: "Especificación Funcional: Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-036
  - RN-FIJ-038
  - RN-GLO-006
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-256 — Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado para el alta de obras de Planta Interna (perfiles técnicos oficiales con Permiso DB ID 92: `TERRITORIO_INGENIERIA_PIN_GESTOR` [ID 144], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], `TERRITORIO_INGENIERIA_SOPORTE` [ID 126], `TERRITORIO_INGENIERIA_JEFE` [ID 132], `TI_SOPORTE` [ID 149], `DESPLIEGUE_APAGADOS_GESTOR` [ID 104], `MAYORISTA_GESTOR` [ID 113], `OYM_NORORIENTE_GESTOR` [ID 115], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158]; o con Permiso REF-604 en modalidad sin restricción zonal).
* **Quiero:** Completar en el formulario modal interactivo "AGREGAR PLAN OBRA" los parámetros técnicos del proyecto:
  1. Seleccionar la fase presupuestal anual (`cboFase`) y el mes previsto de ejecución (`cboMes`).
  2. Ingresar la sala, piso o ambiente físico en el campo obligatorio Lugar (`txtLugar`), detonando la concatenación reactiva en tiempo real en el campo de solo lectura Nombre del Plan (`txtNombrePlan`) conforme al estándar normativo `[Central] - [Lugar]`.
  3. Seleccionar la fecha de inicio (`dtpFechaInicio`) y obtener la fecha prevista de ejecución (`dtpFechaPrevistaFin`) proyectada automáticamente sumando los días del SLA normativo del subproyecto (SLA estándar de 30 días calendario), permitiendo su ajuste manual fundamentado.
  4. Vincular opcionalmente un código referencial de Itemplan de Planta Externa (`txtItemplanPe`) y adjuntar la documentación técnica probatoria (`uplArchivoEvidencia`, archivos PDF, ZIP, XLSX, DWG de hasta 10 MB) para conformar el expediente preliminar de la obra.
  5. Disponer del control para cerrar o cancelar el formulario (`btnCloseModal`) restableciendo el estado sin persistir información.
* **Para:** Garantizar la estandarización descriptiva del plan de obra en los sistemas de Telefónica, asegurar el cumplimiento de los tiempos normativos de ejecución y conformar el expediente documental preliminar previo a la reserva de cupo y persistencia definitiva de la obra.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el flujo integral de despliegue de infraestructura de Red Fija para Planta Interna (PIN), el Hito 9.1 (`FL-FIJ-RT-REGINDPI`) gobierna la apertura y formalización de nuevas obras en salas de datos, recintos de conmutación MDF y nodos de transporte.

Una vez que el Gestor de Integratel ha seleccionado en el modal "AGREGAR PLAN OBRA" los datos territoriales y de contrata (Proyecto, Subproyecto dependiente, Central/MDF, Zonal y Empresa Colaboradora según `HU-FIJ-255`), la plataforma exige capturar los parámetros operativos y técnicos específicos de la intervención física:

1. **Fase Presupuestal y Mes Previsto:** Permite segmentar el horizonte presupuestal y de planificación de la obra (`cboFase` y `cboMes`).
2. **Ambiente Físico y Concatenación de Nombre:** En salas técnicas coexisten múltiples equipamientos y proyectos de diversos operadores. Por ello, la regla `RN-FIJ-036` exige una nomenclatura homogénea e inequívoca, concatenando automáticamente la denominación oficial de la central con la sala o nivel específico (`txtLugar`), por ejemplo: `15 DE ENERO - SALA DE TRANSMISIÓN PISO 2`.
3. **Control Normativo de Tiempos por SLA:** Las obras de Planta Interna están regidas por cronogramas estrictos de implementación acordados contractualmente. La regla `RN-FIJ-038` automatiza la programación temporal: al marcar la fecha estimada de arranque (`dtpFechaInicio`), el sistema consulta el plazo normativo del subproyecto (SLA estándar de 30 días calendario) y autocompleta la fecha límite de ejecución (`dtpFechaPrevistaFin`), evitando proyecciones temporales inconsistentes o fuera de norma.
4. **Trazabilidad Bimodal y Expediente Probatorio:** Para proyectos convergentes donde una obra de Planta Interna se complementa con obras de canalización o tendido en vía pública, se habilita el enlace referencial con Planta Externa (`txtItemplanPe`). Asimismo, el gestor puede adjuntar planos unifilares, memorias descriptivas o requerimientos formales (`uplArchivoEvidencia`, hasta 10 MB) para respaldo probatorio inicial.
5. **Control de Aborto / Cancelación:** Si el gestor decide no continuar con el alta o requiere verificar datos de campo, el botón "Close" (`#btnCloseModal`) descarta el modal de forma inmediata y limpia el formulario reactivo sin dejar registros huérfanos.

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Componentes de entrada técnica en el formulario modal `#modalRegistrarPlanobra`: selectores `cboFase`, `cboMes`, campo de texto `txtLugar`, campo calculado `txtNombrePlan`, calendarios `dtpFechaInicio` y `dtpFechaPrevistaFin`, campo de enlace `txtItemplanPe`, componente de subida de archivo `uplArchivoEvidencia` y botón de descarte `btnCloseModal`.
  * Lógica reactiva de concatenación de texto determinística: `[Central] + " - " + [Lugar]` en `txtNombrePlan`.
  * Cálculo algorítmico y proyección reactiva de fechas con base en el SLA normativo del subproyecto (SLA estándar de 30 días calendario) y despliegue del mensaje `MSG-FIJ-038B`.
  * Validaciones de fecha: no admitir fechas pasadas mayores a 30 días y obligatoriedad de que la fecha prevista sea mayor o igual a la fecha de inicio.
  * Validación en cliente de archivos probatorios: extensión permitida (`.pdf`, `.zip`, `.xlsx`, `.dwg`) y peso máximo ($\le 10\text{ MB}$, `RN-GLO-006`).
  * Botón de cierre (`btnCloseModal`): cierre de ventana y reseteo completo de controles sin alteración del sistema.
  * Validación de campos obligatorios técnicos al accionar el botón "Save changes" (`btnSavePlanobra`).
* **Fuera del Alcance:**
  * Carga y cascada de Proyecto, Subproyecto, Central, Zonal y EECC (gobernados en `HU-FIJ-255`).
  * Validación bloqueante de cupo disponible por subproyecto y emisión de código unívoco de obra de 10 dígitos (gobernados en `HU-FIJ-257`).
  * Presentación y aprobación de cotización por la contrata EECC (Hito 9.2 de Planta Interna).

---

### 2.2 Wireframe Conceptual del Formulario Modal (Markdown ASCII)

```text
+----------------------------------------------------------------------------------------------------------+
| [MODAL INTERACTIVO: REGISTRAR PLAN OBRA] (#modalRegistrarPlanobra)                                       |
+----------------------------------------------------------------------------------------------------------+
| (Parámetros Territoriales resueltos en HU-FIJ-255):                                                      |
| PROYECTO: [ FTTH PLANTA INTERNA               v ]    SUBPROYECTO: [ FO CABECERAS CENTRAL          v ]   |
| CENTRAL:  [ AR1E - 15 DE ENERO                v ]    ZONAL:       [ AREQUIPA (ReadOnly)            ]     |
| EMPRESA COLABORADORA: [ DOMINION              v ]                                                        |
+----------------------------------------------------------------------------------------------------------+
| PARÁMETROS TÉCNICOS Y PROGRAMACIÓN OPERATIVA (HU-FIJ-256):                                               |
|                                                                                                          |
| FASE PRESUPUESTAL (*):     [ 2026             v ] (#cboFase)                                             |
| MES PREVISTO (*):          [ NOVIEMBRE        v ] (#cboMes)                                              |
|                                                                                                          |
| LUGAR (*):                 [ SALA DE TRANSMISIÓN PISO 2                        ] (#txtLugar)             |
| NOMBRE DEL PLAN:           [ 15 DE ENERO - SALA DE TRANSMISIÓN PISO 2          ] (#txtNombrePlan) (Bloq) |
|                                                                                                          |
| FECHA DE INICIO (*):       [ 2026-11-10       | Cal ] (#dtpFechaInicio)                                  |
| FECHA PREV. EJECUCIÓN (*): [ 2026-12-10       | Cal ] (#dtpFechaPrevistaFin) (Calculada por SLA 30 días) |
|                            (i) MSG-FIJ-038B: Fecha prevista proyectada según SLA normativo (30 días).    |
|                                                                                                          |
| VINCULACIÓN Y ARCHIVO SUSTENTO PROBATORIO (OPCIONAL):                                                    |
| ITEMPLAN PLANTA EXTERNA:   [ 26-0000000452                     ] (Opcional, 10 caract.) (#txtItemplanPe) |
| CARGA DE ARCHIVO:          [ [ Elegir archivo ] Sustento_Sala.pdf              ] (#uplArchivoEvidencia)  |
|                            (Formatos autorizados: PDF, ZIP, XLSX, DWG - Tamaño máx: 10 MB)               |
|                                                                                                          |
| CONTROLES DEL FORMULARIO:                                                                                |
| [ Close ] (#btnCloseModal)                                 [ Save changes ] (Valida y deriva a HU-257)   |
+----------------------------------------------------------------------------------------------------------+
```

---

### 2.3 Catálogo de Componentes y Matriz de Controles UI

| Identificador Control | Etiqueta en Pantalla | Tipo de Componente | Obligatorio | Regla de Interacción y Comportamiento Funcional | Validación y Mensaje Asociado |
|---|---|---|:---:|---|---|
| `cboFase` | FASE PRESUPUESTAL | Menú desplegable (`select`) | Sí | Lista los años de fases presupuestales vigentes (año actual $\pm 1$). Por defecto selecciona el año en curso. | Obligatorio. Si no se selecciona, bloquea la acción de guardado. |
| `cboMes` | MES PREVISTO | Menú desplegable (`select`) | Sí | Lista los 12 meses calendario (Enero a Diciembre). Permite asociar el mes financiero de ejecución de la obra. | Obligatorio. Si no se selecciona, bloquea la acción de guardado. |
| `txtLugar` | LUGAR | Entrada de texto libre (`input text`) | Sí | Permite al Gestor registrar la sala, piso, ambiente físico o rack dentro de la central (ej. `SALA DE TRANSMISIÓN PISO 2`). Máximo 100 caracteres. | Obligatorio. Dispara evento reactivo al tipear para actualizar `txtNombrePlan`. |
| `txtNombrePlan` | NOMBRE DEL PLAN | Entrada de texto (`input text`) | Sí (Auto) | Muestra en tiempo real la cadena resultante: `[Central] + " - " + [Lugar]`. Permanece bloqueado en modo solo lectura (`readonly`). | Automático inmutable. Cumple `RN-FIJ-036`. No editable directamente. |
| `dtpFechaInicio` | FECHA DE INICIO | Selector de fecha (`datepicker`) | Sí | Selector de calendario interactivo para indicar la fecha prevista de inicio de labores. Restringe fechas pasadas mayores a 30 días. | Obligatorio. Al cambiar su valor, dispara el recálculo automático de `dtpFechaPrevistaFin`. |
| `dtpFechaPrevistaFin` | FECHA PREV. EJECUCIÓN | Selector de fecha (`datepicker`) | Sí | Selector de calendario precalculado sumando a la fecha de inicio los días del SLA normativo del subproyecto (30 días estándar). Permite ajuste manual. | Obligatorio. Si está vacío, despliega alerta `MSG-FIJ-9202`. Debe ser $\ge$ `dtpFechaInicio`. |
| `txtItemplanPe` | ITEMPLAN PLANTA EXTERNA | Entrada de texto (`input text`) | No | Campo referencial opcional para enlazar una obra de Planta Externa relacionada. Admite formato estándar de 10 dígitos (ej. `26-0000000452`). | Opcional. Si se ingresa valor, valida formato de código de obra. |
| `uplArchivoEvidencia` | CARGAR ARCHIVO | Selector de archivo (`input file`) | No | Permite al gestor examinar y adjuntar planos, diagramas o memorias técnicas preliminares. Admite formatos `.pdf`, `.zip`, `.xlsx`, `.dwg`. | Opcional. Valida peso $\le 10\text{ MB}$ (`RN-GLO-006`). En caso de sobrepeso despliega `MSG-FIJ-9205`. |
| `btnCloseModal` | Close | Botón Secundario (`button`) | Sí | Cierra inmediatamente la ventana modal, descarta los datos ingresados y limpia el formulario reactivo sin guardar cambios. | Habilitado siempre. Aborta la operación y retorna a la consola base. |
| `btnSavePlanobra` | Save changes | Botón Primario (`button`) | Sí | Evalúa que todos los campos técnicos requeridos estén completos y válidos, y deriva el flujo a la validación de cupo y persistencia de `HU-FIJ-257`. | Habilitado condicionado a la validez de los campos obligatorios. |

---

## 3. Reglas de Negocio Oficiales

### `RN-GLO-001`: Control de Acceso RBAC y Segregación de Funciones (SoD)
* **Descripción:** El formulario modal y los parámetros de registro individual de obra están reservados exclusivamente para el personal técnico oficial de Telefónica / Integratel (TDP) acreditado con Permiso DB ID 92 (`fija:pin:gestor`) o Permiso REF-604 (`fija:pin:nacional`). Los usuarios pertenecientes a empresas colaboradoras (EECC) tienen acceso denegado por principio de Segregación de Funciones.
* **Tipo / Severidad:** Seguridad / Bloqueante.
* **Mensaje:** `MSG-GLO-001: "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."`

### `RN-GLO-002`: Integridad y Auditoría de Documentos Adjuntos
* **Descripción:** Todo archivo técnico adjuntado a través de `uplArchivoEvidencia` debe registrar su hash criptográfico SHA-256, extensión real analizada en servidor, tamaño exacto en bytes, identificador del usuario gestor y marca de tiempo en la bitácora documental de la plataforma.
* **Tipo / Severidad:** Auditoría y Seguridad / Mandatorio.
* **Mensaje:** `MSG-FIJ-9204: "Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador."`

### `RN-FIJ-001`: Segmentación Estricta de Tipología Planta Interna
* **Descripción:** Todas las obras configuradas mediante este formulario corresponden estrictamente a intervenciones dentro de infraestructuras cerradas de Planta Interna (salas MDF, cabeceras de fibra óptica, recintos de conmutación), distinguiéndose de obras en vía pública de Planta Externa.
* **Tipo / Severidad:** Integridad de Dominio / Inmutable.

### `RN-FIJ-036`: Concatenación Determinística de Nombre de Plan
* **Descripción:** Para garantizar la uniformidad en la nomenclatura corporativa de obras de Planta Interna, el campo `txtNombrePlan` no admite ingreso libre directo. Se construye de forma determinística y reactiva en tiempo real concatenando la descripción de la Central seleccionada previamente con el texto capturado en `txtLugar`:
  $$\text{Nombre del Plan} = \text{[Central]} + \text{" - "} + \text{[Lugar]}$$
  El campo `txtLugar` tiene una longitud máxima permitida de 100 caracteres alfanuméricos. Si el usuario borra el contenido de `txtLugar`, el campo `txtNombrePlan` muestra únicamente la descripción de la Central seleccionada.
* **Tipo / Severidad:** Automatización de Formulario / Reactivo.

### `RN-FIJ-038`: Proyección Automática de Fecha Prevista por SLA Normativo
* **Descripción:** Con el fin de evitar estimaciones subjetivas de plazos de ejecución, el formulario automatiza la fecha de término previsto. Al seleccionarse la `dtpFechaInicio`, el sistema consulta el plazo normativo en días calendario asignado al subproyecto (SLA estándar de 30 días calendario) y calcula:
  $$\text{dtpFechaPrevistaFin} = \text{dtpFechaInicio} + \text{SLA Días}$$
  El sistema despliega una notificación informativa reactiva (`MSG-FIJ-038B`) indicando la aplicación del SLA. El Gestor conserva la atribución de ajustar manualmente la fecha resultante si cuenta con sustento técnico de cronograma, requiriéndose siempre que $\text{dtpFechaPrevistaFin} \ge \text{dtpFechaInicio}$. La omisión de la fecha prevista genera la alerta bloqueante `MSG-FIJ-9202`.
* **Tipo / Severidad:** Regla de Negocio / Proyección Temporal.
* **Mensajes:** `MSG-FIJ-038B: "Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."`, `MSG-FIJ-9202: "Debe ingresar la fecha prevista de ejecución."`

### `RN-GLO-006`: Estándar de Archivos y Límites de Carga Probatoria
* **Descripción:** Los documentos técnicos o planos preliminares adjuntados en el formulario deben cumplir con los formatos permitidos (`.pdf`, `.zip`, `.xlsx`, `.dwg`) y no superar el límite máximo de 10 MB (10,485,760 bytes). Cargas que excedan este límite o posean extensiones no autorizadas son interceptadas y bloqueadas de forma preventiva en el navegador del usuario.
* **Tipo / Severidad:** Validación de Infraestructura / Bloqueante.
* **Mensaje:** `MSG-FIJ-9205: "El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido."`

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Modal AGREGAR PLAN OBRA desplegado"]) --> ContextoTerritorial["Parámetros Territoriales resueltos en HU-FIJ-255: Proyecto, Subproyecto, Central, Zonal y EECC"]
    
    ContextoTerritorial --> SelectFaseMes["1. Seleccionar FASE PRESUPUESTAL (cboFase) y MES PREVISTO (cboMes)"]
    SelectFaseMes --> InputLugar["2. Ingresar ambiente físico en LUGAR (txtLugar, máx. 100 caracteres)"]
    
    InputLugar --> ConcatReactiva["RN-FIJ-036: Concatenar en tiempo real: Nombre del Plan = [Central] - [Lugar]"]
    ConcatReactiva --> ReadOnlyPlan["Mostrar NOMBRE DEL PLAN en modo Solo Lectura (txtNombrePlan)"]
    
    ReadOnlyPlan --> PickFechaInicio["3. Seleccionar FECHA DE INICIO en calendario (dtpFechaInicio)"]
    PickFechaInicio --> CheckFechaInicio{"¿Fecha de Inicio válida? (No en pasado mayor a 30 días)"}
    CheckFechaInicio -- "No" --> AlertFechaInicio["Alerta: Fecha de inicio no puede ser anterior a 30 días en el pasado"]
    AlertFechaInicio --> PickFechaInicio
    
    CheckFechaInicio -- "Sí" --> CalcSLA["RN-FIJ-038: Proyectar Fecha Prevista Fin = Fecha Inicio + SLA (30 días)"]
    CalcSLA --> AutoFechaPrev["Autocompletar FECHA PREV. EJECUCIÓN (dtpFechaPrevistaFin) y mostrar MSG-FIJ-038B"]
    
    AutoFechaPrev --> DecideAjusteFecha{"¿Gestor ajusta manualmente Fecha Prevista?"}
    DecideAjusteFecha -- "Sí" --> EditFechaPrev["Modificar fecha prevista en calendario"]
    EditFechaPrev --> ValidaFechas{"¿Fecha Prevista >= Fecha Inicio?"}
    ValidaFechas -- "No" --> AlertFechasCoherencia["Alerta: Fecha prevista debe ser posterior o igual a Fecha Inicio"]
    AlertFechasCoherencia --> EditFechaPrev
    ValidaFechas -- "Sí" --> OptFields
    
    DecideAjusteFecha -- "No" --> OptFields["4. Completar campos opcionales: Itemplan PE y Archivo Probatorio"]
    
    OptFields --> FileSelected{"¿Se seleccionó archivo probatorio?"}
    FileSelected -- "Sí" --> ValidaFile{"RN-GLO-006: ¿Extensión autorizada y peso menor o igual a 10 MB?"}
    ValidaFile -- "No" --> AlertFile["Alerta MSG-FIJ-9205: Archivo supera 10 MB o extensión no permitida"]
    AlertFile --> OptFields
    ValidaFile -- "Sí" --> StagingFile["Cargar archivo a staging seguro y registrar metadata"]
    StagingFile --> UserAction
    
    FileSelected -- "No" --> UserAction{"Acción del Usuario en Modal"}
    
    UserAction -- "Clic en 'Close' (#btnCloseModal)" --> ResetForm["Restablecer formulario reactivo y cerrar modal"]
    ResetForm --> FinCancel(["🔴 Fin: Operación cancelada sin persistencia"])
    
    UserAction -- "Clic en 'Save changes' (#btnSavePlanobra)" --> ValidaOblig{"¿Campos técnicos obligatorios completos? (Fase, Mes, Lugar, Fechas)"}
    ValidaOblig -- "No" --> AlertCampos["Notificar campos requeridos pendientes (MSG-FIJ-9202)"]
    AlertCampos --> UserAction
    
    ValidaOblig -- "Sí" --> DerivaHU257["Derivar transacción a HU-FIJ-257: Validación bloqueante de cupo y persistencia"]
    DerivaHU257 --> FinOk(["🟢 Fin: Parámetros técnicos validados con éxito"])
```

---

## 5. Prototipos y Especificación de Comportamiento To-Be

### 5.1 Cascada y Comportamiento Reactivo del Formulario

El formulario implementa el patrón **Angular Reactive Forms** asegurando un desacoplamiento entre la presentación visual y la lógica de validación interna:

1. **Ciclo de Vida de `txtLugar` y `txtNombrePlan` (`RN-FIJ-036`):**
   * El control `txtNombrePlan` se inicializa con el valor base de la Central seleccionada (`central.nombre`).
   * Al suscribirse al observable `valueChanges` de `txtLugar`, cualquier cambio dispara la función pura:
     $$\text{form.get('nombrePlan').setValue}(`\$\{central.nombre\} - \$\{lugar.trim()\}`, \{ emitEvent: false \})$$
   * Si el usuario borra por completo el texto ingresado en `txtLugar`, el nombre del plan retorna al texto exclusivo de la central.
   * El control `txtNombrePlan` mantiene el atributo `disabled` o la propiedad `readonly` activa, impidiendo modificaciones manuales directas que rompan el estándar corporativo.

2. **Cálculo y Proyección Temporal por SLA (`RN-FIJ-038`):**
   * Al interactuar con el control `dtpFechaInicio`, el formulario toma la fecha seleccionada (`YYYY-MM-DD`).
   * Consulta el plazo en días del subproyecto asignado en el contexto (por defecto 30 días calendario para Planta Interna).
   * Añade algebraicamente 30 días a la fecha seleccionada:
     $$\text{fechaPrevista} = \text{new Date}(\text{fechaInicio.getTime}() + 30 \times 24 \times 60 \times 60 \times 1000)$$
   * Actualiza el valor de `dtpFechaPrevistaFin` y despliega un mensaje contextual informativo:
     ```text
     "Fecha prevista de ejecución proyectada según SLA normativo del subproyecto (30 días)."
     ```
   * Si el usuario altera manualmente `dtpFechaPrevistaFin`, el validador sincrónico `fechaCoherenteValidator` comprueba en tiempo de ejecución que $\text{fechaPrevistaFin} \ge \text{fechaInicio}$; si no se cumple, colorea el borde del control en rojo y desactiva el botón de guardado.

3. **Carga y Validación Preventiva de Archivos (`uplArchivoEvidencia`, `RN-GLO-006`):**
   * Al accionar el explorador de archivos, el componente escucha el evento `change`.
   * Realiza una doble verificación en cliente:
     - **Extensión y Tipo MIME:** Comprueba que la extensión se encuentre en `['.pdf', '.zip', '.xlsx', '.dwg']`.
     - **Tamaño:** Comprueba que `file.size <= 10485760` bytes (10 MB).
   * Si alguna validación falla, cancela la selección, limpia el input y muestra un toast de advertencia con `MSG-FIJ-9205`.
   * Si el archivo es conforme, muestra el nombre del archivo y su tamaño legible (ej. `Sustento_Sala.pdf (2.4 MB)`) con un ícono de check verde y la opción de remover el adjunto mediante un ícono de tacho.

4. **Comportamiento del Botón Close (`btnCloseModal`):**
   * El botón "Close" no ejecuta ninguna petición de red hacia servicios de guardado.
   * Invoca el método `dialogRef.close()`, emite un evento de cancelación y restablece los valores del formulario mediante `this.planobraForm.reset()`.

---

## 6. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Alta estándar con cálculo automático de fechas por SLA
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Modal "AGREGAR PLAN OBRA" abierto con Central "AR1E - 15 DE ENERO" y Subproyecto con SLA de 30 días seleccionados (`HU-FIJ-255`).
* **Paso a Paso:**
  1. El gestor selecciona la Fase presupuestal `2026` y el Mes `Noviembre`.
  2. En el campo `LUGAR`, ingresa: `SALA DE TRANSMISION PISO 2`.
  3. En tiempo real, el campo `NOMBRE DEL PLAN` refleja: `15 DE ENERO - SALA DE TRANSMISION PISO 2`.
  4. En `FECHA DE INICIO`, selecciona en el calendario el `10/11/2026`.
  5. El sistema autocompleta la `FECHA PREV. EJECUCIÓN` con el valor `10/12/2026` (sumando 30 días) y muestra la nota informativa `MSG-FIJ-038B`.
  6. El gestor deja vacíos los campos opcionales y hace clic en `Save changes`.
  7. El formulario valida la conformidad de los campos técnicos y procede al paso de verificación de cupos de `HU-FIJ-257`.

### Caso de Uso 2: Alta con ajuste manual de fecha y archivo técnico probatorio
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El gestor selecciona la Fase presupuestal `2026` y el Mes `Diciembre`.
  2. En `LUGAR`, ingresa: `RACK DE ENERGIA CABECERA ODF`.
  3. El sistema concatena el nombre del plan inmediatamente.
  4. En `FECHA DE INICIO`, marca el `15/11/2026`. El sistema proyecta la fecha prevista para el `15/12/2026`.
  5. Por requerimiento de importación de equipamiento, el gestor ajusta manualmente la `FECHA PREV. EJECUCIÓN` al `30/12/2026`.
  6. En `ITEMPLAN PLANTA EXTERNA`, ingresa el código de trazabilidad PEX: `26-0000000452`.
  7. En `CARGAR ARCHIVO`, selecciona el plano unifilar `Diagrama_ODF.pdf` de 4.8 MB.
  8. El sistema valida el formato y tamaño, confirmando el documento adjunto.
  9. Al pulsar `Save changes`, se derivan los parámetros técnicos completos hacia la fase final de reserva de cupo.

### Caso de Uso 3: Intento de adjuntar archivo que excede el límite de 10 MB
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El gestor se ubica en el control `CARGAR ARCHIVO` y selecciona un archivo CAD `Plano_Integral_Central.dwg` con un tamaño de 18.2 MB.
  2. El cliente intercepta el archivo en el evento de selección antes de enviarlo al servidor.
  3. Despliega la alerta visual en pantalla: `"El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido."` (`MSG-FIJ-9205`).
  4. El archivo es deseleccionado y el control vuelve a su estado inicial (`No se eligió ningún archivo`).
  5. El gestor puede seleccionar un archivo comprimido o continuar sin adjunto.

### Caso de Uso 4: Cancelación de la operación mediante botón Close
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El gestor ha ingresado la fase, lugar y fechas parciales en el modal.
  2. Decide verificar una coordenada de la central antes de continuar y hace clic en el botón `Close`.
  3. El modal se cierra inmediatamente.
  4. El formulario se destruye en memoria y no se envía ninguna transacción al servidor.

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
Característica: Formulario de Parámetros Técnicos, Concatenación de Lugar y Gestión de Adjuntos en Obra PIN

  @smoke @happy_path
  Escenario: Concatenación reactiva determinística del Nombre del Plan
    Dado que el Gestor de Integratel tiene desplegado el modal "AGREGAR PLAN OBRA"
    Y la Central seleccionada es "AR1E - 15 DE ENERO"
    Cuando escribe en el campo LUGAR (#txtLugar) el texto "SALA DE TRANSMISIÓN PISO 2"
    Entonces el campo NOMBRE DEL PLAN (#txtNombrePlan) se actualiza automáticamente con:
      "15 DE ENERO - SALA DE TRANSMISIÓN PISO 2"
    Y el campo NOMBRE DEL PLAN permanece inmutable y bloqueado en modo de solo lectura

  @happy_path
  Escenario: Proyección automática de Fecha Prevista de Ejecución según SLA estándar de 30 días
    Dado que el Gestor ha seleccionado un Subproyecto de Planta Interna con SLA normativo de 30 días calendario
    Cuando selecciona en el calendario de FECHA DE INICIO (#dtpFechaInicio) la fecha "2026-11-10"
    Entonces el sistema autocompleta la FECHA PREV. EJECUCIÓN (#dtpFechaPrevistaFin) con la fecha "2026-12-10"
    Y muestra la notificación informativa reactiva:
      "MSG-FIJ-038B: Fecha prevista de ejecución proyectada según SLA normativo del subproyecto."
    Y permite al Gestor editar manualmente la fecha calculada si se mantiene superior o igual a la fecha de inicio

  @validation @negative
  Escenario: Rechazo de carga de archivo técnico probatorio que supera el límite de 10 MB
    Dado que el Gestor se encuentra en el control de CARGA DE ARCHIVO (#uplArchivoEvidencia)
    Cuando intenta adjuntar el documento "Memoria_General.dwg" con un peso de 14.2 MB
    Entonces el sistema bloquea inmediatamente la carga en el navegador
    Y despliega la alerta visual en pantalla:
      "MSG-FIJ-9205: El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido."
    Y restablece el selector a su estado vacío

  @validation @negative
  Escenario: Validación bloqueante por omisión de Fecha Prevista de Ejecución
    Dado que el Gestor completó la Fase, Mes, Lugar y Fecha de Inicio
    Cuando borra el valor de FECHA PREV. EJECUCIÓN e intenta hacer clic en "Save changes"
    Entonces el sistema interrumpe la acción de guardado
    Y resalta el control de fecha prevista con borde de error
    Y despliega el mensaje de validación:
      "MSG-FIJ-9202: Debe ingresar la fecha prevista de ejecución."

  @happy_path
  Escenario: Cierre y cancelación del modal sin persistencia
    Dado que el Gestor ha ingresado parámetros parciales en el formulario modal
    Cuando hace clic en el botón "Close" (#btnCloseModal)
    Entonces la ventana modal se cierra de inmediato
    Y se descartan todos los datos ingresados en memoria
    Y no se realiza ninguna operación en el backend ni se persisten registros
```

---

## 8. Evidencias Visuales y Referencia As-Is

La presente especificación toma como base la interfaz de producción del modal "REGISTRAR PLAN OBRA" de Planta Interna, disponible en el repositorio oficial:

* **Captura de Referencia de Producción:** [Modal - Registrar plan obra.png](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-256/assets/Modal%20-%20Registrar%20plan%20obra.png)
* **Descripción de la Evidencia As-Is:**
  - Cabecera del modal destacada en color magenta/rojo con el título centrado: `REGISTRAR PLAN OBRA`.
  - Disposición en dos columnas:
    - Columna izquierda: Selectores territoriales (`PROYECTO`, `CENTRAL`, `EMPRESA COLABORADORA`) resueltos en `HU-FIJ-255`.
    - Columna derecha: `SUBPROYECTO`, `ZONAL` (autocompletada) y campo de texto `LUGAR`.
  - Sección media: Campo horizontal ancho `NOMBRE DEL PLAN` generado a partir del lugar.
  - Sección inferior: Controles de fechas operativas (`FECHA DE INICIO` con ícono de calendario y `FECHA PREV.EJECUCION` con texto de ayuda "Pick a date").
  - Enlace y adjunto: Campo de entrada `ITEMPLAN PLANTA EXTERNA` y componente de carga `CARGAR ARCHIVO` con botón nativo "Elegir archivo", texto "No se eligió ningún archivo" y leyenda de límite de archivo.
  - Pie de diálogo: Botones alineados a la derecha: botón secundario `Close` (gris claro) y botón de acción principal `Save changes` (azul marino corporativo).

---

## 9. Matriz de Trazabilidad y Dependencias

| Identificador | Tipo de Dependencia | Módulo / Elemento Relacionado | Descripción del Acoplamiento Funcional |
|---|---|---|---|
| `HL-133` | Épica Madre | Mantenimiento de Proyectos / Registro Obra PIN | Macro-proceso de alta y formalización de obras de Planta Interna. |
| `FL-FIJ-RT-REGINDPI` | Flujo Origen | Hito 9.1 de Red Fija | Flujo rector que modela la secuencia completa desde el botón "AGREGAR PLAN OBRA" hasta el alta. |
| `HU-FIJ-255` | Prerrequisito | Despliegue de Modal y Cascada Territorial | Entrega la selección de Proyecto, Subproyecto, Central y resolución de Zonal y EECC. |
| `HU-FIJ-257` | Sucesora Inmediata | Validación de Cupo y Persistencia | Recibe los parámetros técnicos validados en esta historia para evaluar el cupo anual y formalizar la obra. |
| `RN-FIJ-036` | Regla SSOT | Glosario de Reglas Red Fija | Concatenación determinística del Nombre del Plan. |
| `RN-FIJ-038` | Regla SSOT | Glosario de Reglas Red Fija | Proyección automática de fecha prevista sumando SLA normativo de 30 días. |
| `RN-GLO-006` | Regla SSOT | Reglas Globales | Límite de carga de archivos probatorios $\le 10\text{ MB}$ y extensiones admitidas. |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

### 10.1 Criterios de Preparación Funcional (DoR)
* [x] Catálogo de subproyectos de Planta Interna y su matriz de SLA normativo homologados.
* [x] Reglas de concatenación y proyecciones de fecha alineadas con los analistas de Integratel.
* [x] Política de formatos autorizados y límite de 10 MB validada conforme a directivas de ciberseguridad.

### 10.2 Criterios de Aceptación Funcional (DoD)
* [x] La concatenación en `txtNombrePlan` responde en tiempo real a cada caracter ingresado en `txtLugar` sin parpadeos visuales ni latencias perceptibles.
* [x] El campo `txtNombrePlan` permanece estrictamente protegido contra edición directa.
* [x] Al marcar una fecha de inicio, la fecha prevista se autocompleta sumando 30 días calendario y se despliega la alerta `MSG-FIJ-038B`.
* [x] Se impide la selección de fechas previstas menores a la fecha de inicio.
* [x] El validador de archivos rechaza de inmediato cualquier archivo superior a 10 MB o con extensiones distintas a `.pdf`, `.zip`, `.xlsx`, `.dwg`.
* [x] El botón `Close` aborta la interacción y restablece el modal a su estado inicial sin alterar el backend.
* [x] Cero tags HTML y formato Markdown puro validado bajo estándar Poka-Yoke de Docs-as-Code.
