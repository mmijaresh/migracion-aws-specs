---
id: "HU-MAS-065"
title: "Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFase"
  permission_db_id: 319
  endpoint: "/getLineaOpexFase"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-065`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-065` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por Línea OPEX y Fase Anual, y visualizar en una grilla interactiva el estado presupuestal de cada línea de gasto corriente, auditando los importes de Presupuesto Base, Monto Real ejecutado, Monto Proyectado y Saldo Disponible (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear en tiempo real la disponibilidad de fondos de gasto operativo para Más Despliegue, identificando líneas con riesgo de sobregiro o déficit para coordinar ampliaciones o rebalanceos presupuestales oportunos antes de la emisión de órdenes de compra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_fase:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/linea-opex/fases` protegida con `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:linea_fase:read`. Grilla reactiva con paginador y cálculo de alertas semánticas de saldo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/lineas-fases` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:read')")`. Retorna listado de `lineaopex_fase` con cálculo dinámico de $\text{Saldo Disponible} = \text{Presupuesto} - (\text{Monto Real} + \text{Monto Proyectado})$. Responde HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos operativos (**OPEX**) de Más Despliegue, los gastos se rigen por techos anualizados aprobados en el Plan Operativo de Telefónica. Esta consola constituye el tablero central de auditoría financiera donde GETEC supervisa el ritmo de consumo de fondos de contratos marco como SBE.
* **Paso previo en la operación:** Aprobación anual del presupuesto corporativo y parametrización de líneas OPEX maestras.
* **Paso posterior en la operación:** Asignación/ajuste unitario (`HU-MAS-066`), transferencia de fondos entre líneas deficitarias (`HU-MAS-067`) o carga masiva anual vía Excel (`HU-MAS-068`).
* **Premisas de Estado:** Registros en `lineaopex_fase` activos (`estado = 1`) asociados a fases anuales vigentes.
* 🚫 **Fuera de Alcance:**
  * Modificación o creación unitaria de techos (atendido en `HU-MAS-066`).
  * Transferencia y rebalanceo entre líneas (atendido en `HU-MAS-067`).
  * Carga masiva de presupuestos vía Excel (atendido en `HU-MAS-068`).
  * Presupuestos de inversión CAPEX (gobernados por Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `cbo`, `btn`, `tbl`, `icn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosLineaFase` | Panel Contenedor | **Sí** | Agrupa los filtros superiores y botones de acción modal. | Diseño tipo tarjeta superior con elevación y layout responsivo. | ✅ Entregado |
| `cboFiltroLineaOpex` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra presupuestos por Línea OPEX específica. Dispara `selectionChange`. | Catálogo de líneas OPEX activas; incluye buscador de texto. | ✅ Entregado |
| `cboFiltroFase` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por año fiscal o fase operativa. Dispara `selectionChange`. | Catálogo de fases anuales activas (`tabla fase`). | ✅ Entregado |
| `btnFiltrarPresupuestos` | Botón de Acción Principal | **Sí** | Dispara la búsqueda en base de datos. Dispara `onClick`. | Activa spinner y recarga la grilla de datos. | ✅ Entregado |
| `btnLimpiarFiltros` | Botón de Acción Secundaria | **No** | Restablece los filtros a su estado inicial. Dispara `onClick`. | Limpia los selectores y recarga el listado completo. | ✅ Entregado |
| `btnAbrirModalAsignacionPresupuesto` | Botón de Acción Modal | **No** | Abre el modal de alta/ajuste unitario `#modalAddPresupuesto`. Dispara `onClick`. | Visible para usuarios con permisos de escritura (`*hasPermission`). | ✅ Entregado |
| `btnAbrirModalTransferencia` | Botón de Acción Modal | **No** | Abre el modal de transferencias `#modalTransferencia`. Dispara `onClick`. | Visible para analistas autorizados a realizar movimientos de fondos. | ✅ Entregado |
| `btnAbrirModalCargaMasiva` | Botón de Acción Modal | **No** | Abre el modal de carga masiva `#modalImportFase`. Dispara `onClick`. | Visible para administradores de presupuesto. | ✅ Entregado |
| `tblPresupuestosLineaFase` | Grilla de Datos (MatTable) | **Sí** | Despliega los presupuestos y balances anuales por línea. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100), ordenamiento por cabeceras y resaltado de saldo. | ✅ Entregado |
| `lblLineaOpex` | Etiqueta en Fila | **Sí** | Nombre descriptivo de la Línea OPEX. | Tipografía destacada. | ✅ Entregado |
| `lblFase` | Etiqueta en Fila | **Sí** | Año de la fase presupuestal vinculada (ej. `2026`). | Formato numérico de cuatro dígitos. | ✅ Entregado |
| `lblPresupuestoBase` | Etiqueta Monetaria en Fila | **Sí** | Techo presupuestal base asignado a la línea y fase. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoReal` | Etiqueta Monetaria en Fila | **Sí** | Monto acumulado ejecutado y liquidado en SAP. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoProyectado` | Etiqueta Monetaria en Fila | **Sí** | Monto comprometido en órdenes de compra pendientes. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoDisponible` | Etiqueta Monetaria en Fila | **Sí** | Saldo disponible remanente para nuevas compras. | Resaltado en verde si $> 20\%$; ámbar si $\le 20\%$; rojo si $\le 0$ (agotado). | ✅ Entregado |
| `icnAccionEditarPresupuesto` | Icono Interactivo en Fila | **No** | Abre el modal para modificar el presupuesto de la fila. Dispara `onClick`. | Visible para usuarios con permisos de ajuste presupuestal. | ✅ Entregado |
| `spnCargandoPresupuestos` | Indicador de Progreso | **No** | Informa la carga asíncrona de datos desde el backend. | Spinner integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionPresupuestos` | Notificación Toast | **No** | Emite notificaciones informativas o alertas en pantalla. | Despliegue temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La Línea OPEX por Fase aplica exclusivamente para gasto operativo corriente. Los techos se fijan por año fiscal y no admiten mezcla con fondos CAPEX. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal OPEX | El saldo disponible por línea y fase ($\text{Presupuesto} - [\text{Real} + \text{Proyectado}]$) condiciona el cupo máximo para autorizar cotizaciones de obras. Si el saldo es menor al monto cotizado, el sistema bloquea la aprobación de la obra. | Control Financiero Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo balance visualiza la trazabilidad de actualizaciones de presupuesto con usuario y fecha de modificación. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:presupuesto:linea_fase:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-065`  
  *Texto oficial:* `"Presupuestos de Líneas OPEX por Fase consultados exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-LNF-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-ERR-065`: `"No se encontraron presupuestos OPEX para los criterios de búsqueda especificados."`
  * `MSG-MAS-SEC-002`: `"Acceso denegado: no cuenta con privilegios para consultar presupuestos de líneas OPEX."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosLineaFase` (Panel Contenedor):**
  * *Función Operativa:* Agrupa la barra de filtrado superior para delimitar el universo de líneas a consultar.
  * *Evento / Acción Disparadora:* Carga de vista y acciones de filtrado.
  * *Feedback Visual:* Tarjeta elevada con cabecera y botones de acción modal destacados.
* **`cboFiltroLineaOpex` y `cboFiltroFase` (Selectores Desplegables):**
  * *Función Operativa:* Filtran los registros de la grilla por línea operativa y año fiscal.
  * *Evento / Acción Disparadora:* `selectionChange`.
  * *Feedback Visual:* Poblado reactivo de opciones con autocompletado de texto.
* **`btnFiltrarPresupuestos` (Botón de Acción):**
  * *Función Operativa:* Transmite los parámetros de búsqueda hacia el backend Genesis.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Deshabilita temporalmente el botón y activa `spnCargandoPresupuestos`.
* **`tblPresupuestosLineaFase` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 7 columnas el balance financiero por línea:
    1. *Línea OPEX:* Nombre descriptivo.
    2. *Fase:* Año operativo.
    3. *Presupuesto Base:* Techo formal autorizado.
    4. *Real:* Monto liquidado.
    5. *Proyectado:* Monto comprometido en OC pendientes.
    6. *Disponible:* Saldo neto remanente.
    7. *Acción:* Icono para modificar presupuesto (`icnAccionEditarPresupuesto`).
  * *Feedback Visual:* Semáforo de color condicional en la columna de saldo disponible (verde, ámbar, rojo).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Encabezado con breadcrumb institucional (`Inicio > Presupuesto > Línea OPEX por Fase`), barra superior con botones para asignación unitaria, transferencia presupuestal y carga masiva, panel de filtros y cuadrícula de datos paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals para almacenar la lista de presupuestos (`presupuestos = signal<LineaOpexFase[]>([])`), total de registros y estados de carga.
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/linea-opex/fases`.
  2. El sistema valida el token JWT y scope RBAC. Si es válido, carga automáticamente los presupuestos de la fase anual activa.
  3. El usuario puede filtrar por Línea OPEX o Fase y pulsar `btnFiltrarPresupuestos`.
  4. La grilla se actualiza y despliega el contador de registros encontrados (`MSG-MAS-SUC-065`).
  5. Desde la barra de herramientas, el usuario puede invocar el modal de asignación (`HU-MAS-066`), transferencia (`HU-MAS-067`) o carga masiva (`HU-MAS-068`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-065 @smoke @happy_path
Escenario: Consulta general exitosa de presupuestos de Líneas OPEX por Fase
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex/fases"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblPresupuestosLineaFase" con los presupuestos anualizados
  Y muestra las columnas LÍNEA OPEX, FASE, PRESUPUESTO, REAL, PROYECTADO, DISPONIBLE y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-065" con el recuento total de registros

@HU-MAS-065 @happy_path @filtering
Escenario: Filtrado de presupuestos por Fase anual activa
  Dado que el usuario se encuentra en la consola de presupuestos OPEX
  Cuando selecciona la fase "2026" en "cboFiltroFase" y presiona "btnFiltrarPresupuestos"
  Entonces el sistema consulta al backend con el parámetro seleccionado
  Y actualiza la grilla mostrando únicamente las líneas presupuestarias de la fase 2026

@HU-MAS-065 @negative @security
Escenario: Bloqueo de acceso por sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta interactuar con la consola de presupuestos
  Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-LNF-001"

@HU-MAS-065 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en la matriz
  Dado que el usuario selecciona una combinación de filtros sin presupuestos configurados
  Cuando presiona "btnFiltrarPresupuestos"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-065"
```
