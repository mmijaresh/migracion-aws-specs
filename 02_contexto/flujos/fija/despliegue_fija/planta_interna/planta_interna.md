---
flow_id: FLUJO-FIJ-PIN
name: Flujo Oficial de Gestión de Obras de Planta Interna (PIN)
domain: fija
subdomain: despliegue_fija
bounded_context: planta_interna
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
participants:
  - Gestor Integratel (TDP)
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - ROBOTOC / GETEC / SAP ERP
  - Firmantes Digitales (Jefe EECC, Supervisor Integratel, Jefe TDP, Gerente TDP)
child_stories:
  - "HU-FIJ-093"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-019
  - RN-FIJ-020
subflows:
  - "bandeja_cotizacion_pin.md"
  - "bandeja_aprobacion_interna_pin.md"
  - "bandeja_validacion_pin.md"
  - "bandeja_po_rechazadas_pin.md"
  - "bandeja_ptr_interna_pendiente_pin.md"
  - "cotizacion_pin_sisego.md"
---

# Flujo Oficial de Gestión de Obras de Planta Interna (PIN)

> **Identificador del Flujo:** `FLUJO-FIJ-PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE PLANTA INTERNA (Versión 1.0 / 2.0)`  
> **Estado de Validación:** `APROBADO` (Validado y consensuado formalmente por el Analista Funcional)  
> **Historias Vinculadas:** `HU-FIJ-093` (Detalle de Itemplan Planta Interna)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar de forma integral y estandarizada el ciclo de vida operacional, económico y documental de las obras de **Planta Interna (PIN)** en centrales telefónicas, salas de datos, MDFs y racks.

A diferencia de Planta Externa, este flujo opera bajo la directiva de optimización de procesos **`RN-FIJ-011` (Flujo Directo de Planta Interna)**: no requiere tramitación de licencias municipales ni afectación de vía pública. El flujo transiciona directamente desde la atención de la Orden de Compra (OC) en SAP ERP a la ejecución física en sala y posterior liquidación.

