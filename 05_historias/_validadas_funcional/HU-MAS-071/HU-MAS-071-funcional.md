---
id: "HU-MAS-071-funcional"
code: "HU-MAS-071"
title: "Especificación Funcional: Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
flow_reference: "FLUJO-MAS-ADM-PRE-ID-PRODUCTO"
---

# HU-MAS-071: Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)

> **Documento:** Especificación Funcional de Detalle  
> **Sistema Destino:** Plan Obra 2.1 / HubLean / Más Despliegue  
> **Módulo:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO` (`02_contexto/flujos/mas_despliegue/administrativo/mant_id_producto.md`)  

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal (Como / Quiero / Para)
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Consultar en una grilla interactiva el catálogo de IDs de Producto de inversión, registrar nuevos identificadores numéricos mediante un diálogo modal y editar la descripción o conmutar el estado operativo (Activo/Inactivo) de productos existentes,
* **Para:** Mantener homologado y controlado el catálogo corporativo de productos de capitalización en Más Despliegue, garantizando que solo los códigos vigentes y autorizados sean utilizados para la tipificación y cotización de órdenes de compra CAPEX ante SAP ERP (`RN-MAS-022`).

### 1.2 Justificación de Negocio
En los proyectos de infraestructura de red móvil financiados mediante presupuesto de capital (**CAPEX**), cada orden de compra debe vincularse obligatoriamente a un Identificador de Producto que tipifique la inversión patrimonial ante los sistemas de contabilidad corporativa. Disponer de una interfaz centralizada para gobernar estos códigos permite a los supervisores de finanzas habilitar rápidamente nuevos conceptos de inversión y suspender aquellos en desuso, evitando inconsistencias contables en la emisión de pedidos de compra.

---

## 2. Alcance Operativo y Contexto de Uso

### 2.1 Contexto de Uso Operativo
1. **Punto de Entrada:** El usuario ingresa a la consola de *Mantenimiento de ID Producto* y selecciona la pestaña *Productos CAPEX* (`tabProductosCapex`).
2. **Interacciones Principales:**
   - **Consulta y Filtrado:** Visualiza el listado de productos de inversión. Puede filtrar por código numérico de producto y por estado operativo (`Todos`, `Activo`, `Inactivo`).
   - **Alta de Nuevo Producto:** Presiona el botón *Registrar Id Producto* (`btnAbrirModalRegCapex`), abriendo el modal `mdlProductoCapex` en modo creación. Ingresa el código numérico, la descripción y selecciona el estado inicial.
   - **Edición y Conmutación de Estado:** Hace clic en el icono de edición de una fila (`icnEditarProductoCapex`) para actualizar la descripción funcional o conmuta directamente el interruptor de estado (`tglConmutarEstadoCapex`) previa confirmación interactiva.
3. **Punto de Salida:** Notificación de éxito y actualización automática de la grilla de productos de inversión.

### 2.2 Delimitación del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance:**
  - Consulta paginada y filtrada del catálogo de IDs de Producto CAPEX.
  - Formulario modal emergente para el alta de nuevos productos con validación numérica y de unicidad.
  - Edición de la descripción y conmutación de estado activo/inactivo de productos existentes.
  - Bloqueo en modo solo lectura del código de producto durante la edición para preservar la integridad referencial.
  - Diálogo de confirmación interactivo antes de consolidar el alta o actualización.
* 🚫 **Fuera del Alcance:**
  - Parametrización de cuentas contables operativas OPEX (gobernado en `HU-MAS-072`).
  - Creación y administración de bolsas presupuestales PEP (atendido en `HU-MAS-049` a `HU-MAS-052`).
  - Modificación del código numérico primario de un producto ya registrado.
  - Liquidación o certificación financiera de obras.

---

## 3. Matriz de Componentes de Interfaz y Comportamiento UI

> Todos los identificadores de control se adhieren a la nomenclatura canónica de prefijos (`pnl`, `tab`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `spn`, `tst`, `bdg`, `tgl`, `icn`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
| :--- | :---: | :---: | :--- | :--- |
| `tabProductosCapex` | Pestaña de Navegación | **Sí** | Conmuta a la vista de productos de inversión CAPEX. Evento `tabChange`. | Subrayado activo y carga asíncrona de la grilla CAPEX. |
| `pnlFiltrosProductoCapex` | Panel Contenedor | **Sí** | Agrupa los controles de filtrado superior. | Tarjeta elevada responsiva con inputs y botones. |
| `txtFiltroIdProductoCapex` | Cuadro Numérico | **No** | Filtra por código numérico de ID Producto. Eventos `input`, `blur`. | Máscara numérica estricta; ignora letras o símbolos. |
| `cboFiltroEstadoCapex` | Selector Desplegable | **No** | Filtra por estado operativo. Evento `selectionChange`. | Opciones: *Todos*, *Activo*, *Inactivo*. |
| `btnFiltrarProductoCapex` | Botón Primario | **Sí** | Ejecuta la búsqueda filtrada. Evento `onClick`. | Activa spinner y recarga la grilla `tblProductosCapex`. |
| `btnLimpiarFiltrosCapex` | Botón Secundario | **No** | Restablece los filtros a valores por defecto. Evento `onClick`. | Limpia input y selector, recargando el catálogo completo. |
| `btnAbrirModalRegCapex` | Botón Acción Modal | **No** | Abre modal en modo creación (`flgAction = 1`). Evento `onClick`. | Visible para usuarios con permisos de escritura. |
| `tblProductosCapex` | Grilla de Datos | **Sí** | Despliega los IDs de Producto de inversión registrados. | Paginación (10, 25, 50 registros) con ordenamiento y badges. |
| `lblItemNumeroCapex` | Etiqueta en Fila | **Sí** | Número correlativo ordinal en la grilla (`NRO`). | Secuencia numérica ascendente calculada en cliente. |
| `lblIdProductoCapex` | Etiqueta Numérica | **Sí** | Código numérico del ID Producto de inversión. | Tipografía monospace destacada. |
| `lblDescProductoCapex` | Etiqueta en Fila | **Sí** | Denominación funcional o técnica del producto. | Texto descriptivo con tooltip informativo. |
| `bdgEstadoProductoCapex` | Badge Semántico | **Sí** | Indicador de estado del producto. | Verde para `ACTIVO` (1) o gris para `INACTIVO` (0). |
| `icnEditarProductoCapex` | Icono Interactivo | **No** | Abre el modal en modo edición (`flgAction = 2`). Evento `onClick`. | Carga datos de la fila con código bloqueado en solo lectura. |
| `tglConmutarEstadoCapex` | Slide Toggle | **No** | Conmuta el estado Activo/Inactivo directamente. Evento `change`. | Diálogo de confirmación previo a la persistencia. |
| `mdlProductoCapex` | Modal Dialog | **Sí** | Ventana emergente para registrar o editar un ID Producto. | Bloquea backdrop; cierre mediante Cancelar o Escape. |
| `frmProductoCapex` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de los campos. | Inválido hasta completar código numérico y descripción válidos. |
| `txtModalIdProductoCapex` | Entrada Numérica | **Sí** | Captura el código numérico del producto. Eventos `input`, `blur`. | Solo dígitos, obligatorio; en modo edición se muestra solo lectura. |
| `txtModalDescProductoCapex`| Entrada de Texto | **Sí** | Captura la descripción del producto. Eventos `input`, `blur`. | Longitud de 3 a 150 caracteres, obligatorio. |
| `cboModalEstadoCapex` | Selector Desplegable | **Sí** | Define el estado operativo (`1: ACTIVO`, `0: INACTIVO`). | Selección obligatoria de estado. |
| `btnGuardarProductoCapex` | Botón Primario en Modal | **Sí** | Envía la petición de alta o edición. Evento `onClick`. | Deshabilitado si el formulario es inválido o durante el guardado. |
| `btnCancelarProductoCapex`| Botón Secundario en Modal | **No** | Cierra el modal sin guardar cambios. Evento `onClick`. | Descarta cambios y restaura vista previa. |
| `spnCargandoProductoCapex` | Indicador de Carga | **No** | Informa el estado de persistencia asíncrona. | Spinner circular sobre el botón o la grilla. |
| `tstNotificacionProductoCapex`| Notificación Toast | **No** | Notifica resultados en esquina superior derecha. | Feedback temporal con texto oficial `MSG-MAS-SUC-071`. |

---

## 4. Reglas de Negocio Oficiales y Mensajería de Error

### 4.1 Catálogo Oficial de Reglas Aplicables

1. **`RN-MAS-010` — Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:**
   - Los productos registrados en este módulo corresponden estrictamente al ámbito de capitalización de infraestructura (**CAPEX**). Quedan inhibidos de vinculación con cuentas contables de gasto corriente operativo.
2. **`RN-MAS-022` — Validación de Unicidad y Existencia de ID Producto CAPEX:**
   - No se permite el registro de dos productos con el mismo código numérico `id_producto`. Si el código ya se encuentra registrado, el sistema rechaza la transacción con código HTTP 409 Conflict y mensaje `MSG-MAS-PRD-004`. En modo edición, el código numérico permanece bloqueado en modo solo lectura (`readonly`).
3. **`RN-GLO-001` — Auditoría Inmutable y Registro de Trazabilidad:**
   - Toda creación o modificación persiste el identificador del usuario responsable autenticado, timestamp UTC del servidor y estado operativo.
4. **`RN-GLO-002` — Prerrequisito de Autenticación y Rol Activo:**
   - Exige sesión activa y pertenencia a roles autorizados con scopes `mas_despliegue:presupuesto:id_producto_capex:read` para consulta y `:write` para mutaciones.

### 4.2 Matriz de Mensajería Oficial (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Comportamiento en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-071` | Éxito | *"Identificador de Producto CAPEX registrado/actualizado exitosamente."* | Notificación Toast verde. Cierra el modal y refresca la grilla. |
| `MSG-MAS-CNF-071` | Confirmación | *"¿Está seguro de registrar/actualizar el ID Producto CAPEX {id_producto}?"* | Diálogo emergente interactivo previo al guardado definitivo. |
| `MSG-MAS-PRD-004` | Error Negocio | *"El Id Producto ingresado ya se encuentra registrado."* | Banner rojo en el modal. Mantiene el formulario abierto para corregir. |
| `MSG-MAS-ERR-071` | Validación | *"El ID de Producto debe ser un número entero positivo y la descripción debe contener entre 3 y 150 caracteres."* | Mensaje reactivo bajo los campos correspondientes. |
| `MSG-MAS-PRD-001` | Error Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Modal de alerta y redirección automática al login. |
| `MSG-MAS-PRD-002` | Error Permisos | *"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."* | Bloqueo de interfaz con código HTTP 403 Forbidden. |

