---
id: "HU-MAS-075"
title: "Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-073"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMargenPep"
  permission_db_id: 323
  endpoint: "/tipomargenPep"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Low"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-075`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-075` (✅ Entregado)
* **Título de la Historia:** Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir un diálogo modal interactivo para categorizar o actualizar la tipología operativa de margen de un elemento PEP 1 (especialmente para aquellos identificados en estado 'SIN TIPO'), seleccionando una categoría estandarizada del catálogo corporativo (✅ Entregado)
* **Valor / Beneficio (Para):** Clasificar de manera formal el ámbito y política de tolerancia de los elementos PEP según los lineamientos de auditoría financiera de Telefónica e Integratel, facilitando reportes segmentados y reglas de excepción diferenciadas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:margen_pep:write`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `mdlTipoMargenPep` con formulario `frmTipoMargenPep`. Selector desplegable con opciones categorizadas y botón de confirmación con diálogo previo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/margen-pep/{idPepBolsa}/tipo` (PUT) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:margen_pep:write')")`. Valida la validez de la categoría seleccionada contra el catálogo maestro y actualiza la columna `tipo` en `pep1_margen`. Responde HTTP 400 Bad Request si la tipología no es admisible.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La tipificación de margen permite distinguir elementos PEP sujetos a diferentes políticas de control de sobregiro (por ejemplo: `ESTÁNDAR`, `EXCEPCIONAL`, `URGENCIAS`, `RESTRINGIDO`). Los elementos no clasificados se presentan inicialmente con la etiqueta `SIN TIPO`.
* **Paso previo en la operación:** Consulta de la grilla de saldos (`HU-MAS-073`) y clic en el icono de acción de tipificación `icnAccionTipoMargen`.
* **Paso posterior en la operación:** Despliegue del nuevo badge en la grilla principal y aplicación de directivas financieras específicas según el tipo asignado.
* **Premisas de Estado:** Elemento PEP registrado previamente en `pep1_margen`.
* 🚫 **Fuera de Alcance:**
  * Modificación del importe monetario del margen (atendido en `HU-MAS-074`).
  * Gestión de proyectos OPEX.
  * Eliminación física del registro PEP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `frm`, `lbl`, `cbo`, `btn`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlTipoMargenPep` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para la clasificación del margen PEP. | Bloquea backdrop; permite cierre con Cancelar o tecla Escape. | ✅ Entregado |
| `frmTipoMargenPep` | Formulario Reactivo | **Sí** | Gestiona los estados y validación de la selección de categoría. | Inválido hasta seleccionar una opción admisible. | ✅ Entregado |
| `lblModalTipoPep1` | Etiqueta en Modal | **Sí** | Muestra el código del elemento PEP 1 en tipificación. | Formato destacado monospace. | ✅ Entregado |
| `lblModalTipoActual` | Etiqueta en Modal | **Sí** | Muestra la categoría de margen actual (ej. `SIN TIPO`). | Texto informativo en gris o color secundario. | ✅ Entregado |
| `cboModalTipoMargen` | Selector Desplegable (Select2 / MatSelect) | **Sí** | Selecciona la nueva categoría de margen para el PEP. Dispara `selectionChange`. | Catálogo de tipos autorizados (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`). | ✅ Entregado |
| `dlgConfirmarTipoMargen` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita al operador antes de actualizar. | Mensaje `MSG-MAS-CNF-075` con botones "Aceptar" y "Cancelar". | ✅ Entregado |
| `btnGuardarTipoMargen` | Botón de Acción Principal | **Sí** | Dispara confirmación y transmite la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado. | ✅ Entregado |
| `btnCancelarTipoMargen` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta cambios y restaura vista previa. | ✅ Entregado |
| `lblErrorTipoRequerido` | Etiqueta de Error en Modal | **No** | Informa error si no se selecciona ninguna tipología. | Texto en color rojo bajo el selector (`MSG-MAS-ERR-075`). | ✅ Entregado |
| `spnGuardandoTipoMargen` | Indicador de Progreso | **No** | Informa el estado de persistencia asíncrona en backend. | Spinner integrado sobre el botón de guardado. | ✅ Entregado |
| `tstResultadoTipoMargen` | Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o de error. | Despliegue temporal de éxito con texto `MSG-MAS-SUC-075`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La tipificación de margen aplica de forma exclusiva a elementos PEP 1 de inversión de capital. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Categorización de Margen | La categoría asignada (`tipo`) define el perfil operativo y la tolerancia aceptable para autorizaciones de órdenes de compra en HubLean. | Consistencia Operativa |
| `RN-MAS-022` | Validación de Categoría de Margen Homologada | La tipología seleccionada debe corresponder obligatoriamente a una de las categorías válidas homologadas en la política de control presupuestal. | Integridad de Datos Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Toda actualización en `pep1_margen` registra el timestamp del servidor y el usuario ejecutor obtenido del token JWT. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:margen_pep:write`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-075`  
  *Texto oficial:* `"Categoría del margen PEP actualizada exitosamente a {tipo}."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-075`  
  *Texto oficial:* `"¿Está seguro de asignar la categoría de margen {tipo} al elemento PEP {pep1}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-MAR-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-MAR-002`: `"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."`
  * `MSG-MAS-MAR-004`: `"Error al actualizar la categoría del margen PEP."`
  * `MSG-MAS-ERR-075`: `"Debe seleccionar una categoría de margen válida."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlTipoMargenPep` (Diálogo Modal):**
  * *Función Operativa:* Aloja el selector para clasificar el margen del elemento PEP.
  * *Evento / Acción Disparadora:* Invocado desde `icnAccionTipoMargen` en una fila de la grilla principal.
  * *Feedback Visual:* Modal centrado con cabecera "Tipificar Margen PEP - {pep1}".
