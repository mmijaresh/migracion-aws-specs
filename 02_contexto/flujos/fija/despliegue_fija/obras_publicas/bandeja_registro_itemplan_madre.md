---
flow_id: "FL-FIJ-RT-BANDEJA_REGISTRO_ITEMPLAN_MADRE"
name: "Flujo Oficial de Bandeja de Registro de Itemplan Madre (Obras Públicas)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejaregistroitemplanmadre"
controller: "controllers/cf_itemfault/C_registro.php"
view: "vf_itemfault/v_registro.php"
model: "mf_itemfault/M_registro.php"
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
# Flujo Oficial de Bandeja de Registro de Itemplan Madre (Obras Públicas)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_REGISTRO_ITEMPLAN_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejaregistroitemplanmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Registro de Itemplan Madre (Obras Públicas)** (`/bandejaregistroitemplanmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaregistroitemplanmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaregistroitemplanmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemfault/C_registro.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemfault/v_registro.php) |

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
    subgraph sub_ingreso ["1. Consulta de Cartera IP Madre"]
        start_node["🟢 Inicio: Itemplan Madre Creado en Sistema"]
        nav_bandeja["🖥️ Acceso a Bandeja de Registro IP Madre (/banimadre)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 285 (Bandeja Registro IP Madre)?"}
        filtros_bandeja["🔍 Filtrar por Código Itemplan Madre (/busqitemplamadre)"]
    end

    subgraph sub_hijos ["2. Inspección de Obras Hijas Asociadas"]
        act_lst_hijos["📋 Consultar Lista de Obras Hijas (/lstitemplanhijo)"]
        modal_hijos["🏢 Despliegue de Modal con Itemplans Hijos Vinculados al Madre"]
        act_getip["📍 Consultar Coordenadas y Datos de Cliente (/getip)"]
    end

    subgraph sub_prioridad ["3. Reajuste de Prioridad y Carta"]
        act_prio["✏️ Modificar Prioridad Operacional (/updatesprio o /updatecprio)"]
        save_db["⚙️ Actualizar Prioridad e Indicadores en itemplan_madre"]
        end_ok["🔴 Fin: Consulta e Inspección de IP Madre Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_lst_hijos
    act_lst_hijos --> modal_hijos
    modal_hijos --> act_getip
    act_getip --> act_prio
    act_prio --> save_db
    save_db --> end_ok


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

    U->>FE: 1. Navega a /bandejaregistroitemplanmadre e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_itemfault/C_registro.php` y modelo `mf_itemfault/M_registro.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaregistroitemplanmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-REG-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `285` (`O. Publicas | Bandeja de registro IP Madre`)  
> **Ruta de Acceso Web Principal:** `/banimadre`  
> **Transacción de Búsqueda IP Madre:** `/busqitemplamadre`  
> **Transacción de Listado Obras Hijas:** `/lstitemplanhijo`  
> **Consulta de Coordenadas y Datos IP:** `/getip`  
> **Transacciones de Prioridad:** `/updatesprio` y `/updatecprio`  
> **Vista Física Integrada:** `vf_itemaplan_madre/v_bandeja_registro.php`  
> **Controlador de Negocio:** `c_bandeja_registro.php` y `m_bandeja_registro.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_bandeja_registro.php, vista v_bandeja_registro.php y Permiso DB 285)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Registro de Itemplan Madre (Obras Públicas)**.

Este proceso administra la visualización, seguimiento del alta, asignación de prioridades y vinculación de Obras Hijas (`itemplan`) hacia sus correspondientes Proyectos Macro de Obras Públicas (`itemplan_m`).

Permite a los gestores de negocio:
1. Buscar y filtrar los Itemplans Madre registrados mediante `/banimadre` y `/busqitemplamadre`.
2. Inspeccionar la lista de Obras Hijas vinculadas al IP Madre ejecutando `/lstitemplanhijo`.
3. Consultar las coordenadas geográficas, CUI, número de carta y datos de cliente estatal mediante `/getip`.
4. Reajustar el nivel de prioridad operacional y carta pedido mediante `/updatesprio` y `/updatecprio`.

### 9.1.2 Alcance
Aplica a los **Gestores de Obras Públicas (OO.PP.)**, **Supervisores de Despliegue**, **Gestores VIP** y **Territorio Ingeniería** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Registro IP Madre (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Consulta de Cartera IP Madre"]
        start_node["🟢 Inicio: Itemplan Madre Creado en Sistema"]
        nav_bandeja["🖥️ Acceso a Bandeja de Registro IP Madre (/banimadre)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 285 (Bandeja Registro IP Madre)?"}
        filtros_bandeja["🔍 Filtrar por Código Itemplan Madre (/busqitemplamadre)"]
    end

    subgraph sub_hijos ["2. Inspección de Obras Hijas Asociadas"]
        act_lst_hijos["📋 Consultar Lista de Obras Hijas (/lstitemplanhijo)"]
        modal_hijos["🏢 Despliegue de Modal con Itemplans Hijos Vinculados al Madre"]
        act_getip["📍 Consultar Coordenadas y Datos de Cliente (/getip)"]
    end

    subgraph sub_prioridad ["3. Reajuste de Prioridad y Carta"]
        act_prio["✏️ Modificar Prioridad Operacional (/updatesprio o /updatecprio)"]
        save_db["⚙️ Actualizar Prioridad e Indicadores en itemplan_madre"]
        end_ok["🔴 Fin: Consulta e Inspección de IP Madre Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_lst_hijos
    act_lst_hijos --> modal_hijos
    modal_hijos --> act_getip
    act_getip --> act_prio
    act_prio --> save_db
    save_db --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Consulta y Vinculación Hijos (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor OO.PP. / Integratel
    participant UI_Bandeja as Vista Registro IP Madre (/banimadre)
    participant Controller as Controlador C_bandeja_registro
    participant Model as Modelo M_bandeja_registro

    Gestor->>UI_Bandeja: Filtrar por código de Itemplan Madre
    UI_Bandeja->>Controller: Invocación POST /busqitemplamadre (itemplanMadre)
    Controller->>Model: Consultar IP Madre, CUI, cliente, carta y PEP1
    Model-->>Controller: Devolver expediente del Itemplan Madre
    Controller-->>UI_Bandeja: Desplegar grilla de registros madre
    
    Gestor->>UI_Bandeja: Clic en Ver Obras Hijas
    UI_Bandeja->>Controller: Invocación POST /lstitemplanhijo
    Controller->>Model: Consultar obras hijas asociadas al itemplan_m
    Model-->>Controller: Devolver lista de Itemplans hijos y estados
    Controller-->>UI_Bandeja: Desplegar modal interactiva de obras hijas
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/banimadre`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `inputItemplanMadre` | Campo de Texto | Código Itemplan Madre | Búsqueda directa por el código maestro `M-XX-XX-XXX`. |
| `contTablaItems` | Grilla Principal | Grilla IP Madre | Muestra el listado de Itemplans Madre registrados. |
| `modalItemplanHijos` | Modal Interactiva | Obras Hijas Vinculadas | Despliega la relación de Itemplans hijos devuelta por `/lstitemplanhijo`. |
| `modalEditarConPrioridad` | Modal de Edición | Reajuste de Prioridad | Permite modificar la prioridad y carta pedido mediante `/updatesprio`. |

### 9.3.2 Campos y Datos de Negocio (Grilla `/banimadre`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código Itemplan Madre | Texto Alfanumérico | Identificador maestro de la obra pública madre. |
| `2` | Proyecto / Subproyecto | Texto Descriptivo | Denominación del proyecto macro y subproyecto de OO.PP. |
| `3` | Nombre Obra Madre | Texto Descriptivo | Descripción oficial de la obra o intervención del Estado. |
| `4` | Cliente Estatal | Texto Descriptivo | Entidad pública o ministerio solicitante (MTC, Municipio, etc.). |
| `5` | Número de Carta | Texto Alfanumérico | Documento oficial u oficio remitido por la entidad pública. |
| `6` | Código CUI | Texto Alfanumérico | Código Único de Inversión del proyecto del Estado. |
| `7` | Elemento PEP1 | Texto Alfanumérico | Código presupuestal PEP1 asignado. |
| `8` | Prioridad | Texto Descriptivo | Clasificación de prioridad operacional (SI / NO). |
| `9` | Estado Plan | Texto Descriptivo | Condición actual del ciclo de vida del Itemplan Madre. |

### 9.3.3 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 285 accede a la ruta `/banimadre`. | El sistema deniega el acceso a la bandeja de registro madre. | `ERR_ACCESO_DENAGADO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Registro de Itemplan Madre. |