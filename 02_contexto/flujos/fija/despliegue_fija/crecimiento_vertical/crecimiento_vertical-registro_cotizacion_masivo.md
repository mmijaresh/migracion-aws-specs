---
flow_id: "FL-FIJ-RT-REGCOTIZACIONESCVMASIVO"
name: "Flujo Oficial de Registro Masivo Cotizaciones CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 448
route: "/CV/Cotizaciones/masivo"
controller: "controllers/cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php"
view: "vf_crecimiento_vertical/v_registro_itemplan_cotizacion_cv_masivo.php"
model: "mf_cotizacion/Modelo de Cotización PO"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-061"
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

# Flujo Oficial de Registro Masivo Cotizaciones CV

> **Identificador del Flujo:** `FL-FIJ-RT-REGCOTIZACIONESCVMASIVO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php`  
> **Permiso ID:** `448` | **Ruta:** `/CV/Cotizaciones/masivo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Registro Masivo Cotizaciones CV** (`/CV/Cotizaciones/masivo`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/CV/Cotizaciones/masivo` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/CV/Cotizaciones/masivo)** | **A / R** | C | I | **C** (Valida Permiso 448) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_registro_itemplan_cotizacion_cv_masivo.php) |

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
    start_node["🟢 Inicio: Acceso a Carga Masiva Cotizaciones CV (/CV/Cotizaciones/masivo - Permiso 448)"] --> act_form["Cargar Formulario Consola de Interfaz de Usuario"]
    
    act_form --> act_up["📤 Adjuntar Excel de Cotizaciones Masivas CV"]
    act_up --> act_val["click Botón [Validar Itemplans] (validarItemplanCotizacionMasiva)"]
    
    act_val --> gw_valid{"❓ ¿Todos los Itemplans son Válidos?"}
    
    gw_valid -- "Con Inconsistencias" --> act_err["Resaltar Filas Observadas en Grilla"]
    act_err --> end_err["🔴 Carga Detenida por Errores de Validación"]
    
    gw_valid -- "100% Válidos" --> act_save["click Botón [Registrar Cotizaciones]"]
    act_save --> act_sql["Insertar en cotizacion_analisis_opex y Actualizar Estado"]
    act_sql --> end_ok["🔴 Cotizaciones Masivas CV Inyectadas"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_crecimiento_vertical/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_crecimiento_vertical/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_cotizacion/Modelo de Cotización PO)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /CV/Cotizaciones/masivo e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_registro_itemplan_cv_masivo.php` y modelo `mf_cotizacion/Modelo de Cotización PO` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/CV/Cotizaciones/masivo)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/CV/Cotizaciones/masivo`  
> **ID Permiso DB:** `448` (`REGISTRO MASIVO COTIZACIONES CV`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_registro_itemplan_cv_masivo.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Método Backend Target:** `registrarCotizacionesCvMasivo()`  
> **Vista Física UI:** `v_registro_itemplan_cotizacion_cv_masivo.php` (`application/views/vf_crecimiento_vertical/`)  
> **Modelo SQL Backend:** `Modelo de Cotización PO` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `planobra`, `cotizacion_analisis_opex`, `itemplan_estacion_partida_ba`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Módulo de carga e inyección masiva de cotizaciones OPEX/CAPEX baremadas para obras de Crecimiento Vertical (CV). Permite adjuntar plantillas masivas de cotización con partidas de verticalización y montos preliminares, ejecutando una pre-validación de Itemplans (`validarItemplanCotizacionMasiva`) antes del registro definitivo.

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Gestores de Cotización**, **Analistas Integratel** y **Supervisores EECC**. La pantalla integra:
- **Formulario de Carga:** Input File Excel (`.xls, .xlsx`) para cotizaciones masivas.
- **Acciones de Validación:** Botón `Validar Itemplans` (`validarItemplanCotizacionMasiva`) que comprueba el estado actual y existencia de las obras en base de datos.
- **Grilla de Pre-Visualización:** Renderiza la tabla de cotizaciones con importes, partidas y banderas de inconsistencia.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Carga Masiva Cotizaciones CV (/CV/Cotizaciones/masivo - Permiso 448)"] --> act_form["Cargar Formulario v_registro_itemplan_cotizacion_cv_masivo.php"]
    
    act_form --> act_up["📤 Adjuntar Excel de Cotizaciones Masivas CV"]
    act_up --> act_val["click Botón [Validar Itemplans] (validarItemplanCotizacionMasiva)"]
    
    act_val --> gw_valid{"❓ ¿Todos los Itemplans son Válidos?"}
    
    gw_valid -- "Con Inconsistencias" --> act_err["Resaltar Filas Observadas en Grilla"]
    act_err --> end_err["🔴 Carga Detenida por Errores de Validación"]
    
    gw_valid -- "100% Válidos" --> act_save["click Botón [Registrar Cotizaciones]"]
    act_save --> act_sql["Insertar en cotizacion_analisis_opex y Actualizar Estado"]
    act_sql --> end_ok["🔴 Cotizaciones Masivas CV Inyectadas"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Formulario de Carga de Cotizaciones

| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Significado y Lógica de Negocio |
|---|---|---|---|
| `#fileExcelCotizacion` | Input File (`.xls, .xlsx`) | `Archivo Cotizaciones SAP/Baremo` | Adjunta la plantilla masiva de cotización de partidas. |
| Botón Validar | Botón Action | `Validar Itemplans` | Invoca `validarItemplanCotizacionMasiva()` via Servicio Backend para auditar obras. |
| Botón Registrar | Botón Action | `Registrar Cotizaciones` | Procesa e inyecta los montos de cotización en base de datos. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `448` (`REGISTRO MASIVO COTIZACIONES CV`).
- **ID Permiso Padre:** `233` (`ID_PERMISO_PADRE_NUEVO_MODELO_CRECIMIENTO_VERTICAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 448, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `448`, Padre `233`).
- `RN-FIJ-002`: Cotización y Baremación de Partidas de Planta Externa/Vertical.
- `RN-FIJ-016`: Inyección masiva de costos de cotización en obras CV.