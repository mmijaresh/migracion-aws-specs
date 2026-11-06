---
id: "HU-FIJ-242"
title: "Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-APROBINTERNA"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-240"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
legacy_reference:
  route: "/aprobInterna"
  permission_db_id: 59
  endpoint: "controllers/cf_plantaInterna/C_aprobacion_interna.php::asignarGrafoInterna"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-242`  
> **Flujo Origen:** `FL-FIJ-RT-APROBINTERNA`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-242` (✅ Entregado)
* **Título de la Historia:** Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Aprobación PIN (`/aprobInterna`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 59: `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `MAYORISTA_GESTOR` [113], `TERRITORIO_INGENIERIA_JEFE` [132], `DESPLIEGUE_REDES_JEFE` [119], `CALIDAD_JEFE` [158], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una cotización con inconsistencias en la grilla, abrir el modal de dictamen, seleccionar la opción "RECHAZAR", seleccionar un motivo tipificado e ingresar el sustento técnico de las observaciones para confirmar el dictamen de rechazo, (✅ Entregado)
* **Valor / Beneficio (Para):** Desestimar propuestas económicas sobredimensionadas o técnicamente inviables, devolviendo el expediente de forma automática e inmediata a la Bandeja de Cotización de la empresa colaboradora para su reformulación, evitando cobros indebidos y asegurando la disciplina presupuestal. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles gestores y aprobadores TDP: `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `MAYORISTA_GESTOR` (ID `113`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Denegado por diseño. La EECC recibe el rechazo en su bandeja pero no puede dictaminarlo.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:aprobacion_pin:write` (homologado con Permiso DB ID `59`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** El botón de dictamen y confirmación de rechazo requiere la directiva `*hasPermission="'fija:aprobacion_pin:write'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` asegurado mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:write')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el flujo de Planta Interna (`planta_interna.md`), cuando el Gestor TDP identifica desviaciones en baremos, partidas inaplicables o metrados excesivos durante la auditoría del Hito 9.3, procede al rechazo motivado. El sistema debe desestimar la cotización actual y devolver la obra al Hito 9.2 (`bandeja_cotizacion_pin.md`).
* **Paso previo en la operación:** El gestor inspecciona el detalle analítico en el modal "$" y detecta sobrecostos o partidas discordantes (`HU-FIJ-240`).
* **Paso posterior en la operación:** La obra retorna a la Bandeja de Cotización Planta Interna de la EECC (`bandeja_cotizacion_pin.md`) en estado editable para su reajuste.
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `DISEÑO / COTIZADO` (As-Is ID `2`).
* 🚫 **Fuera de Alcance:** La re-cotización y adición de nuevas partidas por parte de la contrata (gestionada en `bandeja_cotizacion_pin.md`), la aprobación económica (atendida en `HU-FIJ-241`) y la tramitación de compras en SAP ERP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `cbo`, `txt`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAprobacion` | Botón de Ícono | Sí | Botón de dictamen en grilla `tblCotizacionesPin`. Dispara `onClick`. | Abre el diálogo modal `mdlDictamenAprobacion`. | ✅ Entregado |
| `mdlDictamenAprobacion` | Modal Emergente | Sí | Ventana modal de resolución de cotización. | Contiene opciones resolutivas y panel condicional de rechazo. | ✅ Entregado |
| `btnOpcionRechazar` | Botón / Selector | Sí | Activa la vía resolutiva "RECHAZAR". Dispara `onClick`. | Despliega interactivamente los campos de motivo y observaciones de rechazo. | ✅ Entregado |
| `cboMotivoRechazo` | Selector Desplegable | Sí | Selector de causa tipificada de desaprobación. Dispara `onChange`. | Catálogo de motivos: Sobrecosto de MO, Partida no aplica a PIN, Metrado sobredimensionado, Kit de material incorrecto, Otros. | ✅ Entregado |
| `txtObservacionesRechazo` | Área de Texto | Sí | Campo de texto multilínea para el sustento técnico del rechazo. Dispara `onInput`. | Validación reactiva: longitud mínima obligatoria de 10 caracteres y máxima de 500. Alerta si está vacío. | ✅ Entregado |
| `btnConfirmarRechazo` | Botón de Acción | Sí | Ejecuta el rechazo de la cotización y su devolución a la EECC. Dispara `onClick`. | Habilitado únicamente cuando `cboMotivoRechazo` está seleccionado y `txtObservacionesRechazo` cumple la longitud mínima. | ✅ Entregado |
| `btnCancelarModalDictamen` | Botón de Acción | Sí | Cancela la operación y cierra el modal sin persistir. Dispara `onClick`. | Cierra `mdlDictamenAprobacion` y restituye el foco a la fila en la grilla. | ✅ Entregado |
| `spnProcesandoRechazo` | Spinner de Progreso | No | Indicador de espera durante la transacción backend. | Se muestra activo mientras el microservicio procesa el rechazo y revierte el estado. | ✅ Entregado |
| `tstNotificacionRechazo` | Notificación Toast | Sí | Mensaje flotante confirmando el rechazo y devolución a la EECC. | Presenta el texto oficial `MSG-FIJ-717` informando la devolución a la bandeja de cotización de la contrata. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Dictamen de rechazo reservado exclusivamente a personal técnico TDP (Permiso DB ID 59). Prohibición a perfiles de contratas. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Todo rechazo debe asentar de forma inmutable en `log_planobra` el usuario gestor, timestamp, motivo tipificado y sustento técnico ingresado. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado evaluable (`DISEÑO / COTIZADO`). | Validación de Entidad |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | El rechazo devuelve el flujo directamente al hito de formulación técnica de la EECC sin requerir reaprobación de diseño previo. | Regla de Proceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje Informativo de Rechazo:**
  * `MSG-FIJ-717`: `"La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC."` (Confirmación formal de rechazo y devolución).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Disparado si el usuario intenta confirmar el rechazo sin seleccionar motivo o con sustento vacío).
  * `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Acceso no autorizado por personal de contrata o sin permisos).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad de token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope `fija:aprobacion_pin:write`).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnOpcionRechazar` (Activador de Opción de Rechazo):**
  * *Función Operativa:* Conmutar la modalidad del modal hacia la ruta resolutiva de desaprobación.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre la opción "RECHAZAR".
  * *Validación y Reglas Asociadas:* Despliega los campos `cboMotivoRechazo` y `txtObservacionesRechazo`, ocultando la sección de aprobación de OC.
  * *Feedback Visual al Usuario:* Resalta visualmente el panel de rechazo en tonalidad ámbar/roja preventiva.

* **`cboMotivoRechazo` y `txtObservacionesRechazo` (Formulario de Sustento del Rechazo):**
  * *Función Operativa:* Capturar la justificación técnica que la empresa colaboradora visualizará en su bandeja para subsanar la cotización.
  * *Evento / Acción Disparadora:* Selección en combo (`onChange`) e ingreso de texto en textarea (`onInput`).
  * *Validación y Reglas Asociadas:* Ambos campos son estrictamente obligatorios (`MSG-FIJ-704`). `txtObservacionesRechazo` exige mínimo 10 caracteres significativos para habilitar el botón de envío.
  * *Feedback Visual al Usuario:* Contador de caracteres en tiempo real (ej. `15/500`) y borde rojo reactivo si se encuentra por debajo del umbral mínimo.

* **`btnConfirmarRechazo` (Botón Transaccional de Rechazo):**
  * *Función Operativa:* Ejecutar la reversión del expediente y desestimación de la cotización en backend.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón "Confirmar Rechazo".
  * *Validación y Reglas Asociadas:* Verifica validez de controles del formulario reactivo; envía comando `accion: "RECHAZAR"` con motivo y observaciones.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoRechazo`, cierra el modal tras recibir confirmación HTTP 200, muestra toast `tstNotificacionRechazo` con `MSG-FIJ-717` y retira la fila de la grilla de pendientes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Sección expandible reactiva dentro de `MatDialog` que se activa al conmutar a la opción de rechazo.
