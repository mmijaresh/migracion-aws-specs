---
flow_id: "FL-FIJ-RT-BANDEJADEVOLUCIONCV"
name: "Bandeja de Devolución de Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 324
permission_parent_id: 233
module_id: 2
route: "/banDevCv"
legacy_controller: "cf_crecimiento_vertical/C_bandeja_devolucion_cv"
legacy_view: "vf_crecimiento_vertical/v_bandeja_devolucion_cv"
legacy_model: "mf_crecimiento_vertical/m_bandeja_devolucion_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-050"
participants:
  - "GESTOR DE OBRA CV (ID: 92)"
  - "SUPERVISOR DE CAMPO EECC (ID: 91)"
  - "VALIDADOR TÉCNICO PQT (ID: 51)"
  - "GESTOR ECONÓMICO GETEC / SAP"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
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
  route: "/banDevCv"
  controller: "{'name': 'C_bandeja_devolucion_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_bandeja_devolucion_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_bandeja_devolucion_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['cerrarObra', 'fechaActual', 'getTablaHojaGestion', 'index', 'reagendarCita'], 'post_inputs': ['idBanDev', 'inputContactoRe', 'inputCorreoRe', 'inputDescCancela', 'inputFechaInicioRe', 'inputTelf1Re', 'inputTelf2Re', 'itemplan', 'selectBandaHorariaRe', 'selectMotivoCancela'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['Itemplan', 'Orden Compra', 'SubProyecto', 'Nombre Proyecto', 'EECC', 'Fase', 'Estado Plan', 'ESTADO', 'SITUACION'], 'dynamic_onclick_events': [], 'dynamic_data_attributes': ['data-idBa', 'data-ip', 'data-toggle']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:31:31'}"
  method: "banDevCv"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_bandeja_devolucion_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_bandeja_devolucion_cv.php', 'encoding': 'UTF-8', 'modals': ['modalCancelarCita', 'modalReAgendarCita'], 'forms': ['formCanCita', 'formReAddCita'], 'tables': ['data-table'], 'inputs': ['btnReAgendar', 'btnSaveCan', 'inputContactoRe', 'inputCorreoRe', 'inputDescCancela', 'inputEECCRe', 'inputFechaInicioRe', 'inputNombrePlanRe', 'inputSubProyectoRe', 'inputTelf1Re', 'inputTelf2Re', 'selectBandaHorariaRe', 'selectMotivoCancela', 'selectMotivoReagenda', 'textareaComentReagenda', 'txtPep1'], 'ajax_endpoints': ['ceObraCV', 'getInfoBasicItem', 'regCitaCvDev'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_bandeja_devolucion_cv.md', 'updated_at': '2026-10-19 22:31:33'}]
---

# Bandeja de Devolución de Crecimiento Vertical (`/banDevCv`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJADEVOLUCIONCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_bandeja_devolucion_cv.php`  
> **Permiso ID:** `324` (Padre: `233`, Módulo: `2`) | **Ruta:** `/banDevCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-050`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Bandeja de Devolución de Crecimiento Vertical** (`/banDevCv`) norma el tratamiento resolutivo, auditoría y gobierno transaccional para aquellas obras de **Cableado de Edificios (Crecimiento Vertical - Proyecto 21)** que han sido devueltas o canceladas desde la agenda técnica por negativas de acceso de juntas de propietarios, predios no viables o incidencias insalvables en campo.

Permite al Gestor de Obra de Telefónica y coordinadores de empresas colaboradoras (EECC) auditar los expedientes en devolución y aplicar uno de dos cursos de acción resolutivos:
1. **Reagendar Visita:** Coordinar un nuevo contacto con la finca, registrar la reprogramación en la agenda activa y marcar la devolución como atendida.
2. **Cerrar Obra y Suspender:** Ejecutar la suspensión formal del Itemplan (`Parámetro de Catálogo`), gobernando el impacto financiero sobre las Órdenes de Compra (emisión automática de Solicitud de Anulación de OC Tipo 4 si la OC estaba atendida, o cancelación de la solicitud de creación si aún estaba pendiente).

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación con Permiso DB 324 y consulta de la bandeja con obras registradas en `cv_bandeja_devolucion` con estado pendiente (`estado = 1`).
- **Fin del Flujo:** Reagendamiento exitoso en el calendario activo (`agenda_cv_item`) o suspensión definitiva del Itemplan en `planobra` (`Parámetro de Catálogo`) con tratamiento correlativo de la Orden de Compra ante SAP ERP.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra CV [ID: 92]** | **X** | **X** | | | Evalúa las causas de devolución y decide formalmente entre reagendar o cerrar la obra. |
| **Supervisor de Campo EECC [ID: 91]** | **X** | | **X** | | Proporciona datos de contacto para nueva visita o ratifica la inviabilidad en predio. |
| **Gestor Económico GETEC / SAP** | | | | **X** | Procesa la Solicitud de Anulación de OC generada ante el cierre definitivo. |
| **HubLean Core / Orquestador** | | | | **X** | Gobierna la bifurcación transaccional de OC, muta estados de obra y bitácoras. |

