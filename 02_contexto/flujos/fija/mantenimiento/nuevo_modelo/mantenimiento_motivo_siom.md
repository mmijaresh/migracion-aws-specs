---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Motivo Siom"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "getMantenimientoMotivoSiom"
controller: "controllers/cf_mantenimiento/C_mantenimiento_motivo_siom.php"
view: "views/vf_mantenimiento/v_mantenimiento_motivo_siom.php"
model: "models/mf_mantenimiento/m_mantenimiento_motivo_siom.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_MOTIVO_SIOM"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 225
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_MOTIVO_SIOM"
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


# Flujo Oficial de Mantenimiento Motivo Siom (`getMantenimientoMotivoSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETMANTENIMIENTOMOTIVOSIOM`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getMantenimientoMotivoSiom` (`cf_pqt_mantenimiento/C_motivo_siom.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para los **Motivos de Cancelación y Quiebre SIOM (`getMantenimientoMotivoSiom`)** en Red Fija. Esta capacidad gestiona la catalogación oficial de causas de rechazo, justificaciones de quiebre operativo y motivos de devolución de órdenes de trabajo reportadas en el sistema SIOM durante el flujo de diseño, licencias y ejecución de obras.

### 1.2 Alcance
Gestión de altas, edición de justificaciones, asignación de etapas del flujo operativo y bajas lógicas de Motivos SIOM en la base de datos Aurora PostgreSQL. Garantiza que las auditorías de quiebres y rechazos de liquidación de obras cuenten con causas estandarizadas vinculadas a las reglas de negocio de Red Fija.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor SIOM / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento Motivo SIOM (`getMantenimientoMotivoSiom`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Asignación de Motivo SIOM a Etapas de Obra | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor SIOM / Administrador** | `ADMINISTRADOR` / `VALI_PQT` (Permiso `225`) | `fija:maintenance:manage` | Administrar catálogo de motivos SIOM, crear justificaciones y actualizar estados |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar la lista de motivos SIOM autorizados para justificar quiebres |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar traza de rechazos SIOM registrados por las EECC |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de motivos SIOM con la plataforma telefónica |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Motivo SIOM"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Motivo SIOM"]) --> act_filters["📋 Cargar Lista de Motivos de Cancelación y Quiebre SIOM"]
        act_filters --> act_action["🖱️ Consultar Catálogo de Motivos SIOM Activos"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 225"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 225?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Motivos desde Tabla motivo_siom<br>Obtener ID Motivo, Justificación, Etapa de Obra y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Motivos SIOM Registrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Motivos SIOM (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Motivos Registrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Nuevo Motivo SIOM o Editar Estado"]
        act_manage --> act_modal_reg["📝 Formular Alta de Motivo SIOM (#modalRegMotivoSiom)"]
        act_manage --> act_modal_edit["✏️ Modificar Motivo SIOM (#modalEditMotivoSiom)"]
    end

    subgraph sub_output ["3. Persistencia y Cierre Operativo"]
        act_modal_reg --> act_save["💾 Guardar Motivo SIOM en Base de Datos"]
        act_modal_edit --> act_save
        act_save --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento Motivo SIOM Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor SIOM / Administrador
    participant UI as Consola Web Mantenimiento Motivo SIOM
    participant Backend as Controlador Backend Motivo SIOM
    participant Modelo as Modelo Motivo SIOM
    participant DB as Base de Datos (motivo_siom)

    Gestor->>UI: 1. Accede a Consola Motivo SIOM (getMantenimientoMotivoSiom)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 225 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de motivos SIOM
    Gestor->>UI: 5. Registra nuevo motivo de quiebre SIOM (#modalRegMotivoSiom)
    UI->>Backend: 6. Transmite datos de nuevo motivo SIOM (saveMotivoSiom)
    Backend->>Modelo: 7. Registrar motivo SIOM en catálogo
    Modelo->>DB: 8. Insertar registro en tabla motivo_siom
    DB-->>Modelo: 9. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 10. Retorna idMotivoSiom generado
    Backend-->>UI: 11. Renderiza grilla actualizada en tabla (#contTabla)
    
    Gestor->>UI: 12. Edita motivo SIOM existente (#modalEditMotivoSiom)
    UI->>Backend: 13. Transmite actualización de motivo (updateMotivoSiom)
    Backend->>Modelo: 14. Actualizar descripción o estado en tabla motivo_siom
    Modelo->>DB: 15. Persistir cambios en almacenamiento
    DB-->>Modelo: 16. Confirmación de actualización exitosa
    Modelo-->>Backend: 17. Retorna confirmación de actualización
    Backend-->>UI: 18. Actualiza grilla y despliega notificación de confirmación
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modalEditar` | Componente Modal | `VENTANA EDITAR` | Permite gestionar la operación y captura de datos de EDITAR. |
| Ventana Modal `#modalIngresar` | Componente Modal | `VENTANA INGRESAR` | Permite gestionar la operación y captura de datos de INGRESAR. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Justificación SIOM** | `#descMotivoSiom` | Campo Texto | Registrar o editar la denominación del motivo de rechazo SIOM |
| **Select Etapa de Obra** | `#selectEtapaSiom` | Dropdown Select | Asignar la fase operativa (Diseño, Licencias, Ejecución) donde aplica |
| **Boton Guardar Motivo** | `#btnSaveMotivoSiom` / `onClick` | Botón Primario | Disparar la persisencia del motivo SIOM en base de datos (`saveMotivoSiom`) |
| **Modal Alta Motivo SIOM** | `#modalRegMotivoSiom` / `openModalRegMotivoSiom` | Ventana Modal | Desplegar el formulario de registro de nuevo motivo SIOM |
| **Modal Edición Motivo SIOM** | `#modalEditMotivoSiom` / `getEditMotivoSiom` | Ventana Modal | Desplegar la ventana para editar justificación o inactivar el motivo |

### 3.2 Campos y Columnas de la Grilla de Motivos SIOM (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`motivo_siom ms`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **ID MOTIVO SIOM** | `ms.idMotivoSiom` | Int (PK) | `32` |
| 2 | **DESCRIPCIÓN MOTIVO** | `ms.motivoDesc` | Varchar(100) | `RECHAZO POR FALTA DE FACILIDADES TÉCNICAS EN PLANTA` |
| 3 | **ETAPA DE OBRA** | `ms.etapaDesc` | Varchar(50) | `EJECUCIÓN DE OBRA` |
| 4 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (estado = 1) / `INACTIVO` (estado = 0) |
| 5 | **FECHA REGISTRO** | `ms.fecha_registro` | Datetime | `2024-03-01 11:15:00` |
| 6 | **ACCIONES** | `btnAcciones` | HTML Buttons | Botones para editar motivo, actualizar estado o asociar reglas |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta Motivo SIOM** | `#modalRegMotivoSiom` | Registro de Motivo | Formulario con Descripción de Motivo, Etapa y Estado |
| **Modal Edición Motivo SIOM** | `#modalEditMotivoSiom` | Edición de Motivo | Formulario para modificar justificación y estado de motivo existente |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `225` (`Mantenimiento Motivo Siom`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Motivo SIOM Duplicado | La denominación del motivo SIOM ya existe en el catálogo | Registrar un motivo con denominación diferenciada |
| **`MSG-003`** | Sin Permiso DB 225 | Intento de acceso sin Permiso `225` de Mantenimiento Motivo SIOM | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.motivoSiom.updated.v1` | Notificar a la plataforma SIOM Telefónica la homologación de motivos de quiebre |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM motivo_siom` | Carga del catálogo maestro de motivos de rechazo y cancelación SIOM |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `225` y scopes JWT (`fija:maintenance:manage`) en `getMantenimientoMotivoSiom`. |
| **`RN-GLO-002`** | Auditoría e Inmutabilidad de Trazabilidad | Todo cambio en los motivos SIOM homologados genera un registro inmutable de auditoría. |
| **`RN-FIJ-001`** | Homologación de Quiebres SIOM | Todo reporte de quiebre o rechazo de obra enviado a SIOM DEBE utilizar un Motivo SIOM válido y en estado `ACTIVO`. |

