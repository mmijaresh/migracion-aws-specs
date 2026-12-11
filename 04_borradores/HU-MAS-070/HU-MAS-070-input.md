---
id: "HU-MAS-070"
title: "Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-069"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "addLineaOpex"
  permission_db_id: 324
  endpoint: "/addLineaOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-070`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-070` (✅ Entregado)
* **Título de la Historia:** Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo para ingresar y dar de alta una nueva denominación de Línea OPEX vinculada a una fase anual operativa, validando previamente que no exista duplicidad para dicha fase (✅ Entregado)
* **Valor / Beneficio (Para):** Ampliar el catálogo maestro de líneas de gasto operativo corriente corporativo en Más Despliegue, permitiendo habilitar nuevos conceptos para la posterior configuración de presupuestos, subproyectos y partidas de contratas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex:create`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `MatDialog` con formulario `frmAddLineaOpex`. Validación en caliente del formato de la descripción y obligatoriedad de fase. Deshabilita el botón de confirmación hasta que los datos sean válidos.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/lineas-opex` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex:create')")`. Valida la unicidad de la tupla `(UPPER(TRIM(descripcion)), fase)` en `lineaopex`. Inserta el registro con `estado = 1`, `fecha_registro = CURRENT_TIMESTAMP` y `id_usuario_registro = principal.userId`. Responde HTTP 409 Conflict ante duplicidad (`MSG-MAS-LIN-004`) o HTTP 201 Created tras la persistencia exitosa.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La creación de una nueva Línea OPEX representa el acto administrativo inicial mediante el cual Finanzas y Operaciones reconocen un nuevo rubro o categoría de gasto operativo (por ejemplo: mantenimiento preventivo, soporte de energía o adecuaciones técnicas). Una vez creada, la línea queda habilitada para que se le asignen techos presupuestales y combinatorias contables.
* **Paso previo en la operación:** Acceso a la consola de consulta (`HU-MAS-069`) y pulsación del botón `btnAbrirModalAddLineaOpex`.
* **Paso posterior en la operación:** Asignación unitaria de presupuesto anual (`HU-MAS-066`), configuración con subproyectos (`HU-MAS-062`) o vinculación a combinatorias contables (`HU-MAS-059`).
* **Premisas de Estado:** La fase anual seleccionada debe encontrarse activa o en etapa de planificación.
* 🚫 **Fuera de Alcance:**
  * Modificación de la descripción o fase una vez creada (requiere proceso de auditoría y desvinculación formal).
  * Asignación inmediata de importes monetarios (atendido en `HU-MAS-066`).
  * Enlace automático a combinatorias CECO/Cuenta (atendido en `HU-MAS-059`).
  * Creación de líneas para proyectos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `txt`, `cbo`, `btn`, `lbl`, `spn`, `tst`, `dlg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlAddLineaOpex` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente del formulario de registro de nueva línea. | Bloquea el backdrop; permite cierre con botón Cancelar o tecla Escape. | ✅ Entregado |
