---

flow_id: "FLUJO-HUB-016"

name: "Flujo Oficial de Mantenimiento Motivos de Quiebre - Robot"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-089"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "Quiebres/Catalog"

  permission_db_id: 436

  controller: "controllers/cf_quiebres/C_tipificacion_robot.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-GLO-003"

  - "RN-FIJ-022"

---



# Flujo Oficial de Mantenimiento Motivos de Quiebre - Robot (`Quiebres/Catalog`)



> **Identificador del Flujo:** `FLUJO-HUB-016`  

> **Propósito:** Gobernar la parametrización, homologación y control operacional del catálogo de motivos de quiebres automatizados (Robot / RPA OC), tipificaciones HubLean/GETEC y reglas de contingencia para la automatización de la bandeja de quiebres.  

> **Ruta Legacy de Acceso:** `Quiebres/Catalog` (Permiso DB: 436 - Motivos Quiebre - Robot, Módulo Padre 426: Mantenimiento)  

> **Dominio:** Red Fija / Quiebres & Automatización RPA (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Permitir a los analistas y gestores del área de **Quiebres e Incidencias** la parametrización y homologación continua del catálogo de causales de quiebre robotizadas. El módulo establece la equivalencia exacta entre los mensajes de respuesta emitidos por los robots de automatización RPA en SAP, las tipificaciones internas de HubLean/GETEC y los motivos maestros de paralización de obras, garantizando la derivación automática o resolución asistida de solicitudes de Orden de Compra (OC).



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Quiebres e Incidencias | Supervisor de Obra / Coordinador | HubLean / Motor RPA (Sistema) |
|---|:---:|:---:|:---:|
| **1. Consulta de Catálogo y Homologaciones RPA** | **A / R** | I | **S** |
| **2. Registro de Motivo Maestro de Quiebre** | **A / R** | I | **S** |
| **3. Parametrización de Equivalencias Robot RPA** | **A / R** | I | **R** |
| **4. Inserción de Mensaje / Tipificación Adicional** | **A / R** | I | **R** |
| **5. Ejecución Automática en Bandeja de Quiebres** | I | I | **A / R** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_gestor ["Actor: Gestor de Quiebres e Incidencias"]

        A(["🟢 Inicio: Consola Motivos Quiebre Robot"]) --> act_cargar["📋 Consultar Grilla de Motivos y Tipificaciones Bot (#tblMotivos)"]

        act_cargar --> act_decision{"❓ Acción a Ejecutar"}

        

        act_decision -- "Nuevo Motivo Maestro" --> modal_motivo["✏️ Abrir Modal Motivo (#mdlMotivo)"]

        act_decision -- "Parametrizar Tipificación Bot" --> modal_robot["✏️ Abrir Modal Tipificación Bot (#mdlRobot)"]

        act_decision -- "Nuevo Mensaje Adicional" --> modal_adicional["✏️ Abrir Modal Mensaje Adicional (#mdlAdicional)"]

        

        modal_motivo --> form_motivo["📝 Ingresar Código (motivo_idMotivo) y Descripción"]

        modal_robot --> form_robot["📝 Homologar Tipificación Robot RPA, HubLean y GETEC"]

        modal_adicional --> form_adicional["📝 Inyectar Mensaje Literal de Bot RPA"]

        

        form_motivo & form_robot & form_adicional --> act_save["💾 Confirmar Guardado (btnSave)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Transaccionalidad)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 436"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_load["📊 Carga de Datos desde M_motivo y M_tipificacion_robot_rpa_oc"]

        proc_load --> act_decision



        act_save --> val_tabla{"❓ Validación de Tabla Destino"}

        val_tabla -- "Inválida" --> err_tabla["❌ Alerta: Tabla no válida"]

        val_tabla -- "Válida" --> proc_save["💾 Persistir en BD (M_tipificacion_robot_rpa_oc / M_motivo)"]

        proc_save --> ok_save["✅ Confirmación de Guardado Exitoso"]

        ok_save --> proc_audit["📝 Registro de Auditoría (RN-GLO-002)"]

    end



    subgraph sub_downstream ["Consumo Downstream (Motor RPA Quiebres)"]

        proc_audit --> act_rpa["🤖 Motor Bot RPA OC / Bandeja de Quiebres:<br>Evaluación de Mensajes y Asignación de Estado"]

        act_rpa --> F(["🔴 Fin del Proceso"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Gestor de Quiebres e Incidencias

    participant UI as Consola Web (v_mant_motivos_quiebre)

    participant CTRL as Controlador C_tipificacion_robot

    participant MDL as Modelos (M_motivo / M_tipificacion_robot)

    participant DB as Base de Datos PostgreSQL / MySQL



    U->>UI: 1. Accede a /Quiebres/Catalog

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 436 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso

        CTRL-->>UI: Redirige a /login

    else Con Permiso

        CTRL-->>UI: Renderiza vista v_mant_motivos_quiebre

    end



    UI->>CTRL: 4. Petición POST /Quiebres/Catalog/askBy (tabla, id)

    CTRL->>MDL: 5. Invoca M_tipificacion_robot_rpa_oc::getById(id)

    MDL->>DB: 6. SELECT * FROM tipificacion_robot_rpa_oc WHERE id = ?

    DB-->>MDL: 7. Retorna registro de tipificación

    MDL-->>CTRL: 8. Registro empaquetado

    CTRL-->>UI: 9. Responde JSON con los datos para poblar modal



    U->>UI: 10. Edita los campos en #mdlRobot y presiona btnSave

    UI->>CTRL: 11. Petición POST /Quiebres/Catalog/save (tabla, payload)

    CTRL->>MDL: 12. Invoca M_tipificacion_robot_rpa_oc::insert(toSave)

    MDL->>DB: 13. INSERT / UPDATE en tipificacion_robot_rpa_oc

    DB-->>MDL: 14. Confirmación de persistencia

    MDL-->>CTRL: 15. Resultado transaccional

    CTRL-->>UI: 16. Responde JSON confirmando éxito y mensaje de refresco

    UI-->>U: 17. Muestra notificación de éxito y recarga #tblMotivos

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `tblMotivos` | Grilla Datatable | Modelo `M_tipificacion_robot_rpa_oc::getAll` | Muestra la lista consolidada de homologaciones de quiebres robot |
| `mdlMotivo` | Modal Emergente | Tabla `motivo` | Registro de causales maestras de paralización de obras |
| `mdlRobot` | Modal Emergente | Tabla `tipificacion_robot_rpa_oc` | Parametrización de equivalencias entre Robot RPA, HubLean y GETEC |
| `mdlAdicional` | Modal Emergente | Tabla `tipificacion_adicional_robot_rpa_oc` | Inserción de mensajes y textos literales adicionales emitidos por bots |
| `motivo_idMotivo` | Input Texto / Select | Campo `idMotivo` | Identificador único del motivo maestro de quiebre |
| `robot_tipificacion_robot` | Input Texto | Insumo string | Texto o código de error retornado por el robot RPA en SAP |
| `robot_tipificacion_hublean` | Input Texto | Insumo string | Descripción estandarizada para consumo en consolas HubLean |
| `robot_tipificacion_getec` | Input Texto | Insumo string | Categorización para el área de control presupuestal GETEC |
| `btnSave` | Botón Transaccional | Endpoint `/Quiebres/Catalog/save` | Invoca la persistencia o actualización en la tabla parametrizada |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| --- | `MSG-FIJ-001` | --- | --- | --- | --- |
|---|---|---|
| Acceso sin Permiso DB 436 | `hasPermiso == 0` | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Invocación con nombre de tabla no autorizada | `Exception("Tabla no válida.")` | Detención de la transacción backend | `"Tabla no válida."` |
| Intento de registro duplicado de código | Error de Clave Única SQL | Captura de excepción y bloqueo de guardado | `"Código de motivo o tipificación ya existente"` |


## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-022 - Homologación de Causales de Quiebre Robotized:** Garantiza que todo mensaje o código de error retornado por robots RPA se traduzca de forma determinista a un motivo maestro y tipificación de negocio.

* **RN-GLO-001 - Autorización por Rol y Permiso RBAC:** Restringe el mantenimiento del catálogo de quiebres robot a usuarios con Permiso DB 436.

* **RN-GLO-002 - Auditoría Delta Inmutable:** Exige el registro inmutable del usuario y timestamp ante cualquier alta o modificación de homologaciones.

* **RN-GLO-003 - Integración Asíncrona Event-Driven:** Notifica las actualizaciones del catálogo a los motores de automatización mediante eventos de dominio.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta General de Motivos y Homologaciones Robot
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta general de motivos y homologaciones robot dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/Quiebres/Catalog`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 436 y recuperación de registros desde `motivo`, `tipificacion_robot_rpa_oc` y `tipi_coder_x_responsable`.
* **Resultado y Efecto de Negocio:** Renderizado de la grilla `#tblMotivos` con las homologaciones activas.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Consulta Detallada de Registro por ID
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta detallada de registro por id dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros `tabla` y `id` vía POST a `/Quiebres/Catalog/askBy`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de la tabla destino y ejecución de `getById` en el modelo correspondiente.
* **Resultado y Efecto de Negocio:** Dataset en formato JSON para poblar los campos del modal de edición seleccionado.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Guardado y Homologación de Tipificación Robot
* **Propósito Operativo:** Permitir la ejecución de la capacidad de guardado y homologación de tipificación robot dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetro `tabla` y payload con datos (`robot_tipificacion_robot`, `robot_tipificacion_hublean`, `robot_tipificacion_getec`).
* **Lógica de Decisión y Reglas de Negocio:** Validación de rango/no vacíos y ejecución de inserción/actualización en la base de datos con registro de auditoría.
* **Resultado y Efecto de Negocio:** Respuesta JSON de éxito, notificación en pantalla y actualización en tiempo real de la grilla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
