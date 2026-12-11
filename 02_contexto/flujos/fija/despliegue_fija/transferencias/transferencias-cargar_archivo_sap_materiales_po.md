---
flow_id: "FL-FIJ-RT-CARGARSAPMATPO"
name: "Carga de Archivo SAP Materiales PO"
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
  route: "/cargarSapMatPO"
  permission_db_id: 338
  controller: "cf_tranferencias/C_cargar_archivo_sap_materiales_po/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargarSapMatPO.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Carga de Archivo SAP Materiales PO (`/cargarSapMatPO`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGARSAPMATPO`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Logística de Materiales y Órdenes de Pedido PO)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_cargar_archivo_sap_materiales_po.php` -> `index()`, `procesarDataSAP()`  
> **Ruta Endpoint AJAX:** `/cargarSapMatPO` | **Permiso DB:** `338` (`Cargar Archivo SAP Materiales PO`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `materiales_fija_sap`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo `/cargarSapMatPO` gestiona la ingesta masiva y sincronización transaccional de los despachos, reservas y asignaciones de materiales emitidos desde SAP ERP para las Órdenes de Pedido (PO) del dominio de Planta Externa / Paquetizado de Red Fija.  
Su objetivo operacional y de negocio consiste en permitir a los operadores autorizados cargar un archivo de texto plano (`.txt` o `application/octet-stream`), almacenar una copia en el directorio local del servidor (`./uploads/archivo_sap_po/<nombreArchivo>`), garantizar la codificación de caracteres mediante `Cobra::ensureUtf8()` y desencadenar en base de datos la rutina `uploadDataSAPMatPO()`. Esta rutina purga mediante `TRUNCATE` la tabla transaccional `materiales_fija_sap` y ejecuta `LOAD DATA LOCAL INFILE` omitiendo las primeras 5 líneas de cabecera/resumen de SAP (`IGNORE 5 LINES`) para persistir las posiciones de reservas, centros, almacenes, materiales, cantidades necesarias/recibidas y datos de imputación en una transacción protegida.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `338`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | TI Soporte (ID: 149 TI_SOPORTE) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Selección de Archivo (.txt)** | **A / R** | C | C | C | **S** |
| **2. Transmisión Multipart y Creación de Carpeta** | **R** | I | I | I | **A / S** |
| **3. Conversión de Caracteres a UTF-8 (Cobra::ensureUtf8)** | I | I | I | I | **A / R** |
| **4. Truncate y LOAD DATA LOCAL INFILE en materiales_fija_sap** | I | I | I | I | **A / R** |
| **5. Confirmación Transaccional y Notificación en UI** | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `338` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101] y `TI_SOPORTE` [ID: 149]).
3. **Estructura del Archivo SAP:** Archivo de texto plano delimitado por tabulaciones (`\t`) exportado de SAP conteniendo 5 líneas iniciales de metadatos/cabecera y columnas formateadas.
4. **Permisos en Filesystem y Base de Datos:** Permisos de lectura/escritura en `./uploads/archivo_sap_po/` y privilegios transaccionales (`TRUNCATE`, `LOAD DATA`, `INSERT`) sobre la tabla `materiales_fija_sap`.

### 2.2 Estructura y Mapeo del Archivo SAP Materiales PO (`.txt` delimitado por `\t`)
La rutina `uploadDataSAPMatPO()` descarta las primeras 5 líneas (`IGNORE 5 LINES`) y mapea secuencialmente 16 columnas:

