---
flow_id: FLUJO-FIJ-PEXT
name: Flujo Oficial de Gestión de Obras de Planta Externa (PEXT)
domain: fija
bounded_context: planta_externa
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - HU-FIJ-119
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
  - RN-FIJ-010
  - RN-FIJ-019
  - RN-FIJ-020
  - RN-FIJ-035
  - RN-FIJ-038
  - RN-FIJ-039
  - RN-FIJ-044
---

# Flujo Oficial de Gestión de Obras de Planta Externa (PEXT)

> **Identificador del Flujo:** `FLUJO-FIJ-PEXT`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_externa`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-119`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE PLANTA EXTERNA (Versión 2.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar de extremo a extremo el ciclo de vida operacional, técnico, administrativo y financiero de las obras de **Planta Externa (PEXT)** en el dominio de Red Fija (redes de transporte, distribución, canalizaciones, postes, ductos y tendido aéreo/subterráneo).

El flujo se rige por la secuencia real de estados de base de datos (`idEstadoPlan`):
$$\text{PRE-REGISTRO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN LICENCIA} \longrightarrow \text{EN APROBACIÓN} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$

Garantiza el cumplimiento obligatorio de los tres hitos secuenciales previos a la ejecución en campo (`RN-FIJ-010`):
$$\text{1. Aprobación de Diseño (DISEÑO)} \longrightarrow \text{2. Permisos y Licencias Municipales/MTC (EN LICENCIA)} \longrightarrow \text{3. Asignación de Grafo y Vale de Reserva (EN APROBACIÓN)}$$
para luego acceder a la ejecución física en **`EN OBRA`**, liquidación con auditoría interna de 4 puntos hacia **`TERMINADO`**, circuito de 4 firmas digitales en paralelo a la atención de Edición de OC (ROBOTOC), transición a **`EN CERTIFICACIÓN`** y cierre contable por GETEC en **`CERTIFICADO`**.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

| Fase Operativa / Hito | Gestor Integratel | Jefe Obra EECC | ROBOTOC / ROBOTSAP | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Registro de Obra PEXT (17 campos)** | **A / R** | I | - | - | - | **A (Estado PRE-REGISTRO)** |
| **2. Enviar a Cotizar & Cotización MO/MAT** | **A / R** | **A / R** | - | - | - | **C (Estado PRE-REGISTRO)** |
| **3. Validación de Cotización** | **A / R** | C | - | - | - | **A (Dispara Solicitud OC)** |
| **4. Creación y Atención OC en SAP** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Pase a DISEÑO)** |
| **5. Ejecución de Diseño (PO 10001-3)** | I | **A / R** | - | - | - | **A (Pase a EN LICENCIA)** |
| **6. Gestión Licencias (FUITT / Voucher)** | I | **A / R** | - | - | - | **A (Pase a EN APROBACIÓN)** |
| **7. Grafo y Asignación Vale de Reserva (VR)** | **A / R** | I | **A / R (ROBOTSAP)** | - | - | **A (Pase a EN OBRA)** |
| **8. Liquidación 3 Pasos y 4 Puntos** | I | **A / R** | - | - | - | **A (Estado TERMINADO)** |
| **9. Validación de Obra (Aprobar/Rechazar)** | **A / R** | C | - | - | - | **A (Dispara Edición / Cert.)** |
| **10. Edición OC (si difiere monto)** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Estado PENDIENTE)** |
| **11. Circuito 4 Firmas Digitales** | **A / R** | **A / R** | - | - | **A / R** | **A (Sincronización)** |
| **12. Atención Certificación en SAP** | I | I | - | **A / R** | - | **A (Estado CERTIFICADO)** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_node(["🟢 Inicio: Nueva Obra PEXT"])
        act_reg["📋 Registro de Obra PEXT<br>Formulario Registro Itemplan / O&M"]
        act_enviar_eecc["📋 Enviar a EECC<br>(Módulo Registro Cotización Red)"]
        gw_val_cot{"❓ Decisión Gestor:<br>¿Validar Cotización?"}
        act_asig_grafo["📋 Asocia Grafo a PO Materiales<br>en 'Subproyecto-pep-grafo'"]
        act_val_obra["📋 Validación de Obra en 'Bandeja Validación'<br>(Descarga Expe_Termino y Revisa)"]
        gw_val_obra{"❓ ¿Aprobar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Obra:<br>Opción a (Manual) u Opción b (Detalle Itemplan)<br>Carga Archivo y 'Enviar Cotización'"]
        act_ejec_diseno["📋 Ejecución de Diseño en 'Gestión de Obra':<br>Genera PO Diseño 10001-3 + Exp. .rar"]
        gw_check_lic{"❓ ¿Requiere Licencia?"}
        act_ejec_lic["📋 Esfera Licencia: Marca FUITT/Expediente,<br>Datos Entidad y Voucher Pago"]
        gw_check_mat{"❓ ¿Requiere Material?"}
        act_ejec_obra["📋 Ejecución Física de Obra en Campo"]
        act_liquidar["📋 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado 100% + Reflectometría/Perfil<br>c. Valida 4 Puntos y Carga Expe_Termino"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        st_cancelado(["🔴 Estado Itemplan: CANCELADO"])
        act_gen_sol_oc["📋 Generación Solicitud CREACIÓN OC<br>(Ej: 2026-06-00103)"]
        st_diseno["🏷️ Estado Itemplan: DISEÑO"]
        st_licencia["🏷️ Estado Itemplan: EN LICENCIA"]
        st_en_aprob["🏷️ Estado Itemplan: EN APROBACIÓN"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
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

    %% Secuencia Operativa PEXT
    start_node --> act_reg
    act_reg --> st_prereg
    st_prereg --> act_enviar_eecc
    act_enviar_eecc --> act_cotizar
    act_cotizar --> gw_val_cot

    %% Validación Cotización
    gw_val_cot -->|"Aprueba"| act_gen_sol_oc
    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar

    %% Atención Creación OC en SAP
    act_gen_sol_oc --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_diseno

    %% Hito 1: Ejecución de Diseño
    st_diseno --> act_ejec_diseno
    act_ejec_diseno --> gw_check_lic

    gw_check_lic -->|"Sí Requiere"| st_licencia
    gw_check_lic -->|"No Requiere"| gw_check_mat

    %% Hito 2: Licencias
    st_licencia --> act_ejec_lic
    act_ejec_lic --> gw_check_mat

    %% Hito 3: Vale de Reserva
    gw_check_mat -->|"Sí Requiere"| st_en_aprob
    gw_check_mat -->|"No Requiere"| st_en_obra

    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    %% Ejecución de Obra y Liquidación
    st_en_obra --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_terminado

    %% Validación de Obra
    st_terminado --> act_val_obra
    act_val_obra --> gw_val_obra

    gw_val_obra -->|"Aprueba"| act_gen_sol_cert
    gw_val_obra -->|"Aprueba (si difiere monto)"| act_gen_sol_edit
    gw_val_obra -->|"Rechaza"| st_en_obra

    %% Cierre Económico Paralelo
    act_gen_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_gen_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    %% Certificación Contable
    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_getec_cert
    act_getec_cert --> st_certificado
    st_certificado --> end_node(["🔴 Fin del Proceso PEXT"])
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
    GI->>HL: 1. Registra obra PEXT (17 campos obligatorios)
    HL->>HL: Genera Itemplan en estado PRE-REGISTRO
    GI->>HL: 2. Acciona botón "Enviar a EECC" en Registro Cotización Red
    EECC->>HL: 3. Cotiza por opción (a) manual o (b) detalle partidas POs
    EECC->>HL: 4. Presiona "Enviar cotización"
    GI->>HL: 5. Valida cotización (Aprueba)
    HL->>HL: Genera Solicitud CREACIÓN OC (ej. 2026-06-00103)

    Note over RPA,HL: FASE 2: ATENCIÓN OC Y HITOS SECUENCIALES (RN-FIJ-010)
    RPA->>HL: 6. Atiende OC en SAP (Cesta, OC, Monto)
    HL->>HL: Transiciona a estado DISEÑO
    EECC->>HL: 7. Carga diseño técnico: genera PO 10001-3 + exp. .rar
    HL->>HL: Transiciona a estado EN LICENCIA (o salta si no requiere)
    EECC->>HL: 8. Carga entidades de licencia (FUITT/Expediente) y voucher pago
    HL->>HL: Transiciona a estado EN APROBACIÓN (o salta si no requiere material)
    GI->>HL: 9. Asocia Grafo en Subproyecto-pep-grafo
    RPA->>HL: 10. Asigna Vale de Reserva (VR) a la PO de materiales
    HL->>HL: Transiciona a estado EN OBRA

    Note over EECC,HL: FASE 3: EJECUCIÓN Y LIQUIDACIÓN EN 3 PASOS
    EECC->>HL: 11. Ejecuta trabajos de campo
    EECC->>HL: 12. Liquidación manual PO MO
    EECC->>HL: 13. Pre Liquidado al 100% con evidencias PDF (reflectometría y perfil)
    HL->>HL: 14. Audita 4 puntos internos (estaciones, VR, POs MO, POs MAT)
    EECC->>HL: 15. Adjunta Expediente de Término en esfera Terminado
    HL->>HL: Transiciona a estado TERMINADO

    Note over GI,GETEC: FASE 4: VALIDACIÓN, EDICIÓN Y FIRMAS
    GI->>HL: 16. Valida obra en Bandeja de Validación de Obras (Aprueba)
    HL->>HL: Genera Solicitud CERTIFICACIÓN OC (EN ESPERA DE ACTA)
    opt Si monto liquidado MO difiere de Creación OC
        HL->>HL: Genera Solicitud EDICIÓN OC (PENDIENTE)
        RPA->>HL: Atiende Edición OC en SAP (ATENDIDO)
    end
    par Circuito de 4 Firmas Digitales
        FIRM->>HL: Firma 1. Jefe EECC
        FIRM->>HL: Firma 2. Supervisor TDP
        FIRM->>HL: Firma 3. Jefe TDP
        FIRM->>HL: Firma 4. Gerente TDP
    end

    Note over HL,GETEC: FASE 5: CERTIFICACIÓN CONTABLE
    HL->>HL: Valida (4 Firmas OK + Edición Atendida) → Transiciona a EN CERTIFICACIÓN
    GETEC->>HL: 17. Carga código de certificación de SAP ERP
    HL->>HL: Transiciona a estado final CERTIFICADO
```

---

## 3. Procedimiento Detallado por Etapas

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Planta Externa.
* **Entradas:** Proyecto, subproyecto, coordenadas y sustento.
* **Actividades:** Registrar datos, adjuntar documentos y guardar.
* **Salidas:** Itemplan creado.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel (empresa asociada `TDP`), el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Planta Externa es necesario que el gestor (Integratel) ingrese a los módulos de **“Registro de Itemplan”** o **“Registro de Itemplan O&M”**, según corresponda. Dentro tendrá que completar un formulario con los siguientes campos:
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
  - `REQUIERE COTIZACION` [Sí: seguir flujo normal / No: generar solicitud manualmente]
  - `ARCHIVO DE COTIZACIÓN` [archivo con la necesidad]
  
  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. Se generará el código Itemplan (ejemplo `26-7288233612`) en estado **`PRE-REGISTRO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener propuesta económica de la contratista.
* **Entradas:** Itemplan generado en estado `PRE-REGISTRO`.
* **Actividades:** EECC registra montos y envía cotización.
* **Salidas:** Cotización registrada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Una vez generado el Itemplan, el gestor debe enviar a cotizar la obra con la empresa colaboradora:
  1. El gestor se dirige al módulo **“Registro de Cotización Red”**, consulta el Itemplan y acciona el botón **“Enviar a EECC”**.
  2. En el mismo módulo, la empresa colaboradora consulta el Itemplan para cotizar la obra. Debido a la configuración del proyecto o subproyecto, esta cotización se puede realizar de **2 formas**:
     - **a) Vía Carga Manual de Importes:** Al accionar el botón **“Editar”**, coloca de forma manual los montos de `MONTO MO` (Mano de obra) y `MONTO MAT` (Materiales) en los campos correspondientes y adjunta el archivo sustentatorio (`.pdf`, `.doc`, `.xlsx`, `.zip`, `.ppt`) con el detalle de la cotización.
     - **b) Vía Detalle de Partidas:** Dentro de **“Detalle Itemplan”**, sube las partidas de Mano de obra y/o Materiales. Al accionar el botón **“Editar”**, visualiza en los campos `MONTO MO` y `MONTO MAT` los valores numéricos correspondientes al total de POs de Mano de Obra y Materiales registradas. Por último, carga el archivo con el detalle de la cotización.
  3. Una vez guardada la información, se visualiza el botón **“Enviar cotización”**, el cual debe ser accionado por la EECC para que el gestor responsable valide dicha información. El Itemplan permanece en **`PRE-REGISTRO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar la propuesta económica y habilitar la solicitud de compra.
* **Entradas:** Cotización y sustento.
* **Actividades:** Aprobar, devolver o rechazar.
* **Salidas:** Resultado de evaluación.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` (si aprueba/devuelve) / `CANCELADO` (si rechaza).
* **Detalle Operativo:**
  Una vez enviada la cotización por la EECC, el gestor ingresa al módulo **“Validación Cotización Red”**, consulta el Itemplan y revisa los montos junto con el archivo de cotización para decidir:
  - **Aprueba:** Continúa el flujo de obra y genera la solicitud de creación de OC (el Itemplan continúa en `PRE-REGISTRO`).
  - **Devuelve:** Devuelve el Itemplan a la bandeja de registro cotización red de la empresa colaboradora para subsanación.
  - **Rechaza:** Cancela el Itemplan (estado **`CANCELADO`**) y culmina el flujo de obra.

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar la creación de la OC ante SAP ERP.
* **Entradas:** Cotización aprobada por el gestor.
* **Actividades:** HubLean genera solicitud en cola.
* **Salidas:** Solicitud OC generada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Cuando se valida una cotización desde “Validación Cotización Red”, el sistema (HubLean) genera automáticamente un código de solicitud de **CREACIÓN OC** (ejemplo `2026-06-00103`). Este código sirve para que el robot `ROBOTOC` o un usuario de GETEC gestione la creación de la orden de compra en SAP. El Itemplan permanece en **`PRE-REGISTRO`**.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear OC en SAP y asociarla al Itemplan.
* **Entradas:** Solicitud OC en estado pendiente.
* **Actividades:** GETEC / ROBOTOC crea OC y registra atención masiva.
* **Salidas:** OC creada y vinculada.
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC ingresa a HubLean y descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”** para filtrar los casos pendientes de creación de OC y procesarlos en SAP.
  Una vez creadas las órdenes de compra en SAP, ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  La solicitud de creación de OC pasa al estado `ATENDIDO` y el Itemplan transiciona inmediatamente al estado **`DISEÑO`**.

