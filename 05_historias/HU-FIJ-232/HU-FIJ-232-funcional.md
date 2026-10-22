---
id: HU-FIJ-232
title: "Especificación Funcional: Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-017
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-232 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-232`  
> **Título:** Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-231` (Carga Automática y Consulta de ItemPlan Madre para Validación Técnica)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Desplegar el modal `#modalItemplanHijos` para inspeccionar el listado de obras hijas en estado "Diseño Ejecutado", evaluar de manera independiente y atómica cada frente técnico (**Diseño** y **Operación**) mediante modales interactivos de dictamen con comentario obligatorio y selector de acción (`APROBAR` / `RECHAZAR`), acceder a la auditoría económica mediante el botón `$`, renderizar reactivamente check verde o aspa roja, y en caso de rechazo, mantener visible la obra en `/banIMadreVali`, derivarla a `banIMadreObs` y reactivar automáticamente el lápiz tras la subsanación de la EECC,
* **Para:** Certificar con rigor la ingeniería de detalle y la factibilidad operativa de cada tramo constructivo, gestionar de manera trazable las observaciones técnicas sin desviar la supervisión de la obra macro, y habilitar el circuito de reevaluación tras la subsanación de la contratista.

---

## 2. Contexto Operativo y Alcance de Negocio

La certificación de viabilidad técnica de una obra pública macro no puede concebirse como un visto bueno global e indiscriminado. En proyectos de infraestructura y red fija, cada obra madre se desglosa en múltiples tramos constructivos u obras hijas especializadas.

Por ello, la evaluación técnica se rige bajo el principio de **Evaluación Bipartita e Independiente (`RN-FIJ-015`)**: cada expediente hijo debe ser examinado en dos dimensiones críticas:
1. **Frente de Diseño:** Certifica la consistencia de la ingeniería de detalle, los planos de planta externa, la memoria descriptiva de cálculo y el cómputo métrico de materiales.
2. **Frente de Operación:** Certifica la viabilidad física constructiva en campo, la mitigación de interferencias con redes de terceros (agua, gas, energía), la disponibilidad de accesos viales y el cumplimiento de normativas municipales y de tránsito (MTC / ATU).

Para cada frente, el Gestor de Integratel emite su dictamen individual:
* Si aprueba (`APROBAR`), el sistema sustituye el ícono de lápiz por un **check de color verde**.
* Si rechaza (`RECHAZAR`), el sistema coloca un **aspa de color rojo (X)**, preserva visible la obra en la bandeja principal (`RN-FIJ-016`) y deriva automáticamente el expediente a la bandeja de observaciones (`banIMadreObs`). Cuando la empresa contratista subsana documentalmente el reparo, el sistema rehabilita de forma automática el ícono de lápiz en la bandeja de validación para permitir una nueva reevaluación (`RN-FIJ-017`).

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Apertura del modal interactivo `mdlItemplanHijos` ("ITEMPLAN HIJOS DEL ITEMPLAN MADRE") al pulsar el ícono de organigrama en la bandeja principal.
  * Renderizado de la tabla de 10 columnas oficiales de obras hijas, todas en estado inmutable "Diseño Ejecutado".
  * Despliegue de la fila de totales al pie de la tabla con la sumatoria consolidada de Mano de Obra y Materiales.
  * Despliegue interactivo del lápiz inicial en las columnas de Diseño y Operación.
  * Apertura de los modales de dictamen dedicados (`VALIDACIÓN DE DISEÑO` y `VALIDACIÓN DE OPERACIÓN`).
  * Validación bloqueante del comentario técnico obligatorio (`MSG-FIJ-682`) y de la acción mandatoria (`MSG-FIJ-683`).
  * Persistencia del dictamen y actualización visual reactiva a check verde (Aprobado) o aspa roja (Rechazado).
  * Derivación automática a la bandeja de observaciones ante cualquier rechazo técnico (`MSG-FIJ-687`).
  * Reactivación automática del lápiz de dictamen tras la subsanación registrada por la contratista (`RN-FIJ-017`).
  * Enlace directo a la auditoría económica de partidas (`$`) para usuarios con atribuciones vigentes (`RN-FIJ-020`).
  * Exclusión terminante a empresas colaboradoras contratistas de la emisión de dictámenes (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * El cierre total de validación y generación automática dual de Solicitudes de Orden de Compra ante SAP ERP (delegado a `HU-FIJ-233`).
  * La pantalla de registro de subsanaciones de la contratista en `banIMadreObs`.
  * La modificación de precios unitarios o baremos del catálogo contractual.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`mdl`, `tbl`, `lbl`, `btn`, `cbo`, `txt`, `icn`, `spn`).

