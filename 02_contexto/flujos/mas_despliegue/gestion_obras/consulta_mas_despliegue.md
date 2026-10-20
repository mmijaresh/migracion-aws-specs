---
flow_id: "FLUJO-MAS-GES-CONSULTA-DESPLIEGUE"
name: "Flujo de Gestión de Obras: Consola Central de Consulta + Despliegues"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-010"
  antecessor_stories:
    - "HU-MAS-GES-015"
    - "HU-MAS-GES-003"
  successor_stories:
    - "HU-MAS-GES-008"
    - "HU-MAS-FIN-001"
legacy_trace:
  route: "pqt_consulta"
  permission_db_id: 201
  module_parent_id: 54
  controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
  view: "views/vf_pqt_plan_obra/v_consulta.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-002"
  - "RN-MAS-004"
  - "RN-MAS-006"
  - "RN-MAS-010"
  - "RN-MAS-018"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Consola Central de Consulta + Despliegues

> **Identificador:** `FLUJO-MAS-GES-CONSULTA-DESPLIEGUE`  
> **Propósito Operativo:** Consola maestra y centro de control unificado para el seguimiento, gobernanza y gestión integral del ciclo de vida de todas las obras activas, concluidas o paralizadas en Más Despliegue. Este flujo provee un motor de búsqueda avanzada multicriterio, visualización de progreso operativo por hitos, inspección de órdenes de compra (PO) de mano de obra y materiales, gestión de paralizaciones y reanudaciones con tipificación de motivos, edición controlada de partidas de PO, auditoría de licencias/compromisos ambientales y despliegue de bitácora transaccional inmutable.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Consulta + Despliegues* (`/pqt_consulta`) | Permiso DB: `201` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la herramienta nuclear de visibilidad y control operativo para gestores de Telefónica y contratistas:

1. **MOTOR DE BÚSQUEDA AVANZADA MULTICRITERIO (`/pqt_consulta`, `/pqt_getDataTableItem`):**  
   Filtros combinables por: Proyecto, Subproyecto, Itemplan, Indicador, Nombre de Obra, Empresa Colaboradora, Zonal, Central/Nodo, Fase, Estado del Plan (`PRE-REGISTRO`, `EN APROBACIÓN`, `EN OBRA`, `PRE-LIQUIDADO`, `TERMINADO`, etc.) y rango de fechas.
2. **MONITOREO DE PROGRESO Y LÍNEA DE TIEMPO (`/pqt_getProgresoItemPlan`):**  
   Despliegue visual del avance porcentual, hitos de ingeniería, licencias, despliegue físico y certificación.
3. **GESTIÓN DE PARALIZACIONES Y REANUDACIONES:**  
   - Paralización de obra (`/pqt_detenerItemplan`) requiriendo motivo formal (`motivo`) y justificación.  
   - Reanudación de obra (`/pqt_reanudarItemplan`) registrando reactivación del cronograma.
4. **INSPECCIÓN Y EDICIÓN CONTROLADA DE PO MO (`/getDetallePoEdit`, `/actualizarPo`):**  
   Ajuste de cantidades de partidas en órdenes de compra de mano de obra cuando aplican modificaciones de alcance autorizadas bajo `RN-MAS-006`.
