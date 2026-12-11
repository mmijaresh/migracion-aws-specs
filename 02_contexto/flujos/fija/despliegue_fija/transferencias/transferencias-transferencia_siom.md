---
flow_id: "FL-FIJ-RT-CARGAROSSIOM"
name: "Transferencia y Sincronización de Órdenes de Servicio SIOM"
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
  route: "/cargarOSSIOM"
  permission_db_id: 345
  controller: "cf_tranferencias/C_cargar_archivo_os_siom/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_cargarOSSIOM.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Transferencia y Sincronización de Órdenes de Servicio SIOM (`/cargarOSSIOM`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGAROSSIOM`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Sincronización de Avance Técnico y Órdenes SIOM)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_cargar_archivo_os_siom.php` -> `index()`, `procesarArchivoOsSiom()`, `updateSiomObra()`  
> **Ruta Endpoint AJAX:** `/cargarOSSIOM` | **Permiso DB:** `345` (`Cargar Archivo OS SIOM`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `archivo_os_siom`, `siom_obra`, `log_tramas_estados_siom`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo `/cargarOSSIOM` gestiona la **Ingesta Masiva y Sincronización de Avance de Órdenes de Servicio (OS) SIOM** en la plataforma PlanObra.  
Su objetivo operacional y de negocio consiste en:
1. Permitir al personal operativo y administradores de despliegue la carga masiva de archivos de avance generados por el sistema de campo SIOM (delimitados por punto y coma `;`), almacenando una copia en `./uploads/archivos_os_siom/`.
2. Truncar la tabla temporal `archivo_os_siom` e importar los registros mediante `LOAD DATA LOCAL INFILE` sanitizando y mapeando `orden_servicio` y `estado_proceso`.
3. Ejecutar la función de cruce analítico `getMatchSIOM()` para contrastar los estados actuales en `siom_obra` contra los estados entrantes del archivo, evaluando la jerarquía secuencial estricta de 6 estados:
   $$\text{CREADA (1)} < \text{ASIGNADA (2)} < \text{EJECUTANDO (3)} < \text{VALIDANDO (4)} < \text{APROBADA (5)} < \text{ANULADA (6)}$$
   Filtrando con carácter determinístico únicamente aquellas órdenes en estado inicial transitorio (`CREADA`, `ASIGNADA`, `EJECUTANDO`) donde el estado del archivo representa un avance efectivo de fase (`id_estado_archivo > id_estado_siom`).
4. Presentar una vista previa interactiva con el total de registros discrepantes elegibles para actualización.
5. Ejecutar la confirmación transaccional con `updateBatchSiomObra()` para mutar `ultimo_estado` y `fecha_ultimo_estado` en `siom_obra`, registrando concurrentemente la trazabilidad histórica de auditoría en `log_tramas_estados_siom` con el identificador del usuario y origen `web`.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `345`:

| Actividad Operativa / Fase | Operador Administrador (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | HubLean Core (Spring Boot / CodeIgniter) | Gestión de Campo (SIOM) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Selección de Archivo SIOM (#archivo)** | **A / R** | **R** | **S** | I |
| **2. Subida Multipart e Ingesta Temporal en archivo_os_siom** | **R** | **R** | **A / S** | I |
| **3. Cálculo de Discrepancias y Jerarquías (getMatchSIOM)** | I | I | **A / R** | I |
| **4. Visualización Previa de Matriz de Avances (#contTabla)** | **A / R** | **R** | **S** | I |
| **5. Disparo de Confirmación Masiva (#btnUpdate)** | **A / R** | **R** | **S** | I |
| **6. Transacción ACID: update_batch y log_tramas_estados_siom** | I | I | **A / R** | I |
| **7. Notificación de Cierre y Limpieza de Consola** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `345` (`Cargar Archivo OS SIOM`, autorizado para `ADMINISTRADOR` [ID: 4] y `CAP` [ID: 45]).
3. **Formato de Archivo Válido:** Archivo plano delimitado por punto y coma (`;`), codificado en formato compatible con tipos MIME `application/octet-stream`, `application/vnd.ms-excel` o `text/csv`.
4. **Directorios del Sistema:** Existencia y permisos de escritura sobre `./uploads/archivos_os_siom/`.

### 2.2 Catálogo Jerárquico de Estados de Órdenes de Servicio SIOM
La máquina de inferencia de avance técnico aplica la siguiente ponderación ordinal sobre los estados del ciclo de vida de la orden de servicio:

| Nivel Ordinal | Estado SIOM | Significado Operacional de Campo | Elegible como Estado Base en Obra | Regla de Transición |
|:---:|---|---|:---:|---|
| **1** | `CREADA` | Orden de servicio generada en SIOM pendiente de designación | **Sí** | Permite avance a niveles 2, 3, 4, 5 ó 6 |
| **2** | `ASIGNADA` | Cuadrilla de contrata asignada para ejecución | **Sí** | Permite avance a niveles 3, 4, 5 ó 6 |
| **3** | `EJECUTANDO` | Cuadrilla en faena técnica en campo | **Sí** | Permite avance a niveles 4, 5 ó 6 |
| **4** | `VALIDANDO` | Trabajos concluidos sujetos a control de calidad y liquidación | No (Estado Avanzado) | No sufre mutación masiva por este flujo |
| **5** | `APROBADA` | Obra recepcionada y aprobada técnicamente | No (Estado Final) | Estado terminal conforme |
| **6** | `ANULADA` | Orden cancelada o descartada operativamente | No (Estado Terminal) | Estado terminal de cierre |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Subida, Cruce y Sincronización SIOM
1. **Paso 1 (Acceso a la Consola):** El usuario autorizado ingresa a `/cargarOSSIOM`. El sistema valida el Permiso DB `345` y renderiza el formulario con el componente `#archivo` y el botón `#btnProcesar`.
2. **Paso 2 (Selección del Archivo y Confirmación Preliminar):** El operador selecciona el archivo local y hace clic en `#btnProcesar`. Un diálogo modal interactivo solicita confirmación para iniciar el análisis.
3. **Paso 3 (Ingesta Multipart hacia /procesarArchivoOSSIOM):**
   - El controlador valida la sesión del usuario (`idPersonaSession`).
   - Verifica que el tipo MIME pertenezca al catálogo permitido y guarda el archivo en `./uploads/archivos_os_siom/`.
   - Invoca `$this->m_tranferencia_sap_fija->uploadDataSIOM($file_path)`, iniciando una transacción ACID, ejecutando `TRUNCATE TABLE archivo_os_siom` e ingiriendo los registros con `LOAD DATA LOCAL INFILE`.
4. **Paso 4 (Evaluación Determinística de Avance en getMatchSIOM):**
   - Se ejecuta la consulta relacional cruzando `siom_obra` y `archivo_os_siom` bajo las condiciones: `sio.ultimo_estado IN ('CREADA','ASIGNADA','EJECUTANDO')`, `sio.codigoSiom = aos.orden_servicio`, `ultimo_estado != estado_proceso` y `id_estado_archivo > id_estado_siom`.
   - Se devuelven los registros que representan avances reales de estado.
5. **Paso 5 (Presentación de Tabla Previa en Interfaz):**
   - El backend retorna el HTML de la tabla estructurada con `#`, `CODIGO SIOM`, `ESTADO SIOM(WEB PO)` y `ESTADO OS(ARCHIVO)`, junto con el título resumen de cantidad de registros.
   - El frontend conmuta la visibilidad: oculta `#btnProcesar`, muestra `#btnUpdate` y despliega la tabla `#contTabla`.
6. **Paso 6 (Confirmación de Sincronización hacia /actualizarSIOMOBRA):**
   - El operador inspecciona la lista y pulsa `#btnUpdate`.
   - El sistema solicita confirmación final. Tras la aprobación, se envía la petición AJAX POST a `/actualizarSIOMOBRA`.
7. **Paso 7 (Persistencia Transaccional y Auditoría):**
   - El modelo ejecuta `updateBatchSiomObra()` actualizando `ultimo_estado` y `fecha_ultimo_estado = NOW()` en `siom_obra`.
   - Ejecuta `insertBatchLogTramaEstadoSIOM()` registrando el histórico en `log_tramas_estados_siom` con `usuario_registro = idUsuarioSession` y `origen = 'web'`.
   - Ambos procesos se resguardan bajo transacciones ACID (`trans_begin`, `trans_commit`, `trans_rollback`).
8. **Paso 8 (Reinicio de Consola y Notificación):**
   - El backend retorna `{error: 0, msj: "Se actualizó correctamente los estados de SIOM_OBRA !!"}`.
   - La vista reinicia el formulario, vacía los arrays temporales, oculta `#btnUpdate` y reactiva `#btnProcesar`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_SELECCION["Carga y Selección del Archivo"]
        A["Acceder a Consola /cargarOSSIOM"] --> B{"¿Sesión Activa y Permiso DB 345?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Seleccionar Archivo Delimitado SIOM (#archivo)"]
        D --> E["Pulsar Procesar Data (#btnProcesar)"]
        E --> F{"¿Confirmación de Procesamiento Aprobada?"}
        F -- "No" --> Z1["Cancelar Carga"]
    end

    subgraph BACKEND_INGESTA["Ingesta Masiva y Filtro de Avance"]
        F -- "Sí" --> G["Transmitir POST /procesarArchivoOSSIOM"]
        G --> H["Guardar Archivo en ./uploads/archivos_os_siom/"]
        H --> I["Invocar uploadDataSIOM: Truncate y LOAD DATA LOCAL INFILE"]
        I --> J["Ejecutar getMatchSIOM: Comparar Jerarquía Ordinal de Estados"]
        J --> K{"¿Se Identificaron Registros de Avance?"}
        K -- "No" --> L["Generar Notificación: No hay registros para actualizar"]
        K -- "Sí" --> M["Construir Tabla HTML de Pre-visualización y Arrays"]
    end

    subgraph UI_REVISION["Revisión Previa y Disparo de Actualización"]
        M --> N["Desplegar Matriz en #contTabla y Activar Botón Actualizar (#btnUpdate)"]
        N --> O["Operador Pulsa #btnUpdate"]
        O --> P{"¿Confirmación Definitiva Aprobada?"}
        P -- "No" --> Z2["Cancelar Sincronización"]
    end

    subgraph TRANSACCION_CIERRE["Persistencia Atómica y Auditoría"]
        P -- "Sí" --> Q["Transmitir POST /actualizarSIOMOBRA"]
        Q --> R["Ejecutar updateBatchSiomObra en siom_obra"]
        R --> S["Ejecutar insertBatchLogTramaEstadoSIOM en log_tramas_estados_siom"]
        S --> T{"¿Transacción 100% Exitosa?"}
        T -- "Sí" --> U["Ejecutar trans_commit y Retornar error = 0"]
        T -- "No" --> V["Ejecutar trans_rollback y Retornar error = 1"]
        U --> W["Desplegar Notificación Exitosa y Resetear Formulario"]
        V --> X["Desplegar Alerta de Error en Interfaz"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / CAP (Permiso DB: 345)
    participant UI as Consola Web (#formSubirArchivo)
    participant Ctrl as C_cargar_archivo_os_siom
    participant Model as M_tranferencia_sap_fija
    participant BD as Base de Datos MySQL (PlanObra)

    Operador->>UI: Selecciona archivo plano y pulsa #btnProcesar
    UI->>UI: Modal SweetAlert confirma intención de carga
    UI->>Ctrl: POST /procesarArchivoOSSIOM (Multipart Form Data)
    activate Ctrl

    Ctrl->>Ctrl: Guarda copia física en ./uploads/archivos_os_siom/
    Ctrl->>Model: uploadDataSIOM(file_path)
    activate Model
    Model->>BD: TRUNCATE TABLE archivo_os_siom
    Model->>BD: LOAD DATA LOCAL INFILE (campos orden_servicio, estado_proceso)
    Model-->>Ctrl: Retorna confirmación de carga temporal
    deactivate Model

    Ctrl->>Model: getMatchSIOM()
    activate Model
    Model->>BD: SELECT tb1.id_siom_obra, tb1.codigoSiom, tb1.ultimo_estado, tb2.estado_proceso
    BD-->>Model: Retorna registros con avance de estado (id_archivo > id_siom)
    Model-->>Ctrl: Lista de discrepancias de avance
    deactivate Model

    Ctrl->>Ctrl: makeHTMLTablaActualizar() conforma tabla y arrays de actualización
    Ctrl-->>UI: Retorna JSON con tbReporte, titulo, arrayUpdate, arrayInsert
    deactivate Ctrl

    UI-->>Operador: Muestra tabla pre-visualización y habilita #btnUpdate
    Operador->>UI: Pulsa #btnUpdate y confirma actualización
    UI->>Ctrl: POST /actualizarSIOMOBRA
    activate Ctrl

    Ctrl->>Model: updateBatchSiomObra(arrayUpdateBatch)
    activate Model
    Model->>BD: trans_begin() -> update_batch(siom_obra, ultimo_estado, fecha_ultimo_estado)
    Model->>BD: trans_commit()
    Model-->>Ctrl: Retorna confirmación de actualización en siom_obra
    deactivate Model

    Ctrl->>Model: insertBatchLogTramaEstadoSIOM(arrayInsertBatch)
    activate Model
    Model->>BD: trans_begin() -> insert_batch(log_tramas_estados_siom)
    Model->>BD: trans_commit()
    Model-->>Ctrl: Retorna confirmación de auditoría
    deactivate Model

    Ctrl-->>UI: Retorna JSON {error: 0, msj: 'Se actualizó correctamente...'}
    deactivate Ctrl
    UI-->>Operador: Despliega notificación exitosa, limpia tabla y resetea formulario
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#formSubirArchivo` | Formulario de Ingesta SIOM | Formulario Multipart | Contenedor principal para la selección del archivo delimitado y acciones de control. |
| `#archivo` | Selector de Archivo OS SIOM | Input File (`type="file"`) | Permite seleccionar el archivo de actualización. Requiere extensión delimitada válida. |
| `#btnProcesar` | Botón Procesar Data | Botón de Acción (`onclick`) | Inicia la subida, ingesta temporal en `archivo_os_siom` y cálculo de discrepancias. |
| `#btnUpdate` | Botón Actualizar | Botón de Acción (`onclick`) | Oculto inicialmente; se habilita tras procesar coincidencias para ejecutar la persistencia en lote. |
| `#tituReporte` | Encabezado de Coincidencias | Elemento `<h5>` | Despliega el resumen cuantitativo de registros identificados para actualización. |
| `#contTabla` | Panel de Pre-visualización | Contenedor Responsivo | Aloja la tabla dinámica `#data-table` con las órdenes y transiciones detectadas. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo de petición y notificación de vencimiento | "Su sesión ha expirado, ingrese nuevamente!!" |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 345) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Archivo No Seleccionado** | `MSG-FIJ-SIOM-001` | `count($_FILES) == 0` | Operaciones / Validación UI | Alerta bloqueante previa al procesamiento | "Debe seleccionar un archivo para procesar data!!" |
| **Formato de Archivo Inválido** | `MSG-FIJ-SIOM-002` | Tipo MIME no permitido | Operaciones / Validación UI | Bloqueo de subida por formato incompatible | "Sólo puede subir archivos de tipo excel (.xls)!!" |
| **Error en Directorio de Servidor** | `MSG-FIJ-SIOM-003` | Fallo en `mkdir()` / `move_uploaded_file()` | Infraestructura / Servidor Web | Excepción en almacenamiento físico del archivo | "Hubo un error al crear la carpeta archivos_os_siom!!" |
| **Sin Registros Elegibles de Avance**| `MSG-FIJ-SIOM-004` | `count(arrayUpdateBatch) == 0` | Gestión Operativa / Datos | Advertencia indicando ausencia de novedades | "No hay registros para actualizar!!" |
| **Error en Carga Masiva SQL** | `MSG-FIJ-SIOM-005` | Error en `uploadDataSIOM` | Base de Datos / Operaciones | Aborto de carga y reporte del fallo SQL | Mensaje específico devuelto por el motor de base de datos |
| **Fallo en Transacción siom_obra** | `MSG-FIJ-SIOM-006` | Fallo en `updateBatchSiomObra` | Base de Datos / Transaccional | Rollback atómico de la transacción | "Hubo un error al actualizar la tabla siom_obra" |
| **Fallo en Inserción de Bitácora** | `MSG-FIJ-SIOM-007` | Fallo en `insertBatchLogTrama...` | Base de Datos / Transaccional | Rollback atómico de la transacción | "Hubo un error al insertar en la tabla log_tramas_estados_siom" |
| **Sincronización Concluida con Éxito**| `MSG-FIJ-SIOM-008`| `EXIT_SUCCESS (error == 0)` | Operaciones / SIOM | Notificación de cierre conforme en interfaz | "Se actualizó correctamente los estados de SIOM_OBRA !!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo cambio en los estados de las órdenes de servicio en `siom_obra` debe registrar obligatoriamente una fila de auditoría en `log_tramas_estados_siom` indicando código SIOM, estado nuevo, fecha/hora, usuario de sesión y origen `"web"`.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede procesar archivos de avance ni aplicar sincronizaciones en lote sin contar con sesión válida y perfil autorizado bajo el Permiso DB `345`.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP, Grafos y Solicitudes SISEGO):** La actualización de estados de avance técnico en SIOM debe respetar la consistencia operativa de la obra en PlanObra, asegurando que las órdenes sólo progresen hacia fases superiores (`id_estado_archivo > id_estado_siom`) y restringiendo la mutación masiva para obras que ya alcanzaron estados avanzados o finales de validación y liquidación.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva y Sincronización de Avance SIOM (`HU-FIJ-255`)
* **Propósito Operativo:** Brindar a los administradores y analistas de operaciones un mecanismo automatizado para cargar archivos de órdenes de servicio de SIOM, identificar discrepancias jerárquicas de avance y aplicar de forma atómica la sincronización de estados con su respectivo registro de trazabilidad histórica.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `345`.
  - Archivo delimitado SIOM adjuntado en la interfaz.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar extensión y guardar archivo temporal.
  - Vaciar `archivo_os_siom` e importar datos con `LOAD DATA LOCAL INFILE`.
  - Cruzar con `siom_obra` filtrando únicamente avances de fase sobre obras en estados iniciales (`CREADA`, `ASIGNADA`, `EJECUTANDO`).
  - Presentar la matriz previa de discrepancias al usuario.
  - Al recibir confirmación, ejecutar `update_batch` en `siom_obra` e `insert_batch` en `log_tramas_estados_siom` bajo transacciones protegidas.
  - Si ambas operaciones son exitosas, confirmar la operación y resetear la consola.
* **Resultado y Efecto de Negocio:**
  - Ciclo de vida de las obras SIOM actualizado conforme a los partes de trabajo de campo y bitácora de auditoría debidamente alimentada.
* 📌 *Traza Legacy de Verificación:* Controlador `C_cargar_archivo_os_siom.php` y métodos `uploadDataSIOM()`, `getMatchSIOM()`, `updateBatchSiomObra()` en `M_tranferencia_sap_fija.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La transición a estados como `APROBADA` o `VALIDANDO` en `siom_obra` desbloquea la liquidación de partidas de mano de obra en PlanObra, la generación de actas de certificación y la imputación financiera de valorizaciones a contratas de planta externa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y un archivo delimitado SIOM con órdenes en estado de avance,  
  *cuando* sube el archivo, revisa la pre-visualización y pulsa `#btnUpdate`,  
  *entonces* el sistema actualiza en lote `siom_obra`, registra la bitácora en `log_tramas_estados_siom`, despliega `"Se actualizó correctamente los estados de SIOM_OBRA !!"` y resetea el formulario.

* **Escenario de Excepción (Sin Novedades de Avance):**  
  *Dado que* las órdenes del archivo SIOM poseen estados iguales o inferiores a los registrados en PlanObra,  
  *cuando* se procesa el archivo,  
  *entonces* la consulta `getMatchSIOM()` devuelve lista vacía, el sistema informa que no hay registros para actualizar y no permite la ejecución del botón de actualización.
