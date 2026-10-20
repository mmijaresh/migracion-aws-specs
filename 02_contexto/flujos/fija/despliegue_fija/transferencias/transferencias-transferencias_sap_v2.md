---
flow_id: "FL-FIJ-RT-TRANSFERENCIAS_TRANSFERENCIAS_SAP_V2"
name: "Flujo Oficial de Transferencias SAP V2 y Carga de Presupuesto"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/transferenciastransferenciassapv2"
controller: "controllers/cf_tranferencias/C_transferencia_siom.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# Flujo Oficial de Transferencias SAP V2 y Carga de Presupuesto

> **Identificador del Flujo:** `FL-FIJ-RT-TRANSFERENCIAS_TRANSFERENCIAS_SAP_V2`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_tranferencias/C_transferencia_siom.php`  
> **Permiso ID:** `100` | **Ruta:** `/transferenciastransferenciassapv2`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Transferencias SAP V2 y Carga de Presupuesto** (`/transferenciastransferenciassapv2`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_tranferencias/C_transferencia_siom.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/transferenciastransferenciassapv2` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/transferenciastransferenciassapv2)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_tranferencias/C_transferencia_siom.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Gestión de Presupuesto y Transferencia SAP V2"] --> acc_vista["🖥️ Acceso a Consola de Transferencias /sapfiv2"]
    acc_vista --> val_permiso{"¿Usuario Autorizado con Permisos RBAC?"}
    
    val_permiso -- "No" --> err_auth["🔴 Redireccionar a Inicio de Sesión / Login"]
    val_permiso -- "Sí" --> sel_modo["📋 Seleccionar Modalidad de Ejecución"]
    
    sel_modo -- "Ingesta de Archivo TXT SAP" --> upload_file["📤 Seleccionar y Cargar Archivo Plano SJ1 (.txt 17 Columnas)"]
    sel_modo -- "Solo Recálculo Dashboard" --> exec_engine["⚙️ Ejecutar Motor de Presupuestos y Recálculo de Grafos"]
    
    upload_file --> val_txt{"¿Archivo Cumple Estructura de 17 Columnas?"}
    val_txt -- "No" --> err_format["❌ Mostrar Mensaje: Estructura Inválida de Archivo"]
    val_txt -- "Sí" --> parse_hierarchy["🧩 Reconstruir Jerarquía de 3 Niveles (Padre, Hijo, Elemento PEP)"]
    
    parse_hierarchy --> db_ingest["💾 Ingesta Masiva de Datos Normalizados SJ2 a Base de Datos"]
    db_ingest --> exec_engine
    
    exec_engine --> proc_sp1["1️⃣ Consolidar Tablas Temporales Post-Refresco SAP"]
    proc_sp1 --> proc_sp2["2️⃣ Extraer e Interpretar Grafos SAP por Proyectos"]
    proc_sp2 --> proc_sp3["3️⃣ Vincular Grafos y Elementos PEP2 por Itemplan"]
    proc_sp3 --> proc_sp4["4️⃣ Recalcular Saldo Presupuestal Disponible para Materiales y OC"]
    proc_sp4 --> proc_sp5["5️⃣ Sincronizar Variaciones de Montos Externos"]
    proc_sp5 --> proc_sp6["6️⃣ Generar Solicitudes de OC Automáticas para Proyectos SISEGO"]
    proc_sp6 --> proc_sp7["7️⃣ Cierre y Sincronización Final de Presupuestos"]
    
    proc_sp7 --> eval_quiebres{"¿Existen Solicitudes Encoladas por Quiebre Presupuestal?"}
    
    eval_quiebres -- "Sí (CAPEX / OPEX)" --> lib_auto["🤖 Ejecutar Algoritmo de Liberación Automática por Prioridad (Edición > Creación > Certificación)"]
    eval_quiebres -- "No" --> render_dash["📊 Actualizar Matriz de Evaluación PEP y Registros de Carga"]
    lib_auto --> render_dash
    
    render_dash --> end_ok["🔴 Fin: Carga de Presupuesto y Transferencia SAP Completada"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /transferenciastransferenciassapv2 e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_tranferencias/C_transferencia_siom.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

### Consultas SQL Específicas del Proceso:
```sql
-- Cadena de Ejecución Transaccional en Base de Datos (M_tranferencia_sap_fija_v2.php -> execFunctionsCargaSap)
1. Consultar Registros loadFunctionsAfterRefresh();
2. Consultar Registros getGrafos();
3. Consultar Registros getGrafosByItemplanPep2();
4. Consultar Registros loadPresupuestoMat();
5. Consultar Registros getUpdatesExternos();
6. Consultar Registros createOCSisegosByItemplanByListItemplan();
7. Consultar Registros loadFunctionsAfterRefresh_2();
```


---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/transferenciastransferenciassapv2)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-TRA-SAP-V2`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta de Acceso Web Principal:** `/sapfiv2`  
> **Controlador Backend:** `C_tranferencia_sap_fija_v2.php` (`application/controllers/cf_tranferencias/C_tranferencia_sap_fija_v2.php`)  
> **Vista Frontend:** `v_tranferencia_sap_fija_v2.php` (`application/views/vf_tranferencias/v_tranferencia_sap_fija_v2.php`)  
> **Modelo de Datos:** `M_tranferencia_sap_fija_v2.php` (`application/models/mf_tranferencias/M_tranferencia_sap_fija_v2.php`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado 1:1 contra código fuente en `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_tranferencias\C_tranferencia_sap_fija_v2.php`)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer el proceso digitalizado de ingesta, validación, normalización de estructura jerárquica y ejecución de la carga de presupuesto proveniente de SAP ERP (archivos planos `.txt` de 17 columnas tabuladas SJ1/SJ2). El módulo orquesta la actualización masiva de grafos y Elementos PEP, el recálculo de saldos presupuestales para materiales y órdenes de compra (OC), y la activación del algoritmo automatizado de liberación de quiebres por falta de presupuesto en solicitudes CAPEX y OPEX.

### 9.1.2 Alcance
Comprende la interfaz gerencial `/sapfiv2`, la recepción y validación de archivos planos de interfaz SAP, la reconstrucción jerárquica de 3 niveles (Padre, Hijo, Elemento PEP), la ejecución en transacción de 7 funciones almacenadas de presupuesto en base de datos, la atención automatizada de solicitudes en quiebre presupuestal, y la matriz de evaluación y trazabilidad de PEPs en tiempo real.

### 9.1.3 Entradas (Insumos de Entrada)
- **Archivo Plano SAP Fija (.txt / .csv):** Estructura fija de 17 columnas separadas por tabulaciones conteniendo los movimientos, PEPs, grafos y asignaciones presupuestales provenientes de SAP.
- **Sesión de Usuario y Permisos RBAC:** Token de usuario autenticado con permiso asignado para el módulo de transferencias (Permiso Hijo `#279` en Módulo Paquetizado).

