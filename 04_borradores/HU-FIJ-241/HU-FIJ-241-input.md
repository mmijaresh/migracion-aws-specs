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
status: "Draft"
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
* **Acción / Necesidad (Quiero):** Seleccionar una cotización auditada en la grilla principal, abrir el modal de dictamen resolutivo, seleccionar la opción "VALIDAR / APROBAR" y confirmar la transacción, (✅ Entregado)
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
* **Comportamiento en Frontend (Angular 18+):** El botón de aprobación de la grilla está condicionado por `*hasPermission="'fija:aprobacion_pin:write'"`. El modal bloquea la confirmación mientras procesa el dictamen.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` asegurado mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:write')")`. Retorna `HTTP 403 Forbidden` si el usuario no cuenta con atribuciones de dictamen.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), el Hito 9.3 constituye el punto de control financiero obligatorio previo a la imputación contable. La aprobación de la cotización es el requisito `sine qua non` para solicitar la OC en SAP (`RN-FIJ-002`).
* **Paso previo en la operación:** El gestor consulta la cotización en la grilla y audita las partidas en el modal "$" (`HU-FIJ-240`).
* **Paso posterior en la operación:** La Solicitud de Creación de OC queda en estado `PENDIENTE` para ser consumida por GETEC o ROBOTOC ante SAP ERP (Hito 9.4), transitionando la obra al estado `PENDIENTE OC`.
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `DISEÑO / COTIZADO` (As-Is ID `2`) y no debe poseer ninguna otra Solicitud de OC activa en trámite (`MSG-FIJ-713`).
* 🚫 **Fuera de Alcance:** La tramitación de la OC en SAP ERP (ROBOTOC / BSS), el rechazo de cotizaciones (atendido en `HU-FIJ-242`) y la posterior asignación de grafos/PEP1 en módulos contables.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `rdo`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAprobacion` | Botón de Ícono | Sí | Botón de check/aprobación en columna Acción de `tblCotizacionesPin`. Dispara `onClick`. | Abre el diálogo modal `mdlDictamenAprobacion` con los datos de la cotización seleccionada. | ✅ Entregado |
| `mdlDictamenAprobacion` | Modal Emergente | Sí | Ventana modal para emitir el dictamen resolutivo. | Backdrop bloqueante. Presenta opciones mutuamente excluyentes: "VALIDAR / APROBAR" y "RECHAZAR". | ✅ Entregado |
| `lblItemplanAprobar` | Etiqueta Informativa | Sí | Muestra el código del Itemplan evaluado. | Solo lectura. Formato estándar `##-##########`. | ✅ Entregado |
| `lblPtrAprobar` | Etiqueta Informativa | Sí | Muestra el código de la PTR asociada. | Solo lectura. Identificador técnico de la obra. | ✅ Entregado |
| `lblEeccAprobar` | Etiqueta Informativa | Sí | Muestra la razón social de la EECC cotizante. | Solo lectura. Extraído de la fila seleccionada. | ✅ Entregado |
| `lblValorMoAprobar` | Etiqueta Numérica | Sí | Muestra el monto total de Mano de Obra a aprobar. | Formato moneda nacional (`S/ #,##0.00`). | ✅ Entregado |
| `lblValorMatAprobar` | Etiqueta Numérica | Sí | Muestra el monto total de Materiales a aprobar. | Formato moneda nacional (`S/ #,##0.00`). | ✅ Entregado |
| `lblTotalCotizadoAprobar` | Etiqueta Numérica | Sí | Muestra el importe total consolidado a imputar en la OC. | Formato moneda nacional (`S/ #,##0.00`) resaltado en negrita y tipografía destacada. | ✅ Entregado |
| `btnOpcionAprobar` | Botón / Selector | Sí | Selecciona la vía de acción "VALIDAR / APROBAR". Dispara `onClick`. | Activa la rama aprobatoria y habilita el botón de confirmación final. | ✅ Entregado |
| `btnConfirmarAprobacion` | Botón de Acción | Sí | Dispara la transacción de aprobación y generación de OC. Dispara `onClick`. | Bloquea la interfaz, activa `spnProcesandoAprobacion` y envía el comando transaccional al backend. | ✅ Entregado |
| `btnCancelarModalDictamen` | Botón de Acción | Sí | Cancela la operación y cierra el modal. Dispara `onClick`. | Cierra `mdlDictamenAprobacion` sin mutar el estado ni persistir datos. | ✅ Entregado |
| `spnProcesandoAprobacion` | Spinner de Progreso | No | Indicador de espera durante la transacción backend. | Deshabilita los botones del modal para evitar envíos concurrentes o duplicados. | ✅ Entregado |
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

