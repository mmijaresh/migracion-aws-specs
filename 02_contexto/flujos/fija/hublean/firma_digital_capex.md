---

flow_id: "FLUJO-HUB-007"

name: "Flujo Oficial de Firma Digital Capex"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-080"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getBandejaPdtActa"

  permission_db_id: 414

  controller: "controllers/cf_certificacion/C_bandeja_pdt_acta.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-001"

---



# Flujo Oficial de Firma Digital Capex (`getBandejaPdtActa`)



> **Identificador del Flujo:** `FLUJO-HUB-007`  

> **Propósito:** Consola de gestión, validación y firma digital en multinivel de actas de certificación de obras (Capex), permitiendo el flujo jerárquico de aprobaciones (EECC, Supervisor, Jefe TDP, Gerente TDP), validación masiva en lote, rechazo justificado con trazabilidad y descarga de evidencias en PDF/AWS S3.  

> **Ruta Legacy de Acceso:** `getBandejaPdtActa` (Permiso DB: 414 - Firma Digital Capex, Módulo Padre 413: Firma Digital)  

> **Dominio:** Red Fija / Certificación (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Proporcionar a los **Supervisores de Obra, Jefes de Certificación y Gerentes de Despliegue** una plataforma centralizada para procesar el circuito de firmas digitales de actas de certificación Capex. El sistema evalúa el avance del expediente por niveles (`1. EECC`, `2. SUPERVISOR`, `3. JEFE TDP`, `4. GERENTE TDP`), permite la aprobación individual o masiva por lote, registra observaciones bloqueantes de rechazo y gestiona la generación de documentos oficiales PDF y consulta de evidencias fotográficas en AWS S3.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Operador / Supervisor EECC | Supervisor / Jefe de Certificación TDP | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta y Filtrado Multicriterio de Actas Pendientes** | **A / R** | I | **S** |
| **2. Aprobación y Firma Digital de Acta (Nivel 1..4)** | **R** | **A** | **S** |
| **3. Rechazo Justificado de Solicitud de Firma con Comentario** | **R** | **A** | **S** |
| **4. Generación y Descarga de Actas PDF y Evidencias AWS S3** | **I** | **I** | **R** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_operador ["Actor: Operador EECC / Supervisor / Jefe TDP"]

        A(["🟢 Inicio: Consola Firma Digital Capex"]) --> act_cargar["📋 Carga de Consola Central (/getBandejaPdtActa)"]

        act_cargar --> act_tabs{"📊 Selección de Pestaña Operativa"}

        

        act_tabs -- "PLANOBRA FIJA / +DESPLIEGUE" --> tab_fija["📋 Grilla Actas Individuales (#tbPdtActa)"]

        act_tabs -- "ITEMPLAN MADRE" --> tab_madre["📋 Grilla Actas Madre (#tbPdtActaItemMadre)"]

        

        tab_fija & tab_madre --> act_decision{"❓ Acción Solicitada"}

        

        act_decision -- "Filtrar Bandeja" --> act_filtro["🔍 Apertura Modal (#mdlFiltrar) y Filtrado por Sistema"]

        act_decision -- "Validar Firma Individual" --> act_firmar["⚡ Ejecutar Firma Digital (/validarPdtActa)"]

        act_decision -- "Firma Masiva por Lote" --> act_masivo["⚡ Ejecutar Firma Masiva (/validarMasivaFirmaAutomatica)"]

        act_decision -- "Rechazar Solicitud" --> act_rechazo["⚠️ Ingresar Comentario de Rechazo (/rechazarFirma)"]

        act_decision -- "Ver PDF / Evidencias" --> act_pdf["📄 Abrir Acta PDF / Evidencias S3"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Certificación)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 414"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Invocación M_bandeja_pdt_acta_new::getSolicitudOcCapexPdtActa"]

        proc_list --> tab_fija



        act_filtro --> proc_filter["🔄 Invocación C_bandeja_pdt_acta::filtrarTablaFirma"]

        proc_filter --> refresh_ui["✅ Refresco de Grillas con Filtros Activos"]



        act_firmar --> proc_sign["💾 Actualización idEstadoFirma = idEstadoFirma + 1 e Registro en log_valida_firma"]

        act_masivo --> proc_batch["⚡ Actualización Masiva por Nivel de Rol (actualizarFirmaMasiva)"]

        act_rechazo --> proc_reject["⚠️ Cambio de Estado a RECHAZADO y Registro en log_bandeja_quiebre"]



        proc_sign & proc_batch & proc_reject --> ok_msg["✅ Confirmación y Refresco de Grilla"]

        act_pdf --> ok_pdf["✅ Visualización de PDF / Fotos S3"]

    end



    subgraph sub_downstream ["Gestión de Certificación PlanObra"]

        ok_msg --> F(["🔴 Fin de Operación de Firma"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Operador EECC / Supervisor / Jefe TDP

    participant UI as Consola Web (v_bandeja_pdt_acta)

    participant CTRL as Controlador C_bandeja_pdt_acta

    participant MDL as Modelo M_bandeja_pdt_acta_new

    participant DB as Base de Datos (solicitud_orden_compra, log_valida_firma)



    U->>UI: 1. Navega a /getBandejaPdtActa

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 414 (lib_utils::getHTMLMenuHublean)

    alt Sin Permiso RBAC 414

        CTRL-->>UI: Redirige a /login

    else Con Permiso RBAC 414

        CTRL-->>UI: Renderiza vista v_bandeja_pdt_acta con pestañas y combos

    end



    U->>UI: 4. Aplica filtro en modal (#mdlFiltrar) con Itemplan y Sistema

    UI->>CTRL: 5. Petición POST /filtrarTablaFirma (itemplan, idSubProyecto, idSistema)

    CTRL->>MDL: 6. Invoca getSolicitudOcCapexPdtActa(filtros)

    MDL->>DB: 7. SELECT solicitudes de OC tipo CERTIFICACION (tipo_solicitud=3) por nivel de firma

    DB-->>MDL: 8. Dataset de solicitudes de firma pendientes

    MDL-->>CTRL: 9. Dataset procesado

    CTRL-->>UI: 10. Inyecta HTML en grilla #tbPdtActa



    U->>UI: 11. Ejecuta acción "Validar Firma" en una solicitud

    UI->>CTRL: 12. Petición POST /validarPdtActa (codigo_solicitud, itemplan, idSistema)

    CTRL->>MDL: 13. Actualiza nivel de firma en solicitud_orden_compra

    MDL->>DB: 14. UPDATE idEstadoFirma = idEstadoFirma + 1, INSERT log_valida_firma

    DB-->>MDL: 15. Transacción BD exitosa

    MDL-->>CTRL: 16. Confirmación de firma registrada

    CTRL-->>UI: 17. Muestra mensaje SweetAlert "Firma validada correctamente" y refresca grilla

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#tbPdtActa` | Grilla Datatable | Endpoint `/filtrarTablaFirma` | Grilla principal de solicitudes de firma Capex para PlanObra Fija / +Despliegue |
| `#tbPdtActaItemMadre` | Grilla Datatable | Endpoint `/getTablaPdtActaItemMadre` | Grilla de solicitudes de firma para Itemplan Madre |
| `#mdlFiltrar` | Formulario Modal | Endpoint `/filtrarTablaFirma` | Modal de filtrado por Itemplan, Subproyecto, Estado Firma y Sistema origen |
| `#btnValidarFirma` | Botón Acciones | Endpoint `/validarPdtActa` | Firma individual y avance en la jerarquía de aprobación de acta (Nivel 1..4) |
| `#btnValidarMasivo` | Botón Acciones | Endpoint `/validarMasivaFirmaAutomatica` | Ejecuta la firma masiva en lote de actas pendientes segun rol |
| `#btnRechazarFirma` | Botón Acciones | Endpoint `/rechazarFirma` | Modal SweetAlert para ingresar comentario obligatorio de rechazo (mín. 5 caract.) |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Acceso sin Permiso DB 414 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de Selección de Sistema | `MSG-FIJ-002` | Validation JS (`!idSistema`) | Certificación / Operaciones | Bloqueo de filtro y alerta SweetAlert | `"Debe seleccionar el sistema"` |
| Comentario de Rechazo Insuficiente | `MSG-FIJ-003` | Validation JS (`length < 5`) | Certificación / Control Calidad | Bloqueo del rechazo en modal | `"Debe ingresar un comentario de rechazo válido"` |
| Expiración de Sesión PHP | `MSG-FIJ-004` | Excepción backend | Autenticación / Seguridad | Interrupción de firma y recarga | `"Se cerro la sesión cargue la pag."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe las firmas y validaciones según la jerarquía de aprobación asignada al usuario (Nivel 1..4).

* **RN-GLO-002 - Log Inmutable de Auditoría:** Inserción obligatoria de traza en `log_valida_firma` registrando usuario, fecha, hora y nivel de firma procesado.

* **RN-FIJ-001 - Invariante Obra ≡ Itemplan:** Garantiza que toda firma de acta esté vinculada de forma unívoca a un Itemplan válido y su solicitud de OC correspondiente.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Actas Pendientes
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta y filtrado multicriterio de actas pendientes dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/filtrarTablaFirma` con `itemplan`, `idSubProyecto`, `estadoFirma` e `idSistema`.
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 414 y consulta de solicitudes de certificación en `solicitud_orden_compra` vía `M_bandeja_pdt_acta_new::getSolicitudOcCapexPdtActa`.
* **Resultado y Efecto de Negocio:** Renderizado de la grilla `#tbPdtActa` con el estado de firma por nivel de aprobación.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Validación y Firma Digital de Actas (Nivel 1..4)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de validación y firma digital de actas (nivel 1..4) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/validarPdtActa` con `codigo_solicitud`, `itemplan` e `idSistema`.
* **Lógica de Decisión y Reglas de Negocio:** Incremento del nivel de firma (`idEstadoFirma = idEstadoFirma + 1`) y registro inmutable en `log_valida_firma`.
* **Resultado y Efecto de Negocio:** Actualización del estado de firma del acta y notificación de confirmación SweetAlert.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 3: Firma Digital Masiva de Actas por Lote
* **Propósito Operativo:** Permitir la ejecución de la capacidad de firma digital masiva de actas por lote dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/validarMasivaFirmaAutomatica` con `idEstadoFirma` e `idSistema`.
* **Lógica de Decisión y Reglas de Negocio:** Invocación de `actualizarFirmaMasivaGerente` / `actualizarFirmaMasivaSup` para procesar en bloque las solicitudes pendientes del rol.
* **Resultado y Efecto de Negocio:** Refresco de grilla con la totalidad de actas autorizadas en el lote.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 4: Rechazo Justificado de Solicitud de Firma
* **Propósito Operativo:** Permitir la ejecución de la capacidad de rechazo justificado de solicitud de firma dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Petición POST a `/rechazarFirma` con `codigoSolicitudOc`, `itemplan` y `comentario`.
* **Lógica de Decisión y Reglas de Negocio:** Cambio de estado de la solicitud a `RECHAZADO` y registro del motivo en `log_bandeja_quiebre`.
* **Resultado y Efecto de Negocio:** Notificación Toastr de rechazo registrado y actualización de grilla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
