---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Porcentaje Oc"
domain: "fija"
subdomain: "mantenimiento"
route: "N/A"
controller: "controllers/cf_mantenimiento/C_mantenimiento_porcentaje_oc.php"
view: "views/vf_mantenimiento/v_mantenimiento_porcentaje_oc.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_PORCENTAJE_OC"
parent_flow: "02_contexto/flujos/fija/mantenimiento.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: N/A
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_PORCENTAJE_OC"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-048
participants:
  - Analista de Finanzas / GETEC
  - HubLean (Sistema Orquestador)
  - Gestor de Obra
---


# Flujo Oficial de Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra

> **Identificador del Flujo:** `FLUJO-FIJ-PORCENTAJE-OC`  
> **Dominio de Negocio:** `fija` (Red Fija / Gobernanza Presupuestal & Variación de OC)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-025`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-048`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO), garantizando que las solicitudes que superen el límite configurado se desvíen automáticamente al circuito de quiebre presupuestal para revisión de GETEC / Finanzas.

### 1.2 Alcance
Aplica a los analistas del área de **Finanzas / GETEC**, **Administradores de Red Fija** y al motor transaccional de generación de OC en **HubLean**.

### 1.3 Matriz RACI y Mapeo RBAC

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

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_finanzas ["Actor: Analista de Finanzas / GETEC"]
        A["🟢 Inicio: Mantenimiento Porcentaje OC"]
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
    
    st_quiebre_presu & st_pasa_oc --> F["🔴 Fin Mantenimiento Porcentaje OC"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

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

## 3. Matriz de Estados y Transiciones Operativas

| Operación / Evaluación | Actor | Condición Funcional | Estado Resultante / Salida |
| :--- | :--- | :--- | :--- |
| `Configurar Porcentaje` | Analista Finanzas | Rango `0.00%` a `100.00%` (`RN-GLO-001`) | Umbral actualizado con auditoría delta (`RN-GLO-002`) |
| `Evaluación Variación <= Umbral` | Motor HubLean | Costo MO dentro del límite (`RN-FIJ-048`) | Pase directo a Aprobación Automática de OC |
| `Evaluación Variación > Umbral` | Motor HubLean | Costo MO excede el límite (`RN-FIJ-048`) | Desvío a Quiebre Presupuestal (Revisión GETEC) |

---

### 3.1 Parametrización del Porcentaje de Tolerancia (`HU-FIJ-025`)
- **Control de Tolerancia de Variación (`RN-FIJ-048`):** Establece el límite porcentual positivo (ej: 5.00%, 10.00%) sobre el costo base adjudicado de Mano de Obra (MO).
- **Evaluación Transaccional:** Al procesar solicitudes de OC o variaciones de costo, el sistema calcula la diferencia porcentual respecto al costo original. Si la variación excede el porcentaje configurado, desvía la obra a quiebre presupuestal.

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulo MIGO/ME21N):** Verificación de montos retenidos y emisión de cestas presupuestales.
- **AWS MSK:** Evento `fija.presupuesto.tolerancia_actualizada`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-048`).
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).

