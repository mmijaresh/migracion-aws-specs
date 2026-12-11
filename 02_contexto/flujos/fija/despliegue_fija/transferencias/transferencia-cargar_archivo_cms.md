---
flow_id: "FL-FIJ-RT-CARGARCMS"
name: "Carga de Archivo CMS Edificios y Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-231"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-254"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/cargarCMS"
  permission_db_id: 350
  controller: "cf_tranferencias/C_cargar_archivo_cms/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargarCMS.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Carga de Archivo CMS Edificios y Crecimiento Vertical (`/cargarCMS`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGARCMS`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Edificios y Crecimiento Vertical)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_cargar_archivo_cms.php` -> `index()`, `procesarCMS()`  
> **Ruta Endpoint AJAX:** `/cargarCMS` | **Permiso DB:** `350` (`Cargar Archivo CMS`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `a_carga_ftp_edificios_cms`, `cto_ubicacion_edificio`, `log_registro_archivos_ot`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo `/cargarCMS` gestiona la importación masiva y regularización del catálogo maestro de edificaciones, cajas terminales ópticas (CTO) internas y disponibilidad de hilos para proyectos de Crecimiento Vertical (CV) y tendido de Planta Externa derivados de la plataforma CMS.  
Su objetivo operacional y de negocio consiste en recibir un archivo plano delimitado por barras verticales (`|`), almacenar una copia en el servidor (`./uploads/file_listado_edificios_cms/`), purgar mediante `TRUNCATE` las tablas `a_carga_ftp_edificios_cms` y `cto_ubicacion_edificio`, ejecutar la carga masiva mediante `LOAD DATA LOCAL INFILE` cruzando los terminales con las fuentes `a_carga_ftp_edificios`, `view_carga_ftp_cms` y `a_carga_ftp_fusion`, y consolidar los datos de ocupación de hilos en `cto_ubicacion_edificio`, registrando el log de auditoría técnica en `log_registro_archivos_ot` con tipo de archivo 9.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `350`:

| Actividad Operativa / Fase | Operador Administrador (ID: 4 ADMINISTRADOR) | Analista de Planta Externa / CV | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / Auditoría |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Selección de Archivo CMS (.txt)** | **A / R** | C | **S** | I |
| **2. Transmisión Multipart y Creación de Directorio** | **R** | I | **A / S** | I |
| **3. Truncate y LOAD DATA LOCAL INFILE en a_carga_ftp_edificios_cms** | I | I | **A / R** | I |
| **4. Fusión de Terminales y Poblamiento de cto_ubicacion_edificio** | I | I | **A / R** | **S** |
| **5. Registro de Auditoría en log_registro_archivos_ot** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `350` (reservado para `ADMINISTRADOR` [ID: 4]).
3. **Estructura del Archivo CMS:** Archivo de texto plano delimitado por barras verticales (`|`) generado desde CMS con cabecera en la línea 1 y codificación de caracteres limpia.
4. **Permisos en Filesystem y Base de Datos:** Permisos de lectura/escritura en `./uploads/file_listado_edificios_cms/` y privilegios transaccionales (`TRUNCATE`, `LOAD DATA`, `INSERT`, `SELECT`) sobre la base de datos de PlanObra.

### 2.2 Estructura y Mapeo del Archivo CMS (`.txt` delimitado por `|`)
La rutina `uploadDataCMS()` extrae las columnas seleccionadas ignorando las columnas auxiliares (`@dummy`):

| Posición | Columna en Archivo CMS | Campo en a_carga_ftp_edificios_cms | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|
| 04 | `codnod` | `codnod` | Código del nodo óptico de distribución. |
| 05 | `codtrtrn` | `codtrtrn` | Código del tramo o troncal de fibra. |
| 06 | `codlex` | `codlex` | Código de la central / central de conmutación. |
| 07 | `codtap` | `codtap` | Código identificador de la caja TAP / CTO. |
| 08 | `tiptap` | `tiptap` | Tipo de caja o terminal (MDU, SFU, Edificio). |
| 11 | `numbor` | `numbor` | Cantidad total de bornes / hilos del terminal. |
| 12 | `numborocu` | `numborocu` | Cantidad de bornes / hilos ocupados. |
| 44 | `tipotecno` | `tipotecno` | Tecnología asociada (GPON, HFC, FTTH). |
| 49 | `codsirope` | `codsirope` | Código identificador en inventario SIROPE. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ingesta Masiva y Consolidación de Edificios
1. **Paso 1 (Acceso a la Consola):** El usuario navega a `/cargarCMS`. El método `index()` verifica la sesión y el Permiso DB `350`. Renderiza la vista `v_cargar_archivo_cms.php`.
2. **Paso 2 (Selección del Archivo):** En el panel `#divContOpe`, el operador selecciona el archivo `.txt` emitido por CMS a través del input `#archivo`.
3. **Paso 3 (Confirmación y Disparo):** Al pulsar `#btnProcesar`, se desencadena la función `procesarData()` en JavaScript, mostrando un cuadro de diálogo SweetAlert para confirmar la ejecución.
4. **Paso 4 (Almacenamiento en Servidor):**
   - El archivo se envía vía multipart (`$_FILES['file']`) al endpoint `/procesarCMS`.
   - Se crea el directorio `./uploads/file_listado_edificios_cms` si no existe.
   - Si existe un archivo previo con el mismo nombre, se elimina con `unlink()`.
   - Se mueve el archivo con `move_uploaded_file()`.
5. **Paso 5 (Transacción de Base de Datos en m_tranferencia_cms):**
   - Se inicia `$this->db->trans_begin()`.
   - Se purga la tabla temporal con `$this->db->from('a_carga_ftp_edificios_cms')->truncate()`.
   - Se ejecuta `LOAD DATA LOCAL INFILE` mapeando las columnas del archivo plano delimitadas por `|`.
   - Si la carga de staging falla, se ejecuta `trans_rollback()`, se registra en `log_registro_archivos_ot` con tipo de archivo 9 y se lanza excepción.
   - Si la carga es exitosa, se purga `$this->db->from('cto_ubicacion_edificio')->truncate()`.
   - Se ejecuta la inserción masiva en `cto_ubicacion_edificio` consolidando mediante `UNION` la data de `a_carga_ftp_edificios` (Base RFP2) y `a_carga_ftp_fusion` (Base RFP1), calculando coordenadas, tecnología, ocupación y total de hilos.
6. **Paso 6 (Commit y Registro de Auditoría):**
   - Concluidas ambas operaciones, se ejecuta `$this->db->trans_commit()`.
   - Se invoca `log_registro_archivos_ot()` guardando el registro con comentario de éxito y `tipo_archivo = 9`.
   - Retorna `{error: 0, msj: 'Se cargo correctamente la tabla a_carga_ftp_edificios_cms!!'}`.
7. **Paso 7 (Respuesta en Pantalla):** El frontend oculta `#loadGif1`, reactiva `#btnProcesar` y presenta la notificación SweetAlert de éxito.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_CARGA["Interacción del Operador y Consola"]
        A["Acceder a /cargarCMS"] --> B{"¿Sesión activa y Permiso DB 350?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Consola v_cargar_archivo_cms"]
        D --> E["Seleccionar Archivo CMS .txt (#archivo)"]
        E --> F["Hacer Clic en Procesar Data (#btnProcesar)"]
        F --> G{"¿Confirmación en SweetAlert?"}
        G -- "No" --> H["Cancelar Operación"]
    end

    subgraph BACKEND_FILES["Validación y Filesystem en Servidor"]
        G -- "Sí" --> I["Transmitir Multipart a /procesarCMS"]
        I --> J["Verificar Directorio ./uploads/file_listado_edificios_cms"]
        J --> K["Sobrescribir si Existe y Mover Archivo"]
        K --> L{"¿move_uploaded_file Exitoso?"}
        L -- "No" --> M["Retornar Excepción: No se pudo subir el archivo"]
    end

    subgraph DB_INGESTA["Procesamiento Batch ACID en PlanObra"]
        L -- "Sí" --> N["Iniciar Transacción trans_begin()"]
        N --> O["TRUNCATE a_carga_ftp_edificios_cms"]
        O --> P["LOAD DATA LOCAL INFILE (Campos con delimitador '|')"]
        P --> Q{"¿Carga de Staging Conforme?"}
        Q -- "No" --> R["trans_rollback() y Log Error en log_registro_archivos_ot"]
        Q -- "Sí" --> S["TRUNCATE cto_ubicacion_edificio"]
        S --> T["INSERT INTO cto_ubicacion_edificio (Fusión RFP1 + RFP2)"]
        T --> U{"¿Inserción Consolidada Conforme?"}
        U -- "No" --> V["trans_rollback() y Log Error en log_registro_archivos_ot"]
        U -- "Sí" --> W["trans_commit() y Log Éxito en log_registro_archivos_ot"]
    end

    subgraph CIERRE["Cierre y Notificación"]
        W --> X["Retornar JSON error = 0, msj = Éxito"]
        R --> Y["Retornar JSON error = 1, msj = Error Staging"]
        V --> Z["Retornar JSON error = 1, msj = Error Consolidación"]
        M --> AA["Retornar JSON error = 1, msj = Error Subida"]
        X --> AB["Mostrar SweetAlert Éxito y Ocultar #loadGif1"]
        Y --> AC["Mostrar Notificación de Error"]
        Z --> AC
        AA --> AC
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador / Operador (ID: 4)
    participant UI as Consola Web (#btnProcesar)
    participant Ctrl as C_cargar_archivo_cms
    participant FS as Servidor Filesystem (uploads/)
    participant Model as M_tranferencia_cms
    participant BD as Base de Datos MySQL (PlanObra)

    Operador->>UI: Accede a /cargarCMS
    UI->>Ctrl: GET /cargarCMS (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 350
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_cargar_archivo_cms

    Operador->>UI: Selecciona archivo .txt y pulsa #btnProcesar
    UI->>UI: Muestra confirmación SweetAlert y activa #loadGif1
    Operador->>UI: Confirma envío
    UI->>Ctrl: POST /procesarCMS (Multipart File)
    activate Ctrl

    Ctrl->>FS: move_uploaded_file(uploads/file_listado_edificios_cms/archivo.txt)
    alt Error al mover archivo
        FS-->>Ctrl: Falla de escritura
        Ctrl-->>UI: Retorna JSON {error: 1, msj: 'No se pudo subir el archivo: ...'}
        UI-->>Operador: Notificación de error en subida
    else Archivo guardado correctamente
        Ctrl->>Model: uploadDataCMS(rutaDestinoArchivo, nombreArchivo)
        activate Model
        Model->>BD: trans_begin()
        Model->>BD: TRUNCATE a_carga_ftp_edificios_cms
        Model->>BD: LOAD DATA LOCAL INFILE delimitado por '|'
        
        alt Falla en Carga de Staging
            BD-->>Model: Error trans_status() === false
            Model->>BD: trans_rollback()
            Model->>BD: INSERT INTO log_registro_archivos_ot (Error Staging, tipo=9)
            Model-->>Ctrl: Retorna error
            Ctrl-->>UI: Retorna JSON Error
            UI-->>Operador: Alerta de falla en tabla staging
        else Carga de Staging Conforme
            Model->>BD: TRUNCATE cto_ubicacion_edificio
            Model->>BD: INSERT INTO cto_ubicacion_edificio (UNION RFP1 + RFP2)
            
            alt Falla en Inserción Consolidada
                BD-->>Model: Error trans_status() === false
                Model->>BD: trans_rollback()
                Model->>BD: INSERT INTO log_registro_archivos_ot (Error Consolidación, tipo=9)
                Model-->>Ctrl: Retorna error
                Ctrl-->>UI: Retorna JSON Error
                UI-->>Operador: Alerta de falla en consolidación
            else Inserción Consolidada Exitosa
                Model->>BD: trans_commit()
                Model->>BD: INSERT INTO log_registro_archivos_ot (Éxito, tipo=9)
                Model-->>Ctrl: Retorna {error: 0, msj: 'Se cargo correctamente la tabla...'}
                Ctrl-->>UI: Retorna JSON Éxito
                UI->>UI: Oculta #loadGif1 y muestra SweetAlert de confirmación
                UI-->>Operador: Catálogo de edificios CMS actualizado exitosamente
            end
        end
        deactivate Model
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#divContOpe` | Panel de Carga Masiva | Contenedor Div | Contenedor principal del formulario de subida y panel de control. |
| `#archivo` | Selector de Archivo CMS | Input File (`type="file"`) | Permite seleccionar el archivo de texto plano emitido por CMS (.txt). |
| `#btnProcesar` | Botón Procesar Data | Botón de Acción (`onclick="procesarData()"`) | Solicita confirmación SweetAlert e inicia la transmisión hacia `/procesarCMS`. |
| `#loadGif1` | Spinner de Procesamiento | Imagen GIF Dinámica | Se activa visualmente durante el procesamiento en servidor, deshabilitando el botón. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 350) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Error al Crear Directorio** | `MSG-FIJ-CMS-001` | `!mkdir('./uploads/file_listado_edificios_cms')` | Infraestructura / Servidor | Aborto y captura de excepción | "Hubo un error al crear la carpeta file_listado_edificios_cms!!" |
| **Fallo al Mover Archivo** | `MSG-FIJ-CMS-002` | `!move_uploaded_file(...)` | Infraestructura / Servidor | Detención y reporte | "No se pudo subir el archivo: [nombreArchivo]!!" |
| **Fallo en Carga de Staging** | `MSG-FIJ-CMS-003` | Error en `LOAD DATA` hacia `a_carga_ftp_edificios_cms` | Base de Datos / TI | Ejecución de trans_rollback() y log OT | "Error al cargar la tabla a_carga_ftp_edificios_cms" |
| **Fallo en Inserción Consolidada** | `MSG-FIJ-CMS-004` | Error en inserción a `cto_ubicacion_edificio` | Base de Datos / TI | Ejecución de trans_rollback() y log OT | "Error al Insertar la tabla a_carga_ftp_edificios_fr2" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de carga masiva de archivos CMS debe registrar el resultado (éxito o fallo) en la tabla `log_registro_archivos_ot` especificando el nombre del archivo, fecha de registro y código de tipo de archivo 9.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede invocar la carga de archivos CMS sin contar con sesión válida y perfil autorizado bajo el Permiso DB `350`.
* **RN-FIJ-001 (Consistencia de Cajas Terminales Ópticas y Edificaciones CMS):** La ingesta de terminales CMS debe fusionar la información de edificios de la Base RFP2 (`a_carga_ftp_edificios`) y terminales de la Base RFP1 (`a_carga_ftp_fusion`), normalizando las coordenadas geográficas, tecnología y ocupación de hilos en `cto_ubicacion_edificio` para la cotización y diseño de proyectos de Crecimiento Vertical.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga e Ingesta Masiva del Catálogo de Edificios CMS (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al administrador del sistema una interfaz para cargar archivos planos delimitados por tuberías (`|`) con el inventario de edificios y terminales CMS, purgando y actualizando la tabla de trabajo y el catálogo consolidado de CTOs en una transacción segura.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `350`.
  - Archivo de texto plano delimitado por `|` emitido por CMS.
* **Lógica de Decisión y Reglas de Negocio:**
  - Mover archivo a `./uploads/file_listado_edificios_cms/`.
  - Iniciar transacción ACID.
  - Ejecutar `TRUNCATE a_carga_ftp_edificios_cms` y `LOAD DATA LOCAL INFILE`.
  - Ejecutar `TRUNCATE cto_ubicacion_edificio` e `INSERT` de consolidación multidominio (RFP1 + RFP2).
  - Si ambas operaciones son exitosas, ejecutar `trans_commit()` y registrar log tipo 9; en caso contrario, ejecutar `trans_rollback()`.
* **Resultado y Efecto de Negocio:**
  - Catálogo `cto_ubicacion_edificio` actualizado con la disponibilidad real de hilos y ubicación espacial de terminales en inmuebles.
  - Registro de auditoría grabado en `log_registro_archivos_ot`.
* 📌 *Traza Legacy de Verificación:* Métodos `index()` y `procesarCMS()` en `C_cargar_archivo_cms.php`, y método `uploadDataCMS()` en `m_tranferencia_cms.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de `cto_ubicacion_edificio` son consumidos por los módulos de Cotización de Obras Fijas, Consulta de Factibilidad Técnica de Crecimiento Vertical y Diseño de Redes FTTH en Edificios.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el administrador cuenta con sesión activa y un archivo válido de CMS,  
  *cuando* selecciona el archivo en `#archivo`, presiona `#btnProcesar` y confirma la acción en SweetAlert,  
  *entonces* el sistema mueve el archivo al servidor, purga y carga `a_carga_ftp_edificios_cms`, actualiza `cto_ubicacion_edificio`, registra el log en `log_registro_archivos_ot` con tipo 9 y presenta la confirmación de éxito.

* **Escenario de Excepción (Fallo en Lectura de Archivo Staging):**  
  *Dado que* el archivo CMS presenta líneas corruptas o fallas de formato en base de datos,  
  *cuando* se ejecuta el procesamiento en `/procesarCMS`,  
  *entonces* el backend captura el fallo de transacción, ejecuta `trans_rollback()`, registra el error en `log_registro_archivos_ot` y retorna el mensaje `"Error al cargar la tabla a_carga_ftp_edificios_cms"`.
