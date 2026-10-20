---
flow_id: "FLUJO-MAS-GES-EXTRACTOR"
name: "Flujo de Gestión de Obras: Extractor Analítico Masivo Transaccional"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-013"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "extrac"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "views/vf_extractor/v_extractor.php"
  module_js:
    - "cdn.jsdelivr.net/npm/alertifyjs@1.11.0/build/alertify.min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor Analítico Masivo Transaccional

> **Identificador:** `FLUJO-MAS-GES-EXTRACTOR`  
> **Propósito Operativo:** Administrar la consola central de reportería, generación analítica y exportación masiva de datos operacionales y financieros del despliegue en Más Despliegue. Este flujo permite a los analistas de control de gestión, jefaturas técnicas y auditores generar y descargar conjuntos de datos a gran escala en formatos Excel (XLSX) y CSV delimitados, cubriendo expedientes de PlanObra, detalle de partidas de mano de obra y materiales, avance operativo de proyectos móviles, estados de órdenes de compra online y conciliaciones presupuestales.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Extractor* (`/extrac`) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer un motor desacoplado de extracción de datos para análisis de inteligencia de negocio, control operacional y auditoría externa:

1. **CATÁLOGO DE EXTRACTORES OPERACIONALES (`/extrac`):**  
   Consola centralizada con accesos directos a múltiples tipologías de reportes:
   - **Reporte Maestro PlanObra (`/excelplan`):** Padrón consolidado de obras con estado, EECC, fechas y costos.
   - **Reporte Detalle de Plan (`/exceldetalle`):** Desglose por partidas, metrados y montos unitarios.
   - **Detalle de PO Materiales (`/csvDetPoMat`):** Extracción CSV de materiales y vales de reserva por obra.
   - **Avance Operativo Móviles (`/downAOM`):** Indicadores de campo, tendido y avance físico en estaciones móviles.
   - **Órdenes de Compra Online (`/genOCOnline`, `/genOcOpexOnline`):** Situación de solicitudes, solpeds y números de pedido SAP.
   - **Certificación Presupuestal (`/generarExcelCertiPresupuestal`):** Conciliación de montos certificados vs pagados.
2. **OPTIMIZACIÓN DE FLUJO DE EXPORTACIÓN (CSV / STREAMING):**  
   Generación optimizada de archivos de gran volumen mediante streaming para prevenir desbordamientos de memoria del servidor.
3. **PARAMETRIZACIÓN TEMPORAL Y FILTRADO POR COBERTURA:**  
   Capacidad de acotar las descargas por rangos de fechas de registro, subproyectos, jefaturas o fases de inversión.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Control de Gestión | Gestor de Despliegue (TDP) | Auditor Interno / Externo | HubLean / Backend Core |
