---

flow_id: "FLUJO-HUB-001"

name: "Flujo Oficial de Negocio: Control De Tramas"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-074"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getControlTramas"

  permission_db_id: 252

  controller: "controllers/cf_panel_control/C_control_tramas.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-001"

  - "RN-FIJ-002"

---



# Flujo Oficial de Negocio: Control De Tramas (`getControlTramas`)



> **Identificador del Flujo:** `FLUJO-HUB-001`  

> **Propósito:** Monitoreo operacional, auditoría en tiempo real y remediación de tramas de integración asíncrona hacia los sistemas externos SIROPE, SIOM, SAP RPA, SIGOPLUS y Vales de Reserva desde la consola unificada HubLean.  

> **Ruta Legacy de Acceso:** `getControlTramas` (Permiso DB: 252 - Control De Tramas, Módulo Padre 251: Dashboard)  

> **Dominio:** Red Fija / Dashboard & Integraciones (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los analistas de **Control de Calidad, Integraciones y Operaciones** una consola centralizada de observabilidad y control operacional. El módulo permite monitorear el volumen, efectividad y rango horario de las tramas asíncronas intercambiadas con los sistemas SIROPE (Ordenes de Trabajo), SIOM (Ordenes de Servicio), SAP RPA (Materiales/PO), SIGOPLUS (Cotización) y Vales de Reserva, facilitando la identificación de quiebres, análisis de causa raíz y la ejecución de reenvíos manuales asistidos.



### 1.2 Alcance y Consolas de Control (6 Sub-Consolas Analíticas)

Aplica a la auditoría y remediación de excepciones en la consola `getControlTramas`, estructurada en 6 tableros de control:

1. **Consola Trama SIROPE (`#tbDetalleSiropeDet`)**: Auditoría de envíos de OTs SIROPE y reenvío manual asistido con validación obligatoria de Fecha Prevista FO y Fecha Inicio.

2. **Consola Trama SIOM (`#tbDetalleEnvioSiom`)**: Trazabilidad de envíos de Órdenes de Servicio (PO -> SIOM) y cambios de estado (SIOM -> PO).

3. **Consola Bot RPA/SAP (`#tbDetalleSapRpa`)**: Indicadores de efectividad y volumen por rango horario (09:50-14:50, 14:50-17:50, 17:50-20:50) de tramas procesadas por robots SAP.

4. **Consola Bot Cotización (`#tbDetalleCotiRpa`)**: Control de tramas automáticas de cotización de proyectos en SIGOPLUS.

5. **Consola Bot VR (`#tbDetalleSirope`)**: Control de tramas de Vales de Reserva para materiales de obras.

6. **Consola Bitácora Log CTO (`#tbLogCTO`)**: Auditoría de archivos transmitidos y ventanas horarias de ejecución.



### 1.3 Matriz RACI

| Actividad Operativa / Fase | Analista Control Calidad / Integraciones | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Monitoreo de Eficiencia de Tramas (SIROPE/SIOM/SAP)** | **A / R** | I | **S** |
| **2. Análisis de Detalle y Causa Raíz de Rechazos** | **A / R** | I | **S** |
| **3. Reenvío Manual de Trama SIROPE (reSendSirope)** | **A / R** | I | **R** |
| **4. Reenvío con Fecha Prevista FO (reSendSiropeFecPrev)** | **A / R** | I | **R** |
| **5. Auditoría de Transferencias y Bitácora CTO** | I | **A / R** | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_analista ["Actor: Analista Control Calidad / Integraciones"]

        A(["🟢 Inicio: Consola Control de Tramas"]) --> act_cargar["📋 Carga de Consola Central (/getControlTramas)"]

        act_cargar --> act_tablero{"❓ Seleccionar Consola Analítica"}

        

        act_tablero -- "Tramas SIROPE" --> c_sirope["🔍 Consultar #tbDetalleSiropeDet"]

        act_tablero -- "Tramas SIOM" --> c_siom["🔍 Consultar #tbDetalleEnvioSiom"]

        act_tablero -- "Bot RPA SAP" --> c_sap["🔍 Consultar #tbDetalleSapRpa"]

        act_tablero -- "Bot Cotización" --> c_coti["🔍 Consultar #tbDetalleCotiRpa"]

        act_tablero -- "Bot VR" --> c_vr["🔍 Consultar #tbDetalleSirope"]

        act_tablero -- "Bitácora CTO" --> c_cto["🔍 Consultar #tbLogCTO"]



        c_sirope --> act_eval_sirope{"❓ ¿Trama Rechazada / Quiebre?"}

        act_eval_sirope -- "Reenviar Estándar" --> modal_resend["✏️ Invocar Reenvío Trama SIROPE"]

        act_eval_sirope -- "Requiere Fecha Prevista FO" --> modal_fecprev["✏️ Invocar Reenvío con Fecha Prevista FO"]

        

        modal_resend --> act_exec_resend["💾 Confirmar Reenvío (/reSendSirope)"]

        modal_fecprev --> act_exec_fecprev["💾 Confirmar Reenvío (/reSendSiropeFecPrev)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Integraciones)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 252"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Carga Inicial de Indicadores y Tableros"]

        proc_list --> act_tablero



        act_exec_resend & act_exec_fecprev --> val_precond{"❓ Validar Precondiciones (FechaInicio, FechaPrevista FO)"}

        val_precond -- "Falta FechaInicio" --> err_fec_ini["⚠️ Alerta: El itemplan no cuenta con fechaInicio"]

        val_precond -- "Falta FechaPrevista" --> err_fec_prev["⚠️ Alerta: No cuenta con fecha prevista de atención FO"]

        val_precond -- "OK" --> proc_ws["⚡ Ejecutar WebService SIROPE (execWs)"]

        proc_ws --> ok_resend["✅ Confirmación de Reenvío Exitoso"]

        ok_resend --> proc_audit["📝 Registro de Log en log_tramas_sirope (RN-GLO-002)"]

    end



    subgraph sub_downstream ["Sistemas Externos de Integración"]

        proc_ws --> ext_sirope["🌐 SIROPE / SIOM / SAP ERP / SIGOPLUS"]

        ext_sirope --> F(["🔴 Fin del Proceso"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Analista de Integraciones / Control Calidad

    participant UI as Consola Web (v_control_tramas)

    participant CTRL as Controlador C_control_tramas

    participant WS as Servicio M_integracion_sirope

    participant DB as Base de Datos (log_tramas_sirope)



    U->>UI: 1. Navega a /getControlTramas

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 252 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso RBAC 252

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 252

        CTRL-->>UI: Renderiza vista v_control_tramas con consolas analíticas

    end



    U->>UI: 4. Selecciona rechazo SIROPE y ejecuta reenvío (/reSendSirope)

    UI->>CTRL: 5. Petición POST /reSendSirope (itemplan)

    CTRL->>CTRL: 6. Evalúa precondiciones del Itemplan (fechaInicio, fechaPrevista)

    

    alt Inconsistencia en Precondiciones

        CTRL-->>UI: Responde error ("No cuenta con fecha prevista de Atencion FO.")

        UI-->>U: Muestra alerta de bloqueo

    else Precondiciones Conformes

        CTRL->>WS: 7. Executa M_integracion_sirope::execWs(itemplan)

        WS->>DB: 8. Registra resultado del envío en log_tramas_sirope

        DB-->>WS: 9. Confirmación de log

        WS-->>CTRL: 10. Respuesta de integración

        CTRL-->>UI: 11. Responde JSON confirmando reenvío exitoso

        UI-->>U: 12. Muestra notificación de éxito y refresca grilla #tbDetalleSiropeDet

    end

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tbDetalleSiropeDet` | Grilla Datatable | Endpoint `/getDetalleTramaSirope` | Muestra la trazabilidad detallada de envíos de OTs SIROPE |
| `#tbDetalleEnvioSiom` | Grilla Datatable | Endpoint `/getTablaDetalleTramaSiom` | Auditoría de envíos y cambios de estado de Órdenes de Servicio SIOM |
| `#tbDetalleSapRpa` | Grilla Datatable | Endpoint `/getDetRangoRpaSap` | Indicadores de ejecuciones de bots SAP por rango horario |
| `#tbDetalleCotiRpa` | Grilla Datatable | Endpoint `/getDetalleRpaCotizacion` | Trazabilidad de tramas de cotización en SIGOPLUS |
| `#tbDetalleSirope` | Grilla Datatable | Endpoint `/getDetalleTramaRpaVr` | Monitoreo de tramas de Vales de Reserva |
| `#tbLogCTO` | Grilla Datatable | Endpoint `/tramaBloq` | Bitácora de ejecución de archivos OT y ventanas horarias |
| `openModalReenviarTrama` | Botón Acción | Endpoint `/reSendSirope` | Invoca el reenvío directo de la trama SIROPE |
| `openModalReenviarTramaFecPrev` | Botón Acción | Endpoint `/reSendSiropeFecPrev` | Reenvío de trama SIROPE adjuntando fecha prevista de atención FO |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Intento de acceso sin Permiso DB 252 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Reenvío SIROPE sin Fecha de Inicio | `MSG-FIJ-002` | Excepción de precondición | Control de Integraciones SIROPE | Bloqueo de la invocación al WebService | `"El itemplan no cuenta con fechaInicio."` |
| Reenvío SIROPE sin Fecha Prevista FO | `MSG-FIJ-003` | Excepción de precondición | Control de Integraciones SIROPE | Bloqueo de la invocación al WebService | `"No cuenta con fecha prevista de Atencio FO."` |
| Error general de lectura de datos del Itemplan | `MSG-FIJ-004` | Excepción backend | Soporte de Integraciones | Interrupción del proceso de reenvío | `"Hubo Problemas para obtener la Informacion del itemplan, comunicarse con el Administrador."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-001 - Monitoreo de Integraciones Asíncronas:** Exige que toda interacción con SIROPE, SIOM y SAP quede auditada inmutablemente con timestamp y payload.

* **RN-FIJ-002 - Reglas de Reenvío de OTs SIROPE:** Prohíbe el reenvío manual de tramas SIROPE si la obra no cuenta con Fecha de Inicio y Fecha Prevista de atención FO válidas.

* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe el reenvío y la auditoría de tramas a usuarios autorizados con Permiso DB 252.

* **RN-GLO-002 - Auditoría Delta Inmutable:** Exige el registro inmutable de reenvíos en `log_tramas_sirope` y `log_tramas_siom`.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo General y Carga de Consolas Analíticas
* **Propósito Operativo:** Permitir la ejecución de la capacidad de monitoreo general y carga de consolas analíticas dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición GET a `/getControlTramas`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 252 y consulta consolidada de indicadores en `log_tramas_sirope`, `log_tramas_siom` y `log_tramas_rpa_sap`.
* **Resultado y Efecto de Negocio:** Renderizado de la vista `v_control_tramas` con los 6 tableros de control.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Reenvío Manual Estándar de Trama SIROPE
* **Propósito Operativo:** Permitir la ejecución de la capacidad de reenvío manual estándar de trama sirope dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador `itemplan` vía POST a `/reSendSirope`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de `fechaInicio` y `fechaPrevista`, invocación al WebService `M_integracion_sirope::execWs` y registro de auditoría.
* **Resultado y Efecto de Negocio:** Confirmación JSON de reenvío, notificación de éxito y refresco de la grilla `#tbDetalleSiropeDet`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Reenvío Asistido con Fecha Prevista FO SIROPE
* **Propósito Operativo:** Permitir la ejecución de la capacidad de reenvío asistido con fecha prevista fo sirope dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador `itemplan` y valor de `fechaPrevista` vía POST a `/reSendSiropeFecPrev`.
* **Lógica de Decisión y Reglas de Negocio:** Actualización de precondición en `planobra` y despacho del WebService SIROPE.
* **Resultado y Efecto de Negocio:** Respuesta JSON de confirmación y recarga de la grilla de tramas.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
