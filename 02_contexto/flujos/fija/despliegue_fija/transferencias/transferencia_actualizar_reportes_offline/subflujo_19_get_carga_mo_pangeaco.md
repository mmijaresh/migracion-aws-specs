---
flow_id: "FL-FIJ-SUB-GETCARGAMOPANGEACO"
name: "Lote 19: Liquidación y Reporte MO PangeaCo"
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
  route: "/getCargaMoPangeaco"
  permission_db_id: 280
  controller: "cf_carga_offline/C_carga_po/cargaMoPangeaco"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getCargaMoPangeaco.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 19: Liquidación y Reporte MO PangeaCo (`/getCargaMoPangeaco`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-GETCARGAMOPANGEACO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Despliegue y Compartición PangeaCo)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_carga_offline/C_carga_po.php` -> `cargaMoPangeaco()`  
> **Ruta Endpoint AJAX:** `/getCargaMoPangeaco` | **Progreso en Pipeline:** `90%`  
> **Dataset Físico Relacionado:** `PATH_FILE_UPLOAD_MO_PANGEACO` (Mano de Obra PangeaCo TSV)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/getCargaMoPangeaco` conforma el **Lote 19 (90%)** del pipeline secuencial de refresco off-line orquestado desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma atómica y asíncrona la extracción y consolidación de Mano de Obra (MO) para obras de infraestructura mayorista PangeaCo mediante la rutina `getCargaMoExtractor()`, normalizando las partidas baremadas, metrados ejecutados, costos unitarios y montos finales liquidados de las órdenes de trabajo, volcando el consolidado tabulado en el archivo físico del servidor (`PATH_FILE_UPLOAD_MO_PANGEACO`), registrando la auditoría de carga en `log_carga_offline` y notificando a la interfaz web para avanzar la barra de progreso al 90%.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de permisos de Red Fija para el Permiso ID `280` (*Actualizar Reportes OFF LINE*):

