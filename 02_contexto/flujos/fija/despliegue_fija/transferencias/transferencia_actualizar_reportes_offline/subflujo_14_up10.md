---
flow_id: "FL-FIJ-SUB-UP10"
name: "Lote 14: Extracción y Anexado de Detalleplan Bloques 2 y 3 (PO Modernas y Paquetizadas)"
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
  route: "/up10"
  permission_db_id: N/A
  controller: "cf_tranferencias/C_tranferencia_wu/upload10"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_up10.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 14: Extracción y Anexado de Detalleplan Bloques 2 y 3 (PO Modernas y Paquetizadas) (`/up10`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-UP10`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Trazabilidad Integral de POs y Proyectos)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu.php` -> `upload10()`  
> **Ruta Endpoint AJAX:** `/up10` | **Progreso en Pipeline:** `65%`  
> **Dataset Físico Relacionado:** Maestro Consolidado DetallePlan (`PATH_FILE_UPLOAD_DETALLE_PLAN`) en modo append (`"a"`)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/up10` constituye el **Lote 14 (65%)** de la cadena secuencial batch ejecutada desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en:
1. Extraer y anexar al archivo maestro de DetallePlan (`PATH_FILE_UPLOAD_DETALLE_PLAN`) el universo de Órdenes de Pedido (PO) gestionadas bajo el modelo transaccional moderno (`planobra_po`).
2. Ejecutar la rutina `crearCSVDetallePlan2()` (Bloque 2), extrayendo las POs con código de año reciente (`SUBSTR(dp.poCod,1,4) = '2019'`) gestionadas en centrales físicas estándar y proyectos de Crecimiento Vertical (`idEmpresaColabCV`).
3. Ejecutar la rutina `crearCSVDetallePlan3()` (Bloque 3), extrayendo las POs de obras paquetizadas (`po.paquetizado_fg IN (1, 2)`) asociadas a centrales paquetizadas (`pqt_central`), resolviendo de forma atómica la fecha de registro del Vale de Reserva desde el log de auditoría (`log_planobra_po.idPoEstado = 3`) y las imputaciones presupuestales PEP 1 y PEP 2 según el tipo de área (Mano de Obra o Materiales).
4. Escribir los registros en modo append (`"a"`) respetando la estructura tabular canónica iniciada por el Lote 13 (`/up9`).
5. Registrar la trazabilidad del proceso en `log_tranferencia_wu` con la descripción `'termino de cargar upload10'`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Control de Obras / EECC |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono del Lote 14 (Paso 65%)** | **A / R** | C | **S** | I |
| **2. Extracción y Append Bloque 2 (Centrales Estándar)** | I | I | **A / R** | I |
| **3. Extracción y Append Bloque 3 (Paquetizadas)** | I | I | **A / R** | I |
| **4. Registro de Auditoría y Bitácora** | I | I | **A / R** | I |
| **5. Retorno de Estado y Notificación a Consola** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Completitud exitosa de los lotes 01 al 13 (específicamente `/up9` al 60%, que inicializa el archivo `PATH_FILE_UPLOAD_DETALLE_PLAN` con cabeceras).
3. **Existencia del Archivo Base:** El archivo físico `PATH_FILE_UPLOAD_DETALLE_PLAN` debe existir en el filesystem con permisos de escritura append (`"a"`).
4. **Consistencia de Tablas Base:** Integridad referencial en `detalleplan`, `planobra_po`, `log_planobra_po`, `planobra`, `central` y `pqt_central`.

### 2.2 Estructura y Mapeo de Campos de las POs Modernas
Las rutinas `crearCSVDetallePlan2()` y `crearCSVDetallePlan3()` anexan registros respetando el formato delimitado por tabulaciones (`\t`):

| Posición | Campo en DetallePlan | Origen Bloque 2 (Estándar) | Origen Bloque 3 (Paquetizado) | Descripción Funcional |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `dp.itemplan` | `dp.itemplan` | Código único de la obra en PlanObra. |
| 02 | `PO` | `dp.poCod` | `dp.poCod` | Código de la Orden de Pedido en `planobra_po`. |
| 03 | `AREA` | `a.areaDesc` | `a.areaDesc` | Área técnica asignada a la estación. |
| 04 | `PROYECTO` | `p.proyectoDesc` | `p.proyectoDesc` | Denominación del proyecto corporativo. |
| 05 | `SUBPROYECTO` | `sp.subProyectoDesc` | `sp.subProyectoDesc` | Nombre del subproyecto específico. |
| 06 | `FASE` | `f.faseDesc` | `f.faseDesc` | Fase presupuestal anual. |
| 07 | `SISEGO TROBA` | `po.indicador` | `po.indicador` | Código de enlace SISEGO o troba. |
| 08 | `FECHA CREACION IP` | `DATE(po.fecha_creacion)` | `DATE(po.fecha_creacion)` | Fecha de registro inicial de la obra. |
| 09 | `FECHA INICIO` | `po.fechaInicio` | `po.fechaInicio` | Fecha de arranque de los trabajos. |
| 10 | `FECHA PREVISTA` | `po.fechaPrevEjec` | `po.fechaPrevEjec` | Fecha compromiso de finalización. |
| 11 | `FECHA TERMINO` | `po.fechaEjecucion` | `po.fechaEjecucion` | Fecha real de término de ejecución. |
| 12 | `FECHA CANCELACION` | `po.fechaCancelacion` | `po.fechaCancelacion` | Fecha de anulación de obra. |
| 13 | `FECHA PRE LIQUIDACION`| `DATE(po.fechaPreLiquidacion)` | `DATE(po.fechaPreLiquidacion)` | Fecha de pre-liquidación técnica. |
| 14 | `ESTADO` | `UPPER(poe.estado)` | `UPPER(poe.estado)` | Estado formal de la PO en `po_estado`. |
| 15 | `TITULO` | `'-'` | `'-'` | Sin descripción libre en PO moderna. |
| 16 | `JEFATURA` | `c.jefatura` | `c.jefatura` | Jefatura zonal responsable. |
| 17 | `ZONAL` | `z.zonalDesc` | `z.zonalDesc` | Zonal operativa. |
| 18 | `MDF` | `c.codigo` | `c.codigo` | Código de central telefónica / MDF. |
| 19 | `GRAFO` | `ppo.grafo` (si estado $\in [3..6]$) | `ppo.grafo` (si estado $\in [3..6]$) | Grafo SAP asociado a la orden. |
| 20 | `EMP. COLABORADORA` | `ec.empresaColabDesc` | `ec.empresaColabDesc` | Empresa colaboradora contratista adjudicada. |
| 21 | `VALORIZ MANO DE OBRA` | `ppo.costo_total` (si area=MO) | `ppo.costo_total` (si area=MO) | Costo total valorizado de Mano de Obra. |
| 22 | `VALORIZ MATERIAL` | `ppo.costo_total` (si area=MAT) | `ppo.costo_total` (si area=MAT) | Costo total valorizado de Materiales. |
| 23 | `VR` | `ppo.vale_reserva` | `ppo.vale_reserva` | Número identificador de Vale de Reserva. |
| 24 | `FECHA ULT. ESTADO` | `lppo.fecha_registro` | `lppo.fecha_registro` | Fecha del último cambio de estado registrado en log. |
| 25 | `FECHA CREACION` | `ppo.fechaRegistro` | `ppo.fechaRegistro` | Fecha de emisión de la orden en `planobra_po`. |
| 26 | `USUARIO` | `u.usuario` | `u.usuario` | Usuario creador de la PO. |
| 27 | `ESTADO PLAN` | `ep.estadoPlanDesc` | `ep.estadoPlanDesc` | Estado general del Itemplan. |
| 28 | `SUBESTADO TRUNCO` | `''` / Omitido | `''` / Omitido | N/A en modelo moderno. |
| 29 | `DISTRITO` | `c.distrito` | `c.distrito` | Distrito geográfico de la central. |
| 30 | `PEP 1` | Resuelto por Tipo de Área / PEP | Resuelto por Tipo de Área / PEP | Imputación presupuestal PEP 1. |
| 31 | `PEP 2` | Resuelto por Tipo de Área / PEP | Resuelto por Tipo de Área / PEP | Imputación presupuestal PEP 2. |
| 32 | `FECHA REG VR` | `lpv.fecha_registro` | `lpv.fecha_registro` (`idPoEstado = 3`) | Fecha formal de aprobación del vale en el log. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 14
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/up10` como el paso índice `13` del pipeline (`i = 13`).
2. **Paso 2 (Extracción Bloque 2 - POs Centrales Estándar):** El controlador invoca `$this->crearCSVDetallePlan2()`, ejecutando `m_extractor->getDetallePlan2()`. Si el dataset contiene registros, abre `PATH_FILE_UPLOAD_DETALLE_PLAN` en modo append (`"a"`), escribe secuencialmente cada registro formateado con `utf8_decode()` y cierra el archivo.
3. **Paso 3 (Validación de Transición):** Se evalúa `$resultado['error'] == EXIT_SUCCESS`. Si el Bloque 2 finalizó correctamente, se procede de inmediato con el Bloque 3.
4. **Paso 4 (Extracción Bloque 3 - POs Paquetizadas):** Invocación a `$this->crearCSVDetallePlan3()`, ejecutando `m_extractor->getDetallePlan3()`. Abre `PATH_FILE_UPLOAD_DETALLE_PLAN` en modo append (`"a"`), añade las órdenes paquetizadas cruzadas con los datos de `pqt_central` y cierra el archivo.
5. **Paso 5 (Registro de Bitácora Transaccional):** Se obtiene la fecha actual vía `$this->m_utils->fechaActual()` y se registra en `log_tranferencia_wu` con la glosa `'termino de cargar upload10'`.
6. **Paso 6 (Respuesta a Consola):** El controlador responde `{error: EXIT_SUCCESS}`, actualizando la consola web con el mensaje informativo y avanzando la barra de progreso al 65%.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 14 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 14"]
        A["Recibir Invocación POST /up10"] --> B["Validar Sesión Activa"]
    end

    subgraph BLOQUE2["Procesamiento Bloque 2 (Centrales Estándar)"]
        B --> C["Invocar crearCSVDetallePlan2()"]
        C --> D["Consultar m_extractor->getDetallePlan2()"]
        D --> E{"¿Existen Registros Bloque 2?"}
        E -- "Sí" --> F["Abrir fopen(..., 'a') y anexar registros"]
        E -- "No" --> G["Omitir Escritura Bloque 2"]
        F --> H["Cerrar fclose() y retornar EXIT_SUCCESS"]
        G --> H
    end

    subgraph BLOQUE3["Procesamiento Bloque 3 (Obras Paquetizadas)"]
        H --> I{"¿Bloque 2 Exitoso?"}
        I -- "Sí" --> J["Invocar crearCSVDetallePlan3()"]
        J --> K["Consultar m_extractor->getDetallePlan3()"]
        K --> L{"¿Existen Registros Bloque 3?"}
        L -- "Sí" --> M["Abrir fopen(..., 'a') y anexar registros"]
        L -- "No" --> N["Omitir Escritura Bloque 3"]
        M --> O["Cerrar fclose() y retornar EXIT_SUCCESS"]
        N --> O
    end

    subgraph BITACORA["Auditoría y Cierre"]
        O --> P["Obtener fechaActual()"]
        P --> Q["Insertar log_tranferencia_wu 'termino de cargar upload10'"]
        Q --> R["Retornar error = 0 al Cliente AJAX"]
    end

    subgraph EXCEPCION["Gestión de Excepciones"]
        I -- "No" --> S["Interrumpir Pipeline"]
        C -.->|Error SQL / IO| S
        J -.->|Error SQL / IO| S
        S --> T["Retornar error = 1 y msj a Consola"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu (upload10)
    participant Extractor as M_extractor
    participant DB as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_DETALLE_PLAN)
    participant Utils as M_utils

    UI->>Ctrl: POST /up10 (Lote 14 - 65%)
    activate Ctrl
    Ctrl->>Extractor: getDetallePlan2()
    Extractor->>DB: Query Bloque 2 (Centrales Estándar)
    DB-->>Extractor: Dataset Bloque 2
    alt Registros Bloque 2 > 0
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_DETALLE_PLAN, "a")
        loop Por cada fila Bloque 2
            Ctrl->>FS: fputcsv(Fila TSV Bloque 2)
        end
        Ctrl->>FS: fclose()
    end
    Ctrl->>Extractor: getDetallePlan3()
    Extractor->>DB: Query Bloque 3 (Obras Paquetizadas)
    DB-->>Extractor: Dataset Bloque 3
    alt Registros Bloque 3 > 0
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_DETALLE_PLAN, "a")
        loop Por cada fila Bloque 3
            Ctrl->>FS: fputcsv(Fila TSV Bloque 3)
        end
        Ctrl->>FS: fclose()
    end
    Ctrl->>Utils: insertarLOGTransWU("termino de cargar upload10")
    Utils->>DB: INSERT INTO log_tranferencia_wu
    Ctrl-->>UI: JSON {error: 0, msj: "1 - Generando archivos up10..."}
    deactivate Ctrl
    UI->>UI: Actualiza EasyPieChart a 65% y registra fila en grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Elemento UI / Pantalla | Selector / ID Físico | Evento / Script JS | Endpoint Backend / Controlador | Impacto en Tablas BD |