| Posición | Columna en Archivo SAP | Campo en materiales_fija_sap | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | Indicador Auxiliar | `@dummy` | VARCHAR(10) | Columna descartada de alineación en SAP. |
| 02 | Centro de Costo / Logístico | `ce` | VARCHAR(10) | Centro logístico emisor de los insumos. |
| 03 | Almacén | `alm` | VARCHAR(10) | Código de almacén de despacho de materiales. |
| 04 | Reserva SAP | `reserva` | VARCHAR(30) | Número de reserva de materiales en SAP. |
| 05 | Posición Reserva | `pos` | VARCHAR(10) | Posición o ítem dentro de la reserva. |
| 06 | Clase de Movimiento | `cmv` | VARCHAR(10) | Código de movimiento de almacén (ej. 261, 221). |
| 07 | Código de Material | `material` | VARCHAR(30) | Código unívoco del insumo/material en SAP. |
| 08 | Texto Breve Material | `texto_breve_de_material` | VARCHAR(255) | Glosa y descripción técnica del material. |
| 09 | Cantidad Necesaria | `ctd_nec` | DECIMAL(12,2) | Cantidad de material presupuestada/solicitada. |
| 10 | Cantidad Recibida | `ctd_red` | DECIMAL(12,2) | Cantidad efectivamente entregada o despachada. |
| 11 | Cantidad Diferencia | `ctd_dif` | DECIMAL(12,2) | Saldo pendiente (`ctd_nec - ctd_red`). |
| 12 | Sub-final / Estado | `sfin` | VARCHAR(10) | Indicador de entrega final o liquidación de reserva. |
| 13 | Borrado | `bor` | VARCHAR(5) | Bandera de posición anulada o borrada en SAP. |
| 14 | Tipo Movimiento | `mov` | VARCHAR(10) | Indicador técnico de movimiento contable. |
| 15 | Usuario SAP | `usuario` | VARCHAR(50) | Identificador del usuario que registró la reserva. |
| 16 | Imputación Presupuestal | `imputacion` | VARCHAR(50) | Elemento PEP o cuenta de imputación asociada. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ingesta Masiva de Materiales SAP PO
1. **Paso 1 (Acceso a la Consola):** El usuario ingresa a `/cargarSapMatPO`. El método `index()` verifica la sesión y el Permiso DB `338`. Renderiza la consola `v_cargar_archivo_sap_materiales_po.php` o `v2`.
2. **Paso 2 (Selección del Archivo):** En el panel `#divContOpe`, el operador selecciona el archivo plano exportado de SAP a través del control `#archivo`.
3. **Paso 3 (Confirmación y Disparo):** Al pulsar `#btnProcesar`, se desencadena la función JavaScript `procesarData()`, solicitando confirmación interactiva al usuario.
4. **Paso 4 (Validación de Tipo MIME y Directorio en Servidor):**
   - El archivo se recibe vía multipart (`$_FILES['file']`) en `/procesarDataSAP`.
   - Se comprueba que el tipo MIME sea `text/plain` o `application/octet-stream`.
   - Se valida y crea el directorio `./uploads/archivo_sap_po` si no existe.
   - Se comprueba que no exista un archivo con el mismo nombre en el destino.
5. **Paso 5 (Almacenamiento y Conversión UTF-8):**
   - Se mueve el archivo con `move_uploaded_file()`.
   - Se ejecuta `Cobra::ensureUtf8($rutaDestinoArchivo)` para convertir y normalizar la codificación a UTF-8 puro sin caracteres truncados.
6. **Paso 6 (Transacción en Base de Datos):**
   - Se invoca `m_tranferencia_sap_fija->uploadDataSAPMatPO($rutaDestinoArchivo)`.
   - Se inicia `$this->db->trans_begin()`.
   - Se purga la tabla temporal `$this->db->from('materiales_fija_sap')->truncate()`.
   - Se ejecuta `LOAD DATA LOCAL INFILE` ignorando 5 líneas y poblando las 16 columnas tabuladas.
   - Si no se insertaron filas (`affected_rows <= 0`) o la base de datos reporta error (`code != 0`), se ejecuta `$this->db->trans_rollback()` y se lanza excepción.
   - Si la carga es conforme, se ejecuta `$this->db->trans_commit()` y se retorna `{error: 0, msj: 'Se cargo correctamente la tabla materiales_fija_sap!!'}`.
