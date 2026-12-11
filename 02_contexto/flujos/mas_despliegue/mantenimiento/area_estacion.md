---
flow_id: "FLUJO-MAS-MNT-AREA-ESTACION"
name: "Flujo de Mantenimiento: Catálogo de Áreas, Estaciones y Asociación Estación-Área"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-001"
    - "HU-MAS-MNT-002"
    - "HU-MAS-MNT-003"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-MNT-004"
legacy_trace:
  route: "EstacionArea"
  permission_db_id: 241
  controller: "controllers/cf_areaEstacion/C_areaEstacion.php"
  view: "views/vf_areaEstacion/v_areaEstacion.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: Catálogo de Áreas, Estaciones y Asociación Estación-Área

> **Identificador:** `FLUJO-MAS-MNT-AREA-ESTACION`  
> **Propósito Operativo:** Administrar de manera integral el catálogo estructural de Áreas de trabajo, Estaciones técnicas y la matriz de asociación relacional Estación-Área (`estacionarea`) para las obras de Más Despliegue. Este flujo permite registrar, validar la unicidad de códigos, editar descripciones y tipificar la naturaleza de trabajo (`MAT`, `MO`, `MAT Y MO`) de cada estación técnica, garantizando que el diseño, cotización y seguimiento de obras cuenten con una topología operativa estandarizada.  
> **Ruta Legacy de Acceso:** `/EstacionArea` (Módulo Padre: *Nuevo Modelo / Mantenimiento*) | Rutas Hermanas: `/AddArea`, `/AddEstacion`, `/AddEstacionArea`, `/editArea`, `/editEstacion`, `/editEstacionArea`, `/getInfoArea`, `/getInfoEsta`, `/getInfoEstacionArea`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Custodiar y parametrizar los tres componentes topológicos sobre los cuales se estructuran las obras en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CATÁLOGO MAESTRO DE ESTACIONES TÉCNICAS (`data-table` / `estacion`):**
   * Visualización, alta interactiva (`/AddEstacion`) y modificación (`/editEstacion`) de estaciones técnicas de telecomunicaciones (nodos, torres, centrales, hubs).
   * Validación en tiempo real de no-duplicidad de código de estación (`/validCodestacion`).
2. **CATÁLOGO MAESTRO DE ÁREAS DE GESTIÓN (`data-table2` / `area`):**
   * Visualización, alta interactiva (`/AddArea`) y edición (`/editArea`) de áreas operativas, vinculándolas a su tipo de área correspondiente.
   * Validación de no-duplicidad de código de área (`/validCodArea`).
