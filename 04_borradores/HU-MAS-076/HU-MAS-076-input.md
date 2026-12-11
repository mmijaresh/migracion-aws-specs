---
id: "HU-MAS-076"
title: "Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/pep_disponibles.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mPepOrigen"
  permission_db_id: 319
  endpoint: "/mPepOrigen"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-076`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-076` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla interactiva el inventario completo de elementos PEP 1 originados en el módulo Project System (PS) de SAP WBS, auditando su origen presupuestal, montos iniciales, montos temporales y estado de situación operativa (✅ Entregado)
* **Valor / Beneficio (Para):** Verificar con total transparencia técnica y financiera la existencia y disponibilidad de fondos de inversión CAPEX en Más Despliegue antes de proceder a su parametrización en bolsas presupuestales o vinculación a proyectos de obra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:pep_origen:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/pep-disponibles` con `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:pep_origen:read`. Grilla paginada con semáforos condicionales según el estado de situación y saldos.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/pep-origen` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:pep_origen:read')")`. Consulta el dataset de `sap_detalle` / servicios WBS de SAP, retornando `origen`, `pep1`, `monto_inicial`, `monto_temporal` y `situacion`. Responde HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Antes de que un elemento PEP 1 pueda ser seleccionado y configurado como Bolsa PEP en HubLean, Finanzas y el Gestor de Despliegue deben validar su proveniencia y situación contable en SAP PS. Esta consola constituye la ventana de inspección primaria del inventario WBS sincronizado.
* **Paso previo en la operación:** Sincronización batch o interfaz de estructuras WBS desde SAP ERP.
* **Paso posterior en la operación:** Búsqueda reactiva focalizada (`HU-MAS-077`), registro y asignación en Bolsa PEP (`HU-MAS-050`) o configuración de margen de maniobra (`HU-MAS-074`).
* **Premisas de Estado:** Elementos PEP sincronizados en base de datos (`sap_detalle`).
* 🚫 **Fuera de Alcance:**
  * Búsqueda asíncrona reactiva en tiempo real (atendido en `HU-MAS-077`).
  * Creación y asignación de bolsas PEP (atendido en `HU-MAS-049` a `HU-MAS-052`).
  * Modificación de importes directamente en SAP ERP.
  * Presupuestos de gasto corriente OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `spn`, `tst`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosPepOrigen` | Panel Contenedor | **Sí** | Agrupa los filtros superiores y barra de búsqueda. | Tarjeta superior estilizada con layout responsivo. | ✅ Entregado |
| `cboFiltroOrigenPep` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por fuente u origen presupuestal del PEP. Dispara `selectionChange`. | Lista de orígenes reportados en SAP; opción "Todos". | ✅ Entregado |
| `cboFiltroSituacionPep` | Selector Desplegable (Select2 / MatSelect) | **No** | Filtra por situación operativa (`LIBERADO`, `BLOQUEADO`, `CERRADO`). Dispara `selectionChange`. | Selección predeterminada en "Todos". | ✅ Entregado |
| `btnFiltrarPepOrigen` | Botón de Acción Principal | **Sí** | Ejecuta la consulta filtrada en base de datos. Dispara `onClick`. | Activa spinner de carga y refresca los datos de `tblPepsOrigen`. | ✅ Entregado |
| `btnLimpiarFiltrosPepOrigen` | Botón de Acción Secundaria | **No** | Restablece los filtros a su estado inicial. Dispara `onClick`. | Limpia selectores y recarga el listado completo. | ✅ Entregado |
| `tblPepsOrigen` | Grilla de Datos (MatTable) | **Sí** | Despliega los elementos PEP disponibles originados en SAP. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100 registros), con ordenamiento y badges semánticos. | ✅ Entregado |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número ordinal secuencial de fila en la grilla. | Conteo correlativo ascendente. | ✅ Entregado |
| `lblOrigenPep` | Etiqueta en Fila | **Sí** | Origen presupuestal registrado en SAP (ej. `NACIONAL`, `REGIONAL`). | Texto descriptivo. | ✅ Entregado |
| `lblPep1` | Etiqueta en Fila | **Sí** | Código oficial del elemento PEP 1 WBS. | Tipografía destacada monospace (ej. `P-2026-001-01`). | ✅ Entregado |
| `lblMontoInicialSap` | Etiqueta Monetaria en Fila | **Sí** | Techo inicial asignado en SAP ERP al crearse el PEP. | Formato moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoTemporalSap` | Etiqueta Monetaria en Fila | **Sí** | Saldo temporal o remanente disponible en SAP. | Formato moneda `S/ #,##0.00`; color condicional según saldo. | ✅ Entregado |
| `bdgSituacionPep` | Badge Semántico en Fila | **Sí** | Indicador de la situación operativa del PEP reportada por SAP. | Verde (`LIBERADO`), rojo (`BLOQUEADO`), gris (`CERRADO`). | ✅ Entregado |
| `spnCargandoPepOrigen` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona de datos. | Spinner integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionPepOrigen` | Notificación Toast | **No** | Feedback visual informativo tras la carga de datos. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Los elementos PEP 1 visualizados representan estructuras WBS de capitalización CAPEX. Quedan excluidos de imputaciones operativas corrientes. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Un elemento PEP 1 solo es susceptible de ser asignado a una Bolsa PEP si su estado de situación es `LIBERADO` y su `Monto Temporal` es $> 0$. | Regla Financiera Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | El inventario de PEPs refleja la disponibilidad contable sincronizada desde SAP ERP para el direccionamiento presupuestal de compras. | Consistencia Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Todo acceso y consulta al inventario WBS queda registrado con usuario y timestamp en la bitácora de auditoría. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:pep_origen:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-076`  
  *Texto oficial:* `"Inventario de PEPs origen SAP consultado exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-POR-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-POR-002`: `"Error al consultar los PEPs disponibles en el sistema."`
  * `MSG-MAS-ERR-076`: `"No se encontraron elementos PEP origen para los criterios especificados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosPepOrigen` (Panel Contenedor):**
  * *Función Operativa:* Aloja los selectores de origen y situación para segmentar los PEPs a consultar.
  * *Feedback Visual:* Tarjeta elevada con cabecera y disposición responsiva.
