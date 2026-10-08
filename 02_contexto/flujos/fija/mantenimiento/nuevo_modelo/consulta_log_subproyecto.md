---
title: "Flujo Operativo de Mantenimiento de Consulta Log Subproyecto"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "getLogSubProyecto"
controller: "controllers/cf_mantenimiento/C_bandeja_log_subproyecto.php"
view: "views/vf_mantenimiento/v_bandeja_log_subproyecto.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_CONSULTA_LOG_SUBPROYECTO"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 369
fg_modulo: 4
flow_id: "FL-FIJ-MANT-CONSULTA_LOG_SUBPROYECTO"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
---


# Flujo Oficial de Consulta Log SubProyecto (`getLogSubProyecto`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETLOGSUBPROYECTO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getLogSubProyecto` (`cf_mantenimiento/c_bandeja_log_subproyecto.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de auditoría y trazabilidad histórica de modificaciones parametrizadas sobre los Subproyectos de Red Fija (`getLogSubProyecto`). La capacidad permite inspeccionar no solo el historial cronológico de cambios de un Subproyecto, sino el **Delta Estructurado de Modificación (`json_movimiento`)**, detallando los atributos exactos alterados (ej. reasignación de EECC, cambio de kit de baremos, partidas activas, o estados del subproyecto) con sus valores anteriores y nuevos.

