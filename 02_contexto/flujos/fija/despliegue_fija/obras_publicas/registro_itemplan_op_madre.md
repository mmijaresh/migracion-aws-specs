---
flow_id: "FL-FIJ-RT-REGISTRO_ITEMPLAN_OP_MADRE"
name: "Flujo Oficial de Registro Itemplan OP (Obras Públicas)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/registroitemplanopmadre"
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
# Flujo Oficial de Registro Itemplan OP (Obras Públicas)

> **Identificador del Flujo:** `FL-FIJ-RT-REGISTRO_ITEMPLAN_OP_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/registroitemplanopmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Registro Itemplan OP (Obras Públicas)** (`/registroitemplanopmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/registroitemplanopmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/registroitemplanopmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_ingreso ["1. Ingreso de Formulario Web"]
        start_node["🟢 Inicio: Necesidad de Crear Obra Pública Vinculada a IP Madre"]
        nav_reg["🖥️ Acceso a Formulario (/getregitemop o /getregitemop?zona=true)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 284 o 423?"}
        sel_madre["1. Seleccionar Itemplan Madre (cmbItemMadre)"]
    end

    subgraph sub_carga ["2. Captura de Datos y Coordenadas"]
        act_factor["2. Servicio Backend: Obtener Factor de Medición (/getitemplanmadrefactormed)"]
        input_data["3. Seleccionar Proyecto, Subproyecto, Central, EECC, Fase e Indicador"]
        input_coord["4. Capturar Coordenadas Geográficas (X, Y) en Mapa"]
        btn_submit["💾 Enviar Formulario de Alta (/createplanobraop)"]
    end

    subgraph sub_fin ["3. Creación y Alta en Base de Datos"]
        save_db["⚙️ Insertar Registro en planobra y Vincular a itemplan_madre"]
        end_ok["🔴 Fin: Obra Pública Creada (Estado REGISTRADO)"]
    end

    start_node --> nav_reg
    nav_reg --> chk_rbac
    chk_rbac -->|Sí| sel_madre
    chk_rbac -->|No| end_ok

    sel_madre --> act_factor
    act_factor --> input_data
    input_data --> input_coord
    input_coord --> btn_submit
    btn_submit --> save_db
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

    U->>FE: 1. Navega a /registroitemplanopmadre e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/registroitemplanopmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-REG-OP-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `284` (`Registro Itemplan OP`) y Permiso DB `423` (`Registro Itemplan OP - Sin Rest. Zona`)  
> **Ruta de Acceso Web Principal:** `/getregitemop` y `/getregitemop?zona=true`  
> **Transacción de Factor de Medición:** `/getitemplanmadrefactormed`  
> **Transacción Atómica de Alta:** `/createplanobraop`  
> **Vista Física Integrada:** `vf_pqt_plan_obra/v_registro_itemplan_op.php`  
> **Controlador de Negocio:** `c_registro_itemplan_op.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_registro_itemplan_op.php, vista v_registro_itemplan_op.php y Permisos DB 284 y 423)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para el **Registro e Ingreso de Itemplan OP (Obras Públicas)**.

Este proceso administra la creación y alta de Obras de Infraestructura Pública asociadas a un Itemplan Madre (`itemplanMadre`), permitiendo a los gestores ingresar los datos del formulario web, capturar coordenadas geográficas (X, Y), seleccionar el proyecto, subproyecto, central y EECC, y registrar el alta mediante la transacción atómica `/createplanobraop`.

Permite a los gestores de negocio:
1. Acceder al formulario web `/getregitemop` (evaluado por el Permiso DB 284 para restricción zonal) o `/getregitemop?zona=true` (evaluado por el Permiso DB 423 para operar sin restricción zonal).
2. Seleccionar el Itemplan Madre vincular (`cmbItemMadre`) y consultar sus factores de medición ejecutando `/getitemplanmadrefactormed`.
3. Transmitir el formulario mediante `/createplanobraop` para generar la obra en estado inicial `REGISTRADO`.

### 9.1.2 Alcance
Aplica a los **Gestores de Obras Públicas (OO.PP.)**, **Supervisores de Despliegue**, **Gestores VIP** y **Territorio Ingeniería** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Registro Itemplan OP (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Ingreso de Formulario Web"]
        start_node["🟢 Inicio: Necesidad de Crear Obra Pública Vinculada a IP Madre"]
        nav_reg["🖥️ Acceso a Formulario (/getregitemop o /getregitemop?zona=true)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 284 o 423?"}
        sel_madre["1. Seleccionar Itemplan Madre (cmbItemMadre)"]
    end

    subgraph sub_carga ["2. Captura de Datos y Coordenadas"]
        act_factor["2. Servicio Backend: Obtener Factor de Medición (/getitemplanmadrefactormed)"]
        input_data["3. Seleccionar Proyecto, Subproyecto, Central, EECC, Fase e Indicador"]
        input_coord["4. Capturar Coordenadas Geográficas (X, Y) en Mapa"]
        btn_submit["💾 Enviar Formulario de Alta (/createplanobraop)"]
    end

    subgraph sub_fin ["3. Creación y Alta en Base de Datos"]
        save_db["⚙️ Insertar Registro en planobra y Vincular a itemplan_madre"]
        end_ok["🔴 Fin: Obra Pública Creada (Estado REGISTRADO)"]
    end

    start_node --> nav_reg
    nav_reg --> chk_rbac
    chk_rbac -->|Sí| sel_madre
    chk_rbac -->|No| end_ok

    sel_madre --> act_factor
    act_factor --> input_data
    input_data --> input_coord
    input_coord --> btn_submit
    btn_submit --> save_db
    save_db --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Alta de Obra Pública (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor OO.PP. / Integratel
    participant UI_Reg as Vista Registro OP (/v_registro_itemplan_op)
    participant Controller as Controlador C_registro_itemplan_op
    participant Model as Modelo M_planobra / M_pqt_planobra

    Gestor->>UI_Reg: Abrir formulario /getregitemop
    UI_Reg->>Controller: Solicitar catálogos de proyectos, centrales y fases
    Controller->>Model: Consultar proyectos exentos y centrales habilitadas
    Model-->>Controller: Devolver selectores de pantalla
    Controller-->>UI_Reg: Desplegar formulario web con mapa
    
    Gestor->>UI_Reg: Seleccionar Itemplan Madre
    UI_Reg->>Controller: Invocación POST /getitemplanmadrefactormed (idSupProyecto)
    Controller-->>UI_Reg: Retornar factor de medición y configuración
    
    Gestor->>UI_Reg: Completar datos y enviar formulario
    UI_Reg->>Controller: Transmitir datos Respuesta Backend (/createplanobraop)
    Controller->>Model: Crear Itemplan en planobra y registrar histórico
    Model-->>Controller: Devolver código de Itemplan creado
    Controller-->>UI_Reg: Notificar registro exitoso del Itemplan OP
```