|---|---|---|---|---|
| Botón Disparador | `v_tranferencia_wu_reload_reports.php` | `generarArchivosCSV2() -> ejecutarAccionesSecuenciales()` | `POST /up10` | `detalleplan, planobra_po, log_planobra_po, log_tranferencia_wu` |
| Indicador de Progreso Lote 14 | `.easy-pie-chart` / `#valuePie` | `update('65')` | Callback AJAX Success | Actualización visual a 65% en consola |
| Grilla de Resultados | `#tablaMensajesAcciones` | `agregarMensajeAccion('1 - Generando archivos up10...', ...)` | Retorno JSON `{error: 0}` | Inserción de estado en tabla interactiva |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Fallo en Extracción Bloque 2** | `MSG-FIJ-UP10-001` | Excepción en `crearCSVDetallePlan2()` | Base de Datos / Backend | Interrupción y reporte | "Error interno, al crear archivo detalleplan" |
| **Fallo en Extracción Bloque 3** | `MSG-FIJ-UP10-002` | Excepción en `crearCSVDetallePlan3()` | Base de Datos / Backend | Interrupción y reporte | "Error interno, al crear archivo detalleplan" |
| **Fallo en Registro de Auditoría** | `MSG-FIJ-UP10-003` | Error en `insertarLOGTransWU()` | Base de Datos PlanObra | Captura de error de BD | "Error al registrar la bitácora de auditoría." |
| **Fallo de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda operación de anexado de reportes debe quedar registrada en `log_tranferencia_wu`, vinculando fecha, hora y usuario ejecutor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de anexado masivo puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de POs Modernas, Paquetizadas y Vales de Reserva):** Las filas agregadas en los Bloques 2 y 3 deben pertenecer estrictamente al modelo `planobra_po`. La fecha de aprobación de Vale de Reserva debe resolverse desde `log_planobra_po` (estado 3), y los grafos de PO solo son visibles si la orden se encuentra en estados válidos (3, 4, 5 o 6).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Anexado de POs Modernas y Paquetizadas a DetallePlan (`HU-FIJ-255`)
* **Propósito Operativo:** Consolidar el archivo maestro de DetallePlan agregando las órdenes de trabajo modernas de tipo estándar y paquetizado, garantizando la completitud del 100% del universo de POs activas en el sistema.
* **Criterios de Entrada:**
  - Petición HTTP POST disparada hacia `/up10` con sesión activa.
  - Archivo `PATH_FILE_UPLOAD_DETALLE_PLAN` creado previamente por el paso `/up9`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ejecutar `getDetallePlan2()`. Si hay datos, anexar en modo append al archivo CSV.
  - Ejecutar `getDetallePlan3()`. Si hay datos, anexar en modo append al archivo CSV.
  - Registrar evento en `log_tranferencia_wu`.
  - Retornar `{error: 0}` y actualizar barra de progreso al 65%.
