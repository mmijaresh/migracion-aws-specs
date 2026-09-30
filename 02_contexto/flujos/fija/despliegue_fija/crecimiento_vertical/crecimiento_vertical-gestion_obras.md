---
flow_id: "FL-FIJ-RT-GETPLANIFICACIONADMIN"
name: "Flujo Oficial de Gestionar Planificación CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 274
route: "/getPlanificacionAdmin"
controller: "controllers/cf_planificacion/C_plan_admin.php"
view: "vf_planificacion/v_plan_admin.php"
model: "mf_planificacion/m_plan_admin.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-058"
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
---

# Flujo Oficial de Gestionar Planificación CV

> **Identificador del Flujo:** `FL-FIJ-RT-GETPLANIFICACIONADMIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_planificacion/C_plan_admin.php`  
> **Permiso ID:** `274` | **Ruta:** `/getPlanificacionAdmin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Gestionar Planificación CV** (`/getPlanificacionAdmin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_planificacion/C_plan_admin.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/getPlanificacionAdmin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getPlanificacionAdmin)** | **A / R** | C | I | **C** (Valida Permiso 274) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_planificacion/C_plan_admin.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_planificacion/v_plan_admin.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Gestionar Planificación (/getPlanificacionAdmin - Permiso 274)"] --> act_init["Cargar Filtros de Planificación (Consola de Interfaz de Usuario)"]
    
    act_init --> act_select["Seleccionar Plan en Dropdown #cmbPlan"]
    act_select --> act_ajax["click Filtrar (getObrasPlanificacion via Servicio Backend)"]
    act_ajax --> act_sql["Ejecutar getObrasByPlan en Base de Datos Repositorio"]
    act_sql --> act_render["Desplegar Grilla #data-table con 8 columnas"]
    
    act_render --> gw_action{"❓ ¿Usuario hace click en Ver/Editar Obra?"}
    gw_action -- "Seleccionar Acción en Pantalla (zmdi-eye)" --> act_edit["Navegar a editCV2?item=ITEMPLAN"]
    act_edit --> end_edit["🔴 Redirección a Consola de Edición CV Negocio II"]
    gw_action -- "Consulta de Plan" --> end_view["🔴 Obras del Plan Auditadas"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_planificacion/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_planificacion/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_planificacion/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /getPlanificacionAdmin e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_planificacion/C_plan_admin.php` y modelo `mf_planificacion/m_plan_admin.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/getPlanificacionAdmin)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/getPlanificacionAdmin`  
> **ID Permiso DB:** `274` (`PQT REGISTRO INDIVIDUAL OBRA`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_plan_admin.php` (`application/controllers/cf_planificacion/`)  
> **Vista Física UI:** `v_plan_admin.php` (`application/views/vf_planificacion/`)  
> **Modelo SQL Backend:** `m_plan_admin.php` (`application/models/mf_planificacion/`)  
> **Tablas DB Involucradas:** `subproyecto_fases_cant_item_planificacion`, `planobra`, `empresacolab`, `subproyecto`, `planobra_detalle_cv`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Módulo de administración y gobernanza de planes de planificación masiva de obras de Crecimiento Vertical (CV). Asocia lotes de Itemplans a planes pre-aprobados por fase y subproyecto, permitiendo auditar el código de solicitud OC, número de Orden de Compra SAP ERP y la situación operativa de abrelatas/porcentaje (`SI`/`NO` según `planobra_detalle_cv`).

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Planificadores de Red Fija** y **Supervisores de Inversiones TDP**. Cuenta con:
- **Barra de Filtros:** Dropdowns Select de `Plan de Planificación` (`#cmbPlan`), `Mes` (`#cmbMes`), `Subproyecto` (`#cmbSubProyecto`) y `Fase` (`#cmbFase`).
- **Grilla DataTables (`#data-table`):** Renderiza el listado `$tablaItemsPlani` con 8 columnas y botón de enlace directo a la edición del predio.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Gestionar Planificación (/getPlanificacionAdmin - Permiso 274)"] --> act_init["Cargar Filtros de Planificación (v_plan_admin.php)"]
    
    act_init --> act_select["Seleccionar Plan en Dropdown #cmbPlan"]
    act_select --> act_ajax["click Filtrar (getObrasPlanificacion via Servicio Backend)"]
    act_ajax --> act_sql["Ejecutar getObrasByPlan en m_plan_admin.php"]
    act_sql --> act_render["Desplegar Grilla #data-table con 8 columnas"]
    
    act_render --> gw_action{"❓ ¿Usuario hace click en Ver/Editar Obra?"}
    gw_action -- "click Icono Ojo (zmdi-eye)" --> act_edit["Navegar a editCV2?item=ITEMPLAN"]
    act_edit --> end_edit["🔴 Redirección a Consola de Edición CV Negocio II"]
    gw_action -- "Consulta de Plan" --> end_view["🔴 Obras del Plan Auditadas"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tablaItemsPlani`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Lógica y Significado de Negocio |
|:---:|---|---|---|
| 1 | `ACCIÓN` | `$btnEyesVertical` | Icono `zmdi-eye` con enlace `editCV2?item=ITEMPLAN` para gestionar el predio. |
| 2 | `NOMPRE PLAN` | `nombre_plan` | Nombre comercial del plan de planificación asignado. |
| 3 | `ITEMPLAN` | `itemplan` | Código único de la obra CV. |
| 4 | `SUBPROYECTO` | `subProyectoDesc` | Subproyecto o tecnología asociada. |
| 5 | `EECC` | `empresaColabDesc` | Empresa Colaboradora / Contratista asignada. |
| 6 | `COD. SOLICITUD` | `solicitud_oc` | Código de solicitud de Orden de Compra en SAP ERP. |
| 7 | `ORDEN COMPRA` | `orden_compra` | Número de Orden de Compra (OC) emtida por SAP. |
| 8 | `ABRE PUERTA/PORCENTAJE` | `situacion` | Retorna `SI` (si `cv.estado_aprob = 1` en `planobra_detalle_cv`) o `NO`. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `274` (`PQT REGISTRO INDIVIDUAL OBRA`).
- **ID Permiso Padre:** `233` (`ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 274, 2);`

### 9.4.2 Consulta SQL (`m_plan_admin.php` -> `getObrasByPlan`)
Consulta los Itemplans asignados a un plan determinado (`s.id_plan = ?`):
```sql
Consultar Registros s.nombre_plan, po.itemplan, s.cantidad, s.idSubProyecto, e.empresaColabDesc, su.subProyectoDesc,
       po.solicitud_oc, po.orden_compra,
       (Consultar Registros CASE WHEN cv.estado_aprob = 1 THEN 'SI' ELSE 'NO' END 
          FROM planobra_detalle_cv cv WHERE cv.itemplan = po.itemplan) AS situacion
  FROM subproyecto_fases_cant_item_planificacion s, planobra po, empresacolab e, subproyecto su
 WHERE s.id_plan = po.id_plan AND su.idSubProyecto = po.idSubProyecto AND po.idSubProyecto = s.idSubProyecto
   AND e.idEmpresaColab = po.idEmpresaColab AND s.id_plan = ?
GROUP BY po.id_plan, po.itemplan;
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `274`, Padre `233`).
- `RN-FIJ-027`: Control de Planificación y Asignación por Fase.