---

### 9.6 Ejecución de Diseño
* **Objetivo:** Generar el expediente técnico de diseño de Planta Externa.
* **Entradas:** OC creada y atendida.
* **Actividades:** Registrar PO, elaborar diseño y aprobar.
* **Salidas:** Expediente de diseño y PO de diseño validada.
* **Estado Resultante del Itemplan:** `EN LICENCIA` (o salta si no requiere licencia).
* **Detalle Operativo:**
  Con el Itemplan en estado **`DISEÑO`**, la EECC debe ejecutar el diseño de la obra en el módulo **“Gestión de obra”**, consultando el Itemplan y accionando el botón de **“Gestión”** en la columna de Acción:
  1. Se dirige a la esfera de **“Diseño”** para cargar las POs de Mano de Obra y Materiales si no se hizo en la cotización o si se requieren adicionales.
  2. Acciona el botón **“Aprobar”** para abrir el modal de ejecución de diseño.
  3. En esta sección debe marcar:
     - **Entidades de Licencia:** Seleccionar las entidades a las cuales se solicitará licencia (en caso no haya, marcar *“NO REQUIERE LICENCIA”*).
     - **Expediente de Diseño:** Cargar el archivo comprimido en formato `.rar` conteniendo metrados, planos, fotos y documentos.
     - **Materiales:** Indicar si requiere el uso de materiales.
  4. Al completar y aceptar, el sistema genera de forma automática una **PO de Diseño de complejidad media** (configurado desde Mantenimiento de Subproyectos) en **estado validado**:

