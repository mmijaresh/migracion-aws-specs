---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Jefatura"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mantJefatura"
controller: "controllers/cf_mantenimiento/C_bandeja_jefatura.php"
view: "views/vf_mantenimiento/v_bandeja_jefatura.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_JEFATURA"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 179
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_JEFATURA"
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


# Flujo Oficial de Mantenimiento Jefatura (`mantJefatura`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTJEFATURA`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mantJefatura` (`cf_mantenimiento/c_bandeja_jefatura.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para las **Jefaturas Territoriales (`mantJefatura`)** de Red Fija. Esta capacidad gestiona el catálogo oficial de Jefaturas (ej. Lima Norte, Lima Sur, Arequipa, Trujillo), vinculando su asignación geográfica regional, zonales bajo su ámbito y el control de vigencia operativa.

### 1.2 Alcance
Gestión de altas, modificaciones de denominación, habilitación de zonales asociadas y bajas lógicas de Jefaturas en la base de datos Aurora PostgreSQL. Garantiza la integridad de la jerarquía territorial empleada para la adjudicación de EECC, ruteo de Centrales y consolidación de costos de obra.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Territorial / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Jefatura (`mantJefatura`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Asignación de Zonales y Cobertura a Jefaturas | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Soporte Territorial** | `ADMINISTRADOR` / `DESPLIEGUE_SOPORTE` (Permiso `179`) | `fija:maintenance:manage` | Administrar catálogo maestro de Jefaturas, crear registros y actualizar estados |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar la nómina de Jefaturas Territoriales vigentes |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar traza de cambios y variaciones en la estructura de Jefaturas |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de Jefaturas con la estructura organizacional |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento de Jefatura"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento de Jefatura"]) --> act_filters["📋 Cargar Lista de Jefaturas Territoriales Registradas"]
        act_filters --> act_action["🖱️ Consultar Nómina de Jefaturas Activas"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 179"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 179?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Jefaturas desde Tabla jefatura<br>Obtener ID, Descripción, Zonal, Región y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Jefaturas Encontradas?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Jefaturas (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Registros de Jefatura"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Nueva Jefatura o Modificar Nombre/Estado"]
        act_manage --> act_modal_reg["📝 Formular Alta de Jefatura (#modalRegJefatura)"]
        act_manage --> act_modal_edit["✏️ Modificar Parámetros de Jefatura (#modalEditJefatura)"]
    end

    subgraph sub_output ["3. Persistencia y Cierre Operativo"]
        act_modal_reg --> act_save["💾 Guardar Registro de Jefatura en Base de Datos"]
        act_modal_edit --> act_save
        act_save --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Jefatura Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte Territorial
    participant UI as Consola Web Mantenimiento Jefatura
    participant Backend as Controlador Backend de Jefatura
    participant Modelo as Modelo de Jefatura
    participant DB as Base de Datos (jefatura)

    Admin->>UI: 1. Accede a Consola Mantenimiento Jefatura (mantJefatura)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 179 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de Jefaturas
    Admin->>UI: 5. Abre modal para registrar nueva Jefatura (#modalRegJefatura)
    UI->>Backend: 6. Transmite datos de nueva Jefatura (saveJefatura)
    Backend->>Modelo: 7. Registrar nueva Jefatura Territorial
    Modelo->>DB: 8. Insertar registro en tabla jefatura
    DB-->>Modelo: 9. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 10. Retorna idJefatura generado
    Backend-->>UI: 11. Renderiza grilla actualizada en tabla (#contTabla)
    
    Admin->>UI: 12. Edita datos de Jefatura existente (#modalEditJefatura)
    UI->>Backend: 13. Transmite actualización de Jefatura (updateJefatura)
    Backend->>Modelo: 14. Actualizar parámetros en tabla jefatura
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
| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Nombre Jefatura** | `#jefatura` | Campo Texto | Registrar o editar el nombre descriptivo de la Jefatura Territorial |
| **Select Estado Jefatura** | `#estado` | Dropdown Select | Definir el estado operativo (`1` -> ACTIVO, `0` -> INACTIVO) de la Jefatura |
| **Boton Guardar Jefatura** | `#btnSaveJefa` / `onClick` | Botón Primario | Disparar el guardado de la nueva Jefatura en base de datos (`saveJefatura`) |
| **Modal Alta Jefatura** | `#modalRegJefatura` / `openModalRegJefatura` | Ventana Modal | Desplegar el formulario de registro de nueva Jefatura |
| **Modal Edición Jefatura** | `#modalEditJefatura` / `updateJefatura` | Ventana Modal | Desplegar el formulario de edición de Jefatura existente |

### 3.2 Campos y Columnas de la Grilla de Jefaturas (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`jefatura j`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **ID JEFATURA** | `j.idJefatura` | Int (PK) | `9` |
| 2 | **DESCRIPCIÓN JEFATURA** | `j.jefaturaDesc` | Varchar(100) | `LIMA SUR` |
| 3 | **CÓDIGO ZONAL / REGIÓN** | `j.codigo_zonal` | Varchar(10) | `LIM` |
| 4 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (estado = 1) / `INACTIVO` (estado = 0) |
| 5 | **FECHA REGISTRO** | `j.fecha_registro` | Datetime | `2024-01-15 09:00:00` |
| 6 | **ACCIONES** | `btnAcciones` | HTML Buttons | Botones para editar Jefatura, actualizar estado o ver zonales |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta Jefatura** | `#modalRegJefatura` | Registro de Jefatura | Formulario con campo Nombre Jefatura y Selección de Estado |
| **Modal Edición Jefatura** | `#modalEditJefatura` | Edición de Jefatura | Formulario para modificar nombre y estado de Jefatura existente |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `179` (`Mantenimiento Jefatura`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Jefatura Duplicada | La denominación de Jefatura ya existe en el catálogo | Ingresar un nombre de Jefatura único o editar la existente |
| **`MSG-003`** | Sin Permiso DB 179 | Intento de acceso sin Permiso `179` de Mantenimiento Jefatura | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.jefatura.updated.v1` | Notificar a sistemas de ruteo y SAP la actualización de Jefaturas Territoriales |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM jefatura` | Carga del catálogo maestro de Jefaturas y estructura regional |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `179` y scopes JWT (`fija:maintenance:manage`) en `mantJefatura`. |
| **`RN-GLO-002`** | Auditoría e Inmutabilidad de Trazabilidad | Todo cambio en la estructura o denominación de Jefaturas genera un registro inmutable de auditoría. |
| **`RN-FIJ-001`** | Integridad Territorial de Centrales | Toda Central u Obra en Red Fija DEBE pertenecer a una Jefatura Territorial válida en estado `ACTIVO`. |

