---
id: "HU-MAS-062"
title: "Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  endpoint: "/ajaxSaveOpexLineaSubproyecto"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-062`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-062` (✅ Entregado)
* **Título de la Historia:** Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo para asociar de forma unitaria un Subproyecto técnico de Más Despliegue con una Línea OPEX (en su fase activa correspondiente) y una Combinatoria Contable (`CECO`, `Cuenta`, `Área Funcional`), validando que la relación no se encuentre previamente registrada (✅ Entregado)
* **Valor / Beneficio (Para):** Habilitar la imputación presupuestaria y financiera formal de nuevas tipologías de obras operativas, permitiendo que al crear un Itemplan bajo dicho subproyecto el sistema herede de forma inmediata la línea de financiamiento y la cuenta contable de SAP (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:subproyecto_linea:create`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `MatDialog` con formulario reactivo `frmAsignarSubproyectoLinea`. Selectores en cascada con validación de obligatoriedad. Deshabilita el botón de confirmación hasta completar la selección de los 3 catálogos. Cierre automático y recarga de grilla al guardar.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/subproyectos-lineas` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:create')")`. Valida la no-existencia de la clave compuesta (`idSubProyecto`, `idLineaOpexFase`, `idCombinatoria`) en `subproyecto_lineaopex_combinatoria`. Inserta el registro con `estado = 1`, fecha actual y usuario de sesión. Responde HTTP 409 Conflict si la relación ya existe.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La puesta en marcha de un nuevo subproyecto operativo en Más Despliegue (por ejemplo, mantenimiento correctivo o adecuaciones de red) exige definir contractualmente qué línea de presupuesto financiará los costos y bajo qué centro de responsabilidad contable (CECO). Este formulario formaliza dicha regla de enlace.
* **Paso previo en la operación:** Visualización de la grilla de enlaces en la consola de subproyectos (`HU-MAS-061`) y pulsación de `btnAbrirModalAsignacion`.
* **Paso posterior en la operación:** Creación y cotización de obras en `Registro Obra Pin` y `Consulta +Despliegue` bajo el subproyecto parametrizado.
* **Premisas de Estado:** Subproyecto activo en catálogo maestro, Línea OPEX vigente con fase activa y Combinatoria Contable registrada previamente en `combinatoria_opex`.
* 🚫 **Fuera de Alcance:**
  * Carga masiva mediante archivo Excel (cubierto en `HU-MAS-063`).
  * Desvinculación o baja lógica de enlaces (cubierto en `HU-MAS-064`).
  * Subproyectos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `cbo`, `btn`, `lbl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlAsignarSubproyectoLinea` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para el formulario de asignación unitaria. | Bloquea backdrop; permite descarte con tecla Escape o botón cancelar. | ✅ Entregado |
| `frmAsignarSubproyectoLinea` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de los selectores de relación. | Permanece en estado inválido hasta seleccionar los 3 catálogos mandatorios. | ✅ Entregado |
| `cboSubproyecto` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona el Subproyecto técnico a vincular. Dispara `selectionChange`. | Catálogo de subproyectos OPEX activos; incluye buscador de texto. | ✅ Entregado |
| `cboLineaOpexFase` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Línea OPEX y la Fase presupuestaria activa. Dispara `selectionChange`. | Muestra descripción de la línea y el año fiscal correspondiente (ej. `MÓVIL OPEX - 2026`). | ✅ Entregado |
| `cboCombinatoriaContable` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Combinatoria Contable (`CECO` + `Cuenta` + `Área Funcional`). Dispara `selectionChange`. | Catálogo de combinatorias activas registradas en `combinatoria_opex`. | ✅ Entregado |
| `btnGuardarAsignacion` | Botón de Acción Principal | **Sí** | Envía la terna de vinculación hacia el backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es incompleto o durante la llamada HTTP. | ✅ Entregado |
| `btnCancelarAsignacion` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Restaura la vista previa sin alterar la base de datos. | ✅ Entregado |
| `lblErrorDuplicidadEnlace` | Etiqueta de Alerta en Modal | **No** | Muestra el error de duplicidad si la relación ya existe en base de datos. | Resaltado en color rojo ante respuesta HTTP 409 (`MSG-MAS-CFS-002`). | ✅ Entregado |
| `spnGuardandoAsignacion` | Indicador de Progreso | **No** | Visualiza el procesamiento de guardado en base de datos. | Spinner integrado sobre el botón de confirmación. | ✅ Entregado |
| `tstResultadoAsignacion` | Notificación Toast | **No** | Provee feedback de confirmación en pantalla. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-062`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda vinculación debe vincular estrictamente subproyectos tipificados como gasto operativo (**OPEX**) a líneas de gasto corriente y combinatorias contables válidas. | Clasificación Presupuestal |
| `RN-MAS-022` | Validación Presupuestal OPEX y Unicidad de Enlace | Se prohíbe registrar duplicidades. La combinación unívoca de `idSubProyecto`, `idLineaOpexFase` e `idCombinatoria` no debe encontrarse previamente activa en `subproyecto_lineaopex_combinatoria`. | Unicidad / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo nuevo enlace persiste de forma transparente el usuario creador (`id_usuario_registro`), timestamp del servidor y estado `1: ACTIVO`. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:subproyecto_linea:create`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-062`  
  *Texto oficial:* `"Subproyecto asociado exitosamente a la línea OPEX y combinatoria contable."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CFS-002`: `"El subproyecto ya se encuentra asociado a esta línea y combinatoria."`
  * `MSG-MAS-ERR-062`: `"Debe seleccionar el Subproyecto, la Línea OPEX y la Combinatoria Contable requeridos."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-062`: `"¿Está seguro de asociar el subproyecto {subproyecto} a la línea OPEX {linea_opex} y combinatoria contable {combinatoria}?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlAsignarSubproyectoLinea` (Diálogo Modal):**
  * *Función Operativa:* Despliega la interfaz de asignación paramétrica de subproyectos.
  * *Evento / Acción Disparadora:* Invocado desde `btnAbrirModalAsignacion`.
  * *Feedback Visual:* Diálogo centrado con cabecera institucional e icono de enlace presupuestal.
* **`cboSubproyecto` (Selector Desplegable):**
  * *Función Operativa:* Permite seleccionar el subproyecto técnico a configurar.
  * *Validación:* Obligatorio; soporta filtrado dinámico de texto al escribir.
  * *Feedback Visual:* Despliega código y descripción del subproyecto.
* **`cboLineaOpexFase` (Selector Desplegable):**
  * *Función Operativa:* Permite seleccionar la línea de gasto y fase anual correspondiente.
  * *Validación:* Obligatorio.
  * *Feedback Visual:* Muestra el nombre de la línea concatenado al año fiscal (ej. `Adecuaciones PIN - Fase 2026`).
* **`cboCombinatoriaContable` (Selector Desplegable):**
  * *Función Operativa:* Asigna la terna contable de imputación financiera.
  * *Validación:* Obligatorio.
  * *Feedback Visual:* Muestra la terna formateada `CECO: {ceco} | Cuenta: {cuenta} | Área: {area}`.
* **`btnGuardarAsignacion` (Botón de Acción):**
  * *Función Operativa:* Transmite el payload JSON `{ idSubProyecto, idLineaOpexFase, idCombinatoria }` al backend.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Activa `spnGuardandoAsignacion` y bloquea nuevos clics.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal reactivo con layout vertical de 3 campos desplegables en cascada con espaciado uniforme y pie de diálogo con botones "Cancelar" y "Guardar".
* **Manejo de Estado Reactivo:** Formulario con `FormBuilder` reactivo tipado. Control de estado con Signals (`isSubmitting = signal(false)`).
* **Flujo de Interacción:**
  1. El analista pulsa "Asignar Subproyecto" en la consola principal.
  2. Se abre `mdlAsignarSubproyectoLinea` cargando los catálogos en los tres selectores.
  3. El usuario elige el subproyecto, la línea OPEX por fase y la combinatoria contable deseada.
  4. El botón `btnGuardarAsignacion` se habilita automáticamente.
  5. Al pulsar "Guardar", el sistema valida en el backend que la relación no exista previamente.
  6. Si ya existe, el backend retorna HTTP 409 y se visualiza `lblErrorDuplicidadEnlace` con `MSG-MAS-CFS-002`.
  7. Si es válida, el backend inserta el registro, se cierra el modal, se muestra el toast de éxito `MSG-MAS-SUC-062` y la grilla de la consola principal se refresca de inmediato.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-062 @smoke @happy_path
Escenario: Asignación unitaria exitosa de subproyecto a línea OPEX y combinatoria contable
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:create" está autenticado
  Y abrió el modal "mdlAsignarSubproyectoLinea"
  Cuando selecciona el subproyecto "MÓVIL PIN 2026", la línea "LÍNEA MANTENIMIENTO 2026" y la combinatoria "PEN100100 - 601101 - F001"
  Y presiona el botón "btnGuardarAsignacion"
  Entonces el sistema valida que el enlace no existe previamente en la base de datos
  Y persiste el registro en "subproyecto_lineaopex_combinatoria" con estado ACTIVO
  Y cierra el modal de asignación
  Y despliega la notificación oficial "MSG-MAS-SUC-062"
  Y actualiza la grilla principal mostrando la nueva asignación

@HU-MAS-062 @negative @business_rule
Escenario: Bloqueo de asignación por relación ya existente
  Dado que el subproyecto "MÓVIL PIN 2026" ya se encuentra asociado a la línea "LÍNEA MANTENIMIENTO 2026" y combinatoria "PEN100100 - 601101 - F001"
  Cuando el usuario intenta guardar exactamente la misma relación
  Entonces el backend responde con código HTTP 409 Conflict
  Y el modal muestra la alerta "lblErrorDuplicidadEnlace" con el mensaje "MSG-MAS-CFS-002": "El subproyecto ya se encuentra asociado a esta línea y combinatoria."
  Y mantiene el modal abierto permitiendo al usuario modificar la selección

@HU-MAS-062 @negative @validation
Escenario: Bloqueo de envío por omisión de campos requeridos
  Dado que el usuario abre el modal de asignación pero no selecciona la Línea OPEX o la Combinatoria
  Cuando observa el estado del botón "btnGuardarAsignacion"
  Entonces el botón se mantiene deshabilitado reactivamente
  Y se resaltan los campos pendientes de selección

@HU-MAS-062 @alternative @cancel
Escenario: Cancelación de la asignación y preservación de estado
  Dado que el usuario seleccionó valores en el modal de asignación
  Cuando hace clic en "btnCancelarAsignacion" o pulsa la tecla Escape
  Entonces el modal se cierra sin persistir ningún cambio en la base de datos
```
