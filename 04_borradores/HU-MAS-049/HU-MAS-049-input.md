---
id: "HU-MAS-049"
title: "Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-010"
  - "HU-MAS-021"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/filtroPepBolsa"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-049`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-BOLSA-PEP`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-049` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por Proyecto, Subproyecto, PEP 1 y PEP 2, y visualizar la totalidad de Bolsas Presupuestales PEP vigentes e inactivas, evaluando en una grilla interactiva las combinatorias autorizadas de estación, fase, tipo de área y los días operativos restantes antes de su vencimiento (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear la disponibilidad y vigencia de las estructuras PEP de SAP antes de autorizar la emisión de órdenes de compra, detectando bolsas próximas a caducar para gestionar extensiones presupuestales y prevenir quiebres de fondos en obras CAPEX (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/bolsas-pep` protegida con `canActivate: [AuthGuard]` validando scope `mas_despliegue:presupuesto:bolsa_pep:read`. Selectores dinámicos en cascada donde `cboFiltroProyecto` desencadena la recarga de `cboFiltroSubproyecto`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:read')")`. Retorna el dataset paginado uniendo `bolsa_pep` con `subproyecto`, `fase`, `estacion` y `proyecto`, calculando dinámicamente $\text{Días Operativos} = \text{fecha\_programacion} - \text{fecha\_actual}$. Retorna HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos CAPEX de Más Despliegue, toda obra y orden de compra debe imputarse a un contenedor presupuestal formalizado (**Bolsa PEP**) que asocia un elemento WBS de SAP a una combinatoria de Subproyecto, Estación técnica y Fase anual. Esta consola gobierna la auditoría y monitoreo continuo de dichas bolsas.
* **Paso previo en la operación:** Planificación de inversiones y alta de macroproyectos en SAP PS y HubLean.
* **Paso posterior en la operación:** Selección de acciones para registrar una nueva bolsa unitaria (`HU-MAS-050`), importar masivamente desde Excel (`HU-MAS-051`), o inactivar una bolsa existente sin respaldo operativo (`HU-MAS-052`).
* **Premisas de Estado:** Registro de bolsas en base de datos con estado `1: ACTIVO` o `2: INACTIVO / CANCELADO`.
* 🚫 **Fuera de Alcance:**
  * Registro de nuevas bolsas (atendido en `HU-MAS-050`).
  * Carga masiva de archivos Excel (atendido en `HU-MAS-051`).
  * Inactivación lógica o borrado de bolsas (atendido en `HU-MAS-052`).
  * Bolsas financieras de gasto corriente OPEX (gobernadas por líneas contables).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosBolsaPep` | Panel Contenedor | **Sí** | Agrupa los controles de filtrado multicriterio. | Layout tipo acordeón colapsable con diseño responsivo. | ✅ Entregado |