### 1.4 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR CV | SUPERVISOR EECC | GETEC / SAP | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso y Consulta de Devoluciones (/banDevCv)** | **A / R** | - | - | **C** (Valida Permiso DB 324) |
| **2. Reagendamiento de Visita en Campo** | **A / R** | **C** | - | **A** (Crea cita y marca atendido) |
| **3. Cierre Definitivo de Obra y Justificación** | **A / R** | **C** | - | **A / R** (Evalúa OC y suspende obra) |
| **4. Gobierno Presupuestal de Orden de Compra** | - | - | **I** | **A / R** (Genera Solicitud Anulación Tipo 4) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** Sesión corporativa activa y concesión del `ID_PERMISO_HIJO = 324` (`Bandeja Devolucion CV`, dependiente del módulo padre `233 - C. Vertical / Módulo Paquetizado`).
2. **Estado de Devolución Activa (`RN-FIJ-001`):** La obra debe existir en la tabla `cv_bandeja_devolucion` con `estado = 1 (PENDIENTE)` para habilitar las acciones operativas en la interfaz.

### 2.2 Matriz de Transición de Acciones en Devolución
| Estado Devolución | Acción Seleccionada | Nuevo Estado Devolución | Estado Itemplan Destino | Impacto Presupuestal en Órdenes de Compra |
|:---:|:---:|:---:|:---:|:---|
| **1 (PENDIENTE)** | `1 - Reagendar` | **2 (ATENDIDO)** | Inalterado | Ninguno; rehabilita el agendamiento técnico en campo. |
| **1 (PENDIENTE)** | `2 - Cerrar Obra` | **2 (ATENDIDO)** | **6 (SUSPENDIDO)** | Genera Solicitud Anulación OC Tipo 4 (si atendida) o Cancela Solicitud (si pendiente). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola opera mediante una bandeja central con dos modalidades resolutivas mutuamente excluyentes para cada obra devuelta:

### Modalidad 1: Consulta y Auditoría de Expedientes Devueltos
1. El usuario accede a la ruta `/banDevCv`.
2. El sistema valida las credenciales y renderiza la grilla `#data-table` con las columnas: Itemplan, Nombre del Proyecto, Subproyecto, Jefatura, Empresa Colaboradora, Fecha de Devolución, Motivo de Cancelación/Devolución y Menú de Acciones.
3. Para obras con `estado = 2 (ATENDIDO)`, el menú de acciones se desactiva, mostrando badges de solo lectura con la Situación: `AGENDADO` (color azul) o `CERRADO` (color naranja).

### Modalidad 2: Reagendamiento Operativo de Visita Técnica
1. **Apertura de Formulario:** El gestor selecciona *"Agendar"*. Se despliega el modal `#modalReAgendarCita` precargando los identificadores de devolución e Itemplan.
2. **Captura de Parámetros:** El usuario define:
   - Nueva fecha de cita (`#inputFechaInicioRe`).
   - Banda horaria (`#selectBandaHorariaRe`), resolviendo dinámicamente hora de inicio y fin.
   - Datos de contacto en el edificio: Nombre (`#inputContactoRe`), Teléfonos 1 y 2 (`#inputTelf1Re`, `#inputTelf2Re`) y Correo electrónico (`#inputCorreoRe`).
3. **Persistencia Backend:**
   - Se actualiza la tabla `cv_bandeja_devolucion` con `accion = 1` (Reagendado), `estado = 2` (Atendido), fecha y usuario auditor.
   - Se inserta un nuevo registro de cita en `agenda_cv_item` con `estado = 1 (Activo)`.
