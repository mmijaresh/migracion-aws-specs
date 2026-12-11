# Flujo de Negocio: Mantenimiento de Catálogos Maestros de B&S (Proyectos, Contratos Marco y Preciarios)

> **Código de Flujo:** `FLUJO-SIT-CAT-MAE-BYS`  
> **Dominio:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Macro-Proceso:** `HL-140` / Épica `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios)  
> **Historia Asociada:** `HU-SIT-063`  
> **Versión:** 1.0.0 (Docs-as-Code)  

---

## 1. Descripción General del Proceso

El flujo de **Mantenimiento de Catálogos Maestros de Búsqueda y Saneamiento (B&S)** constituye el marco paramétrico, contractual y financiero fundamental que gobierna las reglas de negocio, la asignación de iniciativas y la tarificación económica de la infraestructura pasiva para toda la Épica Madre `HL-SIT-003`.

Este flujo centraliza tres submódulos operativos independientes pero estrechamente articulados:
1. **Catálogo de Proyectos B&S (`/maintance/name-projects-bys`):** Parametrización del portafolio oficial de proyectos y despliegues (ej: *2024 MOVIL RED*, *PLAN OBRAS 2025*, etc.), garantizando nombres unívocos (mínimo 3 caracteres) y ciclo de vida controlado (`Activo` / `Inactivo` mediante inactivación lógica) para habilitar o restringir su selección en las solicitudes de requerimiento de alta (`HU-SIT-043`, `HU-SIT-044`).
2. **Gestión de Contratos Marco por Empresa Torrera (`/maintance/contracts-marco-bys`):** Administración formal de los acuerdos marco celebrados entre Integratel y las empresas colaboradoras torreras (PTI, ATP, Phoenix Tower, Torres Unidas, etc.), parametrizando vigencias temporales, modalidades de construcción (`Nuevo / BTS` vs. `Existente / Coubicación Torrero`) y plazos en años, aplicando la regla de negocio de **vigencia automática** y la **inactivación automática de contratos similares** para evitar concurrencias tarifarias ambiguas (`RN-SIT-289`).
3. **Preciario de Valores de Renta (`/searchsanitation/contracts-marco`):** Matriz tarifaria multidimensional que asocia a cada Contrato Marco vigente los importes oficiales en moneda nacional (PEN) en función del Tipo de Torre, Clasificación de Torre (`Greenfield` / `Rooftop`) y rangos de altura (mínima y máxima en metros), alimentando de forma mandatoria y no discrecional el cálculo de renta predial en la etapa de Saneamiento y Renta (`HU-SIT-052` y `RN-SIT-252`).

---

## 2. Diagrama de Flujo E2E: Administración de Catálogos Maestros B&S

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales
    start_node(["🟢 Inicio: Acceso a Mantenimiento de Maestros B&S"])
    end_proy_ok(["🔴 Fin: Proyecto B&S Persistido / Actualizado"])
    end_contrato_ok(["🔴 Fin: Contrato Marco y Similares Sincronizados"])
    end_preciario_ok(["🔴 Fin: Tarifa de Renta Actualizada"])
    end_cancelado(["🔴 Fin: Operación Cancelada por el Usuario"])

    %% Subgrafo: Catálogo de Proyectos B&S
    subgraph G_Proyectos ["1. Catálogo de Proyectos B&S (/maintance/name-projects-bys)"]
        ui_proy_grid["Visualizar Tabla de Proyectos B&S<br>(ID, Nombre, Estado Activo/Inactivo, Acciones)"]
        ui_proy_filtro["(Opcional) Filtrar por Proyectos Seleccionados"]
        ui_proy_dec_accion{"¿Qué acción ejecuta el Administrador?"}
        
        ui_proy_click_crear["Pulsar '+ CREAR'"]
        ui_proy_click_editar["Pulsar Icono 'Editar' (Lápiz)"]
        ui_proy_click_toggle["Pulsar Icono 'Inactivar / Activar' (Interruptor)"]
        
        ui_proy_panel["Abrir Panel Lateral: Formulario de Proyecto<br>(Campo: Nombre del proyecto - Mínimo 3 caracteres)"]
        ui_proy_submit["Pulsar 'GUARDAR' en Panel Lateral"]
        
        ui_proy_modal_toggle["Abrir Modal: Confirmar Inactivación / Activación<br>'¿Está seguro que desea inactivar/activar?'"]
        ui_proy_confirm_toggle{"¿Confirma cambio de estado?"}
        ui_proy_btn_aceptar["Pulsar 'Aceptar'"]
        ui_proy_btn_cancelar["Pulsar 'Cancelar'"]
    end

    %% Subgrafo: Gestión de Contratos Marco
    subgraph G_Contratos ["2. Gestión de Contratos Marco (/maintance/contracts-marco-bys)"]
        ui_cm_grid["Visualizar Tabla de Contratos Marco<br>(Empresa, N° Contrato, Fechas, Tipo Construcción, Construcción, Plazo, Vigencia)"]
        ui_cm_filtro["(Opcional) Filtrar por Empresas Colaboradoras"]
        ui_cm_dec_accion{"¿Qué acción ejecuta el Administrador?"}
        
        ui_cm_click_crear["Pulsar '+ CREAR'"]
        ui_cm_click_editar["Pulsar Icono 'Editar' (Lápiz)"]
        ui_cm_click_toggle["Pulsar Icono 'Inactivar / Activar'"]
        
        ui_cm_panel["Abrir Panel Lateral: Formulario de Contrato Marco<br>- Empresa (Lista desplegable)<br>- N° Contrato (Opcional)<br>- Fechas Inicio y Fin<br>- Tipo Construcción (Nuevo / Existente)<br>- Construcción (BTS / Coubicación Torrero)<br>- Plazo (Años)"]
        ui_cm_change_tipo["Seleccionar Tipo Construcción -> Resuelve Opciones de Construcción"]
        ui_cm_submit["Pulsar 'GUARDAR' en Panel Lateral"]
        
        ui_cm_modal_toggle["Abrir Modal: Confirmar Inactivación / Activación<br>'¿Está seguro que desea inactivar/activar?'"]
        ui_cm_confirm_toggle{"¿Confirma cambio de estado?"}
        ui_cm_btn_aceptar["Pulsar 'Aceptar'"]
        ui_cm_btn_cancelar["Pulsar 'Cancelar'"]
    end

    %% Subgrafo: Preciario de Valores de Renta
    subgraph G_Preciario ["3. Preciario de Valores de Renta (/searchsanitation/contracts-marco)"]
        ui_vr_filtros["Panel de Filtros Multicriterio:<br>Empresa, Tipo Construcción, Construcción, Tipo Torre, Clasificación"]
        ui_vr_grid["Visualizar Tabla de Valores de Renta<br>(Empresa, N° Contrato, Modalidad, Tipo/Clasificación Torre, Alturas, Monto S/.)"]
        ui_vr_dec_accion{"¿Qué acción ejecuta el Administrador?"}
        
        ui_vr_click_detalle["Pulsar Icono 'Ver Detalle' (Ojo)"]
        ui_vr_click_editar["Pulsar Icono 'Editar' (Lápiz)"]
        
        ui_vr_panel_detalle["Abrir Panel Lateral: Detalle de Renta<br>(Ficha completa de lectura con precios, plazos y condiciones)"]
        ui_vr_panel_edit["Abrir Panel Lateral: Editar Valor de Renta<br>- Tipo Torre y Clasificación<br>- Altura Mínima y Máxima (m)<br>- Monto Oferta Prov (S/.)<br>- Descripción"]
        ui_vr_submit_edit["Pulsar 'GUARDAR' en Panel Lateral"]
    end

    %% Subgrafo: Lógica de Negocio del Sistema
    subgraph Sistema ["4. Reglas de Negocio y Validación del Sistema"]
        srv_val_proy{"Validar Nombre de Proyecto:<br>1. ¿Obligatorio y >= 3 caracteres?<br>2. ¿Nombre es unívoco globalmente?"}
        srv_save_proy["Guardar / Actualizar Proyecto B&S<br>(Asignar estado Activo / Inactivo)"]
        srv_toggle_proy["Ejecutar Inactivación Lógica o Restauración<br>(Conmutar Estado Activo / Inactivo)"]
        
        srv_val_cm{"Validar Atributos de Contrato Marco:<br>1. ¿Empresa, Tipo, Construcción y Plazo completos?<br>2. ¿Fecha Fin >= Fecha Inicio?"}
        srv_calc_vigencia{"Calcular Vigencia Automática:<br>¿Fecha Actual <= Fecha Fin Contrato?"}
        srv_set_vigente["Asignar Vigente"]
        srv_set_no_vigente["Asignar No Vigente"]
        srv_inactivar_similares["Inactivar Automáticamente Contratos Similares:<br>Buscar contratos con misma Empresa, Tipo y Construcción -> Inactivación Lógica"]
        srv_sync_renta["Sincronizar Construcción en Valores de Renta Vinculados"]
        srv_save_cm["Guardar / Actualizar Contrato Marco"]
        
        srv_val_vr{"Validar Valor de Renta:<br>1. ¿Monto >= S/. 1.00?<br>2. ¿Alturas >= 0 y Máx >= Mín?<br>3. ¿Contrato Marco existe y es válido?"}
        srv_save_vr["Actualizar Tarifa de Renta en Preciario<br>(tarifa pactada, alturas, tipo torre)"]
    end

    %% Conexiones Iniciales
    start_node --> ui_proy_grid
    start_node --> ui_cm_grid
    start_node --> ui_vr_filtros

    %% Flujo 1: Proyectos
    ui_proy_grid --> ui_proy_filtro --> ui_proy_grid
    ui_proy_grid --> ui_proy_dec_accion
    ui_proy_dec_accion -->|"Crear Nuevo"| ui_proy_click_crear --> ui_proy_panel
    ui_proy_dec_accion -->|"Modificar Existente"| ui_proy_click_editar --> ui_proy_panel
    ui_proy_dec_accion -->|"Cambiar Estado"| ui_proy_click_toggle --> ui_proy_modal_toggle
    
    ui_proy_panel --> ui_proy_submit --> srv_val_proy
    srv_val_proy -->|"Válido"| srv_save_proy --> end_proy_ok
    srv_val_proy -->|"Nombre Duplicado o Inválido"| ui_proy_panel
    
    ui_proy_modal_toggle --> ui_proy_confirm_toggle
    ui_proy_confirm_toggle -->|"Sí"| ui_proy_btn_aceptar --> srv_toggle_proy --> end_proy_ok
    ui_proy_confirm_toggle -->|"No"| ui_proy_btn_cancelar --> end_cancelado

    %% Flujo 2: Contratos Marco
    ui_cm_grid --> ui_cm_filtro --> ui_cm_grid
    ui_cm_grid --> ui_cm_dec_accion
    ui_cm_dec_accion -->|"Crear Nuevo"| ui_cm_click_crear --> ui_cm_panel
    ui_cm_dec_accion -->|"Modificar Existente"| ui_cm_click_editar --> ui_cm_panel
    ui_cm_dec_accion -->|"Cambiar Estado"| ui_cm_click_toggle --> ui_cm_modal_toggle
    
    ui_cm_panel --> ui_cm_change_tipo --> ui_cm_panel
    ui_cm_panel --> ui_cm_submit --> srv_val_cm
    srv_val_cm -->|"Válido"| srv_calc_vigencia
    srv_val_cm -->|"Datos Incompletos o Rango Fecha Inválido"| ui_cm_panel
    
    srv_calc_vigencia -->|"Fecha Actual <= Fecha Fin"| srv_set_vigente --> srv_inactivar_similares
    srv_calc_vigencia -->|"Fecha Actual > Fecha Fin"| srv_set_no_vigente
    srv_inactivar_similares --> srv_sync_renta --> srv_save_cm --> end_contrato_ok
    srv_set_no_vigente --> srv_sync_renta --> srv_save_cm
    
    ui_cm_modal_toggle --> ui_cm_confirm_toggle
    ui_cm_confirm_toggle -->|"Sí"| ui_cm_btn_aceptar --> srv_save_cm
    ui_cm_confirm_toggle -->|"No"| ui_cm_btn_cancelar --> end_cancelado

    %% Flujo 3: Preciario
    ui_vr_filtros --> ui_vr_grid
    ui_vr_grid --> ui_vr_dec_accion
    ui_vr_dec_accion -->|"Consultar Ficha"| ui_vr_click_detalle --> ui_vr_panel_detalle
    ui_vr_dec_accion -->|"Editar Tarifa"| ui_vr_click_editar --> ui_vr_panel_edit
    
    ui_vr_panel_edit --> ui_vr_submit_edit --> srv_val_vr
    srv_val_vr -->|"Válido"| srv_save_vr --> end_preciario_ok
    srv_val_vr -->|"Monto o Alturas Inválidas"| ui_vr_panel_edit
```

