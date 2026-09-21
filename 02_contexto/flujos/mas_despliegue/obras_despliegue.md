---
flow_id: FLUJO-MAS-DESPLIEGUE
name: Flujo Oficial de Gestión de Obras +Despliegue
domain: mas_despliegue
application: Plan Obra 2.1 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP
  - Firmantes Digitales
---

# Flujo Oficial de Gestión de Obras: +Despliegue (Plan Obra 2.1)

> **Identificador del Flujo:** `FLUJO-MAS-DESPLIEGUE`  
> **Dominio de Negocio:** `mas_despliegue`  
> **Sistema Orquestador:** `Plan Obra 2.1` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE +DESPLIEGUE (Versión 1.0)`

---

## 1. Objetivo y Alcance del Proceso

### 1.1 Objetivo
Describir de forma integral, estructurada y automatizable el proceso de gestión de obras de **+Despliegue** (Planta Interna y despliegue de red), gobernando el ciclo de vida completo del **Itemplan** desde su registro inicial, cotización, emisión de Orden de Compra (OC), ejecución, liquidación en campo, gestión de adendas por edición y suscripción de firmas digitales, hasta la certificación final y cierre contable en SAP.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

### 1.3 Matriz de Roles y Responsabilidades (RACI)

| Actividad Operativa | Gestor Integratel | EECC (Contratista) | HubLean (Sistema) | GETEC / RPA | Firmantes Digitales |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Registro de Itemplan** | **A / R** | I | C | I | - |
| **Cotización de Obra** | C | **A / R** | C | - | - |
| **Validación de Cotización** | **A / R** | I | C | - | - |
| **Creación de Orden de Compra (OC)** | I | I | C | **A / R** | - |
| **Liquidación de Obra (POs y Evidencias)** | I | **A / R** | C | - | - |
| **Validación de Liquidación de Obra** | **A / R** | I | C | - | - |
| **Edición de OC (Diferencias Económicas)** | I | I | C | **A / R** | - |
| **Firma Digital de Acta de Certificación** | I | I | C | - | **A / R** |
| **Certificación Final de OC en SAP** | I | I | C | **A / R** | I |

*Leyenda:* **A** (Accountable/Aprobador), **R** (Responsible/Ejecutor), **C** (Consulted/Consultado), **I** (Informed/Informado).

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node(["🟢 Inicio: Nueva Obra"])
        act_reg_pin["📋 Registro de Obra Pin<br>(Formulario y Datos Maestros)"]
        gw_val_cot{"❓ ¿Validar Cotización?<br>(Módulo Consulta +Despliegue)"}
        act_val_liq["📋 Revisión de Liquidación<br>(Bandeja Validación)"]
        gw_val_liq{"❓ ¿Terminar Obra?<br>(Aprobar Liquidación)"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Obra<br>(Carga de Partidas MO y MAT)"]
        act_ejecutar["📋 Ejecución de Obra en Campo"]
        act_liquidar["📋 Liquidación de Obra<br>(Editar POs y Cargar Evidencias)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ Estado: REGISTRADO<br>Itemplan Creado"]
        st_aprob["🏷️ Estado: EN APROBACIÓN<br>Cotización Guardada"]
        st_pdt_oc["🏷️ Estado: PDT. OC<br>Solicitud Creación OC Generada"]
        st_en_obra["🏷️ Estado: EN OBRA<br>OC Atendida en SAP"]
        st_pre_liq["🏷️ Estado: PRE-LIQUIDADO<br>Evidencias y POs Enviadas"]
        st_terminado["🏷️ Estado: TERMINADO<br>Obra Validada por Gestor"]
        gw_check_dif{"❓ ¿Monto Liquidación<br>!= Monto Creación OC?"}
        act_gen_sol_edicion["📋 Generación Solicitud<br>EDICIÓN OC (PENDIENTE)"]
        act_gen_sol_cert["📋 Generación Solicitud<br>CERTIFICACIÓN OC (EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿Firmas Completas<br>y Edición Atendida?"}
        st_en_cert["🏷️ Estado: EN CERTIFICACIÓN<br>Solicitud Certificación PENDIENTE"]
        st_certificado["🏷️ Estado: CERTIFICADO<br>Obra Culminada y Pagada"]
    end

    subgraph sub_getec ["Actor: GETEC / RPA / SAP ERP"]
        act_crear_oc_sap["📋 Atención Creación OC en SAP<br>(Carga Masiva: Cesta, OC, Monto)"]
        act_editar_oc_sap["📋 Atención Edición OC en SAP<br>(Carga Masiva: Solicitud, OC, Monto)"]
        act_certificar_oc_sap["📋 Atención Certificación en SAP<br>(Carga Masiva: Cód. Certificación)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firma_secuencial["📋 Firma Digital de Acta de Certificación<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    %% Flujo de Registro y Cotización
    start_node --> act_reg_pin
    act_reg_pin --> st_reg
    st_reg --> act_cotizar
    act_cotizar --> st_aprob
    st_aprob --> gw_val_cot

    %% Compuerta de Validación de Cotización
    gw_val_cot -->|Aprobar: Estándar con Creación OC| st_pdt_oc
    gw_val_cot -->|Aprobar: Fast-Track OC Bolsa / Itemplan Hijo| st_en_obra
    gw_val_cot -->|Rechazar: Retorno a EECC| st_reg

    %% Creación de OC
    st_pdt_oc --> act_crear_oc_sap
    act_crear_oc_sap --> st_en_obra

    %% Ejecución y Liquidación
    st_en_obra --> act_ejecutar
    act_ejecutar --> act_liquidar
    act_liquidar --> st_pre_liq
    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    %% Compuerta de Validación de Liquidación
    gw_val_liq -->|Aprobar: Terminar Obra| st_terminado
    gw_val_liq -->|Rechazar: Retorno a EECC| st_en_obra

    %% Bifurcación Post-Terminación: Edición y Certificación
    st_terminado --> gw_check_dif
    st_terminado --> act_gen_sol_cert

    gw_check_dif -->|SI: Diferencia de Montos| act_gen_sol_edicion
    gw_check_dif -->|NO: Montos Iguales| gw_sync_cert

    act_gen_sol_edicion --> act_editar_oc_sap
    act_editar_oc_sap --> gw_sync_cert

    act_gen_sol_cert --> act_firma_secuencial
    act_firma_secuencial --> gw_sync_cert

    %% Sincronización y Certificación Final
    gw_sync_cert -->|Ambos Requisitos Cumplidos| st_en_cert
    st_en_cert --> act_certificar_oc_sap
    act_certificar_oc_sap --> st_certificado
    st_certificado --> end_node(["🔴 Fin del Proceso"])
```

