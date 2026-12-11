---
flow_id: "FL-FIJ-SUB-SUBIRARCHIVOCTODENTRO"
name: "Lote 04: Ingesta SFTP Cajas CTO Internas en Edificios CV"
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
  route: "/subirArchivoCtoDentro"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoCtoDentro"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_subirArchivoCtoDentro.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 04: Ingesta SFTP Cajas CTO Internas en Edificios CV (`/subirArchivoCtoDentro`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-SUBIRARCHIVOCTODENTRO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoCtoDentro()`  
> **Ruta Endpoint AJAX:** `/subirArchivoCtoDentro` | **Progreso en Pipeline:** `15%`  
> **Dataset Físico Relacionado:** `CTOS_EDIFICIOS-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/subirArchivoCtoDentro` constituye el **Lote 15%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo catastral e ingesta masiva del último archivo generado por SIROPE para cajas terminales ópticas internas ubicadas dentro de predios o condominios de Crecimiento Vertical (`CTOS_EDIFICIOS-*.csv`), suspendiendo temporalmente las restricciones de clave foránea (`FOREIGN_KEY_CHECKS = 0`), poblando la tabla operativa `ot_cto_ubicacion_edificio` con atributos de edificación (pisos, departamentos, bloques, coordenadas), depurando registros inválidos sin código de terminal (`DELETE WHERE codigo = ''`), y registrando la auditoría de ejecución en las bitácoras `log_registro_archivos_ot` (tipo archivo 12) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 15%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva (LOAD DATA LOCAL INFILE)** | I | I | **A / R** | I |
| **4. Depuración y Control de Integridad Referencial** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterialCtoEdificio`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `CTOS_EDIFICIOS-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`ot_cto_ubicacion_edificio`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`ot_cto_ubicacion_edificio`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `id_ot` | `id_ot` | INT | Identificador unívoco de la orden de trabajo. |
| 02 | `ot_codigo` | `ot_codigo` | VARCHAR(50) | Código alfanumérico visible de la OT. |
| 03 | `ot_estado` | `ot_estado` | VARCHAR(50) | Estado administrativo/técnico de la obra. |
| 04 | `id_t` | `id_t` | INT | Identificador técnico del terminal interno. |
| 05 | `situacion` | `situacion` | VARCHAR(50) | Situación operativa del terminal. |
| 06 | `codigo` | `codigo` | VARCHAR(50) | Código normalizado del CTO interno; clave de depuración (`DELETE WHERE codigo = ''`). |
| 07 | `codigo_cms` | `codigo_cms` | VARCHAR(50) | Código identificador en sistema CMS. |
| 08 | `cant_puertos` | `cant_puertos` | INT | Capacidad total de puertos ópticos disponibles. |
| 09 | `piso` | `piso` | VARCHAR(20) | Piso o nivel de ubicación dentro del edificio. |
| 10 | `id_sitio` | `id_sitio` | INT | Identificador del sitio catastral. |
| 11 | `sitio` | `sitio` | VARCHAR(100) | Nombre comercial del sitio o edificio. |
| 12 | `id_site_holder` | `id_site_holder` | INT | Identificador de la entidad operadora del sitio. |
| 13 | `site_holder` | `site_holder` | VARCHAR(100) | Denominación social del site holder. |
| 14 | `condominio` | `condominio` | VARCHAR(100) | Nombre del complejo habitacional o condominio. |
| 15 | `cant_piso` | `cant_piso` | INT | Total de pisos de la edificación. |
| 16 | `cant_departamento` | `cant_departamento` | INT | Total de departamentos del predio. |
| 17 | `cant_bloque` | `cant_bloque` | INT | Cantidad de torres o bloques habitacionales. |
| 18 | `cant_depa_piso` | `cant_depa_piso` | INT | Densidad de departamentos promedio por piso. |
| 19 | `area` | `area` | VARCHAR(50) | Zona geográfica u operativa. |
| 20 | `distrito` | `distrito` | VARCHAR(100) | Distrito geográfico donde se emplaza el predio. |
| 21 | `tipo_direccion` | `tipo_direccion` | VARCHAR(50) | Tipo de vía (Avenida, Jirón, Calle, etc.). |
| 22 | `nombre_direccion` | `nombre_direccion` | VARCHAR(150) | Nombre de la arteria vial. |
| 23 | `num_predial` | `num_predial` | VARCHAR(50) | Numeración predial o municipal. |
| 24 | `coordenadas_edificio` | `coordenadas_edificio` | VARCHAR(100) | Coordenadas geoespaciales del acceso principal al predio. |
| 25 | `area_edificio` | `area_edificio` | VARCHAR(50) | Segmentación de área técnica o comercial. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 04
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/subirArchivoCtoDentro` como el paso índice `3` del pipeline (`i = 3`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `CTOS_EDIFICIOS-` y seleccionando el archivo con la marca de tiempo más reciente (`CTOS_EDIFICIOS-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 12`, `descripcion = 'No se encontro el archivo'`) y se detiene el flujo con error controlado.
4. **Paso 4 (Ingesta Masiva y Control de Integridad):**
   - Ejecución de sentencia de suspensión de claves foráneas: `SET FOREIGN_KEY_CHECKS = 0;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `ot_cto_ubicacion_edificio`.
   - Reactivación obligatoria de integridad referencial: `SET FOREIGN_KEY_CHECKS = 1;`.
   - Inserción en `log_registro_archivos_ot` con los metadatos del archivo procesado (`nombre_archivo`, `fecha_archivo`, `tipo_archivo = 12`).
   - Ejecución de sentencia de saneamiento:
     ```sql
     DELETE FROM ot_cto_ubicacion_edificio WHERE codigo = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo cto interno ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo cto interno ftp", file: "..."}`. La interfaz actualiza el marcador al 15% y procede al Lote 05 (`/subirArchivoCableadoPkp`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 04"]
        A["Recibir Invocación POST /subirArchivoCtoDentro"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterialCtoEdificio"]
        C --> D["Filtrar Patrón CTOS_EDIFICIOS-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar SET FOREIGN_KEY_CHECKS = 0"]
        G --> H["Ejecutar LOAD DATA LOCAL INFILE hacia ot_cto_ubicacion_edificio"]
        H --> I["Ejecutar SET FOREIGN_KEY_CHECKS = 1"]
        I --> J["Insertar Metadatos en log_registro_archivos_ot (tipo = 12)"]
        J --> K["Ejecutar DELETE FROM ot_cto_ubicacion_edificio WHERE codigo = ''"]
        K --> L["Insertar Registro en log_tranferencia_wu"]
        L --> M["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> N["Insertar Log de Archivo No Encontrado en log_registro_archivos_ot"]
        N --> O["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 04"]
        M --> P["Retornar JSON al Frontend"]
        O --> P
        P --> Q["UI Incrementa Barra de Progreso a 15%"]
        Q --> R["Disparar Lote 05: /subirArchivoCableadoPkp"]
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

    UI->>Ctrl: POST /subirArchivoCtoDentro
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialCtoEdificio, "CTOS_EDIFICIOS-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataCtoDentro($file_path, $arrayInsert)
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 0
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO ot_cto_ubicacion_edificio
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 1
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 12)
        MdlRobot->>BD: DELETE FROM ot_cto_ubicacion_edificio WHERE codigo = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo cto interno ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 15% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: insertarLogRegArchivosOT(arrayInsertConError)
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el archivo')
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "No se encontro el archivo"}
        UI->>UI: Detiene pipeline en 15% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`15%`) | Se actualiza automáticamente tras la respuesta positiva de `/subirArchivoCtoDentro`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`04`), Nombre de Acción (`subirArchivoCtoDentro`), Archivo (`CTOS_EDIFICIOS-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-CTOINT-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Registro en log_registro_archivos_ot, retorno `error = 1` | "No se encontró el archivo de CTO internos en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-CTOINT-02` | `uploadDataCtoDentro() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla ot_cto_ubicacion_edificio." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-CTOINT-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar subirArchivoCtoDentro." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Cajas CTO Internas en Edificios):** Toda caja terminal óptica interna en proyectos de Crecimiento Vertical debe contar con su código identificador unívoco. Registros con atributo `codigo` vacío o en blanco son considerados líneas corruptas y deben eliminarse automáticamente tras la carga.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Saneamiento de Terminales CTO Internos (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para actualizar el inventario catastral de cajas terminales ópticas internas instaladas en predios y condominios de Crecimiento Vertical.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/subirArchivoCtoDentro`.
  - Presencia del archivo `CTOS_EDIFICIOS-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Suspender temporalmente las restricciones de clave foránea.
  - Ejecutar la ingesta masiva en la tabla `ot_cto_ubicacion_edificio` mapeando los 25 atributos catastrales.
  - Reactivar las restricciones de clave foránea.
  - Registrar la metadata del archivo en `log_registro_archivos_ot` con tipo de archivo 12.
  - Eliminar registros con `codigo` en blanco.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `ot_cto_ubicacion_edificio` actualizada con la infraestructura interna de edificios.
  - Progreso del pipeline global actualizado al 15%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoCtoDentro()` en `C_carga_archivo_robot_reload.php` y método `uploadDataCtoDentro()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de CTO internos son consumidos directamente por los módulos de Crecimiento Vertical (CV), validación de factibilidad de altas comerciales FTTH para departamentos y cálculo de liquidación de proyectos inmobiliarios.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `CTOS_EDIFICIOS-20261014_160000.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 3 y dispara `/subirArchivoCtoDentro`,  
  *entonces* los registros se insertan en `ot_cto_ubicacion_edificio`, se depuran filas sin código, se registran eventos en `log_registro_archivos_ot` y `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 15%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/subirArchivoCtoDentro`,  
  *entonces* el sistema inserta el log de advertencia en `log_registro_archivos_ot`, retorna `{error: 1}`, detiene el pipeline en 15% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
