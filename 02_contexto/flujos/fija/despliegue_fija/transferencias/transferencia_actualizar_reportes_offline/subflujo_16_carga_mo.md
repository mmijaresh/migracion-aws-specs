---
flow_id: "FL-FIJ-SUB-CARGAMO"
name: "Lote 16: Extracción y Consolidación de Mano de Obra (MO)"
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
  route: "/cargaMo"
  permission_db_id: N/A
  controller: "cf_carga_offline/C_carga_po/cargaMo"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargaMo.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 16: Extracción y Consolidación de Mano de Obra (MO) (`/cargaMo`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-CARGAMO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_carga_offline/C_carga_po/cargaMo`  
> **Ruta Endpoint AJAX:** `/cargaMo` | **Progreso en Pipeline:** `75%`  
> **Dataset Físico Relacionado:** `PATH_FILE_UPLOAD_MO` (Mano de Obra TSV/CSV)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/cargaMo` conforma el **Lote 75%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la extracción consolidada de Mano de Obra (MO) a través del query multi-unión `getExtracMO()`, consolidando órdenes de compra (PO) de tipo MO para obras estándar, proyectos con partidas directas y modelos paquetizados, volcando el resultado tabulado en el archivo físico del servidor (`PATH_FILE_UPLOAD_MO`) y registrando la auditoría de carga en `log_carga_offline`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Filesystem Servidor |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Extracción MO (Paso 75%)** | **A / R** | C | **S** | I |
| **2. Consulta Multi-Unión getExtracMO()** | I | I | **A / R** | I |
| **3. Volcado Tabulado hacia PATH_FILE_UPLOAD_MO** | I | I | **A / R** | **S** |
| **4. Registro de Auditoría en log_carga_offline** | I | I | **A / R** | I |
| **5. Respuesta JSON y Notificación al Pipeline** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Disponibilidad de Datos:** Existencia de registros de órdenes de compra (PO) de Mano de Obra en las tablas operativas de PlanObra.
3. **Permisos en Filesystem:** Permisos de escritura en el descriptor de archivo configurado bajo la constante `PATH_FILE_UPLOAD_MO`.

### 2.2 Estructura del Archivo Origen y Mapeo Canónico de Mano de Obra
El proceso escribe el archivo delimitado por tabuladores (`\t`) en `PATH_FILE_UPLOAD_MO` con la siguiente estructura física normalizada:

| Posición | Columna en Archivo TSV | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|
| 01 | `ITEMPLAN` | VARCHAR(13) | Código alfanumérico unívoco del proyecto de obra. |
| 02 | `ESTADO ITEMPLAN` | VARCHAR(50) | Estado administrativo/operativo del Itemplan. |
| 03 | `PO` | VARCHAR(20) | Identificador de la Orden de Compra de Mano de Obra. |
| 04 | `ESTADO PO` | VARCHAR(50) | Estado de la PO en el ciclo de vida (Aprobada, Liquidada, etc.). |
| 05 | `AREA` | VARCHAR(50) | Área técnica asociada a la intervención (`flg_tipo_area = 2`). |
| 06 | `CODIGO PARTIDA` | VARCHAR(30) | Código normalizado de la partida baremada. |
| 07 | `PARTIDA` | VARCHAR(150) | Descripción de la actividad técnica de obra. |
| 08 | `TIPO PRECIO` | VARCHAR(20) | Tipo de preciario aplicado (Estándar o Paquetizado). |
| 09 | `BAREMO` | DECIMAL(10,2) | Factor baremo unitario de mano de obra. |
| 10 | `CANTIDAD` | DECIMAL(10,2) | Metrado total ejecutado y aprobado de la partida. |
| 11 | `COSTO` | DECIMAL(10,2) | Costo unitario asociado a la partida baremada. |
| 12 | `TOTAL` | DECIMAL(12,2) | Importe económico final liquidado (`CANTIDAD * COSTO`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 16
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/cargaMo` como el paso índice `15` del pipeline (`i = 15`).
2. **Paso 2 (Validación de Sesión):** Se verifica la presencia del usuario autenticado en sesión (`$idUsuario = $this->session->userdata('idPersonaSession')`).
3. **Paso 3 (Extracción Multi-Unión de MO):** Se invoca `m_extractor->getExtracMO()` que unifica tres ramas de datos:
   - Detalle MO estándar (`planobra_po_detalle_mo` con `flg_tipo_area = 2`).
   - Detalle de partidas directas (`planobra_po_detalle_partida`).
   - Detalle paquetizado (`isPoPqt = 1`).
4. **Paso 4 (Validación de Cardinalidad y Volcado a Filesystem):**
   - Si existen registros (`count > 0`), se abre `PATH_FILE_UPLOAD_MO` en modo `"w"`, se escribe la cabecera tabulada y se vuelcan las filas con codificación limpia.
   - Si no hay registros (`count == 0`), se lanza la excepción controlada `"no hay data en la carga"`, retornando `{error: 1}` y deteniendo el pipeline.
5. **Paso 5 (Auditoría Transaccional):** Inserción en `log_carga_offline` mediante `insert_log_carga()` con `flg_carga = 1`, `idUsuario`, fecha actual y comentario `'carga de la po MO/MAT'`.
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: null}`. La interfaz actualiza el marcador al 75% y procede al Lote 17 (`/cargaMat`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 16"]
        A["Recibir Invocación POST /cargaMo"] --> B["Obtener idPersonaSession"]
    end

    subgraph EXTRACT_MO["Extracción y Agregación Multi-Unión"]
        B --> C["Consultar m_extractor->getExtracMO()"]
        C --> D{"¿Existen Registros de Mano de Obra?"}
    end

    subgraph WRITE_FS["Generación de Archivo y Persistencia"]
        D -- "Sí" --> E["Abrir fopen PATH_FILE_UPLOAD_MO en modo 'w'"]
        E --> F["Escribir Cabecera TSV de 12 Columnas"]
        F --> G["Iterar y Volcar Filas del Dataset MO"]
        G --> H["Cerrar Descriptor fclose()"]
        H --> I["Insertar Auditoría en log_carga_offline (flg_carga = 1)"]
        I --> J["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Excepciones y Detención"]
        D -- "No" --> K["Capturar Excepción 'no hay data en la carga'"]
        K --> L["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 16"]
        J --> M["Retornar JSON al Frontend"]
        L --> M
        M --> N["UI Incrementa Barra de Progreso a 75%"]
        N --> O["Disparar Lote 17: /cargaMat"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_po
    participant Extractor as m_extractor
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_MO)

    UI->>Ctrl: POST /cargaMo
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getExtracMO()
    Extractor->>BD: Query UNION ALL (Detalle MO estándar, partidas y paquetizado)
    BD-->>Extractor: Retorna dataset $arrayMO
    Extractor-->>Ctrl: Registros consolidados de Mano de Obra

    alt Dataset con Registros (count > 0)
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_MO, "w")
        Ctrl->>FS: Escribir cabecera TSV y filas codificadas
        Ctrl->>FS: fclose()
        Ctrl->>Extractor: insert_log_carga(flg_carga=1, comentario='carga de la po MO/MAT')
        Extractor->>BD: INSERT INTO log_carga_offline
        BD-->>Extractor: Confirmación de inserción
        Ctrl-->>UI: Retorna JSON {error: 0, msj: null}
        UI->>UI: Actualiza EasyPieChart a 75% y registra fila de éxito
    else Dataset Vacío (count == 0)
        Ctrl-->>UI: Retorna JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 75% y muestra error en bitácora
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`75%`) | Se actualiza automáticamente tras la respuesta positiva de `/cargaMo`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`16`), Nombre de Acción (`cargaMo`), Archivo (`PATH_FILE_UPLOAD_MO`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Dataset MO Vacío** | `MSG-FIJ-CARGAMO-001` | Excepción `no hay data en la carga` | Control de Gestión / Obras | Interrupción del pipeline batch | "no hay data en la carga" |
| **Error en Escritura de Archivo** | `MSG-FIJ-CARGAMO-002` | Error en `fopen()` / `fputcsv()` | Infraestructura / Servidor | Detención y reporte | "Error al generar archivo de Mano de Obra" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar cargaMo." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de consolidación de Mano de Obra debe registrar de forma inmutable la traza de ejecución en `log_carga_offline` con usuario, timestamp y bandera de confirmación.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de consolidación batch puede despacharse sin autenticación válida activa en el servidor.
* **RN-FIJ-001 (Consistencia de Datos Consolidados de Mano de Obra):** El dataset de Mano de Obra debe unificar integralmente las órdenes de compra MO estándar, las partidas unitarias y las estructuras paquetizadas (`isPoPqt = 1`), asegurando paridad exacta entre `baremo`, `cantidad_final`, `costo` y `monto_final`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Consolidación Asíncrona de Mano de Obra (`HU-FIJ-255`)
* **Propósito Operativo:** Ejecutar la consolidación multi-área de Mano de Obra de todas las órdenes de compra (PO) activas, exportando el dataset tabulado al repositorio de almacenamiento y registrando el log de auditoría.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/cargaMo` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 15 / progreso al 70%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar `getExtracMO()` combinando detalle estándar, partidas y paquetizado.
  - Validar existencia de datos (`count > 0`); si no hay registros, lanzar excepción y abortar.
  - Volcar en `PATH_FILE_UPLOAD_MO` con codificación limpia.
  - Insertar registro en `log_carga_offline`.
  - Retornar `{error: 0}` y permitir que el frontend avance la barra de progreso al 75%.
* **Resultado y Efecto de Negocio:**
  - Archivo físico de Mano de Obra generado y disponible para descarga/consumo downstream.
  - Bitácora de auditoría actualizada en `log_carga_offline`.
  - Progreso global del pipeline incrementado al 75%.
* 📌 *Traza Legacy de Verificación:* Método `cargaMo()` en `C_carga_po.php`, consultas `getExtracMO()` e `insert_log_carga()` en `m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo generado por `/cargaMo` es el insumo indispensable para las auditorías de costos de contratistas (EECC), conciliación de partidas baremadas y las etapas posteriores de consolidación de materiales (`/cargaMat` - Lote 17).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen órdenes de compra de Mano de Obra registradas en las tablas de PO,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 15 y ejecuta `/cargaMo`,  
  *entonces* se ejecuta `getExtracMO()`, se genera el archivo `PATH_FILE_UPLOAD_MO`, se inserta el registro en `log_carga_offline` y el sistema retorna `{error: 0}` avanzando el progreso al 75%.

* **Escenario de Excepción (Sin Registros MO):**  
  *Dado que* la consulta `getExtracMO()` retorna 0 filas,  
  *cuando* se ejecuta `/cargaMo`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el avance del pipeline informando el error en la bitácora de la consola.
