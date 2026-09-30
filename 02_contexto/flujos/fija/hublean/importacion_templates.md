---
flow_id: "FLUJO-HUB-007"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Importacion De Templates"
route: "registrar_presupuestal"
applicable_business_rules:
  - RN-FIJ-010
  - RN-GLO-006
participants:
  - "Administrador Presupuestal"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-082"
---

# Especificación de Flujo de Proceso: Importacion De Templates

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Importacion De Templates (`registrar_presupuestal`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_hublean_presupuestal_registrar.php` hasta la ejecución de transacciones en el controlador `C_hublean_presupuestal_registrar.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador Presupuestal** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Importacion De Templates
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Importacion De Templates"] --> B["Carga Inicial de Grilla Consola"]
    B --> C{"¿Selección de Plantilla Excel a Ingestar?"}
    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]
    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]
    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]
    
    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]
    D2 --> E2{"¿Parámetro Valido?"}
    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]
    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]
    D3 --> G["🟢 Descarga de Archivo Completada"]
    F2 --> H["🟢 Fin: Operación de Importacion De Templates Completada"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `nav_filter_input` | Campo de Entrada | Ingreso de nav_filter_input | Permite ingresar o capturar información física requerida para el proceso. |
| `fileTable` | Campo de Entrada | Ingreso de fileTable | Permite ingresar o capturar información física requerida para el proceso. |
| `fileArchivo` | Campo de Entrada | Ingreso de fileArchivo | Permite ingresar o capturar información física requerida para el proceso. |
| `file1` | Campo de Entrada | Ingreso de file1 | Permite ingresar o capturar información física requerida para el proceso. |
| `file2` | Campo de Entrada | Ingreso de file2 | Permite ingresar o capturar información física requerida para el proceso. |
| `btnProcesarPresupuestal` | Botón de Acción | Acción btnProcesarPresupuestal | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnExportFormato` | Botón de Acción | Acción btnExportFormato | Ejecuta la transacción u operacion asociada en el formulario o modal. |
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
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-013` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-014` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_presupuestal_registrar.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga de Grilla Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-010` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-006` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-006` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_hublean_presupuestal_registrar.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_hublean_presupuestal_registrar.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils.php`, `application/models/mf_hublean_presupuestal/M_hublean_presupuestal.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `reporteItemplanLMCM()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `reporteItemplanLMCM` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** `nombrePromotor`, `idCapa`, `fecha`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->getReporteItemplanLMCM`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `exportarFormatoPresupuestal()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `exportarFormatoPresupuestal` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `excel->setActiveSheetIndex`, `excel->getActiveSheet`, `excel->setActiveSheetIndex`, `excel->setActiveSheetIndex`, `excel->createSheet`, `excel->setActiveSheetIndex`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`, `excel->getActiveSheet`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `procesarPresupuestal()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `procesarPresupuestal` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLTableSolicitudes($row_dimension, $objPHPExcel, $file)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLTableSolicitudes` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->getCapaPresupuestalByDesc`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLBodyTable($row_dimension, $objPHPExcel, $file)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLBodyTable` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->getCapaPresupuestalByDesc`, `M_hublean_presupuestal->getProyectoPresupuestalByDesc`, `M_hublean_presupuestal->getGrupoPresupuestalByDesc`, `M_hublean_presupuestal->getTipoPresupuestalByDesc`, `M_hublean_presupuestal->getEstadoPresupuestalByDesc`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `registrarSheeet2()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `registrarSheeet2` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** `jsonlistaSheet2`
- **Invocaciones a Modelos / Servicios:** `M_hublean_presupuestal->registrarShell2Masivo`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `registrarPresupuestal()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `registrarPresupuestal` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** `jsonDataFile`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `M_hublean_presupuestal->getPresupuestalPeriodo`, `M_hublean_presupuestal->getPresupuestalHistorial`, `M_hublean_presupuestal->registrarPresupuestalHistorialMasivo`, `M_hublean_presupuestal->registrarPresupuestalMasivo`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `cargarExcelDashboardOc()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `cargarExcelDashboardOc` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `m_utils->insertDashboardOc`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaResultado($arrayItemplans)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaResultado` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `cargarReporteJose()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `cargarReporteJose` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `m_utils->isertLogReporteJose`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `tablaResultadoCargaJose()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `tablaResultadoCargaJose` dentro del controlador de Importacion De Templates.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `m_utils->getArchivosJose`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-082`**: Ingesta e Importación Masiva de Templates Excel (Estado: Draft)