### 3.1 Modal `ITEMPLAN HIJOS DEL ITEMPLAN MADRE` (`mdlItemplanHijos`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlItemplanHijos` | Diálogo Modal | Sí | Ventana modal emergente que expone el desglose de tramos hijos. | Backdrop bloqueante. Muestra spinner de carga mientras se recupera el listado. |
| `tblItemplanHijos` | Grilla DataTable | Sí | Despliega los Itemplans hijos en sus 10 columnas oficiales. | Grilla interactiva con alternancia visual y fila de totales al pie. |
| `icnEditarDiseno` | Ícono en Fila | Condicional | Abre el modal de dictamen `VALIDACIÓN DE DISEÑO`. Evento `onClick`. | Renderiza un ícono de lápiz mientras el frente de diseño esté pendiente de evaluación. |
| `icnCheckDiseno` | Ícono de Estado | No | Certifica el dictamen de aprobación técnica de diseño. | Check de color verde que sustituye al lápiz tras registrar `APROBAR`. |
| `icnAspaDiseno` | Ícono de Estado | No | Manifiesta el dictamen de rechazo técnico de diseño. | Aspa roja (X) que sustituye al lápiz tras registrar `RECHAZAR`. |
| `icnEditarOperacion` | Ícono en Fila | Condicional | Abre el modal de dictamen `VALIDACIÓN DE OPERACIÓN`. Evento `onClick`. | Renderiza un ícono de lápiz mientras el frente de operación esté pendiente de evaluación. |
| `icnCheckOperacion` | Ícono de Estado | No | Certifica el dictamen de aprobación operativa en campo. | Check de color verde que sustituye al lápiz tras registrar `APROBAR`. |
| `icnAspaOperacion` | Ícono de Estado | No | Manifiesta el dictamen de rechazo operativo en campo. | Aspa roja (X) que sustituye al lápiz tras registrar `RECHAZAR`. |
| `btnAnalisisEconomico` | Botón de Fila | No | Acceso a la auditoría económica de la obra hija (`$`). Evento `onClick`. | Condicionado al permiso *"Analisis Economico"* (`RN-FIJ-020`). Abre `/getAnalisisEconomico?itemplan=[codigo]`. |
| `lblTotalMateriales` | Etiqueta en Pie | Sí | Sumatoria acumulada del costo de materiales de todos los hijos. | Cálculo reactivo en moneda local (`S/`). |
| `lblTotalManoObra` | Etiqueta en Pie | Sí | Sumatoria acumulada del costo de mano de obra de todos los hijos. | Cálculo reactivo en moneda local (`S/`). |
| `btnCerrarModalHijos` | Botón Secundario | Sí | Cierra el diálogo modal y retorna el foco a la bandeja. Evento `onClick`. | Cierra la ventana emergente sin alterar estados. |

### 3.2 Modal de Dictamen Técnico (`mdlDictamen`: Diseño / Operación)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlDictamen` | Diálogo Modal de Dictamen | Sí | Ventana modal emergente para registrar la decisión evaluativa. | Título dinámico: `VALIDACIÓN DE DISEÑO` o `VALIDACIÓN DE OPERACIÓN`. |
| `cboAccion` | Selector Desplegable | Sí | Captura la decisión tomada por el Gestor. Evento `onChange`. | **Mandatorio (`MSG-FIJ-683`).** Opciones exclusivas: `APROBAR` y `RECHAZAR`. |
| `txtComentario` | Área de Texto / TextArea | Sí | Captura la justificación técnica pericial del dictamen. Evento `onInput`. | **Mandatorio (`RN-FIJ-002`, `MSG-FIJ-682`).** Longitud mínima de 5 caracteres. |
| `btnAceptarDictamen` | Botón Primario | Sí | Valida campos y persiste la transacción. Evento `onClick`. | Activa spinner de carga. Al confirmar, emite toast de éxito `MSG-FIJ-684`. |
| `btnCancelarDictamen` | Botón Secundario | Sí | Descarta los cambios y cierra el modal de dictamen. Evento `onClick`. | Cierra `mdlDictamen` preservando el estado previo del lápiz. |