* **`btnAprobacion` (Botón de Aprobación en Grilla Principal):**
  * *Función Operativa:* Iniciar el circuito de dictamen sobre una cotización específica de la grilla.
  * *Evento / Acción Disparadora:* Evento `onClick` en la fila seleccionada.
  * *Validación y Reglas Asociadas:* Solo habilitado para registros en estado pendiente de aprobación (ID 2).
  * *Feedback Visual al Usuario:* Abre la ventana modal `mdlDictamenAprobacion` con foco en la opción de aprobación.

* **`mdlDictamenAprobacion` (Diálogo Modal de Dictamen):**
  * *Función Operativa:* Presentar el resumen financiero y recibir la instrucción resolutiva del gestor.
  * *Evento / Acción Disparadora:* Apertura modal tras presionar `btnAprobacion`.
  * *Validación y Reglas Asociadas:* Muestra en solo lectura `lblItemplanAprobar`, `lblPtrAprobar`, `lblEeccAprobar`, `lblValorMoAprobar`, `lblValorMatAprobar` y `lblTotalCotizadoAprobar`.
  * *Feedback Visual al Usuario:* Modal centrado con sombreado y énfasis visual en el monto total a comprometer.

* **`btnConfirmarAprobacion` (Botón de Confirmación Transaccional):**
  * *Función Operativa:* Ejecutar la persistencia atómica en backend, congelar costos y generar la Solicitud de OC.
  * *Evento / Acción Disparadora:* Evento `onClick` tras seleccionar "VALIDAR / APROBAR".
  * *Validación y Reglas Asociadas:* Verifica que no exista una solicitud previa (`MSG-FIJ-713`). Invoca el endpoint transaccional del backend.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoAprobacion` deshabilitando los botones de acción para evitar doble submit; tras el éxito, cierra el modal, muestra el toast `tstNotificacionExito` con `MSG-FIJ-716` y remueve el registro de la grilla de pendientes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reactivo `MatDialog` con encabezado institucional, cuerpo con tarjeta de resumen financiero y barra inferior de botones de decisión.
* **Manejo de Estado Reactivo:** Control de estado de procesamiento mediante Angular Signal `isSubmittingSignal`. La respuesta exitosa emite un evento `dictamenCompletado` que actualiza la señal de cotizaciones de la grilla sin recargar la página.
* **Flujo de Interacción:**
  1. El gestor selecciona una cotización en la grilla y pulsa `btnAprobacion`.
  2. Se despliega el modal `mdlDictamenAprobacion` con el desglose del expediente.
  3. El gestor hace clic en "VALIDAR / APROBAR" (`btnOpcionAprobar`) y luego en `btnConfirmarAprobacion`.
  4. El sistema ejecuta la transacción: genera el correlativo de solicitud OC (ej. `2026-06-02159`), inserta la solicitud en estado `PENDIENTE`, actualiza la obra a `PENDIENTE OC` (ID 8) y registra el evento en `log_planobra`.
  5. El sistema retorna HTTP 200; el modal se cierra automáticamente, se muestra el toast con `MSG-FIJ-716` y la obra desaparece de la grilla de cotizaciones pendientes.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-241 @smoke @happy_path
Escenario: Aprobación exitosa de cotización y generación automática de Solicitud de OC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" visualiza la cotización del Itemplan "26-6993469121" en la grilla
  Y la cotización tiene Valor MAT "S/ 1,450.00", Valor MO "S/ 2,830.00" y Total "S/ 4,280.00"
  Cuando hace clic en el botón "btnAprobacion" y selecciona la opción "VALIDAR / APROBAR"
  Y confirma la operación presionando "btnConfirmarAprobacion"
  Entonces el sistema ejecuta la transacción atómica congelando los montos económicos
  Y genera una Solicitud de Creación de OC en estado "PENDIENTE" con código correlativo anual por "S/ 4,280.00"
  Y actualiza el estado de la obra a "PENDIENTE OC"
  Y registra la bitácora transaccional en "log_planobra" con el ID del gestor y timestamp
  Y cierra el modal y muestra la notificación "MSG-FIJ-716" conteniendo el código de la solicitud de OC
  Y remueve el Itemplan de la lista de cotizaciones pendientes en la grilla.

@HU-FIJ-241 @negative @business_rule
Escenario: Bloqueo por existencia de solicitud de creación de OC previa en trámite
  Dado que el gestor intenta aprobar la cotización de un Itemplan que ya posee una solicitud de OC previa en estado PENDIENTE
  Cuando presiona "btnConfirmarAprobacion"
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
Escenario: Cancelación de la acción de dictamen en el modal
  Dado que el gestor abrió el modal "mdlDictamenAprobacion" para evaluar una cotización
  Cuando presiona el botón "btnCancelarModalDictamen"
  Entonces el modal se cierra inmediatamente sin realizar llamadas al backend
  Y la cotización permanece inalterada en estado "DISEÑO / COTIZADO" en la grilla principal.
```\n