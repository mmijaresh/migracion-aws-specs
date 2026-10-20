---
flow_id: FLUJO-FIJ-REGISTRO-PO-MO
name: "Flujo Oficial de Registro de Orden de Pedido (PO) de Mano de Obra por Estación"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
parent_epic: HL-133
child_stories:
  - HU-FIJ-032
participants:
  - Gestor Integratel / Gestor de Obra
  - Empresa Colaboradora (EECC)
  - HubLean (Sistema Orquestador)
  - GETEC / SAP ERP Finanzas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-005
  - RN-FIJ-010
  - RN-FIJ-048
  - RN-FIJ-053
---

# Flujo Oficial de Registro de Orden de Pedido (PO) de Mano de Obra por Estación

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-PO-MO`  
> **Dominio de Negocio:** `fija` (Registro de POs y Costeo de Mano de Obra)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-032`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-010`, `RN-FIJ-048`, `RN-FIJ-053`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica del proceso de **Registro de Orden de Pedido (PO) de Mano de Obra (`MO_*`)**, accionado desde la sub-tarjeta de Área en las Estaciones Técnicas de la Consola de Detalle de Obra (`rePoMo`). Gobierna la selección de partidas de baremo homologadas, el ingreso de metrados, la evaluación de la tolerancia porcentual de costo (`RN-FIJ-048`), el desvío a solicitud de excesos (`exParMO`), el guardado transaccional (`saPoMo`) y la actualización final (`upFiPoMo`).

### 1.2 Alcance
Aplica a todos los **Gestores Integratel**, **Gestores de Obra** y **Supervisores de Contrata** autorizados para cotizar mano de obra en Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | Gestor Integratel | Gestor GETEC | EECC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Clic en Área MO_* de Estación Técnica** | **A / R** | C | I | **C** (Abre Formulario rePoMo) |
| **2. Selección de Partidas y Metrados de Baremo** | **A / R** | C | I | **A** (Cálculo Dinámico Subtotal) |
| **3. Evaluación de Tolerancia de Costo (RN-FIJ-048)** | **A / R** | C | I | **A** (Detección Exceso exParMO) |
| **4. Guardado (saPoMo) y Confirmación de Solicitud OC** | I | **A** | I | **A / R** (Persistencia y Notificación SAP) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:manage` |
| `sub_getec` | Gestor GETEC | `ID: 97 - GESTOR GETEC` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Gestor de Obra"]
        start_node(["🟢 Inicio: Clic en Área MO_* de Estación en Detalle Obra"])
        act_sel_partidas["📋 Seleccionar Partidas de Baremo Homologadas para la Estación"]
        act_ing_metrado["✍️ Ingresar Metrado / Cantidades Proyectadas por Tarea"]
    end

    subgraph sub_orquestador ["Sistema Orquestador: HubLean Core"]
        gw_eval_tolerancia{"❓ ¿Excede Umbral de Tolerancia de Costo MO?<br>(RN-FIJ-048)"}
        act_exparmo["⚠️ Activar Solicitud de Exceso de Partidas (exParMO)<br>e Ingresar Sustento Obligatorio"]
        act_block_exceso["🔒 Registrar solicitud_exceso_obra (estado_valida IS NULL)<br>y Desviar a Bandeja GETEC (RN-FIJ-053)"]
        act_save_pomo["⚙️ Persistir PO MO en planobra_po (flg_tipo_area=2)<br>y Detalle en detalleplan (saPoMo)"]
        act_sync_sap["🔄 Emitir Solicitud de Orden de Compra (OC) hacia SAP ERP"]
        end_node(["🟢 Fin: PO de Mano de Obra Registrada con Éxito"])
    end

    start_node --> act_sel_partidas
    act_sel_partidas --> act_ing_metrado
    act_ing_metrado --> gw_eval_tolerancia

    gw_eval_tolerancia -- "SÍ (Excede Umbral > 5.00%)" --> act_exparmo
    act_exparmo --> act_block_exceso
    act_block_exceso --> end_node

    gw_eval_tolerancia -- "NO (Dentro del Limite)" --> act_save_pomo
    act_save_pomo --> act_sync_sap
    act_sync_sap --> end_node
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Gestor de Obra
    participant UI as Formulario Registro PO MO (UI)
    participant CORE as HubLean Core Service
    participant BD as PostgreSQL Aurora Serverless v2
    participant SAP as GETEC / SAP ERP Finanzas

    U->>UI: 1. Clic en hipervínculo MO_* en Tarjeta de Estación (Endpoint rePoMo)
    UI->>CORE: 2. Solicita catálogo de partidas de baremo homologadas por estación
    CORE->>BD: 3. Consulta partidas_subproyecto_estacion y precios unitarios
    BD-->>CORE: 4. Retorna catálogo de partidas MO
    CORE-->>UI: 5. Despliega Formulario de Registro de PO MO
    
    U->>UI: 6. Selecciona partidas, ingresa metrados y hace clic en Guardar
    UI->>CORE: 7. Solicita persistencia (Endpoint saPoMo)
    CORE->>CORE: 8. Evalúa umbral de variación y tolerancia de costo (RN-FIJ-048)
    
    alt Excede Umbral de Tolerancia MO
        CORE-->>UI: 9. Requiere Solicitud de Exceso (Endpoint exParMO)
        U->>UI: 10. Ingresa sustento obligatorio de exceso y confirma
        UI->>CORE: 11. Envía solicitud de exceso
        CORE->>BD: 12. Inserta solicitud_exceso_obra (estado_valida IS NULL)
        CORE-->>UI: 13. Muestra notificación "Solicitud de Exceso registrada para aprobación de GETEC"
    else Dentro de Tolerancia Válida
        CORE->>BD: 14. Inserta planobra_po (flg_tipo_area=2) y detalleplan
        CORE->>SAP: 15. Emite Solicitud de Orden de Compra de Mano de Obra
        SAP-->>CORE: 16. Confirma solicitud de OC registrada
        CORE-->>UI: 17. Muestra notificación "PO de Mano de Obra registrada con éxito"
    end
```

---

## 3. Matriz de Estados y Transiciones Operativas

### 3.1 Matriz de Estados de PO Mano de Obra

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Negocio |
| :--- | :--- | :--- | :--- |
| *No Creada* | Confirmación de Formulario `rePoMo` (`saPoMo`) | `PO_REGISTRADO` (Estado 1) | Sin excesos de tolerancia (`RN-FIJ-048`). |
| *No Creada* | Detección de Exceso en `saPoMo` (`exParMO`) | `PENDIENTE_EXCESO` | Excede tolerancia de costo MO. Requiere aprobación GETEC (`RN-FIJ-053`). |
| `PO_REGISTRADO` | Confirmación Final de Ejecución (`upFiPoMo`) | `PO_PREAPROBADO` (Estado 2) | Verificación de metrados ejecutados en campo. |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP ERP Finanzas:** Registro de Solicitud de Orden de Compra (OC) y control presupuestal.
- **AWS MSK (Eventos Kafka):** Publicación del evento `fija.po_mo.creada.v1`.

---

## 5. Reglas de Negocio Vinculadas

* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-GLO-001`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-010`, `RN-FIJ-048`, `RN-FIJ-053`).
