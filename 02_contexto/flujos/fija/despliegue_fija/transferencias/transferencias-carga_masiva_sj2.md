---
flow_id: "FL-FIJ-RT-UPSF2V2"
name: "Carga Masiva de Datos e Ingesta SAP SJ2"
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
  route: "/upsf2v2"
  permission_db_id: 279
  controller: "cf_tranferencias/C_tranferencia_sap_fija_v2/uploadSj2"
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

# Carga Masiva de Datos e Ingesta SAP SJ2 (`/upsf2v2`)

> **Identificador del Flujo:** `FL-FIJ-RT-UPSF2V2`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Ingesta Masiva Presupuestal SAP V2)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_sap_fija_v2.php` -> `index()`, `uploadSj2()`, `execPresupuestoFuntions()`  
> **Ruta Endpoint AJAX:** `/upsf2v2` | **Permiso DB:** `279` (`Transferencias SAP V2`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `sap_fija`, `sap_detalle`, `log_tranferencia_wu`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/upsf2v2` conforma la fase **SJ2 (Ingesta y Persistencia Atómica)** de la consola de Transferencias SAP Fija V2 (`/sapfiv2`).  
Su objetivo operacional y de negocio consiste en recibir la confirmación de la fase previa de preparación de archivo (SJ1), ejecutar de forma transaccional la limpieza de datos temporales, cargar masivamente el archivo procesado (`PATH_FILE_UPLOAD_SAP_FIJA_EDIT`) hacia la tabla `sap_fija` mediante `LOAD DATA LOCAL INFILE`, depurar registros previos en `sap_detalle` con tipo 1, registrar el estado diario mediante la función almacenada `saveStatusDay()` y ejecutar el análisis de compatibilidad técnica con las solicitudes de diseño en SIROPE mediante `fn_analizar_sirope_diseno(265)`. Concluida la ingesta, se habilita la sincronización presupuestal downstream y el reenvío de paralizaciones.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `279`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | Despliegue Soporte (ID: 106) | TI Soporte (ID: 149) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Consulta PEP** | **A / R** | C | C | C | C | **S** |
| **2. Disparo de Ingesta SJ2 (#btnSubirSj2)** | **A / R** | C | C | C | C | **S** |
| **3. Truncate sap_fija y Delete en sap_detalle** | I | I | I | I | I | **A / R** |
| **4. LOAD DATA LOCAL INFILE de Archivo Normalizado** | I | I | I | I | I | **A / R** |
| **5. Ejecución saveStatusDay() y fn_analizar_sirope_diseno()** | I | I | I | I | I | **A / R** |
| **6. Notificación y Cierre en UI (#respuesta)** | I | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `279` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101], `DESPLIEGUE_SOPORTE` [ID: 106] y `TI_SOPORTE` [ID: 149]).
3. **Precedencia Operativa (Fase SJ1):** Conclusión exitosa de la normalización del archivo SAP en la fase SJ1, garantizando la existencia física del archivo bajo la constante `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`.
4. **Permisos en Base de Datos:** Privilegios de ejecución sobre rutinas almacenadas (`saveStatusDay`, `fn_analizar_sirope_diseno`) y operaciones DDL/DML sobre `sap_fija` y `sap_detalle`.

### 2.2 Estructura y Mapeo del Archivo Normalizado SAP Fija (`PATH_FILE_UPLOAD_SAP_FIJA_EDIT`)
El archivo procesado por `loadDataImportSapFija()` contiene registros tabulares delimitados por tabulaciones o comas con los campos de compromiso presupuestal:

| Posición | Campo en Archivo | Tabla Destino Core | Tipo de Dato | Definición y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | Elemento PEP 1 | `sap_fija.pep1` | VARCHAR(50) | Elemento PEP principal del proyecto de red fija. |
| 02 | Elemento PEP 2 | `sap_fija.pep2` | VARCHAR(50) | Elemento PEP específico de imputación contable. |
| 03 | Denominación Objeto | `sap_fija.denominacion` | VARCHAR(255) | Glosa descriptiva del activo/obra en SAP. |
| 04 | Orden de Compra | `sap_fija.orden_compra` | VARCHAR(50) | Código de la Orden de Compra generada en SAP. |
| 05 | Posición | `sap_fija.posicion` | VARCHAR(10) | Posición o línea de la Orden de Compra. |
| 06 | Monto Moneda Origen | `sap_fija.importe` | DECIMAL(14,2) | Valor monetario en moneda extranjera/origen. |
| 07 | Monto Nacional | `sap_fija.soles` | DECIMAL(14,2) | Importe presupuestal en moneda local (PEN). |
| 08 | Estado SAP | `sap_fija.estado` | VARCHAR(50) | Condición contable (`CERTIFICADO`, `LIBERADO`, etc.). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ingesta Masiva SJ2 y Análisis SIROPE
1. **Paso 1 (Acceso a la Consola):** El operador ingresa a `/sapfiv2` o `/upsf2v2`. El método `index()` verifica la sesión y el Permiso DB `279`. Consulta `m_tranferencia_sap_fija_v2->getTablaPepConsulta()` y despliega la tabla de evaluación PEP `#data-table`.
2. **Paso 2 (Disparo de Ingesta SJ2):** El operador pulsa el botón `#btnSubirSj2`.
3. **Paso 3 (Invocación Backend en uploadSj2):**
   - Se recibe la petición POST en `/upsf2v2`.
   - Se registra log técnico inicial mediante `logInfo("Carga de archivo sap")`.
   - Se invoca `$this->m_tranferencia_sap_fija_v2->loadDataImportSapFija(PATH_FILE_UPLOAD_SAP_FIJA_EDIT)`.
4. **Paso 4 (Ejecución Transaccional en Base de Datos):**
   - **Paso 1 DB:** Se inicia la transacción `$db->trans_begin()`, se purga la tabla temporal `$db->from('sap_fija')->truncate()`.
   - **Paso 2 DB:** Se eliminan los registros existentes en detalle con `$db->delete('sap_detalle', ['tipo' => 1])`.
   - **Paso 3 DB:** Se ejecuta `LOAD DATA LOCAL INFILE` desde `PATH_FILE_UPLOAD_SAP_FIJA_EDIT` hacia `sap_fija`.
   - **Paso 4 DB:** Se invoca la función almacenada `$db->query("SELECT saveStatusDay();")` para asentar el hito diario de carga presupuestal.
   - **Paso 5 DB:** Se invoca `$db->query("SELECT fn_analizar_sirope_diseno(265)")` para cruzar la disponibilidad presupuestal contra los diseños pendientes en SIROPE.
5. **Paso 5 (Commit o Rollback Transaccional):**
   - Si todos los pasos concluyen sin error, se ejecuta `$db->trans_commit()` y se retorna `{error: 0, msj: 'Carga sap exitoso'}`.
   - Si ocurre algún error en cualquiera de los pasos, se ejecuta `$db->trans_rollback()`, se captura el mensaje de error y se retorna `{error: 1, msj: [error]}`.
6. **Paso 6 (Notificación en UI):** El contenedor `#respuesta` despliega el mensaje de éxito o alerta de error. Se habilita el botón `#btnEjecutaPresupuesto` para disparar la actualización de grafos y funciones complementarias (`execPresupuestoFuntions`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_CONSOLA["Interacción en Consola SAP Fija V2"]
        A["Acceder a /upsf2v2 o /sapfiv2"] --> B{"¿Sesión activa y Permiso DB 279?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Renderizar Consola con Tabla de PEPs (#data-table)"]
        D --> E["Hacer Clic en Ingesta SJ2 (#btnSubirSj2)"]
    end

    subgraph BACKEND_ORQUESTA["Orquestación en Controlador"]
        E --> F["Transmitir POST /upsf2v2 hacia uploadSj2()"]
        F --> G["Registrar logInfo('Carga de archivo sap')"]
        G --> H["Invocar m_tranferencia_sap_fija_v2->loadDataImportSapFija()"]
    end

    subgraph DB_TRANSACCION["Secuencia Transaccional ACID en Base de Datos"]
        H --> I["Iniciar Transacción trans_begin()"]
        I --> J["Paso 1: TRUNCATE TABLE sap_fija"]
        J --> K["Paso 2: DELETE FROM sap_detalle WHERE tipo = 1"]
        K --> L["Paso 3: LOAD DATA LOCAL INFILE hacia sap_fija"]
        L --> M["Paso 4: Ejecutar SELECT saveStatusDay()"]
        M --> N["Paso 5: Ejecutar SELECT fn_analizar_sirope_diseno(265)"]
        N --> O{"¿Todos los Pasos Conformes?"}
    end

    subgraph CIERRE["Cierre y Notificación"]
        O -- "Sí" --> P["Ejecutar trans_commit()"]
        P --> Q["Retornar JSON error = 0, msj = Éxito"]
        O -- "No" --> R["Ejecutar trans_rollback()"]
        R --> S["Retornar JSON error = 1, msj = Detalle de Error"]
        Q --> T["Desplegar Confirmación en #respuesta"]
        S --> U["Desplegar Alerta de Falla en #respuesta"]
        T --> V["Habilitar Ejecución Presupuestal (#btnEjecutaPresupuesto)"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (#btnSubirSj2)
    participant Ctrl as C_tranferencia_sap_fija_v2 (uploadSj2)
    participant Model as M_tranferencia_sap_fija_v2
    participant BD as Base de Datos MySQL (PlanObra)

    Operador->>UI: Accede a /upsf2v2
    UI->>Ctrl: GET /upsf2v2 (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 279
    Ctrl->>Model: getTablaPepConsulta()
    Model->>BD: SELECT PEPs consultados
    BD-->>Model: Registros de PEPs
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_tranferencia_sap_fija_v2

    Operador->>UI: Pulsa #btnSubirSj2 (Ingesta SJ2)
    UI->>Ctrl: POST /upsf2v2 (uploadSj2)
    activate Ctrl

    Ctrl->>Model: loadDataImportSapFija(PATH_FILE_UPLOAD_SAP_FIJA_EDIT)
    activate Model
    Model->>BD: trans_begin()
    Model->>BD: TRUNCATE TABLE sap_fija
    Model->>BD: DELETE FROM sap_detalle WHERE tipo = 1
    Model->>BD: LOAD DATA LOCAL INFILE hacia sap_fija
    Model->>BD: SELECT saveStatusDay()
    Model->>BD: SELECT fn_analizar_sirope_diseno(265)

    alt Secuencia Exitosa
        BD-->>Model: Todos los comandos ejecutados conforme
        Model->>BD: trans_commit()
        Model-->>Ctrl: Retorna {error: 0, msj: 'Carga sap exitoso'}
        Ctrl-->>UI: Retorna JSON Éxito
        UI->>UI: Despliega confirmación en #respuesta
        UI->>UI: Habilita control #btnEjecutaPresupuesto
    else Error Transaccional
        BD-->>Model: Error en algún paso
        Model->>BD: trans_rollback()
        Model-->>Ctrl: Retorna {error: 1, msj: 'Error limpiando/cargando...'}
        Ctrl-->>UI: Retorna JSON Error
        UI->>UI: Despliega alerta de falla en #respuesta
    end
    deactivate Model
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#btnSubirSj2` | Botón Ingesta SJ2 | Botón de Acción (`onclick`) | Inicia la petición asíncrona hacia `/upsf2v2` para ejecutar la carga en `sap_fija`. |
| `#data-table` | Tabla de Evaluación PEP | Grilla HTML Dinámica | Despliega los elementos PEP consultados con su estado y fecha de registro. |
| `#btnEjecutaPresupuesto` | Botón Ejecutar Presupuesto | Botón de Acción (`onclick`) | Dispara la actualización complementaria de grafos y asignaciones presupuestales pos-ingesta. |
| `#respuesta` | Panel de Notificación | Contenedor Alerta HTML | Despliega el resultado de confirmación o mensaje de error retornado por el backend. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 279) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Fallo en Limpieza sap_fija** | `MSG-FIJ-SJ2-001` | Error en `truncate sap_fija` | Base de Datos / TI | Ejecución de trans_rollback() | "Error limpiando tabla sap_fija" |
| **Fallo en Limpieza sap_detalle** | `MSG-FIJ-SJ2-002` | Error en `delete sap_detalle (tipo=1)` | Base de Datos / TI | Ejecución de trans_rollback() | "Error limpiando tabla sap_detalle" |
| **Error en Inserción LOAD DATA** | `MSG-FIJ-SJ2-003` | Fallo en `LOAD DATA LOCAL INFILE` | Base de Datos / TI | Ejecución de trans_rollback() | "Error insertando el archivo en sap_fija" |
| **Error en Función saveStatusDay** | `MSG-FIJ-SJ2-004` | Fallo en `SELECT saveStatusDay()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error en funcion saveStatusDay" |
| **Error en Función SIROPE Diseño** | `MSG-FIJ-SJ2-005` | Fallo en `SELECT fn_analizar_sirope_diseno()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error en funcion fn_analizar_sirope_diseno" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de ingesta masiva presupuestal debe registrarse en las bitácoras del sistema (`log_tranferencia_wu`, `fileLogName`), auditando el inicio, éxito o captura de errores con traza de stack.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede ejecutar la ingesta presupuestal SJ2 sin contar con sesión válida y perfil autorizado bajo el Permiso DB `279`.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP e Integración SIROPE Diseño):** La ingesta de compromisos SAP debe registrar el corte diario en `saveStatusDay()` y analizar la factibilidad de diseño en SIROPE mediante `fn_analizar_sirope_diseno(265)`, asegurando que las obras de planta externa cuenten con validación presupuestal antes de habilitar la asignación de materiales o mano de obra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva y Persistencia Presupuestal SAP SJ2 (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al operador de soporte y administrador una rutina automatizada para volcar el archivo normalizado de compromisos SAP a las estructuras operativas, ejecutando la actualización diaria y el análisis de factibilidad de diseño con SIROPE.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `279`.
  - Archivo normalizado existente en `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Iniciar transacción ACID en base de datos.
  - Purgar `sap_fija` y limpiar `sap_detalle` (`tipo = 1`).
  - Ejecutar `LOAD DATA LOCAL INFILE`.
  - Invocar `saveStatusDay()` y `fn_analizar_sirope_diseno(265)`.
  - Si no hay errores, ejecutar `trans_commit()`; si ocurre un fallo, ejecutar `trans_rollback()`.
* **Resultado y Efecto de Negocio:**
  - Estructuras presupuestales actualizadas con la última foto financiera de SAP.
  - Habilitación del botón para ejecución de funciones presupuestales pos-ingesta.
* 📌 *Traza Legacy de Verificación:* Métodos `index()` y `uploadSj2()` en `C_tranferencia_sap_fija_v2.php`, y método `loadDataImportSapFija()` en `m_tranferencia_sap_fija_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos persistidos en `sap_fija` y `sap_detalle` alimentan directamente el cálculo de grafos presupuestales (`ejecutarGrafos`), la liberación automática de órdenes CAPEX/OPEX y la asignación de presupuestos a expedientes de obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y el archivo de la fase SJ1 se encuentra disponible,  
  *cuando* presiona el botón `#btnSubirSj2`,  
  *entonces* el sistema purga las tablas temporales, ejecuta el `LOAD DATA LOCAL INFILE`, ejecuta `saveStatusDay()` y `fn_analizar_sirope_diseno(265)`, realiza el `trans_commit()` y despliega la notificación de éxito en `#respuesta`.

* **Escenario de Excepción (Error en Limpieza o Carga de Datos):**  
  *Dado que* ocurre una desconexión o fallo en la tabla temporal durante el proceso,  
  *cuando* se ejecuta `/upsf2v2`,  
  *entonces* el sistema realiza el `trans_rollback()`, captura la excepción descriptiva y despliega la alerta correspondiente en `#respuesta` sin comprometer la base de datos.
