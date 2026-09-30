---
flow_id: "FLUJO-HUB-005"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Dashboard Gestion VR"
route: "getDashboardValeReserva"
applicable_business_rules:
  - RN-FIJ-008
  - RN-GLO-004
participants:
  - "Administrador de Logística y Materiales"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-077"
---

# Especificación de Flujo de Proceso: Dashboard Gestion VR

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Dashboard Gestion VR (`getDashboardValeReserva`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_hublean_dashboardValeReserva.php` hasta la ejecución de transacciones en el controlador `C_hublean_dashboardValeReserva.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Logística y Materiales** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Dashboard Gestion VR
```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Dashboard de GESTION VR"] --> B["Carga de Indicadores KPI y Grilla Consola"]
    B --> C{"¿Criterio de Búsqueda de Vales de Reserva Seleccionado?"}
    C -- "Seleccionar Rangos de Fecha / EECC" --> D1["Aplicar Filtros Globales de Visualización"]
    C -- "Drill-down en Indicador KPI" --> D2["Desplegar Detalle de Registros por Estado"]
    C -- "Exportar Matriz Consolidada" --> D3["Ejecutar Exportación a Excel de Indicadores"]
    
    D1 --> E1["Recargar Gráficos y Tablas Consola en Tiempo Real"]
    D2 --> E2["Visualizar Modal de Inspección Detallada"]
    D3 --> F["🟢 Descarga Finalizada de Indicadores GESTION VR"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbGerencia` | Desplegable de Selección (Select2) | Seleccionador de Gerencia | Filtra y delimita los registros según la opción seleccionada. |
| `cmbProyecto` | Desplegable de Selección (Select2) | Seleccionador de Proyecto | Filtra y delimita los registros según la opción seleccionada. |
| `nav_filter_input` | Campo de Entrada | Ingreso de nav_filter_input | Permite ingresar o capturar información física requerida para el proceso. |
| `menu_open` | Campo de Entrada | Ingreso de menu_open | Permite ingresar o capturar información física requerida para el proceso. |
| `btnFiltro` | Botón de Acción | Acción btnFiltro | Ejecuta la transacción u operacion asociada en el formulario o modal. |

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
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-009` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-010` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_dashboardValeReserva.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga Visual de Consola Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-008` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-004` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-004` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_hublean_dashboardValeReserva.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_hublean_dashboardValeReserva.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils.php`, `application/models/mf_incidencias/m_gestion_incidencias.php`, `application/models/mf_hublean_presupuestal/M_hublean_DashboardPresupuestal.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getTipoIncidentes`, `m_gestion_incidencias->getModulos`, `m_gestion_incidencias->getAllEstadosIncidente`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `session->userdata`, `M_hublean_DashboardPresupuestal->getmOD_VALERESERVA`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `isUsuarioResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `isUsuarioResponsable` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `listarvl()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `listarvl` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLDashVRResponsable()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLDashVRResponsable` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** `idGerencia`, `idProyecto`, `arrayGerencia`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashVRResponsable`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaPoyectoSNDashboardVR()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaPoyectoSNDashboardVR` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** `idGerencia`, `idProyecto`, `responsable`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboardProyecto`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `descConsolVR()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `descConsolVR` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** `idProyecto`, `idGerencia`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getReporteVRxfecha`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `descargarDashboardVR()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `descargarDashboardVR` dentro del controlador de Dashboard Gestion VR.
- **Parámetros Registrar Transacción de Negocio:** `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_DashboardPresupuestal->getDashboardVR`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-077`**: Tablero de Gestión y Monitoreo de Vales de Reserva (Estado: Draft)
