---
id: "HU-MAS-081"
title: "Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor"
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
  endpoint: "/saveLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Reactive Form / Cascading Selectors)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-081`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PROV`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-081` (✅ Entregado)
* **Título de la Historia:** Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Supervisor de Finanzas (✅ Entregado)
* **Acción / Necesidad (Quiero):** Vincular de manera unitaria y guiada una Empresa Colaboradora homologada a una Línea OPEX específica, seleccionando interactivamente el Promotor, la Línea OPEX de origen y la sub-línea autorizada a la contrata con validación en cascada y confirmación transaccional (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la estricta concordancia contractual y presupuestaria en el gasto operativo, habilitando a la contrata para recibir órdenes de compra bajo un techo presupuestal formalmente autorizado (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Creación y Escritura:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:create`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Diálogo modal reactivo (`mdlAddLineaOpexProv`) con selectores dinámicos en cascada. Al seleccionar la contrata, el selector de sub-línea OPEX consulta asíncronamente las opciones autorizadas. Botón de guardado deshabilitado hasta que los 4 selectores posean selección válida.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:create')")`. Valida la no existencia previa de la tupla (`idPromotor`, `idLineaOpexFase`, `idEmpresaColab`, `idLineaOpexProv`) en `lineaopex_proveedor`. Si ya existe, responde HTTP 409 Conflict con `MSG-MAS-PRV-009`. Persiste bajo `@Transactional` con estado inicial 1 (`ACTIVO`) y traza de auditoría inmutable.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La contratación de servicios en Más Despliegue bajo modalidad OPEX no puede operar sin una asignación presupuestal activa en `lineaopex_proveedor`. Esta interfaz permite parametrizar de manera unitaria cada nueva relación contractual.
* **Paso previo en la operación:** Homologación de la Empresa Colaboradora y habilitación de la partida presupuestal matriz en la consola de Líneas OPEX Fase.
* **Paso posterior en la operación:** Visualización en la consola principal (`HU-MAS-080`), gestión de vigencia (`HU-MAS-082`) o consumo de fondos al emitir órdenes de compra en bandejas OPEX (`RN-MAS-022`).
* **Premisas de Estado:** La Empresa Colaboradora debe encontrarse en estado activo (`estado = 1`) en `empresacolab`.
* 🚫 **Fuera de Alcance:**
  * Carga masiva de asignaciones por lote Excel (atendido en `HU-MAS-083`).
  * Modificación o inactivación de asignaciones existentes (atendido en `HU-MAS-082`).
  * Creación de nuevas contratas o promotores en base de datos.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlAddLineaOpexProv` | Diálogo Modal (MatDialog) | **Sí** | Contenedor modal para el alta de nueva asignación. | Bloquea fondo (backdrop estático); cierre mediante Cancelar o Escape. | ✅ Entregado |
| `frmAddLineaOpexProv` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de los selectores. | Formulario inválido hasta seleccionar los 4 campos obligatorios. | ✅ Entregado |
| `cboModalPromotor` | Selector Dropdown (Select2) | **Sí** | Selecciona el Promotor de inversión. Dispara `selectionChange`. | Carga catálogo de promotores activos (`promotor`). Obligatorio (`MSG-MAS-PRV-010`). | ✅ Entregado |
| `cboModalLineaOrigen` | Selector Dropdown (Select2) | **Sí** | Selecciona la Línea OPEX Origen. Dispara `selectionChange`. | Carga catálogo maestro de `lineaopex_fase`. Obligatorio (`MSG-MAS-PRV-011`). | ✅ Entregado |
| `cboModalProveedor` | Selector Dropdown (Select2) | **Sí** | Selecciona la Empresa Colaboradora (EECC). Dispara `selectionChange`. | Filtro incremental de contratas activas (`empresacolab`). Dispara recarga en cascada de `cboModalLineaProv`. Obligatorio (`MSG-MAS-PRV-012`). | ✅ Entregado |
| `cboModalLineaProv` | Selector Dropdown (Select2) | **Sí** | Selecciona la sub-línea OPEX autorizada a la contrata. Dispara `selectionChange`. | Inicialmente deshabilitado. Se puebla dinámicamente tras seleccionar proveedor (`MSG-MAS-PRV-013`). | ✅ Entregado |
| `spnCargandoSublineas` | Indicador de Progreso | **No** | Informa la carga asíncrona de sub-líneas del proveedor. | Micro-spinner visual dentro del dropdown `cboModalLineaProv`. | ✅ Entregado |
| `dlgConfirmarAltaAsignacion`| Diálogo de Confirmación | **Sí** | Solicita confirmación explícita antes de enviar la petición. | Mensaje `MSG-MAS-CNF-081` con botones "Confirmar" y "Cancelar". | ✅ Entregado |
| `btnGuardarAsignacion` | Botón de Acción Principal | **Sí** | Abre confirmación y transmite la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante la persistencia. | ✅ Entregado |
| `btnCancelarModalAlta` | Botón de Descarte | **No** | Cierra el diálogo modal sin guardar cambios. Dispara `onClick`. | Restablece los selectores y cierra la ventana emergente. | ✅ Entregado |
| `spnGuardandoAlta` | Indicador de Progreso | **No** | Feedback visual mientras se ejecuta la persistencia. | Spinner sobre el botón "Guardar" para evitar doble clic. | ✅ Entregado |
| `tstNotificacionAlta` | Notificación Toast | **No** | Alerta visual tras persistencia exitosa o fallo de negocio. | Toast verde de éxito o rojo de error en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La asignación unitaria aplica exclusivamente a presupuestos operativos (**OPEX**) sin admitir estructuras de inversión de capital. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | La Empresa Colaboradora debe poseer contrato marco vigente y estado activo en el maestro de contratistas. | Gobernanza Contractual Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | El registro en `lineaopex_proveedor` almacena automáticamente `id_usuario_registro` y `fecha_registro` del servidor. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:create` (equivalente a permiso DB 344 en modo inserción). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-081`  
  *Texto oficial:* `"Asignación de Línea OPEX Proveedor registrada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-081`  
  *Texto oficial:* `"¿Está seguro de registrar la asignación de Línea OPEX para el Proveedor seleccionado?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRV-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRV-007`: `"Hubo un error al registrar la linea opex proveedor."`
  * `MSG-MAS-PRV-009`: `"La asignación ingresada ya existe para este proveedor y línea."`
  * `MSG-MAS-PRV-010`: `"Debe seleccionar un Promotor."`
  * `MSG-MAS-PRV-011`: `"Debe seleccionar una Línea OPEX de Origen."`
  * `MSG-MAS-PRV-012`: `"Debe seleccionar un Proveedor (Empresa Colaboradora)."`
  * `MSG-MAS-PRV-013`: `"Debe seleccionar una Línea OPEX de Proveedor."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlAddLineaOpexProv` (Ventana Modal de Alta):**
  * *Función Operativa:* Despliega un formulario interactivo con 4 selectores estructurados verticalmente.
  * *Comportamiento:* Al abrirse, inicializa los campos en blanco y realiza la consulta de catálogos maestros (`promotor`, `lineaopex_fase`, `empresacolab`).
* **Selector en Cascada `cboModalProveedor` y `cboModalLineaProv`:**
  * *Función Operativa:* Garantizar que las sub-líneas disponibles correspondan estrictamente a los convenios u homologaciones de la contrata seleccionada.
  * *Comportamiento:* Al disparar `selectionChange` en `cboModalProveedor`, se activa `spnCargandoSublineas`, se limpia cualquier selección previa en `cboModalLineaProv` y se invoca `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/combo-sublineas?idEmpresaColab={id}`. Una vez cargadas las opciones, el control se habilita.
* **`btnGuardarAsignacion` (Confirmación y Transmisión):**
  * *Función Operativa:* Presenta el diálogo confirmatorio `dlgConfirmarAltaAsignacion` con el resumen de la cuádrupla a asociar.
  * *Efecto:* Tras confirmación, transmite el payload al backend, cierra el modal, despliega el toast `MSG-MAS-SUC-081` y notifica a la grilla principal para actualizarse.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal centrado con cabecera ("Registrar Asignación Línea OPEX Proveedor"), cuerpo de formulario en rejilla de una o dos columnas con labels flotantes (Material Floating Labels), y barra inferior de acciones ("Cancelar" y "Guardar").
* **Manejo de Estado Reactivo:** Formulario reactivo (`FormGroup`) con validadores sincrónicos (`Validators.required`) y suscripción reactiva (`valueChanges`) sobre el selector de proveedor para orquestar la llamada en cascada.
* **Flujo de Interacción:**
  1. El usuario pulsa el botón "Registrar Asignación" en la consola principal (`HU-MAS-080`).
  2. Se abre `mdlAddLineaOpexProv` y se cargan los catálogos en paralelo.
  3. El usuario selecciona Promotor y Línea OPEX Origen.
  4. Selecciona la Empresa Colaboradora; reactivamente se pueblan las sub-líneas autorizadas.
  5. Selecciona la Línea OPEX Proveedor; el botón "Guardar" se activa.
  6. Al presionar "Guardar", se valida la ausencia de omisiones y se despliega `dlgConfirmarAltaAsignacion`.
  7. Al confirmar, el backend persiste el registro en `lineaopex_proveedor` con estado ACTIVO.
  8. El modal se cierra automáticamente, se muestra el toast de éxito y la grilla se actualiza.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-081 @smoke @happy_path @create
Escenario: Registro unitario exitoso de asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" abrió el modal "mdlAddLineaOpexProv"
  Cuando selecciona el promotor "TELEFÓNICA DEL PERÚ" en "cboModalPromotor"
  Y selecciona la línea origen "LINEA OPEX MÓVIL 2026" en "cboModalLineaOrigen"
  Y selecciona la contrata "COBRA PERÚ S.A." en "cboModalProveedor"
  Y reactivamente se cargan y selecciona la sub-línea "INSTALACIONES PLANTA INTERNA" en "cboModalLineaProv"
  Y presiona el botón "btnGuardarAsignacion"
  Y confirma la acción en el diálogo "dlgConfirmarAltaAsignacion"
  Entonces el sistema valida la no existencia previa de la tupla
  Y persiste el nuevo registro en la entidad "lineaopex_proveedor" con estado "ACTIVO"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-081"
  Y la consola principal refresca la grilla mostrando la nueva asignación registrada

@HU-MAS-081 @happy_path @cascade
Escenario: Carga reactiva en cascada de sub-líneas autorizadas por proveedor
  Dado que el operador tiene abierto el formulario en "mdlAddLineaOpexProv"
  Y el selector "cboModalLineaProv" se encuentra inicialmente deshabilitado
  Cuando el operador selecciona una Empresa Colaboradora en "cboModalProveedor"
  Entonces el sistema despliega el indicador "spnCargandoSublineas"
  Y realiza la petición al catálogo de sub-líneas de dicha contrata
  Y habilita el control "cboModalLineaProv" poblando las opciones disponibles asociadas

@HU-MAS-081 @negative @validation
Escenario: Bloqueo de guardado ante omisión de campos requeridos
  Dado que el operador abrió el modal de alta
  Cuando intenta pulsar "btnGuardarAsignacion" sin haber completado los 4 selectores obligatorios
  Entonces el botón de guardado permanece deshabilitado
  Y los selectores vacíos se resaltan con borde de error y mensaje de campo obligatorio

@HU-MAS-081 @negative @duplicate
Escenario: Detección y rechazo de asignación cuádrupla duplicada
  Dado que ya existe en el sistema una asignación activa para el Promotor "1", Línea Origen "10", Contrata "5" y Línea Prov "20"
  Cuando el analista intenta registrar nuevamente exactamente la misma cuádrupla y confirma el guardado
  Entonces el backend detecta el conflicto de unicidad
  Y responde con código HTTP 409 Conflict y el mensaje "MSG-MAS-PRV-009"
  Y el modal permanece abierto permitiendo al usuario corregir los valores sin perder los datos ingresados

@HU-MAS-081 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin persistencia
  Dado que el operador completó parcialmente o en su totalidad los selectores en el modal
  Cuando pulsa el botón "btnCancelarModalAlta" o presiona la tecla Escape
  Entonces el diálogo modal se cierra de forma inmediata
  Y no se realiza ninguna modificación en la base de datos
```
