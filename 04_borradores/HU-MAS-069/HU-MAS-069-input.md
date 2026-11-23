---
id: "HU-MAS-069"
title: "Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpex"
  permission_db_id: 324
  endpoint: "/getLineaOpex"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-069`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-069` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por descripción y fase anual, y visualizar en una grilla interactiva el catálogo maestro de Líneas OPEX base activas, disponiendo además de la descarga directa del catálogo completo en formato CSV (✅ Entregado)
* **Valor / Beneficio (Para):** Custodiar la parametrización base de líneas de gasto operativo corporativo que rigen la imputación presupuestaria en Más Despliegue, garantizando que contratas y gestores cuenten con la estructura homologada para cotizaciones y órdenes de trabajo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/linea-opex` protegida mediante `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:linea_opex:read`. Grilla reactiva con paginación, filtros dinámicos y botón de exportación CSV.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `/api/v1/mas-despliegue/presupuesto/lineas-opex` (GET) y `/api/v1/mas-despliegue/presupuesto/lineas-opex/export/csv` (GET) protegidos con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex:read')")`. Retorna la colección de registros de `lineaopex` con estado activo (`estado = 1`). Responde HTTP 403 Forbidden ante ausencia de permisos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La Línea OPEX constituye la raíz jerárquica de imputación de gasto operativo corriente en Más Despliegue. Define los conceptos marco (mantenimiento, mano de obra, adecuaciones) sobre los cuales se estructuran posteriormente los techos por fase (`linea_opex_fase`), las combinatorias contables (`linea_opex_combinatoria`) y la vinculación a subproyectos (`linea_opex_fase_subproyecto`).
* **Paso previo en la operación:** Definición anual del plan de operaciones y requerimiento de apertura de nuevas partidas operativas.
* **Paso posterior en la operación:** Registro unitario de nueva línea base (`HU-MAS-070`), asignación de presupuestos por fase anual (`HU-MAS-065`) o enlace a subproyectos móviles (`HU-MAS-061`).
* **Premisas de Estado:** Registros en tabla `lineaopex` activos (`estado = 1`).
* 🚫 **Fuera de Alcance:**
  * Registro unitario de nueva línea OPEX (atendido en `HU-MAS-070`).
  * Parametrización de presupuestos monetarios por fase (atendido en `HU-MAS-065` a `HU-MAS-068`).
  * Asignación de combinatorias contables CECO/Cuenta (atendido en `HU-MAS-058` a `HU-MAS-060`).
  * Obras de capitalización CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `spn`, `tst`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosLineaOpex` | Panel Contenedor | **Sí** | Agrupa los controles de filtrado superior y botones de acción. | Diseño tipo tarjeta elevada con layout responsivo. | ✅ Entregado |
| `txtFiltroDescripcion` | Cuadro de Texto (MatInput) | **No** | Filtra líneas por coincidencia en su descripción. Dispara `input`, `blur`. | Soporta búsqueda en caliente o al pulsar filtrar; insensible a mayúsculas/minúsculas. | ✅ Entregado |
| `cboFiltroFase` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por año operativo o fase anual asociada. Dispara `selectionChange`. | Catálogo de fases vigentes (`tabla fase`); incluye opción "Todas las Fases". | ✅ Entregado |
| `btnFiltrarLineaOpex` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada al backend Genesis. Dispara `onClick`. | Activa spinner de carga y refresca los datos de `tblLineasOpex`. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | **No** | Restaura los campos de filtrado a su estado inicial. Dispara `onClick`. | Limpia texto y selector, recargando el catálogo completo. | ✅ Entregado |
| `btnAbrirModalAddLineaOpex` | Botón de Acción Modal | **No** | Abre el diálogo modal de registro de nueva línea `#modalAddLineaOpex`. Dispara `onClick`. | Visible para usuarios con privilegios de escritura (`mas_despliegue:presupuesto:linea_opex:create`). | ✅ Entregado |
| `btnExportarCsvLineaOpex` | Botón de Exportación | **No** | Genera y descarga el archivo `LineaOpex.csv`. Dispara `onClick`. | Invoca el endpoint de streaming CSV y dispara la descarga en el navegador cliente. | ✅ Entregado |
| `tblLineasOpex` | Grilla de Datos (MatTable) | **Sí** | Despliega las líneas OPEX base registradas. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100 registros), con ordenamiento alfabético y por fase. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número correlativo ordinal en la grilla (`NRO`). | Secuencia numérica ascendente. | ✅ Entregado |
| `lblDescripcionLineaOpex` | Etiqueta en Fila | **Sí** | Denominación descriptiva de la Línea OPEX. | Texto en tipografía destacada con truncamiento elíptico si supera ancho de columna. | ✅ Entregado |
| `lblFaseLineaOpex` | Etiqueta en Fila | **Sí** | Año de la fase operativa vinculada a la línea. | Formato numérico de 4 dígitos (ej. `2026`). | ✅ Entregado |
| `bdgEstadoLineaOpex` | Badge Semántico en Fila | **Sí** | Indicador de estado operativo del registro. | Verde (`ACTIVO` / `1`) o gris (`INACTIVO` / `0`). | ✅ Entregado |
| `icnAccionVerDetalle` | Icono Interactivo en Fila | **No** | Permite visualizar metadatos de auditoría del registro. Dispara `onClick`. | Tooltip con usuario y fecha de registro. | ✅ Entregado |
| `spnCargandoLineasOpex` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona de datos. | Spinner circular integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionLineaOpex` | Notificación Toast | **No** | Muestra mensajes flotantes informativos o de alerta. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El catálogo de Líneas OPEX gobierna exclusivamente partidas de gasto operativo corriente. No se vincula a códigos PEP ni estructuras WBS de capitalización. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Raíz Jerárquica | Cada Línea OPEX base constituye la entidad padre requerida para la asignación de presupuestos anuales y habilitación de partidas a contratas en Más Despliegue. | Consistencia Estructural |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro visualiza la fecha de creación y el identificador del usuario responsable del alta (`id_usuario_registro`). | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex:read` respaldado en el rol asignado. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-069`  
  *Texto oficial:* `"Catálogo de Líneas OPEX consultado exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-LIN-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-LIN-002`: `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."`
  * `MSG-MAS-ERR-069`: `"No se encontraron Líneas OPEX para los criterios de búsqueda especificados."`
* **Mensaje de Exportación:**  
  * `MSG-MAS-EXP-069`: `"Archivo de catálogo de Líneas OPEX generado y descargado exitosamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosLineaOpex` (Panel Contenedor):**
  * *Función Operativa:* Centraliza los controles de búsqueda por texto y fase anual, junto a los botones de acción principal.
  * *Evento / Acción Disparadora:* Carga de vista y ejecución de búsqueda.
  * *Feedback Visual:* Tarjeta estilizada con sombra suave y separación clara de controles.