4. **Respuesta en Interfaz:** El sistema refresca la grilla `#data-table` reflejando la obra como Atendida con Situación `AGENDADO`.

### Modalidad 3: Cierre Definitivo de Obra y Suspensión Transaccional
1. **Apertura de Formulario de Cancelación:** El gestor selecciona *"Cerrar Obra"*. Se despliega el modal `#modalCancelarCita`.
2. **Captura de Justificación:** El usuario selecciona el motivo justificado de cancelación (`#selectMotivoCancela`) e ingresa la descripción/comentario obligatorio (`#inputDescCancela`).
3. **Gestión Transaccional Atómica Backend:**
   - **Evaluación de Solicitud OC de Creación:**
     - **Caso A (Solicitud OC Atendida - `estado = 2` con Orden de Compra asignada):**  
       El sistema genera un nuevo código de solicitud correlativo e inserta una **Solicitud de Anulación de OC (Tipo 4 - ANULACIÓN)** en `solicitud_orden_compra` en estado `1 (PENDIENTE)`, asociando el Itemplan en `itemplan_x_solicitud_oc` y registrando en `planobra`: `solicitud_oc_anula_pos = codigo_solicitud` y `estado_oc_anula_pos = 'PENDIENTE'`.
     - **Caso B (Solicitud OC Pendiente - `estado = 1`):**  
       El sistema cancela directamente la solicitud existente actualizando `solicitud_orden_compra` a `estado = 3 (CANCELADO)` con motivo *"CIERRE OBRA - BANDEJA DEVOLUCIÓN CV"*, y marca en `planobra`: `estado_sol_oc = 'CANCELADO'`.
   - **Actualización de Registro de Devolución:**  
     Se actualiza `cv_bandeja_devolucion` asignando `accion = 2` (Cerrado), `estado = 2` (Atendido), fecha y usuario responsable.
   - **Suspensión del Itemplan en `planobra`:**  
     Se actualiza el registro de la obra fijando `Parámetro de Catálogo (ID_ESTADO_SUSPENDIDO)`, guardando en `estado_ant_suspendido` el estado previo del Itemplan, registrando `descripcion = 'OBRA CERRADA - BANDEJA DE DEVOLUCIÓN'` junto a usuario y fecha de actualización.