* **Manejo de Estado Reactivo:** Subformulario `FormGroup` con validadores `Validators.required` y `Validators.minLength(10)`. Botón `btnConfirmarRechazo` enlazado a la validez reactiva del formulario (`[disabled]="formRechazo.invalid || isSubmittingSignal()"`).
* **Flujo de Interacción:**
  1. El gestor identifica una observación técnica en la cotización y abre el modal mediante `btnAprobacion`.
  2. Pulsa en la opción "RECHAZAR" (`btnOpcionRechazar`).
  3. El panel de rechazo se expande fluidamente mostrando el selector de motivo y el cuadro de sustento.
  4. El gestor selecciona la causa (ej. `Sobrecosto de MO`) e ingresa el sustento (ej. `Las partidas de tendido no corresponden a la distancia física de la sala técnica`).
  5. Presiona `btnConfirmarRechazo`.
  6. El microservicio marca la cotización como desaprobada, revierte el estado del Itemplan para habilitar edición a la EECC en `bandeja_cotizacion_pin.md`, y asienta la auditoría en `log_planobra`.
  7. El frontend cierra el modal, muestra el toast con `MSG-FIJ-717` y actualiza reactivamente la grilla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-242 @smoke @happy_path
Escenario: Rechazo conforme de cotización y devolución automática a la EECC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" detecta sobrecostos en el Itemplan "26-6993469121"
  Cuando hace clic en "btnAprobacion" y selecciona la opción "RECHAZAR"
  Y selecciona el motivo "Sobrecosto de MO" en "cboMotivoRechazo"
  E ingresa en "txtObservacionesRechazo" el sustento "Partidas de tendido sobredimensionadas para sala MDF"
  Y confirma la acción presionando "btnConfirmarRechazo"
  Entonces el sistema procesa el rechazo atómico de la cotización
  Y devuelve el Itemplan de forma inmediata a la "Bandeja de Cotización Planta Interna" de la contrata
  Y habilita los permisos de edición a la EECC para su reajuste técnico
  Y registra la estampa de tiempo, usuario, motivo y sustento en la bitácora "log_planobra"
  Y cierra el modal mostrando la notificación informativa "MSG-FIJ-717"
  Y retira la obra de la bandeja de pendientes del gestor.

