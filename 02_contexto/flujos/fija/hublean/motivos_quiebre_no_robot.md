---

flow_id: "FLUJO-HUB-015"

name: "Flujo Oficial de Mantenimiento Motivos de Quiebre - No Robot"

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

  route: "Quiebres/CatalogNoBot"

  permission_db_id: 437

  controller: "controllers/cf_quiebres/C_tipificacion_robot.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-GLO-003"

  - "RN-FIJ-021"

---



# Flujo Oficial de Mantenimiento Motivos de Quiebre - No Robot (`Quiebres/CatalogNoBot`)



> **Identificador del Flujo:** `FLUJO-HUB-015`  

> **Propósito:** Gobernar la parametrización y clasificación de causales de quiebre operacionales/manuales (No Robot) para los segmentos de Red Fija y Móvil, definiendo áreas responsables y reglas de liberación.  

> **Ruta Legacy de Acceso:** `Quiebres/CatalogNoBot` (Permiso DB: 437 - Motivos Quiebre - No Robot, Módulo Padre 426: Mantenimiento)  

> **Dominio:** Red Fija / Quiebres Operacionales (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Permitir a los analistas de **Quiebres e Incidencias** la administración del catálogo maestro de motivos de paralización de obras no robotizadas (Quiebres No Bot). El módulo habilita la definición de causales manuales, asigna el ámbito de responsabilidad para la gestión del destrabe (Despacho, GETEC o Ambos) y parametriza la habilitación de banderas de liberación manual para obras retenidas en Fija y Móvil.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Quiebres e Incidencias | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Catálogo por Segmento (Fija / Móvil)** | **A / R** | I | **S** |
| **2. Alta de Motivo de Quiebre Operacional** | **A / R** | I | **S** |
| **3. Asignación de Área Responsable (Despacho/GETEC)** | **A / R** | I | **R** |
| **4. Configuración de Bandera de Liberación Manual** | **A / R** | I | **R** |
| **5. Actualización / Inhabilitación de Motivo** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_gestor ["Actor: Gestor de Quiebres e Incidencias"]

        A(["🟢 Inicio: Consola Motivos Quiebre No Robot"]) --> act_cargar["📋 Selección de Segmento y Carga de Grilla<br>(tblMotivosFija / tblMotivosMovil)"]

        act_cargar --> act_opcion{"❓ Acción a Ejecutar"}

        

        act_opcion -- "Crear Nuevo Motivo" --> modal_crear["✏️ Abrir Modal de Registro (#mdlMotivo)"]

        act_opcion -- "Editar Motivo Existente" --> modal_editar["✏️ Seleccionar Fila y Cargar Datos Modal"]

        

        modal_crear & modal_editar --> form_datos["📝 Ingresar Descripción (motivo_motivoDesc), Área Responsable (resp_desp/resp_getec) y Liberación (checkFlgLiberacion)"]

        form_datos --> act_save["💾 Confirmar Guardado (btnSave)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Transaccionalidad)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 437"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Carga de Motivos vía M_motivo::getAll"]

        proc_list --> act_opcion



        act_save --> val_datos{"❓ Datos Mínimos Válidos"}

        val_datos -- "Incompletos" --> err_val["⚠️ Alerta de Validación Preventiva"]

        val_datos -- "Válidos" --> proc_save["💾 Persistir en Tabla motivo (M_motivo::insert)"]

        proc_save -- "Error BD" --> err_bd["❌ Alerta: Tabla no válida o error de BD"]

        proc_save -- "Éxito BD" --> ok_save["✅ Confirmación de Guardado Exitoso"]

        ok_save --> proc_audit["📝 Registro de Auditoría (RN-GLO-002)"]

    end



    subgraph sub_downstream ["Consumo Downstream (Bandeja de Quiebres Operacionales)"]

        proc_audit --> act_bandeja["⚙️ Consola de Quiebres Manuales:<br>Clasificación de Obras Detenidas y Asignación de Responsable"]

        act_bandeja --> F(["🔴 Fin del Proceso"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Gestor de Quiebres e Incidencias

    participant UI as Consola Web (v_mant_motivos_quiebre_no_bot)

    participant CTRL as Controlador C_tipificacion_robot

    participant MDL as Modelo M_motivo

    participant DB as Base de Datos PostgreSQL / MySQL



    U->>UI: 1. Accede a /Quiebres/CatalogNoBot

    UI->>CTRL: 2. Petición GET QuiebresNoBot()

    CTRL->>CTRL: 3. Valida Permiso DB 437 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso

        CTRL-->>UI: Redirige a /login

    else Con Permiso

        CTRL-->>UI: Renderiza vista v_mant_motivos_quiebre_no_bot

    end



    UI->>CTRL: 4. Petición POST /Quiebres/CatalogNoBot/ask (idMotivo)

    CTRL->>MDL: 5. Invoca M_motivo::getById(idMotivo)

    MDL->>DB: 6. SELECT * FROM motivo WHERE idMotivo = ?

    DB-->>MDL: 7. Retorna registro de motivo

    MDL-->>CTRL: 8. Objeto empaquetado

    CTRL-->>UI: 9. Responde JSON con los datos del motivo para edición



    U->>UI: 10. Modifica datos en #mdlMotivo y hace clic en btnSave

    UI->>CTRL: 11. Petición POST /Quiebres/CatalogNoBot/save (payload)

    CTRL->>MDL: 12. Invoca M_motivo::insert(datos)

    MDL->>DB: 13. INSERT / UPDATE en tabla motivo

    DB-->>MDL: 14. Confirmación de persistencia

    MDL-->>CTRL: 15. Resultado transaccional

    CTRL-->>UI: 16. Responde JSON confirmando éxito

    UI-->>U: 17. Notifica éxito y actualiza grillas tblMotivosFija / tblMotivosMovil

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `tblMotivosFija` | Grilla Datatable | Modelo `M_motivo::getAll` (`dominio = fija`) | Visualización de causales de quiebre operacional para Red Fija |
| `tblMotivosMovil` | Grilla Datatable | Modelo `M_motivo::getAll` (`dominio = movil`) | Visualización de causales de quiebre operacional para Red Móvil |
| `mdlMotivo` | Modal Emergente | Selector `mdlMotivo` | Modal para el alta y edición de causales de quiebre no bot |
| `motivo_motivoDesc` | Input Texto | Insumo string | Descripción clara de la causal de parálisis de obra |
| `resp_desp` / `resp_getec` / `resp_both` | Radio Buttons | Opciones de catálogo | Asignación del área responsable de la gestión (Despacho / GETEC / Ambos) |
| `checkFlgLiberacion` | Checkbox | Booleano `0 / 1` | Habilita la bandera de liberación manual en bandeja |
| `motivo_estado` | Select | `ACTIVO / INACTIVO` | Estado del motivo en el catálogo maestro |
| `btnSave` | Botón Transaccional | Endpoint `/Quiebres/CatalogNoBot/save` | Invoca el guardado transaccional en base de datos |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| --- | `MSG-FIJ-001` | --- | --- | --- | --- |
|---|---|---|
| Acceso sin Permiso DB 437 | `hasPermiso == 0` | Redirección forzada al módulo de autenticación | Redirección automática a Login (`redirect('login')`) |
| Invocación con tabla no autorizada | `Exception("Tabla no válida.")` | Captura de excepción y detención de la mutación | `"Tabla no válida."` |
| Descripción vacía al intentar guardar | Validación JS / Backend | Alerta preventiva modal y retención del foco | `"Debe ingresar la descripción del motivo"` |


## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-021 - Categorización de Quiebres Operacionales:** Define la estructura de responsabilidad y liberación para causales no robotizadas de paralización de obra.

* **RN-GLO-001 - Autorización por Rol y Permiso RBAC:** Restringe la administración del catálogo a usuarios con Permiso DB 437.

* **RN-GLO-002 - Auditoría Delta Inmutable:** Registra inmutablemente la traza del usuario y fecha de modificación del motivo.

* **RN-GLO-003 - Notificación Transaccional:** Dispara la actualización de catálogos en las consolas de obras en tiempo real.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta de Catálogo de Motivos No Robot (Fija / Móvil)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta de catálogo de motivos no robot (fija / móvil) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/Quiebres/CatalogNoBot`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 437 y recuperación de motivos desde `M_motivo::getAll`.
* **Resultado y Efecto de Negocio:** Carga de los listados en `tblMotivosFija` y `tblMotivosMovil`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Consulta Detallada de Motivo por ID
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta detallada de motivo por id dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador `idMotivo` enviado vía POST a `/Quiebres/CatalogNoBot/ask`.
* **Lógica de Decisión y Reglas de Negocio:** Invocación a `M_motivo::getById` para recuperar los atributos del registro.
* **Resultado y Efecto de Negocio:** Respuesta JSON que cualifica los campos del modal `#mdlMotivo`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Guardado y Modificación de Motivos No Robot
* **Propósito Operativo:** Permitir la ejecución de la capacidad de guardado y modificación de motivos no robot dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Payload con `motivo_motivoDesc`, área responsable, bandera de liberación y estado.
* **Lógica de Decisión y Reglas de Negocio:** Inserción/actualización transaccional en `motivo` vía `M_motivo::insert` con traza de auditoría.
* **Resultado y Efecto de Negocio:** Confirmación JSON de éxito, notificación en pantalla y actualización de grillas.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
