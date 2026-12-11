---
flow_id: "FLUJO-MAS-GES-PO-RECHAZADAS"
name: "Flujo de Gestión de Obras: Bandeja de PO Rechazadas"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-007"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "bandejaRechazados"
  permission_db_id: 103
  module_parent_id: 54
  controller: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php"
  view: "views/vf_plantaInterna/V_bandeja_rechazadas.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-002"
  - "RN-MAS-005"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Bandeja de PO Rechazadas

> **Identificador:** `FLUJO-MAS-GES-PO-RECHAZADAS`  
> **Propósito Operativo:** Administrar la consola de auditoría, seguimiento y resolución de órdenes de compra (PO / PTR) de mano de obra y materiales que han sido formalmente rechazadas u observadas durante las etapas de cotización técnica, certificación o validación de liquidación en Más Despliegue. Este flujo permite tanto al gestor de Telefónica como a la Empresa Colaboradora (EECC) identificar las causas específicas de rechazo, analizar los comentarios de los evaluadores y gestionar las acciones correctivas pertinentes (subsanación y reenvío o anulación definitiva).  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Bandeja PO Rechazadas* (`/bandejaRechazados`) | Permiso DB: `103` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Evitar el estancamiento de expedientes y transparentar las causales de rechazo en el ciclo de vida de las obras:

1. **CONSULTA MULTICRITERIO DE POS RECHAZADAS (`/bandejaRechazados`, `/filtrarTablaRechazadas`):**  
   Filtros dinámicos por Código de PO / PTR, Itemplan, Subproyecto, Empresa Colaboradora, Zonal territorial y Rango de fechas de rechazo.
2. **AUDITORÍA DE CAUSALES Y MOTIVOS DE RECHAZO:**  
   Visualización de los motivos tipificados (inconsistencia de metrados, precios no contractuales, falta de sustento técnico o evidencias no conformes) y comentarios libres registrados por el supervisor técnico.
3. **ENLACE A REFORMULACIÓN O ANULACIÓN:**  
   Provisión de acciones operativas para habilitar la corrección por parte de la contrata o canalizar la anulación de la PO en los módulos correspondientes.
