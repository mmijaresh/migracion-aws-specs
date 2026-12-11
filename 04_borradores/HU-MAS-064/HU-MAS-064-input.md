---
id: "HU-MAS-064"
title: "Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  endpoint: "/getLineaOpexFaseSubproyecto/delete"
target_architecture:
  frontend: "Angular 18+ (MatDialog Confirmation / Soft Delete Action)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Low"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-064`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-064` (✅ Entregado)
* **Título de la Historia:** Desvinculación Controlada de Subproyecto y Línea OPEX con Auditoría Inmutable (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una asignación existente en la grilla y accionar la opción de eliminación, confirmando en un diálogo modal la desvinculación lógica de la relación entre el Subproyecto técnico y su Línea OPEX (✅ Entregado)
* **Valor / Beneficio (Para):** Retirar la vigencia de líneas presupuestarias vencidas o reestructuradas, impidiendo que futuras obras del subproyecto imputen costos sobre combinaciones contables caducas, preservando al mismo tiempo la trazabilidad histórica de obras preexistentes (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:subproyecto_linea:delete`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Despliegue condicional del icono de eliminación (`icnAccionDesvincularFila`) protegido mediante directiva estructural `*hasPermission="'mas_despliegue:presupuesto:subproyecto_linea:delete'"`. Apertura del diálogo de confirmación `MatDialog` y refresco reactivo de la grilla sin recarga completa de la página.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/subproyectos-lineas/{id}` (DELETE) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:delete')")`. Aplica baja lógica (*Soft Delete*) o eliminación controlada en `subproyecto_lineaopex_combinatoria`, registrando el usuario cancelador y timestamp de baja. Retorna HTTP 200 OK con confirmación estructurada.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando un subproyecto móvil concluye su periodo operativo o se reasigna a una nueva línea de gasto corriente, la relación previa debe ser desvinculada para evitar que los gestores continúen registrando obras con cargo a fondos que ya no corresponden.
* **Paso previo en la operación:** Consulta de asignaciones en la consola de subproyectos (`HU-MAS-061`) y clic en el icono de eliminación de una fila activa.
* **Paso posterior en la operación:** Actualización de la grilla principal y bloqueo automático de nuevas imputaciones para el subproyecto desvinculado (`RN-MAS-022`).
* **Premisas de Estado:** La relación debe encontrarse en estado activo en `subproyecto_lineaopex_combinatoria`.
* 🚫 **Fuera de Alcance:**
  * Eliminación física (*Hard Delete*) destructiva que borre registros de auditoría.
  * Alteración retroactiva de órdenes de compra emitidas previamente bajo esta relación.
  * Desvinculación de proyectos CAPEX (gobernado por bajas de Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`icn`, `mdl`, `lbl`, `btn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `icnAccionDesvincularFila` | Icono Interactivo en Fila | **No** | Abre el diálogo de confirmación de desvinculación. Dispara `onClick`. | Visible solo para usuarios con privilegios de eliminación. Icono de papelera con tooltip "Desvincular Subproyecto". | ✅ Entregado |
| `mdlConfirmacionDesvinculacion` | Diálogo Modal de Confirmación | **Sí** | Solicita confirmación explícita para proceder con la desvinculación. | Bloquea backdrop; contiene advertencia de impacto sobre futuras obras. | ✅ Entregado |
| `lblMensajeConfirmacionDesvinculacion` | Etiqueta Informativa en Modal | **Sí** | Despliega el texto de advertencia `MSG-MAS-CNF-064` detallando el subproyecto y línea a desvincular. | Resalta en negrita los nombres del subproyecto y la línea OPEX. | ✅ Entregado |
| `btnConfirmarDesvinculacion` | Botón de Acción Principal | **Sí** | Confirma la desvinculación y envía la petición DELETE al backend. Dispara `onClick`. | Muestra spinner y deshabilita el botón durante la llamada API. | ✅ Entregado |
| `btnCancelarDesvinculacion` | Botón de Descarte | **No** | Cierra el diálogo modal sin ejecutar la desvinculación. Dispara `onClick`. | Descarta el modal y preserva la relación intacta. | ✅ Entregado |
| `spnDesvinculandoRelacion` | Indicador de Progreso | **No** | Informa el estado de procesamiento de la baja en base de datos. | Spinner integrado sobre el botón de confirmación. | ✅ Entregado |
| `tstResultadoDesvinculacion` | Notificación Toast | **No** | Emite notificación tras completarse la desvinculación. | Toast temporal de éxito (`MSG-MAS-SUC-064`) o error (`MSG-MAS-CFS-003`). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La desvinculación impacta exclusivamente sobre estructuras de gasto operativo (**OPEX**), retirando la habilitación de imputación contable corriente. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Asignación de Línea | Al desvincularse la relación, el motor presupuestal bloquea de forma inmediata la creación o cotización de nuevas obras para dicho subproyecto hasta que se asigne una nueva línea. | Control Presupuestal Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | La baja lógica o desvinculación persiste de forma obligatoria el usuario que ejecuta la acción (`id_usuario_cancela`) y la fecha de desvinculación, preservando el histórico. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:subproyecto_linea:delete`. | Control de Acceso Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-064`  
  *Texto oficial:* `"Enlace de subproyecto desvinculado exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CFS-003`: `"Error al desvincular el subproyecto de la línea OPEX."`
  * `MSG-MAS-SEC-002`: `"Acceso denegado: no cuenta con privilegios para desvincular subproyectos de líneas OPEX."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-064`: `"¿Está seguro de desvincular el subproyecto {subproyecto} de la línea OPEX {linea_opex}? Las futuras obras de este subproyecto no podrán imputar sobre esta línea."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`icnAccionDesvincularFila` (Icono Interactivo):**
  * *Función Operativa:* Disparador por fila para iniciar el flujo de baja de la relación seleccionada.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Icono de papelera con efecto hover de color rojo suave y tooltip informativo.
* **`mdlConfirmacionDesvinculacion` (Diálogo Modal):**
  * *Función Operativa:* Solicita la confirmación explícita del usuario para evitar desvinculaciones accidentales.
  * *Evento / Acción Disparadora:* Invocado al pulsar `icnAccionDesvincularFila`.
  * *Feedback Visual:* Modal de advertencia con icono de alerta y texto en negrita con los datos del subproyecto.
* **`btnConfirmarDesvinculacion` (Botón de Acción):**
  * *Función Operativa:* Ejecuta la invocación HTTP DELETE hacia el microservicio.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Activa `spnDesvinculandoRelacion` y deshabilita botones del diálogo.
* **`btnCancelarDesvinculacion` (Botón de Acción):**
  * *Función Operativa:* Descarta la acción de baja y cierra el modal sin alterar registros.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Cierre inmediato del diálogo modal.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal estándar de confirmación de Angular Material (`MatDialog`) con botón de peligro en color rojo de advertencia.
* **Manejo de Estado Reactivo:** Uso de Signals para el estado del diálogo (`isDeleting = signal(false)`). Al completarse la respuesta del backend, se remueve reactivamente la fila de la señal de lista sin requerir recarga total.
* **Flujo de Interacción:**
  1. El analista identifica la relación a desvincular en `tblEnlacesSubproyectoLinea`.
  2. Pulsa el icono `icnAccionDesvincularFila`.
  3. Se abre `mdlConfirmacionDesvinculacion` con el mensaje `MSG-MAS-CNF-064`.
  4. Si presiona "Cancelar", el diálogo se cierra sin cambios.
  5. Si presiona "Confirmar Desvinculación", el backend ejecuta la baja lógica y retorna HTTP 200.
  6. El diálogo se cierra, se despliega el toast `MSG-MAS-SUC-064` y la fila desaparece reactivamente de la grilla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-064 @smoke @happy_path
Escenario: Desvinculación exitosa de un subproyecto respecto a su línea OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:delete" está autenticado
  Y visualiza en la grilla la asignación del subproyecto "MÓVIL PIN 2026" con la línea "LÍNEA MANTENIMIENTO 2026"
  Cuando hace clic en el icono "icnAccionDesvincularFila" de dicha fila
  Y confirma la acción en el modal "mdlConfirmacionDesvinculacion"
  Entonces el sistema procesa la baja lógica en "subproyecto_lineaopex_combinatoria"
  Y cierra el diálogo modal
  Y muestra la notificación de éxito oficial "MSG-MAS-SUC-064"
  Y remueve reactivamente la fila de la grilla de asignaciones

@HU-MAS-064 @negative @security
Escenario: Ocultamiento del control de desvinculación para usuarios sin privilegios de eliminación
  Dado que un usuario con rol de solo lectura ingresa a la consola de configuraciones de subproyecto
  Cuando inspecciona las filas de la grilla "tblEnlacesSubproyectoLinea"
  Entonces el icono "icnAccionDesvincularFila" no se visualiza en la columna de acciones

@HU-MAS-064 @negative @server_error
Escenario: Manejo de error ante fallo transaccional en la desvinculación
  Dado que el analista confirma la desvinculación de una relación
  Pero ocurre una falla de conectividad o error de base de datos en el servidor
  Entonces el sistema intercepta el error con código HTTP 500
  Y despliega la alerta oficial "MSG-MAS-CFS-003": "Error al desvincular el subproyecto de la línea OPEX."
  Y mantiene la fila visible en la grilla

@HU-MAS-064 @alternative @cancel
Escenario: Cancelación de la desvinculación y preservación de la asignación
  Dado que el analista abrió el modal de confirmación de desvinculación
  Cuando hace clic en el botón "btnCancelarDesvinculacion"
  Entonces el modal se cierra sin enviar ninguna petición al servidor
  Y la asignación permanece activa en la base de datos y visible en la grilla
```
