---
flow_id: "FL-FIJ-RT-GETREPORTEROBOT"
name: "Flujo Oficial de Reporte Robot Cotización"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 323
route: "/getReporteRobot"
controller: "controllers/cf_cotizacion/C_reporte_robot.php"
view: "vf_cotizacion/v_reporte_robot.php"
model: "mf_cotizacion/m_cotizacion_alcance_robot.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-041"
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

# Flujo Oficial de Reporte Robot Cotización

> **Identificador del Flujo:** `FL-FIJ-RT-GETREPORTEROBOT`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_reporte_robot.php`  
> **Permiso ID:** `323` | **Ruta:** `/getReporteRobot`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Reporte Robot Cotización** (`/getReporteRobot`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_cotizacion/C_reporte_robot.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/getReporteRobot` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getReporteRobot)** | **A / R** | C | I | **C** (Valida Permiso 323) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_cotizacion/C_reporte_robot.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Carga Visual de Interfaz UI** | I | I | I | **A / R** (Respuesta vf_cotizacion/v_reporte_robot.php) |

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
    start_node["🟢 Inicio: Acceso a Reporte Robot Cotización (/getReporteRobot - Permiso 323)"] --> act_init["Cargar Formulario Pantalla Principal de la Consola"]
    
    act_init --> act_up["📤 Adjuntar Excel de Solicitudes (Máx 500 filas)"]
    act_up --> act_submit["click Botón [Generar Cotizaciones Robot] (getDataCotizacion)"]
    
    act_submit --> gw_limit{"❓ ¿Cantidad de Filas > 500?"}
    
    gw_limit -- "Excede Límite" --> act_err["Lanzar Excepción: Cantidad excede lo permitido (500)"]
    act_err --> end_err["🔴 Carga Rechazada por Límite"]
    
    gw_limit -- "Válido (<= 500)" --> act_simu["Ejecutar Simulación con Base de Datos Repositorio"]
    act_simu --> act_render["Desplegar Reporte en Grilla #data-table"]
    act_render --> end_ok["🔴 Cotizaciones Robot Procesadas y Exportadas"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_cotizacion/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_cotizacion/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_cotizacion/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /getReporteRobot e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Estructurada / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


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


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_cotizacion/C_reporte_robot.php` y modelo `mf_cotizacion/m_cotizacion_alcance_robot.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/getReporteRobot)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/getReporteRobot`  
> **ID Permiso DB:** `323` (`REPORTE ROBOT COTIZACION`, Padre ID `230`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_reporte_robot.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_reporte_robot.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_cotizacion_alcance_robot.php` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `cotizacion_analisis`, `robot_cv`, `cto_ubicacion`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Módulo de procesamiento y reporte de simulación de alcance de Robot de Cotizaciones. Permite cargar lotes de solicitudes (clasificación, tipo cliente, tipo enlace, tendido externo, segmento y coordenadas geográficas) con un límite máximo de 500 filas por archivo Excel (`getDataCotizacion`), generando el informe de cotizaciones automatizadas.

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Analistas de Cotización**, **Supervisores de Ingeniería TDP** y **Planificadores**. La pantalla integra:
- **Formulario de Ingesta:** Input File Excel (`.xls, .xlsx`) con validación de límite de 500 filas.
- **Grilla DataTables (`#data-table`):** Muestra el reporte procesado `$tablaReporte` con los importes y rutas estimadas.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Robot Cotización (/getReporteRobot - Permiso 323)"] --> act_init["Cargar Formulario Vista de Pantalla"]
    
    act_init --> act_up["📤 Adjuntar Excel de Solicitudes (Máx 500 filas)"]
    act_up --> act_submit["click Botón [Generar Cotizaciones Robot] (getDataCotizacion)"]
    
    act_submit --> gw_limit{"❓ ¿Cantidad de Filas > 500?"}
    
    gw_limit -- "Excede Límite" --> act_err["Lanzar Excepción: Cantidad excede lo permitido (500)"]
    act_err --> end_err["🔴 Carga Rechazada por Límite"]
    
    gw_limit -- "Válido (<= 500)" --> act_simu["Ejecutar Simulación con Modelo de Datos"]
    act_simu --> act_render["Desplegar Reporte en Grilla #data-table"]
    act_render --> end_ok["🔴 Cotizaciones Robot Procesadas y Exportadas"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Formulario de Ingesta del Robot

| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Significado y Lógica de Negocio |
|---|---|---|---|
| `#file` | Input File (`.xls, .xlsx`) | `Archivo Cotizaciones Robot` | Adjunta la plantilla con clasificación, tipo cliente, tendido y coordenadas (máx. 500 filas). |
| Botón Procesar | Botón Action | `Generar Cotizaciones` | Procesa e invoca el motor de simulación de rutas. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `323` (`REPORTE ROBOT COTIZACION`).
- **ID Permiso Padre:** `230` (`ID_PERMISO_PADRE_COTIZACIONES`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 230, 323, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `323`, Padre `230`).
- `RN-FIJ-002`: Simulación Automática de Alcance y Cotización Robot.