* **`txtFiltroDescripcion` (Input de Búsqueda):**
  * *Función Operativa:* Permite acotar el listado buscando coincidencias en el nombre de la línea.
  * *Evento / Acción Disparadora:* `input`, `blur`, tecla `Enter`.
  * *Feedback Visual:* Limpiador integrado (`clear button`) que aparece al ingresar texto.
* **`cboFiltroFase` (Selector Desplegable):**
  * *Función Operativa:* Delimita la consulta a una fase anual determinada.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Feedback Visual:* Muestra el año seleccionado con indicador de fase activa.
* **`btnExportarCsvLineaOpex` (Botón de Exportación):**
  * *Función Operativa:* Exporta en un archivo CSV plano la lista de líneas activas (`ID_LINEA_OPEX`, `DESCRIPCION`, `FASE`, `ESTADO`).
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Deshabilita temporalmente el botón mientras se genera el stream y notifica con `MSG-MAS-EXP-069`.
* **`tblLineasOpex` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 5 columnas la matriz maestro de líneas OPEX:
    1. *NRO:* Contador secuencial.
    2. *LÍNEA OPEX:* Nombre descriptivo de la línea.
    3. *FASE:* Año fiscal o fase operativa.
    4. *ESTADO:* Badge verde `ACTIVO` o gris `INACTIVO`.
    5. *ACCIÓN:* Icono interactivo de inspección de auditoría (`icnAccionVerDetalle`).
  * *Feedback Visual:* Resaltado de fila al pasar el cursor (`hover`) y paginador estándar Angular Material.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con breadcrumb (`Inicio > Presupuesto > Mantenimiento Línea OPEX`), barra superior con botones "Agregar Línea OPEX" y "Descargar CSV", panel de filtros y cuadrícula de datos paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`lineasOpex = signal<LineaOpex[]>([])`), estado de carga (`isLoading = signal<boolean>(false)`) y total de elementos.