3. **MATRIZ DE ASOCIACIÓN ESTACIÓN - ÁREA (`data-table3` / `estacionarea`):**
   * Configuración de la combinatoria de trabajo entre una Estación y un Área determinada (`/AddEstacionArea`), definiendo el tipo de recurso admitido (`MAT: Materiales`, `MO: Mano de Obra`, `MAT Y MO`).
   * Edición y actualización de la asignación (`/editEstacionArea`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador TDP / Mantenimiento | Gestor Integratel (Despliegue) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de Catálogos Topológicos** | **A / R** | C | I | **S** (Valida Sesión) |
| **2. Alta / Edición de Estación Técnica** | **A / R** | C | I | **R** (Valida Código y Guarda) |
| **3. Alta / Edición de Área de Trabajo** | **A / R** | C | I | **R** (Valida Código y Guarda) |
| **4. Asociación Estación - Área** | **A / R** | C | I | **R** (Valida No Duplicidad y Enlaza)|

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a Área & Estación"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Visualizar Pestañas Estaciones, Áreas y Estación-Área"]
    end

    subgraph S2 ["2. Gestión de Estaciones Técnicas"]
        load_console --> select_tab{"❓ ¿Entidad a Gestionar?"}
        select_tab -- "Pestaña Estaciones" --> view_estac["📋 Grilla de Estaciones Técnicas (data-table)"]
        view_estac --> action_estac{"❓ ¿Acción Estación?"}
        action_estac -- "Nueva Estación" --> open_add_estac["📋 Abrir Modal Alta Estación"]
        open_add_estac --> input_estac["📝 Ingresar Código / Nombre de Estación"]
        input_estac --> check_cod_estac{"❓ ¿Código ya Existe?"}
        check_cod_estac -- "Sí" --> alert_dup_estac["⚠️ Alerta: Código de Estación ya Registrado"]
        alert_dup_estac --> open_add_estac
        check_cod_estac -- "No" --> submit_add_estac["👆 Confirmar: Invocar AddEstacion"]
        submit_add_estac --> persist_estac["⚙️ Insertar Registro en estacion"]

        action_estac -- "Editar Estación" --> open_edit_estac["📋 Abrir Modal Edición: Invocar getInfoEsta"]
        open_edit_estac --> submit_edit_estac["👆 Actualizar: Invocar editEstacion"]
        submit_edit_estac --> persist_estac
    end

    subgraph S3 ["3. Gestión de Áreas de Trabajo"]
        select_tab -- "Pestaña Áreas" --> view_area["📋 Grilla de Áreas de Trabajo (data-table2)"]
        view_area --> action_area{"❓ ¿Acción Área?"}
        action_area -- "Nueva Área" --> open_add_area["📋 Abrir Modal Alta Área"]
        open_add_area --> input_area["📝 Ingresar Nombre y Tipo de Área"]
        input_area --> check_cod_area{"❓ ¿Área ya Existe?"}
        check_cod_area -- "Sí" --> alert_dup_area["⚠️ Alerta: Área ya Registrada"]
        alert_dup_area --> open_add_area
        check_cod_area -- "No" --> submit_add_area["👆 Confirmar: Invocar AddArea"]
        submit_add_area --> persist_area["⚙️ Insertar Registro en area"]

        action_area -- "Editar Área" --> open_edit_area["📋 Abrir Modal Edición: Invocar getInfoArea"]
        open_edit_area --> submit_edit_area["👆 Actualizar: Invocar editArea"]
        submit_edit_area --> persist_area
    end

    subgraph S4 ["4. Gestión de Matriz Estación - Área"]
        select_tab -- "Pestaña Estación-Área" --> view_ea["📋 Grilla de Combinatorias (data-table3)"]
        view_ea --> action_ea{"❓ ¿Acción Asociación?"}
        action_ea -- "Nueva Asociación" --> open_add_ea["📋 Abrir Modal: Seleccionar Estación y Área"]
        open_add_ea --> submit_add_ea["👆 Confirmar: Invocar AddEstacionArea"]
        submit_add_ea --> persist_ea["⚙️ Insertar Registro en estacionarea"]

        action_ea -- "Editar Asociación" --> open_edit_ea["📋 Abrir Modal Edición: Invocar getInfoEstacionArea"]
        open_edit_ea --> submit_edit_ea["👆 Actualizar: Invocar editEstacionArea"]
        submit_edit_ea --> persist_ea
    end

    persist_estac --> reload_grid["🔄 Actualizar Grilla de la Consola"]
    persist_area --> reload_grid
    persist_ea --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador Mantenimiento
    participant UI as Consola Web (/EstacionArea)
    participant Core as Backend HubLean (C_areaEstacion)
    participant ModelEA as M_areaEstacion
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Fase 1: Carga de Consola Multitabular
    Operador->>UI: 1. Accede a /EstacionArea
    UI->>Core: 2. GET /EstacionArea
    Core->>Core: 3. Validar sesión de usuario (usernameSession)
    Core->>ModelEA: 4. getAllEstac(), getAllAreas(), getAllEstacArea()
    ModelEA->>DB: 5. SELECT sobre estacion, area, estacionarea
    DB-->>ModelEA: 6. Datasets de topología técnica
    ModelEA-->>Core: 7. Arrays de objetos estructurados
    Core-->>UI: 8. Renderiza vista v_areaEstacion con grillas data-table, data-table2 y data-table3

    Note over Operador,UI: Fase 2: Alta de Estación con Validación de Unicidad
    Operador->>UI: 9. Clic en "Agregar Estación", ingresa nombre
    UI->>Core: 10. POST /validCodestacion (codigo)
    Core->>ModelEA: 11. existeEstaci(codigo)
    ModelEA->>DB: 12. SELECT COUNT(1) FROM estacion WHERE estacionDesc = ?
    DB-->>ModelEA: 13. Retorna conteo (0: no existe)
    ModelEA-->>Core: 14. false (disponible)
    Core-->>UI: 15. Código validado conforme
    Operador->>UI: 16. Confirma guardado
    UI->>Core: 17. POST /AddEstacion (inputEstacion)
    Core->>ModelEA: 18. insertarEstacion(data)
    ModelEA->>DB: 19. INSERT INTO estacion (estacionDesc) VALUES (?)
    DB-->>ModelEA: 20. Confirmación de inserción
    Core-->>UI: 21. JSON con grilla actualizada
    UI->>UI: 22. Refresca grilla de estaciones

    Note over Operador,UI: Fase 3: Asociación Estación - Área
    Operador->>UI: 23. Selecciona Estación y Área en modal (#modalAddEstacionArea)
    UI->>Core: 24. POST /AddEstacionArea (selectEstacion, selectArea)
    Core->>ModelEA: 25. insertarEstacionArea(data)
    ModelEA->>DB: 26. INSERT INTO estacionarea (idEstacion, idArea) VALUES (?, ?)
    DB-->>ModelEA: 27. Confirmación
    Core-->>UI: 28. Refresca data-table3 con la nueva relación
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Grilla de Estaciones Técnicas (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ACCIÓN** | `idEstacion` | Icono Edición (`zmdi-edit`) | Abre modal `#modalEditEstacion` e invoca `getInfoEsta(id)`. |
| **ESTACIÓN** | `estacionDesc` | Texto | Nombre descriptivo de la estación técnica. |

### 3.2 Grilla de Áreas de Gestión (`#data-table2`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ACCIÓN** | `idArea` | Icono Edición (`zmdi-edit`) | Abre modal `#modalEditArea` e invoca `getInfoArea(id)`. |
| **ÁREA** | `areaDesc` | Texto | Denominación del área operativa. |
| **TIPO ÁREA** | `tipoAreaDesc` | Texto | Clasificación del área (`MAT`, `MO`, `MAT Y MO`). |

### 3.3 Grilla de Asociación Estación - Área (`#data-table3`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ACCIÓN** | `idEstacionArea`| Icono Edición (`zmdi-edit`) | Abre modal `#modalEditEstacionArea` e invoca `getInfoEstacionArea(id)`. |
| **ESTACIÓN** | `estacionDesc` | Texto Resaltado | Nombre de la estación vinculada. |
| **ÁREA** | `areaDesc` | Texto | Nombre del área asociada. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-ETA-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Código de estación ya registrado | `MSG-MAS-ETA-002` | `existeEstaci() > 0` | MANTENIMIENTO | Alerta y bloqueo de guardado | "La estación ingresada ya se encuentra registrada." |
| Código de área ya registrado | `MSG-MAS-ETA-003` | `existeArea() > 0` | MANTENIMIENTO | Alerta y bloqueo de guardado | "El área ingresada ya se encuentra registrada." |
| Falla al insertar estación | `MSG-MAS-ETA-004` | `Error al Insertar createEstacion` | SISTEMA / HUBLEAN | Rollback y alerta | "Error al registrar la estación técnica." |
| Falla al insertar área | `MSG-MAS-ETA-005` | `Error al Insertar createArea` | SISTEMA / HUBLEAN | Rollback y alerta | "Error al registrar el área de trabajo." |
| Falla al modificar estación-área | `MSG-MAS-ETA-006` | `Error al Insertar ModificarAreaEstacion` | SISTEMA / HUBLEAN | Rollback y alerta | "Error al actualizar la asociación de estación y área." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Campos Mandatorios y Topología de Obra):** Toda obra creada en Más Despliegue debe asociarse obligatoriamente a una estación técnica válida registrada en el catálogo `estacion`.
* **`RN-GLO-001` (Auditoría Inmutable):** Las creaciones y modificaciones de topología técnica deben registrar fecha y usuario responsable en logs inmutables.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Acceso restringido a usuarios con perfil de Administrador / Mantenimiento activo.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Mantenimiento de Estaciones Técnicas:** Registro interactivo y edición con validación de no-duplicidad de código.
* **Capacidad 2: Mantenimiento de Áreas de Trabajo:** Parametrización de áreas y tipificación funcional.
* **Capacidad 3: Configuración de la Matriz Estación - Área:** Enlace relacional bimodal que delimita los alcances de trabajo y materiales autorizados por estación.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Alta Exitosa de Nueva Estación:**
  * **Dado que** un administrador con sesión activa accede a `/EstacionArea`,
  * **Cuando** abre el modal de agregar estación, ingresa un nombre único y confirma,
  * **Entonces** el sistema persiste el registro en `estacion` y actualiza la grilla `#data-table`.

* **Escenario 2: Asociación Exitosa Estación - Área:**
  * **Dado que** existen estaciones y áreas activas en el sistema,
  * **Cuando** el usuario selecciona una estación y un área en `#modalAddEstacionArea` y confirma el guardado,
  * **Entonces** el sistema persiste la tupla en `estacionarea` y la refleja en `#data-table3`.
