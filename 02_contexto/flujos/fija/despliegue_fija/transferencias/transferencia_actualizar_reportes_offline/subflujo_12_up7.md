---
flow_id: "FL-FIJ-SUB-UP7"
name: "Lote 12: Conciliación de Mano de Obra, Vales de Reserva y Actualización Toro"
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
  route: "/up7"
  permission_db_id: N/A
  controller: "cf_tranferencias/C_tranferencia_wu/upload7"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_up7.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 12: Conciliación de Mano de Obra, Vales de Reserva y Actualización Toro (`/up7`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-UP7`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Gestión Económica y Liquidaciones)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_wu.php` -> `upload7()`  
> **Ruta Endpoint AJAX:** `/up7` | **Progreso en Pipeline:** `55%`  
> **Dataset Físico Relacionado:** Exportación de Vale de Reserva (`PATH_FILE_UPLOAD_VALE_RESERVA`)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/up7` representa el **Lote 12 (55%)** de la cadena de orquestación batch en la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma secuencial y atómica:
1. El cálculo y actualización de estados y valorizaciones de Mano de Obra mediante la función `execGetEstMO()` ($\rightarrow$ `SELECT getEstMO()`), calculando la valorización y avances de las cuadrillas contratistas en partidas de MO.
2. La generación y exportación del archivo plano consolidado de conciliación de Vales de Reserva de Materiales (`crearCSVItemValeReserva()`), cruzando registros de `planobra`, `estadoplan`, `detalleplan` y `web_unificada` para órdenes de compra en áreas de Materiales (`MAT`) o Mixtas (`DUO`).
3. La sincronización financiera de imputaciones PEP de SAP mediante `execActualizaToro()` ($\rightarrow$ `SELECT setSAPDetallefromPEPTORO()`), alineando los saldos presupuestales asignados en SAP Toro con las órdenes de trabajo de PlanObra.
4. El registro de auditoría histórica en `log_planobra` mediante `saveLogGenerarDP()` y la confirmación transaccional en `log_tranferencia_wu` con la glosa `'termino de cargar upload7'`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Batch / Robot | Administrador TI | HubLean Core (Spring Boot / CodeIgniter) | SAP Toro / Finanzas |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono del Lote 12 (Paso 55%)** | **A / R** | C | **S** | I |
| **2. Cálculo de Estados y Avances de MO** | I | I | **A / R** | I |
| **3. Extracción y Creación de Archivo Vale de Reserva** | I | I | **A / R** | I |
| **4. Sincronización Financiera PEP con SAP Toro** | I | I | **A / R** | **S** |
| **5. Registro de Bitácora y Cierre de Transacción** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere un identificador de usuario válido en sesión (`idPersonaSession`).
2. **Precedencia en Pipeline:** Completitud previa exitosa de los lotes 01 al 11 (hasta `/cargaEdificio` al 50%).
3. **Consistencia de Tablas Base:** Disponibilidad de datos íntegros en las tablas `planobra`, `estadoplan`, `detalleplan` y `web_unificada`.
4. **Acceso al Filesystem:** Permisos de escritura en el servidor para la ruta absoluta definida por la constante `PATH_FILE_UPLOAD_VALE_RESERVA`.

### 2.2 Estructura del Archivo Generado de Vales de Reserva (`PATH_FILE_UPLOAD_VALE_RESERVA`)
El archivo plano generado por el método `crearCSVItemValeReserva()` utiliza tabulador (`\t`) como delimitador de columnas:

| Posición | Encabezado en Archivo Plano | Campo / Origen de Datos | Tipo de Dato | Criterio y Regla de Transformación |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `po.itemplan` | VARCHAR(13) | Código único de la obra/Itemplan en PlanObra. |
| 02 | `ESTADO` | `estp.estadoPlanDesc` | VARCHAR(50) | Denominación textual del estado actual del Itemplan. |
| 03 | `PTR` | `wu.ptr` | VARCHAR(30) | Código de la PO / PTR asociada en `detalleplan` y `web_unificada`. |
| 04 | `ESTADO PTR` | `wu.est_innova` | VARCHAR(50) | Estado de la PO en Innova/Sistemas externos (`02`, `04`, `05`, `06`). |
| 05 | `FECHA APROB` | `wu.f_aprob` | DATETIME / VARCHAR | Fecha formal de aprobación de la PO en planta externa. |
| 06 | `AREA` | `wu.desc_area` | VARCHAR(20) | Área de la PO; restringida estrictamente a `'MAT'` o `'DUO'`. |
| 07 | `VALE RESERVA` | `TRIM(RIGHT(wu.vr, 8))` | VARCHAR(8) | Código de vale de reserva; debe ser diferente de `'0000000'`. |
| 08 | `VALORIZ_MATERIAL` | `wu.valoriz_material` | DECIMAL(12,2) | Monto económico valorizado para materiales. |
| 09 | `VALORIZ_MO` | `wu.valoriz_m_o` | DECIMAL(12,2) | Monto económico valorizado para partidas de mano de obra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 12
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/up7` como el paso índice `11` del pipeline (`i = 11`), reportando inicio en los logs del servidor.
2. **Paso 2 (Validación de Sesión):** Se comprueba la autenticación del usuario mediante `$this->session->userdata('idPersonaSession')`.
3. **Paso 3 (Cálculo de Mano de Obra):** Invocación a `$this->m_tranferencia_wu->execGetEstMO()`, que dispara `SELECT getEstMO()`. Si la función retorna `error == EXIT_ERROR`, se interrumpe el flujo arrojando excepción `'Error en execGetEstMO()'`.
4. **Paso 4 (Generación de Archivo de Vales de Reserva):** Se invoca `$this->crearCSVItemValeReserva()`, consultando registros mediante `m_extractor->getItemplanValeReserva()`. Si existen registros coincidentes, se genera o sobreescribe el archivo físico en `PATH_FILE_UPLOAD_VALE_RESERVA` con cabeceras tabuladas y codificación UTF-8.
5. **Paso 5 (Actualización Financiera Toro / SAP):** Invocación a `$this->m_utils->execActualizaToro()`, ejecutando `SELECT setSAPDetallefromPEPTORO()`. En caso de fallo (`error == EXIT_ERROR`), arroja excepción `'Error en execActualizaToro()'`.
6. **Paso 6 (Auditoría Histórica de Generación):** Se obtiene la fecha actual y se persiste la marca histórica en `log_planobra` mediante `$this->m_tranferencia_wu->saveLogGenerarDP($fechaActual)`.
7. **Paso 7 (Bitácora Transaccional y Cierre):** Se inserta en `log_tranferencia_wu` el registro con la descripción `'termino de cargar upload7'`, retornando la respuesta JSON `{error: EXIT_SUCCESS}` hacia la consola web.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 12 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 12"]
        A["Recibir Invocación POST /up7"] --> B["Validar idPersonaSession"]
    end

    subgraph CALCULO_MO["Cálculo de Estados de Mano de Obra"]
        B --> C["Invocar m_tranferencia_wu->execGetEstMO()"]
        C --> D["Ejecutar SELECT getEstMO()"]
        D --> E{"¿Retorno Exitoso?"}
    end

    subgraph VALE_RESERVA["Generación de Archivo Vales de Reserva"]
        E -- "Sí" --> F["Invocar crearCSVItemValeReserva()"]
        F --> G["Consultar m_extractor->getItemplanValeReserva()"]
        G --> H{"¿Existen Registros?"}
        H -- "Sí" --> I["Abrir PATH_FILE_UPLOAD_VALE_RESERVA y escribir CSV"]
        H -- "No" --> J["Omitir Escritura de Archivo"]
        I --> K["Proceder a Sincronización SAP Toro"]
        J --> K
    end

    subgraph SYNC_TORO["Sincronización Financiera SAP Toro"]
        K --> L["Invocar m_utils->execActualizaToro()"]
        L --> M["Ejecutar SELECT setSAPDetallefromPEPTORO()"]
        M --> N{"¿Retorno Exitoso?"}
    end

    subgraph AUDITORIA["Registro de Auditoría y Cierre"]
        N -- "Sí" --> O["Obtener fechaActual()"]
        O --> P["Guardar log_planobra vía saveLogGenerarDP()"]
        P --> Q["Insertar log_tranferencia_wu 'termino de cargar upload7'"]
        Q --> R["Retornar error = 0 al Cliente AJAX"]
    end

    subgraph EXCEPCION["Gestión de Excepciones"]
        E -- "No" --> S["Capturar Excepción 'Error en execGetEstMO()'"]
        N -- "No" --> T["Capturar Excepción 'Error en execActualizaToro()'"]
        S --> U["Retornar error = 1 y msj a Consola"]
        T --> U
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu (upload7)
    participant ModelWU as M_tranferencia_wu
    participant Extractor as M_extractor
    participant ModelUtils as M_utils
    participant DB as Base de Datos MySQL (PlanObra)
    participant FS as Filesystem (PATH_FILE_UPLOAD_VALE_RESERVA)

    UI->>Ctrl: POST /up7 (Lote 12 - 55%)
    activate Ctrl
    Ctrl->>Ctrl: Valida idPersonaSession
    Ctrl->>ModelWU: execGetEstMO()
    ModelWU->>DB: SELECT getEstMO()
    alt Retorno OK en getEstMO()
        Ctrl->>Extractor: getItemplanValeReserva()
        Extractor->>DB: SELECT po, dp, wu para Vales de Reserva
        DB-->>Extractor: Dataset de Vales de Reserva
        Ctrl->>FS: fopen(PATH_FILE_UPLOAD_VALE_RESERVA) y fputcsv(...)
        Ctrl->>ModelUtils: execActualizaToro()
        ModelUtils->>DB: SELECT setSAPDetallefromPEPTORO()
        alt Retorno OK en Toro
            Ctrl->>ModelWU: saveLogGenerarDP(fechaActual)
            ModelWU->>DB: INSERT INTO log_planobra
            Ctrl->>ModelUtils: insertarLOGTransWU("termino de cargar upload7")
            ModelUtils->>DB: INSERT INTO log_tranferencia_wu
            Ctrl-->>UI: JSON {error: 0, msj: "Se terminó la carga de archivos..."}
        else Error en Toro
            Ctrl-->>UI: JSON {error: 1, msj: "Error en execActualizaToro()"}
        end
    else Error en getEstMO()
        Ctrl-->>UI: JSON {error: 1, msj: "Error en execGetEstMO()"}
    end
    deactivate Ctrl
    UI->>UI: Actualiza EasyPieChart a 55% y agrega fila en grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Elemento UI / Pantalla | Selector / ID Físico | Evento / Script JS | Endpoint Backend / Controlador | Impacto en Tablas BD |
|---|---|---|---|---|
| Botón Iniciar Actualización | `v_tranferencia_wu_reload_reports.php` | `generarArchivosCSV2() -> ejecutarAccionesSecuenciales()` | `POST /up7` | `planobra, detalleplan, web_unificada, sap_detalle, log_planobra, log_tranferencia_wu` |
| Indicador de Progreso Lote 12 | `.easy-pie-chart` / `#valuePie` | `update('55')` | Callback AJAX Success | Actualización visual a 55% en consola |
| Grilla de Resultados | `#tablaMensajesAcciones` | `agregarMensajeAccion('Se termino la carga...', ...)` | Retorno JSON `{error: 0}` | Inserción dinámica de fila de estado |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Fallo en Cálculo de MO** | `MSG-FIJ-UP7-001` | Excepción en `execGetEstMO()` | Control de Liquidaciones Fija | Interrupción de pipeline | "Error en execGetEstMO()" |
| **Fallo en Exportación de Vales** | `MSG-FIJ-UP7-002` | Excepción en `crearCSVItemValeReserva()` | Logística y Abastecimiento | Captura de error y detención | "Error interno, al crear archivo de vale de reserva" |
| **Fallo en Sincronización Toro** | `MSG-FIJ-UP7-003` | Excepción en `execActualizaToro()` | Control Financiero / SAP | Interrupción de pipeline | "Error en execActualizaToro()" |
| **Fallo de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda consolidación financiera y exportación de vales de reserva debe registrarse en las tablas históricas `log_planobra` y `log_tranferencia_wu`, asociando fecha, hora y usuario responsable.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de sincronización financiera puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Vales de Reserva y Presupuesto PEP SAP):** Solo se incluyen en el archivo de conciliación de Vales de Reserva aquellas órdenes de compra en áreas de Materiales o Mixtas cuyos vales sean distintos de cero y se encuentren en estados válidos de innovación (`02`, `04`, `05`, `06`). La sincronización Toro debe conciliar los montos temporales con la imputación PEP real en `sap_detalle`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Conciliación Asíncrona de Mano de Obra, Vales de Reserva y Saldos PEP (`HU-FIJ-255`)
* **Propósito Operativo:** Ejecutar el cálculo y refresco de avance económico de mano de obra en obras de Planta Externa, generar el extracto plano de vales de reserva y actualizar la imputación financiera de PEPs contra los registros del sistema Toro SAP.
* **Criterios de Entrada:**
  - Petición HTTP POST disparada hacia `/up7` con sesión activa.
  - Datos de detalle plan y web unificada procesados en los lotes previos.