4. **TRAZABILIDAD DE CICLO DE VIDA:**  
   Seguimiento del historial de rechazos en `log_planobra` y `ptr_planta_interna` para métricas de calidad de la contrata.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Supervisor Técnico (TDP) | Gestor de Despliegue (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Monitoreo de Rechazos** | C | **A / R** | **R** (Revisa Causales) | **S** (Grilla Paginada) |
| **2. Análisis de Motivos y Comentarios** | **A** (Emite Motivo) | C | **R** (Analiza Observaciones) | **S** (Modal Motivos) |
| **3. Subsanación o Reenvío de PO** | **A** (Revalúa) | C | **R** (Corrige y Reenvía) | **R** (Transición Estado) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtro de POs Rechazadas"]
        start_node(["🟢 Inicio: Acceso a Bandeja PO Rechazadas"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de POs Rechazadas"]
        load_console --> apply_filters["🔍 Filtrar por Itemplan, PO/PTR, Subproyecto, EECC, Zonal"]
        apply_filters --> submit_search["👆 Invocar filtrarTablaRechazadas"]
        submit_search --> render_grid["📊 Desplegar Grilla de POs Rechazadas"]
    end

    subgraph S2 ["2. Auditoría de Motivos de Rechazo"]
        render_grid --> select_po["👆 Clic en Fila: Ver Detalle y Motivo de Rechazo"]
        select_po --> show_reason_modal["📋 Modal: Mostrar Motivo Formal, Observaciones y Evaluador"]
        show_reason_modal --> decide_action{"❓ ¿Decisión de la Contrata / Gestor?"}
        
        decide_action -- "Subsanar y Corregir" --> route_edit["🔄 Redirigir a Edición de PO / Nueva Cotización"]
        decide_action -- "Aceptar Anulación" --> route_cancel["❌ Proceder a Cancelación de la PO"]
    end

    route_edit --> end_node(["🔴 Fin: Acción Enrutada"])
    route_cancel --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor / Contrata
    participant UI as Consola Web (/bandejaRechazados)
    participant Core as Backend HubLean (C_bandeja_rechazadas)
    participant ModelPI as m_bandeja_rechazadas
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /bandejaRechazados
    UI->>Core: 2. GET /bandejaRechazados
    Core->>Core: 3. Validar sesión y permisos territoriales
    Core-->>UI: 4. Carga vista con filtros y grilla inicial

    Operador->>UI: 5. Aplica filtros y pulsa Filtrar
    UI->>Core: 6. POST /filtrarTablaRechazadas (filtros)
    Core->>ModelPI: 7. getBandejaRechazadas(filtros)
    ModelPI->>DB: 8. SELECT p.*, po.itemplan, sp.subProyectoDesc, ec.empresaColabDesc FROM ptr_planta_interna p ... WHERE p.estado = 'RECHAZADO'
    DB-->>ModelPI: 9. Dataset de POs rechazadas
    Core-->>UI: 10. Renderiza grilla con información de rechazo

    Operador->>UI: 11. Clic en "Ver Motivo de Rechazo"
    UI-->>Operador: 12. Modal con causales tipificadas y comentarios del supervisor
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/bandejaRechazados`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Filtro Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda exacta de obra. |
| **Filtro PO / PTR** | `#txtPtr` | Input Texto | Alfanumérico | Opcional. Código de orden de compra. |
| **Filtro Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de proyecto. |
| **Filtro EECC** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contratista asignada. |
| **Filtro Zonal** | `#selectZonal` | Select Dropdown | Catálogo `zonal` | Opcional. Demarcación geográfica. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Primario | Texto: "Filtrar" | Recarga la grilla según criterios. |
| **Grilla de Rechazos** | `#tblRechazadas` | Grilla Tabular | Registros de `ptr_planta_interna` | Columnas: `ITEMPLAN`, `PTR / PO`, `SUBPROYECTO`, `EECC`, `ZONAL`, `COSTO MO`, `MOTIVO RECHAZO`, `FECHA RECHAZO`, `ACCIÓN`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-RECH-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| No se encontraron registros | `MSG-MAS-RECH-002` | Dataset vacío | GESTIÓN DE OBRAS | Mensaje informativo | "No se encontraron POs rechazadas para los filtros aplicados." |
| Error en consulta de datos | `MSG-MAS-RECH-003` | Error en consulta SQL | ARQUITECTURA / DB | Notificación de error | "Hubo un problema al recuperar los registros de POs rechazadas." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda PO rechazada permanece asociada a su Itemplan para fines de auditoría.
* **`RN-MAS-002` (Rechazo de Cotización):** El rechazo en cotización exige la justificación explícita del evaluador.
* **`RN-MAS-005` (Rechazo de Liquidación):** La no conformidad en campo bloquea el pago a la contrata hasta su subsanación.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro inalterable del historial de rechazos en la bitácora.
* **`RN-GLO-002` (RBAC):** Visibilidad filtrada por la EECC de la sesión cuando opera la contrata.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta Focalizada de POs Observadas:** Detección oportuna de cuellos de botella en obras.
* **Capacidad 2: Transparencia en Motivos y Comentarios:** Acceso inmediato a las causales de rechazo.
* **Capacidad 3: Enrutamiento para Subsanación:** Facilidades de navegación para corregir el expediente.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Visualización Exitosa de Observaciones de Rechazo:**
  * **Dado que** una contrata ingresa a `/bandejaRechazados` y filtra por sus obras,
  * **Cuando** pulsa sobre el motivo de una PO rechazada,
  * **Entonces** el sistema despliega el detalle completo con la causal tipificada, los comentarios del supervisor técnico y la fecha exacta del rechazo.

* **Escenario 2: Filtrado Específico por Itemplan:**
  * **Dado que** el operador ingresa un código de Itemplan particular,
  * **Cuando** hace clic en "Filtrar",
  * **Entonces** la grilla muestra exclusivamente las POs rechazadas asociadas a dicha obra.