---

## 3. Matriz Oficial de los 8 Estados del Itemplan

| # | Estado del Itemplan | Descripción Operativa | Responsable Principal | Evento Disparador de Entrada | Evento de Salida / Transición |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | `REGISTRADO` | Itemplan creado exitosamente en el sistema con código correlativo asignado. | Gestor Integratel | Guardado de formulario en `Registro Obra Pin` o rechazo de cotización. | EECC sube y guarda propuesta de partidas. |
| **2** | `EN APROBACIÓN` | Obra cotizada por la EECC pendiente de revisión económica por parte de Integratel. | EECC / Integratel | Guardado de cotización en `Consulta +Despliegue`. | Aprobación o rechazo por el gestor de Integratel. |
| **3** | `PDT. OC` | Cotización aprobada; solicitud de Creación de OC generada en espera de atención por GETEC en SAP. | HubLean / GETEC | Aprobación de cotización desde `Consulta +Despliegue`. | Carga de archivo de atención masiva de OC por GETEC. |
| **4** | `EN OBRA` | Orden de Compra creada en SAP; contratista habilitado para ejecutar y liquidar trabajos en campo. | EECC | Atención de creación de OC por GETEC o rechazo de liquidación. | EECC completa liquidación de POs y evidencias. |
| **5** | `PRE-LIQUIDADO` | Obra ejecutada y liquidada por la EECC; pendiente de validación técnica y documental por Integratel. | EECC / Integratel | Envío de liquidación desde `Consulta +Despliegue`. | Aprobación o rechazo desde `Bandeja Validación`. |
| **6** | `TERMINADO` | Liquidación técnica aprobada por Integratel; solicitudes de Edición y Certificación generadas. | Gestor Integratel / HubLean | Clic en botón `Terminar obra` en `Bandeja Validación`. | Completitud de firmas digitales y atención de adenda. |
| **7** | `EN CERTIFICACIÓN` | Firmas digitales suscritas al 100% y edición de OC atendida (si existió); listo para pase contable. | Firmantes / HubLean | Cumplimiento conjunto de firmas y atención de edición. | Registro del código de certificación de SAP por GETEC. |
| **8** | `CERTIFICADO` | Código de certificación registrado en HubLean; proceso culminado y habilitado para pago de factura. | GETEC / SAP | Carga masiva de certificación por GETEC. | Cierre de ciclo de vida de la obra. |

---

## 4. Procedimiento Detallado Paso a Paso (Secciones 9.1 a 9.11)

