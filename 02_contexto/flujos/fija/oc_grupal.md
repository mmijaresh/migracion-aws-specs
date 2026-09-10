---
flow_id: FLUJO-FIJ-OC-GRUPAL
name: Flujo Oficial de Gestión de Obras de OC Grupal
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

# Flujo Oficial de Gestión de Obras de OC Grupal

> **Identificador del Flujo:** `FLUJO-FIJ-OC-GRUPAL`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE OC GRUPAL (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Macroproceso de consolidación transaccional con DOBLE MÁQUINA DE ESTADOS: el Itemplan Grupal (Madre) tramita una única Cesta y Orden de Compra en SAP para un paquete de obras, mientras que los Itemplans Individuales (Hijos) mantienen trazabilidad independiente de ejecución y liquidación. La certificación grupal hereda y consolida las liquidaciones individuales.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_madre ["Nivel 1: Itemplan Grupal (Madre / Consolidado)"]
        act_reg_grupal["📋 Registro de Itemplan Grupal"]
        st_madre_reg["🏷️ Madre: REGISTRADO"]
        act_suma_cot["⚙️ HubLean: Sumatoria de Cotizaciones Individuales"]
        act_val_cot_grupal["📋 Integratel: Validación Cotización Grupal"]
        st_madre_pdt_oc["🏷️ Madre: PDT. OC (Solicitud OC Grupal)"]
        act_getec_crear_oc["📋 GETEC/SAP: Atención OC Grupal<br>(Cesta y OC Única)"]
        st_madre_en_obra["🏷️ Madre: EN OBRA"]
        act_suma_cert["⚙️ HubLean: Consolidación de Liquidaciones Individuales"]
        act_val_liq_grupal["📋 Integratel: Validación Liquidación Grupal"]
        st_madre_terminado["🏷️ Madre: TERMINADO"]
        act_firmas_grupal["📋 Firmas: Acta de Certificación Grupal"]
        st_madre_en_cert["🏷️ Madre: EN CERTIFICACIÓN"]
        act_getec_cert_grupal["📋 GETEC/SAP: Certificación OC Grupal"]
        st_madre_certificado["🏷️ Madre: CERTIFICADO"]
    end

    subgraph sub_hijas ["Nivel 2: Itemplans Individuales (Hijas / Ejecución)"]
        act_reg_indiv["📋 Registro de Itemplans Individuales (1..N)"]
        st_hija_reg["🏷️ Hijas: REGISTRADO"]
        act_cotizar_indiv["📋 EECC: Cotización Individual de Partidas"]
        st_hija_cotizado["🏷️ Hijas: COTIZADO"]
        st_hija_en_obra["🏷️ Hijas: EN OBRA (Heredan OC de Madre)"]
        act_ejec_indiv["📋 EECC: Ejecución Física de Obras Individuales"]
        act_liquidar_indiv["📋 EECC: Liquidación Individual (POs y Evidencias)"]
        st_hija_pre_liq["🏷️ Hijas: PRE-LIQUIDADO"]
        act_val_liq_indiv["📋 Integratel: Validación Liquidación Individual"]
        st_hija_terminado["🏷️ Hijas: TERMINADO / VALIDADO"]
    end

    %% Secuencia Jerárquica
    act_reg_grupal --> st_madre_reg
    st_madre_reg --> act_reg_indiv
    act_reg_indiv --> st_hija_reg
    st_hija_reg --> act_cotizar_indiv
    act_cotizar_indiv --> st_hija_cotizado

    st_hija_cotizado --> act_suma_cot
    act_suma_cot --> act_val_cot_grupal
    act_val_cot_grupal --> st_madre_pdt_oc
    st_madre_pdt_oc --> act_getec_crear_oc
    act_getec_crear_oc --> st_madre_en_obra

    %% Herencia de OC hacia las Hijas
    st_madre_en_obra -.->|Herencia Automática de OC| st_hija_en_obra
    st_hija_en_obra --> act_ejec_indiv
    act_ejec_indiv --> act_liquidar_indiv
    act_liquidar_indiv --> st_hija_pre_liq
    st_hija_pre_liq --> act_val_liq_indiv
    act_val_liq_indiv --> st_hija_terminado

    %% Consolidación hacia la Madre
    st_hija_terminado --> act_suma_cert
    act_suma_cert --> act_val_liq_grupal
    act_val_liq_grupal --> st_madre_terminado
    st_madre_terminado --> act_firmas_grupal
    act_firmas_grupal --> st_madre_en_cert
    st_madre_en_cert --> act_getec_cert_grupal
    act_getec_cert_grupal --> st_madre_certificado
    st_madre_certificado --> end_node(["🔴 Fin OC Grupal"])
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `MADRE: REGISTRADO` | Gestor registra Madre e Hijas | `HIJAS: REGISTRADO` | Generación de contenedores |
| 2 | `HIJAS: COTIZADO` | HubLean suma cotizaciones hijas | `MADRE: PDT. OC` | Generación de Solicitud OC Grupal |
| 3 | `MADRE: PDT. OC` | GETEC crea OC Grupal en SAP | `MADRE: EN OBRA` | Herencia automática de Cesta y OC a todas las hijas (`RN-FIJ-017`) |
| 4 | `HIJAS: EN OBRA` | EECC liquida cada hija | `HIJAS: TERMINADO` | Validación técnica individual por Integratel |
| 5 | `HIJAS: TERMINADO` | 100% de hijas terminadas | `MADRE: TERMINADO` | Consolidación de montos certificados |
| 6 | `MADRE: TERMINADO` | Firmas del acta grupal | `MADRE: EN CERTIFICACIÓN` | Suscripción digital jerárquica |
| 7 | `MADRE: EN CERTIFICACIÓN` | GETEC certifica OC Grupal | `MADRE: CERTIFICADO` | Cierre contable consolidado |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (OC Consolidada):** Manejo de 1 única OC para N obras, reduciendo transacciones en SAP.
- **HubLean Engine:** Sincronización bidireccional jerárquica Madre $\leftrightarrow$ Hijas.
- **AWS MSK:** Tópicos `fija.oc_grupal.madre_creada`, `fija.oc_grupal.oc_heredada`, `fija.oc_grupal.certificada`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
