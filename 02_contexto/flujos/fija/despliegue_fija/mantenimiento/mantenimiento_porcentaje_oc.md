---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_PORCENTAJE_OC"
name: "Mantenimiento Porcentaje Oc"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientoporcentajeoc"
controller: "controllers/cf_ejecucion/C_porcentaje.php"
view: "vf_ejecucion/v_porcentaje.php"
model: "mf_ejecucion/M_porcentaje.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-026"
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
# Mantenimiento Porcentaje Oc

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_PORCENTAJE_OC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_ejecucion/C_porcentaje.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientoporcentajeoc`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Mantenimiento Porcentaje Oc** (`/mantenimientoporcentajeoc`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_ejecucion/C_porcentaje.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientoporcentajeoc` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientoporcentajeoc)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_ejecucion/C_porcentaje.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_ejecucion/v_porcentaje.php) |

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
    subgraph sub_finanzas ["Actor: Analista de Finanzas / GETEC"]
        start_node["🟢 Inicio: Mantenimiento Porcentaje OC"]
        act_ingreso_pct["📋 Ingreso de Porcentaje de Tolerancia MO<br>(Valor decimal 0.00% a 100.00%)"]
        act_guardar_pct["💾 Guardar Configuración Presupuestal"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / Permiso 438 (RN-GLO-001)"}
        val_rango{"❓ Rango Numérico Válido:<br>0.00% <= Pct <= 100.00%"}
        proc_audit["📝 Registro de Auditoría Delta (RN-GLO-002)"]
        proc_pct_ok["✅ Actualización de Parámetro de Tolerancia (RN-FIJ-048)"]
        
        err_rango["⚠️ Error de Validación: MSG-ERR-001<br>Valor fuera de rango permitido"]
    end

    subgraph sub_obras ["Actor: Evaluación en Registro de Obras"]
        act_eval_oc["⚙️ Motor de Cotización OC:<br>¿Variación > Porcentaje Parametrizado?"]
        st_quiebre_presu["🏷️ Estado: Quiebre Presupuestal<br>Requiere aprobación de GETEC"]
        st_pasa_oc["🏷️ Estado: Aprobación Automática OC"]
    end

    start_node --> val_sec
    val_sec --> act_ingreso_pct
    act_ingreso_pct --> act_guardar_pct
    act_guardar_pct --> val_rango
    
    val_rango -- "Inválido" --> err_rango
    err_rango --> act_ingreso_pct
    
    val_rango -- "Válido" --> proc_audit
    proc_audit --> proc_pct_ok
    
    proc_pct_ok --> act_eval_oc
    act_eval_oc -- "Excede Tolerancia" --> st_quiebre_presu
    act_eval_oc -- "Dentro de Tolerancia" --> st_pasa_oc
    
    st_quiebre_presu & st_pasa_oc --> end_node["🔴 Fin Mantenimiento Porcentaje OC"]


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

    U->>FE: 1. Navega a /mantenimientoporcentajeoc e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_ejecucion/C_porcentaje.php` y modelo `mf_ejecucion/M_porcentaje.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientoporcentajeoc)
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

> **Identificador del Flujo:** `FLUJO-FIJ-PORCENTAJE-OC`  
> **Dominio de Negocio:** `fija` (Red Fija / Gobernanza Presupuestal & Variación de OC)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-025`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-048`

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO), garantizando que las solicitudes que superen el límite configurado se desvíen automáticamente al circuito de quiebre presupuestal para revisión de GETEC / Finanzas.

### 9.1.2 Alcance
Aplica a los analistas del área de **Finanzas / GETEC**, **Administradores de Red Fija** y al motor transaccional de generación de OC en **HubLean**.

### 9.1.3 Matriz RACI y Mapeo RBAC

#### 1.3.1 Matriz RACI

| Actividad Operativa / Fase | Analista Finanzas / GETEC | Gestor de Obra | HubLean (Sistema) |
| :--- | :---: | :---: | :---: |
| **1. Configuración del Porcentaje de Tolerancia MO** | **A / R** | I | **C** |
| **2. Evaluación Transaccional de Variación de Costo OC** | I | I | **A / R** |
| **3. Desvío Automático a Quiebre Presupuestal (> Umbral)** | I | **R** | **A / R** |
| **4. Aprobación Expresa de Exceso por GETEC** | **A / R** | I | **C** |

