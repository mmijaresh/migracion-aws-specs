---
flow_id: FLUJO-FIJ-SISEGOS
name: Flujo Oficial de Gestión de Obras de Sisegos
domain: fija
bounded_context: sisegos
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - "HU-FIJ-033"
  - "HU-FIJ-034"
  - "HU-FIJ-035"
  - "HU-FIJ-037"
  - "HU-FIJ-044"
  - "HU-FIJ-045"
participants:
  - Gestor Integratel
  - EECC / Empresa Colaboradora
  - HubLean / Plan Obra 2.0 (Sistema Orquestador)
  - Web SMART / B2B (Sistema Comercial Externo)
  - SIROPE (Sistema de Redes Ópticas)
  - ROBOTOC / ROBOTSAP / SAP ERP (Automatización Core)
  - GETEC (Gestión Económica TDP)
  - Firmantes Digitales (Jefe EECC, Supervisor TDP, Jefe TDP, Gerente TDP)
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-013
  - RN-FIJ-019
  - RN-FIJ-020
  - RN-FIJ-038
  - RN-FIJ-039
  - RN-FIJ-044
---

# Flujo Oficial de Gestión de Obras de Sisegos

> **Identificador del Flujo:** `FLUJO-FIJ-SISEGOS`  
> **Dominio de Negocio:** `fija`  
> **Subdominio / Bounded Context:** `sisegos`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-033`, `HU-FIJ-034`, `HU-FIJ-035`, `HU-FIJ-037`, `HU-FIJ-044`, `HU-FIJ-045`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE SISEGOS (Versión 2.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar de extremo a extremo el ciclo de vida operacional, técnico, administrativo y financiero de las obras de **Sisegos** en el dominio de Red Fija (provisión de circuitos corporativos, enlaces dedicados B2B y ampliaciones de transporte de fibra óptica).

El flujo de Sisegos se distingue por articular dos grandes ciclos operativos correlativos:
1. **Fase Pre-Itemplan (Cotización Comercial B2B Web SMART $\longleftrightarrow$ HubLean):**
   - Recepción de requerimiento comercial vía trama JSON desde Web SMART y asignación del código correlativo de **Carta de Liquidación (`CL`)** en estado `PDT. COTIZACIÓN`.
   - Cotización técnica detallada por la Empresa Colaboradora (EECC) mediante formulario modular de **27 campos** hacia estado `PDT. CONFIRMACIÓN`.
   - Doble filtro de aprobación: validación funcional por el Gestor Integratel (`PDT. APROBACIÓN`) y conformidad comercial final por Web SMART (`APROBADO`), disparando la creación formal del Itemplan.
2. **Ciclo de Vida de Ejecución de Obra (Itemplan):**
   - Transiciones gobernadas por la máquina de estados de base de datos (`idEstadoPlan`):
     $$\text{PRE-REGISTRO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN LICENCIA} \longrightarrow \text{EN APROBACIÓN} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$
   - Cumplimiento de compuertas de calidad técnica en **SIROPE (`RN-FIJ-013`)**:
     - **SIROPE Estado 3 (Enlace Físico Construido):** Prerrequisito indispensable para aprobar la ejecución del diseño en campo (`DISEÑO`).
     - **SIROPE Estado 4 (Conectividad y Potencia Óptica Conforme):** Prerrequisito mandatorio para la validación final del expediente de obra (`TERMINADO`).
   - Liquidación en **3 pasos** con auditoría interna de **4 puntos de control (`RN-FIJ-019`)**, generación condicional de **Edición de OC**, circuito jerárquico de **4 Firmas Digitales (`RN-FIJ-020`)** y cierre contable por GETEC en **`CERTIFICADO`** con sincronización final hacia Web SMART.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **Web SMART**, **SIROPE**, **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

| Fase Operativa / Hito | Web SMART | Gestor Integratel | Jefe Obra EECC | ROBOTOC / ROBOTSAP | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **9.1 Solicitud Cotización (Trama B2B)** | **A / R** | I | I | - | - | - | **A (Asigna CL / PDT. COTIZACIÓN)** |
| **9.2 Cotización EECC (27 campos)** | I | I | **A / R** | - | - | - | **C (Estado PDT. CONFIRMACIÓN)** |
| **9.3 Validación Gestor e Integración SMART**| **A / R** | **A / R** | C | - | - | - | **A (Estado APROBADO / Trama)** |
| **9.4 Registro de Obra (Trama SMART)** | **A / R** | I | I | - | - | - | **A (Crea Itemplan PRE-REGISTRO)** |
| **9.5 Generación Solicitud Creación OC** | I | I | I | - | - | - | **A (Genera Solicitud MO Cotizada)** |
| **9.6 Atención Creación OC en SAP** | I | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Transiciona a DISEÑO)** |
| **9.7 Ejecución de Diseño (SIROPE Est. 3)** | I | I | **A / R** | - | - | - | **A (Genera PO 10001-3 / EN LIC.)** |
| **9.8 Licencias Municipales (FUITT / Pago)**| I | I | **A / R** | - | - | - | **A (Transiciona a EN APROBACIÓN)** |
| **9.9 Grafo y Asignación VR Materiales** | I | **A / R (Grafo)**| I | **A / R (ROBOTSAP)** | - | - | **A (Transiciona a EN OBRA)** |
| **9.10 Liquidación Obra (3 Pasos + 4 Puntos)**| I | I | **A / R** | - | - | - | **A (Transiciona a TERMINADO)** |
| **9.11 Validación Obra (SIROPE Est. 4)** | I | **A / R** | C | - | - | - | **A (Control OC atendida + Disparos)**|
| **9.12 Generación Solicitud Edición OC** | I | I | I | - | - | - | **A (Estado PENDIENTE si hay delta)** |
| **9.13 Generación Solicitud Certificación** | I | I | I | - | - | - | **A (Estado EN ESPERA DE ACTA)** |
| **9.14 Atención Edición OC en SAP** | I | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Estado ATENDIDO)** |
| **9.15 Circuito 4 Firmas Digitales** | I | **A / R** | **A / R** | - | - | **A / R** | **A (Sincronización a EN CERT.)** |
| **9.15 Certificación SAP y Cierre SMART** | **I (Notif.)** | I | I | - | **A / R** | - | **A (Estado CERTIFICADO)** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_smart ["Sistema Externo: Web SMART (B2B)"]
        start_smart(["🟢 Requerimiento Comercial B2B"])
        act_envio_sol["📤 9.1 Envío Trama Solicitud Cotización<br>(Parámetros básicos del enlace / No última milla)"]
        gw_smart_eval{"❓ 9.3 ¿Aprobación Comercial SMART?"}
        act_sol_itemplan["📤 9.4 Envío Trama Generación Itemplan<br>(Datos de trama inicial + Cotización aprobada)"]
        act_recibe_fin["📥 Notificación Cierre de Obra Sisegos"]
    end

    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        act_val_cot["📋 9.3 Validación en 'Bandeja Validación Cotización'<br>(Revisión económica y archivos técnicos)"]
        gw_gestor_cot{"❓ 9.3 ¿Aprobar Cotización EECC?"}
        act_asig_grafo["📋 9.9 Asocia Grafo a PO Materiales<br>(Opción 'Subproyecto-pep-grafo')"]
        act_val_obra["📋 9.11 Validación en 'Bandeja Validación Obras'<br>(Descarga Expe_Termino y Revisa)"]
        gw_val_obra{"❓ 9.11 ¿Aprobar Expediente Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 9.2 Cotización en 'Bandeja Cotización Sisegos'<br>(Formulario de 27 campos: Metrados, Costos, KMZ)"]
        act_ejec_diseno["📋 9.7 Ejecución de Diseño en 'Gestión de Obra':<br>Carga POs MO/MAT, Expediente .rar y genera PO 10001-3"]
        gw_check_lic{"❓ ¿Requiere Licencia?"}
        act_ejec_lic["📋 9.8 Esfera Licencia: Marca FUITT/Expediente,<br>Datos Entidad y Voucher de Pago"]
        gw_check_mat{"❓ ¿Requiere Material?"}
        act_ejec_obra["📋 Ejecución Física del Enlace en Campo"]
        act_liquidar["📋 9.10 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado al 100% + Reflectometría y Perfil<br>c. Auditoría interna 4 puntos + Carga Expediente Término"]
    end

    subgraph sub_sirope ["Sistema Externo: SIROPE (Redes Ópticas)"]
        chk_sirope_3["🔍 Validación SIROPE Estado 3:<br>Enlace Físico Construido (RN-FIJ-013)"]
        chk_sirope_4["🔍 Validación SIROPE Estado 4:<br>Conectividad y Potencia Óptica Conforme (RN-FIJ-013)"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0 (Sistema Orquestador)"]
        st_pdt_cot["🏷️ Estado Solicitud: PDT. COTIZACIÓN<br>(Asigna Código CL)"]
        st_pdt_conf["🏷️ Estado Solicitud: PDT. CONFIRMACIÓN"]
        st_pdt_aprob["🏷️ Estado Solicitud: PDT. APROBACIÓN"]
        st_aprobado["🏷️ Estado Solicitud: APROBADO"]
        st_rechazado(["🔴 Estado Solicitud: RECHAZADO"])
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        act_gen_sol_oc["📋 9.5 Genera Solicitud CREACIÓN OC<br>(Monto MO cotizado en estado PENDIENTE)"]
        st_diseno["🏷️ Estado Itemplan: DISEÑO"]
        st_licencia["🏷️ Estado Itemplan: EN LICENCIA"]
        st_en_aprob["🏷️ Estado Itemplan: EN APROBACIÓN"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_oc_atendida{"❓ 9.11 ¿Solicitud Creación OC está Atendida?"}
        act_gen_sol_edit["📋 9.12 Generación Solicitud EDICIÓN OC<br>(Estado PENDIENTE si monto difiere)"]
        act_gen_sol_cert["📋 9.13 Generación Solicitud CERTIFICACIÓN OC<br>(Estado EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / ROBOTSAP / SAP ERP"]
        act_rpa_crear_oc["📋 9.6 Atención Creación OC en SAP<br>(Reporte CAPEX/OPEX → Cesta, OC, Monto SAP)"]
        act_rpa_vr["📋 9.9 Asignación Vale de Reserva (VR)<br>(ROBOTSAP / Integratel asigna VR a PO_MAT)"]
        act_rpa_edit_oc["📋 9.14 Atención Edición OC en SAP<br>(ROBOTOC/GETEC actualiza montos en SAP)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 9.15 Firmas en 'Bandeja Firmas Digitales':<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    subgraph sub_getec ["Actor: GETEC (Gestión Económica TDP)"]
        act_getec_cert["📋 9.15 Atención Certificación SAP<br>(Atención Masiva: Cód. Solicitud + Cód. Certificación SAP)"]
    end

    %% Fase 1: Cotización B2B Pre-Itemplan
    start_smart --> act_envio_sol
    act_envio_sol --> st_pdt_cot
    st_pdt_cot --> act_cotizar
    act_cotizar --> st_pdt_conf
    st_pdt_conf --> act_val_cot
    act_val_cot --> gw_gestor_cot

    gw_gestor_cot -->|"Rechaza"| st_rechazado
    gw_gestor_cot -->|"Aprueba"| st_pdt_aprob
    st_pdt_aprob --> gw_smart_eval

    gw_smart_eval -->|"Rechaza"| st_rechazado
    gw_smart_eval -->|"Aprueba"| st_aprobado
    st_aprobado --> act_sol_itemplan

    %% Fase 2: Creación Itemplan y Atención OC
    act_sol_itemplan --> st_prereg
    st_prereg --> act_gen_sol_oc
    act_gen_sol_oc --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_diseno

    %% Fase 3: Hitos Técnicos (Diseño, Licencia, VR)
    st_diseno --> chk_sirope_3
    chk_sirope_3 --> act_ejec_diseno
    act_ejec_diseno --> gw_check_lic

    gw_check_lic -->|"Sí Requiere"| st_licencia
    gw_check_lic -->|"No Requiere"| gw_check_mat
    st_licencia --> act_ejec_lic
    act_ejec_lic --> gw_check_mat

    gw_check_mat -->|"Sí Requiere"| st_en_aprob
    gw_check_mat -->|"No Requiere"| st_en_obra
    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    %% Fase 4: Ejecución y Liquidación
    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_terminado

    %% Fase 5: Validación de Obra y SIROPE Estado 4
    st_terminado --> chk_sirope_4
    chk_sirope_4 --> act_val_obra
    act_val_obra --> gw_check_oc_atendida
    gw_check_oc_atendida -->|"No atendida"| act_rpa_crear_oc
    gw_check_oc_atendida -->|"Atendida"| gw_val_obra

    gw_val_obra -->|"Rechazar"| st_en_obra
    gw_val_obra -->|"Aprobar"| act_gen_sol_cert
    gw_val_obra -->|"Aprobar (si monto MO difiere)"| act_gen_sol_edit

    %% Fase 6: Cierre Económico, Firmas y Certificación
    act_gen_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_gen_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_getec_cert
    act_getec_cert --> st_certificado
    st_certificado --> act_recibe_fin
    act_recibe_fin --> end_node(["🔴 Fin Sisegos (CERTIFICADO)"])
```

