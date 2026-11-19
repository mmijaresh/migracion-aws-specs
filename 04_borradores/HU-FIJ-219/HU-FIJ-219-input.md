---
id: "HU-FIJ-219"
title: "Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo"
epic: "Gestión VR"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-212"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-032"
  - "RN-FIJ-037"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/getInfoItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-219`  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-219` (✅ Entregado)
* **Título de la Historia:** Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Solicitud VR / Solicitud Gestión VR (`getSolicitudVR`) (✅ Entregado)
* **Rol de Usuario (Como):** Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ingresar el código de ItemPlan asignado, verificar que no existan solicitudes VR previas pendientes de validación, seleccionar la PTR/PO de materiales aprobada con Vale de Reserva y visualizar los metadatos logísticos autocompletados (VR, EECC, Jefatura, Centro PR02 y Almacén) (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la elegibilidad de la orden de trabajo, prevenir solicitudes concurrentes sobre la misma PTR y cargar los parámetros logísticos oficiales antes de gestionar movimientos de materiales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (Perfil ID `127` - Operador Principal EECC)
  * `TERRITORIO_INGENIERIA_GESTOR` (Perfil ID `145` - Consulta y Supervisión TDP)
  * `TERRITORIO_PEX_GESTOR` (Perfil ID `124`)
  * `TERRITORIO_INGENIERIA_SOPORTE` (Perfil ID `126`)
  * `DESPLIEGUE_SOPORTE` (Perfil ID `106`)
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:request:create`, `fija:materiales:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:eecc_id == itemplan.eecc_id` (la EECC solo puede consultar y operar ItemPlans asignados a su razón social), `custom:dominio == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Control de acceso por guard `authGuard` y directiva estructural `*hasPermission="['fija:vr:request:create']"`. Si el usuario carece de permiso, redirección al dashboard principal con notificación toast `ntfAccesoDenegado`.
* **Comportamiento en Backend (Spring Boot 3):** Anotación `@PreAuthorize("hasAuthority('SCOPE_fija:vr:request:create')")` en el endpoint `GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/ptrs-aprobadas`. En caso de violación de pertenencia EECC o ausencia de scope, retorno `403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una orden de trabajo (PTR/PO) de materiales en ejecución que ya cuenta con un Vale de Reserva (VR) asignado requiere ajustes en obra. Para iniciar la solicitud de adición, modificación o devolución, la EECC debe ingresar el ItemPlan. El sistema debe certificar que la obra no tenga una solicitud VR en curso pendiente de atención en la bandeja de validación logística y que la PTR esté formalmente aprobada con su VR de 7 dígitos.
* **Paso previo en la operación:** La PTR de materiales fue previamente aprobada y cuenta con Vale de Reserva asignado de 7 dígitos numéricos desde la Bandeja de Aprobación CAPEX (`HU-FIJ-212` / `HU-FIJ-214`) u OPEX (`HU-FIJ-208` / `HU-FIJ-210`).
* **Paso posterior en la operación:** Tras autocompletar los metadatos logísticos y desplegar la grilla base, el usuario procede a la configuración de materiales y kit (`HU-FIJ-220`).
* **Premisas de Estado:**
  * El ItemPlan debe existir y pertenecer a la EECC autenticada.
  * La PTR de materiales debe encontrarse en estado `"Aprobado"` (`estado_po = 3`).
  * La PTR debe poseer un Vale de Reserva válido de 7 dígitos numéricos (`RN-FIJ-023`).
  * No debe registrar solicitudes de VR pendientes de validación en la `"Bandeja Solicitud Vale Reserva"` (`RN-FIJ-032`).
* 🚫 **Fuera de Alcance:**
  * Modificación o adición de partidas y materiales en la grilla (cubierto en `HU-FIJ-220`).
  * Evaluación de exceso presupuestal y envío transaccional final (cubierto en `HU-FIJ-221`).
  * Validación o rechazo manual de la solicitud emitida (cubierto en `HU-FIJ-291`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `pnl`, `mdl`, `ntf`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplan` | Cuadro de Texto / Input | **Sí** | Captura el código identificador del ItemPlan. Dispara evento `onKeyDown.enter` o clic en `btnBuscarItemplan`. | Validación reactiva de formato alfanumérico (ej. `26-9938563197`). Limpia espacios y convierte a mayúsculas. | ✅ Entregado |
| `btnBuscarItemplan` | Botón de Acción | **Sí** | Ejecuta la consulta de validación de bloqueo previo y búsqueda de PTRs. Dispara `onClick`. | Se habilita cuando `txtItemplan` tiene valor válido. Muestra spinner `spnBuscando` durante la petición HTTP. | ✅ Entregado |
| `mdlAlertaBloqueoVr` | Diálogo Modal Emergente | **No** | Despliega alerta bloqueante cuando el ItemPlan tiene una solicitud VR pendiente en validación. | Modal con backdrop bloqueante. Muestra mensaje `MSG-FIJ-641`. Botón `btnOkAlerta` cierra y mantiene el foco en `txtItemplan`. | ✅ Entregado |
| `btnOkAlerta` | Botón de Acción | **No** | Cierra la ventana emergente de alerta bloqueante. Dispara `onClick`. | Cierra `mdlAlertaBloqueoVr` y limpia el campo `cboPtr`. | ✅ Entregado |
| `cboPtr` | Selector Desplegable / Select | **Sí** | Permite seleccionar una PTR/PO de materiales en estado Aprobado con VR asignado. Dispara `onChange / onSelect`. | Se puebla reactivamente con las PTRs devueltas. Si no existen PTRs aprobadas con VR, permanece deshabilitado mostrando mensaje informativo. | ✅ Entregado |
| `lblVr` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el código de Vale de Reserva de 7 dígitos numéricos asociado a la PTR. | Campo bloqueado (`readonly`). Se autocompleta al seleccionar `cboPtr`. | ✅ Entregado |
| `lblEecc` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra la razón social de la Empresa Colaboradora asignada al ItemPlan. | Campo bloqueado (`readonly`). Se autocompleta con datos del ItemPlan. | ✅ Entregado |
| `lblJefatura` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra la jefatura territorial asignada al ItemPlan. | Campo bloqueado (`readonly`). Se autocompleta con datos del ItemPlan. | ✅ Entregado |
| `lblCentro` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el centro logístico oficial de Planta Fija. | Campo bloqueado (`readonly`). Valor fijo determinístico: **`PR02`**. | ✅ Entregado |
| `lblAlmacen` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el código de almacén asignado según el cruce EECC x Jefatura bajo Centro PR02. | Campo bloqueado (`readonly`). Resuelto determinísticamente desde el Catálogo Maestro de Almacenes (`RN-FIJ-037`). | ✅ Entregado |
| `lblTotalObra` | Etiqueta Dinámica | **Sí** | Muestra el importe económico total acumulado de materiales para la obra. | Se inicializa con el importe inicial cotizado/aprobado de la PTR seleccionada (ej. `Para la obra Total: S/. 472.04`). | ✅ Entregado |
| `pnlCabeceraLogistica` | Panel Contenedor | **Sí** | Agrupa visualmente los 7 campos de cabecera operativa. | Renderizado con tarjeta responsive de Angular Material (`mat-card`). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los identificadores de ItemPlan, PTR/PO y Vale de Reserva son inmutables durante todo el ciclo de consulta. | Bloqueante |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | Exige Permiso DB `125` (`getSolicitudVR`). La EECC solo puede operar obras de su asignación territorial/empresarial. | Bloqueante |
| `RN-FIJ-023` | Precondición de Vale de Reserva de 7 Dígitos | Solo son elegibles y visibles en `cboPtr` aquellas órdenes en estado `"Aprobado"` (`estado_po = 3`) que posean un VR de 7 dígitos numéricos válido (`^[0-9]{7}$`). | Bloqueante |
| `RN-FIJ-032` | No Concurrencia de Solicitudes VR Pendientes | Si la PTR/ItemPlan ya registra una solicitud VR previa en estado no validado en `"Bandeja Solicitud Vale Reserva"`, se bloquea la carga de la grilla. | Bloqueante |
| `RN-FIJ-037` | Resolución Determinística de Centro y Almacén | El centro se fija en `PR02`. El código de almacén se infiere cruzando determinísticamente la EECC y la Jefatura desde el Catálogo Maestro de Almacenes. | Automático |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-641`: `"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA"."` (Disparo ante bloqueo por concurrencia `RN-FIJ-032`).
  * `MSG-FIJ-642`: `"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."` (Disparo si `cboPtr` resulta vacío).
  * `MSG-GLO-002`: `"Acceso no autorizado: No cuenta con permisos para operar solicitudes de Vale de Reserva sobre este ItemPlan."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`txtItemplan` (Cuadro de Texto Alfanumérico):**
  * *Función Operativa:* Capturar el código de ItemPlan sobre el que la EECC desea gestionar materiales.
  * *Evento / Acción Disparadora:* Evento `onKeyDown.enter` o clic en `btnBuscarItemplan`.
  * *Validación y Reglas Asociadas:* Máscara de ItemPlan alfanumérico. Validación ABAC de pertenencia a la contrata autenticada.
  * *Feedback Visual:* Si la validación detecta solicitud previa pendiente, despliega modal `mdlAlertaBloqueoVr` con `MSG-FIJ-641`.
* **`cboPtr` (Selector Desplegable):**
  * *Función Operativa:* Listar las órdenes de trabajo de materiales aptas para gestión de VR.
  * *Evento / Acción Disparadora:* Evento `selectionChange`.
  * *Validación y Reglas Asociadas:* Filtra estrictamente órdenes en estado Aprobado con código VR de 7 dígitos (`RN-FIJ-023`).
  * *Feedback Visual:* Al seleccionar una orden, se autocompletan instantáneamente `lblVr`, `lblEecc`, `lblJefatura`, `lblCentro`, `lblAlmacen` y se emite la señal reactiva para cargar la grilla inferior de materiales.
* **`lblAlmacen` y `lblCentro` (Etiquetas de Solo Lectura):**
  * *Función Operativa:* Mostrar la imputación logística oficial. `PR02` fijo y almacén derivado del catálogo maestro (`RN-FIJ-037`).
  * *Feedback Visual:* Fondo gris claro con estilo disabled para evidenciar que no son editables por el operador.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Panel superior `pnlCabeceraLogistica` estructurado en una cuadrícula CSS Grid de 7 columnas o distribución en dos filas responsive.
* **Manejo de Estado Reactivo:** Implementado mediante Angular Signals (`itemplanSignal`, `selectedPtrSignal`, `logisticaStateSignal`).
* **Flujo de Interacción:** El usuario ingresa a `/getSolicitudVR`, digita el ItemPlan y presiona Enter. Si existe una solicitud en curso, el modal informativo le impide continuar. Si está limpio, se habilita el desplegable de PTRs; al elegir la orden, la cabecera se llena automáticamente y la pantalla queda lista para gestionar los materiales.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-219 @smoke @happy_path
Escenario: Consulta exitosa de ItemPlan con PTR aprobada y autocompletado logístico
  Dado que el usuario de la Empresa Colaboradora (EECC) con Permiso DB 125 accede a "/getSolicitudVR"
  Y el ItemPlan "26-9938563197" pertenece a su contrata y no registra solicitudes VR pendientes
  Cuando ingresa "26-9938563197" en "txtItemplan" y presiona la tecla Enter
  Entonces el selector "cboPtr" lista las PTRs de materiales en estado "Aprobado" con VR de 7 dígitos
  Cuando selecciona la PTR "2026-101360387"
  Entonces el campo "lblVr" muestra el código "6013045"
  Y el campo "lblEecc" muestra "DOMINION"
  Y el campo "lblJefatura" muestra "AREQUIPA"
  Y el campo "lblCentro" muestra "PR02"
  Y el campo "lblAlmacen" muestra determinísticamente "BD30"
  Y se visualiza el indicador "lblTotalObra" con el monto total aprobado.

@HU-FIJ-219 @negative @business_rule
Escenario: Bloqueo en consulta por existencia de solicitud VR pendiente en Bandeja Solicitud Vale Reserva
  Dado que el ItemPlan "26-9938563197" posee una solicitud VR previa no validada en "Bandeja Solicitud Vale Reserva"
  Cuando el usuario ingresa el ItemPlan y presiona Enter
  Entonces el sistema impide la carga de órdenes y grilla
  Y despliega el modal "mdlAlertaBloqueoVr" con el mensaje exacto "MSG-FIJ-641": 'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA".'
  Y al pulsar "btnOkAlerta" se cierra el modal manteniendo el cursor en "txtItemplan".

@HU-FIJ-219 @negative @validation
Escenario: ItemPlan sin órdenes PTR aprobadas con Vale de Reserva asignado
  Dado que el ItemPlan "26-1122334455" no registra órdenes PTR en estado "Aprobado" con VR de 7 dígitos
  Cuando el usuario ingresa el código y presiona Enter
  Entonces el selector "cboPtr" permanece deshabilitado
  Y se muestra la notificación toast "MSG-FIJ-642": "El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."
  Y los campos logísticos permanecen vacíos.

@HU-FIJ-219 @alternative @cancel
Escenario: Limpieza de formulario ante nuevo ingreso de ItemPlan
  Dado que la cabecera logística muestra los datos autocompletados de una PTR
  Cuando el usuario borra el contenido de "txtItemplan"
  Entonces los campos "lblVr", "lblEecc", "lblJefatura", "lblCentro", "lblAlmacen" y el selector "cboPtr" se limpian y deshabilitan automáticamente
  Y el indicador "lblTotalObra" se reinicia a cero.
```
