---
id: "HU-FIJ-254"
title: "Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-252"
  - "HU-FIJ-253"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
  - "RN-FIJ-011"
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  endpoint: "controllers/cf_plantaInterna/C_bandeja_validacion.php::aprobarValidacionPIN"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-254`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-254` (✅ Entregado)
* **Título de la Historia:** Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Validación PIN (`/bandejaValidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón de Aprobación (ícono Check) para validar y transicionar la obra a estado "Terminado", disparando automáticamente las Solicitudes de Edición y/o Certificación de OC según exista variación económica respecto a la cotización; o en su defecto accionar el botón de Rechazo (ícono Tacho) para invalidar la preliquidación y revertir de inmediato la obra a estado "En Obra" para subsanación por la contrata, (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el ciclo operativo de ejecución de la obra de Planta Interna, activar el circuito financiero de órdenes de compra ante SAP ERP o exigir la subsanación física oportuna en campo ante inconformidades técnicas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles con atribución resolutiva de validación (Permiso DB ID 99): `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Política SoD:**
  * Contratistas EECC (perfiles `127` y `107`): Denegación absoluta. Quien ejecuta la obra jamás puede emitir el dictamen resolutivo de aprobación ni dar por terminada su propia obra.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_pin:write` (Permiso DB ID `99`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones de Check (Aprobar) y Tacho (Rechazar) exigen la directiva `*hasPermission="'fija:validacion_pin:write'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar` y `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar` asegurados con `@PreAuthorize("hasAuthority('fija:validacion_pin:write')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** El dictamen de validación en el Hito 9.7 culmina la fase de obra y define el curso financiero posterior del expediente. La aprobación conforme dispara la máquina de generación de solicitudes de OC gobernada por `RN-FIJ-003`, mientras que el rechazo devuelve la obra a campo.
* **Paso previo en la operación:** El gestor audita partidas y verifica evidencias técnicas en `HU-FIJ-253`.
* **Paso posterior en la operación:**
  * **Si se aprueba:** La obra pasa a `Terminado` y sus Solicitudes de Edición/Certificación quedan listas para atención en SAP ERP por ROBOTOC/GETEC (Hitos 9.8 / 9.9) y circuito de firmas digitales.
  * **Si se rechaza:** La obra revierte a `En Obra` para subsanación y reliquidación en campo por la contrata.
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `Pre Liquidado` (ID 5).
* 🚫 **Fuera de Alcance:** La atención y tramitación de las órdenes de compra en SAP ERP y la firma digital del acta de certificación.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAprobarObra` | Botón de Ícono (Check) | Sí | Botón de validación/aprobación en columna ACCIÓN. Dispara `onClick`. | Abre el diálogo modal de confirmación `mdlConfirmacionAprobacion`. | ✅ Entregado |
| `mdlConfirmacionAprobacion` | Diálogo Modal | Sí | Ventana de confirmación de aprobación. | Mensaje normativo: "¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra." | ✅ Entregado |
| `btnConfirmarAprobacion` | Botón de Acción ("Aceptar") | Sí | Confirma el dictamen de aprobación y finalización. Dispara `onClick`. | Bloquea modal, activa spinner y envía comando transaccional al backend. | ✅ Entregado |
| `btnCancelarAprobacion` | Botón de Acción ("Cerrar") | Sí | Cancela la operación sin aplicar cambios. Dispara `onClick`. | Cierra `mdlConfirmacionAprobacion` preservando la obra en su estado actual. | ✅ Entregado |
| `btnRechazarObra` | Botón de Ícono (Tacho) | Sí | Botón de rechazo en columna ACCIÓN. Dispara `onClick`. | Abre la ventana emergente de advertencia `mdlConfirmacionRechazo`. | ✅ Entregado |
| `mdlConfirmacionRechazo` | Diálogo Modal / Pop-up | Sí | Ventana de confirmación de rechazo y devolución. | Mensaje de advertencia: "¿Está seguro de realizar esta operación? Asegúrese de validar la información". | ✅ Entregado |
| `btnConfirmarRechazo` | Botón de Acción ("SÍ") | Sí | Confirma el rechazo y reversión a estado "En Obra". Dispara `onClick`. | Envía la orden de rechazo al backend, revierte el estado y notifica a la contrata. | ✅ Entregado |
| `btnCancelarRechazo` | Botón de Acción ("NO") | Sí | Descarta el rechazo y cierra la ventana. Dispara `onClick`. | Cierra `mdlConfirmacionRechazo` sin mutar el expediente. | ✅ Entregado |
| `spnProcesandoDictamen` | Spinner de Progreso | No | Indicador durante la transacción backend. | Se muestra activo mientras se persisten los estados y se generan las solicitudes de OC. | ✅ Entregado |
| `tstNotificacionAprobado` | Notificación Toast | Sí | Alerta flotante confirmando la aprobación conforme. | Muestra el mensaje de éxito `MSG-FIJ-752`. | ✅ Entregado |
| `tstNotificacionRechazado` | Notificación Toast | Sí | Alerta flotante confirmando el rechazo y devolución. | Muestra el mensaje de advertencia `MSG-FIJ-753`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Dictamen resolutivo reservado exclusivamente a personal TDP autorizado (Permiso DB 99). Prohibición a contratas. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El dictamen debe registrar obligatoriamente la bitácora transaccional inmutable en `log_planobra`. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado `Pre Liquidado` (ID 5). | Validación de Entidad |
| `RN-FIJ-002` | Aprobación Obligatoria de Validación | La transición a `Terminado` exige la aprobación expresa del Gestor TDP en esta bandeja. | Transición de Estado |
| `RN-FIJ-003` | Disparo Inteligente de Solicitudes OC | • Si $	ext{Monto Liquidado} 
eq 	ext{Monto Cotizado Inicial}$: genera **Solicitud de EDICIÓN OC** (PENDIENTE) y **Solicitud de CERTIFICACIÓN OC**.<br>• Si $	ext{Monto Liquidado} = 	ext{Monto Cotizado Inicial}$: genera directamente **Solicitud de CERTIFICACIÓN OC**. | **Lógica Financiera Crítica** |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obra en recinto cerrado; tras validarse avanza de inmediato al circuito de compras y firmas sin licencias municipales. | Regla de Dominio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito en Aprobación:**
  * `MSG-FIJ-752`: `"La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."` (Confirmación formal de finalización y creación de solicitudes de compra).
* **Mensaje de Advertencia en Rechazo:**
  * `MSG-FIJ-753`: `"La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."` (Confirmación de devolución a campo para subsanación).
* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-754`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Acceso no autorizado).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAprobarObra` y `mdlConfirmacionAprobacion` (Circuito de Aprobación):**
  * *Función Operativa:* Formalizar la conformidad técnica de los trabajos preliquidados.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de Check en la grilla.
  * *Validación y Reglas Asociadas:* Despliega diálogo de confirmación con el texto normativo. Al pulsar `btnConfirmarAprobacion`, invoca el endpoint de aprobación.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoDictamen`, cierra el modal, muestra el toast `tstNotificacionAprobado` con `MSG-FIJ-752` y remueve la fila de la grilla de preliquidados.

