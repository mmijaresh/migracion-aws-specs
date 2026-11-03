---
flow_id: "FL-FIJ-SUB-UP20"
name: "Lote 15: Generación Dataset Maestro PlanObra 2.0 y Activaciones"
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
  route: "/up20"
  permission_db_id: N/A
  controller: "cf_tranferencias/C_tranferencia_wu/uploadPO2_0"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_up20.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 15: Generación Dataset Maestro PlanObra 2.0 y Activaciones (`/up20`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-UP20`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu.php` -> `uploadPO2_0()`  
> **Ruta Endpoint AJAX:** `/up20` | **Progreso en Pipeline:** `70%`  
> **Datasets Físicos Relacionados:** `download/planobra/planobraCSV.csv` y `PATH_FILE_REPORTE_ACTIVACIONES`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/up20` constituye el **Lote 70%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la consolidación integral del universo de obras de red fija bajo el modelo 2.0 (unificando obras tradicionales y paquetizadas con geolocalización, datos presupuestales y desgloses geográficos), volcar el dataset al archivo maestro `download/planobra/planobraCSV.csv` para refrescar la tabla de réplica `reporte_planobra` y `reporte_transferencia`, disparar el recálculo analítico de activaciones presupuestales mediante la función de base de datos `makeDataToReportActivaciones()`, y generar el archivo plano de Activaciones en `PATH_FILE_REPORTE_ACTIVACIONES`, registrando la bitácora secuencial de control en `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Servidor SAP / Filesystem |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Consolidación (Paso 70%)** | **A / R** | C | **S** | I |
| **2. Extracción y Volcado Maestro PlanObra 2.0** | I | I | **A / R** | **S** |
| **3. Carga Masiva a Réplica (reporte_planobra)** | I | I | **A / R** | I |
| **4. Ejecución de Cálculo makeDataToReportActivaciones()** | I | I | **A / R** | I |
| **5. Exportación de Reporte Activaciones y Auditoría** | I | I | **A / R** | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Disponibilidad de Datos Previos:** El pipeline debe haber ejecutado previamente los lotes de ingesta de infraestructura (Postes, Acometidas, CTOs, Terminales y Quiebres) garantizando la consistencia de datos de obra.
3. **Permisos en Filesystem:** Permisos de escritura en el directorio `download/planobra/` y en la ruta configurada en `PATH_FILE_REPORTE_ACTIVACIONES`.

### 2.2 Estructura del Archivo Origen y Mapeo Canónico de Reporte Activaciones
El proceso genera el archivo delimitado por tabuladores en `PATH_FILE_REPORTE_ACTIVACIONES` consultando `reporte_activaciones` con la siguiente estructura de campos normalizados:

| Posición | Columna en Archivo Exportado | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|
| 01 | `PEP1` | VARCHAR(30) | Elemento PEP principal del proyecto financiero en SAP. |
| 02 | `PEP2` | VARCHAR(30) | Elemento PEP secundario o nivel de asignación contable. |
| 03 | `GRAFO` | VARCHAR(30) | Grafo operativo asociado a la red de actividades en SAP. |
| 04 | `PLAN` | DECIMAL(12,2) | Monto presupuestado planificado para la obra. |
| 05 | `PRESUPUESTO` | DECIMAL(12,2) | Presupuesto total asignado a nivel de grafo/PEP. |
| 06 | `REAL` | DECIMAL(12,2) | Monto real ejecutado y contabilizado. |
| 07 | `COMPROMETIDO` | DECIMAL(12,2) | Monto comprometido en órdenes de compra vigentes. |
| 08 | `PLANRESORD` | DECIMAL(12,2) | Saldo de planificación reservada en órdenes SAP. |
| 09 | `ASIGNADO` | DECIMAL(12,2) | Total asignado operativo para liquidación. |
| 10 | `NULO` | DECIMAL(12,2) | Monto anulado o liberado contablemente. |
| 11 | `DISPONIBLE` | DECIMAL(12,2) | Saldo presupuestal disponible (`Presupuesto - Real - Comprometido`). |
| 12 | `TIPO` | VARCHAR(20) | Tipología del componente presupuestal (Material / MO). |
| 13 | `PTR` | VARCHAR(50) | Código de la Solicitud de Pago a Contratistas (PTR). |
| 14 | `COSTO TOTAL` | DECIMAL(12,2) | Costo acumulado liquidado en la intervención técnica. |
| 15 | `ESTADO` | VARCHAR(30) | Estado administrativo/operativo de la activación. |
| 16 | `ITEMPLAN` | VARCHAR(13) | Código alfanumérico unívoco del proyecto de obra. |
| 17 | `SUBPROYECTO` | VARCHAR(100) | Denominación del subproyecto de red fija. |
| 18 | `PROYECTO` | VARCHAR(100) | Proyecto macro o programa de inversión. |
| 19 | `ESTADO PLAN` | VARCHAR(50) | Estado actual del Itemplan en PlanObra. |
| 20 | `ESTACION` | VARCHAR(50) | Estación técnica operativa vinculada a la obra. |
| 21 | `EXPEDIENTE` | VARCHAR(50) | Identificador del expediente municipal o técnico. |
| 22 | `VALIDADO` | VARCHAR(20) | Estado de validación financiera (`SI` / `NO`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 15
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/up20` como el paso índice `14` del pipeline (`i = 14`).
2. **Paso 2 (Extracción Consolidada PlanObra 2.0):** El backend ejecuta `$this->crearCSVPlanObra2_0()` llamando a `m_extractor->getPlanObra_2_0()`, unificando obras tradicionales y paquetizadas con sus coordenadas, unidades inmobiliarias (UIP), datos de orden de compra y normalización territorial (`departamento`, `provincia`, `distrito`).
3. **Paso 3 (Volcado y Carga en Réplica):** Se vuelca la información a `download/planobra/planobraCSV.csv` y se dispara `$this->insertReporte()`, ejecutando:
   - `DELETE FROM reporte_planobra;`
   - `LOAD DATA LOCAL INFILE 'download/planobra/planobraCSV.csv' REPLACE INTO TABLE reporte_planobra;`
   - Inserción en `reporte_transferencia` y registro de auditoría en `log_tranferencia_wu` con la leyenda `'termino de cargar PLANOBRA'`.
4. **Paso 4 (Cálculo de Activaciones Financieras):** Invocación a `m_tranferencia_wu->execLoadActivaciones()` que ejecuta la función `SELECT makeDataToReportActivaciones();`, registrando en auditoría `'Ejecuto Funcion Activaciones'`.
5. **Paso 5 (Generación de Reporte de Activaciones):** Invocación a `$this->generarReporteActivaciones()`, consultando `m_extractor->getDataReporteActivaciones()` sobre la tabla `reporte_activaciones` y escribiendo el archivo TSV en `PATH_FILE_REPORTE_ACTIVACIONES`, registrando en auditoría `'Se Genero Reporte Activaciones'`.
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "2 - Generando archivos up20..."}`. La interfaz actualiza el indicador al 70% y procede al Lote 16 (`/cargaMo`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 15"]
        A["Recibir Invocación POST /up20"] --> B["Obtener idPersonaSession"]
    end

    subgraph PLANOBRA_2_0["Consolidación PlanObra 2.0"]
        B --> C["Consultar m_extractor->getPlanObra_2_0()"]
        C --> D["Escribir download/planobra/planobraCSV.csv"]
        D --> E["Ejecutar DELETE FROM reporte_planobra"]
        E --> F["LOAD DATA INFILE en reporte_planobra"]
        F --> G["Registrar 'termino de cargar PLANOBRA' en log_tranferencia_wu"]
    end

    subgraph ACTIVACIONES["Cálculo y Generación de Activaciones"]
        G --> H["Ejecutar SELECT makeDataToReportActivaciones()"]
        H --> I["Registrar 'Ejecuto Funcion Activaciones' en log_tranferencia_wu"]
        I --> J["Consultar m_extractor->getDataReporteActivaciones()"]
        J --> K{"¿Dataset Activaciones Contiene Registros?"}
        K -- "Sí" --> L["Vuelco TSV a PATH_FILE_REPORTE_ACTIVACIONES"]
        L --> M["Registrar 'Se Genero Reporte Activaciones' en log_tranferencia_wu"]
        M --> N["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Excepciones y Detención"]
        K -- "No" --> O["Capturar 'no hay data en la carga'"]
        O --> P["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 15"]
        N --> Q["Retornar JSON al Frontend"]
        P --> Q
        Q --> R["UI Incrementa Barra de Progreso a 70%"]
        R --> S["Disparar Lote 16: /cargaMo"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu
    participant Extractor as m_extractor
    participant Utils as m_utils
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (Descargas)

    UI->>Ctrl: POST /up20
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getPlanObra_2_0()
    Extractor->>BD: SELECT con UNION ALL (Obras Estándar + Paquetizadas)
    BD-->>Extractor: Retorna dataset maestro de obras
    Extractor-->>Ctrl: Registros consolidados
    Ctrl->>FS: fopen("download/planobra/planobraCSV.csv", "w") y volcado de líneas
    Ctrl->>BD: DELETE FROM reporte_planobra
    Ctrl->>BD: LOAD DATA LOCAL INFILE hacia reporte_planobra
    Ctrl->>Utils: insertarLOGTransWU("termino de cargar PLANOBRA", fecha, idUsuario)
    Utils->>BD: INSERT INTO log_tranferencia_wu

    Ctrl->>BD: SELECT makeDataToReportActivaciones()
    BD-->>Ctrl: Confirmación de cálculo de activaciones
    Ctrl->>Utils: insertarLOGTransWU("Ejecuto Funcion Activaciones", fecha, idUsuario)
    Utils->>BD: INSERT INTO log_tranferencia_wu

    Ctrl->>Extractor: getDataReporteActivaciones()
    Extractor->>BD: SELECT * FROM reporte_activaciones
    BD-->>Extractor: Dataset de activaciones presupuestales
    alt Registros de Activaciones > 0
        Ctrl->>FS: fopen(PATH_FILE_REPORTE_ACTIVACIONES, "w") y volcado TSV
        Ctrl->>Utils: insertarLOGTransWU("Se Genero Reporte Activaciones", fecha, idUsuario)
        Utils->>BD: INSERT INTO log_tranferencia_wu
        Ctrl-->>UI: JSON {error: 0, msj: "2 - Generando archivos up20..."}
        UI->>UI: Actualiza EasyPieChart a 70% y loguea fila exitosa
    else Sin Registros de Activaciones
        Ctrl-->>UI: JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 70% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`70%`) | Se actualiza automáticamente tras la respuesta positiva de `/up20`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`15`), Nombre de Acción (`up20`), Archivo (`planobraCSV.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Fallo en Extracción PlanObra** | `MSG-FIJ-UP20-001` | Excepción en `crearCSVPlanObra2_0()` | Base de Datos / Backend | Interrupción y reporte | "Error interno, al crear archivo planobra" |
| **Fallo en Función Activaciones** | `MSG-FIJ-UP20-002` | Error en `execLoadActivaciones()` | Base de Datos PlanObra | Interrupción del pipeline | "Error al ejecutar makeDataToReportActivaciones()" |
| **Dataset Activaciones Vacío** | `MSG-FIJ-UP20-003` | `num_rows == 0` en activaciones | Control de Gestión / SAP | Detención y advertencia | "no hay data en la carga" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar up20." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de generación de datasets maestros y activación financiera debe dejar constancia secuencial inmutable en `log_tranferencia_wu` y `reporte_transferencia`.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de consolidación puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Datos Consolidados PlanObra y Activaciones):** El archivo maestro de PlanObra debe reflejar con exactitud la situación presupuestal de la orden de compra (`CON PRESUP`, `SIN PRESUP`), discriminando el modelo constructivo (Antiguo vs. Nuevo Paquetizado). El cálculo de activaciones debe asegurar la integridad del balance `Presupuesto = Real + Comprometido + Disponible`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consolidación Asíncrona del Maestro PlanObra 2.0 y Activaciones (`HU-FIJ-255`)
* **Propósito Operativo:** Generar el archivo maestro integral de PlanObra 2.0 combinando obras clásicas y paquetizadas, actualizar la réplica en base de datos y calcular el dataset analítico de activaciones presupuestales por PEP y Grafo.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/up20` con sesión activa.
  - Disponibilidad de datos consolidados en los lotes previos del pipeline.
* **Lógica de Decisión y Reglas de Negocio:**
  - Consultar `getPlanObra_2_0()` y generar `download/planobra/planobraCSV.csv`.
  - Recargar la tabla `reporte_planobra` vía `insertReporte()`.
  - Disparar `makeDataToReportActivaciones()`.
  - Exportar el reporte de activaciones a `PATH_FILE_REPORTE_ACTIVACIONES`.
  - Registrar los 3 hitos de auditoría en `log_tranferencia_wu`.
  - Responder `{error: 0}` y avanzar pipeline al 70%.
* **Resultado y Efecto de Negocio:**
  - Archivos maestros de PlanObra y Activaciones generados y sincronizados.
  - Tabla `reporte_planobra` lista para consultas gerenciales masivas.
  - Progreso global del pipeline incrementado al 70%.
* 📌 *Traza Legacy de Verificación:* Métodos `uploadPO2_0()`, `crearCSVPlanObra2_0()` y `generarReporteActivaciones()` en `C_tranferencia_wu.php`, y procedimientos en `m_tranferencia_wu.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datasets generados son insumos críticos consumidos por los módulos de Carga de Mano de Obra (`/cargaMo`), Materiales (`/cargaMat`) y Diagnóstico PEP Sisego (`/repDiagPEPSisego`) en las etapas finales del pipeline.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* la base de datos cuenta con registros consistentes de PlanObra y Activaciones,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 14 y ejecuta `/up20`,  
  *entonces* se genera `planobraCSV.csv`, se actualiza `reporte_planobra`, se ejecuta `makeDataToReportActivaciones()`, se genera el archivo de activaciones, se insertan los logs de auditoría y el sistema retorna `{error: 0}` avanzando el progreso al 70%.

* **Escenario de Excepción (Sin Registros de Activaciones):**  
  *Dado que* la tabla `reporte_activaciones` no contiene registros tras la ejecución del cálculo,  
  *cuando* se ejecuta `/up20`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el avance del pipeline informando el error al usuario.
