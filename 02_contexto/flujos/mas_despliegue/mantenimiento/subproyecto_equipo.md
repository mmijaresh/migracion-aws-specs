---
flow_id: "FLUJO-MAS-MNT-SUBPROY-EQUIPO"
name: "Flujo de Mantenimiento: SubProyecto x Equipo y Gestión de Kits"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-005"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-009"
legacy_trace:
  route: "getManteSubProyxEquipo"
  permission_db_id: 340
  controller: "controllers/cf_pqt_mantenimiento/C_mant_subproyecto_x_equipo.php"
  view: "views/vf_pqt_mantenimiento/v_mant_subproyecto_x_equipo.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: SubProyecto x Equipo y Gestión de Kits

> **Identificador:** `FLUJO-MAS-MNT-SUBPROY-EQUIPO`  
> **Propósito Operativo:** Administrar y parametrizar la matriz relacional entre Subproyectos de Más Despliegue (con especial enfoque en proyectos de gasto operativo OPEX) y los Códigos de Equipamiento técnico y Kits requeridos (`subproyecto_x_equipo`). Este flujo permite consultar los equipos asociados por subproyecto, supervisar la cantidad de kits autorizados (`cantidad_kit`) y ejecutar la desvinculación transaccional de equipos con auditoría inmutable en `log_subproyecto_x_equipo`.  
> **Ruta Legacy de Acceso:** `/getManteSubProyxEquipo` (Permiso DB: `340`, Módulo Padre: `241` - *Mantenimiento / Nuevo Modelo*) | Rutas Hermanas: `/filtrarSubProyxEquipo`, `/deleteEquipoxSubProyecto`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar la asignación técnica de equipamiento estándar para subproyectos de telecomunicaciones en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CONSULTA Y FILTRADO POR SUBPROYECTO (`/getManteSubProyxEquipo`, `/filtrarSubProyxEquipo`):**
   * Grilla interactiva que despliega las relaciones registradas en `subproyecto_x_equipo` vinculadas a subproyectos operativos (`flg_opex = 1`).
   * Filtro dinámico por selector de subproyecto (`cmbSubProyecto`).
2. **DESVINCULACIÓN TRANSACCIONAL DE EQUIPO (`/deleteEquipoxSubProyecto`):**
   * Eliminación controlada de la tupla `(idSubProyecto, codigo_equipo)`.
   * Verificación previa de existencia y registro obligatorio en `log_subproyecto_x_equipo` persistiendo el usuario responsable (`idPersonaSession`) y timestamp exacto.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador Mantenimiento | Gestor Integratel (Despliegue) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Equipos por Subproyecto** | **A / R** | C | **S** (Valida Permiso DB 340) |
