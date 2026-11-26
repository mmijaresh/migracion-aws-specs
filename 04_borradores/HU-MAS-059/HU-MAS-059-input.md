---
id: "HU-MAS-059"
title: "Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/ajaxSaveOpexCombinatoria"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-059`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-COMBINATORIA`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-059` (✅ Entregado)
* **Título de la Historia:** Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir una ventana modal interactiva para ingresar y registrar una nueva combinatoria contable compuesta por Centro de Costos (`CECO`), `Cuenta Contable` y `Área Funcional`, auditando que la terna no se encuentre registrada previamente en el catálogo maestro antes de su inserción definitiva (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la unicidad contable e integridad referencial de las ternas de gasto operativo, evitando duplicidades de claves financieras y asegurando que las obras dispongan de combinatorias válidas para su imputación en SAP ERP (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:combinatoria_opex:create`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura del componente modal `MatDialog` con formulario reactivo `frmRegistroCombinatoria`. Validación asíncrona o al envío contra el backend. Al completar la persistencia exitosa, emite toast informativo, cierra el diálogo y dispara la recarga reactiva de la grilla principal.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/combinatorias-opex` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:combinatoria_opex:create')")`. Valida la no-existencia de la clave compuesta (`ceco`, `cuenta`, `area_funcional`) en `combinatoria_opex`. Inserta el registro con `estado = 1`, fecha actual y usuario de sesión. Responde HTTP 409 Conflict si la terna ya existe.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La creación puntual de combinatorias contables responde a la necesidad de habilitar nuevas imputaciones presupuestales cuando se crean nuevos centros de costos o se abren nuevas líneas operativas en Más Despliegue. Este formulario garantiza que toda nueva terna cumpla con las restricciones de formato contable antes de ser consumida por las obras.
* **Paso previo en la operación:** Visualización de la grilla de combinatorias OPEX (`HU-MAS-058`) y pulsación del botón `btnAbrirModalRegistro`.
* **Paso posterior en la operación:** Asignación de la combinatoria recién registrada a las líneas de subproyectos OPEX para autorizar cotizaciones y emisiones de OC.
* **Premisas de Estado:** La combinatoria propuesta no debe existir en la base de datos (clave única compuesta `ceco + cuenta + area_funcional`).
* 🚫 **Fuera de Alcance:**
  * Carga masiva mediante archivo Excel (atendido en `HU-MAS-060`).
  * Edición o mutación retroactiva de ternas contables previamente vinculadas a órdenes de compra cerradas.
  * Presupuestos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `txt`, `btn`, `lbl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlRegistroCombinatoria` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para el formulario de alta unitaria. | Bloquea el backdrop; permite cierre con tecla Escape o botón de cancelar. | ✅ Entregado |
| `frmRegistroCombinatoria` | Formulario Reactivo | **Sí** | Agrupa y gestiona los estados de validación de los campos contables. | Mantiene el estado `pristine`/`invalid` hasta completar los 3 campos obligatorios. | ✅ Entregado |
| `txtCeco` | Cuadro de Texto / Input | **Sí** | Captura el código alfanumérico del Centro de Costos. Dispara `input`, `blur`. | Obligatorio. Longitud máxima 20 caracteres; sanitización con `trim()`. | ✅ Entregado |
| `txtCuentaContable` | Cuadro de Texto / Input | **Sí** | Captura el código numérico de la Cuenta Contable de gasto. Dispara `input`, `blur`. | Obligatorio. Formato numérico estricto (patrón regex `^[0-9]{6,10}$`). | ✅ Entregado |
| `txtAreaFuncional` | Cuadro de Texto / Input | **Sí** | Captura el código del Área Funcional de imputación. Dispara `input`, `blur`. | Obligatorio. Alfanumérico, máximo 20 caracteres; conversión a mayúsculas. | ✅ Entregado |
| `btnGuardarCombinatoria` | Botón de Acción Principal | **Sí** | Dispara el envío transaccional de la combinatoria. Dispara `onClick`, `submit`. | Se encuentra deshabilitado reactivamente si el formulario es inválido o se está procesando. | ✅ Entregado |
| `btnCancelarRegistro` | Botón de Descarte | **No** | Cierra la ventana modal sin guardar cambios. Dispara `onClick`. | Descarta el formulario y restaura la vista original sin alterar la base de datos. | ✅ Entregado |
| `lblErrorDuplicidad` | Etiqueta de Alerta en Modal | **No** | Muestra el mensaje de error cuando la terna ya existe en el catálogo. | Se visualiza en color rojo al recibir código HTTP 409 (`MSG-MAS-CMB-002`). | ✅ Entregado |
| `spnGuardandoCombinatoria` | Indicador de Progreso | **No** | Informa el estado de guardado asíncrono en base de datos. | Spinner integrado sobre el botón de guardar durante la llamada API. | ✅ Entregado |
| `tstResultadoRegistro` | Notificación Toast | **No** | Emite notificación de confirmación tras el registro exitoso. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-059`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable representa una imputación pura de gasto operativo ante SAP FI/CO. Se exige de forma obligatoria la presencia de los tres atributos contables (`CECO`, `Cuenta`, `Área Funcional`). | Validación de Estructura Contable |
| `RN-MAS-022` | Validación Presupuestal OPEX y Clave Única de Combinatoria | El sistema audita la unicidad de la terna contable. Se prohíbe la inserción de registros cuya combinación de `ceco`, `cuenta` y `area_funcional` ya se encuentre activa en `combinatoria_opex`. | Unicidad / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo nuevo registro persiste de forma automática e inalterable el identificador del usuario creador (`id_usuario_registro`), el timestamp del servidor (`fecha_registro`) y el estado inicial activo (`estado = 1`). | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:combinatoria_opex:create`. | Control de Acceso Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-059`  
  *Texto oficial:* `"Combinatoria contable OPEX registrada exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CMB-002`: `"La combinatoria contable ingresada ya existe."`
  * `MSG-MAS-ERR-059`: `"Debe completar todos los campos obligatorios con formatos contables válidos."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-059`: `"¿Está seguro de registrar la combinatoria contable CECO: {ceco}, Cuenta: {cuenta}, Área Funcional: {area_funcional}?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlRegistroCombinatoria` (Diálogo Modal):**
  * *Función Operativa:* Despliega el entorno aislado para la captura de los 3 parámetros contables.
  * *Evento / Acción Disparadora:* Invocado desde `btnAbrirModalRegistro`.
  * *Feedback Visual:* Diálogo centrado con cabecera "Nueva Combinatoria Contable OPEX" e icono contable.
