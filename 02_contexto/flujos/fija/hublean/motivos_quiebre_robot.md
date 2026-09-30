---
flow_id: "FLUJO-HUB-016"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Motivos Quiebre - Robot"
route: "Quiebres/Catalog"
applicable_business_rules:
  - RN-FIJ-022
  - RN-GLO-006
participants:
  - "Administrador RPA / Automatización"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-090"
---

# Especificación de Flujo de Proceso: Motivos Quiebre - Robot

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión y control operacional del módulo Motivos Quiebre - Robot (`Quiebres/Catalog`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de control directo para los actores operacionales.

### 1.2 Alcance
Aplica a los procesos de despliegue y mantenimiento en la plataforma HubLean, desde la consulta física de registros en la vista `v_mant_motivos_quiebre.php` hasta la ejecución de transacciones en el controlador `C_tipificacion_robot.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador RPA / Automatización** | Responsable (R) / Aprobador (A) | Opera la consola, completa los formularios físicos de pantalla y ejecuta las transacciones. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la información presentada y valida el cumplimiento de reglas de negocio. |
| **Sistema PlanObra HubLean** | Informado (I) | Procesa las peticiones asíncronas, actualiza la base de datos y genera registros de trazabilidad. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Motivos Quiebre - Robot
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Motivos Quiebre - Robot"] --> B["Carga Inicial de Grilla Consola"]
    B --> C{"¿Configuración de Regla de Quiebre Automatizado?"}
    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]
    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]
    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]
    
    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]
    D2 --> E2{"¿Parámetro Valido?"}
    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]
    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]
    D3 --> G["🟢 Descarga de Archivo Completada"]
    F2 --> H["🟢 Fin: Operación de Motivos Quiebre - Robot Completada"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#tipoTabla` | Desplegable de Selección | Selecciona el tipo de motivo | Define el catálogo a gestionar (`Tipificación de Robot` o `Tipificación de motivos`). |
| `#btnNuevo` | Botón de Acción (Azul) | Consultar | Ejecuta la consulta server-side y renderiza la grilla `#tblMotivos` según la opción elegida. |
| `#spaceBtn` / `btnNuevo` | Botón de Acción (Teal) | Crear nuevo motivo | Despliega el modal de registro según el catálogo seleccionado (`#mdlRobot` o `#mdlMotivo`). |
| `#tblMotivos` | Grilla DataTables | Tabla de Motivos | Renderiza los registros con soporte de ordenamiento, filtro reactivo `Search` y paginación. |
| Toolbar DataTables | Barra de Botones | PDF, Excel, CSV, Copiar, Imprimir | Exportación directa de la matriz visible en pantalla a múltiples formatos. |
| `#mdlRobot` | Formulario Modal | Registro / Edición Tipificación Robot | Formulario para asociar un motivo base con la cadena física de coincidencia del bot. |
| `#robot_idMotivo` | Desplegable de Selección | Motivo | Selecciona el motivo base asociado. Enlace auxiliar permite crear motivo base si no existe. |
| `#robot_flg_quiebre` | Desplegable de Selección | ¿Es quiebre? | Define si la incidencia constituye un quiebre operativo (Sí / No). |
| `#robot_mensaje_robot` | Campo de Texto (Textarea) | Nomenclatura Robot | Especifica la cadena exacta de error que debe coincidir con el archivo de carga del bot. |
| `#mdlMotivo` | Formulario Modal | Registro / Edición Tipificación de Motivos | Formulario para parametrizar descripciones de quiebre y asignación de área responsable. |
| `#motivo_motivoDesc` | Campo de Texto (Input) | Descripción del motivo | Texto explicativo del motivo de quiebre registrado. |
| `responsable_quiebre` | Casillas de Selección / Radio | GETEC, DESPLIEGUE, DESP/GETEC | Asigna la gerencia responsable del quiebre y de la subsanación. |
| `#checkFlgLiberacion` | Casilla de Verificación (Checkbox) | LIBERACIÓN MASIVA? | Define si la incidencia permite la liberación masiva automática por bot. |

### 3.2 Campos y Datos de Negocio (Grillas de Control Reales)

#### 3.2.1 Vista: Tipificación de Robot (`tipoTabla = robot`)
| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#` | Número Secuencial | Entero | Correlativo de posición en la grilla paginada. |
| `Nomenclatura Robot` | Nomenclatura Robot | Texto | Cadena exacta de error devuelta por el RPA de carga de archivos. |
| `Motivo` | Motivo | Texto | Descripción del motivo base enlazado a la nomenclatura bot. |
| `Acciones` | Acciones | Componente UI | Botón `Editar` para modificar la nomenclatura y configuración en `#mdlRobot`. |

#### 3.2.2 Vista: Tipificación de motivos (`tipoTabla = motivo`)
| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `idMotivo` | idMotivo | Entero | Identificador único primario del motivo en la base de datos (`motivo.idMotivo`). |
| `motivoDesc` | motivoDesc | Texto | Descripción detallada del motivo de quiebre funcional u operativo. |
| `responsable_quiebre` | responsable_quiebre | Texto | Área gerencial asignada (GETEC / DESPLIEGUE / DESP/GETEC). |
| `Liberacion masiva` | Liberacion masiva | Texto | Indicador de permisos para liberación masiva (`Si` / `No`). |
| `Acciones` | Acciones | Componente UI | Botón `Editar` para modificar la descripción y responsables en `#mdlMotivo`. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `toastr.success` | Notificación Toastr | Operación realizada con éxito | Confirma el guardado o actualización del motivo en el catálogo. |
| `toastr.error` | Notificación Toastr | Seleccione un tipo de motivo válido | Notifica al operador cuando intenta consultar sin elegir `tipoTabla`. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-HUB-001` | Intento de guardar Nomenclatura Robot vacía | Requerir el llenado de la cadena de coincidencia | `"Campo requerido"` |
| `ESC-HUB-002` | Motivo base no seleccionado en Modal Robot | Requerir selección de motivo o creación previa | `"Seleccione un motivo"` |
| `ESC-HUB-003` | Nomenclatura Robot duplicada en catálogo | Cancelar inserción y notificar registro existente | `"Nomenclatura ya existe"` |

### 3.5 Estructura de Campos Exportados (Barra DataTables Excel / CSV / PDF)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `Identificador / Nomenclatura` | Alfanumérico | Código correlativo o cadena exacta de error del bot RPA. |
| 2 | `Descripción del Motivo` | Texto | Detalle descriptivo de la causa del quiebre operacional. |
| 3 | `Gerencia Responsable` | Texto | Área encargada de la subsanación (GETEC, DESPLIEGUE, DESP/GETEC). |
| 4 | `Habilitado Liberación Masiva` | Booleano | Condición que autoriza el destrabe masivo por robot (`Si` / `No`). |
| 5 | `Estado de Registro` | Estado | Condición activo/inactivo del motivo en el sistema. |

---

## 4. Puntos de Integración Asíncrona

- **Procesamiento de Formularios y Modales:** Peticiones asíncronas Servicio Backend/Axios hacia los métodos del controlador `C_tipificacion_robot.php` para validar entradas y enviar datos sin recargar la pantalla.
- **Carga de Grilla Dinámico de DataTables:** Carga asíncrona de datos para la actualización dinámica de las tablas físicas del módulo.
- **Registro de Auditoría de Transacciones:** Invocación en segundo plano para el almacenamiento de tramados Respuesta Backend de trazabilidad en la bitácora de auditoría.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-022` | Validación de Permisos y Perfiles | Garantiza que únicamente usuarios autenticados con perfil válido ejecuten la acción. | En Solicitud | Validado |
| `RN-GLO-006` | Control de Integridad de Datos | Valida la completitud y formato de los parámetros requeridos antes de persistir. | Pendiente | Procesado |
| `RN-GLO-006` | Trazabilidad de Auditoría | Registra la marca de tiempo, usuario y tramado Respuesta Backend de la operación ejecutada. | Procesando | Auditado |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers\cf_quiebres\C_tipificacion_robot.php`
- **Vista Físicamente Asociada:** `application/views\vf_quiebres\v_mant_motivos_quiebre.php`
- **Modelos SQL Asociados:** `application/models/mf_quiebres/M_tipificacion_robot_rpa_oc.php`, `application/models/mf_utils/m_utils.php`, `application/models/mf_quiebres/M_tipificacion_adicional_robot_rpa_oc.php`, `application/models/mf_quiebres/M_motivo_quiebre.php`, `application/models/mf_quiebres/M_tipi_coder_x_responsable.php`, `application/models/mf_quiebres/M_motivo.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `index()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `index` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `M_motivo->getAll`, `M_tipificacion_robot_rpa_oc->getAll`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `m_utils->getCountPermisoByUsuarioPermiso`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getAll($tabla)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getAll` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_tipificacion_adicional_robot_rpa_oc->getAll`, `M_tipificacion_robot_rpa_oc->getAll`, `M_tipi_coder_x_responsable->getAll`, `M_motivo->getAll`, `M_motivo_quiebre->getAll`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `QuiebresNoBot()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `QuiebresNoBot` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `session->userdata`, `session->userdata`, `session->userdata`, `M_motivo->getAll`, `M_motivo->getAll`, `M_tipificacion_robot_rpa_oc->getAll`, `session->userdata`, `lib_utils->getHTMLMenuHublean`, `m_utils->getCountPermisoByUsuarioPermiso`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `insertNoBot()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `insertNoBot` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_motivo->insert`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `insert()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `insert` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_tipificacion_adicional_robot_rpa_oc->insert`, `M_tipificacion_robot_rpa_oc->insert`, `M_tipi_coder_x_responsable->insert`, `M_motivo->insert`, `db->last_query`, `db->error`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `askByDetailedNoBot()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `askByDetailedNoBot` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `getById($tabla, $id)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `getById` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_tipificacion_adicional_robot_rpa_oc->getById`, `M_tipificacion_robot_rpa_oc->getById`, `M_tipi_coder_x_responsable->getById`, `M_motivo->getById`, `M_motivo_quiebre->getById`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `askByItemNoBot()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `askByItemNoBot` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `M_motivo->getAll`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `askByItem()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `askByItem` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `askByDetailed()`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `askByDetailed` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** Método directo / Utilidades de sesión
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.

#### Método Físico: `delete($tabla, $id)`
- **Tipo de Interacción:** Endpoint Operacional / Controlador Backend
- **Propósito:** Ejecuta la lógica de negocio para la función `delete` dentro del controlador de Motivos Quiebre - Robot.
- **Parámetros Registrar Transacción de Negocio:** Ninguno (Carga inicial o GET)
- **Invocaciones a Modelos / Servicios:** `db->delete`, `db->delete`, `db->delete`
- **Respuesta Operacional:** Retorna estructura Respuesta Backend o renderizado HTML para actualización dinámica de pantalla.



---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-090`**: Gestión de Motivos de Quiebre Automáticos Robot (Estado: Draft)
