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
  - HU-FIJ-015
  - HU-FIJ-095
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
> **Cobertura de Historias:** `HU-FIJ-015`, `HU-FIJ-095`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE EMERGENCIAS (Versión 2.0)`

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Establecer el flujo operativo oficial para la atención prioritaria de **Obras de Emergencia** ante cortes imprevistos de servicio, actos vandálicos, averías críticas o afectaciones severas de fuerza mayor en la infraestructura de fibra óptica y red fija.

El proceso se distingue por una bifurcación operativa según la presencia de materiales en la cotización:
1. **Con Registro de PO de Materiales (`PO_MAT`):** Permite el despacho urgente de insumos mediante Vale de Reserva (VR Express). El Itemplan pasa de `PRE-REGISTRO` a **`EN APROBACIÓN`** para asociar Grafo y asignar VR, transitando de inmediato a **`EN OBRA`** para iniciar los trabajos en campo **sin esperar la atención previa de la Orden de Compra (OC)** en SAP. La Solicitud de Creación de OC se tramita en paralelo por ROBOTOC/GETEC.
2. **Sin Registro de PO de Materiales (Solo Mano de Obra - MO):** El Itemplan sigue un curso regular donde se requiere obligatoriamente que la Solicitud de Creación de OC sea atendida en SAP por ROBOTOC/GETEC para pasar de `PRE-REGISTRO` a **`EN OBRA`**.
3. **Punto de Control y Bloqueo en Validación de Obra:** En la fase de terminación (`TERMINADO`), el sistema HubLean **bloquea la validación total del expediente si la Solicitud de Creación de OC aún no ha sido atendida en SAP ERP**, garantizando que ninguna obra sea certificada sin cobertura presupuestal regularizada.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor Integratel | Jefe Obra EECC | ROBOTOC / ROBOTSAP | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Registro de Obra Emergencia** | **A / R** | I | - | - | - | **A (Estado PRE-REGISTRO)** |
| **2. Cotización MO y MAT** | I | **A / R** | - | - | - | **C (Estado PRE-REGISTRO)** |
| **3. Validación de Cotización** | **A / R** | C | - | - | - | **A (Dispara Sol. OC / Bifurca)** |
| **4. Asignación de Grafo y VR Express** | **A / R** | I | **A / R (ROBOTSAP)** | - | - | **A (Pase a EN OBRA)** |
| **5. Atención Solicitud Creación OC** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Regularización SAP)** |
| **6. Liquidación 3 Pasos y 4 Puntos** | I | **A / R** | - | - | - | **A (Estado TERMINADO)** |
| **7. Validación de Obra (Bloqueo OC)** | **A / R** | C | - | - | - | **A (Verifica OC Atendida)** |
| **8. Edición OC (si difiere monto)** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Estado PENDIENTE)** |
| **9. Circuito 4 Firmas Digitales** | **A / R** | **A / R** | - | - | **A / R** | **A (Sincronización)** |
| **10. Atención Certificación en SAP** | I | I | - | **A / R** | - | **A (Estado CERTIFICADO)** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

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

    %% Secuencia Operativa Emergencias
    start_node --> act_reg_emergencia
    act_reg_emergencia --> st_prereg
    st_prereg --> act_cotizar
    act_cotizar --> gw_val_cot

    %% Validación Cotización
    gw_val_cot -->|"Aprueba"| act_gen_sol_oc
    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar

    %% Disparo Asíncrono de Creación OC en SAP
    act_gen_sol_oc --> act_rpa_crear_oc

    %% Bifurcación por Presencia de PO Materiales
    act_gen_sol_oc --> gw_check_pomat

    %% Rama A: Con Materiales (Vía Rápida VR Express)
    gw_check_pomat -->|"SÍ Registra PO_MAT"| st_en_aprob
    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    %% Rama B: Sin Materiales (Requiere OC Atendida previamente)
    gw_check_pomat -->|"NO Registra PO_MAT"| act_rpa_crear_oc
    act_rpa_crear_oc -.->|"OC Atendida (Solo MO)"| st_en_obra

    %% Ejecución y Liquidación
    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_terminado

    %% Validación de Obra y Bloqueo de OC
    st_terminado --> act_val_obra
    act_val_obra --> gw_check_oc_atendida

    gw_check_oc_atendida -->|"NO: OC Pendiente en SAP"| act_rpa_crear_oc
    gw_check_oc_atendida -->|"SÍ: OC Atendida OK"| gw_val_obra

    gw_val_obra -->|"Aprueba"| act_gen_sol_cert
    gw_val_obra -->|"Aprueba (si difiere monto)"| act_gen_sol_edit
    gw_val_obra -->|"Rechaza"| st_en_obra

    %% Cierre Paralelo
    act_gen_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_gen_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    %% Sincronización y Certificación
    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_getec_cert
    act_getec_cert --> st_certificado
    st_certificado --> end_node(["🔴 Fin Emergencias"])
```

