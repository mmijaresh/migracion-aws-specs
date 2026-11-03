---
flow_id: "FL-FIJ-RT-AGENDAEDI"
name: "Gestión de Agenda y Visitas Técnicas de Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 321
permission_parent_id: 233
module_id: 2
route: "/agendaEdi"
legacy_controller: "cf_crecimiento_vertical/C_agenda_edificios"
legacy_view: "vf_crecimiento_vertical/v_agenda_edificios"
legacy_model: "mf_crecimiento_vertical/m_agenda_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-048"
participants:
  - "GESTOR DE AGENDAMIENTO CV (ID: 92)"
  - "SUPERVISOR DE CAMPO EECC (ID: 91)"
  - "ADMINISTRADOR DE EDIFICIOS"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/agendaEdi"
  controller: "{'name': 'C_agenda_edificios.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_agenda_edificios_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_agenda_edificios.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['cancelarCita', 'createCitaCV', 'createCitaSinContactoCV', 'fechaActual', 'geDetalleCitas', 'getBasicINfoItemplan', 'getItemListByItemplan', 'getListaItemCitasAll', 'index', 'liquidarCita', 'makeHtmlCitasListByListCitas', 'makeHtmlItemList', 'reagendarCita'], 'post_inputs': ['comentario', 'idCita', 'inputContacto', 'inputContacto2', 'inputContactoLiqui', 'inputContactoRe', 'inputCorreo', 'inputCorreoRe', 'inputDescCancela', 'inputDescLiquidar', 'inputFechaInicio', 'inputFechaInicio2', 'inputFechaInicioRe', 'inputNombrePlan', 'inputNombrePlan2', 'inputTelef', 'inputTelf1', 'inputTelf1Re', 'inputTelf2', 'inputTelf2Re', 'item', 'selectBandaHoraria', 'selectBandaHorariaRe', 'selectMotivo', 'selectMotivoCancela', 'selectMotivoReagenda', 'textareaComentReagenda'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': [], 'dynamic_table_columns': [], 'dynamic_onclick_events': [], 'dynamic_data_attributes': ['data-ic', 'data-ip', 'data-item', 'data-toggle']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:25:48'}"
  method: "agendaEdi"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_agenda_edificios', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_agenda_edificios.php', 'encoding': 'UTF-8', 'modals': ['modalAgendarCita', 'modalCancelarCita', 'modalLiquidarCita', 'modalReAgendarCita', 'modalSinContacto'], 'forms': ['formAddCita', 'formAddSinContacto', 'formCanCita', 'formLiquiCita', 'formReAddCita'], 'tables': [], 'inputs': ['btnReAgendar', 'btnSave', 'btnSaveCan', 'btnSaveLiq', 'btnSaveSC', 'comentario', 'inputArchivoCancela', 'inputArchivoReagenda', 'inputContacto', 'inputContacto2', 'inputContactoLiqui', 'inputContactoRe', 'inputCorreo', 'inputCorreoRe', 'inputDescCancela', 'inputDescLiquidar', 'inputEECC', 'inputEECC2', 'inputEECCRe', 'inputFechaInicio', 'inputFechaInicio2', 'inputFechaInicioRe', 'inputNombrePlan', 'inputNombrePlan2', 'inputNombrePlanRe', 'inputSubProyecto', 'inputSubProyecto2', 'inputSubProyectoRe', 'inputTelef', 'inputTelf1', 'inputTelf1Re', 'inputTelf2', 'inputTelf2Re', 'selectBandaHoraria', 'selectBandaHorariaRe', 'selectMotivoCancela', 'selectMotivoReagenda', 'textareaComentReagenda'], 'ajax_endpoints': ['addCitaCV', 'addCitaSinContactoCV', 'canCitaCv', 'getAllItemListCitas', 'getCitaByItem', 'getInCitas', 'getInfoBasicItem', 'liqCitaCv', 'regCitaCv'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_agenda_edificios.md', 'updated_at': '2026-10-19 22:25:49'}]
---

# Gestión de Agenda y Visitas Técnicas de Crecimiento Vertical (`/agendaEdi`)

> **Identificador del Flujo:** `FL-FIJ-RT-AGENDAEDI`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_agenda_edificios.php`  
> **Permiso ID:** `321` (Padre: `233`, Módulo: `2`) | **Ruta:** `/agendaEdi`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-048`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Gestión de Agenda y Visitas Técnicas de Crecimiento Vertical** (`/agendaEdi`) norma la programación, coordinación de acceso con administradores de edificios, reprogramación con evidencia digital, liquidación conforme y escalado de incidencias operativas para las visitas de campo de proyectos de **Cableado de Edificios (Crecimiento Vertical - Proyecto 21)**.

Permite a los gestores de agendamiento y supervisores de empresas colaboradoras (EECC) gestionar el ciclo de vida de las visitas técnicas mediante una consola interactiva Master-Detail, garantizando que el expediente transicione fluidamente hacia la etapa de **Diseño (`Parámetro de Catálogo`)** con auto-adjudicación de órdenes de prediseño anclas (Fibra Óptica y Coaxial), o en su defecto se derive a la **Bandeja de Devolución (`cv_bandeja_devolucion`)** ante cancelaciones o acumulación de visitas infructuosas sin contacto.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Selección de una obra de Crecimiento Vertical en la lista lateral interactiva y consulta de su historial de visitas.
- **Fin del Flujo:** Transición automática del Itemplan al estado Diseño (`Parámetro de Catálogo`) tras la liquidación conforme con Orden de Compra aprobada, o derivación formal a la Bandeja de Devolución con preservación de bitácoras inmutables (`agenda_cv_item`, `log_seguimiento_cv`).

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor Agendamiento CV [ID: 92]** | **X** | **X** | | | Coordina con el edificio, programa las citas y formula liquidaciones o cancelaciones. |
| **Supervisor de Campo EECC [ID: 91]** | **X** | | **X** | | Ejecuta la inspección en el edificio y proporciona evidencias de reprogramación o anulación. |
| **Administrador de Edificio** | | | **X** | **X** | Valida el acceso de las cuadrillas a las áreas comunes y montantes del predio. |
| **HubLean Core / Orquestador** | | | | **X** | Valida estados, controla cupos de visitas sin contacto y ejecuta cascada a Diseño. |

### 1.4 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR CV | SUPERVISOR EECC | ADMIN EDIFICIO | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Consulta y Selección de Obra (/agendaEdi)** | **A / R** | - | - | **C** (Valida Permiso DB 321) |
| **2. Programación de Nueva Cita** | **A / R** | **C** | **C** | **A** (Verifica unicidad de cita pendiente) |
| **3. Reagendamiento con Sustento Comprimido** | **A / R** | **R** | **C** | **A** (Archiva ZIP y crea nueva cita) |
| **4. Liquidación Conforme y Pase a Diseño** | **A / R** | **C** | **I** | **A / R** (Transiciona a Diseño y autocalcula SLA) |
| **5. Cancelación / Escalado Sin Contacto** | **A / R** | **R** | **I** | **A / R** (Deriva a Bandeja Devolución) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** Sesión corporativa activa y concesión del `ID_PERMISO_HIJO = 321` (`Agenda CV`, dependiente del módulo padre `233 - C. Vertical / Módulo Paquetizado`).
2. **Elegibilidad de Proyecto (`RN-FIJ-001`):** La obra debe figurar en `planobra` bajo el proyecto `21 - CABLEADO DE EDIFICIOS (CV)` y contar con estado operativo inicial `Pre-Registro` (`Parámetro de Catálogo`).
3. **Ausencia de Bloqueo por Devolución:** La obra no debe encontrarse registrada en la tabla `cv_bandeja_devolucion` con estado activo.

### 2.2 Catálogo de Estados del Ciclo de Vida de Citas
| ID Estado | Código Nemotécnico | Semáforo UI | Significado Operacional y Cascada de Negocio |
|:---:|:---|:---:|:---|
| **1** | `PENDIENTE` | Amarillo (`warning`) | Visita programada pendiente de ejecución en el predio. |
| **2** | `REAGENDADO` | Naranja (`danger`) | Cita aplazada; requiere carga mandatoria de evidencia `.zip`/`.rar`. |
| **3** | `CANCELADO` | Rojo (`danger`) | Visita rechazada o inviable; traslada automáticamente la obra a Devolución. |
| **4** | `LIQUIDADO` | Verde (`success`) | Visita exitosa; dispara pase automático a Diseño (`Parámetro de Catálogo`) si cuenta con OC. |
| **5** | `SIN_CONTACTO` | Gris (`default`) | Intento infructuoso; al alcanzar umbral configurado escala a Devolución. |

### 2.3 Catálogo de Parámetros Operativos
- **Bandas Horarias Parametrizadas (`banda_horaria_cv`):** `Mañana (08:00 - 13:00)`, `Tarde (13:00 - 18:00)`.
- **SLA de Auto-Adjudicación de Prediseño (`RN-FIJ-016`):** 4 días laborables base; si la liquidación ocurre a partir de las 13:00 horas, se añade automáticamente 1 día hábil adicional.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola presenta una arquitectura tipo Master-Detail interactiva dividida en panel izquierdo de selección y panel derecho de gestión y auditoría:

### 3.1 Búsqueda y Selección de Obras (Panel Lateral)
1. **Paso 1 (Carga Inicial):** Al ingresar a `/agendaEdi`, el sistema lista en `#contItemList` las obras de crecimiento vertical pendientes de agendamiento.
2. **Paso 2 (Filtro por Itemplan):** El operador puede ingresar un código de 13 caracteres en el buscador superior `.filIp`. El sistema ejecuta la consulta de citas por obra y actualiza la lista dinámica.
3. **Paso 3 (Selección de Fila):** Al seleccionar un elemento `.view_det`, se ejecuta la consulta del expediente y su historial. El servidor retorna la cabecera del Itemplan con Subproyecto y Contratista en `#titulaItemplan`, poblando en `#contItemplan` la línea de tiempo histórica de citas previas.

### 3.2 Modalidad 1: Agendamiento de Nueva Cita (`#modalAgendarCita`)
1. **Paso 1 (Apertura de Formulario):** El operador abre el modal `#modalAgendarCita` ingresando el Itemplan. Mediante la obtención de información básica de la obra se autocompleta la EECC y el Subproyecto de la obra.
2. **Paso 2 (Captura de Parámetros):** Se define la Fecha de la Cita (`#inputFechaInicio`), Banda Horaria (`#selectBandaHoraria`), Nombre del Contacto en el edificio (`#inputContacto`), Teléfono principal (`#inputTelf1`), Teléfono secundario (`#inputTelf2`) y Correo electrónico (`#inputCorreo`).
3. **Paso 3 (Validación y Transacción):** Al presionar `#btnSave`, el sistema valida que la obra no esté en devolución ni tenga citas pendientes, procesa el registro formal de la cita, inserta el registro en `agenda_cv_item` con estado `1 (PENDIENTE)`, registra el evento en `log_seguimiento_cv` (motivo 32) y actualiza la lista visual.

### 3.3 Modalidad 2: Reagendamiento de Cita (`#modalReAgendarCita`)
1. **Paso 1 (Invocación desde Menú de Acciones):** En una cita en estado `PENDIENTE`, el usuario despliega las acciones y selecciona *"Re Agendar"* (`.reage_ci`).
2. **Paso 2 (Registro de Sustento y Nueva Programación):** Se selecciona el Motivo de Reagendamiento (`#selectMotivoReagenda`), se ingresa el comentario sustentatorio (`#textareaComentReagenda`), se adjunta obligatoriamente el archivo comprimido de evidencia (`.zip` o `.rar` en `#inputArchivoReagenda`) y se definen la nueva fecha y banda horaria.
3. **Paso 3 (Transacción Encadenada):** Al accionar `#btnReAgendar`, el servidor almacena el archivo en el repositorio de evidencias, transiciona la cita anterior a estado `2 (REAGENDADO)` con la ruta de la evidencia y crea atómicamente una nueva cita en estado `1 (PENDIENTE)`.

### 3.4 Modalidad 3: Liquidación de Cita y Pase a Diseño (`#modalLiquidarCita`)
1. **Paso 1 (Invocación):** Sobre una cita pendiente, el operador selecciona *"Liquidar"* (`.liqui_ci`).
2. **Paso 2 (Datos de Liquidación):** Se ingresa el Nombre del Contacto receptor (`#inputContactoLiqui`) y la Descripción de los trabajos realizados (`#inputDescLiquidar`).
3. **Paso 3 (Transacción y Cascada Operativa):** Al pulsar `#btnSaveLiq`, el sistema procesa la liquidación técnica de la visita:
   - La cita pasa a estado `4 (LIQUIDADO)` y se registra el log de seguimiento (motivo 33).
   - **Evaluación de Pase a Diseño:** Si el subproyecto pertenece al nuevo flujo (`663, 665, 670, 671`), se encuentra en `Pre Registro (8)` y cuenta con Orden de Compra aprobada (`flg_tiene_oc = 1`), el Itemplan se transiciona automáticamente a **Diseño (`Parámetro de Catálogo`)**.
   - **Auto-Adjudicación de Estaciones Anclas:** El sistema consulta si la obra tiene anclas de Fibra Óptica (`idEstacion = 5`) o Coaxial (`idEstacion = 2`). De existir, calcula la fecha prevista sumando el SLA de adjudicación (4 días base + 1 día adicional si la hora supera las 13:00) y genera los registros en `pre_diseno` adjudicados automáticamente.

### 3.5 Modalidad 4: Cancelación y Devolución (`#modalCancelarCita`)
1. **Paso 1 (Invocación):** Se selecciona la opción *"Devuelto"* (`.can_ci`).
2. **Paso 2 (Captura de Causal):** Se elige el Motivo de Cancelación (`#selectMotivoCancela`), se detalla la justificación (`#inputDescCancela`) y se adjunta la evidencia obligatoria en ZIP/RAR (`#inputArchivoCancela`).
3. **Paso 3 (Transacción):** El sistema procesa la cancelación y devolución formal de la visita, conmutando la cita a estado `3 (CANCELADO)`, guardando la evidencia e insertando automáticamente el expediente en `cv_bandeja_devolucion` con estado `1 (DEVUELTO)`.

### 3.6 Modalidad 5: Registro Sin Contacto (`#modalSinContacto`)
1. **Paso 1 (Captura):** En el modal `#modalSinContacto`, se especifica fecha, motivo sin contacto (`#selectMotivo`), teléfono y comentario (`#comentario`).
2. **Paso 2 (Validación y Conteo):** Al ejecutar el registro de visita sin contacto:
   - El sistema valida que la obra cuente con Orden de Compra asociada.
   - Registra la cita en estado `5 (SIN_CONTACTO)`.
   - Consulta la cantidad acumulada de visitas sin contacto frente a `config_cantidad_sin_contaco_cv`. Si se alcanza el límite parametrizado, traslada automáticamente la obra a `cv_bandeja_devolucion`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_SELECCION["Panel de Selección e Historial"]
        A["🟢 Inicio: Consola de Agenda (/agendaEdi)"] --> B["Filtrar / Seleccionar Itemplan de Crecimiento Vertical"]
        B --> C["Cargar Historial de Citas y Datos de Obra"]
        C --> D{"❓ ¿Existe Cita Pendiente (Estado 1)?"}
    end

    subgraph SUB_AGENDAR["Registro Inicial"]
        D -- No --> E["Abrir Modal #modalAgendarCita o #modalSinContacto"]
        E --> F{"❓ ¿El Itemplan está en Bandeja de Devolución?"}
        F -- Sí --> G["⚠️ Bloqueo: Obra en Devolución"]
        F -- No --> H["Ingresar Contacto, Fecha y Banda Horaria"]
        H --> I["Guardar Cita en Estado 1 (PENDIENTE)"]
    end

    subgraph SUB_GESTION["Gestión de Cita Pendiente"]
        D -- Sí --> J{"❓ ¿Qué Acción Ejecuta el Usuario?"}
        
        J -- Reagendar --> K["Abrir #modalReAgendarCita"]
        K --> L["Adjuntar Evidencia ZIP/RAR + Nueva Fecha y Banda Horaria"]
        L --> M["Cita Previa -> 2 (REAGENDADO) / Nueva Cita -> 1 (PENDIENTE)"]

        J -- Cancelar / Devolver --> N["Abrir #modalCancelarCita"]
        N --> O["Adjuntar Evidencia ZIP/RAR + Motivo de Cancelación"]
        O --> P["Cita -> 3 (CANCELADO) e Inserción en cv_bandeja_devolucion"]

        J -- Liquidar --> Q["Abrir #modalLiquidarCita"]
        Q --> R["Registrar Contacto y Descripción de Liquidación"]
        R --> S["Cita -> 4 (LIQUIDADO) y Log de Seguimiento (Motivo 33)"]
        S --> T{"❓ ¿Subproyecto Nuevo Flujo y Cuenta con OC?"}
        T -- Sí --> U["Transicionar Itemplan a DISEÑO (2) y Auto-Adjudicar FO/Coaxial"]
        T -- No --> V["Mantener Estado de Obra Actual"]
    end

    I --> W["🔴 Fin de Gestión de Agenda"]
    M --> W
    P --> W
    U --> W
    V --> W
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor CV / Supervisor EECC
    participant UI as Consola Web (/agendaEdi)
    participant Ctr as Servidor de Aplicaciones HubLean
    participant DB as Repositorio Base de Datos MySQL

    Gestor->>UI: 1. Selecciona Itemplan en listview lateral
    UI->>Ctr: 2. Solicitar expediente e historial de citas
    Ctr->>DB: 3. Consultar metadatos y colección de citas históricas
    DB-->>Ctr: 4. Retornar historial cronológico
    Ctr-->>UI: 5. Renderizar cabecera (#titulaItemplan) y timeline de citas

    alt Caso A: Liquidar Cita Conforme (RN-FIJ-016)
        Gestor->>UI: 6. Selecciona "Liquidar" y envía #formLiquiCita
        UI->>Ctr: 7. Transmitir liquidación conforme de la visita técnica
        Ctr->>DB: 8. Actualizar cita (estado: 4) y asentar log de seguimiento (motivo: 33)
        opt Cumple Condición de Nuevo Flujo con OC
            Ctr->>DB: 9. Transicionar Itemplan a DISEÑO (idEstadoPlan: 2)
            Ctr->>DB: 10. Auto-adjudicar prediseño anclas FO y Coaxial calculadas con SLA
        end
        Ctr-->>UI: 11. Retornar lista de citas actualizada
        UI-->>Gestor: 12. Actualiza historial y confirma éxito
    else Caso B: Reagendar Cita con Evidencia (RN-FIJ-016)
        Gestor->>UI: 13. Selecciona "Re Agendar", adjunta ZIP y nueva fecha
        UI->>Ctr: 14. Transmitir reagendamiento con evidencia adjunta
        Ctr->>DB: 15. Actualizar cita previa (estado: 2, rutaEvidencia)
        Ctr->>DB: 16. Insertar nueva cita enlazada (estado: 1)
        Ctr-->>UI: 17. Retornar lista de citas actualizada
        UI-->>Gestor: 18. Actualiza historial con nueva cita pendiente
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Buscador de Itemplan** | `.filIp` | Input Text | Búsqueda por coincidencia | Filtra dinámicamente la lista lateral de obras mediante evento de entrada. |
| **Lista de Obras Pendientes** | `#contItemList .view_det` | Listview Item | Catálogo de obras pendientes de agendamiento | Muestra el código de Itemplan y la fecha del último agendamiento. |
| **Cabecera de Obra Activa** | `#titulaItemplan` | Etiqueta H6 | Metadatos de la obra activa | Presenta: `Itemplan | Subproyecto | Empresa Colaboradora`. |
| **Línea de Tiempo de Citas** | `#contItemplan` | Contenedor Visual | Historial de citas de la obra | Despliega tarjetas históricas por estado con datos de contacto, teléfonos y evidencias. |
| **Modal Agendar Cita** | `#modalAgendarCita` | Modal Dialog | Formulario `#formAddCita` | Permite programar la visita técnica inicial para la obra seleccionada. |
| **Modal Reagendar Cita** | `#modalReAgendarCita` | Modal Dialog | Formulario `#formReAddCita` | Permite reprogramar fecha y franja horaria cargando archivo de justificación. |
| **Modal Liquidar Cita** | `#modalLiquidarCita` | Modal Dialog | Formulario `#formLiquiCita` | Cierre de visita conforme; valida contacto de recepción y descripción técnica. |
| **Modal Cancelar Cita** | `#modalCancelarCita` | Modal Dialog | Formulario `#formCanCita` | Cancelación de visita con traslado obligatorio a la Bandeja de Devolución. |
| **Modal Sin Contacto** | `#modalSinContacto` | Modal Dialog | Formulario `#formAddSinContacto` | Registro de visita infructuosa; valida cupo máximo antes de devolver obra. |
| **Selector Banda Horaria** | `#selectBandaHoraria` | Dropdown Select2 | Catálogo `banda_horaria_cv` | Obligatorio; franjas horarias parametrizadas (Mañana `08-13h`, Tarde `13-18h`). |
| **Selector Motivo Reagenda** | `#selectMotivoReagenda` | Dropdown Select2 | Catálogo `agenda_cv_motivo_reagendar` | Obligatorio al reagendar; tipifica la causa operativa de reprogramación. |
| **Selector Motivo Cancela** | `#selectMotivoCancela` | Dropdown Select2 | Catálogo `agenda_cv_motivo_cancela` | Obligatorio al cancelar; tipifica la causa de rechazo/devolución. |
| **Carga de Evidencia Cancela**| `#inputArchivoCancela` | Input File | Extensiones `.zip`, `.rar`, `.7z` | Obligatorio; sustento documental de la devolución del expediente. |
| **Carga de Evidencia Reagenda**| `#inputArchivoReagenda`| Input File | Extensiones `.zip`, `.rar`, `.7z` | Obligatorio; sustento documental del aplazamiento de la visita. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario caducada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo y redirección a login | `"Su sesion expiro, porfavor vuelva a logearse."` |
| **Obra ya se encuentra en Bandeja de Devolución** | `MSG-FIJ-048A` | `VAL_EXISTS_ON_DEV` | Gestión CV / Operaciones | Rechazo de nuevo agendamiento | `"El itemplan se encuentra en la Bandeja de Devolucion"` |
| **Obra ya tiene una cita activa pendiente** | `MSG-FIJ-048B` | `VAL_CITA_PENDING` | Gestión CV / Agendamiento | Bloqueo de duplicidad de cita | `"El itemplan ya cuenta con una cita pendiente de atencion."` |
| **Itemplan inexistente o inválido** | `MSG-FIJ-001` | `VAL_ITEM_NOT_FOUND` | Calidad de Datos / Maestro | Alerta visual de consistencia | `"Itemplan invalido o no existe valide bien la informacion."` |
| **Intento de registrar sin contacto sin Orden de Compra** | `MSG-FIJ-048C` | `VAL_NO_OC` | Control Presupuestal / SAP | Bloqueo transaccional | `"La obra no cuenta con una Orden de Compra!."` |
| **Falta adjuntar archivo de evidencia en cancelación** | `MSG-FIJ-048D` | `FILES_EMPTY` | Auditoría de Campo / EECC | Validación bloqueante de archivo | `"Hubo un error al recibir la evidencia!!"` |
| **Fallo al crear directorio de almacenamiento local** | `MSG-FIJ-048E` | `ERR_STORAGE_DIRECTORY` | Soporte TI / Infraestructura | Error interno de storage | `"Hubo un error al crear la carpeta evidencia_agenda_cv!!"` |
| **Fallo en persistencia transaccional de nueva cita** | `MSG-FIJ-048F` | `ERR_DB_INSERT` | Base de Datos / DBA | Reversión atómica | `"No se pudo generar la cita, refresque la pantalla y vuelva a intentarlo."` |
| **Fallo al actualizar registro en reagendamiento** | `MSG-FIJ-048G` | `ERR_DB_UPDATE` | Base de Datos / DBA | Reversión atómica | `"No se logro reagendar la cita, refresque y vuelva a intentarlo."` |
| **Identificador de cita no encontrado en liquidación** | `MSG-FIJ-048H` | `VAL_CITA_NOT_FOUND` | Integridad Operativa / Citas | Rechazo de transacción | `"Hubo un error al traer la informacion de la cita."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso al calendario y a las acciones transaccionales exige posesión del Permiso DB `321` (`Agenda CV`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda acción de agendamiento, reprogramación o liquidación asocia de forma inmutable el identificador de usuario (`usuario_registro` / `usuario_ultimo_estado`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Las obras a agendar deben existir en `planobra` y pertenecer estrictamente al proyecto `21 - CABLEADO DE EDIFICIOS (CV)`.
* **`RN-FIJ-016` (Programación, Re-Agendamiento y Cascada de Citas Técnicas CV):**
  1. No se admite más de una cita en estado pendiente (`1` o `5`) por obra.
  2. El reagendamiento y la cancelación exigen la carga de un sustento digital en formato comprimido (`.zip` / `.rar`).
  3. La liquidación conforme de obras del nuevo flujo (`subproyectos 663, 665, 670, 671`) con OC atendida transiciona automáticamente el Itemplan al estado **Diseño (`2`)** y auto-adjudica las órdenes de prediseño de Fibra Óptica y Coaxial con SLA de 4 días hábiles (+1 día si se liquida después de las 13:00 horas).
  4. Al acumular la cantidad máxima parametrizada de visitas sin contacto (`config_cantidad_sin_contaco_cv`), la obra se transfiere de forma automática a la **Bandeja de Devolución**.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión Integral de Agenda, Programación de Visitas y Transición a Diseño [HU-FIJ-048]
* **Propósito Operativo:** Proveer una consola centralizada interactiva tipo Master-Detail para el agendamiento, reprogramación con evidencia digital, liquidación conforme y escalado de visitas técnicas de campo para proyectos de Crecimiento Vertical (Cableado de Edificios), gobernando la transición desatendida del Itemplan a fase de Diseño (`Parámetro de Catálogo`) con auto-adjudicación de órdenes de prediseño anclas (FO y Coaxial), o su derivación automática a la Bandeja de Devolución (`cv_bandeja_devolucion`) ante cancelaciones o exceso de visitas sin contacto.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Agendamiento / Supervisor EECC y Permiso DB 321. Código de Itemplan de Crecimiento Vertical (`Parámetro de Catálogo`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Programación Inicial:** Valida que la obra no registre citas activas (`estado IN (1, 5)`) ni figure en bandeja de devolución; persiste cita en estado `1 (PENDIENTE)` y asienta evento en `log_seguimiento_cv` (motivo 32).
  - **Reagendamiento:** Exige adjunto comprimido (.zip/.rar), actualiza la cita origen a estado `2 (REAGENDADO)` y genera una nueva cita enlazada en estado `1`.
  - **Liquidación Conforme:** Conmuta la cita a estado `4 (LIQUIDADO)` (motivo 33). Si pertenece al nuevo flujo (`subproyectos 663, 665, 670, 671`), se encuentra en `Pre Registro` y cuenta con Orden de Compra aprobada, actualiza `planobra.Parámetro de Catálogo (DISEÑO)`, calcula SLA de adjudicación (4 días base + 1 día si hora >= 13:00) y auto-adjudica las anclas de FO y Coaxial en `pre_diseno`.
  - **Cancelación y Devolución:** Exige evidencia comprimida, conmuta la cita a estado `3 (CANCELADO)` y traslada la obra a `cv_bandeja_devolucion`.
  - **Control Sin Contacto:** Valida OC, registra estado `5 (SIN_CONTACTO)` y, al alcanzar el umbral de `config_cantidad_sin_contaco_cv`, escala automáticamente a devolución.
* **Resultado y Efecto de Negocio:** Calendario de inspecciones actualizado en tiempo real, trazabilidad inmutable en bitácora, activación del ciclo de diseño de ingeniería o derivación a devolución.
* 📌 *Traza Legacy de Verificación:* Endpoints de gestión de agenda en `controllers/cf_crecimiento_vertical/C_agenda_edificios.php` y modelo `mf_crecimiento_vertical/m_agenda_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Diseño Crecimiento Vertical (`/getBandejaDisenoCv`):** Las obras liquidadas con éxito ingresan automáticamente a la cola de diseño de planos y paquetización de fibra.
2. **Bandeja de Devolución CV (`/banDevCv`):** Las obras canceladas o con intentos sin contacto agotados se visualizan en la bandeja de devoluciones para dictamen de replanteo o anulación comercial.
3. **Plataforma SIROPE / Contratistas:** La fecha acordada en la agenda define la ventana de tiempo para que la contrata asigne cuadrillas y cargue evidencias de inspección de edificio.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Programación Exitosa de Visita de Campo (Happy Path)**
  * **Dado que** un Gestor de Crecimiento Vertical autenticado con Permiso DB `321` selecciona una obra sin citas pendientes,
  * **Cuando** completa el formulario de agendamiento con fecha `2026-10-25`, Turno Mañana (`08:00 - 13:00`), contacto de conserjería y presiona *"Guardar"*,
  * **Entonces** el sistema persiste la cita en estado `1 (PENDIENTE)`, crea el registro en `log_seguimiento_cv` con motivo 32, despliega la tarjeta en el timeline y bloquea la creación de citas concurrentes para el Itemplan.

* **Escenario 2: Liquidación de Cita con Pase Automático a Diseño**
  * **Dado que** una cita se encuentra en estado `PENDIENTE` para una obra del subproyecto `663` en estado `Pre-Registro` con OC atendida,
  * **Cuando** el usuario liquida la visita ingresando los datos del contacto conforme y envía el formulario,
  * **Entonces** la cita pasa a estado `4 (LIQUIDADO)`, el Itemplan transiciona automáticamente a estado `2 (DISEÑO)`, se calculan las fechas de atención sumando el SLA correspondiente y se generan las entradas de prediseño para las anclas de red.

* **Escenario 3: Bloqueo Preventivo de Cita por Expediente en Devolución (Flujo de Excepción)**
  * **Dado que** un Itemplan ya fue cancelado previamente y figura en la Bandeja de Devolución,
  * **Cuando** un operador intenta registrar una nueva cita o un evento sin contacto,
  * **Entonces** el servidor detiene la operación y retorna la alerta `"El itemplan se encuentra en la Bandeja de Devolucion"`, evitando agendar visitas sobre obras suspendidas.

* **Escenario 4: Escalado Automático a Bandeja de Devolución por Tercer Intento Sin Contacto**
  * **Dado que** una obra acumula 2 visitas previas en estado `SIN_CONTACTO` y el umbral configurado es 3,
  * **Cuando** el gestor registra el tercer intento sin contacto,
  * **Entonces** el sistema guarda la cita con estado `5`, detecta que se alcanzó el límite (`count == cant_config`) e inserta de forma automática la obra en `cv_bandeja_devolucion`, notificando la actualización.

---