7. **Paso 7 (Respuesta en Pantalla):** El frontend oculta el spinner de procesamiento, reactiva el botón y muestra la notificación SweetAlert de éxito.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_CARGA["Interacción del Operador y Consola"]
        A["Acceder a /cargarSapMatPO"] --> B{"¿Sesión activa y Permiso DB 338?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Consola v_cargar_archivo_sap_materiales_po"]
        D --> E["Seleccionar Archivo SAP .txt (#archivo)"]
        E --> F["Hacer Clic en Procesar Data (#btnProcesar)"]
        F --> G{"¿Confirmación en SweetAlert?"}
        G -- "No" --> H["Cancelar Operación"]
    end

    subgraph BACKEND_VALID["Validación y Filesystem en Servidor"]
        G -- "Sí" --> I["Transmitir Multipart a /procesarDataSAP"]
        I --> J{"¿Tipo MIME text/plain o octet-stream?"}
        J -- "No" --> K["Retornar Excepción: Sólo archivos .txt"]
        J -- "Sí" --> L["Verificar Directorio ./uploads/archivo_sap_po"]
        L --> M{"¿Archivo Duplicado en Destino?"}
        M -- "Sí" --> N["Retornar Excepción: Ya existe el archivo"]
        M -- "No" --> O["move_uploaded_file() al Servidor"]
        O --> P["Normalizar Codificación via Cobra::ensureUtf8()"]
    end

    subgraph DB_INGESTA["Procesamiento Batch ACID en Base de Datos"]
        P --> Q["Iniciar Transacción trans_begin()"]
        Q --> R["TRUNCATE TABLE materiales_fija_sap"]
        R --> S["LOAD DATA LOCAL INFILE (IGNORE 5 LINES, DELIMITER '\\t')"]
        S --> T{"¿Filas Afectadas > 0 y DB Error = 0?"}
        T -- "No" --> U["trans_rollback() y Captura de Excepción"]
        T -- "Sí" --> V["trans_commit() y Preparar Respuesta de Éxito"]
    end

    subgraph CIERRE["Cierre y Notificación"]
        V --> W["Retornar JSON error = 0, msj = Éxito"]
        U --> X["Retornar JSON error = 1, msj = Detalle de Error"]
        K --> X
        N --> X
        W --> Y["Mostrar SweetAlert Éxito en Pantalla"]
        X --> Z["Mostrar Alerta de Falla en Pantalla"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (#btnProcesar)
    participant Ctrl as C_cargar_archivo_sap_materiales_po
    participant FS as Servidor Filesystem (uploads/)
    participant Model as M_tranferencia_sap_fija
    participant BD as Base de Datos MySQL (PlanObra)

    Operador->>UI: Accede a /cargarSapMatPO
    UI->>Ctrl: GET /cargarSapMatPO (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 338
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_cargar_archivo_sap_materiales_po

    Operador->>UI: Selecciona archivo .txt y pulsa #btnProcesar
    UI->>UI: Muestra confirmación SweetAlert y activa indicador de carga
    Operador->>UI: Confirma envío
    UI->>Ctrl: POST /procesarDataSAP (Multipart File)
    activate Ctrl

    Ctrl->>Ctrl: Validar MIME (text/plain, octet-stream)
    alt MIME Inválido o Archivo Duplicado
        Ctrl-->>UI: Retorna JSON {error: 1, msj: 'Error de validación...'}
        UI-->>Operador: Alerta de formato o duplicidad
    else Archivo Válido
        Ctrl->>FS: move_uploaded_file(uploads/archivo_sap_po/archivo.txt)
        Ctrl->>FS: Cobra::ensureUtf8(rutaDestinoArchivo)
        Ctrl->>Model: uploadDataSAPMatPO(rutaDestinoArchivo)
        activate Model
        Model->>BD: trans_begin()
        Model->>BD: TRUNCATE TABLE materiales_fija_sap
        Model->>BD: LOAD DATA LOCAL INFILE (IGNORE 5 LINES, '\t')
        
        alt Inserción Exitosa (affected_rows > 0)
            Model->>BD: trans_commit()
            Model-->>Ctrl: Retorna {error: 0, msj: 'Se cargo correctamente la tabla...'}
            Ctrl-->>UI: Retorna JSON Éxito
            UI-->>Operador: SweetAlert de carga de materiales completada
        else Inserción Fallida o Sin Datos
            Model->>BD: trans_rollback()
            Model-->>Ctrl: Retorna {error: 1, msj: 'No se insertaron datos...'}
            Ctrl-->>UI: Retorna JSON Error
            UI-->>Operador: Notificación de error en base de datos
        end
        deactivate Model
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#divContOpe` | Panel de Carga de Materiales | Contenedor Div | Contenedor que agrupa los controles del formulario de carga. |
| `#archivo` | Selector de Archivo SAP | Input File (`type="file"`) | Permite seleccionar el archivo de texto plano emitido por SAP ERP (.txt). |
| `#btnProcesar` | Botón Procesar Data | Botón de Acción (`onclick="procesarData()"`) | Solicita confirmación SweetAlert e inicia la transmisión asíncrona hacia `/procesarDataSAP`. |
| `#loadGif1` | Spinner de Procesamiento | Imagen GIF Dinámica | Indicador visual activo durante la ingesta batch en servidor. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 338) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Extensión de Archivo No Permitida** | `MSG-FIJ-SAPMAT-001` | `!in_array($tipoArchivo, $arrayTipos)` | Logística / Materiales | Cancelación inmediata de carga | "Sólo puede subir archivos de tipo texto (.txt)!!" |
| **Error al Crear Carpeta** | `MSG-FIJ-SAPMAT-002` | `!mkdir('./uploads/archivo_sap_po')` | Infraestructura / Servidor | Aborto y captura de excepción | "Hubo un error al crear la carpeta archivo_sap_po!!" |
| **Archivo Duplicado** | `MSG-FIJ-SAPMAT-003` | `file_exists($rutaDestinoArchivo)` | Operaciones / Archivo | Cancelación por colisión | "Ya existe el archivo: [nombreArchivo]!!" |
| **Fallo al Mover Archivo** | `MSG-FIJ-SAPMAT-004` | `!move_uploaded_file(...)` | Infraestructura / Servidor | Detención y reporte | "No se pudo subir el archivo: [nombreArchivo]!!" |
| **Fallo en Conversión UTF-8** | `MSG-FIJ-SAPMAT-005` | `!$converFile['success']` | Servidor / Encodings | Aborto por codificación corrupta | "No se pudo convertir el archivo: [mensaje]!!" |
| **Sin Filas Insertadas en BD** | `MSG-FIJ-SAPMAT-006` | `$this->db->affected_rows() <= 0` | Base de Datos / TI | Ejecución de trans_rollback() | "No se insertaron datos en la tabla materiales_fija_sap" |
| **Error en Consulta SQL** | `MSG-FIJ-SAPMAT-007` | `$ero['code'] != 0` | Base de Datos / TI | Ejecución de trans_rollback() | "Problemas de inserción en materiales_fija_sap : [mensaje]" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta de materiales SAP debe registrar el nombre del archivo cargado y el resultado transaccional en el log del servidor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede ejecutar la ingesta de materiales sin contar con sesión válida y perfil autorizado bajo el Permiso DB `338`.
* **RN-FIJ-001 (Consistencia de Reservas de Materiales y Disponibilidad PO):** La carga de materiales SAP debe truncar y actualizar de forma atómica la tabla `materiales_fija_sap`, ignorando las primeras 5 líneas de cabecera y normalizando las cantidades necesarias (`ctd_nec`), cantidades recibidas (`ctd_red`) y números de reserva para habilitar la valorización y liquidación de órdenes de materiales en Planta Externa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga, Validación e Ingesta Atómica de Materiales SAP PO (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al gestor de logística y operador de soporte una interfaz para importar archivos planos de reservas de materiales SAP, garantizando su codificación en UTF-8 y poblando la tabla `materiales_fija_sap` en una transacción controlada.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `338`.
  - Archivo de texto plano delimitado por tabulaciones (`.txt`) exportado desde SAP.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar tipo MIME (`text/plain`, `application/octet-stream`).
  - Validar que no exista un archivo con el mismo nombre en `./uploads/archivo_sap_po/`.
  - Mover y convertir codificación a UTF-8 mediante `Cobra::ensureUtf8()`.
  - Iniciar transacción en base de datos.
  - Ejecutar `TRUNCATE TABLE materiales_fija_sap`.
  - Ejecutar `LOAD DATA LOCAL INFILE` ignorando las primeras 5 líneas.
  - Verificar que `affected_rows > 0` y que no existan errores SQL; si es conforme, ejecutar `trans_commit()`, caso contrario `trans_rollback()`.
* **Resultado y Efecto de Negocio:**
  - Tabla `materiales_fija_sap` actualizada con las reservas y despachos de materiales disponibles para las POs de obra.
* 📌 *Traza Legacy de Verificación:* Métodos `index()` y `procesarDataSAP()` en `C_cargar_archivo_sap_materiales_po.php`, y método `uploadDataSAPMatPO()` en `m_tranferencia_sap_fija.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos de `materiales_fija_sap` son consumidos por el módulo de Creación y Valorización de POs de Materiales, Liquidación de Obra y Control de Inventarios de Planta Externa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y un archivo plano de materiales SAP válido y no duplicado,  
  *cuando* selecciona el archivo en `#archivo`, presiona `#btnProcesar` y confirma la acción en SweetAlert,  
  *entonces* el sistema sube el archivo, convierte su codificación a UTF-8, purga y carga `materiales_fija_sap`, realiza el `trans_commit()` y despliega la confirmación de éxito en pantalla.

* **Escenario de Excepción (Archivo Duplicado en Servidor):**  
  *Dado que* ya existe un archivo con el mismo nombre en `./uploads/archivo_sap_po/`,  
  *cuando* el usuario intenta procesarlo,  
  *entonces* el backend captura la colisión, aborta el proceso sin alterar la base de datos y retorna el mensaje `"Ya existe el archivo: [nombreArchivo]!!"`.