---

### 2.2 Diagrama de Secuencia E2E de Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor GI as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora
    participant HL as HubLean / Plan Obra 2.0
    participant RPA as ROBOTOC / ROBOTSAP
    actor FIRM as Firmantes Digitales (4 Niveles)
    actor GETEC as GETEC / Finanzas TDP

    Note over GI,HL: FASE 1: REGISTRO Y COTIZACIÓN (PRE-REGISTRO)
    GI->>HL: 1. Registra formulario de Emergencia (17 campos)
    HL->>HL: Genera Itemplan en estado PRE-REGISTRO
    EECC->>HL: 2. Carga partidas MO/MAT y adjunta archivo de cotización
    EECC->>HL: 3. Presiona "Enviar cotización"
    GI->>HL: 4. Valida cotización (Aprueba)
    HL->>HL: Genera Solicitud CREACIÓN OC (ej. 2026-06-00143)

    alt Con PO de Materiales (PO_MAT registrada)
        Note over HL,EECC: FASE 2A: RETIRO URGENTE CON VALE DE RESERVA (SIN ESPERAR OC)
        HL->>HL: Transiciona a estado EN APROBACIÓN
        GI->>HL: Asocia Grafo en "Subproyecto-pep-grafo"
        RPA->>HL: Asigna Vale de Reserva (VR) a la PO de materiales
        HL->>HL: Transiciona inmediatamente a estado EN OBRA
        EECC->>HL: Retira materiales de almacén y repara corte en campo
        HL-->>RPA: En paralelo: procesa Solicitud de Creación OC en SAP
    else Sin PO de Materiales (Solo Mano de Obra)
        Note over HL,RPA: FASE 2B: FLUJO REGULAR (ESPERA OC ATENDIDA)
        RPA->>HL: Atiende OC en SAP (Cesta, OC, Monto)
        HL->>HL: Transiciona a estado EN OBRA
        EECC->>HL: Ejecuta trabajos en campo
    end

    Note over EECC,HL: FASE 3: LIQUIDACIÓN DE OBRA Y VALIDACIÓN INTERNA
    EECC->>HL: 5. Liquidación manual PO MO
    EECC->>HL: 6. Pre Liquidado al 100% y adjunta reflectometría y perfil PDF
    HL->>HL: 7. Audita 4 puntos de control internos
    EECC->>HL: 8. Adjunta Expediente de Término en esfera Terminado
    HL->>HL: Transiciona a estado TERMINADO

    Note over GI,GETEC: FASE 4: VALIDACIÓN DE OBRA Y SINCRONIZACIÓN DE OC
    GI->>HL: 9. Ingresa a "Bandeja de Validación de Obras"
    HL->>HL: Valida si la Solicitud Creación OC ya está ATENDIDA
    opt Si Solicitud OC sigue pendiente en SAP
        HL-->>GI: BLOQUEO: No se permite validación total hasta que la OC esté atendida
        RPA->>HL: Atiende OC pendiente en SAP
    end
    GI->>HL: 10. Aprueba validación de obra
    HL->>HL: Genera Solicitud CERTIFICACIÓN OC (EN ESPERA DE ACTA)
    opt Si monto liquidado MO difiere de OC inicial
        HL->>HL: Genera Solicitud EDICIÓN OC (PENDIENTE)
        RPA->>HL: Atiende Edición OC en SAP (ATENDIDO)
    end

    Note over FIRM,GETEC: FASE 5: FIRMAS DIGITALES Y CERTIFICACIÓN CONTABLE
    par Circuito de 4 Firmas Digitales
        FIRM->>HL: Firma 1. Jefe EECC
        FIRM->>HL: Firma 2. Supervisor TDP
        FIRM->>HL: Firma 3. Jefe TDP
        FIRM->>HL: Firma 4. Gerente TDP
    end
    HL->>HL: Valida (4 Firmas OK + Edición Atendida) → Transiciona a EN CERTIFICACIÓN
    GETEC->>HL: 11. Carga código de certificación de SAP ERP
    HL->>HL: Transiciona a estado final CERTIFICADO
