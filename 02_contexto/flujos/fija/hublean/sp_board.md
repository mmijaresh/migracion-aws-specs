---
flow_id: "FLUJO-HUB-020"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Support"
title: "SP Board"
route: "getTeamBoard"
applicable_business_rules:
  - RN-FIJ-026
  - RN-GLO-004
participants:
  - "Líder de Equipo de Soporte"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-092"
---

# Especificación de Flujo de Proceso: SP Board

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo SP Board (`getTeamBoard`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_hublean_cap_team_board.php` hasta la ejecución de transacciones en el controlador `C_hublean_cap_team_board.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Líder de Equipo de Soporte** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de SP Board
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de SP Board"] --> B["Carga Inicial de Grilla Consola"]
    B --> C{"¿Acción sobre el Tablero de SubProyectos (SP Board)?"}
    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]
    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]
    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]
    
    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]
    D2 --> E2{"¿Parámetro Valido?"}
    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]
    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]
    D3 --> G["🟢 Descarga de Archivo Completada"]
    F2 --> H["🟢 Fin: Operación de SP Board Completada"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectPanel` | Desplegable de Selección (Select2) | Seleccionador de selectPanel | Filtra y delimita los registros según la opción seleccionada. |
| `selectFModulo` | Desplegable de Selección (Select2) | Seleccionador de selectFModulo | Filtra y delimita los registros según la opción seleccionada. |
| `selectCoderAsignado` | Desplegable de Selección (Select2) | Seleccionador de selectCoderAsignado | Filtra y delimita los registros según la opción seleccionada. |
| `selectNivelIssue` | Desplegable de Selección (Select2) | Seleccionador de selectNivelIssue | Filtra y delimita los registros según la opción seleccionada. |
| `selectNaturalezaTicket` | Desplegable de Selección (Select2) | Seleccionador de selectNaturalezaTicket | Filtra y delimita los registros según la opción seleccionada. |
| `selectEstadoIncidente` | Desplegable de Selección (Select2) | Seleccionador de selectEstadoIncidente | Filtra y delimita los registros según la opción seleccionada. |
| `selectEstadoIssue` | Desplegable de Selección (Select2) | Seleccionador de selectEstadoIssue | Filtra y delimita los registros según la opción seleccionada. |
| `selectPanel2` | Desplegable de Selección (Select2) | Seleccionador de selectPanel2 | Filtra y delimita los registros según la opción seleccionada. |
| `selectModulo2` | Desplegable de Selección (Select2) | Seleccionador de selectModulo2 | Filtra y delimita los registros según la opción seleccionada. |
| `selectTipoIncidente` | Desplegable de Selección (Select2) | Seleccionador de selectTipoIncidente | Filtra y delimita los registros según la opción seleccionada. |
| `selectCoderAsignadoInsert` | Desplegable de Selección (Select2) | Seleccionador de selectCoderAsignadoInsert | Filtra y delimita los registros según la opción seleccionada. |
| `selectNivelIssueInsert` | Desplegable de Selección (Select2) | Seleccionador de selectNivelIssueInsert | Filtra y delimita los registros según la opción seleccionada. |
| `selectNaturalezTicketInsert` | Desplegable de Selección (Select2) | Seleccionador de selectNaturalezTicketInsert | Filtra y delimita los registros según la opción seleccionada. |
| `selectNivelPriorizacionInsert` | Desplegable de Selección (Select2) | Seleccionador de selectNivelPriorizacionInsert | Filtra y delimita los registros según la opción seleccionada. |
| `nav_filter_input` | Campo de Entrada | Ingreso de nav_filter_input | Permite ingresar o capturar información física requerida para el proceso. |
| `txtFCodigoIncidente` | Campo de Entrada | Ingreso de txtFCodigoIncidente | Permite ingresar o capturar información física requerida para el proceso. |
| `checkReiterativo` | Campo de Entrada | Ingreso de checkReiterativo | Permite ingresar o capturar información física requerida para el proceso. |
| `txtItemplan` | Campo de Entrada | Ingreso de txtItemplan | Permite ingresar o capturar información física requerida para el proceso. |
| `txtItemplanMadre` | Campo de Entrada | Ingreso de txtItemplanMadre | Permite ingresar o capturar información física requerida para el proceso. |
| `fAdjunto` | Campo de Entrada | Ingreso de fAdjunto | Permite ingresar o capturar información física requerida para el proceso. |
| `txtTiempoEstimadoAprob` | Campo de Entrada | Ingreso de txtTiempoEstimadoAprob | Permite ingresar o capturar información física requerida para el proceso. |
| `txtTiempoEstimadoTerminado` | Campo de Entrada | Ingreso de txtTiempoEstimadoTerminado | Permite ingresar o capturar información física requerida para el proceso. |
| `fAdjuntoFinal` | Campo de Entrada | Ingreso de fAdjuntoFinal | Permite ingresar o capturar información física requerida para el proceso. |
| `txtSolicitante` | Campo de Entrada | Ingreso de txtSolicitante | Permite ingresar o capturar información física requerida para el proceso. |
| `txtResponsable` | Campo de Entrada | Ingreso de txtResponsable | Permite ingresar o capturar información física requerida para el proceso. |
| `txtFechaSolicitada` | Campo de Entrada | Ingreso de txtFechaSolicitada | Permite ingresar o capturar información física requerida para el proceso. |
| `txtFechaRechazo` | Campo de Entrada | Ingreso de txtFechaRechazo | Permite ingresar o capturar información física requerida para el proceso. |
| `txtFechaAprobacion` | Campo de Entrada | Ingreso de txtFechaAprobacion | Permite ingresar o capturar información física requerida para el proceso. |
| `txtFechaAtencion` | Campo de Entrada | Ingreso de txtFechaAtencion | Permite ingresar o capturar información física requerida para el proceso. |
| `btnRegistrarIncidente` | Botón de Acción | Acción btnRegistrarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnAprobarIncidente` | Botón de Acción | Acción btnAprobarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnTerminarIncidente` | Botón de Acción | Acción btnTerminarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnObservarIncidente` | Botón de Acción | Acción btnObservarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnCerrarIncidente` | Botón de Acción | Acción btnCerrarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `downloadAdjuntoSol` | Botón de Acción | Acción downloadAdjuntoSol | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `downloadAdjuntoResp` | Botón de Acción | Acción downloadAdjuntoResp | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `btnPausarIncidente` | Botón de Acción | Acción btnPausarIncidente | Ejecuta la transacción u operacion asociada en el formulario o modal. |
| `modal-shortcut` | Formulario Modal | Ventana Emergent `modal-shortcut` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalRegistrarIncidente` | Formulario Modal | Ventana Emergent `modalRegistrarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalEditarTicket` | Formulario Modal | Ventana Emergent `modalEditarTicket` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalAprobarIncidente` | Formulario Modal | Ventana Emergent `modalAprobarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalTerminarIncidente` | Formulario Modal | Ventana Emergent `modalTerminarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalObservarIncidente` | Formulario Modal | Ventana Emergent `modalObservarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalCerrarIncidente` | Formulario Modal | Ventana Emergent `modalCerrarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalInfoIncidente` | Formulario Modal | Ventana Emergent `modalInfoIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalPausarIncidente` | Formulario Modal | Ventana Emergent `modalPausarIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |
| `modalLogPausaIncidente` | Formulario Modal | Ventana Emergent `modalLogPausaIncidente` | Formulario emergente para registro, modificación o parametrización de datos. |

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
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-039` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-040` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_cap_team_board.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga de Grilla Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-026` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-004` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-004` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

### 3.5 Estructura de Campos Exportados (Reporte Consolidado SP Board N3)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `Código Incidente N3` | Alfanumérico | Identificador único del ticket registrado en la consola SP Board (`txtFCodigoIncidente`). |
| 2 | `Itemplan / Obra` | Alfanumérico | Código de obra asignado al ticket N3 (`txtItemplan`). |
| 3 | `Módulo Origen` | Texto | Componente de la aplicación donde se originó el quiebre de soporte (`selectFModulo`). |
| 4 | `Coder Asignado` | Texto | Desarrollador / Especialista N3 asignado para resolución (`selectCoderAsignado`). |
| 5 | `Nivel de Issue` | Estado | Clasificación de severidad y prioridad del ticket (`selectNivelIssue`). |
| 6 | `Estado de Ticket` | Estado | Condición del flujo de soporte (ABIERTO, EN ATENCIÓN, PAUSADO, CERRADO). |
| 7 | `SLA Transcurrido (Horas)` | Numérico | Medición del tiempo transcurrido en la atención frente al objetivo de resolución. |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_cap\C_hublean_cap_team_board.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_cap\v_hublean_cap_team_board.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils_itemfault.php`, `application/models/mf_incidencias/m_gestion_incidencias.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getTipoIncidentes`, `m_gestion_incidencias->getModulos`, `m_gestion_incidencias->getAllEstadosIncidente`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTLMTablaIncidencias($listaIncidentes, $idUsuario, $esUsuarioResponsable, $listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTLMTablaIncidencias` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `filtrarTablaIncidentes()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `filtrarTablaIncidentes` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `naturalezaTicket`, `coderAsignado`, `estadoIncidente`, `nivelIssue`, `modulo`, `codigoIncidente`, `tipoIncidente`, `estado`, `estadoIssue`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getIncidentesNew`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getComboModuloByIdPanel()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getComboModuloByIdPanel` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `idPanel`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getTipoInc()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getTipoInc` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `idModulo`
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `registrarIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `registrarIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `checkReiterativo`, `selectTipoIncidente`, `txtItemplanMadre`, `txtComentario`, `selectNivelPriorizacion`, `selectNivelIssue`, `selectCoderAsignado`, `txtItemplan`, `selectNaturalezTicket`, `selectPanel2`, `selectModulo2`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getIncidentByItemplan`, `m_utils->getCountParadaReloj`, `m_utils->getEstadoPlanByItemplan`, `m_utils->getExisteItemplanMadre`, `m_utils->getEstadoPlanByItemplanMadre`, `m_gestion_incidencias->getEstadoPlanByItemplanTransporte`, `m_utils_itemfault->getDataItemfault`, `m_utils->getEstadoPlanByItemplan`, `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->registrarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `renderEdicionTicket()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `renderEdicionTicket` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `codigoIncidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getIncidentesNew`, `m_gestion_incidencias->getAllUsuariosCoder`, `m_gestion_incidencias->getAllNivelIssue`, `m_gestion_incidencias->getAllNaturalezaTicket`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `edicionTicket()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `edicionTicket` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `cmbEdicionNaturalezaTicket`, `tiempoEstimado`, `observacion`, `cmbEdicionCoder`, `codigoIncidente`, `cmbEdicionNivelIssue`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->getIncidentesNew`, `m_gestion_incidencias->aprobarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `atenderIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `atenderIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `tiempo_estimado`, `codigo_incidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->aprobarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `terminarIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `terminarIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `tiempo_estimado`, `codigo_incidente`, `comentario_termino`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getCountPausa`, `m_gestion_incidencias->calcularTiempoTrabajado`, `m_gestion_incidencias->aprobarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `observarIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `observarIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `codigo_incidente`, `comentarioObservacion`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->aprobarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `cerrarIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `cerrarIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `txtComentarioFinal`, `codigo_incidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `m_gestion_incidencias->cerrarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `registrarRespuestaContrataCap()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `registrarRespuestaContrataCap` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `comentario`, `codigo_incidencia`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `m_gestion_incidencias->cerrarIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `isUsuarioResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `isUsuarioResponsable` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `obtModulosByResponsable($listaModulosPorResponsable)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `obtModulosByResponsable` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `obtenerCodigoIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `obtenerCodigoIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `db->trans_begin`, `m_gestion_incidencias->obtenerCorrelativo`, `m_gestion_incidencias->insertCorrelativo`, `m_gestion_incidencias->updateCorrelativo`, `db->trans_commit`, `db->trans_rollback`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `asignarIncidenteAResponsable($codigoIncidente, $idModulo, $tipoIncidente)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `asignarIncidenteAResponsable` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `m_gestion_incidencias->obtenerResponsablexTipo`, `m_gestion_incidencias->obtenerResponsableLibre`, `session->userdata`, `m_gestion_incidencias->asignarResponsable`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `descargarAdjunto()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `descargarAdjunto` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `m_gestion_incidencias->getArchivosDescargaByCodigoIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getExcelDetalleSPBoard()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getExcelDetalleSPBoard` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `naturalezaTicket`, `coderAsignado`, `estadoIncidente`, `nivelIssue`, `modulo`, `codigoIncidente`, `tipoIncidente`, `estado`, `estadoIssue`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getIncidentesNew`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getInfoIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getInfoIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `codigoIncidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`, `m_gestion_incidencias->getIncidentesNew`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `pausarIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `pausarIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `motivo_pausa`, `codigo_incidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getCountPausa`, `m_gestion_incidencias->registrarPausa`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `terminarPausaIncidente()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `terminarPausaIncidente` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `codigo_incidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->terminarPausaIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getHistorialPausas()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getHistorialPausas` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** `codigoIncidente`
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `m_gestion_incidencias->getModulosOfUsuarioResponsable`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLTablaLogPausas($codigoIncidente)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLTablaLogPausas` dentro del controlador de SP Board.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `m_gestion_incidencias->getHistorialPausasByCodIncidente`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-092`**: Tablero Kanban de SubProyectos (SP Board HubLean) (Estado: Draft)
