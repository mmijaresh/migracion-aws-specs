---
flow_id: "FL-FIJ-SUB-SUBIRARCHIVOACOMETIDA"
name: "Lote 02: Ingesta SFTP Acometidas de Fibra por OT"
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
  route: "/subirArchivoAcometida"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoAcometida"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_subirArchivoAcometida.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 02: Ingesta SFTP Acometidas de Fibra por OT (`/subirArchivoAcometida`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-SUBIRARCHIVOACOMETIDA`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoAcometida()`  
> **Ruta Endpoint AJAX:** `/subirArchivoAcometida` | **Progreso en Pipeline:** `5%`  
> **Dataset Físico Relacionado:** `1_Cables_conteo.tipo_x_OT-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/subirArchivoAcometida` constituye el **Lote 5%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo e ingesta masiva del último archivo generado por SIROPE para acometidas y tramos de cable por orden de trabajo (`1_Cables_conteo.tipo_x_OT-*.csv`), desactivando temporalmente las restricciones de clave foránea (`FOREIGN_KEY_CHECKS = 0`), poblando la tabla operativa `ot_cable_acometida`, depurando registros inválidos sin código de acometida (`DELETE WHERE codigo = ''`), y registrando la auditoría de ejecución en las bitácoras `log_registro_archivos_ot` (tipo archivo 14) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 5%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva (LOAD DATA LOCAL INFILE)** | I | I | **A / R** | I |
| **4. Depuración y Control de Integridad Referencial** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterial1CablesConteo_TipoXOT`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `1_Cables_conteo.tipo_x_OT-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`ot_cable_acometida`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`ot_cable_acometida`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `codigo` | `codigo` | VARCHAR(50) | Código unívoco del cable de acometida; clave de depuración (`DELETE WHERE codigo = ''`). |
| 02 | `codigo_estandar` | `codigo_estandar` | VARCHAR(50) | Identificador estandarizado de red o elemento de empalme. |
| 03 | `tramo_cable` | `tramo_cable` | VARCHAR(100) | Longitud física o descripción técnica del tramo tendido. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 02
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/subirArchivoAcometida` como el paso índice `1` del pipeline (`i = 1`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `1_Cables_conteo.tipo_x_OT-` y seleccionando el archivo con la marca de tiempo más reciente (`1_Cables_conteo.tipo_x_OT-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 14`, `descripcion = 'No se encontro el archivo'`) y se detiene el flujo con error controlado.
4. **Paso 4 (Ingesta Masiva y Control de Integridad):**
   - Ejecución de sentencia de suspensión de claves foráneas: `SET FOREIGN_KEY_CHECKS = 0;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `ot_cable_acometida`.
   - Reactivación obligatoria de integridad referencial: `SET FOREIGN_KEY_CHECKS = 1;`.
   - Inserción en `log_registro_archivos_ot` con los metadatos del archivo procesado (`nombre_archivo`, `fecha_archivo`, `tipo_archivo = 14`).
   - Ejecución de sentencia de saneamiento:
     ```sql
     DELETE FROM ot_cable_acometida WHERE codigo = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo acometida ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo acometida ftp", file: "..."}`. La interfaz actualiza el marcador al 5% y procede al Lote 03 (`/subirArchivoCtoExterno`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 02"]
        A["Recibir Invocación POST /subirArchivoAcometida"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterial1CablesConteo_TipoXOT"]
        C --> D["Filtrar Patrón 1_Cables_conteo.tipo_x_OT-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar SET FOREIGN_KEY_CHECKS = 0"]
        G --> H["Ejecutar LOAD DATA LOCAL INFILE hacia ot_cable_acometida"]
        H --> I["Ejecutar SET FOREIGN_KEY_CHECKS = 1"]
        I --> J["Insertar Metadatos en log_registro_archivos_ot (tipo = 14)"]
        J --> K["Ejecutar DELETE FROM ot_cable_acometida WHERE codigo = ''"]
        K --> L["Insertar Registro en log_tranferencia_wu"]
        L --> M["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> N["Insertar Log de Archivo No Encontrado en log_registro_archivos_ot"]
        N --> O["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 02"]
        M --> P["Retornar JSON al Frontend"]
        O --> P
        P --> Q["UI Incrementa Barra de Progreso a 5%"]
        Q --> R["Disparar Lote 03: /subirArchivoCtoExterno"]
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

    UI->>Ctrl: POST /subirArchivoAcometida
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterial1CablesConteo_TipoXOT, "1_Cables_conteo.tipo_x_OT-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataAcometida($file_path, $arrayInsert)
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 0
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO ot_cable_acometida
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 1
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 14)
        MdlRobot->>BD: DELETE FROM ot_cable_acometida WHERE codigo = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo acometida ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 5% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: insertarLogRegArchivosOT(arrayInsertConError)
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el archivo')
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "No se encontro el archivo"}
        UI->>UI: Detiene pipeline en 5% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`5%`) | Se actualiza automáticamente tras la respuesta positiva de `/subirArchivoAcometida`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`02`), Nombre de Acción (`subirArchivoAcometida`), Archivo (`1_Cables_conteo.tipo_x_OT-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-ACOMET-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Registro en log_registro_archivos_ot, retorno `error = 1` | "No se encontró el archivo de acometidas en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-ACOMET-02` | `uploadDataAcometida() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla ot_cable_acometida." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-ACOMET-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar subirArchivoAcometida." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Acometidas de Fibra Óptica):** Todo cable de acometida debe poseer un código identificador unívoco de infraestructura. Registros con atributo `codigo` vacío o en blanco son considerados basura de exportación y deben eliminarse automáticamente tras la carga.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Saneamiento de Cables de Acometida (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para actualizar el inventario físico de acometidas de fibra óptica vinculadas a órdenes de trabajo de red externa.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/subirArchivoAcometida`.
  - Presencia del archivo `1_Cables_conteo.tipo_x_OT-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Suspender temporalmente las restricciones de clave foránea.
  - Ejecutar la ingesta masiva en la tabla `ot_cable_acometida`.
  - Reactivar las restricciones de clave foránea.
  - Registrar la metadata del archivo en `log_registro_archivos_ot` con tipo de archivo 14.
  - Eliminar registros con `codigo` en blanco.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `ot_cable_acometida` actualizada con el trazado físico de acometidas de red.
  - Progreso del pipeline global actualizado al 5%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoAcometida()` en `C_carga_archivo_robot_reload.php` y método `uploadDataAcometida()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de acometida son consumidos por los módulos de verificación de liquidación de Planta Externa, auditoría de metrados de obra y generación de órdenes de compra para el pago de contratistas en proyectos FTTH.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `1_Cables_conteo.tipo_x_OT-20261014_140000.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 1 y dispara `/subirArchivoAcometida`,  
  *entonces* los registros se insertan en `ot_cable_acometida`, se depuran filas sin código, se registran eventos en `log_registro_archivos_ot` y `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 5%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/subirArchivoAcometida`,  
  *entonces* el sistema inserta el log de advertencia en `log_registro_archivos_ot`, retorna `{error: 1}`, detiene el pipeline en 5% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
