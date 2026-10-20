---
flow_id: "FL-FIJ-RT-REPORTECV"
name: "Flujo Oficial de Cuadro Mando Despliegue CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 173
route: "/reporteCV"
controller: "controllers/cf_reportes_v/C_reporte_crecimiento_vertical.php"
view: "vf_reportes_v/v_reporte_crecimiento_vertical.php"
model: "mf_extractor/m_extractor.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-056"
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

# Flujo Oficial de Cuadro Mando Despliegue CV

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTECV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_crecimiento_vertical.php`  
> **Permiso ID:** `173` | **Ruta:** `/reporteCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Cuadro Mando Despliegue CV** (`/reporteCV`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_reportes_v/C_reporte_crecimiento_vertical.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/reporteCV` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/reporteCV)** | **A / R** | C | I | **C** (Valida Permiso 173) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_reportes_v/C_reporte_crecimiento_vertical.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_reportes_v/v_reporte_crecimiento_vertical.php) |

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
    start_node["🟢 Inicio: Acceso a Cuadro Mando CV (/reporteCV - Permiso 173)"] --> act_init["Cargar Filtros de Navegación y Cuadro Consolidado (makeHTLMTablaReporte)"]
    
    act_init --> act_sql["Consultar Datos e Historial de Negocio getReporteCV en Base de Datos Repositorio"]
    act_sql --> act_aggr["Agrupar Itemplans por EECC, Jefatura y 5 Fases Operativas"]
    act_aggr --> act_render["Desplegar Grilla #data-table con Fila de Totales"]
    
    act_render --> gw_click{"❓ ¿Usuario hace click en recuento de obras?"}
    gw_click -- "click Conteo en Celda" --> act_modal["click Consultar Detalle de Itemplanes por Arreglo"]
    act_modal --> end_modal["🔴 Modal de Lista de Itemplans Desplegado"]
    gw_click -- "Visualización General" --> end_view["🔴 Cuadro de Mando Ejecutivo Presentado"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_reportes_v/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_reportes_v/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_extractor/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /reporteCV e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_reportes_v/C_reporte_crecimiento_vertical.php` y modelo `mf_extractor/m_extractor.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/reporteCV)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/reporteCV`  
> **ID Permiso DB:** `173` (`Cuadro Mando Despliegue CV`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_reporte_crecimiento_vertical.php` (`application/controllers/cf_reportes_v/`)  
> **Vista Física UI:** `v_reporte_crecimiento_vertical.php` (`application/views/vf_reportes_v/`)  
> **Modelo SQL Backend:** `m_extractor.php` (`application/models/mf_extractor/`)  
> **Tablas DB Involucradas:** `planobra`, `subproyecto`, `central`, `empresacolab`, `proyecto`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Dashboard ejecutivo y consola de control gerencial para el seguimiento consolidado de obras de Crecimiento Vertical (CV). Agrupa y contabiliza la cantidad de Itemplans activos por Empresa Colaboradora (EECC) y Jefatura a lo largo de las 5 fases del ciclo de vida del cableado MDU (`Pdte. Acceso`, `Diseño`, `En Obra`, `Ejecutado`, `Cancelado`).

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Gerentes de Operaciones**, **Jefes de Despliegue Fija** y **Supervisores Integratel**. Cuenta con:
- **Barra de Filtros:** Dropdowns de `Subproyecto`, `Jefatura`, `Empresa Colaboradora` y `Fase`.
- **Grilla Consolidada DataTables (`#data-table`):** Muestra el resumen por EECC y Jefatura con totales acumulados y enlaces interactivos para obtener la lista de Itemplans de cada celda.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Cuadro Mando CV (/reporteCV - Permiso 173)"] --> act_init["Cargar Filtros de Navegación y Cuadro Consolidado (makeHTLMTablaReporte)"]
    
    act_init --> act_sql["Consultar Datos e Historial de Negocio getReporteCV en m_extractor.php"]
    act_sql --> act_aggr["Agrupar Itemplans por EECC, Jefatura y 5 Fases Operativas"]
    act_aggr --> act_render["Desplegar Grilla #data-table con Fila de Totales"]
    
    act_render --> gw_click{"❓ ¿Usuario hace click en recuento de obras?"}
    gw_click -- "click Conteo en Celda" --> act_modal["click Consultar Detalle de Itemplanes por Arreglo"]
    act_modal --> end_modal["🔴 Modal de Lista de Itemplans Desplegado"]
    gw_click -- "Visualización General" --> end_view["🔴 Cuadro de Mando Ejecutivo Presentado"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tablaReporte`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Lógica y Significado de Negocio |
|:---:|---|---|---|
| 1 | `EE. CC.` | `empresaColabDesc_pre_reg` | Empresa Colaboradora asignada al predio. |
| 2 | `JEFATURA` | `jefatura_pre_reg` | Jefatura zonal de la obra. |
| 3 | `Pdte. Acceso` | `cant_ip_pre_reg` | Conteo de Itemplans en estado Pre-Registro/Pdte Acceso (Estado 8). Enlace azul `getDetalleItemPlans(this)`. |
| 4 | `Diseno` | `cant_ip_diseno` | Conteo de Itemplans en fase de Diseño (Estados 2 y 3). Enlace azul `getDetalleItemPlans(this)`. |
| 5 | `En Obra` | `cant_ip_obra` | Conteo de Itemplans en fase de Construcción/Obra (Estados 9, 21, 22 y 23). Enlace azul. |
| 6 | `Ejecutado` | `cant_ip_ter` | Conteo de Itemplans en estado Terminado/Ejecutado (Estado 4). Enlace azul. |
| 7 | `Cancelado` | `cant_ip_cance` | Conteo de Itemplans Cancelados/Truncos (Estado 6). Enlace azul. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `173` (`Cuadro Mando Despliegue CV`).
- **ID Permiso Padre:** `233` (`ID_PERMISO_PADRE_NUEVO_MODELO_CRECIMIENTO_VERTICAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 173, 2);`

### 9.4.2 Consulta SQL (`m_extractor.php` -> `getReporteCV`)
Agrupa Itemplans de `proyecto = 21` mediante subconsultas por estado utilizando `GROUP_CONCAT(po.itemplan)`:
```sql
Consultar Registros tb1.jefatura AS jefatura_pre_reg, tb1.empresaColabDesc AS empresaColabDesc_pre_reg,
       tb1.cant_ip AS cant_ip_pre_reg, tb1.string_ip AS string_ip_pre_reg,
       tb2.cant_ip AS cant_ip_diseno, tb2.string_ip AS string_ip_diseno,
       tb3.cant_ip AS cant_ip_obra, tb3.string_ip AS string_ip_obra,
       tb4.cant_ip AS cant_ip_ter, tb4.string_ip AS string_ip_ter,
       tb5.cant_ip AS cant_ip_cance, tb5.string_ip AS string_ip_cance
  FROM ( Consultar Registros c.jefatura, ec.idEmpresaColab, ec.empresaColabDesc, COUNT(po.itemplan) AS cant_ip, GROUP_CONCAT(po.itemplan) AS string_ip
           FROM planobra po, subproyecto sp, central c, empresacolab ec, proyecto p
          WHERE po.idSubProyecto = sp.idSubProyecto AND po.idCentral = c.idCentral AND idEstadoPlan = 8 AND p.idProyecto = 21 ... ) tb1 ...
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `173`, Padre `233`).
- `RN-REP-001`: Consolidación Multidireccional por Jefatura y Contrata.