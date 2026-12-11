---
flow_id: "FLUJO-MAS-GES-CARGA-PARTIDAS-SBE"
name: "Flujo de Gestión de Obras: Carga e Importación de Partidas SBE"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-009"
  antecessor_stories:
    - "HU-MAS-GES-014"
  successor_stories:
    - "HU-MAS-GES-005"
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getMantenimientoSbe"
  permission_db_id: 334
  module_parent_id: 54
  controller: "controllers/cf_adm_sbe/C_mantenimiento_sbe.php"
  view: "views/vf_adm_sbe/v_mantenimiento_sbe.php"
  module_js: []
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

# Flujo de Gestión de Obras: Carga e Importación de Partidas SBE

> **Identificador:** `FLUJO-MAS-GES-CARGA-PARTIDAS-SBE`  
> **Propósito Operativo:** Administrar la importación, actualización tarifaria y homologación batch mediante plantillas Excel de las partidas operativas del catálogo SBE para el despliegue de obras móviles y de planta interna. Este flujo procesa los costos unitarios de mano de obra y materiales, valida su alineamiento con los contratos marco vigentes y las matrices de contratistas (`partida_x_zona_x_empresacolab_x_subproyecto`), asegurando la integridad del catálogo antes de habilitar su uso en la cotización y liquidación de obras.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Carga de Partidas SBE* (`/getMantenimientoSbe`) | Permiso DB: `334` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Custodiar y actualizar de forma masiva los precios unitarios y descripciones de las partidas técnicas autorizadas:

1. **CARGA BATCH DE ARCHIVO EXCEL DE PARTIDAS (`/regPartidaMantSbe`):**  
   Recepción de archivo estructurado conteniendo Código de Partida, Descripción, Unidad de Medida, Costo Unitario, Contrato Marco y EECC asociada.
2. **VALIDACIÓN RIGUROSA DE INTEGRIDAD:**  
   - Verificación de existencia de la partida en el catálogo maestro (`partidas`).
   - Validación del contrato marco contra el maestro de contratos vigentes.
   - Verificación de que la EECC declarada esté activa y homologada.
3. **ACTUALIZACIÓN TARIFARIA ATÓMICA:**  
   Actualización de los baremos contractuales y costos en la entidad relacional o tabla temporal de homologación (`partida_x_zona_x_eecc_x_subproy_temp`).
4. **TRAZABILIDAD DE IMPORTACIÓN:**  
   Registro del lote procesado, cantidad de registros actualizados, observaciones técnicas y usuario auditor en bitácora.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador SBE / Despliegue | Analista de Costos (Finanzas) | Supervisor Técnico (TDP) | HubLean / Backend Core |
