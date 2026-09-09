---
flow_id: FLUJO-FIJ-EDIFICIOS
name: Flujo Oficial de Gestión de Obras de Cableado de Edificios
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

# Flujo Oficial de Gestión de Obras de Cableado de Edificios

> **Identificador del Flujo:** `FLUJO-FIJ-EDIFICIOS`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE CABLEADO EDIFICIOS (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proceso de verticalización de fibra óptica al interior de edificios y condominios residenciales/comerciales. Integra la carga de formatos masivos de Código de Viabilidad (CV) y PO de diseño Media/Baja con partidas estándar (10001-3 / DC) previas a la ejecución de obra.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node(["🟢 Inicio: Edificio Viabilizado"])
        act_reg_edif["📋 Registro de Obra Edificios<br>(Carga Masiva CV y PO Diseño Media/Baja)"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_val_liq["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_diseno_vertical["📋 Diseño Vertical y Permisos de Junta de Propietarios<br>(Partidas 10001-3 / DC)"]
        act_cotizar["📋 Cotización de Partidas Verticales (Baremo)"]
        act_ejec_vertical["📋 Cableado y Verticalización (MDU)"]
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

    start_node --> act_reg_edif
    act_reg_edif --> st_reg
    st_reg --> act_diseno_vertical
    act_diseno_vertical --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_vertical
    act_ejec_vertical --> act_liquidar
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
    st_certificado --> end_node(["🔴 Fin Cableado Edificios"])
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRO` | Carga masiva CV y PO diseño | `REGISTRADO` | Parametrización de partidas 10001-3 / DC (`RN-FIJ-016`) |
| 2 | `REGISTRADO` | EECC elabora diseño y cotiza | `EN APROBACIÓN` | Carga de cotización de verticalización |
| 3 | `EN APROBACIÓN` | Integratel valida cotización | `PDT. OC` | Generación de solicitud Creación OC |
| 4 | `PDT. OC` | GETEC atiende OC en SAP | `EN OBRA` | Asignación de Cesta y OC |
| 5 | `EN OBRA` | EECC cablea montantes y liquida | `PRE-LIQUIDADO` | Envío de liquidación y As-Built |
| 6 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Paso a Terminación de obra |
| 7 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica |
| 8 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **Catastro Inmobiliario / GIS:** Validación de códigos de edificio y montantes internas.
- **SAP ERP:** Emisión de órdenes de compra para verticalización FTTH.
- **AWS MSK:** Tópicos `fija.edificios.cv_cargado`, `fija.edificios.oc_atendida`, `fija.edificios.certificado`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