| Código Partida | Descripción de Partida | Tipo | Baremo | Preciario | Cantidad | Total (S/) | Entidad |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`10001-3`** | DISEÑO COMPLEJIDAD MEDIA | CELADOR | 24 | 24.04 | 1 | **576.96** | Según subproyecto |

Al guardar, el Itemplan transiciona al estado **`EN LICENCIA`** (si se eligió *“No requiere licencia”*, se omite y pasa directo a `EN APROBACIÓN` o a `EN OBRA` si tampoco requiere materiales).

---

### 9.7 Ejecución de Entidades de Licencia
* **Objetivo:** Gestionar autorizaciones municipales y permisos de vía pública.
* **Entradas:** Diseño técnico aprobado.
* **Actividades:** Registrar entidades y pagos.
* **Salidas:** Licencias gestionadas con voucher.
* **Estado Resultante del Itemplan:** `EN APROBACIÓN`
* **Detalle Operativo:**
  En estado **`EN LICENCIA`** (proceso omitido si se marcó *“No requiere licencia”*), la EECC acciona el botón de **“Gestión”** y se dirige a la esfera de **“Licencia”**:
  - Hace clic sobre el botón del *“ojito”* para marcar si la PO de Licencia es **FUITT** o **Expediente técnico**.
  - Registra los datos de la entidad: tipo, evidencia, ubicación y fechas.
  - Al realizarse el pago de tasas municipales, registra en cada entidad el **voucher / comprobante de pago**.
  
  Con esta última acción, el Itemplan transiciona al estado **`EN APROBACIÓN`** (o a `EN OBRA` si no requiere materiales).

