---
id: "HU-MAS-061"
title: "Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  endpoint: "/getLineaOpexFaseSubproyecto"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-061`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-061` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por Subproyecto, Línea OPEX y Fase Anual, y visualizar en una grilla interactiva las relaciones activas entre los subproyectos técnicos y sus combinatorias de financiamiento de gasto operativo (Subproyecto, Línea OPEX, Fase, CECO, Cuenta Contable y Área Funcional) (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear y auditar la correcta parametrización presupuestaria de las obras de Planta Interna y Despliegue Móvil, asegurando que cada subproyecto disponga de una línea de gasto corriente homologada ante SAP para autorizar compras y cotizaciones (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:subproyecto_linea:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/linea-opex/subproyectos` protegida con `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:subproyecto_linea:read`. Filtros dinámicos con autocompletado y grilla paginada reactiva.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/subproyectos-lineas` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:read')")`. Retorna dataset estructurado uniendo `subproyecto_lineaopex_combinatoria`, `subproyecto`, `lineaopex_fase`, `fase` y `combinatoria_opex`. Responde HTTP 403 Forbidden ante ausencia de privilegios.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos operativos (**OPEX**) de Más Despliegue, las obras no imputan a códigos WBS de inversión (CAPEX), sino a líneas presupuestarias de gasto corriente vinculadas a contratos marco como SBE. Esta consola gobierna la visualización y auditoría del catálogo maestro de vinculaciones activas.
* **Paso previo en la operación:** Alta previa de combinatorias contables en `combinatoria_opex` (`HU-MAS-058`) y parametrización de líneas OPEX por fase anual.
* **Paso posterior en la operación:** Creación de nueva vinculación unitaria (`HU-MAS-062`), importación masiva vía Excel (`HU-MAS-063`) o desvinculación de enlace (`HU-MAS-064`).
* **Premisas de Estado:** Relaciones persistidas en base de datos en estado activo (`estado = 1`).
* 🚫 **Fuera de Alcance:**
  * Asignación o creación unitaria de enlaces (cubierto en `HU-MAS-062`).
  * Carga masiva mediante archivo Excel (cubierto en `HU-MAS-063`).
  * Eliminación o desvinculación de relaciones (cubierto en `HU-MAS-064`).
  * Proyectos y presupuestos de inversión CAPEX (gobernados por Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `cbo`, `btn`, `tbl`, `icn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosSubproyectoLinea` | Panel Contenedor | **Sí** | Agrupa la barra de herramientas, filtros desplegables y botones de acción modal. | Diseño tipo tarjeta superior con elevación y layout responsivo. | ✅ Entregado |
| `cboFiltroSubproyecto` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra asignaciones por subproyecto móvil o PIN. Dispara `selectionChange`. | Poblado dinámicamente con catálogo de subproyectos activos; soporta autocompletado. | ✅ Entregado |
| `cboFiltroLineaOpex` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por código o descripción de Línea OPEX. Dispara `selectionChange`. | Catálogo de líneas de gasto operativo registradas. | ✅ Entregado |
| `cboFiltroFase` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por año fiscal o fase operativa. Dispara `selectionChange`. | Catálogo maestro de fases anuales activas (`tabla fase`). | ✅ Entregado |
| `btnFiltrarEnlaces` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada en base de datos. Dispara `onClick`. | Activa spinner y recarga la grilla con los parámetros seleccionados. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | **No** | Restablece los selectores de búsqueda. Dispara `onClick`. | Limpia los filtros y solicita el listado completo de enlaces. | ✅ Entregado |
| `btnAbrirModalAsignacion` | Botón de Acción Modal | **No** | Abre el diálogo de asignación unitaria `#modalAddSubproyectoLinea`. Dispara `onClick`. | Visible para usuarios con permisos de escritura (`*hasPermission`). | ✅ Entregado |
| `btnAbrirModalImportacion` | Botón de Acción Modal | **No** | Abre el modal de carga masiva `#modalImportSubproy`. Dispara `onClick`. | Visible para usuarios autorizados a procesar lotes Excel. | ✅ Entregado |
| `tblEnlacesSubproyectoLinea` | Grilla de Datos (MatTable) | **Sí** | Despliega las 7 columnas oficiales de vinculación presupuestaria. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100), ordenable por cabeceras y resaltado de filas. | ✅ Entregado |
| `lblSubproyecto` | Etiqueta en Fila | **Sí** | Nombre descriptivo del subproyecto asignado. | Tipografía destacada; identifica el alcance técnico de la obra. | ✅ Entregado |
| `lblLineaOpex` | Etiqueta en Fila | **Sí** | Identificador y descripción de la Línea OPEX. | Resaltado en color neutro; indica la línea presupuestal. | ✅ Entregado |
| `lblFase` | Etiqueta en Fila | **Sí** | Año de la fase operativa vinculada (ej. `2026`). | Formato numérico de año de cuatro dígitos. | ✅ Entregado |
| `lblCeco` | Etiqueta en Fila | **Sí** | Centro de Costos de la combinatoria contable asociada. | Tipografía monospace. | ✅ Entregado |
| `lblCuenta` | Etiqueta en Fila | **Sí** | Cuenta Contable de gasto de la combinatoria. | Formato contable estándar (6 dígitos). | ✅ Entregado |
| `lblAreaFuncional` | Etiqueta en Fila | **Sí** | Área Funcional de la combinatoria. | Texto alfanumérico en mayúsculas. | ✅ Entregado |
| `icnAccionDesvincular` | Icono Interactivo en Fila | **No** | Abre el diálogo de confirmación de desvinculación. Dispara `onClick`. | Visible únicamente si el usuario cuenta con permisos de eliminación. | ✅ Entregado |
| `spnCargandoEnlaces` | Indicador de Progreso | **No** | Visualiza el estado de carga asíncrona de datos. | Spinner integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionEnlaces` | Notificación Toast | **No** | Provee feedback de estado o errores en pantalla. | Despliegue temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda vinculación gobernada por este módulo aplica exclusivamente para obras de gasto operativo (**OPEX**), asociando subproyectos a ternas contables de gasto (`CECO`, `Cuenta`, `Área Funcional`). | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Asignación de Línea | La existencia de un enlace activo en esta matriz es condición mandatoria para autorizar la creación, cotización y emisión de órdenes de compra en obras OPEX. | Control Presupuestal Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo enlace visualiza de forma transparente e inalterable la fecha y el usuario de registro original. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:subproyecto_linea:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-061`  
  *Texto oficial:* `"Configuraciones de subproyecto y línea OPEX consultadas exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CFS-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-061`: `"No se encontraron configuraciones de subproyecto para los criterios de búsqueda especificados."`
  * `MSG-MAS-SEC-002`: `"Acceso denegado: no cuenta con privilegios para consultar configuraciones de línea OPEX."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosSubproyectoLinea` (Panel Contenedor):**
  * *Función Operativa:* Presenta la barra superior de búsqueda y acciones para gestionar la matriz de configuración presupuestaria.
  * *Evento / Acción Disparadora:* Carga de vista y acciones de filtrado.
  * *Feedback Visual:* Tarjeta elevada con cabecera corporativa y botones claramente diferenciados.
