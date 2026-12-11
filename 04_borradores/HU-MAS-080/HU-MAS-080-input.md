---
id: "HU-MAS-080"
title: "Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  endpoint: "/getMantLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-080`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PROV`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-080` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Gestor Integratel (Despliegue) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla tabular interactiva la matriz consolidada de asignaciones presupuestarias operativas (OPEX) por Empresa Colaboradora, aplicando filtros por texto o criterios combinados, con visibilidad del estado de activación y accesos a la edición y carga masiva (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear y custodiar con total transparencia la distribución de techos presupuestales OPEX autorizados para cada contratista en Más Despliegue, asegurando que las contrataciones y órdenes de compra cuenten con respaldo contractual vigente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Consulta:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:read`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pantalla protegida mediante Guards y directivas `*hasPermission`. Grilla paginada con botones contextuales de edición habilitados según privilegios del usuario.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:read')")`. Responde con paginado (`Page<LineaOpexProveedorDTO>`) y metadatos de auditoría. Si no cuenta con permisos, retorna HTTP 403 Forbidden.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En Más Despliegue, el gasto operativo (**OPEX**) se asigna a nivel de contratista mediante una cuádrupla que vincula Promotor, Línea OPEX Origen, Empresa Colaboradora y Línea OPEX Proveedor. Esta consola constituye el punto central de auditoría y monitoreo de dichas asignaciones antes de la emisión de órdenes de compra.
* **Paso previo en la operación:** Parametrización de Promotores de inversión, Líneas OPEX de origen y homologación de Empresas Colaboradoras en el sistema maestro.
* **Paso posterior en la operación:** Registro unitario (`HU-MAS-081`), edición o suspensión lógica (`HU-MAS-082`), carga masiva por lotes (`HU-MAS-083`) o imputación en emisión de solicitudes de compra OPEX (`RN-MAS-022`).
* **Premisas de Estado:** Registros en `lineaopex_proveedor` con estado activo (1) o inactivo (0).
* 🚫 **Fuera de Alcance:**
  * Alta de nuevas asignaciones unitarias (atendido en `HU-MAS-081`).
  * Edición o suspensión de registros (atendido en `HU-MAS-082`).
  * Carga masiva mediante archivo Excel (atendido en `HU-MAS-083`).
  * Asignaciones presupuestarias CAPEX (PEPs y Grafos WBS).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosLineaOpexProv` | Panel Contenedor | **Sí** | Agrupa los filtros de búsqueda superior y botones de acción. | Tarjeta con elevación y layout responsivo horizontal. | ✅ Entregado |
| `txtFiltroLineaProv` | Cuadro de Texto | **No** | Filtra por código o descripción de la línea OPEX del proveedor. Dispara `input`, `blur`. | Alfanumérico, hasta 9 caracteres en legacy, insensible a mayúsculas/minúsculas. | ✅ Entregado |
| `cboFiltroPromotor` | Selector Dropdown | **No** | Filtra por Promotor institucional de inversión. Dispara `selectionChange`. | Carga catálogo de promotores activos. Opción por defecto: "Todos". | ✅ Entregado |
| `cboFiltroProveedor` | Selector Dropdown | **No** | Filtra por Empresa Colaboradora (EECC). Dispara `selectionChange`. | Búsqueda incremental por razón social de contrata homologada. | ✅ Entregado |
| `cboFiltroEstado` | Selector Dropdown | **No** | Filtra por estado de vigencia. Dispara `selectionChange`. | Opciones: "Todos", "Activo", "Inactivo". | ✅ Entregado |
| `btnFiltrarLineaOpexProv` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada en base de datos. Dispara `onClick`. | Activa spinner de carga y refresca `tblLineaOpexProv`. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | **No** | Restablece los filtros a sus valores predeterminados. Dispara `onClick`. | Limpia campos y recarga el catálogo completo. | ✅ Entregado |
| `btnAbrirModalNuevo` | Botón de Acción Primaria | **No** | Abre el diálogo de registro unitario (`HU-MAS-081`). Dispara `onClick`. | Visible solo para roles con scope de creación/escritura. | ✅ Entregado |
| `btnIrCargaMasiva` | Botón de Navegación | **No** | Redirige hacia la consola de carga masiva Excel (`HU-MAS-083`). Dispara `onClick`. | Visible solo para roles con permisos de importación batch. | ✅ Entregado |
| `tblLineaOpexProv` | Grilla de Datos (MatTable) | **Sí** | Despliega las asignaciones de líneas OPEX por proveedor. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50 registros) con ordenamiento por cabeceras. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número correlativo ordinal de fila. | Conteo correlativo ascendente en la grilla. | ✅ Entregado |
| `lblPromotor` | Etiqueta en Fila | **Sí** | Denominación del Promotor asignado. | Texto descriptivo (ej. "Telefónica"). | ✅ Entregado |
| `lblLineaOrigen` | Etiqueta en Fila | **Sí** | Denominación de la Línea OPEX de origen. | Texto descriptivo de la partida matriz. | ✅ Entregado |
| `lblProveedor` | Etiqueta en Fila | **Sí** | Razón social de la Empresa Colaboradora (EECC). | Tipografía destacada en negrita. | ✅ Entregado |
| `lblLineaProv` | Etiqueta en Fila | **Sí** | Código y descripción de la Línea OPEX del proveedor. | Formato destacado monospace. | ✅ Entregado |
| `lblEstadoBadge` | Badge / Insignia de Estado | **Sí** | Informa la condición operativa de la asignación. | Verde para `ACTIVO` (1), Gris/Rojo para `INACTIVO` (0). | ✅ Entregado |
| `btnAccionEditar` | Botón Icono en Fila | **No** | Invoca modal de edición/suspensión lógica (`HU-MAS-082`). Dispara `onClick`. | Habilitado para usuarios con rol de escritura. | ✅ Entregado |
| `spnCargandoLineaProv` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona. | Spinner circular superpuesto sobre la grilla durante la petición. | ✅ Entregado |
| `tstNotificacionLineaProv` | Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La consola gobierna exclusivamente líneas de gasto operativo (**OPEX**); no admite imputaciones de proyectos CAPEX ni estructuras WBS de capital. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | La consulta refleja el estado formal de las contratas homologadas y sus líneas autorizadas para emitir solicitudes de compra OPEX. | Gobernanza Contractual |
| `RN-GLO-001` | Auditoría Inmutable | Los registros consultados exponen su fecha de registro y usuario creador desde `lineaopex_proveedor`. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:read` (equivalente a permiso DB 344 en módulo 319). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-080`  
  *Texto oficial:* `"Consulta de Líneas OPEX por Proveedor realizada exitosamente."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRV-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRV-002`: `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor."`
  * `MSG-MAS-PRV-005`: `"Hubo un error al consultar las líneas OPEX por proveedor."`
  * `MSG-MAS-ERR-080`: `"No se encontraron registros que coincidan con los criterios de búsqueda ingresados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosLineaOpexProv` (Panel de Filtrado Superior):**
  * *Función Operativa:* Agrupa el campo de texto `txtFiltroLineaProv` y los combos de selección para acotar la búsqueda por promotor, contrata o estado.
  * *Comportamiento:* Permite disparar la búsqueda mediante la tecla Enter o pulsando `btnFiltrarLineaOpexProv`.
