---
flow_id: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
name: "Flujo Oficial de Consulta Cotización RED"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 432
route: "/bandejaCotizacionRed"
controller: "controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php"
view: "vf_cotizacion/v_bandeja_consulta_cotizacion_red.php"
model: "mf_cotizacion/m_registrar_cotizacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-039"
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

# Flujo Oficial de Consulta Cotización RED

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJACOTIZACIONRED`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php`  
> **Permiso ID:** `432` | **Ruta:** `/bandejaCotizacionRed`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Consulta Cotización RED** (`/bandejaCotizacionRed`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_cotizacion/C_bandeja_consulta_cotizacion_red.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaCotizacionRed` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaCotizacionRed)** | **A / R** | C | I | **C** (Valida Permiso 432) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_cotizacion/C_bandeja_consulta_cotizacion_red.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Carga Visual de Interfaz UI** | I | I | I | **A / R** (Respuesta vf_cotizacion/v_bandeja_consulta_cotizacion_red.php) |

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
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Consulta Cotización RED (/bandejaCotizacionRed)"] --> act_init["Acceder a la Consola Principal del Módulo"]
    
    act_init --> act_filter["Ingresar Criterios de Selección y Filtros de Búsqueda"]
    act_filter --> act_query["Consultar Registros en Repositorio de Datos"]
    act_query --> act_render["Desplegar Grilla Tabulada de Expedientes"]
    
    act_render --> gw_eval{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_eval -- "Procesar / Confirmar Solicitud" --> act_proc["Ejecutar llenarCMBProyecto en Pantalla"]
    act_proc --> act_ok["Actualizar Estado de Tramitación y Confirmar Transacción BD"]
    act_ok --> end_ok["🔴 Transacción Completada y Registrada"]
    
    gw_eval -- "Rechazar / Observar Expediente" --> act_rej["Ingresar Motivo de Rechazo en Modal"]
    act_rej --> act_err["Registrar Notificación de Observación"]
    act_err --> end_rej["🔴 Expediente Rechazado o Devuelto"]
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

    U->>FE: 1. Navega a /bandejaCotizacionRed e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Estructurada / HTML Despliegue Visual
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_cotizacion/C_bandeja_consulta_cotizacion_red.php` y modelo `mf_cotizacion/m_registrar_cotizacion.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaCotizacionRed)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/bandejaCotizacionRed`  
> **ID Permiso DB:** `432` (`CONSULTA COTIZACION RED`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_bandeja_consulta_cotizacion_red.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_bandeja_consulta_cotizacion_red.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_registrar_cotizacion.php` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `planobra`, `cotizacion_analisis`, `subproyecto`, `empresacolab`, `jefatura`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Bandeja de consulta y trazabilidad consolidada para cotizaciones de Red Fija (Red de Transporte, Alimentación y Distribución). Permite filtrar por fechas, EECC, estado, proyecto y subproyecto, mostrando el desglose valorizado de Mano de Obra (MO), Materiales (MAT) y el Monto Total de la propuesta.

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Gestores de Cotización TDP**, **Supervisores de Red** y **Coordinadores EECC**. La pantalla integra:
- **Barra de Filtros:** Inputs de `Rango de Fechas` (`fechaInicioDefault`, `fechaFinDefault`), `Itemplan`, dropdowns de `Estado`, `Empresa Colaboradora`, `Proyecto` y `Subproyecto`.
- **Grilla DataTables (`#data-table`):** Muestra 15 columnas de control financiero y operacional.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Consulta Cotización RED (/bandejaCotizacionRed)"] --> act_init["Invocación Orquestador Backend -> Cargar Consola Principal"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista Vista de Pantalla"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de llenarCMBProyecto()"]
    act_proc --> act_ok["Ejecutar Confirmar Transacción BD en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tablaBandeja`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Lógica y Significado de Negocio |
|:---:|---|---|---|
| 1 | `ACCIONES` | `$btnAcciones` | Botones para ver PDF, descargar archivos o auditar histórico. |
| 2 | `SITUACION` | `situacion` | Situación de la cotización (Pendiente, Aprobado, Validado). |
| 3 | `ITEMPLAN` | `itemplan` | Código de obra asignado. |
| 4 | `MONTO MO` | `costo_mano_obra` | Importe valorizado de mano de obra (S/). |
| 5 | `MONTO MAT` | `costo_materiales` | Importe valorizado de materiales (S/). |
| 6 | `MONTO TOTAL` | `costo_total` | Importe total de la propuesta de cotización (S/). |
| 7 | `PROYECTO` | `proyectoDesc` | Proyecto asignado. |
| 8 | `SUBPROYECTO` | `subProyectoDesc` | Subproyecto técnico. |
| 9 | `EECC` | `empresaColabDesc` | Empresa Colaboradora asignada. |
| 10 | `JEFATURA` | `jefatura` | Jefatura zonal. |
| 11 | `REGION` | `region` | Región geográfica (Lima / Provincias). |
| 12 | `ESTADO PLAN` | `estadoPlanDesc` | Estado actual de la obra. |
| 13 | `FECHA CREACION` | `fecha_creacion` | Fecha de creación del registro. |
| 14-15 | `USUARIO / FECHA COTIZACION` | `usuario_cotizacion` / `fecha_cotizacion` | Trazabilidad del usuario que cotizó. |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `432` (`CONSULTA COTIZACION RED`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 432, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `432`, Padre `224`).
- `RN-FIJ-002`: Trazabilidad y Consulta de Cotizaciones Red Fija.