| **2. Filtrado Dinámico de Subproyecto** | **A / R** | C | **R** (Ejecuta Filtro Ajax) |
| **3. Desvinculación de Equipo Técnico** | **A / R** | I | **R** (Aplica Delete y Log) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación RBAC (Permiso 340)"]
        start_node(["🟢 Inicio: Acceso a Mant. SubProyecto x Equipo"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 340?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Equipos por Subproyecto"]
    end

    subgraph S2 ["2. Operaciones sobre Subproyecto x Equipo"]
        load_console --> user_action{"❓ ¿Acción Operativa?"}
        
        user_action -- "Filtrar por Subproyecto" --> select_subpro["🔍 Seleccionar Subproyecto en cmbSubProyecto"]
        select_subpro --> submit_filter["👆 Clic en Buscar: Invocar filtrarSubProyxEquipo"]
        submit_filter --> reload_grid["🔄 Actualizar Grilla data-table con Coincidencias"]

        user_action -- "Desvincular Equipo" --> click_delete["👆 Clic en Icono Eliminar Fila (deleteEquipo)"]
        click_delete --> confirm_del{"❓ ¿Confirmar Desvinculación de Equipo?"}
        confirm_del -- "No" --> load_console
        confirm_del -- "Sí" --> submit_delete["⚙️ Invocar deleteEquipoxSubProyecto"]
        submit_delete --> persist_delete["⚙️ Eliminar en subproyecto_x_equipo e Insertar en log_subproyecto_x_equipo"]
    end

    persist_delete --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador Mantenimiento
    participant UI as Consola Web (/getManteSubProyxEquipo)
    participant Core as Backend HubLean (C_mant_subproyecto_x_equipo)
    participant ModelEquipo as m_pqt_mant_equipo
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getManteSubProyxEquipo
    UI->>Core: 2. GET /getManteSubProyxEquipo
    Core->>Core: 3. Validar sesión y permiso DB 340
    Core->>ModelEquipo: 4. getSubProyectoxEquipoByFiltros(null)
    ModelEquipo->>DB: 5. SELECT s.subProyectoDesc, se.idSubProyecto, se.codigo_equipo, se.cantidad_kit FROM subproyecto_x_equipo se, subproyecto s
    DB-->>ModelEquipo: 6. Dataset de equipos asociados
    Core-->>UI: 7. Renderiza vista v_mant_subproyecto_x_equipo con grilla data-table

    Note over Operador,UI: Desvinculación Transaccional de Equipo
    Operador->>UI: 8. Clic en eliminar equipo de una fila
    UI->>Core: 9. POST /deleteEquipoxSubProyecto (codigoEquipo, idSubProyecto)
    Core->>DB: 10. BEGIN TRANSACTION
    Core->>ModelEquipo: 11. getCountSubProyxEquipo(idSubProyecto, codigoEquipo)
    ModelEquipo->>DB: 12. SELECT COUNT(*) FROM subproyecto_x_equipo WHERE idSubProyecto = ? AND codigo_equipo = ?
    DB-->>ModelEquipo: 13. Conteo = 1
    Core->>ModelEquipo: 14. deleteEquipoxSubProyecto(idSubProyecto, codigoEquipo)
    ModelEquipo->>DB: 15. DELETE FROM subproyecto_x_equipo WHERE idSubProyecto = ? AND codigo_equipo = ?
    ModelEquipo->>DB: 16. INSERT INTO log_subproyecto_x_equipo VALUES (...)
    DB-->>ModelEquipo: 17. Confirmación de eliminación y log
    Core->>DB: 18. COMMIT
    Core-->>UI: 19. JSON { error: 0, msj: "Se eliminó correctamente" }
    UI->>UI: 20. Remueve la fila de la grilla
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getManteSubProyxEquipo`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector Subproyecto** | `#cmbSubProyecto` | Select Dropdown (Select2) | Catálogo de subproyectos OPEX | Filtra la grilla de equipos. |
| **Botón Buscar** | `#btnBuscar` | Botón Acción | Texto: "Buscar" | Ejecuta `filtrarTabla()` invocando `/filtrarSubProyxEquipo`. |
| **Botón Limpiar** | `#btnRefresh` | Botón Acción | Texto: "Limpiar" | Restaura los filtros iniciales. |

### 3.2 Grilla de Equipos por Subproyecto (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **NRO** | `correlativo` | Numérico Entero | Número ordinal correlativo de la fila. |
| **SUBPROYECTO** | `subProyectoDesc` | Texto | Denominación del subproyecto asignado. |
| **CÓDIGO EQUIPO** | `codigo_equipo` | Alfanumérico | Identificador del equipo técnico de telecomunicaciones. |
| **CANTIDAD KIT** | `cantidad_kit` | Numérico Entero | Número de kits técnicos asignados a la configuración. |
| **ACCIÓN** | `null` | Icono Delete (`zmdi-delete`) | Ejecuta `deleteEquipo(this)`. Envía `codigo_equipo` e `id_subproyecto`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al desvincular | `MSG-MAS-EQP-001` | `$logedUser == null` / Exception | SEGURIDAD / RBAC | Bloqueo de acción | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 340 | `MSG-MAS-EQP-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Subproyectos por Equipo." |
| Código de equipo no recibido | `MSG-MAS-EQP-003` | `empty($codigoEquipo)` | MANTENIMIENTO | Bloqueo de eliminación | "Hubo un error al recibir el código de equipo." |
| Subproyecto no recibido | `MSG-MAS-EQP-004` | `empty($idSubProyecto)` | MANTENIMIENTO | Bloqueo de eliminación | "Hubo un error al recibir el subproyecto." |
| Equipo no asociado al subproyecto | `MSG-MAS-EQP-005` | `count == 0` en verificación | MANTENIMIENTO | Bloqueo de transacción | "No existe el equipo a eliminar asociado al subproyecto indicado." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX):** Aplica primordialmente para subproyectos operados bajo gasto corriente (`flg_opex = 1`) que requieren kits de equipamiento estandarizados.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda desvinculación de equipo persiste usuario y timestamp en `log_subproyecto_x_equipo`.
* **`RN-GLO-002` (RBAC):** Requiere sesión activa y permiso DB `340`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta Multicriterio de Equipos por Subproyecto:** Monitoreo de kits asignados.
* **Capacidad 2: Desvinculación Atómica de Equipo Técnico:** Eliminación segura con validación de existencia previa.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Desvinculación Exitosa de Equipo:**
  * **Dado que** un equipo técnico se encuentra asignado a un subproyecto,
  * **Cuando** el usuario pulsa eliminar fila y confirma la acción en `/deleteEquipoxSubProyecto`,
  * **Entonces** el sistema elimina el registro de `subproyecto_x_equipo`, inserta el log en `log_subproyecto_x_equipo` y refresca la grilla.
