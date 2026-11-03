---
flow_id: "FL-FIJ-SUB-CARGAEDIFICIO"
name: "Lote 11: Ingesta SFTP Cajas CTO en Edificios CV y Recálculo de UIP"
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
  route: "/cargaEdificio"
  permission_db_id: N/A
  controller: "cf_cotizacion/C_carga_archivo_edificio/cargaEdificio"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargaEdificio.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 11: Ingesta SFTP Cajas CTO en Edificios CV y Recálculo de UIP (`/cargaEdificio`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-CARGAEDIFICIO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Crecimiento Vertical)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_edificio.php` -> `cargaEdificio()`  
> **Ruta Endpoint AJAX:** `/cargaEdificio` | **Progreso en Pipeline:** `50%`  
> **Dataset Físico Relacionado:** `CTOS_EDIFICIOS-*.csv`  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/cargaEdificio` constituye el **Lote 50%** del pipeline secuencial de refresco y conciliación masiva ejecutado desde la consola `/reloadAllReport`.
Su objetivo operacional es ejecutar de forma atómica y asíncrona la detección e ingesta masiva del dataset más reciente de cajas CTO en edificios (`CTOS_EDIFICIOS-*.csv`) proveniente de los inventarios de campo de SIROPE para proyectos de Crecimiento Vertical (CV), truncar y poblar las tablas de staging `a_carga_ftp_edificios` y `a_carga_ftp_edificios_detalle`, normalizar la geolocalización parseando coordenadas X/Y (`coordx_edificio`, `coordy_edificio`) y geometrías poligonales desde el WKT, depurar registros sin código de orden de trabajo (`DELETE WHERE codigo_id_ot = ''`), ejecutar el Stored Procedure `CALL sp_actualizarUIP_Edificios_sirope()` para recalcular las Unidades Inmobiliarias Planificadas (UIP) en `planobra`, `planobra_detalle_cv`, `planobra_po` y `planobra_po_detalle_mo`, evaluar y persistir discrepancias de UIP mediante `getDiffBetweenUIPFile()`, y registrar la auditoría en `log_registro_archivos_ot` (tipo archivo 7).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SIROPE SFTP Server |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Ingesta (Paso 50%)** | **A / R** | C | **S** | I |
| **2. Sondeo y Selección de Archivo CSV** | I | I | **A / R** | **S** |
| **3. Carga Masiva y Parseo Geoespacial (LOAD DATA)** | I | I | **A / R** | I |
| **4. Ejecución de Stored Procedure UIP y Conciliación** | I | I | **A / R** | I |
| **5. Auditoría Transaccional y Cierre** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP debe incluir un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Directorio SFTP Origen:** Existencia y permisos de lectura en la ruta configurada en `routeDataSiropeMaterialCtoEdificio`.
3. **Disponibilidad de Datos:** El directorio debe contener al menos un archivo CSV con patrón `CTOS_EDIFICIOS-*.csv` y tamaño superior a 0 bytes (`filesize > 0`).

### 2.2 Estructura del Archivo Origen y Mapeo Canónico (`a_carga_ftp_edificios`)
El archivo CSV se delimita por comas (`,`) con calificadores opcionales de texto comillas dobles (`"`). El mapeo a base de datos se realiza omitiendo la fila de cabecera (`IGNORE 1 LINES`):

