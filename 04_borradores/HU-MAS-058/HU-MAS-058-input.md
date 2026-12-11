---
id: "HU-MAS-058"
title: "Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/getLineaOpexCombinatoria"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-058`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-COMBINATORIA`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-058` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, buscar y visualizar en una grilla interactiva paginada la totalidad de combinatorias contables activas (`CECO`, `Cuenta Contable` y `Área Funcional`) parametrizadas en el sistema para la imputación de gasto operativo en Más Despliegue (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar que los subproyectos y contratos marco de gasto corriente (como SBE) dispongan de ternas contables homologadas ante SAP FI/CO, evitando rechazos en la emisión de órdenes de compra y garantizando la consistencia presupuestal (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:combinatoria_opex:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/linea-opex/combinatorias` protegida mediante `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:combinatoria_opex:read`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/combinatorias-opex` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:combinatoria_opex:read')")`. Retorna listado paginado de la entidad `combinatoria_opex` ordenado por fecha de registro descendente. Retorna HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda obra ejecutada bajo la modalidad de gasto operativo (**OPEX**) en Más Despliegue requiere imputarse de manera mandatoria a una terna contable estructurada compuesta por Centro de Costos (**CECO**), Cuenta Contable y Área Funcional. Esta consola constituye la fuente de verdad contable para la parametrización de líneas presupuestarias OPEX.
* **Paso previo en la operación:** Acceso autenticado al módulo de Presupuesto + Despliegues en HubLean.
* **Paso posterior en la operación:** Disparo del alta unitaria interactiva (`HU-MAS-059`) o importación masiva vía Excel (`HU-MAS-060`), o asignación de combinatorias a subproyectos en la bandeja de líneas OPEX.
* **Premisas de Estado:** Registros de combinatorias persistidos en `combinatoria_opex` con estado `1: ACTIVO`.
* 🚫 **Fuera de Alcance:**
  * Registro o inserción unitaria de nuevas combinatorias (atendido en `HU-MAS-059`).
  * Carga y parsing de plantillas masivas Excel (atendido en `HU-MAS-060`).
  * Estructuras presupuestales de proyectos de inversión CAPEX (gobernadas por Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `btn`, `tbl`, `bdg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosCombinatoriaOpex` | Panel Contenedor | **Sí** | Agrupa la barra de herramientas y filtros de búsqueda rápida. | Layout tipo tarjeta superior con diseño responsivo. | ✅ Entregado |
| `txtFiltroCeco` | Cuadro de Texto / Input | **No** | Filtra por código alfanumérico de Centro de Costos. Dispara `input`, `blur`. | Soporta búsqueda por coincidencia parcial (ej. `PEN...`). | ✅ Entregado |
| `txtFiltroCuenta` | Cuadro de Texto / Input | **No** | Filtra por código numérico de Cuenta Contable. Dispara `input`, `blur`. | Filtro alfanumérico con sanitización reactiva. | ✅ Entregado |
| `txtFiltroAreaFuncional` | Cuadro de Texto / Input | **No** | Filtra por código de Área Funcional. Dispara `input`, `blur`. | Coincidencia parcial sin distinción de mayúsculas/minúsculas. | ✅ Entregado |
| `btnFiltrarCombinatorias` | Botón de Acción Principal | **Sí** | Ejecuta la consulta con los criterios ingresados. Dispara `onClick`. | Activa spinner y recarga la grilla de datos. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | **No** | Restablece los campos de filtro a su valor inicial. Dispara `onClick`. | Limpia los inputs y recupera la lista completa sin filtros. | ✅ Entregado |
| `btnAbrirModalRegistro` | Botón de Acción Modal | **No** | Abre el modal de registro unitario `#modalAddCombinatoria`. Dispara `onClick`. | Visible para usuarios con privilegios de escritura (`*hasPermission`). | ✅ Entregado |
| `btnAbrirModalImportacion` | Botón de Acción Modal | **No** | Abre el modal de carga masiva `#modalImportComb`. Dispara `onClick`. | Visible para usuarios autorizados a procesar lotes Excel. | ✅ Entregado |
| `tblCombinatoriasOpex` | Grilla de Datos (MatTable) | **Sí** | Despliega las combinatorias registradas en el catálogo. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100 registros), con ordenamiento reactivo por columnas. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número correlativo ordinal de la fila en la grilla (`NRO`). | Secuencia numérica incremental calculada por paginación. | ✅ Entregado |
| `lblCeco` | Etiqueta Resaltada en Fila | **Sí** | Código formal de Centro de Costos (`CECO`). | Tipografía monospace resaltada para evitar ambigüedades. | ✅ Entregado |
| `lblCuentaContable` | Etiqueta Resaltada en Fila | **Sí** | Código de la Cuenta Contable de imputación. | Formato contable estándar (6 u 8 dígitos). | ✅ Entregado |
| `lblAreaFuncional` | Etiqueta Resaltada en Fila | **Sí** | Código de Área Funcional asignada. | Texto alfanumérico corporativo. | ✅ Entregado |
| `bdgEstadoCombinatoria` | Badge de Estado en Fila | **Sí** | Indica el estado de vigencia de la combinatoria. | Verde para `ACTIVO` (`estado = 1`), gris para `INACTIVO` (`estado = 0`). | ✅ Entregado |
| `lblFechaRegistro` | Etiqueta Informativa en Fila | **Sí** | Timestamp exacto de registro en base de datos. | Formato `YYYY-MM-DD HH:mm:ss`. | ✅ Entregado |
| `lblUsuarioRegistro` | Etiqueta Informativa en Fila | **Sí** | Nombre de usuario o identificador del operador creador. | Trazabilidad inmutable de autoría. | ✅ Entregado |
| `spnCargandoCombinatorias` | Indicador de Progreso | **No** | Visualiza el estado de consulta asíncrona hacia el backend. | Spinner integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionCombinatoria` | Notificación Toast | **No** | Emite notificaciones informativas o alertas en pantalla. | Despliegue temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable aplica exclusivamente para la modalidad de gasto operativo (**OPEX**). Cada registro representa una terna contable estructurada (`CECO`, `Cuenta`, `Área Funcional`) requerida para contratos como SBE. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Asignación de Línea | Ninguna obra de gasto operativo puede emitir solicitudes de compra si su línea contable y subproyecto carecen de una combinatoria formalmente activa y registrada. | Control Presupuestal Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro de combinatoria visualiza de forma transparente e inalterable el usuario creador (`id_usuario_registro`) y la marca de tiempo original (`fecha_registro`). | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:combinatoria_opex:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-058`  
  *Texto oficial:* `"Catálogo de combinatorias OPEX consultado exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CMB-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-058`: `"No se encontraron combinatorias contables para los criterios de búsqueda especificados."`
  * `MSG-MAS-SEC-002`: `"Acceso denegado: no cuenta con privilegios para consultar combinatorias contables OPEX."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosCombinatoriaOpex` (Panel Contenedor):**
  * *Función Operativa:* Aloja la barra superior con los campos de búsqueda por CECO, Cuenta y Área Funcional, y botones de acción.
  * *Evento / Acción Disparadora:* Carga de vista y acciones de filtrado.
  * *Feedback Visual:* Tarjeta elevada con cabecera corporativa y botones claramente diferenciados.
