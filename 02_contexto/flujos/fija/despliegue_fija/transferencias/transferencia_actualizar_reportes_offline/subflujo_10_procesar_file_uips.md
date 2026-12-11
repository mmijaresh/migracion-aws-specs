---
flow_id: "FL-FIJ-SUB-PROCESARFILEUIPS"
name: "Lote 10: Ingesta SFTP UIP FTTH por Manzana y Cuadra"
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
    - "HU-FIJ-254"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/procesarFileUips"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/subirArchivoUipsFTTH"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_procesarFileUips.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 10: Ingesta SFTP UIP FTTH por Manzana y Cuadra (`/procesarFileUips`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-PROCESARFILEUIPS`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `subirArchivoUipsFTTH()`  
> **Ruta Endpoint AJAX:** `/procesarFileUips` | **Progreso en Pipeline:** `45%`  
> **Dataset Físico Relacionado:** `UIPS_FTTX_CUADRA-YYYYMMDD_HHMMSS.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/procesarFileUips` constituye el **Lote 45%** del pipeline secuencial de refresco off-line orquestado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección, ingesta masiva y depuración de calidad de datos del último archivo generado por SIROPE para Unidades Inmobiliarias Potenciales (UIP) de fibra óptica al hogar (`UIPS_FTTX_CUADRA-*.csv`), poblando la tabla operacional `ftp_uips_ftth_x_cuadra`, depurando inconsistencias de cuantificación negativa o registros corruptos, y registrando la auditoría de ejecución en las bitácoras centrales `log_registro_archivos_ot` (tipo archivo 10) y `log_tranferencia_wu`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 45%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva (LOAD DATA LOCAL INFILE)** | I | I | **A / R** | I |
| **4. Depuración de Calidad y Limpieza de Datos** | I | I | **A / R** | I |
| **5. Auditoría Transaccional Dual y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterialUipsFttxCuadra`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `UIPS_FTTX_CUADRA-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`ftp_uips_ftth_x_cuadra`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`ftp_uips_ftth_x_cuadra`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `itemplan` | `itemplan` | VARCHAR(50) | Inserción directa; no admite valores vacíos (`LENGTH(itemplan) > 0`). |
| 02 | `cuadra_id` | `cuadra_id` | INT | Identificador técnico de la cuadra o segmento catastral. |
| 03 | `cuadra_codigo` | `cuadra_codigo` | VARCHAR(50) | Código alfanumérico visible de la cuadra. |
| 04 | `uip_totales` | `uip_totales` | INT | Cantidad consolidada de unidades inmobiliarias potenciales. |
| 05 | `uips_residencia_casas` | `uips_residencia_casas` | INT | Cuantificación de casas residenciales; exige formato numérico entero no negativo. |
| 06 | `uips_negocio` | `uips_negocio` | INT | Cuantificación de locales comerciales/negocios; exige formato numérico no negativo. |
| 07 | `uips_residencia_apartamentos` | `uips_residencia_apartamentos` | INT | Cuantificación de departamentos multifamiliares. |
| 08 | `cadena_coordenadas` | `cadena_coordenadas` | TEXT | Polígono geométrico o coordenadas perimétricas de la manzana/cuadra. |
| 09 | `distrito` | `distrito` | VARCHAR(100) | Nombre del distrito geográfico asociado al despliegue. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 10
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/procesarFileUips` como el paso índice `9` del pipeline (`i = 9`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `UIPS_FTTX_CUADRA-` y seleccionando el archivo con la marca de tiempo más reciente (`UIPS_FTTX_CUADRA-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 10`, `descripcion = 'No se encontro el archivo'`) y se detiene el flujo con error controlado.
4. **Paso 4 (Ingesta Masiva y Control de Calidad):**
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia la tabla `ftp_uips_ftth_x_cuadra`.
   - Inserción en `log_registro_archivos_ot` con los metadatos del archivo procesado (`nombre_archivo`, `fecha_archivo`, `tipo_archivo = 10`).
   - Ejecución obligatoria de la consulta de depuración de calidad de datos:
     ```sql
     DELETE FROM ftp_uips_ftth_x_cuadra 
     WHERE itemplan = '' 
        OR LENGTH(itemplan) = 0 
        OR uips_residencia_casas < 0 
        OR uips_negocio < 0 
        OR uips_residencia_casas NOT REGEXP '^-?[0-9]+$' 
        OR uips_negocio NOT REGEXP '^-?[0-9]+$';
     ```
5. **Paso 5 (Auditoría Operativa):** Inserción en `log_tranferencia_wu`:
   - `descripcion`: `'termino de cargar archivo uips ftth por cuadra ftp'`
   - `fecha_registro`: Marca de tiempo actual en zona horaria `America/Lima` (`strftime("%Y-%m-%d %H:%M:%S")`).
   - `idUsuario`: Identificador del usuario que inició la sesión (`idPersonaSession`).
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "termino de cargar archivo uips ftth por cuadra ftp", file: "..."}`. La interfaz actualiza el marcador al 45% y procede al Lote 11 (`/cargaEdificio`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 10"]
        A["Recibir Invocación POST /procesarFileUips"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterialUipsFttxCuadra"]
        C --> D["Filtrar Patrón UIPS_FTTX_CUADRA-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva"]
        F -- "Sí" --> G["Ejecutar LOAD DATA LOCAL INFILE hacia ftp_uips_ftth_x_cuadra"]
        G --> H["Insertar Metadatos en log_registro_archivos_ot (tipo = 10)"]
        H --> I["Ejecutar DELETE de Inconsistencias (Valores Negativos o No Numéricos)"]
        I --> J["Insertar Registro en log_tranferencia_wu"]
        J --> K["Preparar Respuesta Exitosa error = 0"]
    end

    subgraph EXCEPCION["Gestión de Fallas y Archivo Vacío"]
        F -- "No" --> L["Insertar Log de Archivo No Encontrado en log_registro_archivos_ot"]
        L --> M["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph FIN["Cierre del Lote 10"]
        K --> N["Retornar JSON al Frontend"]
        M --> N
        N --> O["UI Incrementa Barra de Progreso a 45%"]
        O --> P["Disparar Lote 11: /cargaEdificio"]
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

    UI->>Ctrl: POST /procesarFileUips
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialUipsFttxCuadra, "UIPS_FTTX_CUADRA-")
    FS-->>Ctrl: Retorna $path_new y $ultimoArchivo

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlRobot: uploadDataUIPxCuadra($file_path, $arrayInsert)
        MdlRobot->>BD: LOAD DATA LOCAL INFILE INTO ftp_uips_ftth_x_cuadra
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 10)
        MdlRobot->>BD: DELETE FROM ftp_uips_ftth_x_cuadra WHERE itemplan = '' OR uips_residencia_casas < 0 ...
        BD-->>MdlRobot: Confirmación de carga y depuración de consistencia
        MdlRobot-->>Ctrl: Retorna responseCarga (EXIT_SUCCESS)

        Ctrl->>MdlUtils: insertarLOGTransWU(descripcion, fecha, idUsuario)
        MdlUtils->>BD: INSERT INTO log_tranferencia_wu
        BD-->>MdlUtils: Confirmación de inserción
        MdlUtils-->>Ctrl: Retorna reponseInsertLog (EXIT_SUCCESS)

        Ctrl-->>UI: JSON {error: 0, msj: "termino de cargar archivo uips ftth por cuadra ftp", file: path}
        UI->>UI: Actualiza EasyPieChart a 45% y loguea fila exitosa
    else Archivo No Existe o Vacío
        Ctrl->>MdlRobot: insertarLogRegArchivosOT(arrayInsertConError)
        MdlRobot->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el archivo')
        MdlRobot-->>Ctrl: Retorna responseCarga con error
        Ctrl-->>UI: JSON {error: 1, msj: "No se encontro el archivo"}
        UI->>UI: Detiene pipeline en 45% y marca error visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`45%`) | Se actualiza automáticamente tras la respuesta positiva de `/procesarFileUips`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`10`), Nombre de Acción (`procesarFileUips`), Archivo (`UIPS_FTTX_CUADRA-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-UIPS-01` | `!file_exists($path_new) || filesize == 0` | Operaciones SIROPE / Infraestructura | Registro en log_registro_archivos_ot, retorno `error = 1` | "No se encontró el archivo de UIPs FTTH en la ruta SFTP." |
| **Fallo en LOAD DATA INFILE** | `MSG-FIJ-UIPS-02` | `uploadDataUIPxCuadra() error` | Base de Datos PlanObra | Excepción de BD, parada de pipeline | "Error al importar datos masivos en tabla ftp_uips_ftth_x_cuadra." |
| **Fallo en Bitácora Auditoría** | `MSG-FIJ-UIPS-03` | `insertarLOGTransWU() error` | Auditoría y Procesos | Detención y reporte en grilla | "Error al registrar la bitácora de auditoría en log_tranferencia_wu." |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar procesarFileUips." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta o mutación batch debe dejar constancia inmutable en la bitácora de auditoría (`log_tranferencia_wu`), asociando fecha, hora exacta y el identificador del usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint de ingesta masiva puede ejecutarse si el usuario no posee una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Integridad de Demanda Potencial FTTH por Manzana):** Las cuantificaciones de unidades inmobiliarias potenciales (`uips_residencia_casas`, `uips_negocio`) deben ser estrictamente numéricas y mayores o iguales a cero. Cualquier registro con cuantificaciones negativas, caracteres no numéricos o sin Itemplan asociado debe ser purgado inmediatamente de la tabla operativa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona y Depuración de UIPs FTTH por Cuadra (`HU-FIJ-255`)
* **Propósito Operativo:** Leer el archivo plano más reciente depositado por SIROPE para cuantificar la demanda potencial de clientes residenciales y comerciales por cuadra/manzana asociada a los proyectos FTTH.
* **Criterios de Entrada:**
  - Solicitud HTTP POST autenticada hacia `/procesarFileUips`.
  - Presencia del archivo `UIPS_FTTX_CUADRA-*.csv` en el volumen montado del servidor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ordenar cronológicamente los archivos coincidentes con el patrón y seleccionar el último.
  - Ejecutar la ingesta masiva en la tabla `ftp_uips_ftth_x_cuadra`.
  - Registrar la metadata del archivo en `log_registro_archivos_ot` con tipo de archivo 10.
  - Ejecutar depuración matemática de calidad descartando registros con cuantificaciones negativas o `itemplan` vacío.
  - Registrar el log de auditoría en `log_tranferencia_wu`.
* **Resultado y Efecto de Negocio:**
  - Tabla `ftp_uips_ftth_x_cuadra` actualizada y saneada con la demanda potencial de red.
  - Progreso del pipeline global actualizado al 45%.
* 📌 *Traza Legacy de Verificación:* Método `subirArchivoUipsFTTH()` en `C_carga_archivo_robot_reload.php` y método `uploadDataUIPxCuadra()` en `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de UIP por cuadra son insumo directo para los motores de dimensionamiento de splitter, cálculo de penetración comercial de fibra óptica y validación de rentabilidad de proyectos de ampliación de cobertura FTTH en el dominio Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `UIPS_FTTX_CUADRA-20261014_180000.csv` con registros de manzanas en el directorio SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 9 y despacha `/procesarFileUips`,  
  *entonces* los registros se insertan en `ftp_uips_ftth_x_cuadra`, se depuran filas corruptas o negativas, se registran eventos en `log_registro_archivos_ot` y `log_tranferencia_wu`, y el sistema retorna `{error: 0}` avanzando el progreso al 45%.

* **Escenario de Excepción (Archivo Ausente o Vacío):**  
  *Dado que* no existen archivos CSV en la ruta o el archivo posee tamaño de 0 bytes,  
  *cuando* se dispara `/procesarFileUips`,  
  *entonces* el sistema inserta el log de advertencia en `log_registro_archivos_ot`, retorna `{error: 1}`, detiene el pipeline en 45% y muestra el mensaje descriptivo en la consola sin corromper la base de datos.