```

---

## 3. Procedimiento Detallado por Etapas

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Emergencia en el sistema.
* **Entradas:** Proyecto, subproyecto, coordenadas y sustento de la avería.
* **Actividades:** Registrar datos, adjuntar documentos y guardar.
* **Salidas:** Itemplan creado.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel (empresa asociada `TDP`), el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Emergencia es necesario que el gestor (Integratel) ingrese a los módulos de **“Registro de Itemplan”** o **“Registro de Itemplan O&M”**, según corresponda. Dentro tendrá que completar un formulario con los siguientes campos obligatorios:
  - `FASE` (año actual)
  - `PROYECTO` [menú desplegable]
  - `SUBPROYECTO` [menú desplegable]
  - `UBICACION DE LAS COORDENADAS X Y`
  - `CENTRAL` [según la ubicación se asigna un MDF]
  - `JEFATURA` [toma valor del MDF]
  - `ZONAL` [toma valor del MDF]
  - `EMPRESA COLABORADORA` [toma valor del MDF]
  - `COORDENADAS X` [visualización]
  - `COORDENADAS Y` [visualización]
  - `EMPRESA ELECTRICA` [menú desplegable]
  - `INDICADOR (CÓDIGO ÚNICO)` [valor texto libre]
  - `NOMBRE DEL PLAN` [valor texto libre]
  - `FECHA DE INICIO` [valor fecha libre]
  - `FECHA PREV. EJECUCION` [valor fecha libre]
  - `REQUIERE COTIZACION` [Sí]
  - `ARCHIVO DE COTIZACIÓN` [archivo con la necesidad / sustento de la avería]
  
  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. Se generará el código Itemplan (ejemplo `26-7288232145`) en estado **`PRE-REGISTRO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener propuesta económica de la contratista para atender la emergencia.
