---
flow_id: FLUJO-FIJ-REGISTRO-PO-MAT
name: "Flujo Oficial de Registro de Orden de Pedido (PO) de Materiales por Estación"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
parent_epic: HL-133
child_stories:
  - HU-FIJ-031
participants:
  - Gestor Integratel / Gestor de Materiales
  - Empresa Colaboradora (EECC)
  - HubLean (Sistema Orquestador)
  - Almacén / SAP ERP Logística
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-005
  - RN-FIJ-013
  - RN-FIJ-056
  - RN-FIJ-057
---

# Flujo Oficial de Registro de Orden de Pedido (PO) de Materiales por Estación

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-PO-MAT`  
> **Dominio de Negocio:** `fija` (Registro de POs y Logística)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-031`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-013`, `RN-FIJ-056`, `RN-FIJ-057`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial del proceso de **Registro de Orden de Pedido (PO) de Materiales (`MAT_*`)**, accionado desde la sub-tarjeta de Área en las Estaciones Técnicas de la Consola de Detalle de Obra (`regIndiPO`). Gobierna la selección de kits de insumos homologados, la carga masiva mediante archivos Excel/CSV (`cargarArchivoPO`), la asignación de almacén de origen, la validación de cupo presupuestal y la emisión del Vale de Reserva en SAP ERP.

### 1.2 Alcance
Aplica a todos los **Gestores Integratel**, **Gestores de Materiales** y **Supervisores de EECC** autorizados para gestionar la provisión de materiales en Planta Externa e Interna.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | Gestor Integratel | Almacén / Logística | EECC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Clic en Área MAT_* de Estación Técnica** | **A / R** | C | I | **C** (Abre Formulario regIndiPO) |
| **2. Selección de Insumos o Carga Masiva Excel/CSV** | **A / R** | C | I | **A** (Validación de Kit y Parseo File) |
| **3. Asignación de Almacén y Validación Presupuestal** | **A / R** | C | I | **A** (Control Cupos RN-FIJ-005) |
| **4. Guardado y Emisión de Vale de Reserva (VR)** | I | **A** | I | **A / R** (Emisión de VR en SAP ERP) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:materials:create` |
| `sub_almacen` | Almacén / Logística | `ID: 95 - GESTOR ALMACEN` | **A** | `fija:materials:dispatch` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:materials:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Gestor de Materiales"]
        start_node(["🟢 Inicio: Clic en Área MAT_* de Estación en Detalle Obra"])
        act_sel_modo{"❓ ¿Modo de Ingreso de Insumos?"}
        act_manual["📋 Selección Manual de Materiales del Kit Homologado"]
        act_excel["📄 Carga Masiva de Archivo Excel / CSV (cargarArchivoPO)"]
        act_sel_almacen["🏢 Asignación de Almacén de Origen y Cantidades"]
    end

    subgraph sub_orquestador ["Sistema Orquestador: HubLean Core"]
        gw_val_kit{"❓ ¿Materiales Pertenecen al Kit Homologado?"}
        err_kit["🔴 ERROR Bloqueante:<br>'Código de material no pertenece al kit del subproyecto.'"]
        gw_val_cupo{"❓ ¿Presupuesto de Fase Disponible?<br>(RN-FIJ-005)"}
        err_cupo["🔴 ERROR Bloqueante:<br>'Presupuesto de materiales insuficiente.'"]
        act_save_pomat["⚙️ Persistir PO MAT en planobra_po (flg_tipo_area=1)<br>y Detalle en detalleplan"]
        act_sync_sap["🔄 Generar Vale de Reserva (VR) en SAP ERP"]
        end_node(["🟢 Fin: PO de Materiales Creada y Vale de Reserva Emitido"])
    end

    start_node --> act_sel_modo
    act_sel_modo -- "Manual" --> act_manual
    act_sel_modo -- "Archivo Masivo" --> act_excel
    act_manual --> act_sel_almacen
    act_excel --> act_sel_almacen

    act_sel_almacen --> gw_val_kit
    gw_val_kit -- "NO" --> err_kit
    gw_val_kit -- "SÍ" --> gw_val_cupo

    gw_val_cupo -- "NO" --> err_cupo
    gw_val_cupo -- "SÍ" --> act_save_pomat

    act_save_pomat --> act_sync_sap
    act_sync_sap --> end_node
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Gestor de Materiales
    participant UI as Formulario Registro PO MAT (UI)
    participant CORE as HubLean Core Service
    participant BD as PostgreSQL Aurora Serverless v2
    participant SAP as GETEC / SAP ERP Logística

    U->>UI: 1. Clic en hipervínculo MAT_* en Tarjeta de Estación (Endpoint regIndiPO)
    UI->>CORE: 2. Solicita catálogo de kits de materiales y almacenes disponibles
    CORE->>BD: 3. Consulta maestro_materiales_kit y almacenes por zonal
    BD-->>CORE: 4. Retorna catálogo de insumos
    CORE-->>UI: 5. Despliega Formulario de Registro Individual de PO MAT
    
    alt Carga Masiva vía Archivo Excel / CSV
        U->>UI: 6. Sube archivo de materiales (Endpoint cargarArchivoPO)
        UI->>CORE: 7. Envía archivo Multipart/Form-Data
        CORE->>CORE: 8. Parsea y valida códigos SAP y cantidades contra kit
        CORE-->>UI: 9. Muestra grilla parseada con validación verde
    end

    U->>UI: 10. Selecciona Almacén de origen y confirma guardado
    UI->>CORE: 11. Solicita persistencia de PO MAT
    CORE->>CORE: 12. Valida bolsa presupuestal de la fase (RN-FIJ-005)
    CORE->>BD: 13. Inserta planobra_po (flg_tipo_area=1) y detalleplan
    CORE->>SAP: 14. Genera Vale de Reserva (VR) de materiales
    SAP-->>CORE: 15. Retorna código de reserva SAP y estatus
    CORE-->>UI: 16. Muestra notificación "PO de Materiales creada y Vale de Reserva emitido"
```

---

## 3. Matriz de Estados y Transiciones Operativas

### 3.1 Matriz de Estados de PO Materiales

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Negocio |
| :--- | :--- | :--- | :--- |
| *No Creada* | Confirmación de Formulario `regIndiPO` | `PO_REGISTRADO` (Estado 1) | Insumos válidos en kit y presupuesto disponible (`RN-FIJ-005`). |
| `PO_REGISTRADO` | Emisión de Vale de Reserva en SAP | `PO_PREAPROBADO` (Estado 2) | Confirmación de reserva de insumos en SAP. |
| `PO_PREAPROBADO` | Confirmación de Despacho en Almacén | `PO_LIQUIDADO` (Estado 5) | Despacho de insumos en almacén. |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP ERP Logística:** Reserva transaccional de insumos y emisión de Vales de Reserva.
- **AWS MSK (Eventos Kafka):** Publicación del evento `fija.po_mat.creada.v1`.

---

## 5. Reglas de Negocio Vinculadas

* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-GLO-001`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-013`).