| `frmAddLineaOpex` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones en caliente de los campos de entrada. | Permanece en estado inválido hasta completar descripción y fase válidas. | ✅ Entregado |
| `txtDescripcionLineaOpex` | Cuadro de Texto (MatInput) | **Sí** | Captura la denominación descriptiva de la nueva línea OPEX. Dispara `input`, `blur`. | Obligatorio, longitud de 3 a 100 caracteres, trim automático, caracteres alfanuméricos y espacios. | ✅ Entregado |
| `cboFaseLineaOpex` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la fase anual u operativa vinculada a la nueva línea. Dispara `selectionChange`. | Catálogo de fases anuales activas o próximas (`tabla fase`). | ✅ Entregado |
| `btnGuardarLineaOpex` | Botón de Acción Principal | **Sí** | Abre diálogo de confirmación y transmite la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado asíncrono. | ✅ Entregado |
| `btnCancelarLineaOpex` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta los datos ingresados y restaura el estado de la consola previa. | ✅ Entregado |
| `dlgConfirmarRegistroLineaOpex` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita al usuario antes de persistir. | Mensaje `MSG-MAS-CNF-070` con botones "Aceptar" y "Cancelar". | ✅ Entregado |
| `lblErrorDescripcionInvalida` | Etiqueta de Error en Modal | **No** | Informa error si la descripción no cumple la longitud o formato requerido. | Texto en color rojo bajo el campo de texto (`MSG-MAS-ERR-070`). | ✅ Entregado |
| `lblErrorFaseRequerida` | Etiqueta de Error en Modal | **No** | Informa error si no se ha seleccionado una fase anual. | Texto en color rojo bajo el selector desplegable. | ✅ Entregado |
| `lblErrorDuplicidad` | Etiqueta de Alerta en Modal | **No** | Alerta si la línea ya se encuentra registrada para la fase. | Resaltado en color rojo ante respuesta HTTP 409 (`MSG-MAS-LIN-004`). | ✅ Entregado |
| `spnGuardandoLineaOpex` | Indicador de Progreso | **No** | Muestra el estado de comunicación con la base de datos. | Spinner integrado sobre el botón de guardado durante la petición. | ✅ Entregado |
| `tstResultadoLineaOpex` | Notificación Toast | **No** | Provee feedback visual de confirmación o error en pantalla. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-070`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La línea OPEX base se clasifica estrictamente como gasto operativo. No puede asociarse a elementos PEP de inversión ni proyectos de capitalización. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Unicidad por Fase en Líneas OPEX | No se permite el registro de dos líneas OPEX con la misma descripción (evaluada sin distinción de mayúsculas y sin espacios residuales: $\text{UPPER}(\text{TRIM}(\text{descripcion}))$) para una misma fase anual operativa. | Integridad de Datos Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | El registro inserta automáticamente `estado = 1` (Activo), `fecha_registro = CURRENT_TIMESTAMP` y `id_usuario_registro` proveniente del token JWT autenticado. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:linea_opex:create`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-070`  
  *Texto oficial:* `"Línea OPEX registrada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-070`  
  *Texto oficial:* `"¿Está seguro de registrar la nueva Línea OPEX {descripcion} para la fase {fase}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-LIN-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-LIN-002`: `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."`
  * `MSG-MAS-LIN-003`: `"Error al registrar la Línea OPEX."`
  * `MSG-MAS-LIN-004`: `"La Línea OPEX ingresada ya se encuentra registrada para la fase seleccionada."`
  * `MSG-MAS-ERR-070`: `"La descripción de la Línea OPEX es obligatoria y debe tener entre 3 y 100 caracteres."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlAddLineaOpex` (Diálogo Modal):**
  * *Función Operativa:* Aloja el formulario emergente para el alta unitaria de la nueva línea OPEX.
  * *Evento / Acción Disparadora:* Invocado desde el botón `btnAbrirModalAddLineaOpex` en la consola de consulta.
  * *Feedback Visual:* Modal centrado con cabecera institucional "Agregar Nueva Línea OPEX" y botón de cierre en esquina superior.
* **`txtDescripcionLineaOpex` (Campo de Texto):**
  * *Función Operativa:* Ingreso de la denominación oficial de la línea de gasto (ej. `MANTENIMIENTO PREVENTIVO CLIMATIZACION`).
  * *Validación:* Longitud mínima de 3 caracteres y máxima de 100; recorte automático de espacios.
  * *Feedback Visual:* Contador de caracteres en tiempo real y mensaje de error reactivo si se incumple la longitud.
* **`cboFaseLineaOpex` (Selector Desplegable):**
  * *Función Operativa:* Selección de la fase o año de vigencia operativa de la línea.
  * *Validación:* Campo mandatorio.
  * *Feedback Visual:* Lista desplegable de fases con la fase activa seleccionada por defecto.
