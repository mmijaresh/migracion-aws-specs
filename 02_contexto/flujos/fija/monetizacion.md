---
flow_id: FLUJO-FIJ-MONETIZACION
name: Flujo Oficial de Gestión de Obras de Monetización
domain: fija
bounded_context: monetizacion
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - "HU-FIJ-114"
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
  - RN-FIJ-019
  - RN-FIJ-020
  - RN-FIJ-038
  - RN-FIJ-039
  - RN-FIJ-044
---

# Flujo Oficial de Gestión de Obras de Monetización

> **Identificador del Flujo:** `FLUJO-FIJ-MONETIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `monetizacion`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos / Control de Obra)  
> **Cobertura de Historias:** `HU-FIJ-114`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE MONETIZACION (Versión 2.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar de extremo a extremo el ciclo de vida operacional, técnico, administrativo y financiero de las obras de **Monetización** en el dominio de Red Fija (adecuación, venta de activos y optimización de infraestructura de telecomunicaciones).

A diferencia de otros flujos de red fija (como Planta Externa), las obras de Monetización **no requieren fases de Diseño Técnico ni Licencias Municipales**. Su ciclo de estados de base de datos (`idEstadoPlan`) opera bajo la siguiente secuencia gobernada por la presencia o ausencia de materiales:

- **Ruta con PO de Materiales (PO_MAT):**
  $$\text{PRE-REGISTRO} \longrightarrow \text{EN APROBACIÓN (Grafo / VR)} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$
  *(En esta ruta no se requiere esperar la atención de la OC en SAP para ingresar a campo; el despacho de materiales con Vale de Reserva habilita la ejecución en `EN OBRA`)*.

- **Ruta sin PO de Materiales (solo Mano de Obra - PO_MO):**
  $$\text{PRE-REGISTRO} \longrightarrow \text{EN OBRA (Atención Creación OC en SAP)} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$
  *(En esta ruta se requiere obligatoriamente la atención previa de la Solicitud de Creación de OC por ROBOTOC/GETEC para habilitar el pase a `EN OBRA`)*.

En ambas rutas, el cierre de obra converge en una **Liquidación en 3 pasos** con auditoría interna de **4 puntos de control** hacia **`TERMINADO`**, seguida de la validación del expediente por Integratel (con bloqueo si la OC quedó desatendida), generación condicional de **Edición de OC** por diferencias económicas, circuito jerárquico de **4 Firmas Digitales** en paralelo hacia **`EN CERTIFICACIÓN`** y cierre contable por GETEC en **`CERTIFICADO`**.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

| Fase Operativa / Hito | Gestor Integratel | Jefe Obra EECC | ROBOTOC / ROBOTSAP | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **9.1 Registro de Obra Monetización (16 campos)** | **A / R** | I | - | - | - | **A (Estado PRE-REGISTRO)** |
| **9.2 Cotización de la Obra (Partidas / Sustento)** | I | **A / R** | - | - | - | **C (Estado PRE-REGISTRO)** |
| **9.3 Validación de Cotización (Aprueba / Devuelve / Rechaza)** | **A / R** | C | - | - | - | **A (Dispara Sol. OC y Bifurcación)** |
| **9.4 Generación Solicitud Creación OC** | I | I | - | - | - | **A (Genera Cód. Solicitud)** |
| **9.5 Atención Creación OC en SAP (Ruta sin PO_MAT)** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Pase a EN OBRA si no hay MAT)** |
| **9.6 Atención Vale de Reserva (Ruta con PO_MAT)** | **A / R (Grafo)** | I | **A / R (ROBOTSAP - VR)** | - | - | **A (Pase a EN OBRA si hay MAT)** |
| **9.7 Liquidación de Obra (3 Pasos + 4 Puntos)** | I | **A / R** | - | - | - | **A (Estado TERMINADO)** |
| **9.8 Validación de Obra en Bandeja (Expediente)** | **A / R** | C | - | - | - | **A (Control OC atendida + Disparos)** |
| **9.9 Generación Solicitud Edición OC** | I | I | - | - | - | **A (Estado PENDIENTE si hay delta)** |
| **9.10 Generación Solicitud Certificación OC** | I | I | - | - | - | **A (Estado EN ESPERA DE ACTA)** |
| **9.11 Atención Edición OC en SAP** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Estado ATENDIDO)** |
| **9.12 Circuito 4 Firmas Digitales** | **A / R** | **A / R** | - | - | **A / R** | **A (Sincronización a EN CERT.)** |
| **9.12 Atención Certificación en SAP** | I | I | - | **A / R** | - | **A (Estado CERTIFICADO)** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_node(["🟢 Inicio: Nueva Obra Monetización"])
        act_reg["📋 9.1 Registro de Obra Monetización<br>(Formulario 'Registro de Itemplan' - 16 campos)"]
        gw_val_cot{"❓ 9.3 ¿Validar Cotización?<br>(Módulo Validación Cotización Red)"}
        act_asig_grafo["📋 9.6 Asocia Grafo a PO Materiales<br>(Opción 'Subproyecto-pep-grafo')"]
        act_val_obra["📋 9.8 Validación de Obra<br>(Bandeja Validación Obras - Expe_Termino)"]
        gw_val_obra{"❓ 9.8 ¿Aprobar Expediente Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 9.2 Cotización de la Obra<br>(Módulo 'Registro de Cotización Red' / Detalle Itemplan)<br>Carga partidas MO/MAT, sustento y 'Enviar cotización'"]
        act_ejec_obra["📋 Ejecución de Trabajos en Campo"]
        act_liquidar["📋 9.7 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado al 100% + Reflectometría y Perfil<br>c. Auditoría interna 4 puntos + Carga Expediente Término"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0 (Sistema Orquestador)"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        st_cancelado(["🔴 Estado Itemplan: CANCELADO"])
        act_gen_sol_oc["📋 9.4 Generación Solicitud CREACIÓN OC<br>(Ej. 2026-06-00765)"]
        gw_eval_mat{"❓ ¿Registró PO Materiales (PO_MAT)?"}
        st_en_aprob["🏷️ Estado Itemplan: EN APROBACIÓN"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_oc_atendida{"❓ 9.8 ¿Solicitud Creación OC está Atendida?"}
        act_gen_sol_edit["📋 9.9 Generación Solicitud EDICIÓN OC<br>(Estado PENDIENTE si monto difiere)"]
        act_gen_sol_cert["📋 9.10 Generación Solicitud CERTIFICACIÓN OC<br>(Estado EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / ROBOTSAP / SAP ERP"]
        act_rpa_crear_oc["📋 9.5 Atención Creación OC en SAP<br>(Reporte CAPEX/OPEX → Cesta, OC, Monto SAP)"]
        act_rpa_vr["📋 9.6 Asignación Vale de Reserva (VR)<br>(ROBOTSAP / Integratel asigna VR a PO_MAT)"]
        act_rpa_edit_oc["📋 9.11 Atención Edición OC en SAP<br>(ROBOTOC/GETEC actualiza montos en SAP)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 9.12 Firmas en 'Bandeja Firmas Digitales':<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    subgraph sub_getec ["Actor: GETEC (Gestión Económica TDP)"]
        act_getec_cert["📋 9.12 Atención Certificación SAP<br>(Atención Masiva: Cód. Solicitud + Cód. Certificación SAP)"]
    end

    %% Flujo Inicial: Registro y Cotización
    start_node --> act_reg
    act_reg --> st_prereg
    st_prereg --> act_cotizar
    act_cotizar --> gw_val_cot

    %% Validación de Cotización
    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar
    gw_val_cot -->|"Aprueba"| act_gen_sol_oc

    %% Bifurcación por Materiales (PO_MAT)
    act_gen_sol_oc --> gw_eval_mat
    gw_eval_mat -->|"SI registra PO_MAT"| st_en_aprob
    gw_eval_mat -->|"NO registra PO_MAT"| act_rpa_crear_oc

    %% Ruta SIN Materiales: Requiere atención OC para entrar a obra
    act_rpa_crear_oc --> st_en_obra

    %% Ruta CON Materiales: Requiere Grafo y VR (OC corre en paralelo sin bloquear)
    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    %% Ejecución de Obra y Liquidación
    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_terminado

    %% Validación de Expediente de Obra
    st_terminado --> act_val_obra
    act_val_obra --> gw_check_oc_atendida
    gw_check_oc_atendida -->|"No atendida"| act_rpa_crear_oc
    gw_check_oc_atendida -->|"Atendida"| gw_val_obra

    gw_val_obra -->|"Rechazar"| st_en_obra
    gw_val_obra -->|"Aprobar"| act_gen_sol_cert
    gw_val_obra -->|"Aprobar (si monto MO difiere)"| act_gen_sol_edit

    %% Cierre Económico y Firmas en Paralelo
    act_gen_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_gen_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    %% Certificación Contable Final
    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_getec_cert
    act_getec_cert --> st_certificado
    st_certificado --> end_node(["🔴 Fin Monetización (CERTIFICADO)"])
```

