---
id: "HU-MAS-072"
title: "Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente)"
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

> **Identificador:** `HU-MAS-072`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-072` (✅ Entregado)
* **Título de la Historia:** Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla interactiva el catálogo de Cuentas Contables asociadas a IDs de Producto OPEX, registrar nuevas vinculaciones mediante diálogo modal, y editar la descripción operativa o cuenta asignada a productos existentes (✅ Entregado)
* **Valor / Beneficio (Para):** Mantener alineada la relación entre las Cuentas Contables de gasto operativo y los Identificadores de Producto requeridos para contratos marco (como SBE), asegurando la derivación automática de imputaciones contables al liquidar obras y emitir compras operativas (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Consulta:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
  * **Escritura y Mantenimiento:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:cuenta_producto_opex:read` (para consulta) y `mas_despliegue:presupuesto:cuenta_producto_opex:write` (para alta y edición).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pestaña `tabProductosOpex` en la consola bimodal. Modal reactivo `mdlProductoOpex` con validaciones de cuentas contables numéricas y selección de ID Producto.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `/api/v1/mas-despliegue/presupuesto/cuentas-productos-opex` (GET, POST, PUT) protegidos con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:cuenta_producto_opex:read')")` y `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:cuenta_producto_opex:write')")`. Valida unicidad de la cuenta contable en `cuenta_x_producto`. Responde HTTP 409 Conflict si la cuenta ya se encuentra registrada (`MSG-MAS-PRD-005`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En obras financiadas con gasto operativo (**OPEX**), la normativa contable corporativa estipula que a partir de la Cuenta Contable asignada a la partida (por ejemplo para el contrato marco SBE, `id_contrato_padre = 1`), el sistema debe derivar automáticamente el ID de Producto homólogo (`id_producto`) consultando la tabla maestra `cuenta_x_producto` (`RN-MAS-010`). Esta consola permite parametrizar dicha correspondencia.
