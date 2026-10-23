---
flow_id: "FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES"
name: "Flujo Administrativo: Presupuesto - PEP Disponibles SAP WBS"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-076"
    - "HU-MAS-077"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-049"
legacy_trace:
  route: "mPepOrigen"
  permission_db_id: 319
  controller: "controllers/cf_presupuesto/C_pep_sap.php"
  view: "views/vf_presupuesto/v_pep_sap.php"
  module_js:
    - "https://www.w3schools.com/lib/w3.js"
    - "public/js/js_presupuesto/jsPep.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - PEP Disponibles SAP WBS

> **Identificador:** `FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES`  
> **Propósito Operativo:** Monitorear y consultar en tiempo real el inventario de elementos PEP 1 y estructuras WBS sincronizadas desde el módulo Project System (PS) de SAP ERP para los proyectos de Más Despliegue. Este flujo permite al analista financiero y al gestor de despliegue auditar el origen, situación, montos iniciales y montos temporales de cada elemento PEP disponible antes de su vinculación a bolsas de inversión o matrices de grafos.  
> **Ruta Legacy de Acceso:** `/mPepOrigen` (Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermana: `/ajaxPepOrigenBusqueda`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer una ventana de visibilidad sobre los elementos PEP originados en SAP WBS para verificar su existencia, estado financiero y disponibilidad antes de ser asignados a bolsas de inversión CAPEX:

1. **CONSULTA DE PEPs ORIGEN (`/mPepOrigen`):**
   * Grilla interactiva de elementos PEP sincronizados con campos clave: Origen presupuestal, Código PEP 1, Monto Inicial, Monto Temporal y Situación operativa.
2. **BÚSQUEDA DINÁMICA ASÍNCRONA (`/ajaxPepOrigenBusqueda`):**
   * Filtrado en tiempo real por cadena de búsqueda sobre el identificador PEP para agilizar la localización de bolsas de inversión.
3. **PARAMETRIZACIÓN OPERATIVA DE EVENTOS Y CUENTAS OPEX:**
   * Soporte secundario para la parametrización de CECOs, Cuentas, Áreas Funcionales y montos presupuestados vinculados a eventos operativos.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor Integratel (Despliegue) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) | SAP ERP (Módulo PS / WBS) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de PEPs Disponibles SAP** | **A / R** | **A / R** | **S** (Consume Servicios WBS) | **R** (SSOT WBS / PS) |
| **2. Búsqueda y Validación de PEP** | **A / R** | C | **R** (Ejecuta Filtro Ajax) | I |
| **3. Vinculación a Bolsas CAPEX** | C | **A / R** | **R** (Habilita en Bolsa PEP) | I |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a PEP Disponibles"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de PEPs Disponibles SAP"]
    end

    subgraph S2 ["2. Búsqueda y Consulta de Elementos WBS"]
        load_console --> user_action{"❓ ¿Acción de Búsqueda?"}
        user_action -- "Ingresar Código PEP" --> input_search["🔍 Digitar Código PEP en Input de Búsqueda"]
        input_search --> submit_ajax["👆 Disparar ajaxPepOrigenBusqueda"]
        submit_ajax --> query_db["⚙️ Consultar Dataset en Base de Datos / Servicios SAP"]
        query_db --> reload_table["🔄 Actualizar Grilla data-table con Coincidencias"]
    end

    reload_table --> end_node(["🔴 Fin: Consulta Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant UI as Consola Web (/mPepOrigen)
    participant Core as Backend HubLean (C_pep_sap)
    participant ModelPep as Origen_pep / M_pep_sap
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Carga y Consulta de PEPs Disponibles
    Operador->>UI: 1. Accede a /mPepOrigen
    UI->>Core: 2. GET /mPepOrigen
    Core->>Core: 3. Validar sesión activa
    Core->>ModelPep: 4. get_tabla_origen_pep()
    ModelPep->>DB: 5. SELECT origen, pep1, monto_inicial, monto_temporal, situacion FROM sap_detalle
    DB-->>ModelPep: 6. Dataset de elementos PEP disponibles
    ModelPep-->>Core: 7. Array estructurado
    Core-->>UI: 8. Renderiza vista v_pep_sap con grilla data-table
    Operador->>UI: 9. Filtra por código PEP
    UI->>Core: 10. POST /ajaxPepOrigenBusqueda (pep)
    Core->>ModelPep: 11. consulta_pep(pep)
    ModelPep-->>Core: 12. Filas coincidentes
    Core-->>UI: 13. Actualiza cuerpo de grilla asíncronamente
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/mPepOrigen`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Buscador de PEP** | `#inputBuscadorPep` | Input Búsqueda | Alfanumérico WBS | Dispara búsqueda en cliente o asíncrona mediante `/ajaxPepOrigenBusqueda`. |
| **Grilla de PEPs Origen** | `#data-table` | Grilla Tabular | Registros de `sap_detalle` | Despliega columnas: `ORIGEN`, `PEP1`, `MONTO INICIAL`, `MONTO TEMPORAL`, `SITUACION`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al consultar | `MSG-MAS-POR-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Falla al recuperar tabla origen PEP | `MSG-MAS-POR-002` | Error SQL en `origen_pep` | SISTEMA / HUBLEAN | Notificación en pantalla | "Error al consultar los PEPs disponibles en el sistema." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX vs CAPEX):** Los PEPs visualizados corresponden a la estructura de inversión WBS de SAP PS.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** Un PEP debe encontrarse en situación activa y con disponibilidad para poder asociarse a una bolsa PEP en `/getBoPep`.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal):** Audita que el monto inicial y temporal del PEP respalden las necesidades de los subproyectos asignados.
* **`RN-GLO-001` y `RN-GLO-002`:** Trazabilidad inmutable de consultas y acceso seguro mediante roles autorizados.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta y Filtrado de PEPs Origen SAP:** Inspección de elementos WBS activos y sus montos registrados.
* **Capacidad 2: Búsqueda Asíncrona de Disponibilidad:** Localización inmediata de elementos PEP para su posterior parametrización.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Consulta Exitosa de PEP Disponible:**
  * **Dado que** un gestor de despliegue accede a `/mPepOrigen`,
  * **Cuando** ingresa un código PEP válido en el buscador,
  * **Entonces** el sistema despliega el registro con su monto inicial, monto temporal y estado de situación reportado por SAP ERP.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta y Filtrado de PEPs Origen SAP** | `HU-MAS-076` | Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS | `presupuesto` | Consulta y Visualización / Monitoreo | `04_borradores/HU-MAS-076/` (`Draft`) |
| **Capacidad 2: Búsqueda Asíncrona de Disponibilidad** | `HU-MAS-077` | Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP | `presupuesto` | Búsqueda Reactiva / Validación | `04_borradores/HU-MAS-077/` (`Draft`) |

