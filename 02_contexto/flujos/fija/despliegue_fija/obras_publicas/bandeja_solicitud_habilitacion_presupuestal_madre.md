---
flow_id: "FL-FIJ-RT-BANSOLHABPRE"
name: "Flujo de Gestión y Habilitación Presupuestal de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-228"
    - "HU-FIJ-229"
    - "HU-FIJ-230"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getSolHabiPres"
  related_routes:
    - "/banSolHabPre"
  permission_db_id: 406
  permission_name: "Bandeja de Habilitacion Presupuestal"
  controller: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php"
rbac:
  authorized_profiles:
    - id: 112
      name: "PLANESTRATEGICA_CONTROLADOR"
    - id: 130
      name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
    - id: 149
      name: "TI_SOPORTE"
  forbidden_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
  deprecated_profiles:
    - "ADMINISTRADOR (4)"
    - "CAP (45)"
    - "CERTIFICACION (28)"
    - "VALIDADOR TDP (33)"
    - "GESTOR GETEC (97)"
    - "GESTOR DE OBRA (92)"
    - "SOPORTE (101)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo de Gestión y Habilitación Presupuestal de Itemplan Madre en Obras Públicas (`/getSolHabiPres`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Permiso ID:** `406` | **Rutas del Módulo:** `/getSolHabiPres`, `/banSolHabPre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-228`, `HU-FIJ-229`, `HU-FIJ-230`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `APROBADO (Homologado con Pruebas Reales y Especificación Funcional v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, registro de justificación técnica y liquidación con asignación formal de presupuesto (**PEP1**) a las solicitudes de habilitación presupuestal emitidas para los **Itemplan Madre** de Obras Públicas (`OBRAS PUBLICAS`).

* **Ruta de Acceso Web Principal:** `getSolHabiPres` (`/getSolHabiPres` / traza legacy `/banSolHabPre`).
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`.
* **Objetivo de Negocio:** Habilitar y asociar el presupuesto formal (código PEP1) a los ItemPlan Madre creados en el sistema, permitiendo la generación automática de su solicitud de emisión de Orden de Compra (OC) en estado PENDIENTE ante SAP ERP conservando el importe parametrizado en el alta de la obra.

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la bandeja de habilitación presupuestal (`/getSolHabiPres` / `banSolHabPre`, Permiso DB `406`) está gobernado por la siguiente matriz de perfiles autorizados y segregación de funciones (SoD):

| Actor Funcional (Swimlane) | Perfil Técnico Oficial | ID Perfil | Scope JWT Requerido | Nivel de Atribuciones | Responsabilidad Operativa en el Proceso |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Controlador de Planificación** | `PLANESTRATEGICA_CONTROLADOR` | `112` | `fija:plan:control` | **Aprobador FinOps Total** | Revisa solicitudes, evalúa justificación técnica y ejecuta la **liquidación formal con asignación de PEP1** (`RN-FIJ-016`), disparando la Solicitud OC. |
| **Gestor de Integratel (TDP)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `130` | `fija:op:gestor` | **Gestor Operativo / Solicitante** | Consulta solicitudes de sus obras públicas, evalúa cartas PDF y registra el sustento en `GESTIONAR SOLICITUD` para elevar a FinOps. |
| **Jefe de Ingeniería TDP** | `TERRITORIO_INGENIERIA_JEFE` | `132` | `fija:jefe:aprobador` | **Aprobador Jefatural** | Autorización ejecutiva de habilitaciones presupuestales de alto valor y gestión directa de PEP1 ante SAP. |
| **Gestor de Ingeniería** | `TERRITORIO_INGENIERIA_GESTOR` | `145` | `fija:op:gestor` | **Gestor Operativo** | Monitoreo y registro de sustentos técnicos en solicitudes zonales. |
| **Soporte TI / Despliegue** | `TI_SOPORTE` / `DESPLIEGUE_SOPORTE` | `149` / `106` | `fija:admin:soporte` | **Soporte Técnico / Admin** | Asignación de PEP1 de contingencia, desbloqueo de solicitudes trabadas y soporte operacional nivel 2. |
| **Operaciones PEX / HFC** | `TERRITORIO_PEX_HFC_OPERACIONES` | `151` | `fija:op:gestor` | **Consulta Zonal** | Seguimiento presupuestal de obras públicas de planta externa y redes HFC. |
| **Empresa Colaboradora (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `127` | `fija:eecc:operador` | 🚫 **ACCESO PROHIBIDO** | **Excluida por política SoD.** Las contratas externas no tienen acceso a información presupuestal interna, PEPs ni montos contractuales reservados. |

> [!NOTE]
> **Trazabilidad de Deprecación:** Los perfiles antiguos `ADMINISTRADOR` (4), `CAP` (45), `CERTIFICACION` (28), `VALIDADOR TDP` (33), `GESTOR GETEC` (97) y `GESTOR DE OBRA` (92) han sido desactivados (`Estado: INACTIVO`).

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Solicitudes Presupuestales (`/getSolHabiPres`)

La bandeja centraliza el seguimiento del presupuesto asignado a las obras madre.

#### A. Filtros Superiores de Búsqueda
* **`ESTADO` (`#selectEstado`):** Lista desplegable con opciones: `PENDIENTE`, `GESTIONADO` y `ATENDIDO`.
  * **Regla de Consulta Obligatoria (`RN-FIJ-016`):** La grilla inicial carga vacía (*"Showing 0 to 0 of 0 entries"*). Es estrictamente obligatorio seleccionar un `ESTADO` para consultar registros (`MSG-FIJ-677`).
