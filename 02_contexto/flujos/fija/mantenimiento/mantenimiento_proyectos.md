---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Proyectos"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_proyectos.php"
view: "views/vf_mantenimiento/v_mantenimiento_proyectos.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_PROYECTOS"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_PROYECTOS"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-030
  - RN-FIJ-031
  - 
participants:
  - Gestor Integratel / Administrador de Red Fija (Perfil 41 / 4)
  - HubLean (Sistema Orquestador)
  - Planificador de Red Fija
---


# Flujo Oficial de Gestión y Mantenimiento de Proyectos Fija

> **Identificador del Flujo:** `FLUJO-FIJ-MANTENIMIENTO-PROYECTOS`  
> **Dominio de Negocio:** `fija` (Red Fija / Catálogo Maestro)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-007`, `HU-FIJ-008`  
> **Reglas Asociadas:** `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-030`, `RN-FIJ-031`

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Establecer el flujo operativo oficial para la administración del catálogo maestro de **Proyectos de Red Fija** (`HU-FIJ-007`), entidad raíz en la jerarquía organizativa, presupuestal y de infraestructura de la operadora.

El flujo abarca:
1. **Creación y Edición de Proyectos Marco (`HU-FIJ-007`):** Alta, actualización y sanitización de proyectos garantizando unicidad en denominación (`RN-FIJ-030`).
2. **Parametrización Multi-Atributo de Red (`HU-FIJ-007`):** Configuración de atributos clave como Tipo Central (`MDF`, `NODO`, `EBC`), Tipo Label (`CENTRAL`, `TROBA`), Gerencia Responsable y Estado (`ACTIVO` / `INACTIVO`) (`RN-FIJ-031`).
3. **Paginación y Exportación Multiformato (`HU-FIJ-007`):** Grilla interactiva DataTable con herramientas de exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`).
4. **Inspección Modal de Subproyectos Hijos Asociados (`HU-FIJ-008`):** Consulta modal de los subproyectos pertenecientes al proyecto marco, mostrando el conteo de cuotas planificadas vs. registradas por fase anual (`RN-FIJ-023`).

*Nota de Deslinde:* El mantenimiento individual, parametrización de estaciones, inactivación con Permiso 427 y banderas de automatización de los subproyectos residen en [`mantenimiento_subproyectos.md`](mantenimiento_subproyectos.md) (`HU-FIJ-001` a `HU-FIJ-006`).

### 1.2 Alcance
Aplica a los **Gestores Integratel**, **Administradores de Red Fija** y **Planificadores de Red Fija** en el módulo de configuración central del sistema.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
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

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Administrador de Red Fija"]
        A["🟢 Inicio: Mantenimiento de Proyectos Marco"]
        act_consulta["📋 Consulta de Grilla DataTable<br>(15 reg/pág, Búsqueda Reactiva, Exportación Multiformato)"]
        gw_accion{"❓ ¿Acción a Ejecutar?"}
        
        act_nuevo["📝 Clic NUEVO PROYECTO"]
        act_editar["📝 Clic EDITAR PROYECTO"]
        act_inspeccionar["🔍 Clic Ver Subproyectos Asociados (HU-FIJ-008)"]
        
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
        modal_subproy["📊 Despliegue Modal Subproyectos Asociados por Fase<br>(ID, Denominación, Fase, Cant. Planificada, Cant. Registrada)"]
        F["🔴 Fin Operación Mantenimiento"]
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

## 3. Matriz de Estados, Atributos de Negocio y Transiciones

### 3.1 Desglose Funcional por Historia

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

### 3.2 Matriz de Atributos Funcionales de Interfaz
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Nombre de Proyecto** | Alfanumérico (100) | **Sí** | Formulario / Grilla | Gestor Integratel | Sanitización trim UTF-8 y unicidad (`RN-FIJ-030`) |
| **Tipo Central** | Multi-Select Enum | **Sí** | Formulario / Grilla | Gestor Integratel | Parametrización de infraestructura (`RN-FIJ-031`) |
| **Tipo Label** | Multi-Select Enum | **Sí** | Formulario / Grilla | Gestor Integratel | Etiquetado técnico (`RN-FIJ-031`) |
| **Gerencia Responsable** | Multi-Select Dropdown | **Sí** | Formulario / Grilla | Gestor Integratel | Catálogo oficial 10 gerencias (`RN-FIJ-031`) |
| **Estado Proyecto** | Enum (`ACTIVO`/`INACTIVO`) | **Sí** | Formulario / Grilla | Gestor Integratel | Habilitación en creación de subproyectos |

### 3.3 Acciones UI y Eventos Disparadores
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `GRILLA_PROYECTOS` | Botón `[NUEVO PROYECTO]` | Gestor Integratel | `FORMULARIO_ABIERTO` | `fija.proyecto.creando` |
| `FORMULARIO_ABIERTO` | Botón `[Guardar Proyecto]` | Gestor Integratel | `PROYECTO_PERSISTIDO` | `fija.proyecto.guardado` |
| `GRILLA_PROYECTOS` | Icono `[Ver Subproyectos]` | Planificador / Gestor | `MODAL_SUBPROYECTOS` | `fija.proyecto.consultado_subproyectos` |

### 3.4 Escenarios de Excepción
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar guardar un proyecto con un nombre ya existente en el sistema. | Bloquea el submit y resalta el input. | `MSG-FIJ-030` |
| `EXC-02` | Intentar guardar sin seleccionar Tipo Central, Tipo Label o Gerencia. | Impide la persistencia. | `MSG-FIJ-031` |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema Destino / Origen | Evento / Integración | Protocolo / Canal | Efecto en Fallo / Resiliencia |
| :--- | :--- | :---: | :--- |
| **SISEGO / SMART** | Sincronización de Proyectos Marco y Etiquetas | API REST Síncrona | Fallback a reintento asíncrono |
| **AWS MSK (Kafka)** | Tópicos `fija.proyecto.creado.v1` y `fija.proyecto.actualizado.v1` | Async Kafka Event | Patrón Outbox en PostgreSQL Aurora |

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-001`, `RN-FIJ-023`, `RN-FIJ-030`, `RN-FIJ-031`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`).



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