4. **Confirmación:** Si la transacción concluye exitosamente, el sistema consolida los cambios de forma definitiva, devolviendo *"Se cerró la obra exitosamente!!"* y refrescando la grilla tabular.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Consulta y Evaluación de Obras Devueltas"]
        A["🟢 Inicio: Acceso a Bandeja (/banDevCv)"] --> B["Validar Sesión y Permiso RBAC (DB 324)"]
        B --> C["Consultar cv_bandeja_devolucion y Renderizar #data-table"]
        C --> D{"❓ ¿Estado de la Devolución?"}
        D -- "estado = 2 (ATENDIDO)" --> E["Mostrar Solo Lectura (Situación: AGENDADO / CERRADO)"]
        D -- "estado = 1 (PENDIENTE)" --> F["Habilitar Menú de Acciones (.actions__item / .zmdi-settings)"]
    end

    subgraph SUB_REAGENDA["Fase 2: Reagendamiento de Cita"]
        F --> G["Operador selecciona 'Agendar' (.reage_ci)"]
        G --> H["Abrir Modal #modalReAgendarCita"]
        H --> I["Ingresar Fecha, Banda Horaria y Datos de Contacto"]
        I --> J["Registrar nueva cita en agenda"]
        J --> K["Insertar Cita en agenda_cv_item (estado = 1)"]
        K --> L["Actualizar cv_bandeja_devolucion: estado = 2, accion = 1 (REAGENDADO)"]
        L --> M["Refrescar Grilla: Obra Re-Agendada Exitosamente"]
    end

    subgraph SUB_CIERRE["Fase 3: Cierre de Obra y Suspensión"]
        F --> N["Operador selecciona 'Cerrar Obra' (.can_ci)"]
        N --> O["Abrir Modal #modalCancelarCita"]
        O --> P["Seleccionar Motivo de Cierre e Ingresar Comentario"]
        P --> Q["Ejecutar cierre definitivo y suspensión de obra"]
        Q --> R{"❓ ¿Estado de Solicitud OC Creación?"}
        R -- "estado = 2 (ATENDIDA / Con OC)" --> S["Generar Solicitud Anulación OC Tipo 4 (PENDIENTE)"]
        R -- "estado = 1 (PENDIENTE)" --> T["Cancelar Solicitud OC Creación (estado = 3 CANCELADO)"]
        S --> U["Actualizar planobra: Parámetro de Catálogo (SUSPENDIDO)"]
        T --> U
        U --> V["Actualizar cv_bandeja_devolucion: estado = 2, accion = 2 (CERRADO)"]
        V --> W["Consolidar cambios en base de datos y confirmar éxito"]
    end

    E --> X["🔴 Fin del Proceso"]
    M --> X
    W --> X
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor CV / Supervisor Obra
    participant UI as Consola Web (/banDevCv)
    participant Ctr as Servidor de Aplicaciones HubLean
    participant DB as Repositorio Base de Datos MySQL

    Gestor->>UI: 1. Ingresa a la ruta /banDevCv
    UI->>Ctr: 2. Solicitar lista de obras devueltas
    Ctr->>DB: 3. Consultar cv_bandeja_devolucion con estado y situación
    DB-->>Ctr: 4. Retornar obras devueltas
    Ctr->>DB: 5. Consultar catálogos de bandas horarias y motivos
    DB-->>Ctr: 6. Retornar catálogos de soporte
    Ctr-->>UI: 7. Renderizar interfaz con grilla interactiva #data-table

    alt Opción A: Reagendar Cita
        Gestor->>UI: 8. Clic en "Agendar" sobre obra pendiente
        UI->>Gestor: 9. Desplegar modal #modalReAgendarCita
        Gestor->>UI: 10. Completa fecha, banda horaria, contactos y envía
        UI->>Ctr: 11. Transmitir nueva cita y actualizar devolución
        Ctr->>DB: 12. Actualizar cv_bandeja_devolucion (accion=1, estado=2)
        Ctr->>DB: 13. Insertar nueva cita en agenda_cv_item
        DB-->>Ctr: 14. Confirmar persistencia
        Ctr-->>UI: 15. Retornar grilla actualizada con situación AGENDADO
        UI-->>Gestor: 16. Actualiza tabla en pantalla
    else Opción B: Cerrar Obra y Suspender
        Gestor->>UI: 17. Clic en "Cerrar Obra" sobre obra pendiente
        UI->>Gestor: 18. Desplegar modal #modalCancelarCita
        Gestor->>UI: 19. Selecciona motivo, redacta sustento y confirma
        UI->>Ctr: 20. Solicitar cierre y suspensión de obra
        Ctr->>DB: 21. Consultar estado de solicitud de creación de OC
        alt Solicitud OC Atendida (estado == 2)
            Ctr->>DB: 22. Insertar solicitud_oc Tipo 4 (Anulación) en estado PENDIENTE
            Ctr->>DB: 23. Actualizar planobra con solicitud_oc_anula_pos
        else Solicitud OC Pendiente (estado == 1)
            Ctr->>DB: 24. Cancelar solicitud_oc existente (estado 3)
            Ctr->>DB: 25. Marcar estado_sol_oc CANCELADO en planobra
        end
        Ctr->>DB: 26. Transicionar planobra a estado SUSPENDIDO (6)
        Ctr->>DB: 27. Actualizar cv_bandeja_devolucion con accion 2 (CERRADO)
        DB-->>Ctr: 28. Consolidar anulación de OC y suspensión de obra
        Ctr-->>UI: 29. Retornar confirmación de éxito y refrescar tabla
        UI-->>Gestor: 30. Notifica confirmación y refresca grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Tabla de Devoluciones** | `#data-table` | Tabla Responsiva | Dataset de obras devueltas | Grilla de obras devueltas con paginación y ordenamiento DataTables. |
