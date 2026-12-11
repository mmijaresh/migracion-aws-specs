---
id: "HU-MAS-037"
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-010"
  - "HU-MAS-021"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/getBandejaSolPdtPptRobot"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-037`  
> **Flujo Origen:** `FLUJO-MAS-ADM-QUIEBRE-CAPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-037` (✅ Entregado)
* **Título de la Historia:** Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Gestión Financiera de Quiebres CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor de Finanzas CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por Gerencia, Promotor y Responsable, y visualizar la totalidad de solicitudes de Orden de Compra (Creación, Edición y Certificación) detenidas por quiebre de fondos en proyectos CAPEX, analizando en una cuadrícula detallada el costo requerido, saldo SAP disponible y motivo de excepción (✅ Entregado)
* **Valor / Beneficio (Para):** Diagnosticar oportunamente el déficit presupuestal en las estructuras PEP 1 y PEP 2 de SAP, identificar quiebres documentales o excesos porcentuales y priorizar los expedientes para su regularización financiera o retorno operativo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL` (solo lectura).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:quiebres_capex:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
    * `custom:b2b_access`: Si el usuario posee perfil restrictivo `VIEW_ONLY_B2B`, el filtro `cboPromotor` queda bloqueado forzando el promotor B2B asignado. Si posee `VIEW_ALL_DATA_EXCEPT_B2B`, los promotores B2B son excluidos automáticamente del catálogo desplegable.
* **Comportamiento en Frontend (Angular 18+):** Activación de la vista mediante `canActivate: [AuthGuard]` verificando el scope `mas_despliegue:quiebres_capex:read`. Bloqueo reactivo o exclusión de items en `cboPromotor` según claims de perfilamiento B2B.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_capex:read')")`. Inyección de predicados SQL según el usuario autenticado para segmentación de datos. Retorno HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante el ciclo de vida de obras financiadas con fondos de capital (CAPEX), las solicitudes de Orden de Compra pueden ser rechazadas o detenidas por insuficiencia de saldo presupuestal en la estructura PEP 1 / PEP 2 asignada en SAP (`requerido > monto_disponible_sap`), por falta de evidencias técnicas (motivos 103 y 114) o por excesos en umbrales de tolerancia de adendas. Esta consola concentra todos los casos en quiebre para su evaluación financiera.
* **Paso previo en la operación:** Obras en proceso de validación o atención de compras (`HU-MAS-010`, `HU-MAS-021`, `HU-MAS-028`) que son derivadas a quiebre presupuestal marcando la bandera `flg_presupuesto_oc IN (1,2)`.
* **Paso posterior en la operación:** Selección de una solicitud específica en la grilla para dictaminar su liberación con o sin cambio de PEP (`HU-MAS-038`), regularizar evidencias documentales (`HU-MAS-039`), devolver la obra a pre-liquidación (`HU-MAS-040`), cancelar la solicitud (`HU-MAS-041`) o ejecutar liberación administrativa (`HU-MAS-042`).
* **Premisas de Estado:** Solicitudes de compra asociadas a obras con `flg_presupuesto_oc IN (1,2)` y modalidad presupuestaria `CAPEX`.
* 🚫 **Fuera de Alcance:**
  * Tratamiento de solicitudes bajo modalidad de gasto operativo OPEX (gobernadas en `HU-MAS-029`).
  * Ejecución de transacciones masivas de regularización (gestionadas en la consola externa `/LiberacionMasivaQuiebre`).
  * Modificación directa de partidas o precios unitarios de mano de obra (reservado a liquidación y validación de obra).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `icn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosQuiebreCapex` | Panel Contenedor | **Sí** | Agrupa los selectores de búsqueda multicriterio. | Layout tipo acordeón colapsable con controles reactivos. | ✅ Entregado |