* **`txtFiltroCeco`, `txtFiltroCuenta`, `txtFiltroAreaFuncional` (Inputs de Búsqueda):**
  * *Función Operativa:* Delimitan el conjunto de registros a visualizar en la grilla.
  * *Evento / Acción Disparadora:* `input`, `blur`, tecla `Enter`.
  * *Feedback Visual:* Campos reactivos con limpieza rápida mediante icono de cruz (`matSuffix`).
* **`btnFiltrarCombinatorias` (Botón de Acción):**
  * *Función Operativa:* Transmite los parámetros de búsqueda hacia el backend Genesis.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Deshabilita temporalmente el botón e invoca `spnCargandoCombinatorias`.
* **`tblCombinatoriasOpex` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 7 columnas el inventario de combinatorias contables autorizadas:
    1. *NRO:* Índice ordinal.
    2. *CECO:* Centro de Costos.
    3. *CUENTA:* Cuenta contable.
    4. *ÁREA FUNCIONAL:* Área funcional de imputación.
    5. *ESTADO:* Badge verde `ACTIVO` o gris `INACTIVO`.
    6. *USUARIO REG.:* Usuario responsable del alta.
    7. *FECHA REG.:* Timestamp de creación.
  * *Feedback Visual:* Efecto de resaltado al pasar el cursor sobre la fila (`hover`) y paginador estándar de Angular Material.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb institucional (`Inicio > Presupuesto > Combinatorias OPEX`), panel superior con botones para alta unitaria e importación por lote, barra de filtros y grilla de datos de alta densidad.
* **Manejo de Estado Reactivo:** Store reactivo con Signals para almacenar la lista de combinatorias (`combinatorias = signal<CombinatoriaOpex[]>([])`), el total de registros (`totalCount = signal(0)`) y el estado de carga (`isLoading = signal(false)`).
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/linea-opex/combinatorias`.
  2. El sistema valida el token JWT y scope RBAC. Si es válido, carga automáticamente la primera página de combinatorias activas.
  3. El operador puede filtrar por CECO o Cuenta Contable y pulsar `btnFiltrarCombinatorias`.
  4. La grilla actualiza los datos y despliega el contador de registros encontrados (`MSG-MAS-SUC-058`).
  5. Desde la barra de herramientas, el usuario puede invocar el modal de alta unitaria (`HU-MAS-059`) o el modal de importación masiva (`HU-MAS-060`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-058 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo de combinatorias contables OPEX
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex/combinatorias"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblCombinatoriasOpex" con las combinatorias contables registradas
  Y muestra las columnas NRO, CECO, CUENTA, ÁREA FUNCIONAL, ESTADO, USUARIO REG. y FECHA REG.
  Y emite la notificación oficial "MSG-MAS-SUC-058" con el recuento total de registros

@HU-MAS-058 @happy_path @filtering
Escenario: Filtrado específico de combinatorias por Centro de Costos
  Dado que el usuario se encuentra en la consola de combinatorias contables
  Cuando ingresa "PEN100200" en el campo "txtFiltroCeco" y hace clic en "btnFiltrarCombinatorias"
  Entonces el sistema envía la solicitud con el parámetro de búsqueda
  Y actualiza la grilla mostrando exclusivamente las combinatorias cuyo CECO coincide con el criterio ingresado

@HU-MAS-058 @negative @security
Escenario: Bloqueo de acceso por sesión expirada o credenciales inválidas
  Dado que la sesión del usuario ha expirado
  Cuando intenta interactuar con la consola de combinatorias OPEX
  Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CMB-001"

@HU-MAS-058 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de combinatorias
  Dado que el usuario ingresa un criterio de búsqueda inexistente en "txtFiltroCuenta"
  Cuando hace clic en "btnFiltrarCombinatorias"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-058"
```