### 3.3 Columnas Oficiales del Modal de Hijos (10 Columnas)

1. **`DISEÑO`:** Ícono interactivo de evaluación (Lápiz inicial / Check verde para Aprobado / Aspa roja X para Rechazado).
2. **`OPERACIÓN`:** Ícono interactivo de evaluación (Lápiz inicial / Check verde para Aprobado / Aspa roja X para Rechazado).
3. **`$`:** Botón de acceso directo a la auditoría económica de partidas (`btnAnalisisEconomico`).
4. **`ITEMPLAN`:** Código único identificador de la obra hija.
5. **`PROYECTO`:** Proyecto corporativo asignado (`OBRAS PUBLICAS`).
6. **`SUBPROYECTO`:** Subproyecto técnico asociado.
7. **`EECC`:** Empresa Colaboradora contratista responsable del tramo hijo.
8. **`ESTADO`:** Estado inmutable fijado en "Diseño Ejecutado".
9. **`COSTO MATERIALES`:** Importe acumulado de materiales (MAT) en soles (`S/`).
10. **`COSTO MANO DE OBRA`:** Importe acumulado de mano de obra (MO) en soles (`S/`).

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con credenciales vigentes y perfiles autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente, el sistema bloquea el acceso emitiendo error de autorización.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición de evaluación técnica exige portar token de autenticación íntegro y vigente con claims de red Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso oficial `299` gobierna el módulo. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la evaluación técnica o modificación de dictámenes bajo política de segregación de funciones (SoD).
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Todo dictamen emitido (Aprobar o Rechazar) registra de forma inmutable el usuario evaluador, estampa temporal oficial UTC, frente técnico evaluado, acción seleccionada y la justificación técnica en la bitácora histórica de auditoría.
* **`RN-FIJ-015` (Validación Atómica y Bipartita por Frente Técnico):** Todo Itemplan hijo debe ser evaluado y aprobado de forma independiente en dos frentes obligatorios: **Diseño** y **Operación**. Ambos deben lucir check verde para considerar apto al hijo. En el modal de dictamen es mandatorio ingresar comentario (`MSG-FIJ-682`) y seleccionar acción (`MSG-FIJ-683`).
* **`RN-FIJ-016` (Persistencia en Bandeja ante Rechazos y Derivación a Observación):** El dictamen de `RECHAZAR` en Diseño, en Operación o en ambos frentes no retira el ItemPlan Madre de `/banIMadreVali`; renderiza aspa roja (X) en el modal y deriva automáticamente el caso a la bandeja de observaciones (`banIMadreObs`) notificando al usuario (`MSG-FIJ-687`).
* **`RN-FIJ-017` (Reactivación de Lápiz tras Subsanación de la EECC):** Cuando la EECC registra la subsanación de las observaciones en `banIMadreObs`, el sistema rehabilita automáticamente el ícono de lápiz en `/banIMadreVali` para que el Gestor TDP ejecute la reevaluación técnica.
* **`RN-FIJ-020` (Acceso Restringido a la Auditoría Económica):** La funcionalidad del botón `$` en el modal de hijos está condicionada a la posesión del permiso *"Analisis Economico"*, permitiendo auditar partidas MO/MAT por estación en `/getAnalisisEconomico`.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Operador |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-682` | Bloqueante | *"Ingrese comentario"* | Intento de presionar `btnAceptarDictamen` manteniendo el campo `txtComentario` vacío. | Ingresar la justificación técnica pericial del dictamen. |
| `MSG-FIJ-683` | Bloqueante | *"Selecione accion"* | Intento de presionar `btnAceptarDictamen` sin seleccionar una opción en `cboAccion`. | Seleccionar entre `APROBAR` y `RECHAZAR`. |
| `MSG-FIJ-684` | Éxito (Toast) | *"Se valido correctamente"* | Confirmación exitosa del dictamen técnico emitido en el servidor. | Continuar con la evaluación de los siguientes frentes o hijos. |
| `MSG-FIJ-687` | Informativo | *"ItemPlan derivado a Bandeja de Observación por rechazo técnico"* | Gestor TDP confirma el dictamen de `RECHAZAR` en Diseño u Operación. | Monitorear el expediente hasta que la EECC registre la subsanación. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración o invalidez de las credenciales de sesión activa. | Reautenticarse en el portal corporativo. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso sin contar con el perfil o scope autorizado. | Solicitar atribuciones al Administrador del Dominio. |

---

## 5. Diagrama de Flujo de Proceso y Transiciones (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor pulsa Ver ItemPlan Hijos en grilla principal"]) --> OpenHijos["Abrir modal interactivo mdlItemplanHijos"]
    OpenHijos --> RenderGridHijos["Renderizar 10 columnas oficiales de obras hijas en 'Diseño Ejecutado'"]
    RenderGridHijos --> CalcTotals["Calcular sumatoria acumulada en lblTotalMateriales y lblTotalManoObra"]
    
    CalcTotals --> ChooseChildAction{"¿Qué acción realiza el Gestor en la tabla de hijos?"}
    
    %% Opción 1: Auditoría económica
    ChooseChildAction -- "Clic en botón $" --> CheckEcoPerm{"¿Posee permiso Analisis Economico?"}
    CheckEcoPerm -- No --> ShowNoPerm["Mostrar advertencia: Permiso requerido (MSG-FIJ-692)"]
    ShowNoPerm --> ChooseChildAction
    CheckEcoPerm -- Sí --> OpenEcoView["Abrir vista /getAnalisisEconomico?itemplan=codigo"]
    OpenEcoView --> ChooseChildAction
    
    %% Opción 2: Evaluar frente técnico
    ChooseChildAction -- "Clic en lápiz de DISEÑO u OPERACIÓN" --> OpenDictamenModal["Abrir diálogo modal mdlDictamen según frente seleccionado"]
    OpenDictamenModal --> InputFields["Gestor selecciona cboAccion e ingresa txtComentario"]
    
    InputFields --> PressSave["Presionar botón Aceptar (btnAceptarDictamen)"]
    PressSave --> ValidateComment{"¿Campo txtComentario completado?"}
    ValidateComment -- No --> AlertComment["🔴 Advertencia bloqueante: 'Ingrese comentario' (MSG-FIJ-682)"]
    AlertComment --> InputFields
    
    ValidateComment -- Sí --> ValidateAction{"¿Opción seleccionada en cboAccion?"}
    ValidateAction -- No --> AlertAction["🔴 Advertencia bloqueante: 'Selecione accion' (MSG-FIJ-683)"]
    AlertAction --> InputFields
    
    ValidateAction -- Sí --> DispatchBackend["Enviar petición POST al microservicio backend"]
    DispatchBackend --> PersistAudit["Persistir dictamen en bitácora de auditoría inmutable"]
    
    PersistAudit --> DecisionType{"¿Dictamen fue APROBAR o RECHAZAR?"}
    
    %% Rama Rechazo
    DecisionType -- "RECHAZAR" --> MarkRedCross["1. Renderizar aspa roja (X) en la columna evaluada"]
    MarkRedCross --> DeriveObs["2. Derivar caso automáticamente a Bandeja de Observaciones (banIMadreObs)"]
    DeriveObs --> NotifyMsg687["3. Mostrar notificación: 'ItemPlan derivado a Observación...' (MSG-FIJ-687)"]
    NotifyMsg687 --> KeepInGrid["4. Mantener ItemPlan Madre visible en bandeja principal /banIMadreVali"]
    KeepInGrid --> WaitSubsanation["EECC subsana observación técnica en banIMadreObs"]
    WaitSubsanation --> ReactivatePencil["Reactivar automáticamente ícono de lápiz en /banIMadreVali"]
    ReactivatePencil --> OpenHijos
    
    %% Rama Aprobación
    DecisionType -- "APROBAR" --> MarkGreenCheck["Renderizar check de color verde en la columna evaluada"]
    MarkGreenCheck --> ShowMsg684["Mostrar notificación toast: 'Se valido correctamente' (MSG-FIJ-684)"]
    ShowMsg684 --> CheckAllChildren{"¿Todos los hijos completaron check verde en Diseño y Operación?"}
    
    CheckAllChildren -- No --> ContinueEval["Mantener modal abierto para continuar evaluando frentes restantes"]
    ContinueEval --> ChooseChildAction
    
    CheckAllChildren -- Sí --> DelegateClosure["🟢 Transición hacia HU-FIJ-233: Cierre de Validación y Disparo Dual de OC"]
    DelegateClosure --> EndFlow(["🟢 Fin de Evaluación Técnica"])
```