---

### 9.8 Atención Vale de Reserva (VR)
* **Objetivo:** Asignar materiales de almacén para la obra.
* **Entradas:** PO de materiales registrada.
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  Una vez atendido el pago de licencias, el Itemplan se encuentra en estado **`EN APROBACIÓN`** (proceso omitido si se marcó *“No requiere material”*):
  - El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, a nivel de PEP, Sisego o Itemplan.
  - Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.
  
  Con la asignación del VR, el Itemplan transiciona al estado **`EN OBRA`**.

---

### 9.9 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final y conciliar partidas ejecutadas.
* **Entradas:** Obra física ejecutada en campo.
* **Actividades:** Liquidar POs, cargar evidencias y expediente de término.
* **Salidas:** Obra liquidada y expediente cargado.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  En estado **`EN OBRA`** (alcanzado tras atender el VR o si se marcó *“No requiere licencia”* y *“No requiere material”*), la EECC liquida la obra en **3 pasos obligatorios**:
  1. **Liquidación de POs Manual:** En **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic en **“Liquidar PO MO”**. Elige si edita la cantidad de las partidas y/o liquida la PO de Mano de Obra.
  2. **Liquidación en Gestión:** Ingresa a **“Gestión”**, esfera de **“Pre Liquidado”** y hace clic en el botón **“Porcentaje”**. Registra las POs de Mano de Obra trabajadas al **100%** y carga obligatoriamente sus evidencias en PDF:
     - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
     - `PERFIL (PDF)`
     Luego hace clic en el botón **“Liquidar”**.
  3. **Validación Interna de 4 Puntos y Carga de Expediente:**
     El sistema valida de forma automática 4 puntos bloqueantes:
     - `¿ESTACIONES LIQUIDADAS (100%)?` (Validado en paso b).
     - `¿SIN VALE RESERVA PENDIENTE?` (Todos los materiales con VR asignado).
     - `¿TODAS PO MO LIQUIDADOS?` (Validado en paso a).
     - `¿PO MAT PENDIENTE DE ANULAR?` (Materiales sin solicitud de anulación activa).
     
     Superados los 4 puntos, la EECC ingresa a **“Gestión”**, esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (evidencias, archivos y detalle final). El Itemplan pasa al estado **`TERMINADO`** y se traslada a la **“Bandeja de Validación de Obras”**.