| Posición | Campo en Archivo CSV | Columna Destino (`a_carga_ftp_edificios`) | Tipo de Dato | Transformación / Lógica Aplicada |
|:---:|---|---|---|---|
| 01 | `codigo_id_ot` | `codigo_id_ot` | VARCHAR(50) | Código de la Orden de Trabajo; clave de depuración (`DELETE WHERE codigo_id_ot = ''`). |
| 02 | `codigo_ot` | `codigo_ot` | VARCHAR(50) | Código visible de la OT en SIROPE. |
| 03 | `estado_actual` | `estado_actual` | VARCHAR(50) | Estado operativo actual en campo. |
| 04 | `id_t` | `id_t` | INT | Identificador técnico del terminal/CTO. |
| 05 | `situacion` | `situacion` | VARCHAR(50) | Situación física de la instalación. |
| 06 | `codigo` | `codigo` | VARCHAR(50) | Código identificador de la caja CTO. |
| 07 | `codigo_cms` | `codigo_cms` | VARCHAR(50) | Código en el sistema de gestión de planta. |
| 08 | `cant_puertos` | `cant_puertos` | INT | Capacidad total de puertos ópticos. |
| 09 | `piso` | `piso` | VARCHAR(20) | Número o nivel de piso donde se aloja la CTO. |
| 10 | `sitio_id` | `sitio_id` | INT | Identificador de sitio técnico. |
| 11 | `sitio` | `sitio` | VARCHAR(100) | Denominación del sitio de red. |
| 12 | `sitio_holder_id` | `sitio_holder_id` | INT | Identificador de infraestructura soporte. |
| 13 | `sitio_holder` | `sitio_holder` | VARCHAR(100) | Nombre del holder o gabinete contenedor. |
| 14 | `condominio` | `condominio` | VARCHAR(100) | Nombre del conjunto inmobiliario o condominio. |
| 15 | `cantidad_pisos` | `cantidad_pisos` | INT | Cantidad de niveles del edificio. |
| 16 | `cantidad_departamentos` | `cantidad_departamentos` | INT | Total de departamentos/unidades habitacionales. |
| 17 | `cantidad_bloques` | `cantidad_bloques` | INT | Número de torres o bloques constructivos. |
| 18 | `cantidad_depa_piso` | `cantidad_depa_piso` | INT | Distribución promedio por nivel. |
| 19 | `area` | `area` | VARCHAR(50) | Área técnica asociada. |
| 20 | `distrito` | `distrito` | VARCHAR(50) | Distrito territorial del inmueble. |
| 21 | `tipo_direccion` | `tipo_direccion` | VARCHAR(50) | Tipo de vía (Av., Jr., Calle). |
| 22 | `nombre_direccion` | `nombre_direccion` | VARCHAR(255) | Dirección física del predio. |
| 23 | `nombre_predial` | `nombre_predial` | VARCHAR(255) | Denominación registral/catastral. |
| 24 | `point` | `point` | VARCHAR(100) | Geometría WKT `POINT (longitud latitud)`. |
| 25 | `cadena_coordenadas` | `cadena_coordenadas` | TEXT | Coordenadas perimétricas del inmueble. |
| 26 | *(Calculado)* | `coordx_edificio` | VARCHAR(30) | Longitud X: `SUBSTRING_INDEX(..., 1)`. |
| 27 | *(Calculado)* | `coordy_edificio` | VARCHAR(30) | Latitud Y: `SUBSTRING_INDEX(..., -1)`. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 11
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/cargaEdificio` como el paso índice `10` del pipeline (`i = 10`).
2. **Paso 2 (Identificación del Archivo más Reciente):** El backend invoca `$this->getUltimoArchivoCsvPorPatron()` escaneando el directorio configurado para `CTOS_EDIFICIOS-` y seleccionando el archivo con la marca de tiempo más reciente (`CTOS_EDIFICIOS-YYYYMMDD_HHMMSS.csv`).
3. **Paso 3 (Validación de Integridad Física):** Se comprueba que la ruta `$path_new` exista en el filesystem y que su tamaño sea mayor a 0 bytes (`filesize > 0`).
   - Si no existe o está vacío, se registra en `log_registro_archivos_ot` (`tipo_archivo = 7`, `descripcion = 'No se encontro el Archivo'`) y retorna `{error: 0, msj: "El archivo llegó vacío!!"}` sin detener catastróficamente el pipeline.
4. **Paso 4 (Ingesta Masiva y Control Transaccional):**
   - Inicio de transacción (`trans_begin`).
   - Truncado de tablas de staging: `TRUNCATE TABLE a_carga_ftp_edificios;` y `TRUNCATE TABLE a_carga_ftp_edificios_detalle;`.
   - Ejecución de `LOAD DATA LOCAL INFILE` directamente hacia `a_carga_ftp_edificios` calculando `coordx_edificio` y `coordy_edificio`.
   - Depuración de registros sin código de OT:
     ```sql
     DELETE FROM a_carga_ftp_edificios WHERE codigo_id_ot = '';
     ```
   - Invocación al procedimiento de actualización de Unidades Inmobiliarias:
     ```sql
     CALL sp_actualizarUIP_Edificios_sirope();
     ```
   - Si la transacción es exitosa, se confirma con `trans_commit()`, se inserta en `log_registro_archivos_ot` (tipo 7), se evalúan discrepancias con `getDiffBetweenUIPFile()` y se asegura la persistencia permanente con `after_insert_with_permanent_data()`.
   - Si falla el procedimiento o la carga, se revierte con `trans_rollback()`.
5. **Paso 5 (Auditoría Operativa):** Registro del evento en `log_registro_archivos_ot` con los metadatos del archivo procesado.
6. **Paso 6 (Respuesta JSON y Transición):** Retorna `{error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_edificios!!", file: "..."}`. La interfaz actualiza el marcador al 50% y procede al Lote 12 (`/up7`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 11"]
        A["Recibir Invocación POST /cargaEdificio"] --> B["Obtener idPersonaSession"]
    end

    subgraph FS_SCAN["Exploración SFTP"]
        B --> C["Escanear routeDataSiropeMaterialCtoEdificio"]
        C --> D["Filtrar Patrón CTOS_EDIFICIOS-*.csv"]
        D --> E["Ordenar por Timestamp y Tomar Último"]
        E --> F{"¿Existe Archivo y Tamaño > 0 bytes?"}
    end

    subgraph INGESTA["Procesamiento e Ingesta Masiva Staging"]
        F -- "Sí" --> G["Iniciar Transacción trans_begin()"]
        G --> H["Ejecutar TRUNCATE a_carga_ftp_edificios y detalle"]
        H --> I["Ejecutar LOAD DATA LOCAL INFILE con cálculo coordx/coordy"]
        I --> J["Ejecutar DELETE FROM a_carga_ftp_edificios WHERE codigo_id_ot = ''"]
    end

    subgraph SINCRONIZACION_UIP["Sincronización Transaccional de UIP"]
        J --> K["Ejecutar CALL sp_actualizarUIP_Edificios_sirope()"]
        K --> L{"¿Ejecución Exitosa del Procedure?"}
        L -- "Sí" --> M["Confirmar trans_commit()"]
        M --> N["Insertar en log_registro_archivos_ot (tipo = 7)"]
        N --> O["Evaluar getDiffBetweenUIPFile() y aplicar persistencia permanente"]
        O --> P["Preparar Respuesta Exitosa error = 0"]
        L -- "No" --> Q["Revertir trans_rollback()"]
        Q --> R["Insertar Log de Error en log_registro_archivos_ot"]
        R --> S["Retornar error = 1 al Cliente AJAX"]
    end

    subgraph EXCEPCION["Gestión de Archivo Vacío"]
        F -- "No" --> T["Insertar 'No se encontro el Archivo' en log_registro_archivos_ot"]
        T --> U["Retornar error = 0 con mensaje 'El archivo llegó vacío!!'"]
    end

    subgraph FIN["Cierre del Lote 11"]
        P --> V["Retornar JSON al Frontend"]
        S --> V
        U --> V
        V --> W["UI Incrementa Barra de Progreso a 50%"]
        W --> X["Disparar Lote 12: /up7"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_archivo_edificio
    participant MdlEdif as m_carga_archivo_edificio
    participant Filter as M_log_tramas_sirope_filter
    participant FS as Servidor SFTP (Filesystem)
    participant BD as Base de Datos MySQL (PlanObra)

    UI->>Ctrl: POST /cargaEdificio
    Ctrl->>Ctrl: Leer idPersonaSession
    Ctrl->>FS: getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialCtoEdificio, "CTOS_EDIFICIOS-")
    FS-->>Ctrl: Retorna $path_new y $datetime_

    alt Archivo Existe y Tamaño > 0
        Ctrl->>MdlEdif: insert_edificio($file_path, $datetime_)
        MdlEdif->>BD: trans_begin()
        MdlEdif->>BD: TRUNCATE TABLE a_carga_ftp_edificios & detalle
        MdlEdif->>BD: LOAD DATA LOCAL INFILE con cálculo X/Y
        MdlEdif->>BD: DELETE FROM a_carga_ftp_edificios WHERE codigo_id_ot = ''
        MdlEdif->>BD: CALL sp_actualizarUIP_Edificios_sirope()
        alt Stored Procedure y Carga Exitosos
            MdlEdif->>BD: trans_commit()
            MdlEdif->>BD: INSERT INTO log_registro_archivos_ot (tipo_archivo = 7)
            MdlEdif->>Filter: getDiffBetweenUIPFile()
            Filter-->>MdlEdif: Lista de ítems con UIP variable
            loop Cada ítem con discrepancia
                MdlEdif->>Filter: after_insert_with_permanent_data(itemplan, codigo_ot, 'WITH_PERMANENT_DATA')
            end
            MdlEdif-->>Ctrl: Retorna {error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_edificios!!"}
            Ctrl-->>UI: JSON {error: 0, msj: "Se cargo correctamente la tabla a_carga_ftp_edificios!!"}
            UI->>UI: Actualiza EasyPieChart a 50% y loguea fila exitosa
        else Fallo en Procedure o Transacción SQL
            MdlEdif->>BD: trans_rollback()
            MdlEdif->>BD: INSERT INTO log_registro_archivos_ot (error de carga)
            MdlEdif-->>Ctrl: Retorna {error: 1, msj: "Hubo un error al ejectuar el procedure!!"}
            Ctrl-->>UI: JSON {error: 1, msj: "Hubo un error al ejectuar el procedure!!"}
            UI->>UI: Detiene pipeline en 50% y marca error visual
        end
    else Archivo No Existe o Vacío
        Ctrl->>MdlEdif: insert_edificio(false, $datetime_)
        MdlEdif->>BD: INSERT INTO log_registro_archivos_ot (descripcion = 'No se encontro el Archivo')
        MdlEdif-->>Ctrl: Retorna {error: 0, msj: "El archivo llegó vacío!!"}
        Ctrl-->>UI: JSON {error: 0, msj: "El archivo llegó vacío!!"}
        UI->>UI: Actualiza EasyPieChart a 50% con advertencia visual
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`50%`) | Se actualiza automáticamente tras la respuesta positiva de `/cargaEdificio`. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta fila con: Nro. Lote (`11`), Nombre de Acción (`cargaEdificio`), Archivo (`CTOS_EDIFICIOS-*.csv`), Estado (`OK`/`ERROR`) y Mensaje. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se mantiene inhabilitado durante la ejecución para evitar colisiones batch concurrentes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo no Encontrado o Vacío** | `MSG-FIJ-EDIF-001` | `file_path == false` | Operaciones SIROPE / Transmisión | Retorno de advertencia no bloqueante | "El archivo llegó vacío!!" |
| **Fallo al Truncar Tablas** | `MSG-FIJ-EDIF-002` | Error al truncar tablas staging | Base de Datos PlanObra | Rollback transaccional | "Error al truncar las tablas" |
| **Fallo en Carga Masiva a Staging** | `MSG-FIJ-EDIF-003` | `trans_status === false` en LOAD DATA | Base de Datos PlanObra | Rollback transaccional y registro en log | "error al cargar la tabla a_carga_ftp_edificios" |
| **Fallo en Limpieza de Registros Vacíos** | `MSG-FIJ-EDIF-004` | Error al borrar `codigo_id_ot == ''` | Base de Datos PlanObra | Rollback transaccional | "Hubo un error al eliminar los registros vacios!!" |
| **Fallo en Stored Procedure UIP** | `MSG-FIJ-EDIF-005` | Error al ejecutar `sp_actualizarUIP_Edificios_sirope` | Base de Datos PlanObra | Rollback transaccional y registro de código de error | "Hubo un error al ejectuar el procedure!!" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar cargaEdificio." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda operación de importación masiva de cajas de edificios debe registrarse en `log_registro_archivos_ot` (tipo 7) con el nombre de archivo, timestamp y resultado de ejecución.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** El endpoint no puede ser invocado sin una sesión válida y activa en la plataforma.
* **RN-FIJ-001 (Consistencia de Crecimiento Vertical y Unidades Inmobiliarias):** Toda caja CTO instalada en edificio debe estar asociada a un código de OT válido (`codigo_id_ot`). Los datos de pisos, departamentos y coordenadas georreferenciadas actualizan automáticamente el dimensionamiento de UIP de la obra mediante `sp_actualizarUIP_Edificios_sirope`, recalculando las órdenes de trabajo y partidas de mano de obra asociadas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Asíncrona de CTO en Edificios y Sincronización de UIP (`HU-FIJ-255`)
* **Propósito Operativo:** Procesar el archivo masivo de cajas terminales CTO en edificios inmobiliarios, extrayendo las coordenadas geoespaciales y disparando el procedimiento de actualización de Unidades Inmobiliarias Planificadas (UIP) en los proyectos de Crecimiento Vertical.
* **Criterios de Entrada:**
  - Petición HTTP POST disparada hacia `/cargaEdificio` con sesión activa.
  - Disponibilidad del archivo `CTOS_EDIFICIOS-*.csv` en el filesystem/SFTP.
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el archivo existe y posee tamaño mayor a cero:
    1. Truncar `a_carga_ftp_edificios` y `a_carga_ftp_edificios_detalle`.
    2. Cargar registros vía `LOAD DATA LOCAL INFILE` parseando coordenadas X/Y desde el WKT.
    3. Eliminar filas con `codigo_id_ot` vacío.
    4. Ejecutar el procedimiento `sp_actualizarUIP_Edificios_sirope()`.
    5. Detectar ítems con UIP variable y asegurar la actualización permanente del Itemplan.
    6. Registrar log en `log_registro_archivos_ot` (tipo 7).
  - Si el archivo no existe o está vacío:
    1. Registrar log indicando "No se encontro el Archivo".
    2. Retornar mensaje "El archivo llegó vacío!!" sin detener la orquestación.