* **`txtCeco` (Cuadro de Texto):**
  * *Función Operativa:* Captura el Centro de Costos responsable del gasto.
  * *Validación:* Requerido, alfanumérico, sin espacios intermedios ni caracteres especiales.
  * *Feedback Visual:* Mensaje de error reactivo "El Centro de Costos es obligatorio" en caso de desenfoque en blanco.
* **`txtCuentaContable` (Cuadro de Texto):**
  * *Función Operativa:* Captura la cuenta contable del plan de cuentas de Telefónica.
  * *Validación:* Requerido, solo dígitos numéricos (6 a 10 dígitos).
  * *Feedback Visual:* Validación en caliente; si se ingresan letras se bloquea el tipeo.
* **`txtAreaFuncional` (Cuadro de Texto):**
  * *Función Operativa:* Captura el segmento o área funcional asignada.
  * *Validación:* Requerido, alfanumérico, auto-transformado a mayúsculas.
  * *Feedback Visual:* Texto transformado reactivamente con `text-transform: uppercase`.
* **`btnGuardarCombinatoria` (Botón de Acción):**
  * *Función Operativa:* Envía el payload JSON `{ ceco, cuenta, areaFuncional }` al backend.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Validación:* Deshabilitado hasta que `frmRegistroCombinatoria.valid == true`.
  * *Feedback Visual:* Muestra `spnGuardandoCombinatoria` y desactiva el botón para evitar doble inserción.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal reactivo con layout vertical de 3 campos en columnas apiladas con espaciado uniforme y pie de diálogo con botones "Cancelar" y "Guardar".
* **Manejo de Estado Reactivo:** Formulario con `FormBuilder` reactivo tipado. Control de estado con Signals (`isSubmitting = signal(false)`).
* **Flujo de Interacción:**
  1. El analista pulsa "Agregar Combinatoria" en la consola principal.
  2. Se abre `mdlRegistroCombinatoria` con el foco en `txtCeco`.
  3. El usuario completa los tres campos con valores válidos.
  4. El botón `btnGuardarCombinatoria` se activa reactivamente.
  5. Al pulsar "Guardar", el sistema valida la unicidad en el backend.
  6. Si la terna ya existe, el backend responde HTTP 409 y se visualiza `lblErrorDuplicidad` con el mensaje `MSG-MAS-CMB-002`.
  7. Si no existe, se inserta en `combinatoria_opex`, se cierra el modal, se muestra el toast de éxito `MSG-MAS-SUC-059` y la grilla principal refresca su listado automáticamente.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-059 @smoke @happy_path
Escenario: Registro exitoso de una nueva combinatoria contable OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:create" está autenticado
  Y abrió el modal "mdlRegistroCombinatoria"
  Cuando ingresa el CECO "PEN100100", la Cuenta "601101" y el Área Funcional "F001"
  Y presiona el botón "btnGuardarCombinatoria"
  Entonces el sistema valida que la terna contable no existe en la base de datos
  Y persiste el nuevo registro en "combinatoria_opex" con estado ACTIVO
  Y cierra el modal de registro
  Y despliega el mensaje de éxito oficial "MSG-MAS-SUC-059"
  Y actualiza la grilla de combinatorias mostrando el nuevo registro

@HU-MAS-059 @negative @business_rule
Escenario: Bloqueo de registro por clave contable duplicada
  Dado que en el catálogo ya existe una combinatoria con CECO "PEN100100", Cuenta "601101" y Área Funcional "F001"
  Cuando el usuario intenta guardar exactamente la misma terna en el formulario
  Entonces el backend responde con código HTTP 409 Conflict
  Y el modal resalta la alerta "lblErrorDuplicidad" con el mensaje oficial "MSG-MAS-CMB-002": "La combinatoria contable ingresada ya existe."
  Y mantiene el modal abierto permitiendo al usuario corregir los valores

@HU-MAS-059 @negative @validation
Escenario: Bloqueo de envío por campos requeridos incompletos o formato inválido
  Dado que el usuario ingresa un CECO pero deja la Cuenta Contable en blanco o ingresa texto en lugar de números
  Cuando observa el estado del formulario
  Entonces el botón "btnGuardarCombinatoria" se mantiene inactivo
  Y los campos afectados se resaltan en rojo con los mensajes de validación correspondientes

@HU-MAS-059 @alternative @cancel
Escenario: Cancelación del registro y preservación de estado
  Dado que el usuario completó parcialmente los campos en el modal de registro
  Cuando hace clic en "btnCancelarRegistro" o presiona la tecla Escape
  Entonces el modal se cierra sin enviar datos al backend
  Y no se realiza ninguna modificación en la tabla "combinatoria_opex"
```
