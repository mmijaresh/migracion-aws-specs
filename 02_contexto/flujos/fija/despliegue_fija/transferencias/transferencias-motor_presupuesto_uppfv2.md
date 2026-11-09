---
flow_id: "FL-FIJ-RT-UPPFV2"
name: "Motor Transaccional de Presupuesto y Liberación Automática"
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
  route: "/upPFV2"
  permission_db_id: 279
  controller: "cf_tranferencias/C_tranferencia_sap_fija_v2/execPresupuestoFuntions"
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

# Motor Transaccional de Presupuesto y Liberación Automática (`/upPFV2`)

> **Identificador del Flujo:** `FL-FIJ-RT-UPPFV2`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Motor de Consolidación Presupuestal y Grafos SAP)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_sap_fija_v2.php` -> `execPresupuestoFuntions()`  
> **Ruta Endpoint AJAX:** `/upPFV2` | **Permiso DB:** `279` (`Transferencias SAP V2`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Tablas Destino Core:** `log_tranferencia_wu`, `sap_detalle`, `sap_fija`, `planobra`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/upPFV2` conforma el **Motor Transaccional de Presupuesto y Liberación Automática** de la consola de Transferencias SAP Fija V2 (`/sapfiv2`).  
Su objetivo operacional y de negocio consiste en ejecutar, de forma atómica y tras la ingesta de las fases SJ1 y SJ2, la cadena de 7 procedimientos almacenados de base de datos orquestados por `execFunctionsCargaSap()`:
1. `loadFunctionsAfterRefresh()`: Refresco inicial de saldos y tablas temporales.
2. `getGrafos()`: Extracción e interpretación de grafos presupuestales.
3. `getGrafosByItemplanPep2()`: Enlace de grafos a nivel de Itemplan y elemento PEP 2.
4. `loadPresupuestoMat()`: Recálculo y actualización de disponibilidad de materiales.
5. `getUpdatesExternos()`: Sincronización de variaciones y estados externos.
6. `createOCSisegosByItemplanByListItemplan()`: Generación de solicitudes automáticas de OC para obras de SISEGO.
7. `loadFunctionsAfterRefresh_2()`: Consolidación definitiva de saldos contables.

