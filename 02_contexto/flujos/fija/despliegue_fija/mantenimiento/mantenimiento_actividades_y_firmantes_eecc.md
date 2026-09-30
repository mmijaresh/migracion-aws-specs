---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
name: "Mantenimiento Actividades Y Firmantes Eecc"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientoactividadesyfirmanteseecc"
controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
  - "HU-FIJ-002"
  - "HU-FIJ-003"
  - "HU-FIJ-004"
  - "HU-FIJ-005"
  - "HU-FIJ-006"
  - "HU-FIJ-007"
  - "HU-FIJ-008"
  - "HU-FIJ-009"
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
# Mantenimiento Actividades Y Firmantes Eecc

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientoactividadesyfirmanteseecc`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Mantenimiento Actividades Y Firmantes Eecc** (`/mantenimientoactividadesyfirmanteseecc`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientoactividadesyfirmanteseecc` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientoactividadesyfirmanteseecc)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_mantenimiento/C_proyecto.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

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
    subgraph sub_actividades ["Proceso A: Mantenimiento Matriz de Actividades por Subproyecto (HU-FIJ-009)"]
        start_a["🟢 Inicio: Mantenimiento Actividad por Subproyecto"]
        sel_subp["📋 Seleccionar Subproyecto en Dropdown Filtro"]
        btn_nueva_act["➕ Clic 'NUEVA ACTIVIDAD'"]
        form_asoc["📝 Seleccionar Actividad del Catálogo (6 Tareas Estándar)"]
        val_dup_act{"❓ ¿Actividad ya asociada al Subproyecto?<br>(RN-FIJ-032)"}
        err_dup_act["⚠️ Bloqueo: Asociación duplicada no permitida (MSG-FIJ-032)"]
        proc_guardar_act["💾 Persistir Relación M:N Subproyecto - Actividad"]
    end

    subgraph sub_firmantes ["Proceso B: Configuración Padrón de Firmantes EECC (HU-FIJ-010)"]
        start_b["🟢 Inicio: Mantenimiento Padrón Firmantes EECC"]
        grilla_eecc["📋 Grilla Interactiva con Búsqueda Reactiva de Usuarios"]
        accion_inline{"❓ ¿Acción sobre Registro EECC?"}
        btn_nuevo_firmante["➕ Clic 'NUEVO Firmante'"]
        btn_lapiz["✏️ Clic Icono Lápiz (Desbloqueo Fila Inline)"]
        edicion_inline["📝 Edición Directa en Grilla:<br>- EECC (9 Contratistas homologadas)<br>- Tipo Planta (Externa / Interna)<br>- Checkboxes Ámbitos: Despliegue, Operaciones, Calidad Red<br>- Estado: ACTIVO / INACTIVO"]
        val_ambitos{"❓ ¿Tiene al menos 1 ámbito marcado si está ACTIVO?<br>(RN-FIJ-033)"}
        err_ambitos["⚠️ Bloqueo: Debe asignar mínimo 1 ámbito operativo (MSG-FIJ-033)"]
        guardar_inline["💾 Guardar Fila Inline (Padrón Habilitado MSG-FIJ-033)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        end_node["🔴 Fin del Proceso de Configuración"]
    end

    %% Secuencia Proceso A
    start_a --> sel_subp
    sel_subp --> btn_nueva_act
    btn_nueva_act --> form_asoc
    form_asoc --> val_dup_act
    val_dup_act -- "Duplicada" --> err_dup_act
    err_dup_act --> end_node
    val_dup_act -- "Conforme" --> proc_guardar_act
    proc_guardar_act --> end_node

    %% Secuencia Proceso B
    start_b --> grilla_eecc
    grilla_eecc --> accion_inline
    accion_inline -- "Nuevo Registro" --> btn_nuevo_firmante
    btn_nuevo_firmante --> edicion_inline
    accion_inline -- "Editar Inline" --> btn_lapiz
    btn_lapiz --> edicion_inline

    edicion_inline --> val_ambitos
    val_ambitos -- "Sin Ámbitos" --> err_ambitos
    err_ambitos --> end_node
    val_ambitos -- "Conforme" --> guardar_inline
    guardar_inline --> end_node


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

    U->>FE: 1. Navega a /mantenimientoactividadesyfirmanteseecc e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_mantenimiento/C_proyecto.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientoactividadesyfirmanteseecc)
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

