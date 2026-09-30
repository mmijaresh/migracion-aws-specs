---
flow_id: "FLUJO-HUB-003"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Dashboard Firmas Digitales"
route: "getDashFirmasDigitales"
applicable_business_rules:
  - RN-FIJ-005
  - RN-GLO-003
participants:
  - "Supervisor de Certificación / Firma Digital"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-075"
---

# Especificación de Flujo de Proceso: Dashboard Firmas Digitales

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Dashboard Firmas Digitales (`getDashFirmasDigitales`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_dashboardFirmasDigitales.php` hasta la ejecución de transacciones en el controlador `C_hublean_dashboardFirmasDigitales.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Supervisor de Certificación / Firma Digital** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Firma Digital (General)
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Firma Digital General"] --> B["Consultar Actas Pendientes en Grillas #tbPdtActa / #tbPdtActaOiM"]
    B --> C{"¿Estado de Certificación de la Obra en Consola?"}
    C -- "Visualizar Expediente Fotográfico S3" --> D1["Abrir Visor PDF #modalEvidenciaAws"]
    C -- "Registrar Firma Holográfica" --> D2["Cargar Firma Manuscrita en Modal #modalEvidenciaAws"]
    C -- "Devolver Obra con Observación" --> D3["Registrar Motivo de Observación de Firma"]
    
    D1 --> E1["Consultar Estado de Firmas Holográficas y Baremación"]
    D2 --> E2{"¿Validación de Archivo de Firma Exitosa?"}
    E2 -- "No" --> F1["🔴 Notificar Formato Inválido o Tamaño Excedido"]
    E2 -- "Sí" --> F2["Registrar Firma Digital Manuscrita en Documento y Actualizar Estado"]
    D3 --> F3["Inscribir Motivo de Reversión de Obra a Inspección"]
    F2 --> G["🟢 Fin: Documento Certificado con Firma Digital General"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio (Tablas Markdown Canónicas de 4 Columnas)

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `main_container` | Contenedor Principal | Vista de Consola | Despliega los indicadores y tablas de gestión del módulo. |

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
| `ESC-HUB-001` | Incongruencia en parámetros de entrada | Detener transacción y requerir corrección | `MSG-005` |
| `ESC-HUB-002` | Falta de permisos RBAC para la acción | Denegar acceso y registrar evento de seguridad | `MSG-006` |
| `ESC-HUB-003` | Falla de conexión con base de datos | Mostrar alerta de reintento operacional | `MSG-ERR-500` |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_hublean_dashboardFirmasDigitales.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga Visual de Consola Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-005` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-003` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-003` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_hublean_presupuestal\C_hublean_dashboardFirmasDigitales.php`
- **Vista Físicamente Asociada:** `application/views\vf_hublean_presupuestal\v_dashboardFirmasDigitales.php`
- **Modelos SQL Asociados:** `application/models/mf_utils/m_utils.php`, `application/models/mf_hublean_presupuestal/M_hublean_dashboardFirmasDigitales.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `session->userdata`, `lib_utils->getHTMLPermisosHublean`, `lib_utils->getHTMLMenuHublean`, `session->userdata`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLDashFirmasDigitales()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLDashFirmasDigitales` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->FirmasDigitalesConsolidado`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaEmpColabDashboardDF()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaEmpColabDashboardDF` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** `idestadofirma`
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->getLisxEstadoFirmasDigitales`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `descargarConsolidadoDF()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `descargarConsolidadoDF` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->FirmasDigitalesConsolidadoqueryoriginal`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `expExcelFirmasDigitalesxEstado()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `expExcelFirmasDigitalesxEstado` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** `idestado`
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->FirmasDigitalesxEstado`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `makeHTMLDashFirmasDigitalesxEECC()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `makeHTMLDashFirmasDigitalesxEECC` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->listaempresasColaboradoras`, `M_hublean_dashboardFirmasDigitales->getLisDashboardFirmasDigitalesxecc`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getListaEmpColabDashboardDFxSupervisor()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getListaEmpColabDashboardDFxSupervisor` dentro del controlador de Dashboard Firmas Digitales.
- **Parámetros Registrar Transacción de Negocio:** `idRol`, `idestadofirma`
- **Invocaciones a Modelos / Servicios:** `M_hublean_dashboardFirmasDigitales->getLisDashboardFirmasDigitalesxSupervisor`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-075`**: Tablero de Control de Firmas Digitales CAPEX y OPEX (Estado: Draft)
