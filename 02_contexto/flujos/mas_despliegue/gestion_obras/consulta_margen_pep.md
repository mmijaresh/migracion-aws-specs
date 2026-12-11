---
flow_id: "FLUJO-MAS-GES-CONSULTA-MARGEN-PEP"
name: "Flujo de Gestión de Obras: Consulta Financiera de Margen PEP Móvil"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-011"
  antecessor_stories:
    - "HU-MAS-ADM-002"
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getConsultaMargenPep"
  permission_db_id: 335
  module_parent_id: 54
  controller: "controllers/cf_pqt_plan_obra/C_bolsa_margen_pep_2.php"
  view: "views/vf_pqt_plan_obra/v_bolsa_margen_pep_2.php"
  module_js:
    - "public/js/js_presupuesto/jsBolsaPep.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Consulta Financiera de Margen PEP Móvil

> **Identificador:** `FLUJO-MAS-GES-CONSULTA-MARGEN-PEP`  
> **Propósito Operativo:** Consola ejecutiva de control y auditoría financiera de la disponibilidad presupuestal asignada a través de Elementos PEP (PEP1 / PEP2) de SAP para el despliegue de obras en Más Despliegue. Este flujo permite consultar en tiempo real el saldo presupuestal inicial, monto comprometido por órdenes de compra emitidas, monto ejecutado y margen remanente por cada combinación de Fase, Subproyecto y Estación técnica, alertando tempranamente sobre posibles quiebres presupuestales antes de la emisión de nuevos requerimientos.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Consulta Margen Pep* (`/getConsultaMargenPep`) | Permiso DB: `335` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer visibilidad de la capacidad presupuestal de los proyectos móviles y de infraestructura:

1. **MONITOREO DE MARGEN PEP MULTIDIMENSIONAL (`/getConsultaMargenPep`):**  
   Filtros avanzados por Fase de inversión, Proyecto, Subproyecto, Estación Base técnica y Código de Elemento PEP1.
2. **CONSOLIDACIÓN DE MONTOS FINANCIEROS SAP:**  
   - **Presupuesto Asignado:** Techo de gasto aprobado en SAP PS/MM.  
   - **Monto Comprometido:** Importe reservado por órdenes de compra en proceso o vales de reserva.  
   - **Monto Ejecutado:** Importe liquidado y certificado formalmente.  
   - **Margen Disponible:** Saldo líquido remanente para nuevas obras o adicionales.
3. **PREVENCIÓN DE RETENCIÓN DE OBRAS:**  
   Identificación inmediata de PEPs agotadas para coordinar ampliaciones presupuestales o reasignación de bolsas antes del congelamiento de las obras.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC / Finanzas | Gestor de Despliegue (TDP) | Supervisor Técnico (TDP) | SAP ERP (Módulo PS / MM) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de Márgenes PEP** | **A / R** | **A / R** | C | **S** (Saldos Oficiales) |