* **`cboFiltroOrigenPep` y `cboFiltroSituacionPep` (Selectores Desplegables):**
  * *Función Operativa:* Permiten delimitar los elementos PEP por fuente presupuestal y estado operativo en SAP.
  * *Evento / Acción Disparadora:* `selectionChange`.
* **`tblPepsOrigen` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 6 columnas el catálogo de PEPs disponibles:
    1. *NRO:* Contador ordinal.
    2. *ORIGEN:* Origen presupuestal.
    3. *PEP 1:* Código WBS oficial.
    4. *MONTO INICIAL:* Asignación presupuestal base.
    5. *MONTO TEMPORAL:* Saldo remanente disponible.
    6. *SITUACIÓN:* Badge de estado operativo reportado por SAP.
  * *Feedback Visual:* Resaltado de fila al pasar el cursor y semáforo en monto temporal (verde $> 0$, rojo $\le 0$).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con breadcrumb (`Inicio > Presupuesto > PEPs Disponibles SAP WBS`), barra de filtros horizontal y grilla de datos paginada con controles Material.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`pepsOrigen = signal<PepOrigen[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El gestor o analista accede a la ruta `/presupuesto/pep-disponibles`.
  2. El sistema valida el token JWT y scope RBAC, consultando el endpoint GET.
  3. La grilla se puebla con los registros de `sap_detalle`.
  4. El usuario puede filtrar por origen o situación y pulsar `btnFiltrarPepOrigen`.
  5. Si desea localizar un PEP específico por código, utiliza la herramienta de búsqueda reactiva (`HU-MAS-077`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-076 @smoke @happy_path
Escenario: Consulta general exitosa del inventario de PEPs origen SAP
  Dado que el usuario con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_origen:read" está autenticado
  Cuando accede a la ruta "/presupuesto/pep-disponibles"
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblPepsOrigen" con el inventario de elementos PEP disponibles
  Y muestra las columnas NRO, ORIGEN, PEP 1, MONTO INICIAL, MONTO TEMPORAL y SITUACIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-076" con el total de registros recuperados

@HU-MAS-076 @happy_path @filtering
Escenario: Filtrado de elementos PEP por situación operativa liberada
  Dado que el usuario se encuentra en la consola de PEPs disponibles
  Cuando selecciona la opción "LIBERADO" en "cboFiltroSituacionPep" y presiona "btnFiltrarPepOrigen"
  Entonces el sistema consulta al backend con dicho parámetro
  Y actualiza la grilla mostrando únicamente los elementos PEP cuyo estado de situación sea LIBERADO

@HU-MAS-076 @negative @security
Escenario: Bloqueo de acceso a usuario con sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar o interactuar con la consola de PEPs disponibles
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-MAS-POR-001"

@HU-MAS-076 @negative @error_backend
Escenario: Gestión de falla en servicio de sincronización WBS
  Dado que ocurre una indisponibilidad temporal en la base de datos o servicio SAP
  Cuando el usuario intenta consultar los PEPs disponibles
  Entonces el sistema intercepta la excepción respondiendo HTTP 500 Internal Server Error
  Y despliega la alerta oficial en pantalla "MSG-MAS-POR-002"

@HU-MAS-076 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en el inventario PEP
  Dado que el usuario selecciona una combinación de filtros sin elementos registrados
  Cuando presiona "btnFiltrarPepOrigen"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-076"
```
