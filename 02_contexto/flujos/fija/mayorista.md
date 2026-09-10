---
flow_id: FLUJO-FIJ-MAYORISTA
name: Flujo Oficial de Gestión de Obras de Mayorista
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
---

# Flujo Oficial de Gestión de Obras de Mayorista

> **Identificador del Flujo:** `FLUJO-FIJ-MAYORISTA`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE MAYORISTA (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión de obras de compartición pasiva y provisión mayorista de fibra óptica para operadores terceros. Requiere la asignación mandatoria de elementos de imputación contable PEP/Combinatoria y Grafo por parte del gestor de Integratel al momento de validar la cotización.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node(["🟢 Requerimiento Operador Mayorista"])
        act_reg_may["📋 Registro de Obra Mayorista"]
        act_val_cot_pep["📋 Validación de Cotización:<br>• Asignación Obligatoria de PEP / Combinatoria<br>• Asignación de Grafo Contable"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Partidas de Infraestructura"]
        act_ejec_obra["📋 Ejecución de Empalmes y Despliegue"]
        act_liquidar["📋 Liquidación de Obra y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC<br>(Trama con PEP y Grafo)"]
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
        act_crear_oc["📋 Creación OC en SAP (Imputación PEP/Grafo)"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_may
    act_reg_may --> st_reg
    st_reg --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> act_val_cot_pep
    act_val_cot_pep --> gw_val_cot

    gw_val_cot -->|Aprobar con PEP/Grafo| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_obra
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
    st_certificado --> end_node(["🔴 Fin Mayorista"])
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRADO` | EECC cotiza partidas mayoristas | `EN APROBACIÓN` | Carga de cubicaciones |
| 2 | `EN APROBACIÓN` | Integratel valida asignando PEP y Grafo | `PDT. OC` | Imputación contable obligatoria (`RN-FIJ-015`) |
| 3 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Creación de OC asociada al PEP/Grafo |
| 4 | `EN OBRA` | EECC ejecuta y liquida | `PRE-LIQUIDADO` | Envío de liquidación técnica |
| 5 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Paso a Terminación de obra |
| 6 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Contabilidad / PEP):** Control de activos e inversiones de compartición mayorista.
- **Portal Wholesale:** Notificación de hitos y acuerdos de nivel de servicio (SLA).
- **AWS MSK:** Tópicos `fija.mayorista.pep_asignado`, `fija.mayorista.oc_atendida`, `fija.mayorista.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
