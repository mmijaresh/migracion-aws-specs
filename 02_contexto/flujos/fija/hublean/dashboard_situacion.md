---
flow_id: "FLUJO-HUB-002"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Dashboard Control de Obras"
route: "getDashBoardSituacion"
applicable_business_rules:
  - RN-FIJ-003
  - RN-FIJ-004
  - RN-GLO-002
participants:
  - "Jefe de Despliegue / Gerente de Obras"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-078"
---

# Especificación de Flujo de Proceso: Dashboard Control de Obras

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Dashboard Control de Obras (`getDashBoardSituacion`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_dashboard_situacion.php` hasta la ejecución de transacciones en el controlador `C_dashboard_situacion.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Jefe de Despliegue / Gerente de Obras** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Dashboard Control de Obras
```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Dashboard de SITUACION"] --> B["Carga de Indicadores KPI y Grilla Consola"]
    B --> C{"¿Criterio de Monitoreo de Obras Fija / Despliegue?"}
    C -- "Seleccionar Rangos de Fecha / EECC" --> D1["Aplicar Filtros Globales de Visualización"]
    C -- "Drill-down en Indicador KPI" --> D2["Desplegar Detalle de Registros por Estado"]
    C -- "Exportar Matriz Consolidada" --> D3["Ejecutar Exportación a Excel de Indicadores"]
    
    D1 --> E1["Recargar Gráficos y Tablas Consola en Tiempo Real"]
    D2 --> E2["Visualizar Modal de Inspección Detallada"]
    D3 --> F["🟢 Descarga Finalizada de Indicadores SITUACION"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#situacionobra-tab` | Pestaña Nav-Tab | SITUACION DE OBRAS | Activa la vista de distribución de obras por estado de ejecución (`#situacionobra`). |
| `#obraquiebre-tab` | Pestaña Nav-Tab | OBRAS CON QUIEBRE | Activa la vista de análisis de obras detenidas por quiebre operativo (`#obraquiebre`). |
| `#collapseOne` | Panel Acordeón | SITUACION FIJA | Muestra la matriz resumida de obras Red Fija por estado de avance (`data-origen=1`). |
| `#collapseTwo` | Panel Acordeón | SITUACION +DESPLIEGUE | Muestra la matriz resumida de obras +Despliegue/Móvil por estado (`data-origen=2`). |
| `#collapseThree` | Panel Acordeón | QUIEBRES FIJA | Muestra la matriz de quiebres clasificados para Red Fija (`data-origen=3`). |
| `#collapseFour` | Panel Acordeón | QUIEBRES +DESPLIEGUE | Muestra la matriz de quiebres clasificados para Red +Despliegue (`data-origen=4`). |
| `#mdlFiltrar` | Formulario Modal | FILTRAR REPORTE | Modal interactivo de consulta multicriterio para segmentar el dashboard. |
| `#cmbGerencia` | Desplegable Múltiple | Gerencia | Filtra obras por las gerencias seleccionadas. |
| `grupoRadioTipoFiltro` | Botones Radio | Proveedor / Promotor / Rango | Selecciona el eje de agrupación principal del reporte. |
| `#cmbEECC` | Desplegable Múltiple | Proveedor (EECC) | Filtra obras por Empresa Colaboradora (contrata externa). |
| `#cmbPromotor` | Desplegable Múltiple | Promotor | Filtra obras por gestor promotor asignado. |
| `#cmbTipoPresupuesto` | Desplegable Múltiple | Tipo de Presupuesto | Segmenta entre presupuestos `CAPEX` y `OPEX`. |
| `#cmbTipoOC` | Desplegable Múltiple | Tiene OC? | Filtra obras con Orden de Compra emitida (`SI` / `NO`). |
| `#cmbTipoObra` | Desplegable Múltiple | Seleccione Tipo de Obra | Segmenta entre obras `FIJA` e `IP MADRE`. |
| `#cmbTipoSolicitud` | Desplegable Múltiple | Tipo de Solicitud | Filtra por tipo de trámite OC (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION OC`). |

### 3.2 Campos y Datos de Negocio (Matrices de Control en Pantalla)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `gerencia` | Gerencia | Texto | Gerencia operativa responsable del conjunto de obras. |
| `eecc` | EECC / Proveedor | Texto | Empresa colaboradora asignada a la ejecución física. |
| `diseno` | En Diseño | Entero | Cantidad de obras en fase de diseño técnico. |
| `licencia` | En Licencia | Entero | Cantidad de obras en tramitación de permisos municipales/entidades. |
| `en_ejecucion` | En Ejecución | Entero | Cantidad de obras con despliegue de planta externa activo. |
| `terminado` | Terminado | Entero | Cantidad de obras con construcción física concluida. |
| `pre_certificado` | Pre-Certificado | Entero | Cantidad de obras pendientes de emisión/atención de OC. |
| `total_obras` | Total Obras | Entero | Sumatoria total de obras asignadas por grupo. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr.info` | Notificación Toastr | Aplicando filtros al reporte | Notifica al usuario la recarga de datos en segundo plano. |
| `toastr.error` | Notificación Toastr | No se encontraron datos para los filtros seleccionados | Informa sobre búsquedas sin registros coincidentes. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-SIT-001` | Intento de filtrar sin seleccionar gerencias ni tipo | Exigir la selección de al menos un parámetro de filtro | `"Seleccione un filtro"` |
| `ESC-SIT-002` | Expiración de sesión durante navegación de acordeón | Redirigir a inicio de sesión por seguridad | `"Sesión expirada"` |

### 3.5 Estructura de Campos Exportados (Excel Consolidado `excelSituacionObra`)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `Itemplan` | Alfanumérico | Identificador único de la obra de Red Fija o +Despliegue. |
| 2 | `Subproyecto` | Texto | Nombre de la tipificación del proyecto asignado. |
| 3 | `Gerencia` | Texto | Gerencia responsable de la supervisión de la obra. |
| 4 | `EECC / Contrata` | Texto | Empresa Colaboradora ejecutora. |
| 5 | `Estado Obra` | Estado | Etapa actual en el ciclo de vida (EN EJECUCIÓN, TERMINADO, LIQUIDADO). |
| 6 | `Motivo Quiebre` | Texto | Causa o código de quiebre si la obra se encuentra bloqueada. |
| 7 | `Monto Presupuestado (S/)` | Moneda | Importe autorizado para la ejecución de la obra. |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_dashboard_situacion.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga Visual de Consola Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-003` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-FIJ-004` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-002` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_dashboard_situacion.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_dashboard_situacion.php`
- **Modelos SQL Asociados:** `application/models/mf_hublean_presupuestal/M_hublean_DashboardPresupuestal.php`, `application/models/mf_hublean_presupuestal/m_reporte_situacion_fija.php`, `application/models/mf_hublean_presupuestal/m_reporte_situacion_movil.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `isUsuarioResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `isUsuarioResponsable` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `armarMenu($listaPermisos)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `armarMenu` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaSituacion($flg_mostrar, $gerencia, $eecc, $tipo_presupuesto, $tiene_oc, $promotor, $flgTipo = 1, $tipoObra)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaSituacion` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `M_hublean_DashboardPresupuestal->getDashboardSituacion`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `filtrarTablaSituacionFija()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `filtrarTablaSituacionFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getArrayToReporteSituacion()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getArrayToReporteSituacion` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDataSituacionFija($arrayGerencia,
		$arrayProveedor,
		$arrayTipoPresupuesto,
		$arrayTipoOC,
		$arrayPromotor,
		$arrayTipoSolicitud,
		$arrayTipoObra,
		$quiebres)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDataSituacionFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDetalleSituacionFija`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDataSituacionDespliegue($arrayProveedor, $arrayTipoPlanta, $arrayCapa, $arrayTipoPresupuesto, $arrayTipoMoneda, $arrayTipoSolicitud, $quiebres, $arrayPromotorMovil)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDataSituacionDespliegue` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDetalleSituacionMovil`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `validarUsuario()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `validarUsuario` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `obtenerDatosReporte()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `obtenerDatosReporte` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `crearArchivoExcel($columnas, $listaReporte)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `crearArchivoExcel` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `obra20->setTituloSheet`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `crearArchivoCsv($columnas, $listaReporte)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `crearArchivoCsv` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleSituacionFija()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleSituacionFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleSituacionFijaCsv()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleSituacionFijaCsv` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaQuiebreFija($flg_mostrar, $gerencia, $eecc, $tipo_presupuesto, $tiene_oc, $promotor, $tipoSolicitud, $flgTipo = 1, $tipoObra)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaQuiebreFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboardQuiebre`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getRangosQuiebre()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getRangosQuiebre` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaSituacionMovil($flg_mostrar, $eecc, $tipo_planta, $capa, $tipo_presupuesto, $moneda, $flgTipo = 1, $promotor)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaSituacionMovil` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboardSituacionMovil`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleSituacionMovil()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleSituacionMovil` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `obra20->setTituloSheet`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleSituacionMovilCsv()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleSituacionMovilCsv` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTablaQuiebreMovil($flg_mostrar, $eecc, $tipo_planta, $capa, $tipo_presupuesto, $moneda, $tipoSolicitud, $flgTipo = 1, $promotor)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTablaQuiebreMovil` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboardQuiebreMovil`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `generarReporteSituacionFija()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `generarReporteSituacionFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `db->trans_begin`, `m_reporte_situacion_fija->llenarTablaReporteCapex`, `m_reporte_situacion_fija->updateUltimaSolOcCapex`, `m_reporte_situacion_fija->updateUltimaSolOcOpex`, `m_reporte_situacion_fija->insertMadreTablaReporteCapex`, `m_reporte_situacion_fija->updateUltimaSolOcCapexMadre`, `m_reporte_situacion_fija->updateQuiebreReporte`, `m_reporte_situacion_fija->updateTieneOcReporte`, `m_reporte_situacion_fija->updateTieneSolOcReporte`, `m_reporte_situacion_fija->updateDisponibleProyectadoReporte`, `m_reporte_situacion_fija->updateUltimaSolEdicCerti`, `m_reporte_situacion_fija->updateQuiebreRobotCapex`, `m_reporte_situacion_fija->updateQuiebreRobotOpex`, `m_reporte_situacion_fija->updateCodigoCertificacion`, `m_reporte_situacion_fija->updateTieneOcCapex`, `m_reporte_situacion_fija->updateTieneOcOpex`, `m_reporte_situacion_fija->updateDisponibleProyectadoCapex`, `m_reporte_situacion_fija->updateSituacion0`, `m_reporte_situacion_fija->updateSituacion1`, `m_reporte_situacion_fija->updateUltimaSolEdicCerti`, `m_reporte_situacion_fija->updateSituacionTerminado`, `m_reporte_situacion_fija->updateSituacionEnCertificacion`, `m_reporte_situacion_fija->updateSituacion10_11`, `m_reporte_situacion_fija->updateSituacionGrupo1`, `m_reporte_situacion_fija->updateSituacionGrupo2`, `m_reporte_situacion_fija->updateSituacionGrupo3`, `m_reporte_situacion_fija->updateSituacionGrupo4`, `m_reporte_situacion_fija->updateSituacionGrupo5`, `m_reporte_situacion_fija->updateSituacionGrupo6`, `m_reporte_situacion_fija->updateSituacionGrupo7`, `m_reporte_situacion_fija->updateCostoInicialCapex`, `m_reporte_situacion_fija->updateCostoInicialOpex`, `m_reporte_situacion_fija->updateCostoInicialVacio`, `m_reporte_situacion_fija->updateEstadoFirmaCapex`, `m_reporte_situacion_fija->updateEstadoFirmaOpex`, `m_reporte_situacion_fija->updateSituacionCancelado`, `m_reporte_situacion_fija->updateSituacionSuspendido`, `m_reporte_situacion_fija->updateTieneOcMadreCapex`, `m_reporte_situacion_fija->updateDisponibleProyectadoMadreCapex`, `m_reporte_situacion_fija->updateSituacionMadre`, `m_reporte_situacion_fija->updateCostoInicialMadreCapex`, `m_reporte_situacion_fija->updateCostoInicialMadreVacio`, `m_reporte_situacion_fija->updateEstadoFirmaMadreCapex`, `m_reporte_situacion_fija->updateSituacionCanceladoMadre`, `m_reporte_situacion_fija->updateRangoSolicitudesPdt`, `m_reporte_situacion_fija->updateCantQuiebres`, `m_reporte_situacion_fija->updateResponsableQuiebre`, `db->trans_commit`, `db->trans_rollback`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `generarReporteSituacionMovil()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `generarReporteSituacionMovil` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `m_reporte_situacion_movil->llenarReporteSituacion`, `m_reporte_situacion_movil->updateUltimaSolOcCapex`, `m_reporte_situacion_movil->updateUltimaSolOcOpex`, `m_reporte_situacion_movil->updateQuiebreReporte`, `m_reporte_situacion_movil->updateTieneOcReporte`, `m_reporte_situacion_movil->updateTieneSolOcReporte`, `m_reporte_situacion_movil->updateDisponibleProyectadoCapex`, `m_reporte_situacion_movil->updateQuiebreCapex`, `m_reporte_situacion_movil->updateQuiebreRobotOpex`, `m_reporte_situacion_movil->updateCodigoCertificacion`, `m_reporte_situacion_movil->updateTieneOcCapex`, `m_reporte_situacion_movil->updateTieneOcOpex`, `m_reporte_situacion_movil->updateCostoInicial`, `m_reporte_situacion_movil->updateUltimaSolEdicCerti`, `m_reporte_situacion_movil->updateSituacionEnCertificacion`, `m_reporte_situacion_movil->updateEstadoFirmaCapex`, `m_reporte_situacion_movil->updateUltCostoIni`, `m_reporte_situacion_movil->updateSituacionCancelado`, `m_reporte_situacion_movil->updateRangoSolicitudesPdt`, `m_reporte_situacion_movil->updateCantQuiebres`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `actualizarReporteSituacionFija()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `actualizarReporteSituacionFija` dentro del controlador de Dashboard Control de Obras.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-078`**: Tablero de Situación Ejecutiva de Obras Fija y Móvil (Estado: Draft)
