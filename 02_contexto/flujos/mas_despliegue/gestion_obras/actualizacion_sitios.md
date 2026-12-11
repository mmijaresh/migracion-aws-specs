---
flow_id: "FLUJO-MAS-GES-UPD-SITIOS"
name: "Flujo de Gestión de Obras: Actualización Masiva de Código Único de Sitios"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-004"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getUpdCodigoUnico"
  permission_db_id: 333
  module_parent_id: 54
  controller: "controllers/cf_pqt_mantenimiento/C_upd_codigo_unico_masivo.php"
  view: "views/vf_pqt_mantenimiento/v_upd_codigo_unico_masivo.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-012"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Actualización Masiva de Código Único de Sitios

> **Identificador:** `FLUJO-MAS-GES-UPD-SITIOS`  
> **Propósito Operativo:** Administrar la homologación y actualización masiva mediante plantillas Excel de los Códigos Únicos de Sitio / Estación Base (EB) asociados a los Itemplans activos en Más Despliegue. Este flujo permite corregir o enriquecer la información de geolocalización e inventario técnico de las obras, validando la existencia de los códigos contra el catálogo de Sites Inventory y registrando la trazabilidad inmutable de cambios en el expediente de obra.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Actualización de Sitios* (`/getUpdCodigoUnico`) | Permiso DB: `333` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Mantener la sincronía técnica entre las obras en curso y el inventario oficial de infraestructura física y telecomunicaciones:

1. **DESCARGA DE PLANTILLA HOMOLOGADA (`/formatoUpdCodigoUnico`):**  
   Generación de archivo Excel estructurado con las columnas obligatorias: `ITEMPLAN`, `CODIGO_UNICO` y comentarios de justificación.
2. **VALIDACIÓN BATCH DEL ARCHIVO EXCEL (`/cargarExcelUpdCodigoUnico`):**  
   Análisis fila por fila verificando:
   - Existencia del Itemplan en `planobra`.
   - Estado de la obra (no cancelada ni cerrada contablemente).
   - Validez y existencia del Código Único contra el catálogo maestro de sitios / `central`.
3. **ACTUALIZACIÓN ATÓMICA DE SITIOS:**  
   Persistencia en lote de los nuevos códigos únicos sobre `planobra`, garantizando que si una fila falla se notifique el error específico sin corromper el resto.
4. **TRAZABILIDAD Y REGISTRO DE AUDITORÍA:**  
   Inserción automática en `log_planobra` indicando el código anterior, el nuevo código único asignado, el usuario responsable y el timestamp.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador de Despliegue | Supervisor Técnico (TDP) | Gestor de Inventario (Sites) | HubLean / Backend Core | Sites Inventory API |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato** | **A / R** | C | I | **S** (Genera XLSX) | - |