* **Lógica de Decisión y Reglas de Negocio:**
  - Ejecutar `SELECT getEstMO()`. Si falla, cancelar.
  - Consultar Vales de Reserva válidos y exportar a `PATH_FILE_UPLOAD_VALE_RESERVA`.
  - Ejecutar `SELECT setSAPDetallefromPEPTORO()`. Si falla, cancelar.
  - Registrar log histórico en `log_planobra` y log de transacción en `log_tranferencia_wu`.
  - Retornar `{error: 0}` y mensaje de éxito.
* **Resultado y Efecto de Negocio:**
  - Saldos de PEP actualizados en `sap_detalle`.
  - Archivo de vales de reserva generado para consumo logístico.
  - Progreso global del pipeline incrementado al 55%.
* 📌 *Traza Legacy de Verificación:* Método `upload7()` en `C_tranferencia_wu.php`, `execGetEstMO()` en `m_tranferencia_wu.php` y `execActualizaToro()` en `m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los Vales de Reserva consolidados y la actualización de PEP Toro son consumidos directamente por los generadores de DetallePlan de los lotes subsiguientes (`/up9`, `/up10`) y por los tableros de control financiero de liquidaciones.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* la base de datos cuenta con registros consistentes de PlanObra y SAP Toro,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 11 y ejecuta `/up7`,  
  *entonces* se ejecuta `getEstMO()`, se genera el archivo de Vales de Reserva, se actualiza `setSAPDetallefromPEPTORO()`, se registran las auditorías correspondientes y el sistema retorna `{error: 0}` avanzando el progreso al 55%.

* **Escenario de Excepción (Fallo en Función SQL Toro):**  
  *Dado que* la función de base de datos `setSAPDetallefromPEPTORO()` falla o retorna error,  
  *cuando* se ejecuta `/up7`,  
  *entonces* el sistema captura la excepción, no registra el éxito de la operación, detiene el pipeline en 55% y devuelve `{error: 1, msj: "Error en execActualizaToro()"}` alertando al usuario en la consola.