| `cboFiltroGerencia` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra solicitudes por Gerencia técnica del proyecto. Dispara `selectionChange`. | Soporta selección múltiple. Carga asíncrona de catálogo activo. | ✅ Entregado |
| `cboFiltroPromotor` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por Promotor comercial. Dispara `selectionChange`. | Condicionado por ABAC: si es `VIEW_ONLY_B2B` fija valor único y deshabilita; si es `EXCEPT_B2B` excluye registros B2B. | ✅ Entregado |
| `cboFiltroResponsable` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por usuario gestor asignado al Itemplan. Dispara `selectionChange`. | Soporta autocompletado y búsqueda por texto coincidente. | ✅ Entregado |
| `btnMostrarBandeja` | Botón de Acción Principal | **Sí** | Ejecuta la consulta y carga de solicitudes en quiebre. Dispara `onClick`. | Habilitado siempre. Muestra spinner de carga `spnCargandoBandeja` y deshabilita temporalmente mientras consulta. | ✅ Entregado |
| `btnIrLiberacionMasiva` | Botón de Navegación | **No** | Redirige a la consola de liberación masiva en pestaña nueva (`origen=1`). Dispara `onClick`. | Visible solo para perfiles autorizados con atribución masiva. | ✅ Entregado |
| `tblSolicitudesQuiebreCapex` | Grilla de Datos (MatTable) | **Sí** | Despliega los 25 campos de auditoría financiera y operativa de cada solicitud. Dispara `sortChange`, `pageChange`. | Paginación configurable (10, 25, 50, 100), ordenamiento por columnas, coloreado condicional de déficit y saldos. | ✅ Entregado |
| `lblCostoRequerido` | Etiqueta Informativa en Fila | **Sí** | Muestra el cálculo: $\text{Costo Requerido} = \text{Costo MO} - \text{Último Costo OC}$. | Formato monetario `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoDisponibleSap` | Etiqueta Informativa en Fila | **Sí** | Muestra el saldo temporal disponible en SAP ERP. | Resaltado en texto verde si posee saldo; en rojo o amarillo si saldo es cero o insuficiente. | ✅ Entregado |
| `icnAccionLiberar` | Icono Interactivo en Fila | **Sí** | Abre modal de liberación con o sin cambio de PEP (`#modalLiberarSol`). Dispara `onClick`. | Visible para solicitudes con `flg_presupuesto_oc == 1` o tras regularizar evidencia. | ✅ Entregado |
| `icnAccionRegularizarEvi` | Icono Interactivo en Fila | **Sí** | Abre modal de regularización de expediente (.zip) (`#modalReguEvidencia`). Dispara `onClick`. | Visible exclusivamente en solicitudes con motivos de quiebre documental 103 o 114. | ✅ Entregado |
| `icnAccionRollback` | Icono Interactivo en Fila | **Sí** | Abre diálogo de confirmación y comentario para devolver obra a pre-liquidado. Dispara `onClick`. | Habilitado para obras en estado `EN CERTIFICACIÓN` con solicitudes de edición/certificación. | ✅ Entregado |
| `icnAccionDescargarActa` | Icono Interactivo en Fila | **No** | Descarga en pestaña nueva el Acta de Certificación en PDF. Dispara `onClick`. | Visible solo si la solicitud cuenta con acta generada (`tipo_solicitud IN (2,3)`). | ✅ Entregado |
| `icnAccionLiberarAdm` | Icono Interactivo en Fila | **No** | Ejecuta liberación administrativa directa sin modal. Dispara `onClick`. | Reservado exclusivamente para supervisores financieros con scope específico. | ✅ Entregado |
| `tstNotificacionQuiebres` | Notificación Toast | **No** | Provee feedback de éxito, advertencia o error en pantalla. | Despliegue temporal (3-5 segundos) en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La bandeja gobierna exclusivamente solicitudes de compras imputadas a proyectos de inversión de capital (**CAPEX**), validando estructuras `PEP 1` y `PEP 2`. Queda excluida cualquier combinación contable de CECO o gasto operativo. | Bloqueante / Clasificación |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal PEP 1 | El estado de quiebre se sustenta cuando $\text{Costo Requerido} > \text{Saldo Disponible SAP}$ (`sap_detalle.monto_temporal`). La grilla debe evidenciar esta brecha comparativa. | Informativo / Auditoría |
| `RN-MAS-024` | Unicidad de Orden de Compra y Ausencia de Quiebres | La obra mantiene bloqueado su pase a estados posteriores (`EN OBRA`, `CERTIFICADO`) mientras `flg_presupuesto_oc IN (1,2)`. La resolución oportuna es condición mandatoria para el flujo. | Bloqueante / Transición |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Las solicitudes derivadas a quiebre permanecen en pausa operativa hasta que GETEC dictamine una acción resolutiva en esta consola. | Máquina de Estados |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Toda interacción en la bandeja debe respetar la jerarquía y trazabilidad del Itemplan sin romper la consistencia de estados. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Se exige token de sesión válido con claims correspondientes y scope `mas_despliegue:quiebres_capex:read`. | Seguridad / Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-037`  
  *Texto oficial:* `"Bandeja de solicitudes en quiebre CAPEX consultada exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-QBR-001`: `"Su sesión ha expirado, por favor vuelva a logearse."`
  * `MSG-MAS-QBR-002`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres CAPEX."`
  * `MSG-MAS-ERR-001`: `"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."`
* **Mensaje Informativo de Carga:**  
  * `MSG-MAS-INF-001`: `"Consultando solicitudes en quiebre y conciliando saldos disponibles con SAP ERP..."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is. En su lugar se describe de forma exhaustiva la funcionalidad, comportamiento y disposición de componentes.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosQuiebreCapex` (Panel Contenedor):**
  * *Función Operativa:* Agrupa la barra de filtrado superior para parametrizar la consulta.
  * *Evento / Acción Disparadora:* Inicializa en la carga de la vista y responde a colapsar/expandir.
  * *Validación y Reglas Asociadas:* Permite seleccionar combinaciones de Gerencia, Promotor y Responsable sin obligatoriedad de campos.
  * *Feedback Visual:* Sombra sutil de elevación y diseño responsivo en cuadrícula de 3 columnas más botones.