> **Identificador del Flujo:** `FLUJO-FIJ-MANTENIMIENTO-ACTIVIDADES-FIRMANTES-EECC`  
> **Dominio de Negocio:** `fija` (Red Fija / Configuración y Mantenimiento)  
> **Sistema Orquestador:** `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-009`, `HU-FIJ-010`  
> **Reglas Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-FIJ-020`, `RN-FIJ-024`, `RN-FIJ-028`, `RN-FIJ-032`, `RN-FIJ-033`

---
#### 9.9.1 Objetivo y Alcance del Proceso

### 9.1.1 Objetivo
Establecer la especificación funcional oficial para los módulos administrativos de mantenimiento y configuración de Red Fija:
1. **Mantenimiento de la Matriz M:N de Actividades Técnicas por Subproyecto (`HU-FIJ-009`):** Gobernanza y asignación del catálogo estandarizado de partidas/tareas de campo por tipología de subproyecto, aplicando la regla de unicidad (`RN-FIJ-032`).
2. **Configuración y Gobierno del Padrón de Firmantes EECC (`HU-FIJ-010`):** Grilla interactiva con soporte de edición inline para el alta, actualización directa y control de vigencia de los representantes de contratas, validando la asignación obligatoria de al menos un ámbito operativo (`Despliegue`, `Operaciones`, `Calidad Red`) para mantener estado `ACTIVO` (`RN-FIJ-033`).

*Nota de Deslinde Operativo:* El proceso transaccional de suscripción y firma digital multinivel (N1 EECC $\rightarrow$ N2 Supervisor $\rightarrow$ N3 Jefe TDP $\rightarrow$ N4 Gerente) sobre Solicitudes de OC se encuentra especificado en el flujo operativo [`02_contexto/flujos/fija/firma_digital_pdt_acta.md`](firma_digital_pdt_acta.md) (`HU-FIJ-026`).

### 9.1.2 Alcance
Aplica a los **Gestores de Ingeniería**, **Administradores de Seguridad** y **Representantes de Empresas Colaboradoras (EECC)**. Comprende la gestión del catálogo de 6 actividades estándar por subproyecto y el mantenimiento del padrón de firmantes habilitados que consume el motor de firma digital.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor Ingeniería | Admin Seguridad | Firmante EECC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Selección de Subproyecto y Catálogo (`HU-FIJ-009`)** | **A / R** | I | - | C |
| **2. Asociación M:N de Actividad Técnica (`HU-FIJ-009`)** | **A / R** | I | - | **A (Unicidad RN-FIJ-032)** |
| **3. Carga y Filtro de Grilla Firmantes EECC (`HU-FIJ-010`)** | I | **A / R** | C | C |
| **4. Edición Inline (EECC, Planta, Ámbitos, Estado)** | I | **A / R** | C | **A (Ámbitos RN-FIJ-033)** |
| **5. Habilitación en Padrón Oficial para Firma Digital** | I | **A / R** | **R (Consulta)** | **A (Persistencia)** |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales del dominio Fija:

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_actividades` | Gestor de Ingeniería | `ID: 41 - GESTOR` / `ID: 4 - ADMINISTRADOR` | **A / R (Partidas)** | `fija:matrix:write` |
| `sub_firmantes` | Admin Seguridad / EECC | `ID: 4 - ADMINISTRADOR` / `ID: 5 - EECC` | **A / R (Padrón)** | `fija:padron:write` |
| `sub_hublean` | HubLean (Sistema Core) | `Sistema Core` | **C / A (C.U.)** | `fija:validation:execute` |

---

## 1.4 Marco Habilitador para Desarrollo Colaborativo Multi-Contribuidor (Git)