### 9.1 Registro de Obra (Módulo: `Registro Obra Pin`)
* **Objetivo:** Registrar una nueva obra de Planta Interna y generar el código correlativo de seguimiento `Itemplan` (ej: `26-3510900001`).
* **Actor Responsable:** Gestor Integratel.
* **Entradas:**
  - `PROYECTO` [Menú desplegable obligatorio]
  - `SUBPROYECTO` [Menú desplegable obligatorio]
  - `FASE` [Fase activa actual predeterminada]
  - `CONTRATO PADRE` [Menú desplegable obligatorio]
  - `PROVEEDOR` (EECC) [Menú desplegable obligatorio]
  - `CONTRATO MARCO` [Menú desplegable obligatorio]
  - `CODIGO SITIO` [Código válido consultado desde Site Inventory]
  - `DESCRIPCIÓN DE OBRA` [Campo texto libre descriptivo]
  - `FECHA PREV. EJECUCIÓN` [Fecha estimada de término]
* **Actividades:** Completar formulario, verificar consistencia y confirmar la creación del registro.
* **Salida:** Itemplan generado y registrado en base de datos.
* **Estado Resultante:** `REGISTRADO`.

### 9.2 Cotización de la Obra (Módulo: `Consulta +Despliegue`)
* **Objetivo:** Registrar la propuesta económica de partidas de mano de obra y materiales por parte de la contratista.
* **Actor Responsable:** Empresa Colaboradora (EECC).
* **Entradas:** Itemplan en estado `REGISTRADO`.
* **Actividades:** Ingresar a `Consulta +Despliegue`, acceder al `Detalle Itemplan`, cargar y cubicación de partidas según baremo contractual y guardar cotización.
* **Salida:** Cotización económica consolidada.
* **Estado Resultante:** `EN APROBACIÓN`.

