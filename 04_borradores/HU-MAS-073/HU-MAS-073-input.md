---
id: "HU-MAS-073"
title: "Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMargenPep"
  permission_db_id: 323
  endpoint: "/getMargenPep"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-073`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-073` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar, filtrar por códigos PEP 1 o PEP 2, y auditar en una grilla interactiva las métricas financieras sincronizadas desde las transacciones WBS de SAP PS (Presupuesto, Real, Comprometido, Plan Restante, Disponible SAP, Saldo Proyectado, Margen de Maniobra y Categoría) (✅ Entregado)
* **Valor / Beneficio (Para):** Supervisar en tiempo real la disponibilidad y capacidad de gasto de los proyectos de inversión CAPEX en Más Despliegue, detectando desbalances financieros y previniendo la derivación no programada de cotizaciones hacia quiebres presupuestales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:margen_pep:read`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/margen-pep` protegida con `canActivate: [AuthGuard]` validando el scope `mas_despliegue:presupuesto:margen_pep:read`. Grilla reactiva paginada con semáforos de disponibilidad y botones modales contextuales.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/margen-pep` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:margen_pep:read')")`. Ejecuta consulta consolidada uniendo `pep1_margen` con las entidades de sincronización SAP (`sap_fija`, `sap_detalle`), calculando dinámicamente $\text{Saldo Proyectado} = \text{Disponible SAP} + \text{Margen}$. Responde HTTP 403 Forbidden ante ausencia de scope.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos de capitalización (**CAPEX**), los elementos PEP 1 constituyen la unidad financiera contenedora asignada por Telefónica en SAP PS. Las órdenes de compra emitidas consumen fondos de dicho PEP. Esta consola centraliza la visión financiera unificada entre los saldos reportados por SAP y los márgenes de maniobra configurados en HubLean.
* **Paso previo en la operación:** Sincronización batch o en línea de saldos WBS desde SAP PS y registro inicial de bolsas PEP (`HU-MAS-049`).
* **Paso posterior en la operación:** Asignación interactiva de margen de maniobra (`HU-MAS-074`) o tipificación operativa del margen (`HU-MAS-075`).
* **Premisas de Estado:** Elementos PEP 1 registrados en el catálogo de bolsas y vinculados a proyectos activos.
* 🚫 **Fuera de Alcance:**
  * Edición o ajuste del monto de margen de maniobra (atendido en `HU-MAS-074`).
  * Asignación de tipología de margen (atendido en `HU-MAS-075`).
  * Gestión de partidas operativas OPEX (gobernadas por líneas y combinatorias).
  * Modificación directa de saldos en SAP (responsabilidad del ERP corporativo).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `btn`, `tbl`, `spn`, `tst`, `bdg`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosMargenPep` | Panel Contenedor | **Sí** | Agrupa los campos de filtrado superior por códigos PEP. | Tarjeta superior estilizada con layout responsivo. | ✅ Entregado |
| `txtFiltroPep1` | Cuadro de Texto (MatInput) | **No** | Filtra por código de elemento PEP 1. Dispara `input`, `blur`. | Soporta búsqueda exacta o por prefijo alfanumérico WBS. | ✅ Entregado |
| `txtFiltroPep2` | Cuadro de Texto (MatInput) | **No** | Filtra por código de elemento PEP 2 secundario. Dispara `input`, `blur`. | Entrada alfanumérica opcional. | ✅ Entregado |
| `btnFiltrarMargenPep` | Botón de Acción Principal | **Sí** | Dispara la consulta filtrada hacia Genesis. Dispara `onClick`. | Activa spinner de carga y refresca los datos de `tblSaldosMargenPep`. | ✅ Entregado |
| `btnLimpiarFiltrosMargenPep` | Botón de Acción Secundaria | **No** | Restablece los campos de filtrado a su estado inicial. Dispara `onClick`. | Limpia textos y recarga el listado completo. | ✅ Entregado |
| `tblSaldosMargenPep` | Grilla de Datos (MatTable) | **Sí** | Despliega las métricas presupuestales y de margen por PEP. Dispara `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100), ordenamiento por cabeceras y resaltado de saldo. | ✅ Entregado |
| `lblItemNumeroPep` | Etiqueta en Fila | **Sí** | Número secuencial de fila en la grilla. | Secuencia numérica ascendente. | ✅ Entregado |
| `lblPep1` | Etiqueta en Fila | **Sí** | Código oficial del elemento PEP 1 SAP. | Formato destacado monospace. | ✅ Entregado |
| `lblPresupuestoSap` | Etiqueta Monetaria en Fila | **Sí** | Presupuesto asignado en SAP (`presupuesto`). | Moneda `S/ #,##0.00`; si es nulo muestra `"SIN PRESUPUESTO"`. | ✅ Entregado |
| `lblMontoRealSap` | Etiqueta Monetaria en Fila | **Sí** | Gasto devengado acumulado en SAP (`real`). | Moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoComprometidoSap` | Etiqueta Monetaria en Fila | **Sí** | Compromisos de gasto por OCs activas (`comprometido`). | Moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoPlanresSap` | Etiqueta Monetaria en Fila | **Sí** | Plan de orden restante en SAP (`planresord`). | Moneda `S/ #,##0.00`. | ✅ Entregado |
| `lblMontoDisponibleSap` | Etiqueta Monetaria en Fila | **Sí** | Saldo disponible neto en SAP WBS (`disponible`). | Moneda `S/ #,##0.00`; color condicional según umbral. | ✅ Entregado |
| `lblMontoTemporalProyectado` | Etiqueta Monetaria en Fila | **Sí** | Saldo proyectado incorporando margen (`monto_temporal`). | Moneda `S/ #,##0.00`; si es nulo muestra `"SIN SAP"`. | ✅ Entregado |
| `lblMontoMargenManiobra` | Etiqueta Monetaria en Fila | **Sí** | Holgura de margen autorizada en HubLean (`margen`). | Moneda `S/ #,##0.00`; si es nulo muestra `"SIN MARGEN ASIGNADO"`. | ✅ Entregado |
| `bdgTipoMargen` | Badge Semántico en Fila | **Sí** | Categoría operativa del margen PEP (`tipo`). | Badge azul (`ESTÁNDAR`), ámbar (`EXCEPCIÓN`), gris (`SIN TIPO`). | ✅ Entregado |
| `icnAccionAsignarMargen` | Icono Interactivo en Fila | **No** | Abre el modal `#modalAddMargen` para ajustar el monto. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `icnAccionTipoMargen` | Icono Interactivo en Fila | **No** | Abre el modal para tipificar la categoría de margen. Dispara `onClick`. | Visible para usuarios con permisos de escritura. | ✅ Entregado |
| `spnCargandoMargenPep` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona. | Spinner integrado sobre la grilla durante la petición HTTP. | ✅ Entregado |
| `tstNotificacionMargenPep` | Notificación Toast | **No** | Muestra mensajes flotantes informativos o de alerta. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Margen PEP y las estructuras WBS rigen exclusivamente para proyectos de inversión de capital (CAPEX). No aplican ni se vinculan a cuentas operativas OPEX. | Clasificación Presupuestaria |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Saldo Proyectado con Margen | El techo disponible de autorización para órdenes de compra en Más Despliegue se rige por: $\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen de Maniobra}$. Si el monto de una OC supera este techo, la transacción se bloquea y se desvía a Quiebre CAPEX. | Control Financiero Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | Las cotizaciones y atenciones de OC CAPEX contrastan el costo contra el saldo disponible proyectado del elemento PEP 1 antes de autorizar la transición de estado. | Consistencia Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Todo registro visualiza la fecha de última actualización y el usuario responsable en los metadatos de auditoría. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:margen_pep:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-073`  
  *Texto oficial:* `"Métricas presupuestales y saldos SAP consultados exitosamente. Se encontraron {total} registros."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-MAR-001`: `"Su sesión ha caducado, actualizar la página."`
  * `MSG-MAS-MAR-002`: `"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."`
  * `MSG-MAS-ERR-073`: `"No se encontraron registros de saldos SAP para los criterios de búsqueda especificados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosMargenPep` (Panel Contenedor):**
  * *Función Operativa:* Aloja los controles de búsqueda por PEP 1 y PEP 2 para delimitar la consulta.
  * *Evento / Acción Disparadora:* Carga de vista y ejecución de búsqueda.
  * *Feedback Visual:* Tarjeta con elevación y distribución alineada de controles.
