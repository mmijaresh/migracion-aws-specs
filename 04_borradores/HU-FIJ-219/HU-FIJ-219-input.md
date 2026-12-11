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
  - "RN-FIJ-001"
  - "RN-FIJ-023"
  - "RN-FIJ-074"
  - "RN-FIJ-075"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/getInfoItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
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
* **Acción / Necesidad (Quiero):** Ingresar el código de ItemPlan asignado en el campo de texto (sin requerir ningún botón interactivo de búsqueda, disparando el sistema de forma automática la búsqueda reactiva para validar si existe una PTR/PO de materiales en estado Aprobado con Vale de Reserva asignado y verificar que no existan solicitudes VR previas pendientes de validación), seleccionar la orden correspondiente en el desplegable y visualizar los metadatos logísticos autocompletados (VR, EECC, Jefatura, Centro PR02 y Almacén), (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la elegibilidad operativa de la orden de trabajo, prevenir solicitudes concurrentes sobre la misma PTR mediante bloqueo preventivo y cargar con inmediatez los parámetros logísticos oficiales antes de gestionar movimientos de materiales en obra. (✅ Entregado)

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

* **Contexto de Negocio:** Una orden de trabajo (PTR/PO) de materiales en ejecución que ya cuenta con un Vale de Reserva (VR) asignado requiere ajustes en obra. Para iniciar la solicitud de adición, modificación o devolución, la EECC coloca el ItemPlan en pantalla. El sistema no dispone de un botón de búsqueda (`btnBuscarItemplan`), sino que al colocar el ItemPlan busca automáticamente en el backend si existen órdenes de materiales aprobadas con VR y valida que la obra no tenga una solicitud VR en curso pendiente de atención en la bandeja de validación logística.
* **Paso previo en la operación:** La PTR de materiales fue previamente aprobada y cuenta con Vale de Reserva asignado de 7 dígitos numéricos desde la Bandeja de Aprobación CAPEX (`HU-FIJ-212` / `HU-FIJ-214`) u OPEX (`HU-FIJ-208` / `HU-FIJ-210`).
* **Paso posterior en la operación:** Tras autocompletar los metadatos logísticos y seleccionar la PTR aprobada, la pantalla despliega la grilla de materiales para que el usuario proceda a la configuración de adición, modificación o devolución (`HU-FIJ-220`).
* **Premisas de Estado:**
  * El ItemPlan debe existir y pertenecer a la EECC autenticada (`RN-GLO-002`).
  * La PTR de materiales debe encontrarse formalmente en estado `"Aprobado"` (`estado_po = 3`) (`RN-FIJ-001`).
  * La PTR debe poseer un Vale de Reserva válido de exactamente 7 dígitos numéricos (`RN-FIJ-023`).
  * No debe registrar solicitudes de VR previas en estado no validado en `"Bandeja Solicitud Vale Reserva"` (`RN-FIJ-074`).
* 🚫 **Fuera de Alcance:**
  * Inclusión de botones de búsqueda interactivos (la consulta es 100% automática al colocar el ItemPlan).
  * Modificación o adición de partidas y materiales en la grilla (cubierto en `HU-FIJ-220`).
  * Evaluación de exceso presupuestal y envío transaccional final (cubierto en `HU-FIJ-221`).
  * Validación o rechazo manual de la solicitud emitida (cubierto en `HU-FIJ-215` / `HU-FIJ-216`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `pnl`, `mdl`, `ntf`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplan` | Cuadro de Texto / Input | **Sí** | Captura el código identificador del ItemPlan. Dispara búsqueda automática al ingresar el valor. | Validación reactiva de formato alfanumérico (ej. `26-7987999620`). **No requiere botón de búsqueda**: dispara automáticamente la consulta al backend (`onInput` con debounce o `onBlur`/`Enter`). | ✅ Entregado |
| `mdlAlertaBloqueoVr` | Diálogo Modal Emergente (SweetAlert) | **No** | Despliega alerta bloqueante cuando el ItemPlan tiene una solicitud VR pendiente en validación. | Modal con backdrop bloqueante. Muestra mensaje `MSG-FIJ-641`. Botón `btnOkAlerta` cierra y mantiene el cursor en `txtItemplan`. | ✅ Entregado |
| `btnOkAlerta` | Botón de Acción Primario (Azul) | **No** | Cierra la ventana emergente de alerta bloqueante. Dispara `onClick`. | Cierra `mdlAlertaBloqueoVr` y limpia el campo `cboPtr`. | ✅ Entregado |
| `cboPtr` | Selector Desplegable / Select | **Sí** | Permite seleccionar una PTR/PO de materiales en estado Aprobado con VR asignado. Dispara `selectionChange`. | Se puebla reactivamente con las órdenes encontradas mostrando código y especialidad (ej. `2026-700100030 (FO)`). Si no hay PTRs aprobadas con VR, permanece inactivo mostrando texto por defecto `"Seleccionar Ptr"`. | ✅ Entregado |
| `lblVr` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el código de Vale de Reserva de 7 dígitos numéricos asociado a la PTR. | Campo bloqueado (`readonly`). Se autocompleta inmediatamente al seleccionar `cboPtr` (ej. `6020036`). | ✅ Entregado |
| `lblEecc` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra la razón social de la Empresa Colaboradora asignada al ItemPlan. | Campo bloqueado (`readonly`). Se autocompleta con datos del ItemPlan (ej. `DOMINION`). | ✅ Entregado |
| `lblJefatura` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra la jefatura territorial asignada al ItemPlan. | Campo bloqueado (`readonly`). Se autocompleta con datos del ItemPlan (ej. `AREQUIPA`). | ✅ Entregado |
| `lblCentro` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el centro logístico oficial de Planta Fija. | Campo bloqueado (`readonly`). Valor fijo determinístico: **`PR02`** (`RN-FIJ-075`). | ✅ Entregado |
| `lblAlmacen` | Etiqueta / Campo Solo Lectura | **Sí** | Muestra el código de almacén asignado según el cruce EECC x Jefatura bajo Centro PR02. | Campo bloqueado (`readonly`). Resuelto determinísticamente desde el Catálogo Maestro de Almacenes (`RN-FIJ-075`, ej. `BD30`). | ✅ Entregado |
| `pnlCabeceraLogistica` | Panel Contenedor Card | **Sí** | Agrupa visualmente los 7 campos de cabecera operativa. | Renderizado con tarjeta responsive bajo el título principal en magenta `"SOLICITUD VR"`. | ✅ Entregado |

---

### 3.1 Evidencias Visuales y Corroboración con Assets

La interfaz y su comportamiento reactivo han sido rigurosamente contrastados con las capturas oficiales provistas en `04_borradores/HU-FIJ-219/assets/`:

1. **Estructura de Cabecera y Ausencia de Botón de Búsqueda (`assets/Filtros.png`):**
   * Encabezado superior con título centrado en color magenta y tipografía cursiva: **`SOLICITUD VR`**.
   * Tarjeta de formulario organizada en **dos filas de campos**:
     * **Fila 1:** `Itemplan` (input editable), `PTR` (desplegable con valor inicial `"Seleccionar Ptr"`), `VR` (campo de salida bloqueado) y `EECC` (campo bloqueado).
     * **Fila 2:** `Jefatura` (campo bloqueado), `Centro` (campo bloqueado) y `Almacen` (campo bloqueado).
   * **Corroboración Taxativa:** **No existe ningún botón para buscar Itemplan (`btnBuscarItemplan`)**. La búsqueda se dispara de forma automática y transparente en cuanto el operador digita o pega el código en el campo `Itemplan`.
   * En la parte inferior de la tarjeta se aprecia una barra divisoria/scroll, el botón central azul marino **`Aceptar`** y la nota informativa al pie: `"Tamaño Máximo por un archivo 40 MB"`.

2. **Carga Automática de Datos Logísticos y Despliegue de Materiales (`assets/Tabla materiales - part1.png`):**
   * Evidencia los datos reales cargados automáticamente tras colocar el ItemPlan:
     * `Itemplan`: **`26-7987999620`** (input activo resaltado en azul tenue).
     * `PTR`: **`2026-700100030 (FO)`** (desplegable con código de PTR y área entre paréntesis).
     * `VR`: **`6020036`** (código oficial de Vale de Reserva de 7 dígitos numéricos).
     * `EECC`: **`DOMINION`**.
     * `Jefatura`: **`AREQUIPA`**.
     * `Centro`: **`PR02`**.
     * `Almacen`: **`BD30`**.
   * Bajo la cabecera, se activan los títulos de sección en magenta: **`Materiales`** y **`Para la obra`**.
   * Botón azul oscuro en el extremo izquierdo: **`nuevo material`** (en minúsculas).
   * Despliegue de la tabla interactiva de materiales con cabecera azul marino (`#004f71`) estructurada en **8 columnas**:
     1. `NRO.` (correlativo: `1`, `2`, `3`, `4`, `5`, `6`)
     2. `CÓDIGO` (código SAP del material, ej. `10402520019`)
     3. `MATERIAL` (descripción técnica, ej. `CAJA EMPALME 64/48 FIBRAS OPTICAS`)
     4. `COSTO MATERIAL` (precio unitario decimal, ej. `235.52`, `4.52`)
     5. `CANTIDAD PARA OBRA` (metrado inicial de la orden, ej. `2.00`, `150.00`, `0.00`)
     6. `CANTIDAD SOBRANTE` (campo numérico calculado)
     7. `TIPO` (menú desplegable de movimiento con valor por defecto `"Seleccion"`)
     8. `CANTIDAD` (campo numérico editable)

3. **Continuidad de Grilla y Envío de Formulario (`assets/Tabla materiales - part2.png`):**
   * Muestra las filas subsiguientes (ítems `5` al `14`, correspondientes a Splitters, Divisores pre-conectorizados y Cables de fibra óptica).
   * En la base se ubica el botón centrado **`Aceptar`** para proseguir con el envío o validación presupuestal (`HU-FIJ-221`), y la indicación de límite de archivo de `40 MB`.

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los identificadores de ItemPlan, PTR/PO y Vale de Reserva son inmutables durante todo el ciclo de consulta. | Integridad |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | Exige Permiso DB `125` (`getSolicitudVR`). La EECC solo puede consultar y operar ItemPlans asignados a su razón social (`custom:eecc_id == itemplan.eecc_id`). | Seguridad / ABAC |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El ItemPlan debe existir y la PTR debe encontrarse en estado operativo `"Aprobado"` (`estado_po = 3`). Órdenes en `"Registrado"` o `"Pre-aprobado"` sin VR no son elegibles. | Bloqueante Funcional |
| `RN-FIJ-023` | Precondición de Vale de Reserva de 7 Dígitos | Solo son elegibles y visibles en `cboPtr` aquellas órdenes de materiales que posean un VR válido de exactamente 7 dígitos numéricos (`^[0-9]{7}$`). | Bloqueante / Formato |
| `RN-FIJ-074` | No Concurrencia de Solicitudes VR Pendientes | Si la PTR/ItemPlan ya registra una solicitud VR previa en estado no validado en `"Bandeja Solicitud Vale Reserva"`, se bloquea inmediatamente la carga de la grilla de materiales desplegando `MSG-FIJ-641`. | Bloqueante / Concurrencia |
| `RN-FIJ-075` | Resolución Determinística de Centro y Almacén | El Centro logístico se fija determinísticamente en `PR02`. El código de Almacén se infiere cruzando determinísticamente la EECC y la Jefatura desde el Catálogo Maestro de Almacenes (ej. `DOMINION` + `AREQUIPA` $\rightarrow$ `BD30`). | Asignación Automática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-641`: `"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA"."` (Disparo ante bloqueo por concurrencia `RN-FIJ-074`).
  * `MSG-FIJ-642`: `"El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."` (Disparo si no se localizan PTRs elegibles para el ItemPlan).
  * `MSG-GLO-002`: `"Acceso no autorizado: No cuenta con permisos para operar solicitudes de Vale de Reserva sobre este ItemPlan."` (Violación de SoD/ABAC).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtItemplan` (Cuadro de Texto Reactivo Sin Botón de Búsqueda):**
  * *Función Operativa:* Capturar el código de ItemPlan sobre el que la EECC desea gestionar materiales.
  * *Evento / Acción Disparadora:* Evento `input` (con debounce de 400ms tras completar longitud de ItemPlan), evento `blur` o pulsación de tecla `Enter`.
  * *Comportamiento Automatizado:* **No existe botón de búsqueda (`btnBuscarItemplan`)**. El sistema evalúa automáticamente si el ItemPlan tiene órdenes asociadas y si cumple las condiciones:
    1. Si registra una solicitud VR pendiente en `"Bandeja Solicitud Vale Reserva"`, interrumpe el flujo y abre el modal `mdlAlertaBloqueoVr` mostrando `MSG-FIJ-641`.
    2. Si está limpio, invoca el backend para recuperar las PTRs de materiales en estado "Aprobado" (`3`) con VR de 7 dígitos.
    3. Si existen órdenes válidas, puebla inmediatamente el selector `cboPtr`.
    4. Si no existen órdenes aprobadas con VR, emite `MSG-FIJ-642` y mantiene `cboPtr` inactivo.
* **`cboPtr` (Selector Desplegable de Órdenes):**
  * *Función Operativa:* Permitir la selección de la orden de materiales que será intervenida.
  * *Formato Visual:* Muestra el correlativo de la PTR y su especialidad entre paréntesis, por ejemplo: `2026-700100030 (FO)` (corroborado en `assets/Tabla materiales - part1.png`).
  * *Evento / Acción Disparadora:* Evento `selectionChange`.
  * *Feedback Visual:* Al seleccionar la orden, se autocompletan instantáneamente en modo solo lectura los campos `lblVr` (`6020036`), `lblEecc` (`DOMINION`), `lblJefatura` (`AREQUIPA`), `lblCentro` (`PR02`), `lblAlmacen` (`BD30`) y se despliega la grilla inferior de materiales para la obra.
* **`lblAlmacen` y `lblCentro` (Etiquetas de Solo Lectura):**
  * *Función Operativa:* Presentar la imputación logística oficial no alterable. `PR02` fijo y almacén deducido del cruce EECC x Jefatura (`RN-FIJ-075`).
  * *Feedback Visual:* Estilo de campo bloqueado (`readonly`) sobre fondo integrado que impide la edición directa por la EECC.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Panel superior `pnlCabeceraLogistica` estructurado en dos filas dentro de un contenedor responsive con tarjeta limpia, bajo el título institucional `"SOLICITUD VR"`.
* **Manejo de Estado Reactivo:** Implementado mediante Angular Signals (`itemplanSignal`, `selectedPtrSignal`, `logisticaStateSignal`).
* **Flujo de Interacción:** 
  1. El usuario de la EECC accede a la ruta `/getSolicitudVR`.
  2. Coloca el código de ItemPlan en `txtItemplan`.
  3. De forma transparente y sin clics adicionales, el sistema ejecuta la búsqueda automática en backend.
  4. Si existe bloqueo por solicitud previa, el modal `mdlAlertaBloqueoVr` detiene la operación.
  5. Si el flujo es válido, se habilita `cboPtr`. El usuario selecciona la orden, se llenan los datos de cabecera y emerge la grilla con los materiales de la obra.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-219 @smoke @happy_path
Escenario: Consulta exitosa de ItemPlan sin botón de búsqueda, selección de PTR aprobada y autocompletado logístico
  Dado que el usuario de la Empresa Colaboradora (EECC) con Permiso DB 125 accede a "/getSolicitudVR"
  Y el ItemPlan "26-7987999620" pertenece a su contrata "DOMINION" y no registra solicitudes VR pendientes
  Cuando el usuario coloca el código "26-7987999620" en el campo "txtItemplan" sin presionar ningún botón de búsqueda
  Entonces el sistema ejecuta automáticamente la consulta en segundo plano
  Y el selector "cboPtr" se habilita listando la orden de materiales aprobada "2026-700100030 (FO)" con VR de 7 dígitos
  Cuando el usuario selecciona la orden "2026-700100030 (FO)" en "cboPtr"
  Entonces el campo "lblVr" se autocompleta con "6020036"
  Y el campo "lblEecc" muestra "DOMINION"
  Y el campo "lblJefatura" muestra "AREQUIPA"
  Y el campo "lblCentro" muestra el valor determinístico "PR02"
  Y el campo "lblAlmacen" muestra determinísticamente "BD30"
  Y se despliega la grilla de materiales con sus 8 columnas operativas y el botón "nuevo material".

@HU-FIJ-219 @negative @business_rule
Escenario: Bloqueo automático al colocar ItemPlan con solicitud VR pendiente en Bandeja Solicitud Vale Reserva
  Dado que el ItemPlan "26-7987999620" posee una solicitud previa de VR en estado no validado en "Bandeja Solicitud Vale Reserva"
  Cuando el usuario coloca el código "26-7987999620" en "txtItemplan"
  Entonces el sistema interrumpe automáticamente la carga sin requerir presionar ningún botón
  Y despliega la ventana modal "mdlAlertaBloqueoVr" con el mensaje exacto "MSG-FIJ-641": 'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN "BANDEJA SOLICITUD VALE RESERVA".'
  Y al hacer clic en "btnOkAlerta" se cierra la ventana modal manteniendo el foco en "txtItemplan" con la grilla deshabilitada.

@HU-FIJ-219 @negative @validation
Escenario: Búsqueda automática de ItemPlan sin órdenes PTR aprobadas con Vale de Reserva asignado
  Dado que el ItemPlan "26-1122334455" no registra órdenes PTR de materiales en estado "Aprobado" con VR de 7 dígitos
  Cuando el usuario coloca el código "26-1122334455" en "txtItemplan"
  Entonces el selector "cboPtr" permanece deshabilitado mostrando el texto "Seleccionar Ptr"
  Y el sistema emite la notificación informativa "MSG-FIJ-642": "El ItemPlan ingresado no cuenta con órdenes de trabajo (PTR) en estado Aprobado con Vale de Reserva asignado."
  Y los campos "lblVr", "lblEecc", "lblJefatura", "lblCentro" y "lblAlmacen" permanecen vacíos.

@HU-FIJ-219 @alternative @reset_reactivo
Escenario: Limpieza reactiva de cabecera al borrar el contenido de Itemplan
  Dado que los campos logísticos muestran los datos de la PTR "2026-700100030 (FO)" y su VR "6020036"
  Cuando el usuario borra o limpia el valor de "txtItemplan"
  Entonces los campos "lblVr", "lblEecc", "lblJefatura", "lblCentro", "lblAlmacen" y el selector "cboPtr" se limpian y deshabilitan de forma reactiva instantánea
  Y se oculta la grilla inferior de materiales.
```
