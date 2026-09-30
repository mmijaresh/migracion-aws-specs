---
flow_id: "FLUJO-HUB-004"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Dashboard Gestion OC"
route: "getDashboardVarios"
applicable_business_rules:
  - RN-FIJ-006
  - RN-FIJ-007
  - RN-GLO-001
participants:
  - "Gestor de Órdenes de Compra / EECC"
  - "Sistema PlanObra HubLean"
parent_flow: "../flujo_solicitud_oc_atencion_global.md"
child_flows: []

child_stories:
  - "HU-FIJ-076"
---

# Especificación de Flujo de Proceso: Dashboard Gestión OC

## 1. Objetivo y Alcance

### 1.1 Objetivo
Tablero de monitoreo, conciliación presupuestal y auditoría de Solicitudes de Orden de Compra (OC) por Itemplan, Cesta Contable y SolPed SAP. Este flujo actúa como la consola de supervisión del flujo global `flujo_solicitud_oc_atencion_global.md`.

### 1.2 Alcance
Aplica al monitoreo de solicitudes de OC registradas en HubLean / PlanObra, permitiendo la trazabilidad de montos autorizados vs atendidos en SAP, conciliación de reportes `reporteDashBoardvsReporteOC` y exportación consolidada en Excel (`getDetalleRepoteExcelDashboardOc`).

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Gestor de Órdenes de Compra / EECC** | Responsable (R) / Aprobador (A) | Monitorea el estado de las solicitudes de OC y descarga reportes de conciliación. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la asignación de presupuestos y número de Cesta/SolPed SAP. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa consultas en tiempo real y calcula métricas financieras del dashboard. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Dashboard Gestion OC
```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Dashboard de GESTION OC"] --> B["Carga de Indicadores KPI y Grilla Consola"]
    B --> C{"¿Filtro o Consulta Solicitada por Analista de Órdenes de Compra?"}
    C -- "Seleccionar Rangos de Fecha / EECC" --> D1["Aplicar Filtros Globales de Visualización"]
    C -- "Drill-down en Indicador KPI" --> D2["Desplegar Detalle de Registros por Estado"]
    C -- "Exportar Matriz Consolidada" --> D3["Ejecutar Exportación a Excel de Indicadores"]
    
    D1 --> E1["Recargar Gráficos y Tablas Consola en Tiempo Real"]
    D2 --> E2["Visualizar Modal de Inspección Detallada"]
    D3 --> F["🟢 Descarga Finalizada de Indicadores GESTION OC"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbProyecto` | Desplegable de Selección (Select2) | Seleccionador de Proyecto | Filtra y delimita los registros según la opción seleccionada. |
| `cmbGerencia` | Desplegable de Selección (Select2) | Seleccionador de Gerencia | Filtra y delimita los registros según la opción seleccionada. |
| `fechaInicio` | Campo de Entrada | Ingreso de fechaInicio | Permite ingresar o capturar información física requerida para el proceso. |
| `fechaFin` | Campo de Entrada | Ingreso de fechaFin | Permite ingresar o capturar información física requerida para el proceso. |
| `menu_open` | Campo de Entrada | Ingreso de menu_open | Permite ingresar o capturar información física requerida para el proceso. |
| `btnFiltro` | Botón de Acción | Acción btnFiltro | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `modalDetalleCapexFija` | Formulario Modal | Ventana Emergent `modalDetalleCapexFija` | Formulario emergente para registro, modificación o parametrización de datos. |

### 3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `id_registro` | ID / Código Correlativo | Alfanumérico | Identificador único del registro procesado. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `alert_confirm` | Notificación Notificación de Alerta | ¿Está seguro de procesar la solicitud? | Confirma la ejecución de transacciones operacionales. |
| `alert_success` | Alerta Toastr / Modal | Operación realizada con éxito | Notifica la culminación correcta del proceso. |
| `alert_error` | Notificación de Error | Inconsistencia en los datos ingresados | Informa sobre errores de validación o fallos de conexión. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-007` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-008` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