#### 1.3.2 Mapeo RBAC
* **Analista de Finanzas / GETEC:** Requiere Permiso RBAC activo para parametrización de umbrales presupuestales (`RN-GLO-001`).
* **HubLean:** Orquestador de validaciones decimales (`0.00%` a `100.00%`) y auditoría delta inmutable (`RN-GLO-002`).

---
#### 9.9.2 Diagrama de Proceso Funcional (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_finanzas ["Actor: Analista de Finanzas / GETEC"]
        start_node["🟢 Inicio: Mantenimiento Porcentaje OC"]
        act_ingreso_pct["📋 Ingreso de Porcentaje de Tolerancia MO<br>(Valor decimal 0.00% a 100.00%)"]
        act_guardar_pct["💾 Guardar Configuración Presupuestal"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_sec{"🔐 Validación RBAC / Permiso 438 (RN-GLO-001)"}
        val_rango{"❓ Rango Numérico Válido:<br>0.00% <= Pct <= 100.00%"}
        proc_audit["📝 Registro de Auditoría Delta (RN-GLO-002)"]
        proc_pct_ok["✅ Actualización de Parámetro de Tolerancia (RN-FIJ-048)"]
        
        err_rango["⚠️ Error de Validación: MSG-ERR-001<br>Valor fuera de rango permitido"]
    end

    subgraph sub_obras ["Actor: Evaluación en Registro de Obras"]
        act_eval_oc["⚙️ Motor de Cotización OC:<br>¿Variación > Porcentaje Parametrizado?"]
        st_quiebre_presu["🏷️ Estado: Quiebre Presupuestal<br>Requiere aprobación de GETEC"]
        st_pasa_oc["🏷️ Estado: Aprobación Automática OC"]
    end

    start_node --> val_sec
    val_sec --> act_ingreso_pct
    act_ingreso_pct --> act_guardar_pct
    act_guardar_pct --> val_rango
    
    val_rango -- "Inválido" --> err_rango
    err_rango --> act_ingreso_pct
    
    val_rango -- "Válido" --> proc_audit
    proc_audit --> proc_pct_ok
    
    proc_pct_ok --> act_eval_oc
    act_eval_oc -- "Excede Tolerancia" --> st_quiebre_presu
    act_eval_oc -- "Dentro de Tolerancia" --> st_pasa_oc
    
    st_quiebre_presu & st_pasa_oc --> end_node["🔴 Fin Mantenimiento Porcentaje OC"]
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Analista de Finanzas / GETEC
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
#### 9.9.3 Matriz de Estados y Transiciones Operativas

| Operación / Evaluación | Actor | Condición Funcional | Estado Resultante / Salida |
| :--- | :--- | :--- | :--- |
| `Configurar Porcentaje` | Analista Finanzas | Rango `0.00%` a `100.00%` (`RN-GLO-001`) | Umbral actualizado con auditoría delta (`RN-GLO-002`) |
| `Evaluación Variación <= Umbral` | Motor HubLean | Costo MO dentro del límite (`RN-FIJ-048`) | Pase directo a Aprobación Automática de OC |
| `Evaluación Variación > Umbral` | Motor HubLean | Costo MO excede el límite (`RN-FIJ-048`) | Desvío a Quiebre Presupuestal (Revisión GETEC) |

---

### 9.3.1 Parametrización del Porcentaje de Tolerancia (`HU-FIJ-025`)
- **Control de Tolerancia de Variación (`RN-FIJ-048`):** Establece el límite porcentual positivo (ej: 5.00%, 10.00%) sobre el costo base adjudicado de Mano de Obra (MO).
- **Evaluación Transaccional:** Al procesar solicitudes de OC o variaciones de costo, el sistema calcula la diferencia porcentual respecto al costo original. Si la variación excede el porcentaje configurado, desvía la obra a quiebre presupuestal.

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulo MIGO/ME21N):** Verificación de montos retenidos y emisión de cestas presupuestales.
- **AWS MSK:** Evento `fija.presupuesto.tolerancia_actualizada`.

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-048`).
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).