| **2. Carga y Validación Batch**| **A / R** | C | C | **R** (Valida Filas) | **S** (Valida Código Sitio)|
| **3. Actualización de Base de Datos**| **A / R** | I | I | **R** (Aplica UPDATE y Log)| - |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Descarga de Plantilla (DB 333)"]
        start_node(["🟢 Inicio: Acceso a Actualización de Sitios"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 333?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola de Carga Masiva"]
        load_view --> download_fmt["📥 Descargar Formato Excel de Actualización"]
    end

    subgraph S2 ["2. Carga y Validación Masiva"]
        download_fmt --> fill_excel["📝 Completar Excel: Itemplan y Código Único"]
        fill_excel --> upload_file["📤 Subir Archivo Excel al Sistema"]
        upload_file --> parse_file["⚙️ Procesar Archivo Fila por Fila"]
        
        parse_file --> validate_data{"❓ ¿Filas con Datos Válidos?"}
        validate_data -- "Error en Formato/Campos" --> show_err["⚠️ Alerta: Descargar Reporte de Inconsistencias"]
        show_err --> fill_excel

        validate_data -- "Conforme" --> check_site_exists{"❓ ¿Código Único Existe en Sites Inventory?"}
        check_site_exists -- "No" --> show_site_err["⚠️ Error: Código único no registrado en inventario"]
        show_site_err --> fill_excel

        check_site_exists -- "Sí" --> apply_batch["⚙️ Ejecutar UPDATE Masivo en planobra"]
    end

    subgraph S3 ["3. Persistencia y Auditoría"]
        apply_batch --> log_changes["📝 Registrar Bitácora en log_planobra"]
        log_changes --> notify_success["🔔 Notificar: 'Registros actualizados exitosamente'"]
        notify_success --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador de Despliegue
    participant UI as Consola Web (/getUpdCodigoUnico)
    participant Core as Backend HubLean (C_upd_codigo_unico_masivo)
    participant ExcelLib as PHPSpreadsheet / Excel
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getUpdCodigoUnico
    UI->>Core: 2. GET /getUpdCodigoUnico
    Core->>Core: 3. Validar sesión y permiso DB 333
    Core-->>UI: 4. Renderiza v_upd_codigo_unico_masivo

    Operador->>UI: 5. Clic en "Descargar Formato"
    UI->>Core: 6. GET /formatoUpdCodigoUnico
    Core->>ExcelLib: 7. Generar plantilla Excel con cabeceras requeridas
    ExcelLib-->>Core: 8. Stream XLSX
    Core-->>UI: 9. Descarga formato_upd_codigo_unico.xlsx

    Operador->>UI: 10. Selecciona archivo lleno y pulsa "Cargar Excel"
    UI->>Core: 11. POST /cargarExcelUpdCodigoUnico (FILE: excel_file)
    Core->>ExcelLib: 12. Leer y parsear filas
    ExcelLib-->>Core: 13. Matriz de registros [itemplan, codigo_unico]
    Core->>DB: 14. BEGIN TRANSACTION
    loop Por cada registro
        Core->>ModelUtils: 15. getInfoItemplan(itemplan)
        ModelUtils->>DB: 16. SELECT * FROM planobra WHERE itemplan = ?
        DB-->>ModelUtils: 17. Datos de obra
        Core->>ModelUtils: 18. updateCodigoUnico(itemplan, codigo_unico)
        ModelUtils->>DB: 19. UPDATE planobra SET codigo_unico = ? WHERE itemplan = ?
        Core->>ModelUtils: 20. insertLogPlanobra(logData)
        ModelUtils->>DB: 21. INSERT INTO log_planobra VALUES (...)
    end
    Core->>DB: 22. COMMIT
    Core-->>UI: 23. JSON { error: 0, msj: "Se actualizaron N registros con éxito." }
    UI->>UI: 24. Muestra resumen de registros procesados
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getUpdCodigoUnico`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Secundario | Descarga XLSX | Genera la plantilla oficial vacía. |
| **Input Archivo Excel** | `#fileExcelSitios` | Input File | Extensiones: `.xlsx`, `.xls` | Obligatorio. Archivo con datos a procesar. |
| **Botón Cargar y Procesar** | `#btnProcesarExcel` | Botón Primario | Texto: "Procesar Archivo" | Valida que se haya seleccionado un archivo válido. |
| **Consola de Resultados** | `#divResultadoCarga` | Panel Informativo | Texto estructurado | Muestra cantidad de registros exitosos y observaciones. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-SIT-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| No seleccionó archivo | `MSG-MAS-SIT-002` | `empty($_FILES['file'])` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar un archivo Excel para procesar." |
| Formato de archivo inválido | `MSG-MAS-SIT-003` | Extensión no permitida | GESTIÓN DE OBRAS | Rechazo de carga | "El archivo seleccionado debe ser un documento Excel válido (.xlsx)." |
| Itemplan no existe | `MSG-MAS-SIT-004` | Obra no encontrada en DB | GESTIÓN DE OBRAS | Alerta en fila | "El Itemplan indicado no existe en el sistema." |
| Código único inexistente en Sites | `MSG-MAS-SIT-005` | No existe en catálogo central | INFRAESTRUCTURA | Alerta en fila | "El código único no se encuentra registrado en el maestro de sitios." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Todo Itemplan debe contar con referencia válida a su estación base o central técnica.
* **`RN-MAS-012` (Interoperabilidad Sites Inventory):** La homologación de códigos únicos garantiza la coincidencia entre la obra física y el inventario de Sites.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda reasignación de código único registra traza en `log_planobra`.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `333`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Descarga de Plantilla Estandarizada:** Acceso a formato oficial para actualización batch.
* **Capacidad 2: Validación Fila por Fila e Integridad Referencial:** Comprobación de existencia de obras y sitios.
* **Capacidad 3: Aplicación Atómica y Reporte de Procesamiento:** Actualización segura con resumen de resultados.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Carga Masiva Exitosa:**
  * **Dado que** un administrador con permiso 333 descarga la plantilla y completa 10 registros con Itemplans y Códigos Únicos válidos,
  * **Cuando** sube el archivo a `/getUpdCodigoUnico` y presiona "Procesar Archivo",
  * **Entonces** el sistema actualiza las 10 obras en `planobra`, inserta 10 logs de auditoría y reporta 10 registros procesados exitosamente.

* **Escenario 2: Intento de Carga sin Archivo:**
  * **Dado que** el usuario se encuentra en la consola,
  * **Cuando** pulsa "Procesar Archivo" sin haber adjuntado ningún documento,
  * **Entonces** el sistema bloquea la acción con el mensaje: `"Debe seleccionar un archivo Excel para procesar."` (`MSG-MAS-SIT-002`).