| `cboFiltroProyecto` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra bolsas por macroproyecto de inversión. Dispara `selectionChange`. | Al cambiar, dispara la recarga asíncrona de los subproyectos en `cboFiltroSubproyecto`. | ✅ Entregado |
| `cboFiltroSubproyecto` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra bolsas por subproyecto dependiente. Dispara `selectionChange`. | Poblado dinámicamente según el proyecto seleccionado; soporta autocompletado. | ✅ Entregado |
| `txtFiltroPep1` | Cuadro de Texto / Input | **No** | Filtra por código de elemento PEP 1. Dispara `input`, `blur`. | Alfanumérico con soporte de coincidencias parciales (ej. `P-0000-00-0000`). | ✅ Entregado |
| `txtFiltroPep2` | Cuadro de Texto / Input | **No** | Filtra por código de elemento PEP 2 hijo. Dispara `input`, `blur`. | Alfanumérico con búsqueda parcial. | ✅ Entregado |
| `btnFiltrarBolsaPep` | Botón de Acción Principal | **Sí** | Dispara la búsqueda de bolsas en base de datos. Dispara `onClick`. | Deshabilita temporalmente y activa `spnCargandoBolsasPep` durante la petición. | ✅ Entregado |
| `btnAbrirModalRegistroBolsa` | Botón de Acción Modal | **No** | Abre el modal de alta unitaria `#modalAddPep`. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `btnAbrirModalCargaMasiva` | Botón de Acción Modal | **No** | Abre el modal de importación masiva `#modalImportBolsaPep`. Dispara `onClick`. | Visible para usuarios autorizados a procesar lotes Excel. | ✅ Entregado |
| `tblBolsasPep` | Grilla de Datos (MatTable) | **Sí** | Despliega las 12 columnas oficiales de auditoría de bolsas presupuestales. Dispara `sortChange`, `pageChange`. | Paginación configurable (10, 25, 50, 100), ordenamiento por cabeceras y resaltado de días operativos. | ✅ Entregado |
| `lblDiasOperativos` | Etiqueta Informativa en Fila | **Sí** | Muestra el cálculo dinámico de días restantes: $\text{fecha\_programacion} - \text{fecha\_actual}$. | Resaltado en verde si $> 30$ días; ámbar si $\le 30$ días; rojo si $\le 0$ días (vencida). | ✅ Entregado |
| `bdgEstadoBolsa` | Badge de Estado en Fila | **Sí** | Muestra el estado operativo de la bolsa. | Verde para `ACTIVO` (`estado = 1`); rojo/gris para `INACTIVO / CANCELADO` (`estado = 2`). | ✅ Entregado |
| `lblTipoAreaPep` | Etiqueta en Fila | **Sí** | Informa el alcance de imputación de la bolsa. | Texto normalizado: `MAT` (Materiales), `MO` (Mano de Obra) o `MAT Y MO`. | ✅ Entregado |
| `icnAccionEliminarBolsa` | Icono Interactivo en Fila | **No** | Abre el diálogo de confirmación de inactivación lógica. Dispara `onClick`. | Visible únicamente si la bolsa se encuentra en estado `ACTIVO`. | ✅ Entregado |
| `tstNotificacionBolsaPep` | Notificación Toast | **No** | Provee feedback de éxito, advertencia o error en pantalla. | Despliegue temporal (3-5 segundos) en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La Bolsa PEP aplica exclusivamente para proyectos de inversión de capital (**CAPEX**). La estructura responde a códigos WBS de SAP PS y no puede ser utilizada para gastos operativos. | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Toda orden de compra CAPEX debe imputarse obligatoriamente a una bolsa PEP activa (`estado = 1`), con fecha de programación vigente y cuyo tipo de área coincida con la naturaleza del requerimiento. | Control Presupuestal Bloqueante |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento | El sistema calcula en caliente los días operativos restantes. Las bolsas cuya fecha de programación haya expirado ($\text{días operativos} \le 0$) quedan automáticamente bloqueadas para nuevas cotizaciones u órdenes de compra. | Control Temporal / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | La consulta refleja de forma transparente la fecha y usuario de registro original, así como la trazabilidad de cancelación en bolsas inactivadas. | Trazabilidad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión formal del scope `mas_despliegue:presupuesto:bolsa_pep:read`. | Seguridad / Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-049`  
  *Texto oficial:* `"Bolsas PEP consultadas exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PEP-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-PEP-002`: `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."`
  * `MSG-MAS-ERR-001`: `"No se encontraron bolsas PEP para los criterios de búsqueda especificados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosBolsaPep` (Panel Contenedor):**
  * *Función Operativa:* Agrupa la barra de filtrado superior para delimitar el universo de bolsas a consultar.
  * *Evento / Acción Disparadora:* Carga inicial de la vista y eventos de expansión/colapso.
  * *Validación y Reglas Asociadas:* Permite aplicar filtros individuales o combinados sin obligatoriedad de campos.
  * *Feedback Visual:* Sombra sutil de elevación y diseño en cuadrícula responsiva de 4 columnas más botones.
