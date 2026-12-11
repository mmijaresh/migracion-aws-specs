---
flow_id: FLUJO-FIJ-EMERGENCIAS
name: Flujo Oficial de Gestión de Obras de Emergencias
domain: fija
bounded_context: emergencias
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - HU-FIJ-095
  - HU-FIJ-015
participants:
  - Gestor Integratel (Perfil 41 / 92 - TDP)
  - EECC / Empresa Colaboradora (Perfil 5 / 13 / 58)
  - HubLean / Plan Obra 2.0 (Sistema Orquestador)
  - ROBOTOC / ROBOTSAP / SAP ERP (Automatización Core)
  - GETEC (Gestión Económica TDP)
  - Firmantes Digitales (Jefe EECC, Supervisor TDP, Jefe TDP, Gerente TDP)
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-014
  - RN-FIJ-019
  - RN-FIJ-020
---

# Flujo Oficial de Gestión de Obras de Emergencias

> **Identificador del Flujo:** `FLUJO-FIJ-EMERGENCIAS`  
> **Dominio de Negocio:** `fija` (Red Fija / Atención Urgente)  
> **Subdominio / Bounded Context:** `emergencias`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-095`, `HU-FIJ-015`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE EMERGENCIAS (Versión 2.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo oficial para la atención prioritaria de **Obras de Emergencia** ante cortes imprevistos, averías críticas, actos vandálicos o afectaciones severas en la red fija.

El proceso opera con una bifurcación clave según la cotización:
- **Con PO de Materiales (`PO_MAT`):** Habilita el despacho urgente mediante Vale de Reserva (VR Express). El Itemplan transiciona de `PRE-REGISTRO` a `EN APROBACIÓN` para asociar Grafo y asignar VR, pasando directamente a `EN OBRA` sin esperar la atención previa de la Creación de OC en SAP.
- **Sin PO de Materiales (Solo MO):** Sigue el flujo regular requiriendo la atención de la Solicitud de Creación de OC en SAP para transicionar a `EN OBRA`.
- **Regla de Bloqueo en Terminación:** En `TERMINADO`, el sistema HubLean bloquea la validación total del expediente si la Solicitud de Creación de OC no ha sido atendida en SAP ERP.

Para el procedimiento detallado paso a paso (9.1 al 9.12), diagramas de secuencia y matrices completas, consultar el documento oficial del dominio:
* [`02_contexto/flujos/fija/emergencias.md`](emergencias.md)

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_node(["🟢 Alarma Crítica / Evento Emergencia"])
        act_reg_emergencia["📋 Registro de Obra Emergencia<br>Formulario Registro Itemplan / O&M"]
        gw_val_cot{"❓ Decisión Gestor:<br>¿Validar Cotización?"}
        act_asig_grafo["📋 Asocia Grafo a PO Materiales<br>en 'Subproyecto-pep-grafo'"]
        act_val_obra["📋 Validación de Obra en 'Bandeja Validación'<br>(Descarga Expe_Termino y Revisa)"]
        gw_val_obra{"❓ ¿Aprobar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Módulo 'Registro Cotización Red':<br>Carga Partidas MO/MAT + Archivo Cotización"]
        act_ejec_obra["📋 Reparación y Restablecimiento en Campo"]
        act_liquidar["📋 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado 100% + Reflectometría/Perfil<br>c. Valida 4 Puntos y Carga Expe_Termino"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        st_cancelado(["🔴 Estado Itemplan: CANCELADO"])
        act_gen_sol_oc["📋 Generación Solicitud CREACIÓN OC<br>(Ej: 2026-06-00143)"]
        gw_check_pomat{"❓ ¿Registró PO de Materiales?"}
        st_en_aprob["🏷️ Estado Itemplan: EN APROBACIÓN<br>(VR Express sin esperar OC)"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA<br>(Habilitado para Despacho y Trabajos)"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_oc_atendida{"❓ ¿Solicitud Creación OC<br>ya está ATENDIDA en SAP?"}
        act_gen_sol_edit["📋 Genera Solicitud EDICIÓN OC<br>(Estado PENDIENTE si monto difiere)"]
        act_gen_sol_cert["📋 Genera Solicitud CERTIFICACIÓN OC<br>(Estado EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / ROBOTSAP / SAP ERP"]
        act_rpa_crear_oc["📋 ROBOTOC/GETEC: Crea OC en SAP<br>y Carga Atención Masiva (Cesta/OC/Monto)"]
        act_rpa_vr["📋 ROBOTSAP/Integratel: Asigna Vale de Reserva (VR)<br>a la PO de Materiales"]
        act_rpa_edit_oc["📋 ROBOTOC/GETEC: Atiende Edición OC en SAP<br>(Solicitud Edición pasa a ATENDIDO)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas en 'Bandeja Firmas Digitales':<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    subgraph sub_getec ["Actor: GETEC (Gestión Económica TDP)"]
        act_getec_cert["📋 Atención Masiva: Asigna Cód. Certificación SAP<br>(Solicitud Certificación pasa a ATENDIDO)"]
    end

    start_node --> act_reg_emergencia
    act_reg_emergencia --> st_prereg
    st_prereg --> act_cotizar
    act_cotizar --> gw_val_cot

    gw_val_cot -->|"Aprueba"| act_gen_sol_oc
    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar

    act_gen_sol_oc --> act_rpa_crear_oc
    act_gen_sol_oc --> gw_check_pomat

    gw_check_pomat -->|"SÍ Registra PO_MAT"| st_en_aprob
    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    gw_check_pomat -->|"NO Registra PO_MAT"| act_rpa_crear_oc
    act_rpa_crear_oc -.->|"OC Atendida (Solo MO)"| st_en_obra

    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_terminado

    st_terminado --> act_val_obra
    act_val_obra --> gw_check_oc_atendida

    gw_check_oc_atendida -->|"NO: OC Pendiente en SAP"| act_rpa_crear_oc
    gw_check_oc_atendida -->|"SÍ: OC Atendida OK"| gw_val_obra

    gw_val_obra -->|"Aprueba"| act_gen_sol_cert
    gw_val_obra -->|"Aprueba (si difiere monto)"| act_gen_sol_edit
    gw_val_obra -->|"Rechaza"| st_en_obra

    act_gen_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_gen_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_getec_cert
    act_getec_cert --> st_certificado
    st_certificado --> end_node(["🔴 Fin Emergencias"])
```

