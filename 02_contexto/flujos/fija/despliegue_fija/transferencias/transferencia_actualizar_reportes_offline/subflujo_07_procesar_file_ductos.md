---
flow_id: "FL-FIJ-SUB-PROCESARFILEDUCTOS"
name: "Lote 07: Ingesta SFTP Canalizaciones y Ductos por OT"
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
  route: "/procesarFileDuctos"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoDuctos"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_procesarFileDuctos.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 07: Ingesta SFTP Canalizaciones y Ductos por OT (`/procesarFileDuctos`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-PROCESARFILEDUCTOS`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoDuctos()`  
> **Ruta Endpoint AJAX:** `/procesarFileDuctos` | **Progreso en Pipeline:** `30%`  
> **Dataset Físico Relacionado:** `7_Ductos_Tipo_x_OT-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/procesarFileDuctos` constituye el **Lote 30%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo de geometrías de canalización e ingesta masiva del último archivo generado por SIROPE para ductos y canalizaciones subterráneas por orden de trabajo (`7_Ductos_Tipo_x_OT-*.csv`), suspendiendo temporalmente las restricciones de clave foránea (`FOREIGN_KEY_CHECKS = 0`), poblando la tabla operativa `ductos_tipo_ot`, sanitizando cadenas de coordenadas perimétricas (`SET cadena_coordenadas = REPLACE(...)`), depurando registros inválidos sin código de orden ni banco de ductos (`DELETE WHERE codigo_orden_trabajo = '' AND banco_ductos_id = ''`), y registrando la auditoría de ejecución en las bitácoras `log_registro_archivos_ot` (tipo archivo 4) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 30%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva y Sanitización Geométrica** | I | I | **A / R** | I |
| **4. Depuración y Control de Integridad Referencial** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterial7DuctosTipoXOT`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `7_Ductos_Tipo_x_OT-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`ductos_tipo_ot`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`ductos_tipo_ot`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `codigo_orden_trabajo` | `codigo_orden_trabajo` | VARCHAR(50) | Código de la Orden de Trabajo; clave de depuración. |
| 02 | `estado_actual_ot` | `estado_actual_ot` | VARCHAR(50) | Estado administrativo/operativo de la OT en SIROPE. |
| 03 | `ot_caracteristica` | `ot_caracteristica` | VARCHAR(100) | Característica de la intervención de infraestructura. |
| 04 | `banco_ductos_id` | `banco_ductos_id` | INT | Identificador unívoco del prisma o banco de ductos. |
| 05 | `longitud_cc_bd` | `longitud_cc_bd` | DECIMAL(10,2) | Longitud física de canalización (metros lineales). |
| 06 | `cod_formacion_ducto` | `cod_formacion_ducto` | VARCHAR(50) | Código normalizado de la formación o disposición de ductos. |
| 07 | `tipo_formacion_ducto` | `tipo_formacion_ducto` | VARCHAR(50) | Clasificación de prisma (ej. 2 vías, 4 vías, 6 vías). |
| 08 | `tfd_horizontal` | `tfd_horizontal` | INT | Cantidad de vías horizontales del banco de ductos. |
| 09 | `tfd_vertical` | `tfd_vertical` | INT | Cantidad de vías verticales del banco de ductos. |
| 10 | `tfd_diametro` | `tfd_diametro` | VARCHAR(20) | Diámetro nominal del ducto (pulgadas / mm). |
| 11 | `cadena_coordenadas` | `cadena_coordenadas` | TEXT | Extraído y sanitizado: `REPLACE(REPLACE(SUBSTRING(cadena_coordenadas,11),'(', ''),')','')`. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 07
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/procesarFileDuctos` como el paso índice `6` del pipeline (`i = 6`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `7_Ductos_Tipo_x_OT-` y seleccionando el archivo con la marca de tiempo más reciente (`7_Ductos_Tipo_x_OT-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 4`, `descripcion = 'No se encontro el archivo'`) y se detiene el flujo con error controlado.
4. **Paso 4 (Ingesta Masiva y Control de Integridad):**
   - Ejecución de sentencia de suspensión de claves foráneas: `SET FOREIGN_KEY_CHECKS = 0;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `ductos_tipo_ot`.
   - Sanitización en línea de la cadena geométrica eliminando prefijos y paréntesis de coordenadas.
   - Reactivación obligatoria de integridad referencial: `SET FOREIGN_KEY_CHECKS = 1;`.
   - Inserción en `log_registro_archivos_ot` con los metadatos del archivo procesado (`nombre_archivo`, `fecha_archivo`, `tipo_archivo = 4`).
   - Ejecución de sentencia de depuración:
     ```sql
     DELETE FROM ductos_tipo_ot WHERE codigo_orden_trabajo = '' AND banco_ductos_id = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo ductos ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo ductos ftp", file: "..."}`. La interfaz actualiza el marcador al 30% y procede al Lote 08 (`/procesarFileCtoConstruido`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 07"]
        A["Recibir Invocación POST /procesarFileDuctos"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterial7DuctosTipoXOT"]
        C --> D["Filtrar Patrón 7_Ductos_Tipo_x_OT-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar SET FOREIGN_KEY_CHECKS = 0"]
        G --> H["Ejecutar LOAD DATA LOCAL INFILE hacia ductos_tipo_ot"]
        H --> I["Sanitizar cadena_coordenadas"]
        I --> J["Ejecutar SET FOREIGN_KEY_CHECKS = 1"]
        J --> K["Insertar Metadatos en log_registro_archivos_ot (tipo = 4)"]
        K --> L["Ejecutar DELETE WHERE codigo_orden_trabajo = '' AND banco_ductos_id = ''"]
        L --> M["Insertar Registro en log_tranferencia_wu"]
        M --> N["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> O["Insertar Log de Archivo No Encontrado en log_registro_archivos_ot"]
        O --> P["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 07"]
        N --> Q["Retornar JSON al Frontend"]
        P --> Q
        Q --> R["UI Incrementa Barra de Progreso a 30%"]
        R --> S["Disparar Lote 08: /procesarFileCtoConstruido"]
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

    UI->>Ctrl: POST /procesarFileDuctos
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterial7DuctosTipoXOT, "7_Ductos_Tipo_x_OT-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataDucto($file_path, $arrayInsert)
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 0
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO ductos_tipo_ot
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 1
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 4)
        MdlRobot->>BD: DELETE FROM ductos_tipo_ot WHERE codigo_orden_trabajo = '' AND banco_ductos_id = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo ductos ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 30% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: insertarLogRegArchivosOT(arrayInsertConError)
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el archivo')
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "No se encontro el archivo"}
        UI->>UI: Detiene pipeline en 30% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`30%`) | Se actualiza automáticamente tras la respuesta positiva de `/procesarFileDuctos`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`07`), Nombre de Acción (`procesarFileDuctos`), Archivo (`7_Ductos_Tipo_x_OT-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-DUCTOS-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Registro en log_registro_archivos_ot, retorno `error = 1` | "No se encontró el archivo de ductos en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-DUCTOS-02` | `uploadDataDucto() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla ductos_tipo_ot." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-DUCTOS-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar procesarFileDuctos." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Redes de Canalización y Ductos):** Todo tramo de ducto debe pertenecer a una Orden de Trabajo o banco de ductos unívoco (`banco_ductos_id`). Registros simultáneamente sin código de OT y sin banco de ductos son descartados como líneas huérfanas. Las coordenadas perimétricas deben sanitizarse eliminando caracteres estructurales antes de su persistencia.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Sanitización de Prismas de Ductos (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para actualizar el trazado geométrico, capacidad de vías y diámetros de los bancos de ductos subterráneos de red fija.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/procesarFileDuctos`.
  - Presencia del archivo `7_Ductos_Tipo_x_OT-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Suspender temporalmente las restricciones de clave foránea.
  - Ejecutar la ingesta masiva en la tabla `ductos_tipo_ot`.
  - Sanitizar la cadena de coordenadas en la sentencia SQL.
  - Reactivar las restricciones de clave foránea.
  - Registrar la metadata del archivo en `log_registro_archivos_ot` con tipo de archivo 4.
  - Eliminar registros sin OT y sin banco de ductos.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `ductos_tipo_ot` actualizada con las canalizaciones de red externa.
  - Progreso del pipeline global actualizado al 30%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoDuctos()` en `C_carga_archivo_robot_reload.php` y método `uploadDataDucto()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de ductos y canalizaciones son insumo directo para el diseño de tendido de fibra en troncales de Planta Externa, auditoría de ocupación de vías subterráneas y valorización de obras civiles de canalización compartida.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `7_Ductos_Tipo_x_OT-20261014_174500.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 6 y dispara `/procesarFileDuctos`,  
  *entonces* los registros se insertan en `ductos_tipo_ot`, se sanitizan las geometrías, se depuran filas corruptas, se registran eventos en `log_registro_archivos_ot` y `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 30%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/procesarFileDuctos`,  
  *entonces* el sistema inserta el log de advertencia en `log_registro_archivos_ot`, retorna `{error: 1}`, detiene el pipeline en 30% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
