---
flow_id: "FLUJO-MAS-GES-ASOC-PARTIDAS-SBE"
name: "Flujo de Gestión de Obras: Asociación de Partidas SBE por Subproyecto"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-005"
  antecessor_stories:
    - "HU-MAS-GES-009"
    - "HU-MAS-GES-014"
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getAsocPartidaxSubProyecto"
  permission_db_id: 342
  module_parent_id: 54
  controller: "controllers/cf_adm_sbe/C_asociate_partida_sbe_subproyecto.php"
  view: "views/vf_adm_sbe/v_asociacion_partida_x_subproyecto.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-019"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Asociación de Partidas SBE por Subproyecto

> **Identificador:** `FLUJO-MAS-GES-ASOC-PARTIDAS-SBE`  
> **Propósito Operativo:** Administrar la parametrización masiva y asignación relacional de partidas de mano de obra SBE autorizadas para la ejecución de proyectos de Más Despliegue. Este flujo permite vincular por lote mediante plantillas Excel las partidas activas del catálogo de contratos marco con las combinatorias autorizadas de Subproyecto, Zona Geográfica, Empresa Colaboradora (EECC) y Contrato Marco Padre en la entidad `partida_x_zona_x_empresacolab_x_subproyecto`, garantizando que solo partidas contractuales válidas puedan ser cotizadas y liquidadas en las órdenes de compra.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Asociación Partidas SBE* (`/getAsocPartidaxSubProyecto`) | Permiso DB: `342` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Asegurar que las órdenes de compra de mano de obra operen exclusivamente bajo partidas y tarifas legal y técnicamente habilitadas:

1. **EXPORTACIÓN DE FORMATOS Y CATÁLOGOS GUÍA:**  
   - Descarga de plantilla oficial de carga masiva (`/exportFmtPartSbexSubProy`).  
   - Descarga del catálogo guía de Contratos Marco y Partidas vigentes (`/exportFmtCatalogoCM`).
2. **VALIDACIÓN BATCH DEL ARCHIVO DE ASOCIACIÓN (`/masiveAsociacionPartidabxSubproySBE`):**  
   Validación de consistencia fila por fila:
   - Existencia del Código de Partida en el maestro de partidas.
   - Correspondencia con el Contrato Marco Padre indicado.
   - Existencia de la Zona y la Empresa Colaboradora.
   - Pertenencia del Subproyecto a la tipología Más Despliegue.
3. **PERSISTENCIA Y PREVENCIÓN DE DUPLICIDADES:**  
   Inserción en `partida_x_zona_x_empresacolab_x_subproyecto` con control de unicidad para evitar combinatorias redundantes.
4. **TRAZABILIDAD Y REGISTRO DE AUDITORÍA:**  
   Inserción inmutable en `log_part_x_zona_x_eecc_x_subproy` con timestamp y usuario de sesión.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador de Despliegue / SBE | Supervisor Técnico (TDP) | Analista de Contratos (Finanzas) | HubLean / Backend Core | SAP ERP (Contratos) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Descarga de Formatos y Catálogos** | **A / R** | C | I | **S** (Genera XLSX) | - |