---

## 3. Matriz de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Registro de formulario de Emergencia (17 campos) | `PRE-REGISTRO` | Módulo *Registro de Itemplan / O&M* |
| **2** | `PRE-REGISTRO` | EECC carga partidas MO/MAT y envía cotización | `PRE-REGISTRO` | Módulo *Registro de Cotización Red* |
| **3a**| `PRE-REGISTRO` | Gestor aprueba cotización (con `PO_MAT`) | `EN APROBACIÓN` | Genera Solicitud OC y habilita VR Express |
| **3b**| `PRE-REGISTRO` | Gestor aprueba cotización (sin `PO_MAT`, solo MO) | `PRE-REGISTRO` | Genera Solicitud OC; espera atención SAP |
| **3c**| `PRE-REGISTRO` | Gestor devuelve cotización a EECC | `PRE-REGISTRO` | Retorna a *Registro de Cotización Red* |
| **3d**| `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Cancela el Itemplan y culmina flujo |
| **4** | `EN APROBACIÓN` | Integratel asocia Grafo y asigna VR Express | `EN OBRA` | Opción *Subproyecto-pep-grafo* (sin esperar OC) |
| **5** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP (Solo MO) | `EN OBRA` | *Atención Masiva de OC Capex/Opex* |
| **6** | `EN OBRA` | EECC ejecuta reparación y liquida al 100% | `EN OBRA` | Esfera *Pre Liquidado* (Botón Liquidar) |
| **7** | `EN OBRA` | Auditoría 4 puntos conforme y carga Expe_Termino | `TERMINADO` | Esfera *Terminado* / Validación Interna |
| **8a**| `TERMINADO` | Gestor aprueba validación (OC ya atendida en SAP) | `TERMINADO` | Dispara Solicitud Certificación y Edición OC |
| **8b**| `TERMINADO` | Intento de validación con Solicitud OC pendiente | *BLOQUEO* | Bloqueo: Exige atención de OC previa |
| **8c**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Retorna para reliquidación en campo |
| **9** | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | Solicitud Edición pasa a `ATENDIDO` |
| **10**| `TERMINADO` | 4 firmas suscritas pero Edición OC pendiente | `TERMINADO` | Solicitud Certificación: `PENDIENTE DE EDICIÓN` |
| **11**| `TERMINADO` | 4 firmas completadas Y Edición OC atendida | `EN CERTIFICACIÓN` | Solicitud Certificación pasa a `PENDIENTE` |
| **12**| `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | *Atención Masiva de OC Capex/Opex* |

---

## 4. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-014`](../../../01_glosario/reglas_negocio/fija.md): Excepción Operativa en Emergencias (VR Inmediato sin OC previa si hay `PO_MAT`, con regularización obligatoria antes de validar obra en `TERMINADO`).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra (Estaciones 100%, Sin VR pendiente, POs MO liquidadas, POs MAT sin anulación pendiente).
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