* **`cboModalTipoMargen` (Selector Desplegable):**
  * *Función Operativa:* Despliega la lista de categorías homologadas (`ESTÁNDAR`, `EXCEPCIÓN`, `URGENCIA`, `RESTRINGIDO`).
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Feedback Visual:* Resalta la opción seleccionada y habilita el botón de guardado.
* **`btnGuardarTipoMargen` (Botón de Acción):**
  * *Función Operativa:* Dispara la apertura del diálogo de confirmación `dlgConfirmarTipoMargen` y la posterior actualización en base de datos.
  * *Evento / Acción Disparadora:* `onClick`, `submit`.
  * *Feedback Visual:* Muestra el spinner `spnGuardandoTipoMargen` e inhabilita interacciones concurrentes.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal reactivo simple con cabecera informativa, selector desplegable de categorías y botones de acción ("Cancelar" y "Guardar").
* **Manejo de Estado Reactivo:** Formulario reactivo con `Validators.required`.
* **Flujo de Interacción:**
  1. El analista pulsa el icono de tipo de margen en una fila de `tblSaldosMargenPep` (`HU-MAS-073`).
  2. Se abre `mdlTipoMargenPep` mostrando el PEP y su categoría actual.
  3. El usuario selecciona la nueva tipología en `cboModalTipoMargen`.
  4. Al pulsar "Guardar", se abre el diálogo `dlgConfirmarTipoMargen` con el mensaje `MSG-MAS-CNF-075`.
  5. Al confirmar, el sistema envía la petición PUT al backend Genesis.
  6. El backend actualiza la columna `tipo` en `pep1_margen`, cierra el modal, muestra el toast de éxito `MSG-MAS-SUC-075` y recarga la grilla principal reflejando el nuevo badge de categoría.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-075 @smoke @happy_path
Escenario: Asignación exitosa de categoría de margen a elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:write" está autenticado
  Y abrió el modal "mdlTipoMargenPep" para el PEP "P-2026-001" en estado "SIN TIPO"
  Cuando selecciona la categoría "ESTÁNDAR" en "cboModalTipoMargen"
  Y presiona el botón "btnGuardarTipoMargen"
  Y confirma la acción en el diálogo "dlgConfirmarTipoMargen"
  Entonces el sistema valida la tipología seleccionada
  Y persiste la categoría en "pep1_margen"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-075"
  Y la grilla principal actualiza la columna TIPO mostrando el badge "ESTÁNDAR"

@HU-MAS-075 @happy_path @update
Escenario: Reclasificación de tipología de margen existente
  Dado que un elemento PEP cuenta con la categoría "ESTÁNDAR"
  Cuando el analista abre el modal, selecciona la tipología "EXCEPCIÓN" y confirma el formulario
  Entonces el sistema actualiza el registro en base de datos
  Y despliega la confirmación oficial "MSG-MAS-SUC-075"
  Y la grilla refleja el nuevo badge en color ámbar

@HU-MAS-075 @negative @validation
Escenario: Bloqueo de confirmación sin selección de categoría
  Dado que el analista tiene abierto el modal "mdlTipoMargenPep"
  Cuando no selecciona ninguna tipología del desplegable o deja la selección vacía
  Entonces el formulario permanece en estado inválido
  Y muestra el mensaje reactivo "lblErrorTipoRequerido" con el texto oficial "MSG-MAS-ERR-075"
  Y el botón "btnGuardarTipoMargen" permanece deshabilitado

@HU-MAS-075 @alternative @cancel
Escenario: Cancelación voluntaria de la tipificación de margen
  Dado que el analista seleccionó una nueva tipología en el modal
  Cuando hace clic en el botón "btnCancelarTipoMargen" o presiona la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y la categoría previa se mantiene sin cambios en la base de datos
```