| **Menú de Acciones** | `.actions__item` | Dropdown Menu | Icono `.zmdi-settings` | Despliega opciones operativas solo si la devolución está en estado pendiente. |
| **Opción Agendar** | `.reage_ci` | Elemento Dropdown | Atributos de identificación | Abre el modal `#modalReAgendarCita` precargando ID de devolución e Itemplan. |
| **Opción Cerrar Obra** | `.can_ci` | Elemento Dropdown | Atributos de identificación | Abre el modal `#modalCancelarCita` precargando ID de devolución e Itemplan. |
| **Modal Reagendar Cita** | `#modalReAgendarCita` | Modal Dialog | Formulario `#formReAddCita` | Ventana modal para captura de fecha, horario y contacto de nueva visita. |
| **Input Fecha Nueva Cita** | `#inputFechaInicioRe` | Datepicker / Texto | Formato `YYYY-MM-DD` | Obligatorio; fecha programada para la re-inspección en campo. |
| **Selector Banda Horaria** | `#selectBandaHorariaRe` | Dropdown Select | Catálogo `banda_horaria_cv` | Obligatorio; define el intervalo horario de la cuadrilla técnica. |
| **Input Contacto de Finca** | `#inputContactoRe` | Campo de Texto | Entrada libre | Nombre del conserje, presidente de junta o administrador de edificio. |
| **Input Teléfono Primario** | `#inputTelf1Re` | Input Numérico | Validación numérica | Teléfono principal de coordinación en predio. |
| **Input Teléfono Secundario**| `#inputTelf2Re` | Input Numérico | Opcional | Teléfono alternativo de contacto. |
| **Input Correo Contacto** | `#inputCorreoRe` | Input Email | Formato email | Correo para envío de confirmación de visita técnica. |
| **Botón Guardar Reagenda** | `#btnReAgendar` | Botón Submit | Evento submit form | Dispara el registro de reprogramación de la cita. |
| **Modal Cancelar Cita/Obra**| `#modalCancelarCita` | Modal Dialog | Formulario `#formCanCita` | Ventana modal de justificación para cierre definitivo y suspensión. |
| **Selector Motivo Cierre** | `#selectMotivoCancela` | Dropdown Select | Catálogo `agenda_cv_motivo_cierre` | Obligatorio; selecciona la causa justificada del desistimiento. |
| **Área Comentario Cierre** | `#inputDescCancela` | Textarea | Entrada libre | Obligatorio; detalle explicativo del cierre para auditoría. |
| **Botón Confirmar Cierre** | `#btnSaveCan` | Botón Submit | Evento submit form | Dispara el cierre definitivo y suspensión de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión expirada en reagendamiento** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo de petición y redirección | `"Su sesion expiro, porfavor vuelva a logearse."` |
| **Sesión expirada en cierre de obra** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Reversión transaccional y redirección | `"Su sesion expiro, porfavor vuelva a logearse."` |
| **Falta identificador de devolución** | `MSG-FIJ-050A` | `VAL_DEVOLUCION_ID_EMPTY` | Calidad de Datos / UI Handler | Rechazo transaccional | `"Hubo un error al recibir la devolución"` |
| **Falta identificador de Itemplan** | `MSG-FIJ-001` | `VAL_ITEMPLAN_EMPTY` | Calidad de Datos / UI Handler | Rechazo transaccional | `"Hubo un error al recibir el itemplan"` |
| **Falta motivo de cancelación** | `MSG-FIJ-050B` | `VAL_MOTIVO_EMPTY` | Validación de Negocio / Gestor | Bloqueo de cierre | `"Hubo un error al recibir el motivo"` |
| **Falta comentario de cancelación** | `MSG-FIJ-050C` | `VAL_DESCRIPCION_EMPTY` | Validación de Negocio / Gestor | Bloqueo de cierre | `"Hubo un error al recibir el comentario"` |
| **Obra no encontrada en catálogo** | `MSG-FIJ-050D` | `VAL_ITEMPLAN_NOT_FOUND` | Integridad de Datos / Maestro | Reversión y notificación | `"No se pudo obtener información del itemplan, inténtelo de nuevo !!"` |
| **Fallo en anulación de solicitud OC**| `MSG-FIJ-050E` | `ERR_SOL_ANULACION_FAILED` | Integración SAP / ERP | Reversión transaccional | `"No se pudo generar la solicitud de anulación de Orden de Compra."` |
| **Fallo en cancelación de solicitud OC**| `MSG-FIJ-050F` | `ERR_SOL_CANCELACION_FAILED` | Integración SAP / ERP | Reversión transaccional | `"No se pudo cancelar la solicitud de creación de Orden de Compra."` |
| **Fallo en cierre de obra / suspensión**| `MSG-FIJ-050G` | `ERR_CIERRE_OBRA_FAILED` | Base de Datos / Transaccional | Reversión transaccional | `"Hubo un error al procesar el cierre y suspensión de la obra."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja `/banDevCv` y a las acciones de reprogramación y cierre exige contar con el Permiso DB `324` (`Bandeja Devolucion CV`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda acción de reagendamiento o cierre registra el identificador de usuario (`usuario_valida`, `usu_upd`, `usuario_cancela`) y la marca temporal de Lima en las entidades involucradas.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Las operaciones de la bandeja aplican exclusivamente a obras de Crecimiento Vertical registradas formalmente en `planobra` y `cv_bandeja_devolucion`.
* **`RN-FIJ-010` (Suspensión y Cierre de Obras con Tratamiento de Solicitudes OC):**
  1. Si la obra devuelta cuenta con una Solicitud de Creación de OC atendida en SAP (`soc.estado = 2`), el cierre de obra genera automáticamente una **Solicitud de Anulación de OC (Tipo 4)** en estado `PENDIENTE`, asignando la estructura contable original (PEP1, PEP2, Cesta y Posición) e indexando `solicitud_oc_anula_pos` en `planobra`.
  2. Si la solicitud de creación de OC aún está pendiente (`soc.estado = 1`), el sistema cancela de forma inmediata dicha solicitud (`estado = 3 - CANCELADO`) con motivo *"CIERRE OBRA - BANDEJA DEVOLUCIÓN CV"*.
  3. En ambos casos, el Itemplan transiciona de forma obligatoria al estado **SUSPENDIDO (`Parámetro de Catálogo`)**, preservando en auditoría el estado operativo anterior (`estado_ant_suspendido`).
* **`RN-FIJ-016` (Reagendamiento y Programación Técnica en Crecimiento Vertical):** Al reprogramar una obra devuelta, el sistema actualiza la devolución a estado Atendido (`estado = 2, accion = 1`) y crea un nuevo hito activo en `agenda_cv_item` vinculado a una banda horaria habilitada.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión Integral de Bandeja de Devoluciones CV: Reagendamiento Operativo y Cierre con Suspensión de Obra [HU-FIJ-050]
* **Propósito Operativo:** Proveer una consola centralizada interactiva para auditar y dictaminar expedientes de obras de Crecimiento Vertical devueltas por contingencias de campo o contratistas, habilitando la reprogramación técnica de citas de inspección en predio o el cierre definitivo con gobernanza presupuestal de Órdenes de Compra (emisión de Solicitud de Anulación Tipo 4 o cancelación de solicitud pendiente) y transición inmutable del Itemplan al estado Suspendido (`Parámetro de Catálogo`).
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obra / CV y Permiso DB `324`. Obra registrada en `cv_bandeja_devolucion` con estado `1 (PENDIENTE)` vinculada a un Itemplan de Crecimiento Vertical (`Parámetro de Catálogo` / `idTipoSubProyecto = 2`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Auditoría de Devoluciones:** Carga registros en `cv_bandeja_devolucion`; para registros con estado pendiente, habilita el menú de opciones (*"Agendar"* y *"Cerrar Obra"*); para registros atendidos, despliega badges de solo lectura reflejando la situación final (`AGENDADO` o `CERRADO`).
  - **Eje 2: Reagendamiento Operativo de Visita Técnica:** Captura nueva fecha, banda horaria (`banda_horaria_cv`) y datos de contacto de finca (nombre, teléfonos y correo). Actualiza la devolución a estado atendido con acción de reagendamiento y persiste la nueva cita en `agenda_cv_item` con estado activo `1`.
  - **Eje 3: Cierre Definitivo, Tratamiento Presupuestal OC y Suspensión:**
    - Ejecuta la transacción atómica de cierre y suspensión:
    - Evalúa el estado de la solicitud de creación de OC de la obra:
      * Si la solicitud está atendida (`estado = 2`): genera correlativo de solicitud, crea una Solicitud de Anulación de OC (Tipo 4) en estado `1 (PENDIENTE)` e imputa `solicitud_oc_anula_pos` en `planobra`.
      * Si la solicitud está pendiente (`estado = 1`): cancela de forma inmediata la solicitud existente fijando `estado = 3 (CANCELADO)` con causal *"CIERRE OBRA - BANDEJA DEVOLUCIÓN CV"*.
    - Actualiza `cv_bandeja_devolucion` a estado atendido con acción de cierre.
    - Actualiza `planobra` transicionando a `Parámetro de Catálogo (SUSPENDIDO)`, resguardando el estado previo en `estado_ant_suspendido`, registrando `descripcion = 'OBRA CERRADA - BANDEJA DE DEVOLUCIÓN'`, usuario y marca temporal.
* **Resultado y Efecto de Negocio:** Expediente devuelto dictaminado con trazabilidad legal y financiera completa, calendario de cuadrillas rehabilitado para visitas reprogramadas o compromisos de OC saneados y obra suspendida.
* 📌 **Traza Legacy de Verificación:** Endpoints de devolución, reagendamiento y cierre en `controllers/cf_crecimiento_vertical/C_bandeja_devolucion_cv.php`, vista `views/vf_crecimiento_vertical/v_bandeja_devolucion_cv.php` y modelo `models/mf_crecimiento_vertical/m_bandeja_devolucion_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Gestión de Órdenes de Compra (GETEC / ROBOTOC / SAP):** Las solicitudes de anulación de OC (Tipo 4) generadas pasan a la cola de atención financiera para revertir las reservas presupuestales en SAP.
2. **Consola de Agenda CV (`/agendaEdi`):** Las citas reagendadas pasan directamente al calendario de trabajo para la asignación y despacho de cuadrillas de campo.
3. **Módulo de Consulta y Trazabilidad de Itemplan (`/detalleObra`):** El cambio a estado `SUSPENDIDO (6)` bloquea la emisión de nuevos Vales de Reserva y paraliza cualquier avance de diseño u obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Reagendamiento Exitoso de Visita Técnica (Happy Path)**
  * **Dado que** un Gestor de Crecimiento Vertical con Permiso DB `324` accede a `/banDevCv` y ubica una obra devuelta en estado Pendiente,\
  * **Cuando** abre el menú de acciones, selecciona *"Agendar"*, ingresa la fecha `2026-11-05`, selecciona la banda horaria `MAÑANA`, registra los datos del conserje del edificio y envía el formulario,\
  * **Entonces** el sistema persiste la cita en `agenda_cv_item`, actualiza la devolución con acción reagendado y estado atendido, refresca la tabla desplegando la obra con Situación `AGENDADO` y deshabilita el menú de acciones para dicho registro.