### 9.1.4 Salidas (Entregables y Resultados)
- **Presupuestos y Saldos Actualizados:** Actualización del saldo disponible por PEP/CECO para materiales y mano de obra en PlanObra.
- **Liberación Automática de Quiebres:** Procesamiento de solicitudes de creación, edición y certificación de OC encoladas por falta de presupuesto.
- **Matriz de Evaluación PEP:** Reporte interactivo con el estado de actualización y fecha de registro de cada PEP en el sistema.
- **Log de Auditoría de Transferencias:** Registro histórico de cargas y transacciones escritas en `LOGTransWU`.

---
#### 9.9.2 Diagrama de Flujo del Proceso (Lenguaje Gerencial 100%)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Gestión de Presupuesto y Transferencia SAP V2"] --> acc_vista["🖥️ Acceso a Consola de Transferencias /sapfiv2"]
    acc_vista --> val_permiso{"¿Usuario Autorizado con Permisos RBAC?"}
    
    val_permiso -- "No" --> err_auth["🔴 Redireccionar a Inicio de Sesión / Login"]
    val_permiso -- "Sí" --> sel_modo["📋 Seleccionar Modalidad de Ejecución"]
    
    sel_modo -- "Ingesta de Archivo TXT SAP" --> upload_file["📤 Seleccionar y Cargar Archivo Plano SJ1 (.txt 17 Columnas)"]
    sel_modo -- "Solo Recálculo Dashboard" --> exec_engine["⚙️ Ejecutar Motor de Presupuestos y Recálculo de Grafos"]
    
    upload_file --> val_txt{"¿Archivo Cumple Estructura de 17 Columnas?"}
    val_txt -- "No" --> err_format["❌ Mostrar Mensaje: Estructura Inválida de Archivo"]
    val_txt -- "Sí" --> parse_hierarchy["🧩 Reconstruir Jerarquía de 3 Niveles (Padre, Hijo, Elemento PEP)"]
    
    parse_hierarchy --> db_ingest["💾 Ingesta Masiva de Datos Normalizados SJ2 a Base de Datos"]
    db_ingest --> exec_engine
    
    exec_engine --> proc_sp1["1️⃣ Consolidar Tablas Temporales Post-Refresco SAP"]
    proc_sp1 --> proc_sp2["2️⃣ Extraer e Interpretar Grafos SAP por Proyectos"]
    proc_sp2 --> proc_sp3["3️⃣ Vincular Grafos y Elementos PEP2 por Itemplan"]
    proc_sp3 --> proc_sp4["4️⃣ Recalcular Saldo Presupuestal Disponible para Materiales y OC"]
    proc_sp4 --> proc_sp5["5️⃣ Sincronizar Variaciones de Montos Externos"]
    proc_sp5 --> proc_sp6["6️⃣ Generar Solicitudes de OC Automáticas para Proyectos SISEGO"]
    proc_sp6 --> proc_sp7["7️⃣ Cierre y Sincronización Final de Presupuestos"]
    
    proc_sp7 --> eval_quiebres{"¿Existen Solicitudes Encoladas por Quiebre Presupuestal?"}
    
    eval_quiebres -- "Sí (CAPEX / OPEX)" --> lib_auto["🤖 Ejecutar Algoritmo de Liberación Automática por Prioridad (Edición > Creación > Certificación)"]
    eval_quiebres -- "No" --> render_dash["📊 Actualizar Matriz de Evaluación PEP y Registros de Carga"]
    lib_auto --> render_dash
    
    render_dash --> end_ok["🔴 Fin: Carga de Presupuesto y Transferencia SAP Completada"]