---

## 5. Flujo Operativo y Diagrama de Navegación de Usuario

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Selección de Pestaña"]
        start_node(["🟢 Inicio: Acceso a /presupuesto/mantenimiento-productos"]) --> check_auth{"❓ ¿Sesión Activa y Scope?"}
        check_auth -- "No" --> show_err_auth["🔴 Alerta MSG-MAS-PRD-001 / PRD-002"]
        show_err_auth --> redirect_login["🚪 Redirigir a Login"]
        check_auth -- "Sí" --> click_tab_capex["📋 Seleccionar Pestaña tabProductosCapex"]
        click_tab_capex --> load_grid["📊 Cargar tblProductosCapex con productos de inversión"]
    end

    subgraph S2 ["2. Búsqueda y Filtrado"]
        load_grid --> user_filter_action{"❓ ¿Desea filtrar?"}
        user_filter_action -- "Sí" --> input_filters["📝 Ingresar ID Producto o seleccionar estado"]
        input_filters --> click_filter["👆 Clic en btnFiltrarProductoCapex"]
        click_filter --> query_data["⚙️ Consulta filtrada en backend"]
        query_data --> update_grid["📊 Actualizar tblProductosCapex"]
        update_grid --> load_grid
        user_filter_action -- "No" --> select_operation{"❓ ¿Operación a Ejecutar?"}
    end

    subgraph S3 ["3. Alta o Edición de Producto CAPEX"]
        select_operation -- "Registrar Nuevo" --> open_modal_create["📋 Abrir mdlProductoCapex (Modo Creación: Código editable)"]
        open_modal_create --> input_create_data["📝 Ingresar código numérico, descripción y estado"]
        
        select_operation -- "Editar Existente" --> open_modal_edit["📋 Abrir mdlProductoCapex (Modo Edición: Código readonly)"]
        open_modal_edit --> input_edit_data["📝 Modificar descripción o estado operativo"]
        
        input_create_data --> click_save["👆 Clic en btnGuardarProductoCapex"]
        input_edit_data --> click_save
        click_save --> show_confirm["❓ Diálogo MSG-MAS-CNF-071: Confirmar operación"]
        show_confirm -- "Cancela" --> cancel_confirm["↩️ Retornar al modal"]
        show_confirm -- "Acepta" --> check_dup{"❓ ¿Es creación y el ID Producto ya existe?"}
        check_dup -- "Sí (Colisión 409)" --> show_err_dup["🔴 Alerta MSG-MAS-PRD-004: ID Producto ya registrado"]
        show_err_dup --> cancel_confirm
        check_dup -- "No (Único o Edición)" --> persist_data["⚙️ Backend: Insertar o actualizar en config_id_producto_capex"]
    end

    subgraph S4 ["4. Cierre y Notificación"]
        persist_data --> close_modal_success["🚪 Cerrar modal mdlProductoCapex"]
        close_modal_success --> show_toast_success["🎉 Desplegar Toast MSG-MAS-SUC-071"]
        show_toast_success --> refresh_main_grid["🔄 Actualizar grilla tblProductosCapex"]
        refresh_main_grid --> end_node(["🔴 Fin: Catálogo Actualizado"])
    end