* **`btnRechazarObra` y `mdlConfirmacionRechazo` (Circuito de Rechazo):**
  * *Función Operativa:* Desestimar la preliquidación ante fallas técnicas, omisión de pruebas o discrepancias de metrado.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de Tacho de Basura en la grilla.
  * *Validación y Reglas Asociadas:* Despliega pop-up de advertencia. Al presionar `btnConfirmarRechazo` ("SÍ"), revierte el estado a `En Obra` y notifica a la EECC.
  * *Feedback Visual al Usuario:* Cierra el diálogo, emite el toast de advertencia `tstNotificacionRechazado` con `MSG-FIJ-753` y retira el expediente de la bandeja.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales reactivos de confirmación implementados mediante `MatDialog`.
* **Manejo de Estado Reactivo:** Variable reactiva `isSubmittingSignal` que deshabilita los controles del modal durante la llamada HTTP. La respuesta conforme emite una notificación que actualiza la señal de la grilla sin recargar la página.
* **Flujo de Interacción:**
  1. El gestor audita las partidas y evidencias de la obra preliquidada.
  2. **Caso Aprobación:** Hace clic en el ícono de Check, confirma en el diálogo normativo; el backend actualiza la obra a `Terminado`, evalúa si hay variación presupuestal (`RN-FIJ-003`) y genera las solicitudes de OC en base de datos. El frontend muestra `MSG-FIJ-752` y limpia la fila.
  3. **Caso Rechazo:** Hace clic en el ícono de Tacho, confirma en el pop-up de advertencia; el backend revierte la obra a `En Obra` y asienta el log. El frontend muestra `MSG-FIJ-753` y retira la fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-254 @smoke @happy_path @con_variacion
