---
flow_id: "FL-FIJ-SUB-PROCESARFILEOT"
name: "Lote 09: Ingesta SFTP Órdenes de Trabajo y Clasificación por Red"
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
  route: "/procesarFileOT"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_ot/cargaOT"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_procesarFileOT.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 09: Ingesta SFTP Órdenes de Trabajo y Clasificación por Red (`/procesarFileOT`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-PROCESARFILEOT`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_ot.php` -> `cargaOT()`  
> **Ruta Endpoint AJAX:** `/procesarFileOT` | **Progreso en Pipeline:** `40%`  
> **Dataset Físico Relacionado:** `Listado_OT_Itemplan_vers2-*.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/procesarFileOT` constituye el **Lote 40%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección e ingesta masiva del último archivo generado por SIROPE para órdenes de trabajo (`Listado_OT_Itemplan_vers2-*.csv`), truncar y poblar la tabla de staging `a_carga_ftp_ot`, depurar registros inválidos sin código de orden de trabajo (`DELETE WHERE codigo = ''`), ejecutar la clasificación selectiva por tecnología de red (Fibra Óptica `FO`, Coaxial `COAX` y Acometidas `AC` en estados operativos activos 3 y 4) poblando la tabla operativa depurada `a_carga_ftp_ot_claer`, y registrar la auditoría de ejecución en las bitácoras `log_registro_archivos_ot` (tipo archivo 8) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 40%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva a Staging (LOAD DATA LOCAL INFILE)** | I | I | **A / R** | I |
| **4. Depuración y Clasificación FO/COAX/AC** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterialListadoOTItemplanVers2`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `Listado_OT_Itemplan_vers2-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`a_carga_ftp_ot`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`a_carga_ftp_ot`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `codigo` | `codigo` | VARCHAR(50) | Código de la Orden de Trabajo; clave de depuración (`DELETE WHERE codigo = ''`). |
| 02 | `descripcion` | `descripcion` | VARCHAR(255) | Descripción técnica o denominación de la OT. |
| 03 | `caracteristica` | `caracteristica` | VARCHAR(100) | Característica o tipología operativa de la intervención. |
| 04 | `distrito` | `distrito` | VARCHAR(50) | Ubicación geográfica distrital de la orden de trabajo. |
| 05 | `estado_actual` | `estado_actual` | VARCHAR(50) | Estado operativo en SIROPE (ej. `3-EN_EJECUCION`, `4-TERMINADO`). |
| 06 | `fecha_implantacion` | `fecha_implantacion` | VARCHAR(50) | Fecha de implantación de infraestructura en campo. |
| 07 | `fecha_inicial` | `fecha_inicial` | VARCHAR(50) | Fecha de inicio programado de la orden. |
| 08 | `id` | `id` | INT | Identificador técnico unívoco de la orden en SIROPE. |
| 09 | `fecha_prevision_finalizacion`| `fecha_prevision_finalizacion` | VARCHAR(50) | Fecha proyectada de culminación técnica. |
| 10 | `sitio` | `sitio` | VARCHAR(100) | Nombre o código de estación/sitio técnico. |
| 11 | `sub_estado` | `sub_estado` | VARCHAR(50) | Sub-clasificación del estado operativo. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 09
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/procesarFileOT` como el paso índice `8` del pipeline (`i = 8`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `Listado_OT_Itemplan_vers2-` y seleccionando el archivo con la marca de tiempo más reciente (`Listado_OT_Itemplan_vers2-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 8`, `descripcion = 'No se encontro el Archivo'`) y retorna `{error: 0, msj: "El archivo llegó vacío!!"}` sin detener catastróficamente el pipeline.
4. **Paso 4 (Ingesta Masiva y Control Transaccional):**
   - Inicio de transacción (`trans_begin`).
   - Truncado de tabla staging: `TRUNCATE TABLE a_carga_ftp_ot;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `a_carga_ftp_ot`.
   - Depuración de registros sin código:
     ```sql
     DELETE FROM a_carga_ftp_ot WHERE codigo = '';
     ```
   - Truncado y clasificación especializada hacia `a_carga_ftp_ot_claer`:
     ```sql
     TRUNCATE TABLE a_carga_ftp_ot_claer;
     INSERT INTO a_carga_ftp_ot_claer (`codigo`, `descripcion`)
     SELECT T.codigo, T.descripcion FROM (
         SELECT codigo, descripcion, SUBSTR(codigo, -2) as charter, SUBSTRING_INDEX(estado_actual,'-',1) as estado
         FROM a_carga_ftp_ot HAVING charter = 'FO' AND estado IN (3, 4)
         UNION
         SELECT codigo, descripcion, SUBSTR(codigo, -4) as charter, SUBSTRING_INDEX(estado_actual,'-',1) as estado
         FROM a_carga_ftp_ot HAVING charter = 'COAX' AND estado IN (3, 4)
         UNION
         SELECT codigo, descripcion, SUBSTR(codigo, -2) as charter, SUBSTRING_INDEX(estado_actual,'-',1) as estado
         FROM a_carga_ftp_ot HAVING charter = 'AC' AND estado IN (3, 4)
     ) AS T;
     ```
   - Si la transacción es exitosa, se confirma con `trans_commit()` e inserta en `log_registro_archivos_ot` con `tipo_archivo = 8`. Si falla, se revierte con `trans_rollback()`.
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo camaras ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_ot!!", file: "..."}`. La interfaz actualiza el marcador al 40% y procede al Lote 10 (`/procesarFileSisego`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 09"]
        A["Recibir Invocación POST /procesarFileOT"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterialListadoOTItemplanVers2"]
        C --> D["Filtrar Patrón Listado_OT_Itemplan_vers2-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva Staging"]
        F -- "Sí" --> G["Iniciar Transacción trans_begin()"]
        G --> H["Ejecutar TRUNCATE TABLE a_carga_ftp_ot"]
        H --> I["Ejecutar LOAD DATA LOCAL INFILE hacia a_carga_ftp_ot"]
        I --> J["Ejecutar DELETE FROM a_carga_ftp_ot WHERE codigo = ''"]
    end

    subgraph CLASIFICACION["Clasificación por Red (FO, COAX, AC)"]
        J --> K["Ejecutar TRUNCATE TABLE a_carga_ftp_ot_claer"]
        K --> L["Ejecutar INSERT INTO a_carga_ftp_ot_claer (Filtro FO, COAX, AC con Estados 3 y 4)"]
        L --> M{"¿Transacción Exitosa?"}
        M -- "Sí" --> N["Confirmar trans_commit()"]
        N --> O["Insertar en log_registro_archivos_ot (tipo = 8)"]
        O --> P["Insertar en log_tranferencia_wu"]
        P --> Q["Preparar Respuesta Exitosa error = 0"]
        M -- "No" --> R["Revertir trans_rollback()"]
        R --> S["Insertar Log de Error en log_registro_archivos_ot"]
        S --> T["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph EXCEPCION["Gestión de Archivo Vacío"]
        F -- "No" --> U["Insertar 'No se encontro el Archivo' en log_registro_archivos_ot"]
        U --> V["Retornar error = 0 con mensaje 'El archivo llegó vacío!!'"]
    end

    subgraph FIN["Cierre del Lote 09"]
        Q --> W["Retornar JSON al Frontend"]
        T --> W
        V --> W
        W --> X["UI Incrementa Barra de Progreso a 40%"]
        X --> Y["Disparar Lote 10: /procesarFileSisego"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_archivo_ot
    participant MdlOT as m_carga_archivo_ot
    participant MdlUtils as m_utils
    participant FS as Servidor SFTP (Filesystem)
    participant BD as Base de Datos MySQL (PlanObra)

    UI->>Ctrl: POST /procesarFileOT
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialListadoOTItemplanVers2, "Listado_OT_Itemplan_vers2-")
    FS-->>Ctrl: Retorna $path_new y $datetime_

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlOT: insert_ot_data($file_path, $datetime_)
        MdlOT->>BD: trans_begin()
        MdlOT->>BD: TRUNCATE TABLE a_carga_ftp_ot
        MdlOT->>BD: LOAD DATA LOCAL INFILE INTO a_carga_ftp_ot
        MdlOT->>BD: DELETE FROM a_carga_ftp_ot WHERE codigo = ''
        MdlOT->>BD: TRUNCATE TABLE a_carga_ftp_ot_claer
        MdlOT->>BD: INSERT INTO a_carga_ftp_ot_claer (Clasificación FO, COAX, AC estados 3,4)
        alt Ingesta y filtrado exitosos
            MdlOT->>BD: trans_commit()
            MdlOT->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 8)
            MdlOT-->>Ctrl: Retorna {error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_ot!!"}
            Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
            MdlUtils->>BD: INSERT INTO log_tranferencia_wu
            Ctrl-->>UI: JSON {error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_ot!!"}
            UI->>UI: Actualiza EasyPieChart a 40% y loguea fila exitosa
        else Fallo en Transacción SQL
            MdlOT->>BD: trans_rollback()
            MdlOT->>BD: INSERT INTO log_registro_archivos_ot (error de carga)
            MdlOT-->>Ctrl: Retorna {error: 1, msj: "error al cargar la tabla..."}
            Ctrl-->>UI: JSON {error: 1, msj: "error al cargar la tabla..."}
            UI->>UI: Detiene pipeline en 40% y marca error visual
        end
    else Archivo No Existe o Vacío
        Ctrl->>MdlOT: insert_ot_data(false, $datetime_)
        MdlOT->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el Archivo')
        MdlOT-->>Ctrl: Retorna {error: 0, msj: "El archivo llegó vacío!!"}
        Ctrl-->>UI: JSON {error: 0, msj: "El archivo llegó vacío!!"}
        UI->>UI: Actualiza EasyPieChart a 40% con advertencia visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`40%`) | Se actualiza automáticamente tras la respuesta positiva de `/procesarFileOT`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`09`), Nombre de Acción (`procesarFileOT`), Archivo (`Listado_OT_Itemplan_vers2-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-OT-001` | `file_path == false` | Operaciones de Red / Transmisión | Retorno de advertencia no bloqueante | "El archivo llegó vacío!!" |
| **Fallo en LOAD DATA a Staging** | `MSG-FIJ-OT-002` | `trans_status === false` en `a_carga_ftp_ot` | Base de Datos PlanObra | Rollback transaccional y registro en log | "error al cargar la tabla a_carga_ftp_ot" |
| **Fallo en Limpieza de Registros Vacíos** | `MSG-FIJ-OT-003` | Error al borrar `codigo == ''` | Base de Datos PlanObra | Rollback transaccional | "Hubo un error al eliminar los registros vacios!!" |
| **Fallo en Inserción de Tabla Depurada** | `MSG-FIJ-OT-004` | Error en `INSERT INTO a_carga_ftp_ot_claer` | Base de Datos PlanObra | Rollback transaccional | "error al cargar la tabla a_carga_ftp_ot_claer" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar procesarFileOT." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda operación batch o de ingesta de archivos masivos debe registrarse en las tablas históricas correspondientes (`log_registro_archivos_ot` y `log_tranferencia_wu`), asociando fecha, hora exacta y usuario ejecutor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún proceso de sincronización offline puede ejecutarse sin una sesión activa validada en servidor.
* **RN-FIJ-001 (Consistencia y Clasificación de Órdenes de Trabajo por Red):** Solo se consideran órdenes de trabajo elegibles para vinculación operativa aquellas que pertenezcan a tecnologías de Fibra Óptica (`FO`), Coaxial (`COAX`) o Acometida (`AC`) y cuyo estado operativo sea 3 o 4 (estados válidos de ejecución en campo). Filas con código nulo o en blanco deben ser descartadas automáticamente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Clasificación Tecnológica de Órdenes de Trabajo (`HU-FIJ-255`)
* **Propósito Operativo:** Procesar el archivo masivo de órdenes de trabajo depositado en el SFTP, poblando la tabla de staging y derivando las OTs válidas clasificadas por tecnología (FO, COAX, AC) para su posterior conciliación con el Itemplan.
* **Criterios de Entrada:**
  - Petición HTTP POST disparada hacia `/procesarFileOT` con sesión activa.
  - Presencia del archivo `Listado_OT_Itemplan_vers2-*.csv` en el volumen SFTP.
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el archivo existe y su tamaño es mayor a cero:
    1. Truncar `a_carga_ftp_ot`.
    2. Cargar registros vía `LOAD DATA LOCAL INFILE`.
    3. Eliminar filas con código vacío.
    4. Truncar `a_carga_ftp_ot_claer` y poblar mediante `UNION` selectivo evaluando sufijos `FO`, `COAX`, `AC` y estados `3, 4`.
    5. Escribir logs de trazabilidad en `log_registro_archivos_ot` (tipo 8) y `log_tranferencia_wu`.
  - Si el archivo no existe o está vacío:
    1. Registrar advertencia en `log_registro_archivos_ot` indicando "No se encontro el Archivo".
    2. Retornar mensaje "El archivo llegó vacío!!" sin detener catastróficamente el pipeline.
* **Resultado y Efecto de Negocio:**
  - Tablas `a_carga_ftp_ot` y `a_carga_ftp_ot_claer` actualizadas y sincronizadas.
  - Progreso global del pipeline incrementado al 40%.
* 📌 *Traza Legacy de Verificación:* Método `cargaOT()` en `C_carga_archivo_ot.php` y método `insert_ot_data()` en `m_carga_archivo_ot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información clasificada en `a_carga_ftp_ot_claer` es consumida posteriormente por las rutinas de liquidación de obra y reportes gerenciales para cruzar el avance físico de las cuadrillas de campo con el estado real de los Itemplan.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `Listado_OT_Itemplan_vers2-20261014_180000.csv` con registros de OTs,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 8 y ejecuta `/procesarFileOT`,  
  *entonces* los datos se cargan en `a_carga_ftp_ot`, se depuran filas sin código, se puebla `a_carga_ftp_ot_claer` con las OTs de FO/COAX/AC en estados 3 y 4, se registran las auditorías correspondientes y el sistema retorna `{error: 0}` avanzando el progreso al 40%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no se encuentra el archivo CSV en la ruta SFTP o este posee tamaño de 0 bytes,  
  *cuando* se dispara `/procesarFileOT`,  
  *entonces* el sistema captura la situación, inserta el log indicando que no se encontró el archivo, responde con mensaje de advertencia "El archivo llegó vacío!!" y retorna `{error: 0}` permitiendo continuar la secuencia de actualización.
