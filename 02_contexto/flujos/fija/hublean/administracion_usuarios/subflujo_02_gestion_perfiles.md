---
flow_id: "SUBFLUJO-HUB-010-02"
domain: "fija"
subdomain: "hublean"
status: "APROBADO"
module: "Mantenimiento"
title: "Sub-Flujo 02: Pestaña Adm. Perfil (Gestión de Roles RBAC)"
route: "getAdmUsuario#v-pills-profile"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-PRF-001
  - RN-PRF-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Auditor de Seguridad"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []
child_stories:
  - "HU-FIJ-070"
permission_db_id: 431
fg_modulo: 3
---

# Flujo Oficial de Negocio: Sub-Flujo 02: Pestaña Adm. Perfil (Gestión de Roles RBAC)

> **Identificador Único:** `SUBFLUJO-HUB-010-02`  
> **Dominio / Subdominio:** Fija / HubLean (Co-administración transversal con Dominio +Despliegue)  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario#v-pills-profile`  
> **Controlador Backend:** `controllers/cf_hublean_mantenimiento/C_adm_usuario.php`  
> **Modelo de Datos:** `models/mf_hublean_mantenimiento/m_adm_usuario.php`  
> **Vista de Interfaz:** `views/vf_hublean_mantenimiento/v_adm_usuario.php`  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC (Permiso DB: `431` - Administración de Usuarios)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Permitir a los administradores de seguridad y control de acceso gestionar la definición de perfiles RBAC (`ADM. PERFIL`) y parametrizar de manera desacoplada los permisos granulares a nivel de vistas, módulos y rutas URL autorizadas tanto para el dominio de **Red Fija** como para **+Despliegue**.

### 1.2 Tabla Principal de Perfiles (`#tbAdmPerfil`)
Despliega la lista consolidada de roles y perfiles existentes en la plataforma:

| Columna | Etiqueta UI | Tipo de Dato | Significado y Comportamiento |
| :--- | :--- | :--- | :--- |
| **NRO** | `NRO` | Numérico | Correlativo de la fila. |
| **PERFIL** | `PERFIL` | Texto | Denominación o nombre descriptivo del perfil de acceso. |
| **CANT. USUARIOS ASIGNADOS** | `CANT. USUARIOS ASIGNADOS` | Numérico | Número total de usuarios activos/inactivos que poseen este rol. |
| **ESTADO** | `ESTADO` | Badge (`ACTIVO` / `INACTIVO`) | Condición de vigencia operativa del perfil. |
| **ACCIÓN** | `ACCIÓN` | Barra de Botones | • **Editar (Lápiz):** Abre el modal de configuración con los permisos precargados.<br>• **Ver Detalle (Ojo):** Despliega el modal de usuarios asignados al rol.<br>• **Conmutar Estado (Check/Cruz):** Activa o inhabilita el perfil. |

En la cabecera de la tabla se encuentra el botón **`+ Add`**, el cual abre el modal `#modalRegistroPerfil` para crear un nuevo rol de acceso.

---

### 1.3 Modal de Agregar y Editar Perfil (`#modalRegistroPerfil`)
Permite registrar un nuevo perfil o actualizar uno existente mediante los siguientes campos:

1. **Nombre de Perfil:**  
   Input de texto libre (`#perfil` / `desc_perfil`) para ingresar la denominación del perfil (ej. *"ANALISTA DE CERTIFICACION"*, *"SUPERVISOR PLANTA EXTERNA"*). Cuenta con validación de unicidad en la base de datos (`RN-PRF-001`).
2. **Permisos Fija:**  
   Campo de selección múltiple masiva (`#cmbPermisos` / `arrayPemisos[]`) donde se seleccionan las vistas, módulos, sub-módulos y rutas URL específicas de **Red Fija** a las que el perfil tendrá acceso (Cotización, Crecimiento Vertical, Gestión VR, Mantenimiento, Obras Públicas, Planta Interna, Reportes, etc.).
3. **Permisos Más Despliegue:**  
   Campo de selección múltiple masiva (`#cmbPermisosMasDesp` / `arrayPermisosMasDesp[]`) donde se eligen las vistas, módulos y rutas URL específicas del dominio **+Despliegue** (Bandeja de Obras, Certificación Móvil, Validación de Obras, Mantenimiento Subproyectos, etc.).

