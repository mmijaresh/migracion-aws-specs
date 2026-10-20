---
flow_id: "FL-FIJ-RT-CABLEADO_EDIFICIOS"
name: "Flujo Oficial de Gestión de Obras de Cableado de Edificios / Crecimiento Vertical (CV)"
domain: fija
bounded_context: crecimiento_vertical
application: Plan Obra 2.0 / HubLean
version: "2.1.0"
status: "APROBADO"
permission_db_id: 100
route: "/cableadoedificios"
controller: "controllers/cf_crecimiento_vertical/C_crecimiento_vertical.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-046"
participants:
  - "GESTOR DE OBRA / INTEGRATEL (ID: 92 - TDP)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT / EXPEDIENTES (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "ROBOTOC / ROBOTSAP / SAP ERP"
  - "FIRMANTES DIGITALES (4 NIVELES)"
  - "GESTIÓN ECONÓMICA (GETEC)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Gestión de Obras de Cableado de Edificios / Crecimiento Vertical (CV)

> **Identificador del Flujo:** `FL-FIJ-RT-CABLEADO_EDIFICIOS` (Alias Macro: `FLUJO-FIJ-EDIFICIOS`)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `crecimiento_vertical`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `cf_crecimiento_vertical/C_crecimiento_vertical.php`  
> **Permiso ID:** `100` | **Ruta:** `/cableadoedificios`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-046`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `APROBADO (Homologado con Plan de Obra 2.0 y Estados Reales SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestión de Obras de Cableado de Edificios / Crecimiento Vertical (CV)** en la ruta `/cableadoedificios`. Gobierna la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend y el impacto en el ciclo de vida del Itemplan a través de sus dos flujos operativos oficiales con sus verdaderos estados de base de datos:

1. **Flujo Regular de Crecimiento Vertical (CV):**
   $$\text{PRE-REGISTRO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN LICENCIA} \longrightarrow \text{EN APROBACIÓN} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$
2. **Flujo para el Pago de Cotización:** Subflujo compensatorio cuando la cotización es rechazada en `PRE-REGISTRO` (Itemplan original cancelado). Genera un nuevo Itemplan con `PO COTIZACIÓN` en `PRE-REGISTRO`, y al atenderse la OC por ROBOTOC/GETEC viaja **directamente a `TERMINADO`**, para luego culminar con carga de expediente de término, circuito de 4 firmas y certificación contable por GETEC.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA / INTEGRATEL TDP**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT**, **ID: 78 - GESTOR VR**, **ROBOTOC / ROBOTSAP**, **FIRMANTES DIGITALES** y **GETEC**).

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../../01_glosario/permisos/fija/perfiles_fija.md).*

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | ROBOTOC / ROBOTSAP | GETEC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Carga Masiva (Excel 18 campos)** | **A / R** | I | I | I | I |
| **2. Cotización MO y MAT** | I | **A / R** | I | I | I |
| **3. Validación Cotización (Aprueba/Rechaza/Devuelve)** | **A / R** | C | I | I | I |
| **4. Atención Creación OC en SAP** | I | I | I | **A / R** (ROBOTOC/GETEC) | **A / R** |
| **5. Ejecución Diseño (10001-3 / DC-BAJA)** | I | **A / R** | I | I | I |
| **6. Entidades Licencia y Voucher Pago** | I | **A / R** | I | I | I |
| **7. Grafo y Asignación Vale de Reserva (VR)** | **A / R** | I | I | **A / R** (ROBOTSAP) | I |
| **8. Liquidación 3 Pasos y Validación 4 Puntos** | I | **A / R** | I | I | I |
| **9. Validación de Obra (Aprobar/Rechazar)** | **A / R** | C | **A** | I | I |
| **10. Edición OC (si difiere monto)** | I | I | I | **A / R** (ROBOTOC) | **A / R** |
| **11. Circuito 4 Firmas Digitales** | **A / R** | **A / R** | I | I | I |
| **12. Atención Certificación SAP** | I | I | I | I | **A / R** |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Flujo Regular de Crecimiento Vertical (CV) con Estados Reales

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

    %% Relaciones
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

## 3. Matriz Oficial de Estados y Transiciones de Itemplan

| # | Flujo | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Módulo / Pantalla Involucrada |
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

## 4. Integración Asíncrona y Sistemas Externos

* **ROBOTOC / ROBOTSAP:** Creación y Edición de OC automáticas y asignación de Vale de Reserva (VR) a la PO de materiales.
* **SAP ERP:** Pedidos de compra, imputaciones Capex/Opex y códigos de certificación contable.
* **GETEC (Gestión Económica TDP):** Atención masiva y registro final de certificaciones contables.
* **AWS MSK (FastData / Kafka):** Tópicos para eventos de avance del Itemplan.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

* **Lógica Transaccional Backend Legacy:** Inspección física del controlador `cf_crecimiento_vertical/C_crecimiento_vertical.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
* **Propuesta TO-BE:** Microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Crear / Actualizar / Consultar | `itemplan`, `idEstadoPlan`, `fecha_registro` | Control de estado de avance: PRE-REGISTRO, DISEÑO, EN LICENCIA, EN APROBACIÓN, EN OBRA, TERMINADO, EN CERTIFICACIÓN, CERTIFICADO |
| `planobra_po` | Crear / Actualizar | `codigo_po`, `itemplan`, `flg_tipo_area`, `costo_total` | Control de POs de MO, MAT, Diseño (`10001-3`/`DC-BAJA`) y PO COTIZACIÓN |
| `solicitud_orden_compra` | Crear / Actualizar | `id_solicitud`, `itemplan`, `tipo_solicitud`, `estado` | Creación, Edición y Certificación de OC |
| `expediente_final` | Crear / Actualizar | `id_expediente`, `itemplan`, `estado_validacion`, `path_archivo` | Evidencias As-Built y sustento de cotización |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/cableadoedificios)
SELECT ip.itemplan, ip.idEstadoPlan, ep.estadoPlanDesc, ip.fecha_registro
FROM itemplan ip
INNER JOIN estado_plan ep ON ip.idEstadoPlan = ep.idEstadoPlan
WHERE ip.itemplan = 'IP-2026-CV-0001';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación, Empresa Asociada (`TDP` para Gestor Integratel) y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.
- **[`RN-FIJ-016`](../../../../01_glosario/reglas_negocio/fija.md):** Parámetros de Diseño y Carga Masiva en Cableado de Edificios (partidas `10001-3` y `DC-BAJA`).
- **[`RN-FIJ-019`](../../../../01_glosario/reglas_negocio/fija.md):** Los 4 Puntos de Control Obligatorios para Liquidar Obra (confirmación de POs MO/MAT y evidencias).
- **[`RN-FIJ-020`](../../../../01_glosario/reglas_negocio/fija.md):** Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación (4 niveles obligatorios).

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (`BACKdespliegue_fija`).

Para el procedimiento detallado oficial paso a paso (9.1 al 9.14) con campos del formato Excel, baremo de diseño y estados de solicitudes, consultar el archivo canónico del dominio:
* [`02_contexto/flujos/fija/cableado_edificios.md`](../../cableado_edificios.md)