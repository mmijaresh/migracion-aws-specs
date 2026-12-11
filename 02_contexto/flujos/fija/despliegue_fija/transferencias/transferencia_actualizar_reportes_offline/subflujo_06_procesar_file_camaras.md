---
flow_id: "FL-FIJ-SUB-PROCESARFILECAMARAS"
name: "Lote 06: Ingesta SFTP Cámaras Subterráneas por OT"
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
  route: "/procesarFileCamaras"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/procesarArchivoCamaras"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_procesarFileCamaras.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 06: Ingesta SFTP Cámaras Subterráneas por OT (`/procesarFileCamaras`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-PROCESARFILECAMARAS`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `procesarArchivoCamaras()`  
> **Ruta Endpoint AJAX:** `/procesarFileCamaras` | **Progreso en Pipeline:** `25%`  
> **Dataset Físico Relacionado:** `6_Camaras_Tipo_x_OT-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/procesarFileCamaras` constituye el **Lote 25%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo geoespacial (WKT) e ingesta masiva del último archivo generado por SIROPE para cámaras subterráneas de red externa (`6_Camaras_Tipo_x_OT-*.csv`), poblando la tabla operativa `a_carga_camara`, extrayendo las coordenadas `longitud` y `latitud` a partir del objeto geométrico `point`, depurando registros inválidos sin Orden de Trabajo (`DELETE WHERE orden_trabajo_codigo = ''`), y registrando la auditoría de ejecución en la bitácora central `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 25%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva y Parseo Geoespacial (WKT)** | I | I | **A / R** | I |
| **4. Depuración y Control de Calidad** | I | I | **A / R** | I |
| **5. Auditoría Transaccional y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterial6CamarasTipoXOT`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `6_Camaras_Tipo_x_OT-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`a_carga_camara`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`a_carga_camara`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `orden_trabajo_codigo` | `orden_trabajo_codigo` | VARCHAR(50) | Inserción directa; clave de depuración (`DELETE WHERE orden_trabajo_codigo = ''`). |
| 02 | `orden_trabajo_estado_actual` | `orden_trabajo_estado_actual` | VARCHAR(50) | Estado administrativo/operativo de la orden en SIROPE. |
| 03 | `orden_trabajo_caracteristica` | `orden_trabajo_caracteristica` | VARCHAR(100) | Característica técnica de la intervención. |
| 04 | `tipo_camara_codigo` | `tipo_camara_codigo` | VARCHAR(50) | Tipología de cámara (ej. C-1, C-2, C-3, Especial). |
| 05 | `camara_codigo` | `camara_codigo` | VARCHAR(50) | Código unívoco normalizado de la cámara subterránea. |
| 06 | `point` | `point` | VARCHAR(100) | Formato geométrico WKT: `POINT (longitud latitud)`. |
| 07 | *(Calculado)* | `longitud` | VARCHAR(30) | Extraído de `point`: `SUBSTRING_INDEX(TRIM(REPLACE(REPLACE(SUBSTRING(point,6),'(', ''),')','')),' ',1)`. |
| 08 | *(Calculado)* | `latitud` | VARCHAR(30) | Extraído de `point`: `SUBSTRING_INDEX(TRIM(REPLACE(REPLACE(SUBSTRING(point,6),'(', ''),')','')),' ',-1)`. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 06
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/procesarFileCamaras` como el paso índice `5` del pipeline (`i = 5`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `6_Camaras_Tipo_x_OT-` y seleccionando el archivo con la marca de tiempo más reciente (`6_Camaras_Tipo_x_OT-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se invoca `uploadDataCamara(false, ...)` generando respuesta controlada de error.
4. **Paso 4 (Ingesta Masiva y Parseo Geoespacial):**
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `a_carga_camara`.
   - Derivación matemática de coordenadas `longitud` y `latitud` a partir del texto `POINT(...)`.
   - Ejecución de sentencia de saneamiento:
     ```sql
     DELETE FROM a_carga_camara WHERE orden_trabajo_codigo = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo camaras ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo camaras ftp", file: "..."}`. La interfaz actualiza el marcador al 25% y procede al Lote 07 (`/procesarFileDuctos`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 06"]
        A["Recibir Invocación POST /procesarFileCamaras"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterial6CamarasTipoXOT"]
        C --> D["Filtrar Patrón 6_Camaras_Tipo_x_OT-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar LOAD DATA LOCAL INFILE hacia a_carga_camara"]
        G --> H["Calcular latitud y longitud desde POINT(X Y)"]
        H --> I["Ejecutar DELETE FROM a_carga_camara WHERE orden_trabajo_codigo = ''"]
        I --> J["Insertar Registro en log_tranferencia_wu"]
        J --> K["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> L["Ejecutar uploadDataCamara(false)"]
        L --> M["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 06"]
        K --> N["Retornar JSON al Frontend"]
        M --> N
        N --> O["UI Incrementa Barra de Progreso a 25%"]
        O --> P["Disparar Lote 07: /procesarFileDuctos"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_archivo_robot_reload
    participant MdlRobot as m_carga_archivo_robot
    participant MdlUtils as m_utils
    participant FS as Servidor SFTP (Filesystem)
    participant BD as Base de Datos MySQL (PlanObra)

    UI->>Ctrl: POST /procesarFileCamaras
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterial6CamarasTipoXOT, "6_Camaras_Tipo_x_OT-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataCamara($file_path, end($datetime_))
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO a_carga_camara
        MdlRobot->>BD: DELETE FROM a_carga_camara WHERE orden_trabajo_codigo = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo camaras ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 25% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: uploadDataCamara(false, end($datetime_))
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "Error al procesar archivo de camaras"}
        UI->>UI: Detiene pipeline en 25% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`25%`) | Se actualiza automáticamente tras la respuesta positiva de `/procesarFileCamaras`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`06`), Nombre de Acción (`procesarFileCamaras`), Archivo (`6_Camaras_Tipo_x_OT-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-CAMARAS-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Retorno `error = 1`, parada de pipeline | "No se encontró el archivo de cámaras subterráneas en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-CAMARAS-02` | `uploadDataCamara() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla a_carga_camara." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-CAMARAS-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar procesarFileCamaras." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Georreferenciación de Infraestructura Subterránea):** Toda cámara subterránea en formato WKT (`POINT (X Y)`) debe descomponerse en atributos independientes `longitud` y `latitud`. Registros sin código de Orden de Trabajo son descartados como líneas huérfanas de exportación.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Parseo Geoespacial de Cámaras Subterráneas (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para registrar y actualizar la posición geográfica de cámaras subterráneas asociadas a órdenes de trabajo de red fija.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/procesarFileCamaras`.
  - Presencia del archivo `6_Camaras_Tipo_x_OT-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Ejecutar la ingesta masiva en la tabla `a_carga_camara`.
  - Parsear cadenas `POINT (longitud latitud)` hacia campos separados.
  - Eliminar registros con `orden_trabajo_codigo` en blanco.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `a_carga_camara` actualizada con las cámaras subterráneas de red.
  - Progreso del pipeline global actualizado al 25%.
* 📌 *Traza Legacy de Verificación:* Método `procesarArchivoCamaras()` en `C_carga_archivo_robot_reload.php` y método `uploadDataCamara()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de cámaras subterráneas son consumidos por los motores de diseño de canalizaciones, verificación de accesos en troncales de Planta Externa y validación de permisos municipales en el módulo de Licencias.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `6_Camaras_Tipo_x_OT-20261014_173000.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 5 y dispara `/procesarFileCamaras`,  
  *entonces* los registros se insertan en `a_carga_camara`, se depuran filas sin código de OT, se registra el evento en `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 25%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/procesarFileCamaras`,  
  *entonces* el sistema captura la excepción, retorna `{error: 1}`, detiene el pipeline en 25% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
