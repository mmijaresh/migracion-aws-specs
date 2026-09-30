---
flow_id: "FLUJO-HUB-006"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Ejecucion Presupuestal"
route: "dashboard_presupuestal"
applicable_business_rules:
  - RN-FIJ-009
  - RN-GLO-005
participants:
  - "Analista Financiero / FinOps"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-079"
---

# Especificación de Flujo de Proceso: Ejecucion Presupuestal

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Ejecucion Presupuestal (`dashboard_presupuestal`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_hublean_presupuestal_reporte.php` hasta la ejecución de transacciones en el controlador `C_hublean_presupuestal_reporte.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Analista Financiero / FinOps** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Ejecucion Presupuestal
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Ejecucion Presupuestal"] --> B["Carga Inicial de Grilla Consola"]
    B --> C{"¿Acción sobre Registro de Ejecución Presupuestal?"}
    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]
    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]
    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]
    
    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]
    D2 --> E2{"¿Parámetro Valido?"}
    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]
    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]
    D3 --> G["🟢 Descarga de Archivo Completada"]
    F2 --> H["🟢 Fin: Operación de Ejecucion Presupuestal Completada"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `nav_filter_input` | Campo de Entrada | Ingreso de nav_filter_input | Permite ingresar o capturar información física requerida para el proceso. |
| `input_promotor` | Campo de Entrada | Ingreso de input_promotor | Permite ingresar o capturar información física requerida para el proceso. |
| `menu_open` | Campo de Entrada | Ingreso de menu_open | Permite ingresar o capturar información física requerida para el proceso. |
| `dt-basic-example` | Grilla DataTables | Tabla de Control `dt-basic-example` | Muestra los registros consolidados con capacidad de ordenamiento y filtrado. |
| `modal-shortcut` | Formulario Modal | Ventana Emergent `modal-shortcut` | Formulario emergente para registro, modificación o parametrización de datos. |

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
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-011` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-012` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_presupuestal_reporte.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga de Grilla Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-009` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-005` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-005` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_hublean_presupuestal_reporte.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_hublean_presupuestal_reporte.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils.php`, `application/models/mf_hublean_presupuestal/M_hublean_presupuestal.php`, `application/models/mf_incidencias/m_gestion_incidencias.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getTipoIncidentes`, `m_gestion_incidencias->getModulos`, `m_gestion_incidencias->getAllEstadosIncidente`, `session->userdata`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `lib_utils->getHTMLMenuHublean`, `session->userdata`, `M_hublean_presupuestal->get_lista_estatus_programacion`, `M_hublean_presupuestal->get_fechas_sombreadas`, `M_hublean_presupuestal->traerUltimoLogPresupuestal`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `isUsuarioResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `isUsuarioResponsable` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTLMTablaIncidencias($listaIncidentes, $idUsuario, $esUsuarioResponsable, $listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTLMTablaIncidencias` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLTablaConsulta($fecha,$nombrePromotor)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLTablaConsulta` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->get_Lista_StatusProgramacion`, `M_hublean_presupuestal->sumaTotalStatusProgramacion`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `get_sp_report()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `get_sp_report` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nonPromr`, `anioFiltro`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->traerindicarmes`, `M_hublean_presupuestal->get_Lista_StatusProgramacion`, `M_hublean_presupuestal->reporteStatusDespliegue`, `M_hublean_presupuestal->getlistapdcxfecharegistrada`, `M_hublean_presupuestal->sumafechaparaocultar`, `M_hublean_presupuestal->listaPromotoresTotales`, `M_hublean_presupuestal->listaPromotores`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaDespliegue()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaDespliegue` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->reporteStatusDespliegue`, `M_hublean_presupuestal->mes_consulta`, `M_hublean_presupuestal->sumasumstatusDespligue`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaDespliegueByCapa()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaDespliegueByCapa` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `promotor`, `idCapa`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->reporteStatusDespliegueByCapa`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaDespliegueByProyecto()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaDespliegueByProyecto` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `idProyecto`, `promotor`, `idCapa`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->reporteStatusDespliegueByProyecto`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `lst_fecha_estado()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `lst_fecha_estado` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->get_fechas_sombreadas`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `listarPDC()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `listarPDC` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->getlistapdcxfecharegistrada`, `M_hublean_presupuestal->sumafechaparaocultar`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `graficoAcumuladoPDC()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `graficoAcumuladoPDC` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `namePromotor`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->traerindicarmes`, `M_hublean_presupuestal->ultimasFechasCierreMes`, `M_hublean_presupuestal->listaAcumuladoPDC`, `M_hublean_presupuestal->lista_grafico_meta_mesPDC`, `M_hublean_presupuestal->sumafechaparaocultar`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `graficoPDCxcapa()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `graficoPDCxcapa` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `fecharegi`, `idCapa`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->traerindicarmes`, `M_hublean_presupuestal->ultimasFechasCierreMes`, `M_hublean_presupuestal->listaAcumuladoxcapaPDC`, `M_hublean_presupuestal->sumReal_hCapaPDC`, `M_hublean_presupuestal->GetFiltroCapaMetas`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `rendergrafDPC()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `rendergrafDPC` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `indMes`, `fechaactual`, `idCapa`, `nombrePromotor`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->acumaldoPDCGroupFechaxmesindicado`, `M_hublean_presupuestal->arrayfechagrupales`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `descargarDasboardEstatusDespliegue()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `descargarDasboardEstatusDespliegue` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->dashboardEstatusDespliegue`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `expExcelSolicitudxPep()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `expExcelSolicitudxPep` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `idCapa`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->getReporteItemplanLMCM`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getDetalleRepoteExcelDashboardOc()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getDetalleRepoteExcelDashboardOc` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `capa`
- **Invocaciones a Modelos / Servicios:** `excel->setActiveSheetIndex`, `excel->getActiveSheet`, `excel->setActiveSheetIndex`, `excel->setActiveSheetIndex`, `m_utils->getReporteDetalleDashboardOc`, `excel->getActiveSheet`, `excel->createSheet`, `excel->setActiveSheetIndex`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `reporteDashBoardvsReporteOC()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `reporteDashBoardvsReporteOC` dentro del controlador de Ejecucion Presupuestal.
- **Parámetros Registrar Transacción de Negocio:** `capa`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `M_hublean_presupuestal->getDashoardVisibilidad`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-079`**: Gestión de Ejecución Presupuestal e Imputación PEP (Estado: Draft)