### 1.2 Alcance
Inspección auditable de cambios contractuales y de configuración sobre la catálogo de subproyectos de Red Fija. Aplica a gestores de mantenimiento, administradores e inspectores de quiebres para verificar qué usuario realizó la modificación, la actividad categorizada, la fecha/hora exacta y el desglose estructurado comparativo del estado previo versus el estado actualizado.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Quiebres (ID 102) | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Consulta Log SubProyecto (`getLogSubProyecto`) | **I** (Informed) | **A** (Accountable) | **R** (Responsible) | **C** (Consulted) |
| Auditoría Delta de Cambio Subproyecto | **I** (Informed) | **A** (Accountable) | **R** (Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor de Obra / Administrador** | `ID: 92 - GESTOR DE OBRA` / `ADMINISTRADOR` | `fija:core:manage` | Consultar bitácora general de subproyectos e inspeccionar deltas JSON de cambio |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Acceso a la vista de auditoría de subproyectos autorizados |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar traza de modificaciones e inconsistencias en la parametrización de subproyectos |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Registro automatizado de eventos de log por cambios de configuración |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Auditoría de Subproyectos"]
        st_start(["🟢 Inicio: Acceso a Consola Consulta Log SubProyecto"]) --> act_filters["📋 Filtrar por Subproyecto, Tipo y Rango de Fechas"]
        act_filters --> act_action["🖱️ Consultar Bitácora Histórica (#btnBuscarLogSubproyecto)"]
    end

    subgraph sub_engine ["2. Procesamiento de Auditoría y Delta de Cambio"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 369?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Historial desde log_subproyecto<br>Extraer Actividad, Usuario, Timestamp y json_movimiento"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Permiso Insuficiente (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Registros de Log Encontrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Bitácora (#contTablaLogSubProyecto)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Registros para los Filtros Aplicados"]
        
        act_render --> act_detail["🔍 Seleccionar Registro e Inspeccionar Delta (#btnVerDetalleLog)"]
        act_detail --> act_parse["🧩 Deserializar Payload json_movimiento<br>Construir Matriz Comparativa (Valor Anterior vs. Valor Nuevo)"]
    end

    subgraph sub_output ["3. Visualización y Cierre de Auditoría"]
        act_parse --> act_show_modal["📱 Visualizar Modal de Detalle de Cambio (#modalDetalleLogSubproyecto)"]
        act_show_modal --> st_end(["🔴 Fin: Auditoría de Cambio de Subproyecto Finalizada"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Gestor / Auditor de Mantenimiento
    participant UI as Consola Web de Auditoría de Subproyectos
    participant Backend as Controlador Backend de Auditoría
    participant Modelo as Modelo m_log_subproyecto
    participant DB as Base de Datos (log_subproyecto)

    Auditor->>UI: 1. Accede a Consola Consulta Log SubProyecto (getLogSubProyecto)
    UI->>Backend: 2. Petición GET para cargar filtros e interfaz inicial
    Backend-->>UI: 3. Retorna vista cargada con selectores de subproyectos y tipos
    
    Auditor->>UI: 4. Selecciona Subproyecto y presiona Buscar (#btnBuscarLogSubproyecto)
    UI->>Backend: 5. Transmite parámetros de búsqueda y rango de fechas
    Backend->>Backend: 6. Valida Permiso RBAC 369 y token de sesión
    
    Backend->>Modelo: 7. Consultar bitácora por idSubProyecto
    Modelo->>DB: 8. Consultar registros históricos de bitácora por identificador de Subproyecto
    DB-->>Modelo: 9. Retorna conjunto de registros con actividad y json_movimiento
    Modelo-->>Backend: 10. Retorna lista estructurada de registros de auditoría
    Backend-->>UI: 11. Renderiza grilla HTML en contenedor #contTablaLogSubProyecto
    
    Auditor->>UI: 12. Hace clic en "Ver Detalle Delta" sobre un registro
    UI->>UI: 13. Deserializa atributo json_movimiento y extrae delta de atributos
    UI-->>Auditor: 14. Despliega modal #modalDetalleLogSubproyecto mostrando valor_anterior vs valor_nuevo
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modalRegAlmacen` | Componente Modal | `VENTANA REGALMACEN` | Permite gestionar la operación y captura de datos de REGALMACEN. |
| Ventana Modal `#contGuardar` | Componente Modal | `VENTANA CONTGUARDAR` | Permite gestionar la operación y captura de datos de CONTGUARDAR. |
| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |
| Ventana Modal `#modalEditAlmacen` | Componente Modal | `VENTANA EDITALMACEN` | Permite gestionar la operación y captura de datos de EDITALMACEN. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Subproyecto** | `#selectSubproyecto` | Dropdown Select2 | Filtrar el log por Subproyecto específico (ej. PEX Bucle, Crecimiento Vertical) |
| **Select Tipo Subproyecto** | `#selectTipoSubproyecto` | Dropdown Select2 | Filtrar el historial por tipología operativa |
| **Boton Búsqueda Log** | `#btnBuscarLogSubproyecto` / `onClick` | Botón Primario | Disparar la consulta de la bitácora histórica en base a los filtros |
| **Contenedor Tabla Grilla** | `#contTablaLogSubProyecto` | Div Dinámico | Desplegar la grilla HTML con Fecha, Usuario, Actividad y Botón de Detalle |
| **Boton Ver Detalle Delta** | `.btnVerDetalleLog` / `onClick` | Botón Acción | Abrir el modal con la matriz comparativa de cambios del `json_movimiento` |

### 3.2 Detalle Estructurado de Cambio (`json_movimiento` / Delta)

| Campo en DB `log_subproyecto` | Tipo de Dato | Propósito en Auditoría | Ejemplo de Valor de Negocio |
| :--- | :--- | :--- | :--- |
| **`idlog_subproyecto`** | Int (PK) | Identificador único secuencial del registro de log | `10542` |
| **`idSubProyecto`** | Int (FK) | Código del Subproyecto alterado | `15` (Crecimiento Vertical B2B) |
| **`idUsuario`** | Int (FK) | ID del usuario que ejecutó la parametrización | `2401` (Gestor Mantenimiento) |
| **`fecha_registro`** | Datetime | Timestamp exacto del cambio registrado | `2026-08-24 12:14:57` |
| **`actividad`** | Varchar(45) | Categoría funcional de la modificación realizada | `Reasignación EECC Predeterminada` |
| **`idTipoSubProyecto`** | Int | Identificador del tipo de subproyecto | `3` |
| **`json_movimiento`** | Text (JSON) | **Delta Exacto de Cambio (Before & After)** | `{"campo": "eecc_default", "valor_anterior": "CAMPER", "valor_nuevo": "LARI"}` |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Detalle Delta Log** | `#modalDetalleLogSubproyecto` | Inspección de Cambio | Muestra tabla comparativa: Atributo Alterado, Valor Anterior y Valor Nuevo |
| **Alerta Sin Registros** | `#alertSinLogSubproyecto` | Notificación | Informa que no existen eventos registrados para el Subproyecto o rango seleccionado |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `369` (`Consulta Log SubProyecto`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la consulta | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Subproyecto Inexistente | El ID especificado no existe en el catálogo | Verificar el código de subproyecto seleccionado |
| **`MSG-003`** | Sin Permisos RBAC | Intento de consulta sin Permiso DB `369` | Solicitar asignación de perfil autorizador al administrador |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.logSubproyecto.audited.v1` | Notificar a sistemas de analítica la auditoría de cambio realizada |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL Indexada | `SELECT FROM log_subproyecto` | Recuperar registros históricos y el delta JSON de modificación |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de scopes JWT (`fija:core:manage` / `fija:core:audit`) y Permiso DB `369` en `getLogSubProyecto`. |
| **`RN-GLO-002`** | Auditoría e Inmutabilidad de Log | El registro en `log_subproyecto` es de solo lectura (insert-only) e inmutable para garantizar la trazabilidad legal y técnica. |
| **`RN-FIJ-001`** | Trazabilidad Delta de Subproyecto | Toda modificación de parámetros de un subproyecto (EECC, Baremos, Partidas, Tipos) DEBE registrar el payload delta `json_movimiento` especificando el estado anterior y nuevo. |

