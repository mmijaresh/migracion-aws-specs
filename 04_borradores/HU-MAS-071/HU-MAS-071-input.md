---
id: "HU-MAS-071"
title: "Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-ID-PRODUCTO"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/mant_id_producto.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantIdProducto"
  permission_db_id: 343
  endpoint: "/getMantIdProducto"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Form Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-071`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-071` (✅ Entregado)
* **Título de la Historia:** Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla interactiva el catálogo de IDs de Producto de inversión, registrar nuevos identificadores mediante diálogo modal, y editar la descripción o conmutar el estado operativo (Activo/Inactivo) de productos existentes (✅ Entregado)
* **Valor / Beneficio (Para):** Mantener homologado y controlado el catálogo corporativo de productos de capitalización en Más Despliegue, garantizando que solo los códigos autorizados y vigentes sean utilizados para la emisión y tipificación de órdenes de compra CAPEX (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Consulta:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
  * **Escritura y Mantenimiento:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:id_producto_capex:read` (para consulta) y `mas_despliegue:presupuesto:id_producto_capex:write` (para alta y edición).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pestaña `tabProductosCapex` protegida con directivas estructurales `*hasPermission`. Modal reactivo `mdlProductoCapex` con validaciones de campos numéricos y deshabilitación reactiva de botón de guardado.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `/api/v1/mas-despliegue/presupuesto/productos-capex` (GET, POST, PUT) protegidos con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:id_producto_capex:read')")` y `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:id_producto_capex:write')")`. Valida unicidad de `id_producto` en `config_id_producto_capex`. Responde HTTP 409 Conflict ante duplicidad (`MSG-MAS-PRD-004`) y HTTP 400 Bad Request ante parámetros inválidos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos de infraestructura y red móvil financiados con capital (**CAPEX**), cada orden de compra y bolsa presupuestal requiere un **ID de Producto** que categorice la naturaleza de la inversión ante SAP ERP (ej. producto canónico `5000045046`). Esta consola permite a Finanzas gobernar qué códigos se encuentran habilitados para el alta y cotización de obras de inversión.
* **Paso previo en la operación:** Definición corporativa de nuevos catálogos de materiales o familias de producto en SAP.
* **Paso posterior en la operación:** Uso de los IDs de Producto activos durante la creación de obras CAPEX en `Registro Obra Pin` y emisión de solicitudes de compra.
* **Premisas de Estado:** Registros en `config_id_producto_capex` con bandera de estado (`1: ACTIVO`, `0: INACTIVO`).
* 🚫 **Fuera de Alcance:**
  * Cuentas contables operativas OPEX (gobernadas en `HU-MAS-072`).
  * Creación y asignación de elementos PEP o Bolsas PEP (atendido en `HU-MAS-049` a `HU-MAS-052`).
  * Edición del código físico del ID Producto una vez creado (solo se permite editar descripción y estado).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `tab`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `spn`, `tst`, `bdg`, `tgl`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `tabProductosCapex` | Pestaña de Navegación | **Sí** | Conmuta la consola bimodal a la gestión de IDs Producto CAPEX. Dispara `tabChange`. | Presenta grilla tabular y herramientas de acción de inversión. | ✅ Entregado |
| `pnlFiltrosProductoCapex` | Panel Contenedor | **Sí** | Agrupa los filtros de búsqueda superior y botón de alta. | Tarjeta superior con elevación y layout responsivo. | ✅ Entregado |
| `txtFiltroIdProductoCapex` | Cuadro de Texto Numérico | **No** | Filtra por código numérico de ID Producto. Dispara `input`, `blur`. | Máscara numérica estricta; ignora caracteres no numéricos. | ✅ Entregado |
| `cboFiltroEstadoCapex` | Selector Desplegable | **No** | Filtra por estado operativo (`Todos`, `Activo`, `Inactivo`). Dispara `selectionChange`. | Selección predeterminada en "Todos". | ✅ Entregado |
| `btnFiltrarProductoCapex` | Botón de Acción Principal | **Sí** | Ejecuta la consulta filtrada en la base de datos. Dispara `onClick`. | Activa spinner y refresca `tblProductosCapex`. | ✅ Entregado |
| `btnLimpiarFiltrosCapex` | Botón de Acción Secundaria | **No** | Restablece los filtros a valores por defecto. Dispara `onClick`. | Limpia campos y recarga listado completo. | ✅ Entregado |
| `btnAbrirModalRegCapex` | Botón de Acción Modal | **No** | Abre el diálogo modal `#modalProductoCapex` en modo creación. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `tblProductosCapex` | Grilla de Datos (MatTable) | **Sí** | Despliega los IDs de Producto de inversión registrados. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50 registros) con ordenamiento y badges de estado. | ✅ Entregado |
| `lblItemNumeroCapex` | Etiqueta en Fila | **Sí** | Número ordinal secuencial de fila. | Conteo correlativo ascendente. | ✅ Entregado |
| `lblIdProductoCapex` | Etiqueta Numérica en Fila | **Sí** | Código numérico del ID Producto de inversión. | Formato destacado monospace. | ✅ Entregado |
| `lblDescProductoCapex` | Etiqueta en Fila | **Sí** | Denominación funcional o técnica del producto. | Texto descriptivo con tooltip informativo. | ✅ Entregado |
| `bdgEstadoProductoCapex` | Badge Semántico en Fila | **Sí** | Indicador de estado del producto. | Verde (`ACTIVO`) o gris (`INACTIVO`). | ✅ Entregado |
| `icnEditarProductoCapex` | Icono Interactivo en Fila | **No** | Abre el modal en modo edición (`flgAction = 2`). Dispara `onClick`. | Carga datos de la fila en `frmProductoCapex`. | ✅ Entregado |
| `tglConmutarEstadoCapex` | Interruptor (Slide Toggle) | **No** | Conmuta directamente el estado Activo/Inactivo. Dispara `change`. | Diálogo de confirmación previo a la persistencia. | ✅ Entregado |
| `mdlProductoCapex` | Diálogo Modal (MatDialog) | **Sí** | Ventana modal emergente para registrar o editar un ID Producto CAPEX. | Bloquea backdrop; cierre mediante Cancelar o Escape. | ✅ Entregado |
| `frmProductoCapex` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de los campos de entrada. | Inválido hasta completar ID Producto numérico y descripción. | ✅ Entregado |
| `txtModalIdProductoCapex` | Entrada Numérica en Modal | **Sí** | Captura el código numérico del ID Producto. Dispara `input`, `blur`. | Solo números, obligatorio; en modo edición se presenta de solo lectura (`readonly`). | ✅ Entregado |
| `txtModalDescProductoCapex`| Entrada de Texto en Modal | **Sí** | Captura la descripción de producto. Dispara `input`, `blur`. | Longitud de 3 a 150 caracteres, obligatorio. | ✅ Entregado |
| `cboModalEstadoCapex` | Selector Desplegable en Modal | **Sí** | Define el estado operativo inicial o actualizado. Dispara `selectionChange`. | Opciones: `1: ACTIVO`, `0: INACTIVO`. | ✅ Entregado |
| `btnGuardarProductoCapex` | Botón de Acción en Modal | **Sí** | Transmite la petición de alta o edición hacia Genesis. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado. | ✅ Entregado |
| `btnCancelarProductoCapex` | Botón de Descarte en Modal | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta cambios y restaura vista previa. | ✅ Entregado |
| `spnCargandoProductoCapex` | Indicador de Progreso | **No** | Informa el estado de carga o persistencia asíncrona. | Spinner integrado sobre la grilla o botón modal. | ✅ Entregado |
| `tstNotificacionProductoCapex`| Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Los IDs de Producto administrados en esta entidad aplican con exclusividad a obras de capitalización CAPEX (`config_id_producto_capex`). Quedan inhibidos de vinculación con cuentas contables de gasto corriente. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Unicidad y Existencia de ID Producto CAPEX | No se permite registrar dos productos con el mismo código numérico `id_producto`. Si el código ya existe en base de datos, se rechaza la transacción con código HTTP 409 Conflict y mensaje `MSG-MAS-PRD-004`. | Integridad de Datos Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo alta o modificación de producto persiste `id_usuario_registro` y `fecha_registro = CURRENT_TIMESTAMP`, garantizando trazabilidad completa. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión de los scopes `mas_despliegue:presupuesto:id_producto_capex:read` o `:write` según la operación. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-071`  
  *Texto oficial:* `"Identificador de Producto CAPEX registrado/actualizado exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-071`  
  *Texto oficial:* `"¿Está seguro de registrar/actualizar el ID Producto CAPEX {id_producto}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRD-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRD-002`: `"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."`
  * `MSG-MAS-PRD-003`: `"Tipo de transacción no válida."`
  * `MSG-MAS-PRD-004`: `"El Id Producto ingresado ya se encuentra registrado."`
  * `MSG-MAS-ERR-071`: `"El ID de Producto debe ser un número entero positivo y la descripción debe contener entre 3 y 150 caracteres."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tabProductosCapex` (Pestaña de Navegación):**
  * *Función Operativa:* Permite alternar la vista hacia la grilla de productos de inversión CAPEX.
  * *Feedback Visual:* Subrayado activo en color corporativo y actualización reactiva de datos.