* **`btnGuardarLineaOpex` (Botón de Acción):**
  * *Función Operativa:* Dispara la apertura del diálogo de confirmación `dlgConfirmarRegistroLineaOpex` y la persistencia atómica.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Muestra el spinner `spnGuardandoLineaOpex` e inhabilita interacciones concurrentes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal limpio con distribución vertical de dos campos (`txtDescripcionLineaOpex` y `cboFaseLineaOpex`), mensajes de validación alineados y barra inferior de acciones con "Cancelar" y "Guardar Línea OPEX".
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con `Validators.required`, `Validators.minLength(3)`, `Validators.maxLength(100)`. Control de estados asíncronos mediante Signals.
* **Flujo de Interacción:**
  1. El analista pulsa "Agregar Línea OPEX" en la consola principal (`HU-MAS-069`).
  2. Se abre el modal `mdlAddLineaOpex` con el foco automático en `txtDescripcionLineaOpex`.
  3. El usuario escribe la descripción y selecciona la fase correspondiente.
  4. El botón `btnGuardarLineaOpex` se activa automáticamente al completarse los campos requeridos.
  5. Al hacer clic en "Guardar", se abre el diálogo de confirmación `dlgConfirmarRegistroLineaOpex` con el mensaje `MSG-MAS-CNF-070`.
  6. Al confirmar, el sistema envía la petición POST a `/api/v1/mas-despliegue/presupuesto/lineas-opex`.
  7. El backend evalúa la no duplicidad (`RN-MAS-022`) y la integridad del registro.
  8. En caso exitoso, inserta en `lineaopex`, emite el toast `MSG-MAS-SUC-070`, cierra el modal y recarga automáticamente la grilla de la consola principal.
  9. Si la línea ya existe para esa fase, responde HTTP 409 y despliega en el modal la alerta `lblErrorDuplicidad` con el mensaje oficial `MSG-MAS-LIN-004`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-070 @smoke @happy_path
Escenario: Registro exitoso de nueva Línea OPEX Base con confirmación
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:create" está autenticado
  Y abrió el modal "mdlAddLineaOpex" desde la consola de consulta
  Cuando ingresa "MANTENIMIENTO PREVENTIVO ENLACES" en "txtDescripcionLineaOpex"
  Y selecciona la fase "2026" en "cboFaseLineaOpex"
  Y presiona el botón "btnGuardarLineaOpex"
  Entonces el sistema despliega el diálogo de confirmación "dlgConfirmarRegistroLineaOpex" con el mensaje "MSG-MAS-CNF-070"
  Cuando el usuario confirma la acción
  Entonces el sistema valida la no duplicidad de la línea para la fase 2026
  Y persiste el registro en la entidad "lineaopex" con estado ACTIVO
  Y cierra el modal "mdlAddLineaOpex"
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-070"
  Y actualiza la grilla "tblLineasOpex" reflejando la nueva línea registrada

@HU-MAS-070 @negative @business_rule
Escenario: Bloqueo de registro por duplicidad de Línea OPEX en la misma fase
  Dado que ya existe una línea OPEX con denominación "ENERGIA Y CLIMATIZACION" registrada para la fase "2026"
  Cuando el usuario intenta registrar una nueva línea con la descripción "Energía y Climatización" para la fase "2026"
  Y confirma el registro en el diálogo
  Entonces el sistema detecta la colisión de unicidad según la regla "RN-MAS-022"
  Y rechaza la transacción respondiendo con código HTTP 409 Conflict
  Y despliega en el modal la alerta "lblErrorDuplicidad" con el mensaje oficial "MSG-MAS-LIN-004"
  Y mantiene el modal abierto con los datos ingresados para que el usuario pueda corregirlos

@HU-MAS-070 @negative @validation
Escenario: Validación de campos obligatorios y longitud mínima de descripción
  Dado que el usuario tiene abierto el modal "mdlAddLineaOpex"
  Cuando ingresa únicamente 2 caracteres en "txtDescripcionLineaOpex" o deja el campo vacío
  Entonces el formulario "frmAddLineaOpex" permanece en estado inválido
  Y muestra la alerta reactiva "lblErrorDescripcionInvalida" con el mensaje oficial "MSG-MAS-ERR-070"
  Y el botón "btnGuardarLineaOpex" se mantiene deshabilitado

@HU-MAS-070 @alternative @cancel
Escenario: Cancelación voluntaria del registro de Línea OPEX
  Dado que el usuario ingresó datos en el modal "mdlAddLineaOpex"
  Cuando hace clic en el botón "btnCancelarLineaOpex" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y ningún cambio es persistido en la base de datos
  Y se restaura la vista de la consola principal sin alteraciones
```