---

### 2.2 Diagrama de Secuencia E2E de Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor GI as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora
    participant HL as HubLean / Plan Obra 2.0
    participant RPA as ROBOTOC / ROBOTSAP / SAP ERP
    actor FIRM as Firmantes Digitales (4 Niveles)
    actor GETEC as GETEC / Finanzas TDP

    Note over GI,HL: FASE 1: REGISTRO Y COTIZACIÓN (PRE-REGISTRO)
    GI->>HL: 1. Registra obra Monetización (16 campos obligatorios)
    HL->>HL: Genera Itemplan en estado PRE-REGISTRO (ej. 26-7282345675)
    EECC->>HL: 2. Ingresa a "Registro de Cotización Red", sube POs MO y/o MAT y sustento
    EECC->>HL: 3. Presiona "Enviar cotización"
    GI->>HL: 4. Ingresa a "Validación Cotización Red" y aprueba propuesta
    HL->>HL: Genera Solicitud CREACIÓN OC (ej. 2026-06-00765)

    Note over HL,RPA: FASE 2: BIFURCACIÓN OPERATIVA (PO_MAT vs NO PO_MAT)
    alt SI registra PO Materiales (PO_MAT)
        HL->>HL: Transiciona Itemplan a estado EN APROBACIÓN
        GI->>HL: 5. Asocia Grafo en "Subproyecto-pep-grafo" (a nivel PEP/Sisego/Itemplan)
        RPA->>HL: 6. ROBOTSAP asigna Vale de Reserva (VR) a la PO de materiales
        HL->>HL: Transiciona Itemplan a estado EN OBRA (Sin requerir atención previa de OC)
        par En paralelo desatendido
            RPA->>HL: ROBOTOC atiende Solicitud Creación OC en SAP
        end
    else NO registra PO Materiales (Solo Mano de Obra)
        HL->>HL: Mantiene Itemplan en estado PRE-REGISTRO
        RPA->>HL: 7. Atiende Solicitud Creación OC en SAP vía Atención Masiva (Cesta/OC/Monto)
        HL->>HL: Solicitud Creación OC pasa a ATENDIDO y transiciona Itemplan a EN OBRA
    end

    Note over EECC,HL: FASE 3: EJECUCIÓN Y LIQUIDACIÓN EN 3 PASOS
    EECC->>HL: 8. Ejecuta trabajos físicos de campo
    EECC->>HL: 9. Liquidación manual PO MO en Detalle Itemplan (Liquidar PO MO)
    EECC->>HL: 10. Pre Liquidado al 100% con evidencias PDF (reflectometría y perfil)
    HL->>HL: 11. Audita 4 puntos internos (estaciones 100%, sin VR pdte, POs MO liq, PO MAT sin anulación)
    EECC->>HL: 12. Adjunta Expediente de Término en esfera Terminado
    HL->>HL: Transiciona Itemplan a estado TERMINADO

    Note over GI,GETEC: FASE 4: VALIDACIÓN DE EXPEDIENTE, EDICIÓN Y FIRMAS
    GI->>HL: 13. Ingresa a "Bandeja de Validación de Obras", descarga Expe_Termino y revisa
    critical Control de Bloqueo por OC
        HL->>HL: Verifica que Solicitud Creación OC esté ATENDIDA (si aún está pdte, bloquea validación)
    end
    GI->>HL: 14. Aprueba obra en Bandeja de Validación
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

    Note over HL,GETEC: FASE 5: CERTIFICACIÓN CONTABLE Y CIERRE
    HL->>HL: Valida (4 Firmas OK + Edición Atendida) → Transiciona a EN CERTIFICACIÓN
    GETEC->>HL: 15. Carga código de certificación SAP en Atención Masiva
    HL->>HL: Solicitud Certificación pasa a ATENDIDO y transiciona Itemplan a CERTIFICADO
