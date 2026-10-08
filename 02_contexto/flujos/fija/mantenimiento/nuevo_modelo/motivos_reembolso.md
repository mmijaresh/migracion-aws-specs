---
title: "Flujo Operativo de Mantenimiento de Motivos Reembolso"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "Reembolso/Motivos"
controller: "controllers/cf_reembolso/C_reembolso.php"
view: "views/vf_reembolso/v_reembolso.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MOTIVOS_REEMBOLSO"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 429
fg_modulo: 3
flow_id: "FL-FIJ-MANT-MOTIVOS_REEMBOLSO"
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


# Flujo Oficial de Motivos de Reembolso (`Reembolso/Motivos`)

> **Identificador del Flujo:** `FL-FIJ-RT-REEMBOLSO_MOTIVOS`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `Reembolso/Motivos` (`cf_fija/C_Reembolso/Motivos.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para los **Motivos de Reembolso de Licencias y Gastos (`Reembolso/Motivos`)** en Red Fija. Esta capacidad gestiona la catalogación oficial de motivos de aprobación, validaciones jerárquicas (ej. *Validado Por Gerente*, *Validado Por Director*) y causales de rechazo (ej. *No Se Generó Por Falta De Presupuesto*) que sustentan los flujos de rendición económica de licencias municipales abonadas por las Empresas Colaboradoras (EECC).

### 1.2 Alcance
Catalogación de causas de validación y rechazo por tipo de motivo (`Validación`, `Rechazo`, `Aprobación`), control del flag de sistema, asignación de estado (`Activo` / `Inactivo`) y bajas lógicas en la base de datos Aurora PostgreSQL. Garantiza la trazabilidad legal y financiera en las solicitudes de reembolso tramitadas en el módulo `v_reembolso`.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Financiero / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Motivos de Reembolso (`Reembolso/Motivos`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Selección de Motivo en Rendición de Reembolso | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor Financiero / Administrador** | `ADMINISTRADOR` / `DESPLIEGUE_SOPORTE` (Permiso `429`) | `fija:maintenance:manage` | Administrar catálogo de motivos de reembolso, crear ítems y clasificar tipos |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar motivos habilitados al formular solicitudes de reembolso de licencias |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar consistencia de las causales de rechazo o aprobación de reembolsos |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de estados de reembolso con contabilidad SAP |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Motivos de Reembolso"]
        st_start(["🟢 Inicio: Acceso a Consola Motivos de Reembolso"]) --> act_filters["📋 Cargar Catálogo de Motivos de Validación y Rechazo"]
        act_filters --> act_action["🖱️ Consultar Nómina de Motivos Registrados"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 429"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 429?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Motivos desde Tabla motivo_reembolso<br>Obtener Nombre Motivo, Tipo Validación/Rechazo, Flag Sistema y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Motivos Registrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Motivos de Reembolso (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Motivos Encontrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Crear Nuevo Motivo o Editar Parámetros"]
        act_manage --> act_modal_reg["📝 Formular Alta de Nuevo Motivo (#modalNuevoMotivoReembolso)"]
        act_manage --> act_modal_edit["✏️ Modificar Nombre, Tipo o Estado del Motivo (#modalEditMotivoReembolso)"]
    end

    subgraph sub_output ["3. Persistencia y Vinculación Financiera"]
        act_modal_reg --> act_save["💾 Guardar Motivo de Reembolso en Base de Datos"]
        act_modal_edit --> act_save
        act_save --> act_reembolso["🔗 Habilitar Motivo para Flujos de Validación y Rechazo en Módulo de Reembolsos"]
        act_reembolso --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Motivos de Reembolso Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Financiero / Administrador
    participant UI as Consola Web Motivos de Reembolso
    participant Backend as Controlador Backend de Reembolsos
    participant Modelo as Modelo de Motivos de Reembolso
    participant DB as Base de Datos (motivo_reembolso)

    Gestor->>UI: 1. Accede a Consola Motivos de Reembolso (Reembolso/Motivos)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 429 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de motivos
    Gestor->>UI: 5. Hace clic en Editar sobre un motivo de reembolso
    UI->>Backend: 6. Obtener datos del motivo seleccionado
    Backend->>Modelo: 7. Consultar motivo por identificador
    Modelo->>DB: 8. Consultar datos de nombre, tipo y estado en base de datos
    DB-->>Modelo: 9. Retorna registro del motivo de reembolso
    Modelo-->>Backend: 10. Retorna entidad de motivo
    Backend-->>UI: 11. Despliega modal de edición (#modalEditMotivoReembolso)
    
    Gestor->>UI: 12. Modifica Nombre, Tipo (Validación/Rechazo) o Estado y guarda
    UI->>Backend: 13. Transmite actualización de motivo de reembolso
    Backend->>Modelo: 14. Actualizar parámetros en catálogo de motivos
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de registro
    Backend-->>UI: 18. Actualiza grilla y despliega confirmación de guardado
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Buscar Registros** | `.inputSearchGlobal` | Campo Búsqueda | Filtrar motivos en tiempo real por nombre o tipo |
| **Boton Nuevo Item** | `#btnNuevoItem` / `showModalNuevoItem` | Botón Acción Header | Desplegar el modal para registrar un nuevo motivo de reembolso |
| **Input Nombre Motivo** | `#inputNombreMotivo` | Campo Texto | Registrar la denominación del motivo (ej. *Validado Por Gerente*, *No Se Generó Por Falta De Presupuesto*) |
| **Select Tipo Motivo** | `#selectTipoMotivo` | Dropdown Select | Clasificar el motivo por su rol operativo (`Validación`, `Rechazo`, `Aprobación`) |
| **Select Estado Motivo** | `#selectEstadoMotivo` | Dropdown Select | Definir el estado del motivo (`Activo` / `Inactivo`) |

### 3.2 Campos y Columnas de la Grilla de Motivos (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`motivo_reembolso mr`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **NOMBRE** | `mr.nombre_motivo` | Varchar(100) (PK) | `Validado Por Gerente` / `No Se Genero Por Falta De Ppt` |
| 2 | **ESTADO** | `desc_estado` | Varchar(20) | `Activo` (1) / `Inactivo` (0) |
| 3 | **TIPO** | `mr.tipo_motivo` | Varchar(50) | `Validación` / `Rechazo` / `Aprobación` |
| 4 | **SISTEMA** | `mr.flg_sistema` | Varchar(5) | `Sí` / `No` |
| 5 | **ACCION** | `openModalEditMotivo` | HTML Button | Botón **Editar** para abrir el modal de actualización de parámetros |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta/Edición Motivo** | `#modalEditMotivoReembolso` | Registro / Edición | Formulario con Nombre del Motivo, Tipo (Validación/Rechazo) y Estado |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `429` (`Motivos de Reembolso`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Motivo Duplicado | La denominación del motivo de reembolso ya se encuentra registrada | Modificar el nombre o actualizar el registro existente |
| **`MSG-003`** | Sin Permiso DB 429 | Intento de acceso sin Permiso `429` de Motivos de Reembolso | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Módulo de Reembolso (`v_reembolso`)** | Integración Interna BD | Foreign Key `id_motivo_reembolso` | Proporcionar el catálogo de justificaciones para la validación o rechazo de solicitudes |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.motivoReembolso.updated.v1` | Notificar a sistemas financieros el catálogo actualizado de motivos de rendición |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM motivo_reembolso` | Carga del catálogo maestro de motivos de validación y rechazo de reembolso |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `429` y scopes JWT (`fija:maintenance:manage`) en `Reembolso/Motivos`. |
| **`RN-GLO-002`** | Inmutabilidad de Motivos de Sistema | Los motivos flagged como `SISTEMA = Sí` no pueden ser eliminados para preservar la coherencia del workflow. |
| **`RN-FIJ-001`** | Justificación Obligatoria de Rechazo | Toda solicitud de reembolso denegada DEBE asociar obligatoriamente un Motivo de Reembolso de tipo `Rechazo` en estado `Activo`. |

