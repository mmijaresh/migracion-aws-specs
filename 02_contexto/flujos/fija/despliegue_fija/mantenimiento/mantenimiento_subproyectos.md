---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_SUBPROYECTOS"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientosubproyectos"
controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
view: "vf_pqt_mantenimiento/v_proyecto.php"
model: "mf_mantenimiento/M_proyecto.php"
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
# 

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_SUBPROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientosubproyectos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/mantenimientosubproyectos`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientosubproyectos` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientosubproyectos)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_mantenimiento/C_proyecto.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_mantenimiento/v_proyecto.php) |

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
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador"]
        start_node["🟢 Inicio: Mantenimiento de Subproyectos"]
        act_bandeja["📋 Bandeja Central DataTable (HU-FIJ-001)<br>(Filtro Relacional Proyecto->Subproyecto, Exportaciones Multiformato)"]
        gw_operacion{"❓ Operación a Realizar"}
        
        act_inactivar["🛑 Solicitar Inactivación / Reactivación (HU-FIJ-002)"]
        act_ver_log["📜 Consultar Bitácora Delta de Cambios (HU-FIJ-002)"]
        act_configurar["⚙️ Abrir Configurador de Subproyecto"]
        
        act_tab1["📋 Tab 1: Ingeniería y Automatización<br>- Parámetros de Red & 28 Estaciones (HU-FIJ-003)<br>- 6 Banderas de Automatización (HU-FIJ-004)<br>- Cuotas por Fase Anual 2026+ (HU-FIJ-005)"]
        act_tab2["📋 Tab 2: Configuración Firma EECC<br>- Toggle 'Permite Firma EECC' (HU-FIJ-006, RN-FIJ-024)"]
        act_guardar_sub["💾 Guardar Subproyecto"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / JWT (RN-GLO-002)"}
        val_permiso427{"❓ ¿Cuenta con Permiso 427?<br>(Permiso Edición / Reactivación)"}
        val_est_inactivo{"❓ ¿Subproyecto en estado ACTIVO?<br>(RN-FIJ-022)"}
        val_candado_est{"❓ ¿Remueve estación con POs activas?<br>(RN-FIJ-027)"}
        
        err_permiso["🔴 Error RBAC: Sin Permiso 427 para modificar"]
        err_candado["🔴 Bloqueo Transaccional: MSG-FIJ-027<br>Estación en uso en obras activas"]
        proc_delta_log["📝 Registro Inmutable en Bitácora Delta (RN-FIJ-025)<br>(Autor, Fecha UTC, Operación, Diff de Campos)"]
        proc_auto_partidas["⚙️ Inyección Automática de Partidas por Baremado (RN-FIJ-028)"]
        proc_guardado_ok["✅ Actualización de Parámetros y Reglas de Automatización"]
        
        modal_log["📊 Despliegue Modal Historial de Cambios<br>(Fecha, Usuario, Acción, Campo, Valor Ant, Valor Nuevo)"]
        end_node["🔴 Fin Configuración Subproyecto"]
    end

    start_node --> val_sec
    val_sec --> act_bandeja
    
    act_bandeja --> gw_operacion
    gw_operacion -- "Inactivar / Reactivar" --> val_permiso427
    val_permiso427 -- "Sin Permiso 427" --> err_permiso
    val_permiso427 -- "Con Permiso 427" --> act_inactivar
    
    gw_operacion -- "Auditoría Log Delta" --> act_ver_log
    gw_operacion -- "Configurar Parámetros" --> val_est_inactivo
    
    val_est_inactivo -- "INACTIVO" --> err_bloqueo_edicion["⚠️ Edición Bloqueada (RN-FIJ-022)<br>Debe reactivar previamente con Permiso 427"]
    val_est_inactivo -- "ACTIVO" --> act_configurar
    
    act_configurar --> act_tab1
    act_tab1 --> act_tab2
    act_tab2 --> act_guardar_sub
    
    act_guardar_sub --> val_candado_est
    val_candado_est -- "Tiene POs Activas" --> err_candado
    err_candado --> act_tab1
    
    val_candado_est -- "Sin Conflicto" --> proc_auto_partidas
    proc_auto_partidas --> proc_delta_log
    proc_delta_log --> proc_guardado_ok
    proc_guardado_ok --> act_bandeja
    
    act_ver_log --> modal_log
    modal_log --> end_node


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

    U->>FE: 1. Navega a /mantenimientosubproyectos e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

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

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_mantenimiento/C_proyecto.php` y modelo `mf_mantenimiento/M_proyecto.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientosubproyectos)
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

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-SUBPROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija) y `mas_despliegue` (Más Despliegue / Móvil)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-001` a `HU-FIJ-006`  
> **Reglas Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-GLO-006`, `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-029`