---

### 9.10 Validación de la Obra
* **Objetivo:** Validar la liquidación final y expediente de término.
* **Entradas:** Expediente de término y POs liquidadas.
* **Actividades:** Revisar y aprobar o rechazar.
* **Salidas:** Obra validada para certificación.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza).
* **Detalle Operativo:**
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, descarga las evidencias desde el campo files en `Expe_Termino` y valida la obra desde el botón **“Editar”**:
  - Se visualiza una ventana con el detalle de las áreas de mano de obra y sus montos finales.
  - **Rechazar:** Envía el Itemplan nuevamente al estado **`EN OBRA`**, donde la EECC deberá reliquidar.
  - **Aprobar:** Continúa el flujo en estado **`TERMINADO`**, y genera de forma automática las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.

---

### 9.11 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre lo cotizado inicialmente y lo ejecutado.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** Comparar montos iniciales y finales.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema genera automáticamente una solicitud de orden de compra de tipo **`EDICIÓN OC`** en estado **`PENDIENTE`** si el monto de Creación de OC es diferente al de la liquidación final de Mano de Obra. Si no existen diferencias de montos, la solicitud de Edición de OC no se genera. El Itemplan permanece en **`TERMINADO`**.

---

### 9.12 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente la certificación contable de la obra.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud de certificación.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El sistema genera automáticamente una solicitud de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**. Esta solicitud irá cambiando de estado dependiendo de si se atienden primero las firmas, la edición o ambas. El Itemplan continúa en **`TERMINADO`**.