### 9.3 Validación de Cotización (Módulo: `Consulta +Despliegue`)
* **Objetivo:** Evaluar la propuesta económica de Mano de Obra (y Materiales) presentada por la EECC para su autorización o rechazo.
* **Actor Responsable:** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`).
* **Entradas:** Cotización registrada en estado `EN APROBACIÓN`.
* **Actividades y Reglas de Negocio:**
  1. Consultar el Itemplan en `Consulta +Despliegue` y abrir el modal de acción de validación (`validar` / `Rechazar` / `Cancelar`).
  2. **Validar:**
     - Verifica que el Contrato Marco de la EECC se encuentre activo y vigente (`RN-MAS-022`).
     - Evalúa el cumplimiento de costo mínimo (S/ 30.00, salvo exención configurada).
     - Control presupuestal SAP: Verifica disponibilidad de saldo en el elemento PEP / Bolsa (CAPEX) o CECO (OPEX). Si no hay saldo disponible, deriva a bandeja de quiebre presupuestal.
     - **Ruta Estándar:** Si cuenta con saldo y no es bolsa, descuenta el importe, genera la solicitud de `CREACIÓN OC` y transiciona el Itemplan al estado **`PDT. OC`**.
     - **Ruta Fast-Track (OC Bolsa / Itemplan Hijo - `RN-MAS-021`):** Si la obra opera bajo modalidad `OC Bolsa` o es un `Itemplan Hijo`, el sistema hereda automáticamente la Orden de Compra y Cesta de la bolsa contenedora, omite la generación de solicitud externa en SAP y transiciona directamente al estado **`EN OBRA`** con la OC marcada como atendida.
  3. **Rechazar (`RN-MAS-002`):**
     - Anula la cotización y devuelve automáticamente el Itemplan al estado **`REGISTRADO`**, notificando a la EECC para subsanación y recotización.
* **Salidas:** Decisión registrada con bitácora de auditoría y solicitud de OC (o asignación directa de OC bolsa).
* **Estado Resultante:** `PDT. OC` (aprobación estándar), `EN OBRA` (aprobación Fast-Track OC Bolsa/Hijo) o `REGISTRADO` (rechazo).

### 9.4 Generación de Solicitud de Creación de Orden de Compra
* **Objetivo:** Disparar la solicitud de reserva presupuestaria y emisión de OC en SAP.
* **Actor Responsable:** HubLean (Proceso Automático).
* **Entradas:** Cotización aprobada en estado `PDT. OC`.
* **Actividades:** Generar automáticamente el código de solicitud de `CREACIÓN OC` (formato: `YYYY-MM-XXXXX`, ej: `2026-06-02586`) en estado `PENDIENTE`.
* **Salida:** Solicitud de Creación OC encolada para GETEC.
* **Estado Resultante:** `PDT. OC`.

### 9.5 Atención de Solicitud de Orden de Compra (Módulo: `Actualización Masiva de Creación OC`)
* **Objetivo:** Sincronizar de forma masiva en HubLean las Órdenes de Compra y Cestas emitidas por SAP ERP para solicitudes en estado `PENDIENTE`.
* **Actor Responsable:** GETEC / Plan Estratégico y Control (`ROLE_GETEC`, perfil `planestrategia_controlador`).
* **Entradas:** Solicitudes de Creación OC generadas en estado `PENDIENTE` (con Itemplans en estado `PDT. OC`).
* **Actividades y Reglas de Negocio:**
  1. Acceso a través de `Módulo Administrativo -> Orden de Compra -> Atención Masiva de Creación OC` (bifurcado por modalidad `CAPEX` u `OPEX`).
  2. Clic en `1) Exportar Formato`: Descarga la plantilla `solicitud_oc.xlsx` con los casos pendientes.
  3. Gestión contable en SAP ERP: Emisión de la Cesta y número de Orden de Compra.
  4. Carga y Pre-procesamiento (`2) Procesar Obras`):
     - Valida existencia de la solicitud en estado `PENDIENTE` y unicidad de Itemplan asociado.
     - Valida ausencia de quiebres presupuestales activos (`RN-MAS-024`).
     - Control de Tolerancia de Costo (`RN-MAS-023`): Discrepancia absoluta $\le 1.00$ para contratos en moneda nacional (`PEN`), eximiendo validación para moneda extranjera (`USD`).
     - Unicidad de OC (`RN-MAS-024`): Verifica que el número de Orden de Compra no esté asignado a otra obra.
     - Renderiza la grilla previa con la columna de estado `OBSERVACION: OK` o detalle del error por fila.
  5. Asignación Transaccional (`3) Asignar OC`):
     - Actualiza la solicitud a estado **`ATENDIDO`**.
     - Asigna el número de Orden de Compra, Cesta y Monto SAP al Itemplan y a su PO de Mano de Obra.
     - Transiciona el estado del Itemplan de `PDT. OC` a **`EN OBRA`**.
     - Dispara eventos de notificación asíncrona hacia Site Inventory si la obra posee códigos de desmontaje o solicitud de baja de sitio.
* **Salidas:** Solicitudes en estado `ATENDIDO`, Itemplans promovidos a `EN OBRA` y OC/Cesta sincronizadas.
* **Estado Resultante:** `EN OBRA`.

### 9.6 Liquidación de la Obra (Módulo: `Consulta +Despliegue`)
* **Objetivo:** Declarar la ejecución final de partidas en campo y sustentar los trabajos realizados.
* **Actor Responsable:** Empresa Colaboradora (EECC).
* **Entradas:** Obra ejecutada físicamente en estado `EN OBRA`.
* **Actividades:**
  1. **Liquidación de POs:** Clic en `Liquidar obra`, abrir detalle de POs de mano de obra y ajustar/agregar cantidades finales ejecutadas.
  2. **Carga de Evidencias:** Clic en botón `Evidencias` y subir archivos de respaldo en formatos permitidos (`.pdf, .doc, .xlsx, .zip, .ppt`).
* **Salidas:** Paquete de liquidación técnico-documental enviado.
* **Estado Resultante:** `PRE-LIQUIDADO`.

### 9.7 Validación de la Obra (Módulo: `Bandeja Validación`)
* **Objetivo:** Auditar la liquidación y conformidad de las evidencias fotográficas y técnicas presentadas.
* **Actor Responsable:** Gestor Integratel.
* **Entradas:** Itemplan en estado `PRE-LIQUIDADO`, montos de POs y documentos adjuntos.
* **Actividades:**
  1. Consultar Itemplan en `Bandeja Validación` y descargar evidencias.
  2. Evaluar conformidad física y documental:
     - **Terminar Obra:** Aprueba la liquidación.
     - **Rechazar:** Retorna el Itemplan al estado `EN OBRA` obligando a la EECC a re-liquidar.
* **Salidas:** Dictamen de validación de obra.
* **Estado Resultante:** `TERMINADO` (si aprueba) o `EN OBRA` (si rechaza).

### 9.8 Generación de Solicitud de Edición de Orden de Compra
* **Objetivo:** Gestionar diferencias financieras entre el monto cotizado original y el monto liquidado final.
* **Actor Responsable:** HubLean (Proceso Automático).
* **Entradas:** Obra validada en estado `TERMINADO`.
* **Actividades:** Comparar el monto de la `CREACIÓN OC` contra el monto de la liquidación final:
  - Si los montos difieren $\rightarrow$ Genera automáticamente una solicitud de `EDICIÓN OC` en estado `PENDIENTE`.
  - Si los montos son idénticos $\rightarrow$ No genera solicitud de edición.
* **Salida:** Solicitud de Edición OC (si aplica).
* **Estado Resultante:** `TERMINADO`.

### 9.9 Generación de Solicitud de Certificación de Orden de Compra
* **Objetivo:** Iniciar formalmente el expediente de certificación económica y pago.
* **Actor Responsable:** HubLean (Proceso Automático).
* **Entradas:** Obra validada en estado `TERMINADO`.
* **Actividades:** Generar de forma automática una solicitud de `CERTIFICACIÓN OC` en estado inicial `EN ESPERA DE ACTA`.
* **Salida:** Solicitud de Certificación OC creada.
* **Estado Resultante:** `TERMINADO`.

### 9.10 Atención de Solicitud de Edición de Orden de Compra
* **Objetivo:** Actualizar el valor comprometido de la OC en SAP para reflejar el monto liquidado real.
* **Actor Responsable:** GETEC / SAP.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:**
  1. Modificar y ajustar la OC en SAP ERP.
  2. Cargar archivo de atención en `Atención Masiva de Orden de Compra` con: `Cód. Solicitud`, `Orden de Compra` y `Monto SAP`.
* **Salidas:** Solicitud de Edición OC en estado `ATENDIDO`.
* **Estado Resultante:** `TERMINADO`.

### 9.11 Atención de Solicitud de Certificación de Orden de Compra
* **Objetivo:** Formalizar la firma digital del acta y registrar la certificación contable definitiva en SAP.
* **Actores Responsables:** Firmantes Digitales y GETEC.
* **Entradas:** Solicitud de Certificación OC en estado `EN ESPERA DE ACTA`.
* **Actividades:**
  1. **Firma Digital Secuencial (Bandeja de Firmas Digitales):** Cada usuario responsable configurado al subproyecto debe validar y firmar digitalmente en el siguiente orden jerárquico estricto:
     $$\text{1. Jefe EECC} \longrightarrow \text{2. Supervisor} \longrightarrow \text{3. Jefe TDP} \longrightarrow \text{4. Gerente TDP}$$
  2. **Transición de Solicitud en HubLean:**
     - Si la solicitud de edición sigue pendiente $\rightarrow$ La solicitud de certificación pasa a `PENDIENTE DE EDICIÓN`.
     - Si la edición ya fue atendida o no existió $\rightarrow$ La solicitud pasa a `PENDIENTE` y el Itemplan transiciona al estado `EN CERTIFICACIÓN`.
  3. **Registro de Certificación en SAP:** GETEC carga en `Atención Masiva de Orden de Compra` el archivo con `Cód. Solicitud` y `Código de Certificación SAP`. La solicitud de certificación cambia a `ATENDIDO`.
* **Salidas:** Certificación económica emitida y acta firmada en custodia digital.
* **Estado Resultante:** `CERTIFICADO` (Fin del ciclo de vida).

---

## 5. Puntos de Integración Asíncrona y Sistemas Externos

- **Site Inventory:** Consulta de códigos de sitio maestros (`CODIGO SITIO`) y metadatos de ubicación geográfica y planta.
- **SAP ERP / GETEC (Creación de OC):** Integración asíncrona mediante carga masiva de cestas presupuestarias y números de orden de compra.
- **SAP ERP / GETEC (Edición y Adendas de OC):** Ajuste de posiciones presupuestarias ante variaciones de metrados en liquidación.
- **SAP ERP / GETEC (Certificación):** Generación del número de certificación contable que habilita la facturación y pago a la EECC.
- **Bandeja de Firmas Digitales:** Servicio criptográfico de firma digital con trazabilidad de secuencia jerárquica y sellado de tiempo.
- **AWS MSK (Eventos Kafka):** Publicación de eventos de dominio:
  - `despliegue.itemplan.registrado`
  - `despliegue.itemplan.cotizado`
  - `despliegue.itemplan.oc_atendida`
  - `despliegue.itemplan.preliquidado`
  - `despliegue.itemplan.terminado`
  - `despliegue.itemplan.firmas_completadas`
  - `despliegue.itemplan.certificado`

---

## 6. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/mas_despliegue.md`](../../../01_glosario/reglas_negocio/mas_despliegue.md) (`RN-MAS-001` a `RN-MAS-011`).
* [`01_glosario/dominios/mas_despliegue.md`](../../../01_glosario/dominios/mas_despliegue.md) (Glosario y Mensajes `MSG-MAS-XXX`).