* **`btnLimpiarFiltros` (Restablecimiento):**
  * *Función Operativa:* Vacía todos los criterios de filtro y ejecuta una nueva llamada sin parámetros para recargar la grilla completa.
* **`tblLineaOpexProv` (Grilla Principal de Datos):**
  * *Función Operativa:* Presenta en 7 columnas el inventario de asignaciones presupuestarias OPEX:
    1. *NRO:* Contador ordinal correlativo.
    2. *PROMOTOR:* Razón social o denominación del promotor institucional.
    3. *LÍNEA OPEX ORIGEN:* Nombre de la bolsa u origen presupuestal.
    4. *PROVEEDOR:* Razón social de la Empresa Colaboradora homologada.
    5. *LÍNEA OPEX PROV.:* Código y descripción de la sub-línea autorizada a la contrata.
    6. *ESTADO:* Badge verde (`ACTIVO`) o badge gris/rojo (`INACTIVO`).
    7. *ACCIÓN:* Botón de edición `btnAccionEditar` para invocar el mantenimiento individual (`HU-MAS-082`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con migas de pan (`Inicio > Presupuesto > Mantenimiento Línea OPEX Proveedor`), barra superior de herramientas con accesos directos ("Registrar Asignación" y "Carga Masiva"), panel de filtros dinámicos y tabla paginada con selector de densidad.
* **Manejo de Estado Reactivo:** Store reactivo mediante Signals (`asignaciones = signal<LineaOpexProveedorDTO[]>([])`, `isLoading = signal<boolean>(false)`).
* **Flujo de Interacción:**
  1. El usuario navega hacia `/presupuesto/linea-opex-proveedor`.
  2. El sistema valida el token JWT y scope RBAC (`mas_despliegue:presupuesto:linea_opex_proveedor:read`).
  3. Al cargar, se efectúa la petición GET y la tabla se puebla con los registros vigentes.
  4. El usuario puede ingresar texto en `txtFiltroLineaProv` o seleccionar filtros para afinar la vista.
  5. Desde la barra superior o las filas, puede disparar los flujos de alta unitaria, edición o importación masiva.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-080 @smoke @happy_path
Escenario: Consulta general exitosa de asignaciones de Líneas OPEX por Proveedor
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex_proveedor:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex-proveedor"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblLineaOpexProv" con las asignaciones vigentes
  Y muestra las columnas NRO, PROMOTOR, LINEA OPEX ORIGEN, PROVEEDOR, LINEA OPEX PROV., ESTADO y ACCIÓN

@HU-MAS-080 @happy_path @filter
Escenario: Filtrado dinámico por texto de Línea OPEX Proveedor
  Dado que la grilla "tblLineaOpexProv" contiene múltiples asignaciones registradas
  Cuando el operador ingresa "FIBRA" en el campo "txtFiltroLineaProv"
  Y presiona el botón "btnFiltrarLineaOpexProv"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y actualiza la grilla mostrando únicamente los registros cuya línea opex proveedor contenga "FIBRA"
  Y mantiene los valores de paginación sincronizados

@HU-MAS-080 @happy_path @clear_filters
Escenario: Limpieza de filtros y restauración de catálogo completo
  Dado que la grilla se encuentra filtrada con resultados parciales
  Cuando el operador presiona el botón "btnLimpiarFiltros"
  Entonces el sistema restablece todos los campos de búsqueda a su estado inicial
  Y consulta nuevamente el catálogo maestro sin restricciones
  Y despliega la totalidad de registros disponibles

@HU-MAS-080 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo
  Dado que el operador ingresa un criterio inexistente "ZZZ9999" en "txtFiltroLineaProv"
  Cuando presiona el botón "btnFiltrarLineaOpexProv"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-080"
  Y el indicador de registros totales refleja "0 resultados encontrados"

@HU-MAS-080 @negative @security @rbac
Escenario: Bloqueo de acceso a usuario sin permisos RBAC correspondientes
  Dado que un usuario autenticado carece del scope "mas_despliegue:presupuesto:linea_opex_proveedor:read"
  Cuando intenta navegar directamente a la URL "/presupuesto/linea-opex-proveedor"
  Entonces el sistema bloquea la renderización de la vista
  Y despliega la alerta "MSG-MAS-PRV-002"
  Y redirige la sesión hacia la página de inicio o login
```