Al presionar el botón **Aceptar** (`#btnAceptarRegistroPerfil`), el backend persiste el perfil en la tabla `perfil` e inserta de forma transaccional los identificadores de permisos en las tablas asociativas `perfil_permiso` (Fija) y `perfil_permiso_mas_despliegue` (+Despliegue).

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operacional de Perfiles RBAC (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_pantalla ["1. Vista Principal: Adm. Perfil"]
        start_node(["🟢 Inicio: Clic en Pestaña Adm. Perfil"])
        act_load_grid["📊 Cargar Grilla tbAdmPerfil con Columnas:<br>NRO, PERFIL, CANT. USUARIOS ASIGNADOS, ESTADO, ACCIÓN"]
        act_decision{"❓ ¿Acción Seleccionada?"}
    end

    subgraph sub_creacion ["2. Alta o Edición de Perfil"]
        act_click_add["➕ Clic en Botón + Add o Lápiz (Editar)"]
        modal_profile["📝 Desplegar Modal #modalRegistroPerfil:<br>• Nombre de Perfil: Input texto libre<br>• Permisos Fija: Selector múltiple masivo de URLs/Vistas<br>• Permisos Mas Despliegue: Selector múltiple masivo de URLs/Vistas"]
        act_submit_profile["💾 Presionar Botón Aceptar"]
        gw_check_name{"❓ ¿Nombre de Perfil Ya Existe en BD?"}
        act_err_name["🚫 Alerta: 'Ya existe un perfil registrado con el mismo nombre'"]
        act_save_db["💾 Persistir Perfil en tabla perfil y Relaciones en perfil_permiso"]
    end

    subgraph sub_detalle ["3. Consulta y Conmutación"]
        act_click_eye["👁️ Clic en Ícono Ojo (Ver Detalle)"]
        modal_users["👥 Modal 'Usuarios del perfil': Lista de operadores asociados"]
        act_click_toggle["🔄 Clic en Check/Cruz: Conmutar Estado Activo/Inactivo"]
        act_update_status["💾 Actualizar flg_estado en base de datos"]
    end

    subgraph sub_cierre ["4. Cierre y Trazabilidad"]
        act_log_trans["📝 Escribir Evento en Log de Auditoría"]
        act_refresh["🔄 Recargar Grilla tbAdmPerfil"]
        end_node(["🔴 Fin: Matriz RBAC Actualizada"])
    end

    start_node --> act_load_grid
    act_load_grid --> act_decision

    act_decision -->|"+ Add / Editar"| act_click_add
    act_click_add --> modal_profile
    modal_profile --> act_submit_profile
    act_submit_profile --> gw_check_name

    gw_check_name -->|"Sí"| act_err_name
    gw_check_name -->|"No"| act_save_db
    act_save_db --> act_log_trans

    act_decision -->|"Ver Detalle (Ojo)"| act_click_eye
    act_click_eye --> modal_users

    act_decision -->|"Estado (Check/Cruz)"| act_click_toggle
    act_click_toggle --> act_update_status
    act_update_status --> act_log_trans

    act_log_trans --> act_refresh
    act_refresh --> end_node
```

---

## 3. Matriz de Componentes UI y Especificación Técnica

### 3.1 Controles e Inputs de Pantalla

| ID Elemento HTML | Etiqueta / Control UI | Tipo Componente | Función y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#tbAdmPerfil` | Grilla de Perfiles | DataGrid | Muestra `NRO`, `PERFIL`, `CANT. USUARIOS ASIGNADOS`, `ESTADO`, `ACCIÓN`. |
| `#btnAddPerfil` | Botón `+ Add` | Button Primary | Despliega `#modalRegistroPerfil` en modo inserción limpia. |
| `#perfil` | Nombre de Perfil | Input Text libre | Denominación textual del rol. Requiere validación de unicidad. |
| `#cmbPermisos` | Permisos Fija | Select2 Múltiple | Catálogo de vistas, módulos y rutas URL del dominio Fija. |
| `#cmbPermisosMasDesp` | Permisos Mas Despliegue | Select2 Múltiple | Catálogo de vistas, módulos y rutas URL del dominio +Despliegue. |
| `#btnAceptarRegistroPerfil` | Aceptar | Button Submit | Ejecuta la inserción o actualización transaccional en backend. |

---

## 4. Reglas de Negocio Vinculadas

| Código | Regla de Negocio | Tipo | Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-GLO-001`** | **Unicidad de Denominación de Perfil** | Integridad | No se permite registrar dos perfiles con el mismo nombre en la tabla `perfil`. |
| **`RN-GLO-002`** | **Desacoplamiento de Permisos Cross-Domain** | Arquitectura | La asignación de permisos para Fija y para +Despliegue se almacena en tablas relacionales separadas. |
| **`RN-PRF-001`** | **Asignación Múltiple Masiva de Permisos** | Usabilidad / Seguridad | Permite seleccionar simultáneamente múltiples rutas y módulos para un rol sin límite artificial de selecciones. |
| **`RN-PRF-002`** | **Impacto Inmediato en Sesión** | Autorización | Toda modificación de permisos entra en vigencia a partir del siguiente inicio de sesión o renovación de token del usuario asignado. |

---

## 5. Escenarios de Excepción y Notificaciones

| Código | Disparador del Error | Comportamiento del Sistema | Mensaje Desplegado en Pantalla |
| :--- | :--- | :--- | :--- |
| `EX-PRF-001` | Intento de guardar un perfil con nombre ya registrado. | Bloquea la inserción y mantiene el formulario activo. | *"Ya existe un perfil registrado con el mismo nombre"* |
| `EX-PRF-002` | Envío de formulario con el nombre de perfil vacío. | Resalta el campo en rojo y detiene el guardado. | *"Debe ingresar un nombre para el perfil."* |
| `EX-PRF-003` | Inactivación de un perfil con usuarios asignados. | Alerta de advertencia sobre impacto en usuarios activos y solicita confirmación. | *"El perfil tiene usuarios asociados. ¿Está seguro de inactivarlo?"* |
