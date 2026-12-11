---
flow_id: FLUJO-FIJ-EDIFICIOS
name: Flujo Oficial de Gestión de Obras de Cableado de Edificios / Crecimiento Vertical (CV)
domain: fija
bounded_context: crecimiento_vertical
application: Plan Obra 2.0 / HubLean
version: 2.1.0
status: APROBADO
participants:
  - Gestor Integratel (TDP)
  - EECC (Empresa Colaboradora)
  - HubLean / Plan Obra 2.0 (Sistema Orquestador)
  - ROBOTOC / ROBOTSAP / SAP ERP (Automatización Core)
  - GETEC (Gestión Económica TDP)
  - Firmantes Digitales (Jefe EECC, Supervisor TDP, Jefe TDP, Gerente TDP)
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-016
  - RN-FIJ-019
  - RN-FIJ-020
---

# Flujo Oficial de Gestión de Obras de Cableado de Edificios / Crecimiento Vertical (CV)

> **Identificador del Flujo:** `FLUJO-FIJ-EDIFICIOS` (Alias Legacy: `FL-FIJ-RT-CABLEADO_EDIFICIOS`)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `crecimiento_vertical`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta Asociada:** `/cableadoedificios`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE CABLEADO EDIFICIOS / CRECIMIENTO VERTICAL (Versión 2.1)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar el ciclo de vida operacional, transaccional y contable de las obras de **Cableado de Edificios**, denominado operativamente **Crecimiento Vertical (CV)** en Plan de Obra 2.0 / HubLean. Este proceso abarca el despliegue de infraestructura de fibra óptica y montantes en edificios residenciales/comerciales y condominios multifamiliares (MDU).

El proceso de Crecimiento Vertical comprende **dos flujos operacionales oficiales**:
1. **Flujo Regular de Crecimiento Vertical / Cableado de Edificios:** Flujo estándar que gobierna la secuencia real de estados del Itemplan en base de datos:
   $$\text{PRE-REGISTRO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN LICENCIA} \longrightarrow \text{EN APROBACIÓN} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$
2. **Flujo para el Pago de Cotización:** Flujo compensatorio disparado cuando la cotización del flujo regular es rechazada (quedando el Itemplan original en estado `CANCELADO`). Permite generar un nuevo Itemplan en `PRE-REGISTRO` imputando el código rechazado, crear una `PO COTIZACIÓN` y tramitar la OC vía ROBOTOC/GETEC. Al atenderse la OC en SAP, el Itemplan viaja **directamente a `TERMINADO`**, habilitando la carga del expediente de cotización, circuito de 4 firmas digitales y certificación contable por GETEC.

