---

flow_id: "FLUJO-HUB-004"

name: "Flujo Oficial de Dashboard Gestión OC"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-076"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getDashboardVarios"

  permission_db_id: 396

  controller: "controllers/cf_hublean_presupuestal/C_hublean_dashboardPresupuestal.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-006"

  - "RN-FIJ-007"

---



# Flujo Oficial de Dashboard Gestión OC (`getDashboardVarios`)



> **Identificador del Flujo:** `FLUJO-HUB-004`  

> **Propósito:** Tablero gerencial de monitoreo, conciliación presupuestal y auditoría de Solicitudes de Orden de Compra (OC) por tipo de transacción, responsable, módulo y proyecto para los dominios Red Fija y +Despliegue.  

> **Ruta Legacy de Acceso:** `getDashboardVarios` (Permiso DB: 396 - Dashboard Gestión OC, Módulo Padre 251: Dashboard)  

> **Dominio:** Red Fija / Presupuestal & Gestión OC (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los analistas de **Finanzas, GETEC y Coordinadores de Proyecto** una consola analítica de alta precisión para la supervisión y trazabilidad de las Solicitudes de Orden de Compra (OC). El módulo evalúa los montos comprometidos vs autorizados, clasificando los volúmenes transaccionales por tipo de operación (`CREACION_OC`, `EDICION_OC`, `CERTIFICACION_OC`, `ANULACION_POS_OC`), rangos de días transcurridos y nivel de responsabilidad (Manual vs Bandeja de Quiebres), garantizando el control gerencial previo a la emisión en SAP.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Gestor de Órdenes de Compra / Finanzas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Monitoreo de Transacciones OC por Rango Días** | **A / R** | I | **S** |
| **2. Drill-Down por Área Responsable (Nivel 2)** | **A / R** | I | **R** |
| **3. Drill-Down por Proyecto y Módulo (Nivel 3)** | **A / R** | I | **R** |
| **4. Exportación de Conciliación Presupuestal Excel** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_finanzas ["Actor: Gestor de Órdenes de Compra / Finanzas"]

        A(["🟢 Inicio: Consola Dashboard Gestión OC"]) --> act_cargar["📋 Carga de Tablero Central (/getDashboardVarios)"]

        act_cargar --> act_nivel1["📊 Visualización por Tipo de Transacción (#tblTipoTransaccion)"]

        act_nivel1 --> act_decision{"❓ Selección de Análisis"}

        

        act_decision -- "Ver Responsables (Nivel 2)" --> drill_resp["🔍 Clic en Tipo Transacción (/getListaModuloSegundoNivel)"]

        drill_resp --> act_nivel2["📋 Visualización de Responsables (#tblResponsables)"]

        act_nivel2 --> drill_proy["🔍 Clic en Responsable (/getListaProyectoTercerNivel)"]

        drill_proy --> act_nivel3["📋 Visualización por Proyecto y Módulo (#tblProyectos)"]

        

        act_decision -- "Exportar Reporte Excel" --> act_excel["📥 Descargar Reporte Consolidado (/descargarDashboard)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend Presupuestal)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 396"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Carga Dataset desde M_hublean_dashboardPresupuestal"]

        proc_list --> act_nivel1



        drill_resp --> proc_n2["🔄 Invocación reportexTipoTransaccionxResponsable"]

        drill_proy --> proc_n3["🔄 Invocación reportexTipoTransaccionxModuloxProyecto"]

        act_excel --> proc_excel["⚡ Generación de Planilla Excel via PhpSpreadsheet / Excel Lib"]

        proc_excel --> ok_excel["✅ Descarga de Consolidado Presupuestal"]

    end



    subgraph sub_downstream ["Circuito Global de Atención OC"]

        proc_n2 & proc_n3 --> F(["🔴 Fin de Navegación Analítica"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Gestor de Órdenes de Compra / Finanzas

    participant UI as Consola Web (v_hublean_presupuestal_dashboard)

    participant CTRL as Controlador C_hublean_dashboardPresupuestal

    participant MDL as Modelo M_hublean_dashboardPresupuestal

    participant DB as Base de Datos (aglomerado, solicitud_orden_compra)



    U->>UI: 1. Navega a /getDashboardVarios

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 396 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso RBAC 396

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 396

        CTRL-->>UI: Renderiza vista v_hublean_presupuestal_dashboard

    end



    UI->>CTRL: 4. Petición POST /reportexTipoTransaccionxResponsable (tipoTransaccion, fecha)

    CTRL->>MDL: 5. Invoca reporteListResponsable(tipoTransaccion, fecha)

    MDL->>DB: 6. SELECT en aglomerado agrupando por Responsable

    DB-->>MDL: 7. Dataset agrupado por Responsables

    MDL-->>CTRL: 8. Resumen Nivel 2

    CTRL-->>UI: 9. Renderiza grilla de Responsables (#tblResponsables)



    U->>UI: 10. Selecciona un Responsable para ver detalle por Proyecto

    UI->>CTRL: 11. Petición POST /getListaProyectoTercerNivel (tipoTransaccion, responsable, fecha)

    CTRL->>MDL: 12. Invoca reporteListProyecto(tipoTransaccion, responsable, fecha)

    MDL-->>CTRL: 13. Resumen Nivel 3 por Proyecto

    CTRL-->>UI: 14. Renderiza grilla Nivel 3 (#tblProyectos)

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tblTipoTransaccion` | Grilla Datatable | Endpoint `/getDashboardVarios` | Nivel 1: Resumen de saldos y volumen por tipo de transacción OC |
| `#tblResponsables` | Grilla Datatable | Endpoint `/getListaModuloSegundoNivel` | Nivel 2: Agregación por área responsable (`MANUAL` vs `BANDEJA_QUIEBRES`) |
| `#tblProyectos` | Grilla Datatable | Endpoint `/getListaProyectoTercerNivel` | Nivel 3: Detalle por Proyecto y Subproyecto |
| `#btnDescargarDashboard` | Botón Exportación | Endpoint `/descargarDashboard` | Exporta la matriz completa de aglomerado presupuestal en Excel |
| `#btnDescargarExcel` | Botón Exportación | Endpoint `/descargarExcel` | Descarga el detalle transaccional filtrado por fecha |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 396 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de transacciones en la fecha | `MSG-FIJ-002` | Dataset vacío (`count == 0`) | Finanzas / GETEC | Visualización de saldos en cero en la consola | `"No existen solicitudes de OC registradas para la fecha seleccionada."` |
| Interrupción al generar reporte Excel | `MSG-FIJ-003` | Excepción PHP / Memory Limit | Soporte de Sistemas | Detención del proceso de descarga | `"Error al procesar la exportación del reporte presupuestal."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-006 - Clasificación de Transacciones de Solicitud OC:** Agrupa las operaciones en 4 tipologías (`CREACION_OC`, `EDICION_OC`, `CERTIFICACION_OC`, `ANULACION_POS_OC`).

* **RN-FIJ-007 - Categorización por Días Transcurridos:** Computa la antigüedad de las solicitudes en 5 tramos (0-2d, 3-5d, 6-15d, 16-30d, >=31d).

* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe el acceso al dashboard a usuarios con Permiso DB 396.

* **RN-GLO-002 - Auditoría de Consultas Presupuestales:** Ingesta el registro inmutable de consultas y exportaciones ejecutivas.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo Nivel 1 de Transacciones OC
* **Propósito Operativo:** Permitir la ejecución de la capacidad de monitoreo nivel 1 de transacciones oc dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/getDashboardVarios` con la fecha seleccionada.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 396 y consulta en `aglomerado` vía `M_hublean_dashboardPresupuestal::getTipoTransaccion`.
* **Resultado y Efecto de Negocio:** Renderizado del tablero Nivel 1 con saldos por tipo de transacción.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Drill-Down Nivel 2 (Responsables) y Nivel 3 (Proyectos)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de drill-down nivel 2 (responsables) y nivel 3 (proyectos) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros `tipoTransaccion`, `responsable` y `fecha` vía POST.
* **Lógica de Decisión y Reglas de Negocio:** Consultas agregadas vía `reporteListResponsable` y `reporteListProyecto`.
* **Resultado y Efecto de Negocio:** Datasets en JSON para poblar las grillas secundarias `#tblResponsables` y `#tblProyectos`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Exportación Consolidada de Aglomerado Presupuestal
* **Propósito Operativo:** Permitir la ejecución de la capacidad de exportación consolidada de aglomerado presupuestal dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Invocación GET a `/descargarDashboard`.
* **Lógica de Decisión y Reglas de Negocio:** Extracción completa de registros presupuestales y generación del libro Excel (.xlsx).
* **Resultado y Efecto de Negocio:** Descarga del reporte unificado de solicitudes de OC.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