Los documentos de flujo en `02_contexto/flujos/` son **artefactos vivos en Git**. Este estándar permite a cualquier miembro del equipo refinar y expandir información respetando las 5 Secciones Canónicas.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_actividades ["Proceso A: Mantenimiento Matriz de Actividades por Subproyecto (HU-FIJ-009)"]
        start_a["🟢 Inicio: Mantenimiento Actividad por Subproyecto"]
        sel_subp["📋 Seleccionar Subproyecto en Dropdown Filtro"]
        btn_nueva_act["➕ Clic 'NUEVA ACTIVIDAD'"]
        form_asoc["📝 Seleccionar Actividad del Catálogo (6 Tareas Estándar)"]
        val_dup_act{"❓ ¿Actividad ya asociada al Subproyecto?<br>(RN-FIJ-032)"}
        err_dup_act["⚠️ Bloqueo: Asociación duplicada no permitida (MSG-FIJ-032)"]
        proc_guardar_act["💾 Persistir Relación M:N Subproyecto - Actividad"]
    end

    subgraph sub_firmantes ["Proceso B: Configuración Padrón de Firmantes EECC (HU-FIJ-010)"]
        start_b["🟢 Inicio: Mantenimiento Padrón Firmantes EECC"]
        grilla_eecc["📋 Grilla Interactiva con Búsqueda Reactiva de Usuarios"]
        accion_inline{"❓ ¿Acción sobre Registro EECC?"}
        btn_nuevo_firmante["➕ Clic 'NUEVO Firmante'"]
        btn_lapiz["✏️ Clic Icono Lápiz (Desbloqueo Fila Inline)"]
        edicion_inline["📝 Edición Directa en Grilla:<br>- EECC (9 Contratistas homologadas)<br>- Tipo Planta (Externa / Interna)<br>- Checkboxes Ámbitos: Despliegue, Operaciones, Calidad Red<br>- Estado: ACTIVO / INACTIVO"]
        val_ambitos{"❓ ¿Tiene al menos 1 ámbito marcado si está ACTIVO?<br>(RN-FIJ-033)"}
        err_ambitos["⚠️ Bloqueo: Debe asignar mínimo 1 ámbito operativo (MSG-FIJ-033)"]
        guardar_inline["💾 Guardar Fila Inline (Padrón Habilitado MSG-FIJ-033)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        end_node["🔴 Fin del Proceso de Configuración"]
    end

    %% Secuencia Proceso A
    start_a --> sel_subp
    sel_subp --> btn_nueva_act
    btn_nueva_act --> form_asoc
    form_asoc --> val_dup_act
    val_dup_act -- "Duplicada" --> err_dup_act
    err_dup_act --> end_node
    val_dup_act -- "Conforme" --> proc_guardar_act
    proc_guardar_act --> end_node

    %% Secuencia Proceso B
    start_b --> grilla_eecc
    grilla_eecc --> accion_inline
    accion_inline -- "Nuevo Registro" --> btn_nuevo_firmante
    btn_nuevo_firmante --> edicion_inline
    accion_inline -- "Editar Inline" --> btn_lapiz
    btn_lapiz --> edicion_inline

    edicion_inline --> val_ambitos
    val_ambitos -- "Sin Ámbitos" --> err_ambitos
    err_ambitos --> end_node
    val_ambitos -- "Conforme" --> guardar_inline
    guardar_inline --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Ingeniería
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Mantenimiento y Configuración de Actividades y Padrón de Firmantes EECC
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
#### 9.9.3 Matriz de Estados, Atributos de Negocio y Transiciones

### 9.3.1 Desglose por Módulo Funcional

#### Módulo A: Mantenimiento Matriz M:N de Actividades Técnicas por Subproyecto (`HU-FIJ-009`)
- **Filtro de Subproyecto:** Selección interactiva por dropdown (ej. `ADECUACIONES MIGRACION URA SALAVERRY`).
- **Catálogo Estandarizado de 6 Actividades:**
  1. Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m.
  2. Desmontaje de Rack Newton.
  3. Desmontaje de Gabinete Cerrado.
  4. Retiro de Jumper Óptico x SITE.
  5. APAGADO DE EQUIPOS.
  6. TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS).
- **Regla de Unicidad M:N (`RN-FIJ-032`):** Impide asociar una misma actividad más de una vez a un mismo subproyecto.

