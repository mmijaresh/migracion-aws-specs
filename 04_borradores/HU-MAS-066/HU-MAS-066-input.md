---
id: "HU-MAS-066"
title: "Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-065"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFase"
  permission_db_id: 319
  endpoint: "/ajaxSaveOpexLinea"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-066`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-066` (✅ Entregado)
* **Título de la Historia:** Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo para registrar un nuevo techo presupuestal o ajustar el importe vigente de una Línea OPEX para una Fase anual específica, validando que el nuevo monto no sea inferior a los importes reales y proyectados ya comprometidos (✅ Entregado)
* **Valor / Beneficio (Para):** Actualizar y gobernar formalmente la capacidad de gasto de las líneas operativas ante ampliaciones presupuestales corporativas o reducciones programadas, manteniendo la coherencia contable con SAP ERP (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_fase:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `MatDialog` con formulario `frmGestionPresupuestoLinea`. Máscara monetaria en tiempo real para `txtMontoPresupuesto`. Deshabilita el botón de confirmación hasta completar campos válidos.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/lineas-fases` (POST/PUT) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:write')")`. Valida que $\text{Presupuesto Nuevo} \ge \text{Monto Real} + \text{Monto Proyectado}$. Actualiza o inserta en `lineaopex_fase` recalculando el saldo disponible. Responde HTTP 422 Unprocessable Entity ante inconsistencias financieras.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** A lo largo del año operativo, las líneas presupuestarias de gasto corriente reciben inyecciones de fondos adicionales o requieren ajustes técnicos. Esta interfaz permite al analista de GETEC parametrizar y mantener actualizados los techos financieros autorizados para cada contrato.
* **Paso previo en la operación:** Consulta de la grilla de presupuestos (`HU-MAS-065`) y clic en "Asignar Presupuesto" o en el icono de edición de una fila.
* **Paso posterior en la operación:** Disponibilidad inmediata del nuevo saldo para autorizar cotizaciones de obras en `Consulta +Despliegue`.
* **Premisas de Estado:** Línea OPEX activa en catálogo maestro y Fase anual en estado vigente o próximo.
* 🚫 **Fuera de Alcance:**
  * Movimientos entre líneas distintas (atendido en `HU-MAS-067`).
  * Carga masiva de líneas y fases (atendido en `HU-MAS-068`).
  * Presupuestos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `cbo`, `txt`, `btn`, `lbl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlGestionPresupuestoLinea` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para el formulario de asignación/ajuste de presupuesto. | Bloquea backdrop; permite descarte con tecla Escape o botón cancelar. | ✅ Entregado |
| `frmGestionPresupuestoLinea` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de los controles monetarios. | Permanece en estado inválido hasta ingresar línea, fase y monto válido $> 0$. | ✅ Entregado |
| `cboLineaOpex` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Línea OPEX a presupuestar. Dispara `selectionChange`. | Catálogo de líneas activas; en modo edición se presenta bloqueado (`disabled`). | ✅ Entregado |
| `cboFase` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la Fase anual a vincular. Dispara `selectionChange`. | Catálogo de fases anuales; en modo edición se presenta bloqueado. | ✅ Entregado |
| `txtMontoPresupuesto` | Cuadro de Texto / Input Numérico | **Sí** | Captura el techo presupuestal asignado en Soles (S/). Dispara `input`, `blur`. | Máscara monetaria de dos decimales; valida que el valor sea mayor a cero. | ✅ Entregado |
| `lblMontoComprometidoActual` | Etiqueta Informativa en Modal | **No** | En modo edición, muestra la suma de Monto Real + Proyectado ya consumido. | Texto en color ámbar con formato moneda para referencia del operador. | ✅ Entregado |
| `btnGuardarPresupuesto` | Botón de Acción Principal | **Sí** | Envía el formulario para persistir el nuevo techo presupuestal. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado. | ✅ Entregado |
| `btnCancelarPresupuesto` | Botón de Descarte | **No** | Cierra el modal sin guardar cambios. Dispara `onClick`. | Descarta el formulario y restaura la vista previa. | ✅ Entregado |
| `lblErrorMontoInvalido` | Etiqueta de Alerta en Modal | **No** | Muestra mensaje de error si el monto propuesto es menor a lo comprometido. | Resaltado en color rojo ante respuesta HTTP 422 (`MSG-MAS-ERR-066`). | ✅ Entregado |
| `spnGuardandoPresupuesto` | Indicador de Progreso | **No** | Informa el estado de guardado asíncrono en base de datos. | Spinner integrado sobre el botón de confirmación. | ✅ Entregado |
| `tstResultadoPresupuesto` | Notificación Toast | **No** | Provee feedback de confirmación tras el registro o modificación. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-066`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El techo presupuestal aplica de forma estricta para gasto operativo. Los saldos no pueden transferirse ni compensarse con bolsas de capitalización CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Techo Mínimo Comprometido | Al modificar un presupuesto existente, el nuevo techo no puede ser inferior al monto ya comprometido ($\text{Presupuesto} \ge \text{Monto Real} + \text{Monto Proyectado}$). Se prohíbe generar saldos disponibles negativos por ajuste de techo. | Control Financiero Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo cambio de presupuesto registra el usuario responsable (`id_usuario_registro`), timestamp del servidor y monto anterior/nuevo en el historial de auditoría. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:linea_fase:write`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-066`  
  *Texto oficial:* `"Presupuesto de Línea OPEX registrado/actualizado exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-ERR-066`: `"El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido."`
  * `MSG-MAS-CFS-001`: `"Su sesión ha expirado, ingrese nuevamente."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-066`: `"¿Está seguro de asignar un presupuesto de S/ {monto} a la línea {linea_opex} para la fase {fase}?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlGestionPresupuestoLinea` (Diálogo Modal):**
  * *Función Operativa:* Despliega el formulario para captura del techo presupuestal anual.
  * *Evento / Acción Disparadora:* Invocado desde `btnAbrirModalAsignacionPresupuesto` o `icnAccionEditarPresupuesto`.
  * *Feedback Visual:* Modal centrado con cabecera dinámica ("Nuevo Presupuesto OPEX" o "Ajustar Presupuesto").
* **`cboLineaOpex` y `cboFase` (Selectores Desplegables):**
  * *Función Operativa:* Definen la clave de imputación anual a presupuestar.
  * *Validación:* Obligatorios en modo creación; bloqueados en modo edición para preservar la clave.
  * *Feedback Visual:* Visualización clara de la línea y el año fiscal.
* **`txtMontoPresupuesto` (Input Numérico):**
  * *Función Operativa:* Captura el importe en Soles del nuevo techo financiero.
  * *Validación:* Mayor a cero, formato numérico con 2 decimales.
  * *Feedback Visual:* Formato automático de separadores de miles y decimales al desenfocar (`blur`).
* **`btnGuardarPresupuesto` (Botón de Acción):**
  * *Función Operativa:* Transmite la actualización hacia el backend Genesis.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Muestra `spnGuardandoPresupuesto` y desactiva interacción.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal con distribución vertical de campos y pie de página con botones "Cancelar" y "Guardar".
* **Manejo de Estado Reactivo:** Formulario reactivo con `FormBuilder` y Signals. Validador personalizado que audita $\text{monto} \ge \text{comprometido}$.
* **Flujo de Interacción:**
  1. El analista pulsa "Asignar Presupuesto" o hace clic en el icono de edición de una fila.
  2. Se abre `mdlGestionPresupuestoLinea`. Si es edición, puebla la línea, fase y muestra `lblMontoComprometidoActual`.
  3. El usuario ingresa el nuevo monto presupuestal.
  4. El botón `btnGuardarPresupuesto` se activa si el monto supera el umbral mínimo comprometido.
  5. Al hacer clic en "Guardar", el backend valida la regla financiera `RN-MAS-022`.
  6. Si es válido, actualiza el registro en `lineaopex_fase`, cierra el modal, muestra el toast de éxito `MSG-MAS-SUC-066` y recarga la grilla principal.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-066 @smoke @happy_path
Escenario: Asignación unitaria exitosa de nuevo presupuesto para Línea OPEX y Fase
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:write" está autenticado
  Y abrió el modal "mdlGestionPresupuestoLinea" en modo creación
  Cuando selecciona la línea "MANTENIMIENTO PIN", la fase "2026" e ingresa el monto "500000.00"
  Y presiona el botón "btnGuardarPresupuesto"
  Entonces el sistema valida que el monto es válido y no existe colisión previa
  Y persiste el nuevo techo en "lineaopex_fase" con estado ACTIVO
  Y cierra el modal de presupuesto
  Y despliega la confirmación oficial "MSG-MAS-SUC-066"
  Y actualiza la grilla principal reflejando el nuevo presupuesto y saldo disponible

@HU-MAS-066 @happy_path @update
Escenario: Ajuste y ampliación exitosa de techo presupuestal vigente
  Dado que una línea OPEX cuenta con un presupuesto de S/ 200,000.00 y un monto comprometido de S/ 150,000.00
  Cuando el analista abre el modal de edición, ingresa un nuevo presupuesto de S/ 300,000.00 y confirma el guardado
  Entonces el sistema actualiza el registro recalculando el saldo disponible a S/ 150,000.00
  Y muestra la notificación de éxito "MSG-MAS-SUC-066"

@HU-MAS-066 @negative @business_rule
Escenario: Bloqueo de ajuste por monto inferior a lo ya comprometido
  Dado que una línea OPEX registra una suma de Monto Real + Proyectado de S/ 180,000.00
  Cuando el usuario intenta reducir el presupuesto ingresando un valor de S/ 150,000.00
  Entonces el sistema rechaza la operación con código HTTP 422 Unprocessable Entity
  Y despliega la alerta "lblErrorMontoInvalido" con el mensaje oficial "MSG-MAS-ERR-066"
  Y mantiene el modal abierto sin alterar los valores en base de datos

@HU-MAS-066 @alternative @cancel
Escenario: Cancelación de la gestión presupuestal sin guardar cambios
  Dado que el usuario modificó el monto en el modal de presupuesto
  Cuando hace clic en el botón "btnCancelarPresupuesto"
  Entonces el modal se cierra y restaura los valores previos en pantalla sin impacto en la base de datos
```