### 1.2 Alcance
Aplica a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización ROBOTOC / ROBOTSAP**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0** y **SAP ERP**.

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Flujo Regular de Crecimiento Vertical (CV) con Estados Reales de Itemplan

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_reg(["🟢 Inicio: Registro Masivo CV"])
        act_reg_masivo["📋 Carga de Formato Excel<br>Módulo 'Registro Itemplan Masivo CV'"]
        gw_val_cot{"❓ Decisión Gestor:<br>¿Validar Cotización?"}
        act_asig_grafo["📋 Asocia Grafo a PO Materiales<br>en 'Subproyecto-pep-grafo'"]
        act_val_obra["📋 Validación de Obra en 'Bandeja Validación'<br>(Descarga Expe_Termino y Revisa)"]
        gw_val_obra{"❓ ¿Aprobar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Módulo 'Registro Cotización Red':<br>Carga Partidas MO/MAT + Archivo Cotización"]
        act_ejec_diseno["📋 Ejecución de Diseño en 'Gestión de Obra':<br>Media 10001-3 / Baja DC-BAJA + Exp. .rar"]
        gw_check_lic{"❓ ¿Requiere Licencia?"}
        act_ejec_lic["📋 Esfera Licencia: Marca FUITT/Expediente,<br>Datos Entidad y Voucher Pago"]
        gw_check_mat{"❓ ¿Requiere Material?"}
        act_liquidar["📋 Liquidación de Obra (3 Pasos):<br>a. Liquidar PO MO manual<br>b. Pre Liquidado 100% + Reflectometría/Perfil<br>c. Valida 4 Puntos y Carga Expe_Termino"]
    end

    subgraph sub_hublean ["Actor: HubLean / Plan Obra 2.0"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO"]
        st_cancelado(["🔴 Estado Itemplan: CANCELADO<br>(Habilita Flujo Pago Cotización)"])
        act_gen_sol_oc["📋 Generación Solicitud CREACIÓN OC<br>(Ej: 2026-06-00432)"]
        st_diseno["🏷️ Estado Itemplan: DISEÑO"]
        act_gen_po_dis["📋 Genera PO Diseño Automática<br>(Estado Validado: Media o Baja)"]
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

    %% Relaciones Flujo Regular
    start_reg --> act_reg_masivo
    act_reg_masivo --> st_prereg
    st_prereg --> act_cotizar
    act_cotizar --> gw_val_cot

    gw_val_cot -->|"Aprueba"| act_gen_sol_oc
    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar

    act_gen_sol_oc --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_diseno

    st_diseno --> act_ejec_diseno
    act_ejec_diseno --> act_gen_po_dis
    act_gen_po_dis --> gw_check_lic

    gw_check_lic -->|"Sí Requiere"| st_licencia
    gw_check_lic -->|"No Requiere"| gw_check_mat

    st_licencia --> act_ejec_lic
    act_ejec_lic --> gw_check_mat

    gw_check_mat -->|"Sí Requiere"| st_en_aprob
    gw_check_mat -->|"No Requiere"| st_en_obra

    st_en_aprob --> act_asig_grafo
    act_asig_grafo --> act_rpa_vr
    act_rpa_vr --> st_en_obra

    st_en_obra --> act_liquidar
    act_liquidar --> st_terminado

    st_terminado --> act_val_obra
    act_val_obra --> gw_val_obra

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
    st_certificado --> end_reg(["🔴 Fin: Obra CV Certificada"])
```

---

### 2.2 Flujo para el Pago de Cotización (CV Rechazado)

```mermaid
flowchart TD
    subgraph sub_usuario_pago ["Actor: Usuario Gestor Integratel (TDP)"]
        start_pago(["🟢 Inicio: Formulario Pago Cotización"])
        act_input_rech["📋 Ingreso de Itemplan Rechazado en CV<br>(Itemplan en Estado CANCELADO)"]
        act_val_pago["📋 Bandeja Validación de Obras:<br>Valida Expediente de Término de Cotización"]
        gw_val_pago{"❓ ¿Aprobar Validación?"}
    end

    subgraph sub_eecc_pago ["Actor: Empresa Colaboradora (EECC)"]
        act_carga_exp_cot["📋 Gestión de Obra (Esfera Terminado):<br>Carga Expediente de Término de Cotización"]
    end

    subgraph sub_hublean_pago ["Actor: HubLean / Plan Obra 2.0"]
        st_prereg_pago["🏷️ Estado Itemplan: PRE-REGISTRO<br>(Genera Nuevo IP + PO COTIZACIÓN)"]
        act_sol_oc_pago["📋 Genera Solicitud CREACIÓN OC<br>(Por Monto de PO Cotización)"]
        st_term_pago["🏷️ Estado Itemplan: TERMINADO<br>(Transición Directa tras Atención OC)"]
        act_sol_edit_pago["📋 Solicitud EDICIÓN OC<br>(Si aplica ajuste MO)"]
        act_sol_cert_pago["📋 Solicitud CERTIFICACIÓN OC<br>(Estado EN ESPERA DE ACTA)"]
        gw_sync_pago{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_en_cert_pago["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_cert_pago["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa_pago ["Actor: ROBOTOC / ROBOTSAP / SAP ERP"]
        act_rpa_oc_pago["📋 ROBOTOC/GETEC: Crea OC en SAP<br>y Carga Atención Masiva"]
        act_rpa_edit_pago["📋 ROBOTOC/GETEC: Atiende Edición OC<br>(Si aplica)"]
    end

    subgraph sub_firmantes_pago ["Actor: Firmantes Digitales"]
        act_firmas_pago["📋 Bandeja Firmas Digitales:<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    subgraph sub_getec_pago ["Actor: GETEC (Gestión Económica TDP)"]
        act_getec_cert_pago["📋 Atención Masiva: Asigna Cód. Certificación SAP<br>(Solicitud pasa a ATENDIDO)"]
    end

    %% Conexiones Flujo Pago Cotización
    start_pago --> act_input_rech
    act_input_rech --> st_prereg_pago
    st_prereg_pago --> act_sol_oc_pago
    act_sol_oc_pago --> act_rpa_oc_pago
    act_rpa_oc_pago --> st_term_pago

    st_term_pago --> act_carga_exp_cot
    act_carga_exp_cot --> act_val_pago
    act_val_pago --> gw_val_pago

    gw_val_pago -->|"Aprobar"| act_sol_cert_pago
    gw_val_pago -->|"Aprobar (si difiere monto)"| act_sol_edit_pago
    gw_val_pago -->|"Rechazar"| act_carga_exp_cot

    act_sol_edit_pago --> act_rpa_edit_pago
    act_rpa_edit_pago --> gw_sync_pago

    act_sol_cert_pago --> act_firmas_pago
    act_firmas_pago --> gw_sync_pago

    gw_sync_pago -->|"Requisitos Cumplidos"| st_en_cert_pago
    st_en_cert_pago --> act_getec_cert_pago
    act_getec_cert_pago --> st_cert_pago
    st_cert_pago --> end_pago(["🔴 Fin: Pago Cotización Certificado"])
```

---

## 3. Procedimiento Detallado por Etapas (Flujo Regular)

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de Cableado de Edificios / Crecimiento Vertical.
* **Entradas:** Proyecto, subproyecto, coordenadas y sustento.
* **Actividades:** Registrar datos, adjuntar documentos y guardar.
* **Salidas:** Itemplan creado.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel (empresa asociada `TDP`), el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Cableado de Edificios es necesario que el gestor (Integratel) ingrese al módulo **“Registro Itemplan Masivo CV”**. Dentro tendrá que descargar un formato en Excel y completar los siguientes 18 datos obligatorios:
  - `SUBPROYECTO`
  - `LONGITUD`
  - `LATITUD`
  - `EEECC`
  - `NOM. PROYECTO`
  - `NRO PISOS`
  - `NRO DEPA`
  - `LOTE`
  - `MANZANA`
  - `ESTADO EDIFICIO`
  - `TIPO PROYECTO`
  - `RUC`
  - `NOMBRE CONSTRUCTORA`
  - `contacto_1`
  - `telefono_1`
  - `telefono_1_2`
  - `direccion`
  - `distrito`
  
  Una vez completado el formato, el gestor debe guardar los datos, subir el archivo, procesar y cargar. Se genera el código Itemplan (ejemplo `26-9744598397`) en estado **`PRE-REGISTRO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener propuesta económica de la contratista.
* **Entradas:** Itemplan generado en estado `PRE-REGISTRO`.
* **Actividades:** EECC registra montos y envía cotización.
* **Salidas:** Cotización registrada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  La empresa colaboradora (EECC) debe dirigirse al módulo **“Registro de Cotización Red”** y consultar el Itemplan para cotizar la obra. Debido a la configuración del proyecto o subproyecto, esta cotización se realiza de la siguiente forma:
  - Dentro de **“Detalle Itemplan”** se suben las partidas de Mano de Obra (MO) y/o Materiales (MAT).
  - Al accionar el botón **“Editar”**, se visualiza en los campos `MONTO MO` y `MONTO MAT` los valores numéricos correspondientes al total de POs de Mano de Obra y Materiales registrados.
  - Por último, se debe cargar el archivo (`.pdf`, `.doc`, `.xlsx`, `.zip`, `.ppt`) con el detalle sustentatorio de la cotización.
  - Una vez guardada la información, se habilita el botón **“Enviar cotización”**, el cual debe ser accionado por la EECC para que el gestor responsable valide dicha información. El Itemplan permanece en **`PRE-REGISTRO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar la propuesta económica y técnica presentada.
* **Entradas:** Cotización y sustento documental.
* **Actividades:** Aprobar, devolver o rechazar.
* **Salidas:** Resultado de evaluación.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` (si aprueba/devuelve) / `CANCELADO` (si rechaza).
* **Detalle Operativo:**
  Una vez enviada la cotización por la EECC, el gestor de Integratel ingresa al módulo **“Validación Cotización Red”** y consulta el Itemplan para realizar la validación. El gestor revisa los montos junto con el archivo de cotización y decide:
  - **Aprueba:** Continúa el flujo de obra y genera la solicitud de Creación de OC (el Itemplan continúa temporalmente en `PRE-REGISTRO` mientras se atiende la OC).
  - **Devuelve:** Devuelve el Itemplan a la bandeja de registro cotización red de la empresa colaboradora para que subsane y vuelva a cotizar.
  - **Rechaza:** Cancela el Itemplan (pasa a estado **`CANCELADO`**) y culmina el flujo de obra regular. *Nota:* Este Itemplan cancelado es el insumo para el Flujo de Pago de Cotización.

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar la emisión de la OC ante SAP ERP.
* **Entradas:** Cotización aprobada por el gestor.
* **Actividades:** HubLean genera solicitud en cola.
* **Salidas:** Solicitud OC generada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Cuando se valida una cotización desde “Validación Cotización Red”, el sistema (HubLean) genera un código de solicitud de **CREACIÓN OC** (ejemplo `2026-06-00432`). Este código sirve para que el robot `ROBOTOC` o un usuario de GETEC gestione la creación de la orden de compra en SAP. El Itemplan se mantiene en estado **`PRE-REGISTRO`**.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear OC en SAP y asociarla al Itemplan.
* **Entradas:** Solicitud OC en estado pendiente.
* **Actividades:** GETEC / ROBOTOC crea OC y registra atención masiva.
* **Salidas:** OC creada y vinculada.
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC ingresa a HubLean y descarga el **“Reporte de Órdenes de Compra CAPEX/OPEX”** para filtrar los casos pendientes de creación de OC y procesarlos en SAP ERP.
  Una vez creadas las órdenes de compra en SAP, `ROBOTOC` o GETEC ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga un archivo con el detalle de la atención realizada:
  $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  La solicitud de creación de OC cambia su estado a `ATENDIDO` y el Itemplan transiciona inmediatamente al estado **`DISEÑO`**.

---

### 9.6 Ejecución de Diseño
* **Objetivo:** Generar el expediente técnico de diseño vertical.
* **Entradas:** OC creada y atendida, SIROPE ESTADO 3.
* **Actividades:** Registrar PO, elaborar diseño y aprobar.
* **Salidas:** Expediente de diseño y PO de diseño validada.
* **Estado Resultante del Itemplan:** `EN LICENCIA` (o se omite si se marcó "No requiere licencia").
* **Detalle Operativo:**
  Con el Itemplan en estado **`DISEÑO`**, la empresa colaboradora ejecuta el diseño en el módulo **“Gestión de obra”**, consultando el Itemplan y accionando el botón de **“Gestión”** en la columna de Acción:
  1. Se dirige a la esfera de **“Diseño”** para cargar las POs de Mano de Obra y Materiales si no se hizo en la cotización o si se requieren adicionales.
  2. Acciona el botón **“Aprobar”** para abrir el modal de ejecución de diseño.
  3. En esta sección debe marcar:
     - **Complejidad Media o Baja:** Se marca predeterminadamente la complejidad configurada en el subproyecto.
     - **Entidades de Licencia:** Entidades a las que se solicitará licencia (en caso no haya, marcar *“NO REQUIERE LICENCIA”*).
     - **Expediente de Diseño:** Cargar el archivo comprimido en formato `.rar` conteniendo metrados, planos, fotos y documentos.
     - **Materiales:** Indicar si requiere el uso de materiales.
  4. Al completar y aceptar, el sistema genera de forma automática una **PO de Diseño** de complejidad Media o Baja en **estado validado**:

| Código Partida | Descripción de Partida | Tipo | Baremo | Preciario | Cantidad | Total (S/) | Entidad |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`DC-BAJA`** | DISEÑO DE COMPLEJIDAD BAJA | CELADOR | 5 | 24.04 | 1 | **120.20** | Según selección |
| **`10001-3`** | DISEÑO COMPLEJIDAD MEDIA | CELADOR | 24 | 24.04 | 1 | **576.96** | Según selección |

Al guardar, el Itemplan pasa al estado **`EN LICENCIA`** (si marcó *“No requiere licencia”*, pasa directo a `EN APROBACIÓN` o a `EN OBRA` si tampoco requiere materiales).

---

### 9.7 Ejecución de Entidades de Licencia
* **Objetivo:** Obtener permisos municipales e institucionales.
* **Entradas:** Diseño aprobado.
* **Actividades:** Registrar entidades y pagos.
* **Salidas:** Licencias gestionadas con voucher.
* **Estado Resultante del Itemplan:** `EN APROBACIÓN`
* **Detalle Operativo:**
  En estado **`EN LICENCIA`** (proceso omitido si se marcó *“No requiere licencia”*), la EECC acciona el botón de **“Gestión”** y se dirige a la esfera de **“Licencia”**:
  - Hace clic sobre el botón del *“ojito”* para marcar si la PO de Licencia es **FUITT** o **Expediente técnico**.
  - Registra los datos de la entidad: tipo, evidencia, ubicación y fechas.
  - Al realizarse el pago de tasas, registra en cada entidad el **voucher / comprobante de pago**.
  
  Con esta última acción, el Itemplan transiciona al estado **`EN APROBACIÓN`** (o a `EN OBRA` si no requiere materiales).

---

### 9.8 Atención Vale de Reserva (VR)
* **Objetivo:** Asignar materiales de almacén a la obra.
* **Entradas:** PO de materiales registrada.
* **Actividades:** Asignar PEP, Grafo y Vale de Reserva (VR).
* **Salidas:** VR asignado a la PO de materiales.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  Una vez atendido el pago de licencias, el Itemplan se encuentra en estado **`EN APROBACIÓN`** (proceso omitido si se marcó *“No requiere material”*):
  - El usuario responsable de Integratel asocia un grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”**, a nivel de PEP, Sisego o Itemplan.
  - Una vez que la PO de materiales toma la estructura contable `pep1-pep2-grafo`, el robot `ROBOTSAP` o un usuario responsable de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)**.
  
  Con la asignación del VR, el Itemplan transiciona al estado **`EN OBRA`**.

---

### 9.9 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final y conciliar partidas ejecutadas.
* **Entradas:** Obra física ejecutada, SIROPE ESTADO 4.
* **Actividades:** Liquidar POs, cargar evidencias y expediente de término.
* **Salidas:** Obra liquidada y expediente cargado.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  En estado **`EN OBRA`**, la empresa colaboradora realiza la liquidación mediante **3 pasos obligatorios**:
  1. **Liquidación de POs Manual:** La EECC ingresa a **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic en **“Liquidar PO MO”**. Aquí edita las cantidades de las partidas y/o liquida la PO de Mano de Obra.
  2. **Liquidación en Gestión:** Ingresa a **“Gestión”**, esfera de **“Pre Liquidado”** y hace clic en el botón **“Porcentaje”**. Registra las POs de Mano de Obra trabajadas al **100%** y carga obligatoriamente sus evidencias técnicas en PDF:
     - `PRUEBAS REFLECTOMÉTRICAS (PDF)`
     - `PERFIL (PDF)`
     Luego hace clic en **“Liquidar”**.
  3. **Validación Interna de 4 Puntos y Carga de Expediente:**
     El sistema ejecuta de forma automática una auditoría interna de 4 puntos bloqueantes:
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
  El gestor de Integratel ingresa a la **“Bandeja de Validación de Obras”**, descarga las evidencias desde el campo files en `Expe_Termino` y valida la obra accionando el botón **“Editar”**:
  - Se despliega una ventana con el detalle de las áreas de mano de obra y sus montos finales.
  - **Rechazar:** Envía el Itemplan nuevamente al estado **`EN OBRA`**, donde la EECC deberá realizar la liquidación y carga de expediente nuevamente.
  - **Aprobar:** Continúa el flujo manteniéndose en estado **`TERMINADO`**, y dispara de forma automática la generación de las solicitudes de **EDICIÓN OC** y **CERTIFICACIÓN OC**.

---

### 9.11 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Gestionar diferencias económicas entre lo cotizado y lo ejecutado.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** Comparar montos iniciales y finales.
* **Salidas:** Solicitud de Edición OC generada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema genera de forma automática una solicitud de orden de compra de tipo **`EDICIÓN OC`** en estado **`PENDIENTE`** si el monto de Creación de OC es diferente al de la liquidación final de Mano de Obra. Si no existen diferencias de montos, esta solicitud no se genera. El Itemplan permanece en **`TERMINADO`**.

---

### 9.12 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente la certificación contable de la obra.
* **Entradas:** Obra validada por el gestor de Integratel.
* **Actividades:** HubLean genera solicitud de certificación.
* **Salidas:** Solicitud de Certificación OC creada.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El sistema genera automáticamente una solicitud de tipo **`CERTIFICACIÓN OC`** en estado inicial **`EN ESPERA DE ACTA`**. Esta solicitud irá cambiando de estado dependiendo de la atención del acta de firmas y de la edición de OC. El Itemplan se mantiene en **`TERMINADO`**.

---

### 9.13 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el monto de la OC en SAP ERP.
* **Entradas:** Solicitud de Edición OC en estado pendiente.
* **Actividades:** Actualizar SAP y cargar atención masiva.
* **Salidas:** OC editada y solicitud atendida.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  El robot `ROBOTOC` o GETEC descarga de HubLean el “Reporte de Órdenes de Compra CAPEX/OPEX”, filtra los casos pendientes de edición de OC y actualiza las líneas presupuestarias en SAP ERP.
  Posteriormente, ingresa a HubLean en **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la atención:
  $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  La solicitud de edición de OC cambia su estado a `ATENDIDO`. El Itemplan continúa en **`TERMINADO`**.

---

### 9.14 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Certificar formal y financieramente la obra en SAP ERP.
* **Entradas:** Circuito de firmas digitales completado y edición atendida.
* **Actividades:** Suscribir actas, registrar código de certificación SAP.
* **Salidas:** Certificación contable emitida.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo:**
  Consta de dos fases secuenciales:
  
  **a) Circuito Jerárquico de Firmas Digitales:**
  Cada uno de los responsables configurados para el subproyecto debe ingresar a la **“Bandeja de Firmas Digitales”** y firmar el acta en estricto orden secuencial:
  $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor TDP} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
  Una vez que todos los responsables han firmado:
  - Si la solicitud de Edición de OC aún no ha sido atendida por el robot, la solicitud de certificación pasa al estado **`PENDIENTE DE EDICIÓN`** (el Itemplan permanece en `TERMINADO`).
  - Si ya se realizó la atención de la edición (o si la obra no requirió edición), la solicitud pasa al estado **`PENDIENTE`** y el Itemplan transiciona inmediatamente al estado **`EN CERTIFICACIÓN`**.
  
  **b) Asignación del Código / Número de Certificación SAP:**
  Con la solicitud de certificación en estado `PENDIENTE` y el Itemplan en `EN CERTIFICACIÓN`, el área de **GETEC** ingresa a HubLean en la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de la certificación emitida por SAP ERP:
  $$\text{[cód. Solicitud – código de certificación SAP]}$$
  La solicitud de certificación de OC cambia su estado a `ATENDIDO`. Con esta última acción, el estado del Itemplan cambia formalmente a **`CERTIFICADO`**, culminando el proceso de la obra.