| **2. Análisis de Disponibilidad** | **A / R** | C | I | - |
| **3. Coordinación de Ampliaciones** | **A / R** | C | I | **R** (Ajuste en SAP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Consulta Financiera (DB 335)"]
        start_node(["🟢 Inicio: Acceso a Consulta Margen PEP"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 335?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola de Margen PEP Móvil"]
        load_view --> select_filters["🔍 Seleccionar Filtros: Fase, Subproyecto, Estación, PEP1"]
        select_filters --> execute_query["👆 Invocar Consulta de Saldos"]
        execute_query --> render_table["📊 Desplegar Grilla de Márgenes PEP"]
    end

    subgraph S2 ["2. Análisis de Capacidad y Alerta de Quiebre"]
        render_table --> eval_saldo{"❓ ¿Margen Disponible > 0?"}
        eval_saldo -- "Sí: Saldo Suficiente" --> state_ok["🟢 Estado: Óptimo para Emitir Nuevas Obras"]
        eval_saldo -- "No: Saldo Agotado / Negativo" --> state_alert["🔴 Alerta de Quiebre: PEP sin disponibilidad"]
        state_alert --> notify_finanzas["📢 Notificar a GETEC / Finanzas para Ampliación"]
    end

    state_ok --> end_node(["🔴 Fin: Consulta Concluida"])
    notify_finanzas --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista Financiero / Gestor
    participant UI as Consola Web (/getConsultaMargenPep)
    participant Core as Backend HubLean (C_bolsa_margen_pep_2)
    participant ModelMargen as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getConsultaMargenPep
    UI->>Core: 2. GET /getConsultaMargenPep
    Core->>Core: 3. Validar sesión y permiso DB 335
    Core-->>UI: 4. Carga vista con selectores de subproyecto y fases

    Operador->>UI: 5. Selecciona Fase y Subproyecto y pulsa "Consultar"
    UI->>Core: 6. POST /getConsultaMargenPep (filtros)
    Core->>ModelMargen: 7. getMargenPepInfo(filtros)
    ModelMargen->>DB: 8. SELECT pm.pep1, pm.presupuesto, pm.monto_comprometido, pm.monto_ejecutado, pm.margen_disponible FROM pep1_margen pm ...
    DB-->>ModelMargen: 9. Dataset financiero
    Core-->>UI: 10. Despliegue de grilla con indicadores de semaforización
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getConsultaMargenPep`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Fase** | `#selectFase` | Select Dropdown | Catálogo `fase` | Opcional. Año fiscal o fase de obra. |
| **Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de proyecto. |
| **Estación** | `#selectEstacion` | Select Dropdown | Catálogo `estacion` | Opcional. Estación técnica. |
| **Elemento PEP1** | `#txtPep1` | Input Texto | Alfanumérico SAP | Opcional. Código directo de PEP. |
| **Botón Consultar** | `#btnConsultar` | Botón Primario | Texto: "Consultar" | Dispara la búsqueda de saldos. |
| **Grilla de Márgenes** | `#tblMargenPep` | Grilla Tabular | Registros de `pep1_margen` | Columnas: `PEP1`, `FASE`, `SUBPROYECTO`, `PRESUPUESTO`, `COMPROMETIDO`, `EJECUTADO`, `DISPONIBLE`, `ESTADO`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-MARG-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| No se encontraron registros | `MSG-MAS-MARG-002` | Dataset vacío | FINANZAS / CONTROL | Mensaje informativo | "No existen registros de margen PEP para los criterios seleccionados." |
| Error en consulta de saldos | `MSG-MAS-MARG-003` | Error en consulta SQL | ARQUITECTURA / DB | Notificación técnica | "Hubo un error al recuperar la información presupuestal." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda obra debe imputar sobre una PEP con margen disponible positivo.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** El cálculo de margen respeta la tipología contable de la PEP.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La emisión de órdenes de compra está condicionada a la disponibilidad de saldo en la PEP.
* **`RN-GLO-001` (Auditoría Inmutable):** Las lecturas y consultas de márgenes son auditadas.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `335`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Visibilidad Ejecutiva de Techos Presupuestales:** Auditoría de disponibilidad por PEP.
* **Capacidad 2: Semaforización de Riesgo de Quiebre:** Detección de PEPs con saldo comprometido al 100%.
* **Capacidad 3: Filtro Multidimensional para Planificación:** Enfoque por fase, estación y subproyecto.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Consulta Exitosa de Margen PEP:**
  * **Dado que** un usuario con permiso 335 ingresa a `/getConsultaMargenPep` y selecciona un Subproyecto,
  * **Cuando** hace clic en "Consultar",
  * **Entonces** el sistema despliega la lista de PEPs asociadas con presupuesto asignado, ejecutado y saldo disponible actualizado.

* **Escenario 2: Alerta Visual por Margen Agotado:**
  * **Dado que** una PEP consultada tiene saldo disponible menor o igual a cero,
  * **Cuando** se visualiza la grilla,
  * **Entonces** la fila se destaca con semáforo rojo indicando condición de quiebre presupuestal.