|---|:---:|:---:|:---:|:---:|
| **1. Selección de Parámetros de Extracción**| **A / R** | C | **R** (Genera Reportes) | **S** (Interfaz Extractor) |
| **2. Procesamiento y Generación de Lote** | **A / R** | I | I | **R** (Query Streaming) |
| **3. Descarga de Archivo (CSV/XLSX)** | **A / R** | I | **R** (Descarga) | **S** (Stream Binario) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso a Consola Extractor"]
        start_node(["🟢 Inicio: Acceso a Extractor"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_menu["📋 Cargar Catálogo de Reportes Disponibles"]
    end

    subgraph S2 ["2. Selección y Configuración del Reporte"]
        load_menu --> pick_report{"❓ ¿Tipo de Extracción Solicitada?"}
        
        pick_report -- "PlanObra Maestro" --> set_plan["📅 Definir Rango de Fechas PlanObra"]
        set_plan --> exec_plan["📥 Invocar /excelplan (.xlsx)"]

        pick_report -- "PO Materiales" --> set_mat["📅 Definir Parámetros Materiales"]
        set_mat --> exec_mat["📥 Invocar /csvDetPoMat (.csv)"]

        pick_report -- "Avance Operativo Móvil" --> set_aom["📅 Definir Subproyectos Móviles"]
        set_aom --> exec_aom["📥 Invocar /downAOM (.csv)"]

        pick_report -- "Órdenes de Compra Online" --> set_oc["📅 Definir Estado y Cesta SAP"]
        set_oc --> exec_oc["📥 Invocar /genOCOnline (.xlsx)"]
    end

    subgraph S3 ["3. Generación en Streaming y Descarga"]
        exec_plan --> stream_file["⚙️ Backend: Query Streaming y Ensamblado de Archivo"]
        exec_mat --> stream_file
        exec_aom --> stream_file
        exec_oc --> stream_file
        
        stream_file --> download_client["💾 Descarga en Navegador del Usuario"]
        download_client --> end_node(["🔴 Fin: Extracción Concluida"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista de Gestión / Auditor
    participant UI as Consola Web (/extrac)
    participant Core as Backend HubLean (C_extractor)
    participant ModelExt as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Analista->>UI: 1. Accede a /extrac
    UI->>Core: 2. GET /extrac
    Core->>Core: 3. Validar sesión y permisos
    Core-->>UI: 4. Despliega panel con módulos de exportación

    Analista->>UI: 5. Selecciona fechas y pulsa "Descargar Detalle Plan"
    UI->>Core: 6. GET /exceldetalle?fecha_inicio=...&fecha_fin=...
    Core->>ModelExt: 7. getDetallePlanExtractor(fechas)
    ModelExt->>DB: 8. SELECT po.itemplan, po.nombreObra, p.codigo_partida, p.costo FROM planobra po ...
    DB-->>ModelExt: 9. Cursor de datos / Stream
    Core->>Core: 10. Construcción de hoja de cálculo en memoria/disco
    Core-->>UI: 11. Stream de descarga binaria con cabeceras Content-Type: application/vnd.ms-excel
    UI-->>Analista: 12. Archivo descargado en cliente
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/extrac`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Rango de Fechas** | `#txtFechaRango` | Datepicker Rango | Formato `DD/MM/YYYY - DD/MM/YYYY` | Opcional/Recomendado para acotar volumen. |
| **Botón PlanObra General** | `#btnExcelPlan` | Botón Acción | Genera XLSX | Descarga padrón general de obras. |
| **Botón Detalle de Obras** | `#btnExcelDetalle` | Botón Acción | Genera XLSX | Descarga desglose de partidas. |
| **Botón PO Materiales** | `#btnCsvPoMat` | Botón Acción | Genera CSV | Descarga vales y requerimientos de materiales. |
| **Botón Avance Operativo** | `#btnAOM` | Botón Acción | Genera CSV | Descarga avance físico de obras móviles. |
| **Botón OC Online** | `#btnOCOnline` | Botón Acción | Genera XLSX | Situación de órdenes de compra y SAP. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-EXT-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Rango de fechas excesivo | `MSG-MAS-EXT-002` | Rango mayor a 1 año sin filtros | CONTROL GESTIÓN | Advertencia | "Por favor acote el rango de fechas para evitar demoras en la descarga." |
| Sin registros para exportar | `MSG-MAS-EXT-003` | Dataset vacío en consulta | GESTIÓN DE OBRAS | Alerta en cliente | "No se encontraron datos para los criterios seleccionados." |
| Error en procesamiento de archivo | `MSG-MAS-EXT-004` | Error en librería Excel | ARQUITECTURA / SERVICIOS | Notificación técnica | "Hubo un error al generar el archivo, inténtelo de nuevo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Todos los reportes reflejan exactamente la información almacenada en el modelo de datos maestro.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** Los reportes de órdenes de compra diferencian claramente la naturaleza presupuestal del gasto.
* **`RN-GLO-001` (Auditoría Inmutable):** Las descargas masivas registran usuario, tipo de reporte y fecha en bitácora.
* **`RN-GLO-002` (RBAC):** Acceso reservado para analistas y auditores debidamente autorizados.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Reportería Transaccional Multiformato:** Extracción veloz en XLSX y CSV delimitado.
* **Capacidad 2: Granularidad Operativa y Financiera:** Reportes a nivel macro (obras) y micro (partidas y materiales).
* **Capacidad 3: Eficiencia y Estabilidad de Servidor:** Exportación mediante cursor y streaming sin degradar la aplicación.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Extracción Exitosa de Detalle de Plan:**
  * **Dado que** un auditor ingresa a `/extrac` y define un rango de fechas del mes anterior,
  * **Cuando** hace clic en "Descargar Detalle Plan",
  * **Entonces** el sistema procesa la consulta y genera la descarga del archivo Excel completo con todas las partidas asociadas.

* **Escenario 2: Notificación por Búsqueda sin Datos:**
  * **Dado que** se ingresa un rango de fechas en el cual no hubo movimientos de obras,
  * **Cuando** se solicita la descarga,
  * **Entonces** el sistema notifica que no existen registros coincidentes sin generar archivos vacíos corruptos.