---

## 3. Matriz de Estados y Transiciones de Catálogos

| Entidad Paramétrica | Estado Inicial | Evento / Acción | Estado Resultante | Regla de Negocio Asociada |
| :--- | :--- | :--- | :--- | :--- |
| **Proyecto B&S** | `Inexistente` | Creación exitosa en Panel Lateral | `Activo` | `RN-SIT-288` (Unicidad y longitud mínima de 3 caracteres) |
| **Proyecto B&S** | `Activo` | Inactivación confirmada en Modal | `Inactivo` | `RN-SIT-288` (Inactivación lógica, exclusión de nuevos requerimientos) |
| **Proyecto B&S** | `Inactivo` | Activación confirmada en Modal | `Activo` | `RN-SIT-288` (Restitución de disponibilidad operativa) |
| **Contrato Marco** | `Inexistente` | Registro con Fecha Fin $\ge$ Fecha Actual | `Vigente` | `RN-SIT-289` (Inactivación automática de contratos similares) |
| **Contrato Marco** | `Inexistente` | Registro con Fecha Fin $<$ Fecha Actual | `No vigente` | `RN-SIT-289` (Cálculo dinámico de vigencia) |
| **Contrato Marco** | `Vigente` | Edición que posterga o vence Fecha Fin | `Vigente` / `No vigente` | `RN-SIT-289` (Reevaluación de fecha de corte temporal) |
| **Contrato Marco** | `Cualquiera` | Modificación de Modalidad Construcción | `Sincronizado` | `RN-SIT-289` (Actualización en cascada de Valores de Renta) |
| **Valor de Renta** | `Tarifa Base` | Edición individual de precio / altura | `Tarifa Actualizada`| `RN-SIT-290` (Validación decimal y consistencia con Contrato Marco) |

---

## 4. Trazabilidad con Historias de Usuario del Ecosistema

- **`HU-SIT-043` / `HU-SIT-044`:** Consumen el catálogo de Proyectos B&S (`RN-SIT-288`), filtrando exclusivamente proyectos en estado `Activo`.
- **`HU-SIT-046`:** Verifica que la Empresa Torrera designada cuente con Contrato Marco vigente (`RN-SIT-289`) para habilitar el flujo de B&S.
- **`HU-SIT-052`:** Consulta de forma obligatoria el Preciario de Valores de Renta (`RN-SIT-290`) para autocompletar la tarifa de Infraestructura según `RN-SIT-252`.
- **`HU-SIT-061`:** Permite la carga masiva en lote de nuevas matrices de Valores de Renta asociadas a Contratos Marco (`store-values-renta-contract-marco-bys`).

