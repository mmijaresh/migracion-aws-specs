---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
name: "Mantenimiento Motivos Quiebre Robot"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientomotivosquiebrerobot"
controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-023"
  - "HU-FIJ-024"
  - "HU-FIJ-025"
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
# Mantenimiento Motivos Quiebre Robot

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientomotivosquiebrerobot`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Mantenimiento Motivos Quiebre Robot** (`/mantenimientomotivosquiebrerobot`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientomotivosquiebrerobot` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientomotivosquiebrerobot)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_gestor ["Actor: Gestor de Quiebres / Administrador (Perfil 102 / 4)"]
        start_node["🟢 Inicio: Mantenimiento de Quiebres"]
        gw_modo{"❓ ¿Selección de Módulo Operativo?"}
        
        act_rpa["📋 Módulo Robot RPA (HU-FIJ-023)<br>- Carga Grilla Equivalencias Robot<br>- Registro Nomenclatura Bot vs Motivo<br>- Indicador Alcance (Itemplan / OC)"]
        act_nobot["📋 Módulo Manual NoBot (HU-FIJ-024)<br>- Carga Catálogo Motivos Manuales<br>- Descripción Causal (PEP, Acta, etc)<br>- Responsable (GETEC/Despliegue/Ambos/Ninguno)<br>- Casilla Liberación Masiva"]
        
        act_guardar["💾 Guardar Configuración"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC Permiso 436/437 (RN-GLO-002)"}
        val_estado{"❓ Estado del Motivo:<br>ACTIVO vs INACTIVO"}
        proc_audit["📝 Registro de Auditoría Delta (RN-GLO-001)"]
        proc_cat_ok["✅ Actualización de Catálogo Maestro (RN-FIJ-046, RN-FIJ-047)"]
        proc_lib_masiva["⚙️ Motor de Presupuestos:<br>Destrabe Automático en Lote (RN-FIJ-046)"]
    end

    subgraph sub_bot ["Actor: Bot RPA / GETEC (Perfil 43 / 97)"]
        act_eval_bot["📋 Evaluación Desatendida Robot:<br>Encausalamiento de Obras según Nomenclatura"]
        act_quiebre_obra["🏷️ Estado: Opción Quiebre Activa en Obras"]
        end_node["🔴 Fin Mantenimiento Quiebres"]
    end

    start_node --> val_sec
    val_sec --> gw_modo
    
    gw_modo -- "Módulo Robot RPA (HU-FIJ-023)" --> act_rpa
    gw_modo -- "Módulo Manual NoBot (HU-FIJ-024)" --> act_nobot
    
    act_rpa & act_nobot --> act_guardar
    act_guardar --> val_estado
    
    val_estado -- "ACTIVO" --> proc_audit
    val_estado -- "INACTIVO" --> err_oculto["⚠️ Oculto en Formularios de Campo<br>No elegible para nuevas obras"]
    
    proc_audit --> proc_cat_ok
    proc_cat_ok --> act_eval_bot
    proc_cat_ok --> act_quiebre_obra
    proc_cat_ok --> proc_lib_masiva
    
    proc_lib_masiva --> end_node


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

    U->>FE: 1. Navega a /mantenimientomotivosquiebrerobot e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientomotivosquiebrerobot)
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

