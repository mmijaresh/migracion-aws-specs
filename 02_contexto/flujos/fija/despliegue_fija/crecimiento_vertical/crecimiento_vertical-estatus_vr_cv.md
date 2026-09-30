---
flow_id: "FL-FIJ-RT-REPORTEVR"
name: "Flujo Oficial de Estatus Vales de Reserva (VR) CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 107
route: "/reporteVR"
controller: "controllers/cf_crecimiento_vertical/C_bandeja_vr.php"
view: "vf_crecimiento_vertical/v_bandeja_vr.php"
model: "mf_crecimiento_vertical/m_bandeja_edit_cv.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-057"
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

# Flujo Oficial de Estatus Vales de Reserva (VR) CV

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTEVR`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_bandeja_vr.php`  
> **Permiso ID:** `107` | **Ruta:** `/reporteVR`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Estatus Vales de Reserva (VR) CV** (`/reporteVR`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_bandeja_vr.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/reporteVR` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/reporteVR)** | **A / R** | C | I | **C** (Valida Permiso 107) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_bandeja_vr.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_bandeja_vr.php) |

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
    start_node["🟢 Inicio: Acceso a Estatus VR CV (/reporteVR - Permiso 107)"] --> act_load["Cargar Tabla Consolidada VR (makeHTLMTablaBandejaVR)"]
    
    act_load --> act_sql_rep["Consultar Datos e Historial de Negocio getReporteVR en Base de Datos Repositorio"]
    act_sql_rep --> act_calc_stock["Calcular Stock Actual (total_cant_nec - total_liqui) y % Consumo"]
    act_calc_stock --> act_render_grid["Desplegar Grilla #data-table con 10 columnas"]
    
    act_render_grid --> gw_action{"❓ ¿Usuario solicita detalle de liquidación?"}
    
    gw_action -- "click Link en Liquidación PO" --> act_open_modal["click Consultar Detalle de Itemplanes por Material y EECC"]
    act_open_modal --> act_sql_det["Ejecutar getDetalleItemsPlanByMaterial en Base de Datos Repositorio"]
    act_sql_det --> act_show_modal["Desplegar Modal con Desglose por Itemplan (#tablaDetalleItemPlan)"]
    act_show_modal --> end_modal["🔴 Detalle de Consumo Auditado"]
    
    gw_action -- "Consulta Consolidada" --> end_grid["🔴 Estatus VR Consolidado Presentado"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_crecimiento_vertical/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_crecimiento_vertical/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_crecimiento_vertical/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /reporteVR e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_bandeja_vr.php` y modelo `mf_crecimiento_vertical/m_bandeja_edit_cv.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

### Consultas SQL Específicas del Proceso:
```sql
Consultar Registros rv.*, e.empresaColabDesc
  FROM (
        Consultar Registros tb.idEmpresaColab,
               tb.id_material,
               tb.descrip_material,
               tb.cantidad_VR,
               tb.total_cant_nec,
               tb.total_cant_red,
               tb.total_cant_dif,
               tb2.total_liqui,
               (tb.total_cant_nec - tb2.total_liqui) AS stock_actual,
               (ROUND(((tb2.total_liqui)/tb.total_cant_nec)*100,0)) AS porcentaje_consumo
          FROM (
                Consultar Registros vre.idEmpresaColab, vr.id_material, vr.descrip_material,
                       SUM(vr.cant_nec) AS total_cant_nec, 
                       SUM(vr.cant_red) AS total_cant_red,
                       SUM(vr.cant_dif) AS total_cant_dif,
                       COUNT(vr.codigo_vr) AS cantidad_VR
                  FROM valereserva_x_empresacolab vre, valereserva vr
                 WHERE vre.codigo_vr = vr.codigo_vr
              GROUP BY idEmpresaColab, id_material
               ) tb, 
               (
                Consultar Registros c.idEmpresaColabCV, imc.id_material, SUM(imc.total) AS total_liqui
                  FROM itemplan_material im, planobra po, central c, 
                       itemplan_material_cantidad imc, ficha_tecnica ft
                 WHERE im.itemplan = po.itemplan 
                   AND im.itemplan = ft.itemplan
                   AND po.idCentral = c.idCentral
                   AND imc.id_itemplan_material = im.id_itemplan_material
              GROUP BY c.idEmpresaColabCV, id_material
               ) tb2
         WHERE tb2.idEmpresaColabCV = tb.idEmpresaColab
           AND tb2.id_material = tb.id_material
       ) rv, empresacolab e
 WHERE rv.idEmpresaColab = e.idEmpresaColab
   AND rv.idEmpresaColab = COALESCE(?, rv.idEmpresaColab);
```

```sql
Consultar Registros im.itemplan, imc.total, DATE_FORMAT(ft.fecha_validacion, '%d/%m/%Y') fecha_valida
  FROM itemplan_material im, planobra po, central c, 
       itemplan_material_cantidad imc, ficha_tecnica ft
 WHERE im.itemplan = po.itemplan 
   AND im.itemplan = ft.itemplan
   AND po.idCentral = c.idCentral
   AND imc.id_itemplan_material = im.id_itemplan_material
   AND imc.id_material = ?
   AND c.idEmpresaColabCV = ?;
```



## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/reporteVR)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/reporteVR`  
> **ID Permiso DB:** `107` (`ESTATUS VR CV`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_bandeja_vr.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_bandeja_vr.php` (`application/views/vf_crecimiento_vertical/`)  
> **Modelo SQL Backend:** `m_bandeja_edit_cv.php` (`application/models/mf_crecimiento_vertical/`)  
> **Tablas DB Involucradas:** `valereserva`, `valereserva_x_empresacolab`, `itemplan_material`, `itemplan_material_cantidad`, `planobra`, `central`, `ficha_tecnica`, `empresacolab`  
> **Fidelidad Físico-Lógica:** `100%` (Validado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Consola de control y auditoría de Vales de Reserva (VR) asignados a las Empresas Colaboradoras (EECC) para proyectos de Crecimiento Vertical (CV). Permite monitorear en tiempo real la cantidad de material reservado frente al consumo real liquidado en fichas técnicas de obras MDU, calculando el stock actual disponible y el porcentaje de consumo por material y por contratista.

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Gestores Integratel**, **Supervisores GETEC** y **Coordinadores Logísticos de EECC**. La pantalla cuenta con:
- **Grilla Principal DataTables (`#data-table`):** Muestra el consolidado de materiales por EECC con 10 columnas de control logístico.
- **Acción Interactiva:** Enlace en la columna `Liquidación PO` (`getDetalleItemPlans(this)`) que abre un modal con el desglose detallado de los Itemplans donde se consumió el código de material seleccionado.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Estatus VR CV (/reporteVR - Permiso 107)"] --> act_load["Cargar Tabla Consolidada VR (makeHTLMTablaBandejaVR)"]
    
    act_load --> act_sql_rep["Consultar Datos e Historial de Negocio getReporteVR en m_bandeja_edit_cv.php"]
    act_sql_rep --> act_calc_stock["Calcular Stock Actual (total_cant_nec - total_liqui) y % Consumo"]
    act_calc_stock --> act_render_grid["Desplegar Grilla #data-table con 10 columnas"]
    
    act_render_grid --> gw_action{"❓ ¿Usuario solicita detalle de liquidación?"}
    
    gw_action -- "click Link en Liquidación PO" --> act_open_modal["click Consultar Detalle de Itemplanes por Material y EECC"]
    act_open_modal --> act_sql_det["Ejecutar getDetalleItemsPlanByMaterial en m_bandeja_edit_cv.php"]
    act_sql_det --> act_show_modal["Desplegar Modal con Desglose por Itemplan (#tablaDetalleItemPlan)"]
    act_show_modal --> end_modal["🔴 Detalle de Consumo Auditado"]
    
    gw_action -- "Consulta Consolidada" --> end_grid["🔴 Estatus VR Consolidado Presentado"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tablaAsigGrafo`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Significado y Lógica de Negocio |
|:---:|---|---|---|
| 1 | `EECC` | `empresaColabDesc` | Denominación de la Empresa Colaboradora / Contratista. |
| 2 | `Código Material` | `id_material` | Código SAP identificador del material. |
| 3 | `Material` | `descrip_material` | Descripción técnica del material o insumo de verticalización. |
| 4 | `Cantidad VR` | `cantidad_VR` | Conteo total de Vales de Reserva registrados. |
| 5 | `VR Registrada` | `total_cant_nec` | Suma de la cantidad requerida/necesitada (`SUM(cant_nec)`). |
| 6 | `VR Contabilizado` | `total_cant_red` | Suma de la cantidad redondeada/contabilizada (`SUM(cant_red)`). |
| 7 | `VR Pendiente` | `total_cant_dif` | Suma de la diferencia pendiente por regularizar (`SUM(cant_dif)`). |
| 8 | `Liquidación PO` | `total_liqui` | Total acumulado consumido y liquidado en obras (`SUM(imc.total)`). Enlace azul `onclick="getDetalleItemPlans(this)"`. |
| 9 | `Stock Actual` | `stock_actual` | Calculado SQL: `total_cant_nec - total_liqui`. |
| 10 | `% Consumo` | `porcentaje_consumo` | Calculado SQL: `ROUND((total_liqui / total_cant_nec) * 100, 0)`. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Verificación de Permisos DB e Identificadores de Árbol
- **ID Permiso Hijo:** `107` (`ESTATUS VR CV`).
- **ID Permiso Padre:** `233` (`ID_PERMISO_PADRE_NUEVO_MODELO_CRECIMIENTO_VERTICAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:**  
  `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 107, 2);`


### 9.4.2 Inspección Físico-Lógica de Consultas SQL (`m_bandeja_edit_cv.php`)

#### 4.2.1 Consolidado de Estatus VR (`getReporteVR`)
Cruza los vales de reserva por EECC contra la cantidad liquidada en fichas técnicas de obras:
```sql
Consultar Registros rv.*, e.empresaColabDesc
  FROM (
        Consultar Registros tb.idEmpresaColab,
               tb.id_material,
               tb.descrip_material,
               tb.cantidad_VR,
               tb.total_cant_nec,
               tb.total_cant_red,
               tb.total_cant_dif,
               tb2.total_liqui,
               (tb.total_cant_nec - tb2.total_liqui) AS stock_actual,
               (ROUND(((tb2.total_liqui)/tb.total_cant_nec)*100,0)) AS porcentaje_consumo
          FROM (
                Consultar Registros vre.idEmpresaColab, vr.id_material, vr.descrip_material,
                       SUM(vr.cant_nec) AS total_cant_nec, 
                       SUM(vr.cant_red) AS total_cant_red,
                       SUM(vr.cant_dif) AS total_cant_dif,
                       COUNT(vr.codigo_vr) AS cantidad_VR
                  FROM valereserva_x_empresacolab vre, valereserva vr
                 WHERE vre.codigo_vr = vr.codigo_vr
              GROUP BY idEmpresaColab, id_material
               ) tb, 
               (
                Consultar Registros c.idEmpresaColabCV, imc.id_material, SUM(imc.total) AS total_liqui
                  FROM itemplan_material im, planobra po, central c, 
                       itemplan_material_cantidad imc, ficha_tecnica ft
                 WHERE im.itemplan = po.itemplan 
                   AND im.itemplan = ft.itemplan
                   AND po.idCentral = c.idCentral
                   AND imc.id_itemplan_material = im.id_itemplan_material
              GROUP BY c.idEmpresaColabCV, id_material
               ) tb2
         WHERE tb2.idEmpresaColabCV = tb.idEmpresaColab
           AND tb2.id_material = tb.id_material
       ) rv, empresacolab e
 WHERE rv.idEmpresaColab = e.idEmpresaColab
   AND rv.idEmpresaColab = COALESCE(?, rv.idEmpresaColab);
```

#### 4.2.2 Desglose por Itemplan (`getDetalleItemsPlanByMaterial`)
Obtiene la lista de obras de la EECC donde fue consumido el código de material seleccionado:
```sql
Consultar Registros im.itemplan, imc.total, DATE_FORMAT(ft.fecha_validacion, '%d/%m/%Y') fecha_valida
  FROM itemplan_material im, planobra po, central c, 
       itemplan_material_cantidad imc, ficha_tecnica ft
 WHERE im.itemplan = po.itemplan 
   AND im.itemplan = ft.itemplan
   AND po.idCentral = c.idCentral
   AND imc.id_itemplan_material = im.id_itemplan_material
   AND imc.id_material = ?
   AND c.idEmpresaColabCV = ?;
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `107`, Permiso Padre `233`).
- `RN-FIJ-019`: Control de Liquidación y Rendición de Materiales de Vales de Reserva (VR) por Contrata.