* **`cboFiltroSubproyecto`, `cboFiltroLineaOpex`, `cboFiltroFase` (Selectores Desplegables):**
  * *Función Operativa:* Permiten delimitar los registros de la grilla por criterios operativos y anuales.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Feedback Visual:* Carga reactiva de opciones y soporte de autocompletado con filtrado en cliente.
* **`btnFiltrarEnlaces` (Botón de Acción):**
  * *Función Operativa:* Envía los parámetros al backend Genesis y refresca la grilla.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Deshabilita temporalmente el botón y activa `spnCargandoEnlaces`.
* **`tblEnlacesSubproyectoLinea` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 7 columnas el inventario de asignaciones vigentes:
    1. *Subproyecto:* Nombre técnico del subproyecto.
    2. *Línea OPEX:* Identificador de la línea presupuestaria.
    3. *Fase:* Año fiscal activo.
    4. *CECO:* Centro de Costos imputado.
    5. *Cuenta:* Cuenta contable de gasto.
    6. *Área Funcional:* Área funcional asignada.
    7. *Acción:* Icono para desvincular la relación (`icnAccionDesvincular`).
  * *Feedback Visual:* Efecto hover sobre filas, paginación configurable y columna de acción fija.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb navegable (`Inicio > Presupuesto > Configuración Subproyecto Línea OPEX`), barra superior con botones "Asignar Subproyecto" y "Carga Masiva", panel de filtros y grilla de alta densidad.
* **Manejo de Estado Reactivo:** Store reactivo con Signals para almacenar la lista de enlaces (`enlaces = signal<SubproyectoLineaConfig[]>([])`), total de registros y estados de carga.
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/linea-opex/subproyectos`.
  2. El sistema valida el token JWT y scope RBAC. Si es válido, carga la primera página de asignaciones.
  3. El usuario puede filtrar por Subproyecto o Fase y pulsar `btnFiltrarEnlaces`.
  4. La grilla se actualiza y despliega el contador de registros encontrados (`MSG-MAS-SUC-061`).
  5. Desde la barra de herramientas, el usuario puede invocar el modal de asignación unitaria (`HU-MAS-062`) o el modal de carga masiva (`HU-MAS-063`), o hacer clic en el icono de papelera para desvincular una relación (`HU-MAS-064`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-061 @smoke @happy_path
Escenario: Consulta general exitosa de configuraciones de Subproyecto y Línea OPEX
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex/subproyectos"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblEnlacesSubproyectoLinea" con las asignaciones registradas
  Y muestra las columnas SUBPROYECTO, LÍNEA OPEX, FASE, CECO, CUENTA, ÁREA FUNCIONAL y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-061" con el recuento total de registros

@HU-MAS-061 @happy_path @filtering
Escenario: Filtrado de configuraciones por Subproyecto específico
  Dado que el usuario se encuentra en la consola de configuraciones de subproyecto
  Cuando selecciona el subproyecto "MÓVIL PIN 2026" en "cboFiltroSubproyecto" y pulsa "btnFiltrarEnlaces"
  Entonces el sistema consulta al backend con el filtro seleccionado
  Y actualiza la grilla mostrando únicamente los enlaces pertenecientes a dicho subproyecto

@HU-MAS-061 @negative @security
Escenario: Bloqueo de acceso por sesión expirada
  Dado que la sesión del usuario ha expirado
  Cuando intenta interactuar con la consola de configuraciones
  Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CFS-001"

@HU-MAS-061 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en la matriz
  Dado que el usuario selecciona una combinación de filtros sin asignaciones registradas
  Cuando presiona "btnFiltrarEnlaces"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-061"
```