```

---

## 3. Procedimiento Detallado por Etapas

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Monetización en el sistema.
* **Entradas:** Proyecto, subproyecto, coordenadas y sustento.
* **Actividades:** Registrar datos, adjuntar documentos y guardar.
* **Salidas:** Itemplan creado.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel (empresa asociada `TDP`), el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Monetización es necesario que el gestor (Integratel) ingrese al módulo **“Registro de Itemplan”**. Dentro tendrá que completar un formulario con los siguientes **16 campos obligatorios**:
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
  - `REQUIERE COTIZACION` [Valor: Sí]
  - `ARCHIVO DE COTIZACIÓN` [archivo con la necesidad y sustento técnico]

  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. El sistema generará el código de Itemplan (ejemplo `26-7282345675`) en estado inicial **`PRE-REGISTRO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener la propuesta económica de la contratista para mano de obra y materiales.
* **Entradas:** Itemplan generado en estado `PRE-REGISTRO`.
* **Actividades:** EECC registra montos y envía cotización.
* **Salidas:** Cotización registrada y enviada a revisión.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  La empresa colaboradora (EECC) debe dirigirse al módulo **“Registro de Cotización Red”** y consultar el Itemplan para cotizar la obra. Debido a la configuración del proyecto o subproyecto, la cotización se realiza de la siguiente forma:
  1. Dentro de **“Detalle Itemplan”**, debe subir las partidas de Mano de obra y/o Materiales.
  2. Al accionar el botón **“Editar”**, puede visualizar en los campos `MONTO MO` y `MONTO MAT` los valores numéricos correspondientes al total de POs de Mano de obra y Materiales registrados.
  3. Carga el archivo sustentatorio (`.pdf`, `.doc`, `.xlsx`, `.zip`, `.ppt`) con el detalle de la cotización.
  4. Una vez guardada la información, se visualiza el botón **“Enviar cotización”**. La empresa colaboradora debe accionar este botón para que el gestor responsable valide dicha información. El Itemplan permanece en **`PRE-REGISTRO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar la propuesta económica y habilitar la continuidad del flujo según componentes de costo.
* **Entradas:** Cotización registrada y archivo de sustento.
* **Actividades:** Aprobar, devolver o rechazar.
* **Salidas:** Resultado de evaluación y bifurcación de máquina de estados.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` (si devuelve o aprueba sin MAT) / `EN APROBACIÓN` (si aprueba con MAT) / `CANCELADO` (si rechaza).
* **Detalle Operativo:**
  Una vez que la empresa colaboradora envió la cotización, el gestor de Integratel ingresa al módulo **“Validación Cotización Red”**, consulta el Itemplan y revisa los montos junto con el archivo de cotización para decidir:
  - **Aprueba:** Genera la solicitud de creación de OC y continúa el flujo de obra.
  - **Devuelve:** Devuelve el Itemplan a la bandeja de *“Registro Cotización Red”* de la empresa colaboradora para subsanaciones. El Itemplan se mantiene en `PRE-REGISTRO`.
  - **Rechaza:** Cancela el Itemplan (estado **`CANCELADO`**) y culmina definitivamente el flujo de obra.

  **Regla de Bifurcación por Presencia de Materiales:**  
  Dependiendo de si se registró o no PO de MATERIALES (`PO_MAT`), el Itemplan cambiará de estado:
  - **SI registra PO_MAT:** HubLean transiciona el Itemplan inmediatamente al estado **`EN APROBACIÓN`** para que se atienda el Vale de Reserva (VR) y luego pase a `EN OBRA`.
  - **NO registra PO_MAT:** El Itemplan permanece en **`PRE-REGISTRO`** y se debe atender obligatoriamente la solicitud de creación de OC generada para que pueda pasar al siguiente estado (**`EN OBRA`**).

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar la creación de la Orden de Compra formal en SAP ERP.
* **Entradas:** Cotización aprobada por el gestor.
* **Actividades:** HubLean genera la solicitud en cola.
* **Salidas:** Solicitud OC generada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` (sin materiales) o `EN APROBACIÓN` (con materiales).
* **Detalle Operativo:**
  Cuando se valida y aprueba una cotización desde “Validación Cotización Red”, el sistema (HubLean) genera automáticamente un código correlativo de solicitud de **CREACIÓN OC** (ejemplo `2026-06-00765`).
  Este código sirve para que el robot `ROBOTOC` o un usuario de GETEC gestione la creación de la orden de compra en SAP ERP.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear la Orden de Compra en SAP ERP y registrar su atención en HubLean.
* **Entradas:** Solicitud de creación de OC en estado pendiente.
* **Actividades:** GETEC / ROBOTOC crea OC en SAP y registra la atención masiva.
* **Salidas:** OC creada y asociada.
* **Estado Resultante del Itemplan:** `EN OBRA` (en caso sin materiales) / Mantiene `EN APROBACIÓN` o `EN OBRA` (en caso con materiales).
* **Detalle Operativo:**
  - **En el caso que NO se haya registrado una PO de Materiales:** El Itemplan sigue un proceso regular al de Planta Externa. El robot `ROBOTOC` o GETEC ingresa a HubLean, descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”**, filtra los casos pendientes de creación de OC y los procesa en SAP ERP.
  - Una vez creada la OC en SAP, ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga un archivo con el detalle de la atención realizada:
    $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  - La solicitud de creación de OC cambia su estado a `ATENDIDO` y el Itemplan transiciona directamente al estado **`EN OBRA`**.
  - **En el caso con PO de Materiales:** La atención de la OC ocurre en paralelo desatendido sin condicionar el ingreso inmediato a obra, pero deberá estar completada antes de la validación del expediente final (ver hito 9.8).

---

### 9.6 Atención Vale de Reserva (VR)
* **Objetivo:** Asignar imputación presupuestaria (PEP/Grafo) y despachar materiales mediante Vale de Reserva.
* **Entradas:** PO de materiales registrada (`PO_MAT`).
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  En caso se hayan registrado materiales, **NO ES NECESARIO ATENDER LA SOLICITUD DE CREACIÓN OC** para habilitar la ejecución; el Itemplan transiciona al estado **`EN APROBACIÓN`** directamente tras la validación de la cotización:
  1. El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, configurable a nivel de PEP, Sisego o Itemplan.
  2. Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario responsable de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.
  3. Con esta última acción de asignación de VR, el Itemplan transiciona automáticamente al estado **`EN OBRA`**.

---

### 9.7 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final de trabajos, conciliar metrados y cargar evidencias.
* **Entradas:** Obra física ejecutada en campo.
* **Actividades:** Liquidar POs de mano de obra, validar auditoría de 4 puntos y cargar expediente.
* **Salidas:** Obra liquidada y expediente trasladado a validación.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  En esta sección la empresa colaboradora (EECC) se encarga de liquidar su obra en **3 pasos obligatorios**:

  - **a) Liquidación de POs Manual:**  
    La EECC ingresa a **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic en el botón **“Liquidar PO MO”**. Aquí debe elegir si edita la cantidad de las partidas y/o liquida la PO de Mano de Obra.

  - **b) Liquidación en Gestión (Pre Liquidado):**  
    Ingresa a **“Gestión”**, se sitúa en la esfera de **“Pre Liquidado”** y hace clic en el botón **“Porcentaje”**. En este modal debe colocar las POs de Mano de Obra trabajadas al **100%** y cargar obligatoriamente sus evidencias en formato PDF:
    - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
    - `PERFIL (PDF)`  
    Por último, hace clic en el botón **“Liquidar”** para liquidar la obra.

  - **c) Validación Interna de 4 Puntos y Carga de Expediente:**  
    El sistema somete el Itemplan a una auditoría automatizada y bloqueante de **4 puntos (`RN-FIJ-019`)**:
    1. `¿ESTACIONES LIQUIDADAS (100%)?` (Validado en el paso b).
    2. `¿SIN VALE RESERVA PENDIENTE?` (Todos los materiales con Vale de Reserva asignado).
    3. `¿TODAS PO MO LIQUIDADOS?` (Validado en el paso a).
    4. `¿PO MAT PENDIENTE DE ANULAR?` (Materiales sin solicitudes de anulación activas).

    Superados exitosamente los 4 puntos, la EECC ingresa a **“Gestión”**, esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (evidencias fotográficas, archivos y detalle final de la obra). Con esta acción, el Itemplan transiciona al estado **`TERMINADO`** y pasa a la **“Bandeja de Validación de Obras”**.

---

### 9.8 Validación de la Obra
* **Objetivo:** Validar el expediente de término y autorizar las liquidaciones económicas.
* **Entradas:** Expediente de término y POs liquidadas.
* **Actividades:** Revisar evidencias, verificar atención de OC y aprobar o rechazar.
* **Salidas:** Obra validada para liquidación o devuelta a campo.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza).
* **Detalle Operativo:**
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, descarga las evidencias desde el campo files en `Expe_Termino` y valida la obra desde el botón **“Editar”**:
  - Se abre una ventana modal donde se visualiza el detalle de las áreas de mano de obra con su monto final liquidado.
  - **Rechazar:** Envía el Itemplan nuevamente al estado **`EN OBRA`**, obligando a la empresa colaboradora a reliquidar.
  - **Aprobar:** Continúa el flujo en estado **`TERMINADO`** y genera automáticamente las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.
  
  > ⚠️ **Regla de Bloqueo Mandatoria:** En el caso de que aún no se haya atendido la solicitud de Orden de Compra (particularmente aplicable cuando la obra inició por la ruta de materiales con VR), **el sistema (HubLean) no permitirá la validación total del expediente**, bloqueando el avance hasta que `ROBOTOC`/GETEC complete la atención masiva de la Creación de OC.

---

### 9.9 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre el importe de creación de OC y la liquidación final.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** Comparar montos iniciales y finales, generando solicitud si existe delta.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema compara de forma automática el monto de Creación de OC con el monto de la liquidación final de Mano de Obra:
  - Si el monto de Creación OC es **diferente** al de la liquidación final, el sistema genera automáticamente una solicitud de tipo **`EDICIÓN OC`** en estado inicial **`PENDIENTE`**.
  - Si **no existe diferencia de montos**, la solicitud de Edición de OC no se genera.
  
  El Itemplan permanece en estado **`TERMINADO`**.

---

### 9.10 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente la certificación contable y financiera de la obra.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud de certificación en cola.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema genera de forma automática una solicitud de orden de compra de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**.
  Esta solicitud irá cambiando de estado en función del progreso del circuito de firmas y de la atención de la edición. El Itemplan permanece en **`TERMINADO`**.

---

### 9.11 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el importe de la Orden de Compra en SAP ERP para igualar la liquidación final.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** Actualizar SAP y cargar atención masiva.
* **Salidas:** OC actualizada en SAP y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El proceso inicia cuando el robot `ROBOTOC` o GETEC ingresa a HubLean, descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”**, filtra los casos pendientes de edición de OC y actualiza las líneas de pedido en SAP ERP.
  Una vez atendida la edición de órdenes de compra en SAP, ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan continúa en **`TERMINADO`**.

---

### 9.12 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Suscribir las actas formales y certificar contablemente la obra ante SAP ERP.
* **Entradas:** Solicitud de certificación creada y edición atendida.
* **Actividades:** Suscripción digital jerárquica y carga de código de certificación SAP.
* **Salidas:** Certificación emitida y cierre contable de la obra.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Este hito se ejecuta en dos etapas correlativas:

  - **a) Circuito Jerárquico de Firmas Digitales (`RN-FIJ-020`):**  
    Generada la solicitud de certificación, cada uno de los responsables configurados inicialmente para el subproyecto debe ingresar a la **“Bandeja de Firmas Digitales”** y validar el Itemplan en estricto orden secuencial:
    $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
    Una vez que todos los responsables han firmado:
    - Si la solicitud de Edición de OC **aún no se atiende**, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan continúa en `TERMINADO`).
    - Si **ya se atendió la edición** (o si la obra no requirió edición por igualdad de montos), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.

  - **b) Asignación del Código / Número de Certificación SAP:**  
    Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
    $$\text{[cód. Solicitud – código de certificación]}$$
    La solicitud de certificación de OC cambia su estado a `ATENDIDO`.
    Con esta última acción, el estado del Itemplan cambia a **`CERTIFICADO`**, culminando con éxito el ciclo de vida de la obra de Monetización.

---

## 4. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Registro de formulario Monetización (16 campos) | `PRE-REGISTRO` | Gestor Integratel | *Registro de Itemplan* | Genera código Itemplan (ej. `26-7282345675`). |
| **2** | `PRE-REGISTRO` | EECC carga partidas MO/MAT y sustento | `PRE-REGISTRO` | EECC | *Registro de Cotización Red* / *Detalle Itemplan* | Botón "Enviar cotización" tras validar montos. |
| **3a**| `PRE-REGISTRO` | Gestor aprueba cotización (CON PO_MAT) | `EN APROBACIÓN` | Gestor Integratel | *Validación Cotización Red* | Genera Solicitud Creación OC; pasa a VR. |
| **3b**| `PRE-REGISTRO` | Gestor aprueba cotización (SIN PO_MAT) | `PRE-REGISTRO` | Gestor Integratel | *Validación Cotización Red* | Genera Solicitud Creación OC; espera atención. |
| **3c**| `PRE-REGISTRO` | Gestor devuelve cotización | `PRE-REGISTRO` | Gestor Integratel | *Validación Cotización Red* | Retorna a bandeja EECC para corrección. |
| **3d**| `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Gestor Integratel | *Validación Cotización Red* | Culmina y cierra definitivamente la obra. |
| **4** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC SAP (SIN PO_MAT) | `EN OBRA` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Creación OC pasa a `ATENDIDO`. |
| **5** | `EN APROBACIÓN`| Integratel asocia Grafo y asigna VR (CON PO_MAT)| `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* | Asignación de VR habilita ejecución en campo. |
| **6** | `EN OBRA` | Liquidación PO MO + Pre Liquidado 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* | Carga de reflectometría y perfil en PDF. |
| **7** | `EN OBRA` | Auditoría 4 puntos OK y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Auditoría Interna | Pasa a *Bandeja de Validación de Obras*. |
| **8a**| `TERMINADO` | Gestor aprueba validación de obra | `TERMINADO` | Gestor Integratel | *Bandeja de Validación de Obras* | Exige OC atendida; dispara Edición y Cert. |
| **8b**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | *Bandeja de Validación de Obras* | Envía a EECC a reliquidar partidas/evidencias. |
| **9** | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Estado Solicitud Edición pasa a `ATENDIDO`. |
| **10**| `TERMINADO` | 4 firmas OK y Edición atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | *Bandeja de Firmas Digitales* | Solicitud Certificación pasa a `PENDIENTE`. |
| **11**| `EN CERTIFICACIÓN`| GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Cert. pasa a `ATENDIDO` (Fin obra). |

---

## 5. Procedimientos Especiales de Gestión Operativa

### 5.1 Proceso de Cancelación de Itemplan (`RN-FIJ-038`)
- **Alcance Operativo:** Disponible para el Gestor Integratel desde `PRE-REGISTRO` hasta `TERMINADO`. Exige motivo de lista desplegable, comentario justificado y evidencia documental (`PDF`, `DOC`, `ZIP`).
- **Restricción de OC en Trámite:** Si existe una Solicitud de Creación de OC en trámite o activa en SAP, el sistema impide la cancelación directa, exigiendo suspender previamente la solicitud a estado de **Quiebre**.

### 5.2 Gestión de Quiebres y Suspensión de Solicitudes OC (`RN-FIJ-044`)
- **Bandeja de Quiebre GETEC:** Suspensión formal de solicitudes de Creación o Edición de OC debido a inconsistencias de saldo, cambio de PEP presupuestario o error en cesta SAP.
- **Liberación:** Requiere subsanación presupuestaria por GETEC o liberación técnica mediante re-imputación de PEP contable antes de reanudar el circuito de compras.

### 5.3 Auditoría Bloqueante de 4 Puntos de Liquidación (`RN-FIJ-019`)
El sistema no permite avanzar de `EN OBRA` a `TERMINADO` si falla cualquiera de las 4 condiciones:
1. Las estaciones de trabajo no están al 100% liquidadas con sus PDFs reflectométricos y de perfil.
2. Existen Vales de Reserva pendientes de asignación o retiro en SAP.
3. Existen POs de Mano de Obra en estado borrador o sin liquidar.
4. Existen solicitudes activas de anulación de POs de materiales sin concluir.

---

## 6. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulos MM / FI / PM):**
  - Creación y edición de órdenes de compra de servicio (CAPEX/OPEX).
  - Imputación contable sobre elementos PEP y grafos.
  - Generación de Vales de Reserva (VR) de almacén.
  - Registro formal de Certificación Contable de Obra.
- **ROBOTOC / ROBOTSAP:** Automatización robótica desatendida para extracción de pendientes, sincronización de pedidos y carga masiva de tramas transaccionales.
- **AWS MSK (FastData / Kafka):**
  - Tópico `fija.monetizacion.itemplan_registrado`: Notificación de nueva obra creada en `PRE-REGISTRO`.
  - Tópico `fija.monetizacion.cotizacion_validada`: Emisión de evento tras aprobación funcional de cotización.
  - Tópico `fija.monetizacion.vr_atendido`: Notificación de despacho y asignación de materiales.
  - Tópico `fija.monetizacion.obra_liquidada`: Disparo de eventos al transicionar a `TERMINADO`.
  - Tópico `fija.monetizacion.certificado`: Evento final de cierre contable y capitalización de activos en `CERTIFICADO`.

---

## 7. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Prerrequisito de Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra (Estaciones 100%, Sin VR pendiente, POs MO liquidadas, POs MAT sin anulación pendiente).
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
* [`RN-FIJ-038`](../../../01_glosario/reglas_negocio/fija.md): Restricciones y Cancelación de Itemplan.
* [`RN-FIJ-039`](../../../01_glosario/reglas_negocio/fija.md): Procedimiento de Obras Truncas y Liquidación Parcial.
* [`RN-FIJ-044`](../../../01_glosario/reglas_negocio/fija.md): Gestión de Quiebres y Liberación Masiva de Solicitudes OC.