* **Resultado y Efecto de Negocio:**
  - Archivo maestro de DetallePlan completamente enriquecido con POs clásicas, modernas y paquetizadas.
  - Progreso global del pipeline incrementado al 65%.
* 📌 *Traza Legacy de Verificación:* Métodos `upload10()`, `crearCSVDetallePlan2()` y `crearCSVDetallePlan3()` en `C_tranferencia_wu.php`, y consultas en `m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo consolidado resultante es la fuente única de verdad consumida por los reportes ejecutivos de control de avance de obras, liquidaciones a contratistas EECC y tableros BI de gerencia.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe el archivo de DetallePlan iniciado en el paso anterior y la base de datos cuenta con órdenes en `planobra_po`,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 13 y ejecuta `/up10`,  
  *entonces* se extraen y anexan los registros de los Bloques 2 y 3, se registra el log en `log_tranferencia_wu` y el sistema retorna `{error: 0}` avanzando el progreso al 65%.

* **Escenario de Excepción (Fallo en Lectura de Órdenes Paquetizadas):**  
  *Dado que* la consulta `getDetallePlan3()` sufre un error de tiempo de espera o fallo SQL,  
  *cuando* se ejecuta `/up10`,  
  *entonces* el sistema captura la excepción, aborta la secuencia, devuelve `{error: 1, msj: "Error interno, al crear archivo detalleplan"}` y detiene el avance del pipeline.
