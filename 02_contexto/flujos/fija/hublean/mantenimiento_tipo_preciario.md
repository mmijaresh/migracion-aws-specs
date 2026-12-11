---
flow_id: "FLUJO-HUB-014"
name: "Flujo Oficial de Negocio: Mantenimiento Tipo Preciario por Estación"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-088"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "PqtPartidasPaquetizadasXEstacion/main"
  permission_db_id: 439
  controller: "controllers/cf_hublean_mantenimiento/C_mant_pqt_partidas_paquetizadas_x_estacion.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-020"
---

# Flujo Oficial de Negocio: Mantenimiento Tipo Preciario por Estación (`PqtPartidasPaquetizadasXEstacion/main`)

> **Identificador del Flujo:** `FLUJO-HUB-014`  
> **Propósito:** Gobernar la parametrización, vinculación y control operacional de asignación de partidas de mano de obra paquetizadas por estación de trabajo y tipo preciario.  
> **Ruta Legacy de Acceso:** `PqtPartidasPaquetizadasXEstacion/main` (Permiso DB: 439 - Mantenimiento Tipo Preciario)  
> **Dominio:** Red Fija / Paquetizado & Tarifación (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Permitir a los analistas del área de **Preciarios y Tarifas** administrar y gobernar la matriz de asignación de partidas de mano de obra por estación de trabajo y tipo preciario. El módulo garantiza que cada partida presupuestal esté correctamente vinculada al esquema contractual, proyecto, subproyecto y tipo de preciario correspondiente para la correcta valorización de obras en el esquema Paquetizado.

### 1.2 Alcance
Abarca la consulta, selección en cascada por proyecto y subproyecto, asignación por estación de trabajo, vinculación de tipos de preciario contractuales, edición y retiro auditado desde la consola `PqtPartidasPaquetizadasXEstacion/main`.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Administrador de Preciarios y Tarifas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Asignaciones y Catálogos** | **A / R** | I | **S** |
| **2. Carga Cascada (Proyecto -> Subproyecto -> Partida)** | **A / R** | I | **R** |
| **3. Creación de Vinculación Partida x Estación** | **A / R** | I | **R** |
| **4. Actualización / Cambio de Tipo Preciario** | **A / R** | I | **R** |
| **5. Retiro / Eliminación de Asignación** | **A / R** | I | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `439` (Mantenimiento Tipo Preciario) asignado en su rol RBAC.
* **Existencia de Insumos Base:** Existencia de proyectos, subproyectos y catálogo maestro de partidas vigentes.

### 2.2 Catálogos de Dominio
* **Catálogo Maestro de Estaciones Técnicas:**
  - `DISEÑO [1]`
  - `COAXIAL [2]`
  - `FO [3]`
  - `ENERGIA [4]`
  - `TRANSPORTE [5]`
  - `RADIO ENLACE [6]`
  - `CORE IP [7]`
  - `OC [8]`
  - `TI [9]`
  - `28 Estaciones Técnicas Homologadas`
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Asignación de Preciario por Estación
1. **Acceso a la Consola:** El usuario accede a través de la ruta `PqtPartidasPaquetizadasXEstacion/main` con Permiso DB `439`.
2. **Carga del Tablero Principal:** El sistema despliega la grilla `#tblPqtPartidas` con el conjunto de vinculaciones vigentes entre proyecto, subproyecto, estación técnica, partida y tipo de preciario.
3. **Selección en Cascada:** Al abrir `#mdlPqtPartidas`, selecciona el Proyecto (`selectProyecto`), filtrando dinámicamente los Subproyectos (`selectSubproyecto`), la Estación de trabajo (`cmbEstacion`), la partida (`cmbPartida`) y el esquema de preciario (`cmbTipoPreciario`).
4. **Validación y Persistencia:** El sistema comprueba que no exista duplicidad para la combinación estación-partida en el subproyecto (`RN-FIJ-020`). Si la regla es conforme, persiste la asignación, genera traza de auditoría delta (`RN-GLO-002`) y recarga la grilla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_admin ["Actor: Administrador de Preciarios y Tarifas"]
        A(["🟢 Inicio: Consola Preciario por Estación"]) --> act_cargar["📋 Carga de Grilla de Partidas Configuradas (#tblPqtPartidas)"]
        act_cargar --> act_opcion{"❓ Selección de Operación"}
        
        act_opcion -- "Nueva Asignación" --> modal_crear["✏️ Abrir Modal de Asignación (#mdlPqtPartidas)"]
        act_opcion -- "Filtrar Catálogo" --> act_filtrar["🔍 Filtrar por Proyecto / Subproyecto"]
        act_opcion -- "Eliminar Registro" --> act_delete["🗑️ Confirmar Retiro de Vinculación"]

        modal_crear --> select_proy["1. Seleccionar Proyecto (selectProyecto)"]
        select_proy --> select_sub["2. Seleccionar Subproyecto en Cascada (selectSubproyecto)"]
        select_sub --> select_est["3. Seleccionar Estación Técnica (cmbEstacion)"]
        select_est --> select_part["4. Seleccionar Partida de Mano de Obra (cmbPartida)"]
        select_part --> select_prec["5. Seleccionar Tipo Preciario (cmbTipoPreciario)"]
        select_prec --> act_save["💾 Guardar Vinculación (#btnSavePqtPartidas)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Transaccionalidad)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 439"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_getall["📊 Carga de Catálogo de Partidas Asignadas"]
        proc_getall --> act_opcion

        select_proy --> cascada_sub["🔄 Cargar Subproyectos Asociados"]
        select_sub --> cascada_part["🔄 Cargar Partidas Filtradas"]

        act_save --> val_duplicado{"❓ ¿Existe Vinculación Partida x Estación?"}
        val_duplicado -- "Duplicado" --> err_dup["⚠️ Alerta: La asignación ya existe"]
        val_duplicado -- "No Existe" --> proc_save["💾 Registrar Asignación en Catálogo Maestro"]
        proc_save --> ok_save["✅ Confirmación de Guardado Exitoso"]
        ok_save --> proc_audit["📝 Registro de Auditoría Transaccional"]

        act_delete --> proc_del["🔄 Inactivación de Registro en Base de Datos"]
        proc_del --> ok_del["✅ Notificación de Eliminación"]
        ok_del --> proc_audit
    end

    proc_audit --> F(["🔴 Fin de Operación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Administrador de Preciarios
    participant UI as Consola Web (v_mant_pqt_partidas_paquetizadas_x_estacion)
    participant CTRL as Controlador C_mant_pqt_partidas_paquetizadas_x_estacion
    participant MDL as Modelo de Preciario por Estación
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a PqtPartidasPaquetizadasXEstacion/main
    UI->>CTRL: 2. Petición de carga inicial de vista
    CTRL->>CTRL: 3. Valida Permiso DB 439 asignado
    alt Sin Permiso RBAC 439
        CTRL-->>UI: Redirige a Login
    else Con Permiso RBAC 439
        CTRL-->>UI: Renderiza vista de mantenimiento
    end

    UI->>CTRL: 4. Solicitar listado general de partidas por estación
    CTRL->>MDL: 5. Consultar asignaciones registradas
    MDL->>DB: 6. Consulta de partidas paquetizadas por estación
    DB-->>MDL: 7. Relación consolidada
    MDL-->>CTRL: 8. Dataset de asignaciones
    CTRL-->>UI: 9. Desplegar registros en grilla de consola

    U->>UI: 10. Abre modal y selecciona proyecto
    UI->>CTRL: 11. Solicitar subproyectos asociados al proyecto
    CTRL->>MDL: 12. Consultar subproyectos vigentes
    MDL-->>CTRL: 13. Subproyectos filtrados
    CTRL-->>UI: 14. Actualiza combo selectSubproyecto

    U->>UI: 15. Selecciona estación, partida, tipo de preciario y pulsa Guardar
    UI->>CTRL: 16. Solicitar creación de asignación de preciario
    CTRL->>CTRL: 17. Validar ausencia de duplicados y campos requeridos
    alt Asignación ya registrada
        CTRL-->>UI: Notifica conflicto por registro duplicado
    else Validación Conforme
        CTRL->>MDL: 18. Persistir nueva vinculación
        MDL->>DB: 19. Guardar asignación en catálogo maestro
        DB-->>MDL: 20. Confirmación de persistencia
        MDL-->>CTRL: 21. Transacción completada con éxito
        CTRL-->>UI: 22. Confirma guardado exitoso y refresca grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tblPqtPartidas` | Grilla Datatable | Catálogo Maestro de Asignaciones | Muestra las partidas vinculadas por estación, subproyecto y tipo preciario. |
| `#mdlPqtPartidas` | Ventana Modal | Diálogo Emergente | Formulario para parametrizar la asignación técnica de precios. |
| `selectProyecto` | Selector Desplegable | Catálogo de Proyectos | Filtra en cascada los subproyectos habilitados. |
| `selectSubproyecto` | Selector Desplegable | Catálogo de Subproyectos | Depende del proyecto seleccionado. Obligatorio. |
| `cmbEstacion` | Selector Desplegable | Catálogo de 28 Estaciones | Identifica el frente de obra o especialidad técnica de la partida. |
| `cmbPartida` | Selector Desplegable | Catálogo de Partidas MO | Partida de mano de obra paquetizada a vincular. |
| `cmbTipoPreciario` | Selector Desplegable | Catálogo de Tipos de Preciario | Esquema contractual de tarifas aplicable. |
| `#btnSavePqtPartidas` | Botón de Acción | Disparador de Guardado | Valida parámetros y ejecuta la persistencia de la vinculación. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 439 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Asignación duplicada de Partida x Estación | `MSG-FIJ-002` | `Duplicate Assignment Conflict` | Mantenimiento / Tarifas | Rechazo de guardado y alerta modal | "La asignación de partida por estación ya se encuentra registrada." |
| Subproyecto no seleccionado en cascada | `MSG-FIJ-003` | `Missing Required Hierarchy` | Mantenimiento / Tarifas | Bloqueo del selector de partidas | "Debe seleccionar un subproyecto válido." |
| Sesión de usuario expirada | `MSG-FIJ-004` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 439 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Auditoría Delta de Parámetros | Todo cambio de asignación registra usuario y marca de tiempo inmutable. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-020` | Parametrización de Preciarios Paquetizados | Regula la relación entre partidas de mano de obra, estaciones técnicas y tipo de preciario. | REGISTRO NUEVO | ASIGNADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión de Preciario y Tarifario de Baremación [HU-FIJ-088]
* **Propósito Operativo:** Administrar, consultar y gobernar la asignación de partidas de mano de obra paquetizadas por estación técnica de trabajo y tipo de preciario contractual para obras de Red Fija, controlando la carga en cascada y la unicidad de las tarifas.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `439`. Selección de proyecto, subproyecto, estación técnica (`cmbEstacion`), partida (`cmbPartida`) y tipo de preciario (`cmbTipoPreciario`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `439` para acceso y modificación (`RN-GLO-001`).
  - Filtrado relacional en cascada (Proyecto -> Subproyecto -> Partida).
  - Control de no duplicidad de la combinación estación-partida en el subproyecto (`RN-FIJ-020`).
  - Registro inmutable de auditoría delta (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Matriz maestra de preciarios por estación actualizada, garantizando valorizaciones homogéneas y precisas en obras paquetizadas.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_hublean_mantenimiento/C_mant_pqt_partidas_paquetizadas_x_estacion.php` (`index`, `getAll`, `subProyectos`, `partidas`, `create`, `update`, `delete`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las asignaciones de preciario por estación alimentan directamente el motor de cotización de proyectos, la emisión de Órdenes de Compra y la certificación de valorizaciones de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el administrador cuenta con Permiso DB `439`, *cuando* selecciona proyecto, subproyecto, estación, partida y tipo de preciario válidos sin duplicidad y pulsa Guardar, *entonces* el sistema registra la asignación, la refleja en la grilla y confirma el guardado.
* **Escenario de Excepción / Bloqueo:** *Dado que* el usuario intenta registrar una partida en una estación donde ya se encuentra asignada para ese subproyecto, *cuando* pulsa Guardar, *entonces* el sistema bloquea la persistencia y emite la alerta catalogada sin modificar la base de datos.