---

## 6. Mockups Estructurados y Especificación de Experiencia de Usuario (UI/UX)

### 6.1 Modal de Inspección de Obras Hijas (`mdlItemplanHijos`)

```text
+--------------------------------------------------------------------------------------------------------------------+
|  ITEMPLAN HIJOS DEL ITEMPLAN MADRE: M-26-10-016                                                                [X] |
+--------------------------------------------------------------------------------------------------------------------+
|                                                                                                                    |
|  +--------+-----------+---+---------------+----------------+---------------+-------+----------------+-----+-----+  |
|  | DISEÑO | OPERACIÓN | $ | ITEMPLAN      | PROYECTO       | SUBPROYECTO   | EECC  | ESTADO         | MAT | MO  |  |
|  +--------+-----------+---+---------------+----------------+---------------+-------+----------------+-----+-----+  |
|  |  [/]   |    [/]    |[$]| 26-10016-001  | OBRAS PUBLICAS | INTERFERENCIA | COBRA | Diseño Ejecut. | 45K | 35K |  |
|  |  (V)   |    [/]    |[$]| 26-10016-002  | OBRAS PUBLICAS | INTERFERENCIA | LARI  | Diseño Ejecut. | 20K | 15K |  |
|  |  (X)   |    (V)    |[$]| 26-10016-003  | OBRAS PUBLICAS | INTERFERENCIA | COBRA | Diseño Ejecut. | 18K | 17K |  |
|  +--------+-----------+---+---------------+----------------+---------------+-------+----------------+-----+-----+  |
|  TOTALES ACUMULADOS:                                                            MATERIALES: S/ 83,000 | MO: S/ 67,000  |
|                                                                                                                    |
|  ----------------------------------------------------------------------------------------------------------------  |
|                                                                                                 [ Cerrar Ventana ] |
+--------------------------------------------------------------------------------------------------------------------+
Leyenda de Iconos: [/] = Lápiz (Pendiente de Dictamen) | (V) = Check Verde (Aprobado) | (X) = Aspa Roja (Rechazado)
```

