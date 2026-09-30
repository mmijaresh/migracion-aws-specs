---
flow_id: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
name: "Flujo Oficial de Matriz de Actividades y Padrón de Firmantes EECC"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/actividadesyfirmanteseecc"
controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-010"
  - "HU-FIJ-016"
  - "HU-FIJ-017"
  - "HU-FIJ-018"
  - "HU-FIJ-019"
  - "HU-FIJ-020"
  - "HU-FIJ-021"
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
# Flujo Oficial de Matriz de Actividades y Padrón de Firmantes EECC

> **Identificador del Flujo:** `FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/actividadesyfirmanteseecc`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Matriz de Actividades y Padrón de Firmantes EECC** (`/actividadesyfirmanteseecc`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/actividadesyfirmanteseecc` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/actividadesyfirmanteseecc)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_actividades ["Proceso A: Matriz de Actividades Técnicas (HU-FIJ-009)"]
        start_a["🟢 Inicio: Tab ACTIVIDAD POR SUBPROYECTO"] --> sel_subp["📋 Seleccionar Subproyecto en Filtro"]
        sel_subp --> btn_nueva_act["➕ Clic 'NUEVO ACTIVIDAD'"]
        btn_nueva_act --> form_asoc["📝 Seleccionar Actividad del Catálogo (6 tareas estándar)"]
        form_asoc --> val_dup_act{"❓ ¿Actividad ya asociada?<br>(RN-FIJ-032)"}
        val_dup_act -- "Duplicada" --> err_dup_act["⚠️ Rechazar Asociación Duplicada"]
        val_dup_act -- "No Duplicada" --> proc_guardar_act["💾 Persistir Relación M:N (MSG-FIJ-032)"]
    end

    subgraph sub_firmantes ["Proceso B: Padrón de Firmantes EECC (HU-FIJ-010)"]
        start_b["🟢 Inicio: Tab FIRMA EECC"] --> grilla_eecc["📋 Grilla con Búsqueda Reactiva de Usuarios"]
        grilla_eecc --> accion_inline{"❓ ¿Acción sobre Registro?"}
        
        accion_inline -- "Nuevo Usuario" --> btn_nuevo_firmante["➕ Clic 'NUEVO' Firmante"]
        accion_inline -- "Editar Inline" --> btn_lapiz["✏️ Clic Lápiz (Desbloqueo Fila)"]
        
        btn_lapiz --> edicion_inline["📝 Edición Directa en Grilla:<br>- EECC (9 Contratistas)<br>- Tipo Planta (Externa/Interna)<br>- Checkboxes Ámbitos: Despliegue, Operaciones, Calidad Red<br>- Estado: ACTIVO/INACTIVO"]
        edicion_inline --> val_ambitos{"❓ ¿Tiene al menos 1 ámbito si está ACTIVO?<br>(RN-FIJ-033)"}
        
        val_ambitos -- "Sin Ámbitos" --> err_ambitos["⚠️ Bloqueo: Debe asignar mínimo 1 ámbito"]
        val_ambitos -- "Válido" --> guardar_inline["💾 Guardar Fila Inline (MSG-FIJ-033)"]
    end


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

    U->>FE: 1. Navega a /actividadesyfirmanteseecc e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/actividadesyfirmanteseecc)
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

> **Identificador del Flujo:** `FLUJO-FIJ-ACTIVIDADES-FIRMANTES-EECC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-009`, `HU-FIJ-010`  
> **Reglas de Negocio Asociadas:** `RN-GLO-002`, `RN-GLO-005`, `RN-FIJ-020`, `RN-FIJ-024`, `RN-FIJ-028`, `RN-FIJ-032`, `RN-FIJ-033`

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Definir los flujos operativos especializados para:
1. La administración de la **Matriz M:N de Actividades Técnicas por Subproyecto**, gobernando qué tareas estandarizadas de campo pueden ejecutarse y liquidarse en cada tipología de subproyecto.
2. La gobernanza del **Padrón de Firmantes de Contratas (EECC)**, mediante una grilla interactiva con soporte de edición en línea (*inline*), segmentando los permisos de firma digital según el tipo de planta y ámbitos operativos (`Despliegue`, `Operaciones`, `Calidad Red`).

### 9.1.2 Alcance
Aplica transversalmente a los equipos de **Ingeniería**, **Seguridad y Control de Acceso**, **Gestores Integratel** y a los usuarios de las **Empresas Colaboradoras (EECC)**.

---
#### 9.9.2 Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_actividades ["Proceso A: Matriz de Actividades Técnicas (HU-FIJ-009)"]
        start_a["🟢 Inicio: Tab ACTIVIDAD POR SUBPROYECTO"] --> sel_subp["📋 Seleccionar Subproyecto en Filtro"]
        sel_subp --> btn_nueva_act["➕ Clic 'NUEVO ACTIVIDAD'"]
        btn_nueva_act --> form_asoc["📝 Seleccionar Actividad del Catálogo (6 tareas estándar)"]
        form_asoc --> val_dup_act{"❓ ¿Actividad ya asociada?<br>(RN-FIJ-032)"}
        val_dup_act -- "Duplicada" --> err_dup_act["⚠️ Rechazar Asociación Duplicada"]
        val_dup_act -- "No Duplicada" --> proc_guardar_act["💾 Persistir Relación M:N (MSG-FIJ-032)"]
    end

    subgraph sub_firmantes ["Proceso B: Padrón de Firmantes EECC (HU-FIJ-010)"]
        start_b["🟢 Inicio: Tab FIRMA EECC"] --> grilla_eecc["📋 Grilla con Búsqueda Reactiva de Usuarios"]
        grilla_eecc --> accion_inline{"❓ ¿Acción sobre Registro?"}
        
        accion_inline -- "Nuevo Usuario" --> btn_nuevo_firmante["➕ Clic 'NUEVO' Firmante"]
        accion_inline -- "Editar Inline" --> btn_lapiz["✏️ Clic Lápiz (Desbloqueo Fila)"]
        
        btn_lapiz --> edicion_inline["📝 Edición Directa en Grilla:<br>- EECC (9 Contratistas)<br>- Tipo Planta (Externa/Interna)<br>- Checkboxes Ámbitos: Despliegue, Operaciones, Calidad Red<br>- Estado: ACTIVO/INACTIVO"]
        edicion_inline --> val_ambitos{"❓ ¿Tiene al menos 1 ámbito si está ACTIVO?<br>(RN-FIJ-033)"}
        
        val_ambitos -- "Sin Ámbitos" --> err_ambitos["⚠️ Bloqueo: Debe asignar mínimo 1 ámbito"]
        val_ambitos -- "Válido" --> guardar_inline["💾 Guardar Fila Inline (MSG-FIJ-033)"]
    end
```

---
#### 9.9.3 Descripción Detallada de los Pasos

### 9.3.1 Matriz de Actividades Técnicas por Subproyecto (`HU-FIJ-009`)
- **Filtro de Subproyecto:** Selección por dropdown (ej. `ADECUACIONES MIGRACION URA SALAVERRY`).
- **Catálogo de 6 Actividades Mapeadas:**
  1. Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m.
  2. Desmontaje de Rack Newton.
  3. Desmontaje de Gabinete Cerrado.
  4. Retiro de Jumper Óptico x SITE.
  5. APAGADO DE EQUIPOS.
  6. TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS).
- **Regla de Unicidad M:N (`RN-FIJ-032`):** Se valida que una actividad no se duplique dentro de un mismo subproyecto.

### 9.3.2 Padrón de Firmantes EECC y Edición Inline (`HU-FIJ-010`)
- **Modo Edición Inline:** Al presionar el botón de editar en una fila, las celdas se convierten en controles interactivos sin abrir ventanas modales.
- **Segmentación por Ámbitos (`RN-FIJ-033`):**
  - **Despliegue:** Obras de modernización e infraestructura.
  - **Operaciones:** Mantenimiento preventivo y correctivo de planta.
  - **Calidad Red:** Monitoreo y aseguramiento de enlaces.
- **Integración con Acta de Certificación:** Al momento de certificar una obra (`RN-FIJ-020`, `RN-FIJ-024`), el motor de firmas verifica contra este padrón que el firmante EECC pertenezca a la contrata asignada y cuente con el ámbito correspondiente.