* **Resultado y Efecto de Negocio:**
  - Inventario de edificios y CTO actualizado en base de datos.
  - UIP recalculadas en los Itemplan de Crecimiento Vertical.
  - Progreso global del pipeline incrementado al 50%.
* 📌 *Traza Legacy de Verificación:* Método `cargaEdificio()` en `C_carga_archivo_edificio.php` y método `insert_edificio()` en `m_carga_archivo_edificio.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las UIP recalculadas impactan directamente en la valoración económica de mano de obra (`planobra_po_detalle_mo`), certificaciones de obra y presupuestos aprobados para contratistas en despliegues verticales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* existe un archivo válido `CTOS_EDIFICIOS-20261014_181500.csv` en el SFTP,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 10 y ejecuta `/cargaEdificio`,  
  *entonces* los datos se cargan en `a_carga_ftp_edificios`, se calculan las coordenadas X/Y, se depuran registros sin OT, se ejecuta con éxito `sp_actualizarUIP_Edificios_sirope()`, se preservan datos de UIP variables y el sistema retorna `{error: 0}` avanzando el progreso al 50%.

* **Escenario de Excepción (Fallo en Stored Procedure):**  
  *Dado que* el procedimiento `sp_actualizarUIP_Edificios_sirope()` experimenta una violación de restricción SQL,  
  *cuando* se ejecuta `/cargaEdificio`,  
  *entonces* el sistema hace rollback de la transacción, registra el código de error en `log_registro_archivos_ot`, detiene el pipeline en 50% y devuelve `{error: 1}` informando el fallo de base de datos.