Concluida la transacción ACID, se asienta la auditoría de ejecución en la bitácora `log_tranferencia_wu` con la glosa *"Actualizo carga de SAP V2"*.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `279`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | Despliegue Soporte (ID: 106) | TI Soporte (ID: 149) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Disparo de Ejecución Presupuestal (#btnEjecutaPresupuesto)** | **A / R** | C | C | C | C | **S** |
| **2. Orquestación ACID en execFunctionsCargaSap()** | I | I | I | I | I | **A / R** |
| **3. Sincronización de Grafos y PEP2** | I | I | I | I | I | **A / R** |
| **4. Generación de Solicitudes OC SISEGO** | I | I | I | I | I | **A / R** |
| **5. Registro de Bitácora en log_tranferencia_wu** | I | I | I | I | I | **A / R** |
| **6. Notificación y Cierre en UI (#respuesta)** | I | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `279` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101], `DESPLIEGUE_SOPORTE` [ID: 106] y `TI_SOPORTE` [ID: 149]).
3. **Precedencia de Datos (Fases SJ1 y SJ2):** Conclusión exitosa de la carga y persistencia en `sap_fija` y `sap_detalle`.
4. **Permisos en Base de Datos:** Privilegios de ejecución sobre las 7 funciones almacenadas (`loadFunctionsAfterRefresh`, `getGrafos`, `getGrafosByItemplanPep2`, `loadPresupuestoMat`, `getUpdatesExternos`, `createOCSisegosByItemplanByListItemplan`, `loadFunctionsAfterRefresh_2`) y permisos de inserción en `log_tranferencia_wu`.

### 2.2 Catálogo de Rutinas Almacenadas de Consolidación
La función `execFunctionsCargaSap()` ejecuta en estricta secuencia transaccional los siguientes procedimientos:

| Paso Secuencial | Rutina Almacenada / Función SQL | Objeto de Negocio Impactado | Propósito Operacional |
|:---:|---|---|---|
| Paso 01 | `loadFunctionsAfterRefresh()` | Tablas Temporales Presupuestales | Refresco preliminar de tablas temporales y recálculo de acumulados. |
| Paso 02 | `getGrafos()` | Grafos SAP / PlanObra | Extracción y asociación de grafos financieros desde SAP. |
| Paso 03 | `getGrafosByItemplanPep2()` | Itemplan / PEP 2 / Grafo | Mapeo relacional de grafos a cada Itemplan según su elemento PEP2. |
| Paso 04 | `loadPresupuestoMat()` | Materiales / POs | Actualización de saldos presupuestales para materiales en obras fijas. |
| Paso 05 | `getUpdatesExternos()` | Integraciones Externas | Sincronización de variables presupuestales y estados externos. |
| Paso 06 | `createOCSisegosByItemplanByListItemplan()` | Solicitudes OC SISEGO | Creación masiva de solicitudes de OC para obras integradas con SISEGO. |
| Paso 07 | `loadFunctionsAfterRefresh_2()` | Consolidado Final de Saldos | Cuadre final y cierre de la foto de compromisos presupuestales. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución del Motor Presupuestal
1. **Paso 1 (Disparo desde la Consola):** Tras culminar la ingesta SJ2, el operador pulsa el botón `#btnEjecutaPresupuesto` en la consola `/sapfiv2`.
2. **Paso 2 (Invocación AJAX POST a /upPFV2):** Se dispara la petición asíncrona hacia el método `execPresupuestoFuntions()`.
3. **Paso 3 (Ejecución Transaccional en Modelo):**
   - Se invoca `m_tranferencia_sap_fija_v2->execFunctionsCargaSap()`.
   - Se inicia la transacción `$this->db->trans_begin()`.
   - Se ejecuta el Paso 1: `SELECT loadFunctionsAfterRefresh()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 2: `SELECT getGrafos()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 3: `SELECT getGrafosByItemplanPep2()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 4: `SELECT loadPresupuestoMat()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 5: `SELECT getUpdatesExternos()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 6: `SELECT createOCSisegosByItemplanByListItemplan()`. Si falla, rollback y excepción.
   - Se ejecuta el Paso 7: `SELECT loadFunctionsAfterRefresh_2()`. Si falla, rollback y excepción.
   - Si todas las funciones retornan conforme (`trans_status() === TRUE`), se ejecuta `$this->db->trans_commit()`.
4. **Paso 4 (Registro en Bitácora de Transacciones):**
   - El controlador prepara el payload con `descripcion = 'Actualizo carga de SAP V2'` y la fecha/hora actual.
   - Invoca `$this->m_utils->insertarLOGTransWU($arrayInsertLogWU)` insertando el registro en `log_tranferencia_wu`.
5. **Paso 5 (Respuesta JSON y Notificación):**
   - Retorna `{error: 0, msj: null}` serializado en JSON.
   - El contenedor `#respuesta` presenta la notificación de éxito y registra la confirmación en el historial.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_DISPARO["Interacción del Operador"]
        A["Acceder a Consola /sapfiv2"] --> B{"¿Sesión activa y Permiso DB 279?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Hacer Clic en Ejecutar Presupuesto (#btnEjecutaPresupuesto)"]
    end

    subgraph BACKEND_ORQUESTA["Orquestación en Controlador"]
        D --> E["Transmitir POST /upPFV2 hacia execPresupuestoFuntions()"]
        E --> F["Registrar logInfo('Ejecutar presupuesto')"]
        F --> G["Invocar m_tranferencia_sap_fija_v2->execFunctionsCargaSap()"]
    end

    subgraph SQL_CHAIN["Cadena Atómica de Procedimientos Almacenados"]
        G --> H["Iniciar Transacción trans_begin()"]
        H --> I["Paso 1: loadFunctionsAfterRefresh()"]
        I --> J["Paso 2: getGrafos()"]
        J --> K["Paso 3: getGrafosByItemplanPep2()"]
        K --> L["Paso 4: loadPresupuestoMat()"]
        L --> M["Paso 5: getUpdatesExternos()"]
        M --> N["Paso 6: createOCSisegosByItemplanByListItemplan()"]
        N --> O["Paso 7: loadFunctionsAfterRefresh_2()"]
        O --> P{"¿Cadena de 7 Funciones Conforme?"}
    end

    subgraph CIERRE["Cierre y Auditoría"]
        P -- "Sí" --> Q["Ejecutar trans_commit()"]
        Q --> R["Insertar Log en log_tranferencia_wu ('Actualizo carga de SAP V2')"]
        R --> S["Retornar JSON error = 0, msj = Éxito"]
        P -- "No" --> T["Ejecutar trans_rollback()"]
        T --> U["Retornar JSON error = 1, msj = Error de Ejecución"]
        S --> V["Desplegar Confirmación Exitosa en #respuesta"]
        U --> W["Desplegar Alerta de Falla en #respuesta"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Soporte (ID: 101)
    participant UI as Consola Web (#btnEjecutaPresupuesto)
    participant Ctrl as C_tranferencia_sap_fija_v2 (execPresupuestoFuntions)
    participant Model as M_tranferencia_sap_fija_v2
    participant BD as Base de Datos MySQL (PlanObra)
    participant Utils as M_utils

    Operador->>UI: Pulsa #btnEjecutaPresupuesto
    UI->>Ctrl: POST /upPFV2 (execPresupuestoFuntions)
    activate Ctrl

    Ctrl->>Model: execFunctionsCargaSap()
    activate Model
    Model->>BD: trans_begin()
    Model->>BD: SELECT loadFunctionsAfterRefresh()
    Model->>BD: SELECT getGrafos()
    Model->>BD: SELECT getGrafosByItemplanPep2()
    Model->>BD: SELECT loadPresupuestoMat()
    Model->>BD: SELECT getUpdatesExternos()
    Model->>BD: SELECT createOCSisegosByItemplanByListItemplan()
    Model->>BD: SELECT loadFunctionsAfterRefresh_2()

    alt Secuencia 100% Exitosa
        BD-->>Model: trans_status() === TRUE
        Model->>BD: trans_commit()
        Model-->>Ctrl: Retorna {error: 0}
        deactivate Model
        Ctrl->>Utils: insertarLOGTransWU(descripcion='Actualizo carga de SAP V2')
        Utils->>BD: INSERT INTO log_tranferencia_wu
        Ctrl-->>UI: Retorna JSON Éxito
        UI-->>Operador: Notificación en #respuesta: Presupuesto ejecutado con éxito
    else Falla en Alguna Rutina
        BD-->>Model: trans_status() === FALSE
        activate Model
        Model->>BD: trans_rollback()
        Model-->>Ctrl: Retorna {error: 1, msj: 'Error en procedimiento...'}
        deactivate Model
        Ctrl-->>UI: Retorna JSON Error
        UI-->>Operador: Alerta en #respuesta: Error al ejecutar funciones presupuestales
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#btnEjecutaPresupuesto` | Botón Ejecutar Presupuesto | Botón de Acción (`onclick`) | Inicia la petición asíncrona hacia `/upPFV2` para ejecutar el recálculo presupuestal masivo. |
| `#modalDetalleCarga` | Modal de Información | Ventana Modal Bootstrap | Despliega el resumen descriptivo y estado de las cargas realizadas. |
| `#respuesta` | Panel de Notificación | Contenedor Alerta HTML | Despliega el mensaje de confirmación o alerta de error retornado por el backend. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 279) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Error en loadFunctionsAfterRefresh** | `MSG-FIJ-UPPF-001` | Error en `loadFunctionsAfterRefresh()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error loadFunctionsAfterRefresh()" |
| **Error en getGrafos** | `MSG-FIJ-UPPF-002` | Error en `getGrafos()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error getGrafos()" |
| **Error en getGrafosByItemplanPep2** | `MSG-FIJ-UPPF-003` | Error en `getGrafosByItemplanPep2()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error getGrafosByItemplanPep2()" |
| **Error en loadPresupuestoMat** | `MSG-FIJ-UPPF-004` | Error en `loadPresupuestoMat()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error loadPresupuestoMat()" |
| **Error en getUpdatesExternos** | `MSG-FIJ-UPPF-005` | Error en `getUpdatesExternos()` | Procedimientos DB / TI | Ejecución de trans_rollback() | "Error getUpdatesExternos()" |
| **Error en createOCSisegos** | `MSG-FIJ-UPPF-006` | Error en `createOCSisegosByItemplan...()`| Procedimientos DB / TI | Ejecución de trans_rollback() | "Error createOCSisegosByItemplanByListItemplan()" |
| **Error en loadFunctionsAfterRefresh_2** | `MSG-FIJ-UPPF-007` | Error en `loadFunctionsAfterRefresh_2()`| Procedimientos DB / TI | Ejecución de trans_rollback() | "Error loadFunctionsAfterRefresh_2()" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda ejecución exitosa del motor presupuestal debe registrar un asiento en la tabla `log_tranferencia_wu` con la glosa `"Actualizo carga de SAP V2"`, fecha/hora del sistema y usuario ejecutor.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede disparar la ejecución del motor presupuestal sin contar con credenciales válidas y perfil autorizado bajo el Permiso DB `279`.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP, Grafos y Solicitudes SISEGO):** La consolidación presupuestal debe sincronizar de forma atómica y secuencial los saldos de materiales (`loadPresupuestoMat`), vincular los grafos por PEP2 (`getGrafosByItemplanPep2`) y generar automáticamente las solicitudes de OC correspondientes a las obras de SISEGO (`createOCSisegosByItemplanByListItemplan`), garantizando el cuadre íntegro de compromisos entre PlanObra y SAP.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consolidación Transaccional Presupuestal y Grafos SAP (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al operador de soporte y analista de gestión presupuestal un mecanismo atómico para ejecutar la cadena de 7 procedimientos almacenados de base de datos pos-ingesta SAP, recalculando saldos, asociando grafos a PEP2 y generando solicitudes de OC para SISEGO.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `279`.
  - Ingesta de las fases SJ1 y SJ2 concluida previamente en base de datos.
* **Lógica de Decisión y Reglas de Negocio:**
  - Iniciar transacción ACID.
  - Ejecutar en estricto orden los 7 procedimientos almacenados.
  - Si todas las funciones retornan éxito, ejecutar `trans_commit()`, insertar la bitácora en `log_tranferencia_wu` y retornar `{error: 0}`.
  - Si alguna función falla, ejecutar `trans_rollback()` y retornar `{error: 1}` informando el procedimiento causante del error.
* **Resultado y Efecto de Negocio:**
  - Saldos de materiales, grafos presupuestales y solicitudes de OC de SISEGO totalmente regularizados y consolidados.
* 📌 *Traza Legacy de Verificación:* Método `execPresupuestoFuntions()` en `C_tranferencia_sap_fija_v2.php`, y método `execFunctionsCargaSap()` en `m_tranferencia_sap_fija_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las rutinas consolidadas en este flujo alimentan directamente la generación de Órdenes de Compra para contratas de SISEGO, la liberación automática de expedientes CAPEX/OPEX y la validación de saldos para despachos de materiales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el operador cuenta con sesión activa y la ingesta previa de datos SAP se encuentra finalizada,  
  *cuando* presiona `#btnEjecutaPresupuesto`,  
  *entonces* el sistema ejecuta las 7 funciones almacenadas en una transacción ACID, realiza el `trans_commit()`, registra el evento en `log_tranferencia_wu` y despliega la confirmación exitosa en `#respuesta`.

* **Escenario de Excepción (Fallo en Procedimiento Almacenado):**  
  *Dado que* una de las funciones almacenadas (ej. `getGrafos()`) detecta inconsistencias en los datos contables,  
  *cuando* se ejecuta `/upPFV2`,  
  *entonces* el sistema realiza el `trans_rollback()`, aborta la cadena sin comprometer los datos y despliega la alerta correspondiente en `#respuesta`.
