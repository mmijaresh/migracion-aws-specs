---
flow_id: FLUJO-SIT-CELL-001
name: Flujo Oficial de Consulta Multicriterio, Paginación y Exportación de Inventario de Celdas
domain: sites_inventory
application: Sites Inventory / Cell Inventory
version: 1.0.0
status: APROBADO
participants:
  - Usuario Operativo / Ingeniero RF / Gestor de Red (Usuario RBAC)
  - Microfrontend Angular (Módulo Cell Inventory)
  - Backend ms-cell-inventory (Spring Boot 3 en AWS)
  - Base de Datos cell_inventory_db_dev (PostgreSQL Aurora)
---

# Flujo Oficial de Consulta Multicriterio, Paginación y Exportación de Inventario de Celdas

> **Identificador del Flujo:** `FLUJO-SIT-CELL-001`  
> **Dominio de Negocio:** `sites_inventory`  
> **Módulo Funcional:** Cell Inventory / `Vista de Listado General de Celdas`  
> **Microservicio Destino:** `ms-cell-inventory` (con soporte analítico para reportes masivos)  
> **Base de Datos:** `cell_inventory_db_dev` (Tablas: `celdas`, `sitios`, `modelo_antenas`, `equipos_celda`, `controladores`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir y estandarizar el ciclo operativo de consulta masiva, filtrado dinámico multicriterio, navegación con scroll horizontal de 42 columnas técnicas, exportación asíncrona dual a formato CSV y despacho contextual hacia edición y auditoría para las celdas móviles de la red de telecomunicaciones a nivel nacional.

### 1.2 Alcance
Abarca las operaciones de:
1. **Acceso Seguro por RBAC:** Validación del permiso `Visualizar celdas` y aplicación de la segregación por empresa colaboradora (`RN-SIT-005` y `RN-SIT-084`).
2. **Carga Base y Paginación:** Carga inicial paginada a 20 registros con contador general y desplazamiento horizontal (`RN-SIT-087`).
3. **Filtrado Bajo Demanda:** Despliegue de filtros fijos y dinámicos (+ MÁS), ejecución explícita al presionar "FILTRAR" o tecla Enter (`RN-SIT-085`, `RN-SIT-086`) y ordenamiento homologado por 6 criterios.
4. **Restablecimiento (LIMPIAR):** Blanqueo de criterios y recarga base manteniendo filtros avanzados activos (`RN-SIT-091`).
5. **Exportación Dual CSV:** Descarga streaming de "REPORTE DE CELDAS" (42 columnas técnicas) y "REPORTE GEO" (geolocalización) respetando filtros activos (`RN-SIT-088`).
6. **Navegación Contextual Controlada:** Invocación a edición técnica individual (`HU-SIT-033`) condicionada a permiso `Editar celdas` con Poka-Yoke de UI (`RN-SIT-089`), y acceso a la bitácora de auditoría histórica (`HU-SIT-034` / `RN-SIT-090`).

### 1.3 Matriz RACI

| Actividad Operativa | Ingeniero RF / Gestor Red | Contratista (EECC) | Frontend Angular (UI) | ms-cell-inventory | DB Aurora |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso a Cell Inventory (`RN-SIT-084`)** | **R** | **R** | C | **R** | C |
| **Configuración de Filtros (+ MÁS)** | **R** | **R** | C | - | - |
| **Disparo de Consulta FILTRAR (`RN-SIT-085`)** | **R** | **R** | C | **A / R** | **R** |
| **Reset de Criterios LIMPIAR (`RN-SIT-091`)** | **R** | **R** | C | **R** | **R** |
| **Exportación CSV Dual (`RN-SIT-088`)** | **R** | **R** | C | **A / R** | **R** |
| **Apertura Editar Celda (`RN-SIT-089`)** | **R** (si posee permiso) | **R** (si posee permiso) | **A / R** | C | - |
| **Consulta Ver Log (`RN-SIT-090`)** | **R** | **R** | C | **R** | **R** |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Ingeniero RF / Gestor de Red / Contratista"]
        start_node(["🟢 Inicio: Consulta Cell Inventory"])
        act_nav["📋 Navegación: Sidebar > Cell Inventory"]
        act_view_grid["📋 Visualizar Grilla de Celdas (20 reg/pág)<br>y Filtros Fijos: Celda y Código Único"]
        decision_accion{"¿Qué acción<br>desea ejecutar?"}
        
        %% Acción 1: Filtrar
        act_mas_filtros["📋 Desplegar '+ MÁS' y seleccionar campos:<br>Estación, Nodo, Vendor, Banda, etc."]
        act_enter_filter["📋 Presionar 'FILTRAR' o tecla Enter"]
        
        %% Acción 2: Limpiar
        act_click_limpiar["📋 Clic en botón 'LIMPIAR'"]
        
        %% Acción 3: Exportar
        act_click_exp_celdas["📋 Clic en 'REPORTE DE CELDAS'"]
        act_click_exp_geo["📋 Clic en 'REPORTE GEO'"]
        
        %% Acción 4: Fila Contextual
        act_click_row_menu["📋 Clic en botón Acción (⋮) de fila"]
        decision_row_opcion{"¿Opción<br>seleccionada?"}
        act_select_edit["📋 Seleccionar: Editar celda"]
        act_select_log["📋 Seleccionar: Ver Log"]
    end

    subgraph sub_frontend ["Microfrontend Angular 17+"]
        ui_check_rbac{"¿Tiene permiso<br>Visualizar celdas?"}
        ui_hide_sidebar["🔴 Ocultar ítem en sidebar"]
        ui_render_grid["📋 Renderizar tabla 42 columnas,<br>paginador y contador general"]
        ui_show_edit_option{"¿Posee permiso<br>Editar celdas? (Poka-Yoke)"}
        ui_render_edit["📋 Renderizar opción 'Editar celda'"]
        ui_hide_edit["🚫 Ocultar opción 'Editar celda'<br>(Evita error al guardar)"]
        ui_open_modal_edit["📋 Abrir Modal Editar Celda (HU-SIT-033)"]
        ui_open_modal_log["📋 Abrir Vista/Modal Log Celda (HU-SIT-034)"]
        ui_send_filter_req["📋 Enviar GET /api/v1/celdas<br>(Parámetros de búsqueda + paginación)"]
        ui_reset_inputs["📋 Blanquear campos de entrada y selectores"]
        ui_notify_export["📋 Emitir Toast Informativo<br>(MSG-SIT-INF-010 / MSG-SIT-INF-011)"]
    end

    subgraph sub_backend ["Backend ms-cell-inventory / PostgreSQL Aurora"]
        be_eval_empresa["🔒 Aplicar filtro por titularidad<br>de empresa (RN-SIT-005)"]
        be_query_celdas["📋 Consultar celdas con paginación y orden"]
        be_count_total["📋 Calcular Total de Registros Coincidentes"]
        be_stream_csv["📋 Generar descarga streaming CSV<br>(Respetando filtros activos)"]
        be_log_audit["📋 Registrar evento de auditoría de consulta"]
    end

    start_node --> act_nav
    act_nav --> ui_check_rbac
    ui_check_rbac -->|"No"| ui_hide_sidebar
    ui_check_rbac -->|"Sí"| be_eval_empresa
    be_eval_empresa --> be_query_celdas
    be_query_celdas --> be_count_total
    be_count_total --> ui_render_grid
    ui_render_grid --> act_view_grid
    act_view_grid --> decision_accion

    %% Flujo Filtro
    decision_accion -->|"Configurar filtros"| act_mas_filtros
    act_mas_filtros --> act_enter_filter
    decision_accion -->|"Filtrar directo"| act_enter_filter
    act_enter_filter --> ui_send_filter_req
    ui_send_filter_req --> be_query_celdas

    %% Flujo Limpiar
    decision_accion -->|"Restablecer"| act_click_limpiar
    act_click_limpiar --> ui_reset_inputs
    ui_reset_inputs --> be_query_celdas

    %% Flujo Exportación
    decision_accion -->|"Descargar Reporte Celdas"| act_click_exp_celdas
    act_click_exp_celdas --> ui_notify_export
    ui_notify_export --> be_stream_csv

    decision_accion -->|"Descargar Reporte Geo"| act_click_exp_geo
    act_click_exp_geo --> ui_notify_export

    %% Flujo Acciones de Fila
    decision_accion -->|"Acción por Celda"| act_click_row_menu
    act_click_row_menu --> ui_show_edit_option
    ui_show_edit_option -->|"Sí"| ui_render_edit
    ui_show_edit_option -->|"No"| ui_hide_edit
    ui_render_edit --> decision_row_opcion
    decision_row_opcion -->|"Editar celda"| act_select_edit
    decision_row_opcion -->|"Ver Log"| act_select_log
    act_select_edit --> ui_open_modal_edit
    act_select_log --> ui_open_modal_log
```

---

## 3. Estados Operativos y Transiciones

| Estado / Paso | Descripción | Actor Principal | Regla Vinculada |
| :--- | :--- | :--- | :--- |
| **01. Acceso Validado** | Validación de claims JWT, asignación de empresa y renderizado de la interfaz base. | Backend / UI | `RN-SIT-084`, `RN-SIT-005` |
| **02. Consulta Base** | Grilla inicial cargada con 20 registros, contador total y 42 columnas técnicas. | Frontend / Backend | `RN-SIT-087` |
| **03. Filtros Activos** | Panel de búsqueda multicriterio con persistencia en memoria durante la sesión. | Frontend | `RN-SIT-086` |
| **04. Filtrado Ejecutado** | Recuperación de registros coincidentes tras presionar "FILTRAR" o tecla Enter. | Frontend / Backend | `RN-SIT-085` |
| **05. Reset de Criterios** | Restablecimiento de controles a valores vacíos y recarga desde la página 1. | Frontend / Backend | `RN-SIT-091` |
| **06. Exportación Asíncrona**| Generación de archivos CSV con streaming de datos masivos sin desbordar memoria. | Backend | `RN-SIT-088` |
| **07. Apertura de Edición** | Despliegue de modal `EDITAR CELDA` con todos los campos editables para usuarios con permiso. | Frontend | `RN-SIT-089`, `HU-SIT-033` |
| **08. Auditoría Histórica** | Despliegue de bitácora cronológica con comparativa de valores antiguos vs nuevos. | Frontend / Backend | `RN-SIT-090`, `HU-SIT-034` |