---

### 2.2 Diagrama de Secuencia E2E de Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor SMART as Web SMART (B2B)
    actor GI as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora
    participant HL as HubLean / Plan Obra 2.0
    participant SIR as SIROPE (Redes Ópticas)
    participant RPA as ROBOTOC / ROBOTSAP / SAP ERP
    actor FIRM as Firmantes Digitales (4 Niveles)
    actor GETEC as GETEC / Finanzas TDP

    Note over SMART,HL: FASE 1: SOLICITUD Y COTIZACIÓN B2B PRE-ITEMPLAN
    SMART->>HL: 1. Envía trama de solicitud de cotización (parámetros básicos, no última milla)
    HL->>HL: Valida parámetros, genera código CL y asigna estado PDT. COTIZACIÓN
    EECC->>HL: 2. Ingresa a "Bandeja Cotización Sisegos", completa formulario de 27 campos y sube KMZ
    EECC->>HL: 3. Envía cotización → Pasa a estado PDT. CONFIRMACIÓN
    GI->>HL: 4. Ingresa a "Bandeja Validación Cotización Sisegos" y aprueba
    HL->>SMART: 5. Transmite cotización aprobada a Web SMART (Estado PDT. APROBACIÓN)
    SMART->>HL: 6. Web SMART aprueba propuesta (Estado APROBADO) y solicita creación de Itemplan

    Note over SMART,RPA: FASE 2: REGISTRO DE OBRA Y ATENCIÓN OC EN SAP
    SMART->>HL: 7. Envía trama de generación de Itemplan
    HL->>HL: Genera Itemplan en PRE-REGISTRO con datos de cotización
    HL->>HL: Genera automáticamente Solicitud CREACIÓN OC (monto MO en PENDIENTE)
    RPA->>HL: 8. ROBOTOC/GETEC descarga reporte CAPEX/OPEX y atiende OC en SAP
    HL->>HL: Solicitud Creación OC pasa a ATENDIDO y transiciona Itemplan a DISEÑO

    Note over EECC,HL: FASE 3: HITOS TÉCNICOS (DISEÑO, SIROPE ESTADO 3, LICENCIA Y VR)
    SIR-->>HL: 9. Verificación SIROPE Estado 3: Enlace Físico Construido (RN-FIJ-013)
    EECC->>HL: 10. En "Gestión de Obra", aprueba diseño, carga exp. .rar y genera PO 10001-3
    HL->>HL: Transiciona a EN LICENCIA (o salta a EN APROBACIÓN / EN OBRA)
    EECC->>HL: 11. Registra entidades FUITT/Expediente y voucher de pago de tasas
    HL->>HL: Transiciona a EN APROBACIÓN (o salta a EN OBRA si no requiere material)
    GI->>HL: 12. Asocia Grafo en "Subproyecto-pep-grafo"
    RPA->>HL: 13. ROBOTSAP asigna Vale de Reserva (VR) a la PO de materiales
    HL->>HL: Transiciona a EN OBRA

    Note over EECC,HL: FASE 4: EJECUCIÓN FÍSICA Y LIQUIDACIÓN EN 3 PASOS
    EECC->>HL: 14. Ejecuta obras físicas de enlace
    EECC->>HL: 15. Liquidación manual PO MO en Detalle Itemplan (Liquidar PO MO)
    EECC->>HL: 16. Pre Liquidado al 100% con evidencias PDF (reflectometría y perfil)
    HL->>HL: 17. Audita 4 puntos internos (estaciones 100%, sin VR pdte, POs MO liq, PO MAT sin anulación)
    EECC->>HL: 18. Adjunta Expediente de Término en esfera Terminado
    HL->>HL: Transiciona Itemplan a estado TERMINADO

    Note over GI,GETEC: FASE 5: VALIDACIÓN DE EXPEDIENTE, SIROPE ESTADO 4 Y EDICIÓN OC
    SIR-->>HL: 19. Verificación SIROPE Estado 4: Conectividad y Potencia Conforme (RN-FIJ-013)
    GI->>HL: 20. En "Bandeja de Validación de Obras", descarga Expe_Termino y revisa
    critical Control de Bloqueo por OC
        HL->>HL: Verifica que Solicitud Creación OC esté ATENDIDA
    end
    GI->>HL: 21. Aprueba obra en Bandeja de Validación
    HL->>HL: Genera Solicitud CERTIFICACIÓN OC (EN ESPERA DE ACTA)
    opt Si monto liquidado MO difiere de Creación OC
        HL->>HL: Genera Solicitud EDICIÓN OC (PENDIENTE)
        RPA->>HL: ROBOTOC atiende Edición OC en SAP (Solicitud pasa a ATENDIDO)
    end
    par Circuito Jerárquico de 4 Firmas Digitales
        FIRM->>HL: Firma 1. Jefe EECC
        FIRM->>HL: Firma 2. Supervisor TDP
        FIRM->>HL: Firma 3. Jefe TDP
        FIRM->>HL: Firma 4. Gerente TDP
    end

    Note over HL,SMART: FASE 6: CERTIFICACIÓN CONTABLE Y NOTIFICACIÓN FINAL
    HL->>HL: Valida (4 Firmas OK + Edición Atendida) → Transiciona a EN CERTIFICACIÓN
    GETEC->>HL: 22. Carga código de certificación SAP en Atención Masiva
    HL->>HL: Solicitud Certificación pasa a ATENDIDO y transiciona Itemplan a CERTIFICADO
    HL->>SMART: 23. Emite notificación final de obra certificada a Web SMART
