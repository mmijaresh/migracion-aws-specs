---
flow_id: FLUJO-FIJ-RUTAS
name: Flujo Oficial de Gestión de Obras de Rutas
domain: fija
bounded_context: rutas
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
parent_epic: HL-133
child_stories:
  - "HU-FIJ-120"
participants:
  - Gestor Integratel
  - EECC / Empresa Colaboradora
  - HubLean / Plan Obra 2.0 (Sistema Orquestador)
  - ROBOTOC / ROBOTSAP / SAP ERP (Automatización Core)
  - GETEC (Gestión Económica TDP)
  - Firmantes Digitales
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-012
  - RN-FIJ-019
  - RN-FIJ-020
  - RN-FIJ-038
  - RN-FIJ-039
  - RN-FIJ-044
---

# Flujo Oficial de Gestión de Obras de Rutas

> **Identificador del Flujo:** `FLUJO-FIJ-RUTAS`  
> **Dominio de Negocio:** `fija`  
> **Subdominio / Bounded Context:** `rutas`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos / Control de Obra)  
> **Cobertura de Historias:** `HU-FIJ-120`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE RUTAS (Versión 2.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar de extremo a extremo el ciclo de vida operacional, técnico, administrativo y financiero de las obras de **Rutas de Fibra Óptica** en el dominio de Red Fija (mantenimiento correctivo/preventivo y tendido de troncales de fibra óptica).

El flujo de Rutas se caracteriza por su **alta automatización de inicio**, suprimiendo la necesidad de cotización manual por parte de la Empresa Colaboradora (EECC). El registro del parámetro `CANTIDAD DE RUTAS` dispara en el sistema (`RN-FIJ-012`):
1. El cálculo y generación automática de la partida de Mano de Obra `MO_FO`: **Partida `23109-6`** (asociada a nivel de subproyecto) multiplicada por la cantidad de rutas ingresadas.
2. La generación automática del paquete estandarizado de materiales `MAT_FO`: **14 materiales de fibra óptica** con cantidades predeterminadas escaladas por la cantidad de rutas para su despacho mediante Vale de Reserva (VR).
3. La generación automática inmediata de la solicitud de **CREACIÓN OC** ante SAP ERP.

La máquina de estados de base de datos (`idEstadoPlan`) opera bajo la siguiente secuencia directa:
$$\text{PRE-REGISTRO} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$

Una vez que `ROBOTOC`/GETEC atiende la creación de la OC en SAP ERP, el Itemplan transiciona a **`EN OBRA`**, permitiendo el retiro de materiales con Vale de Reserva (VR) y la ejecución física. Posteriormente, la EECC liquida la obra en **3 pasos** con auditoría interna de **4 puntos de control** hacia **`TERMINADO`**, seguida de la validación del expediente por Integratel, generación condicional de **Edición de OC** por diferencias de metrado, circuito jerárquico de **4 Firmas Digitales** en paralelo hacia **`EN CERTIFICACIÓN`** y cierre contable por GETEC en **`CERTIFICADO`**.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

| Fase Operativa / Hito | Gestor Integratel | Jefe Obra EECC | ROBOTOC / ROBOTSAP | Gestor GETEC | Firmantes TDP | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **9.1 Registro de Obra Rutas (18 campos)** | **A / R** | I | - | - | - | **A (Estado PRE-REGISTRO)** |
| **9.1 Cálculo Automático MO 23109-6 y 14 MAT** | I | I | - | - | - | **A (Genera MO_FO y MAT_FO)** |
| **9.2 Generación Solicitud Creación OC** | I | I | - | - | - | **A (Genera Cód. Solicitud)** |
| **9.3 Atención Creación OC en SAP** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Pase a EN OBRA)** |
| **9.4 Atención Vale de Reserva (Grafo / VR)** | **A / R (Grafo)** | I | **A / R (ROBOTSAP - VR)** | - | - | **A (VR Asignado para Despacho)** |
| **9.5 Liquidación de Obra (3 Pasos + 4 Puntos)** | I | **A / R** | - | - | - | **A (Pase a TERMINADO)** |
| **9.6 Validación de Obra en Bandeja (Expediente)** | **A / R** | C | - | - | - | **A (Control OC atendida + Disparos)** |
| **9.7 Generación Solicitud Edición OC** | I | I | - | - | - | **A (Estado PENDIENTE si hay delta)** |
| **9.8 Generación Solicitud Certificación OC** | I | I | - | - | - | **A (Estado EN ESPERA DE ACTA)** |
| **9.9 Atención Edición OC en SAP** | I | I | **A / R (ROBOTOC)** | **A / R** | - | **A (Estado ATENDIDO)** |
| **9.10 Circuito 4 Firmas Digitales** | **A / R** | **A / R** | - | - | **A / R** | **A (Sincronización a EN CERT.)** |
| **9.10 Atención Certificación en SAP** | I | I | - | **A / R** | - | **A (Estado CERTIFICADO)** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_node(["🟢 Inicio: Nueva Obra Rutas"])
        act_reg_rutas["📋 9.1 Registro de Obra Rutas<br>(Módulo 'Registro de Itemplan O&M' - 18 campos)"]
        act_asig_grafo["📋 9.4 Asocia Grafo a PO Materiales<br>(Opción 'Subproyecto-pep-grafo')"]
        act_val_obra["📋 9.6 Validación de Obra<br>(Bandeja Validación Obras - Expe_Termino)"]
        gw_val_obra{"❓ 9.6 ¿Aprobar Expediente Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_retiro_vr["📋 9.4 Retiro de Materiales con VR de Almacén"]
        act_ejec_ruta["📋 Tendido y Mantenimiento de Ruta en Campo"]
        act_liquidar["📋 9.5 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado al 100% + Reflectometría y Perfil<br>c. Auditoría interna 4 puntos + Carga Expediente Término"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0 (Sistema Orquestador)"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        act_calc_auto["⚙️ 9.1 y 9.2 Cálculo Automático Inmediato:<br>• MO_FO: Partida 23109-6 * Cantidad Rutas<br>• MAT_FO: Paquete 14 Materiales * Cantidad Rutas<br>• Solicitud Creación OC (Ej. 2026-07-00001)"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_oc_atendida{"❓ 9.6 ¿Solicitud Creación OC está Atendida?"}
        act_gen_sol_edit["📋 9.7 Generación Solicitud EDICIÓN OC<br>(Estado PENDIENTE si monto difiere)"]
        act_gen_sol_cert["📋 9.8 Generación Solicitud CERTIFICACIÓN OC<br>(Estado EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / ROBOTSAP / SAP ERP"]
        act_rpa_crear_oc["📋 9.3 Atención Creación OC en SAP<br>(Reporte CAPEX/OPEX → Cesta, OC, Monto SAP)"]
        act_rpa_vr["📋 9.4 Asignación Vale de Reserva (VR)<br>(ROBOTSAP / Integratel asigna VR a PO MAT_FO)"]
        act_rpa_edit_oc["📋 9.9 Atención Edición OC en SAP<br>(ROBOTOC/GETEC actualiza montos en SAP)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 9.10 Firmas en 'Bandeja Firmas Digitales':<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    subgraph sub_getec ["Actor: GETEC (Gestión Económica TDP)"]
        act_getec_cert["📋 9.10 Atención Certificación SAP<br>(Atención Masiva: Cód. Solicitud + Cód. Certificación SAP)"]
    end

    %% Secuencia Operativa Rutas
    start_node --> act_reg_rutas
    act_reg_rutas --> act_calc_auto
    act_calc_auto --> st_prereg

    %% Atención Creación OC en SAP
    st_prereg --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_en_obra

    %% Asignación de Grafo y Vale de Reserva
    st_en_obra --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> act_retiro_vr

    %% Ejecución y Liquidación
    act_retiro_vr --> act_ejec_ruta
    act_ejec_ruta --> act_liquidar
    act_liquidar --> st_terminado

    %% Validación de Expediente en Bandeja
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
    st_certificado --> end_node(["🔴 Fin Rutas (CERTIFICADO)"])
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

    Note over GI,HL: FASE 1: REGISTRO Y CÁLCULO AUTOMÁTICO (PRE-REGISTRO)
    GI->>HL: 1. Registra obra Rutas en "Registro de Itemplan O&M" (18 campos obligatorios)
    HL->>HL: Genera Itemplan en estado PRE-REGISTRO (ej. 26-9259911468)
    HL->>HL: Calcula automáticamente MO_FO (Partida 23109-6 * Cantidad Rutas)
    HL->>HL: Genera automáticamente PO MAT_FO (14 materiales * Cantidad Rutas)
    HL->>HL: Genera Solicitud CREACIÓN OC (ej. 2026-07-00001)

    Note over RPA,HL: FASE 2: ATENCIÓN DE CREACIÓN OC Y DESPACHO VR
    RPA->>HL: 2. ROBOTOC/GETEC descarga reporte CAPEX/OPEX y atiende OC en SAP
    HL->>HL: Solicitud Creación OC pasa a ATENDIDO y transiciona Itemplan a EN OBRA
    GI->>HL: 3. Asocia Grafo en "Subproyecto-pep-grafo" (a nivel PEP/Sisego/Itemplan)
    RPA->>HL: 4. ROBOTSAP asigna Vale de Reserva (VR) a la PO de materiales
    EECC->>HL: 5. Retira materiales con VR asignado de almacén

    Note over EECC,HL: FASE 3: EJECUCIÓN Y LIQUIDACIÓN EN 3 PASOS
    EECC->>HL: 6. Ejecuta trabajos físicos en campo
    EECC->>HL: 7. Liquidación manual PO MO en Detalle Itemplan (Liquidar PO MO)
    EECC->>HL: 8. Pre Liquidado al 100% con evidencias PDF (reflectometría y perfil)
    HL->>HL: 9. Audita 4 puntos internos (estaciones 100%, sin VR pdte, POs MO liq, PO MAT sin anulación)
    EECC->>HL: 10. Adjunta Expediente de Término en esfera Terminado
    HL->>HL: Transiciona Itemplan a estado TERMINADO

    Note over GI,GETEC: FASE 4: VALIDACIÓN DE EXPEDIENTE, EDICIÓN Y FIRMAS
    GI->>HL: 11. Ingresa a "Bandeja de Validación de Obras", descarga Expe_Termino y revisa
    critical Control de Bloqueo por OC
        HL->>HL: Verifica que Solicitud Creación OC esté ATENDIDA (si aún está pdte, bloquea validación)
    end
    GI->>HL: 12. Aprueba obra en Bandeja de Validación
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
    GETEC->>HL: 13. Carga código de certificación SAP en Atención Masiva
    HL->>HL: Solicitud Certificación pasa a ATENDIDO y transiciona Itemplan a CERTIFICADO
```

---

## 3. Procedimiento Detallado por Etapas

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Rutas de Fibra Óptica en el sistema.
* **Entradas:** Proyecto, subproyecto, territorio, coordenadas y parámetros de medición.
* **Actividades:** Registrar datos, parametrizar cantidad de rutas y guardar.
* **Salidas:** Itemplan creado, MO_FO calculada, MAT_FO generada y solicitud de OC disparada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel (empresa asociada `TDP`), el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Rutas es necesario que el gestor (Integratel) ingrese al módulo **“Registro de Itemplan O&M”**. Dentro tendrá que completar un formulario con los siguientes **18 campos obligatorios**:
  - `FASE` (año actual)
  - `PROYECTO` [menú desplegable]
  - `SUBPROYECTO` [menú desplegable]
  - `TERRITORIO` [menú desplegable]
  - `UBICACION DE LAS COORDENADAS X Y`
  - `CENTRAL` [según la ubicación se asigna un MDF]
  - `JEFATURA` [toma valor del MDF]
  - `ZONAL` [toma valor del MDF]
  - `EMPRESA COLABORADORA` [menú desplegable, según territorio]
  - `COORDENADAS X` [visualización]
  - `COORDENADAS Y` [visualización]
  - `EMPRESA ELECTRICA` [menú desplegable]
  - `INDICADOR (CÓDIGO ÚNICO)` [valor texto libre]
  - `NOMBRE DEL PLAN` [valor texto libre]
  - `FECHA DE INICIO` [valor fecha libre]
  - `FECHA PREV. EJECUCION` [valor fecha libre]
  - `FECHA PREV. DE ATENCIÓN FO` [valor fecha libre]
  - `CANTIDAD DE RUTAS` [valor numérico libre, determina la cantidad de partida automática]
  - `FACTOR DE MEDICION: OBRA` [valor numérico entero, siempre fijo en “1”]

  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. Se generará el código de Itemplan (ejemplo `26-9259911468`) en estado inicial **`PRE-REGISTRO`**.

---

### 9.2 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Disparar automáticamente la solicitud de creación de OC ante SAP ERP.
* **Entradas:** Itemplan creado y valor de `CANTIDAD DE RUTAS` ingresado.
* **Actividades:** Cálculo automático de la partida `MO_FO` y generación de solicitud de compra en cola.
* **Salidas:** Solicitud de Creación OC generada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Cuando el Itemplan haya sido creado, el sistema (HubLean) genera automáticamente un código de solicitud de **CREACIÓN OC** (ejemplo `2026-07-00001`) con el monto de la partida generada de forma automática:
  - **Partida de Mano de Obra (`MO_FO`):** La partida **`23109-6`** está asociada a nivel de subproyecto y se calcula multiplicando la tarifa/baremo por la `CANTIDAD DE RUTAS` del registro para registrar la `MO_FO` de forma automática (`RN-FIJ-012`).
  - Este código sirve para que el robot `ROBOTOC` o un usuario de GETEC gestione la creación de la orden de compra en SAP ERP.
  
  El Itemplan permanece en estado **`PRE-REGISTRO`**.

---

### 9.3 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear la Orden de Compra formal en SAP ERP y habilitar el pase a ejecución de obra.
* **Entradas:** Solicitud de creación de OC en estado pendiente.
* **Actividades:** GETEC / ROBOTOC crea OC en SAP y registra la atención masiva.
* **Salidas:** OC creada y solicitud atendida.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  El proceso inicia cuando el robot `ROBOTOC` o GETEC ingresa a HubLean y descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”** para posteriormente filtrar los casos pendientes de creación de OC y procesarlos en SAP ERP.
  Una vez creadas las órdenes de compra en SAP, el `ROBOTOC` o GETEC ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga un archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  La solicitud de creación de OC cambia su estado a `ATENDIDO`.
  Una vez que se haya atendido la solicitud, el Itemplan transiciona inmediatamente al estado **`EN OBRA`**.

---

### 9.4 Atención Vale de Reserva (VR)
* **Objetivo:** Asignar imputación presupuestaria (PEP/Grafo) y emitir Vale de Reserva para el paquete de materiales estandarizado.
* **Entradas:** PO de materiales `MAT_FO` generada automáticamente.
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales y despacho autorizado.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  Similar a la generación de la `MO_FO`, cuando el Itemplan haya sido creado, el sistema (HubLean) genera una PO de **`MAT_FO`** de forma automática con la `CANTIDAD DE RUTAS` digitada en el registro del Itemplan.
  
  El catálogo estandarizado de materiales utilizados corresponde a los siguientes **14 ítems oficiales**:

| Código Material | Descripción del Material | Cantidad Predeterminada (Base) | Unidad de Medida |
| :--- | :--- | :---: | :--- |
| `10402520018` | CAJA EMPALME 32/16 FIBRAS OPTICAS | 1 | Unidad |
| `10402520019` | CAJA EMPALME 64/48 FIBRAS OPTICAS | 1 | Unidad |
| `10402520021` | CAJA EMPALME 128/96 FIBRAS OPTICAS | 1 | Unidad |
| `10402520291` | ACOMETIDA PRE-CONEC. FIG 8 - 300M. | 1 | Unidad |
| `10402520303` | CAJA DE ACCESO UNIVERSAL PARA SPLITTERS | 1 | Unidad |
| `10402520305` | SPLITTER 1X8 | 3 | Unidad |
| `10402520314` | CAJA T. ÓPT. EXT. CONECT. REF. C/SPLIT | 2 | Unidad |
| `10402520323` | CORDON MONOFIBRA 3M + 2 CON. SC/APC | 10 | Unidad |
| `10402520326` | CAJA DIST. PISO 8 PUERTOS CONECT C/SPLITTER 1X8 | 2 | Unidad |
| `10402520327` | CABLE DIST. 16 FO INTERIOR EDIFICIOS | 200 | Metros |
| `10402520328` | DIVISOR PRECONECTORIZADO 1:8 TIPO CASETT | 3 | Unidad |
| `10402530004` | CABLE F.OPT.MONOMODO PKP 16 FIBRAS | 200 | Metros |
| `10402530005` | CABLE F.OPT.MONOMODO PKP 32 FIBRAS | 200 | Metros |
| `10402530076` | CAJA EMPALME 256 FIBRAS OPTICAS | 1 | Unidad |

> 📌 **Regla de Escalamiento:** La cantidad total asignada por material es el resultado de multiplicar la **Cantidad Predeterminada** por la **`CANTIDAD DE RUTAS`** registrada.

Para habilitar el despacho de almacén:
1. El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, a nivel de PEP, Sisego o Itemplan.
2. Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario responsable de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.
3. Con el VR asignado, la empresa colaboradora puede proceder al retiro físico de los materiales en almacén para ejecutar la obra.

---

### 9.5 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución física final, conciliar partidas ejecutadas y cargar evidencias documentales.
* **Entradas:** Obra ejecutada en campo.
* **Actividades:** Liquidar POs de mano de obra, validar auditoría de 4 puntos y cargar expediente de término.
* **Salidas:** Obra liquidada y trasladada a la bandeja de validación.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  La empresa colaboradora se encarga de liquidar su obra mediante **3 pasos secuenciales obligatorios**:

  - **a) Liquidación de POs Manual:**  
    La empresa colaboradora ingresa a **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic sobre el botón **“Liquidar PO MO”**. Aquí debe elegir si edita la cantidad de las partidas ejecutadas y/o liquida la PO de Mano de Obra.

  - **b) Liquidación en Gestión (Pre Liquidado):**  
    Ingresa a **“Gestión”**, se ubica en la esfera de **“Pre Liquidado”** y hace clic en el botón **“Porcentaje”**. En este modal debe colocar las POs de Mano de Obra trabajadas al **100%** y cargar obligatoriamente sus evidencias en formato PDF:
    - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
    - `PERFIL (PDF)`  
    Por último, acciona el botón **“Liquidar”** para completar la liquidación de las cuadrillas.

  - **c) Validación Interna de 4 Puntos y Carga de Expediente:**  
    El sistema somete el Itemplan a una auditoría automatizada y bloqueante de **4 puntos (`RN-FIJ-019`)**:
    1. `¿ESTACIONES LIQUIDADAS (100%)?` (Validado en el paso b).
    2. `¿SIN VALE RESERVA PENDIENTE?` (Todos los materiales con Vale de Reserva asignado).
    3. `¿TODAS PO MO LIQUIDADOS?` (Validado en el paso a).
    4. `¿PO MAT PENDIENTE DE ANULAR?` (Materiales sin solicitudes de anulación activas).

    Superados exitosamente los 4 puntos, la empresa colaboradora ingresa a **“Gestión”**, esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (evidencias, archivos, detalle final de la obra). Con esta acción, el Itemplan transiciona al estado **`TERMINADO`** y pasa a la **“Bandeja de Validación de Obras”**.

---

### 9.6 Validación de la Obra
* **Objetivo:** Validar la liquidación final, conciliar montos ejecutados y autorizar la certificación.
* **Entradas:** Expediente de término y POs liquidadas.
* **Actividades:** Revisar expediente, verificar atención de OC y aprobar o rechazar.
* **Salidas:** Obra validada para liquidación o devuelta a campo.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza).
* **Detalle Operativo:**
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, donde descarga las evidencias desde el campo files en `Expe_Termino` para luego validar la obra desde el botón **“Editar”**:
  - Se abre una ventana modal donde se visualiza el detalle de las áreas de mano de obra con su monto final liquidado.
  - **Rechazar:** Envía el Itemplan nuevamente al estado **`EN OBRA`**, obligando a la empresa colaboradora a liquidar nuevamente.
  - **Aprobar:** Continúa el flujo en estado **`TERMINADO`** y genera de forma automática las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.

  > ⚠️ **Control de Bloqueo Mandatorio:** En el caso de que aún no se haya atendido la solicitud de Orden de Compra inicial en SAP, el sistema (HubLean) no permitirá la validación total del expediente.

---

### 9.7 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre lo estimado en Creación de OC y lo liquidado finalmente.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** Comparar importes y generar solicitud si existe delta.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema compara automáticamente el monto de Creación de OC con el de la liquidación final de Mano de Obra:
  - Si el monto de Creación OC es **diferente** al de la liquidación final, el sistema genera de forma automática una solicitud de orden de compra de tipo **`EDICIÓN OC`** en estado **`PENDIENTE`**.
  - Si **no existe diferencia de montos**, la solicitud de Edición de OC no se genera.
  
  El Itemplan permanece en estado **`TERMINADO`**.

---

### 9.8 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente el proceso de certificación contable y suscripción de actas.
* **Entradas:** Obra validada en su totalidad por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud de certificación en cola.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema genera de forma automática una solicitud de orden de compra de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**.
  Esta solicitud irá cambiando de estado dependiendo de si se atiende primero el acta de certificación con firmas digitales, la edición de OC o ambos requisitos en simultáneo. El Itemplan continúa en **`TERMINADO`**.

---

### 9.9 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el importe de la Orden de Compra en SAP ERP para igualar la liquidación final.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** Actualizar SAP y cargar atención masiva.
* **Salidas:** OC actualizada en SAP y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El proceso inicia cuando el robot `ROBOTOC` o GETEC ingresa a HubLean, descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”**, filtra los casos pendientes de edición de OC y actualiza las líneas de pedido en SAP ERP.
  Una vez atendida la edición de órdenes de compra en SAP, ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan continúa en **`TERMINADO`**.

---

### 9.10 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Suscribir las actas formales mediante circuito digital y certificar contablemente la obra ante SAP ERP.
* **Entradas:** Solicitud de certificación creada y edición atendida.
* **Actividades:** Suscripción digital jerárquica y carga de código de certificación SAP.
* **Salidas:** Certificación emitida y cierre contable de la obra.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Consta de dos fases correlativas:

  - **a) Circuito Jerárquico de Firmas Digitales (`RN-FIJ-020`):**  
    Generada la solicitud de certificación, cada uno de los responsables configurados inicialmente para el subproyecto debe ingresar a la **“Bandeja de Firmas Digitales”** y validar el Itemplan en estricto orden secuencial:
    $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
    Una vez que todos los usuarios responsables han firmado:
    - Si la solicitud de Edición de OC **aún no se atiende**, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan continúa en `TERMINADO`).
    - Si **ya se atendió la edición** (o si la obra no requirió edición por igualdad de montos), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.

  - **b) Asignación del Código / Número de Certificación SAP:**  
    Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga un archivo con el detalle de la atención realizada:
    $$\text{[cód. Solicitud – código de certificación]}$$
    La solicitud de certificación de OC cambia su estado a `ATENDIDO`.
    Con esta última acción, el estado del Itemplan cambia formalmente a **`CERTIFICADO`**, culminando con éxito el ciclo de vida de la obra de Rutas de Fibra Óptica.

---

## 4. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Registro de formulario Rutas (18 campos) | `PRE-REGISTRO` | Gestor Integratel | *Registro de Itemplan O&M* | Genera código Itemplan (ej. `26-9259911468`). |
| **2** | `PRE-REGISTRO` | Cálculo automático de MO 23109-6 y 14 MAT | `PRE-REGISTRO` | HubLean (Sistema) | Motor Core HubLean | Dispara Solicitud Creación OC (ej. `2026-07-00001`). |
| **3** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP ERP | `EN OBRA` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Creación OC pasa a `ATENDIDO`. |
| **4** | `EN OBRA` | Integratel asocia Grafo y asigna VR | `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* | Habilita despacho de los 14 materiales en almacén. |
| **5** | `EN OBRA` | Liquidación PO MO + Pre Liquidado 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* | Carga de reflectometría y perfil en PDF. |
| **6** | `EN OBRA` | Auditoría 4 puntos OK y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Auditoría Interna | Pasa a *Bandeja de Validación de Obras*. |
| **7a**| `TERMINADO` | Gestor aprueba validación de obra | `TERMINADO` | Gestor Integratel | *Bandeja de Validación de Obras* | Exige OC atendida; dispara Edición y Certificación. |
| **7b**| `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | *Bandeja de Validación de Obras* | Envía a EECC a reliquidar partidas y evidencias. |
| **8** | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* | Estado Solicitud Edición pasa a `ATENDIDO`. |
| **9** | `TERMINADO` | 4 firmas OK y Edición atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | *Bandeja de Firmas Digitales* | Solicitud Certificación pasa a `PENDIENTE`. |
| **10**| `EN CERTIFICACIÓN`| GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* | Solicitud Cert. pasa a `ATENDIDO` (Fin obra). |

---

## 5. Procedimientos Especiales de Gestión Operativa

### 5.1 Proceso de Obras Truncas (`RN-FIJ-039`)
- **Estados Permitidos:** Disponible desde `EN OBRA` hasta `PRE-LIQUIDADO`.
- **Requisitos Obligatorios:** Seleccionar Motivo del desplegable, ingresar Comentario detallado y adjuntar Evidencia documental.
- **Efectos:** El estado pasa a `TRUNCO`, emitiendo solicitud de anulación de posición OC por el saldo no ejecutado.

### 5.2 Proceso de Cancelación de Itemplan (`RN-FIJ-038`)
- **Alcance Operativo:** Disponible para el Gestor Integratel desde `PRE-REGISTRO` hasta `TERMINADO`. Exige motivo justificado y evidencia.
- **Restricción de OC en Trámite:** Si existe una Solicitud de Creación de OC activa o en trámite en SAP, el sistema impide la cancelación directa, exigiendo suspender previamente la solicitud a estado de **Quiebre**.

### 5.3 Gestión de Quiebres y Suspensión de Solicitudes OC (`RN-FIJ-044`)
- **Bandeja de Quiebre GETEC:** Suspensión de solicitudes OC por errores presupuestales, falta de saldo en PEP o error en cesta SAP.
- **Liberación:** Exige corrección por GETEC o re-imputación de PEP contable para reanudar el procesamiento.

### 5.4 Auditoría Bloqueante de 4 Puntos de Liquidación (`RN-FIJ-019`)
El sistema bloquea el avance a `TERMINADO` si no se cumplen estrictamente:
1. Las estaciones de trabajo al 100% liquidadas con sus PDFs reflectométricos y de perfil.
2. Vales de Reserva atendidos en su totalidad sin pendientes de despacho.
3. Todas las POs de Mano de Obra en estado liquidado.
4. Materiales sin solicitudes de anulación pendientes.

---

## 6. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulos MM / FI / PM):**
  - Creación, modificación y certificación de órdenes de compra.
  - Imputación contable sobre elementos PEP y grafos.
  - Generación de Vales de Reserva (VR) para el paquete de 14 materiales.
  - Registro de Certificación Contable de Obra.
- **ROBOTOC / ROBOTSAP:** Automatización robótica desatendida para extracción de pendientes, creación de pedidos y asignación masiva de VR.
- **GIS / Catastro Rutas:** Trazabilidad georreferenciada de tramos, empalmes y kilometrajes de fibra óptica.
- **AWS MSK (FastData / Kafka):**
  - Tópico `fija.rutas.itemplan_registrado`: Notificación de nueva obra creada con cálculo automático.
  - Tópico `fija.rutas.oc_creada`: Disparo de sincronización tras creación de OC en SAP.
  - Tópico `fija.rutas.vr_atendido`: Notificación de despacho de materiales.
  - Tópico `fija.rutas.obra_liquidada`: Disparo de eventos al transicionar a `TERMINADO`.
  - Tópico `fija.rutas.certificado`: Evento final de cierre contable en `CERTIFICADO`.

---

## 7. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Prerrequisito de Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-012`](../../../01_glosario/reglas_negocio/fija.md): Cálculo Automático de Partidas en Rutas por 'Cantidad de Rutas' (Partida `23109-6` y 14 materiales).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra.
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
* [`RN-FIJ-038`](../../../01_glosario/reglas_negocio/fija.md): Restricciones y Cancelación de Itemplan.
* [`RN-FIJ-039`](../../../01_glosario/reglas_negocio/fija.md): Procedimiento de Obras Truncas y Liquidación Parcial.
* [`RN-FIJ-044`](../../../01_glosario/reglas_negocio/fija.md): Gestión de Quiebres y Liberación Masiva de Solicitudes OC.
