---
id: "HU-FIJ-232"
title: "Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREVALI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-231"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-020"
legacy_reference:
  route: "/lstItemplanHijoVali"
  permission_db_id: 299
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_validacion.php::itValidar"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-232`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-232` (✅ Entregado)
* **Título de la Historia:** Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modales de Inspección de Hijos (`#modalItemplanHijos`) y Dictamen Evaluativo (`#modalVali`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Desplegar el modal `#modalItemplanHijos` para inspeccionar el listado de obras hijas en estado "Diseño Ejecutado", evaluar de manera independiente y atómica cada frente técnico (**Diseño** y **Operación**) mediante modales interactivos de dictamen con comentario obligatorio y selector de acción (`APROBAR` / `RECHAZAR`), acceder a la auditoría económica mediante el botón `$`, renderizar reactivamente check verde o aspa roja, y en caso de rechazo, mantener visible la obra en `/banIMadreVali`, derivarla a `banIMadreObs` y reactivar automáticamente el lápiz tras la subsanación de la EECC, (✅ Entregado)
* **Valor / Beneficio (Para):** Certificar con rigor la ingeniería de detalle y la factibilidad operativa de cada tramo constructivo, gestionar de manera trazable las observaciones técnicas sin desviar la supervisión de la obra macro, y habilitar el circuito de reevaluación tras la subsanación de la contratista. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Validador titular exclusivo para ambos frentes técnicos (Diseño y Operación).
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Validador zonal.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Supervisión ejecutiva y dirimencia técnica.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Validador especializado en el frente de Operación.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de segundo nivel de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte transversal.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** La contrata evaluada carece de atribuciones para emitir dictámenes o modificar evaluaciones técnicas (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido Evaluación:** `fija:validacion_itemplan_madre:evaluate`
  * **Scope Requerido Análisis Económico:** `fija:analisis_economico:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura de los modales de dictamen y del modal de hijos gobernada por la directiva `*hasPermission="'fija:validacion_itemplan_madre:evaluate'"`. La habilitación del botón `btnAnalisisEconomico` (`$`) se evalúa con `*hasPermission="'fija:analisis_economico:read'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar` resguardado con `@PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")`. Si no cuenta con el permiso, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La evaluación técnica de un ItemPlan Madre no se realiza de forma genérica, sino granular e individualizada sobre cada una de sus obras hijas asociadas. Para cada hijo, se evalúan obligatoriamente dos frentes especializados e independientes: **Diseño** (ingeniería de detalle, metrados, planos As-Built proyectados) y **Operación** (viabilidad constructiva en campo, interferencias y seguridad de planta). La regla de negocio exige que ambos frentes obtengan dictamen favorable (`APROBAR`) para certificar la obra (`RN-FIJ-015`).
* **Paso previo en la operación:** El Gestor presiona el ícono de organigrama `Ver ItemPlan Hijos` en la bandeja `/banIMadreVali` (`HU-FIJ-231`).
* **Paso posterior en la operación:**
  * Si se dictamina `RECHAZAR` en algún frente: el modal renderiza un aspa roja (X), el ItemPlan Madre permanece listado en `/banIMadreVali` y se deriva a `banIMadreObs`. Tras la subsanación de la EECC, el lápiz se reactiva automáticamente para reevaluar (`RN-FIJ-016`, `RN-FIJ-017`).
  * Si se dictamina `APROBAR`: el modal renderiza un check verde; si todos los hijos completan check verde en ambos frentes, se gatilla el cierre de validación (`HU-FIJ-233`).
* **Premisas de Estado:** Los Itemplan hijos se encuentran inmutablemente en estado **"Diseño Ejecutado"**. En cada modal de dictamen es obligatorio registrar un comentario técnico (`MSG-FIJ-682`) y seleccionar la acción (`MSG-FIJ-683`).
* 🚫 **Fuera de Alcance:** La generación dual de Solicitudes de Orden de Compra ante SAP (delegada a `HU-FIJ-233`), la gestión directa de subsanaciones por parte de la contratista en `banIMadreObs`, y la alteración de precios unitarios contractuales (baremos).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`mdl`, `tbl`, `lbl`, `btn`, `cbo`, `txt`, `icn`, `spn`).

### 3.1 Modal `ITEMPLAN HIJOS DEL ITEMPLAN MADRE` (`mdlItemplanHijos`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlItemplanHijos` | Diálogo Modal | Sí | Ventana modal emergente que despliega el desglose de obras hijas asociadas. | Backdrop bloqueante. Muestra spinner de carga reactivo durante la consulta de hijos. | ✅ Entregado |
| `tblItemplanHijos` | Grilla DataTable | Sí | Despliega los Itemplans hijos en sus 10 columnas oficiales. | Grilla interactiva de 10 columnas con ordenamiento y cálculo de totales acumulados. | ✅ Entregado |
| `icnEditarDiseno` | Ícono Interactivo en Fila | Condicional | Abre el modal de dictamen `VALIDACIÓN DE DISEÑO`. Evento `onClick`. | Renderiza ícono de lápiz en la columna `DISEÑO` mientras el frente esté pendiente de dictamen. | ✅ Entregado |
| `icnCheckDiseno` | Ícono de Estado en Fila | No | Muestra el dictamen favorable de diseño. | Check verde que reemplaza al lápiz tras registrar `APROBAR`. | ✅ Entregado |
| `icnAspaDiseno` | Ícono de Estado en Fila | No | Muestra el dictamen de no conformidad de diseño. | Aspa roja (X) que reemplaza al lápiz tras registrar `RECHAZAR`. | ✅ Entregado |
| `icnEditarOperacion` | Ícono Interactivo en Fila | Condicional | Abre el modal de dictamen `VALIDACIÓN DE OPERACIÓN`. Evento `onClick`. | Renderiza ícono de lápiz en la columna `OPERACIÓN` mientras el frente esté pendiente de dictamen. | ✅ Entregado |
| `icnCheckOperacion` | Ícono de Estado en Fila | No | Muestra el dictamen favorable de operación. | Check verde que reemplaza al lápiz tras registrar `APROBAR`. | ✅ Entregado |
| `icnAspaOperacion` | Ícono de Estado en Fila | No | Muestra el dictamen de no conformidad de operación. | Aspa roja (X) que reemplaza al lápiz tras registrar `RECHAZAR`. | ✅ Entregado |
| `btnAnalisisEconomico` | Botón de Acción en Fila | No | Redirige al Análisis Económico de la obra hija (`$`). Evento `onClick`. | Condicionado al permiso *"Analisis Economico"* (`RN-FIJ-020`). Abre `/getAnalisisEconomico?itemplan=[codigo]`. | ✅ Entregado |
| `lblTotalMateriales` | Etiqueta en Pie de Tabla | Sí | Muestra el costo total acumulado de materiales de la totalidad de hijos. | Cálculo reactivo de la sumatoria de `COSTO MATERIALES` en moneda local (`S/`). | ✅ Entregado |
| `lblTotalManoObra` | Etiqueta en Pie de Tabla | Sí | Muestra el costo total acumulado de mano de obra de la totalidad de hijos. | Cálculo reactivo de la sumatoria de `COSTO MANO DE OBRA` en moneda local (`S/`). | ✅ Entregado |
| `btnCerrarModalHijos` | Botón Secundario | Sí | Cierra la ventana modal de hijos y retorna el foco a la bandeja. Evento `onClick`. | Cierra `mdlItemplanHijos` sin alterar el estado en backend. | ✅ Entregado |

### 3.2 Modal de Dictamen Técnico (`mdlDictamen`: Diseño / Operación)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDictamen` | Diálogo Modal de Dictamen | Sí | Ventana modal emergente para capturar la evaluación técnica del frente seleccionado. | Título dinámico: `VALIDACIÓN DE DISEÑO` o `VALIDACIÓN DE OPERACIÓN`. | ✅ Entregado |
| `cboAccion` | Selector Desplegable | Sí | Selecciona el dictamen técnico emitido. Evento `onChange`. | **Obligatorio (`MSG-FIJ-683`).** Opciones exclusivas: `APROBAR` y `RECHAZAR`. | ✅ Entregado |
| `txtComentario` | Área de Texto / TextArea | Sí | Captura el sustento técnico obligatorio de la evaluación. Evento `onInput`. | **Obligatorio (`RN-FIJ-002`, `MSG-FIJ-682`).** Longitud mínima de 5 caracteres. | ✅ Entregado |
| `btnAceptarDictamen` | Botón Primario | Sí | Valida los campos y despacha la transacción `POST` hacia el backend. Evento `onClick`. | Activa spinner `spnDictamen`. Al confirmar, despliega alerta `MSG-FIJ-684`. | ✅ Entregado |
| `btnCancelarDictamen` | Botón Secundario | Sí | Cierra el modal de dictamen descartando el texto ingresado. Evento `onClick`. | Cierra `mdlDictamen` preservando el estado previo del lápiz. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Todo dictamen registra en bitácora inmutable usuario evaluador, estampa temporal, frente evaluado, acción y justificación técnica. | Auditoría / Trazabilidad |
| `RN-FIJ-015` | Validación Atómica y Bipartita por Frente | Todo Itemplan hijo debe ser evaluado y aprobado de forma independiente en dos frentes obligatorios: **Diseño** y **Operación**. Ambos deben lucir check verde para considerarse aptos. | Evaluación / Bloqueante |
| `RN-FIJ-016` | Persistencia en Bandeja y Derivación ante Rechazo | El dictamen de `RECHAZAR` en cualquier frente no retira la obra de `/banIMadreVali`; renderiza aspa roja (X) y deriva automáticamente el expediente a `banIMadreObs` (`MSG-FIJ-687`). | Lógica de Negocio / Derivación |
| `RN-FIJ-017` | Reactivación de Lápiz tras Subsanación de la EECC | Tras la subsanación de observaciones por parte de la contratista en `banIMadreObs`, el sistema rehabilita automáticamente el ícono de lápiz en `/banIMadreVali` para reevaluación. | Ciclo de Vida / Reactivación |
| `RN-FIJ-020` | Acceso Restringido a la Auditoría Económica | La activación del botón `$` en la grilla de hijos está condicionada a la posesión del permiso `"Analisis Economico"`, permitiendo auditar partidas MO/MAT en `/getAnalisisEconomico`. | Seguridad / Permiso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-684`: `"Se valido correctamente"`  
    *(Disparador: Confirmación exitosa del dictamen técnico emitido en backend).*
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-682`: `"Ingrese comentario"`  
    *(Disparador: Intento de guardar en `#modalVali` con el campo `txtComentario` vacío).*
  * `MSG-FIJ-683`: `"Selecione accion"`  
    *(Disparador: Intento de enviar el formulario sin seleccionar entre `APROBAR` y `RECHAZAR`).*
* **Mensaje Informativo de Derivación:**  
  * `MSG-FIJ-687`: `"ItemPlan derivado a Bandeja de Observación por rechazo técnico"`  
    *(Disparador: Gestor TDP emite dictamen `RECHAZAR` en Diseño u Operación).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlItemplanHijos` (Modal de Inspección de Obras Hijas en "Diseño Ejecutado"):**
  * *Función Operativa:* Presentar la grilla de obras hijas con el estado inmutable "Diseño Ejecutado", exponiendo los controles de evaluación bipartita por fila y totalizadores financieros (`RN-FIJ-015`).
  * *Comportamiento de Columnas:*
    * **`DISEÑO`:** Presenta inicialmente el lápiz interactivo `icnEditarDiseno`. Al dictaminar `APROBAR`, se transforma en `icnCheckDiseno` (check verde). Al dictaminar `RECHAZAR`, se transforma en `icnAspaDiseno` (aspa roja X).
    * **`OPERACIÓN`:** Presenta inicialmente el lápiz interactivo `icnEditarOperacion`. Al dictaminar `APROBAR`, se transforma en `icnCheckOperacion` (check verde). Al dictaminar `RECHAZAR`, se transforma en `icnAspaOperacion` (aspa roja X).
    * **`$` (Botón de Análisis Económico):** Botón `btnAnalisisEconomico` por fila que invoca `/getAnalisisEconomico?itemplan=[codigo]` para desglosar baremos y partidas (`RN-FIJ-020`).
    * **Fila de Totales:** En el pie de tabla, `lblTotalMateriales` y `lblTotalManoObra` computan la sumatoria consolidada de la obra macro.
  * *Feedback Visual al Usuario:* Tabla con filas destacadas, transiciones modales fluidas e indicadores de carga.

* **`mdlDictamen` (Modal de Emisión de Dictamen Técnico):**
  * *Función Operativa:* Capturar la decisión técnica del validador (`cboAccion`) y su justificación técnica obligatoria (`txtComentario`).
  * *Evento / Acción Disparadora:* Clic en el lápiz de `DISEÑO` o de `OPERACIÓN` en la fila del hijo.
  * *Validación y Reglas Asociadas:* El selector `cboAccion` es mandatorio (`MSG-FIJ-683`). El campo `txtComentario` es mandatorio (`MSG-FIJ-682`).
  * *Feedback Visual al Usuario:* Al confirmar, botón con spinner `spnDictamen`, toast de confirmación `MSG-FIJ-684` y actualización reactiva inmediata del icono en la tabla de hijos (check verde o aspa roja).

* **Circuito Reactivo ante Rechazo y Reactivación:**
  * Al guardar `RECHAZAR`: El frente muestra aspa roja (X), el ItemPlan Madre permanece listado en `/banIMadreVali` (`RN-FIJ-016`) y se emite la notificación informativa `MSG-FIJ-687`.
  * Al subsanar la contrata en `banIMadreObs`: El backend emite evento WebSocket/SSE y el frontend reactiva automáticamente el icono de lápiz para reevaluar (`RN-FIJ-017`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Arquitectura modal jerárquica gestionada mediante `MatDialog` de Angular Material (Modal Hijos -> Submodal Dictamen).
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `hijosValiSignal`: Almacena la matriz de obras hijas y computa en caliente el estado de cada frente.
  * `totalesEconomicosSignal`: Funciones computadas (`computed()`) que recalculan los totales de MO y Materiales en tiempo real.
  * `evaluandoSignal`: Señal de estado de red durante la confirmación del dictamen.
* **Flujo de Interacción:**
  1. El Gestor pulsa `icnVerHijos` en `/banIMadreVali` y se abre `mdlItemplanHijos`.
  2. Pulsa el lápiz en la columna `DISEÑO` de un hijo. Se abre `mdlDictamen` con el título `VALIDACIÓN DE DISEÑO`.
  3. Selecciona `APROBAR`, redacta el sustento y presiona `btnAceptarDictamen`.
  4. El modal se cierra, aparece el toast `MSG-FIJ-684` y la columna `DISEÑO` luce el check verde.
  5. Repite la acción para `OPERACIÓN`. Si ambos están aprobados, ese hijo queda técnicamente certificado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-232 @smoke @happy_path @aprobar
Escenario: Dictamen aprobatorio exitoso en el frente de Diseño de un Itemplan hijo
  Dado que el Gestor de Integratel se encuentra en el modal "mdlItemplanHijos" visualizando un hijo en estado "Diseño Ejecutado"
  Cuando presiona el ícono de lápiz "icnEditarDiseno" en la columna "DISEÑO"
  Entonces se abre el diálogo modal "mdlDictamen" con el título "VALIDACIÓN DE DISEÑO"
  Cuando selecciona la acción "APROBAR" en "cboAccion" e ingresa el comentario "Ingeniería de detalle conforme con especificaciones técnicas" en "txtComentario"
  Y presiona el botón "btnAceptarDictamen"
  Entonces el microservicio backend persiste el dictamen aprobatorio en base de datos
  Y despliega la notificación toast oficial "MSG-FIJ-684": "Se valido correctamente"
  Y cierra el diálogo "mdlDictamen"
  Y la columna "DISEÑO" de ese hijo reemplaza el lápiz por un check de color verde ("icnCheckDiseno")

@HU-FIJ-232 @happy_path @rechazar
Escenario: Dictamen de rechazo, derivación automática a observaciones y permanencia en bandeja
  Dado que el Gestor presiona el lápiz de "OPERACIÓN" de un Itemplan hijo
  Cuando selecciona la acción "RECHAZAR" en "cboAccion" e ingresa el sustento "No cumple con permisos de cruce de calzada en ATU"
  Y presiona el botón "btnAceptarDictamen"
  Entonces el sistema persiste el rechazo y deriva automáticamente el ItemPlan Madre a "banIMadreObs"
  Y despliega la notificación informativa oficial "MSG-FIJ-687": "ItemPlan derivado a Bandeja de Observación por rechazo técnico"
  Y la columna "OPERACIÓN" del modal reemplaza el lápiz por una marca de aspa roja X ("icnAspaOperacion")
  Y el ItemPlan Madre permanece listado y visible en la bandeja principal "/banIMadreVali"

@HU-FIJ-232 @happy_path @reactivacion_lapiz
Escenario: Reactivación automática del lápiz tras subsanación de la EECC en observaciones
  Dado que un frente técnico de un Itemplan hijo registra un aspa roja X por rechazo previo
  Cuando la Empresa Colaboradora (EECC) completa y registra la subsanación técnica en "banIMadreObs"
  Entonces el sistema reactiva automáticamente el ícono de lápiz en el frente observado en "/banIMadreVali"
  Y el Gestor TDP puede hacer clic nuevamente sobre el lápiz para emitir una nueva reevaluación

@HU-FIJ-232 @negative @validation_comentario
Escenario: Bloqueo de dictamen por omisión del comentario técnico obligatorio
  Dado que el Gestor se encuentra en el modal "mdlDictamen", selecciona "APROBAR" pero deja el campo "txtComentario" vacío
  Cuando presiona el botón "btnAceptarDictamen"
  Entonces el sistema bloquea el guardado
  Y despliega la alerta de advertencia oficial "MSG-FIJ-682": "Ingrese comentario"

@HU-FIJ-232 @negative @validation_accion
Escenario: Bloqueo de dictamen por no seleccionar acción evaluativa
  Dado que el Gestor ingresó un comentario pero mantuvo el selector "cboAccion" sin opción elegida
  Cuando presiona el botón "btnAceptarDictamen"
  Entonces el sistema bloquea la transacción
  Y despliega la alerta de advertencia oficial "MSG-FIJ-683": "Selecione accion"

@HU-FIJ-232 @happy_path @analisis_economico
Escenario: Acceso a la auditoría económica de partidas mediante el botón "$"
  Dado que el usuario posee el permiso "Analisis Economico" y visualiza la grilla de hijos
  Cuando presiona el botón "btnAnalisisEconomico" ("$") en la fila de un hijo
  Entonces el sistema captura el código del Itemplan hijo y abre la vista "/getAnalisisEconomico?itemplan=[codigo]" para auditar el desglose de partidas
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:validacion_itemplan_madre:evaluate`, etc.) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-682`, `MSG-FIJ-683`, `MSG-FIJ-684`, `MSG-FIJ-687`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`mdl`, `tbl`, `lbl`, `btn`, `cbo`, `txt`, `icn`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @aprobar`, `@rechazar`, `@reactivacion_lapiz`, `@validation_comentario`, `@validation_accion` y `@analisis_economico`.
