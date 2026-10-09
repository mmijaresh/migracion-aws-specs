---

flow_id: "FLUJO-HUB-014"

name: "Flujo Oficial de Mantenimiento Tipo Preciario por Estación"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-087"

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

  - "RN-GLO-003"

  - "RN-FIJ-020"

---



# Flujo Oficial de Mantenimiento Tipo Preciario por Estación (`PqtPartidasPaquetizadasXEstacion/main`)



> **Identificador del Flujo:** `FLUJO-HUB-014`  

> **Propósito:** Gobernar la parametrización, vinculación y control operacional de asignación de partidas de mano de obra paquetizadas por estación de trabajo y tipo preciario.  

> **Ruta Legacy de Acceso:** `PqtPartidasPaquetizadasXEstacion/main` (Permiso DB: 439 - Mantenimiento Tipo Preciario, Módulo Padre 426: Mantenimiento)  

> **Dominio:** Red Fija / Paquetizado & Tarifación (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Permitir a los analistas del área de **Preciarios y Tarifas** administrar y gobernar la matriz de asignación de partidas de mano de obra por estación de trabajo y tipo preciario. El módulo garantiza que cada partida presupuestal esté correctamente vinculada al esquema contractual, proyecto, subproyecto y tipo de preciario correspondiente para la correcta valorización de obras en el esquema Paquetizado.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Administrador de Preciarios y Tarifas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Asignaciones y Catálogos** | **A / R** | I | **S** |
| **2. Carga Cascada (Proyecto -> Subproyecto -> Partida)** | **A / R** | I | **R** |
| **3. Creación de Vinculación Partida x Estación** | **A / R** | I | **R** |
| **4. Actualización / Cambio de Tipo Preciario** | **A / R** | I | **R** |
| **5. Retiro / Eliminación de Asignación** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_admin ["Actor: Administrador de Preciarios y Tarifas"]

        A(["🟢 Inicio: Consola Preciario por Estación"]) --> act_cargar["📋 Carga de Grilla Principales Partidas (#tblPqtPartidas)"]

        act_cargar --> act_opcion{"❓ Selección de Operación"}

        

        act_opcion -- "Nueva Asignación" --> modal_crear["✏️ Abrir Modal (#mdlPqtPartidas)"]

        act_opcion -- "Filtrar Catálogo" --> act_filtrar["🔍 Filtrar por Proyecto / Subproyecto"]

        act_opcion -- "Eliminar Registro" --> act_delete["🗑️ Confirmar Retiro de Vinculación"]



        modal_crear --> select_proy["1. Seleccionar Proyecto (selectProyecto)"]

        select_proy --> select_sub["2. Seleccionar Subproyecto (selectSubproyecto)"]

        select_sub --> select_est["3. Seleccionar Estación (cmbEstacion)"]

        select_est --> select_part["4. Seleccionar Partida MO (cmbPartida)"]

        select_part --> select_prec["5. Seleccionar Tipo Preciario (cmbTipoPreciario)"]

        select_prec --> act_save["💾 Guardar Vinculación (btnSavePqtPartidas)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Transaccionalidad)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 439"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_getall["📊 Carga Dataset (PqtPartidasPaquetizadasXEstacion/getAll)"]

        proc_getall --> act_opcion



        select_proy --> cascada_sub["🔄 Fetch Subproyectos (/subProyectos)"]

        select_sub --> cascada_part["🔄 Fetch Partidas (/partidas)"]



        act_save --> val_duplicado{"❓ ¿Existe Vinculación Partida x Estación?"}

        val_duplicado -- "Duplicado" --> err_dup["⚠️ Alerta: La asignación ya existe"]

        val_duplicado -- "No Existe" --> proc_save["💾 Inserción Transaccional (/create)"]

        proc_save --> ok_save["✅ Confirmación de Guardado Exitoso"]

        ok_save --> proc_audit["📝 Registro de Auditoría (RN-GLO-002)"]



        act_delete --> proc_delete["🗑️ Inactivación / Delete (/delete)"]

    end



    subgraph sub_downstream ["Consumo Downstream (Valorización Paquetizada)"]

        proc_audit --> act_val["⚙️ Motor de Liquidación y Valorización:<br>Cálculo de montos MO por tipo preciario asignado"]

        act_val --> F(["🔴 Fin del Proceso"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Administrador de Preciarios y Tarifas

    participant UI as Consola Web (v_mant_pqt_partidas_paquetizadas_x_estacion)

    participant CTRL as Controlador C_mant_pqt_partidas_paquetizadas_x_estacion

    participant MDL as Modelo M_pqt_partidas_paquetizadas_x_estacion

    participant DB as Base de Datos PostgreSQL / MySQL



    U->>UI: 1. Navega a /PqtPartidasPaquetizadasXEstacion/main

    UI->>CTRL: 2. Petición GET main()

    CTRL->>CTRL: 3. Valida Permiso DB 439 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso

        CTRL-->>UI: Redirige a /login

    else Con Permiso

        CTRL-->>UI: Renderiza vista v_mant_pqt_partidas_paquetizadas_x_estacion

    end



    UI->>CTRL: 4. Petición POST /PqtPartidasPaquetizadasXEstacion/getAll

    CTRL->>MDL: 5. Invoca M_pqt_partidas_paquetizadas_x_estacion::getAll()

    MDL->>DB: 6. SELECT de partidas paquetizadas por estación

    DB-->>MDL: 7. Retorna lista de vinculaciones

    MDL-->>CTRL: 8. Dataset empaquetado

    CTRL-->>UI: 9. Responde JSON para llenar #tblPqtPartidas



    U->>UI: 10. Abre #mdlPqtPartidas y selecciona selectProyecto

    UI->>CTRL: 11. Petición POST /PqtPartidasPaquetizadasXEstacion/subProyectos (idProyecto)

    CTRL->>MDL: 12. Invoca getSubProyectos(idProyecto)

    MDL-->>CTRL: 13. Lista de subproyectos

    CTRL-->>UI: 14. Llena combo selectSubproyecto



    U->>UI: 15. Selecciona estación, partida y tipo preciario y clic en btnSavePqtPartidas

    UI->>CTRL: 16. Petición POST /PqtPartidasPaquetizadasXEstacion/create (payload)

    CTRL->>MDL: 17. Invoca insert(data)

    MDL->>DB: 18. INSERT INTO pqt_partidas_paquetizadas_x_estacion

    DB-->>MDL: 19. Confirmación de inserción

    MDL-->>CTRL: 20. Resultado exitoso

    CTRL-->>UI: 21. Responde JSON de confirmación

    UI-->>U: 22. Notifica éxito y recarga #tblPqtPartidas

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `tblPqtPartidas` | Grilla Datatable | Endpoint `/PqtPartidasPaquetizadasXEstacion/getAll` | Grilla interactiva de asignaciones Partida x Estación x Preciario |
| `mdlPqtPartidas` | Modal Emergente | Selector `mdlPqtPartidas` | Ventana emergente para la creación/edición de asignaciones |
| `selectProyecto` | Select Cascada | Endpoint `/proyectos` | Selección del proyecto maestro |
| `selectSubproyecto` | Select Cascada | Endpoint `/subProyectos` | Selección dependiente del subproyecto |
| `cmbEstacion` | Select | Endpoint `/getInfoPartidasxEstacion` | Selección de la estación de trabajo (FO, Coaxial, etc.) |
| `cmbPartida` | Select | Endpoint `/partidas` | Selección de la partida de mano de obra paquetizada |
| `cmbTipoPreciario` | Select | Endpoint `/getInfoPartidasxEstacion` | Asignación del esquema de tipo preciario vigente |
| `btnSavePqtPartidas` | Botón Transaccional | Endpoint `/create` / `/update` | Ejecuta el guardado de la parametrización en base de datos |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| --- | `MSG-FIJ-001` | --- | --- | --- | --- |
|---|---|---|
| Acceso sin Permiso DB 439 | `hasPermiso == 0` | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Asignación duplicada de Partida x Estación | Error de Clave Única SQL | Detención del guardado y alerta modal | `"La asignación de partida por estación ya se encuentra registrada."` |
| Subproyecto no seleccionado en cascada | Validación Frontend / Backend | Bloqueo del selector dependiente de partidas | `"Debe seleccionar un subproyecto válido."` |


## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-020 - Parametrización de Preciarios Paquetizados:** Regula la relación entre partidas de mano de obra, estaciones de infraestructura y tipos de preciario contractuales.

* **RN-GLO-001 - Autorización por Rol y Permiso RBAC:** Restringe el acceso al módulo a usuarios con Permiso DB 439.

* **RN-GLO-002 - Auditoría Delta Inmutable:** Exige el registro inmutable del usuario y fecha ante cualquier modificación de precios o asignaciones.

* **RN-GLO-003 - Integración Asíncrona Event-Driven:** Sincroniza las actualizaciones de preciarios con el motor de liquidación.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta General de Asignaciones Partida x Estación
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta general de asignaciones partida x estación dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/PqtPartidasPaquetizadasXEstacion/getAll`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 439 y lectura de `pqt_partidas_paquetizadas_x_estacion`.
* **Resultado y Efecto de Negocio:** Listado de vinculaciones para cargar `#tblPqtPartidas`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Carga en Cascada de Catálogos (Proyectos, Subproyectos, Partidas)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de carga en cascada de catálogos (proyectos, subproyectos, partidas) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificadores `idProyecto` / `idSubproyecto`.
* **Lógica de Decisión y Reglas de Negocio:** Invocaciones asíncronas a `getProyectos`, `getSubProyectos` y `getPartidasByProyectoSubproyecto`.
* **Resultado y Efecto de Negocio:** Opciones dinámicas para poblar los controles del modal.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Registro / Modificación de Asignación Preciario x Estación
* **Propósito Operativo:** Permitir la ejecución de la capacidad de registro / modificación de asignación preciario x estación dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Payload con `id_proyecto`, `id_subproyecto`, `id_estacion`, `id_partida`, `id_tipo_preciario`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de no-duplicidad e inserción/actualización en la base de datos con auditoría delta.
* **Resultado y Efecto de Negocio:** Respuesta JSON de confirmación, notificación de éxito y recarga de grilla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