@HU-FIJ-242 @negative @validation
Escenario: Bloqueo de confirmación por omisión de motivo o sustento insuficiente
  Dado que el gestor selecciona la opción "RECHAZAR" en el modal de dictamen
  Cuando intenta presionar "btnConfirmarRechazo" dejando el motivo vacío o con sustento menor a 10 caracteres
  Entonces el sistema mantiene deshabilitado el botón de confirmación
  Y resalta visualmente en rojo los campos obligatorios pendientes
  Y no realiza ninguna llamada de mutación hacia el backend.

@HU-FIJ-242 @negative @security
Escenario: Intento no autorizado de rechazo por usuario con perfil de contrata (SoD)
  Dado que un usuario perteneciente a una empresa colaboradora intenta emitir una instrucción de rechazo en "/aprobInterna"
  Cuando la solicitud arriba al microservicio de Planta Interna
  Entonces el backend rechaza la petición retornando HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-711".

@HU-FIJ-242 @alternative @cancel
Escenario: Descarte del rechazo mediante botón cancelar
  Dado que el gestor ingresó un sustento en "txtObservacionesRechazo"
  Cuando decide no proseguir y pulsa "btnCancelarModalDictamen"
  Entonces el modal se cierra inmediatamente descartando el texto ingresado
  Y la cotización permanece en su estado original en la grilla sin registrar afectación en base de datos.
```\n