* **`SOLICITUD` (`#txtSolicitud`):** Campo de texto para filtrar por código específico de solicitud (opcional, ej: `SHP-2026-10-00004`).
* **`ITEMPLAN MADRE` (`#txtItemplan`):** Campo de texto para filtrar por código de ItemPlan Madre (opcional, ej: `M-26-10-016`).
* **Botón `CONSULTAR` (`#btnConsultar`):** Ejecuta la consulta en base de datos aplicando los filtros y renderiza la tabla de resultados.

#### B. Controles de Grilla
* **Buscador rápido en grilla:** Input `Buscar registros...` para filtrado reactivo del lado cliente.
* **Selector de visualización:** Paginación fija de 15 registros por vista (`15 Filas` por defecto).
* **Botones utilitarios:** Imprimir, Pantalla completa y Descargar reporte.

#### C. Columnas de la Grilla Principal (20 Columnas Oficiales)

| N° | Columna | Tipo de Dato | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **`SOLICITUD`** | Alfanumérico + Íconos | Código identificador unívoco de la solicitud presupuestal (ej: `SHP-2026-10-00004`) acompañado de íconos de acción dinámicos según el estado de la fila. |
| **2** | **`TRANSACCION`** | Texto | Detalle del tipo de trámite presupuestal (ej: `HABILITACION PEP`). |
| **3** | **`PEP1`** | Alfanumérico | Código formal de la PEP asignada en SAP ERP (se puebla al liquidar). |
| **4** | **`IP MADRE`** | Alfanumérico | Código canónico del ItemPlan Madre asociado (`M-AA-MM-XXX`). |
| **5** | **`CUI`** | Alfanumérico | Código Único de Inversión del Estado Peruano. |
| **6** | **`ESTADO IP MADRE`** | Badge de Estado | Estado operativo de la obra macro. *(Observación técnica: Actualmente la grilla muestra registros en estado `Cancelado` y `Registrado`, debiendo filtrarse a futuro solo los que estén en `Registrado` - `RN-FIJ-020`).* |
| **7** | **`ORDEN DE COMPRA`** | Alfanumérico | Número formal de la OC confirmada por SAP ERP. |
| **8** | **`FECHA DE EMISION DE OC`** | Fecha / Timestamp | Fecha formal de emisión de la OC en el ERP corporativo. |
| **9** | **`NOMBRE CLIENTE`** | Texto | Entidad pública requirente de la obra (Ministerio, Municipalidad, GORE). |
| **10** | **`SUBPROYECTO`** | Texto | Subproyecto específico de Obras Públicas. |
| **11** | **`MONTO`** | Moneda (S/) | Importe presupuestal asignado a la obra (base para la emisión de la OC). |
| **12** | **`NUMERO DE CARTA`** | Texto | Número formal del oficio o documento remitido por la entidad solicitante. |
| **13** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Indicador de prioridad presupuestal. |
| **14** | **`FECHA SOLICITUD`** | Fecha / Timestamp | Fecha y hora en que nació automáticamente la solicitud presupuestal. |
| **15** | **`ESTADO SOLICITUD`** | Badge de Estado | Estado del flujo presupuestal (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`). |
| **16** | **`USUARIO SOLICITUD`** | Texto | Identificador del Gestor TDP que registró el ItemPlan Madre. |
| **17** | **`USUARIO GESTION`** | Texto | Identificador del Gestor TDP que registró el sustento técnico. |
| **18** | **`FECHA GESTION`** | Fecha / Timestamp | Fecha y hora de confirmación del paso a `GESTIONADO`. |
| **19** | **`USUARIO ATENCION`** | Texto | Identificador del Gestor TDP que liquidó e ingresó la PEP1. |
| **20** | **`FECHA ATENCION`** | Fecha / Timestamp | Fecha y hora de liquidación y paso a `ATENDIDO`. |

---

### 2.2 Ciclo de Vida y Transiciones de la Solicitud Presupuestal

El ciclo de habilitación presupuestal comprende tres fases secuenciales e inmutables:

```mermaid
flowchart LR
    Fase1["Fase 1: PENDIENTE<br>(Nacimiento Automático)"] -->|"Modal Gestionar<br>+ Comentario Obligatorio"| Fase2["Fase 2: GESTIONADO<br>(Revisión y Sustento)"]
    Fase2 -->|"Modal Liquidar<br>+ Código PEP1"| Fase3["Fase 3: ATENDIDO<br>(Asignación y Disparo de OC)"]
```

#### Fase 1: Estado `PENDIENTE` (Nacimiento de la Solicitud)
* **Condición de Disparo:** Una vez creado el ItemPlan Madre en el sistema (`/getItemplanMadre`), la solicitud presupuestal se genera de forma inmediata y automática en estado `PENDIENTE` (`RN-FIJ-015`).
* **Acciones disponibles en grilla:**
  * **Ícono de PDF/Carta:** Descarga el archivo PDF oficial de sustento subido en la creación del ItemPlan Madre.
  * **Ícono de Check (`Gestionar Solicitud`):** Abre la ventana modal interactiva `#modalGestion` (`GESTIONAR SOLICITUD`).
* **Modal `GESTIONAR SOLICITUD`:**
  * *Cabecera:* Identificador de la solicitud (`SOLICITUD: SHP-...`).
  * *Input obligatorio:* `Ingrese Comentario` (`textarea`). El Gestor TDP ingresa el requerimiento presupuestal (ej: *"Se requiere habilitar una pep con 50000 soles"*).
  * *Botón `Gestionar`:* Dispara un pop-up de confirmación:  
    *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* con botones `SÍ` y `NO` (`MSG-FIJ-678`).
  * *Efecto al presionar `SÍ`:* El backend actualiza la solicitud a estado `GESTIONADO`, registra `USUARIO GESTION` y `FECHA GESTION`, y despliega la alerta de éxito: *"Se gestionó con éxito la solicitud"* (`MSG-FIJ-679`).

#### Fase 2: Estado `GESTIONADO` (Revisión y Liquidación Presupuestal)
* **Condición:** El `ESTADO SOLICITUD` ha cambiado a `GESTIONADO` y muestra los metadatos de auditoría de gestión.
* **Acciones disponibles en grilla:**
  * **Ícono de PDF/Carta:** Permite consultar y descargar el archivo PDF de la carta.
  * **Ícono de Check (`Gestionar`):** Abre el modal `#modalVerComentario` en **modo solo lectura**, mostrando la cabecera `SOLICITUD: SHP-...` y el comentario técnico registrado en la fase anterior.
  * **Ícono de Liquidar (Herramienta/Llave):** Abre la ventana modal interactiva `#modalLiquidacion` (`LIQUIDAR SOLICITUD`).
* **Modal `LIQUIDAR SOLICITUD`:**
  * *Cabecera:* Identificador de la solicitud.
  * *Input obligatorio:* `Ingrese PEP1` (Input mask / texto). El Gestor TDP ingresa el código formal de la PEP con presupuesto disponible (ej: `P-0000-24-0137-00002`).
  * *Botón `Liquidar`:* Dispara el pop-up de confirmación:  
    *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* con botones `SÍ` y `NO`.
  * *Efecto al presionar `SÍ`:* Valida la estructura de la PEP1, persiste la liquidación en base de datos y despliega el pop-up modal con check verde: *"Se liquidó con éxito la solicitud"* con botón `OK` (`MSG-FIJ-676`).

#### Fase 3: Estado `ATENDIDO` (Asignación y Disparo de Solicitud de OC)
* **Condición:** La solicitud alcanza el estado final `ATENDIDO`, registrando en base de datos `USUARIO ATENCION` y `FECHA ATENCION`.
* **Efectos de Negocio en Cadena:**
  1. El código de la PEP ingresada queda formalmente vinculado en la columna `PEP1` del ItemPlan Madre.
  2. **Disparo Automático de Orden de Compra (`RN-FIJ-019`):** Con la PEP1 asignada y la solicitud en estado `ATENDIDO`, el sistema genera automáticamente para el ItemPlan Madre su **solicitud de emisión/creación de Orden de Compra (OC)** en estado `PENDIENTE`, conservando el monto parametrizado en el alta de la obra para su trámite ante GETEC / SAP ERP.

---

## 3. Diagrama del Flujo de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /getSolHabiPres"]) --> AuthCheck{"¿Gestor posee Permiso 406?"}
    
    AuthCheck -- No --> DenyAccess["🔴 Mostrar Error 403 y Redireccionar a Login"]
    DenyAccess --> EndDenied(["🔴 Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadView["Cargar Bandeja getSolHabiPres con Grilla Vacía (0 entries)"]
    LoadView --> SelectStateFilter["Gestor selecciona obligatoriamente un ESTADO (PENDIENTE, GESTIONADO o ATENDIDO)"]
    
    SelectStateFilter --> OptionalFilters["Opcional: Ingresar código de Solicitud o código de Itemplan Madre (M-AA-MM-XXX)"]
    OptionalFilters --> ClickConsultar["Gestor presiona botón 'CONSULTAR'"]
    
    ClickConsultar --> ValidateStateSelected{"¿Seleccionó un estado válido?"}
    ValidateStateSelected -- No --> ShowErrorFilter["Emitir Alerta: 'Debe seleccionar un Estado para consultar' (MSG-FIJ-677)"]
    ShowErrorFilter --> SelectStateFilter
    
    ValidateStateSelected -- Sí --> QueryDB["Consultar solicitud_habilitacion_presupuestal con filtros"]
    QueryDB --> RenderGrid["Renderizar Grilla de 20 Columnas con paginación fija a 15 Filas"]
    
    RenderGrid --> RowAction{"¿Qué acción y estado tiene la fila seleccionada?"}
    
    %% Accion común: Descarga PDF
    RowAction -- "Descargar Carta PDF" --> DownloadCarta["Descargar archivo oficial PDF de sustento del Itemplan Madre"]
    DownloadCarta --> EndFlow(["🟢 Fin de Acción"])
    
    %% Rama 1: PENDIENTE -> GESTIONAR
    RowAction -- "Fila PENDIENTE: Clic en Check (Gestionar)" --> OpenModalGestion["Abrir Modal 'GESTIONAR SOLICITUD'"]
    OpenModalGestion --> InputComentario["Gestor ingresa comentario técnico de requerimiento presupuestal"]
    InputComentario --> ClickGestionar["Presionar botón 'Gestionar'"]
    ClickGestionar --> ConfirmGestionPop{"¿Confirmar en Pop-up: '¿Está seguro de realizar la siguiente operación?'"}
    ConfirmGestionPop -- No --> OpenModalGestion
    ConfirmGestionPop -- Sí --> ValidateComentario{"¿Comentario no vacío?"}
    ValidateComentario -- No --> ErrorComentario["Mostrar Error: 'Debe ingresar un comentario para gestionar' (MSG-FIJ-671)"]
    ErrorComentario --> InputComentario
    ValidateComentario -- Sí --> UpdateGestion["Actualizar estado = GESTIONADO, usuario_gestion y fecha_gestion"]
    UpdateGestion --> NotifySuccessGestion["Mostrar Alerta: 'Se gestionó con éxito la solicitud' (MSG-FIJ-679)"]
    NotifySuccessGestion --> RefreshGrid["Recargar Grilla de Resultados"]
    
    %% Rama 2: GESTIONADO -> LIQUIDAR
    RowAction -- "Fila GESTIONADO: Clic en Herramienta (Liquidar)" --> OpenModalLiqui["Abrir Modal 'LIQUIDAR SOLICITUD'"]
    OpenModalLiqui --> InputPEP["Gestor ingresa código formal de PEP1 con presupuesto"]
    InputPEP --> ClickLiquidar["Presionar botón 'Liquidar'"]
    ClickLiquidar --> ConfirmLiquiPop{"¿Confirmar en Pop-up: '¿Está seguro de realizar la siguiente operación?'"}
    ConfirmLiquiPop -- No --> OpenModalLiqui
    ConfirmLiquiPop -- Sí --> ValidatePEP{"¿PEP1 válida y sin Solicitud OC previa?"}
    ValidatePEP -- No --> ErrorPEP["Mostrar Error de validación PEP o Solicitud OC existente (MSG-FIJ-674/675)"]
    ErrorPEP --> InputPEP
    ValidatePEP -- Sí --> UpdateLiqui["Actualizar estado = ATENDIDO, vincular PEP1 en IP Madre, fecha y usuario atención"]
    UpdateLiqui --> TriggerOC["Disparar automáticamente Solicitud de Creación de OC en estado PENDIENTE"]
    TriggerOC --> NotifySuccessLiqui["Desplegar Pop-up con Check Verde: 'Se liquidó con éxito la solicitud'"]
    NotifySuccessLiqui --> RefreshGrid
    
    %% Rama 3: GESTIONADO -> VER COMENTARIO
    RowAction -- "Fila GESTIONADO: Clic en Check (Ver)" --> OpenModalViewComentario["Abrir Modal Informativo con Solicitud y Comentario en Solo Lectura"]
    OpenModalViewComentario --> CloseModalComentario["Cerrar Modal"]
    CloseModalComentario --> EndFlow
    
    RefreshGrid --> EndFlow
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Frontend Angular (HubLean)
    participant Backend as Backend Spring Boot (Genesis)
    participant DB as Base de Datos (PostgreSQL / Aurora)
    participant S3 as Storage S3 (Cartas PDF)
    participant SAP as SAP ERP (Órdenes de Compra)

    %% Escenario 1: Consulta Inicial con Grilla Vacía y Filtrado Obligatorio
    Note over Gestor,SAP: ESCENARIO 1: Consulta con Grilla Inicialmente Vacía y Filtro Obligatorio
    Gestor->>UI: Accede a /getSolHabiPres
    UI->>UI: Inicializa vista con grilla vacía ("Showing 0 to 0 of 0 entries")
    Gestor->>UI: Selecciona Estado ("PENDIENTE") y presiona "CONSULTAR"
    UI->>Backend: GET /api/v1/obras-publicas/habilitacion-presupuestal?estado=PENDIENTE&page=0&size=15
    Backend->>Backend: Validar sesión y Permiso RBAC 406
    Backend->>DB: SELECT en solicitud_habilitacion_presupuestal JOIN itemplan_madre WHERE estado = 'PENDIENTE'
    DB-->>Backend: Dataset de solicitudes pendientes (20 columnas)
    Backend-->>UI: 200 OK { content: [ solicitudes ], totalElements: N }
    UI-->>Gestor: Renderiza tabla con 20 columnas y acciones dinámicas

    %% Escenario 2: Fase Gestión (PENDIENTE -> GESTIONADO)
    Note over Gestor,SAP: ESCENARIO 2: Gestión de Solicitud en Modal (PENDIENTE -> GESTIONADO)
    Gestor->>UI: Clic en ícono de Check ("Gestionar Solicitud")
    UI-->>Gestor: Abre modal "GESTIONAR SOLICITUD" con código SHP-2026-10-00004
    Gestor->>UI: Ingresa comentario ("Se requiere habilitar una pep con 50000 soles") y pulsa "Gestionar"
    UI-->>Gestor: Pop-up de confirmación: "¿Está seguro de realizar la siguiente operación?..."
    Gestor->>UI: Clic en "SÍ"
    UI->>Backend: PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/gestionar (JSON: comentario)
    Backend->>Backend: Iniciar transacción atómica
    Backend->>DB: UPDATE solicitud_habilitacion_presupuestal SET estado = 'GESTIONADO', comentario = ?, usuario_gestion = ?, fecha_gestion = NOW()
    DB-->>Backend: Transacción confirmada
    Backend-->>UI: 200 OK { mensaje: "Se gestionó con éxito la solicitud" }
    UI-->>Gestor: Muestra alerta de éxito y actualiza estado de fila a GESTIONADO

    %% Escenario 3: Fase Liquidación (GESTIONADO -> ATENDIDO y Disparo de OC)
    Note over Gestor,SAP: ESCENARIO 3: Liquidación con Asignación de PEP1 y Disparo Automático de OC
    Gestor->>UI: Selecciona Estado "GESTIONADO" y presiona "CONSULTAR"
    UI->>Backend: GET /api/v1/obras-publicas/habilitacion-presupuestal?estado=GESTIONADO
    Backend->>DB: SELECT solicitudes en estado GESTIONADO
    DB-->>Backend: Dataset gestionado
    Backend-->>UI: 200 OK
    UI-->>Gestor: Grilla actualizada con ícono de Llave (Liquidar)
    Gestor->>UI: Clic en ícono de Herramienta/Llave ("Liquidar Solicitud")
    UI-->>Gestor: Abre modal "LIQUIDAR SOLICITUD"
    Gestor->>UI: Ingresa código PEP1 ("P-0000-24-0137-00002") y pulsa "Liquidar"
    UI-->>Gestor: Pop-up de confirmación: "¿Está seguro de realizar la siguiente operación?..."
    Gestor->>UI: Clic en "SÍ"
    UI->>Backend: PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/liquidar (JSON: pep1)
    Backend->>Backend: Iniciar transacción atómica
    Backend->>DB: Validar que no exista Solicitud de OC previa para el IP Madre
    Backend->>DB: UPDATE solicitud_habilitacion_presupuestal SET estado = 'ATENDIDO', pep1 = ?, usuario_atencion = ?, fecha_atencion = NOW()
    Backend->>DB: UPDATE itemplan_madre SET pep1 = ? WHERE itemplan_madre = ?
    Backend->>DB: INSERT INTO solicitud_orden_compra_madre (itemplan_madre, pep1, monto, estado='PENDIENTE')
    Backend->>SAP: Registrar Solicitud de Creación de OC con PEP1 y monto de la obra
    SAP-->>Backend: Confirmación de recepción en cola SAP
    DB-->>Backend: Commit transacción
    Backend-->>UI: 200 OK { mensaje: "Se liquidó con éxito la solicitud", flgValida: 1 }
    UI-->>Gestor: Pop-up modal con check verde: "Se liquidó con éxito la solicitud" con botón OK
    Gestor->>UI: Clic en "OK"
    UI->>UI: Refresca grilla principal mostrando estado ATENDIDO y PEP1 vinculada
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida los códigos de mensaje formal SSOT, causas y acciones requeridas:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Gestor TDP |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-671` | Error | *"Debe ingresar un comentario para gestionar la solicitud."* | Intento de enviar el modal `GESTIONAR SOLICITUD` con el campo de comentario vacío. | Ingresar la justificación técnica y financiera del requerimiento presupuestal. |
| `MSG-FIJ-672` | Bloqueante | *"Solo puede pasar a gestionado la solicitud si esta en estado pendiente."* | Intento anómalo de gestionar una solicitud que no se encuentra en estado `PENDIENTE`. | Consultar el estado vigente en la grilla y seleccionar un registro pendiente. |
| `MSG-FIJ-673` | Error | *"Debe ingresar una PEP1 para liquidar la solicitud presupuestal."* | Intento de enviar el modal `LIQUIDAR SOLICITUD` con el campo `PEP1` en blanco. | Ingresar el código alfanumérico formal de la PEP con presupuesto disponible. |
| `MSG-FIJ-674` | Error | *"El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."* | Longitud o formato erróneo en el código de PEP ingresado (ej: no cumple estándar PEP). | Verificar y corregir la clave del Elemento PEP asignado en SAP. |
| `MSG-FIJ-675` | Bloqueante | *"No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."* | Detección en backend de que la obra madre ya posee una Solicitud de OC generada. | Auditar el expediente en la bandeja de Órdenes de Compra de Obras Públicas. |
| `MSG-FIJ-676` | Éxito (Pop-up) | *"Se liquidó con éxito la solicitud"* | Liquidación satisfactoria de la solicitud, asignación de PEP1 y disparo de Solicitud de OC. | Presionar `OK` para refrescar la bandeja y continuar con el seguimiento. |
| `MSG-FIJ-677` | Advertencia | *"Debe seleccionar un Estado para consultar registros."* | Intento de presionar `CONSULTAR` manteniendo el selector de estado en blanco. | Seleccionar una opción obligatoria (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`). |
| `MSG-FIJ-678` | Confirmación | *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* | Disparo preventivo al presionar `Gestionar` o `Liquidar` en los modales respectivos. | Presionar `SÍ` para confirmar la operación o `NO` para revisar los datos. |
| `MSG-FIJ-679` | Éxito | *"Se gestionó con éxito la solicitud"* | Confirmación exitosa de la transición de `PENDIENTE` a `GESTIONADO`. | Cerrar la notificación y proceder a la etapa de liquidación presupuestal. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC y Rol Exclusivo Gestor Integratel):** El acceso a la bandeja `/getSolHabiPres` y la ejecución de gestiones y liquidaciones presupuestales exige el permiso `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`. La totalidad de las acciones son ejercidas por el Gestor de Integratel (TDP); la EECC no interviene en el módulo.
* **RN-FIJ-002 (Trazabilidad y Auditoría Transaccional):** Toda transición de estado presupuestal registra de forma inmutable el usuario y timestamp oficial: `USUARIO SOLICITUD` / `FECHA SOLICITUD` (nacimiento), `USUARIO GESTION` / `FECHA GESTION` (sustento) y `USUARIO ATENCION` / `FECHA ATENCION` (liquidación con PEP).
* **RN-FIJ-015 (Nacimiento Automático de Solicitud Presupuestal en PENDIENTE):** Al completarse el registro y alta de un Itemplan Madre en el sistema, se crea automáticamente una solicitud de habilitación presupuestal en estado `PENDIENTE`, vinculada unívocamente al código `M-AA-MM-XXX` de la obra.
* **RN-FIJ-016 (Obligatoriedad de Selección de Estado en Consulta):** La bandeja no realiza precarga indiscriminada de registros al acceder (la grilla inicial muestra 0 registros). Es regla de negocio obligatoria la selección explícita del parámetro `ESTADO` (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`) para disparar la consulta.
* **RN-FIJ-017 (Justificación Técnica Obligatoria en Transición a GESTIONADO):** El paso del estado `PENDIENTE` al estado `GESTIONADO` exige el ingreso de un comentario descriptivo no vacío en el modal `GESTIONAR SOLICITUD` y la confirmación explícita del operador en el pop-up preventivo.
* **RN-FIJ-018 (Asignación Formal de PEP1 en Liquidación):** La liquidación de una solicitud en estado `GESTIONADO` requiere el ingreso de un código PEP1 válido con disponibilidad presupuestal. Tras la confirmación interactiva, la PEP1 se imputa formalmente al expediente del Itemplan Madre.
* **RN-FIJ-019 (Disparo Automático de Solicitud de Creación de OC):** Inmediatamente después de que la solicitud presupuestal transiciona a estado `ATENDIDO`, el sistema genera automáticamente para el Itemplan Madre su solicitud de emisión de Orden de Compra ante SAP ERP en estado `PENDIENTE`, conservando el importe monetario registrado en la obra madre.
* **RN-FIJ-020 (Gobierno de Obras Elegibles en Estado Registrado):** La habilitación presupuestal aplica exclusivamente a obras madre con viabilidad técnica vigente. En la arquitectura Target, se filtran e ignoran expedientes cancelados, restringiendo la gestión a obras en estado `Registrado`.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 historias de usuario atómicas e independientes bajo el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Obligatorio por Estado en Bandeja [HU-FIJ-228]
* **Propósito Operativo:** Proveer la interfaz `/getSolHabiPres` con carga inicial vacía, filtro mandatorio de `ESTADO` (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`), filtros opcionales por código de solicitud o Itemplan Madre (`M-AA-MM-XXX`), paginación fija a 15 registros y renderizado de las 20 columnas oficiales con descarga de carta PDF.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Integratel y Permiso DB 406. Selección de estado obligatoria.
* **Lógica de Decisión:** Si no se selecciona estado, bloquea la consulta con `MSG-FIJ-677`. Al seleccionar estado, consulta `solicitud_habilitacion_presupuestal` y renderiza la grilla de 20 columnas habilitando las acciones correspondientes.
* **Resultado y Efecto:** Despliegue de la tabla interactiva de 20 columnas paginada a 15 filas.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_solicitud_habilitacion_presupuestal_madre/filtrarSolicitudHabPresu` y vista base.

#### Capacidad 2: Gestión de Solicitud y Registro de Sustento Técnico [HU-FIJ-229]
* **Propósito Operativo:** Permitir al Gestor TDP abrir el modal `GESTIONAR SOLICITUD` desde una fila en estado `PENDIENTE`, ingresar el comentario técnico de requerimiento presupuestal, confirmar la operación en pop-up modal y transicionar la solicitud a estado `GESTIONADO`.
* **Criterios de Entrada:** Clic en ícono de check en fila `PENDIENTE` y comentario no vacío.
* **Lógica de Decisión:** Valida que la solicitud esté en estado `PENDIENTE`. Muestra pop-up de confirmación preventivo (`MSG-FIJ-678`). Al confirmar, actualiza a `GESTIONADO`, registra `USUARIO GESTION` y `FECHA GESTION` y notifica con `MSG-FIJ-679`. En estado `GESTIONADO`, permite ver el comentario en modo solo lectura.
* **Resultado y Efecto:** Transición de estado a `GESTIONADO` y actualización reactiva de la grilla.
* 📌 *Traza Legacy:* Reemplaza `gestionarSolHabPresuMadre` y `#modalGestion`.

#### Capacidad 3: Liquidación con Asignación de PEP1 y Disparo de Solicitud de OC [HU-FIJ-230]
* **Propósito Operativo:** Permitir al Gestor TDP abrir el modal `LIQUIDAR SOLICITUD` desde una fila en estado `GESTIONADO`, ingresar el código PEP1 con presupuesto, confirmar la operación en pop-up interactivo, liquidar pasando a `ATENDIDO` y disparar automáticamente la Solicitud de Creación de Orden de Compra ante SAP ERP en estado `PENDIENTE`.
* **Criterios de Entrada:** Clic en ícono de herramienta/llave en fila `GESTIONADO`, código PEP1 válido y ausencia de Solicitud OC previa.
* **Lógica de Decisión:** Valida estado `GESTIONADO`. Muestra confirmación preventiva. Al confirmar, actualiza a `ATENDIDO`, vincula `PEP1` en el Itemplan Madre, registra `USUARIO ATENCION` y `FECHA ATENCION`, genera la Solicitud de OC en estado `PENDIENTE` y despliega pop-up modal con check verde (`MSG-FIJ-676`).
* **Resultado y Efecto:** Solicitud liquidada en estado `ATENDIDO`, PEP1 asignada formalmente y Solicitud de Orden de Compra creada automáticamente en SAP.
* 📌 *Traza Legacy:* Reemplaza `liquiSolHabPresuMadre`, `fn_create_solicitud_oc_item_madre` y `#modalLiquidacion`.

---

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD Gherkin)