* **Entradas:** Itemplan generado en estado `PRE-REGISTRO`.
* **Actividades:** EECC registra montos y envía cotización.
* **Salidas:** Cotización registrada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  La empresa colaboradora debe dirigirse al módulo **“Registro de Cotización Red”** y consultar el Itemplan para cotizar la obra:
  - Dentro de **“Detalle Itemplan”** se suben las partidas de Mano de Obra (MO) y/o Materiales (MAT).
  - Al accionar el botón **“Editar”**, se visualiza en los campos `MONTO MO` y `MONTO MAT` los valores numéricos correspondientes al total de POs de Mano de Obra y Materiales registrados.
  - Se debe cargar el archivo sustentatorio (`.pdf`, `.doc`, `.xlsx`, `.zip`, `.ppt`) con el detalle de la cotización.
  - Una vez guardada la información, se visualiza el botón **“Enviar cotización”**, el cual debe ser accionado por la EECC para que el gestor responsable valide dicha información. El Itemplan permanece en **`PRE-REGISTRO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar la propuesta económica y habilitar el despacho o trámite de compra.
* **Entradas:** Cotización y sustento.
* **Actividades:** Aprobar, devolver o rechazar.
* **Salidas:** Resultado de evaluación y bifurcación operativa.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` / `EN APROBACIÓN` / `CANCELADO`
* **Detalle Operativo:**
  El gestor ingresa al módulo **“Validación Cotización Red”** y consulta el Itemplan para realizar la validación. Revisa montos y sustento para decidir:
  - **Aprueba:** Genera la solicitud de Creación de OC y continúa el flujo de obra.
  - **Devuelve:** Devuelve el Itemplan a la bandeja de registro cotización red de la empresa colaboradora para subsanación.
  - **Rechaza:** Cancela el Itemplan (estado **`CANCELADO`**) y culmina el flujo de obra.
  
  **Bifurcación según presencia de PO de Materiales (`PO_MAT`):**
  - **SI registra `PO_MAT`:** HubLean envía el Itemplan al estado **`EN APROBACIÓN`** para que se asigne Grafo y se atienda el Vale de Reserva (VR), y de ahí pase de inmediato a **`EN OBRA`** (sin requerir la atención previa de la OC).
  - **NO registra `PO_MAT` (Solo MO):** Se debe atender obligatoriamente la solicitud de Creación de OC generada para que el Itemplan pase al siguiente estado (**`EN OBRA`**).

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar formalmente la creación de la OC en SAP ERP.
* **Entradas:** Cotización aprobada por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud en cola.
* **Salidas:** Código de Solicitud OC generado.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Al validar una cotización desde “Validación Cotización Red”, el sistema (HubLean) genera automáticamente un código de solicitud de **CREACIÓN OC** (ejemplo `2026-06-00143`). Este código sirve para que el robot `ROBOTOC` o un usuario de GETEC gestione la creación de la orden de compra en SAP.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear la Orden de Compra en SAP ERP y asociarla al Itemplan.
* **Entradas:** Solicitud de Creación OC en estado pendiente.
* **Actividades:** GETEC / ROBOTOC crea OC y registra atención masiva.
* **Salidas:** OC creada y solicitud atendida.
* **Estado Resultante del Itemplan:** `EN APROBACIÓN` / `EN OBRA`
* **Detalle Operativo:**
  - **En caso de que NO se haya registrado PO de Materiales:** El Itemplan sigue un proceso regular al de Planta Externa. El robot `ROBOTOC` o GETEC descarga el “Reporte de Órdenes de Compra CAPEX/OPEX”, atiende en SAP y en **“Atención Masiva de OC Capex/Opex”** carga el archivo con el detalle (`cód. Solicitud – cesta – orden de compra – monto SAP`). La solicitud pasa a `ATENDIDO` y el Itemplan transiciona a **`EN OBRA`**.
  - **En caso de que SÍ se haya registrado PO de Materiales:** La atención de la OC en SAP se procesa en paralelo a los trabajos de campo. La solicitud pasa a `ATENDIDO`, quedando registrada para la validación final.

---

### 9.6 Atención Vale de Reserva (VR Express)
* **Objetivo:** Asignar materiales de almacén y despachar insumos para la emergencia.
* **Entradas:** PO de materiales registrada.
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  En caso de que se hayan registrado materiales, **NO ES NECESARIO ATENDER LA SOLICITUD DE CREACIÓN OC PREVIAMENTE**; el Itemplan pasa al estado **`EN APROBACIÓN`** tras la validación de cotización:
  - El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, a nivel de PEP, Sisego o Itemplan.
  - Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.
  
  Con esta última acción, el Itemplan transiciona de inmediato al estado **`EN OBRA`**, habilitando el retiro físico de insumos y los trabajos en campo.

---

### 9.7 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final de la reparación y conciliar partidas.
* **Entradas:** Obra física ejecutada en campo.
* **Actividades:** Liquidar POs, cargar evidencias y expediente de término.
* **Salidas:** Obra liquidada y expediente cargado.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  La empresa colaboradora se encarga de liquidar su obra mediante **3 pasos obligatorios**:
  1. **Liquidación de POs Manual:** En **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic en **“Liquidar PO MO”**. Elige si edita la cantidad de partidas y/o liquida la PO de Mano de Obra.
  2. **Liquidación en Gestión:** Ingresa a **“Gestión”**, esfera de **“Pre Liquidado”**, clic en el botón **“Porcentaje”**. Coloca las POs de Mano de Obra trabajadas al **100%** y carga obligatoriamente sus evidencias en PDF:
     - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
     - `PERFIL (PDF)`
     Luego hace clic en el botón **“Liquidar”**.
  3. **Validación Interna de 4 Puntos y Carga de Expediente:**
     El sistema valida internamente 4 puntos bloqueantes:
     - `¿ESTACIONES LIQUIDADAS (100%)?` (Validado en paso b).
     - `¿SIN VALE RESERVA PENDIENTE?` (Todos los materiales con VR asignado).
     - `¿TODAS PO MO LIQUIDADOS?` (Validado en paso a).
     - `¿PO MAT PENDIENTE DE ANULAR?` (Materiales sin solicitud de anulación activa).
     
     Luego, la EECC ingresa a **“Gestión”**, esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (evidencias, archivos y detalle final). El Itemplan pasa a **`TERMINADO`** y se traslada a la **“Bandeja de Validación de Obras”**.