* **Paso previo en la operación:** Definición en el plan de cuentas corporativo de nuevas cuentas de gasto operativo y su vinculación con familias de producto.
* **Paso posterior en la operación:** Uso automático de la tabla `cuenta_x_producto` durante la creación y cotización de obras OPEX en `Registro Obra Pin` y `Consulta +Despliegue`.
* **Premisas de Estado:** Registros activos en `cuenta_x_producto` vinculados a contratos operativos vigentes.
* 🚫 **Fuera de Alcance:**
  * Identificadores de Producto de capitalización CAPEX (atendido en `HU-MAS-071`).
  * Asignación de techos presupuestales y saldos por fase (atendido en `HU-MAS-065` a `HU-MAS-068`).
  * Configuración de combinatorias contables CECO/PEP/Área Funcional (atendido en `HU-MAS-058` a `HU-MAS-060`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `tab`, `lbl`, `txt`, `btn`, `tbl`, `mdl`, `frm`, `spn`, `tst`, `bdg`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `tabProductosOpex` | Pestaña de Navegación | **Sí** | Conmuta la vista hacia la grilla de Cuentas por Producto OPEX. Dispara `tabChange`. | Despliega grilla `tblCuentasProductoOpex` y herramientas de acción operativa. | ✅ Entregado |
| `pnlFiltrosProductoOpex` | Panel Contenedor | **Sí** | Agrupa los filtros de búsqueda superior y botón de alta. | Tarjeta superior estilizada con layout responsivo. | ✅ Entregado |
| `txtFiltroCuentaContable` | Cuadro de Texto Numérico | **No** | Filtra por código numérico de Cuenta Contable. Dispara `input`, `blur`. | Máscara numérica; busca coincidencias exactas o prefijas. | ✅ Entregado |
| `txtFiltroIdProductoOpex` | Cuadro de Texto | **No** | Filtra por código o texto de ID Producto. Dispara `input`, `blur`. | Filtro alfanumérico reactivo. | ✅ Entregado |
| `btnFiltrarProductoOpex` | Botón de Acción Principal | **Sí** | Dispara la búsqueda filtrada en la base de datos. Dispara `onClick`. | Activa spinner de carga y refresca los datos de `tblCuentasProductoOpex`. | ✅ Entregado |
| `btnLimpiarFiltrosOpex` | Botón de Acción Secundaria | **No** | Restaura los campos de filtrado a su estado inicial. Dispara `onClick`. | Limpia campos y recarga la totalidad de registros. | ✅ Entregado |
| `btnAbrirModalRegOpex` | Botón de Acción Modal | **No** | Abre el diálogo modal `#modalProductoOpex` en modo creación. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `tblCuentasProductoOpex` | Grilla de Datos (MatTable) | **Sí** | Despliega las relaciones Cuenta Contable - ID Producto OPEX. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50 registros) con ordenamiento y badges de estado. | ✅ Entregado |
| `lblItemNumeroOpex` | Etiqueta en Fila | **Sí** | Número ordinal secuencial de fila. | Conteo correlativo ascendente. | ✅ Entregado |
| `lblCuentaContableOpex` | Etiqueta Numérica en Fila | **Sí** | Código de la Cuenta Contable de gasto operativo. | Formato destacado monospace (ej. `63110101`). | ✅ Entregado |
| `lblIdProductoOpex` | Etiqueta en Fila | **Sí** | Código o identificador de producto asociado. | Identificador alfanumérico destacado. | ✅ Entregado |
| `lblDescProductoOpex` | Etiqueta en Fila | **Sí** | Descripción funcional del producto operativo. | Texto descriptivo con truncamiento y tooltip informativo. | ✅ Entregado |
| `bdgEstadoProductoOpex` | Badge Semántico en Fila | **Sí** | Indicador de estado del registro. | Verde (`ACTIVO`) o gris (`INACTIVO`). | ✅ Entregado |
| `icnEditarProductoOpex` | Icono Interactivo en Fila | **No** | Abre el modal en modo edición (`flgAction = 2`). Dispara `onClick`. | Carga datos de la fila en `frmProductoOpex`. | ✅ Entregado |
| `mdlProductoOpex` | Diálogo Modal (MatDialog) | **Sí** | Ventana modal emergente para registrar o editar una Cuenta por Producto. | Bloquea backdrop; cierre mediante Cancelar o Escape. | ✅ Entregado |
| `frmProductoOpex` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones en caliente de los campos. | Inválido hasta ingresar Cuenta Contable, ID Producto y Descripción válidos. | ✅ Entregado |
| `txtModalCuentaContable` | Entrada Numérica en Modal | **Sí** | Captura la Cuenta Contable OPEX. Dispara `input`, `blur`. | Solo números, longitud de 6 a 12 dígitos; en edición se presenta de solo lectura. | ✅ Entregado |
| `txtModalIdProductoOpex` | Entrada de Texto en Modal | **Sí** | Captura el ID Producto homólogo. Dispara `input`, `blur`. | Alfanumérico, obligatorio, 3 a 30 caracteres. | ✅ Entregado |
| `txtModalDescProductoOpex`| Entrada de Texto en Modal | **Sí** | Captura la descripción operativa del producto. Dispara `input`, `blur`. | Longitud de 3 a 150 caracteres, obligatorio. | ✅ Entregado |
| `btnGuardarProductoOpex` | Botón de Acción en Modal | **Sí** | Envía el formulario para persistir la asignación. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el guardado asíncrono. | ✅ Entregado |
| `btnCancelarProductoOpex` | Botón de Descarte en Modal | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Descarta cambios y restaura vista previa. | ✅ Entregado |
| `spnCargandoProductoOpex` | Indicador de Progreso | **No** | Informa el estado de carga o guardado en backend. | Spinner integrado sobre la grilla o botón modal. | ✅ Entregado |
| `tstNotificacionProductoOpex`| Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o de error. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | En obras OPEX, la tabla `cuenta_x_producto` es la fuente única de verdad para derivar el `id_producto` a partir de la Cuenta Contable asignada. Queda prohibido asociar cuentas corrientes a identificadores de capitalización CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Unicidad de Cuenta Contable por Producto OPEX | No se permite registrar una Cuenta Contable que ya se encuentre asignada en la tabla `cuenta_x_producto`. Si la cuenta ya existe, el sistema rechaza la transacción con código HTTP 409 Conflict y mensaje `MSG-MAS-PRD-005`. | Integridad de Datos Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro inserta automáticamente `fecha_registro = CURRENT_TIMESTAMP` y el usuario responsable `id_usuario_registro` obtenido del token JWT. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión de los scopes `mas_despliegue:presupuesto:cuenta_producto_opex:read` o `:write` según corresponda. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-072`  
  *Texto oficial:* `"Cuenta por Producto OPEX registrada/actualizada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-072`  
  *Texto oficial:* `"¿Está seguro de registrar/actualizar la cuenta contable {cuenta} para el ID Producto {id_producto}?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRD-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRD-002`: `"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."`
  * `MSG-MAS-PRD-003`: `"Tipo de transacción no válida."`
  * `MSG-MAS-PRD-005`: `"La Cuenta Contable ingresada ya se encuentra asociada a un ID de Producto."`
  * `MSG-MAS-ERR-072`: `"La Cuenta Contable debe contener entre 6 y 12 dígitos numéricos y la descripción entre 3 y 150 caracteres."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`tabProductosOpex` (Pestaña de Navegación):**
  * *Función Operativa:* Conmuta la vista bimodal hacia la grilla de productos y cuentas de gasto operativo.
  * *Feedback Visual:* Marcador activo resaltado y carga asíncrona de datos desde el backend.
* **`txtFiltroCuentaContable` (Input de Búsqueda):**
  * *Función Operativa:* Búsqueda por coincidencia numérica en la Cuenta Contable.
  * *Validación:* Acepta únicamente caracteres numéricos (`[0-9]`).
* **`btnAbrirModalRegOpex` (Botón de Acción Modal):**
  * *Función Operativa:* Abre `mdlProductoOpex` con formulario en blanco en modo creación (`flgAction = 1`).
  * *Feedback Visual:* Abre diálogo modal centrado con foco automático en `txtModalCuentaContable`.
* **`tblCuentasProductoOpex` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 5 columnas la terna contable OPEX:
    1. *NRO:* Contador secuencial.
    2. *CUENTA CONTABLE:* Código de cuenta operativo.
    3. *ID PRODUCTO:* Identificador de producto vinculado.
    4. *DESCRIPCIÓN:* Detalle funcional del producto.
    5. *ACCIÓN:* Icono interactivo `icnEditarProductoOpex`.
* **`mdlProductoOpex` (Diálogo Modal):**
  * *Función Operativa:* Formulario emergente para crear o editar la vinculación Cuenta Contable - ID Producto.
  * *Comportamiento:* Si es creación, `txtModalCuentaContable` es editable; si es edición, se presenta bloqueado (`readonly`) para preservar la consistencia de la clave contable.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Integrada en la consola bimodal (`/presupuesto/mantenimiento-productos`), bajo la pestaña "Cuentas OPEX". Panel de filtros superior, botón de alta a la derecha y tabla paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`cuentasOpex = signal<CuentaProductoOpex[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El analista accede a la consola y pulsa la pestaña "Cuentas OPEX".
  2. El sistema valida el token JWT y scope RBAC, consultando el endpoint GET correspondiente.
  3. Para filtrar, el usuario ingresa una cuenta contable o ID de producto y presiona "Filtrar".
  4. Para dar de alta una asignación, pulsa "Registrar Cuenta Producto". Se abre `mdlProductoOpex`.
  5. Completa la Cuenta Contable, el ID de Producto y la Descripción, y confirma con "Guardar".
  6. El sistema envía la petición POST a `/api/v1/mas-despliegue/presupuesto/cuentas-productos-opex`.
  7. El backend valida la no duplicidad de la cuenta contable (`RN-MAS-022`).
  8. Si es válido, persiste en `cuenta_x_producto`, cierra el modal, muestra el toast de éxito `MSG-MAS-SUC-072` y recarga la grilla.
  9. Para editar, pulsa el icono de edición en la fila, actualiza el ID Producto o descripción y confirma el guardado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-072 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de Cuentas Contables por Producto OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:cuenta_producto_opex:read" está autenticado
  Cuando accede a la pestaña OPEX en la consola de mantenimiento de productos
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblCuentasProductoOpex" con los registros de cuentas operativas
  Y muestra las columnas NRO, CUENTA CONTABLE, ID PRODUCTO, DESCRIPCIÓN y ACCIÓN

@HU-MAS-072 @happy_path @create
Escenario: Alta interactiva exitosa de nueva Cuenta Contable por Producto OPEX
  Dado que el analista abrió el modal "mdlProductoOpex" en modo creación
  Cuando ingresa la cuenta "63110199" en "txtModalCuentaContable"
  Y escribe "OPEX_BANDA_ANCHA_SBE" en "txtModalIdProductoOpex"
  Y escribe "SERVICIO DE ENLACES DEDICADOS OPEX" en "txtModalDescProductoOpex"
  Y presiona el botón "btnGuardarProductoOpex"
  Entonces el sistema valida que la cuenta contable no se encuentre previamente registrada
  Y persiste el registro en la entidad "cuenta_x_producto" con estado ACTIVO
  Y cierra el diálogo modal
  Y muestra la notificación de éxito "MSG-MAS-SUC-072"
  Y actualiza la grilla reflejando la nueva cuenta y producto registrado

@HU-MAS-072 @happy_path @update
Escenario: Edición de ID Producto y descripción operativa para cuenta existente
  Dado que existe una asignación con cuenta "63110101" en la grilla OPEX
  Cuando el analista pulsa el icono de edición en dicha fila
  Entonces se abre el modal "mdlProductoOpex" mostrando la cuenta "63110101" en modo solo lectura
  Cuando actualiza el ID Producto a "OPEX_SBE_CORPORATIVO_V2" y la descripción a "MANTENIMIENTO RED SBE V2"
  Y presiona "btnGuardarProductoOpex"
  Entonces el sistema actualiza la entidad "cuenta_x_producto"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-072"
  Y la grilla muestra los nuevos valores actualizados

@HU-MAS-072 @negative @business_rule
Escenario: Bloqueo de registro por Cuenta Contable OPEX duplicada
  Dado que ya existe una asignación para la cuenta contable "63110101"
  Cuando el usuario intenta registrar un nuevo producto con la misma cuenta "63110101"
  Y confirma el formulario en el modal
  Entonces el sistema detecta la duplicidad según la regla "RN-MAS-022"
  Y rechaza la transacción con código HTTP 409 Conflict
  Y muestra en pantalla la alerta oficial "MSG-MAS-PRD-005"
  Y mantiene el modal abierto con los datos ingresados para subsanación

@HU-MAS-072 @negative @validation
Escenario: Validación de formato numérico de Cuenta Contable
  Dado que el usuario tiene abierto el formulario en el modal "mdlProductoOpex"
  Cuando intenta ingresar caracteres alfabéticos en "txtModalCuentaContable" o ingresa menos de 6 dígitos
  Entonces el control restringe la entrada de texto no numérico y marca el campo como inválido
  Y muestra la alerta reactiva "MSG-MAS-ERR-072"
  Y el botón "btnGuardarProductoOpex" permanece deshabilitado

@HU-MAS-072 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin guardar cambios
  Dado que el usuario ingresó valores en el modal de alta OPEX
  Cuando hace clic en el botón "btnCancelarProductoOpex" o presiona la tecla Escape
  Entonces el diálogo modal se cierra inmediatamente
  Y la base de datos no sufre alteraciones
```
