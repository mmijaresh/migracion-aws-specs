---
flow_id: "FL-FIJ-SUB-PROCESARFILECTOCONSTRUIDO"
name: "Lote 08: Ingesta SFTP CTO Construido SIROPE por OT"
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
  route: "/procesarFileCtoConstruido"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoCotizaSiropeCto"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_procesarFileCtoConstruido.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 08: Ingesta SFTP CTO Construido SIROPE por OT (`/procesarFileCtoConstruido`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-PROCESARFILECTOCONSTRUIDO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoCotizaSiropeCto()`  
> **Ruta Endpoint AJAX:** `/procesarFileCtoConstruido` | **Progreso en Pipeline:** `35%`  
> **Dataset Físico Relacionado:** `CTO_CONSTRUIDO-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/procesarFileCtoConstruido` constituye el **Lote 35%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo geoespacial (WKT) e ingesta masiva del último archivo generado por SIROPE para cajas terminales ópticas (CTO) construidas y validadas en planta externa (`CTO_CONSTRUIDO-*.csv`), poblando la tabla operativa `a_carga_ftp_cto`, abstrayendo la ocupación de hilos (ocupados, libres, total), limpiando cadenas de ubicación geográfica (`SET ubicacion = TRIM(SUBSTRING_INDEX(ubicacion, '-', -1))`), depurando registros inválidos sin identificador de terminal (`DELETE WHERE id_terminal = ''`), y registrando la auditoría de ejecución en la bitácora central `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 35%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva, Parseo WKT y Normalización** | I | I | **A / R** | I |
| **4. Depuración y Control de Calidad** | I | I | **A / R** | I |
| **5. Auditoría Transaccional y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterialCtoConstruido`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `CTO_CONSTRUIDO-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`a_carga_ftp_cto`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`a_carga_ftp_cto`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `id_terminal` | `id_terminal` | INT | Identificador unívoco en SIROPE; clave de depuración (`DELETE WHERE id_terminal = ''`). |
| 02 | `codigo_terminal` | `codigo_terminal` | VARCHAR(50) | Código alfanumérico visible de la caja CTO construida. |
| 03 | `ocupados` | `ocupados` | INT | Cantidad de puertos ópticos actualmente en servicio/ocupados. |
| 04 | `libres` | `libres` | INT | Cantidad de puertos ópticos disponibles para comercialización. |
| 05 | `total` | `total` | INT | Capacidad total nominal de puertos de la caja (ej. 8, 16). |
| 06 | `ubicacion` | `ubicacion` | VARCHAR(150) | Normalizado: `TRIM(SUBSTRING_INDEX(ubicacion, '-', -1))`. |
| 07 | `point` | `point` | VARCHAR(100) | Formato geométrico WKT: `POINT (longitud latitud)`. |
| 08 | *(Calculado)* | `longitud` | VARCHAR(30) | Extraído de `point`: `SUBSTRING_INDEX(TRIM(REPLACE(REPLACE(SUBSTRING(point,6),'(', ''),')','')),' ',1)`. |
| 09 | *(Calculado)* | `latitud` | VARCHAR(30) | Extraído de `point`: `SUBSTRING_INDEX(TRIM(REPLACE(REPLACE(SUBSTRING(point,6),'(', ''),')','')),' ',-1)`. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 08
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/procesarFileCtoConstruido` como el paso índice `7` del pipeline (`i = 7`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `CTO_CONSTRUIDO-` y seleccionando el archivo con la marca de tiempo más reciente (`CTO_CONSTRUIDO-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se invoca `uploadDataCtoConstruido(false, ...)` generando respuesta controlada de error.
4. **Paso 4 (Ingesta Masiva y Parseo Geoespacial):**
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `a_carga_ftp_cto`.
   - Derivación matemática de coordenadas `longitud` y `latitud` a partir de `POINT(...)`.
   - Normalización de texto en columna `ubicacion`.
   - Ejecución de sentencia de saneamiento:
     ```sql
     DELETE FROM a_carga_ftp_cto WHERE id_terminal = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo sirope cto construido'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo sirope cto construido", file: "..."}`. La interfaz actualiza el marcador al 35% y procede al Lote 09 (`/procesarFileOT`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 08"]
        A["Recibir Invocación POST /procesarFileCtoConstruido"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterialCtoConstruido"]
        C --> D["Filtrar Patrón CTO_CONSTRUIDO-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar LOAD DATA LOCAL INFILE hacia a_carga_ftp_cto"]
        G --> H["Calcular latitud/longitud y normalizar ubicacion"]
        H --> I["Ejecutar DELETE FROM a_carga_ftp_cto WHERE id_terminal = ''"]
        I --> J["Insertar Registro en log_tranferencia_wu"]
        J --> K["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> L["Ejecutar uploadDataCtoConstruido(false)"]
        L --> M["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 08"]
        K --> N["Retornar JSON al Frontend"]
        M --> N
        N --> O["UI Incrementa Barra de Progreso a 35%"]
        O --> P["Disparar Lote 09: /procesarFileOT"]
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

    UI->>Ctrl: POST /procesarFileCtoConstruido
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialCtoConstruido, "CTO_CONSTRUIDO-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataCtoConstruido($file_path, end($datetime_))
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO a_carga_ftp_cto
        MdlRobot->>BD: DELETE FROM a_carga_ftp_cto WHERE id_terminal = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo sirope cto construido", file: path}
        UI->>UI: Actualiza EasyPieChart a 35% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: uploadDataCtoConstruido(false, end($datetime_))
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "Error al procesar archivo cto construido"}
        UI->>UI: Detiene pipeline en 35% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`35%`) | Se actualiza automáticamente tras la respuesta positiva de `/procesarFileCtoConstruido`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`08`), Nombre de Acción (`procesarFileCtoConstruido`), Archivo (`CTO_CONSTRUIDO-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-CTOCON-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Retorno `error = 1`, parada de pipeline | "No se encontró el archivo de CTO construidos en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-CTOCON-02` | `uploadDataCtoConstruido() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla a_carga_ftp_cto." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-CTOCON-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar procesarFileCtoConstruido." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Cajas CTO Construidas y Capacidad Óptica):** Toda caja CTO construida en SIROPE debe contar con identificador unívoco `id_terminal`. La suma de puertos libres y ocupados debe coincidir con el total nominal de puertos. Registros con identificador nulo o vacío deben eliminarse automáticamente tras la carga.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Saneamiento de Terminales CTO Construidos (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para actualizar el inventario y disponibilidad de puertos ópticos de cajas terminales CTO construidas en campo.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/procesarFileCtoConstruido`.
  - Presencia del archivo `CTO_CONSTRUIDO-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Ejecutar la ingesta masiva en la tabla `a_carga_ftp_cto`.
  - Parsear coordenadas WKT `POINT (longitud latitud)` y normalizar la cadena de ubicación.
  - Eliminar registros con `id_terminal` en blanco.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `a_carga_ftp_cto` actualizada con los CTO construidos y la capacidad de puertos ópticos.
  - Progreso del pipeline global actualizado al 35%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoCotizaSiropeCto()` en `C_carga_archivo_robot_reload.php` y método `uploadDataCtoConstruido()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de CTO construidos alimentan la consola de facilidades técnicas de red en cotizaciones SISEGO, permitiendo calcular la disponibilidad real de hilos para altas comerciales y ventas corporativas B2B/B2C.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `CTO_CONSTRUIDO-20261014_175000.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 7 y dispara `/procesarFileCtoConstruido`,  
  *entonces* los registros se insertan en `a_carga_ftp_cto`, se depuran filas sin ID de terminal, se registra el evento en `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 35%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/procesarFileCtoConstruido`,  
  *entonces* el sistema captura la excepción, retorna `{error: 1}`, detiene el pipeline en 35% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