---
#### 9.9.1 Objetivo y Alcance del Proceso

### 9.1.1 Objetivo
Definir el flujo operativo integral de administración del catálogo de **Subproyectos de Red Fija y MAS Despliegue (Móvil)** (`HU-FIJ-001` a `HU-FIJ-006`).

El flujo abarca:
1. **Bandeja DataTable Reactiva y Filtrado por Dominio (`HU-FIJ-001`):** Consulta relacional `Proyecto -> Subproyecto` con herramientas de exportación multiformato.
2. **Ciclo de Vida y Auditoría Bitácora Delta (`HU-FIJ-002`):** Inactivación lógica y reactivación mediante **Permiso RBAC 427**, con registro inmutable de cambios (`RN-FIJ-022`, `RN-FIJ-025`).
3. **Parametrización de Ingeniería y 28 Estaciones (`HU-FIJ-003`):** Configuración de estaciones, costo unitario de mano de obra y asignación de baremo por nivel de complejidad (`Baja`, `Media`, `Alta`), incluyendo candado transaccional para estaciones con POs activas (`RN-FIJ-027`, `RN-FIJ-028`).
4. **Motor de Banderas de Automatización (`HU-FIJ-004`):** Orquestación de las 6 banderas operativas (VR, adjudicación contrata, paquetizado, OPEX/CAPEX, RPA SAP y bypass SIROPE) (`RN-FIJ-026`, `RN-FIJ-029`).
5. **Control Presupuestal de Cupos por Fase Anual 2026+ (`HU-FIJ-005`):** Monitoreo de cuotas planificadas y bloqueo preventivo de creación de obras (`RN-FIJ-023`).
6. **Configuración de Permiso de Firma EECC (`HU-FIJ-006`):** Habilitación o exención del nivel 1 de firma contrata (`flg_permite_firma_eecc`) (`RN-FIJ-024`).
7. **Mantenimiento Kit de Materiales (`RN-FIJ-028`):** Asociación por estación con factor porcentual por defecto (80%).

*Nota de Deslinde:* La administración del Padrón de Firmantes EECC (edición inline y ámbitos) reside en [`mantenimiento_actividades_y_firmantes_eecc.md`](mantenimiento_actividades_y_firmantes_eecc.md) (`HU-FIJ-010`), mientras que la ejecución transaccional de firmas de actas reside en [`firma_digital_pdt_acta.md`](firma_digital_pdt_acta.md) (`HU-FIJ-026`).