* **`txtFiltroPep1` y `txtFiltroPep2` (Campos de Entrada):**
  * *Función Operativa:* Búsqueda por coincidencia alfanumérica en los códigos WBS.
  * *Evento / Acción Disparadora:* `input`, `blur`, tecla `Enter`.
  * *Feedback Visual:* Limpiador integrado de texto al escribir.
* **`tblSaldosMargenPep` (Grilla de Datos):**
  * *Función Operativa:* Despliega en 11 columnas la información consolidada:
    1. *NRO:* Contador secuencial.
    2. *PEP:* Código WBS principal.
    3. *PRESUPUESTO:* Monto asignado en SAP.
    4. *REAL:* Gasto devengado en SAP.
    5. *COMPROMETIDO:* Órdenes de compra vigentes.
    6. *PLANRES:* Plan de orden restante en SAP.
    7. *DISPONIBLE:* Saldo disponible en SAP.
    8. *DISP. PROYECTADO:* Saldo disponible + margen.
    9. *MARGEN:* Monto de holgura autorizado en HubLean.
    10. *TIPO:* Badge de categoría operativa.
    11. *ACCIÓN:* Iconos interactivos `icnAccionAsignarMargen` e `icnAccionTipoMargen`.
  * *Feedback Visual:* Semáforo en la columna de saldo proyectado (verde $> 15\%$, ámbar $\le 15\%$, rojo $\le 0$).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera institucional con breadcrumb (`Inicio > Presupuesto > Margen PEP y Saldos SAP`), panel de filtros horizontal y cuadrícula de datos paginada.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`saldosPep = signal<SaldoMargenPep[]>([])`), control de loading y paginador estándar.
