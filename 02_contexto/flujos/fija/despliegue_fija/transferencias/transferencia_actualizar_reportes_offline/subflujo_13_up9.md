---
flow_id: "FL-FIJ-SUB-UP9"
name: "Lote 13: Extracción y Generación de Detalleplan Bloque 1 (PO Clásicas)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-RT-RELOADALLREPORT"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-255"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/up9"
  permission_db_id: N/A
  controller: "cf_tranferencias/C_tranferencia_wu/upload9"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_up9.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 13: Extracción y Generación de Detalleplan Bloque 1 (PO Clásicas) (`/up9`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-UP9`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Trazabilidad de POs y Obras)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu.php` -> `upload9()`  
> **Ruta Endpoint AJAX:** `/up9` | **Progreso en Pipeline:** `60%`  
> **Dataset Físico Relacionado:** Archivo CSV DetallePlan Bloque 1 (`PATH_FILE_UPLOAD_DETALLE_PLAN`)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/up9` conforma el **Lote 13 (60%)** de la secuencia batch orquestada en la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en:
1. Extraer el primer bloque masivo del maestro consolidado de DetallePlan mediante la rutina `crearCSVDetallePlan()`.
2. Identificar y cruzar todas las Órdenes de Pedido/Trabajo (`detalleplan.poCod`) que **no** forman parte del modelo paquetizado moderno (`detalleplan.poCod NOT IN (SELECT codigo_po FROM planobra_po)`), correspondiendo al universo de POs clásicas/históricas enlazadas con `web_unificada`.
3. Cruzar los atributos clave de obra: Itemplan, Área funcional, Proyecto, Subproyecto, Fase, SISEGO/Troba, Fechas de Hito (Inicio, Prevista, Liquidación, Cancelación), Estados de Innova, Jefatura, Zonal, MDF, Grafo, Empresa Colaboradora (EECC), Valorizaciones de MO y Materiales, Vale de Reserva (VR), Estado Plan, Subestado Trunco, Distrito y códigos presupuestales PEP 1 y PEP 2.
4. Crear y sobrescribir el archivo maestro de reporte en la ruta física configurada por `PATH_FILE_UPLOAD_DETALLE_PLAN` con cabecera canónica separada por tabulaciones (`\t`).
5. Registrar la bitácora transaccional en `log_tranferencia_wu` con la descripción `'termino de cargar upload9'`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Control de Obras / EECC |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono del Lote 13 (Paso 60%)** | **A / R** | C | **S** | I |
| **2. Consulta y Filtrado de POs Clásicas** | I | I | **A / R** | I |
| **3. Generación y Sobrescritura de DetallePlan (TSV)** | I | I | **A / R** | I |
| **4. Registro de Auditoría y Bitácora** | I | I | **A / R** | I |
| **5. Retorno de Estado y Notificación a Consola** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Contexto Organizacional y Filtros:** Si el perfil es Empresa Colaboradora (`idPerfilSession == 6`), se restringe a las obras de su contrata (`eeccSession`); en caso contrario, se aplican las zonales asignadas (`zonasSession`).
3. **Precedencia en Pipeline:** Completitud previa exitosa de los lotes 01 al 12 (hasta `/up7` al 55%).
4. **Acceso a Filesystem:** Permisos de escritura y espacio suficiente para sobreescribir el archivo en `PATH_FILE_UPLOAD_DETALLE_PLAN`.

### 2.2 Estructura del Archivo DetallePlan Bloque 1 (`PATH_FILE_UPLOAD_DETALLE_PLAN`)
El archivo plano generado por `crearCSVDetallePlan()` utiliza tabulaciones (`\t`) como delimitador:

| Posición | Encabezado en Archivo Plano | Campo / Origen de Datos | Tipo de Dato | Descripción Funcional |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `detalleplan.itemPlan` | VARCHAR(13) | Código único de la obra en PlanObra. |
| 02 | `PO` | `detalleplan.poCod` | VARCHAR(30) | Código de la Orden de Pedido / Trabajo. |
| 03 | `AREA` | `area.areaDesc` | VARCHAR(50) | Área técnica asociada a la estación de trabajo. |
| 04 | `PROYECTO` | `proyecto.proyectoDesc` | VARCHAR(100) | Macroproyecto de despliegue. |
| 05 | `SUBPROYECTO` | `subproyecto.subProyectoDesc` | VARCHAR(100) | Tipología o subproyecto específico. |
| 06 | `FASE` | `fase.faseDesc` | VARCHAR(50) | Año fiscal o fase presupuestal de la obra. |
| 07 | `SISEGO TROBA` | `planobra.indicador` | VARCHAR(100) | Identificador de enlace troba o código SISEGO. |
| 08 | `FECHA CREACION IP` | `DATE(planobra.fecha_creacion)` | DATE | Fecha de alta registral del Itemplan. |
| 09 | `FECHA INICIO` | `planobra.fechaInicio` | DATE | Fecha de inicio programada o real de la obra. |
| 10 | `FECHA PREVISTA` | `planobra.fechaPrevEjec` | DATE | Fecha meta de finalización de trabajos. |
| 11 | `FECHA TERMINO` | `planobra.fechaEjecucion` | DATE | Fecha de cierre o término operativo de obra. |
| 12 | `FECHA CANCELACION` | `planobra.fechaCancelacion` | DATE | Fecha de anulación si el Itemplan fue cancelado. |
| 13 | `FECHA PRE LIQUIDACION`| `DATE(planobra.fechaPreLiquidacion)` | DATE | Fecha de liquidación técnica preliminar. |
| 14 | `ESTADO` | `web_unificada.est_innova` | VARCHAR(50) | Estado formal de la PO en Innova/Sistemas legacy. |
| 15 | `TITULO` | `web_unificada.titulo_trabajo` | VARCHAR(255) | Glosa descriptiva de las labores de la PO. |
| 16 | `JEFATURA` | `web_unificada.jefatura` | VARCHAR(50) | Jefatura zonal de supervisión. |
| 17 | `ZONAL` | `web_unificada.zonal` | VARCHAR(50) | Región operativa territorial. |
| 18 | `MDF` | `web_unificada.mdf` | VARCHAR(50) | Central telefónica o distribuidor principal (MDF). |
| 19 | `GRAFO` | `web_unificada.grafo` | VARCHAR(50) | Identificador de enlace o grafo de red. |
| 20 | `EMP. COLABORADORA` | `web_unificada.eecc` | VARCHAR(100) | Contratista adjudicada a la PO. |
| 21 | `VALORIZ MANO DE OBRA` | `web_unificada.valoriz_m_o` | DECIMAL(12,2) | Importe económico valorizado en MO. |
| 22 | `VALORIZ MATERIAL` | `web_unificada.valoriz_material` | DECIMAL(12,2) | Importe económico valorizado en materiales. |
| 23 | `VR` | `web_unificada.vr` | VARCHAR(20) | Número o identificador de Vale de Reserva. |
| 24 | `FECHA ULT. ESTADO` | `web_unificada.f_ult_est` | DATE / VARCHAR | Fecha del último cambio de situación de la PO. |
| 25 | `FECHA CREACION` | `web_unificada.f_creac_prop` | DATE / VARCHAR | Fecha de emisión de la orden en sistemas fuente. |
| 26 | `USUARIO` | `web_unificada.usu_registro` | VARCHAR(50) | Usuario de red responsable del registro. |
| 27 | `ESTADO PLAN` | `estadoplan.estadoPlanDesc` | VARCHAR(50) | Estado global del Itemplan en PlanObra. |
| 28 | `SUBESTADO TRUNCO` | `et.estadoPlanDesc` | VARCHAR(50) | Motivo de paralización si está trunco. |
| 29 | `DISTRITO` | `central.distrito` | VARCHAR(100) | Distrito jurisdiccional de la central. |
| 30 | `PEP 1` | `detalleplan.pep1` | VARCHAR(30) | Código de imputación presupuestal PEP elemento 1. |
| 31 | `PEP 2` | `detalleplan.pep2` | VARCHAR(30) | Código de imputación presupuestal PEP elemento 2. |
| 32 | `FECHA REG VR` | `''` (Vacío en Bloque 1) | VARCHAR(10) | Reservado para complementación posterior. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 13
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/up9` como el paso índice `12` del pipeline (`i = 12`).
2. **Paso 2 (Extracción de Contexto de Sesión):** Se obtienen `$user`, `$zonas`, `$idEmpresaColab` e `$idPerfil` a través de la sesión de CodeIgniter.
3. **Paso 3 (Extracción de Registros):** Invocación a `$this->m_extractor->getDetallePlan($zonas, $idEmpresaColab)`. La consulta filtra exclusivamente órdenes clásicas (`detalleplan.poCod NOT IN (SELECT codigo_po FROM planobra_po)`).
4. **Paso 4 (Creación y Sobrescritura de Archivo TSV):** Si el cursor contiene registros (`count($detalleplan->result()) > 0`), se abre el archivo en modo sobrescritura (`fopen(PATH_FILE_UPLOAD_DETALLE_PLAN, "w")`), se escribe la fila de cabecera con los 32 campos tabulados y se recorre cada tupla formateando y convirtiendo la codificación a UTF-8/ISO con `utf8_decode()`.
5. **Paso 5 (Cierre de Stream de Archivo):** Finalizada la escritura, se ejecuta `fclose($file)`.
6. **Paso 6 (Registro en Bitácora Transaccional):** Se invoca a `$this->m_utils->insertarLOGTransWU()` registrando la entrada con descripción `'termino de cargar upload9'` y la fecha/hora actual en `log_tranferencia_wu`.
7. **Paso 7 (Respuesta a Consola):** El controlador retorna la respuesta en formato JSON `{error: EXIT_SUCCESS}`, actualizando la consola web con el mensaje de confirmación y avanzando el progreso al 60%.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 13 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 13"]
        A["Recibir Invocación POST /up9"] --> B["Extraer idPersonaSession, idPerfilSession, zonasSession"]
    end

    subgraph FILTRADO_PERFIL["Evaluación de Filtros de Usuario"]
        B --> C{"¿idPerfil == 6 (EECC)?"}
        C -- "Sí" --> D["Asignar idEmpresaColab = eeccSession"]
        C -- "No" --> E["Asignar idEmpresaColab = vacío y aplicar zonasSession"]
        D --> F["Preparar Consulta de Extracción"]
        E --> F
    end

    subgraph EXTRACCION["Extracción de POs Clásicas"]
        F --> G["Invocar m_extractor->getDetallePlan()"]
        G --> H["Filtrar poCod NOT IN (SELECT codigo_po FROM planobra_po)"]
        H --> I{"¿Dataset > 0 registros?"}
    end

    subgraph GENERACION_TSV["Escritura en Filesystem"]
        I -- "Sí" --> J["Abrir fopen(PATH_FILE_UPLOAD_DETALLE_PLAN, 'w')"]
        J --> K["Escribir Cabecera Canónica con 32 Columnas"]
        K --> L["Iterar Cursor y Escribir Registros con utf8_decode()"]
        L --> M["Cerrar Stream fclose()"]
        M --> N["Proceder a Bitácora"]
        I -- "No" --> N
    end

    subgraph BITACORA["Auditoría y Cierre"]
        N --> O["Invocar m_utils->insertarLOGTransWU()"]
        O --> P["Insertar en log_tranferencia_wu 'termino de cargar upload9'"]
        P --> Q["Retornar error = 0 a Consola Web"]
    end

    subgraph EXCEPCION["Gestión de Excepciones"]
        G -.->|Error SQL / Conexión| R["Capturar Exception"]
        J -.->|Error I/O Filesystem| R
        R --> S["Retornar error = 1 y msj a Consola"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu (upload9)
    participant Extractor as M_extractor
    participant DB as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_DETALLE_PLAN)
    participant Utils as M_utils

    UI->>Ctrl: POST /up9 (Lote 13 - 60%)
    activate Ctrl
    Ctrl->>Ctrl: Extrae credenciales y filtros de sesión
    Ctrl->>Extractor: getDetallePlan(zonas, idEmpresaColab)
    Extractor->>DB: Query POs clásicas (NOT IN planobra_po)
    DB-->>Extractor: Dataset de DetallePlan Bloque 1
    alt Registros encontrados (> 0)
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_DETALLE_PLAN, "w")
        Ctrl->>FS: fputcsv(Cabeceras TSV 32 columnas)
        loop Por cada fila del cursor
            Ctrl->>FS: fputcsv(Registro formateado en TSV)
        end
        Ctrl->>FS: fclose()
        Ctrl->>Utils: insertarLOGTransWU("termino de cargar upload9")
        Utils->>DB: INSERT INTO log_tranferencia_wu
        Ctrl-->>UI: JSON {error: 0, msj: "Generando ultimo archivo Detalleplan..."}
    else Sin registros en BD
        Ctrl->>Utils: insertarLOGTransWU("termino de cargar upload9")
        Ctrl-->>UI: JSON {error: 0, msj: "Sin registros para exportar"}
    end
    deactivate Ctrl
    UI->>UI: Actualiza EasyPieChart a 60% y agrega fila en grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Elemento UI / Pantalla | Selector / ID Físico | Evento / Script JS | Endpoint Backend / Controlador | Impacto en Tablas BD |