### 6.2 Modal de Emisión de Dictamen (`mdlDictamen`: Diseño / Operación)

```text
+-------------------------------------------------------------------+
|  VALIDACIÓN DE DISEÑO                                         [X] |
+-------------------------------------------------------------------+
|                                                                   |
|  ItemPlan Hijo: 26-10016-001                                      |
|                                                                   |
|  Acción (*):                                                      |
|  +-------------------------------------------------------------+  |
|  | APROBAR                                                  |v |  |
|  +-------------------------------------------------------------+  |
|                                                                   |
|  Comentario de Justificación Técnica (*):                         |
|  +-------------------------------------------------------------+  |
|  | Ingeniería de detalle conforme con especificaciones técnicas|  |
|  | y cálculo estructural validado en gabinete.                 |  |
|  +-------------------------------------------------------------+  |
|                                                                   |
|  ---------------------------------------------------------------  |
|                                    [ Cancelar ]     [ Aceptar ]   |
+-------------------------------------------------------------------+
```

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-232 @smoke @happy_path @aprobar
Característica: Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones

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

  @happy_path @rechazar
  Escenario: Dictamen de rechazo, derivación automática a observaciones y permanencia en bandeja
    Dado que el Gestor presiona el lápiz de "OPERACIÓN" de un Itemplan hijo
    Cuando selecciona la acción "RECHAZAR" en "cboAccion" e ingresa el sustento "No cumple con permisos de cruce de calzada en ATU"
    Y presiona el botón "btnAceptarDictamen"
    Entonces el sistema persiste el rechazo y deriva automáticamente el ItemPlan Madre a "banIMadreObs"
    Y despliega la notificación informativa oficial "MSG-FIJ-687": "ItemPlan derivado a Bandeja de Observación por rechazo técnico"
    Y la columna "OPERACIÓN" del modal reemplaza el lápiz por una marca de aspa roja X ("icnAspaOperacion")
    Y el ItemPlan Madre permanece listado y visible en la bandeja principal "/banIMadreVali"

  @happy_path @reactivacion_lapiz
  Escenario: Reactivación automática del lápiz tras subsanación de la EECC en observaciones
    Dado que un frente técnico de un Itemplan hijo registra un aspa roja X por rechazo previo
    Cuando la Empresa Colaboradora (EECC) completa y registra la subsanación técnica en "banIMadreObs"
    Entonces el sistema reactiva automáticamente el ícono de lápiz en el frente observado en "/banIMadreVali"
    Y el Gestor TDP puede hacer clic nuevamente sobre el lápiz para emitir una nueva reevaluación

  @negative @validation_comentario
  Escenario: Bloqueo de dictamen por omisión del comentario técnico obligatorio
    Dado que el Gestor se encuentra en el modal "mdlDictamen", selecciona "APROBAR" pero deja el campo "txtComentario" vacío
    Cuando presiona el botón "btnAceptarDictamen"
    Entonces el sistema bloquea el guardado
    Y despliega la alerta de advertencia oficial "MSG-FIJ-682": "Ingrese comentario"

  @negative @validation_accion
  Escenario: Bloqueo de dictamen por no seleccionar acción evaluativa
    Dado que el Gestor ingresó un comentario pero mantuvo el selector "cboAccion" sin opción elegida
    Cuando presiona el botón "btnAceptarDictamen"
    Entonces el sistema bloquea la transacción
    Y despliega la alerta de advertencia oficial "MSG-FIJ-683": "Selecione accion"

  @happy_path @analisis_economico
  Escenario: Acceso a la auditoría económica de partidas mediante el botón "$"
    Dado que el usuario posee el permiso "Analisis Economico" y visualiza la grilla de hijos
    Cuando presiona el botón "btnAnalisisEconomico" ("$") en la fila de un hijo
    Entonces el sistema captura el código del Itemplan hijo y abre la vista "/getAnalisisEconomico?itemplan=[codigo]" para auditar el desglose de partidas