* **Flujo de Interacción:**
  1. El analista accede a `/presupuesto/margen-pep`.
  2. El sistema valida el token JWT y scope RBAC, consultando el endpoint consolidado de saldos.
  3. La grilla se puebla con los elementos PEP 1 y sus métricas de SAP y HubLean.
  4. Para acotar la búsqueda, el usuario ingresa un código en `txtFiltroPep1` o `txtFiltroPep2` y pulsa "Filtrar".
  5. Para configurar o ajustar el monto de holgura de un PEP, hace clic en `icnAccionAsignarMargen` abriendo el modal de asignación (`HU-MAS-074`).
  6. Para cambiar la categoría de margen, pulsa `icnAccionTipoMargen` abriendo el modal de tipificación (`HU-MAS-075`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-073 @smoke @happy_path
Escenario: Consulta general exitosa de métricas financieras y saldos SAP por PEP
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:read" está autenticado
  Cuando accede a la ruta "/presupuesto/margen-pep"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblSaldosMargenPep" con los registros de saldos SAP y márgenes de maniobra
  Y muestra las columnas PEP, PRESUPUESTO, REAL, COMPROMETIDO, DISPONIBLE, DISP. PROYECTADO, MARGEN y TIPO
  Y emite la notificación oficial "MSG-MAS-SUC-073" con el recuento total de registros encontrados

@HU-MAS-073 @happy_path @filtering
Escenario: Filtrado de saldos por código PEP 1 específico
  Dado que el usuario se encuentra en la consola de Margen PEP
  Cuando ingresa "P-2026-001" en "txtFiltroPep1" y presiona "btnFiltrarMargenPep"
  Entonces el sistema realiza la búsqueda en el backend
  Y actualiza la grilla mostrando únicamente los registros cuyo código PEP 1 coincida con el criterio ingresado

@HU-MAS-073 @negative @security
Escenario: Bloqueo de acceso por sesión caducada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar o interactuar con la consola de Margen PEP
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login mostrando el mensaje oficial "MSG-MAS-MAR-001"

@HU-MAS-073 @negative @authorization
Escenario: Bloqueo de acceso por privilegios insuficientes
  Dado que un usuario autenticado no cuenta con el permiso o scope requerido
  Cuando intenta acceder a la ruta "/presupuesto/margen-pep"
  Entonces el sistema intercepta la petición respondiendo HTTP 403 Forbidden
  Y despliega el mensaje oficial "MSG-MAS-MAR-002"

@HU-MAS-073 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de saldos PEP
  Dado que el usuario ingresa un código PEP 1 inexistente en el filtro
  Cuando presiona "btnFiltrarMargenPep"
  Entonces la grilla se visualiza sin filas y muestra el mensaje informativo "MSG-MAS-ERR-073"
```