|---|---|---|---|---|
| Botón Disparador | `v_tranferencia_wu_reload_reports.php` | `generarArchivosCSV2() -> ejecutarAccionesSecuenciales()` | `POST /up9` | `detalleplan, planobra, web_unificada, log_tranferencia_wu` |
| Indicador de Progreso Lote 13 | `.easy-pie-chart` / `#valuePie` | `update('60')` | Callback AJAX Success | Actualización visual al 60% en consola |
| Grilla de Resultados | `#tablaMensajesAcciones` | `agregarMensajeAccion('Generando ultimo archivo Detalleplan...', ...)` | Retorno JSON `{error: 0}` | Inserción de estado en tabla interactiva |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Fallo en Extracción o I/O** | `MSG-FIJ-UP9-001` | Excepción en `crearCSVDetallePlan()` | Infraestructura / Filesystem | Captura de excepción y reporte | "Error interno, al crear archivo detalleplan" |
| **Fallo en Registro de Log** | `MSG-FIJ-UP9-002` | Error al insertar en `log_tranferencia_wu` | Base de Datos PlanObra | Retorno de error | "Error al registrar la bitácora de auditoría." |
| **Fallo de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda generación masiva de archivos de reporte debe registrarse en la tabla de auditoría `log_tranferencia_wu`, asociando fecha, hora y usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de extracción masiva puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Órdenes de Trabajo Clásicas y Web Unificada):** El Bloque 1 de DetallePlan debe incluir exclusivamente aquellas órdenes de trabajo que no pertenecen al esquema de PO moderno (`detalleplan.poCod NOT IN (SELECT codigo_po FROM planobra_po)`), asegurando que los campos de estado (`est_innova`), valorizaciones y fechas provengan directamente de la conciliación con `web_unificada`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Generación Masiva de Detalleplan para POs Clásicas (`HU-FIJ-255`)
* **Propósito Operativo:** Generar el primer bloque del consolidado de DetallePlan correspondiente a las POs históricas y de transición no paquetizadas, sentando la base del archivo plano que será complementado en los lotes subsiguientes.
* **Criterios de Entrada:**
  - Petición HTTP POST hacia `/up9` con sesión activa.
  - Permisos de lectura sobre el maestro de obras y tablas de Web Unificada.