#### Escenario 1: Carga Inicial Vacía y Búsqueda Obligatoria por Estado (Happy Path - HU-FIJ-228)
* **Dado que** el Gestor de Integratel accede con Permiso DB 406 a `/getSolHabiPres`,
* **Cuando** visualiza la grilla por primera vez sin aplicar filtros,
* **Entonces** el sistema muestra la tabla vacía (*"Showing 0 to 0 of 0 entries"*), y al seleccionar el estado `PENDIENTE` en `#selectEstado` y presionar `CONSULTAR`, el sistema renderiza la grilla de 20 columnas mostrando las solicitudes pendientes con paginación fija a 15 registros.

#### Escenario 2: Gestión Exitosa de Solicitud con Confirmación Preventiva (HU-FIJ-229)
* **Dado que** el Gestor de Integratel visualiza una solicitud en estado `PENDIENTE`,
* **Cuando** presiona el ícono de check (`Gestionar Solicitud`), ingresa en el modal el comentario *"Se requiere habilitar una pep con 50000 soles"* y presiona el botón `Gestionar`,
* **Entonces** el sistema despliega el pop-up preventivo *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*, y al presionar `SÍ`, actualiza el estado a `GESTIONADO`, estampa la fecha y usuario de gestión, y muestra la alerta *"Se gestionó con éxito la solicitud"*.