### 3.5 Estructura de Campos Exportados (Conciliación Dashboard vs Reporte OC)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `Código Solicitud OC` | Alfanumérico | Código correlativo de la solicitud de Orden de Compra (`codigo_solicitud`). |
| 2 | `Itemplan / Obra` | Alfanumérico | Identificador único de la obra o proyecto Fija. |
| 3 | `Cesta Contable` | Alfanumérico | Agrupador contable asignado a la solicitud en SAP. |
| 4 | `SolPed SAP` | Alfanumérico | Número de Solicitud de Pedido generada en SAP. |
| 5 | `Monto Solicitado (S/)` | Moneda | Importe financiero solicitado para emisión de OC. |
| 6 | `Monto Atendido SAP (S/)` | Moneda | Importe efectivamente procesado y certificado en SAP. |
| 7 | `Estado Solicitud` | Estado | Condición del trámite (SOLICITADO, APROBADO, ATENDIDO SAP, CANCELADO). |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_dashboardPresupuestal.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga Visual de Consola Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-006` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-FIJ-007` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-001` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_hublean_dashboardPresupuestal.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_hublean_presupuestal_dashnoard.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils.php`, `application/models/mf_incidencias/m_gestion_incidencias.php`, `application/models/mf_hublean_presupuestal/M_hublean_DashboardPresupuestal.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getTipoIncidentes`, `m_gestion_incidencias->getModulos`, `m_gestion_incidencias->getAllEstadosIncidente`, `session->userdata`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `lib_utils->getHTMLMenuHublean`, `session->userdata`, `M_hublean_DashboardPresupuestal->getDataTotalCapex`, `M_hublean_DashboardPresupuestal->getMod_Fija_IPMadre`, `M_hublean_DashboardPresupuestal->getMOD_FIJA_IPHIJO`, `M_hublean_DashboardPresupuestal->getMOD_MAS_DESPLIEGUES`, `M_hublean_DashboardPresupuestal->getmOD_VALERESERVA`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `isUsuarioResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `isUsuarioResponsable` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaCapexDashBoard($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $flg_tipo_capex_opex, $idGerencia)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaCapexDashBoard` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadre`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaOpexDashBoard($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $flg_tipo_capex_opex, $idGerencia)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaOpexDashBoard` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadre`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLTipoTransaccion($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $idGerencia)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLTipoTransaccion` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadre`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaMasDespliegueCapex($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $flg_tipo_capex_opex, $idGerencia)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaMasDespliegueCapex` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadreMasDespliegue`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaMasDespliegueOpex($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $flg_tipo_capex_opex, $idGerencia)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaMasDespliegueOpex` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadreMasDespliegue`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLTipoTransaccionMasDespliegue($fechaCreacionIn, $fechaCreacionFin, $array_proyecto)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLTipoTransaccionMasDespliegue` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboarOcPadreMasDespliegue`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `filtrarTablaOrdenCompra()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `filtrarTablaOrdenCompra` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** `cmbProyecto`, `fechaInicio`, `fechaFin`, `idGerencia`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleCapaFijaCapex()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleCapaFijaCapex` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** `fechaInicio`, `flg_opex`, `tipo_bandeja`, `idGerencia`, `cmbProyecto`, `fechaFin`, `tipo_solicitud`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaCapexMasDesp()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaCapexMasDesp` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** `fechaInicio`, `flg_opex`, `tipo_bandeja`, `idGerencia`, `cmbProyecto`, `fechaFin`, `tipo_solicitud`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaDetalleCapexFija($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $idGerencia, $tipo_solicitud, $tipo_bandeja, $flg_opex)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaDetalleCapexFija` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDetalleCapexFija`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaDetalleCapexMasDesp($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $idGerencia, $tipo_solicitud, $tipo_bandeja, $flg_opex)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaDetalleCapexMasDesp` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDetalleMasDesp`, `M_hublean_DashboardPresupuestal->getDataCodigoUnicoSAM`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleMasDesOpex()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleMasDesOpex` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** `fechaInicio`, `flg_opex`, `tipo_bandeja`, `idGerencia`, `cmbProyecto`, `fechaFin`, `tipo_solicitud`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaDetalleOpexMasDesp($fechaCreacionIn, $fechaCreacionFin, $array_proyecto, $idGerencia, $tipo_solicitud, $tipo_bandeja, $flg_opex)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaDetalleOpexMasDesp` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDetalleMasDesp`, `M_hublean_DashboardPresupuestal->getDataCodigoUnicoSAM`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaCapexFijaRefresh()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaCapexFijaRefresh` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaOpexFijaRefresh()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaOpexFijaRefresh` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->updateLineaOpex`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaCapexMasDespliegueRefresh()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaCapexMasDespliegueRefresh` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaOpexMasDespliegueRefresh()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaOpexMasDespliegueRefresh` dentro del controlador de Dashboard Gestion OC.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-076`**: Tablero de Gestión de Órdenes de Compra HubLean (Estado: Draft)
