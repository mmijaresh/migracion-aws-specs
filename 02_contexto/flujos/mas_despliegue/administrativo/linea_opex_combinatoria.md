---
flow_id: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
name: "Flujo Administrativo: Presupuesto - Mantenimiento de Combinatoria OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-058"
    - "HU-MAS-059"
    - "HU-MAS-060"
  antecessor_stories:
    - "HU-MAS-ADM-055"
  successor_stories:
    - "HU-MAS-ADM-057"
legacy_trace:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  controller: "controllers/cf_linea_opex/C_lineaopex_combinatoria.php"
  view: "views/vf_lineaopex/v_linea_opex_combinatoria.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_linea_opex/jsLineaOpex.js"
    - "public/js/js_linea_opex/jsLineaOpexCombinatoriaImport.js"
    - "public/js/js_servicios/jsImport.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Mantenimiento de Combinatoria OPEX

> **Identificador:** `FLUJO-MAS-ADM-PRE-COMBINATORIA`  
> **Propósito Operativo:** Administrar y parametrizar el catálogo de combinatorias contables válidas para imputación de gasto operativo (OPEX) en Más Despliegue. Este flujo gobierna la definición de la terna contable estructurada: Centro de Costos (**CECO**), **Cuenta Contable** y **Área Funcional**, asegurando que cada línea y subproyecto cuente con una imputación financiera homologada ante la contabilidad de Telefónica y SAP FI/CO, soportando el alta unitaria interactiva y la importación por lotes vía plantillas Excel.  
> **Ruta Legacy de Acceso:** `/getLineaOpexCombinatoria` (Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermanas: `/ajaxSaveOpexCombinatoria`, `/linea-opex/combinatoria/import`, `/linea-opex/combinatoria/getExampleFileImport`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar la rigurosidad contable en la imputación de gastos operativos en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CONSULTA DE COMBINATORIAS VIGENTES (`/getLineaOpexCombinatoria`):**
   * Visualización del catálogo maestro de combinatorias registradas en `combinatoria_opex`.
2. **ALTA UNITARIA DE COMBINATORIA (`/ajaxSaveOpexCombinatoria`):**
   * Registro en modal de la terna CECO + Cuenta Contable + Área Funcional, con validación de no-duplicidad.
3. **IMPORTACIÓN MASIVA EXCEL (`/linea-opex/combinatoria/import`):**
   * Procesamiento en bloque mediante archivo estructurado (`.xlsx`), con validación de formato contable.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Combinatorias Contables**| **A / R** | C | **S** (Valida Sesión) |
| **2. Alta de Combinatoria Unitaria** | **A / R** | I | **R** (Valida Terna y Guarda) |
| **3. Carga Masiva de Plantilla Excel** | **A / R** | I | **R** (Procesa Archivo) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Privilegios"]
        start_node(["🟢 Inicio: Acceso a Mant. Combinatoria"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Combinatorias Contables OPEX"]
    end

    subgraph S2 ["2. Operaciones sobre Combinatorias"]
        load_console --> user_action{"❓ ¿Acción Operativa?"}
        
        user_action -- "Agregar Combinatoria" --> open_modal_add["📋 Abrir Modal: Ingresar CECO, Cuenta y Área Funcional"]
        open_modal_add --> submit_add["👆 Guardar: Invocar ajaxSaveOpexCombinatoria"]
        submit_add --> persist_add["⚙️ Validar Duplicidad e Insertar en combinatoria_opex"]

        user_action -- "Importar Masivo Excel" --> open_modal_import["📋 Abrir Modal Carga Masiva"]
        open_modal_import --> upload_file["📤 Subir Plantilla Excel Estructurada"]
        upload_file --> submit_import["👆 Procesar: Invocar linea-opex/combinatoria/import"]
        submit_import --> persist_import["⚙️ Registrar Lote de Combinatorias en Base de Datos"]
    end

    persist_add --> reload_grid["🔄 Actualizar Grilla data-table"]
    persist_import --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getLineaOpexCombinatoria)
    participant Core as Backend HubLean (C_lineaopex_combinatoria)
    participant ModelComb as m_linea_opex_combinatoria
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getLineaOpexCombinatoria
    UI->>Core: 2. GET /getLineaOpexCombinatoria
    Core->>Core: 3. Validar sesión
    Core->>ModelComb: 4. Consulta combinatorias activas
    ModelComb->>DB: 5. SELECT ceco, cuenta, area_funcional FROM combinatoria_opex
    DB-->>ModelComb: 6. Dataset estructurado
    Core-->>UI: 7. Renderiza vista con grilla data-table
    Operador->>UI: 8. Clic en "Agregar Combinatoria", ingresa terna y guarda
    UI->>Core: 9. POST /ajaxSaveOpexCombinatoria (ceco, cuenta, area_funcional)
    Core->>ModelComb: 10. saveTableOpex(datos)
    ModelComb->>DB: 11. INSERT INTO combinatoria_opex VALUES (...)
    DB-->>ModelComb: 12. Confirmación
    Core-->>UI: 13. JSON { error: 0, msj: "Combinatoria registrada exitosamente." }
    UI->>UI: 14. Refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getLineaOpexCombinatoria`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Agregar** | `#btnAddCombinatoria`| Botón Modal | Texto: "Agregar Combinatoria" | Abre modal `#modalAddCombinatoria`. |
| **Botón Carga Masiva** | `#btnImportComb` | Botón Modal | Texto: "Carga Masiva" | Abre modal `#modalImportComb`. |
| **Grilla de Combinatorias** | `#data-table` | Grilla Tabular | Registros de `combinatoria_opex` | Columnas: `NRO`, `CECO`, `CUENTA`, `ÁREA FUNCIONAL`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva | `MSG-MAS-CMB-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Terna contable duplicada | `MSG-MAS-CMB-002` | Clave única violada | GESTIÓN GETEC | Bloqueo de inserción | "La combinatoria contable ingresada ya existe." |
| Falla en procesamiento masivo | `MSG-MAS-CMB-003` | Error en parser Excel | GESTIÓN GETEC | Reporte de observaciones | "Inconsistencia en los datos contables del archivo Excel." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX):** Cada combinatoria representa una imputación pura de gasto operativo ante SAP FI/CO.
* **`RN-MAS-022` (Validación Presupuestal OPEX):** Ninguna obra OPEX puede emitir solicitudes de compra sin que su línea y subproyecto tengan una combinatoria contable formalmente asignada.
* **`RN-GLO-001` y `RN-GLO-002`:** Trazabilidad inmutable de altas y control de acceso.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta del Catálogo de Combinatorias:** Visualización de ternas contables vigentes.
* **Capacidad 2: Alta Unitaria de Combinatoria:** Inserción controlada con validación de unicidad.
* **Capacidad 3: Procesamiento Batch Masivo:** Carga por lotes desde plantilla Excel.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Registro Exitoso de Combinatoria Contable:**
  * **Dado que** el analista de GETEC accede a `/getLineaOpexCombinatoria`,
  * **Cuando** ingresa un CECO, Cuenta y Área Funcional no registrados previamente y guarda,
  * **Entonces** el sistema persiste la combinatoria en `combinatoria_opex` y la despliega en la grilla.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta del Catálogo de Combinatorias** | `HU-MAS-058` | Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX | `presupuesto` | Consulta y Visualización | `04_borradores/HU-MAS-058/` (`Draft`) |
| **Capacidad 2: Alta Unitaria de Combinatoria** | `HU-MAS-059` | Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-059/` (`Draft`) |
| **Capacidad 3: Procesamiento Batch Masivo** | `HU-MAS-060` | Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel | `presupuesto` | Carga Masiva / Procesamiento Batch | `04_borradores/HU-MAS-060/` (`Draft`) |