> **Identificador del Flujo:** `FLUJO-FIJ-MOTIVOS-QUIEBRE`  
> **Dominio de Negocio:** `fija` (Red Fija / Gobernanza & Automatización RPA)  
> **Sistema Orquestador:** `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-023`, `HU-FIJ-024`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-046`, `RN-FIJ-047`  

---
#### 9.9.1 Objetivo y Alcance del Proceso

### 9.1.1 Objetivo
Parametrizar, tipificar y gobernar el catálogo maestro de causales de interrupción de obras e Itemplans (Catálogo NoRobot) y la matriz de equivalencias de excepciones de automatización (Tipificación Robot RPA), asegurando la asignación del área responsable, el control de visibilidad (`ACTIVO`/`INACTIVO`) y el destrabe automático por disponibilidad presupuestal.

### 9.1.2 Alcance
Aplica a los analistas de **Red Fija (Perfil 92)**, **Gestión Económica (GETEC - Perfil 97)**, **Gestor de Quiebres (Perfil 102)** y la célula de **Automatización Robot RPA (Perfil 43/64)** para la gestión de quiebres manuales y automáticos. Acceso restringido vía RBAC con permisos `436` (Robot RPA) y `437` (NoBot Manual).

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Quiebres / Administrador (Perfil 102 / 4)"]
        start_node["🟢 Inicio: Mantenimiento de Quiebres"]
        gw_modo{"❓ ¿Selección de Módulo Operativo?"}
        
        act_rpa["📋 Módulo Robot RPA (HU-FIJ-023)<br>- Carga Grilla Equivalencias Robot<br>- Registro Nomenclatura Bot vs Motivo<br>- Indicador Alcance (Itemplan / OC)"]
        act_nobot["📋 Módulo Manual NoBot (HU-FIJ-024)<br>- Carga Catálogo Motivos Manuales<br>- Descripción Causal (PEP, Acta, etc)<br>- Responsable (GETEC/Despliegue/Ambos/Ninguno)<br>- Casilla Liberación Masiva"]
        
        act_guardar["💾 Guardar Configuración"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC Permiso 436/437 (RN-GLO-002)"}
        val_estado{"❓ Estado del Motivo:<br>ACTIVO vs INACTIVO"}
        proc_audit["📝 Registro de Auditoría Delta (RN-GLO-001)"]
        proc_cat_ok["✅ Actualización de Catálogo Maestro (RN-FIJ-046, RN-FIJ-047)"]
        proc_lib_masiva["⚙️ Motor de Presupuestos:<br>Destrabe Automático en Lote (RN-FIJ-046)"]
    end

    subgraph sub_bot ["Actor: Bot RPA / GETEC (Perfil 43 / 97)"]
        act_eval_bot["📋 Evaluación Desatendida Robot:<br>Encausalamiento de Obras según Nomenclatura"]
        act_quiebre_obra["🏷️ Estado: Opción Quiebre Activa en Obras"]
        end_node["🔴 Fin Mantenimiento Quiebres"]
    end

    start_node --> val_sec
    val_sec --> gw_modo
    
    gw_modo -- "Módulo Robot RPA (HU-FIJ-023)" --> act_rpa
    gw_modo -- "Módulo Manual NoBot (HU-FIJ-024)" --> act_nobot
    
    act_rpa & act_nobot --> act_guardar
    act_guardar --> val_estado
    
    val_estado -- "ACTIVO" --> proc_audit
    val_estado -- "INACTIVO" --> err_oculto["⚠️ Oculto en Formularios de Campo<br>No elegible para nuevas obras"]
    
    proc_audit --> proc_cat_ok
    proc_cat_ok --> act_eval_bot
    proc_cat_ok --> act_quiebre_obra
    proc_cat_ok --> proc_lib_masiva
    
    proc_lib_masiva --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Quiebres / Administrador
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Mantenimiento y Tipificación de Motivos de Quiebre
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
#### 9.9.3 Desglose de Procesos por Módulo Funcional

### 9.3.1 Módulo Robot RPA (`HU-FIJ-023`)
- **Matriz de Equivalencias (`RN-FIJ-047`):** Vincula la nomenclatura o expresión literal emitida por el bot de automatización de OC/GETEC con un motivo de quiebre maestro del sistema.
- **Indicador de Alcance de Excepción:** Define si la discrepancia del bot genera una interrupción bloqueante a nivel de `Itemplan` o a nivel de `Orden de Compra (OC)`.

### 9.3.2 Módulo Manual NoBot (`HU-FIJ-024`)

| Modo | Capacidad de Negocio | Actor Principal | Condición / Regla Aplicable | Estado Resultante / Acción Destino |
| :--- | :--- | :--- | :--- | :--- |
| **NoBot (`HU-FIJ-024`)** | Consulta Catálogo Manual | Gestor Quiebres (Perfil 102) | Requiere Permiso 437 | Carga de Catálogo NoBot con Responsables y Estados |
| **NoBot (`HU-FIJ-024`)** | Alta / Edición Motivo | Gestor / Administrador | Selección Responsable: `GETEC`, `Despliegue`, `Ambos`, `Ninguno` | Guardado en Catálogo Maestro NoBot (`RN-FIJ-046`) |
| **NoBot (`HU-FIJ-024`)** | Alternar Visibilidad | Gestor / Administrador | `ACTIVO` vs `INACTIVO` | `ACTIVO`: Visible en campo / `INACTIVO`: Oculto en formularios |
| **NoBot (`HU-FIJ-024`)** | Liberación Masiva | Motor Presupuestal / HubLean | Casilla `Liberación Masiva` = Marcada | Destrabe automático en lote ante fondos en bolsas PEP |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Bot RPA (Automatización GETEC):** Lectura desatendida de nomenclaturas para clasificación automática de excepciones.
- **Motor de Presupuestos SAP ERP:** Trazabilidad de bolsas PEP para activación del job de liberación masiva en lote.
- **AWS MSK (Eventos Kafka):** Publicación de eventos de dominio (`fija.motivo_quiebre.actualizado`).

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-046`, `RN-FIJ-047`).
* Reglas Globales: [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
* Glosario de Usuarios y RBAC: [`01_glosario/dominios/usuarios.md`](../../../01_glosario/dominios/usuarios.md) (Permisos `436` y `437`).