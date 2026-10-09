---



flow_id: FL-FIJ-RT-SUPPORT_CHANNEL



parent_flow: FL-FIJ-PADRE-235



name: "Flujo Atómico - Incident Board"



domain: fija



application: HubLean



version: 1.0.0



status: IN_REVIEW



participants:



  - sub_gestor



  - sub_eecc



  - sub_quiebres



  - sub_orquestador



applicable_business_rules:



  - RN-GLO-001



  - RN-GLO-002



  - RN-FIJ-001





route: "support_channel"

permission_db_id: 220

fg_modulo: 5

---







# Flujo Oficial de Incident Board (`support_channel`)







> **Identificador del Flujo:** `FL-FIJ-RT-SUPPORT_CHANNEL`  



> **Flujo Padre:** `FL-FIJ-PADRE-235` (`Support`)  



> **Dominio:** Red Fija (`fija`)  



> **Sistema Orquestador:** HubLean (Módulo Red Fija)  



> **Cobertura de Rutas:** `support_channel`  



> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`







---







## 1. Objetivo y Alcance







### 1.1 Objetivo



Gestión funcional y procesamiento operativo para la capacidad de negocio Incident Board (support_channel). Permite la administración de datos, la validación de requisitos contractuales y el avance del estado operativo de la obra.







### 1.2 Alcance



Verificación de reglas contractuales, validación de disponibilidad presupuestal (CAPEX/OPEX), auditoría de perfiles autorizados y conciliación de transacciones para el avance del Itemplan.







### 1.3 Perfiles y Permisos (RBAC SSOT)







### 1.3.1 Matriz RACI







| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Quiebres (ID 102) | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Operación `support_channel` (Incident Board) | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |
| Supervisar / Auditar Transacción | **I** (Informed) | **A** (Accountable) | **R** (Responsible) | **C** (Consulted) |







### 1.3.2 Mapeo RBAC y Scopes JWT Target







| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor de Obra / EECC** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Auditar, consultar y procesar la capacidad `support_channel` |
| **Empresa Colaboradora (EECC)** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Acceder a la vista e interactuar según permisos asignados |
| **Gestor Quiebres** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar incidencias y trazabilidad operativa |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona y procesamiento de eventos |







---







## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)



### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)



```mermaid

flowchart TD

    subgraph sub_console ["1. Operación en Consola (/incident_board)"]

        st_start(["🟢 Inicio: Acceso a Módulo Incident Board"]) --> act_filters["📋 Definir Filtros Zonal, Estado y Subproyecto"]

        act_filters --> act_action["🖱️ Solicitar Procesamiento de Datos de Obra (#btnProcesar)"]

    end



    subgraph sub_engine ["2. Procesamiento y Reglas de Negocio"]

        act_action --> gw_rbac{"❓ ¿Permiso DB 220 Autorizado?"}

        gw_rbac -->|Sí| act_eval["⚡ Validación Operativa en Backend<br>Verificación de Reglas RN-FIJ-001 y Estado de Obra"]

        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Permiso Insuficiente (MSG-GLO-003)"]

        

        act_eval --> gw_result{"❓ ¿Validación Operativa Conforme?"}

        gw_result -->|Aprobado| act_db["💾 Guardar Cambios en Base de Datos"]

        gw_result -->|Rechazado| act_quiebre["⚠️ Registrar Incidencia en Trazabilidad Operativa"]

    end



    subgraph sub_output ["3. Salida Operativa y Notificación"]

        act_db --> act_render["📊 Actualizar Grilla de Datos en Pantalla"]

        act_quiebre --> act_alert["🔔 Mostrar Alerta Informativa de Inconsistencia"]

        act_render --> st_end(["🔴 Fin: Gestión de Incident Board Finalizada"])

        act_alert --> st_end

    end

```



### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)



```mermaid

sequenceDiagram

    autonumber

    actor Usuario as Operador / Gestor Autorizado

    participant UI as Vista Web de Consola

    participant Backend as Componente Orquestador Backend

    participant Modelo as Modelo Transaccional

    participant DB as Base de Datos Operacional



    Usuario->>UI: 1. Accede al Módulo de Incident Board (/incident_board)

    UI->>Backend: 2. Transmite solicitud de consulta inicial

    Backend-->>UI: 3. Carga interfaz de consola con tabla y filtros



    Usuario->>UI: 4. Selecciona registro y ejecuta confirmación

    UI->>Backend: 5. Transmite parámetros de operación en segundo plano

    Backend->>Backend: 6. Evalúa Permiso DB 220 y validez de negocio



    alt Transacción Conforme

        Backend->>Modelo: 7a. Consultar o actualizar estado operativo

        Modelo->>DB: 8a. Registrar cambios en almacenamiento

        DB-->>Modelo: 9a. Confirmación de almacenamiento exitosa

        Modelo-->>Backend: 10a. Retorna conjunto de datos actualizado

        Backend-->>UI: 11a. Retorna confirmación de procesamiento exitoso

        UI-->>Usuario: 12a. Actualiza tabla y despliega notificación de confirmación

    else Inconsistencia / Sin Permiso

        Backend-->>UI: 11b. Retorna informe de rechazo operativo

        UI-->>Usuario: 12b. Muestra mensaje informativo de observación

    end

```



## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes



### 3.1 Componentes de Interfaz y Selectores HTML/JS



- **Selectores de Formulario:** `#cmbZonal, #cmbEstado, #btnFiltrar, #tblIncidencias`.



- **Componentes de Vista / Scripts:** Archivos frontend `public/js/modules/incident_board.js`.



### 3.2 Componente de Mapa e Integración GIS



- **Visor Geográfico:** `Visor GIS de Geolocalización y Coordenadas de Obra`.



### 3.3 Modales y Avisos / Alertas Operativas



- **Diálogos y Alertas:** `#modalDetalleIncidencia, Diálogo Modal de Confirmación Operativa`.



### 3.4 Matriz de Excepciones



- `MSG-001`: Token JWT inválido o expirado.



- `MSG-002`: Clave Itemplan / Expediente no encontrado.



- `MSG-003`: Coordenadas o selectores de formulario incompletos.



---







## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Parámetros o filtros de formulario requeridos ausentes | `MSG-FIJ-002` | `Validation JS / Bad Request` | Operaciones / Certificación | Bloqueo preventivo en interfaz y alerta al usuario | "Debe seleccionar los criterios de búsqueda requeridos" |
| Error o interrupción por expiración de sesión | `MSG-FIJ-003` | `Session Expired` | Autenticación / Seguridad | Interrupción transaccional y recarga de página | "Se cerró la sesión, vuelva a cargar la página" |

## 5. Reglas de Negocio Vinculadas







| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de scopes JWT (`fija:core:manage`) en `support_channel`. |
| **`RN-GLO-002`** | Auditoría y Log Delta | Traza inmutable de auditoría para la transacción. |
| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Clave única de obra para correlacionar la petición. |




---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación General del Flujo y Navegación
* **Propósito Operativo:** Permitir la orquestación centralizada y la navegación entre las consolas del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros de selección de módulo, perfil de usuario e identificadores de proyecto.
* **Lógica de Decisión y Reglas de Negocio:** Validación de permisos RBAC asignados y enrutamiento a consolas secundarias.
* **Resultado y Efecto de Negocio:** Carga de la vista solicitada con el contexto funcional correspondiente.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
