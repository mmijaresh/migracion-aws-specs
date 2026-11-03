---
flow_id: "FL-FIJ-SUB-CARGAMATPAN"
name: "Lote 18: Consolidación de Materiales PangeaCo"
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
  route: "/cargaMatPan"
  permission_db_id: N/A
  controller: "cf_carga_offline/C_carga_po/cargaMatPangeaco"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargaMatPan.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 18: Consolidación de Materiales PangeaCo (`/cargaMatPan`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-CARGAMATPAN`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Gestión Mayorista y Despliegue PangeaCo)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_carga_offline/C_carga_po.php` -> `cargaMatPangeaco()`  
> **Ruta Endpoint AJAX:** `/cargaMatPan` | **Progreso en Pipeline:** `85%`  
> **Dataset Físico Relacionado:** `PATH_FILE_UPLOAD_MAT_PANGEACO` (Materiales PangeaCo TSV/CSV)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/cargaMatPan` conforma el **Lote 18 (85%)** del pipeline secuencial de refresco off-line orquestado desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma atómica y asíncrona la extracción y consolidación de materiales para obras hijas de la red compartida PangeaCo (`pan_planobra_hijo`), cruzando las órdenes `planobra_po` y su detalle de materiales `planobra_po_detalle` contra el catálogo específico `pan_material` y la conciliación de movimientos de reserva SAP (`materiales_fija_sap` con clase de movimiento `cmv = '281'`), volcando el consolidado en el archivo del servidor `PATH_FILE_UPLOAD_MAT_PANGEACO`, registrando la auditoría en `log_planobra` y notificando a la consola web para avanzar el indicador de progreso al 85%.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | Gestión PangeaCo / SAP |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Extracción MAT PangeaCo (Paso 85%)** | **A / R** | C | **S** | I |
| **2. Consulta Especializada getDetallePropuestaObraMaterialPangeaco()** | I | I | **A / R** | I |
| **3. Generación y Volcado hacia PATH_FILE_UPLOAD_MAT_PANGEACO** | I | I | **A / R** | **S** |
| **4. Registro de Auditoría en log_planobra** | I | I | **A / R** | I |
| **5. Respuesta JSON y Notificación al Pipeline** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Conclusión exitosa de los lotes 01 al 17 (específicamente `/cargaMat` al 80%).
3. **Disponibilidad de Datos PangeaCo:** Existencia de obras hijas en `pan_planobra_hijo` con órdenes en `planobra_po` y materiales en `pan_material`.
4. **Permisos en Filesystem:** Permisos de escritura y espacio suficiente para sobreescribir el descriptor configurado bajo la constante `PATH_FILE_UPLOAD_MAT_PANGEACO`.

### 2.2 Estructura del Archivo Consolidado de Materiales PangeaCo (`PATH_FILE_UPLOAD_MAT_PANGEACO`)
El archivo generado por `cargaMatPangeaco()` utiliza tabulaciones (`\t`) como delimitador e integra 16 columnas tabuladas:

| Posición | Columna en Archivo TSV | Campo / Origen de Datos | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `tb1.itemplan` | VARCHAR(13) | Código de obra hija PangeaCo (`pan_planobra_hijo`). |
| 02 | `CODIGO PO` | `tb1.codigo_po` | VARCHAR(30) | Código unívoco de la Orden de Pedido de Materiales. |
| 03 | `CODIGO MATERIAL` | `tb1.codigo_material` | VARCHAR(30) | Código de material según catálogo `pan_material`. |
| 04 | `DESCRIPCION MATERIAL`| `tb1.descrip_material` | VARCHAR(255) | Denominación técnica estandarizada del material. |
| 05 | `CANTIDAD INGRESADA` | `tb1.cantidad_ingreso` | DECIMAL(10,2) | Cantidad de material ingresada por la contrata. |
| 06 | `CANTIDAD FINAL` | `tb1.cantidad_final` | DECIMAL(10,2) | Cantidad final validada y aprobada para PangeaCo. |
| 07 | `COSTO MATERIAL` | `tb1.costo_material` | DECIMAL(12,2) | Costo unitario según catálogo `pan_material`. |
| 08 | `TOTAL MATERIAL` | `tb1.costo_total` | DECIMAL(12,2) | Importe económico total (`cantidad_final * costo_material`). |
| 09 | `AREA` | `tb1.area` | VARCHAR(50) | Área técnica asociada a la estación (`tipoArea = 'MAT'`). |
| 10 | `VALE DE RESERVA` | `tb1.vale_reserva` | VARCHAR(30) | Código de Vale de Reserva asociado a la orden. |
| 11 | `CANTIDAD SOLICITADA` | `ROUND(maf.ctd_nec, 2)` | DECIMAL(10,2) | Cantidad solicitada reportada en SAP (`cmv = '281'`). |
| 12 | `CANTIDAD PDT CONTA.` | `ROUND(maf.ctd_dif, 2)` | DECIMAL(10,2) | Cantidad pendiente de contabilización. |
| 13 | `CANTIDAD CONTABILIZADA.`| `ROUND(maf.ctd_red, 2)` | DECIMAL(10,2) | Cantidad efectivamente contabilizada en SAP. |
| 14 | `COSTO CONTABILIZADO.` | `ROUND(maf.ctd_red * tb1.costo_material, 2)` | DECIMAL(12,2) | Importe económico formalmente contabilizado. |
| 15 | `COSTO PDT CONTABILIZADO.`| `ROUND(maf.ctd_dif * tb1.costo_material, 2)` | DECIMAL(12,2) | Importe económico pendiente de regularización. |
| 16 | `EECC REG.` | `tb1.empresaColabDesc` | VARCHAR(100) | Contratista EECC registrada en la orden PangeaCo. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 18
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/cargaMatPan` como el paso índice `17` del pipeline (`i = 17`).
2. **Paso 2 (Validación de Sesión):** Se verifica la presencia del usuario autenticado en sesión (`$idUsuario = $this->session->userdata('idPersonaSession')`).
3. **Paso 3 (Extracción de Materiales PangeaCo):** Se invoca `$this->m_extractor->getDetallePropuestaObraMaterialPangeaco()`, ejecutando la consulta que cruza `pan_planobra_hijo`, órdenes `planobra_po`, detalle de materiales y conciliación con `materiales_fija_sap` (con `cmv = '281'`).
4. **Paso 4 (Validación de Cardinalidad y Volcado a Filesystem):**
   - Si existen registros (`count($detalleplan->result()) > 0`), se abre `PATH_FILE_UPLOAD_MAT_PANGEACO` en modo `"w"`, se escribe la cabecera tabulada de 16 columnas y se recorre cada tupla escribiendo el registro formateado con `utf8_decode()`.
   - Si no hay registros (`count == 0`), se lanza la excepción controlada `"no hay data en la carga"`, retornando `{error: 1}` y deteniendo el avance del pipeline.
5. **Paso 5 (Cierre de Stream de Archivo):** Concluido el volcado, se cierra el descriptor mediante `fclose($file)`.
6. **Paso 6 (Auditoría en Base de Datos):** Se registra la actividad en `log_planobra` mediante `$this->m_utils->registrarLogPlanObra()` con tabla y actividad `'reporte_material_pangeaco'`.
7. **Paso 7 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: null}` serializado en JSON. La interfaz web actualiza el EasyPieChart al 85%, inserta la fila de confirmación en `#tablaMensajesAcciones` y procede al Lote 19 (`/cargaMoPan`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 18 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 18"]
        A["Recibir Invocación POST /cargaMatPan"] --> B["Validar idPersonaSession"]
    end

    subgraph EXTRACT_PANG["Extracción de Materiales PangeaCo"]
        B --> C["Invocar m_extractor->getDetallePropuestaObraMaterialPangeaco()"]
        C --> D["Cruzar pan_planobra_hijo, pan_material y SAP cmv=281"]
        D --> E{"¿Existen Registros PangeaCo?"}
    end

    subgraph WRITE_FS["Generación de Archivo y Persistencia"]
        E -- "Sí" --> F["Abrir fopen PATH_FILE_UPLOAD_MAT_PANGEACO en modo 'w'"]
        F --> G["Escribir Cabecera TSV de 16 Columnas"]
        G --> H["Iterar Registros y Escribir con utf8_decode()"]
        H --> I["Cerrar Descriptor fclose()"]
        I --> J["Registrar Auditoría en log_planobra"]
        J --> K["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Excepciones y Detención"]
        E -- "No" --> L["Capturar Excepción 'no hay data en la carga'"]
        C -.->|Error SQL| L
        F -.->|Error IO| L
        L --> M["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 18"]
        K --> N["Retornar JSON al Frontend"]
        M --> N
        N --> O["UI Incrementa Barra de Progreso a 85%"]
        O --> P["Disparar Lote 19: /cargaMoPan"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_po (cargaMatPangeaco)
    participant Extractor as M_extractor
    participant Utils as M_utils
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_MAT_PANGEACO)

    UI->>Ctrl: POST /cargaMatPan (Disparo Lote 18 - 85%)
    activate Ctrl
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Extractor: getDetallePropuestaObraMaterialPangeaco()
    Extractor->>BD: Query pan_planobra_hijo + pan_material + SAP cmv=281
    BD-->>Extractor: Retorna dataset de Materiales PangeaCo
    Extractor-->>Ctrl: Registros consolidados de Materiales

    alt Dataset con Registros (count > 0)
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_MAT_PANGEACO, "w")
        Ctrl->>FS: Escribir cabecera TSV (16 columnas) y filas codificadas
        Ctrl->>FS: fclose()
        Ctrl->>Utils: registrarLogPlanObra('reporte_material_pangeaco')
        Utils->>BD: INSERT INTO log_planobra
        Ctrl-->>UI: Retorna JSON {error: 0, msj: null}
        UI->>UI: Actualiza EasyPieChart a 85% y registra fila de éxito
    else Dataset Vacío (count == 0)
        Ctrl-->>UI: Retorna JSON {error: 1, msj: "no hay data en la carga"}
        UI->>UI: Detiene pipeline en 85% y muestra alerta en bitácora
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`85%`) | Se actualiza automáticamente tras la respuesta positiva de `/cargaMatPan`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`18`), Nombre de Acción (`cargaMatPan`), Archivo (`PATH_FILE_UPLOAD_MAT_PANGEACO`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Dataset PangeaCo Vacío** | `MSG-PAN-CARGAMAT-001` | Excepción `no hay data en la carga` | Gestión PangeaCo / Logística | Interrupción del pipeline batch | "no hay data en la carga" |
| **Error en Escritura de Archivo** | `MSG-PAN-CARGAMAT-002` | Error en `fopen()` / `fputcsv()` | Infraestructura / Servidor | Detención y reporte | "Error al generar archivo de Materiales PangeaCo" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar cargaMatPan." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de generación y consolidación de materiales mayoristas PangeaCo debe registrar la traza en `log_planobra` indicando actividad, timestamp y usuario ejecutor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de consolidación batch puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Materiales PangeaCo y Conciliación CMV 281 SAP):** Los materiales asociados a obras de compartición y despliegue PangeaCo deben valorizarse estrictamente con el catálogo `pan_material` y conciliarse contra la clase de movimiento `cmv = '281'` en `materiales_fija_sap` para determinar cantidades y costos pendientes versus contabilizados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Consolidación Asíncrona de Materiales PangeaCo (`HU-FIJ-255`)
* **Propósito Operativo:** Generar el consolidado masivo de materiales empleados en obras hijas de PangeaCo (`pan_planobra_hijo`), exportando el dataset al filesystem y registrando la auditoría correspondiente.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/cargaMatPan` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 17 / progreso al 80%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar `getDetallePropuestaObraMaterialPangeaco()`.
  - Validar existencia de datos (`count > 0`); si no hay registros, lanzar excepción y abortar.
  - Volcar en `PATH_FILE_UPLOAD_MAT_PANGEACO` con estructura canónica de 16 columnas tabuladas.
  - Registrar evento en `log_planobra`.
  - Retornar `{error: 0}` y permitir que el frontend avance la barra de progreso al 85%.
* **Resultado y Efecto de Negocio:**
  - Archivo físico de Materiales PangeaCo disponible para liquidación y conciliación SAP.
  - Bitácora de auditoría actualizada en `log_planobra`.
  - Progreso global del pipeline incrementado al 85%.
* 📌 *Traza Legacy de Verificación:* Método `cargaMatPangeaco()` en `C_carga_po.php`, y consulta `getDetallePropuestaObraMaterialPangeaco()` en `M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo generado es consumido por los auditores de red de PangeaCo, liquidaciones mayoristas de infraestructura y por el siguiente paso del pipeline (`/cargaMoPan` - Lote 19).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existen órdenes de materiales registradas en obras de PangeaCo,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 17 y ejecuta `/cargaMatPan`,  
  *entonces* se ejecuta `getDetallePropuestaObraMaterialPangeaco()`, se crea el archivo `PATH_FILE_UPLOAD_MAT_PANGEACO`, se inserta la auditoría en `log_planobra` y el sistema retorna `{error: 0}` avanzando el progreso al 85%.

* **Escenario de Excepción (Sin Registros PangeaCo):**  
  *Dado que* la consulta de materiales PangeaCo retorna 0 filas,  
  *cuando* se ejecuta `/cargaMatPan`,  
  *entonces* el sistema captura la excepción "no hay data en la carga", aborta la secuencia, devuelve `{error: 1}` y detiene el pipeline reportando la alerta en la consola web.
