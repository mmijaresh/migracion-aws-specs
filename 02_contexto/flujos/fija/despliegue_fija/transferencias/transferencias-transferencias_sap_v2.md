---
flow_id: "FL-FIJ-RT-SAPFIV2"
name: "Consola Maestra de Transferencias SAP Fija V2 y Carga de Presupuesto"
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
  route: "/sapfiv2"
  permission_db_id: 279
  controller: "cf_tranferencias/C_tranferencia_sap_fija_v2/index"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_sapfiv2.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Consola Maestra de Transferencias SAP Fija V2 y Carga de Presupuesto (`/sapfiv2`)

> **Identificador del Flujo:** `FL-FIJ-RT-SAPFIV2`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Consola Orquestadora de Carga y Gestión Presupuestal SAP V2)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_sap_fija_v2.php` -> `index()`, `tablaEvaluaPep()`, `uploadSj1()`, `uploadSj2()`, `execPresupuestoFuntions()`, `reenviarParalizacionPersonalizado()`  
> **Ruta Endpoint AJAX:** `/sapfiv2` | **Permiso DB:** `279` (`Transferencias SAP V2`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `sap_fija`, `sap_detalle`, `log_tranferencia_wu`, `log_sigoplus`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
La ruta `/sapfiv2` conforma la **Consola Maestra Orquestadora de Transferencias SAP Fija V2 y Gestión Presupuestal**.  
Su propósito operacional y de negocio consiste en:
1. Servir como panel centralizado de control financiero para analistas de soporte, control de gestión (CAP) y administradores de despliegue de Red Fija.
2. Cargar e inicializar el monitor de auditoría y evaluación de elementos PEP (`tablaEvaluaPep()`) alimentado por `m_evaluar_sisego->getTablaPepConsulta()`.
3. Orquestar de forma secuencial y coordinada los cuatro subprocesos derivados de la consola:
   - **Fase SJ1 (`/upsf1v2`):** Ingesta, validación de estructura de 17 columnas y normalización jerárquica (Padre, Hijo, Posición PEP) hacia `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`.
   - **Fase SJ2 (`/upsf2v2`):** Ingesta masiva y persistencia atómica mediante `LOAD DATA LOCAL INFILE` en `sap_fija` y depuración en `sap_detalle`.
   - **Motor Presupuestal (`/upPFV2`):** Ejecución transaccional ACID de 7 procedimientos almacenados para consolidación de grafos contables, recálculo de materiales y solicitudes automáticas de OC para SISEGO, auditando en `log_tranferencia_wu`.
   - **Renotificación de Paralizaciones (`/reParalizacionPpto`):** Detección masiva de Itemplans detenidos por fondos presupuestales (motivos `11`, `75` y sin PEP), despacho HTTPS asíncrono hacia `recibir_par_masivo.php` y auditoría en `log_sigoplus`.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `279`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | Despliegue Soporte (ID: 106) | TI Soporte (ID: 149) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Carga de Monitor PEP** | **A / R** | C | C | C | C | **S** |
| **2. Carga y Normalización Jerárquica SJ1 (#btnSubirSj1)** | **A / R** | C | C | C | C | **S** |
| **3. Ingesta Masiva Atómica SJ2 (#btnSubirSj2)** | **A / R** | C | C | C | C | **S** |
| **4. Ejecución del Motor Presupuestal (#btnEjecutaPresupuesto)** | **A / R** | C | C | C | C | **S** |
| **5. Retransmisión Masiva de Paralizaciones (#btnReenviarParalizacion)** | **A / R** | C | C | C | C | **S** |
| **6. Cierre Transaccional y Bitácoras de Auditoría** | I | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `279` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101], `DESPLIEGUE_SOPORTE` [ID: 106] y `TI_SOPORTE` [ID: 149]).
3. **Disponibilidad de Archivo SAP:** Archivo plano exportado de SAP ERP delimitado por tabulaciones (`.txt`) con las 17 columnas obligatorias requeridas por el estándar contable.
4. **Directorios del Sistema:** Existencia y permisos de escritura en `./uploads/sap/` y conectividad con el endpoint de campo `recibir_par_masivo.php`.

### 2.2 Catálogo de Componentes Operativos de la Consola
La consola `/sapfiv2` articula los siguientes subcomponentes de transferencias:

| Subproceso / Fase | Endpoint Invocado | Objeto / Tabla Principal | Función Operacional de Negocio |
|---|---|---|---|
| **Monitor PEP** | `GET /sapfiv2` | `tablaEvaluaPep()` | Visualización del historial de consultas PEP registradas y su estado. |
| **Fase SJ1** | `POST /upsf1v2` | Archivo temporal normalizado | Validación estructural de 17 columnas y reconstrucción Padre-Hijo-Posición PEP. |
| **Fase SJ2** | `POST /upsf2v2` | `sap_fija`, `sap_detalle` | Carga masiva con `LOAD DATA LOCAL INFILE` y conciliación de solicitudes de diseño SIROPE. |
| **Motor Presupuesto**| `POST /upPFV2` | `log_tranferencia_wu` | Cadena atómica de 7 procedimientos SQL de grafos, materiales y OCs SISEGO. |
| **Paralizaciones** | `POST /reParalizacionPpto` | `log_sigoplus` | Despacho HTTPS hacia SIGOPLUS/SMART para obras sin fondos (Motivos 11, 75). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa Integral de la Consola Maestra
1. **Paso 1 (Carga e Inicialización):**
   - El operador autorizado ingresa a `/sapfiv2`.
   - El sistema valida el Permiso DB `279` y la sesión activa.
   - El controlador ejecuta `tablaEvaluaPep()`, consultando los elementos PEP en `m_evaluar_sisego->getTablaPepConsulta()` y renderizando la tabla dinámica `#data-table`.