* **`txtFiltroIdProductoCapex` (Input Numérico):**
  * *Función Operativa:* Búsqueda exacta o prefija de códigos de producto.
  * *Validación:* Restricción de entrada solo a dígitos (`[0-9]`).
* **`btnAbrirModalRegCapex` (Botón de Acción Modal):**
  * *Función Operativa:* Despliega `mdlProductoCapex` con formulario limpio y modo creación (`flgAction = 1`).
  * *Feedback Visual:* Abre modal centrado con foco en `txtModalIdProductoCapex`.
* **`tblProductosCapex` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 5 columnas el maestro de productos CAPEX:
    1. *NRO:* Contador secuencial.
    2. *ID PRODUCTO:* Código numérico.
    3. *DESCRIPCIÓN:* Detalle funcional del producto.
    4. *ESTADO:* Badge verde `ACTIVO` o gris `INACTIVO`.
    5. *ACCIÓN:* Icono interactivo `icnEditarProductoCapex` y conmutador `tglConmutarEstadoCapex`.
* **`mdlProductoCapex` (Diálogo Modal):**
  * *Función Operativa:* Aloja el formulario reactivo de creación o actualización de producto.
  * *Comportamiento:* Si es creación, `txtModalIdProductoCapex` está editable; si es edición, se bloquea (`readonly`) para preservar la clave primaria natural.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Barra superior con pestañas ("Productos CAPEX" y "Cuentas OPEX"), panel de filtros horizontal, botón de alta destacado a la derecha y grilla de datos con paginación inferior.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`productosCapex = signal<ProductoCapex[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/mantenimiento-productos` y selecciona la pestaña CAPEX.
  2. El sistema valida el token JWT y scope RBAC. Carga automáticamente la grilla `tblProductosCapex`.
  3. Para buscar, ingresa un código en `txtFiltroIdProductoCapex` o selecciona un estado y presiona "Filtrar".
  4. Para dar de alta un producto, pulsa "Registrar Id Producto". Se abre el modal `mdlProductoCapex`.
  5. Ingresa el código numérico, la descripción y confirma con "Guardar".
  6. El sistema envía la petición POST a `/api/v1/mas-despliegue/presupuesto/productos-capex`.
  7. Si no existe duplicidad, inserta en `config_id_producto_capex`, cierra el modal, muestra el toast `MSG-MAS-SUC-071` y actualiza la grilla.
  8. Para editar un producto existente, pulsa el icono de edición en la fila, modifica la descripción o el estado y pulsa "Guardar". El backend actualiza vía PUT.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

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