| Actividad Operativa / Fase | Operador Batch (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / CAP (ID: 45 CAP) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Extracción MO PangeaCo (Paso 90%)** | **A / R** | C | **S** | I |
| **2. Consulta getCargaMoExtractor()** | I | I | **A / R** | I |
| **3. Volcado Tabulado hacia PATH_FILE_UPLOAD_MO_PANGEACO** | I | I | **A / R** | **S** |
| **4. Registro de Auditoría en log_carga_offline** | I | I | **A / R** | I |
| **5. Respuesta JSON y Notificación al Pipeline** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Conclusión exitosa de los lotes 01 al 18 (específicamente `/cargaMatPan` al 85%).
3. **Disponibilidad de Datos PangeaCo:** Existencia de registros de POs de Mano de Obra asociadas a proyectos y obras PangeaCo.
4. **Permisos en Filesystem:** Permisos de escritura y espacio suficiente para sobreescribir el descriptor configurado bajo la constante `PATH_FILE_UPLOAD_MO_PANGEACO`.

### 2.2 Estructura del Archivo Consolidado de Mano de Obra PangeaCo (`PATH_FILE_UPLOAD_MO_PANGEACO`)
El archivo generado por `cargaMoPangeaco()` utiliza tabulaciones (`\t`) como delimitador e incluye 12 columnas canónicas:

| Posición | Columna en Archivo TSV | Campo / Origen de Datos | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `row->itemplan` | VARCHAR(13) | Código alfanumérico unívoco de la obra en PlanObra. |
| 02 | `ESTADO ITEMPLAN` | `row->estadoPlanDesc` | VARCHAR(50) | Estado administrativo/operativo del Itemplan. |
| 03 | `PO` | `row->codigo_po` | VARCHAR(30) | Identificador de la Orden de Compra de Mano de Obra. |
| 04 | `ESTADO PO` | `row->po_estado` | VARCHAR(50) | Estado formal de la PO en el ciclo de liquidación. |
| 05 | `AREA` | `row->area` | VARCHAR(50) | Área técnica asociada a la estación de trabajo. |
| 06 | `CODIGO PARTIDA` | `row->codigo_partida` | VARCHAR(30) | Código normalizado de la partida baremada. |
| 07 | `PARTIDA` | `row->partidaDesc` | VARCHAR(150) | Descripción operativa de la partida técnica ejecutada. |
| 08 | `TIPO PRECIO` | `row->descPrecio` | VARCHAR(50) | Descripción del esquema de precios o preciario aplicado. |
| 09 | `BAREMO` | `row->baremo` | DECIMAL(10,2) | Factor baremo unitario de mano de obra. |
| 10 | `CANTIDAD` | `row->cantidad_final` | DECIMAL(10,2) | Metrado total ejecutado y aprobado de la partida. |
| 11 | `COSTO` | `row->costo` | DECIMAL(10,2) | Costo unitario asociado a la partida baremada. |
| 12 | `TOTAL` | `row->monto_final` | DECIMAL(12,2) | Importe económico liquidado (`cantidad_final * costo`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 19
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/getCargaMoPangeaco` como el paso índice `18` del pipeline (`i = 18`).
2. **Paso 2 (Validación de Sesión):** Se comprueba la autenticación del usuario mediante `$this->session->userdata('idPersonaSession')`.
3. **Paso 3 (Extracción de Mano de Obra PangeaCo):** Se invoca `$this->m_extractor->getCargaMoExtractor()`, extrayendo las órdenes de mano de obra correspondientes a los proyectos y subproyectos de PangeaCo.
4. **Paso 4 (Validación de Cardinalidad y Volcado a Filesystem):**
   - Si existen registros (`count($arrayMO) > 0`), se abre `PATH_FILE_UPLOAD_MO_PANGEACO` en modo `"w"`, se escribe la cabecera tabulada de 12 columnas y se recorre cada tupla escribiendo el registro formateado con `utf8_decode()`.
   - Si no hay registros (`count == 0`), se lanza la excepción controlada `"no hay data en la carga"`, retornando `{error: 1}` y deteniendo el avance del pipeline.
5. **Paso 5 (Cierre de Stream de Archivo):** Concluido el volcado de tuplas, se cierra el descriptor mediante `fclose($file)`.
6. **Paso 6 (Auditoría Transaccional):** Se registra la operación en `log_carga_offline` mediante `$this->m_extractor->insert_log_carga()` con `flg_carga = 1`, `idUsuario`, fecha actual y comentario `'carga de la po MO/MAT'`.
7. **Paso 7 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: null}` serializado en JSON. La interfaz web actualiza el EasyPieChart al 90%, inserta la fila de confirmación en `#tablaMensajesAcciones` y dispara el Lote 20 (`/up20`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 19 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 19"]
        A["Recibir Invocación POST /getCargaMoPangeaco"] --> B["Validar idPersonaSession"]
    end

    subgraph EXTRACT_MO_PAN["Extracción MO PangeaCo"]
        B --> C["Invocar m_extractor->getCargaMoExtractor()"]
        C --> D["Recuperar Dataset de Mano de Obra PangeaCo"]
        D --> E{"¿Existen Registros MO PangeaCo?"}
    end

    subgraph WRITE_FS["Generación de Archivo y Persistencia"]
        E -- "Sí" --> F["Abrir fopen PATH_FILE_UPLOAD_MO_PANGEACO en modo 'w'"]
        F --> G["Escribir Cabecera TSV de 12 Columnas"]
        G --> H["Iterar Registros y Escribir con utf8_decode()"]
        H --> I["Cerrar Descriptor fclose()"]
        I --> J["Insertar Auditoría en log_carga_offline (flg_carga = 1)"]
        J --> K["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Excepciones y Detención"]
        E -- "No" --> L["Capturar Excepción 'no hay data en la carga'"]
        C -.->|Error SQL| L
        F -.->|Error IO| L
        L --> M["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 19"]
        K --> N["Retornar JSON al Frontend"]
        M --> N
        N --> O["UI Incrementa Barra de Progreso a 90%"]
        O --> P["Disparar Lote 20: /up20"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_po (cargaMoPangeaco)
    participant Extractor as M_extractor
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_MO_PANGEACO)

    UI->>Ctrl: POST /getCargaMoPangeaco (Disparo Lote 19 - 90%)
    activate Ctrl
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getCargaMoExtractor()
    Extractor->>BD: Query MO PangeaCo
    BD-->>Extractor: Retorna dataset $arrayMO
    Extractor-->>Ctrl: Registros consolidados de MO PangeaCo

    alt Dataset con Registros (count > 0)
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_MO_PANGEACO, "w")
        Ctrl->>FS: Escribir cabecera TSV (12 columnas) y filas codificadas
        Ctrl->>FS: fclose()
        Ctrl->>Extractor: insert_log_carga(flg_carga=1, comentario='carga de la po MO/MAT')
        Extractor->>BD: INSERT INTO log_carga_offline
        Ctrl-->>UI: Retorna JSON {error: 0, msj: null}
        UI->>UI: Actualiza EasyPieChart a 90% y registra fila de éxito
    else Dataset Vacío (count == 0)
        Ctrl-->>UI: Retorna JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 90% y muestra alerta en bitácora
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`90%`) | Se actualiza automáticamente tras la respuesta positiva de `/getCargaMoPangeaco`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`19`), Nombre de Acción (`cargaMoPangeaco`), Archivo (`PATH_FILE_UPLOAD_MO_PANGEACO`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Dataset MO PangeaCo Vacío** | `MSG-PAN-CARGAMO-001` | Excepción `no hay data en la carga` | Gestión PangeaCo / Costos | Interrupción del pipeline batch | "no hay data en la carga" |
| **Error en Escritura de Archivo** | `MSG-PAN-CARGAMO-002` | Error en `fopen()` / `fputcsv()` | Infraestructura / Servidor | Detención y reporte | "Error al generar archivo de Mano de Obra PangeaCo" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar getCargaMoPangeaco." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de generación y consolidación de mano de obra PangeaCo debe registrar la traza en `log_carga_offline` con usuario, timestamp y bandera de confirmación `flg_carga = 1`.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de consolidación batch puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Mano de Obra PangeaCo y Liquidación Baremada):** Las órdenes de compra MO de PangeaCo deben unificar los metrados aprobados (`cantidad_final`), aplicando los factores de baremo y costo unitario para certificar el importe exacto liquidado (`monto_final`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Consolidación Asíncrona de Mano de Obra PangeaCo (`HU-FIJ-255`)
* **Propósito Operativo:** Generar el consolidado masivo de mano de obra ejecutada en proyectos de compartición de red PangeaCo, exportando el reporte tabulado al filesystem y registrando la auditoría correspondiente.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/getCargaMoPangeaco` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 18 / progreso al 85%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar `getCargaMoExtractor()`.
  - Validar existencia de datos (`count > 0`); si no hay registros, lanzar excepción y abortar.
  - Volcar en `PATH_FILE_UPLOAD_MO_PANGEACO` con estructura canónica de 12 columnas tabuladas.
  - Registrar evento en `log_carga_offline` con `flg_carga = 1`.
  - Retornar `{error: 0}` y permitir que el frontend avance la barra de progreso al 90%.
* **Resultado y Efecto de Negocio:**
  - Archivo físico de Mano de Obra PangeaCo disponible para liquidación y auditoría de contratistas.
  - Bitácora de auditoría actualizada en `log_carga_offline`.
  - Progreso global del pipeline incrementado al 90%.
* 📌 *Traza Legacy de Verificación:* Método `cargaMoPangeaco()` en `C_carga_po.php`, y consultas `getCargaMoExtractor()` e `insert_log_carga()` en `M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo generado es consumido directamente por los auditores de obra PangeaCo, control de gestión para liquidación a contratas y por el siguiente paso del pipeline (`/up20` - Lote 20).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen órdenes de mano de obra registradas en obras de PangeaCo,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 18 y ejecuta `/getCargaMoPangeaco`,  
  *entonces* se ejecuta `getCargaMoExtractor()`, se crea el archivo `PATH_FILE_UPLOAD_MO_PANGEACO`, se inserta la auditoría en `log_carga_offline` y el sistema retorna `{error: 0}` avanzando el progreso al 90%.

* **Escenario de Excepción (Sin Registros MO PangeaCo):**  
  *Dado que* la consulta de mano de obra PangeaCo retorna 0 filas,  
  *cuando* se ejecuta `/getCargaMoPangeaco`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el pipeline informando el error en la bitácora de la consola.