```

---
#### 9.9.3 Descripción Detallada del Proceso Paso a Paso

| Paso | Etapa del Proceso | Actor / Componente | Descripción Funcional y Regla Operativa |
|:---:|---|---|---|
| **1** | Autenticación y Carga de Matriz PEP | Sistema / Gestor | El usuario ingresa a `/sapfiv2`. El sistema verifica el permiso de árbol (#279) y consulta la tabla `tablaEvaluaPep` para mostrar en pantalla la lista de PEPs registrados con su respectivo estado. |
| **2** | Selección y Carga del Archivo SAP | Gestor de Presupuesto | El usuario adjunta un archivo plano `.txt` o `.csv`. Debe cumplir la regla estricta de 17 columnas tabuladas provenientes de la extracción SAP ERP. |
| **3** | Normalización Jerárquica | Backend (`readFileSapFija`) | El motor analiza la primera posición activa de cada fila. Reconstruye en memoria la estructura de árbol de 3 niveles asignando dinámicamente el Elemento Padre (Nivel 1), Elemento Hijo (Nivel 2) y Elementos hoja (Nivel 3). |
| **4** | Ingesta de Datos In-Memory | Backend (`uploadSj2`) | Los registros parseados y estructurados son insertados en las tablas temporales y maestras de transferencias SAP Fija. |
| **5** | Orquestación Transaccional SQL | Motor DB (`execFunctionsCargaSap`) | Ejecución encadenada en transacción segura de las 7 rutinas almacenadas de base de datos para refresco de presupuestos, sincronización de grafos y asignación de saldos por Itemplan. |
| **6** | Liberación Automática CAPEX/OPEX | Motor Automatizado | El sistema evalúa las solicitudes detenidas en quiebre de presupuesto. Prioriza en orden: 1) Edición de OC, 2) Creación de OC, 3) Certificación. Si la PEP posee saldo suficiente, la solicitud es liberada y procesada. |
| **7** | Registro de Auditoría y Trazabilidad | Sistema Auditor (`LOGTransWU`) | Se graba un registro inalterable en la bitácora de auditoría con la fecha, hora, usuario de ejecución y resumen de registros de presupuesto importados. |

---
#### 9.9.4 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Criterio de Aceptación |
|---|---|---|
| **RN-FIJ-030** | Validante de Formato Estructural SAP | El archivo ingresado debe ser obligatoriamente `.txt` o `.csv` y contener exactamente 17 campos separados por tabulaciones. En caso de inconsistencia, se aborta la carga notificando error. |
| **RN-FIJ-031** | Jerarquía de 3 Niveles SAP | La asignación presupuestal exige la herencia estricta de nodo Padre (Nivel 1) y nodo Hijo (Nivel 2) hacia las posiciones de nivel 3 (Grafos y Posiciones PEP). |
| **RN-FIJ-032** | Priorización de Liberación de Quiebres | La liberación de presupuesto para solicitudes detenidas prioriza: **Edición de Orden de Compra** > **Creación de Orden de Compra** > **Certificación de Orden de Compra**. |
| **RN-FIJ-033** | Cobertura Presupuestal CAPEX/OPEX | Ninguna orden de compra ni solicitud puede liberarse automáticamente si el monto requerido supera el saldo disponible real de la PEP (`montoPep < costoRequired`). |
| **RN-FIJ-034** | Registro Obligatorio de Auditoría | Toda ejecución exitosa o fallida del motor de presupuesto debe generar una entrada en `LOGTransWU` indicando la acción ejecutada y usuario responsable. |

---
#### 9.9.5 Especificación Técnica y Backend

### 9.5.1 Arquitectura de Componentes
- **Controlador PHP CodeIgniter:** `C_tranferencia_sap_fija_v2.php`
- **Modelo de Base de Datos:** `M_tranferencia_sap_fija_v2.php`
- **Vista HTML/JS:** `v_tranferencia_sap_fija_v2.php`
- **Modelos Complementarios:** `M_bandeja_presupuesto_oc_capex`, `M_bandeja_presupuesto_oc_opex`, `M_evaluar_sisego`

### 9.5.2 Endpoints y Métodos Servicio Backend Backend

| Método HTTP | Ruta / Función Backend | Descripción Técnica y Payload |
|---|---|---|
| `GET` | `/sapfiv2` (`index`) | Carga la vista principal `/v_tranferencia_sap_fija_v2` renderizando la tabla de PEPs evaluados y la consola de botones. |
| `POST` | `/sapfiv2/uploadSj1` | Recibe `userfile` (.txt). Valida 17 columnas y procesa la jerarquía mediante `readFileSapFija()`. |
| `POST` | `/sapfiv2/uploadSj2` | Ejecuta `loadDataImportSapFija()` escribiendo los datos estructurados en las tablas temporales de SAP. |
| `POST` | `/sapfiv2/execPresupuestoFuntions` | Llama a `execFunctionsCargaSap()` en el modelo, ejecutando la transacción SQL de 7 pasos. |
| `POST` | `/sapfiv2/getCapexSinPresupuestoAutomatico` | Ejecuta la simulación o liberación automática de solicitudes CAPEX sin presupuesto. |
| `POST` | `/sapfiv2/getOpexSinPresupuestoAutomatico` | Ejecuta la simulación o liberación automática de solicitudes OPEX sin presupuesto. |

### 9.5.3 Stored Procedures y Cadena Transaccional SQL

```sql
-- Cadena de Ejecución Transaccional en Base de Datos (M_tranferencia_sap_fija_v2.php -> execFunctionsCargaSap)
1. Consultar Registros loadFunctionsAfterRefresh();
2. Consultar Registros getGrafos();
3. Consultar Registros getGrafosByItemplanPep2();
4. Consultar Registros loadPresupuestoMat();
5. Consultar Registros getUpdatesExternos();
6. Consultar Registros createOCSisegosByItemplanByListItemplan();
7. Consultar Registros loadFunctionsAfterRefresh_2();
```

---
#### 9.9.6 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|:---:|:---:|:---:|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Documento inicial borrador. |
| `2.0.0` | 2026-09-26 | Especialista Docs-as-Code | **Reestructuración Completa 1:1:** Inspección exhaustiva de `C_tranferencia_sap_fija_v2.php`, `M_tranferencia_sap_fija_v2.php` y `v_tranferencia_sap_fija_v2.php`. Desglose detallado del motor de Carga de Presupuesto, parsing SJ1/SJ2 de 17 columnas, orquestación transaccional SQL y liberación automática CAPEX/OPEX. |