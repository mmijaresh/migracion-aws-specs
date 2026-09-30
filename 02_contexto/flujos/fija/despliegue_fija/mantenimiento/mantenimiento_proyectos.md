---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_PROYECTOS"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientoproyectos"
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

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_PROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientoproyectos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/mantenimientoproyectos`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientoproyectos` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientoproyectos)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador de Red Fija"]
        start_node["🟢 Inicio: Mantenimiento de Proyectos Marco"]
        act_consulta["📋 Consulta de Grilla DataTable<br>(15 reg/pág, Búsqueda Reactiva, Exportación Multiformato)"]
        gw_accion{"❓ ¿Acción a Ejecutar?"}
        
        act_nuevo["📝 Clic 'NUEVO PROYECTO'"]
        act_editar["📝 Clic 'EDITAR PROYECTO'"]
        act_inspeccionar["🔍 Clic 'Ver Subproyectos Asociados' (HU-FIJ-008)"]
        
        form_proy["📝 Formulario Proyecto:<br>- Nombre Proyecto (Sanitización trim UTF-8)<br>- Tipo Central (MDF / NODO / EBC)<br>- Tipo Label (CENTRAL / TROBA)<br>- Gerencias Responsables (Catálogo 10)<br>- Estado (ACTIVO / INACTIVO)"]
        act_guardar_proy["💾 Guardar Proyecto (Submit)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_duplicidad{"❓ ¿Nombre de proyecto único y UTF-8?<br>(RN-FIJ-030)"}
        val_infra{"❓ ¿Tipos Central/Label y Gerencia asignados?<br>(RN-FIJ-031)"}
        
        err_dup["⚠️ Emite MSG-FIJ-030: Nombre inválido o duplicado"]
        proc_persist_proy["⚙️ Persistencia Atómica de Proyecto Marco<br>y Actualización Reactiva de Grilla"]
        msg_exito["✅ Emite MSG-FIJ-031: Proyecto guardado exitosamente"]
        
        proc_cargar_subproy["⚙️ Recuperación Relacional de Subproyectos Hijos<br>con Conteo de Cuotas Planificadas vs Registradas (RN-FIJ-023)"]
        modal_subproy["📊 Despliegue Modal 'Subproyectos Asociados por Fase'<br>(ID, Denominación, Fase, Cant. Planificada, Cant. Registrada)"]
        end_node["🔴 Fin Operación Mantenimiento"]
    end

    start_node --> act_consulta
    act_consulta --> gw_accion
    
    gw_accion -- "Nuevo Proyecto" --> act_nuevo
    gw_accion -- "Editar Proyecto" --> act_editar
    gw_accion -- "Ver Subproyectos (HU-FIJ-008)" --> act_inspeccionar
    
    act_nuevo --> form_proy
    act_editar --> form_proy
    form_proy --> act_guardar_proy
    
    act_guardar_proy --> val_duplicidad
    val_duplicidad -- "Duplicado" --> err_dup
    err_dup --> form_proy
    
    val_duplicidad -- "Único" --> val_infra
    val_infra -- "Conforme" --> proc_persist_proy
    proc_persist_proy --> msg_exito
    msg_exito --> act_consulta
    
    act_inspeccionar --> proc_cargar_subproy
    proc_cargar_subproy --> modal_subproy
    modal_subproy --> end_node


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

    U->>FE: 1. Navega a /mantenimientoproyectos e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientoproyectos)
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

> **Identificador del Flujo:** `FLUJO-FIJ-MANTENIMIENTO-PROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija / Catálogo Maestro)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-007`, `HU-FIJ-008`  
> **Reglas Asociadas:** `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-030`, `RN-FIJ-031`

---
#### 9.9.1 Objetivo y Alcance del Proceso

### 9.1.1 Objetivo
Establecer el flujo operativo oficial para la administración del catálogo maestro de **Proyectos de Red Fija** (`HU-FIJ-007`), entidad raíz en la jerarquía organizativa, presupuestal y de infraestructura de la operadora.