#### Módulo B: Configuración Padrón de Firmantes EECC y Edición Inline (`HU-FIJ-010`)
- **Modo Edición Inline:** El icono de lápiz conmuta los campos de la grilla a dropdowns y checkboxes interactivos sin abrir modales.
- **Segmentación por Ámbitos Operativos (`RN-FIJ-033`):**
  - **Despliegue:** Obras de modernización e infraestructura.
  - **Operaciones:** Mantenimiento preventivo, correctivo y atención de averías.
  - **Calidad Red:** Monitoreo y reflectometría de fibra óptica.
- **Integración con Motor de Firma Digital:** El padrón habilitado es consultado en tiempo real durante la Firma N1 EECC especificada en [`firma_digital_pdt_acta.md`](firma_digital_pdt_acta.md).

### 9.3.2 Matriz de Atributos Funcionales de Interfaz
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Subproyecto Seleccionado** | Dropdown Catálogo | **Sí** | Tab Actividades | Gestor Ingeniería | Filtro M:N por subproyecto (`RN-FIJ-032`) |
| **Actividad Estándar** | Dropdown (6 Partidas) | **Sí** | Modal Asociación | Gestor Ingeniería | Catálogo de partidas aprobadas |
| **Usuario Contrata (EECC)** | Buscador / Dropdown | **Sí** | Grilla Firmantes | Admin Seguridad | Usuario registrado en sistema |
| **Empresa Colaboradora (EECC)** | Dropdown Catálogo | **Sí** | Grilla Firmantes | Admin Seguridad | 9 Contratistas homologadas (`RN-GLO-005`) |
| **Tipo de Planta** | Enum (Externa / Interna) | **Sí** | Grilla Firmantes | Admin Seguridad | Clasificación técnica de red |
| **Checkboxes Ámbitos** | Boolean (Multi-Select) | **Sí** (Min. 1) | Grilla Firmantes | Admin Seguridad | `Despliegue`, `Operaciones`, `Calidad Red` (`RN-FIJ-033`) |
| **Estado Firmante** | Enum (`ACTIVO` / `INACTIVO`) | **Sí** | Grilla Firmantes | Admin Seguridad | Habilitación en motor de firmas (`RN-FIJ-020`) |

### 9.3.3 Acciones UI y Eventos Disparadores
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `TAB_ACTIVIDADES` | Botón `[NUEVA ACTIVIDAD]` | Gestor Ingeniería | `ACTIVIDAD_ASOCIADA` | `fija.actividad_subproyecto.asociada` |
| `TAB_FIRMANTE_EECC` | Icono Lápiz `[Editar Inline]` | Admin Seguridad | `FILA_EDITABLE` | `fija.firmante_eecc.editando` |
| `FILA_EDITABLE` | Botón `[Guardar Inline]` | Admin Seguridad | `FIRMANTE_HABILITADO` | `fija.firmante_eecc.guardado` |
| `GRILLA_FIRMANTES` | Toggle `[Estado INACTIVO]` | Admin Seguridad | `FIRMANTE_BLOQUEADO` | `fija.firmante_eecc.inactivado` |

### 9.3.4 Escenarios de Excepción
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar asociar una actividad duplicada al mismo subproyecto. | Bloquea la inserción M:N. | `MSG-FIJ-032` |
| `EXC-02` | Intentar guardar un firmante en estado `ACTIVO` sin marcar ámbitos. | Bloquea la edición inline. | `MSG-FIJ-033` |
| `EXC-03` | Firmante `INACTIVO` intenta ingresar a la bandeja de firma de actas. | Motor de firma bloquea el acceso en N1. | `MSG-FIJ-020` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

| Sistema Destino / Origen | Evento / Integración | Protocolo / Canal | Efecto en Fallo / Resiliencia |
| :--- | :--- | :---: | :--- |
| **Motor de Firma Digital ([`firma_digital_pdt_acta.md`](firma_digital_pdt_acta.md))** | Validación de Padrón EECC en Nivel 1 de Firma | API Síncrona Interna | Bloqueo de firma N1 si el firmante no está activo |
| **AWS MSK (Kafka)** | Tópicos `fija.actividad_subproyecto.v1` y `fija.firmante_eecc.v1` | Async Kafka Event | Patrón Outbox en PostgreSQL Aurora |

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-020`, `RN-FIJ-024`, `RN-FIJ-028`, `RN-FIJ-032`, `RN-FIJ-033`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-005`).