5. **GOBIERNO DOCUMENTAL, AMBIENTAL Y LICENCIAS:**  
   Consulta de expedientes de licencias municipales, compromisos ambientales y bitácora de órdenes de compra en SAP (`/openModalLogOc`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Despliegue (TDP) | Supervisor Técnico (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core | Repositorio AWS S3 |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Monitoreo General** | **A / R** | **A / R** | **R** (Consulta Obras) | **S** (Motor de Filtro) | - |
| **2. Paralización / Reanudación** | **A / R** | **A / R** | I | **R** (Transición Estado) | - |
| **3. Edición de PO de Mano de Obra**| **A / R** | C | **R** (Propone Cambios) | **R** (Aplica Edición) | - |
| **4. Auditoría de Log e Hitos** | **A / R** | C | I | **S** (Línea de Tiempo) | **S** (Archivos / Fotos) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Consola de Filtros y Búsqueda Maestra"]
        start_node(["🟢 Inicio: Acceso a Consulta + Despliegues"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola Maestra de Búsqueda"]
        load_console --> apply_filters["🔍 Filtrar: Proyecto, Subproyecto, Itemplan, EECC, Estado"]
        apply_filters --> submit_query["👆 Invocar pqt_getDataTableItem"]
        submit_query --> render_table["📊 Desplegar Grilla Maestra de Obras"]
    end

    subgraph S2 ["2. Operaciones sobre el Expediente de Obra"]
        render_table --> user_action{"❓ ¿Acción Seleccionada en Fila?"}
        
        user_action -- "Ver Progreso" --> open_progress["📈 Mostrar Línea de Tiempo de Avance (pqt_getProgresoItemPlan)"]
        user_action -- "Ver Log Auditoría" --> open_logs["📋 Modal Bitácora: Historial de Estados (pqt_mostrarLogIPConsulta)"]
        
        user_action -- "Paralizar Obra" --> modal_paraliza["⚠️ Modal Paralización: Seleccionar Motivo y Sustento"]
        modal_paraliza --> submit_detener["👆 Confirmar Paralización (pqt_detenerItemplan)"]
        
        user_action -- "Reanudar Obra" --> modal_reanuda["▶️ Modal Reanudación: Ingresar Comentarios"]
        modal_reanuda --> submit_reanudar["👆 Confirmar Reanudación (pqt_reanudarItemplan)"]

        user_action -- "Editar PO MO" --> open_po_edit["📝 Modal Edición PO: Modificar Cantidades de Partidas"]
        open_po_edit --> submit_po_update["👆 Confirmar Actualización de PO (actualizarPo)"]
    end

    subgraph S3 ["3. Persistencia y Transiciones"]
        submit_detener --> upd_paraliza["⚙️ UPDATE planobra: SET flg_paralizado = 1 e INSERT paralizacion"]
        submit_reanudar --> upd_reanuda["⚙️ UPDATE planobra: SET flg_paralizado = 0 e INSERT log"]
        submit_po_update --> upd_po_mo["⚙️ UPDATE planobra_po_detalle_edit y recalcular costo"]
        
        upd_paraliza --> refresh_grid["🔄 Refrescar Grilla"]
        upd_reanuda --> refresh_grid
        upd_po_mo --> refresh_grid
        refresh_grid --> end_node(["🔴 Fin: Operación Concluida"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Despliegue
    participant UI as Consola Web (/pqt_consulta)
    participant Core as Backend HubLean (C_consulta)
    participant ModelCons as m_pqt_consulta
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /pqt_consulta y aplica filtros
    UI->>Core: 2. POST /pqt_getDataTableItem (filtrosPayload)
    Core->>ModelCons: 3. getBandejaConsultaPqt(filtros)
    ModelCons->>DB: 4. SELECT po.*, ep.estadoPlanDesc, ec.empresaColabDesc FROM planobra po ...
    DB-->>ModelCons: 5. Dataset de obras
    Core-->>UI: 6. Dataset JSON con grilla data-table enriquecida

    alt Paralización de Obra
        Operador->>UI: 7. Clic en "Paralizar", ingresa motivo y envía
        UI->>Core: 8. POST /pqt_detenerItemplan (itemplan, idMotivo, comentario)
        Core->>DB: 9. BEGIN TRANSACTION
        Core->>ModelUtils: 10. paralizarItemplan(itemplan, idMotivo, comentario, idUsuario)
        ModelUtils->>DB: 11. UPDATE planobra SET flg_paralizado = 1 WHERE itemplan = ?
        ModelUtils->>DB: 12. INSERT INTO paralizacion VALUES (...)
        Core->>DB: 13. COMMIT
        Core-->>UI: 14. JSON { error: 0, msj: "Obra paralizada exitosamente" }
    else Consulta de Log Inmutable
        Operador->>UI: 15. Clic en "Ver Log de Obra"
        UI->>Core: 16. POST /pqt_mostrarLogIPConsulta (itemplan)
        Core->>ModelUtils: 17. getAllDataLogPlanobra(itemplan)
        ModelUtils->>DB: 18. SELECT * FROM log_planobra WHERE itemplan = ? ORDER BY fecha_registro DESC
        DB-->>ModelUtils: 19. Trazabilidad completa
        Core-->>UI: 20. Modal con historial detallado de estados y actores
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/pqt_consulta`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de proyecto. |
| **Empresa Colaboradora** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contratista asignada. |
| **Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda directa. |
| **Estado del Plan** | `#selectEstadoPlan` | Select Dropdown | Catálogo `estadoplan` | Filtra por etapa del ciclo de vida. |
| **Zonal / Región** | `#selectZonal` | Select Dropdown | Catálogo `zonal` | Opcional. Demarcación territorial. |
| **Botón Buscar** | `#btnBuscar` | Botón Primario | Texto: "Buscar" | Invoca `/pqt_getDataTableItem`. |
| **Grilla Maestra** | `#tblMaestraConsulta` | Grilla Tabular | Dataset de `planobra` | Columnas: `ITEMPLAN`, `NOMBRE OBRA`, `SUBPROYECTO`, `EECC`, `ESTADO`, `INDICADOR`, `COSTO MO`, `AVANCE`, `ACCIONES`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-CORE-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Parámetros insuficientes de búsqueda | `MSG-MAS-CORE-002` | Filtros no provistos | GESTIÓN DE OBRAS | Advertencia | "Debe ingresar al menos un criterio de búsqueda para consultar." |
| Motivo de paralización vacío | `MSG-MAS-CORE-003` | `empty($selectMotivo)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar un motivo formal para paralizar la obra." |
| Intento de reanudar obra no paralizada | `MSG-MAS-CORE-004` | `flg_paralizado == 0` | GESTIÓN DE OBRAS | Alerta en validación | "La obra indicada no se encuentra en estado de paralización." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda obra consultada refleja fielmente su estado y costo registrado.
* **`RN-MAS-006` (Edición de Orden de Compra):** La edición de partidas en la PO MO requiere recalcular el costo total de la obra.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** La consola discrimina el comportamiento presupuestal según la tipología del subproyecto.
* **`RN-MAS-018` (Unicidad de PO de MO Activa):** Solo una orden de compra de mano de obra puede estar en proceso activo de edición o validación.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda paralización, reanudación o edición genera traza en `log_planobra`.
* **`RN-GLO-002` (RBAC):** Visibilidad contextual según rol y permisos geográficos.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta 360° de Obras de Despliegue:** Consola integrada con grilla de alta performance.
* **Capacidad 2: Gestión de Eventos Operativos (Paralización/Reanudación):** Registro de incidencias con trazabilidad.
* **Capacidad 3: Edición Controlada de PO MO:** Ajuste contractual de cantidades con recálculo financiero.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Paralización Exitosa de Obra:**
  * **Dado que** un gestor selecciona una obra activa en `/pqt_consulta`,
  * **Cuando** selecciona la acción "Paralizar", indica el motivo "Permisos Municipales" y confirma,
  * **Entonces** el sistema actualiza `planobra.flg_paralizado = 1`, inserta el registro en `paralizacion` y cambia el estado visual de la obra.

* **Escenario 2: Reanudación de Obra Paralizada:**
  * **Dado que** una obra se encuentra paralizada,
  * **Cuando** el usuario pulsa "Reanudar Obra", ingresa la justificación y confirma,
  * **Entonces** el sistema restablece `planobra.flg_paralizado = 0`, reactiva su estado operativo y registra el log.