---

### 9.8 Validación de la Obra
* **Objetivo:** Validar la liquidación técnica y verificar regularización de OC.
* **Entradas:** Expediente de término y POs liquidadas.
* **Actividades:** Revisar evidencias, verificar atención de OC y aprobar/rechazar.
* **Salidas:** Obra validada para certificación.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza).
* **Detalle Operativo:**
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, descarga las evidencias desde el campo files en `Expe_Termino` y valida la obra desde el botón **“Editar”**:
  - Se abre una ventana donde se visualiza el detalle de las áreas de mano de obra con su monto final.
  - **Rechazar:** Envía nuevamente el Itemplan al estado **`EN OBRA`**, donde la EECC deberá liquidar nuevamente.
  - **Aprobar:** Continúa el flujo en estado **`TERMINADO`**, y genera de forma automática las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.
  - 🛑 **REGLA DE BLOQUEO CRÍTICA:** En el caso de que aún no se haya atendido la solicitud de Orden de Compra (creación de OC en SAP), **el sistema HubLean NO permitirá la validación total del expediente**, exigiendo que la OC esté atendida por ROBOTOC/GETEC antes de permitir la aprobación.

---

### 9.9 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre lo cotizado inicialmente y lo ejecutado.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** Comparar montos iniciales y finales.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema genera automáticamente una solicitud de orden de compra de tipo **`EDICIÓN OC`** en estado **`PENDIENTE`** si el monto de Creación de OC es diferente al de la liquidación final de Mano de Obra. Si no existen diferencias de montos, la solicitud de Edición de OC no se genera. El Itemplan permanece en **`TERMINADO`**.

---

### 9.10 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar el proceso formal de certificación contable.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud de certificación.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El sistema genera automáticamente una solicitud de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**. Esta solicitud irá cambiando de estado dependiendo de si se atienden primero las firmas, la edición o ambas. El Itemplan continúa en **`TERMINADO`**.

---

### 9.11 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el monto de la Orden de Compra en SAP ERP.
* **Entradas:** Solicitud de Edición OC en estado pendiente.
* **Actividades:** Actualizar SAP y cargar archivo de atención masiva.
* **Salidas:** OC actualizada y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC descarga de HubLean el “Reporte de Órdenes de Compra CAPEX/OPEX”, filtra los casos pendientes de edición de OC y actualiza las líneas presupuestarias en SAP ERP.
  Posteriormente ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle (`cód. Solicitud – orden de compra – monto SAP`). La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan permanece en **`TERMINADO`**.

---

### 9.12 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Certificar formalmente la obra ante SAP ERP.
* **Entradas:** Circuito de firmas completado y edición de OC atendida.
* **Actividades:** Suscribir actas, registrar código de certificación SAP.
* **Salidas:** Certificación contable emitida.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Consta de dos fases secuenciales:
  
  **a) Circuito Jerárquico de Firmas Digitales:**
  Una vez generada la solicitud de certificación, cada uno de los responsables configurados para el subproyecto debe ingresar a la **“Bandeja de Firmas Digitales”** y suscribir el acta en estricto orden secuencial:
  $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
  Al firmar todos los responsables:
  - Si la solicitud de edición de OC aún no ha sido atendida, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan continúa en `TERMINADO`).
  - Si ya se realizó la atención de la edición (o si la obra no requirió edición), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.
  
  **b) Asignación del Código / Número de Certificación SAP:**
  Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la certificación emitida por SAP ERP:
  $$\text{[cód. Solicitud – código de certificación SAP]}$$
  La solicitud de certificación de OC pasa a `ATENDIDO`. Con esta última acción, el estado del Itemplan cambia formalmente a **`CERTIFICADO`**, culminando el proceso de la obra de emergencia.

