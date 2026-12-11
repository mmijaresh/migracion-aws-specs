---
flow_id: "FL-FIJ-RT-GETMASIVETRAZABILIDADRPA"
name: "Carga de Archivo de Trazabilidad OC RPA"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-231"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
    - "HU-FIJ-256"
  antecessor_stories:
    - "HU-FIJ-254"
  successor_stories:
    - "HU-FIJ-257"
legacy_trace:
  route: "/getMasiveTrazabilidadRPA"
  permission_db_id: 417
  controller: "cf_tranferencias/C_carga_archivo_trazabilidad_rpa_oc/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getMasiveTrazabilidadRPA.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Carga de Archivo de Trazabilidad OC RPA (`/getMasiveTrazabilidadRPA`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETMASIVETRAZABILIDADRPA`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Automatización Robótica de Órdenes de Compra SAP)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_carga_archivo_trazabilidad_rpa_oc.php` -> `index()`, `procesarFileTrazabilidadOC()`, `cargaMasivaReporteTrazabilidadOC()`, `getFormatoExcelCarga()`  
> **Ruta Endpoint AJAX:** `/getMasiveTrazabilidadRPA` | **Permiso DB:** `417` (`Carga Archivo Trazabilidad OC`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `carga_ftp_trazabilidad_rpa_oc`, `solicitud_orden_compra`, `planobra`, `itemplan_madre`, `log_tramas_rpa_oc`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo `/getMasiveTrazabilidadRPA` constituye la consola oficial para la ingesta masiva, pre-auditoría en pantalla y regularización transaccional de las respuestas generadas por los robots RPA de SAP para Órdenes de Compra (OC).  
Su objetivo operativo consiste en permitir a los operadores de soporte y gestores de obra:
1. **Generación Dinámica de Plantilla:** Descargar el formato oficial Excel (`ITEMPLAN`, `AREA`, `PEP2`, `GRAFO`) mediante `getFormatoExcelCarga()`.
2. **Pre-validación y Parsing en Memoria:** Subir planillas Excel (`.xls`, `.xlsx`), parsear 26 columnas de trazabilidad y previsualizar en la grilla `#data-table` los registros observados y válidos mediante `procesarFileTrazabilidadOC()` y `makeHTMLTablaObservacion()`.
3. **Persistencia Batch y Regularización Transaccional:** Invocar `cargaMasivaReporteTrazabilidadOC()` para insertar los registros en `carga_ftp_trazabilidad_rpa_oc` y ejecutar `regularizarRptaExitosas()`, actualizando de forma atómica y multidominio (CAPEX, OPEX e Itemplan Madre) los números de OC, cestas, costos SAP, adjudicación de contratas y transiciones de estado hacia diseño o ejecución en PlanObra.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `417`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Soporte TI (ID: 149 TI_SOPORTE) | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / Auditoría |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso y Descarga de Plantilla Excel** | **A / R** | C | C | **S** | I |
| **2. Selección de Archivo y Pre-validación AJAX** | **R** | I | I | **A / S** | I |
| **3. Renderizado de Grilla Auditada (#data-table)** | I | I | I | **A / R** | I |
| **4. Ejecución de Carga Masiva y Regularización** | **A / R** | C | C | **A / S** | I |
| **5. Transición de Estados en Base de Datos** | I | I | I | **A / R** | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`idPersonaSession`, `userSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `417` (autorizado para `ADMINISTRADOR` [ID: 4], `SOPORTE` [ID: 101] y `TI_SOPORTE` [ID: 149]).
3. **Formato Estricto de Archivo Excel:** El archivo debe ser una hoja de cálculo válida con extensión `.xls` o `.xlsx` (MIME: `application/vnd.ms-excel` o `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
4. **Permisos en Base de Datos:** Privilegios transaccionales de escritura en `carga_ftp_trazabilidad_rpa_oc`, `solicitud_orden_compra`, `planobra`, `itemplan_madre`, `pre_diseno`, `planobra_po` y `log_tramas_rpa_oc`.

### 2.2 Estructura de la Grilla de Pre-validación (`#data-table` - 26 Columnas)
La rutina `makeHTMLTablaObservacion()` parsea la planilla Excel y estructura una tabla interactiva con las siguientes columnas canónicas:

| Nro. | Columna en Grilla HTML | Campo de Negocio Mapeado | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `#` | Contador Secuencial | INT | Índice secuencial de fila. |
| 02 | `CÓDIGO SOLICITUD` | `codigo_solicitud` | VARCHAR(50) | Identificador formal de la solicitud de OC. |
| 03 | `ITEMPLAN` | `itemplan` | VARCHAR(13) | Código de obra en PlanObra. |
| 04 | `TIPO SOLICITUD` | `tipo_solicitud` | VARCHAR(30) | Tipo de trámite (CREACION OC, EDICION, ANULACION). |
| 05 | `PEP2` | `pep2` | VARCHAR(50) | Elemento PEP de imputación financiera. |
| 06 | `CESTA` | `cesta` | VARCHAR(50) | Identificador de cesta de compras SAP. |
| 07 | `ORDEN DE COMPRA` | `orden_compra` | VARCHAR(50) | Número de Orden de Compra generada en SAP. |
| 08 | `ESTADO SOLICITUD` | `estado_solicitud` | VARCHAR(30) | Estado administrativo de la solicitud. |
| 09 | `COSTO SOLICITUD` | `costo_solicitud` | DECIMAL(12,2) | Presupuesto estimado en PlanObra. |
| 10 | `COSTO SAP` | `costo_sap` | DECIMAL(12,2) | Monto real comprometido en SAP. |
| 11 | `PROYECTO` | `proyecto` | VARCHAR(100) | Denominación del proyecto de red. |
| 12 | `EECC` | `eecc` | VARCHAR(100) | Empresa colaboradora contratista. |
| 13 | `CONTRATO MARCO` | `contrato_marco` | VARCHAR(50) | Código de contrato marco vigente. |
| 14 | `CÓDIGO MATERIAL` | `codigo_material` | VARCHAR(50) | Código SAP de material involucrado. |
| 15 | `Q` | `q` | INT | Cantidad de unidades/bienes. |
| 16 | `MOTIVO` | `motivo` | VARCHAR(255) | Glosa descriptiva o motivo de la transacción. |
| 17 | `NOMBRE PROCESO` | `nombre_proceso` | VARCHAR(50) | Proceso RPA ejecutado en SAP. |
| 18 | `REPROCESO` | `reproceso` | VARCHAR(10) | Indicador de reintento automático. |
| 19 | `ESTADO PROCESO` | `estado_proceso` | VARCHAR(30) | Resultado RPA (EXITOSO, FALLIDO). |
| 20 | `ÁREA FUNCIONAL` | `area_funcional` | VARCHAR(50) | Área técnica asociada a la estación. |
| 21 | `LÍNEA OPEX` | `linea_opex` | VARCHAR(50) | Clasificación de cuenta OPEX. |
| 22 | `PERIODO SERVICIO` | `periodo_servicio` | VARCHAR(50) | Ventana temporal del servicio. |
| 23 | `FECHA REGISTRO` | `fecha_registro` | DATETIME | Timestamp de creación en origen. |
| 24 | `FECHA ACTUALIZACIÓN` | `fecha_actualizacion`| DATETIME | Timestamp de procesamiento robot. |
| 25 | `TIPIFICACIÓN` | `tipificacion` | VARCHAR(50) | Clasificación de la respuesta SAP. |
| 26 | `OBSERVACIÓN` | `observacion` | VARCHAR(255) | Diagnóstico de validación funcional. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Pre-validación y Carga Masiva
1. **Paso 1 (Acceso y Carga de Vista):** El operador ingresa a `/getMasiveTrazabilidadRPA`. El controlador `index()` valida la sesión activa y el Permiso DB `417`. Carga la vista `v_carga_archivo_trazabilidad_rpa_oc.php`.
2. **Paso 2 (Descarga Opcional de Formato):** Si el operador presiona `#btnExportFormato`, se invoca `getFormatoExcelCarga()`, generando en memoria con PHPSpreadSheet un archivo Excel con las cabeceras requeridas (`ITEMPLAN`, `AREA`, `PEP2`, `GRAFO`).
3. **Paso 3 (Selección de Archivo y Pre-validación):**
   - El operador selecciona el archivo Excel a través del control `#fileTable`.
   - Al pulsar `#loadFileData`, se invoca mediante AJAX POST el endpoint `/procesarFileTrazabilidadOC`.
   - Se valida el tipo MIME (`.xls`, `.xlsx`).
   - Se procesa el objeto Excel mediante `makeHTMLTablaObservacion()`, evaluando la consistencia de datos fila por fila.
   - Retorna el HTML de la grilla `#data-table` con el conteo de filas válidas (`total_validos`) y el payload serializado `arrayDataFile`.
4. **Paso 4 (Inspección y Confirmación):** El operador visualiza la grilla con los registros válidos marcados y las observaciones identificadas.
5. **Paso 5 (Disparo de Ingesta Masiva Batch):**
   - Si existen registros válidos (`total_validos > 0`), el operador confirma la acción pulsando `#btnCargarMasivo`.
   - Se envía la petición AJAX POST hacia `/cargaMasivaReporteTrazabilidadOC` transmitiendo el archivo físico y `arrayDataFile`.
   - Se abre el modal interactivo `#modalProgreso` mostrando la barra de avance.
6. **Paso 6 (Persistencia y Regularización):**
   - Se inserta el bloque en `carga_ftp_trazabilidad_rpa_oc` mediante `insertBatchReporteTrazabilidad()`.
   - Se ejecuta inmediatamente `regularizarRptaExitosas()`:
     - **CAPEX Creación OC:** Se actualiza `planobra` con la OC, cesta, posición 1, costo SAP y estado `ATENDIDO`. Si corresponde, se pasa el Itemplan a estado *En Aprobación* o *En Obra* y se gestionan adjudicaciones de contrata.
     - **CAPEX Edición / Certificación:** Se regularizan las solicitudes de edición y anulación de POs.
     - **Itemplan Madre:** Se actualizan las tablas `itemplan_madre` y `itemplan_madre_solicitud_orden_compra`.
     - **OPEX:** Se procesan las obras operativas asignando las cuentas OPEX y regularizando pre-diseño.
7. **Paso 7 (Cierre y Notificación):** Retorna `{error: 0, msj: 'Se cargó correctamente la información'}`. La interfaz oculta `#modalProgreso` y muestra la confirmación SweetAlert de sincronización completada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_INGRESO["Interacción Inicial del Operador"]
        A["Acceder a /getMasiveTrazabilidadRPA"] --> B{"¿Sesión activa y Permiso DB 417?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Consola v_carga_archivo_trazabilidad_rpa_oc"]
        D --> E{"¿Requiere Formato Oficial?"}
        E -- "Sí" --> F["Invocar getFormatoExcelCarga() (#btnExportFormato)"]
        F --> G["Descargar Plantilla Excel"]
        E -- "No" --> H["Seleccionar Archivo Excel (#fileTable)"]
        G --> H
    end

    subgraph PREVALIDACION["Pre-validación y Grilla Auditada"]
        H --> I["Hacer Clic en Procesar Archivo (#loadFileData)"]
        I --> J["Transmitir Multipart a /procesarFileTrazabilidadOC"]
        J --> K{"¿Tipo MIME .xls o .xlsx?"}
        K -- "No" --> L["Retornar Excepción: Sólo archivos Excel"]
        K -- "Sí" --> M["Parsear con makeHTMLTablaObservacion()"]
        M --> N["Renderizar Grilla Auditada (#data-table)"]
        N --> O{"¿Existen Registros Válidos?"}
        O -- "No" --> P["Alerta: No hay registros válidos para procesar"]
    end

    subgraph PERSISTENCIA["Carga Masiva y Regularización RPA"]
        O -- "Sí" --> Q["Hacer Clic en Carga Masiva (#btnCargarMasivo)"]
        Q --> R["Invocar /cargaMasivaReporteTrazabilidadOC"]
        R --> S["Abrir Modal de Progreso (#modalProgreso)"]
        S --> T["Insertar Lote en carga_ftp_trazabilidad_rpa_oc"]
        T --> U["Ejecutar rutina regularizarRptaExitosas()"]
        U --> V["Actualizar planobra, solicitudes OC e Itemplan Madre"]
    end

    subgraph CIERRE["Cierre y Notificación"]
        V --> W["Retornar JSON error = 0, msj = Éxito"]
        W --> X["Cerrar #modalProgreso y SweetAlert de Éxito"]
        L --> Y["Mostrar Notificación de Error"]
        P --> Y
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (#fileTable)
    participant Ctrl as C_carga_archivo_trazabilidad_rpa_oc
    participant Model as M_cron_procesar_archivo_rpa_oc
    participant BD as Base de Datos MySQL (PlanObra)

    Operador->>UI: Accede a /getMasiveTrazabilidadRPA
    UI->>Ctrl: GET /getMasiveTrazabilidadRPA (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 417
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_carga_archivo_trazabilidad_rpa_oc

    opt Descarga de Plantilla
        Operador->>UI: Pulsa #btnExportFormato
        UI->>Ctrl: GET /getFormatoExcelCarga
        Ctrl-->>UI: Descarga binario Excel con cabeceras estándar
    end

    Operador->>UI: Selecciona archivo Excel y pulsa #loadFileData
    UI->>Ctrl: POST /procesarFileTrazabilidadOC (Multipart File)
    activate Ctrl
    Ctrl->>Ctrl: Validar MIME y parsear hoja Excel
    Ctrl->>Ctrl: makeHTMLTablaObservacion(objectExcel)
    Ctrl-->>UI: Retorna JSON con HTML de #data-table y total_validos
    deactivate Ctrl
    UI->>Operador: Muestra previsualización de 26 columnas con observaciones

    Operador->>UI: Pulsa #btnCargarMasivo
    UI->>UI: Abre modal #modalProgreso
    UI->>Ctrl: POST /cargaMasivaReporteTrazabilidadOC (arrayDataFile + File)
    activate Ctrl
    Ctrl->>Model: insertBatchReporteTrazabilidad(arrayDataFile)
    Model->>BD: INSERT BATCH INTO carga_ftp_trazabilidad_rpa_oc
    BD-->>Model: Filas insertadas confirmadas

    Ctrl->>Ctrl: regularizarRptaExitosas()
    Ctrl->>Model: getSolExitosasRPA()
    Model->>BD: SELECT solicitudes aprobadas por RPA
    BD-->>Model: Dataset de solicitudes exitosas
    Ctrl->>BD: UPDATE planobra (orden_compra, cesta, estado_sol_oc='ATENDIDO')
    Ctrl->>BD: UPDATE solicitud_orden_compra, itemplan_madre, pre_diseno
    Ctrl->>BD: INSERT INTO log_tramas_rpa_oc
    Ctrl-->>UI: Retorna JSON {error: 0, msj: 'Se cargó correctamente la información'}
    deactivate Ctrl

    UI->>UI: Cierra modal #modalProgreso
    UI-->>Operador: SweetAlert de carga masiva y regularización exitosa
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#btnExportFormato` | Botón Exportar Formato | Botón de Acción (`onclick`) | Genera y descarga dinámicamente la plantilla oficial en formato Excel. |
| `#fileTable` | Selector de Archivo Excel | Input File (`type="file"`) | Permite seleccionar la planilla `.xls` o `.xlsx` devuelta por el robot RPA. |
| `#loadFileData` | Botón Procesar Archivo | Botón de Acción (`onclick="procesarFile()"`) | Inicia la validación en memoria y renderizado de la tabla de observaciones. |
| `#data-table` | Grilla de Auditoría Previa | Tabla HTML Dinámica | Despliega los registros parseados con 26 columnas canónicas y diagnóstico de consistencia. |
| `#btnCargarMasivo` | Botón Carga Masiva | Botón de Acción (`onclick`) | Dispara la persistencia batch y la rutina de regularización transaccional. |
| `#modalProgreso` | Ventana Modal de Progreso | Contenedor Modal Bootstrap | Muestra visualmente la barra de avance mientras el backend procesa los lotes masivos. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `!isset($idUsuarioSession)` | Seguridad / TI | Bloqueo transaccional y redirección | "Su sesión ha expirado, ingrese nuevamente!!" |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 417) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Archivo No Seleccionado** | `MSG-FIJ-RPAOC-001` | `count($_FILES) == 0` | Soporte Operativo / Usuario | Cancelación inmediata | "Debe seleccionar un archivo para procesar data!!" |
| **Extensión de Archivo No Permitida** | `MSG-FIJ-RPAOC-002` | `!in_array($tipoArchivo, $arrayTipos)` | Soporte Operativo / Usuario | Cancelación por formato | "Sólo puede subir archivos de tipo excel (.xls , .xlsx)!!" |
| **Datos Nulos en Carga Masiva** | `MSG-FIJ-RPAOC-003` | `$arrayDataFile == null` | Integración / Frontend | Cancelación y sugerencia de refresco | "No se pudo cargar la información a subir, refresque la página..." |
| **Fallo en Inserción Batch** | `MSG-FIJ-RPAOC-004` | Error en `insertBatchReporteTrazabilidad` | Base de Datos / TI | Detención de flujo y captura de error | Mensaje devuelto por la base de datos |
| **Error en Regularización de Solicitudes** | `MSG-FIJ-RPAOC-005` | Error en `regularizarRptaExitosas()` | Motor Transaccional / TI | Aborto y captura de excepción | Mensaje descriptivo de la discrepancia de regularización |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo procesamiento de respuestas RPA debe auditarse en `log_tramas_rpa_oc` con el identificador del robot (`idUsuarioRPA = 2141`), timestamp de procesamiento, comentario de éxito/fallo y mensaje SRM.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede interactuar con la consola de trazabilidad RPA ni desencadenar la regularización de órdenes sin credenciales válidas y perfil autorizado bajo el Permiso DB `417`.
* **RN-FIJ-001 (Consistencia de Órdenes de Compra RPA y Regularización Multidominio):** Las respuestas exitosas del robot SAP deben sincronizarse atómicamente asignando el número de OC, posición 1, cesta y costo real en `planobra`, transicionando el estado de la solicitud a `ATENDIDO` y habilitando las compuertas de cambio de estado hacia diseño u obra según el flujo del subproyecto.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Pre-validación Interactiva de Trazabilidad RPA OC (`HU-FIJ-255`)
* **Propósito Operativo:** Permitir al operador cargar una planilla Excel procesada por el robot SAP y auditar en pantalla la consistencia de cada fila antes de comprometer los cambios en la base de datos.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `417`.
  - Archivo Excel con extensión `.xls` o `.xlsx`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar extensión y tipo MIME.
  - Parsear datos mediante `makeHTMLTablaObservacion()`.
  - Presentar la grilla de 26 columnas con conteo de registros válidos y observados.
* **Resultado y Efecto de Negocio:**
  - Previsualización auditada para evitar corrupción de datos en producción.
* 📌 *Traza Legacy de Verificación:* Métodos `procesarFileTrazabilidadOC()` y `makeHTMLTablaObservacion()` en `C_carga_archivo_trazabilidad_rpa_oc.php`.

#### Capacidad 2: Carga Masiva y Regularización Multidominio de OCs (`HU-FIJ-256`)
* **Propósito Operativo:** Persistir en bloque los registros validados y regularizar de forma automática las solicitudes de OC en los dominios CAPEX, OPEX e Itemplan Madre.
* **Criterios de Entrada:**
  - Existencia de registros válidos confirmados en la fase de pre-validación.
* **Lógica de Decisión y Reglas de Negocio:**
  - Insertar batch en `carga_ftp_trazabilidad_rpa_oc`.
  - Ejecutar `regularizarRptaExitosas()`.
  - Para solicitudes de creación, asociar OC, cesta y costo real SAP; pasar solicitud a `ATENDIDO` y actualizar estado de la obra.
  - Para solicitudes de edición o anulación, regularizar las bolsas y estados correspondientes.
  - Registrar traza en `log_tramas_rpa_oc`.
* **Resultado y Efecto de Negocio:**
  - Obras regularizadas con compromisos financieros en SAP listadas para ejecución o liquidación.
* 📌 *Traza Legacy de Verificación:* Métodos `cargaMasivaReporteTrazabilidadOC()` y `regularizarRptaExitosas()` en `C_carga_archivo_trazabilidad_rpa_oc.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las órdenes regularizadas alimentan directamente los módulos de Asignación de Contratas, Creación de POs de Mano de Obra/Materiales y la Certificación de Obras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador de soporte cuenta con sesión activa y un archivo Excel de respuestas RPA válido,  
  *cuando* selecciona el archivo en `#fileTable`, procesa la pre-validación y confirma la carga masiva en `#btnCargarMasivo`,  
  *entonces* el sistema inserta los registros en `carga_ftp_trazabilidad_rpa_oc`, ejecuta la regularización multidominio en `planobra`, registra el log en `log_tramas_rpa_oc` y despliega la notificación de éxito.

* **Escenario de Excepción (Formato Inválido):**  
  *Dado que* el usuario intenta subir un archivo con formato distinto a Excel (.xls / .xlsx),  
  *cuando* pulsa `#loadFileData`,  
  *entonces* el sistema captura la discrepancia de tipo MIME, aborta el procesamiento y muestra el mensaje `"Sólo puede subir archivos de tipo excel (.xls , .xlsx)!!"`.
