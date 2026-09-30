---
flow_id: FLUJO-FIJ-EMERGENCIAS
name: Flujo Oficial de Gestión de Obras de Emergencias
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
  - "HU-FIJ-095"
---

# Flujo Oficial de Gestión de Obras de Emergencias

> **Identificador del Flujo:** `FLUJO-FIJ-EMERGENCIAS`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE EMERGENCIAS (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Flujo operativo de atención prioritaria ante cortes imprevistos o afectaciones severas de red. Permite el despacho inmediato de materiales con Vale de Reserva (VR) y el inicio de obra física en campo sin contar con OC previa, regularizando la creación y atención de la OC de forma posterior (ex-post) antes de certificar.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Alarma Crítica / Corte de Servicio"]
        act_reg_emergencia["📋 Registro Inmediato de Obra Emergencia<br>(Módulo Alta Urgente)"]
        act_val_liq["📋 Validación de Liquidación Técnica"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_retiro_vr_inmediato["📋 Retiro Inmediato de Materiales con VR<br>(Sin esperar Orden de Compra)"]
        act_restablecer_servicio["📋 Reparación y Restablecimiento en Campo"]
        act_liquidar_emergencia["📋 Liquidación de Partidas de Emergencia y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_en_obra_inmediato["🏷️ Estado: EN OBRA (Directo)<br>Habilitado para Despacho y Ejecución"]
        st_pre_liq["🏷️ Estado: PRE-LIQUIDADO"]
        st_terminado["🏷️ Estado: TERMINADO"]
        act_gen_sol_oc_expost["📋 Generación Solicitud Creación OC (Ex-Post)<br>(Regularización Económica)"]
        st_pdt_oc["🏷️ Estado: PDT. OC (Regularización)"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + OC Regularizada?"}
        st_en_cert["🏷️ Estado: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado: CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_atender_oc_expost["📋 Atención Creación OC en SAP (Regularización)"]
        act_atender_cert["📋 Atención Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_emergencia
    act_reg_emergencia --> st_en_obra_inmediato

    %% Ejecución Inmediata con VR
    st_en_obra_inmediato --> act_retiro_vr_inmediato
    act_retiro_vr_inmediato --> act_restablecer_servicio
    act_restablecer_servicio --> act_liquidar_emergencia
    act_liquidar_emergencia --> st_pre_liq

    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    gw_val_liq -->|Aprobar| st_terminado
    gw_val_liq -->|Rechazar| st_en_obra_inmediato

    %% Regularización Ex-Post de OC
    st_terminado --> act_gen_sol_oc_expost
    act_gen_sol_oc_expost --> st_pdt_oc
    st_pdt_oc --> act_atender_oc_expost
    act_atender_oc_expost --> gw_sync_cert

    st_terminado --> act_sol_cert
    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert --> st_en_cert
    st_en_cert --> act_atender_cert
    act_atender_cert --> st_certificado
    st_certificado --> end_node["🔴 Fin Emergencias"]
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRO EMERGENCIA` | Alta urgente en sistema | `EN OBRA` | Pase directo a ejecución y retiro de materiales con VR |
| 2 | `EN OBRA` | EECC repara corte y liquida partidas | `PRE-LIQUIDADO` | Envío de liquidación y sustento de avería |
| 3 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Validación técnica de trabajos ejecutados |
| 4 | `TERMINADO` | HubLean genera Solicitud Creación OC ex-post | `PDT. OC` | Inicio de regularización presupuestaria |
| 5 | `PDT. OC` | GETEC atiende OC en SAP | `TERMINADO` | Asignación de Cesta y OC para regularizar |
| 6 | `TERMINADO` | Firmas suscritas y OC regularizada | `EN CERTIFICACIÓN` | Habilitación de certificación |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable final |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **Almacenes Centrales / VR Express:** Despacho inmediato de fibra, empalmes y ferretería sin traba presupuestal.
- **SAP ERP (Regularización Ex-Post):** Imputación contable posterior bajo causales de urgencia de red.
- **AWS MSK:** Tópicos `fija.emergencia.declarada`, `fija.emergencia.reparada`, `fija.emergencia.regularizada`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
