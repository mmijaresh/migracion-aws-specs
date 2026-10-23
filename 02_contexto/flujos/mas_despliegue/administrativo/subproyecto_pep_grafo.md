---
flow_id: "FLUJO-MAS-ADM-PRE-SPG"
name: "Flujo Administrativo: Presupuesto - Matriz Subproyecto, PEP y Grafo"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-078"
    - "HU-MAS-079"
  antecessor_stories:
    - "HU-MAS-ADM-049"
  successor_stories:
    - "HU-MAS-ADM-001"
legacy_trace:
  route: "mspg"
  permission_db_id: 319
  controller: "controllers/cf_mantenimiento/C_subproy_pep_grafo.php"
  view: "views/vf_mantenimiento/v_subproy_pep_grafo.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-017"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Matriz Subproyecto, PEP y Grafo

> **Identificador:** `FLUJO-MAS-ADM-PRE-SPG`  
> **Propósito Operativo:** Administrar la matriz relacional tripartita entre Subproyecto, Elemento PEP 2 y Grafo de Operación en SAP ERP para Más Despliegue. Este flujo gobierna la estructura técnica y contable que permite asociar las actividades operativas de despliegue a grafos de red en SAP PS, asegurando que las órdenes de compra emitidas sobre cada Itemplan se liquiden y contabilicen en la operación exacta del grafo correspondiente.  
> **Ruta Legacy de Acceso:** `/mspg` (Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Ruta Hermana: `/mspglite`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer la concordancia entre la estructura física de la obra (Subproyecto) y la estructura financiera y operativa en SAP (PEP 2 y Grafo de Red) en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **GESTIÓN DE LA RELACIÓN PEP 2 Y GRAFO (`tbPepGrafo`):**
   * Configuración de la asociación entre la posición secundaria de inversión (**PEP 2**) y el número de **Grafo de Operación** en SAP.
2. **MATRIZ ITEMPLAN, PEP 2 Y GRAFO (`tbItemPepGrafo`):**
   * Visualización del mapeo de obras específicas (Itemplan) asignadas a grafos para la liquidación automática de compras.
3. **PARAMETRIZACIÓN PEP 1 Y SUBPROYECTO (`tbPep1SubPro`):**
   * Vinculación de macroproyectos y subproyectos a los elementos PEP 1 por área y estación.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor Integratel (Despliegue) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) | SAP ERP (Módulo PS / WBS) |
|---|:---:|:---:|:---:|:---:|
| **1. Mapeo Subproyecto - PEP 2 - Grafo** | **A / R** | C | **R** (Valida Coherencia WBS) | I |
| **2. Enlace de Obras (Itemplan - Grafo)**| **A / R** | C | **R** (Persiste en itemplan_pep2_grafo) | I |
| **3. Liquidación Downstream en SAP** | I | C | **R** (Envía Posición y Grafo en Trama) | **R** (Liquida en Grafo SAP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Privilegios"]
        start_node(["🟢 Inicio: Acceso a Matriz Subproyecto, PEP, Grafo"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Tablas de Mapeo PEP 2, Grafos e Itemplans"]
    end

    subgraph S2 ["2. Consultas y Mapeo Estructural"]
        load_console --> view_tabs{"❓ ¿Estructura a Gestionar?"}
        view_tabs -- "PEP 2 y Grafos" --> view_pep_grafo["📋 Auditar Relación PEP 2 con Número de Grafo SAP"]
        view_tabs -- "Itemplan y Grafo" --> view_item_grafo["📋 Auditar Obras Asignadas a Grafo de Operación"]
        view_tabs -- "PEP 1 y Subproyecto" --> view_pep_subpro["📋 Auditar Estructura PEP 1 por Área y Estación"]
    end

    view_pep_grafo --> end_node(["🔴 Fin: Consulta Concluida"])
    view_item_grafo --> end_node
    view_pep_subpro --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel
    participant UI as Consola Web (/mspg)
    participant Core as Backend HubLean (C_subproy_pep_grafo)
    participant ModelSPG as m_subproy_pep_grafo
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Consulta de Matriz Tripartita
    Operador->>UI: 1. Accede a /mspg
    UI->>Core: 2. GET /mspg
    Core->>Core: 3. Validar sesión de usuario
    Core->>ModelSPG: 4. getPep2Grafos()
    ModelSPG->>DB: 5. SELECT pep2, grafo FROM pep2_grafo
    DB-->>ModelSPG: 6. Dataset de asociaciones PEP 2 - Grafo
    Core->>ModelSPG: 7. getItemplanPep2Grafo()
    ModelSPG->>DB: 8. SELECT itemplan, pep2, grafo FROM itemplan_pep2_grafo
    DB-->>ModelSPG: 9. Dataset de obras asignadas
    Core-->>UI: 10. Renderiza vista v_subproy_pep_grafo con tablas estructuradas
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles y Tablas de la Consola Principal (`/mspg`)
| Componente UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Tabla PEP Grafo** | `#tbPepGrafo` | Grilla Tabular | Registros de `pep2_grafo` | Despliega columnas: `PEP 2`, `GRAFO SAP`. |
| **Tabla Itemplan Grafo** | `#tbItemPepGrafo` | Grilla Tabular | Registros de `itemplan_pep2_grafo` | Mapeo de Itemplans a su grafo de liquidación. |
| **Tabla PEP 1 Subproyecto**| `#tbPep1SubPro` | Grilla Tabular | Registros de `pep1_subpro` | Columnas: `SUBPROYECTO`, `ESTACION`, `AREA`, `PEP 1`, `FASE`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al acceder | `MSG-MAS-SPG-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Falla al cargar matriz PEP-Grafo | `MSG-MAS-SPG-002` | Error SQL en `m_subproy_pep_grafo` | SISTEMA / HUBLEAN | Notificación de error | "Error al consultar la matriz de Subproyectos, PEPs y Grafos." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX vs CAPEX):** Aplica a obras CAPEX que operan bajo estructuras de grafos en SAP PS.
* **`RN-MAS-017` (Mapeo Estructural Subproyecto, PEP y Grafo):** Todo subproyecto configurado debe contar con correspondencia a un PEP 2 y Grafo de Operación válido para permitir la generación automática de solicitudes de compra.
* **`RN-GLO-001` y `RN-GLO-002`:** Auditoría inmutable de cambios y control de acceso RBAC.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Mantenimiento de Relación PEP 2 - Grafo:** Asociación de posiciones WBS a números de grafo SAP.
* **Capacidad 2: Supervisión de Asignación por Itemplan:** Control de imputaciones por obra específica.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Consulta de Mapeo Tripartito:**
  * **Dado que** un gestor de despliegue accede a `/mspg`,
  * **Cuando** carga la consola,
  * **Entonces** visualiza las tablas estructuradas con los enlaces vigentes entre subproyectos, elementos PEP 2 y grafos de red de SAP.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Mantenimiento de Relación PEP 2 - Grafo** | `HU-MAS-078` | Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP | `presupuesto` | Consulta / Formulario / Mutación Atómica | `04_borradores/HU-MAS-078/` (`Draft`) |
| **Capacidad 2: Supervisión de Asignación por Itemplan** | `HU-MAS-079` | Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP | `presupuesto` | Consulta y Visualización / Auditoría | `04_borradores/HU-MAS-079/` (`Draft`) |