```

---

## 8. Casos Extremos, Manejo de Errores y Validaciones

1. **Evaluación concurrente sobre el mismo hijo:** Si dos gestores intentan dictaminar el mismo frente simultáneamente, el control de concurrencia optimista asegura que el primer dictamen persista (`HTTP 200`) y el segundo reciba notificación informando que el frente ya fue actualizado.
2. **Rechazo múltiple simultáneo:** Un tramo hijo puede ser rechazado tanto en Diseño como en Operación de manera independiente; cada rechazo genera su respectiva observación técnica en `banIMadreObs`.
3. **Pérdida de conectividad durante el dictamen:** El botón de aceptación despliega un spinner y se deshabilita preventivamente para evitar peticiones duplicadas. Si la red falla, se cancela la transacción sin alterar el estado del lápiz.

---

## 9. Matriz de Trazabilidad Funcional y Dependencias

| Capacidad Operativa | Historia / Módulo | Dependencia / Interacción |
| :--- | :--- | :--- |
| **Bandeja de Validación** | `HU-FIJ-231` | Consola contenedora donde se presiona `icnVerHijos` para acceder a la presente historia. |
| **Evaluación por Frentes** | `HU-FIJ-232` | **(Historia Actual)** Ejecución de dictámenes de Diseño y Operación, y gestión de observaciones. |
| **Bandeja de Observaciones** | `banIMadreObs` | Módulo receptor de expedientes rechazados para la subsanación de la contratista (EECC). |
| **Cierre y Emisión Dual OC** | `HU-FIJ-233` | Disparado cuando el 100% de los hijos alcanzan check verde en Diseño y en Operación. |

---

## 10. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Analista Funcional CoE | Versión oficial detallada de especificación funcional para la microhistoria `HU-FIJ-232` según estándar Docs-as-Code. |