|---|:---:|:---:|:---:|:---:|
| **1. Carga de Archivo Excel** | **A / R** | C | I | **S** (Parseo XLSX) |
| **2. Validación Tarifaria y Contratos** | **A / R** | **A / R** (Aprueba Precios) | C | **R** (Valida Reglas) |
| **3. Persistencia de Tarifas** | **A / R** | I | I | **R** (Transacción ACID) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Selección de Archivo (DB 334)"]
        start_node(["🟢 Inicio: Acceso a Carga de Partidas SBE"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 334?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola de Mantenimiento SBE"]
        load_view --> select_file["📤 Seleccionar Archivo Excel de Partidas SBE"]
    end

    subgraph S2 ["2. Procesamiento y Validación Fila por Fila"]
        select_file --> submit_upload["👆 Clic en Procesar: Invocar regPartidaMantSbe"]
        submit_upload --> check_empty{"❓ ¿Archivo Válido y No Vacío?"}
        check_empty -- "No" --> alert_file["⚠️ Error: Debe seleccionar un archivo para procesar"]
        alert_file --> load_view

        check_empty -- "Sí" --> loop_rows["⚙️ Iterar Filas: Partida, Costo, Contrato, EECC"]
        loop_rows --> val_contrato{"❓ ¿Contrato y EECC Válidos?"}
        val_contrato -- "No" --> mark_error["⚠️ Registrar Error en Log de Carga"]
        val_contrato -- "Sí" --> apply_price["⚙️ Preparar Actualización Tarifaria"]
    end

    subgraph S3 ["3. Persistencia y Confirmación"]
        apply_price --> commit_data["📝 Persistir Registros Validados en DB"]
        commit_data --> show_summary["📊 Mostrar Resumen: Exitosos vs Erróneos"]
        show_summary --> end_node(["🔴 Fin: Proceso Concluido"])
        mark_error --> show_summary
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador SBE
    participant UI as Consola Web (/getMantenimientoSbe)
    participant Core as Backend HubLean (C_mantenimiento_sbe)
    participant ExcelLib as Excel Service
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getMantenimientoSbe
    UI->>Core: 2. GET /getMantenimientoSbe
    Core->>Core: 3. Validar sesión y permiso DB 334
    Core-->>UI: 4. Renderiza v_mantenimiento_sbe

    Operador->>UI: 5. Selecciona archivo y pulsa "Procesar"
    UI->>Core: 6. POST /regPartidaMantSbe (FILE: file)
    Core->>ExcelLib: 7. Leer registros de la hoja
    ExcelLib-->>Core: 8. Filas con código partida, costo y contrato
    loop Por cada registro del archivo
        Core->>ModelUtils: 9. getPartidaByCodigo(codigo), getInfoContratoByDesc(contrato)
        ModelUtils->>DB: 10. SELECT * FROM partidas WHERE codigo = ?; SELECT * FROM contrato WHERE ...
        DB-->>ModelUtils: 11. Datos de catálogo
        Core->>ModelUtils: 12. getCountConfigPartidaSBE(...)
    end
    Core-->>UI: 13. Resumen de procesamiento de partidas
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getMantenimientoSbe`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Input Archivo Partidas** | `#filePartidasSbe` | Input File | `.xlsx`, `.xls` | Obligatorio. Documento con tarifas a cargar. |
| **Botón Procesar Carga** | `#btnProcesar` | Botón Primario | Texto: "Procesar Archivo" | Dispara el parseo e importación batch. |
| **Grilla de Resultados** | `#tblResultados` | Grilla Tabular | Resumen de importación | Columnas: `FILA`, `CÓDIGO PARTIDA`, `DESCRIPCIÓN`, `COSTO`, `ESTADO`, `OBSERVACIÓN`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-SBE-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "La sesión a expirado, recargue la página" |
| No seleccionó archivo | `MSG-MAS-SBE-002` | `empty($_FILES['file'])` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar un archivo para procesar data." |
| Partida no coincide con contrato | `MSG-MAS-SBE-003` | Contrato inválido | CONTRATOS | Observación en fila | "La partida no pertenece al contrato marco especificado." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda partida cargada debe pertenecer a un contrato activo.
* **`RN-MAS-019` (Validación de Baremo y Tarifas):** Los precios cargados sustituyen las tarifas vigentes según fecha efectiva.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La importación valida la vigencia legal del contrato padre.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro de lote de carga en bitácora.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `334`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Carga Masiva y Parseo de Tarifarios:** Procesamiento batch de miles de registros sin degradación.
* **Capacidad 2: Validación Fila por Fila:** Aislamiento de errores sin detener la carga general.
* **Capacidad 3: Actualización Inmediata del Catálogo:** Refresco atómico de tarifas para cotizaciones futuras.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Carga Exitosa de Tarifario SBE:**
  * **Dado que** un operador sube un Excel con tarifas actualizadas para partidas válidas,
  * **Cuando** confirma el procesamiento en `/getMantenimientoSbe`,
  * **Entonces** el sistema actualiza los costos en la base de datos y reporta la cantidad de filas exitosas.

* **Escenario 2: Notificación por Partida No Existente:**
  * **Dado que** una fila contiene un código de partida inexistente,
  * **Cuando** el sistema procesa el lote,
  * **Entonces** marca la fila como observada y notifica la inconsistencia en el resumen.