---

### 9.13 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el monto de la Orden de Compra en SAP ERP.
* **Entradas:** Solicitud de Edición OC en estado pendiente.
* **Actividades:** Actualizar SAP y cargar atención masiva.
* **Salidas:** OC actualizada y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC descarga de HubLean el “Reporte de Órdenes de Compra CAPEX/OPEX”, filtra los casos pendientes de edición de OC y actualiza las líneas presupuestarias en SAP ERP.
  Posteriormente, ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle:
  $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan continúa en **`TERMINADO`**.

---

### 9.14 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Certificar formal y financieramente la obra en SAP ERP.
* **Entradas:** Circuito de firmas digitales completado y edición de OC atendida.
* **Actividades:** Suscribir actas, registrar código de certificación SAP.
* **Salidas:** Certificación contable emitida.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Consta de dos fases secuenciales:
  
  **a) Circuito Jerárquico de Firmas Digitales:**
  Cada uno de los responsables configurados para el subproyecto debe ingresar a la **“Bandeja de Firmas Digitales”** y suscribir el acta en estricto orden secuencial:
  $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
  Al firmar todos los responsables:
  - Si la solicitud de Edición de OC aún no ha sido atendida por el robot, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan continúa en `TERMINADO`).
  - Si ya se realizó la atención de la edición (o si la obra no requirió edición), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.
  
  **b) Asignación del Código / Número de Certificación SAP:**
  Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la certificación emitida por SAP ERP:
  $$\text{[cód. Solicitud – código de certificación SAP]}$$
  La solicitud de certificación de OC cambia su estado a `ATENDIDO`. Con esta última acción, el estado del Itemplan cambia formalmente a **`CERTIFICADO`**, culminando el proceso de la obra de Planta Externa.

---

