---
flow_id: FLUJO-SIT-ANT-001
name: Flujo Oficial de Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas
domain: sites_inventory
application: Sites Inventory / Cell Inventory
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue Móvil / Soporte Administrador (Usuario RBAC)
  - Microfrontend Angular (Módulo Cell Inventory)
  - Backend ms-cell-inventory (Spring Boot 3 en AWS)
  - Base de Datos cell_inventory_db_dev (PostgreSQL Aurora)
---

# Flujo Oficial de Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas

> **Identificador del Flujo:** `FLUJO-SIT-ANT-001`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Radiodifusión / `Modelo Antenas`  
> **Microservicio Destino:** `ms-cell-inventory`  
> **Base de Datos:** `cell_inventory_db_dev` (Tablas: `modelo_antenas`, `modelo_antena_frecuencias`, `proveedor_antenas`, `tipo_antenas`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir y estandarizar el ciclo de vida operativo para la consulta, alta, edición individual y mantenimiento de frecuencias técnicas de los modelos de antenas homologados en la infraestructura celular nacional (2G, 3G, 4G, 5G), sirviendo de Fuente Única de Verdad (SSOT) para la sectorización y cálculo automatizado de ganancias y apertura de haz en celdas de red.

### 1.2 Alcance
Abarca las operaciones de:
1. **Consulta y Filtrado Multicriterio:** Visualización paginada y filtros por Nombre, Proveedor y Tipo de Antena (`HU-SIT-037`).
2. **Creación y Alta Individual:** Registro de nuevo modelo de antena con obligatoriedad de atributos generales y captura inicial de frecuencias técnicas (`HU-SIT-038`).
3. **Edición y Reconciliación de Frecuencias:** Modificación de cabecera y adición, edición o eliminación controlada de bandas de frecuencia (`HU-SIT-039`).
4. **Visualización de Frecuencias:** Modal de consulta técnica de bandas asociadas.

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Despliegue Móvil | Administrador Red / TI | Frontend Angular (UI) | ms-cell-inventory | DB Aurora |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso a Vista Modelo Antenas** | **R** | **A** | C | I | I |
| **Consulta y Filtrado en Grilla** | **R** | **A** | C | **R** | C |
| **Alta de Nuevo Modelo (`HU-SIT-038`)** | **R** | **A** | C | **R** | C |
| **Apertura de Edición y Precarga (`HU-SIT-039`)**| **R** | **A** | C | **R** | C |
| **Modificación de Cabecera y Frecuencias** | **R** | **A** | C | - | - |
| **Validación Reactiva de Formulario** | - | - | **A / R** | - | - |
| **Persistencia Transaccional `@Transactional`** | - | - | I | **A / R** | **R** |
| **Refresco Reactivo de Grilla** | I | I | **A / R** | I | I |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Gestor de Despliegue Móvil / Administrador"]
        start_node(["🟢 Inicio: Catálogo de Antenas"])
        act_nav["📋 Navegación: CELL INVENTORY > Modelo Antenas<br>(URL: /uniquecodes/)"]
        act_grid["📋 Visualizar Grilla Maestra de Modelos<br>(Filtros, Totalizadores, Paginador)"]
        decision_opcion{"¿Qué operación<br>desea ejecutar?"}
        
        %% Rama Creación
        act_click_crear["📋 Clic en CREAR MODELO ANTENA<br>(HU-SIT-038)"]
        
        %% Rama Edición
        act_click_menu["📋 Clic en Menú Acción (⋮) de Fila"]
        act_select_edit["📋 Seleccionar: Editar modelo antena<br>(HU-SIT-039)"]
        act_mod_datos["📋 Modificar Nombre, Proveedor o Tipo<br>y Gestionar Matriz de Frecuencias"]
        act_click_guardar["📋 Clic en GUARDAR (Icono Disquete)"]
        
        %% Rama Consulta Frecuencias
        act_select_ver["📋 Seleccionar: Ver Frecuencias<br>(HU-SIT-037)"]
        act_modal_frec["📋 Visualizar Modal Tabla de Frecuencias"]
        act_cerrar_frec["📋 Clic en CERRAR Modal"]
    end

    subgraph sub_frontend ["Microfrontend Angular / Validador UI"]
        ui_valid_rbac{"¿Posee permiso<br>Editar modelo antena?"}
        ui_load_drawer["📋 Abrir Drawer: EDITAR MODELO DE ANTENA<br>Precargar Cabecera y Matriz Frecuencias"]
        ui_valid_form{"¿Formulario Válido?<br>(RN-SIT-199/201/202)"}
        ui_show_errors["⚠️ Resaltar campos en rojo:<br>El nombre es requerido /<br>Ingrese un valor numérico válido"]
        ui_send_payload["📋 Enviar PUT /api/v1/antenna-models/{id}<br>(DTO con cabecera y lista de frecuencias)"]
        ui_success_toast["✅ Desplegar Toast MSG-SIT-SUC-015<br>(Cerrar Drawer y Refrescar Fila)"]
    end

    subgraph sub_backend ["Backend ms-cell-inventory / PostgreSQL"]
        be_eval_unicidad{"¿Nombre único?<br>(Excluye ID actual - RN-SIT-203)"}
        be_eval_celdas{"¿Frecuencia a borrar<br>en uso por celdas? (RN-SIT-204)"}
        be_transaction["📋 Ejecutar Transacción @Transactional:<br>1. UPDATE modelo_antenas<br>2. Reconciliar frecuencias (Add/Update/Delete)"]
        be_conflict_name["🔴 Responder HTTP 409 Conflict<br>(MSG-SIT-ERR-137)"]
        be_conflict_celdas["🔴 Responder HTTP 409 Conflict<br>(MSG-SIT-ERR-142)"]
        be_commit["✅ Commit de Transacción en DB Aurora<br>Retornar HTTP 200 OK"]
    end

    start_node --> act_nav
    act_nav --> act_grid
    act_grid --> decision_opcion
    
    %% Opciones
    decision_opcion -->|"Crear Nuevo"| act_click_crear
    decision_opcion -->|"Ver Frecuencias"| act_click_menu
    decision_opcion -->|"Editar Modelo"| act_click_menu
    
    act_click_menu --> act_select_ver
    act_select_ver --> act_modal_frec
    act_modal_frec --> act_cerrar_frec
    act_cerrar_frec --> act_grid

    act_click_menu --> act_select_edit
    act_select_edit --> ui_valid_rbac
    
    ui_valid_rbac -->|"No Autorizado"| act_grid
    ui_valid_rbac -->|"Autorizado"| ui_load_drawer
    ui_load_drawer --> act_mod_datos
    act_mod_datos --> act_click_guardar
    act_click_guardar --> ui_valid_form
    
    ui_valid_form -->|"Inválido"| ui_show_errors
    ui_show_errors --> act_mod_datos
    
    ui_valid_form -->|"Válido"| ui_send_payload
    ui_send_payload --> be_eval_unicidad
    
    be_eval_unicidad -->|"Nombre Duplicado"| be_conflict_name
    be_conflict_name --> act_mod_datos
    
    be_eval_unicidad -->|"Nombre Válido"| be_eval_celdas
    be_eval_celdas -->|"En uso activo"| be_conflict_celdas
    be_conflict_celdas --> act_mod_datos
    
    be_eval_celdas -->|"Sin conflicto"| be_transaction
    be_transaction --> be_commit
    be_commit --> ui_success_toast
    ui_success_toast --> act_grid
```

---

## 3. Reglas de Negocio Oficiales del Proceso
- `RN-SIT-185`: Control de Acceso y Autorización RBAC a la vista base de Modelos de Antenas.
- `RN-SIT-186`: Criterio de Búsqueda y Filtrado Dinámico de Modelos de Antenas.
- `RN-SIT-188`: Integridad Relacional y Consulta de Frecuencias Asociadas por Modelo (`HU-SIT-037`).
- `RN-SIT-190`: Control de Acceso y Autorización RBAC para Creación de Modelos (`HU-SIT-038`).
- `RN-SIT-197`: Control de Acceso y Autorización RBAC para Edición de Modelos (`HU-SIT-039`).
- `RN-SIT-198`: Precarga de Datos Existentes y Comportamiento del Drawer/Modal de Edición.
- `RN-SIT-199`: Obligatoriedad y Validación de Atributos Generales en Edición.
- `RN-SIT-200`: Cardinalidad Mínima y Reconciliación Dinámica de Frecuencias.
- `RN-SIT-201`: Formato y Precisión Numérica de Parámetros de Radiofrecuencia en Edición.
- `RN-SIT-202`: Consistencia Lógica y Validación de Límites en Rangos de Radiofrecuencia.
- `RN-SIT-203`: Unicidad de Denominación de Modelo en Modificación (Exclusión de Registro Propio).
- `RN-SIT-204`: Integridad Referencial y Restricciones frente a Celdas Operativas Vinculadas.
- `RN-SIT-205`: Atomicidad Transaccional de la Actualización, Cierre Automático y Refresco de Grilla.