---

## 4. Procedimiento Detallado del Flujo para el Pago de Cotización

1. **Ingreso de Itemplan Rechazado:**  
   El usuario gestor accede al formulario de pago de cotización e imputa el código del Itemplan cancelado en la fase de validación de cotización del flujo regular.
2. **Generación de Nuevo Itemplan en `PRE-REGISTRO` y PO COTIZACIÓN:**  
   El sistema crea un nuevo Itemplan en estado **`PRE-REGISTRO`** y le asigna automáticamente una **`PO COTIZACIÓN`**, calculando la Solicitud de Creación de OC por el monto cotizado.
3. **Atención de OC por ROBOTOC / GETEC:**  
   Al atenderse la solicitud de creación de OC en SAP mediante la carga masiva de HubLean, **el Itemplan transiciona directamente al estado `TERMINADO`**, sin transitar por `DISEÑO`, `EN LICENCIA` ni `EN OBRA`.
4. **Carga y Validación de Expediente de Término de Cotización:**  
   En la esfera de *“Terminado”*, la EECC carga el expediente sustentatorio del trabajo de dimensionamiento técnico. El gestor valida la obra desde la *“Bandeja de Validación de Obras”*.
5. **Firmas Digitales y Asignación de Código de Certificación:**  
   - Se genera la solicitud de Certificación de OC (`EN ESPERA DE ACTA`).
   - Se suscribe el circuito de 4 firmas digitales en la *“Bandeja de Firmas Digitales”*.
   - Al completarse las firmas, la solicitud pasa a `PENDIENTE` y el Itemplan a **`EN CERTIFICACIÓN`**.
   - GETEC carga el código de certificación SAP en la *“Atención Masiva de OC Capex/Opex”*.
   - El Itemplan transiciona a **`CERTIFICADO`**.