Escenario: Aprobación de obra con variación de costos y disparo dual de solicitudes OC
  Dado que el Gestor TDP con scope "fija:validacion_pin:write" verifica que la obra preliquidada es conforme
  Y constata que existió variación económica entre el monto cotizado original y el monto liquidado final
  Cuando pulsa el ícono de Check ("btnAprobarObra") y presiona el botón "btnConfirmarAprobacion" ("Aceptar")
  Entonces el sistema procesa la transacción atómica transicionando el Itemplan al estado "Terminado"
  Y genera automáticamente la Solicitud de "EDICIÓN OC" en estado PENDIENTE
  Y genera automáticamente la Solicitud de "CERTIFICACIÓN OC" en estado EN ESPERA ACTA
  Y registra la bitácora transaccional en "log_planobra" con timestamp y usuario gestor
  Y cierra el diálogo mostrando la notificación de éxito "MSG-FIJ-752"
  Y remueve el registro de la bandeja de validación.

@HU-FIJ-254 @happy_path @sin_variacion
Escenario: Aprobación de obra sin variación de costos y disparo directo de certificación OC
  Dado que el gestor valida una obra preliquidada donde el monto liquidado es exactamente igual al monto cotizado inicial
  Cuando confirma la aprobación en el modal
  Entonces el sistema transiciona la obra a "Terminado"
  Y genera de forma directa y única la Solicitud de "CERTIFICACIÓN OC" por el monto liquidado
  Y asienta la bitácora transaccional en "log_planobra"
  Y muestra el mensaje oficial "MSG-FIJ-752".

@HU-FIJ-254 @alternative @rechazo
Escenario: Rechazo de preliquidación y reversión automática a estado En Obra
  Dado que el gestor detecta metrados discordantes o ausencia de protocolos en una obra preliquidada
  Cuando hace clic en el ícono de Tacho ("btnRechazarObra") y confirma en la advertencia presionando "btnConfirmarRechazo" ("SÍ")
  Entonces el sistema revierte inmediatamente el estado del Itemplan a "En Obra"
  Y registra el motivo de rechazo en la bitácora "log_planobra"
  Y notifica a la Empresa Colaboradora para que subsane los trabajos en campo y vuelva a preliquidar
  Y retira la obra de la bandeja de validación mostrando la alerta "MSG-FIJ-753".

@HU-FIJ-254 @alternative @cancel
Escenario: Cancelación de operación en diálogos de dictamen
  Dado que el gestor abrió el diálogo de confirmación de aprobación o de rechazo
  Cuando presiona el botón cancelar ("Cerrar" o "NO")
  Entonces el diálogo se descarta de inmediato sin realizar llamadas al backend
  Y el Itemplan permanece inalterado en estado "Pre Liquidado" en la grilla principal.
```\n