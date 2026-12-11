---
id: "HU-MAS-082"
title: "Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-080"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  endpoint: "/updateLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Reactive Form / Confirmation Dialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-082`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PROV`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-082` (✅ Entregado)
* **Título de la Historia:** Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Supervisor de Finanzas (✅ Entregado)
* **Acción / Necesidad (Quiero):** Modificar los parámetros contractuales de una asignación existente o alternar su estado operativo entre ACTIVO e INACTIVO mediante un diálogo modal con confirmación explícita (✅ Entregado)
* **Valor / Beneficio (Para):** Suspender temporal o definitivamente la emisión de órdenes de compra a una contrata sobre una partida OPEX sin eliminar el registro físico ni corromper el historial financiero de auditoría e imputaciones previas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Edición y Mantenimiento:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:write`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Diálogo modal reactivo (`mdlEditLineaOpexProv`) cargado asíncronamente con los datos de la fila. Control de estado conmutador (Toggle o Select) para alternar entre `ACTIVO` y `INACTIVO`. Diálogo modal de confirmación `dlgConfirmarEdicion` previo al envío.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}` (PUT / PATCH) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:write')")`. Valida la existencia del identificador en `lineaopex_proveedor`. Si no existe, retorna HTTP 404 Not Found con `MSG-MAS-PRV-004`. Ejecuta la actualización atómica de campos y/o estado bajo `@Transactional`, prohibiendo la eliminación física (*Soft Delete* estricto) y auditando con `RN-GLO-001`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando un contrato marco concluye, una contrata suspende temporalmente operaciones o se reasigna una bolsa de gasto operativo, el analista financiero debe pausar o actualizar la relación en `lineaopex_proveedor`. Esta suspensión bloquea en tiempo real la emisión de nuevas órdenes de compra en el downstream operativo (`RN-MAS-022`).
* **Paso previo en la operación:** Consulta y selección del registro en la consola principal (`HU-MAS-080`).
* **Paso posterior en la operación:** Reflejo inmediato del estado `INACTIVO` en la grilla y bloqueo de cotizaciones en las bandejas OPEX.
* **Premisas de Estado:** La asignación debe existir previamente en la base de datos.
* 🚫 **Fuera de Alcance:**
  * Eliminación física (Hard Delete) de registros en base de datos.
  * Modificación de partidas de capital CAPEX (PEPs y Grafos).
  * Creación masiva por archivo Excel (atendido en `HU-MAS-083`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlEditLineaOpexProv` | Diálogo Modal (MatDialog) | **Sí** | Contenedor modal para la edición o suspensión de asignación. | Carga asíncrona de datos vigentes; bloqueo de backdrop. | ✅ Entregado |
| `frmEditLineaOpexProv` | Formulario Reactivo | **Sí** | Gestiona los controles y validaciones del registro a modificar. | Mantiene estado pristine hasta que el usuario altere algún valor. | ✅ Entregado |
| `lblEditIdAsignacion` | Etiqueta de Solo Lectura | **Sí** | Identificador interno de la asignación. | Visualización no editable con tipografía monospace. | ✅ Entregado |
| `cboEditPromotor` | Selector Dropdown | **Sí** | Permite reasignar el Promotor de inversión. Dispara `selectionChange`. | Precargado con el valor actual. | ✅ Entregado |
| `cboEditLineaOrigen` | Selector Dropdown | **Sí** | Permite reasignar la Línea OPEX Origen. Dispara `selectionChange`. | Precargado con el valor actual. | ✅ Entregado |
| `cboEditProveedor` | Selector Dropdown | **Sí** | Permite reasignar la Empresa Colaboradora. Dispara `selectionChange`. | Dispara recarga en cascada de sub-líneas si se modifica la contrata. | ✅ Entregado |
| `cboEditLineaProv` | Selector Dropdown | **Sí** | Permite modificar la sub-línea autorizada. Dispara `selectionChange`. | Lista de sub-líneas correspondientes a la contrata. | ✅ Entregado |
| `cboEditEstado` | Selector / Toggle de Estado | **Sí** | Alterna entre `ACTIVO` (1) y `INACTIVO` (0). Dispara `selectionChange` o `toggle`. | Selector destacado con colores contextuales (Verde / Rojo). | ✅ Entregado |
| `dlgConfirmarEdicion` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita antes de enviar la actualización. | Mensaje `MSG-MAS-CNF-082` con botones "Confirmar" y "Cancelar". | ✅ Entregado |
| `btnGuardarEdicion` | Botón de Acción Principal | **Sí** | Dispara confirmación y transmite la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si no hay cambios (formulario pristine) o durante el guardado. | ✅ Entregado |
| `btnCancelarEdicion` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar modificaciones. Dispara `onClick`. | Descarta cambios locales y cierra la ventana emergente. | ✅ Entregado |
| `spnActualizando` | Indicador de Progreso | **No** | Informa el estado de actualización asíncrona. | Spinner sobre el botón de guardado. | ✅ Entregado |
| `tstNotificacionEdicion` | Notificación Toast | **No** | Alerta visual tras actualización exitosa o error de concurrencia. | Toast verde de éxito o rojo de error en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La asignación modificada se circunscribe estrictamente al ámbito presupuestario de gasto operativo (**OPEX**). | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | La suspensión lógica de la asignación (`estado = 0`) inhabilita de inmediato a la contrata para recibir órdenes de compra bajo dicha línea OPEX. | Bloqueo Financiero Operativo |
| `RN-GLO-001` | Auditoría Inmutable | Prohibición absoluta de eliminación física (*Soft Delete* obligatorio). Cada actualización persiste `id_usuario_registro` y timestamp del servidor. | Integridad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:write` (equivalente a permiso DB 344 en modo actualización). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-082`  
  *Texto oficial:* `"Asignación de Línea OPEX Proveedor actualizada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-082`  
  *Texto oficial:* `"¿Está seguro de cambiar el estado de la asignación a {nuevoEstado}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRV-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRV-004`: `"Hubo un error al recibir el id."`
  * `MSG-MAS-PRV-008`: `"Hubo un error al actualizar la linea opex proveedor."`
  * `MSG-MAS-PRV-009`: `"La asignación ingresada ya existe para este proveedor y línea."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlEditLineaOpexProv` (Ventana Modal de Edición):**
  * *Función Operativa:* Presenta los parámetros de la asignación seleccionada en la grilla principal.
  * *Comportamiento:* Carga los catálogos y precarga los valores vigentes mediante llamada a `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}`.
* **Control de Estado `cboEditEstado` (Soft Delete):**
  * *Función Operativa:* Permitir al analista conmutar la condición operativa de la asignación entre `ACTIVO` y `INACTIVO`.
  * *Efecto Inmediato:* Si se cambia a `INACTIVO`, el diálogo de confirmación `dlgConfirmarEdicion` alerta que la contrata no podrá recibir órdenes de compra asociadas a esta línea.
* **`btnGuardarEdicion` (Persistencia Transaccional):**
  * *Función Operativa:* Transmite la actualización al backend tras validación y confirmación.
  * *Feedback Visual:* Muestra spinner `spnActualizando`, cierra el modal y dispara el toast de éxito `MSG-MAS-SUC-082`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal centrado con cabecera de contexto ("Editar Asignación Línea OPEX Proveedor - ID #{id}"), cuerpo estructurado en dos columnas y pie de acciones.
* **Manejo de Estado Reactivo:** Formulario reactivo precargado con `patchValue()`.
* **Flujo de Interacción:**
  1. En la consola principal (`HU-MAS-080`), el operador pulsa el botón de edición de una fila.
  2. Se abre `mdlEditLineaOpexProv` mostrando los valores vigentes de la asignación.
  3. El usuario modifica algún parámetro o conmuta el estado operativo de `ACTIVO` a `INACTIVO`.
  4. Presiona "Actualizar"; el sistema valida que no exista conflicto de duplicidad y presenta `dlgConfirmarEdicion`.
  5. Tras confirmación, el backend actualiza la entidad `lineaopex_proveedor`.
  6. El modal se cierra, se muestra el toast `MSG-MAS-SUC-082` y la fila en la grilla principal refleja el nuevo estado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-082 @smoke @happy_path @update
Escenario: Actualización exitosa de parámetros de una asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" seleccionó la asignación ID "145" en la grilla principal
  Y abrió el modal "mdlEditLineaOpexProv" con los datos precargados
  Cuando modifica la sub-línea asignada seleccionando "MANTENIMIENTO PREVENTIVO MÓVIL" en "cboEditLineaProv"
  Y presiona el botón "btnGuardarEdicion"
  Y confirma la operación en el diálogo "dlgConfirmarEdicion"
  Entonces el sistema valida la coherencia de la nueva asignación
  Y persiste la actualización en la entidad "lineaopex_proveedor"
  Y registra el usuario responsable y timestamp según "RN-GLO-001"
  Y cierra el modal y despliega la notificación toast "MSG-MAS-SUC-082"
  Y la grilla principal actualiza la fila reflejando los nuevos valores

@HU-MAS-082 @happy_path @soft_delete
Escenario: Suspensión lógica de asignación presupuestal (Soft Delete)
  Dado que la asignación ID "145" se encuentra en estado "ACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "INACTIVO"
  Y pulsa "btnGuardarEdicion"
  Entonces se despliega el diálogo confirmatorio advirtiendo sobre el bloqueo de órdenes de compra
  Cuando el usuario confirma la acción
  Entonces el sistema actualiza "estado = 0" en la base de datos sin eliminar el registro físico
  Y cierra el diálogo modal
  Y la grilla principal muestra el badge "INACTIVO" en color rojo/gris para dicha fila

@HU-MAS-082 @happy_path @reactivation
Escenario: Reactivación operativa de una asignación suspendida previamente
  Dado que la asignación ID "145" se encuentra en estado "INACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "ACTIVO"
  Y confirma la actualización
  Entonces el sistema actualiza "estado = 1" en la base de datos
  Y la contrata queda rehabilitada para emitir órdenes de compra bajo dicha línea
  Y la grilla principal muestra el badge "ACTIVO" en color verde

@HU-MAS-082 @negative @not_found
Escenario: Error al intentar editar un identificador de asignación inexistente
  Dado que se invoca la edición con un identificador ID "999999" que no existe en el sistema
  Cuando se envía la petición de consulta o actualización
  Entonces el backend responde con código HTTP 404 Not Found y el mensaje "MSG-MAS-PRV-004"
  Y la interfaz notifica el error y no abre el formulario modal

@HU-MAS-082 @alternative @cancel
Escenario: Descarte voluntario de modificaciones en formulario de edición
  Dado que el operador modificó el estado o la línea en el modal de edición
  Cuando presiona el botón "btnCancelarEdicion" o la tecla Escape
  Entonces el modal se cierra de inmediato
  Y los cambios temporales se descartan sin afectar el registro en la base de datos
```