* **Flujo de Interacción:**
  1. El analista accede a la ruta `/presupuesto/linea-opex`.
  2. El sistema valida el token JWT y el scope `mas_despliegue:presupuesto:linea_opex:read`.
  3. Se realiza la petición GET al backend Genesis, poblando la grilla con las líneas base activas.
  4. El usuario puede ingresar texto en `txtFiltroDescripcion` o cambiar la fase en `cboFiltroFase` y pulsar `btnFiltrarLineaOpex`.
  5. Para obtener la plantilla para contratas, el usuario hace clic en `btnExportarCsvLineaOpex` descargando `LineaOpex.csv`.
  6. Para registrar una nueva línea, hace clic en `btnAbrirModalAddLineaOpex` abriendo el modal de alta (`HU-MAS-070`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-069 @smoke @happy_path
Escenario: Consulta general exitosa del catálogo maestro de Líneas OPEX Base
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex"
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblLineasOpex" con el catálogo de líneas OPEX activas
  Y muestra las columnas NRO, LÍNEA OPEX, FASE, ESTADO y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-069" con el total de registros recuperados

@HU-MAS-069 @happy_path @filtering
Escenario: Filtrado de Líneas OPEX por descripción y fase anual
  Dado que el usuario se encuentra en la consola de Líneas OPEX
  Cuando ingresa "MANTENIMIENTO" en "txtFiltroDescripcion", selecciona "2026" en "cboFiltroFase" y presiona "btnFiltrarLineaOpex"
  Entonces el sistema transmite los criterios al backend Genesis
  Y actualiza la grilla mostrando únicamente los registros que contengan "MANTENIMIENTO" en su descripción correspondientes a la fase 2026

@HU-MAS-069 @happy_path @export
Escenario: Exportación exitosa del catálogo de Líneas OPEX en formato CSV
  Dado que el usuario visualiza el catálogo de Líneas OPEX en la grilla
  Cuando presiona el botón "btnExportarCsvLineaOpex"
  Entonces el sistema solicita la generación del archivo al endpoint correspondiente
  Y genera el archivo de descarga "LineaOpex.csv" con las columnas ID_LINEA_OPEX, DESCRIPCION, FASE y ESTADO
  Y despliega la notificación toast "MSG-MAS-EXP-069"

@HU-MAS-069 @negative @security
Escenario: Bloqueo de acceso a usuario no autenticado o con sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta acceder o interactuar con la consola de Líneas OPEX
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login mostrando el mensaje oficial "MSG-MAS-LIN-001"

@HU-MAS-069 @negative @authorization
Escenario: Bloqueo de acceso por falta de permisos requeridos
  Dado que un usuario autenticado no cuenta con el rol o scope para administrar Líneas OPEX
  Cuando intenta ingresar a la ruta "/presupuesto/linea-opex"
  Entonces el sistema intercepta la navegación con código HTTP 403 Forbidden
  Y bloquea el despliegue de la interfaz mostrando el mensaje oficial "MSG-MAS-LIN-002"

@HU-MAS-069 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de Líneas OPEX
  Dado que el usuario ingresa un término de búsqueda inexistente en el filtro
  Cuando presiona "btnFiltrarLineaOpex"
  Entonces la grilla se visualiza sin filas y despliega el mensaje informativo "MSG-MAS-ERR-069"
```