2. **Paso 2 (Fase SJ1 - Selección y Parsing):**
   - El operador selecciona el archivo plano en `#csv` y hace clic en `#btnSubirSj1`.
   - Se invoca `uploadSj1()` validando las 17 columnas y generando el archivo normalizado de 3 niveles.
   - La interfaz despliega confirmación y habilita la fase SJ2.
3. **Paso 3 (Fase SJ2 - Ingesta Masiva y Persistencia):**
   - El operador pulsa `#btnSubirSj2`.
   - Se ejecuta `uploadSj2()`, vaciando `sap_fija`, depurando `sap_detalle` tipo 1, ejecutando `LOAD DATA LOCAL INFILE` e invocando `fn_analizar_sirope_diseno()`.
4. **Paso 4 (Motor Presupuestal y Sincronización de Grafos):**
   - El operador pulsa `#btnEjecutaPresupuesto`.
   - Se transmite `POST /upPFV2` ejecutando la transacción ACID de 7 funciones almacenadas en `m_tranferencia_sap_fija_v2->execFunctionsCargaSap()`.
   - Se registra el log de auditoría en `log_tranferencia_wu` con la glosa *"Actualizo carga de SAP V2"*.
5. **Paso 5 (Re-envío Masivo de Paralizaciones a Campo):**
   - El operador pulsa `#btnReenviarParalizacion`.
   - Se ejecuta `POST /reParalizacionPpto` evaluando obras con Motivo `11` y `75`, despachando el payload HTTPS hacia `recibir_par_masivo.php` y asentando los estados en `log_sigoplus`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_CONSOLA["Inicialización de la Consola"]
        A["Acceso a /sapfiv2"] --> B{"¿Sesión Activa y Permiso DB 279?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Monitor tablaEvaluaPep() y Controles de Carga"]
    end

    subgraph PIPELINE_INGESTA["Flujo Secuencial de Ingesta Presupuestal"]
        D --> E["Adjuntar Archivo Plano en #csv y Pulsar #btnSubirSj1"]
        E --> F["Ejecutar SJ1: Validar 17 Columnas y Parsing de 3 Niveles"]
        F --> G["Pulsar #btnSubirSj2"]
        G --> H["Ejecutar SJ2: LOAD DATA LOCAL INFILE en sap_fija y Análisis SIROPE"]
    end

    subgraph MOTOR_CONSOLIDACION["Consolidación Financiera y OCs"]
        H --> I["Pulsar #btnEjecutaPresupuesto"]
        I --> J["Ejecutar POST /upPFV2: Transacción ACID de 7 Procedimientos SQL"]
        J --> K["Registrar Auditoría en log_tranferencia_wu"]
    end

    subgraph INTEGRACION_PARALIZACION["Gestión de Obras Paralizadas"]
        K --> L["Pulsar #btnReenviarParalizacion (#btnReenviarParalizacion)"]
        L --> M["Evaluar Motivos 11 y 75 y Despachar HTTPS a recibir_par_masivo.php"]
        M --> N["Registrar Resultados Batch en log_sigoplus (Estados 1, 2, 3)"]
        N --> O["Desplegar Confirmación Final en Interfaz (#respuesta)"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (/sapfiv2)
    participant Ctrl as C_tranferencia_sap_fija_v2
    participant Model as M_tranferencia_sap_fija_v2
    participant BD as Base de Datos MySQL
    participant Ext as SIGOPLUS / SMART

    Operador->>UI: Accede a /sapfiv2
    UI->>Ctrl: GET /sapfiv2 (index)
    activate Ctrl
    Ctrl->>BD: m_evaluar_sisego->getTablaPepConsulta()
    BD-->>Ctrl: Registros de evaluación PEP
    Ctrl-->>UI: Renderiza vista y tabla #data-table
    deactivate Ctrl

    Operador->>UI: Carga archivo plano y pulsa #btnSubirSj1
    UI->>Ctrl: POST /upsf1v2 (uploadSj1)
    activate Ctrl
    Ctrl->>Ctrl: Valida 17 columnas y genera archivo normalizado
    Ctrl-->>UI: Confirmación de fase SJ1
    deactivate Ctrl

    Operador->>UI: Pulsa #btnSubirSj2
    UI->>Ctrl: POST /upsf2v2 (uploadSj2)
    activate Ctrl
    Ctrl->>Model: loadDataImportSapFija()
    Model->>BD: TRUNCATE sap_fija y LOAD DATA LOCAL INFILE
    Model-->>Ctrl: Éxito de carga SJ2
    Ctrl-->>UI: Notificación de ingesta conforme
    deactivate Ctrl

    Operador->>UI: Pulsa #btnEjecutaPresupuesto
    UI->>Ctrl: POST /upPFV2 (execPresupuestoFuntions)
    activate Ctrl
    Ctrl->>Model: execFunctionsCargaSap()
    Model->>BD: Transacción ACID (7 procedimientos almacenados)
    Model->>BD: INSERT INTO log_tranferencia_wu
    Ctrl-->>UI: Confirmación de consolidación presupuestal
    deactivate Ctrl

    Operador->>UI: Pulsa #btnReenviarParalizacion
    UI->>Ctrl: POST /reParalizacionPpto
    activate Ctrl
    Ctrl->>Model: reenviarParalizacionPersonalizado()
    Model->>Ext: POST HTTPS recibir_par_masivo.php
    Ext-->>Model: Respuesta de recepción
    Model->>BD: insertBatchLogSigoplus()
    Ctrl-->>UI: Confirmación de re-envío
    deactivate Ctrl
    UI-->>Operador: Despliega balance final en #respuesta
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#csv` | Selector de Archivo SAP | Input File (`type="file"`) | Adjunta el archivo plano `.txt` exportado de SAP de 17 columnas. |
| `#btnSubirSj1` | Botón Cargar Archivo SJ1 | Botón de Acción (`onclick`) | Inicia la subida y normalización jerárquica de 3 niveles en servidor. |
| `#btnSubirSj2` | Botón Ingesta SJ2 | Botón de Acción (`onclick`) | Inicia la carga masiva en bloque mediante `LOAD DATA LOCAL INFILE`. |
| `#btnEjecutaPresupuesto` | Botón Ejecutar Presupuesto | Botón de Acción (`onclick`) | Dispara la consolidación atómica de saldos, grafos y solicitudes SISEGO. |
| `#btnReenviarParalizacion`| Botón Reenviar Paralización | Botón de Acción (`onclick`) | Retransmite obras detenidas por saldo hacia SIGOPLUS/SMART. |
| `#data-table` | Tabla de Evaluación PEP | Tabla de Datos Dinámica | Despliega los elementos PEP evaluados (`PEP`, `FECHA DE REGISTRO`, `ESTADO`). |
| `#respuesta` | Panel de Notificación | Contenedor Alerta HTML | Despliega los estados de confirmación o alerta de las fases operativas. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo de petición y redirección a login | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 279) | Seguridad / RBAC | Rechazo de acceso y redirección a login | "No cuenta con privilegios para acceder a este módulo." |
| **Éxito de Carga Preliminar** | `MSG-FIJ-SAP-001` | `EXIT_SUCCESS (error == 0)` | Operaciones / SAP | Confirmación de carga del archivo plano | "Éxito de Carga de archivo sap" |
| **Estructura Inválida de Columnas**| `MSG-FIJ-SAP-002` | Columnas != 17 en archivo | Control de Calidad / SAP | Bloqueo de parsing en fase SJ1 | "Contenido de archivo no valido, valide el contenido y vuelva a intentarlo." |
| **Confirmación de Ingesta SJ2** | `MSG-FIJ-SAP-003` | Ingesta masiva confirmada | Operaciones / SAP | Habilitación del motor de consolidación | "Ingesta de datos finalizada exitosamente." |
| **Registro de Bitácora Presupuestal**| `MSG-FIJ-SAP-004`| Asiento en `log_tranferencia_wu` | Auditoría / Base de Datos | Confirmación de consolidación de saldos | "Actualizo carga de SAP V2" |
| **Fallo en Respuesta de Servidor** | `MSG-FIJ-SAP-005` | Indisponibilidad de hosting campo | Infraestructura / Redes | Registro con Estado 3 en `log_sigoplus` | "OPERACION NO COMPLETADA ERROR EN EL SERVIDOR DEL CLIENTE NO SE LOGRO LA CONEXION" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda operación ejecutada desde la consola `/sapfiv2` debe registrar su traza correspondiente en `log_tranferencia_wu` para consolidación presupuestal y en `log_sigoplus` para paralizaciones de campo.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede interactuar con la consola de transferencias sin contar con sesión válida y perfil autorizado bajo el Permiso DB `279`.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP, Grafos y Solicitudes SISEGO):** La consola asegura la paridad 1:1 entre los compromisos contables registrados en SAP ERP y las obras en curso en PlanObra mediante el parsing jerárquico estricto de 17 columnas, la recarga atómica de tablas temporales y la generación automática de solicitudes de OC para obras SISEGO.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación Maestra de Transferencias y Consolidación Presupuestal SAP (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al operador de soporte y analistas de control de gestión un panel centralizado para visualizar el monitor PEP, coordinar la ingesta en dos etapas (SJ1/SJ2), ejecutar el recálculo presupuestal atómico y retransmitir novedades de paralización hacia las plataformas de campo.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `279`.
  - Archivo plano de presupuesto `.txt` disponible.
* **Lógica de Decisión y Reglas de Negocio:**
  - Renderizar el monitor PEP dinámico en `#data-table`.
  - Conducir secuencialmente al operador a través de SJ1 (`/upsf1v2`), SJ2 (`/upsf2v2`), Recálculo (`/upPFV2`) y Paralizaciones (`/reParalizacionPpto`).
  - Garantizar la reversión atómica ante inconsistencias en cualquiera de las fases.
  - Asegurar el registro inmutable en las bitácoras del sistema.
* **Resultado y Efecto de Negocio:**
  - Cartera presupuestal de Red Fija 100% conciliada entre SAP ERP, PlanObra y los sistemas de campo.
* 📌 *Traza Legacy de Verificación:* Controlador `C_tranferencia_sap_fija_v2.php` y modelo `m_tranferencia_sap_fija_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La consola maestra de transferencias garantiza la base contable para la emisión masiva de Órdenes de Compra, la asignación de materiales para cuadrillas de planta externa y la regularización de quiebres presupuestales en expedientes CAPEX y OPEX.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y Permiso DB `279`,  
  *cuando* accede a `/sapfiv2`,  
  *entonces* el sistema renderiza el monitor PEP con sus registros históricos, disponibiliza los componentes de carga SJ1/SJ2 y permite la orquestación integral de la consolidación presupuestal.

* **Escenario de Excepción (Formato de Archivo Inválido):**  
  *Dado que* el operador adjunta un archivo que no cumple con las 17 columnas requeridas,  
  *cuando* presiona `#btnSubirSj1`,  
  *entonces* el sistema aborta el procesamiento, emite el mensaje `"Contenido de archivo no valido, valide el contenido y vuelva a intentarlo."` y bloquea el avance hacia la fase SJ2.
