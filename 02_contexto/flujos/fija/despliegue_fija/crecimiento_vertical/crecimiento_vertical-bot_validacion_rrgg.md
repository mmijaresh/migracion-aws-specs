---
flow_id: "FL-FIJ-RT-GETVALIDACIONREGGRAFCV"
name: "Flujo Oficial de Bandeja de Validación de Registros Gráficos CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 374
route: "/getValidacionRegGrafCv"
controller: "controllers/cf_crecimiento_vertical/C_validacion_reg_graf_cv.php"
view: "vf_crecimiento_vertical/v_validacion_reg_graf_cv.php"
model: "mf_crecimiento_vertical/m_registro_grafico_cv.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-053"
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

# Flujo Oficial de Bandeja de Validación de Registros Gráficos CV

> **Identificador del Flujo:** `FL-FIJ-RT-GETVALIDACIONREGGRAFCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_validacion_reg_graf_cv.php`  
> **Permiso ID:** `374` | **Ruta:** `/getValidacionRegGrafCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Validación de Registros Gráficos CV** (`/getValidacionRegGrafCv`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_validacion_reg_graf_cv.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/getValidacionRegGrafCv` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getValidacionRegGrafCv)** | **A / R** | C | I | **C** (Valida Permiso 374) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_validacion_reg_graf_cv.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_validacion_reg_graf_cv.php) |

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
    start_node["🟢 Inicio: Acceso a Bandeja Validacion Reg. Gráficos (/getValidacionRegGrafCv - Permiso 374)"] --> act_init["Cargar Bandeja y Filtrar Obras (getTablaValidacion)"]
    
    act_init --> act_sql_list["Consultar Datos e Historial de Negocio (getDataValidacion en Base de Datos Repositorio)"]
    act_sql_list --> act_eval_check["Ejecutar Evaluación de Consistencia (countValidaCheck por Itemplan)"]
    
    act_eval_check --> gw_eval{"❓ ¿countValidaCheck == 0?<br>(Metrados PO vs OT SIROPE PKP)"}
    
    gw_eval -- "Igual a 0 (0 Discrepancias)" --> act_conforme["🏷️ SITUACION: CONFORME<br>Habilitar Icono Validación Check (validarRegGraficoCv)"]
    gw_eval -- "Mayor a 0 (Discrepancia Detectada)" --> act_no_conforme["🏷️ SITUACION: NO CONFORME<br>Bloquear Check y Habilitar Icono Detalle (banValRGGCV)"]
    
    act_conforme --> act_click_val["Seleccionar Acción en Pantalla-Check (validarRegGraficoCv)"]
    act_click_val --> act_update_db["Actualizar planobra (Estado Aprobado, fecha, id_usuario)"]
    act_update_db --> end_val["🔴 Registro Gráfico Validado (Estado REG GRAF: ATENDIDO)"]
    
    act_no_conforme --> act_click_detail["Seleccionar Acción en Pantalla (Abrir banValRGGCV en pestaña nueva)"]
    act_click_detail --> end_obs["🔴 Obra Observada por Inconsistencia Gráfica"]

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

    U->>FE: 1. Navega a /getValidacionRegGrafCv e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_validacion_reg_graf_cv.php` y modelo `mf_crecimiento_vertical/m_registro_grafico_cv.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/getValidacionRegGrafCv)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/getValidacionRegGrafCv`  
> **ID Permiso DB:** `374` (`BOT VALIDACION REG GRAFICO CV`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_validacion_reg_graf_cv.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_validacion_reg_graf_cv.php` (`application/views/vf_crecimiento_vertical/`)  
> **Modelo SQL Backend:** `m_registro_grafico_cv.php` (`application/models/mf_crecimiento_vertical/`)  
> **Tablas DB Involucradas:** `planobra`, `subproyecto`, `estadoplan`, `planobra_po`, `planobra_po_detalle`, `ot_info_pkp`, `materiales_fija_sap`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente 1:1 en controlador, vista HTML/PHP, modelo SQL y permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Consola de auditoría de consistencia y validación gráfica entre los metrados registrados en Órdenes de Trabajo (OT SIROPE / PKP) y las Planillas de Orden (PO) de materiales/mano de obra para Itemplans de Crecimiento Vertical (CV). Ejecuta un algoritmo de verificación automática para determinar si la obra tiene **SITUACION CONFORME** (0 discrepancias entre metrados y cableado SIROPE) o **NO CONFORME** (existen diferencias en tramos de cable).

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Gestores de Ingeniería**, **Supervisores de Obra TDP** y **Auditores de Red Fija**. La pantalla se compone de:
- **Barra de Filtros:** Input text `Itemplan` (`#txtItemplan`), Dropdown `Estado OT` (`#cmbEstadoOt` poblado dinámicamente) y botón `Buscar` (`filtrarItemRegCv()`).
- **Grilla DataTables (`#data-table`):** Muestra el listado de Itemplans auditados con las columnas `ACCIONES` (iconos de detalle y validación), `ITEMPLAN`, `SUBPROYECTO`, `ESTADO OBRA`, `ESTADO OT`, `ESTADO REG GRAF.` y `SITUACION`.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Bandeja Validacion Reg. Gráficos (/getValidacionRegGrafCv - Permiso 374)"] --> act_init["Cargar Bandeja y Filtrar Obras (getTablaValidacion)"]
    
    act_init --> act_sql_list["Consultar Datos e Historial de Negocio (getDataValidacion en m_registro_grafico_cv.php)"]
    act_sql_list --> act_eval_check["Ejecutar Evaluación de Consistencia (countValidaCheck por Itemplan)"]
    
    act_eval_check --> gw_eval{"❓ ¿countValidaCheck == 0?<br>(Metrados PO vs OT SIROPE PKP)"}
    
    gw_eval -- "Igual a 0 (0 Discrepancias)" --> act_conforme["🏷️ SITUACION: CONFORME<br>Habilitar Icono Validación Check (validarRegGraficoCv)"]
    gw_eval -- "Mayor a 0 (Discrepancia Detectada)" --> act_no_conforme["🏷️ SITUACION: NO CONFORME<br>Bloquear Check y Habilitar Icono Detalle (banValRGGCV)"]
    
    act_conforme --> act_click_val["click Icono Badge-Check (validarRegGraficoCv)"]
    act_click_val --> act_update_db["Actualizar planobra (flg_valida_reg_grafico_cv = 1, fecha, id_usuario)"]
    act_update_db --> end_val["🔴 Registro Gráfico Validado (Estado REG GRAF: ATENDIDO)"]
    
    act_no_conforme --> act_click_detail["click Icono Detalle (Abrir banValRGGCV en pestaña nueva)"]
    act_click_detail --> end_obs["🔴 Obra Observada por Inconsistencia Gráfica"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Filtros y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#txtItemplan` | Input Text | `Itemplan` | Permite filtrar por el código exacto de Itemplan (ej. `19-2120100066`). |
| `#cmbEstadoOt` | Dropdown Select | `Estado OT` | Filtra por el estado de OT SIROPE (`1 - Iniciada`, `3 - En construcción`, `8 - En proyecto`, etc.). |
| Botón Buscar | Botón Action | `Buscar` | Invoca `filtrarItemRegCv()` por Servicio Backend para renderizar la grilla `#data-table`. |


### 9.3.2 Grilla de Resultados (`#data-table` / `$tablaValidacion`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Lógica de Despliegue Visual y Significado de Negocio |
|:---:|---|---|---|
| 1 | `ACCIONES` | `$btnDetalle` + `$btnCheck` | Muestra icono `zmdi-assignment` (Detalle `banValRGGCV`) si `ult_estado_sirope == '4 - Con datos permanentes'`. Muestra icono `zmdi-badge-check` si `situacion == 'CONFORME'`. |
| 2 | `ITEMPLAN` | `itemplan` | Código único de la obra de Crecimiento Vertical. |
| 3 | `SUBPROYECTO` | `subproyectoDesc` | Subproyecto de verticalización (ej. `CRECIMIENTO VERTICAL RESIDENCIAL - BUCLE`). |
| 4 | `ESTADO OBRA` | `estadoPlanDesc` | Estado actual del Itemplan (ej. `Certificado`, `Terminado`, `En Obra`). |
| 5 | `ESTADO OT` | `ult_estado_sirope` | Estado del registro gráfico en SIROPE (ej. `1 - Iniciada`, `8 - En proyecto`). |
| 6 | `ESTADO REG GRAF.` | `estado_reg_grad` | Retorna `PENDIENTE` (si `flg_valida_reg_grafico_cv IS NULL`) o `ATENDIDO` (si es `1`). |
| 7 | `SITUACION` | `$situacion` | Retorna `CONFORME` (si `countValidaCheck == 0`) o `NO CONFORME` (si `countValidaCheck > 0`). |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Verificación de Permisos DB e Identificadores de Árbol
- **ID Permiso Hijo:** `374` (`BOT VALIDACION REG GRAFICO CV`).
- **ID Permiso Padre:** `233` (`NUEVO MODELO CRECIMIENTO VERTICAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:**  
  `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 374, 2);`


### 9.4.2 Inspección Físico-Lógica de Consultas SQL (`m_registro_grafico_cv.php`)

#### 4.2.1 Consulta de Listado de Validación (`getDataValidacion`)
Filtra Obras en estado final o avanzado (`idEstadoPlan IN (9,4,21,22,23)`), de proyectos Crecimiento Vertical (`s.idProyecto = 21`) paquetizados (`paquetizado_fg IN (1,2)`):
```sql
Consultar Registros po.itemplan,
       s.subproyectoDesc,
       e.estadoPlanDesc,
       po.ult_estado_sirope,
       CASE WHEN flg_valida_reg_grafico_cv IS NULL THEN 'PENDIENTE'
            WHEN flg_valida_reg_grafico_cv = 1 THEN 'ATENDIDO' END estado_reg_grad
  FROM planobra po,
       subproyecto s,
       estadoplan e
 WHERE po.idEstadoPlan IN (9,4,21,22,23)
   AND po.idSubProyecto NOT IN (693, 703, 707, 283, 702)
   AND po.idSubProyecto = s.idSubProyecto
   AND s.idProyecto = 21
   AND po.idEstadoPlan = e.idEstadoPlan
   AND po.itemplan = COALESCE(?, po.itemplan)
   AND po.paquetizado_fg IN (1,2);
```

#### 4.2.2 Algoritmo de Verificación de Consistencia (`countValidaCheck`)
Suma las diferencias entre los metrados finales de cable de la PO (`planobra_po_detalle`) y las órdenes técnicas de tramos en SIROPE (`ot_info_pkp`):
```sql
Consultar Registros SUM(count_valida) count_valida
  FROM (
        Consultar Registros tt.codigo,
               SUM(CASE WHEN COALESCE(tt.cant_final,0) <> COALESCE(tt.cant_fila_excel, 0) THEN 1 ELSE 0 END) as count_valida
          FROM (
                Consultar Registros po.itemplan, ot.*,
                       CASE WHEN idSubProyecto NOT IN (663,665,670,671) THEN ROUND(SUM(TRIM(REPLACE(SUBSTRING_INDEX(ctd_red,',',1), '.', ''))),0)
                            ELSE ROUND(SUM(ppd.cantidad_final), 0) END cant_final,
                       sum_tramo_cable cant_fila_excel
                  FROM planobra po, planobra_po ppo, planobra_po_detalle ppd, material ma
                  LEFT JOIN materiales_fija_sap mf ON ppo.vale_reserva = mf.reserva AND ppd.codigo_material = mf.material AND mf.cmv = '281'
                  LEFT JOIN ( Consultar Registros codigo_orden as codigo, codigo_estandar, ROUND(SUM(long_estimado_total), 0) sum_tramo_cable
                                FROM ot_info_pkp WHERE codigo_orden = (CONCAT(?,'FO')) ... )
               ) tt
       ) ttt;
```

#### 4.2.3 Confirmación de Validación de Registro Gráfico (`validarRegistroGrafCv`)
Actualiza el flag de aprobación en la tabla `planobra`:
```sql
Actualizar Registros planobra
   SET flg_valida_reg_grafico_cv = 1,
       fecha_valida_reg_grafico_cv = Fecha y Hora Actual,
       id_usuario_valida_reg_grafico_cv = ?
 WHERE itemplan = ?;
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `374`, Permiso Padre `233`).
- `RN-FIJ-010`: Hitos obligatorios de aprobación de diseño y registro gráfico.
- `RN-FIJ-019`: Punto de Control No. 2 de Liquidación (Consistencia 1:1 entre metrado PO y trazabilidad de tramos SIROPE PKP).