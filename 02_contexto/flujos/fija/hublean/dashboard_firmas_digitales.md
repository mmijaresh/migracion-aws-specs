---

flow_id: "FLUJO-HUB-003"

name: "Flujo Oficial de Negocio: Dashboard Firmas Digitales"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-075"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getDashFirmasDigitales"

  permission_db_id: 399

  controller: "controllers/cf_hublean_presupuestal/C_hublean_dashboardFirmasDigitales.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-005"

---



# Flujo Oficial de Negocio: Dashboard Firmas Digitales (`getDashFirmasDigitales`)



> **Identificador del Flujo:** `FLUJO-HUB-003`  

> **Propósito:** Gestión, control operacional y auditoría gerencial del avance, envejecimiento (días transcurridos) y distribución por EECC y Supervisor de las actas de certificación pendientes de firma digital.  

> **Ruta Legacy de Acceso:** `getDashFirmasDigitales` (Permiso DB: 399 - Dashboard Firmas Digitales, Módulo Padre 251: Dashboard)  

> **Dominio:** Red Fija / Dashboard & Firmas Digitales (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los supervisores de **Certificación, Firmas Digitales y Operaciones** una consola ejecutiva de visibilidad en tiempo real. El módulo analiza el volumen y estado de las actas de certificación de Ordenes de Compra (OC) pendientes de firma digital, agrupando la información por rangos de envejecimiento (0 a 2 días, 3 a 5 días, 6 a 15 días, 16 a 30 días, > 30 días), Empresa Colaboradora (EECC) y Supervisor responsable.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Supervisor Certificación / Firma Digital | Supervisor de EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Monitoreo de Consolidado de Firmas Digitales** | **A / R** | I | **S** |
| **2. Consulta de Detalle por Estado y EECC** | **A / R** | I | **R** |
| **3. Drill-Down de Distribución por Supervisor** | **A / R** | I | **R** |
| **4. Exportación de Consolidado Ejecutivo Excel** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_supervisor ["Actor: Supervisor de Certificación / Firma Digital"]

        A(["🟢 Inicio: Consola Dashboard Firmas Digitales"]) --> act_cargar["📋 Carga de Tablero Central (/getDashFirmasDigitales)"]

        act_cargar --> act_consolidado["📊 Visualización de Consolidado por Rango Días (#tbDashFirmasDigitales)"]

        act_consolidado --> act_decision{"❓ Acción Seleccionada"}

        

        act_decision -- "Filtrar por Estado y EECC" --> drill_eecc["🔍 Clic en Rango Días / Estado (#tbEmpColabDashboardDF)"]

        act_decision -- "Ver Distribución por Supervisor" --> drill_super["🔍 Clic en EECC (#tbEmpColabDashboardDFxSupervisor)"]

        act_decision -- "Exportar Reporte Excel" --> act_excel["📥 Clic en Exportar Excel (/descargarConsolidadoDF)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Core Services)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 399"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Carga Inicial de Indicadores via M_hublean_dashboardFirmasDigitales"]

        proc_list --> act_consolidado



        drill_eecc --> proc_eecc["🔄 Invocación /getListaEmpColabDashboardDF"]

        drill_super --> proc_super["🔄 Invocación /getListaEmpColabDashboardDFxSupervisor"]

        act_excel --> proc_excel["⚡ Generación de Planilla Excel conPhpSpreadsheet / Excel Lib"]

        proc_excel --> ok_excel["✅ Descarga del Archivo Consolidado"]

    end



    subgraph sub_downstream ["Procesos de Firma Digital Capex / Opex"]

        proc_eecc & proc_super --> F(["🔴 Fin de Navegación Analítica"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Supervisor de Certificación

    participant UI as Consola Web (v_dashboardFirmasDigitales)

    participant CTRL as Controlador C_hublean_dashboardFirmasDigitales

    participant MDL as Modelo M_hublean_dashboardFirmasDigitales

    participant DB as Base de Datos (solicitud_orden_compra, planobra)



    U->>UI: 1. Navega a /getDashFirmasDigitales

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 399 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso RBAC 399

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 399

        CTRL-->>UI: Renderiza vista v_dashboardFirmasDigitales

    end



    UI->>CTRL: 4. Petición POST /makeHTMLDashFirmasDigitales

    CTRL->>MDL: 5. Invoca FirmasDigitalesConsolidado()

    MDL->>DB: 6. SELECT agrupando actas pendientes por días transcurridos y estado

    DB-->>MDL: 7. Dataset de saldos y costos

    MDL-->>CTRL: 8. Resumen consolidado

    CTRL-->>UI: 9. Responde JSON con HTML formateado de grillas y gráficos Highcharts



    U->>UI: 10. Selecciona un estado y hace clic para ver detalle por EECC

    UI->>CTRL: 11. Petición POST /getListaEmpColabDashboardDF (idestadofirma)

    CTRL->>MDL: 12. Invoca getLisxEstadoFirmasDigitales(idestadofirma)

    MDL-->>CTRL: 13. Desglose por EECC

    CTRL-->>UI: 14. Renderiza grilla #tbEmpColabDashboardDF

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tbDashFirmasDigitales` | Grilla Datatable | Endpoint `/makeHTMLDashFirmasDigitales` | Tablero principal de saldos por rango de días transcurridos y estado de firma |
| `#tbEmpColabDashboardDF` | Grilla Datatable | Endpoint `/getListaEmpColabDashboardDF` | Grilla secundaria con distribución de pendientes por Empresa Colaboradora |
| `#tbEmpColabDashboardDFxSupervisor` | Grilla Datatable | Endpoint `/getListaEmpColabDashboardDFxSupervisor` | Detalle Nivel 3 por Supervisor responsable dentro de la EECC |
| `btnExcel` | Botón Exportación | Endpoint `/descargarConsolidadoDF` | Genera y descarga el reporte consolidado en formato Excel (.xlsx) |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 399 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de actas en el rango seleccionado | `MSG-FIJ-002` | Dataset vacío (`count == 0`) | Certificación / Firma Digital | Visualización de grilla limpia sin filas | `"No se encontraron registros de firmas para la selección."` |
| Fallo en la generación de archivo Excel | `MSG-FIJ-003` | Excepción PHP / Memory Limit | Soporte de Sistemas | Captura de excepción y detención de descarga | `"Error al generar el consolidado de firmas en Excel."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-005 - Control de Envejecimiento de Firmas Digitales:** Clasifica los expedientes de certificación según días transcurridos desde su solicitud (0-2d, 3-5d, 6-15d, 16-30d, >30d).

* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe la consola a usuarios con Permiso DB 399.

* **RN-GLO-002 - Auditoría de Consultas Gerenciales:** Ingesta la traza de consulta y exportación de datos ejecutivos en la bitácora.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo y Carga de Consolidado de Firmas Digitales
* **Propósito Operativo:** Permitir la ejecución de la capacidad de monitoreo y carga de consolidado de firmas digitales dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/getDashFirmasDigitales`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 399 e invocación a `makeHTMLDashFirmasDigitales` para recuperar el resumen agrupado.
* **Resultado y Efecto de Negocio:** Renderizado de grillas `#tbDashFirmasDigitales` y gráficos analíticos.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Drill-Down de Distribución por EECC y Supervisor
* **Propósito Operativo:** Permitir la ejecución de la capacidad de drill-down de distribución por eecc y supervisor dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador `idestadofirma` enviado vía POST a `/getListaEmpColabDashboardDF`.
* **Lógica de Decisión y Reglas de Negocio:** Invocación a `getLisxEstadoFirmasDigitales` para filtrar las actas por EECC y Supervisor.
* **Resultado y Efecto de Negocio:** Respuesta JSON que puebla la grilla `#tbEmpColabDashboardDF`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Exportación de Consolidado Ejecutivo Excel
* **Propósito Operativo:** Permitir la ejecución de la capacidad de exportación de consolidado ejecutivo excel dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Invocación GET a `/descargarConsolidadoDF`.
* **Lógica de Decisión y Reglas de Negocio:** Generación del libro de trabajo Excel agregando las columnas de EECC, Supervisor, Días Transcurridos y Montos MO.
* **Resultado y Efecto de Negocio:** Descarga del archivo comprimido/Excel para análisis offline.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