## 4. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Registro de formulario PEXT (17 campos) | `PRE-REGISTRO` | Gestor Integratel | Módulo *Registro de Itemplan / O&M* |
| **2** | `PRE-REGISTRO` | Gestor acciona botón "Enviar a EECC" | `PRE-REGISTRO` | Gestor Integratel | Módulo *Registro de Cotización Red* |
| **3** | `PRE-REGISTRO` | EECC cotiza (opción a manual / opción b partidas) | `PRE-REGISTRO` | EECC | Módulo *Registro de Cotización Red* |
| **4a**| `PRE-REGISTRO` | Gestor aprueba cotización y genera Sol. OC | `PRE-REGISTRO` | Gestor Integratel | Módulo *Validación Cotización Red* |
| **4b**| `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Gestor Integratel | Módulo *Validación Cotización Red* |
| **4c**| `PRE-REGISTRO` | Gestor devuelve cotización a EECC | `PRE-REGISTRO` | Gestor Integratel | Retorna a *Registro de Cotización Red* |
| **5** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP | `DISEÑO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* |
| **6** | `DISEÑO` | EECC aprueba diseño (genera PO `10001-3`) | `EN LICENCIA` | EECC | *Gestión de Obra* (Esfera Diseño) |
| **7** | `EN LICENCIA` | EECC registra entidades y voucher pago | `EN APROBACIÓN` | EECC | *Gestión de Obra* (Esfera Licencia) |
| **8** | `EN APROBACIÓN` | Integratel asocia Grafo y asigna VR | `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* |
| **9** | `EN OBRA` | Liquidación manual PO MO + Pre Liquidado 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* (Botón Liquidar) |
| **10**| `EN OBRA` | Auditoría 4 puntos conforme y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Auditoría Interna |
| **11a**| `TERMINADO` | Gestor aprueba validación de obra | `TERMINADO` | Gestor Integratel | *Bandeja de Validación de Obras* |
| **11b**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | *Bandeja de Validación de Obras* |
| **12**| `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | Estado Solicitud Edición: `ATENDIDO` |
| **13**| `TERMINADO` | 4 firmas digitales completadas Y Edición atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Estado Solicitud Cert.: `PENDIENTE` |
| **14**| `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* |

---

## 5. Procedimientos Especiales de Gestión Operativa

### 5.1 Proceso de Obras Truncas (`PDF 18` / `RN-FIJ-039`)
- **Estados Permitidos:** Se puede truncar una obra entre los estados `Diseño`, `En Licencia`, `En Aprobación`, `En Obra` y `Pre Liquidado`.
- **Requisitos Obligatorios:** Seleccionar Motivo de desplegable, ingresar Comentario detallado y adjuntar Evidencia (`PDF`, `DOC`, `JPG`, `PNG`).
- **Efectos:** El estado pasa a `Trunco`, registra subestado trunco y se emite la solicitud de anulación de Posición OC por el monto actual de las PO MO.
- **Reversión:** Opción "Revertir Trunco" permite retornar al estado anterior pre-trunco.
- **Liquidar Trunco:** Opción para liquidar únicamente diseño y licencia, enviando la obra al subestado `En Certificación`.

### 5.2 Regularización de Evidencias Certificadas Huawei (`PDF 07` / `RN-FIJ-035`)
- **Condición Mandatoria:** Aplica **únicamente** cuando el Itemplan está en estado **`CERTIFICADO`** y la contrata asignada es **`Huawei`**.
- **Formato:** Archivo `.zip` nombrado exactamente con el código de Itemplan (máx 40 MB).

### 5.3 Proceso de Cancelación de Itemplan (`PDF 20` / `RN-FIJ-038`)
- **Alcance:** Disponible desde `Pre Registro` hasta `Terminado`. Exige motivo, comentario y evidencia.
- **Restricción de OC en Trámite:** Si existe una Solicitud de Creación OC activa, el sistema prohíbe la cancelación directa exigiendo enviar primero la solicitud a **Quiebre**.

### 5.4 Gestión de Quiebres OC y Liberación Masiva (`PDF 14` / `PDF 23` / `RN-FIJ-044`)
- **Bandeja de Quiebre GETEC:** Suspensión de solicitudes OC a quiebre (motivo + comentario), opción "CAMBIAR PEP" para re-imputación contable y liberación manual por GETEC.
- **Liberación Masiva Soporte TI:** Herramienta exclusiva en bandejas de quiebre Fija y Móvil para des-suspender solicitudes en lote subiendo plantilla Excel.

---

## 6. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulo MM/FI):** Creación, modificación y certificación de OCs y reservas de almacén.
- **ROBOTOC / ROBOTSAP:** Procesamiento desatendido de órdenes de compra CAPEX/OPEX y asignación de Vales de Reserva.
- **Entidades Municipales / MTC:** Tramitación y registro de autorizaciones de rotura de vías públicas e interferencias.
- **AWS MSK (FastData / Kafka):** Tópicos Kafka `fija.pext.itemplan_registrado`, `fija.pext.diseno_aprobado`, `fija.pext.licencia_aprobada`, `fija.pext.vr_atendido`, `fija.pext.liquidado`, `fija.pext.certificado`.

---

## 7. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Prerrequisito de Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-010`](../../../01_glosario/reglas_negocio/fija.md): Hitos Secuenciales Obligatorios de Planta Externa (Diseño `10001-3` $\rightarrow$ Licencias $\rightarrow$ Vale de Reserva).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra (Estaciones 100%, Sin VR pendiente, POs MO liquidadas, POs MAT sin anulación pendiente).
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
* [`RN-FIJ-035`](../../../01_glosario/reglas_negocio/fija.md): Regularización de Evidencias Certificadas Huawei.
* [`RN-FIJ-038`](../../../01_glosario/reglas_negocio/fija.md): Restricciones y Cancelación de Itemplan.
* [`RN-FIJ-039`](../../../01_glosario/reglas_negocio/fija.md): Procedimiento de Obras Truncas y Liquidación Parcial.
* [`RN-FIJ-044`](../../../01_glosario/reglas_negocio/fija.md): Gestión de Quiebres y Liberación Masiva de Solicitudes OC.
