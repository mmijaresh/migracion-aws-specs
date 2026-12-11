---
flow_id: "FLUJO-MAS-ADM-PRE-LINEA-OPEX"
name: "Flujo Administrativo: Presupuesto - Mantenimiento de Línea OPEX Base"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-069"
    - "HU-MAS-070"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-058"
    - "HU-MAS-061"
    - "HU-MAS-065"
legacy_trace:
  route: "getLineaOpex"
  permission_db_id: 324
  controller: "controllers/cf_linea_opex/C_lineaopex.php"
  view: "views/vf_lineaopex/v_linea_opex.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_linea_opex/jsLineaOpex.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Mantenimiento de Línea OPEX Base

> **Identificador:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX`  
> **Propósito Operativo:** Administrar el catálogo maestro y la parametrización base de Líneas de Gasto Operativo (Línea OPEX) para Más Despliegue. Este flujo gobierna el alta interactiva de nuevas líneas de gasto, la vinculación a promotores y fases anuales, y la descarga de catálogos de referencia para contratas, constituyendo la raíz de imputación sobre la cual se estructuran las fases anuales, subproyectos y proveedores.  
> **Ruta Legacy de Acceso:** `/getLineaOpex` (Permiso DB: `324` - *Mant. Linea OPEX*, Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermana: `/addLineaOpex`, `/opex/proveedores/LineaOpex.csv`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Definir y custodiar el catálogo corporativo de **Líneas OPEX** que delimitan el marco presupuestario para la contratación de servicios operativos (Mano de Obra y Mantenimiento) en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CONSULTA Y MONITOREO DE LÍNEAS OPEX (`/getLineaOpex`):**
   * Despliegue de la matriz de líneas OPEX activas registradas en la entidad `lineaopex`.
2. **ALTA UNITARIA DE LÍNEA OPEX (`/addLineaOpex`):**
   * Creación interactiva de líneas mediante modal con especificación de código, descripción y fase operativa.
3. **DESCARGA DE PLANTILLA Y CATÁLOGOS (`/opex/proveedores/LineaOpex.csv`):**
   * Exportación de la estructura base de líneas para referencia de empresas colaboradoras y áreas gestoras.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Catálogo Línea OPEX** | **A / R** | C | **S** (Valida Permiso DB 324) |
| **2. Alta de Nueva Línea OPEX** | **A / R** | C | **R** (Valida No Duplicidad y Guarda) |
| **3. Exportación de Catálogo CSV** | **A / R** | I | **R** (Genera Archivo CSV) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación RBAC (Permiso 324)"]
        start_node(["🟢 Inicio: Acceso a Mant. Línea OPEX"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 324?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Líneas OPEX Base"]
    end

    subgraph S2 ["2. Operaciones sobre Líneas OPEX"]
        load_console --> user_action{"❓ ¿Acción a Ejecutar?"}
        user_action -- "Registrar Nueva Línea" --> open_modal["📋 Abrir Modal Alta: Ingresar Descripción y Fase"]
        open_modal --> submit_add["👆 Confirmar Registro: Invocar addLineaOpex"]
        submit_add --> persist_linea["⚙️ Insertar Registro en lineaopex"]
        user_action -- "Descargar Formato" --> download_csv["📥 Descargar Archivo LineaOpex.csv"]
    end

    persist_linea --> reload_grid["🔄 Actualizar Grilla data-table"]
    download_csv --> end_node(["🔴 Fin: Operación Concluida"])
    reload_grid --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getLineaOpex)
    participant Core as Backend HubLean (C_lineaopex)
    participant ModelLinea as m_linea_opex
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getLineaOpex
    UI->>Core: 2. GET /getLineaOpex
    Core->>Core: 3. Validar sesión y permiso DB 324
    Core->>ModelLinea: 4. Consulta líneas OPEX activas
    ModelLinea->>DB: 5. SELECT * FROM lineaopex WHERE estado = 1
    DB-->>ModelLinea: 6. Dataset de líneas
    Core-->>UI: 7. Renderiza vista v_linea_opex con grilla data-table
    Operador->>UI: 8. Clic en "Agregar Línea OPEX" e ingresa datos
    UI->>Core: 9. POST /addLineaOpex (descripcion, fase)
    Core->>ModelLinea: 10. addLineaOpex(data)
    ModelLinea->>DB: 11. INSERT INTO lineaopex VALUES (...)
    DB-->>ModelLinea: 12. Confirmación de inserción
    Core-->>UI: 13. JSON { error: 0, msj: "Se registró exitosamente" }
    UI->>UI: 14. Refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getLineaOpex`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Agregar Línea** | `#btnOpenModalAdd` | Botón Modal | Texto: "Agregar Línea OPEX" | Abre modal de alta interactiva. |
| **Botón Descargar CSV** | `#btnDownloadCsv` | Botón Enlace | Enlace directo | Descarga `opex/proveedores/LineaOpex.csv`. |
| **Grilla de Líneas OPEX**| `#data-table` | Grilla Tabular | Registros de `lineaopex` | Despliega columnas: `NRO`, `LÍNEA OPEX`, `FASE`, `ESTADO`, `ACCIÓN`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al registrar | `MSG-MAS-LIN-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 324 | `MSG-MAS-LIN-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX." |
| Falla al insertar línea OPEX | `MSG-MAS-LIN-003` | Error SQL en `addLineaOpex` | SISTEMA / HUBLEAN | Notificación de error | "Error al registrar la Línea OPEX." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX vs CAPEX):** Define techos operativos sin vinculación a estructuras WBS/PEP.
* **`RN-MAS-022` (Validación Presupuestal OPEX):** Cada línea OPEX base se ramifica hacia subproyectos y proveedores para controlar la emisión de compras.
* **`RN-GLO-001` y `RN-GLO-002`:** Registro inmutable de transacciones y autenticación RBAC con permiso DB `324`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta del Catálogo de Líneas OPEX:** Inspección de líneas vigentes y fases anuales asociadas.
* **Capacidad 2: Registro Interactivo de Nueva Línea OPEX:** Creación transaccional con validación de unicidad.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Registro Exitoso de Línea OPEX Base:**
  * **Dado que** un analista de GETEC tiene permiso `324`,
  * **Cuando** accede a `/getLineaOpex`, ingresa una nueva denominación y fase en el modal y pulsa "Guardar",
  * **Entonces** el sistema persiste la línea en `lineaopex` con estado activo y refresca la grilla.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta del Catálogo de Líneas OPEX** | `HU-MAS-069` | Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base | `presupuesto` | Consulta y Visualización / Exportación | `04_borradores/HU-MAS-069/` (`Draft`) |
| **Capacidad 2: Registro Interactivo de Nueva Línea OPEX** | `HU-MAS-070` | Registro Unitario Interactivo de Nueva Línea OPEX Base con Validación de Unicidad | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-070/` (`Draft`) |