El flujo abarca:
1. **Creación y Edición de Proyectos Marco (`HU-FIJ-007`):** Alta, actualización y sanitización de proyectos garantizando unicidad en denominación (`RN-FIJ-030`).
2. **Parametrización Multi-Atributo de Red (`HU-FIJ-007`):** Configuración de atributos clave como Tipo Central (`MDF`, `NODO`, `EBC`), Tipo Label (`CENTRAL`, `TROBA`), Gerencia Responsable y Estado (`ACTIVO` / `INACTIVO`) (`RN-FIJ-031`).
3. **Paginación y Exportación Multiformato (`HU-FIJ-007`):** Grilla interactiva DataTable con herramientas de exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`).
4. **Inspección Modal de Subproyectos Hijos Asociados (`HU-FIJ-008`):** Consulta modal de los subproyectos pertenecientes al proyecto marco, mostrando el conteo de cuotas planificadas vs. registradas por fase anual (`RN-FIJ-023`).

*Nota de Deslinde:* El mantenimiento individual, parametrización de estaciones, inactivación con Permiso 427 y banderas de automatización de los subproyectos residen en [`mantenimiento_subproyectos.md`](mantenimiento_subproyectos.md) (`HU-FIJ-001` a `HU-FIJ-006`).

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Administradores de Red Fija** y **Planificadores de Red Fija** en el módulo de configuración central del sistema.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor Integratel | Admin Red Fija | Planificador Red | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Carga y Filtrado de Grilla de Proyectos** | **R** | **R** | C | C |
| **2. Alta / Edición de Proyecto Marco (`HU-FIJ-007`)** | **A / R** | **A / R** | I | **A (Unicidad RN-FIJ-030)** |
| **3. Parametrización Infraestructura y Gerencia (`HU-FIJ-007`)** | **A / R** | **A / R** | I | **A (Validación RN-FIJ-031)** |
| **4. Inspección Modal Subproyectos Hijos (`HU-FIJ-008`)** | C | I | **R (Consulta)** | **A (Conteo RN-FIJ-023)** |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel / Admin | `ID: 41 - GESTOR` / `ID: 4 - ADMINISTRADOR` | **A / R (Proyectos)** | `fija:project:write` |
| `sub_planif` | Planificador de Red Fija | `ID: 41 - GESTOR` | **R (Consulta Fases)** | `fija:project:read` |
| `sub_hublean` | HubLean (Sistema Core) | `Sistema Core` | **C / A (C.U.)** | `fija:validation:execute` |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador de Red Fija"]
        start_node["🟢 Inicio: Mantenimiento de Proyectos Marco"]
        act_consulta["📋 Consulta de Grilla DataTable<br>(15 reg/pág, Búsqueda Reactiva, Exportación Multiformato)"]
        gw_accion{"❓ ¿Acción a Ejecutar?"}
        
        act_nuevo["📝 Clic 'NUEVO PROYECTO'"]
        act_editar["📝 Clic 'EDITAR PROYECTO'"]
        act_inspeccionar["🔍 Clic 'Ver Subproyectos Asociados' (HU-FIJ-008)"]
        
        form_proy["📝 Formulario Proyecto:<br>- Nombre Proyecto (Sanitización trim UTF-8)<br>- Tipo Central (MDF / NODO / EBC)<br>- Tipo Label (CENTRAL / TROBA)<br>- Gerencias Responsables (Catálogo 10)<br>- Estado (ACTIVO / INACTIVO)"]
        act_guardar_proy["💾 Guardar Proyecto (Submit)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_duplicidad{"❓ ¿Nombre de proyecto único y UTF-8?<br>(RN-FIJ-030)"}
        val_infra{"❓ ¿Tipos Central/Label y Gerencia asignados?<br>(RN-FIJ-031)"}
        
        err_dup["⚠️ Emite MSG-FIJ-030: Nombre inválido o duplicado"]
        proc_persist_proy["⚙️ Persistencia Atómica de Proyecto Marco<br>y Actualización Reactiva de Grilla"]
        msg_exito["✅ Emite MSG-FIJ-031: Proyecto guardado exitosamente"]
        
        proc_cargar_subproy["⚙️ Recuperación Relacional de Subproyectos Hijos<br>con Conteo de Cuotas Planificadas vs Registradas (RN-FIJ-023)"]
        modal_subproy["📊 Despliegue Modal 'Subproyectos Asociados por Fase'<br>(ID, Denominación, Fase, Cant. Planificada, Cant. Registrada)"]
        end_node["🔴 Fin Operación Mantenimiento"]
    end

    start_node --> act_consulta
    act_consulta --> gw_accion
    
    gw_accion -- "Nuevo Proyecto" --> act_nuevo
    gw_accion -- "Editar Proyecto" --> act_editar
    gw_accion -- "Ver Subproyectos (HU-FIJ-008)" --> act_inspeccionar
    
    act_nuevo --> form_proy
    act_editar --> form_proy
    form_proy --> act_guardar_proy
    
    act_guardar_proy --> val_duplicidad
    val_duplicidad -- "Duplicado" --> err_dup
    err_dup --> form_proy
    
    val_duplicidad -- "Único" --> val_infra
    val_infra -- "Conforme" --> proc_persist_proy
    proc_persist_proy --> msg_exito
    msg_exito --> act_consulta
    
    act_inspeccionar --> proc_cargar_subproy
    proc_cargar_subproy --> modal_subproy
    modal_subproy --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Administrador de Red Fija
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión y Mantenimiento de Proyectos Fija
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

#### 3.1.1 Carga de Grilla y Creación/Modificación de Proyectos (`HU-FIJ-007`)
- **Sanitización y Unicidad (`RN-FIJ-030`):** Limpieza de espacios con `trim()`, codificación UTF-8 y validación bloqueante que impide nombres de proyecto duplicados (`MSG-FIJ-030`).
- **Parametrización Multi-Atributo (`RN-FIJ-031`):**
  - **Tipo Central:** MDF, NODO, EBC.
  - **Tipo Label:** CENTRAL, TROBA.
  - **Gerencia Responsable:** Asignación desde catálogo oficial de 10 gerencias.
  - **Estado:** `ACTIVO` / `INACTIVO`.

#### 3.1.2 Inspección Modal de Subproyectos Asociados (`HU-FIJ-008`)
- **Consulta Relacional:** Muestra el listado de subproyectos hijos asociados al proyecto marco seleccionado.
- **Seguimiento por Fase Anual (`RN-FIJ-023`):** Presenta el conteo comparativo de `Cantidad Planificada` frente a `Cantidad Registrada` para monitorear el consumo del proyecto.

### 9.3.2 Matriz de Atributos Funcionales de Interfaz
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Nombre de Proyecto** | Alfanumérico (100) | **Sí** | Formulario / Grilla | Gestor Integratel | Sanitización trim UTF-8 y unicidad (`RN-FIJ-030`) |
| **Tipo Central** | Multi-Select Enum | **Sí** | Formulario / Grilla | Gestor Integratel | Parametrización de infraestructura (`RN-FIJ-031`) |
| **Tipo Label** | Multi-Select Enum | **Sí** | Formulario / Grilla | Gestor Integratel | Etiquetado técnico (`RN-FIJ-031`) |
| **Gerencia Responsable** | Multi-Select Dropdown | **Sí** | Formulario / Grilla | Gestor Integratel | Catálogo oficial 10 gerencias (`RN-FIJ-031`) |
| **Estado Proyecto** | Enum (`ACTIVO`/`INACTIVO`) | **Sí** | Formulario / Grilla | Gestor Integratel | Habilitación en creación de subproyectos |

### 9.3.3 Acciones UI y Eventos Disparadores
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `GRILLA_PROYECTOS` | Botón `[NUEVO PROYECTO]` | Gestor Integratel | `FORMULARIO_ABIERTO` | `fija.proyecto.creando` |
| `FORMULARIO_ABIERTO` | Botón `[Guardar Proyecto]` | Gestor Integratel | `PROYECTO_PERSISTIDO` | `fija.proyecto.guardado` |
| `GRILLA_PROYECTOS` | Icono `[Ver Subproyectos]` | Planificador / Gestor | `MODAL_SUBPROYECTOS` | `fija.proyecto.consultado_subproyectos` |

### 9.3.4 Escenarios de Excepción
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar guardar un proyecto con un nombre ya existente en el sistema. | Bloquea el submit y resalta el input. | `MSG-FIJ-030` |
| `EXC-02` | Intentar guardar sin seleccionar Tipo Central, Tipo Label o Gerencia. | Impide la persistencia. | `MSG-FIJ-031` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

| Sistema Destino / Origen | Evento / Integración | Protocolo / Canal | Efecto en Fallo / Resiliencia |
| :--- | :--- | :---: | :--- |
| **SISEGO / SMART** | Sincronización de Proyectos Marco y Etiquetas | API REST Síncrona | Fallback a reintento asíncrono |
| **AWS MSK (Kafka)** | Tópicos `fija.proyecto.creado.v1` y `fija.proyecto.actualizado.v1` | Async Kafka Event | Patrón Outbox en PostgreSQL Aurora |

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-030`, `RN-FIJ-031`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`).