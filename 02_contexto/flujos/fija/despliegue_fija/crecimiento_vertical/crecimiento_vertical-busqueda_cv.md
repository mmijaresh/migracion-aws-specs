---
flow_id: "FL-FIJ-RT-GETBUSQUEDACV"
name: "Flujo Oficial de Búsqueda CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 319
route: "/getBusquedaCv"
controller: "controllers/cf_crecimiento_vertical/C_busqueda_cv.php"
view: "vf_crecimiento_vertical/v_busqueda_cv.php"
model: "mf_utils/m_utils.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-054"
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

# Flujo Oficial de Búsqueda CV

> **Identificador del Flujo:** `FL-FIJ-RT-GETBUSQUEDACV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_busqueda_cv.php`  
> **Permiso ID:** `319` | **Ruta:** `/getBusquedaCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Búsqueda CV** (`/getBusquedaCv`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_busqueda_cv.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/getBusquedaCv` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getBusquedaCv)** | **A / R** | C | I | **C** (Valida Permiso 319) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_busqueda_cv.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_busqueda_cv.php) |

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
    start_node["🟢 Inicio: Acceso a Búsqueda CV (/getBusquedaCv - Permiso 319)"] --> gw_pestana{"❓ Seleccionar Pestaña de Operación"}

    subgraph sub_registro ["Pestaña 1: REGISTRO (#tab_registro)"]
        act_down_reg["📥 Descargar Plantilla modelo_busqueda_cv.xlsx"]
        act_up_reg["📤 Adjuntar Excel (.xls / .xlsx) en #fileExcelKit"]
        act_reg_submit["click Botón [Registrar] (import_form -> getBusquedaItemsCV)"]
        act_progress_reg["⏳ Visualizar Widget PieChart 0% a 100% (#valuePieTab2)"]
        act_table_reg["📋 Desplegar Grilla #data-table (#tbRobotCv)"]
    end

    subgraph sub_indiv ["Pestaña 2: BÚSQUEDA INDIVIDUAL (#tab_busqueda)"]
        act_input_code["⌨️ Ingresar Código de Búsqueda en #codigoBusqueda"]
        act_btn_indiv["click Botón [Buscar] (getDataBusquedaCodigo)"]
        act_table_indiv["📋 Desplegar Grilla #tb_busqueda (#contTablaBusqueda)"]
    end

    subgraph sub_masiva ["Pestaña 3: BÚSQUEDA MASIVA (#tab_busqueda_masiva)"]
        act_down_mas["📥 Descargar Plantilla modelo_codigo_masivo_cv.xlsx"]
        act_up_mas["📤 Adjuntar Excel (.xls / .xlsx) en #fileExcelMasivo"]
        act_mas_submit["click Botón [Buscar] (import_form_3 -> getDataBusquedaMasivaCodigo)"]
        act_progress_mas["⏳ Visualizar Widget PieChart 0% a 100% (#valuePieTab3)"]
        act_table_mas["📋 Desplegar Grilla #tbBusquedaMasiva (#contTablaBusquedaMasiva)"]
    end

    gw_pestana -->|Pestaña REGISTRO| act_down_reg
    act_down_reg --> act_up_reg
    act_up_reg --> act_reg_submit
    act_reg_submit --> act_progress_reg
    act_progress_reg --> act_table_reg
    act_table_reg --> end_reg["🔴 Registros Ingestados y Georreferenciados"]

    gw_pestana -->|Pestaña BÚSQUEDA INDIVIDUAL| act_input_code
    act_input_code --> act_btn_indiv
    act_btn_indiv --> act_table_indiv
    act_table_indiv --> end_indiv["🔴 Coincidencias de Itemplan Presentadas"]

    gw_pestana -->|Pestaña BÚSQUEDA MASIVA| act_down_mas
    act_down_mas --> act_up_mas
    act_up_mas --> act_mas_submit
    act_mas_submit --> act_progress_mas
    act_progress_mas --> act_table_mas
    act_table_mas --> end_mas["🔴 Cruce Masivo Procesado"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_crecimiento_vertical/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_crecimiento_vertical/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_utils/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /getBusquedaCv e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_busqueda_cv.php` y modelo `mf_utils/m_utils.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/getBusquedaCv)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/getBusquedaCv`  
> **ID Permiso DB:** `319` (`Búsqueda CV`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_busqueda_cv.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_busqueda_cv.php` (`application/views/vf_crecimiento_vertical/`)  
> **Modelo SQL Backend:** `m_utils.php` (`application/models/mf_utils/`)  
> **Tablas DB Involucradas:** `busqueda_cv`, `planobra`, `subproyecto`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente 1:1 en controlador, vista HTML/PHP, modelos con consultas SQL y permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Módulo operativo de investigación de factibilidad, cruce de datos geográficos y registro/búsqueda de códigos de búsqueda para Crecimiento Vertical (CV). Permite a los analistas de operaciones y gestores de campo:
1. **Registro Masivo por Excel:** Ingestar lotes de solicitudes/edificaciones mediante plantillas Excel (`modelo_busqueda_cv.xlsx`) asociando variables de demanda (canales, supervisor, gestor, contacto TDP, tipo proyecto, código y nombre de edificio, departamentos, georreferenciación latitud/longitud).
2. **Búsqueda Individual:** Consultar en tiempo real el cruce de un `Código de Búsqueda` contra los Itemplans y comerciantes registrados en un radio geográfico de proximidad (fórmula Haversine $\le 100\text{ m}$).
3. **Búsqueda Masiva:** Procesar un archivo Excel con múltiples códigos de búsqueda (`modelo_codigo_masivo_cv.xlsx`) para obtener en lote las coincidencias con Itemplans, estados, distancias y direcciones.

