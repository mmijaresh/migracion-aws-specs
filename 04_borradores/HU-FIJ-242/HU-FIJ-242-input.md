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
status: "Validado_Funcional"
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
* **Acción / Necesidad (Quiero):** Seleccionar una cotización con inconsistencias en la grilla mediante el botón "Validación" (ícono check), pulsar el botón "Rechazar" en el modal "SELECCIONAR UNA OPCIÓN", el cual abre directamente un modal de confirmación emergente ("¿Desea rechazar la cotizacion?") con botones [SI] y [NO] sin requerir motivos ni comentarios, y confirmar el rechazo pulsando "SI", (✅ Entregado)
* **Valor / Beneficio (Para):** Desestimar propuestas económicas sobredimensionadas o técnicamente inviables, devolviendo el expediente de forma automática e inmediata a la Bandeja de Cotización de la empresa colaboradora para su reformulación, evitando cobros indebidos y asegurando la disciplina presupuestal. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles gestores y aprobadores TDP: `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `MAYORISTA_GESTOR` (ID `113`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Denegado por diseño. La EECC consulta el rechazo en su bandeja de la plataforma (sin recibir notificaciones automáticas) pero no puede dictaminarlo.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:aprobacion_pin:write` (homologado con Permiso DB ID `59`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** El botón de dictamen y confirmación de rechazo requiere la directiva `*hasPermission="'fija:aprobacion_pin:write'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` asegurado mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:write')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el flujo de Planta Interna (`planta_interna.md`), cuando el Gestor TDP identifica desviaciones en baremos, partidas inaplicables o metrados excesivos durante la auditoría del Hito 9.3, procede al rechazo directo. El sistema debe desestimar la cotización actual y devolver la cotización/PTR al Hito 9.2 (`bandeja_cotizacion_pin.md`) manteniendo el Itemplan en estado `DISEÑO` (`ID 2`).
* **Paso previo en la operación:** El gestor inspecciona el detalle analítico en el modal "$" y detecta sobrecostos o partidas discordantes (`HU-FIJ-240`).
* **Paso posterior en la operación:** La cotización/PTR retorna habilitada para edición a la Bandeja de Cotización Planta Interna de la EECC (`bandeja_cotizacion_pin.md`), conservando el Itemplan el estado canónico `DISEÑO` (`ID 2`).
* **Premisas de Estado:** El Itemplan debe encontrarse en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen.
* 🚫 **Fuera de Alcance:** La re-cotización y adición de nuevas partidas por parte de la contrata (gestionada en `bandeja_cotizacion_pin.md`), la aprobación económica (atendida en `HU-FIJ-241`) y la tramitación de compras en SAP ERP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnValidacion` | Botón de Ícono | Sí | Botón de check en columna Acción de `tblCotizacionesPin`. En el To-Be se denomina **"Validación"** (As-Is legado: 'Aprobación'). Dispara `onClick`. | Abre el diálogo modal `mdlSeleccionarOpcion` para la cotización seleccionada. | ✅ Entregado |
| `mdlSeleccionarOpcion` | Modal Emergente | Sí | Ventana modal de cabecera azul con título **"SELECCIONAR UNA OPCIÓN"** (evidencia `assets/Validación.png`). | Presenta 3 botones de acción: `btnAprobar`, `btnRechazar` y `btnCancelarModal`. | ✅ Entregado |
| `btnRechazar` | Botón de Acción (Coral/Rojo) | Sí | Activa la vía resolutiva "Rechazar". Dispara `onClick`. | Abre directamente el diálogo de confirmación `mdlConfirmacionRechazo`. | ✅ Entregado |
| `mdlConfirmacionRechazo` | Diálogo Modal de Confirmación | Sí | Ventana de confirmación con ícono `?`, título *"¿Desea rechazar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"* (evidencia `assets/Rechazar.png`). | **No incluye campos de motivos ni comentarios/observaciones.** Despliega exclusivamente los botones de decisión `[SI]` y `[NO]`. | ✅ Entregado |
| `btnConfirmarRechazoSi` | Botón de Acción (Primario) | Sí | Confirma el rechazo inmediato ("SI"). Dispara `onClick`. | Desestima la cotización, devuelve la obra a la Bandeja de Cotización de la EECC sin emitir notificación automática a la contrata y muestra al gestor en sesión `MSG-FIJ-717`. | ✅ Entregado |
| `btnConfirmarRechazoNo` | Botón Secundario | Sí | Cancela la confirmación de rechazo ("NO"). Dispara `onClick`. | Cierra `mdlConfirmacionRechazo` y retorna al diálogo `mdlSeleccionarOpcion`. | ✅ Entregado |
| `btnCancelarModal` | Botón Secundario | Sí | Cancela la operación y cierra el modal de opciones. Dispara `onClick`. | Cierra `mdlSeleccionarOpcion` y restituye el foco a la grilla principal. | ✅ Entregado |
| `spnProcesandoRechazo` | Spinner de Progreso | No | Indicador de espera durante la transacción backend. | Se muestra activo mientras el microservicio procesa el rechazo y revierte el estado. | ✅ Entregado |
| `tstNotificacionRechazo` | Notificación Toast | Sí | Mensaje flotante en pantalla para el gestor en sesión confirmando el rechazo y devolución a la bandeja EECC. | Presenta únicamente al operador el texto oficial `MSG-FIJ-717` (sin enviar notificaciones a la EECC; la contrata consulta el estado en su bandeja). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Dictamen de rechazo reservado exclusivamente a personal técnico TDP (Permiso DB ID 59). Prohibición a perfiles de contratas. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Todo rechazo debe asentar de forma inmutable en `log_planobra` el usuario gestor, timestamp y acción de rechazo. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen. | Validación de Entidad |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | El rechazo devuelve el flujo directamente al hito de formulación técnica de la EECC sin requerir reaprobación de diseño previo. | Regla de Proceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje Informativo de Rechazo:**
  * `MSG-FIJ-717`: `"La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC."` (Confirmación formal de rechazo y devolución).
* **Mensajes de Validación y Seguridad:**
  * `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Acceso no autorizado por personal de contrata o sin permisos SoD).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad de token JWT).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope `fija:aprobacion_pin:write`).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnValidacion` (Botón "Validación" en Grilla Principal):**
  * *Función Operativa:* Iniciar el circuito de dictamen sobre una cotización específica de la grilla. En el To-Be se formaliza como "Validación" con ícono check `[✔]`.
  * *Evento / Acción Disparadora:* Evento `onClick` en la fila seleccionada.
  * *Validación y Reglas Asociadas:* Solo habilitado para registros con Itemplan en estado `DISEÑO` (ID 2) y cotización pendiente de aprobación.
  * *Feedback Visual al Usuario:* Abre la ventana modal `mdlSeleccionarOpcion` ("SELECCIONAR UNA OPCIÓN").

* **`mdlSeleccionarOpcion` (Diálogo Modal de Selección):**
  * *Función Operativa:* Presentar las opciones de resolución técnica ("Aprobar", "Rechazar", "Cancelar") según evidencia `assets/Validación.png`.
  * *Evento / Acción Disparadora:* Apertura modal tras presionar `btnValidacion`.
  * *Validación y Reglas Asociadas:* Despliega los botones `btnAprobar`, `btnRechazar` y `btnCancelarModal`.
  * *Feedback Visual al Usuario:* Cabecera azul corporativa con tres botones de acción rápida.

* **`btnRechazar` (Botón "Rechazar" en Modal de Selección):**
  * *Función Operativa:* Abrir directamente el diálogo de confirmación de rechazo (evidencia `assets/Rechazar.png`).
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón coral/rojo "Rechazar".
  * *Validación y Reglas Asociadas:* Abre `mdlConfirmacionRechazo`.
  * *Feedback Visual al Usuario:* Despliega el diálogo modal centrado de confirmación.

* **`mdlConfirmacionRechazo` y `btnConfirmarRechazoSi` (Diálogo de Confirmación Directa):**
  * *Función Operativa:* Confirmar el rechazo de la cotización sin requerir motivos ni comentarios (evidencias `assets/Rechazar.png` y `assets/Modal Rechazo Cotizacion.png`).
  * *Estructura Visual:* Ícono circular azul `?`, título *"¿Desea rechazar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones `[SI]` y `[NO]`.
  * *Evento / Acción Disparadora:* Clic en botón "SI" (`btnConfirmarRechazoSi`).
  * *Validación y Reglas Asociadas:* Ejecuta la mutación transaccional directa sin exigir formulario de texto.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoRechazo`, cierra los diálogos, muestra únicamente en sesión al gestor el toast `tstNotificacionRechazo` con `MSG-FIJ-717` y retira la fila de la grilla de pendientes (sin emitir notificación a la EECC).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reactivo `MatDialog` de opciones (`SELECCIONAR UNA OPCIÓN`) y diálogo modal anidado de confirmación SweetAlert/MatDialog con ícono `?`, texto *"¿Desea rechazar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones `[SI]` y `[NO]`.