---

## 5. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Flujo | Estado Origen | Evento / Acción Disparadora | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Regular | *N/A* | Carga de archivo masivo Excel | `PRE-REGISTRO` | Gestor Integratel | Módulo *Registro Itemplan Masivo CV* |
| **2** | Regular | `PRE-REGISTRO` | Carga partidas MO/MAT y envía cotización | `PRE-REGISTRO` | EECC | Módulo *Registro de Cotización Red* |
| **3a**| Regular | `PRE-REGISTRO` | Gestor aprueba cotización y genera Sol. OC | `PRE-REGISTRO` | Gestor Integratel | Módulo *Validación Cotización Red* |
| **3b**| Regular | `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Gestor Integratel | Módulo *Validación Cotización Red* |
| **3c**| Regular | `PRE-REGISTRO` | Gestor devuelve cotización a EECC | `PRE-REGISTRO` | Gestor Integratel | Retorna a *Registro de Cotización Red* |
| **4** | Regular | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC en SAP | `DISEÑO` | ROBOTOC / GETEC | *Atención Masiva de OC Capex/Opex* |
| **5** | Regular | `DISEÑO` | EECC aprueba diseño (Media `10001-3` o Baja `DC-BAJA`) | `EN LICENCIA` | EECC | *Gestión de Obra* (Esfera Diseño) |
| **6** | Regular | `EN LICENCIA` | EECC registra entidades y voucher pago | `EN APROBACIÓN` | EECC | *Gestión de Obra* (Esfera Licencia) |
| **7** | Regular | `EN APROBACIÓN` | Integratel asocia Grafo y asigna VR | `EN OBRA` | Integratel / ROBOTSAP | Opción *Subproyecto-pep-grafo* |
| **8** | Regular | `EN OBRA` | Liquidación manual PO MO + Pre Liquidado 100% | `EN OBRA` | EECC | Esfera *Pre Liquidado* (Botón Liquidar) |
| **9** | Regular | `EN OBRA` | Validación de 4 puntos y carga Expe_Termino | `TERMINADO` | EECC | Esfera *Terminado* / Auditoría Interna |
| **10a**| Regular | `TERMINADO` | Gestor aprueba validación de obra | `TERMINADO` | Gestor Integratel | *Bandeja de Validación de Obras* |
| **10b**| Regular | `TERMINADO` | Gestor rechaza validación de obra | `EN OBRA` | Gestor Integratel | *Bandeja de Validación de Obras* |
| **11** | Regular | `TERMINADO` | Genera Solicitud Edición OC (si monto difiere) | `TERMINADO` | HubLean Core | Estado Solicitud: `PENDIENTE` |
| **12** | Regular | `TERMINADO` | Genera Solicitud Certificación OC | `TERMINADO` | HubLean Core | Estado Solicitud: `EN ESPERA DE ACTA` |
| **13** | Regular | `TERMINADO` | ROBOTOC/GETEC atiende Edición OC en SAP | `TERMINADO` | ROBOTOC / GETEC | Estado Solicitud Edición: `ATENDIDO` |
| **14** | Regular | `TERMINADO` | Se completan 4 firmas digitales pero falta Edición | `TERMINADO` | Firmantes Digitales | Estado Solicitud Cert.: `PENDIENTE DE EDICIÓN` |
| **15** | Regular | `TERMINADO` | 4 firmas completadas Y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Estado Solicitud Cert.: `PENDIENTE` |
| **16** | Regular | `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* |
| **17** | Pago Cot. | *N/A* | Formulario Pago Cotización con IP rechazado | `PRE-REGISTRO` | Gestor Integratel | Formulario *Pago de Cotización* |
| **18** | Pago Cot. | `PRE-REGISTRO` | ROBOTOC/GETEC atiende OC de Cotización | `TERMINADO` | ROBOTOC / GETEC | Transición directa sin pasar por diseño/obra |
| **19** | Pago Cot. | `TERMINADO` | Carga de expediente y validación aprobada | `TERMINADO` | EECC / Gestor | *Bandeja de Validación de Obras* |
| **20** | Pago Cot. | `TERMINADO` | 4 Firmas completadas (y Edición si aplica) | `EN CERTIFICACIÓN` | Firmantes Digitales | *Bandeja de Firmas Digitales* |
| **21** | Pago Cot. | `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | GETEC | *Atención Masiva de OC Capex/Opex* |

---

## 6. Ciclo de Vida de Solicitudes de Orden de Compra

HubLean gestiona tres tipos de solicitudes de compra con máquinas de estados desacopladas del estado del Itemplan:

### 6.1 Solicitud de Creación de OC
* **Disparador:** Validación aprobada de la cotización en `PRE-REGISTRO`.
* **Estados de la Solicitud:**
  $$\text{PENDIENTE} \xrightarrow{\text{ROBOTOC / GETEC carga OC y Cesta}} \text{ATENDIDO}$$
* **Impacto en Itemplan:** Al pasar a `ATENDIDO`, el Itemplan transiciona a **`DISEÑO`** (en flujo regular) o a **`TERMINADO`** (en pago de cotización).

### 6.2 Solicitud de Edición de OC
* **Disparador:** Aprobación de validación de obra en `TERMINADO`, exclusivamente cuando:
  $$\text{Monto Creación OC} \neq \text{Monto Liquidación Final MO}$$
* **Estados de la Solicitud:**
  $$\text{PENDIENTE} \xrightarrow{\text{ROBOTOC / GETEC atiende en SAP}} \text{ATENDIDO}$$

### 6.3 Solicitud de Certificación de OC
* **Disparador:** Aprobación de validación de obra en `TERMINADO`.
* **Secuencia de Estados de la Solicitud:**
  1. `EN ESPERA DE ACTA`: Nace al aprobarse la validación de obra, en espera de suscripciones.
  2. `PENDIENTE DE EDICIÓN`: Se alcanza si las 4 firmas digitales se completaron pero la solicitud de Edición de OC sigue pendiente de atención.
  3. `PENDIENTE`: Se alcanza cuando las 4 firmas están suscritas Y la Edición de OC está atendida (o no requirió edición). *Dispara el paso del Itemplan a `EN CERTIFICACIÓN`*.
  4. `ATENDIDO`: GETEC carga el código de certificación emitido por SAP ERP. *Dispara el paso del Itemplan a `CERTIFICADO`*.

---

## 7. Reglas de Negocio Vinculadas

* [`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md): Secuencia Obligatoria de Estados del Itemplan.
* [`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md): Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC).
* [`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md): Validación de Ítem Plan y Estado Operativo.
* [`RN-FIJ-016`](../../../01_glosario/reglas_negocio/fija.md): Parámetros de Crecimiento Vertical (CV) y Partidas de Diseño:
  - Complejidad Media: Partida `10001-3` (Baremo 24, Preciario 24.04, Total S/ 576.96).
  - Complejidad Baja: Partida `DC-BAJA` (Baremo 5, Preciario 24.04, Total S/ 120.20).
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Los 4 Puntos de Control Obligatorios para Liquidar Obra (Estaciones 100%, Sin VR pendiente, POs MO liquidadas, POs MAT sin anular).
* [`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md): Circuito Universal Jerárquico de Firmas Digitales (Jefe EECC < Supervisor TDP < Jefe TDP < Gerente TDP).
