---
flow_id: "FL-FIJ-SUB-SUBIRARCHIVOCABLEADOPKP"
name: "Lote 05: Ingesta SFTP Cableado Paquetizado PKP por OT"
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
  route: "/subirArchivoCableadoPkp"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoCableadoPkp"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_subirArchivoCableadoPkp.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 05: Ingesta SFTP Cableado Paquetizado PKP por OT (`/subirArchivoCableadoPkp`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-SUBIRARCHIVOCABLEADOPKP`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoCableadoPkp()`  
> **Ruta Endpoint AJAX:** `/subirArchivoCableadoPkp` | **Progreso en Pipeline:** `20%`  
> **Dataset Físico Relacionado:** `CABLEADO_PKP-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/subirArchivoCableadoPkp` constituye el **Lote 20%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, parseo e ingesta masiva del último archivo generado por SIROPE para metrados de cableado en órdenes de trabajo paquetizadas (`CABLEADO_PKP-*.csv`), suspendiendo temporalmente las restricciones de clave foránea (`FOREIGN_KEY_CHECKS = 0`), poblando la tabla operativa `ot_info_pkp` con longitudes estimadas, reales y sobrantes, depurando registros inválidos sin código de orden (`DELETE WHERE codigo_orden = ''`), y registrando la auditoría de ejecución en las bitácoras `log_registro_archivos_ot` (tipo archivo 11) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 20%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva (LOAD DATA LOCAL INFILE)** | I | I | **A / R** | I |
| **4. Depuración y Control de Integridad Referencial** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterial2CablesDetalleXOT`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `CABLEADO_PKP-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`ot_info_pkp`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`ot_info_pkp`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `codigo_orden` | `codigo_orden` | VARCHAR(50) | Código de la Orden de Trabajo PKP; clave de depuración (`DELETE WHERE codigo_orden = ''`). |
| 02 | `estado` | `estado` | VARCHAR(50) | Estado actual del cableado en SIROPE. |
| 03 | `codigo_estandar` | `codigo_estandar` | VARCHAR(50) | Código normalizado del tramo de cable de fibra. |
| 04 | `long_estimado_total` | `long_estimado_total` | DECIMAL(10,2) | Longitud total estimada en ingeniería de diseño (metros). |
| 05 | `long_real_total` | `long_real_total` | DECIMAL(10,2) | Metrado real instalado y tendido en campo (metros). |
| 06 | `long_real_sobra` | `long_real_sobra` | DECIMAL(10,2) | Longitud residual o excedente de bobina (metros). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 05
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/subirArchivoCableadoPkp` como el paso índice `4` del pipeline (`i = 4`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `CABLEADO_PKP-` y seleccionando el archivo con la marca de tiempo más reciente (`CABLEADO_PKP-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 11`, `descripcion = 'No se encontro el archivo'`) y se detiene el flujo con error controlado.
4. **Paso 4 (Ingesta Masiva y Control de Integridad):**
   - Ejecución de sentencia de suspensión de claves foráneas: `SET FOREIGN_KEY_CHECKS = 0;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `ot_info_pkp`.
   - Reactivación obligatoria de integridad referencial: `SET FOREIGN_KEY_CHECKS = 1;`.
   - Inserción en `log_registro_archivos_ot` con los metadatos del archivo procesado (`nombre_archivo`, `fecha_archivo`, `tipo_archivo = 11`).
   - Ejecución de sentencia de saneamiento:
     ```sql
     DELETE FROM ot_info_pkp WHERE codigo_orden = '';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo pkp ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo pkp ftp", file: "..."}`. La interfaz actualiza el marcador al 20% y procede al Lote 06 (`/procesarFileCamaras`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 05"]
        A["Recibir Invocación POST /subirArchivoCableadoPkp"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterial2CablesDetalleXOT"]
        C --> D["Filtrar Patrón CABLEADO_PKP-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar SET FOREIGN_KEY_CHECKS = 0"]
        G --> H["Ejecutar LOAD DATA LOCAL INFILE hacia ot_info_pkp"]
        H --> I["Ejecutar SET FOREIGN_KEY_CHECKS = 1"]
        I --> J["Insertar Metadatos en log_registro_archivos_ot (tipo = 11)"]
        J --> K["Ejecutar DELETE FROM ot_info_pkp WHERE codigo_orden = ''"]
        K --> L["Insertar Registro en log_tranferencia_wu"]
        L --> M["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> N["Insertar Log de Archivo No Encontrado en log_registro_archivos_ot"]
        N --> O["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 05"]
        M --> P["Retornar JSON al Frontend"]
        O --> P
        P --> Q["UI Incrementa Barra de Progreso a 20%"]
        Q --> R["Disparar Lote 06: /procesarFileCamaras"]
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

    UI->>Ctrl: POST /subirArchivoCableadoPkp
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterial2CablesDetalleXOT, "CABLEADO_PKP-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataCableadoPkp($file_path, $arrayInsert)
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 0
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO ot_info_pkp
        MdlRobot->>BD: SET FOREIGN_KEY_CHECKS = 1
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 11)
        MdlRobot->>BD: DELETE FROM ot_info_pkp WHERE codigo_orden = ''
        BD-->>MdlRobot: Confirmación de carga y depuración
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo pkp ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 20% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: insertarLogRegArchivosOT(arrayInsertConError)
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el archivo')
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "No se encontro el archivo"}
        UI->>UI: Detiene pipeline en 20% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`20%`) | Se actualiza automáticamente tras la respuesta positiva de `/subirArchivoCableadoPkp`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`05`), Nombre de Acción (`subirArchivoCableadoPkp`), Archivo (`CABLEADO_PKP-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-CABPKP-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Registro en log_registro_archivos_ot, retorno `error = 1` | "No se encontró el archivo de cableado PKP en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-CABPKP-02` | `uploadDataCableadoPkp() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla ot_info_pkp." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-CABPKP-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar subirArchivoCableadoPkp." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Metrados de Cableado PKP):** Toda orden paquetizada debe contar con su identificador `codigo_orden`. Registros con código vacío son descartados como líneas huérfanas de exportación. Los metrados reales (`long_real_total`) y excedentes (`long_real_sobra`) deben ser valores decimales no negativos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Saneamiento de Metrados de Cableado PKP (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para actualizar los metrados reales, estimados y sobrantes de tendido de cable de fibra en órdenes paquetizadas.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/subirArchivoCableadoPkp`.
  - Presencia del archivo `CABLEADO_PKP-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Suspender temporalmente las restricciones de clave foránea.
  - Ejecutar la ingesta masiva en la tabla `ot_info_pkp`.
  - Reactivar las restricciones de clave foránea.
  - Registrar la metadata del archivo en `log_registro_archivos_ot` con tipo de archivo 11.
  - Eliminar registros con `codigo_orden` en blanco.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `ot_info_pkp` actualizada con los metrados físicos de cableado paquetizado.
  - Progreso del pipeline global actualizado al 20%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoCableadoPkp()` en `C_carga_archivo_robot_reload.php` y método `uploadDataCableadoPkp()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los metrados de cableado PKP son consumidos por los motores de liquidación de órdenes de compra de mano de obra (PO MO), control de mermas de bobinas de cable y auditorías de rendición de cuentas entre Telefónica y las empresas colaboradoras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `CABLEADO_PKP-20261014_170000.csv` en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 4 y dispara `/subirArchivoCableadoPkp`,  
  *entonces* los registros se insertan en `ot_info_pkp`, se depuran filas sin código de orden, se registran eventos en `log_registro_archivos_ot` y `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 20%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/subirArchivoCableadoPkp`,  
  *entonces* el sistema inserta el log de advertencia en `log_registro_archivos_ot`, retorna `{error: 1}`, detiene el pipeline en 20% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