```

---

## 6. Prototipos de Pantalla y Estados de Interfaz To-Be

### 6.1 Barra Superior y Pestañas de Navegación
* **Pestañas:** Pestaña activa *Productos CAPEX* (`tabProductosCapex`) con subrayado azul corporativo y pestaña inactiva *Cuentas OPEX* (`tabCuentasOpex`).
* **Panel de Filtros (`pnlFiltrosProductoCapex`):**
  - Entrada numérica `txtFiltroIdProductoCapex` con placeholder *"Buscar por ID Producto (ej. 5000045046)..."*.
  - Desplegable `cboFiltroEstadoCapex` con opciones: *Todos*, *Activo*, *Inactivo*.
  - Botón primario `Filtrar` y botón secundario `Limpiar`.
  - Botón destacado a la derecha: `+ Registrar Id Producto` (`btnAbrirModalRegCapex`).

### 6.2 Grilla Principal de Datos (`tblProductosCapex`)
* **Columnas:**
  1. `NRO`: Correlativo (1, 2, 3...).
  2. `ID PRODUCTO`: Código en formato monospace destacado (ej. `5000045046`).
  3. `DESCRIPCIÓN`: Denominación del producto (ej. *"ADECUACION PLANTA EXTERNA SBE"*).
  4. `ESTADO`: Badge verde `ACTIVO` o gris `INACTIVO`.
  5. `ACCIÓN`: Botón con icono de lápiz para editar (`icnEditarProductoCapex`) e interruptor slide toggle para conmutar estado (`tglConmutarEstadoCapex`).

### 6.3 Diálogo Modal de Registro / Edición (`mdlProductoCapex`)
* **Modo Creación:** Campo `txtModalIdProductoCapex` habilitado para ingreso numérico; contador de caracteres en descripción `(0/150)`; selector de estado con opción `1: ACTIVO` predeterminada.
* **Modo Edición:** Campo `txtModalIdProductoCapex` en gris bloqueado (`readonly`) con candado de seguridad; descripción editable; selector de estado activo para conmutación.

---

## 7. Casos de Uso y Escenarios Operativos Detallados

### 7.1 Caso de Uso CU-01: Alta de Nuevo Identificador de Producto (Happy Path)
* **Actor:** Analista GETEC.
* **Precondición:** Se aprobó una nueva familia de equipamiento 5G para obras móviles de inversión.
* **Flujo Principal:**
  1. El analista pulsa *+ Registrar Id Producto*.
  2. Escribe el código *"5000045099"* y la descripción *"EQUIPAMIENTO ACCESO BANDA ANCHA"*.
  3. Selecciona el estado *"1: ACTIVO"*.
  4. Pulsa *Guardar*.
  5. Confirma en el diálogo interactivo `MSG-MAS-CNF-071`.
  6. El sistema comprueba que el código no existe, lo persiste en base de datos, cierra el modal y despliega `MSG-MAS-SUC-071`.

### 7.2 Caso de Uso CU-02: Detección de Código Duplicado
* **Actor:** Supervisor Financiero.
* **Escenario:** El supervisor intenta dar de alta el código *"5000045046"*, el cual ya se encuentra asignado a otra línea de inversión.
* **Flujo:**
  1. Ingresa los datos y pulsa guardar.
  2. Al confirmar, el backend detecta la colisión de clave única y responde HTTP 409 Conflict.
  3. El modal muestra el banner de error `MSG-MAS-PRD-004`.
  4. El formulario se mantiene abierto permitiendo rectificar el código ingresado.

### 7.3 Caso de Uso CU-03: Inactivación Lógica de Producto en Desuso
* **Actor:** Analista GETEC.
* **Escenario:** Se requiere suspender la emisión de nuevas órdenes de compra bajo un concepto obsoleto.
* **Flujo:**
  1. Pulsa el icono de edición en la fila del producto.
  2. En el modal, cambia el estado a *"0: INACTIVO"*.
  3. Pulsa guardar y confirma.
  4. La grilla actualiza el badge a gris `INACTIVO`.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-071 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de IDs de Producto CAPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:id_producto_capex:read" está autenticado
  Cuando accede a la pestaña CAPEX en la consola de mantenimiento de productos
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblProductosCapex" con los registros de productos de inversión
  Y muestra las columnas NRO, ID PRODUCTO, DESCRIPCIÓN, ESTADO y ACCIÓN

@HU-MAS-071 @happy_path @create
Escenario: Alta interactiva exitosa de nuevo ID de Producto CAPEX
  Dado que el analista abrió el modal "mdlProductoCapex" en modo creación
  Cuando ingresa el código "5000045099" en "txtModalIdProductoCapex"
  Y escribe la descripción "EQUIPAMIENTO ACCESO BANDA ANCHA" en "txtModalDescProductoCapex"
  Y selecciona el estado "1: ACTIVO" en "cboModalEstadoCapex"
  Y presiona el botón "btnGuardarProductoCapex"
  Entonces el sistema valida la no duplicidad del código de producto
  Y persiste el registro en "config_id_producto_capex" con estado ACTIVO
  Y cierra el diálogo modal
  Y muestra la notificación de éxito "MSG-MAS-SUC-071"
  Y actualiza la grilla reflejando el nuevo producto registrado

@HU-MAS-071 @happy_path @update
Escenario: Edición de descripción y actualización de estado de producto CAPEX
  Dado que existe un producto CAPEX con código "5000045046" en estado ACTIVO
  Cuando el analista pulsa el icono de edición de la fila correspondiente
  Entonces se abre el modal "mdlProductoCapex" mostrando el código en modo solo lectura
  Cuando modifica la descripción a "ADECUACION PLANTA EXTERNA SBE V2" y selecciona estado "0: INACTIVO"
  Y presiona "btnGuardarProductoCapex"
  Entonces el sistema actualiza el registro en "config_id_producto_capex"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-071"
  Y la grilla muestra el badge en estado INACTIVO

@HU-MAS-071 @negative @business_rule
Escenario: Bloqueo de registro por código de ID Producto duplicado
  Dado que ya existe en el sistema un producto CAPEX con código "5000045046"
  Cuando el usuario intenta registrar un nuevo producto con el mismo código "5000045046"
  Y confirma el formulario en el modal
  Entonces el sistema detecta la colisión de clave según la regla "RN-MAS-022"
  Y rechaza la operación respondiendo HTTP 409 Conflict
  Y muestra en pantalla la alerta oficial "MSG-MAS-PRD-004"
  Y mantiene el modal abierto para que el operador corrija el valor

@HU-MAS-071 @negative @validation
Escenario: Validación de entrada numérica obligatoria para código de producto
  Dado que el usuario tiene abierto el formulario en el modal "mdlProductoCapex"
  Cuando intenta ingresar caracteres alfabéticos en "txtModalIdProductoCapex" o deja el campo vacío
  Entonces el control bloquea el ingreso de texto no numérico y marca el campo como inválido
  Y muestra el mensaje reactivo "MSG-MAS-ERR-071"
  Y el botón "btnGuardarProductoCapex" permanece deshabilitado

@HU-MAS-071 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin guardar cambios
  Dado que el analista ingresó datos en el modal de alta CAPEX
  Cuando presiona el botón "btnCancelarProductoCapex" o la tecla Escape
  Entonces el modal se cierra inmediatamente
  Y ningún cambio es aplicado en la base de datos
```

---

## 9. Dependencias Funcionales y Trazabilidad de Procesos

* **Historias Antecesoras / Prerrequisitos:** Ninguna (entidad de configuración base).
* **Historias Sucesoras / Vinculadas:**
  - `HU-MAS-072`: Consola y Parametrización de Cuentas Contables por Producto OPEX (pestaña complementaria).
  - `HU-MAS-001`: Registro de Obra / Creación de Itemplan (utiliza estos IDs para órdenes CAPEX).
* **Trazabilidad Macro:** Épica `HL-134` (Mantenimiento de Presupuestos OPEX y CAPEX) en `02_contexto/matrices/matriz_mas_despliegue.csv`.

---

## 10. Métricas de Éxito y Quality Gates Funcionales

1. **Integridad de Clave:** Imposibilidad de registrar códigos duplicados gracias a la validación concurrente y de base de datos.
2. **Eficiencia en Consulta:** Tiempo de respuesta en la grilla inferior a 200 ms.
3. **Calidad de Interfaz:** Cumplimiento de accesibilidad WCAG 2.1 AA en formularios y conmutadores.