* **`cboFiltroProyecto` (Selector Desplegable):**
  * *Función Operativa:* Filtra por macroproyecto de inversión y condiciona los subproyectos dependientes.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Al seleccionar un proyecto, invoca `/getSubProBolsa` para actualizar las opciones de `cboFiltroSubproyecto`.
  * *Feedback Visual:* Spinner interno mientras se descargan los subproyectos asociados.
* **`btnFiltrarBolsaPep` (Botón de Acción):**
  * *Función Operativa:* Transmite los parámetros de búsqueda al backend para consultar la entidad `bolsa_pep`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilita temporalmente el botón mientras dura la petición HTTP.
  * *Feedback Visual:* Icono de lupa y etiqueta "Filtrar".
* **`tblBolsasPep` (Grilla de Datos):**
  * *Función Operativa:* Despliega las 12 columnas oficiales de la entidad (Acción, Proyecto, Subproyecto, Estación, Fase, PEP 1, Fecha Programación, Estado, Días Operativos, Tipo PEP, Usuario Reg., Fecha Reg.).
  * *Evento / Acción Disparadora:* Clic en cabeceras para ordenamiento, botones de acción en fila, paginador.
  * *Validación y Reglas Asociadas:* Resalta en rojo los días operativos cuando la bolsa ha caducado.
  * *Feedback Visual:* Badges con colores semánticos para el estado operativo y etiquetas destacadas para el tipo de PEP.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb navegable (`Inicio > Presupuesto > Bolsas PEP`), barra superior de acciones con botones para alta unitaria e importación masiva, panel de filtros y cuadrícula de datos paginada.
* **Manejo de Estado Reactivo:** Formulario reactivo `frmFiltrosBolsaPep` enlazado mediante Angular Signals. Subscripción a un servicio `BolsaPepService` que expone observables tipados.
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/bolsas-pep`.
  2. El sistema valida token y scope, cargando el catálogo de proyectos en `cboFiltroProyecto`.
  3. El usuario puede pulsar directamente `btnFiltrarBolsaPep` para ver todas las bolsas o seleccionar filtros específicos.
  4. La grilla presenta las bolsas activas e inactivas, mostrando el balance de días operativos restantes y habilitando la opción de eliminación para registros activos.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-049 @smoke @happy_path
Escenario: Consulta general exitosa de bolsas PEP CAPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:read" accede a la consola de Bolsas PEP
  Cuando pulsa sobre el botón "Filtrar" sin seleccionar criterios específicos
  Entonces el sistema consulta las bolsas registradas en "bolsa_pep"
  Y renderiza la grilla de resultados con las 12 columnas oficiales de auditoría
  Y calcula en tiempo real los días operativos restantes para cada bolsa respecto a la fecha actual
  Y despliega el mensaje de éxito "MSG-MAS-SUC-049"

@HU-MAS-049 @happy_path @cascade_filter
Escenario: Filtrado en cascada de Subproyectos al seleccionar un Proyecto
  Dado que el usuario se encuentra en la consola de Bolsas PEP
  Cuando selecciona el proyecto "PLAN MOVIL 2026" en el selector "cboFiltroProyecto"
  Entonces el sistema dispara la consulta dependiente de subproyectos
  Y puebla reactivamente el selector "cboFiltroSubproyecto" con los subproyectos pertenecientes a dicho proyecto

@HU-MAS-049 @business_rule @expired_alert
Escenario: Detección y resaltado visual de bolsas PEP vencidas
  Dado que una bolsa PEP cuenta con una fecha de programación anterior a la fecha actual
  Cuando la grilla de datos renderiza el registro
  Entonces calcula un valor de días operativos menor o igual a cero
  Y resalta la celda en color rojo de advertencia indicando caducidad de vigencia según "RN-MAS-016"

@HU-MAS-049 @security @unauthorized
Escenario: Intento de consulta de bolsas PEP sin permisos autorizados
  Dado que un usuario sin el scope "mas_despliegue:presupuesto:bolsa_pep:read" intenta acceder a la consola
  Cuando el enrutador o el backend evalúa la petición
  Entonces responde con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-PEP-002"
```
