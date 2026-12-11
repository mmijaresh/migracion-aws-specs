---
flow_id: "FL-FIJ-RT-CARGAARCHIVOSAPOC"
name: "Carga de Archivo SAP de Órdenes de Compra"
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
  route: "/cargaArchivoSapOC"
  permission_db_id: 407
  controller: "cf_tranferencias/C_carga_archivo_sap_oc/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargaArchivoSapOC.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Carga de Archivo SAP de Órdenes de Compra (`/cargaArchivoSapOC`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGAARCHIVOSAPOC`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Gestión Presupuestal y Órdenes de Compra SAP)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_carga_archivo_sap_oc.php` -> `index()`, `procesarDataSapOC()`  
> **Ruta Endpoint AJAX:** `/cargaArchivoSapOC` | **Permiso DB:** `407` (`Carga de Archivo SAP de OC`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `t_detalle_sap`, `t_reporte_presupuestal` (Base de Datos HubLean)  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo `/cargaArchivoSapOC` constituye el canal transaccional oficial de sincronización e ingesta masiva de compromisos presupuestales y Órdenes de Compra (OC) emitidas por SAP Toro hacia la plataforma PlanObra 2.0 / HubLean.  
Su objetivo operativo consiste en recibir el archivo de texto plano tabulado (`.txt`) generado desde SAP, validar su formato MIME (`text/plain` o `application/octet-stream`), almacenarlo en el repositorio local del servidor (`uploads/reporte_sap_oc/YYYYMMDDHis_<nombre>.txt`) y desencadenar la rutina de ingesta atómica `uploadDataSAPOrdenCompra()`. Esta rutina purga mediante `TRUNCATE` las tablas transaccionales intermedias `t_detalle_sap` y `t_reporte_presupuestal`, carga el dataset mediante `LOAD DATA LOCAL INFILE` y ejecuta en una única transacción de base de datos la correlación presupuestal cruzando por Orden de Compra contra las obras de Planta Externa Fija (`gics_sisego.planobra`), Itemplan Madre (`gics_sisego.itemplan_madre`), Transporte (`transporte_db.planobra`) y registros sin orden asignada, permitiendo consolidar la foto diaria de compromisos, certificaciones y quiebres para el control CAPEX/OPEX.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `407`:

| Actividad Operativa / Fase | Operador Financiero / CAP (ID: 45 CAP) | Administrador Sistema (ID: 4 ADMINISTRADOR) | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / Auditoría |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Selección de Archivo .txt** | **A / R** | C | **S** | I |
| **2. Transmisión Multipart y Validación de Formato** | **R** | I | **A / S** | I |
| **3. Truncate y LOAD DATA LOCAL INFILE en t_detalle_sap** | I | I | **A / R** | I |
| **4. Cruce Multidominio e Inserción en t_reporte_presupuestal** | I | I | **A / R** | **S** |
| **5. Notificación de Ingesta y Despliegue de Resultados** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`idPersonaSession`, `usernameSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `407` (reservado para `ADMINISTRADOR` [ID: 4] y `CAP` [ID: 45]).
3. **Formato Estricto de Archivo SAP:** El archivo debe ser exportado de SAP como texto plano delimitado por tabulaciones (`\t`), con cabecera en la línea 1 y codificación UTF-8 / ANSI sin caracteres de control corruptos.
4. **Permisos en Filesystem y Base de Datos:** Permisos de lectura/escritura en `./uploads/reporte_sap_oc/` y privilegios transaccionales (`TRUNCATE`, `LOAD DATA`, `INSERT`, `SELECT`) sobre la base de datos `hublean` y esquemas vinculados (`gics_sisego`, `transporte_db`).

### 2.2 Estructura del Archivo Plano SAP OC (`.txt` delimitado por `\t`)
La rutina `uploadDataSAPOrdenCompra()` procesa 16 columnas tabuladas cargadas secuencialmente en `t_detalle_sap`:

| Posición | Columna en Archivo SAP | Columna en t_detalle_sap | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | PEP 1 | `pep1` | VARCHAR(50) | Elemento PEP principal asociado al proyecto de inversión. |
| 02 | PEP 2 | `pep2` | VARCHAR(50) | Elemento PEP de imputación presupuestal específica. |
| 03 | Denominación de Objeto | `denominacion_objeto` | VARCHAR(255) | Glosa descriptiva del elemento financiero en SAP. |
| 04 | Tipo | `tipo` | VARCHAR(30) | Clasificación del gasto o naturaleza presupuestal. |
| 05 | Orden de Compra | `orden_compra` | VARCHAR(50) | Código unívoco de la Orden de Compra emitida en SAP. |
| 06 | Posición | `pos` | VARCHAR(10) | Número de ítem o posición dentro de la Orden de Compra. |
| 07 | Descripción Posición | `descripcion_posicion` | VARCHAR(255) | Detalle de los bienes, materiales o servicios contratados. |
| 08 | Fecha | `fecha` | VARCHAR(20) | Fecha de emisión o registro del documento en SAP. |
| 09 | Cantidad Total | `cant_total` | DECIMAL(12,2) | Volumen o metrado presupuestado contratado. |
| 10 | Cantidad Pendiente | `cant_pdt` | DECIMAL(12,2) | Saldo de volumen pendiente de certificar o recibir. |
| 11 | Tipo de Cambio | `tc` | DECIMAL(10,4) | Tipo de cambio monetario aplicado al registro. |
| 12 | Moneda | `mon` | VARCHAR(10) | Moneda original de la transacción (PEN, USD, EUR). |
| 13 | Importe Moneda Original | `importe` | DECIMAL(14,2) | Monto monetario bruto en la moneda de origen. |
| 14 | Importe Soles | `soles` | DECIMAL(14,2) | Monto económico valorizado en moneda nacional (Soles). |
| 15 | Pendiente Certificar | `pdte_cert` | DECIMAL(14,2) | Importe económico aún no certificado en SAP. |
| 16 | Estado SAP | `estado` | VARCHAR(50) | Estado formal del compromiso (`CERTIFICADO`, `LIBERADO`, `PDTE CERT`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ingesta Masiva y Consolidación Presupuestal
1. **Paso 1 (Acceso a la Consola):** El usuario ingresa a la ruta `/cargaArchivoSapOC`. El método `index()` verifica la sesión y el Permiso DB `407`. Si es válido, renderiza la vista `v_carga_archivo_sap_oc.php`.
2. **Paso 2 (Selección del Archivo):** En el panel `#divContOpe`, el operador selecciona el archivo exportado desde SAP a través del input `#archivo`.
3. **Paso 3 (Disparo de Procesamiento):** Al hacer clic en `#btnProcesar`, se desencadena la función JavaScript `procesarData()`. Se muestra un diálogo de confirmación mediante SweetAlert.
4. **Paso 4 (Validación de Tipo MIME en Servidor):** El backend recibe el archivo vía multipart (`$_FILES['file']`) en el endpoint `/procesarDataSapOC`. Se comprueba que el tipo MIME sea `text/plain` o `application/octet-stream`. Si no coincide, interrumpe el flujo y arroja `Sólo puede subir archivos de tipo texto (.txt)!!`.
5. **Paso 5 (Almacenamiento Local):** Se verifica la existencia del directorio `./uploads/reporte_sap_oc` (creándolo si no existe con permisos de escritura). El archivo se mueve con `move_uploaded_file()` asignando el nombre fechado `YYYYMMDDHis_<nombreOriginal>.txt`.
6. **Paso 6 (Transacción ACID en Base de Datos):**
   - Se inicia la transacción `$hublean->trans_begin()`.
   - Se purgan las tablas de trabajo: `TRUNCATE t_detalle_sap` y `TRUNCATE t_reporte_presupuestal`.
   - Se carga el archivo plano mediante `LOAD DATA LOCAL INFILE` hacia `t_detalle_sap` delimitado por tabulaciones.
   - **Cruce 1 (Planta Externa Fija):** Se inserta en `t_reporte_presupuestal` cruzando `ds.orden_compra = po.orden_compra` con `gics_sisego.planobra`, resolviendo estados, contratistas, solicitudes CAPEX (`view_ultima_sol_capex`), contratos marco y quiebres (`view_itemplan_quiebre`).
   - **Cruce 2 (Itemplan Madre Fija):** Se inserta en `t_reporte_presupuestal` cruzando contra `gics_sisego.itemplan_madre`.
   - **Cruce 3 (Obras de Transporte):** Se inserta en `t_reporte_presupuestal` cruzando contra `transporte_db.planobra`.
   - **Cruce 4 (Sobrantes / Sin OC en Obra):** Se registran las líneas de `t_detalle_sap` cuya OC no se encuentra enlazada aún a ningún Itemplan activo.
7. **Paso 7 (Commit y Notificación al Usuario):**
   - Si todas las fases se ejecutan con éxito, se ejecuta `$hublean->trans_commit()` y se retorna `{error: 0, msj: 'Se cargo correctamente la tabla t_detalle_sap!!'}`.
   - Si ocurre algún error en las consultas, se ejecuta `$hublean->trans_rollback()` y se devuelve el mensaje de la excepción.
   - La interfaz oculta el spinner `#loadGif1` y muestra la confirmación de carga completada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_CARGA["Interacción del Operador y Consola"]
        A["Acceder a /cargaArchivoSapOC"] --> B{"¿Sesión activa y Permiso DB 407?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Consola v_carga_archivo_sap_oc"]
        D --> E["Seleccionar Archivo .txt (#archivo)"]
        E --> F["Hacer Clic en Procesar Data (#btnProcesar)"]
        F --> G{"¿Confirmación en SweetAlert?"}
        G -- "No" --> H["Cancelar Operación"]
    end

    subgraph BACKEND_VALID["Validación y Filesystem en Servidor"]
        G -- "Sí" --> I["Transmitir Multipart a /procesarDataSapOC"]
        I --> J{"¿Tipo MIME text/plain o octet-stream?"}
        J -- "No" --> K["Retornar Excepción: Sólo archivos .txt"]
        J -- "Sí" --> L["Verificar Directorio ./uploads/reporte_sap_oc"]
        L --> M["Mover Archivo con Prefijo Fechado YYYYMMDDHis"]
    end

    subgraph DB_TRANSACCION["Procesamiento Batch ACID en HubLean"]
        M --> N["Iniciar Transacción trans_begin()"]
        N --> O["TRUNCATE t_detalle_sap y t_reporte_presupuestal"]
        O --> P["LOAD DATA LOCAL INFILE hacia t_detalle_sap"]
        P --> Q["INSERT 1: Cruce con gics_sisego.planobra (Fija)"]
        Q --> R["INSERT 2: Cruce con gics_sisego.itemplan_madre"]
        R --> S["INSERT 3: Cruce con transporte_db.planobra"]
        S --> T["INSERT 4: Registros Sobrantes sin OC Vinculada"]
        T --> U{"¿trans_status() Exitoso?"}
    end

    subgraph CIERRE["Cierre y Notificación"]
        U -- "Sí" --> V["Ejecutar trans_commit()"]
        V --> W["Retornar JSON error = 0, msj = Éxito"]
        U -- "No" --> X["Ejecutar trans_rollback()"]
        X --> Y["Retornar JSON error = 1, msj = Error de Carga"]
        K --> Y
        W --> Z["Mostrar SweetAlert Éxito y Ocultar #loadGif1"]
        Y --> AA["Mostrar Alerta de Error en Pantalla"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / CAP (ID: 45)
    participant UI as Consola Web (#btnProcesar)
    participant Ctrl as C_carga_archivo_sap_oc
    participant FS as Servidor Filesystem (uploads/)
    participant Model as M_tranferencia_sap_fija
    participant BD as Base de Datos (HubLean / MySQL)

    Operador->>UI: Accede a /cargaArchivoSapOC
    UI->>Ctrl: GET /cargaArchivoSapOC (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 407
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_carga_archivo_sap_oc

    Operador->>UI: Selecciona archivo .txt y pulsa #btnProcesar
    UI->>UI: Muestra confirmación SweetAlert y activa #loadGif1
    Operador->>UI: Confirma envío
    UI->>Ctrl: POST /procesarDataSapOC (FormData multipart file)
    activate Ctrl

    Ctrl->>Ctrl: Validar MIME (text/plain, octet-stream)
    alt MIME Inválido
        Ctrl-->>UI: Retorna JSON {error: 1, msj: 'Sólo puede subir archivos .txt!!'}
        UI-->>Operador: Alerta de formato no admitido
    else MIME Válido
        Ctrl->>FS: move_uploaded_file(uploads/reporte_sap_oc/fechado.txt)
        Ctrl->>Model: uploadDataSAPOrdenCompra(rutaDestinoArchivo)
        activate Model
        Model->>BD: trans_begin()
        Model->>BD: TRUNCATE t_detalle_sap & t_reporte_presupuestal
        Model->>BD: LOAD DATA LOCAL INFILE hacia t_detalle_sap
        Model->>BD: INSERT INTO t_reporte_presupuestal (Cruce Fija)
        Model->>BD: INSERT INTO t_reporte_presupuestal (Cruce Madre)
        Model->>BD: INSERT INTO t_reporte_presupuestal (Cruce Transporte)
        Model->>BD: INSERT INTO t_reporte_presupuestal (Cruce Sobrantes)

        alt Transacción Exitosa
            Model->>BD: trans_commit()
            Model-->>Ctrl: Retorna {error: 0, msj: 'Se cargo correctamente la tabla t_detalle_sap!!'}
            Ctrl-->>UI: Retorna JSON Éxito
            UI->>UI: Oculta #loadGif1 y muestra SweetAlert de éxito
            UI-->>Operador: Notificación de sincronización presupuestal completada
        else Error Transaccional
            Model->>BD: trans_rollback()
            Model-->>Ctrl: Retorna {error: 1, msj: 'Error al insertar en tabla...'}
            Ctrl-->>UI: Retorna JSON Error
            UI->>UI: Oculta #loadGif1 y muestra mensaje de falla
            UI-->>Operador: Notificación de error en procesamiento
        end
        deactivate Model
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#divContOpe` | Panel Principal de Ingesta | Contenedor Div | Agrupa los componentes interactivos de carga y previsualización. |
| `#archivo` | Selector de Archivo SAP | Input File (`type="file"`) | Permite seleccionar el archivo local exportado de SAP Toro. Acepta exclusivamente archivos con extensión `.txt`. |
| `#btnProcesar` | Botón Procesar Data | Botón de Acción (`onclick="procesarData()"`) | Dispara la confirmación interactiva e inicia la transmisión asíncrona hacia `/procesarDataSapOC`. |
| `#loadGif1` | Spinner de Procesamiento | Imagen GIF Dinámica | Se activa visualmente durante la ejecución del batch para indicar la persistencia en curso. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 407) | Seguridad / RBAC | Bloqueo y redirección a login | "No cuenta con privilegios para acceder a este módulo." |
| **Extensión de Archivo No Permitida** | `MSG-FIJ-SAPOC-001` | `!in_array($tipoArchivo, $arrayTipos)` | Control de Gestión / CAP | Cancelación de carga inmediata | "Sólo puede subir archivos de tipo texto (.txt)!!" |
| **Error en Directorio de Carga** | `MSG-FIJ-SAPOC-002` | `!mkdir('./uploads/reporte_sap_oc')` | Infraestructura / Servidor | Interrupción de proceso | "Hubo un error al crear la carpeta reporte_sap_oc!!" |
| **Fallo al Mover Archivo** | `MSG-FIJ-SAPOC-003` | `!move_uploaded_file(...)` | Infraestructura / Servidor | Aborto y captura de excepción | "No se pudo subir el archivo: [nombreArchivo]!!" |
| **Archivo Duplicado en Repositorio** | `MSG-FIJ-SAPOC-004` | `file_exists($rutaDestinoArchivo)` | Operaciones / Archivo | Cancelación por colisión de archivo | "Ya existe el archivo: [nombreArchivo]!!" |
| **Fallo en Carga LOAD DATA** | `MSG-FIJ-SAPOC-005` | `$hublean->trans_status() === false` en sql | Base de Datos / TI | Ejecución de trans_rollback() | "Error al cargar la tabla t_detalle_sap" |
| **Error en Inserción de Cruce Presupuestal** | `MSG-FIJ-SAPOC-006` | Fallo en queries sql1, sql2, sql3 o sql4 | Base de Datos / TI | Ejecución de trans_rollback() | "Error al insertar en tabla t_detalle_sap con la data..." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda ingesta masiva de compromisos presupuestales SAP debe registrarse con identificador de usuario, nombre de archivo fechado en el filesystem y resultado de la transacción en la bitácora del sistema.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún operador puede ejecutar la sincronización de Órdenes de Compra sin contar con sesión válida y perfil autorizado bajo el Permiso DB `407`.
* **RN-FIJ-001 (Consistencia de Órdenes de Compra SAP y Asignación Multidominio):** Las líneas de detalle importadas desde SAP Toro deben cruzarse de forma atómica y completa contra las órdenes de compra asignadas a obras de Planta Externa Fija, Itemplan Madre y Transporte, actualizando la capa presupuestal, estado de certificación (`CERTIFICADO`, `LIBERADO`, `PDTE CERT`), contratos marco vigentes y alertas de quiebre en `t_reporte_presupuestal`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga, Validación e Ingesta Atómica de Tramas SAP OC (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al gestor financiero y operador de CAP una interfaz interactiva para cargar masivamente reportes de texto plano de Órdenes de Compra SAP, validando su estructura y persistiendo los datos de detalle y reporte presupuestal en una única transacción de base de datos.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `407`.
  - Archivo de texto plano delimitado por tabulaciones (`.txt`) exportado desde SAP Toro.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar tipo MIME (`text/plain`, `application/octet-stream`).
  - Almacenar en el repositorio fechado del servidor.
  - Ejecutar `TRUNCATE` en `t_detalle_sap` y `t_reporte_presupuestal`.
  - Cargar 16 columnas tabuladas mediante `LOAD DATA LOCAL INFILE`.
  - Ejecutar 4 sentencias de inserción cruzada (`planobra` Fija, `itemplan_madre`, `transporte_db` y registros sobrantes).
  - Si el estado de la transacción es conforme, ejecutar `trans_commit()`; en caso contrario, ejecutar `trans_rollback()`.
* **Resultado y Efecto de Negocio:**
  - Tabla `t_reporte_presupuestal` actualizada con la foto integral de compromisos presupuestales para auditoría financiera.
  - Trazabilidad y confirmación de ingesta entregada en pantalla.
* 📌 *Traza Legacy de Verificación:* Métodos `index()` y `procesarDataSapOC()` en `C_carga_archivo_sap_oc.php`, y método transaccional `uploadDataSAPOrdenCompra()` en `m_tranferencia_sap_fija.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en `t_reporte_presupuestal` es consumida por el módulo de Reporte Presupuestal Fija, las bandejas de certificación y los tableros de control financiero de Planta Externa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador CAP cuenta con sesión activa y un archivo plano válido `.txt` de Órdenes de Compra SAP,  
  *cuando* selecciona el archivo en `#archivo`, presiona `#btnProcesar` y confirma el cuadro de diálogo SweetAlert,  
  *entonces* el sistema almacena el archivo en `./uploads/reporte_sap_oc/`, ejecuta la transacción de carga y cruce presupuestal en `t_reporte_presupuestal`, realiza el `trans_commit()` y despliega la notificación de éxito en pantalla.

* **Escenario de Excepción (Formato No Válido):**  
  *Dado que* el operador intenta subir un archivo con extensión o formato distinto a `.txt`,  
  *cuando* presiona `#btnProcesar` y confirma la operación,  
  *entonces* el backend captura la discrepancia de tipo MIME, aborta la operación sin modificar la base de datos y retorna el mensaje `"Sólo puede subir archivos de tipo texto (.txt)!!"`.