El ciclo de vida del Itemplan transita rigurosamente por la siguiente máquina de estados:
$$\text{PRE-DISEÑO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN OBRA} \longrightarrow \text{PRE-LIQUIDADO} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización RPA / ROBOTOC**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Etapa | Gestor Integratel | EECC Contratista | HubLean Core | ROBOTOC / GETEC | Firmantes Digitales |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **9.1 Registro de Obra PIN** | **A / R** | I | **R** (Genera Itemplan PRE-DISEÑO) | I | I |
| **9.2 Cotización de la Obra** | I | **A / R** | **R** (Transiciona a DISEÑO) | I | I |
| **9.3 Validación de Cotización** | **A / R** | C | **R** (Registra decisión) | I | I |
| **9.4 Generación Solicitud Creación OC** | I | I | **A / R** (Crea Solicitud PENDIENTE) | I | I |
| **9.5 Atención de Solicitud Creación OC** | I | I | **R** (Transiciona a EN OBRA) | **A / R** (SAP / Atención Masiva) | I |
| **9.6 Liquidación de Obra (Manual + Gestión)**| I | **A / R** | **R** (Transiciona a PRE-LIQUIDADO) | I | I |
| **9.7 Validación de la Obra** | **A / R** | C | **R** (Transiciona a TERMINADO) | I | I |
| **9.8 Solicitud Edición OC** | I | I | **A / R** (Evalúa diferencias) | I | I |
| **9.9 Solicitud Certificación OC** | I | I | **A / R** (Crea EN ESPERA DE ACTA) | I | I |
| **9.10 Atención de Solicitud Edición OC** | I | I | **R** (Actualiza a ATENDIDO) | **A / R** (SAP / Atención Masiva) | I |
| **9.11a Circuito de Firmas Digitales** | C | C | **R** (Valida orden jerárquico) | I | **A / R** (4 Niveles) |
| **9.11b Atención de Solicitud Certificación** | I | I | **R** (Transiciona a CERTIFICADO) | **A / R** (Asigna Cód. Certificación) | I |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Negocio End-to-End (Flowchart Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_pin(["🟢 Inicio: Registro de Obra PIN"])
        act_reg_pin["📋 9.1 Registro de Obra Pin<br>• Central, Zonal, EECC<br>• Lugar, Nombre Plan, Fechas"]
        act_val_cot["📋 9.3 Validación de Cotización<br>(Bandeja Aprobación - PIN)"]
        gw_val_cot{"❓ ¿Aprobar Cotización?"}
        act_val_obra["📋 9.7 Validación de Obra<br>(Bandeja Validación PIN)<br>• Descarga de Evidencias"]
        gw_val_obra{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 9.2 Cotización de la Obra<br>(Bandeja Cotización PIN → Detalle Itemplan)<br>• Carga Actividades MO y Materiales"]
        act_ejec_pin["📋 Ejecución Física en Central / Sala de Datos"]
        act_liq_manual["📋 9.6a Liquidación Manual PO MO<br>(Detalle Itemplan → 'Liquidar PO MO')"]
        act_liq_gestion["📋 9.6b Liquidación en Gestión<br>• Esfera 'Pre Liquidado' → Botón 'Porcentaje' (100%)<br>• Carga Evidencias: Reflectometría y Perfil PDF"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_prediseno["🏷️ Estado Itemplan: PRE-DISEÑO<br>(Genera Código Itemplan ej: 26-6993469121)"]
        st_diseno["🏷️ Estado Itemplan: DISEÑO"]
        act_gen_sol_oc["📋 9.4 Generación Solicitud CREACIÓN OC<br>(Código ej: 2026-06-02159 | Estado: PENDIENTE)"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        st_pre_liq["🏷️ Estado Itemplan: PRE-LIQUIDADO"]
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_dif{"❓ 9.8 ¿Monto Creación OC<br>≠ Monto Liquidación?"}
        act_sol_edicion["📋 9.8 Solicitud EDICIÓN OC<br>(Estado: PENDIENTE)"]
        act_sol_cert["📋 9.9 Solicitud CERTIFICACIÓN OC<br>(Estado: EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas Digitales OK<br>y Edición OC Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / GETEC / SAP ERP"]
        act_rpa_crear_oc["📋 9.5 Creación y Atención de OC en SAP<br>• Descarga Reporte CAPEX/OPEX<br>• Atención Masiva: Cesta, OC y Monto SAP<br>(Solicitud pasa a ATENDIDO)"]
        act_rpa_edit_oc["📋 9.10 Atención de Edición OC en SAP<br>• Actualización de OC en SAP<br>• Atención Masiva: OC y Monto SAP<br>(Solicitud pasa a ATENDIDO)"]
        act_rpa_cert_oc["📋 9.11b Asignación Cód. Certificación en SAP<br>• Registro en SAP<br>• Atención Masiva: Código Certificación<br>(Solicitud pasa a ATENDIDO)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 9.11a Circuito Secuencial de Firmas Digitales:<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    start_pin --> act_reg_pin
    act_reg_pin --> st_prediseno
    st_prediseno --> act_cotizar
    act_cotizar --> st_diseno

    st_diseno --> act_val_cot
    act_val_cot --> gw_val_cot

    gw_val_cot -->|"Rechazar"| act_cotizar
    gw_val_cot -->|"Validar"| act_gen_sol_oc

    act_gen_sol_oc --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_pin
    act_ejec_pin --> act_liq_manual
    act_liq_manual --> act_liq_gestion
    act_liq_gestion --> st_pre_liq

    st_pre_liq --> act_val_obra
    act_val_obra --> gw_val_obra

    gw_val_obra -->|"Rechazar"| st_en_obra
    gw_val_obra -->|"Terminar obra"| st_terminado

    st_terminado --> gw_check_dif
    st_terminado --> act_sol_cert

    gw_check_dif -->|"SI (Hay diferencia)"| act_sol_edicion
    gw_check_dif -->|"NO (Sin diferencia)"| gw_sync_cert

    act_sol_edicion --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_rpa_cert_oc
    act_rpa_cert_oc --> st_certificado
    st_certificado --> end_pin(["🔴 Fin: Obra PIN Certificada"])
```

---

### 2.2 Diagrama de Secuencia de Interacción E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Consola UI (HubLean)
    participant Core as HubLean Core Service
    participant RPA as ROBOTOC / GETEC
    participant SAP as SAP ERP
    actor Firm as Firmantes Digitales

    Note over Gestor,Core: 9.1 Registro de Obra PIN
    Gestor->>UI: 1. Ingresa a "Registro Obra Pin" y completa formulario
    UI->>Core: 2. POST /api/v1/obras/pin (datos + sustento)
    Core->>Core: 3. Valida datos y genera Itemplan (ej. 26-6993469121) en estado PRE-DISEÑO
    Core-->>UI: 4. Retorna confirmación con código Itemplan

    Note over EECC,Core: 9.2 Cotización de la Obra
    EECC->>UI: 5. Ingresa a "Bandeja Cotización PIN" -> "Detalle Itemplan"
    EECC->>UI: 6. Sube actividades y partidas (Mano de Obra / Materiales)
    UI->>Core: 7. POST /api/v1/cotizaciones/pin (partidas)
    Core->>Core: 8. Guarda cotización y actualiza Itemplan a estado DISEÑO
    Core-->>UI: 9. Confirma cotización registrada

    Note over Gestor,Core: 9.3 Validación de Cotización & 9.4 Solicitud Creación OC
    Gestor->>UI: 10. Consulta Itemplan en "Bandeja Aprobación - PIN"
    Gestor->>UI: 11. Valida montos de cotización
    UI->>Core: 12. PUT /api/v1/cotizaciones/pin/aprobar
    Core->>Core: 13. Genera Solicitud CREACIÓN OC (ej. 2026-06-02159) en estado PENDIENTE
    Core-->>UI: 14. Confirma validación y solicitud generada (Itemplan en DISEÑO)

    Note over RPA,Core: 9.5 Atención de Solicitud Orden de Compra
    RPA->>UI: 15. Descarga "Reporte de Órdenes de Compra CAPEX/OPEX"
    RPA->>SAP: 16. Gestiona creación de OC y Cesta en SAP
    SAP-->>RPA: 17. Retorna Cesta y Nro OC SAP
    RPA->>UI: 18. Carga archivo en "Atención Masiva de OC Capex/Opex" (Solicitud, Cesta, OC, Monto SAP)
    UI->>Core: 19. POST /api/v1/oc/atencion-masiva
    Core->>Core: 20. Solicitud Creación OC pasa a ATENDIDO -> Itemplan transiciona a EN OBRA
    Core-->>UI: 21. Notifica estado actualizado

    Note over EECC,Core: 9.6 Liquidación de la Obra (Pasos a y b)
    EECC->>UI: 22. Paso a: "Detalle Itemplan" -> "Liquidar PO MO" (edita partidas/cantidades)
    EECC->>UI: 23. Paso b: "Gestión" -> Esfera "Pre Liquidado" -> "Porcentaje" (100%) + PDFs (Reflectometría y Perfil)
    UI->>Core: 24. POST /api/v1/liquidaciones/pin (metrados + PDFs)
    Core->>Core: 25. Valida 100% y archivos -> Itemplan transiciona a PRE-LIQUIDADO
    Core-->>UI: 26. Notifica liquidación exitosa

    Note over Gestor,Core: 9.7 Validación de Obra & 9.8-9.9 Generación Solicitudes OC
    Gestor->>UI: 27. Ingresa a "Bandeja Validación PIN", descarga evidencias PDF
    Gestor->>UI: 28. Clic en "Terminar obra" (Aprueba liquidación)
    UI->>Core: 29. PUT /api/v1/obras/pin/terminar
    Core->>Core: 30. Itemplan pasa a TERMINADO
    alt ¿Monto Creación OC != Monto Liquidación Final? (9.8)
        Core->>Core: 31. Genera Solicitud EDICIÓN OC en estado PENDIENTE
    end
    Core->>Core: 32. Genera Solicitud CERTIFICACIÓN OC en estado EN ESPERA DE ACTA (9.9)
    Core-->>UI: 33. Confirma terminación y solicitudes generadas

    opt Si se generó Solicitud Edición OC (9.10)
        Note over RPA,Core: 9.10 Atención de Solicitud Edición OC
        RPA->>UI: 34. Descarga Reporte CAPEX/OPEX (Pendientes Edición)
        RPA->>SAP: 35. Actualiza montos de OC en SAP
        RPA->>UI: 36. Carga archivo en "Atención Masiva" (Solicitud, OC, Monto SAP)
        UI->>Core: 37. POST /api/v1/oc/atencion-masiva-edicion
        Core->>Core: 38. Solicitud Edición OC pasa a ATENDIDO
    end

    Note over Firm,Core: 9.11a Circuito de Firmas Digitales
    Firm->>UI: 39. Firman en orden estricto: Jefe EECC -> Supervisor -> Jefe TDP -> Gerente TDP
    UI->>Core: 40. POST /api/v1/certificaciones/firmar (nivel)
    Core->>Core: 41. Con 4 firmas completadas y Edición atendida -> Solicitud Certificación pasa a PENDIENTE
    Core->>Core: 42. Itemplan transiciona a EN CERTIFICACIÓN

    Note over RPA,Core: 9.11b Asignación Código de Certificación
    RPA->>SAP: 43. Registra certificación contable en SAP
    SAP-->>RPA: 44. Emite Código de Certificación SAP
    RPA->>UI: 45. Carga archivo en "Atención Masiva" (Solicitud, Cód. Certificación)
    UI->>Core: 46. POST /api/v1/certificaciones/atender
    Core->>Core: 47. Solicitud Certificación pasa a ATENDIDO -> Itemplan transiciona a CERTIFICADO
    Core-->>UI: 48. Confirma cierre total de la obra PIN
```

---

## 3. Procedimiento Detallado por Etapas (Secciones 9.1 a 9.11)

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Planta Interna y dar apertura a su seguimiento integral.
* **Entradas:** Proyecto, subproyecto, central y EECC.
* **Actividades:** Registrar datos en el formulario del módulo, adjuntar documentos técnicos y guardar.
* **Salidas:** Código Itemplan creado (ejemplo: `26-6993469121`).
* **Estado Resultante del Itemplan:** `PRE-DISEÑO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel. Este Itemplan sirve para dar seguimiento unívoco a la obra en sus diferentes estados y etapas operativas.
  Para el registro de obras de Planta Interna es necesario que el gestor (Integratel) ingrese al módulo **“Registro Obra Pin”**. Dentro se tendrá que completar un formulario con los siguientes campos:

  | Campo de Entrada | Tipo de Control UI | Obligatoriedad | Regla / Origen de Datos |
  | :--- | :--- | :---: | :--- |
  | **PROYECTO** | Menú desplegable | Obligatorio | Catálogo maestro de proyectos de red fija. |
  | **SUBPROYECTO** | Menú desplegable | Obligatorio | Filtrado dinámico dependiente del Proyecto seleccionado. |
  | **CENTRAL** | Menú desplegable | Obligatorio | Catálogo maestro de centrales telefónicas / salas de datos. |
  | **ZONAL** | Campo automático / Solo lectura | Obligatorio | Toma automáticamente el valor del MDF / Central seleccionada. |
  | **EMPRESA COLABORADORA** | Menú desplegable | Obligatorio | Lista de contratistas autorizadas asociadas a la Central/MDF. |
  | **LUGAR** | Texto libre | Obligatorio | Denominación física o ambiente dentro de la central / edificio. |
  | **NOMBRE DEL PLAN** | Texto libre | Obligatorio | Concatena automáticamente el valor ingresado en el campo “Lugar”. |
  | **FECHA DE INICIO** | Selector de fecha | Obligatorio | Fecha estimada de inicio de actividades. |
  | **FECHA PREV. EJECUCIÓN** | Selector de fecha | Obligatorio | Fecha límite programada según SLA del subproyecto. |
  | **ITEMPLAN PLANTA EXTERNA**| Texto libre | Opcional | Código de Itemplan de Planta Externa referencial asociado. |
  | **CARGAR ARCHIVO** | Carga de archivo | Opcional | Expediente técnico o documento con la necesidad técnica inicial. |

  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. El sistema valida las reglas de duplicidad (`RN-FIJ-001`), genera el código alfanumérico único de 10 dígitos (ejemplo `26-6993469121`) y establece el estado inicial del Itemplan en **`PRE-DISEÑO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener la propuesta económica y técnica detallada por parte de la contratista.
* **Entradas:** Itemplan generado en estado `PRE-DISEÑO`.
* **Actividades:** La EECC consulta el Itemplan, registra partidas y envía la cotización económica.
* **Salidas:** Cotización registrada con desglose de actividades.
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Subflujo Vinculado:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md)
* **Detalle Operativo:**
  Una vez generado el Itemplan, la empresa colaboradora asignada debe cotizar la obra. Para ello:
  1. La EECC debe dirigirse al módulo **“Bandeja Cotización PIN”** ([bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md)).
  2. Consulta el Itemplan asignado y hace clic sobre él para abrir la consola del **“Detalle Itemplan”**.
  3. Dentro del módulo se cargan y registran las actividades y partidas requeridas (estas incluyen mano de obra y, en los casos configurados por el subproyecto, partidas de materiales).
  4. Una vez que la EECC guarda y remite la información, el Itemplan transiciona automáticamente al estado **`DISEÑO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar técnicamente y económicamente la propuesta ingresada por la EECC.
* **Entradas:** Cotización registrada en estado `DISEÑO`.
* **Actividades:** El gestor revisa las partidas y montos; decide Validar o Rechazar la propuesta.
* **Salidas:** Resultado de la evaluación (Aprobación o Devolución).
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Subflujo Vinculado:** [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md)
* **Detalle Operativo:**
  Una vez que la empresa colaboradora presentó la cotización, el gestor de Integratel debe ingresar al módulo **“Bandeja Aprobación - PIN”** ([bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md)), donde consultará el Itemplan para realizar la validación respectiva.
  El gestor tiene la responsabilidad de auditar los montos y cantidades de partidas para decidir:
  * **Valida:** Aprueba la cotización, permitiendo la continuidad del flujo de obra y disparando de inmediato la generación de la solicitud de creación de orden de compra.
  * **Rechaza:** Devuelve el Itemplan a la **“Bandeja Cotización PIN”** de la empresa colaboradora para su corrección o ajuste de partidas.

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar la emisión formal de la Orden de Compra (OC) en el sistema ERP.
* **Entradas:** Cotización aprobada desde la Bandeja de Aprobación.
* **Actividades:** HubLean genera de forma automática el registro y código de solicitud de OC.
* **Salidas:** Solicitud de Creación OC en estado `PENDIENTE` (ejemplo: `2026-06-02159`).
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Detalle Operativo:**
  Cuando el gestor valida una cotización desde la “Bandeja Aprobación - PIN”, el sistema (HubLean) genera automáticamente un código de solicitud de **CREACIÓN OC** bajo nomenclatura cronológica estándar (ejemplo: `2026-06-02159`).
  Este código de solicitud queda en estado **`PENDIENTE`** y sirve para que el robot de automatización (**ROBOTOC**) o el usuario del equipo de Gestión Económica (**GETEC**) gestione la creación de la orden de compra y su imputación presupuestal en SAP ERP.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear la Orden de Compra en SAP ERP y habilitar el inicio de la ejecución física de la obra.
* **Entradas:** Solicitud de Creación OC en estado `PENDIENTE`.
* **Actividades:** GETEC o ROBOTOC crea la OC en SAP y registra la atención masiva en HubLean.
* **Salidas:** Orden de Compra SAP generada, Cesta asignada y solicitud atendida.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  1. El proceso inicia cuando ROBOTOC o GETEC ingresa a HubLean y descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”**, filtrando los casos pendientes de creación de OC.
  2. Con esta información, se ingresa a SAP ERP para crear y liberar la Orden de Compra y Cesta correspondiente.
  3. Una vez creadas las órdenes de compra en SAP, ROBOTOC o GETEC ingresa a HubLean, accede a la opción de **“Atención Masiva de OC Capex/Opex”** y carga un archivo estructurado con el detalle de la transacción:
     $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  4. El sistema procesa el archivo: la solicitud de creación de OC cambia su estado a **`ATENDIDO`**.
  5. Con la atención de la solicitud consumada, el Itemplan transiciona automáticamente al estado **`EN OBRA`**, habilitando a la EECC para iniciar los trabajos en campo.

---

### 9.6 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final de actividades y adjuntar el sustento técnico de calidad.
* **Entradas:** Trabajos físicos ejecutados en la central / sala de datos.
* **Actividades:** Liquidar las POs de mano de obra y cargar los expedientes de evidencias obligatorias.
* **Salidas:** Obra liquidada con metrados cerrados y evidencias PDF validadas.
* **Estado Resultante del Itemplan:** `PRE-LIQUIDADO`
* **Detalle Operativo (Proceso en 2 pasos secuenciales):**
  
  #### a) Liquidación de PO's manual
  En esta sección la empresa colaboradora debe entrar a la consola de **“Detalle Itemplan”**, abrir el detalle de las PO's de mano de obra y hacer clic sobre el botón **“Liquidar PO MO”**.
  En esta vista, la EECC edita la cantidad real ejecutada de las partidas y/o liquida la PO de mano de obra correspondiente.

  #### b) Liquidación (Gestión)
  En esta sección la empresa colaboradora debe ingresar al módulo de **“Gestión”**, posicionarse en la esfera interactiva de **“Pre Liquidado”** y presionar el botón **“Porcentaje”**:
  - Se debe declarar y colocar las PO's de mano de obra trabajadas al **100%**.
  - Se debe cargar obligatoriamente las evidencias técnicas en formato PDF:
    1. **PRUEBAS REFLECTOMÉTRICAS (PDF)**
    2. **PERFIL (PDF)**
  - Por último, se debe hacer clic sobre el botón **“Liquidar”** para confirmar el cierre de obra.

  Al procesar la transacción, el Itemplan pasa inmediatamente al estado **`PRE-LIQUIDADO`**.

---

### 9.7 Validación de la Obra
* **Objetivo:** Validar la conformidad técnica, documental y económica de la liquidación de obra.
* **Entradas:** Montos liquidados y evidencias documentales/fotográficas cargadas.
* **Actividades:** El gestor de Integratel revisa la liquidación y decide Aprobar o Rechazar.
* **Salidas:** Obra validada para terminación o devuelta a campo.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza)
* **Subflujo Vinculado:** [bandeja_validacion_pin.md](bandeja_validacion_pin.md)
* **Detalle Operativo:**
  El gestor de Integratel debe ingresar a la **“Bandeja Validación PIN”** ([bandeja_validacion_pin.md](bandeja_validacion_pin.md)), consultar el Itemplan y descargar las evidencias desde el botón **“Evidencia”** para auditar su calidad técnica conforme a `RN-FIJ-019`:
  * **Aprobar (“Terminar obra”):** El gestor aprueba la liquidación. El Itemplan pasa inmediatamente al estado **`TERMINADO`**, continuando el flujo y habilitando la generación automática de las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.
  * **Rechazar (“Rechazar”):** El gestor rechaza la liquidación por inconsistencias técnicas o montos erróneos. El sistema devuelve el Itemplan al estado **`EN OBRA`**, obligando a la empresa colaboradora a rectificar los metrados y liquidar nuevamente.

---

### 9.8 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar y ajustar diferencias económicas entre el monto inicial aprobado y el liquidado.
* **Entradas:** Obra validada en estado `TERMINADO`, monto de Creación OC y monto de liquidación final.
* **Actividades:** El motor de reglas compara los importes y evalúa si existe discrepancia presupuestal.
* **Salidas:** Solicitud de Edición OC generada en estado `PENDIENTE` (o ninguna, si montos coinciden).
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema evalúa de forma automática la relación de montos:
  $$\Delta_{\text{monto}} = |\text{Monto Liquidación Final} - \text{Monto Creación OC}|$$
  - Si $\Delta_{\text{monto}} > 0$: El sistema genera automáticamente una solicitud de orden de compra de tipo **EDICIÓN OC** en estado **`PENDIENTE`**.
  - Si $\Delta_{\text{monto}} = 0$: En caso no haya diferencia de montos, la solicitud de **EDICIÓN OC no se genera**, permitiendo avanzar directamente al cierre de certificación.

---

### 9.9 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente el proceso de certificación contable y suscripción de actas.
* **Entradas:** Obra validada en estado `TERMINADO`.
* **Actividades:** Generación desatendida de la solicitud de certificación en HubLean.
* **Salidas:** Solicitud de Certificación OC creada en estado `EN ESPERA DE ACTA`.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  De forma automática e inmediata a la validación de la obra (“Terminar obra”), el sistema genera una solicitud de orden de compra de tipo **CERTIFICACIÓN OC** en estado **`EN ESPERA DE ACTA`**.
  Esta solicitud gobernará el circuito de firmas digitales y cambiará de estado dependiendo de si se atiende primero el acta de certificación, la edición de OC o ambos requisitos en simultáneo.

---

### 9.10 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el importe de la Orden de Compra en SAP ERP para reflejar el monto final liquidado.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** ROBOTOC o GETEC actualiza SAP y registra la atención masiva en HubLean.
* **Salidas:** OC actualizada en SAP y solicitud de edición en estado `ATENDIDO`.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  1. El proceso inicia cuando ROBOTOC o GETEC descarga el “Reporte de Órdenes de Compra CAPEX/OPEX” de HubLean y filtra los casos pendientes de edición de OC.
  2. En SAP ERP se procede a ajustar el valor monetario de la orden de compra.
  3. Una vez atendida la edición en SAP, ROBOTOC o GETEC ingresa a HubLean, opción **“Atención Masiva de OC Capex/Opex”**, y carga un archivo con el formato:
     $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  4. La solicitud de edición OC cambia su estado a **`ATENDIDO`**.

---

### 9.11 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Certificar la obra contablemente, registrar el acta suscrita y cerrar el expediente de la obra.
* **Entradas:** Solicitud de Certificación OC y firmas digitales de los responsables.
* **Actividades:** Proceso de firma digital en 4 niveles y posterior registro de certificación por GETEC.
* **Salidas:** Acta con firmas electrónicas completas, código de certificación registrado y expediente cerrado.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo (Fase a y Fase b):**

  #### a) Firma Digital
  Una vez generada la solicitud de certificación de OC, el primer requisito es completar el proceso de firmas digitales. Para ello, cada uno de los responsables configurados inicialmente para el subproyecto debe validar el expediente en la **“Bandeja de Firmas Digitales”** respetando estrictamente el orden jerárquico establecido en **`RN-FIJ-020`**:
  $$\text{1. Jefe EECC} \prec \text{2. Supervisor Integratel} \prec \text{3. Jefe TDP} \prec \text{4. Gerente TDP}$$

  Una vez que todos los usuarios responsables hayan suscrito electrónicamente el acta, la solicitud de certificación evalúa la condición de edición:
  * **Pasa a `PENDIENTE DE EDICIÓN`:** Si la obra requirió solicitud de Edición OC y esta aún no ha sido atendida en SAP por ROBOTOC/GETEC.
  * **Pasa a `PENDIENTE`:** Si la solicitud de edición ya fue atendida en SAP o si la obra no requirió edición presupuestal.
  
  **Transición de Estado del Itemplan:** En el momento exacto en que la Solicitud de Certificación pasa al estado `PENDIENTE`, el Itemplan cambia automáticamente su estado a **`EN CERTIFICACIÓN`**.

  #### b) Asignación del código / número de certificación
  Una vez que la solicitud de certificación se encuentra en estado **`PENDIENTE`** (con firmas digitales completas y edición de OC debidamente atendida):
  1. GETEC o ROBOTOC procesa la certificación contable en SAP ERP y obtiene el número/código de certificación oficial.
  2. Ingresa a HubLean en la opción de **“Atención Masiva de OC Capex/Opex”** y carga un archivo estructurado con el detalle:
     $$\text{[cód. Solicitud – código de certificación]}$$
  3. La solicitud de certificación de OC cambia su estado a **`ATENDIDO`**.
  4. Con esta última acción, el estado del Itemplan transiciona finalmente a **`CERTIFICADO`**, culminando formal y exitosamente el ciclo de vida de la obra PIN.

---

## 4. Matriz de Estados y Transiciones

### 4.1 Máquina de Estados del Itemplan

| # | Estado Origen | Evento Disparador | Estado Destino | Actor Responsable | Condición / Detalle de Transición |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Ninguno)* | Gestor guarda formulario en "Registro Obra Pin" | `PRE-DISEÑO` | Gestor Integratel | Genera código Itemplan (ej. `26-6993469121`). |
| **2** | `PRE-DISEÑO` | EECC carga partidas en "Bandeja Cotización PIN" | `DISEÑO` | Contratista EECC | Registro de mano de obra y materiales. |
| **3** | `DISEÑO` | Gestor rechaza cotización en "Bandeja Aprobación" | `DISEÑO` | Gestor Integratel | Retorna Itemplan a bandeja cotización de EECC. |
| **4** | `DISEÑO` | Gestor aprueba cotización | `DISEÑO` | HubLean Core | Genera Solicitud Creación OC en estado `PENDIENTE`. |
| **5** | `DISEÑO` | ROBOTOC/GETEC atiende Creación de OC en SAP | `EN OBRA` | ROBOTOC / GETEC | Carga masiva con Cesta, OC y Monto SAP. |
| **6** | `EN OBRA` | EECC liquida POs MO y reporta 100% con evidencias | `PRE-LIQUIDADO` | Contratista EECC | Carga obligatoria de Reflectometría y Perfil PDF. |
| **7** | `PRE-LIQUIDADO` | Gestor rechaza liquidación en "Bandeja Validación" | `EN OBRA` | Gestor Integratel | EECC debe volver a liquidar en campo. |
| **8** | `PRE-LIQUIDADO` | Gestor presiona "Terminar obra" | `TERMINADO` | Gestor Integratel | Dispara solicitudes de Edición OC y Certificación OC. |
| **9** | `TERMINADO` | 4 Firmas Digitales suscritas y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Solicitud de Certificación pasa a estado `PENDIENTE`. |
| **10**| `EN CERTIFICACIÓN`| GETEC carga Código de Certificación SAP | `CERTIFICADO` | GETEC / SAP | Cierre total y definitivo de la obra PIN. |

---

### 4.2 Ciclo de Vida de las Solicitudes de Orden de Compra (SOC)

```text
[Solicitud CREACIÓN OC]
PENDIENTE ──────────────> ATENDIDO (Vía Atención Masiva SAP: Cesta + OC + Monto)
                           │
                           └──> Transiciona Itemplan de DISEÑO a EN OBRA

[Solicitud EDICIÓN OC] (Solo si Monto Creación OC != Monto Liquidación)
PENDIENTE ──────────────> ATENDIDO (Vía Atención Masiva SAP: OC + Monto SAP)
                           │
                           └──> Habilita pase de Certificación a PENDIENTE

[Solicitud CERTIFICACIÓN OC]
EN ESPERA DE ACTA ────> PENDIENTE DE EDICIÓN (Si tiene 4 firmas pero Edición está pendiente)
         │
         └─────────────> PENDIENTE (Con 4 firmas OK y Edición ATENDIDO)
                            │
                            ├──> Transiciona Itemplan de TERMINADO a EN CERTIFICACIÓN
                            │
                            └──> ATENDIDO (Vía Carga de Código de Certificación SAP)
                                   │
                                   └──> Transiciona Itemplan a CERTIFICADO
```

---

## 5. Puntos de Integración Asíncrona y Sistemas Externos

1. **SAP ERP:**
   - Creación de Órdenes de Compra y Cestas presupuestales (flujo Creación OC).
   - Actualización de importes por variaciones en partidas de mano de obra (flujo Edición OC).
   - Emisión y registro contable de Actas de Certificación (flujo Certificación OC).
2. **ROBOTOC / RPA HubLean:**
   - Descarga desatendida del Reporte de Órdenes de Compra CAPEX/OPEX.
   - Procesamiento de archivos de carga masiva en módulo `Atención Masiva de OC Capex/Opex`.
3. **Site Inventory / Catastro de Red:**
   - Validación y consulta de centrales telefónicas, salas de datos y MDF.
   - Asignación de zonales y contratistas autorizadas asociadas a la infraestructura.
4. **AWS MSK (FastData Events):**
   - Publicación de eventos de dominio en el bus corporativo:
     - `fija.pin.registrado`: Notifica la creación del Itemplan en `PRE-DISEÑO`.
     - `fija.pin.cotizado`: Notifica la recepción de partidas en `DISEÑO`.
     - `fija.pin.oc_atendida`: Habilita ejecución en campo y transiciona a `EN OBRA`.
     - `fija.pin.preliquidado`: Notifica metrados y PDFs cargados para auditoría.
     - `fija.pin.terminado`: Dispara generación de solicitudes de edición y certificación.
     - `fija.pin.firmas_completadas`: Notifica suscripción de 4 niveles jerárquicos.
     - `fija.pin.certificado`: Notifica cierre y liquidación contable final.

---

## 6. Reglas de Negocio Vinculadas (`RN-XXX`)

Las transiciones y compuertas operativas de este flujo están estrictamente gobernadas por las siguientes reglas de negocio del catálogo oficial:

* **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Transición Atómica de Estados. Bloquea saltos de estado no autorizados en el Itemplan.
* **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Auditoría y Trazabilidad Transaccional. Registro en bitácora de cada aprobación, rechazo y carga masiva.
* **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Integridad y Validación de Alta de Itemplan. Gobernanza de campos obligatorios en el formulario de alta.
* **[`RN-FIJ-011`](../../../../../01_glosario/reglas_negocio/fija.md):** Flujo Directo de Planta Interna (PIN). Exime a las obras PIN de tramitar licencias municipales y transiciona directamente a campo tras atención de OC.
* **[`RN-FIJ-019`](../../../../../01_glosario/reglas_negocio/fija.md):** Control Obligatorio para Liquidar Obra. Valida metrados, evidencias técnicas (Reflectometría y Perfil PDF) y consistencia económica previo a pasar a `TERMINADO`.
* **[`RN-FIJ-020`](../../../../../01_glosario/reglas_negocio/fija.md):** Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación. Orden secuencial estricto de 4 niveles (`Jefe EECC` $\prec$ `Supervisor Integratel` $\prec$ `Jefe TDP` $\prec$ `Gerente TDP`).

---

## 7. Subflujos y Bandejas de Gestión Operativa (Mapeo Local)

Las distintas etapas de este macro-flujo se operan a través de las siguientes bandejas y pantallas especializadas del submódulo `planta_interna`:

| Subflujo / Bandeja | Identificador de Flujo | Hito Relacionado | Descripción Funcional |
| :--- | :--- | :---: | :--- |
| [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md) | `FL-FIJ-RT-BANDEJACOTIZACION` | 9.2 Cotización de la Obra | Bandeja donde la EECC visualiza Itemplans en `PRE-DISEÑO` y registra partidas MO/Materiales. |
| [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md) | `FL-FIJ-RT-APROBINTERNA` | 9.3 Validación de Cotización | Bandeja donde el Gestor Integratel evalúa la cotización técnica-económica y decide Validar o Rechazar. |
| [bandeja_validacion_pin.md](bandeja_validacion_pin.md) | `FL-FIJ-RT-BANDEJAVALIDACION` | 9.7 Validación de la Obra | Bandeja de auditoría de liquidación donde el Gestor descarga evidencias PDF y aprueba ("Terminar obra"). |
| [bandeja_po_rechazadas_pin.md](bandeja_po_rechazadas_pin.md) | `FL-FIJ-RT-BANDEJARECHAZADOS` | Gestión de Incidencias | Monitoreo y corrección de órdenes de compra y partidas de mano de obra rechazadas. |
| [bandeja_ptr_interna_pendiente_pin.md](bandeja_ptr_interna_pendiente_pin.md) | `FL-FIJ-RT-BANDPENDIENTES` | Seguimiento de Expedientes | Control y gestión de expedientes técnicos y peticiones de trabajo pendientes en Planta Interna. |
