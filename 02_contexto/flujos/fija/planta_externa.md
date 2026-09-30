---
flow_id: FLUJO-FIJ-PEXT
name: Flujo Oficial de Gestión de Obras de Planta Externa (PEXT)
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - GETEC / RPA / SAP ERP
  - Firmantes Digitales

child_stories:
  - "HU-FIJ-119"
---

# Flujo Oficial de Gestión de Obras de Planta Externa (PEXT)

> **Identificador del Flujo:** `FLUJO-FIJ-PEXT`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE PLANTA EXTERNA (Versión 1.0)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proceso integral para obras de Planta Externa (redes de transporte, distribución, ductos y tendido aéreo/subterráneo), caracterizado por hitos obligatorios secuenciales de Ejecución de Diseño, Gestión de Licencias de Entidades Municipales/MTC, Despacho de Vale de Reserva (VR), Liquidación técnica, Edición de OC y Certificación final con firmas digitales.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Nueva Obra PEXT"]
        act_reg["📋 Registro de Obra<br>(Formulario Datos Maestros)"]
        gw_val_cot{"❓ ¿Validar Cotización?<br>(Módulo Consulta)"}
        act_val_diseno["📋 Aprobación de Expediente de Diseño"]
        act_val_licencias["📋 Validación de Licencias Municipales/MTC"]
        act_val_liq["📋 Validación de Liquidación<br>(Bandeja Validación)"]
        gw_val_liq{"❓ ¿Terminar Obra?<br>(Aprobar Liquidación)"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 Cotización de Obra<br>(Partidas MO y MAT Baremo)"]
        act_ejec_diseno["📋 Ejecución de Diseño<br>(Planos y Memoria Descriptiva)"]
        act_ejec_licencias["📋 Tramitación de Licencias<br>(Permisos Municipales y Entidades)"]
        act_sol_vr["📋 Solicitud y Retiro con Vale de Reserva (VR)<br>(Materiales de Almacén)"]
        act_ejec_obra["📋 Ejecución Física de Obra en Campo"]
        act_liquidar["📋 Liquidación de Obra<br>(Ajuste POs y Carga Evidencias)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ Estado: REGISTRADO"]
        st_en_aprob["🏷️ Estado: EN APROBACIÓN"]
        st_pdt_oc["🏷️ Estado: PDT. OC<br>(Sol. Creación OC)"]
        st_en_obra["🏷️ Estado: EN OBRA<br>(OC Atendida en SAP)"]
        st_pre_liq["🏷️ Estado: PRE-LIQUIDADO"]
        st_terminado["🏷️ Estado: TERMINADO"]
        gw_check_dif{"❓ ¿Monto Liquidado<br>!= Monto OC Inicial?"}
        act_sol_edicion["📋 Solicitud EDICIÓN OC (PENDIENTE)"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC (EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿Firmas 100%<br>y Edición Atendida?"}
        st_en_cert["🏷️ Estado: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado: CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / RPA / SAP ERP"]
        act_atender_creacion["📋 Atención Creación OC en SAP<br>(Carga Masiva: Cesta, OC, Monto)"]
        act_atender_edicion["📋 Atención Edición OC en SAP<br>(Ajuste Posiciones Presupuestarias)"]
        act_atender_cert["📋 Atención Certificación en SAP<br>(Código Certificación Contable)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Circuito de Firmas Digitales:<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    %% Conexiones
    start_node --> act_reg
    act_reg --> st_reg
    st_reg --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar: Retorno a EECC| st_reg

    st_pdt_oc --> act_atender_creacion
    act_atender_creacion --> st_en_obra

    %% Hitos PEXT
    st_en_obra --> act_ejec_diseno
    act_ejec_diseno --> act_val_diseno
    act_val_diseno --> act_ejec_licencias
    act_ejec_licencias --> act_val_licencias
    act_val_licencias --> act_sol_vr
    act_sol_vr --> act_ejec_obra
    act_ejec_obra --> act_liquidar
    act_liquidar --> st_pre_liq

    st_pre_liq --> act_val_liq
    act_val_liq --> gw_val_liq

    gw_val_liq -->|Aprobar: Terminar Obra| st_terminado
    gw_val_liq -->|Rechazar: Retorno a EECC| st_en_obra

    st_terminado --> gw_check_dif
    st_terminado --> act_sol_cert

    gw_check_dif -->|SI: Variación Montos| act_sol_edicion
    gw_check_dif -->|NO: Montos Iguales| gw_sync_cert

    act_sol_edicion --> act_atender_edicion
    act_atender_edicion --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert -->|Requisitos Cumplidos| st_en_cert
    st_en_cert --> act_atender_cert
    act_atender_cert --> st_certificado
    st_certificado --> end_node["🔴 Fin del Proceso PEXT"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Planta Externa (PEXT)
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---



### 3.4 Matriz Canónica de Atributos y Columnas Exportadas
| N° | Encabezado en Pantalla | Campo BD / Key Respuesta Backend | Tipo de Dato | Significado de Negocio |
|:---:|---|---|---|---|
| 1 | `Itemplan` | `itemplan` | Alfanumérico | Código único identificador de la obra. |
| 2 | `Subproyecto` | `subProyectoDesc` | Texto | Subproyecto técnico asignado. |
| 3 | `Empresa Colaboradora` | `empresaColabDesc` | Texto | Contratista EECC responsable. |
| 4 | `Jefatura` | `jefatura` | Texto | Jefatura zonal responsable. |
| 5 | `Estado` | `estadoDesc` | Texto | Estado operacional de la obra. |
| 6 | `Monto MO` | `costo_mo` | Numérico Moneda (S/) | Importe total de mano de obra. |
| 7 | `Monto MAT` | `costo_mat` | Numérico Moneda (S/) | Importe total de materiales. |
| 8 | `Fecha Registro` | `fecha_reg` | Fecha / Hora | Fecha de creación del registro. |


## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Estados y Transiciones

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `REGISTRADO` | EECC registra partidas de baremo | `EN APROBACIÓN` | Carga de partidas MO y MAT |
| 2 | `EN APROBACIÓN` | Gestor Integratel valida cotización | `PDT. OC` | Generación de código de solicitud Creación OC |
| 3 | `PDT. OC` | GETEC carga atención masiva de SAP | `EN OBRA` | Asignación de Cesta, OC y Monto SAP |
| 4 | `EN OBRA` | Hitos PEXT: Diseño, Licencias y VR | `EN OBRA` | Aprobación de expediente técnico, licencias municipales y retiro de materiales |
| 5 | `EN OBRA` | EECC completa liquidación y evidencias | `PRE-LIQUIDADO` | Ajuste de POs y adjunto de archivos |
| 6 | `PRE-LIQUIDADO` | Gestor Integratel hace clic en Terminar Obra | `TERMINADO` | Aprobación de liquidación y generación de solicitudes de adenda y certificación |
| 7 | `TERMINADO` | Firmas completadas y Edición atendida | `EN CERTIFICACIÓN` | Suscripción jerárquica de 4 firmantes |
| 8 | `EN CERTIFICACIÓN` | GETEC carga código de certificación SAP | `CERTIFICADO` | Cierre contable y habilitación de pago |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

- **SAP ERP (Módulo MM/FI):** Creación, modificación y certificación de OCs y reservas de almacén.
- **Entidades Municipales / MTC:** Tramitación y registro de autorizaciones de rotura de vías públicas e interferencias.
- **AWS MSK:** Tópicos Kafka `fija.pext.diseno_aprobado`, `fija.pext.licencia_aprobada`, `fija.pext.vr_atendido`, `fija.pext.liquidado`.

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

## 6. Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están strictly gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-045`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).


<!-- Respaldo Físico SSOT: obra2.0/application/ (controllers, models, views) -->
