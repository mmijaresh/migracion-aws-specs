---
flow_id: FLUJO-FIJ-EMERGENCIAS
name: "Flujo Oficial de Gestión de Obras de Emergencias"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.1.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - HU-FIJ-015
participants:
  - Gestor Integratel (Perfil 41 / 92)
  - EECC / Empresa Colaboradora (Perfil 5 / 13 / 58)
  - HubLean (Sistema Orquestador)
  - GETEC / SAP ERP
  - Firmantes Digitales
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-015
  - RN-FIJ-020
  - RN-FIJ-024
---

# Flujo Oficial de Gestión de Obras de Emergencias

> **Identificador del Flujo:** `FLUJO-FIJ-EMERGENCIAS`  
> **Dominio de Negocio:** `fija` (Red Fija / Atención Urgente)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-015`  
> **Fuente Oficial:** Manual Operativo de Gestión de Obras de Emergencias (Versión 1.0) y Arquitectura Target Fija.

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Establecer el flujo operativo oficial para la atención prioritaria de **Obras de Emergencia** (`HU-FIJ-015`) ante cortes imprevistos, actos vandálicos u afectaciones severas en la infraestructura de fibra óptica / planta externa.

Permite el despacho inmediato de materiales mediante Vale de Reserva (VR Express) y el inicio directo de la obra física en campo en estado `EN OBRA` (sin esperar una Orden de Compra previa), regularizando la creación y atención de la OC de forma posterior (*ex-post*) antes de proceder a la certificación contable.

### 1.2 Alcance
Aplica a los **Gestores Integratel**, **Jefes de Obra EECC (Contratistas)**, **Gestores GETEC** y **Firmantes Digitales (N1 a N4)**. Comprende desde la declaración del evento crítico y despacho de insumos hasta la liquidación, regularización de OC y certificación.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor Integratel | Jefe Obra EECC | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Declaración Emergencia & Pase Directo `EN OBRA`** | **A / R** | I | - | - | **A (Nace EN OBRA)** |
| **2. Retiro Express de Materiales con VR** | I | **A / R** | - | - | **C (Despacho)** |
| **3. Restablecimiento en Campo & Liquidación** | I | **A / R** | - | - | **C (Pre-Liquidado)** |
| **4. Validación Técnica de Liquidación** | **A / R** | I | - | - | **A (Estado TERMINADO)** |
| **5. Generación & Atención OC Ex-Post (Regularización)** | I | I | **A / R** | - | **A (Estado PDT. OC)** |
| **6. Proceso de Firma Digital de Actas** | I | R (Firma N1) | - | **A / R** (Firmas N2-N4) | **A (Sincronización)** |
| **7. Certificación Contable en SAP ERP** | I | I | **A / R** | - | **A (Estado CERTIFICADO)** |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales del dominio Red Fija:

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_integratel` | Gestor Integratel | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:emergencias:create`, `approve` |
| `sub_eecc` | Jefe de Obra EECC | `ID: 91 - JEFE DE OBRA EECC` | **R** | `fija:emergencias:execute` |
| `sub_getec` | Gestor GETEC | `ID: 97 - GESTOR GETEC` | **A** | `fija:oc:manage`, `certify` |
| `sub_firmantes` | Aprobadores TDP | `ID: 8 - APROBADORES` | **A / R** | `fija:liquidacion:sign` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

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

    gw_val_liq -- "Aprobar" --> st_terminado
    gw_val_liq -- "Rechazar" --> st_en_obra_inmediato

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

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Emergencias
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---

## 3. Matriz de Estados, Atributos de Negocio y Transiciones

### 3.1 Matriz de Estados y Transiciones Operativas
| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRO EMERGENCIA` | Alta urgente en sistema | `EN OBRA` | Pase directo a ejecución y retiro de materiales con VR |
| 2 | `EN OBRA` | EECC repara corte y liquida partidas | `PRE-LIQUIDADO` | Envío de liquidación y sustento de avería |
| 3 | `PRE-LIQUIDADO` | Integratel aprueba liquidación | `TERMINADO` | Validación técnica de trabajos ejecutados |
| 4 | `TERMINADO` | HubLean genera Solicitud Creación OC ex-post | `PDT. OC` | Inicio de regularización presupuestaria |
| 5 | `PDT. OC` | GETEC atender OC en SAP | `TERMINADO` | Asignación de Cesta y OC para regularizar |
| 6 | `TERMINADO` | Firmas suscritas y OC regularizada | `EN CERTIFICACIÓN` | Habilitación de certificación |
| 7 | `EN CERTIFICACIÓN` | GETEC registra código certificación | `CERTIFICADO` | Cierre contable final |

### 3.2 Matriz de Atributos Funcionales de Interfaz por Estado
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Código Itemplan** | Alfanumérico (13) | **Sí** | Todos | Sistema | Identificador único de obra (`Obra ≡ Itemplan`) |
| **Vale de Reserva (VR)** | Correlativo Almacén | **Sí** | `EN OBRA` | EECC / Sistema | Despacho urgente express de insumos |
| **Informe Técnico Avería** | PDF / Documento | **Sí** | `PRE-LIQUIDADO` | EECC | Sustento fotográfico de reparación |
| **Solicitud OC Ex-Post** | Alfanumérico (20) | **Sí** | `PDT. OC` | Sistema / GETEC | Regularización posterior de presupuesto |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **Almacenes Centrales / VR Express:** Despacho inmediato de fibra, empalmes y ferretería sin traba presupuestal.
- **SAP ERP (Regularización Ex-Post):** Imputación contable posterior bajo causales de urgencia de red.
- **AWS MSK:** Tópicos `fija.emergencia.declarada.v1`, `fija.emergencia.reparada.v1`, `fija.emergencia.regularizada.v1`.

---

## 5. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).