### 9.1.2 Alcance y Pestañas de Interfaz UI
Aplica a **Gestores Integratel**, **Supervisores de Campo** y **Analistas de Red Fija**. La pantalla se compone de 3 pestañas principales:
- `REGISTRO` (`#tab_registro`): Ingesta masiva de predios/edificaciones mediante Excel (`#fileExcelKit`).
- `BÚSQUEDA INDIVIDUAL` (`#tab_busqueda`): Consulta puntual por código (`#codigoBusqueda`).
- `BÚSQUEDA MASIVA` (`#tab_busqueda_masiva`): Carga masiva de códigos mediante Excel (`#fileExcelMasivo`).

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Búsqueda CV (/getBusquedaCv - Permiso 319)"] --> gw_pestana{"❓ Seleccionar Pestaña de Operación"}

    subgraph sub_registro ["Pestaña 1: REGISTRO (#tab_registro)"]
        act_down_reg["📥 Descargar Plantilla modelo_busqueda_cv.xlsx"]
        act_up_reg["📤 Adjuntar Excel (.xls / .xlsx) en #fileExcelKit"]
        act_reg_submit["click Botón [Registrar] (import_form -> getBusquedaItemsCV)"]
        act_progress_reg["⏳ Visualizar Widget PieChart 0% a 100% (#valuePieTab2)"]
        act_table_reg["📋 Desplegar Grilla #data-table (#tbRobotCv)"]
    end

    subgraph sub_indiv ["Pestaña 2: BÚSQUEDA INDIVIDUAL (#tab_busqueda)"]
        act_input_code["⌨️ Ingresar Código de Búsqueda en #codigoBusqueda"]
        act_btn_indiv["click Botón [Buscar] (getDataBusquedaCodigo)"]
        act_table_indiv["📋 Desplegar Grilla #tb_busqueda (#contTablaBusqueda)"]
    end

    subgraph sub_masiva ["Pestaña 3: BÚSQUEDA MASIVA (#tab_busqueda_masiva)"]
        act_down_mas["📥 Descargar Plantilla modelo_codigo_masivo_cv.xlsx"]
        act_up_mas["📤 Adjuntar Excel (.xls / .xlsx) en #fileExcelMasivo"]
        act_mas_submit["click Botón [Buscar] (import_form_3 -> getDataBusquedaMasivaCodigo)"]
        act_progress_mas["⏳ Visualizar Widget PieChart 0% a 100% (#valuePieTab3)"]
        act_table_mas["📋 Desplegar Grilla #tbBusquedaMasiva (#contTablaBusquedaMasiva)"]
    end

    gw_pestana -->|Pestaña REGISTRO| act_down_reg
    act_down_reg --> act_up_reg
    act_up_reg --> act_reg_submit
    act_reg_submit --> act_progress_reg
    act_progress_reg --> act_table_reg
    act_table_reg --> end_reg["🔴 Registros Ingestados y Georreferenciados"]

    gw_pestana -->|Pestaña BÚSQUEDA INDIVIDUAL| act_input_code
    act_input_code --> act_btn_indiv
    act_btn_indiv --> act_table_indiv
    act_table_indiv --> end_indiv["🔴 Coincidencias de Itemplan Presentadas"]

    gw_pestana -->|Pestaña BÚSQUEDA MASIVA| act_down_mas
    act_down_mas --> act_up_mas
    act_up_mas --> act_mas_submit
    act_mas_submit --> act_progress_mas
    act_progress_mas --> act_table_mas
    act_table_mas --> end_mas["🔴 Cruce Masivo Procesado"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Estructura de Pestañas y Componentes UI

| Elemento / Selector UI | Tipo de Componente | Ubicación / Pestaña | Acción / Función Backend | Regla de Negocio Vinculada |
|---|---|---|---|---|
| `#tab_registro` | Tab Nav | Pestaña 1 | Muestra formulario de Registro Masivo | Ingesta masiva de predios |
| `#fileExcelKit` | Input File (`.xls, .xlsx`) | Pestaña 1 | Adjunta archivo de estructura `modelo_busqueda_cv.xlsx` | Límite máx. 40 MB por archivo |
| `button[value="Aceptar"]` | Botón | Pestaña 1 | Invoca `getBusquedaItemsCV` por Servicio Backend | Parsea 27 columnas por fila Excel |
| `#valuePieTab2` | EasyPieChart Widget | Pestaña 1 | Refleja porcentaje de avance (0% a 100%) | Feedback dinámico de carga |
| `#contTablaRobotCv` | Grilla DataTables (`#data-table`) | Pestaña 1 | Muestra la tabla `$tbRobotCv` | Renderiza los predios ingestados |
| `#tab_busqueda` | Tab Nav | Pestaña 2 | Muestra formulario Búsqueda Individual | Consulta por código puntual |
| `#codigoBusqueda` | Input Text | Pestaña 2 | Recibe el código de búsqueda | Validación de parámetro |
| `button[onclick="getDataBusquedaCodigo()"]` | Botón | Pestaña 2 | Invoca `getDataBusquedaCodigo` | Cruce con `getItemplansByCodigoBusqueda` |
| `#tab_busqueda_masiva` | Tab Nav | Pestaña 3 | Muestra formulario Búsqueda Masiva | Consulta masiva por lote de códigos |
| `#fileExcelMasivo` | Input File (`.xls, .xlsx`) | Pestaña 3 | Adjunta archivo `modelo_codigo_masivo_cv.xlsx` | Carga masiva de códigos |
| `#valuePieTab3` | EasyPieChart Widget | Pestaña 3 | Refleja porcentaje de avance (0% a 100%) | Feedback dinámico de carga |
| `#tbBusquedaMasiva` | Grilla DataTables | Pestaña 3 | Renderiza `$tablaBuscaMasiva` | Cruce multi-código con Itemplans |


### 9.3.2 Grillas de Resultados y Columnas de Negocio

#### 3.2.1 Grilla Pestaña 1: Registro de Búsqueda (`#data-table` / `$tbRobotCv`)
*Representa la estructura renderizada tras la ingesta de predios:*

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Significado y Regla de Negocio |
|:---:|---|---|---|
| 1 | `NRO` | `$cont` | Contador secuencial de registro. |
| 2 | `CODIGO BUSQ.` | `codigo` | Código único de búsqueda generado por `getCodigoBusquedaCv()`. |
| 3 | `CANALES` | `canales` | Canal de venta o solicitud (B2B, Residencial, etc.). |
| 4 | `NOM. SUPERVISOR` | `nombre_supervisor` | Nombre del supervisor asignado. |
| 5 | `NOM. GESTOR DNI` | `nombre_gestor_dni` | Identificación DNI del gestor comercial. |
| 6 | `CONTACTO TDP` | `contacto_tdp` | Contacto corporativo TDP / Telefónica. |
| 7 | `COD. EDIFICIO` | `codigo_edificio` | Código identificador del inmueble/predio. |
| 8 | `NOM. EDIFICIO` | `nombre_edificio` | Nombre o denominación comercial del predio. |
| 9 | `LATITUD` | `latitud` | Latitud WGS84 (sin fórmulas en Excel). |
| 10 | `LONGITUD` | `longitud` | Longitud WGS84 (sin fórmulas en Excel). |
| 11 | `DIRECCIÓN` | `direccion` | Dirección física del inmueble. |

#### 3.2.2 Grilla Pestaña 2 & 3: Resultado de Coincidencias (`#tb_busqueda` / `#tbBusquedaMasiva`)
*Representa el cruce de un Código de Búsqueda contra los Itemplans y comerciantes de la zona:*

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Significado de Negocio |
|:---:|---|---|---|
| 1 | `NRO` | `$cont` | Correlativo de fila. |
| 2 | `CODIGO BUSQ.` | `codigoBusq` | Código de búsqueda consultado. |
| 3 | `ITEMPLAN` | `itemplan` | Código de obra Itemplan coincidente en la zona. |
| 4 | `ESTADO` | `estadoPlanDesc` | Estado actual del Itemplan (ej. EN OBRA, TERMINADO). |
| 5 | `FECHA PRELIQUIDACIÓN` | `fechaPreLiquidacion` | Fecha registrada de pre-liquidación. |
| 6 | `DISTANCIA` | `distancia` | Distancia métrica entre la coordenada del predio y el Itemplan. |
| 7 | `TIPO PROY.` | `tipo_sub` | Subproyecto o tecnología (FTTH / HFC / CV). |
| 8 | `SITUACIÓN` | `estado` | Estado/Situación operativa del punto de presencia. |
| 9 | `LATITUD ITEM` | `latitudIte` | Coordenada Latitud del Itemplan. |
| 10 | `LONGITUD ITEM` | `longitudIte` | Coordenada Longitud del Itemplan. |
| 11 | `LONGITUD COMERCIANTE` | `longitudComerciante` | Longitud georreferenciada del comerciante B2B. |
| 12 | `LATITUD COMERCIANTE` | `latitudComerciante` | Latitud georreferenciada del comerciante B2B. |
| 13 | `DIRECCIÓN CV` | `direccion_cv` | Dirección registrada en Crecimiento Vertical. |
| 14 | `DIRECCIÓN COMERCIANTE` | `direccion` | Dirección física registrada del comerciante. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Verificación de Permisos DB e Identificadores de Árbol
- **ID Permiso Hijo:** `319` (`Búsqueda CV`).
- **ID Permiso Padre:** `233` (`NUEVO MODELO CRECIMIENTO VERTICAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:**  
  `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 319, 2);`

### 9.4.2 Inspección Físico-Lógica de Consultas SQL (`m_utils.php`)

#### 4.2.1 Generación de Código Correlativo (`getCodigoBusquedaCv`)
Genera la secuencia dinámica de código `CV-YYYY-MM-XXXXXXX` sobre la tabla `busqueda_cv`:
```sql
Consultar Registros CONCAT('CV-', ANIO_CREATE_ITEMPLAN, '-',
              CASE WHEN LENGTH(MONTH(Fecha y Hora Actual)) = 1 THEN CONCAT('0', MONTH(Fecha y Hora Actual)) ELSE MONTH(Fecha y Hora Actual) END,
              CASE WHEN max(codigo)+1 < 10 THEN CONCAT('-', FLOOR(100 + RAND() * 899), '00', max(codigo)+1)
                   ... ELSE CONCAT('-', FLOOR(100000 + RAND() * 899999)+1) END) as codigo
  FROM busqueda_cv;
```

#### 4.2.2 Inserción de Datos de Predio (`insertBusquedaCv`)
Realiza la inserción directa en la tabla `busqueda_cv`:
`$this->db->insert('busqueda_cv', $dataBusqueda);`

#### 4.2.3 Cálculo de Distancia Geográfica Haversine (`getItemplansByCodigoBusqueda`)
Calcula la proximidad en metros entre las coordenadas del predio y los Itemplans en la tabla `planobra` (filtrando `idProyecto = 21` y excluyendo estados cancelados/anulados `1, 8, 6, 10, 22, 18, 4`):
```sql
Consultar Registros itemplan,
       CASE WHEN ROUND(distancia,0) <= 20 AND idEstadoPlan IN (2,3,19,20) THEN 'EDIFICIO EN CONSTRUCION'
            WHEN ROUND(distancia,0) <= 20 THEN 'EDIFICIO IMPLEMENTADO'
            WHEN ROUND(distancia,0) > 20 AND ROUND(distancia,0) <= 100 AND idEstadoPlan IN (2,3,19,20) THEN 'POSIBLE EDIFICIO EN CONSTRUCCION'
            WHEN ROUND(distancia,0) > 20 AND ROUND(distancia,0) <= 100 THEN 'POSIBLE EDIFICIO IMPLEMENTADO'
            ELSE NULL END estado,
       ROUND(distancia,0) as distancia, latitud, longitud
FROM (
    Consultar Registros itemplan, (atan2(sqrt(a), b))*6371000 as distancia, latitud, longitud
    FROM (
        Consultar Registros itemplan,
               pow(cos(latTo) * sin(lonDelta), 2) + pow(cos(latFrom) * sin(latTo) - sin(latFrom) * cos(latTo) * cos(lonDelta), 2) a,
               sin(latFrom) * sin(latTo) + cos(latFrom) * cos(latTo) * cos(lonDelta) b, latitud, longitud
        FROM ( ... FROM planobra po JOIN subproyecto s ON po.idSubProyecto = s.idSubProyecto WHERE s.idProyecto = 21 ) t
    ) tt HAVING ROUND(distancia,0) <= 100 ORDER BY distancia ASC
) ttt;
```

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `319`, Permiso Padre `233`).
- `RN-FIJ-035`: Geocercado WGS84 y fórmula trigonométrica Haversine ($\le 100\text{ m}$) para determinar edificios existentes o en construcción.