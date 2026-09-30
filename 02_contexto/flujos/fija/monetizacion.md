---
flow_id: FLUJO-FIJ-MONETIZACION
name: Flujo Oficial de Gestión de Obras de Monetización
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP ERP
  - Firmantes Digitales

child_stories:
  - "HU-FIJ-114"
---

# Flujo Oficial de Gestión de Obras de Monetización

> **Identificador del Flujo:** `FLUJO-FIJ-MONETIZACION`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE MONETIZACION (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proceso para proyectos de monetización, optimización y venta de activos/infraestructura de red fija. Incluye variantes de cotización directa y despacho con Vale de Reserva (VR).

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Proyecto Monetización"]
        act_reg_mon["📋 Registro de Obra Monetización"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Partidas de Adecuación"]
        act_retiro_vr["📋 Retiro de Materiales con VR"]
        act_ejec_obra["📋 Ejecución de Trabajos en Campo"]
        act_liquidar["📋 Liquidación de Obra y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC"]
        st_en_obra["🏷️ EN OBRA"]
        st_pre_liq["🏷️ PRE-LIQUIDADO"]
        st_terminado["🏷️ TERMINADO"]
        act_sol_edicion["📋 Solicitud EDICIÓN OC"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + Edición OK?"}
        st_en_cert["🏷️ EN CERTIFICACIÓN"]
        st_certificado["🏷️ CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_crear_oc["📋 Creación OC en SAP"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_mon
    act_reg_mon --> st_reg
    st_reg --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_retiro_vr
    act_retiro_vr --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_pre_liq

    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    gw_val_liq -->|Aprobar| st_terminado
    gw_val_liq -->|Rechazar| st_en_obra

    st_terminado --> act_sol_cert
    st_terminado --> act_sol_edicion
    act_sol_edicion --> act_editar_oc
    act_editar_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert --> st_en_cert
    st_en_cert --> act_certificar_oc
    act_certificar_oc --> st_certificado
    st_certificado --> end_node["🔴 Fin Monetización"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Monetización
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRADO` | EECC cotiza partidas | `EN APROBACIÓN` | Carga de partidas |
| 2 | `EN APROBACIÓN` | Integratel valida cotización | `PDT. OC` | Generación solicitud OC |
| 3 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asignación de Cesta y OC |
| 4 | `EN OBRA` | EECC gestiona VR y ejecuta | `PRE-LIQUIDADO` | Liquidación de POs y evidencias |
| 5 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Paso a Terminación de obra |
| 6 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Activo Fijo / FI):** Registro contable y desincorporación/monetización de activos.
- **AWS MSK:** Tópicos `fija.monetizacion.registrado`, `fija.monetizacion.oc_atendida`, `fija.monetizacion.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