---
#### 9.9.3 Especificación Detallada de Componentes, Transacción e Interfaz (`/getregitemop` / `/createplanobraop`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `cmbItemMadre` | Desplegable / Combo | Itemplan Madre | Selector para asociar la obra pública al Itemplan Madre `M-XX-XX-XXX`. |
| `selectProy` | Desplegable / Combo | Proyecto | Selección del proyecto macro de infraestructura (ID Proyecto Obra Pública). |
| `selectSubproy` | Desplegable / Combo | SubProyecto | Selección de la línea técnica de subproyecto de OO.PP. |
| `selectCentral` | Desplegable / Combo | Central / Sitio | Selección de la central telefónica o nodo de transmisión. |
| `selectZonal` | Desplegable / Combo | Zonal | Selección de la región o zonal responsable de la obra. |
| `selectEmpresaColab` | Desplegable / Combo | EECC Contratista | Selección de la Empresa Colaboradora adjudicada. |
| `selectEmpresaEle` | Desplegable / Combo | Empresa Eléctrica | Selección de la concesionaria de energía eléctrica de la zona. |
| `selectFase` | Desplegable / Combo | Fase Anual | Selección de la fase presupuestal/operativa (ej. Fase 2026). |
| `divMapaCoordenadasXY` | Componente Mapa | Ubicación Geográfica | Captura interactiva de longitud (X) y latitud (Y) vía Google Maps API (`#map_canvas`). |
| `inputIndicador` | Campo de Texto | Indicador / Código Obra | Código de seguimiento o referencia oficial de la obra pública. |
| `hfIdFactorMedicion` | Campo Oculto | Factor de Medición | Identificador del factor de medición obtenido vía `/getitemplanmadrefactormed`. |

### 9.3.2 Estructura del Payload y Alta Atómica en Base de Datos (`POST /createplanobraop`)

| Campo Payload | Tipo | Requerido | Descripción y Mapeo en Tabla `planobra` |
|---|---|---|---|
| `itemplanMadre` | String | **Sí** | Identificador del Itemplan Madre vincular (`itemplan_m`). |
| `selectProy` | Integer | **Sí** | Identificador de proyecto macro (`idProyecto`). |
| `selectSubproy` | Integer | **Sí** | Identificador del subproyecto (`idSubProyecto`). |
| `selectCentral` | Integer | **Sí** | Identificador de central técnica (`idCentral`). |
| `selectZonal` | Integer | **Sí** | Identificador de la zonal geográfica (`idZonal`). |
| `selectEmpresaColab` | Integer | **Sí** | Identificador de la EECC adjudicada (`idEmpresaColab`). |
| `selectEmpresaEle` | Integer | **Sí** | Identificador de la empresa eléctrica (`idEmpresaEle`). |
| `selectFase` | Integer | **Sí** | Identificador de la fase anual (`idFase`). |
| `inputNombrePlan` | String | **Sí** | Nombre descriptivo oficial de la obra (`nombreProyecto`). |
| `inputIndicador` | String | **Sí** | Código indicador de referencia (`indicador`). |
| `inputCoordX` / `inputCoordY` | Decimal | **Sí** | Coordenadas geográficas X/Y (`longitud`, `latitud`). |
| `fechaPrevEjec` | Date | **Sí** | Fecha prevista de ejecución calculada según SLA del subproyecto. |

### 9.3.3 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 284/423 accede a la ruta `/getregitemop`. | El sistema rechaza el acceso al formulario de registro. | `ERR_ACCESO_DENAGADO` |
| `EXC-002` | Envío de formulario sin seleccionar `itemplanMadre` o coordenadas inválidas. | El controlador aborta la transacción y notifica error de validación. | `ERR_DATOS_INCOMPLETOS` |
| `EXC-003` | Ventana de Mantenimiento activa (`M_MaintMode`). | Se bloquea el registro e interrumpe el alta atómica. | `ERR_SISTEMA_EN_MANTENIMIENTO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Registro Itemplan OP. |