---

flow_id: "FLUJO-HUB-005"

name: "Flujo Oficial de Dashboard Gestión VR"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-077"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getDashboardValeReserva"

  permission_db_id: 397

  controller: "controllers/cf_hublean_presupuestal/C_hublean_dashboardValeReserva.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-008"

  - "RN-GLO-004"

---



# Flujo Oficial de Dashboard Gestión VR (`getDashboardValeReserva`)



> **Identificador del Flujo:** `FLUJO-HUB-005`  

> **Propósito:** Tablero de control operacional, monitoreo y auditoría de Vales de Reserva (VR) de materiales por nivel de responsabilidad (RPA, Pendiente Aprobación, Sin Presupuesto, Sin Configuración, Suspendido), rango de días transcurridos y proyectos.  

> **Ruta Legacy de Acceso:** `getDashboardValeReserva` (Permiso DB: 397 - Dashboard Gestión VR, Módulo Padre 251: Dashboard)  

> **Dominio:** Red Fija / Materiales & Vales de Reserva (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los analistas de **Logística, Materiales y Coordinadores de Proyecto** una consola analítica de supervisión en tiempo real sobre los Vales de Reserva (VR). El módulo evalúa los montos valorizados de materiales, clasificándolos por nivel de responsabilidad (`1.GESTION RPA`, `2.EN ESPERA DE APROBACION`, `3.SIN PRESUPUESTO`, `4.SIN CONFIGURACION`, `5.SUSPENDIDO`), antigüedad en días (0-2d, 3-5d, 6-15d, 16-30d, >=31d) y distribución por Proyecto, permitiendo identificar cuellos de botella en el aprovisionamiento de materiales.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Administrador de Logística y Materiales | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Monitoreo de Vales de Reserva por Responsable** | **A / R** | I | **S** |
| **2. Drill-Down por Proyecto y Subproyecto (Nivel 2)** | **A / R** | I | **R** |
| **3. Exportación de Reporte Consolidado VR Excel** | **A / R** | I | **S** |
| **4. Exportación de Detalle Transaccional de Materiales** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_logistica ["Actor: Administrador de Logística y Materiales"]

        A(["🟢 Inicio: Consola Dashboard Gestión VR"]) --> act_cargar["📋 Carga de Tablero Central (/getDashboardValeReserva)"]

        act_cargar --> act_nivel1["📊 Visualización por Responsable de VR (#tblDashVRResponsable)"]

        act_nivel1 --> act_decision{"❓ Selección de Análisis"}

        

        act_decision -- "Ver Detalle por Proyecto (Nivel 2)" --> drill_proy["🔍 Clic en Responsable (/getListaPoyectoSNDashboardVR)"]

        drill_proy --> act_nivel2["📋 Visualización por Proyecto (#tblPoyectoSNDashboardVR)"]

        

        act_decision -- "Exportar Consolidado VR" --> act_excel_c["📥 Descargar Reporte Consolidado (/descargarDashboardVR)"]

        act_decision -- "Exportar Detalle Materiales" --> act_excel_d["📥 Descargar Detalle VR (/descConsolVR)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Logística)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 397"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Invocación M_hublean_DashboardPresupuestal::getDashVRResponsable"]

        proc_list --> act_nivel1



        drill_proy --> proc_n2["🔄 Invocación M_hublean_DashboardPresupuestal::getDashboardProyecto"]

        act_excel_c & act_excel_d --> proc_excel["⚡ Generación de Planilla Excel via PhpSpreadsheet / Excel Lib"]

        proc_excel --> ok_excel["✅ Descarga del Reporte Consolidado / Detallado VR"]

    end



    subgraph sub_downstream ["Gestión de Aprovisionamiento SAP VR"]

        proc_n2 --> F(["🔴 Fin de Navegación Analítica"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Administrador de Logística y Materiales

    participant UI as Consola Web (v_hublean_dashboardValeReserva)

    participant CTRL as Controlador C_hublean_dashboardValeReserva

    participant MDL as Modelo M_hublean_DashboardPresupuestal

    participant DB as Base de Datos (aglomerado2, solicitud_vale_reserva)



    U->>UI: 1. Navega a /getDashboardValeReserva

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 397 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso RBAC 397

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 397

        CTRL-->>UI: Renderiza vista v_hublean_dashboardValeReserva

    end



    UI->>CTRL: 4. Petición POST /makeHTMLDashVRResponsable (fecha, gerencia, proyecto)

    CTRL->>MDL: 5. Invoca getDashVRResponsable(fecha, gerencia, proyecto)

    MDL->>DB: 6. SELECT en aglomerado2 agrupando por Responsable

    DB-->>MDL: 7. Dataset de saldos de VR y montos de material

    MDL-->>CTRL: 8. Resumen Nivel 1

    CTRL-->>UI: 9. Renderiza grilla #tblDashVRResponsable y gráficos Highcharts



    U->>UI: 10. Selecciona un Responsable para ver detalle por Proyecto

    UI->>CTRL: 11. Petición POST /getListaPoyectoSNDashboardVR (responsable, fecha)

    CTRL->>MDL: 12. Invoca getDashboardProyecto(responsable, fecha)

    MDL-->>CTRL: 13. Resumen por Proyecto

    CTRL-->>UI: 14. Renderiza grilla Nivel 2 (#tblPoyectoSNDashboardVR)

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tblDashVRResponsable` | Grilla Datatable | Endpoint `/makeHTMLDashVRResponsable` | Nivel 1: Resumen de Vales de Reserva por área/nivel de responsabilidad |
| `#tblPoyectoSNDashboardVR` | Grilla Datatable | Endpoint `/getListaPoyectoSNDashboardVR` | Nivel 2: Detalle de Vales de Reserva por Proyecto y Subproyecto |
| `#btnDescargarDashboardVR` | Botón Exportación | Endpoint `/descargarDashboardVR` | Genera y descarga el consolidado gerencial de VR en formato Excel |
| `#btnDescConsolVR` | Botón Exportación | Endpoint `/descConsolVR` | Descarga la bitácora detallada de transacciones de materiales |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 397 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de Vales de Reserva en la fecha | `MSG-FIJ-002` | Dataset vacío (`count == 0`) | Logística / Materiales | Visualización de saldos en cero en la consola | `"No se registraron Vales de Reserva para los filtros seleccionados."` |
| Fallo en la generación de reporte Excel | `MSG-FIJ-003` | Excepción PHP / Memory Limit | Soporte de Sistemas | Captura de excepción y detención de descarga | `"Error al generar el consolidado de Vales de Reserva."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-008 - Clasificación de Niveles de Responsabilidad VR:** Agrupa las OTs en 5 estados (`1.GESTION RPA`, `2.EN ESPERA DE APROBACION`, `3.SIN PRESUPUESTO`, `4.SIN CONFIGURACION`, `5.SUSPENDIDO`).

* **RN-GLO-004 - Control de Materiales y Vales de Reserva:** Exige que toda asignación de materiales esté respaldada por una Solicitud de VR válida en SAP.

* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe el acceso a la consola a usuarios autorizados con Permiso DB 397.

* **RN-GLO-002 - Auditoría de Consultas Logísticas:** Registra inmutablemente las consultas y exportaciones de Vales de Reserva.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo Nivel 1 de Vales de Reserva por Responsable
* **Propósito Operativo:** Permitir la ejecución de la capacidad de monitoreo nivel 1 de vales de reserva por responsable dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/getDashboardValeReserva` con la fecha y filtros activos.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 397 y consulta en `aglomerado2` vía `M_hublean_DashboardPresupuestal::getDashVRResponsable`.
* **Resultado y Efecto de Negocio:** Renderizado de la grilla `#tblDashVRResponsable` y tableros analíticos Highcharts.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Drill-Down por Proyecto y Subproyecto (Nivel 2)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de drill-down por proyecto y subproyecto (nivel 2) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros `responsable`, `fecha` y `idGerencia` vía POST.
* **Lógica de Decisión y Reglas de Negocio:** Invocación a `getDashboardProyecto` para filtrar los VR por proyecto.
* **Resultado y Efecto de Negocio:** Dataset en JSON para poblar la grilla secundaria `#tblPoyectoSNDashboardVR`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Exportación Consolidada y Detallada de Vales de Reserva
* **Propósito Operativo:** Permitir la ejecución de la capacidad de exportación consolidada y detallada de vales de reserva dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Invocaciones GET a `/descargarDashboardVR` y `/descConsolVR`.
* **Lógica de Decisión y Reglas de Negocio:** Extracción completa de registros de `solicitud_vale_reserva` y generación de la planilla Excel.
* **Resultado y Efecto de Negocio:** Descarga de libros Excel con el detalle o resumen de materiales.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
