---
flow_id: "SUBFLUJO-HUB-010-04"
domain: "fija"
subdomain: "hublean"
status: "APROBADO"
module: "Mantenimiento"
title: "Sub-Flujo 04: Consultas Cruzadas de Perfiles y Permisos (Fija y Despliegue)"
route: "getAdmUsuario#tabPerfiles"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-REP-001
  - RN-REP-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Auditor de Seguridad y Cumplimiento"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []
child_stories:
  - "HU-FIJ-072"
permission_db_id: 431
fg_modulo: 3
---

# Flujo Oficial de Negocio: Sub-Flujo 04: Consultas Cruzadas de Perfiles y Permisos (Fija y Despliegue)

> **Identificador Único:** `SUBFLUJO-HUB-010-04`  
> **Dominio / Subdominio:** Fija / HubLean (Co-administración transversal con Dominio +Despliegue)  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario#tabPerfiles`  
> **Controlador Backend:** `controllers/cf_hublean_mantenimiento/C_adm_usuario.php`  
> **Modelo de Datos:** `models/mf_hublean_mantenimiento/m_adm_usuario.php`  
> **Vista de Interfaz:** `views/vf_hublean_mantenimiento/v_adm_usuario.php`  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC / Auditor de Seguridad (Permiso DB: `431`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Proveer herramientas analíticas de consulta cruzada, auditoría de privilegios y exportación masiva para verificar la correlación entre perfiles, usuarios asignados y rutas URL autorizadas tanto para el dominio de **Red Fija** como para **+Despliegue**.

---

## 2. Vistas y Pestañas de Reportes Cruzados

El subsistema de consultas se estructura en dos pestañas principales de auditoría:

### 2.1 Pestaña "Perfiles Por Usuario" (Fija / Despliegue)
Permite auditar la concentración de usuarios por cada rol configurado en la plataforma:
* **Estructura de la Tabla:**
  - **Perfil:** Denominación oficial del rol RBAC.
  - **Total de Usuarios:** Contador numérico de cuentas de usuario asignadas a dicho perfil.
  - **Acción (Ícono de Ojo):** Botón interactivo de visualización en cada fila.
* **Modal "Usuarios del perfil" (`#modalProfile`):**
  - Al hacer clic en el ícono de ojo, se despliega una ventana modal con el desglose nominal detallado.
  - Muestra la lista exacta de personas vinculadas, conteniendo: `Nombre Completo`, `Usuario (Login)`, `DNI` y su **`Cargo`** asociado a ese rol.

### 2.2 Pestaña "Permisos Por Perfil" (Fija / Despliegue)
Actúa como la matriz oficial de auditoría de accesos y cobertura de seguridad del sistema:
* **Estructura de la Tabla:**
  - **Perfil:** Nombre del perfil evaluado.
  - **Permisos:** Lista completa de las vistas, submódulos y rutas URL habilitadas para ese rol en la plataforma.
* **Buscador Integrado:**
  - Control de búsqueda en tiempo real que permite filtrar por nombre de perfil o por palabra clave de ruta/módulo específico.
* **Botones Globales de Exportación:**
  - Permite descargar el **"Reporte General Perfiles Por Usuario"** en tres formatos oficiales:
    1. **PDF:** Documento formateado para auditorías internas de seguridad.
    2. **Excel (`.xlsx`):** Matriz completa para análisis operativo y cruces masivos.
    3. **CSV:** Archivo de texto plano delimitado para ingesta en sistemas SIEM corporativos.

---

## 3. Diagrama de Flujo del Proceso

### 3.1 Flujo Operacional de Consultas y Reportes (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_navegacion ["1. Selección de Pestaña de Consulta"]
        start_node(["🟢 Inicio: Acceso a Consultas Cruzadas"])
        act_choice{"❓ ¿Pestaña de Reporte Seleccionada?"}
    end

    subgraph sub_perfiles_usr ["2. Perfiles Por Usuario (Fija / Despliegue)"]
        act_load_pu["📊 Cargar Grilla: Perfil y Total de Usuarios Asignados"]
        act_click_eye["👁️ Clic en Ícono de Ojo en Fila"]
        act_open_modal_users["👥 Abrir Modal 'Usuarios del perfil':<br>Lista de personas, documento, login y cargo"]
    end

    subgraph sub_permisos_prf ["3. Permisos Por Perfil (Fija / Despliegue)"]
        act_load_pp["📊 Cargar Grilla de Auditoría: Perfil y Permisos (URLs Habilitadas)"]
        act_search_filter["🔍 Búsqueda Rápida por Perfil o Ruta URL"]
        act_export_menu{"❓ ¿Exportación de Reporte General?"}
        act_exp_pdf["📄 Generar y Descargar PDF"]
        act_exp_excel["📊 Generar y Descargar Excel"]
        act_exp_csv["📑 Generar y Descargar CSV"]
    end

    start_node --> act_choice
    act_choice -->|"Perfiles Por Usuario"| act_load_pu
    act_choice -->|"Permisos Por Perfil"| act_load_pp

    act_load_pu --> act_click_eye
    act_click_eye --> act_open_modal_users

    act_load_pp --> act_search_filter
    act_load_pp --> act_export_menu
    act_export_menu -->|"PDF"| act_exp_pdf
    act_export_menu -->|"Excel"| act_exp_excel
    act_export_menu -->|"CSV"| act_exp_csv
```

---

## 4. Matriz de Componentes UI y Especificación Técnica

| Vista / Componente | Elemento UI | Tipo Componente | Función Operativa |
| :--- | :--- | :--- | :--- |
| **Perfiles Por Usuario** | `#tbPerfilesPorUsuario` | DataGrid | Muestra `Perfil`, `Total de Usuarios` y botón de ojo. |
| **Perfiles Por Usuario** | `#btnVerUsuariosPerfil` | Botón Ícono (Ojo) | Abre modal `#modalProfile` con detalle nominal. |
| **Modal Detalle** | `#modalProfile` | Modal Dialog | Grilla con `Nombre`, `Usuario`, `DNI`, `Cargo`. |
| **Permisos Por Perfil** | `#tbPermisosPorPerfil` | DataGrid | Muestra `Perfil` y `Permisos` (URLs activas). |
| **Permisos Por Perfil** | `#inputSearchPermisos` | Input Search | Filtro interactivo en tiempo real. |
| **Permisos Por Perfil** | `#btnExportPDF` | Button Export | Descarga reporte general en PDF. |
| **Permisos Por Perfil** | `#btnExportExcel` | Button Export | Descarga reporte general en Excel. |
| **Permisos Por Perfil** | `#btnExportCSV` | Button Export | Descarga reporte general en CSV. |

---

## 5. Reglas de Negocio Vinculadas

| Código | Regla de Negocio | Tipo | Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-REP-001`** | **Consistencia de Conteo de Usuarios** | Integridad | El valor de "Total de Usuarios" debe reflejar con exactitud la cantidad de cuentas activas e inactivas que poseen el perfil vinculado. |
| **`RN-REP-002`** | **Trazabilidad Exhaustiva de Rutas en Auditoría** | Seguridad | La columna `Permisos` debe listar todas las URLs absolutas y relativas asociadas al perfil, garantizando visibilidad completa para auditoría de privilegios. |

---

## 6. Escenarios de Excepción

| Código | Disparador | Comportamiento del Sistema | Mensaje en Pantalla |
| :--- | :--- | :--- | :--- |
| `EX-REP-001` | Perfil sin usuarios asignados (`Total de Usuarios = 0`). | Al pulsar el ícono de ojo, el modal abre informando la ausencia de registros. | *"El perfil seleccionado no cuenta con usuarios asignados actualmente."* |
| `EX-REP-002` | Búsqueda sin coincidencias en buscador de permisos. | Despliega grilla vacía con aviso descriptivo. | *"No se encontraron permisos o perfiles que coincidan con la búsqueda."* |