* **Escenario 2: Cierre de Obra con Solicitud OC Atendida y Emisión de Solicitud de Anulación Tipo 4**
  * **Dado que** una obra devuelta cuenta con una Orden de Compra formalmente atendida en SAP (`solicitud_oc` con `estado = 2`),\
  * **Cuando** el gestor selecciona *"Cerrar Obra"*, elige el motivo *"Negativa de Junta de Propietarios"*, ingresa el sustento explicativo y confirma la acción,\
  * **Entonces** el backend genera una nueva solicitud de anulación de OC (Tipo 4) en estado Pendiente, actualiza `planobra` vinculando `solicitud_oc_anula_pos`, transiciona el Itemplan al estado `6 (SUSPENDIDO)`, actualiza la devolución con acción cerrado y emite la notificación *"Se cerró la obra exitosamente!!"*.

* **Escenario 3: Cierre de Obra con Solicitud OC Pendiente y Cancelación Directa**
  * **Dado que** una obra devuelta posee una Solicitud de Creación de OC que aún no ha sido procesada por SAP ERP (`estado = 1`),\
  * **Cuando** el gestor confirma el cierre de la obra en el modal `#modalCancelarCita`,\
  * **Entonces** el sistema actualiza la solicitud existente a `estado = 3 (CANCELADO)` con el motivo correspondiente, transiciona el Itemplan a `6 (SUSPENDIDO)` y marca la devolución como cerrada sin generar solicitud Tipo 4 redundante.

* **Escenario 4: Rechazo por Omisión de Motivo o Comentario en Cancelación (Flujo de Excepción)**
  * **Dado que** el operador intenta cerrar una obra devuelta mediante el modal `#modalCancelarCita`,\
  * **Cuando** presiona el botón de confirmación sin haber seleccionado un motivo o dejando el campo de comentario vacío,\
  * **Entonces** el sistema detiene la transacción, emite la alerta `"Hubo un error al recibir el motivo"` o `"Hubo un error al recibir el comentario"` y mantiene inalterado el estado del Itemplan.

---