```

---

## 3. Procedimiento Detallado por Etapas

### 9.1 Solicitud de Cotización
* **Objetivo:** Recepción y admisión de la solicitud de cotización comercial enviada desde Web SMART.
* **Entradas:** Trama de datos con clasificación, nombre de estudio, tendido externo, tipo de enlace, tipo de cliente, longitud y latitud, principal/respaldo, segmento e indicador.
* **Actividades:** Evaluación preliminar de parámetros básicos, rechazo por datos incompletos o asignación de código de Carta de Liquidación (`CL`).
* **Salidas:** Código correlativo de Carta de Liquidación (`CL`) asignado.
* **Estado Resultante de la Solicitud:** `PDT. COTIZACIÓN`
* **Detalle Operativo:**
  La trama inicia cuando la plataforma Web SMART genera una solicitud de cotización para un cliente B2B, la cual es evaluada por HubLean en base a sus parámetros básicos. HubLean retorna el código de cotización **`CL`** (Carta de Liquidación).
  - Las solicitudes enviadas **no deben ser de última milla** y deben contener la totalidad de sus datos técnicos y georreferenciados completos.
  - La solicitud ingresa a la **“Bandeja Cotización Sisegos”** dentro de HubLean para su atención por la EECC asignada.
  - Dentro de la bandeja figura la solicitud de cotización vinculando su identificador **`SISEGO`** y el correlativo **`CL`**, en estado inicial **`PDT. COTIZACIÓN`**.

---

### 9.2 Cotización
* **Objetivo:** Elaborar y presupuestar la propuesta técnica y económica para el binomio `SISEGO-CL`.
* **Entradas:** Solicitud con identificadores `SISEGO` y `CL` en estado `PDT. COTIZACIÓN`.
* **Actividades:** Dimensionamiento en campo, cálculo de metrados, estimación de costos y carga de archivos de ruta.
* **Salidas:** Código CL valorizado, costos MO/MAT, nodo de conexión, duración, tipo de diseño y trazado KMZ.
* **Estado Resultante de la Solicitud:** `PDT. CONFIRMACIÓN`
* **Detalle Operativo:**
  Desde la **“Bandeja Cotización Sisegos”**, la EECC consulta la solicitud y completa el formulario estructurado con los siguientes **27 campos obligatorios**:
  - `TIPO RED`
  - `NODO PRINCIPAL`
  - `NODO RESPALDO`
  - `¿EBC?`
  - `FACILIDADES DE RED`
  - `CANTIDAD CTO`
  - `METROS TENDIDO AÉREO`
  - `METROS TENDIDO SUBTERRÁNEO`
  - `METROS NUEVA CANALIZACIÓN`
  - `CANT. CÁMARAS NUEVAS`
  - `CANT. POSTES NUEVOS`
  - `CANT. POSTES DE APOYO`
  - `CANT. APERTURA DE CÁMARA`
  - `REQUIERE SEIA`
  - `REQUIERE APROBACIÓN MML, MTC`
  - `REQUIERE APROBACIÓN INC (PMA)`
  - `DURACIÓN (DÍAS)`
  - `TIPO DISEÑO`
  - `COSTO OBRA CIVIL`
  - `COSTO MATERIALES`
  - `COSTO MANO DE OBRA`
  - `COSTO EXPEDIENTE EIA, CIRA, PMEA (S/.)`
  - `COSTO ADICIONALES ZONA RURAL (S/.)`
  - `COSTO TOTAL (S/.)`
  - `PERFIL`
  - `SISEGO COTIZADO`
  - `RUTAS (KMZ)`
  - `COMENTARIO`

  Una vez completado el registro y adjuntado el archivo de trazado georreferenciado (`.kmz`), la EECC acciona el botón de envío. La solicitud transiciona a la **“Bandeja Validación Cotización Sisegos”** en estado **`PDT. CONFIRMACIÓN`** para la evaluación del Gestor de Integratel asignado.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar técnicamente la propuesta por Integratel y tramitar su aprobación comercial ante Web SMART.
* **Entradas:** Cotización enviada en estado `PDT. CONFIRMACIÓN` con archivo KMZ y sustentos.
* **Actividades:** Revisión por el gestor (aprobar o rechazar), transmisión de trama a Web SMART y recepción de conformidad comercial.
* **Salidas:** Cotización aprobada comercialmente y habilitación para generar obra.
* **Estado Resultante de la Solicitud:** `PDT. APROBACIÓN` $\longrightarrow$ `APROBADO` (o `RECHAZADO`).
* **Detalle Operativo:**
  El gestor de Integratel se dirige a la **“Bandeja Validación Cotización Sisegos”**, donde revisa la cotización formulada por la EECC y sus archivos adjuntos:
  - **Rechazar:** La solicitud transiciona al estado **`RECHAZADO`**. Si el área comercial desea recotizar el requerimiento, Web SMART deberá enviar nuevamente el mismo número de `SISEGO` pero asociado a un nuevo código de `CL`.
  - **Aprobar:** El sistema HubLean transmite de forma automática la cotización estructurada hacia Web SMART, situando la solicitud en estado transitorio **`PDT. APROBACIÓN`**.
  
  Una vez que Web SMART recibe la trama, el área comercial emite su respuesta:
  - Si SMART rechaza, la solicitud pasa a `RECHAZADO`.
  - Si SMART aprueba comercialmente, la solicitud transiciona al estado definitivo **`APROBADO`**, y Web SMART dispara la petición de generación del Itemplan.

---

### 9.4 Registro de Obra
* **Objetivo:** Formalizar la apertura del Itemplan en el sistema orquestador HubLean.
* **Entradas:** Trama transaccional enviada por Web SMART para creación de Itemplan.
* **Actividades:** Ingesta de datos, instanciación del código de obra y fijación de parámetros cotizados.
* **Salidas:** Itemplan creado formalmente.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Web SMART envía la trama de generación del Itemplan. HubLean crea la obra en estado inicial **`PRE-REGISTRO`**, heredando automáticamente los valores enviados en la trama inicial y la estructura económica aprobada en la cotización comercial (`CL`).

---

### 9.5 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Disparar automáticamente la solicitud de creación de la OC en cola para SAP ERP.
* **Entradas:** Itemplan generado a partir de la trama de Web SMART.
* **Actividades:** Extracción del importe de Mano de Obra cotizado y registro de solicitud de compra.
* **Salidas:** Solicitud de Creación OC generada en estado `PENDIENTE`.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  En simultáneo con la creación del Itemplan, HubLean genera de forma automática una solicitud de **CREACIÓN OC** en estado **`PENDIENTE`** por el monto exacto de Mano de Obra registrado durante la cotización del `SISEGO/CL`.
  El Itemplan permanece en estado **`PRE-REGISTRO`**.

---

### 9.6 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear la Orden de Compra en SAP ERP y habilitar la fase técnica de diseño.
* **Entradas:** Solicitud de Creación OC en estado pendiente.
* **Actividades:** ROBOTOC / GETEC procesa pedido en SAP y carga atención masiva.
* **Salidas:** OC creada y vinculada al Itemplan.
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC descarga de HubLean el **“Reporte de Órdenes de Compra CAPEX/OPEX”**, filtra los casos pendientes de creación de OC y emite las órdenes de compra en SAP ERP.
  Posteriormente, ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  La solicitud de creación de OC pasa a estado `ATENDIDO` y el Itemplan transiciona inmediatamente al estado **`DISEÑO`**.

---

### 9.7 Ejecución de Diseño
* **Objetivo:** Generar el expediente técnico detallado y validar la construcción física previa en SIROPE.
* **Entradas:** OC atendida en SAP y verificación técnica de **SIROPE ESTADO 3 (Enlace Físico Construido)** (`RN-FIJ-013`).
* **Actividades:** Registrar POs adicionales, adjuntar expediente comprimido `.rar` y aprobar diseño.
* **Salidas:** Expediente de diseño aprobado y PO de diseño generada automáticamente.
* **Estado Resultante del Itemplan:** `EN LICENCIA` (o salta a `EN APROBACIÓN` / `EN OBRA`).
* **Detalle Operativo:**
  Con el Itemplan en estado **`DISEÑO`**, la empresa colaboradora ingresa al módulo **“Gestión de obra”**, consulta el Itemplan y acciona el botón **“Gestión”**:
  1. Ingresa a la esfera de **“Diseño”** para cargar las POs de Mano de Obra y Materiales si no se cargaron durante la cotización o si se requieren metrados adicionales.
  2. Acciona el botón **“Aprobar”** para desplegar el modal de ejecución de diseño.
  3. En esta sección debe:
     - Marcar las entidades a las cuales se solicitará licencia municipal (o seleccionar *“NO REQUIERE LICENCIA”*).
     - Cargar el archivo de **“Expediente diseño”** comprimido en formato `.rar` (conteniendo metrados, planos de planta, fotos y memorias descriptivas).
     - Indicar si requiere el uso de materiales de almacén.
  4. Al aceptar, el sistema verifica la conformidad de **SIROPE Estado 3** y genera automáticamente la **PO de Diseño de complejidad media** en estado validado:

| Código Partida | Descripción de Partida | Tipo | Baremo | Preciario | Cantidad | Total (S/) | Entidad |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`10001-3`** | DISEÑO COMPLEJIDAD MEDIA | CELADOR | 24 | 24.04 | 1 | **576.96** | Según subproyecto |

El Itemplan transiciona al estado **`EN LICENCIA`** (si se marcó *“No requiere licencia”*, se omite y pasa directo a `EN APROBACIÓN` o a `EN OBRA` si tampoco requiere materiales).

---

### 9.8 Ejecución de Entidades de Licencia
* **Objetivo:** Gestionar autorizaciones y permisos de vía pública ante municipios o MTC.
* **Entradas:** Diseño aprobado en estado `EN LICENCIA`.
* **Actividades:** Registrar tipo de permiso (FUITT o Expediente), datos de entidad y comprobantes de pago.
* **Salidas:** Licencias gestionadas con voucher de pago registrado.
* **Estado Resultante del Itemplan:** `EN APROBACIÓN` (o salta a `EN OBRA`).
* **Detalle Operativo:**
  En estado **`EN LICENCIA`** (proceso omitido si se marcó *“No requiere licencia”*), la empresa colaboradora acciona el botón de **“Gestión”** y se dirige a la esfera de **“Licencia”**:
  - Hace clic sobre el botón del *“ojito”* para marcar si la PO de Licencia corresponde a **FUITT** o **Expediente técnico**.
  - Registra los datos de la entidad: tipo, evidencia documental, ubicación geográfica y fechas de vigencia.
  - Al realizarse el pago de tasas municipales, registra en cada entidad el **voucher / comprobante de pago bancario**.

Con esta acción, el Itemplan transiciona al estado **`EN APROBACIÓN`** (o a `EN OBRA` si no requiere materiales).

---

### 9.9 Atención Vale de Reserva (VR)
* **Objetivo:** Asignar imputación presupuestaria (PEP/Grafo) y emitir Vale de Reserva para retiro de materiales.
* **Entradas:** PO de materiales registrada en estado `EN APROBACIÓN`.
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  Una vez atendido el pago de licencias, el Itemplan se encuentra en estado **`EN APROBACIÓN`** (proceso omitido si se marcó *“No requiere material”*):
  - El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, a nivel de PEP, Sisego o Itemplan.
  - Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario responsable de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.

Con la asignación del VR, el Itemplan transiciona formalmente al estado **`EN OBRA`**.

---

### 9.10 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución física final, conciliar partidas ejecutadas y cargar evidencias documentales.
* **Entradas:** Obra ejecutada en campo en estado `EN OBRA`.
* **Actividades:** Liquidar POs de mano de obra, validar auditoría interna de 4 puntos y cargar expediente de término.
* **Salidas:** Obra liquidada y expediente trasladado a la bandeja de validación.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  La empresa colaboradora se encarga de liquidar su obra en **3 pasos secuenciales obligatorios**:

  - **a) Liquidación de POs Manual:**  
    Ingresa a **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic en el botón **“Liquidar PO MO”**. Elige si edita la cantidad de las partidas ejecutadas y/o liquida la PO de Mano de Obra.

  - **b) Liquidación en Gestión (Pre Liquidado):**  
    Ingresa a **“Gestión”**, se sitúa en la esfera de **“Pre Liquidado”** y hace clic en el botón **“Porcentaje”**. En este modal coloca las POs de Mano de Obra trabajadas al **100%** y carga obligatoriamente sus evidencias en formato PDF:
    - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
    - `PERFIL (PDF)`  
    Por último, acciona el botón **“Liquidar”**.

  - **c) Validación Interna de 4 Puntos y Carga de Expediente (`RN-FIJ-019`):**  
    El sistema somete el Itemplan a una auditoría automatizada y bloqueante de 4 puntos:
    1. `¿ESTACIONES LIQUIDADAS (100%)?` (Validado en el paso b).
    2. `¿SIN VALE RESERVA PENDIENTE?` (Todos los materiales con Vale de Reserva asignado).
    3. `¿TODAS PO MO LIQUIDADOS?` (Validado en el paso a).
    4. `¿PO MAT PENDIENTE DE ANULAR?` (Materiales sin solicitudes de anulación activas).

    Superados los 4 puntos, la empresa colaboradora ingresa a **“Gestión”**, esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (evidencias, archivos y detalle final de la obra). El Itemplan transiciona al estado **`TERMINADO`** y pasa a la **“Bandeja de Validación de Obras”**.

---

### 9.11 Validación de la Obra
* **Objetivo:** Validar la liquidación final, comprobar conformidad en SIROPE Estado 4 y autorizar la certificación.
* **Entradas:** Expediente de término, POs liquidadas y verificación técnica de **SIROPE ESTADO 4 (Conectividad y Potencia Óptica Conforme)** (`RN-FIJ-013`).
* **Actividades:** Revisar expediente, verificar SIROPE y OC atendida, aprobar o rechazar.
* **Salidas:** Obra validada para certificación o devuelta a campo.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza).
* **Detalle Operativo:**
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, descarga las evidencias desde el campo files en `Expe_Termino` y valida la obra desde el botón **“Editar”**:
  - Se abre una ventana modal con el detalle de las áreas de mano de obra y sus montos finales.
  - **Rechazar:** Envía el Itemplan nuevamente al estado **`EN OBRA`**, obligando a la empresa colaboradora a reliquidar.
  - **Aprobar:** Continúa el flujo en estado **`TERMINADO`** y genera de forma automática las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.

  > ⚠️ **Controles Bloqueantes Mandatorios:**
  > 1. El sistema valida que el enlace cuente con el **Estado 4 en SIROPE** (potencia óptica y enlace funcional conforme). Si no está conforme, se rechaza la validación.
  > 2. Si la solicitud de Creación OC aún no se encuentra en estado `ATENDIDO`, HubLean bloquea la validación total del expediente.

---

### 9.12 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre el importe de creación de OC y la liquidación final de la obra.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** Comparar montos y generar solicitud de compra por el saldo diferencial.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema compara de forma automática el monto de Creación de OC con el de la liquidación final de Mano de Obra:
  - Si el monto de Creación OC es **diferente** al de la liquidación final, el sistema genera automáticamente una solicitud de orden de compra de tipo **`EDICIÓN OC`** en estado **`PENDIENTE`**.
  - Si **no existe diferencia de montos**, la solicitud de Edición de OC no se genera.

El Itemplan permanece en estado **`TERMINADO`**.

---

### 9.13 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente la certificación contable y suscripción de actas de obra corporativa.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** HubLean genera la solicitud de certificación en cola.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El sistema genera automáticamente una solicitud de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**.
  Esta solicitud irá cambiando de estado dependiendo de si se atienden primero las firmas digitales, la edición de OC o ambos requisitos. El Itemplan continúa en **`TERMINADO`**.

---

### 9.14 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el valor de la Orden de Compra en SAP ERP para equiparar la liquidación final.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** Actualizar SAP y registrar atención masiva.
* **Salidas:** OC actualizada en SAP y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC descarga el “Reporte de Órdenes de Compra CAPEX/OPEX”, filtra los casos pendientes de edición de OC y actualiza las líneas de pedido en SAP ERP.
  Posteriormente, ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan continúa en **`TERMINADO`**.

---

### 9.15 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Suscribir las actas formales mediante circuito digital y certificar contablemente la obra ante SAP ERP y Web SMART.
* **Entradas:** Solicitud de certificación creada y edición atendida.
* **Actividades:** Suscripción digital jerárquica, carga de código de certificación SAP y notificación a Web SMART.
* **Salidas:** Certificación emitida, cierre contable y notificación B2B.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Consta de dos fases correlativas:

  - **a) Circuito Jerárquico de Firmas Digitales (`RN-FIJ-020`):**  
    Generada la solicitud de certificación, cada uno de los responsables configurados para el subproyecto ingresa a la **“Bandeja de Firmas Digitales”** y suscribe el acta en estricto orden secuencial:
    $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
    Una vez que todos los usuarios han firmado:
    - Si la solicitud de Edición de OC **aún no se atiende**, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan continúa en `TERMINADO`).
    - Si **ya se atendió la edición** (o si la obra no requirió edición), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.

  - **b) Asignación del Código / Número de Certificación SAP y Cierre Comercial:**  
    Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle:
    $$\text{[cód. Solicitud – código de certificación SAP]}$$
    La solicitud de certificación de OC cambia su estado a `ATENDIDO`.
    Con esta última acción:
    1. El estado del Itemplan cambia formalmente a **`CERTIFICADO`**.
    2. HubLean emite la notificación de conformidad y cierre de provisión hacia la plataforma **Web SMART**, culminando el ciclo de vida de la obra de Sisegos.

---

## 4. Matriz Oficial de Estados y Transiciones de Itemplan

### 4.1 Ciclo de Cotización Pre-Itemplan (Web SMART $\longleftrightarrow$ HubLean)

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **C1**| *N/A (Inicio)* | Web SMART envía trama de solicitud cotización | `PDT. COTIZACIÓN` | Web SMART / HubLean | *Bandeja Cotización Sisegos* (Asigna CL) |
| **C2**| `PDT. COTIZACIÓN` | EECC cotiza formulario de 27 campos y KMZ | `PDT. CONFIRMACIÓN`| EECC | *Bandeja Cotización Sisegos* |
| **C3a**| `PDT. CONFIRMACIÓN`| Gestor Integratel aprueba propuesta | `PDT. APROBACIÓN` | Gestor Integratel | *Bandeja Validación Cotización Sisegos* |
| **C3b**| `PDT. CONFIRMACIÓN`| Gestor Integratel rechaza propuesta | `RECHAZADO` | Gestor Integratel | *Bandeja Validación Cotización Sisegos* |
| **C4a**| `PDT. APROBACIÓN` | Web SMART aprueba propuesta técnica/económica | `APROBADO` | Web SMART (B2B) | Interfaz API Web SMART |
| **C4b**| `PDT. APROBACIÓN` | Web SMART rechaza propuesta técnica/económica | `RECHAZADO` | Web SMART (B2B) | Interfaz API Web SMART |

### 4.2 Ciclo de Vida del Itemplan (Construcción y Certificación)

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `APROBADO` (Cotiz.)| SMART envía trama de creación de Itemplan | `PRE-REGISTRO` | Web SMART / HubLean | Core HubLean / API SMART | Hereda montos de cotización CL aprobada. |
| **2** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP ERP | `DISEÑO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Creación OC pasa a `ATENDIDO`. |
| **3** | `DISEÑO` | EECC aprueba diseño (Verifica SIROPE Est. 3) | `EN LICENCIA` | EECC | *Gestión de Obra* (Esfera Diseño) | Genera PO Diseño `10001-3` (S/ 576.96). |
| **4** | `EN LICENCIA` | EECC registra entidades FUITT/Exp. y voucher | `EN APROBACIÓN` | EECC | *Gestión de Obra* (Esfera Licencia) | Omitido si no requiere licencia. |
| **5** | `EN APROBACIÓN` | Integratel asocia Grafo y asigna VR | `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* | Omitido si no requiere materiales. |
| **6** | `EN OBRA` | Liquidación PO MO + Pre Liquidado 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* | Carga reflectometría y perfil PDF. |
| **7** | `EN OBRA` | Auditoría 4 puntos OK y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Auditoría Interna | Pasa a *Bandeja de Validación de Obras*. |
| **8a**| `TERMINADO` | Gestor aprueba obra (Verifica SIROPE Est. 4) | `TERMINADO` | Gestor Integratel | *Bandeja de Validación de Obras* | Exige OC atendida; dispara Edición y Cert. |
| **8b**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | *Bandeja de Validación de Obras* | Envía a EECC a reliquidar partidas en campo. |
| **9** | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Estado Solicitud Edición pasa a `ATENDIDO`. |
| **10**| `TERMINADO` | 4 firmas OK y Edición atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | *Bandeja de Firmas Digitales* | Solicitud Certificación pasa a `PENDIENTE`. |
| **11**| `EN CERTIFICACIÓN`| GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Cert. pasa a `ATENDIDO` (Fin obra). |

---

## 5. Catalogación de Tipos de Estudio No Paquetizados

### 5.1 Criterios de Creación de Itemplan No Paquetizado
Para la cotización de factibilidad técnica y diseño B2B en el módulo *Bandeja Cotización Sisegos*, la selección del **Tipo de Diseño / Estudio** determina si la Mano de Obra (MO) se genera empaquetada o requiere creación manual por la EECC.

### 5.2 Catálogo Oficial de 12 Tipos de Estudio No Paquetizados
Si el estudio se clasifica en cualquiera de los siguientes 12 tipos, el sistema **no genera automáticamente** la `PO MO PQT`:
1. **Estudio de Campo**
2. **Habilitaciones de Hilos**
3. **Traslados**
4. **Obras Civiles**
5. **Fibras Oscuras**
6. **Estudio CATV**
7. **Estudio FO Acceso Operador Principal**
8. **Estudio FO Terceros**
9. **Estudio GPON**
10. **Estudio Infraestructura**
11. **Estudio Radioenlaces**
12. **Potencia**

### 5.3 Regla Operativa para EECC y Aprobación
- La EECC debe registrar manualmente en el sistema la **`PO MO`**, la **`PO Diseño`** y la **`PO Licencia`** (si amerita).
- Una vez que la EECC completa el formulario modular (Datos Principales, Metrados por tramo, Entidades/Licencias y Costos), aprueba el segmento y solicita la creación del Itemplan para continuar con la emisión de OC en GETEC.

---

## 6. Procedimientos Especiales de Gestión Operativa

### 6.1 Proceso de Obras Truncas (`RN-FIJ-039`)
- **Estados Permitidos:** Disponible desde `DISEÑO` hasta `PRE-LIQUIDADO`.
- **Requisitos Obligatorios:** Seleccionar Motivo del desplegable, ingresar Comentario y adjuntar Evidencia documental.
- **Efectos:** El estado pasa a `TRUNCO`, emitiendo solicitud de anulación de posición OC por el saldo no ejecutado.

### 6.2 Proceso de Cancelación de Itemplan (`RN-FIJ-038`)
- **Alcance Operativo:** Disponible para el Gestor Integratel desde `PRE-REGISTRO` hasta `TERMINADO`. Exige motivo justificado y evidencia.
- **Restricción de OC en Trámite:** Si existe una Solicitud de Creación de OC activa o en trámite en SAP, el sistema impide la cancelación directa, exigiendo suspender previamente la solicitud a estado de **Quiebre**.

### 6.3 Gestión de Quiebres y Suspensión de Solicitudes OC (`RN-FIJ-044`)
- **Bandeja de Quiebre GETEC:** Suspensión formal de solicitudes OC por errores presupuestales, falta de saldo en PEP o error en cesta SAP.
- **Liberación:** Exige corrección por GETEC o re-imputación de PEP contable para reanudar el circuito de compras.

### 6.4 Auditoría Bloqueante de 4 Puntos de Liquidación (`RN-FIJ-019`)
El sistema bloquea el avance a `TERMINADO` si no se cumplen estrictamente:
1. Las estaciones de trabajo al 100% liquidadas con sus PDFs reflectométricos y de perfil.
2. Vales de Reserva atendidos en su totalidad sin pendientes de despacho.
3. Todas las POs de Mano de Obra en estado liquidado.
4. Materiales sin solicitudes de anulación pendientes.

---

## 7. Puntos de Integración Asíncrona y Sistemas Externos

- **Web SMART (B2B Gateway):**
  - Envío y recepción bidireccional de solicitudes de cotización, respuestas de aprobación y emisión de órdenes de creación de Itemplan.
  - Recepción de notificación de cierre contable y disponibilidad del circuito B2B.
- **SIROPE (Sistema de Redes Ópticas):**
  - **Estado 3:** Confirmación obligatoria de enlace físico construido previo a la aprobación de diseño.
  - **Estado 4:** Validación obligatoria de potencia óptica y atenuación conforme previo a la validación de obra.
- **SAP ERP (Módulos MM / FI / PM):**
  - Creación, modificación y certificación de órdenes de compra dedicadas a enlaces corporativos.
  - Imputación contable sobre elementos PEP y grafos.
  - Despacho y liquidación de Vales de Reserva (VR).
- **ROBOTOC / ROBOTSAP:** Automatización robótica desatendida para extracción de pendientes, creación de pedidos y asignación masiva de VR.
- **AWS MSK (FastData / Kafka):**
  - Tópico `fija.sisegos.solicitud_cotizacion_recibida`: Entrada de nueva trama B2B de Web SMART.
  - Tópico `fija.sisegos.cotizacion_aprobada`: Evento de aprobación comercial.
  - Tópico `fija.sisegos.itemplan_registrado`: Disparo de apertura de obra.
  - Tópico `fija.sisegos.sirope_validado`: Trazabilidad de hitos SIROPE Estados 3 y 4.
  - Tópico `fija.sisegos.obra_liquidada`: Disparo de eventos al transicionar a `TERMINADO`.
  - Tópico `fija.sisegos.certificado`: Evento final de cierre contable y notificación a Web SMART.

---

## 8. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Prerrequisito de Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-010`](../../../01_glosario/reglas_negocio/fija.md): Hitos Secuenciales Obligatorios (Diseño `10001-3` $\rightarrow$ Licencias $\rightarrow$ Vale de Reserva).
* [`RN-FIJ-013`](../../../01_glosario/reglas_negocio/fija.md): Protocolo Bidireccional Web SMART y Validaciones SIROPE (Estados 3 y 4).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra.
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
* [`RN-FIJ-038`](../../../01_glosario/reglas_negocio/fija.md): Restricciones y Cancelación de Itemplan.
* [`RN-FIJ-039`](../../../01_glosario/reglas_negocio/fija.md): Procedimiento de Obras Truncas y Liquidación Parcial.
* [`RN-FIJ-044`](../../../01_glosario/reglas_negocio/fija.md): Gestión de Quiebres y Liberación Masiva de Solicitudes OC.
