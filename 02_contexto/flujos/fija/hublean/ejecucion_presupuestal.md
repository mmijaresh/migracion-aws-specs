---

flow_id: "FLUJO-HUB-006"

name: "Flujo Oficial de Ejecución Presupuestal"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-079"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "dashboard_presupuestal"

  permission_db_id: 393

  controller: "controllers/cf_hublean_presupuestal/C_hublean_presupuestal_reporte.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-004"

---



# Flujo Oficial de Ejecución Presupuestal (`dashboard_presupuestal`)



> **Identificador del Flujo:** `FLUJO-HUB-006`  

> **Propósito:** Consola ejecutiva de control y monitoreo de la ejecución presupuestal por capa técnica, estatus de programación (Programado vs. Sin Programación), estatus de despliegue (Real, Comprometido, Disponible) y análisis de curvas de avance PDC (Planificación y Despliegue de Certificación).  

> **Ruta Legacy de Acceso:** `dashboard_presupuestal` (Permiso DB: 393 - Ejecución Presupuestal, Módulo Padre 251: Dashboard)  

> **Dominio:** Red Fija / Control Presupuestal (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los **Analistas Presupuestales, Gerentes de Proyecto y Jefes de Despliegue** un tablero analítico para evaluar la distribución del presupuesto de inversión y mantenimiento. El módulo segmenta los presupuestos asignados por Promotor y Capa Técnica (`ACCESO FO`, `TRANSPORTE`, `CORE IP`, `ENERGIA`), monitorea el estado de programación de obras, evalúa los fondos Ejecutados (Real), Comprometidos y Disponibles, y proyecta las metas de certificación acumulada (curvas PDC 8+4, 9+3, 10+2, 11+1).



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Analista Presupuestal / Gerente de Proyecto | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Monitoreo de Estatus de Programación por Capa Técnica** | **A / R** | I | **S** |
| **2. Análisis de Estatus de Despliegue (Real, Comprometido, Disponible)** | **A / R** | C | **R** |
| **3. Proyección y Seguimiento de Curvas PDC por Mes Contable** | **A / R** | I | **S** |
| **4. Exportación de Reporte Consolidado Presupuestal en Excel** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_analista ["Actor: Analista Presupuestal / Gerente de Proyecto"]

        A(["🟢 Inicio: Consola Ejecución Presupuestal"]) --> act_cargar["📋 Carga de Consola Central (/dashboard_presupuestal)"]

        act_cargar --> act_promotor["📊 Selección de Promotor (TECNOLOGIA, B2B, MAYORISTA, etc.)"]

        act_promotor --> act_decision{"❓ Tipo de Análisis Deseado"}

        

        act_decision -- "Ver Estatus de Programación" --> prog_capa["🔍 Consulta Programado vs Sin Programar (/get_sp_report)"]

        act_decision -- "Ver Estatus de Despliegue" --> despl_capa["📊 Consulta Real, Comprometido y Disponible (/getListaDespliegue)"]

        act_decision -- "Analizar Curva PDC" --> pdc_curva["📈 Consulta Avance Acumulado PDC (/listarPDC)"]

        

        act_decision -- "Exportar Reporte Excel" --> act_excel["📥 Descargar Reporte Presupuestal (/descargarDasboardEstatusDespliegue)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Presupuesto)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 393"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Invocación M_hublean_presupuestal::traerUltimoLogPresupuestal"]

        proc_list --> act_promotor



        prog_capa --> proc_sp["🔄 Invocación M_hublean_presupuestal::get_Lista_StatusProgramacion"]

        despl_capa --> proc_despl["🔄 Invocación M_hublean_presupuestal::reporteStatusDespliegue"]

        pdc_curva --> proc_pdc["📈 Invocación M_hublean_presupuestal::getlistapdcxfecharegistrada"]

        

        proc_sp & proc_despl & proc_pdc --> render_ui["✅ Renderizado de Grillas Datatables y Gráficos Highcharts"]

        act_excel --> proc_excel["⚡ Generación de Planilla Excel via PhpSpreadsheet"]

        proc_excel --> ok_excel["✅ Descarga del Consolidado Presupuestal"]

    end



    subgraph sub_downstream ["Gestión Financiera y Presupuestal PlanObra"]

        render_ui --> F(["🔴 Fin de Navegación Analítica"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Analista Presupuestal / Gerente de Proyecto

    participant UI as Consola Web (v_hublean_presupuestal_reporte)

    participant CTRL as Controlador C_hublean_presupuestal_reporte

    participant MDL as Modelo M_hublean_presupuestal

    participant DB as Base de Datos (t_presupuestal, t_reporte_presupuestal)



    U->>UI: 1. Navega a /dashboard_presupuestal

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 393 (lib_utils::getHTMLMenuHublean)

    alt Sin Permiso RBAC 393

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 393

        CTRL-->>UI: Renderiza vista v_hublean_presupuestal_reporte con log presupuestal

    end



    U->>UI: 4. Selecciona fecha y Promotor para consultar métricas

    UI->>CTRL: 5. Petición POST /get_sp_report (fecha, nonPromr)

    CTRL->>MDL: 6. Invoca get_Lista_StatusProgramacion y reporteStatusDespliegue

    MDL->>DB: 7. SELECT agregados en t_reporte_presupuestal por Capa y Promotor

    DB-->>MDL: 8. Datasets de presupuestos, fondos ejecutados y metas PDC

    MDL-->>CTRL: 9. Compilación de estructura de datos analítica

    CTRL-->>UI: 10. Inyecta HTML en #dt-basic-example y renderiza gráficos Highcharts



    U->>UI: 11. Solicita exportación de Estatus de Despliegue en Excel

    UI->>CTRL: 12. Petición POST /descargarDasboardEstatusDespliegue

    CTRL->>MDL: 13. Extracción de detalle de fondos por proyecto y subproyecto

    MDL-->>CTRL: 14. Dataset consolidado

    CTRL-->>UI: 15. Entrega archivo Excel para descarga

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#dt-basic-example` | Grilla Datatable | Endpoint `/get_sp_report` | Resumen de estatus de programación por Capa técnica (Programado vs. Sin Programación) |
| `#chartEstatusProgramacion` | Gráfico Highcharts | Data JSON Pie/Drilldown | Visualización del porcentaje de fondos programados por capa técnica |
| `#chartEstatusDespliegue` | Gráfico Highcharts | Endpoint `/getListaDespliegue` | Distribución de fondos de presupuesto (Real, Comprometido, Disponible) |
| `#chartPDCLineal` | Gráfico Highcharts | Endpoint `/listarPDC` | Curva de avance acumulado PDC y metas mensuales de certificación |
| `#btnDescargarEstatusDespliegue` | Botón Exportación | Endpoint `/descargarDasboardEstatusDespliegue` | Genera y descarga el reporte consolidado de estatus presupuestal en formato Excel |
| `ckbPromotor` | Botón Radio Inline | Catálogo de Promotores | Selecciona la unidad promotora activa (`TECNOLOGIA`, `B2B`, `MAYORISTA`, etc.) |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 393 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de Cargas Presupuestales | `MSG-FIJ-002` | Dataset vacío (`count == 0`) | Control Presupuestal / Finanzas | Visualización de indicadores en cero | `"No se registraron datos presupuestales para la fecha seleccionada."` |
| Fallo en Generación de Reporte | `MSG-FIJ-003` | Excepción PHP / Memory Limit | Soporte de Sistemas | Captura de excepción y cancela descarga | `"Error al generar el reporte de ejecución presupuestal."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe el acceso a la consola de ejecución presupuestal únicamente a usuarios autorizados con Permiso DB 393.

* **RN-GLO-002 - Trazabilidad y Registro de Auditoría:** Registra la marca de tiempo, usuario gestor e identificadores de promotor en todas las consultas y descargas presupuestales.

* **RN-FIJ-004 - Integridad de Asignación CAPEX / OPEX:** Segmenta los fondos presupuestales según la naturaleza financiera del subproyecto e imputación de materiales.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo de Estatus de Programación por Capa Técnica
* **Propósito Operativo:** Permitir la ejecución de la capacidad de monitoreo de estatus de programación por capa técnica dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/get_sp_report` indicando la `fecha` y el `nombrePromotor`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 393 y consulta de fondos programados vs. sin programación vía `M_hublean_presupuestal::get_Lista_StatusProgramacion`.
* **Resultado y Efecto de Negocio:** Renderizado de la grilla `#dt-basic-example` y gráfico de torta/drilldown Highcharts.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Análisis de Estatus de Despliegue (Real, Comprometido, Disponible)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de análisis de estatus de despliegue (real, comprometido, disponible) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros `fecha` y `nombrePromotor` vía POST a `/getListaDespliegue`.
* **Lógica de Decisión y Reglas de Negocio:** Invocación a `reporteStatusDespliegue` para calcular la distribución de presupuesto Real, Comprometido y Disponible.
* **Resultado y Efecto de Negocio:** Dataset JSON para gráficos de barra y pie en la consola analítica.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Seguimiento y Proyección de Curva PDC por Mes Contable
* **Propósito Operativo:** Permitir la ejecución de la capacidad de seguimiento y proyección de curva pdc por mes contable dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/listarPDC` y `/graficoAcumuladoPDC`.
* **Lógica de Decisión y Reglas de Negocio:** Extracción de metas mensuales de certificación y avance acumulado (`getlistapdcxfecharegistrada`).
* **Resultado y Efecto de Negocio:** Diagrama de líneas acumulado de la meta PDC (curvas 8+4, 9+3, 10+2, 11+1).
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 4: Exportación de Reporte Consolidado Presupuestal
* **Propósito Operativo:** Permitir la ejecución de la capacidad de exportación de reporte consolidado presupuestal dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Invocación a `/descargarDasboardEstatusDespliegue`.
* **Lógica de Decisión y Reglas de Negocio:** Compilación de partidas y saldos presupuestales por proyecto y subproyecto.
* **Resultado y Efecto de Negocio:** Descarga de planilla Excel (`.xlsx`) con el reporte de ejecución presupuestal.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