* **Lógica de Decisión y Reglas de Negocio:**
  - Consultar órdenes de trabajo clásicas con `m_extractor->getDetallePlan()`.
  - Abrir el archivo en modo sobrescritura (`"w"`).
  - Volcar las cabeceras canónicas del reporte con 32 columnas tabuladas.
  - Escribir fila a fila los registros transformando codificación a UTF-8/ISO.
  - Registrar evento en `log_tranferencia_wu`.
  - Responder `{error: 0}` y avanzar pipeline al 60%.
* **Resultado y Efecto de Negocio:**
  - Archivo `PATH_FILE_UPLOAD_DETALLE_PLAN` creado con la cabecera y el Bloque 1 de POs clásicas.
  - Progreso global incrementado al 60%.
* 📌 *Traza Legacy de Verificación:* Método `upload9()` y `crearCSVDetallePlan()` en `C_tranferencia_wu.php`, y `getDetallePlan()` en `m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este archivo generado es complementado directamente por el Lote 14 (`/up10`), el cual añade en modo append (`"a"`) el Bloque 2 correspondiente a las POs paquetizadas del modelo moderno `planobra_po`.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen registros de POs clásicas en `detalleplan`,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 12 y ejecuta `/up9`,  
  *entonces* se extrae el dataset, se crea el archivo TSV sobrescribiendo versiones previas, se inserta el log en `log_tranferencia_wu` y el sistema retorna `{error: 0}` avanzando el progreso al 60%.

* **Escenario de Excepción (Fallo de Escritura en Disco):**  
  *Dado que* el directorio destino no cuenta con permisos de escritura o el disco se encuentra lleno,  
  *cuando* se ejecuta `/up9`,  
  *entonces* el sistema captura el error de I/O, aborta la operación, responde con `{error: 1, msj: "Error interno, al crear archivo detalleplan"}` y detiene el avance del pipeline.