---

## 4. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Condición Operativa / Regla de Negocio |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Registro de formulario de Emergencia (17 campos) | `PRE-REGISTRO` | Gestor Integratel | Módulo *Registro de Itemplan / O&M* |
| **2** | `PRE-REGISTRO` | EECC carga partidas MO/MAT y envía cotización | `PRE-REGISTRO` | EECC | Módulo *Registro de Cotización Red* |
| **3a**| `PRE-REGISTRO` | Gestor aprueba cotización (con `PO_MAT`) | `EN APROBACIÓN` | Gestor Integratel | Genera Solicitud OC y habilita VR Express |
| **3b**| `PRE-REGISTRO` | Gestor aprueba cotización (sin `PO_MAT`, solo MO) | `PRE-REGISTRO` | Gestor Integratel | Genera Solicitud OC; espera atención SAP |
| **3c**| `PRE-REGISTRO` | Gestor devuelve cotización a EECC | `PRE-REGISTRO` | Gestor Integratel | Retorna a *Registro de Cotización Red* |
| **3d**| `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Gestor Integratel | Cancela el Itemplan y culmina flujo |
| **4** | `EN APROBACIÓN` | Integratel asocia Grafo y asigna VR Express | `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* (sin esperar OC) |
| **5** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP (Solo MO) | `EN OBRA` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* |
| **6** | `EN OBRA` | EECC ejecuta reparación y liquida al 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* (Botón Liquidar) |
| **7** | `EN OBRA` | Auditoría 4 puntos conforme y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Validación Interna |
| **8a**| `TERMINADO` | Gestor aprueba validación (OC ya atendida en SAP) | `TERMINADO` | Gestor Integratel | Dispara Solicitud Certificación y Edición OC |
| **8b**| `TERMINADO` | Intento de validación con Solicitud OC pendiente | *BLOQUEO* | HubLean Core | Bloqueo: Exige atención de OC previa |
| **8c**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | Retorna para reliquidación en campo |
| **9** | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | Solicitud Edición pasa a `ATENDIDO` |
| **10**| `TERMINADO` | 4 firmas suscritas pero Edición OC pendiente | `TERMINADO` | Firmantes Digitales | Solicitud Certificación: `PENDIENTE DE EDICIÓN` |
| **11**| `TERMINADO` | 4 firmas completadas Y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Solicitud Certificación pasa a `PENDIENTE` |
| **12**| `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* |

---

## 5. Puntos de Integración Asíncrona y Sistemas Externos

* **Almacenes Centrales / VR Express:** Despacho prioritario de materiales (fibra óptica, empalmes, ferretería) en estado `EN APROBACIÓN` $\rightarrow$ `EN OBRA` sin bloqueo por orden de compra previa.
* **ROBOTOC (SAP ERP):** Creación y Edición de OC asíncrona mediante consumo del *Reporte de Órdenes de Compra CAPEX/OPEX*.
* **ROBOTSAP:** Asignación automática de Vale de Reserva a la PO de materiales tras la imputación del Grafo.
* **GETEC (Gestión Económica TDP):** Atención de certificaciones contables en SAP ERP.
* **AWS MSK (FastData / Kafka):** Tópicos `fija.emergencia.itemplan_creado`, `fija.emergencia.vr_asignado`, `fija.emergencia.obra_liquidada`, `fija.emergencia.oc_regularizada`, `fija.emergencia.certificado`.

---

## 6. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-014`](../../../01_glosario/reglas_negocio/fija.md): Excepción Operativa en Emergencias (VR Inmediato sin OC previa si hay `PO_MAT`, con regularización obligatoria antes de validar obra en `TERMINADO`).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra (Estaciones 100%, Sin VR pendiente, POs MO liquidadas, POs MAT sin anulación pendiente).
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