* **`cboFiltroPromotor` (Selector Desplegable):**
  * *Función Operativa:* Delimita las obras según el promotor comercial, aplicando estricta gobernanza B2B.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Validación y Reglas Asociadas:* Si el token contiene claim `VIEW_ONLY_B2B`, el combo selecciona de forma predeterminada el cliente B2B y se deshabilita para evitar desvío de visibilidad. Si contiene `VIEW_ALL_DATA_EXCEPT_B2B`, filtra la lista excluyendo opciones B2B.
  * *Feedback Visual:* Tooltip explicativo en caso de encontrarse bloqueado por política de seguridad.
* **`btnMostrarBandeja` (Botón de Acción):**
  * *Función Operativa:* Envía los parámetros al backend para consultar la base de datos y calcular déficits presupuestales.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilita el botón mientras dura la petición HTTP y activa `spnCargandoBandeja`.
  * *Feedback Visual:* Icono de lupa y etiqueta "Mostrar Bandeja".
* **`tblSolicitudesQuiebreCapex` (Grilla de Datos):**
  * *Función Operativa:* Presenta las 25 columnas de detalle de cada obra en quiebre (Acciones, Gestor, Responsable, Gerencia, Promotor, Fecha Quiebre, Itemplan, Proyecto, Subproyecto, EECC, Solicitud, Transacción, Estado Solicitud, Motivo, Comentario, Costo Total, Último Costo, Costo Requerido, Monto Disponible SAP, PEP 1, PEP 2, Cesta, Orden de Compra, Usuario Quiebre, Fecha a Quiebre).
  * *Evento / Acción Disparadora:* Clic en cabeceras para ordenamiento, botones de acción en fila, paginador.
  * *Validación y Reglas Asociadas:* Muestra en color verde el saldo disponible SAP. Si la solicitud es de certificación y tiene motivos 103/114, resalta el icono de regularización de evidencias.
  * *Feedback Visual:* Paginador al pie, badges de estado para el tipo de transacción y tooltip en cada icono de acción.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb navegable (`Inicio > Administrativo > Quiebres Presupuestales CAPEX`), tarjeta superior de filtros (`pnlFiltrosQuiebreCapex`) y tarjeta central con la grilla paginada (`tblSolicitudesQuiebreCapex`).
* **Manejo de Estado Reactivo:** Formulario reactivo `frmFiltrosQuiebre` vinculado mediante Angular Signals para gestionar los valores de los selectores. Subscripción asíncrona a un servicio `QuiebresCapexService` que retorna observables tipados.
* **Flujo de Interacción:**
  1. El analista accede a la ruta `/administrativo/quiebres-capex`.
  2. El sistema valida token y claim B2B, poblando los selectores.
  3. El usuario puede pulsar directamente `btnMostrarBandeja` o filtrar por criterios específicos.
  4. La grilla carga las solicitudes en quiebre mostrando los saldos actualizados y habilitando las acciones contextuales por fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-037 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes en quiebre CAPEX sin filtros restrictivos
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:quiebres_capex:read" accede a la consola de quiebres
  Cuando pulsa sobre el botón "Mostrar Bandeja" sin seleccionar filtros
  Entonces el sistema consulta las obras con bandera de quiebre activa bajo modalidad CAPEX
  Y renderiza la grilla de resultados con las 25 columnas de detalle operativo
  Y muestra el saldo disponible de SAP resaltado en verde y calcula el costo requerido por solicitud
  Y despliega el mensaje de éxito "MSG-MAS-SUC-037"

@HU-MAS-037 @security @abac @b2b
Escenario: Restricción automática de filtro promotor para usuario con perfil exclusivo B2B
  Dado que el usuario autenticado posee el atributo de seguridad "VIEW_ONLY_B2B"
  Cuando se carga la interfaz de la bandeja de quiebres CAPEX
  Entonces el selector "cboFiltroPromotor" se fija automáticamente con el promotor B2B correspondiente
  Y queda bloqueado en modo solo lectura impidiendo la selección de proyectos residenciales o masivos

@HU-MAS-037 @negative @no_results
Escenario: Consulta de quiebres sin registros coincidentes
  Dado que el usuario aplica filtros por una Gerencia y Promotor que no registran obras en quiebre
  Cuando presiona "Mostrar Bandeja"
  Entonces el sistema retorna una lista vacía
  Y despliega en la grilla el mensaje "MSG-MAS-ERR-001" sin generar errores de interfaz

@HU-MAS-037 @security @unauthorized
Escenario: Intento de acceso sin permisos suficientes
  Dado que un usuario sin el rol ni el scope "mas_despliegue:quiebres_capex:read" intenta acceder a la ruta de quiebres CAPEX
  Cuando el enrutador de Angular o el backend procesa la solicitud
  Entonces el sistema bloquea el acceso con código HTTP 403 Forbidden
  Y redirige a la pantalla de acceso denegado mostrando el mensaje "MSG-MAS-QBR-002"
```
