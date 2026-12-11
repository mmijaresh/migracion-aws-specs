---
id: "HU-MAS-043"
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-016"
  - "HU-MAS-029"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/getBandejaSolOpexRobotDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-043`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-043` (✅ Entregado)
* **Título de la Historia:** Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, segmentar por Gerencia, Promotor y Responsable, y visualizar la lista de solicitudes de Orden de Compra (Creación, Edición y Certificación) bajo gasto corriente (OPEX) detenidas por quiebre de fondos, auditando en 26 columnas la estructura contable (CECO, Cuenta Contable, Área Funcional y Línea OPEX) y la causa oficial del quiebre (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar con exactitud las obras con déficit en su Línea OPEX asignada o desalineaciones en la combinatoria contable para priorizar su regularización presupuestal o devolución operativa sin frenar los cierres contables mensuales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL` (solo lectura).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_opex:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
    * `custom:b2b_access`: Si el usuario posee perfil restrictivo `VIEW_ONLY_B2B`, el filtro `cboFiltroPromotor` se bloquea fijando el promotor B2B asignado. Si posee `VIEW_ALL_DATA_EXCEPT_B2B`, los promotores B2B son excluidos automáticamente del catálogo.
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/administrativo/quiebres-opex` protegida con `canActivate: [AuthGuard]` validando scope `mas_despliegue:quiebres_opex:read`. Aplicación de directivas estructurales sobre selectores de búsqueda.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:read')")`. Sincroniza previamente el último costo de transacción y aplica filtros relacionales en Aurora PostgreSQL. Retorna HTTP 403 ante credenciales no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos con fondos de gasto operativo (OPEX), las solicitudes de compra quedan en quiebre cuando la Línea OPEX de la fase activa no ampara el costo requerido, o cuando se producen desalineaciones entre el Centro de Costos (CECO), Cuenta Contable y Área Funcional autorizados para el subproyecto. Esta consola centraliza dichas contingencias.
* **Paso previo en la operación:** Obras en proceso de atención de compras o validación técnica (`HU-MAS-016`, `HU-MAS-020`, `HU-MAS-029`) que son derivadas a quiebre presupuestal marcando `flg_presupuesto_oc IN (1,2,3)`.
* **Paso posterior en la operación:** Selección de una solicitud específica en la grilla para dictaminar su liberación con o sin reasignación contable (`HU-MAS-044`), consultar combinatorias autorizadas (`HU-MAS-045`), devolver la obra a pre-liquidación (`HU-MAS-046`), cancelar la solicitud (`HU-MAS-047`) o ejecutar liberación administrativa (`HU-MAS-048`).
* **Premisas de Estado:** Solicitudes de compra asociadas a obras con `flg_presupuesto_oc IN (1,2,3)` y financiamiento `OPEX`.
* 🚫 **Fuera de Alcance:**
  * Tratamiento de obras bajo modalidad CAPEX con elementos PEP (gobernadas en `HU-MAS-037`).
  * Ejecución masiva de liberaciones (gestionada en la consola externa `/LiberacionMasivaQuiebre?origen=2`).
  * Modificación física de partidas unitarias de mano de obra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosQuiebreOpex` | Panel Contenedor | **Sí** | Agrupa los filtros superiores de búsqueda multicriterio. | Acordeón colapsable con distribución responsiva. | ✅ Entregado |
| `cboFiltroGerencia` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra solicitudes por Gerencia técnica. Dispara `selectionChange`. | Soporta selección múltiple y carga asíncrona de catálogo. | ✅ Entregado |
| `cboFiltroPromotor` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por Promotor comercial. Dispara `selectionChange`. | Gobernado por ABAC: si es `VIEW_ONLY_B2B` fija valor único y deshabilita; si es `EXCEPT_B2B` excluye opciones B2B. | ✅ Entregado |
| `cboFiltroResponsable` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por gestor responsable del Itemplan. Dispara `selectionChange`. | Búsqueda por coincidencia de texto y autocompletado. | ✅ Entregado |
| `btnMostrarBandeja` | Botón de Acción Principal | **Sí** | Ejecuta la consulta de solicitudes en quiebre OPEX. Dispara `onClick`. | Deshabilita temporalmente y activa `spnCargandoBandejaOpex` durante la petición. | ✅ Entregado |
| `btnIrLiberacionMasivaOpex` | Botón de Navegación | **No** | Abre en nueva pestaña la consola de liberación masiva (`origen=2`). Dispara `onClick`. | Visible solo para perfiles autorizados con atribución masiva. | ✅ Entregado |
| `tblSolicitudesQuiebreOpex` | Grilla de Datos (MatTable) | **Sí** | Despliega las 26 columnas de análisis financiero y operativo de gasto corriente. Dispara `sortChange`, `pageChange`. | Paginación configurable (10, 25, 50, 100), ordenamiento por columnas y resaltado de estados. | ✅ Entregado |
| `lblImporteFinal` | Etiqueta Informativa en Fila | **Sí** | Muestra el costo consolidado de la última transacción atendida. | Formato monetario `S/ #,##0.00`. | ✅ Entregado |
| `lblLineaOpex` | Etiqueta Informativa en Fila | **Sí** | Muestra la denominación de la Línea OPEX asignada. | Texto resaltado en píldora o badge identificador. | ✅ Entregado |
| `lblCombinatoriaContable` | Etiqueta Informativa en Fila | **Sí** | Agrupa en columnas el CECO, Cuenta Contable y Área Funcional de la obra. | Estructura en 3 columnas independientes formateadas. | ✅ Entregado |
| `icnAccionLiberarOpex` | Icono Interactivo en Fila | **Sí** | Abre modal de liberación con o sin reasignación contable (`#modalLiberarSol`). Dispara `onClick`. | Habilitado para solicitudes con `flg_presupuesto_oc IN (1,2,3)`. | ✅ Entregado |
| `icnAccionRollbackOpex` | Icono Interactivo en Fila | **Sí** | Abre prompt de confirmación y comentario para devolver obra a pre-liquidado. Dispara `onClick`. | Habilitado para obras en estado `EN CERTIFICACIÓN` con solicitudes de edición/certificación. | ✅ Entregado |
| `icnAccionDescargarActaOpex` | Icono Interactivo en Fila | **No** | Abre en pestaña nueva el Acta de Certificación en PDF. Dispara `onClick`. | Visible solo si la solicitud cuenta con acta generada (`tipo_solicitud IN (2,3)`). | ✅ Entregado |
| `icnAccionLiberarAdmOpex` | Icono Interactivo en Fila | **No** | Ejecuta liberación administrativa directa sin modal. Dispara `onClick`. | Visible exclusivamente para supervisores financieros con scope específico. | ✅ Entregado |
| `tstNotificacionQuiebresOpex` | Notificación Toast | **No** | Feedback de confirmación, alerta o error transaccional. | Despliegue temporal (3-5 segundos) en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-003` | Datos Mandatorios para Atención de Creación de OC | La resolución del quiebre habilita la solicitud para su atención en SAP mediante Cesta, Orden de Compra y Monto SAP. | Integridad de Datos |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La bandeja gobierna exclusivamente solicitudes de gasto operativo (**OPEX**), validando la coherencia entre CECO, Cuenta Contable, Área Funcional y Línea OPEX, prohibiendo elementos PEP. | Clasificación Presupuestal |
| `RN-MAS-022` | Disponibilidad Presupuestal OPEX | El quiebre se produce cuando el saldo disponible proyectado de la Línea OPEX para la fase activa es menor al costo requerido. | Validación Financiera |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La obra mantiene bloqueado su pase a estados posteriores mientras `flg_presupuesto_oc IN (1,2,3)`. Toda resolución formal limpia dicha bandera. | Bloqueante / Transición |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Las solicitudes derivadas a quiebre quedan en pausa operativa hasta que GETEC dictamine una acción resolutiva. | Máquina de Estados |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Mantiene la coherencia de estados de la obra sin regresiones arbitrarias. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Se exige token de sesión válido con claims correspondientes y scope `mas_despliegue:quiebres_opex:read`. | Seguridad / Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-043`  
  *Texto oficial:* `"Bandeja de solicitudes en quiebre OPEX consultada exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBO-001`: `"Su sesión ha expirado, ingrese nuevamente al sistema."`
  * `MSG-MAS-QBO-002`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres OPEX."`
  * `MSG-MAS-ERR-001`: `"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosQuiebreOpex` (Panel Contenedor):**
  * *Función Operativa:* Agrupa la barra de filtrado superior para parametrizar la consulta.
  * *Evento / Acción Disparadora:* Carga inicial de la vista y eventos de expansión/colapso.
  * *Validación y Reglas Asociadas:* Permite seleccionar combinaciones de Gerencia, Promotor y Responsable sin obligatoriedad de campos.
  * *Feedback Visual:* Sombra sutil de elevación y diseño en cuadrícula responsiva.
* **`cboFiltroPromotor` (Selector Desplegable):**
  * *Función Operativa:* Delimita las obras según el promotor comercial, aplicando estricta gobernanza B2B.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Si el token contiene claim `VIEW_ONLY_B2B`, fija el promotor B2B y se deshabilita. Si contiene `VIEW_ALL_DATA_EXCEPT_B2B`, excluye promotores B2B.
  * *Feedback Visual:* Tooltip explicativo en caso de encontrarse bloqueado por política de seguridad.
* **`btnMostrarBandeja` (Botón de Acción):**
  * *Función Operativa:* Transmite los filtros al backend para consultar la base de datos y calcular costos consolidados.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilita el botón mientras dura la petición HTTP y activa `spnCargandoBandejaOpex`.
  * *Feedback Visual:* Icono de lupa y etiqueta "Mostrar Bandeja".
* **`tblSolicitudesQuiebreOpex` (Grilla de Datos):**
  * *Función Operativa:* Presenta las 26 columnas de detalle de cada obra en quiebre (Acciones, Gestor, Itemplan, Solicitud, Fecha Quiebre, Responsable, Usuario Quiebre, Transacción, Estado, Gerencia, Promotor, Proyecto, Subproyecto, CM, EECC, OC, Importe OC, Importe Final, Línea OPEX, CECO, Cuenta, AF, Motivo, Comentario, Ult. Fec. Reg. Robot, Motivo Robot).
  * *Evento / Acción Disparadora:* Clic en cabeceras para ordenamiento, botones de acción en fila, paginador.
  * *Validación y Reglas Asociadas:* Exposición limpia de la imputación contable sin mezclar elementos PEP.
  * *Feedback Visual:* Paginador al pie, badges de estado para el tipo de transacción y tooltips en cada icono de acción.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb navegable (`Inicio > Administrativo > Quiebres Presupuestales OPEX`), tarjeta superior de filtros (`pnlFiltrosQuiebreOpex`) y tarjeta central con la grilla paginada (`tblSolicitudesQuiebreOpex`).
* **Manejo de Estado Reactivo:** Formulario reactivo `frmFiltrosQuiebreOpex` vinculado mediante Angular Signals para gestionar los valores de los selectores. Subscripción asíncrona a un servicio `QuiebresOpexService`.
* **Flujo de Interacción:**
  1. El analista accede a la ruta `/administrativo/quiebres-opex`.
  2. El sistema valida token y claim B2B, poblando los selectores.
  3. El usuario puede pulsar directamente `btnMostrarBandeja` o filtrar por criterios específicos.
  4. La grilla carga las solicitudes en quiebre mostrando la combinatoria contable y habilitando las acciones contextuales por fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-043 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes en quiebre OPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:quiebres_opex:read" accede a la consola de quiebres OPEX
  Cuando pulsa sobre el botón "Mostrar Bandeja" sin seleccionar filtros
  Entonces el sistema consulta las obras con bandera de quiebre activa bajo modalidad OPEX
  Y renderiza la grilla de resultados con las 26 columnas de detalle operativo
  Y exhibe la Línea OPEX, Centro de Costos, Cuenta Contable y Área Funcional para cada registro
  Y despliega el mensaje de éxito "MSG-MAS-SUC-043"

@HU-MAS-043 @security @abac @b2b
Escenario: Restricción automática de filtro promotor para usuario con perfil exclusivo B2B
  Dado que el usuario autenticado posee el atributo de seguridad "VIEW_ONLY_B2B"
  Cuando se carga la interfaz de la bandeja de quiebres OPEX
  Entonces el selector "cboFiltroPromotor" se fija automáticamente con el promotor B2B correspondiente
  Y queda bloqueado en modo solo lectura impidiendo la selección de proyectos residenciales o masivos

@HU-MAS-043 @negative @no_results
Escenario: Consulta de quiebres OPEX sin registros coincidentes
  Dado que el usuario aplica filtros por una Gerencia y Promotor que no registran obras en quiebre
  Cuando presiona "Mostrar Bandeja"
  Entonces el sistema retorna una lista vacía
  Y despliega en la grilla el mensaje "MSG-MAS-ERR-001" sin generar errores de interfaz

@HU-MAS-043 @security @unauthorized
Escenario: Intento de acceso sin permisos suficientes
  Dado que un usuario sin el rol ni el scope "mas_despliegue:quiebres_opex:read" intenta acceder a la ruta de quiebres OPEX
  Cuando el enrutador de Angular o el backend procesa la solicitud
  Entonces el sistema bloquea el acceso con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-QBO-002"
```
