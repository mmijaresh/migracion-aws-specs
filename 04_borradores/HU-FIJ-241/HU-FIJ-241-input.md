---
id: "HU-FIJ-241"
title: "Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC"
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
  - "RN-FIJ-002"
  - "RN-FIJ-011"
legacy_reference:
  route: "/aprobInterna"
  permission_db_id: 59
  endpoint: "controllers/cf_plantaInterna/C_aprobacion_interna.php::asignarGrafoInterna"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-241`  
> **Flujo Origen:** `FL-FIJ-RT-APROBINTERNA`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-241` (✅ Entregado)
* **Título de la Historia:** Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Aprobación PIN (`/aprobInterna`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 59: `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `MAYORISTA_GESTOR` [113], `TERRITORIO_INGENIERIA_JEFE` [132], `DESPLIEGUE_REDES_JEFE` [119], `CALIDAD_JEFE` [158], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una cotización auditada en la grilla principal mediante el botón "Validación" (ícono check), abrir el diálogo modal "SELECCIONAR UNA OPCIÓN", seleccionar el botón "Aprobar" (denominado "validar" en el sistema As-Is legado), y confirmar la operación en el diálogo emergente ("¿Desea aprobar la cotizacion?") pulsando "SI", (✅ Entregado)
* **Valor / Beneficio (Para):** Formalizar la aprobación técnica y económica de las partidas, congelar los montos de Mano de Obra y Materiales, generar automáticamente la Solicitud de Creación de Orden de Compra (OC) en estado `PENDIENTE` para su atención en SAP ERP por ROBOTOC/GETEC, y avanzar la obra hacia la fase de ejecución física. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles técnicos titulares y zonales: `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `MAYORISTA_GESTOR` (ID `113`).
  * Jefaturas de área: `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `CALIDAD_JEFE` (ID `158`).
  * Aprobadores y auditores de calidad: `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_SBEFLM_GESTOR` (ID `155`).
  * Soporte técnico y TI: `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Denegación absoluta. La empresa colaboradora que cotiza no puede auto-aprobarse sus costos ni emitir solicitudes de compra.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:aprobacion_pin:write` (homologado con Permiso DB ID `59`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** El botón de validación de la grilla (`btnValidacion`) está condicionado por `*hasPermission="'fija:aprobacion_pin:write'"`. Al pulsarlo abre el diálogo `mdlSeleccionarOpcion`. El botón interno "Aprobar" (`btnAprobar`) despliega el diálogo de confirmación `mdlConfirmacionAprobacion` con botones "SI" y "NO". El modal bloquea la confirmación con spinner reactivo mientras procesa el dictamen.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` asegurado mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:write')")`. Retorna `HTTP 403 Forbidden` si el usuario no cuenta con atribuciones de dictamen.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), el Hito 9.3 constituye el punto de control financiero obligatorio previo a la imputación contable. La aprobación de la cotización es el requisito `sine qua non` para solicitar la OC en SAP (`RN-FIJ-002`).
* **Paso previo en la operación:** El gestor consulta la cotización en la grilla y audita las partidas en el modal "$" (`HU-FIJ-240`).
* **Paso posterior en la operación:** La Solicitud de Creación de OC queda en estado `PENDIENTE` para ser consumida por GETEC o ROBOTOC ante SAP ERP (Hito 9.4); el Itemplan conserva el estado canónico `DISEÑO` (`ID 2`) hasta que la OC sea atendida en SAP en el Hito 9.5, momento en que transiciona a `EN OBRA` (`ID 3`).
* **Premisas de Estado:** El Itemplan debe encontrarse en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen y no debe poseer ninguna otra Solicitud de OC activa en trámite (`MSG-FIJ-713`).
* 🚫 **Fuera de Alcance:** La tramitación de la OC en SAP ERP (ROBOTOC / BSS), el rechazo de cotizaciones (atendido en `HU-FIJ-242`) y la posterior asignación de grafos/PEP1 en módulos contables.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `rdo`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnValidacion` | Botón de Ícono | Sí | Botón de check en columna Acción de `tblCotizacionesPin`. En el To-Be se denomina **"Validación"** (As-Is legado: 'Aprobación'). Dispara `onClick`. | Abre el diálogo modal `mdlSeleccionarOpcion` para la cotización seleccionada. | ✅ Entregado |
| `mdlSeleccionarOpcion` | Modal Emergente | Sí | Ventana modal de cabecera azul con título **"SELECCIONAR UNA OPCIÓN"**. | Presenta 3 botones de acción: `btnAprobar`, `btnRechazar` y `btnCancelarModal`. | ✅ Entregado |
| `btnAprobar` | Botón de Acción | Sí | Botón principal de aprobación. En el diseño To-Be se formaliza como **"Aprobar"** (rotulado como *"validar"* en el As-Is legado). Dispara `onClick`. | Abre el diálogo de confirmación `mdlConfirmacionAprobacion`. | ✅ Entregado |
| `mdlConfirmacionAprobacion` | Diálogo Modal de Confirmación | Sí | Ventana de confirmación con ícono `?`, título *"¿Desea aprobar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"*. | Bloquea la pantalla y despliega opciones binarias `[SI]` y `[NO]`. | ✅ Entregado |
| `btnConfirmarAprobarSi` | Botón de Acción (Primario) | Sí | Confirma la aprobación ("SI"). Dispara `onClick`. | Activa `spnProcesandoAprobacion`, congela costos y genera la Solicitud de OC en backend. | ✅ Entregado |
| `btnConfirmarAprobarNo` | Botón Secundario | Sí | Cancela la confirmación ("NO"). Dispara `onClick`. | Cierra `mdlConfirmacionAprobacion` y retorna a `mdlSeleccionarOpcion`. | ✅ Entregado |
| `btnCancelarModal` | Botón Secundario | Sí | Cierra el modal de selección sin mutar datos. Dispara `onClick`. | Restituye el foco a la grilla principal. | ✅ Entregado |
| `spnProcesandoAprobacion` | Spinner de Progreso | No | Indicador de espera durante la transacción backend. | Deshabilita los botones del modal para evitar envíos concurrentes o doble submit. | ✅ Entregado |
| `tstNotificacionExito` | Notificación Toast | Sí | Alerta flotante de confirmación de aprobación. | Muestra mensaje `MSG-FIJ-716` con el código unívoco de la Solicitud de OC generada. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Dictamen exclusivo para perfiles TDP autorizados con Permiso DB ID 59. Prohibido a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El dictamen debe registrar obligatoriamente la bitácora transaccional en `log_planobra` con timestamp, usuario, montos y estado. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe estar activo y en estado de cotización pendiente de dictamen (ID 2). | Validación de Entidad |
| `RN-FIJ-002` | Aprobación Obligatoria de Cotización por Integratel | Solo una cotización formalmente aprobada por el Gestor TDP puede disparar la creación de una Solicitud de OC en HubLean. | Transición de Estado |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Tras aprobarse la cotización y generarse la OC, el flujo no requiere licencias de vía pública y queda habilitado para fase de obra. | Regla de Arquitectura |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**
  * `MSG-FIJ-716`: `"Cotización de Planta Interna aprobada con éxito. Solicitud de OC generada: {cod_solicitud}."` (Confirmación exitosa con correlativo de OC).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-713`: `"El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite."` (Control de duplicidad e integridad).
  * `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Violación de SoD o falta de permisos).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento sin scope `fija:aprobacion_pin:write`).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnValidacion` (Botón "Validación" en Grilla Principal):**
  * *Función Operativa:* Iniciar el circuito de dictamen sobre una cotización específica de la grilla. En el To-Be se formaliza como "Validación" con ícono check `[✔]`.
  * *Evento / Acción Disparadora:* Evento `onClick` en la fila seleccionada.
  * *Validación y Reglas Asociadas:* Solo habilitado para registros con Itemplan en estado `DISEÑO` (ID 2) y cotización/PTR pendiente de aprobación.
  * *Feedback Visual al Usuario:* Abre la ventana modal `mdlSeleccionarOpcion` ("SELECCIONAR UNA OPCIÓN").

* **`mdlSeleccionarOpcion` (Diálogo Modal de Selección):**
  * *Función Operativa:* Presentar las opciones de resolución técnica ("Aprobar", "Rechazar", "Cancelar") según evidencia `assets/Validación.png`.
  * *Evento / Acción Disparadora:* Apertura modal tras presionar `btnValidacion`.
  * *Validación y Reglas Asociadas:* Despliega los botones `btnAprobar`, `btnRechazar` y `btnCancelarModal`.
  * *Feedback Visual al Usuario:* Cabecera azul corporativa con tres botones de acción rápida.

* **`btnAprobar` (Botón "Aprobar" - As-Is Legado: "validar"):**
  * *Función Operativa:* Abrir el diálogo de confirmación de aprobación. En el To-Be se renombra a "Aprobar" (en As-Is figuraba como "validar").
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón "Aprobar".
  * *Validación y Reglas Asociadas:* Abre `mdlConfirmacionAprobacion`.

* **`mdlConfirmacionAprobacion` y `btnConfirmarAprobarSi` (Diálogo de Confirmación Final):**
  * *Función Operativa:* Confirmar la aprobación definitiva de la cotización según evidencia `assets/Aprobación.png`.
  * *Evento / Acción Disparadora:* Clic en botón "SI" (`btnConfirmarAprobarSi`).
  * *Validación y Reglas Asociadas:* Verifica no duplicidad de OC (`MSG-FIJ-713`). Invoca el endpoint transaccional del backend.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoAprobacion`, cierra los modales, muestra el toast `tstNotificacionExito` con `MSG-FIJ-716` y retira la fila de la grilla de pendientes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reactivo `MatDialog` con selección inicial de opción (`SELECCIONAR UNA OPCIÓN`) y diálogo modal anidado de confirmación SweetAlert/MatDialog con ícono `?`, texto *"¿Desea aprobar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones `[SI]` y `[NO]`.
* **Manejo de Estado Reactivo:** Control de estado mediante Angular Signal `isSubmittingSignal`. La respuesta exitosa emite un evento `dictamenCompletado` que actualiza la grilla reactivamente.
* **Flujo de Interacción:**
  1. El gestor selecciona una cotización en la grilla y pulsa el botón **"Validación"** (`btnValidacion`).
  2. Se despliega el modal `mdlSeleccionarOpcion` con el título **"SELECCIONAR UNA OPCIÓN"**.
  3. El gestor hace clic en el botón **"Aprobar"** (`btnAprobar`).
  4. Se abre el diálogo de confirmación `mdlConfirmacionAprobacion` con la pregunta *"¿Desea aprobar la cotizacion?"*.
  5. El gestor presiona **"SI"** (`btnConfirmarAprobarSi`).
  6. El sistema ejecuta la transacción: genera el correlativo de solicitud OC (ej. `2026-06-02159`), inserta la solicitud en estado `PENDIENTE`, marca la cotización/PTR como aprobada conservando el Itemplan en `DISEÑO` (`ID 2`) y registra el evento en `log_planobra`.
  7. El sistema retorna HTTP 200; los modales se cierran, se muestra el toast con `MSG-FIJ-716` y la obra desaparece de la grilla de pendientes.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-241 @smoke @happy_path
Escenario: Aprobación exitosa de cotización y generación automática de Solicitud de OC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" visualiza la cotización del Itemplan "26-6993469121" en la grilla
  Y la cotización tiene Valor MAT "S/ 1,450.00", Valor MO "S/ 2,830.00" y Total "S/ 4,280.00"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" pulsa el botón "Aprobar"
  Y en el diálogo de confirmación presiona el botón "SI"
  Entonces el sistema ejecuta la transacción atómica congelando los montos económicos
  Y genera una Solicitud de Creación de OC en estado "PENDIENTE" con código correlativo anual por "S/ 4,280.00"
  Y mantiene el estado del Itemplan en "DISEÑO" marcando la cotización/PTR como aprobada
  Y registra la bitácora transaccional en "log_planobra" con el ID del gestor y timestamp
  Y cierra el modal y muestra la notificación "MSG-FIJ-716" conteniendo el código de la solicitud de OC
  Y remueve el Itemplan de la lista de cotizaciones pendientes en la grilla.

@HU-FIJ-241 @negative @business_rule
Escenario: Bloqueo por existencia de solicitud de creación de OC previa en trámite
  Dado que el gestor intenta aprobar la cotización de un Itemplan que ya posee una solicitud de OC previa en estado PENDIENTE
  Cuando presiona "SI" en el diálogo de confirmación de aprobación
  Entonces el backend intercepta la condición algorítmica de integridad (RN-FIJ-002)
  Y rechaza la transacción con código HTTP 409 Conflict
  Y muestra en pantalla la alerta de bloqueo "MSG-FIJ-713"
  Y no genera ninguna solicitud duplicada ni modifica el estado de la obra.

@HU-FIJ-241 @negative @security
Escenario: Intento de dictamen sin permisos de escritura o rol de contrata (SoD)
  Dado que un usuario sin el scope "fija:aprobacion_pin:write" intenta invocar el endpoint de dictamen
  Cuando envía la petición de aprobación
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y muestra el mensaje oficial "MSG-FIJ-711" impidiendo cualquier persistencia transaccional.

@HU-FIJ-241 @alternative @cancel
Escenario: Cancelación de la acción de aprobación en modal de opciones o confirmación
  Dado que el gestor abrió el diálogo de confirmación de aprobación
  Cuando presiona el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran sin realizar llamadas mutacionales al backend
  Y el Itemplan permanece en estado "DISEÑO" con su cotización pendiente en la grilla principal.
```\n