---
flow_id: "FLUJO-HUB-008"

name: "Flujo Oficial de Firma Digital Opex"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-081"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getBandejaPdtActaOpex"

  permission_db_id: 415

  controller: "controllers/cf_certificacion/C_bandeja_pdt_acta_opex.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-001"

---



# Flujo Oficial de Firma Digital Opex (`getBandejaPdtActaOpex`)



> **Identificador del Flujo:** `FLUJO-HUB-008`  

> **Propósito:** Consola de gestión, validación y firma digital en multinivel de actas de certificación de obras de mantenimiento operativo (Opex), permitiendo el flujo jerárquico de aprobaciones (EECC, Supervisor, Jefe TDP, Gerente TDP), validación masiva en lote, rechazo justificado con trazabilidad y descarga de evidencias en PDF/AWS S3.  

> **Ruta Legacy de Acceso:** `getBandejaPdtActaOpex` (Permiso DB: 415 - Firma Digital Opex, Módulo Padre 413: Firma Digital)  

> **Dominio:** Red Fija / Certificación OPEX (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los **Supervisores de Obra OPEX, Jefes de Certificación y Gerentes de Despliegue** una consola unificada para procesar el flujo de firmas digitales de actas de certificación OPEX. El módulo evalúa las solicitudes de OC por niveles jerárquicos de aprobación (`1. EECC`, `2. SUPERVISOR`, `3. JEFE TDP`, `4. GERENTE TDP`), permite la validación individual o masiva por lote, gestiona el rechazo justificado con registro de observaciones y facilita la descarga de actas oficiales PDF y evidencias de obra sincronizadas desde AWS S3.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Operador / Supervisor EECC | Supervisor / Jefe de Certificación TDP | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta y Filtrado Multicriterio de Actas OPEX Pendientes** | **A / R** | I | **S** |
| **2. Aprobación y Firma Digital OPEX (Nivel 1..4)** | **R** | **A** | **S** |
| **3. Rechazo Justificado de Solicitud OPEX con Comentario** | **R** | **A** | **S** |
| **4. Generación y Descarga de Actas PDF y Evidencias AWS S3** | **I** | **I** | **R** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_operador ["Actor: Operador EECC / Supervisor / Jefe TDP OPEX"]

        A(["🟢 Inicio: Consola Firma Digital OPEX"]) --> act_cargar["📋 Carga de Consola Central (/getBandejaPdtActaOpex)"]

        act_cargar --> act_tabs{"📊 Selección de Pestaña Operativa"}

        

        act_tabs -- "PLANOBRA FIJA / +DESPLIEGUE" --> tab_fija["📋 Grilla Actas OPEX Individuales (#tbPdtActa)"]

        act_tabs -- "O&M / INVENTARIO" --> tab_oim["📋 Grilla Actas O&M / Inventario (#contOiM)"]

        

        tab_fija & tab_oim --> act_decision{"❓ Acción Solicitada"}

        

        act_decision -- "Filtrar Bandeja" --> act_filtro["🔍 Apertura Modal (#mdlFiltrar) y Filtrado por Sistema"]

        act_decision -- "Validar Firma Individual" --> act_firmar["⚡ Ejecutar Firma Digital (/validarPdtActaOpex)"]

        act_decision -- "Firma Masiva por Lote" --> act_masivo["⚡ Ejecutar Firma Masiva (/validarMasivaFirmaAutomaticaOpex)"]

        act_decision -- "Rechazar Solicitud" --> act_rechazo["⚠️ Ingresar Comentario de Rechazo (/rechazarFirmaOpex)"]

        act_decision -- "Ver PDF / Evidencias" --> act_pdf["📄 Abrir Acta PDF / Evidencias S3"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Certificación OPEX)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 415"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Invocación C_bandeja_pdt_acta_opex::getDataToSingInopex"]

        proc_list --> tab_fija



        act_filtro --> proc_filter["🔄 Invocación C_bandeja_pdt_acta_opex::filtrarTablaFirmaOpex"]

        proc_filter --> refresh_ui["✅ Refresco de Grilla OPEX con Filtros Activos"]



        act_firmar --> proc_sign["💾 Actualización idEstadoFirma = idEstadoFirma + 1 e Registro en log_valida_firma"]

        act_masivo --> proc_batch["⚡ Actualización Masiva por Rol (actualizarFirmaMasivaGerenteOpex)"]

        act_rechazo --> proc_reject["⚠️ Cambio de Estado a RECHAZADO y Registro en log_bandeja_quiebre"]



        proc_sign & proc_batch & proc_reject --> ok_msg["✅ Confirmación y Refresco de Grilla"]

        act_pdf --> ok_pdf["✅ Visualización de PDF / Fotos AWS S3"]

    end



    subgraph sub_downstream ["Gestión de Certificación PlanObra OPEX"]

        ok_msg --> F(["🔴 Fin de Operación de Firma OPEX"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Operador EECC / Supervisor / Jefe TDP OPEX

    participant UI as Consola Web (v_bandeja_pdt_acta_opex)

    participant CTRL as Controlador C_bandeja_pdt_acta_opex

    participant MDL as Modelo M_bandeja_pdt_acta

    participant DB as Base de Datos (solicitud_orden_compra, log_valida_firma)



    U->>UI: 1. Navega a /getBandejaPdtActaOpex

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 415 (lib_utils::getHTMLMenuHublean)

    alt Sin Permiso RBAC 415

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 415

        CTRL-->>UI: Renderiza vista v_bandeja_pdt_acta_opex con pestañas y combos

    end



    U->>UI: 4. Aplica filtro en modal (#mdlFiltrar) con Itemplan y Sistema

    UI->>CTRL: 5. Petición POST /filtrarTablaFirmaOpex (itemplan, idSubProyecto, idSistema)

    CTRL->>MDL: 6. Invoca getSolicitudOcCapexPdtActaOpex(filtros)

    MDL->>DB: 7. SELECT solicitudes de OC OPEX (tipo_solicitud=3) por nivel de firma

    DB-->>MDL: 8. Dataset de solicitudes OPEX pendientes de firma

    MDL-->>CTRL: 9. Dataset procesado

    CTRL-->>UI: 10. Inyecta HTML en grilla #tbPdtActa



    U->>UI: 11. Ejecuta acción "Validar Firma" en una solicitud OPEX

    UI->>CTRL: 12. Petición POST /validarPdtActaOpex (codigo_solicitud, itemplan, idSistema)

    CTRL->>MDL: 13. Actualiza nivel de firma OPEX en solicitud_orden_compra

    MDL->>DB: 14. UPDATE idEstadoFirma = idEstadoFirma + 1, INSERT log_valida_firma

    DB-->>MDL: 15. Transacción BD exitosa

    MDL-->>CTRL: 16. Confirmación de firma registrada

    CTRL-->>UI: 17. Muestra mensaje SweetAlert "Firma OPEX validada correctamente" y refresca grilla

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tbPdtActa` | Grilla Datatable | Endpoint `/filtrarTablaFirmaOpex` | Grilla principal de solicitudes de firma OPEX para PlanObra Fija / +Despliegue |
| `#contOiM` | Contenedor Grilla | Endpoint `/getTablaActaOiM` | Grilla de solicitudes de firma OPEX para Operación y Mantenimiento (O&M) |
| `#mdlFiltrar` | Formulario Modal | Endpoint `/filtrarTablaFirmaOpex` | Modal de filtrado por Itemplan, Subproyecto OPEX, Estado Firma y Sistema origen |
| `#btnValidarFirma` | Botón Acciones | Endpoint `/validarPdtActaOpex` | Firma individual y avance en la jerarquía de aprobación OPEX (Nivel 1..4) |
| `#btnValidarMasivo` | Botón Acciones | Endpoint `/validarMasivaFirmaAutomaticaOpex` | Ejecuta la firma masiva por lote de actas OPEX pendientes según rol |
| `#btnRechazarFirma` | Botón Acciones | Endpoint `/rechazarFirmaOpex` | Modal SweetAlert para ingresar comentario obligatorio de rechazo (mín. 5 caract.) |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 415 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de Selección de Sistema | `MSG-FIJ-002` | Validation JS (`!idSistema`) | Certificación / Operaciones | Bloqueo de filtro y alerta SweetAlert | `"Debe seleccionar el sistema"` |
| Comentario de Rechazo Insuficiente | `MSG-FIJ-003` | Validation JS (`length < 5`) | Certificación / Control Calidad | Bloqueo del rechazo en modal | `"Debe ingresar un comentario de rechazo válido"` |
| Expiración de Sesión PHP | `MSG-FIJ-004` | Excepción backend | Autenticación / Seguridad | Interrupción de firma y recarga | `"Se cerro la sesión cargue la pag."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe las firmas y validaciones OPEX según la jerarquía de aprobación asignada al usuario (Nivel 1..4).

* **RN-GLO-002 - Log Inmutable de Auditoría:** Inserción obligatoria de traza en `log_valida_firma` registrando usuario, fecha, hora y nivel de firma procesado.

* **RN-FIJ-001 - Invariante Obra ≡ Itemplan:** Garantiza que toda firma de acta OPEX esté vinculada de forma unívoca a un Itemplan válido y su solicitud de OC correspondiente.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Actas OPEX Pendientes
* **Propósito Operativo:** Permitir la búsqueda y visualización filtrada de solicitudes de actas de certificación OPEX según criterios de Itemplan, subproyecto, estado de firma y sistema origen.
* **Criterios de Entrada (Filtros / Datos):** Criterios de búsqueda por `Itemplan`, `Subproyecto OPEX`, `Estado de Firma` (Nivel 1..4) e `ID Sistema`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación del Permiso DB 415 (`getBandejaPdtActaOpex`) y consulta de solicitudes de certificación en `itemplan_solicitud_orden_compra` mediante la lógica de `M_bandeja_pdt_acta::getSolicitudOcCapexPdtActaOpex`.
* **Resultado y Efecto de Negocio:** Carga dinámica de la grilla `#tbPdtActa` reflejando el avance por niveles de aprobación y habilitando las acciones de firma.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Validación y Firma Digital de Actas OPEX (Nivel 1..4)
* **Propósito Operativo:** Ejecutar la firma digital individual de un acta OPEX permitiendo el avance en la jerarquía de aprobación en multinivel (EECC -> Supervisor -> Jefe TDP -> Gerente TDP).
* **Criterios de Entrada (Filtros / Datos):** Identificadores de `Código de Solicitud OC`, `Itemplan` e `ID Sistema`.
* **Lógica de Decisión y Reglas de Negocio:** Incremento atómico del nivel de firma (`idEstadoFirma = idEstadoFirma + 1`) y registro inmutable de auditoría en `log_valida_firma`.
* **Resultado y Efecto de Negocio:** Actualización del estado de firma del acta OPEX al siguiente nivel y notificación de confirmación en pantalla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Firma Digital Masiva por Lote de Actas OPEX
* **Propósito Operativo:** Autorizar en bloque la totalidad de actas de certificación OPEX pendientes vinculadas al rol del usuario (Supervisor / Gerente) en una sola operación.
* **Criterios de Entrada (Filtros / Datos):** Nivel de firma pendiente seleccionado (`idEstadoFirma`) e `ID Sistema`.
* **Lógica de Decisión y Reglas de Negocio:** Invocación de `actualizarFirmaMasivaGerenteOpex` / `actualizarFirmaMasivaSupOpex` para actualizar de forma masiva el estado de firma de las solicitudes en el lote.
* **Resultado y Efecto de Negocio:** Autorización y firma en lote de las actas OPEX en la bandeja y refresco automático de la grilla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 4: Rechazo Justificado de Solicitud de Firma OPEX
* **Propósito Operativo:** Registrar el rechazo justificado de una solicitud de acta OPEX impidiendo su certificación y dejando constancia del motivo.
* **Criterios de Entrada (Filtros / Datos):** `Código Solicitud OC`, `Itemplan` y `Comentario de Rechazo` (mínimo 5 caracteres).
* **Lógica de Decisión y Reglas de Negocio:** Validación de comentario obligatorio, actualización del estado a `RECHAZADO` y registro de observaciones en `log_bandeja_quiebre`.
* **Resultado y Efecto de Negocio:** Notificación Toastr de rechazo registrado, interrupción de la firma y actualización del estado en la consola.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
