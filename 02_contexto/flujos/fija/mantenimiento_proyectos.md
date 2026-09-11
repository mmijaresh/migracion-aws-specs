---
flow_id: FLUJO-FIJ-MANT-PROYECTOS
name: Flujo Oficial de Gestión y Mantenimiento de Proyectos Fija
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel / Administrador de Red Fija
  - HubLean (Sistema Orquestador)
  - Planificador de Red Fija
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-030
  - RN-FIJ-031
---

# Flujo Oficial de Gestión y Mantenimiento de Proyectos Fija

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-PROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-007`, `HU-FIJ-008`  
> **Reglas de Negocio Asociadas:** `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-030`, `RN-FIJ-031`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo y funcional para la administración del catálogo de **Proyectos de Red Fija**, que actúa como la entidad raíz en la jerarquía organizativa y presupuestal. El flujo abarca la creación, edición, parametrización de infraestructura (Tipo Central, Tipo Label, Gerencias Responsables), paginación y exportación de datos, así como la inspección modal de subproyectos hijos y cupos por fase anual.

### 1.2 Alcance
Aplica transversalmente a los perfiles de **Gestor Integratel**, **Administrador de Red Fija** y **Planificador de Red Fija** dentro del módulo de configuración central de HubLean.

---

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador"]
        start_node(["🟢 Inicio: Acceso a Mantenimiento de Proyectos"])
        act_consulta["📋 Consulta de Grilla DataTable<br>(15 registros/pág, Exportación Multiformato)"]
        gw_accion{"❓ ¿Qué acción desea ejecutar?"}
        
        act_nuevo["📝 Abrir Modal 'NUEVO PROYECTO'"]
        act_editar["📝 Abrir Modal 'EDITAR PROYECTO'"]
        act_inspeccionar["🔍 Clic 'Ver Subproyectos por Fase'"]
        
        act_llenar_form["📋 Ingreso de Parámetros:<br>- Nombre Proyecto (Sanitización UTF-8)<br>- Tipo Central (MDF/NODO/EBC)<br>- Tipo Label (CENTRAL/TROBA)<br>- Gerencias Institucionales (10)<br>- Estado (ACTIVO/INACTIVO)"]
        act_guardar["💾 Confirmar Guardado (Submit)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_auth{"🔐 ¿Usuario autenticado con rol activo?<br>(RN-GLO-002)"}
        val_duplicidad{"❓ ¿Nombre de proyecto único y UTF-8?<br>(RN-FIJ-030)"}
        val_infra{"❓ ¿Tipos Central/Label y Gerencia asignados?<br>(RN-FIJ-031)"}
        
        err_auth["🔴 Error 401/403: No Autorizado"]
        err_dup["⚠️ Emite MSG-FIJ-030: Nombre inválido o duplicado"]
        
        proc_persistir["⚙️ Persistencia Atómica de Proyecto<br>y Actualización Reactiva de Grilla"]
        proc_cargar_subproy["⚙️ Recuperación de Subproyectos Hijos<br>con Conteo de Obras por Fase (RN-FIJ-023)"]
        
        modal_subproy["📊 Despliegue Modal 'Subproyectos por Fase'<br>(ID, Nombre, Fase, Cant. Planificada, Cant. Registrada)"]
        msg_exito["✅ Emite MSG-FIJ-031: Parámetros guardados con éxito"]
    end

    start_node --> val_auth
    val_auth -- "No" --> err_auth
    val_auth -- "Sí" --> act_consulta
    
    act_consulta --> gw_accion
    gw_accion -- "Nuevo Proyecto" --> act_nuevo
    gw_accion -- "Editar Proyecto" --> act_editar
    gw_accion -- "Inspeccionar Fases" --> act_inspeccionar
    
    act_nuevo --> act_llenar_form
    act_editar --> act_llenar_form
    act_llenar_form --> act_guardar
    
    act_guardar --> val_duplicidad
    val_duplicidad -- "Invalido / Duplicado" --> err_dup
    err_dup --> act_llenar_form
    
    val_duplicidad -- "Conforme" --> val_infra
    val_infra -- "Conforme" --> proc_persistir
    proc_persistir --> msg_exito
    msg_exito --> act_consulta
    
    act_inspeccionar --> proc_cargar_subproy
    proc_cargar_subproy --> modal_subproy
```

---

## 3. Descripción Detallada de los Pasos Operativos

### Paso 1: Autenticación y Carga de Bandeja DataTable (`HU-FIJ-007`)
- **Actor:** Gestor Integratel / Administrador de Red Fija.
- **Validación de Seguridad (`RN-GLO-002`):** El sistema verifica el token de sesión y el rol correspondiente.
- **Visualización:** Grilla paginada a 15 filas por página con caja de búsqueda reactiva y herramientas de exportación (`Copiar`, `Imprimir`, `PDF`, `Excel`, `CSV`).

### Paso 2: Creación o Edición de Proyecto (`HU-FIJ-007`)
- **Validación de Texto (`RN-FIJ-030`):** Se aplica `trim()` estricto, codificación UTF-8 pura y validación de no duplicidad contra proyectos activos existentes.
- **Asignación de Atributos de Infraestructura y Organización (`RN-FIJ-031`):**
  - **Tipo Central:** Selección múltiple (`MDF`, `NODO`, `EBC`).
  - **Tipo Label:** Selección múltiple (`CENTRAL`, `TROBA`).
  - **Gerencia Responsable:** Selección múltiple dentro del catálogo institucional de 10 gerencias.
  - **Estado:** Selector `ACTIVO` / `INACTIVO`.

### Paso 3: Inspección Modal de Subproyectos y Cupos por Fase (`HU-FIJ-008`)
- **Actor:** Planificador de Red Fija / Gestor.
- **Disparador:** Botón con icono de lupa/inspección en la fila del proyecto.
- **Comportamiento Funcional (`RN-FIJ-001`, `RN-FIJ-023`):** Despliega una ventana modal que lista todos los subproyectos asociados al proyecto, desglosando por cada fase anual la `Cantidad Planificada` frente a la `Cantidad Registrada` (obras activas no canceladas). Permite identificar tempranamente saturación de cupos presupuestales.