### 9.1.2 Alcance
Aplica transversalmente a los **Gestores Integratel**, **Administradores de Red Fija** y **Planificadores de Red Fija**.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador"]
        start_node["🟢 Inicio: Mantenimiento de Subproyectos"]
        act_bandeja["📋 Bandeja Central DataTable (HU-FIJ-001)<br>(Filtro Relacional Proyecto->Subproyecto, Exportaciones Multiformato)"]
        gw_operacion{"❓ Operación a Realizar"}
        
        act_inactivar["🛑 Solicitar Inactivación / Reactivación (HU-FIJ-002)"]
        act_ver_log["📜 Consultar Bitácora Delta de Cambios (HU-FIJ-002)"]
        act_configurar["⚙️ Abrir Configurador de Subproyecto"]
        
        act_tab1["📋 Tab 1: Ingeniería y Automatización<br>- Parámetros de Red & 28 Estaciones (HU-FIJ-003)<br>- 6 Banderas de Automatización (HU-FIJ-004)<br>- Cuotas por Fase Anual 2026+ (HU-FIJ-005)"]
        act_tab2["📋 Tab 2: Configuración Firma EECC<br>- Toggle 'Permite Firma EECC' (HU-FIJ-006, RN-FIJ-024)"]
        act_guardar_sub["💾 Guardar Subproyecto"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / JWT (RN-GLO-002)"}
        val_permiso427{"❓ ¿Cuenta con Permiso 427?<br>(Permiso Edición / Reactivación)"}
        val_est_inactivo{"❓ ¿Subproyecto en estado ACTIVO?<br>(RN-FIJ-022)"}
        val_candado_est{"❓ ¿Remueve estación con POs activas?<br>(RN-FIJ-027)"}
        
        err_permiso["🔴 Error RBAC: Sin Permiso 427 para modificar"]
        err_candado["🔴 Bloqueo Transaccional: MSG-FIJ-027<br>Estación en uso en obras activas"]
        proc_delta_log["📝 Registro Inmutable en Bitácora Delta (RN-FIJ-025)<br>(Autor, Fecha UTC, Operación, Diff de Campos)"]
        proc_auto_partidas["⚙️ Inyección Automática de Partidas por Baremado (RN-FIJ-028)"]
        proc_guardado_ok["✅ Actualización de Parámetros y Reglas de Automatización"]
        
        modal_log["📊 Despliegue Modal Historial de Cambios<br>(Fecha, Usuario, Acción, Campo, Valor Ant, Valor Nuevo)"]
        end_node["🔴 Fin Configuración Subproyecto"]
    end

    start_node --> val_sec
    val_sec --> act_bandeja
    
    act_bandeja --> gw_operacion
    gw_operacion -- "Inactivar / Reactivar" --> val_permiso427
    val_permiso427 -- "Sin Permiso 427" --> err_permiso
    val_permiso427 -- "Con Permiso 427" --> act_inactivar
    
    gw_operacion -- "Auditoría Log Delta" --> act_ver_log
    gw_operacion -- "Configurar Parámetros" --> val_est_inactivo
    
    val_est_inactivo -- "INACTIVO" --> err_bloqueo_edicion["⚠️ Edición Bloqueada (RN-FIJ-022)<br>Debe reactivar previamente con Permiso 427"]
    val_est_inactivo -- "ACTIVO" --> act_configurar
    
    act_configurar --> act_tab1
    act_tab1 --> act_tab2
    act_tab2 --> act_guardar_sub
    
    act_guardar_sub --> val_candado_est
    val_candado_est -- "Tiene POs Activas" --> err_candado
    err_candado --> act_tab1
    
    val_candado_est -- "Sin Conflicto" --> proc_auto_partidas
    proc_auto_partidas --> proc_delta_log
    proc_delta_log --> proc_guardado_ok
    proc_guardado_ok --> act_bandeja
    
    act_ver_log --> modal_log
    modal_log --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Administrador de Red Fija
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión y Mantenimiento de Subproyectos (Red Fija y MAS Despliegue)
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
#### 9.9.3 Matriz de Estados, Atributos de Negocio y Transiciones

### 9.3.1 Desglose Funcional por Historia

| Módulo | Operación | Condición Funcional | Estado Resultante / Salida |
| :--- | :--- | :--- | :--- |
| **Bandeja (`HU-FIJ-001`)** | `Consultar y Exportar` | Selector relacional `Proyecto -> Subproyecto` por Dominio | DataTable reactiva (`RN-GLO-006`) con exportaciones multiformato |
| **Ciclo de Vida (`HU-FIJ-002`)** | `Inactivación / Reactivación` | Validación de **Permiso 427** y diálogo modal | Cambia a `INACTIVO` o `ACTIVO` registrando bitácora delta (`RN-FIJ-022`) |
| **Ingeniería (`HU-FIJ-003`)** | `Protección Estaciones` | Sin POs activas en ejecución | Candado transaccional `MSG-FIJ-027` si la estación tiene POs |
| **Banderas (`HU-FIJ-004`)** | `Automatización VR/OC` | Motores de adjudicación y RPA activados | Ejecución desatendida (`RN-FIJ-026`) y bypass SIROPE (`RN-FIJ-029`) |
| **Cupos (`HU-FIJ-005`)** | `Control de Fase 2026+` | `cantRegistrada < cantPlanificada` | Bloqueo preventivo en creación de obras (`RN-FIJ-023`) |
| **Firmas (`HU-FIJ-006`)** | `Configuración Firma EECC` | Toggle `flg_permite_firma_eecc` | Exime o exige la Firma Nivel 1 EECC en actas (`RN-FIJ-024`) |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **SIROPE (Tramas y Baremos):** Sincronización de kits de materiales y exenciones ópticas (`RN-FIJ-029`).
- **GETEC / SAP ERP:** Lectura de bolsas presupuestales PEP y cestas de compra.
- **AWS MSK (Kafka):** Publicación de eventos de dominio (`fija.subproyecto.parametro_actualizado.v1`).

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-029`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-005`, `RN-GLO-006`).