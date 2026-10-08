---
title: "Flujo Operativo de Mantenimiento de Switch Envio Siom"
domain: "fija"
subdomain: "mantenimiento/siom"
route: "getSwitchSiom"
controller: "controllers/cf_liquidacion/C_switch_siom.php"
view: "views/vf_liquidacion/v_switch_siom.php"
model: "models/mf_liquidacion/m_switch_siom.php"
rbac_permission: "ID_PERMISO_HIJO_SWITCH_ENVIO_SIOM"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

flow_id: "FL-FIJ-MANT-SWITCH_ENVIO_SIOM"
version: "1.0.0"
parent_flow: FL-FIJ-PADRE-236
name: "Flujo Atómico - Switch de Envió SIOM"
application: HubLean
status: IN_REVIEW
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001

permission_db_id: 146
fg_modulo: 4
---


# Flujo Oficial de Switch de Envió SIOM (`getSwitchSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETSWITCHSIOM`  
> **Flujo Padre:** `FL-FIJ-PADRE-236` (`SIOM`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `getSwitchSiom` (`cf_liquidacion/c_switch_siom.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para el **Switch de Envió SIOM (`getSwitchSiom`)** en Red Fija. Este módulo controla la activación, vigencia por fecha de inicio y habilitación del envío automático de solicitudes de obra hacia la plataforma externa SIOM (Sistema de Información de Obras y Mantenimiento), parametrizado según Subproyecto (ej. *JUMPEO IPTV*, *AP WIRELESS*), Empresa Colaboradora (EECC) y Jefatura Zonal (ej. *AYACUCHO*, *LIMA*).

### 1.2 Alcance
Configuración de parámetros de transmisión asíncrona hacia SIOM, registro de fechas efectivas de inicio de integración por contrata, filtrado por jefaturas y subproyectos, edición de fechas de conmutación y habilitación de switches en la base de datos Aurora PostgreSQL (`switch_siom`).

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor SIOM / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Configuración de Switch Envió SIOM (`getSwitchSiom`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Transmisión Asíncrona de Órdenes a SIOM | **I** (Informed) | **A** (Accountable) | **C** (Consulted) | **R** (Responsible) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Gestor SIOM** | `ADMINISTRADOR` / `CAP` (Permiso `146`) | `fija:maintenance:manage` | Configurar los parámetros de conmutación de envío a SIOM por subproyecto y EECC |
| **Gestor de Obra / Supervisor** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Consultar la disponibilidad del switch de envío SIOM por jefatura zonal |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar las fechas de inicio de transmisión activa de órdenes SIOM |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona y transmisión de eventos de obra hacia SIOM |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Switch Envió SIOM"]
        st_start(["🟢 Inicio: Acceso a Consola Switch Envió SIOM"]) --> act_filters["📋 Filtrar Registros por Subproyecto, EECC y Jefatura Zonal"]
        act_filters --> act_action["🖱️ Consultar Estado de Conmutadores Configurados"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 146"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 146?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Conmutadores desde Tabla switch_siom<br>Obtener Subproyecto, EECC, Jefatura y Fecha Efectiva de Inicio"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Registros de Conmutación?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Conmutadores SIOM (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Registros Encontrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Nuevo Switch o Modificar Fecha"]
        act_manage --> act_modal["📝 Formular Registro o Edición de Conmutador (#modalEditarSwitch)"]
    end

    subgraph sub_output ["3. Persistencia y Habilitación de Integración SIOM"]
        act_modal --> act_save["💾 Guardar Configuración de Switch en Base de Datos"]
        act_save --> act_sync["🔗 Habilitar o Suspender Envío Automático de Órdenes a SIOM"]
        act_sync --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Switch Envió SIOM Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor SIOM / Administrador
    participant UI as Consola Web Switch Envió SIOM
    participant Backend as Controlador Backend de Switch SIOM
    participant Modelo as Modelo de Conmutación SIOM
    participant DB as Base de Datos (switch_siom)

    Gestor->>UI: 1. Accede a Consola Switch Envió SIOM (getSwitchSiom)
    UI->>Backend: 2. Petición GET para cargar la consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 146 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con filtros de subproyecto, EECC y jefatura
    Gestor->>UI: 5. Hace clic en Registrar para configurar nueva conmutación
    UI-->>Gestor: 6. Despliega modal de registro (#modalEditarSwitch)
    
    Gestor->>UI: 7. Selecciona Subproyecto, EECC, Jefatura y Fecha de Inicio y confirma
    UI->>Backend: 8. Transmite parámetros de conmutación
    Backend->>Modelo: 9. Validar no duplicidad de switch para la combinación de contrata
    Modelo->>DB: 10. Persistir registro en tabla switch_siom
    DB-->>Modelo: 11. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 12. Retorna resultado de operación
    Backend-->>UI: 13. Actualiza grilla (#contTabla) y habilita el flujo de envío a SIOM
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Subproyecto Filtro** | `#cmbSubProyectoFiltro` | Dropdown Select | Filtrar los conmutadores por Subproyecto de Red Fija |
| **Select EECC Filtro** | `#cmbEccFiltro` | Dropdown Select | Filtrar la grilla por Empresa Colaboradora contratista |
| **Select Jefatura Filtro** | `#cmbJefaturaFiltro` | Dropdown Select | Filtrar por Jefatura Zonal (*AYACUCHO*, *LIMA*, etc.) |
| **Botón Registrar** | `#btnRegistrarSwitch` / `openModalRegistro` | Botón Acción Header | Abrir el modal de configuración de nuevo switch de envío |
| **Select Subproyecto Modal** | `#validaSubProyecto` | Dropdown Select | Seleccionar el Subproyecto destinatario del envío SIOM |
| **Select EECC Modal** | `#validaEmpresaColab` | Dropdown Select | Seleccionar la Empresa Colaboradora autorizada |
| **Input Fecha Inicio** | `input[name="fecha"]` | Datepicker | Definir la fecha efectiva de inicio de transmisión de órdenes |

### 3.2 Campos y Columnas de la Grilla de Switches SIOM (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`switch_siom s`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **SUBPROYECTO** | `sb.subProyectoDesc` | Varchar(100) | `JUMPEO IPTV` / `AP WIRELESS` |
| 2 | **EMPRESA COLABORADORA** | `e.empresaColabDesc` | Varchar(100) | `CAM PERU S.A.` / `LARI` |
| 3 | **JEFATURA** | `s.jefatura` | Varchar(50) | `AYACUCHO` / `LIMA` |
| 4 | **FECHA INICIO** | `DATE(s.fecha)` | Date | `2026-08-01` |
| 5 | **ACCION** | `idSwitchSiom` | HTML Button | Botón **Editar** para modificar la fecha efectiva de inicio |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Registrar/Editar Switch** | `#modalEditarSwitch` | Registro / Edición | Formulario con SubProyecto, Empresa Colaboradora, Jefatura y Fecha |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `146` (`Switch Envio SIOM`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la configuración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Switch Duplicado | Ya existe un switch activo para esa combinación de Subproyecto, EECC y Jefatura | Modificar la fecha del switch existente en lugar de registrar uno nuevo |
| **`MSG-003`** | Sin Permiso DB 146 | Intento de acceso sin Permiso `146` de Switch Envio SIOM | Solicitar perfil de Gestor SIOM o Administrador |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Plataforma Externa SIOM** | Transmisión API REST / SOAP | Enlace síncrono/asíncrono | Enviar órdenes de trabajo de liquidación de obra cuando el switch está activo |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.switchSiom.updated.v1` | Notificar a los orquestadores el cambio de estado de conmutación de envíos SIOM |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM switch_siom` | Lectura de estado de conmutación durante la creación de expedientes de obra |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `146` y scopes JWT (`fija:maintenance:manage`) en `getSwitchSiom`. |
| **`RN-GLO-002`** | Auditoría Transaccional de Conmutación | Todo cambio de fecha o estado en `switch_siom` DEBE registrar traza de auditoría inmutable. |
| **`RN-FIJ-001`** | Validación de Fecha Efectiva SIOM | Una obra solo se transmite a SIOM si la fecha actual es mayor o igual a la `fecha` definida en el switch activo. |