* **Manejo de Estado Reactivo:** Control de estado mediante Angular Signal `isSubmittingSignal`.
* **Flujo de Interacción:**
  1. El gestor identifica una observación técnica en la cotización y presiona el botón **"Validación"** (`btnValidacion`) en la grilla.
  2. Se despliega el modal `mdlSeleccionarOpcion` con el título **"SELECCIONAR UNA OPCIÓN"**.
  3. Pulsa el botón **"Rechazar"** (`btnRechazar`).
  4. Se abre directamente el diálogo de confirmación `mdlConfirmacionRechazo` preguntando *"¿Desea rechazar la cotizacion?"*.
  5. El gestor presiona **"SI"** (`btnConfirmarRechazoSi`).
  6. El microservicio marca la cotización como desaprobada, conserva el Itemplan en `DISEÑO` (`ID 2`) habilitando la edición de la cotización/PTR para la EECC al consultar `bandeja_cotizacion_pin.md` (sin envío de notificaciones automáticas), y asienta la auditoría en `log_planobra`.
  7. El frontend cierra el diálogo, muestra al gestor en sesión el toast con `MSG-FIJ-717` y retira la cotización de la grilla de pendientes.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-242 @smoke @happy_path
Escenario: Rechazo conforme de cotización mediante diálogo de confirmación y devolución a la EECC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" detecta sobrecostos en el Itemplan "26-6993469121"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" presiona el botón "Rechazar"
  Y en el diálogo de confirmación presiona el botón "SI" sin ingresar motivos ni comentarios
  Entonces el sistema procesa el rechazo atómico de la cotización
  Y devuelve el Itemplan de forma inmediata a la "Bandeja de Cotización Planta Interna" de la contrata
  Y no emite notificaciones automáticas a la EECC (la contrata verifica el retorno consultando directamente su bandeja en la plataforma)
  Y habilita los permisos de edición a la EECC para su reajuste técnico
  Y registra la estampa de tiempo, usuario y acción de rechazo en la bitácora "log_planobra"
  Y cierra el diálogo modal mostrando al gestor en sesión la confirmación "MSG-FIJ-717"
  Y retira la obra de la bandeja de pendientes del gestor.

@HU-FIJ-242 @negative @security
Escenario: Intento no autorizado de rechazo por usuario con perfil de contrata (SoD)
  Dado que un usuario perteneciente a una empresa colaboradora intenta emitir una instrucción de rechazo en "/aprobInterna"
  Cuando la solicitud arriba al microservicio de Planta Interna
  Entonces el backend rechaza la petición retornando HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-711".

@HU-FIJ-242 @alternative @cancel
Escenario: Descarte del rechazo mediante botón NO o Cancelar
  Dado que el gestor abrió el diálogo de confirmación "¿Desea rechazar la cotizacion?"
  Cuando decide no proseguir y pulsa el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran inmediatamente sin realizar llamadas mutacionales al backend
  Y la cotización permanece en su estado original en la grilla sin registrar afectación en base de datos.
```\n