#### Escenario 3: Liquidación Exitosa con Asignación de PEP1 y Disparo de Solicitud de OC (HU-FIJ-230)
* **Dado que** el Gestor de Integratel consulta las solicitudes en estado `GESTIONADO`,
* **Cuando** presiona el ícono de herramienta/llave (`Liquidar Solicitud`), ingresa el código `P-0000-24-0137-00002` en el modal y confirma con `SÍ` en el pop-up preventivo,
* **Entonces** el sistema actualiza la solicitud a estado `ATENDIDO`, registra la fecha y usuario de atención, vincula formalmente la PEP1 al ItemPlan Madre, genera automáticamente su Solicitud de Creación de Orden de Compra en estado `PENDIENTE` en SAP conservando el monto de la obra, y despliega el pop-up de confirmación con check verde: *"Se liquidó con éxito la solicitud"*.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-228` | Consulta y Filtrado Obligatorio por Estado en Bandeja | `Draft` | [HU-FIJ-228-input.md](../../../../04_borradores/HU-FIJ-228/HU-FIJ-228-input.md) |
| `HU-FIJ-229` | Gestión de Solicitud y Registro de Sustento Técnico Presupuestal | `Draft` | [HU-FIJ-229-input.md](../../../../04_borradores/HU-FIJ-229/HU-FIJ-229-input.md) |
| `HU-FIJ-230` | Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC | `Draft` | [HU-FIJ-230-input.md](../../../../04_borradores/HU-FIJ-230/HU-FIJ-230-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Versión base inicial homologada a 8 secciones según SKILL.md. |
| `2.0.0` | 2026-10-16 | Antigravity AI / Gestor Integratel TDP | **Reestructuración canónica a partir de pruebas reales y especificación funcional:**<br>1. Estado del flujo actualizado a **`APROBADO`**.<br>2. Definición del **Gestor de Integratel (TDP)** como responsable exclusivo del 100% de la operativa del módulo y exclusión formal de la EECC.<br>3. Especificación de la regla de consulta obligatoria: **grilla inicial vacía** y obligatoriedad de selección de `ESTADO` (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`).<br>4. Estandarización de la grilla principal a **20 columnas exactas** con paginación fija de 15 filas y controles utilitarios.<br>5. Detalle exhaustivo del ciclo de vida en 3 fases: `PENDIENTE` (nacimiento automático tras alta de IP Madre), `GESTIONADO` (modal con comentario obligatorio y confirmación preventiva) y `ATENDIDO` (modal de liquidación con código PEP1 y confirmación interactiva).<br>6. Formalización del efecto de negocio en Fase 3: **generación automática de la Solicitud de Orden de Compra (OC) en estado PENDIENTE** al liquidar con PEP1.<br>7. Actualización integral de diagramas Mermaid (Flowchart y Secuencia) y catálogo de mensajes SSOT (`MSG-FIJ-671` a `679`). |