| **2. Carga y Procesamiento Batch** | **A / R** | C | C | **R** (Valida Filas) | - |
| **3. Persistencia de Asociaciones** | **A / R** | I | I | **R** (Transacción ACID) | **S** (Marco Contratual) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Descarga de Plantillas (DB 342)"]
        start_node(["🟢 Inicio: Acceso a Asociación Partidas SBE"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 342?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de Asociación"]
        load_console --> download_options{"❓ ¿Qué documento descargar?"}
        download_options -- "Plantilla de Carga" --> dl_fmt["📥 Descargar Formato Carga (.xlsx)"]
        download_options -- "Catálogo Contratos Marco" --> dl_cat["📥 Descargar Catálogo CM (.xlsx)"]
    end

    subgraph S2 ["2. Carga y Validación Masiva"]
        dl_fmt --> fill_template["📝 Completar Excel: Partida, Subproyecto, EECC, Zona, CM"]
        fill_template --> upload_batch["📤 Subir Archivo Excel a la Consola"]
        upload_batch --> parse_rows["⚙️ Parsear y Validar Filas en Backend"]
        
        parse_rows --> check_valid{"❓ ¿Filas Cumplen Reglas de Negocio?"}
        check_valid -- "No" --> show_errors["⚠️ Alerta: Descargar Reporte de Errores por Fila"]
        show_errors --> fill_template

        check_valid -- "Sí" --> begin_tx["⚙️ Iniciar Transacción ACID"]
    end

    subgraph S3 ["3. Persistencia y Auditoría"]
        begin_tx --> insert_assoc["📝 INSERT en partida_x_zona_x_empresacolab_x_subproyecto"]
        insert_assoc --> insert_log["📝 INSERT en log_part_x_zona_x_eecc_x_subproy"]
        insert_log --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Asociación masiva realizada con éxito'"]
        notify_ok --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador SBE
    participant UI as Consola Web (/getAsocPartidaxSubProyecto)
    participant Core as Backend HubLean (C_asociate_partida_sbe_subproyecto)
    participant ExcelLib as Excel Service
    participant ModelSBE as m_asociacion_partida_x_subproyecto
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getAsocPartidaxSubProyecto
    UI->>Core: 2. GET /getAsocPartidaxSubProyecto
    Core->>Core: 3. Validar sesión y permiso DB 342
    Core-->>UI: 4. Carga interfaz con botones de descarga y carga

    Operador->>UI: 5. Selecciona archivo Excel completado y pulsa "Cargar"
    UI->>Core: 6. POST /masiveAsociacionPartidabxSubproySBE (FILE: excel_file)
    Core->>ExcelLib: 7. Parsear hoja de cálculo
    ExcelLib-->>Core: 8. Array de registros a asociar
    Core->>DB: 9. BEGIN TRANSACTION
    loop Para cada fila válida
        Core->>ModelSBE: 10. validarExistenciaCombinatoria(partida, subproy, eecc, zona, cm)
        ModelSBE->>DB: 11. SELECT COUNT(1) FROM partida_x_zona_x_empresacolab_x_subproyecto WHERE ...
        DB-->>ModelSBE: 12. Retorna conteo
        Core->>ModelSBE: 13. insertAsociacion(data), insertLog(dataLog)
        ModelSBE->>DB: 14. INSERT INTO partida_x_zona_x_empresacolab_x_subproyecto VALUES (...)
        ModelSBE->>DB: 15. INSERT INTO log_part_x_zona_x_eecc_x_subproy VALUES (...)
    end
    Core->>DB: 16. COMMIT
    Core-->>UI: 17. JSON { error: 0, msj: "Asociación procesada exitosamente." }
    UI->>UI: 18. Muestra resumen de registros insertados
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getAsocPartidaxSubProyecto`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Botón Formato Carga** | `#btnFmtCarga` | Botón Secundario | Descarga XLSX | Genera la plantilla de columnas obligatorias. |
| **Botón Catálogo CM** | `#btnFmtCatalogo` | Botón Informativo | Descarga XLSX | Descarga lista de partidas y contratos marco vigentes. |
| **Input Archivo Excel** | `#fileAsociacion` | Input File | `.xlsx`, `.xls` | Obligatorio. Archivo con asociaciones a cargar. |
| **Botón Procesar Carga** | `#btnCargarAsociacion` | Botón Primario | Texto: "Procesar Archivo" | Dispara el parseo y validación batch. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-ASOC-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| No seleccionó archivo | `MSG-MAS-ASOC-002` | `empty($_FILES['file'])` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar un archivo Excel para realizar la asociación." |
| Código de partida inexistente | `MSG-MAS-ASOC-003` | No encontrada en `partidas` | GESTIÓN DE OBRAS | Error en fila | "El código de partida no existe en el catálogo maestro." |
| Contrato Marco Padre no coincide | `MSG-MAS-ASOC-004` | No coincide con `contrato_padre` | CONTRATOS | Error en fila | "El contrato marco no corresponde a la empresa colaboradora asignada." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Solo partidas asociadas a un subproyecto y contratista pueden ser consumidas en la emisión de órdenes de compra.
* **`RN-MAS-019` (Validación de Baremo y Tarifas):** Cada partida debe respetar la tarifa y baremo contractual homologado.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La vinculación exige que el contrato marco padre esté activo.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en `log_part_x_zona_x_eecc_x_subproy`.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `342`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Descarga de Herramientas de Carga y Catálogo:** Disponibilidad de plantillas y datos maestros.
* **Capacidad 2: Validación Batch Multi-Entidad:** Control de consistencia partida-contrato-zona-subproyecto.
* **Capacidad 3: Inserción Atómica con Auditoría:** Persistencia segura con registro de trazabilidad.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Asociación Exitosa de Partidas:**
  * **Dado que** un operador sube un Excel con 5 combinatorias válidas de partidas y subproyectos,
  * **Cuando** confirma la carga en `/getAsocPartidaxSubProyecto`,
  * **Entonces** el sistema persiste los registros en `partida_x_zona_x_empresacolab_x_subproyecto`, genera los logs de auditoría y confirma el procesamiento sin errores.

* **Escenario 2: Bloqueo por Contrato Marco Incongruente:**
  * **Dado que** una fila del archivo indica una EECC que no pertenece al Contrato Marco Padre especificado,
  * **Cuando** el sistema evalúa la fila,
  * **Entonces** reporta la observación en el log de errores impidiendo la inserción de la fila errónea.
