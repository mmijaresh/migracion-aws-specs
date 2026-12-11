---
flow_id: FLUJO-FIJ-MAYORISTA
name: Flujo Oficial de Gestión de Obras de Mayorista
domain: fija
bounded_context: mayorista
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
participants:
  - Gestor Integratel (TDP)
  - EECC (Empresa Colaboradora)
  - HubLean (Sistema Orquestador)
  - ROBOTOC / ROBOTSAP / GETEC / SAP ERP
  - SIROPE (Sistema de Redes Ópticas y Planta Externa)
  - Firmantes Digitales (Jefe EECC, Supervisor Integratel, Jefe TDP, Gerente TDP)
child_stories:
  - "HU-FIJ-043"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-013
  - RN-FIJ-015
  - RN-FIJ-019
  - RN-FIJ-020
---

# Flujo Oficial de Gestión de Obras de Mayorista

> **Identificador del Flujo:** `FLUJO-FIJ-MAYORISTA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mayorista`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE MAYORISTA (Versión 1.0 / 2.0)`  
> **Historias Vinculadas:** `HU-FIJ-043` (Gestión y Validación de Cotizaciones Mayoristas y PEX)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar el ciclo de vida operacional, transaccional y contable de las obras de **Mayorista**, correspondiente a proyectos de compartición pasiva, interconexión de redes y provisión mayorista de fibra óptica para operadores de telecomunicaciones terceros (Wholesale / B2B).

Este flujo cuenta con particularidades operativas clave dentro del dominio de Red Fija:
1. **Asignación Mandatoria de Imputación Contable (`RN-FIJ-015`):** Durante la validación de cotización, el gestor de Integratel debe asociar obligatoriamente la estructura financiera de SAP ERP: elemento `PEP / Combinatoria` (Capex: PEP / Opex: Combinatoria) para las Posiciones de Orden (POs) de Mano de Obra y Materiales, junto con el código de `Grafo`. Sin estos datos, la solicitud de Creación de OC queda bloqueada.
2. **Validación Bidireccional con SIROPE (`RN-FIJ-013`):** Requiere verificación de factibilidad y construcción en SIROPE: **Estado 3 (Enlace Físico Construido)** para la ejecución de diseño y **Estado 4 (Conectividad y Potencia Óptica Conforme)** para la validación final del expediente de término.
3. **Diseño de Complejidad Media:** Generación automática de la PO de diseño bajo la partida homologada `10001-3` (DISEÑO COMPLEJIDAD MEDIA).
4. **Ciclo Completo de Hitos de Despliegue:** Gestión de licencias municipales (FUITT o expediente técnico), asignación de Vale de Reserva (VR) de materiales y liquidación en 3 fases con verificación de 4 puntos de control (`RN-FIJ-019`).

El ciclo de vida del Itemplan transita rigurosamente por los siguientes estados:
$$\text{PRE-REGISTRO} \longrightarrow \text{DISEÑO} \longrightarrow \text{EN LICENCIA} \longrightarrow \text{EN APROBACIÓN} \longrightarrow \text{EN OBRA} \longrightarrow \text{TERMINADO} \longrightarrow \text{EN CERTIFICACIÓN} \longrightarrow \text{CERTIFICADO}$$

*(Nota: En caso de marcarse "No requiere licencia" o "No requiere material", el flujo optimiza las compuertas transitando directamente a `EN APROBACIÓN` o `EN OBRA` correspondientemente).*

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización RPA (ROBOTOC / ROBOTSAP)**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0**, **SIROPE** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Etapa | Gestor Integratel | EECC Contratista | HubLean Core | ROBOTOC / GETEC | Firmantes Digitales | SIROPE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **9.1 Registro de Obra** | **A / R** | I | **R** (Genera Itemplan PRE-REGISTRO) | I | I | I |
| **9.2 Cotización de la Obra** | C (Envía a EECC) | **A / R** (Carga montos/archivo) | **R** (Registra cotización) | I | I | I |
| **9.3 Validación de Cotización** | **A / R** (Asigna PEP/Grafo) | C | **R** (Valida RN-FIJ-015) | I | I | I |
| **9.4 Generación Solicitud Creación OC**| I | I | **A / R** (Crea Solicitud PENDIENTE) | I | I | I |
| **9.5 Atención Solicitud Creación OC** | I | I | **R** (Transiciona a DISEÑO) | **A / R** (SAP / Atención Masiva) | I | I |
| **9.6 Ejecución de Diseño** | I | **A / R** | **R** (Genera PO 10001-3 -> EN LICENCIA) | I | I | **C** (Estado 3) |
| **9.7 Ejecución de Entidades Licencia** | I | **A / R** (FUITT/Voucher) | **R** (Transiciona a EN APROBACIÓN) | I | I | I |
| **9.8 Atención Vale de Reserva (VR)** | **C / R** (Asigna VR) | I | **R** (Transiciona a EN OBRA) | **A / R** (ROBOTSAP) | I | I |
| **9.9 Liquidación de Obra (3 Pasos)** | I | **A / R** (POs + 100% + Expe) | **R** (Valida 4 puntos -> TERMINADO) | I | I | I |
| **9.10 Validación de la Obra** | **A / R** | C | **R** (Dispara solicitudes OC) | I | I | **C** (Estado 4) |
| **9.11 Solicitud Edición OC** | I | I | **A / R** (Evalúa diferencias) | I | I | I |
| **9.12 Solicitud Certificación OC** | I | I | **A / R** (Crea EN ESPERA DE ACTA) | I | I | I |
| **9.13 Atención Solicitud Edición OC** | I | I | **R** (Actualiza a ATENDIDO) | **A / R** (SAP / Atención Masiva) | I | I |
| **9.14a Circuito de Firmas Digitales** | C | C | **R** (Valida orden jerárquico) | I | **A / R** (4 Niveles) | I |
| **9.14b Atención Solicitud Certificación**| I | I | **R** (Transiciona a CERTIFICADO) | **A / R** (Asigna Cód. Certificación) | I | I |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Negocio End-to-End (Flowchart Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel (TDP)"]
        start_may(["🟢 Inicio: Registro de Obra Mayorista"])
        act_reg_may["📋 9.1 Formulario 'Registro de Itemplan'<br>• Proyecto, Subproyecto, Coordenadas X/Y<br>• Central, Jefatura, Zonal, EECC<br>• Indicador Único y Nombre del Plan"]
        act_env_eecc["📋 9.2 Envía a Cotizar<br>Módulo 'Registro de Cotización Red' → 'Enviar a EECC'"]
        act_val_cot["📋 9.3 'Validar Cotización Mayorista'<br>• Revisión montos MO/MAT y archivo de sustento"]
        gw_val_cot{"❓ Decisión Gestor:<br>¿Validar Cotización?"}
        act_asig_pep["📋 9.3 Imputación Presupuestal Obligatoria:<br>• Asignación PEP/Combinatoria a POs MO/MAT<br>• Asignación de Grafo Contable (RN-FIJ-015)"]
        act_val_obra["📋 9.10 'Bandeja de Validación de Obras'<br>• Descarga Expe_Termino (Files)<br>• Valida montos MO y SIROPE Estado 4"]
        gw_val_obra{"❓ ¿Aprobar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_cotizar["📋 9.2 Carga de Cotización en 'Registro Cotización Red':<br>• Monto MO manual + Monto MAT manual<br>• Adjunto de archivo cotización y 'Enviar cotización'"]
        act_ejec_dis["📋 9.6 Ejecución de Diseño ('Gestión de Obra'):<br>• Esfera Diseño: Carga PO MO y MAT<br>• Modal: Marca Licencias, Expe .rar, uso de materiales"]
        gw_chk_lic{"❓ ¿Requiere Licencia?"}
        act_lic["📋 9.7 Esfera 'Licencia':<br>• Marca FUITT / Expediente técnico<br>• Registra datos entidad y voucher de pago"]
        gw_chk_mat{"❓ ¿Requiere Material?"}
        act_ejec_campo["📋 Ejecución Física en Campo"]
        act_liq_a["📋 9.9a Liquidar PO MO manual<br>('Detalle Itemplan' → 'Liquidar PO MO')"]
        act_liq_b["📋 9.9b Pre Liquidado ('Gestión'):<br>• Porcentaje al 100%<br>• Carga Reflectometría y Perfil PDF"]
        act_liq_c["📋 9.9c Esfera 'Terminado':<br>Adjunta Expediente de Término de Obra"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_prereg["🏷️ Estado Itemplan: PRE-REGISTRO<br>(Código ej: 26-2382336667)"]
        st_cancelado(["🔴 Estado Itemplan: CANCELADO"])
        act_gen_sol_oc["📋 9.4 Generación Solicitud CREACIÓN OC<br>(Código ej: 2026-06-00156 | Estado: PENDIENTE)"]
        st_diseno["🏷️ Estado Itemplan: DISEÑO"]
        act_gen_po_dis["📋 9.6 Genera PO Diseño Automática:<br>Partida 10001-3 Complejidad Media (Validada)"]
        st_licencia["🏷️ Estado Itemplan: EN LICENCIA"]
        st_en_aprob["🏷️ Estado Itemplan: EN APROBACIÓN"]
        st_en_obra["🏷️ Estado Itemplan: EN OBRA"]
        gw_val_4pts{"❓ 9.9c Validación Interna 4 Puntos:<br>1. ¿Estaciones al 100%?<br>2. ¿Sin VR pendiente?<br>3. ¿Todas PO MO liquidadas?<br>4. ¿Sin PO MAT por anular?"}
        st_terminado["🏷️ Estado Itemplan: TERMINADO"]
        gw_check_dif{"❓ 9.11 ¿Monto Creación OC<br>≠ Monto Liquidación?"}
        act_sol_edit["📋 9.11 Solicitud EDICIÓN OC<br>(Estado: PENDIENTE)"]
        act_sol_cert["📋 9.12 Solicitud CERTIFICACIÓN OC<br>(Estado: EN ESPERA DE ACTA)"]
        gw_sync_cert{"❓ ¿4 Firmas Digitales OK<br>y Edición OC Atendida?"}
        st_en_cert["🏷️ Estado Itemplan: EN CERTIFICACIÓN"]
        st_certificado["🏷️ Estado Itemplan: CERTIFICADO"]
    end

    subgraph sub_rpa ["Actor: ROBOTOC / ROBOTSAP / GETEC / SAP ERP"]
        act_rpa_crear_oc["📋 9.5 Creación y Atención de OC en SAP:<br>• Descarga Reporte CAPEX/OPEX<br>• Atención Masiva: Cesta, OC y Monto SAP<br>(Solicitud pasa a ATENDIDO)"]
        act_rpa_vr["📋 9.8 ROBOTSAP / Gestor Integratel:<br>Asigna Vale de Reserva (VR) a PO de Materiales"]
        act_rpa_edit_oc["📋 9.13 Atención de Edición OC en SAP:<br>• Actualización de OC en SAP<br>• Atención Masiva: OC y Monto SAP<br>(Solicitud pasa a ATENDIDO)"]
        act_rpa_cert_oc["📋 9.14b Asignación Cód. Certificación SAP:<br>• Registro en SAP ERP<br>• Atención Masiva: Código Certificación<br>(Solicitud pasa a ATENDIDO)"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 9.14a Circuito de Firmas Digitales:<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
    end

    start_may --> act_reg_may
    act_reg_may --> st_prereg
    st_prereg --> act_env_eecc
    act_env_eecc --> act_cotizar
    act_cotizar --> act_val_cot
    act_val_cot --> gw_val_cot

    gw_val_cot -->|"Rechaza"| st_cancelado
    gw_val_cot -->|"Devuelve"| act_cotizar
    gw_val_cot -->|"Aprueba"| act_asig_pep

    act_asig_pep --> act_gen_sol_oc
    act_gen_sol_oc --> act_rpa_crear_oc
    act_rpa_crear_oc --> st_diseno

    st_diseno --> act_ejec_dis
    act_ejec_dis --> act_gen_po_dis
    act_gen_po_dis --> gw_chk_lic

    gw_chk_lic -->|"Requiere Licencia"| st_licencia
    st_licencia --> act_lic
    act_lic --> st_en_aprob

    gw_chk_lic -->|"No Requiere Licencia"| st_en_aprob

    st_en_aprob --> gw_chk_mat
    gw_chk_mat -->|"Requiere Material"| act_rpa_vr
    act_rpa_vr --> st_en_obra

    gw_chk_mat -->|"No Requiere Material"| st_en_obra

    st_en_obra --> act_ejec_campo
    act_ejec_campo --> act_liq_a
    act_liq_a --> act_liq_b
    act_liq_b --> gw_val_4pts

    gw_val_4pts -->|"4 Puntos Conformes"| act_liq_c
    act_liq_c --> st_terminado

    st_terminado --> act_val_obra
    act_val_obra --> gw_val_obra

    gw_val_obra -->|"Rechazar"| st_en_obra
    gw_val_obra -->|"Aprobar (Terminar obra)"| gw_check_dif
    gw_val_obra -->|"Aprobar (Terminar obra)"| act_sol_cert

    gw_check_dif -->|"SI (Hay diferencia)"| act_sol_edit
    gw_check_dif -->|"NO (Sin diferencia)"| gw_sync_cert

    act_sol_edit --> act_rpa_edit_oc
    act_rpa_edit_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert -->|"Requisitos Cumplidos"| st_en_cert
    st_en_cert --> act_rpa_cert_oc
    act_rpa_cert_oc --> st_certificado
    st_certificado --> end_node(["🔴 Fin: Obra Mayorista Certificada"])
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
    participant SIR as Sistema SIROPE
    participant RPA as ROBOTOC / ROBOTSAP / GETEC
    participant SAP as SAP ERP
    actor Firm as Firmantes Digitales

    Note over Gestor,Core: 9.1 Registro de Obra Mayorista
    Gestor->>UI: 1. Completa formulario en "Registro de Itemplan"
    UI->>Core: 2. POST /api/v1/obras/mayorista (datos, coordenadas, sustento)
    Core->>Core: 3. Valida y genera Itemplan (ej: 26-2382336667) en estado PRE-REGISTRO
    Core-->>UI: 4. Retorna código Itemplan generado

    Note over Gestor,EECC: 9.2 Cotización de la Obra
    Gestor->>UI: 5. "Registro de Cotización Red" -> Pulsa "Enviar a EECC"
    EECC->>UI: 6. Consulta Itemplan -> Clic "Editar" -> Carga Monto MO, Monto MAT y archivo
    EECC->>UI: 7. Pulsa "Enviar cotización"
    UI->>Core: 8. POST /api/v1/cotizaciones/mayorista (montos + adjunto)
    Core-->>UI: 9. Cotización registrada (Itemplan en PRE-REGISTRO)

    Note over Gestor,Core: 9.3 Validación Cotización & 9.4 Solicitud Creación OC
    Gestor->>UI: 10. Ingresa a "Validar Cotización Mayorista", revisa montos y archivo
    Gestor->>UI: 11. Imputa PEP/Combinatoria a POs MO/MAT y Grafo (RN-FIJ-015) -> Pulsa "Aprobar"
    UI->>Core: 12. PUT /api/v1/cotizaciones/mayorista/aprobar (PEP, Grafo)
    Core->>Core: 13. Genera Solicitud CREACIÓN OC (ej. 2026-06-00156) en estado PENDIENTE
    Core-->>UI: 14. Confirma aprobación (Itemplan en PRE-REGISTRO)

    Note over RPA,Core: 9.5 Atención Solicitud Orden de Compra
    RPA->>UI: 15. Descarga "Reporte de Órdenes de Compra CAPEX/OPEX"
    RPA->>SAP: 16. Gestiona creación de OC y Cesta con imputación PEP/Grafo
    SAP-->>RPA: 17. Retorna Cesta y Nro OC SAP
    RPA->>UI: 18. Carga archivo en "Atención Masiva" (Solicitud, Cesta, OC, Monto SAP)
    UI->>Core: 19. POST /api/v1/oc/atencion-masiva
    Core->>Core: 20. Solicitud Creación OC pasa a ATENDIDO -> Itemplan transiciona a DISEÑO
    Core-->>UI: 21. Notifica estado DISEÑO actualizado

    Note over EECC,SIR: 9.6 Ejecución de Diseño & Validación SIROPE Estado 3
    SIR-->>Core: 22. Valida conformidad SIROPE Estado 3 (Enlace Físico Construido)
    EECC->>UI: 23. "Gestión de obra" -> Esfera "Diseño" -> Carga PO MO y MAT -> "Aprobar"
    EECC->>UI: 24. Modal: Selecciona Licencias, carga Expediente .rar e indica Materiales
    UI->>Core: 25. POST /api/v1/diseno/mayorista/aprobar
    Core->>Core: 26. Genera PO 10001-3 Complejidad Media (576.96) -> Transiciona a EN LICENCIA
    Core-->>UI: 27. Confirma PO diseño generada

    Note over EECC,Core: 9.7 Ejecución de Licencias & 9.8 Vale de Reserva (VR)
    EECC->>UI: 28. Esfera "Licencia" -> Marca FUITT/Expediente, entidad y voucher de pago
    UI->>Core: 29. PUT /api/v1/licencias/atender -> Itemplan transiciona a EN APROBACIÓN
    RPA->>UI: 30. ROBOTSAP/Gestor asigna Vale de Reserva (VR) a PO de Materiales
    UI->>Core: 31. POST /api/v1/materiales/asignar-vr -> Itemplan transiciona a EN OBRA

    Note over EECC,Core: 9.9 Liquidación de la Obra (Pasos a, b, c)
    EECC->>UI: 32. Paso a: "Detalle Itemplan" -> "Liquidar PO MO" (edita cantidades)
    EECC->>UI: 33. Paso b: "Gestión" -> Esfera "Pre Liquidado" -> 100% + PDFs Reflectometría y Perfil -> "Liquidar"
    Core->>Core: 34. Paso c: Valida 4 puntos internos (100%, sin VR pdte, POs MO liquidadas, sin MAT por anular)
    EECC->>UI: 35. Esfera "Terminado" -> Adjunta Expediente de Término de Obra
    UI->>Core: 36. POST /api/v1/liquidaciones/mayorista/terminar -> Itemplan pasa a TERMINADO

    Note over Gestor,SIR: 9.10 Validación de Obra & 9.11-9.12 Solicitudes OC
    SIR-->>Core: 37. Valida SIROPE Estado 4 (Conectividad y Potencia Conforme)
    Gestor->>UI: 38. "Bandeja de Validación de Obras", descarga Expe_Termino -> Clic "Editar" -> Pulsa "Terminar obra"
    UI->>Core: 39. PUT /api/v1/obras/mayorista/terminar
    alt ¿Monto Creación OC != Monto Liquidación Final? (9.11)
        Core->>Core: 40. Genera Solicitud EDICIÓN OC en estado PENDIENTE
    end
    Core->>Core: 41. Genera Solicitud CERTIFICACIÓN OC en estado EN ESPERA DE ACTA (9.12)
    Core-->>UI: 42. Confirma validación y solicitudes generadas

    opt Si se generó Solicitud Edición OC (9.13)
        Note over RPA,Core: 9.13 Atención de Solicitud Edición OC
        RPA->>UI: 43. Descarga Reporte CAPEX/OPEX (Pendientes Edición)
        RPA->>SAP: 44. Actualiza montos de OC en SAP
        RPA->>UI: 45. Carga archivo en "Atención Masiva" (Solicitud, OC, Monto SAP)
        UI->>Core: 46. POST /api/v1/oc/atencion-masiva-edicion
        Core->>Core: 47. Solicitud Edición OC pasa a ATENDIDO
    end

    Note over Firm,Core: 9.14a Circuito de Firmas Digitales
    Firm->>UI: 48. Suscriben en orden: Jefe EECC -> Supervisor -> Jefe TDP -> Gerente TDP
    UI->>Core: 49. POST /api/v1/certificaciones/firmar (nivel)
    Core->>Core: 50. Con 4 firmas OK y Edición atendida -> Solicitud Certificación pasa a PENDIENTE
    Core->>Core: 51. Itemplan transiciona a EN CERTIFICACIÓN

    Note over RPA,Core: 9.14b Asignación Código de Certificación
    RPA->>SAP: 52. Registra certificación contable en SAP
    SAP-->>RPA: 53. Emite Código de Certificación SAP
    RPA->>UI: 54. Carga archivo en "Atención Masiva" (Solicitud, Cód. Certificación)
    UI->>Core: 55. POST /api/v1/certificaciones/atender
    Core->>Core: 56. Solicitud Certificación pasa a ATENDIDO -> Itemplan transiciona a CERTIFICADO
    Core-->>UI: 57. Confirma cierre total de la obra Mayorista
```

---

## 3. Procedimiento Detallado por Etapas (Secciones 9.1 a 9.14)

### 9.1 Registro de Obra
* **Objetivo:** Registrar una nueva obra de infraestructura mayorista y dar apertura al expediente digital.
* **Entradas:** Proyecto, subproyecto, coordenadas geoespaciales y sustento técnico.
* **Actividades:** Registrar los datos en el formulario del sistema, adjuntar documentos y guardar la solicitud.
* **Salidas:** Código Itemplan creado (ejemplo: `26-2382336667`).
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan” por parte de un usuario de Integratel, el cual sirve para dar seguimiento a la obra en sus diferentes estados y etapas.
  Para el registro de obras de Mayorista es necesario que el gestor (Integratel) ingrese al módulo **“Registro de Itemplan”**. Dentro se tendrá que completar un formulario con los siguientes campos:

  | Campo de Entrada | Tipo de Control UI | Obligatoriedad | Regla / Origen de Datos |
  | :--- | :--- | :---: | :--- |
  | **FASE** | Campo automático / Solo lectura | Obligatorio | Año en curso (ejemplo: `2026`). |
  | **PROYECTO** | Menú desplegable | Obligatorio | Catálogo maestro de proyectos de red fija (`MAYORISTA`). |
  | **SUBPROYECTO** | Menú desplegable | Obligatorio | Tipologías autorizadas para provisión a terceros. |
  | **UBICACIÓN DE COORDENADAS X Y** | Mapa interactivo / Entrada | Obligatorio | Posicionamiento del nodo/enlace en el visor GIS. |
  | **CENTRAL** | Menú desplegable | Obligatorio | Según la ubicación seleccionada se asigna el MDF asociado. |
  | **JEFATURA** | Campo automático | Obligatorio | Toma valor heredado del MDF / Central seleccionada. |
  | **ZONAL** | Campo automático | Obligatorio | Toma valor territorial del MDF. |
  | **EMPRESA COLABORADORA** | Menú desplegable | Obligatorio | Toma valor asignado según la central/MDF. |
  | **COORDENADAS X** | Campo de visualización | Obligatorio | Coordenada Este / Longitud calculada. |
  | **COORDENADAS Y** | Campo de visualización | Obligatorio | Coordenada Norte / Latitud calculada. |
  | **EMPRESA ELÉCTRICA** | Menú desplegable | Obligatorio | Concesionaria eléctrica de la zona para apoyos/postes. |
  | **INDICADOR (CÓDIGO ÚNICO)** | Texto libre | Obligatorio | Identificador del enlace o cliente mayorista. |
  | **NOMBRE DEL PLAN** | Texto libre | Obligatorio | Descripción o nombre de la obra mayorista. |
  | **FECHA DE INICIO** | Selector de fecha | Obligatorio | Fecha estimada de inicio de actividades. |
  | **FECHA PREV. EJECUCIÓN** | Selector de fecha | Obligatorio | Fecha estimada de término según SLA del subproyecto. |
  | **REQUIERE COTIZACIÓN** | Selector de opciones | Obligatorio | `Si`: seguir flujo normal / `No`: generar solicitud manual. |
  | **ARCHIVO DE COTIZACIÓN** | Carga de archivo | Obligatorio | Documento técnico con la necesidad del operador tercero. |

  Una vez completado el formulario, el gestor debe guardar los datos y aceptar la creación del Itemplan. Se generará el código Itemplan (ejemplo `26-2382336667`) en estado **`PRE-REGISTRO`**.

---

### 9.2 Cotización de la Obra
* **Objetivo:** Obtener la propuesta económica de mano de obra y materiales por parte de la contratista.
* **Entradas:** Itemplan generado en estado `PRE-REGISTRO`.
* **Actividades:** El gestor deriva a cotización y la EECC registra los montos económicos y adjunta su sustento.
* **Salidas:** Cotización económica registrada con desglose de montos.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  1. Una vez generado el Itemplan, el gestor debe enviar a cotizar la obra con la empresa colaboradora. Para ello debe dirigirse al módulo **“Registro de Cotización Red”**, consultar el Itemplan y accionar el botón **“Enviar a EECC”**.
  2. En el mismo módulo, la empresa colaboradora consulta el Itemplan para cotizar la obra. Se visualizará el Itemplan y deberá accionar el botón **“Editar”**.
  3. En esta sección se deben colocar de forma manual los valores en los campos correspondientes:
     - **MONTO MO:** Monto estimado de Mano de Obra.
     - **MONTO MAT:** Monto estimado de Materiales.
     - **Archivo de Cotización:** Carga del archivo sustentatorio con el detalle (`.pdf`, `.doc`, `.xlsx`, `.zip`, `.ppt`).
  4. Una vez guardada la información, se habilitará el botón **“Enviar cotización”**. La EECC debe accionar dicho botón para remitir la cotización al gestor responsable. El Itemplan permanece en estado **`PRE-REGISTRO`**.

---

### 9.3 Validación de Cotización
* **Objetivo:** Validar la propuesta económica y realizar la imputación presupuestal obligatoria de SAP.
* **Entradas:** Cotización enviada por la EECC y archivo de sustento.
* **Actividades:** El gestor evalúa la cotización y decide Aprobar, Devolver o Rechazar.
* **Salidas:** Propuesta aprobada con imputación contable, devuelta a contratista o cancelada.
* **Estado Resultante del Itemplan:** `PRE-REGISTRO` (o `CANCELADO` si rechaza)
* **Detalle Operativo:**
  Una vez que la empresa colaboradora cotizó y envió la información, el gestor debe ingresar al módulo **“Validar Cotización Mayorista”**, consultar el Itemplan y revisar minuciosamente los montos junto con el archivo adjunto para decidir:
  * **Aprueba:** En esta sección se desplegará un panel de imputación contable directa al Itemplan:
    - **Datos Presupuestales:** Imputación de código `PEP` (para fondos Capex) o `Combinatoria` (para fondos Opex) para las Posiciones de Orden de Mano de Obra (`PO_MO`) y Materiales (`PO_MAT`).
    - **Grafo:** Imputación obligatoria del código de Grafo contable (`RN-FIJ-015`).
    Con estos datos validados, el sistema continúa el flujo y genera la solicitud de creación de OC.
  * **Devuelve:** Devuelve el Itemplan a la bandeja de "Registro de Cotización Red" de la EECC para correcciones de metrados o montos.
  * **Rechaza:** Cancela definitivamente el Itemplan, transicionándolo a estado `CANCELADO` y culminando el flujo de la obra.

---

### 9.4 Generación de Solicitud Creación Orden de Compra
* **Objetivo:** Solicitar la emisión formal de la Orden de Compra en SAP ERP vinculando la estructura contable.
* **Entradas:** Cotización aprobada con PEP/Grafo desde "Validar Cotización Mayorista".
* **Actividades:** HubLean genera automáticamente la solicitud de OC.
* **Salidas:** Solicitud de Creación OC en estado `PENDIENTE` (ejemplo: `2026-06-00156`).
* **Estado Resultante del Itemplan:** `PRE-REGISTRO`
* **Detalle Operativo:**
  Cuando el gestor aprueba la cotización e imputa la estructura PEP/Grafo, HubLean genera un código de solicitud de **CREACIÓN OC** bajo correlativo anual (ejemplo: `2026-06-00156`) en estado **`PENDIENTE`**.
  Este código de solicitud queda en cola de atención para que el robot de automatización (**ROBOTOC**) o el equipo de Gestión Económica (**GETEC**) tramite la creación de la OC en SAP ERP.

---

### 9.5 Atención de Solicitud Orden de Compra
* **Objetivo:** Crear y registrar la Orden de Compra en SAP ERP, transitando el Itemplan a fase de diseño.
* **Entradas:** Solicitud de Creación OC en estado `PENDIENTE`.
* **Actividades:** ROBOTOC o GETEC crea la OC en SAP y registra la atención masiva en HubLean.
* **Salidas:** OC SAP creada, Cesta presupuestal asignada y solicitud atendida.
* **Estado Resultante del Itemplan:** `DISEÑO`
* **Detalle Operativo:**
  1. ROBOTOC o GETEC descarga de HubLean el **“Reporte de Órdenes de Compra CAPEX/OPEX”** y filtra los casos pendientes de creación de OC.
  2. En SAP ERP se procesa la creación de la OC y Cesta imputando la estructura PEP y Grafo definidos en el hito 9.3.
  3. Una vez creadas las órdenes de compra en SAP, ROBOTOC o GETEC ingresa a HubLean, accede a la opción de **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el detalle de atención:
     $$\text{[cód. Solicitud – cesta – orden de compra – monto SAP]}$$
  4. La solicitud de creación de OC transiciona a estado **`ATENDIDO`**.
  5. Con esta confirmación, el Itemplan pasa automáticamente al estado **`DISEÑO`**.

---

### 9.6 Ejecución de Diseño
* **Objetivo:** Generar el expediente de diseño de ingeniería y registrar las licencias requeridas.
* **Entradas:** OC atendida en SAP y verificación de factibilidad en SIROPE (**Estado 3: Enlace Físico Construido**, conforme a `RN-FIJ-013`).
* **Actividades:** Cargar POs de mano de obra y materiales, adjuntar expediente técnico y aprobar diseño.
* **Salidas:** Expediente de diseño aprobado y PO de diseño complejidad media generada.
* **Estado Resultante del Itemplan:** `EN LICENCIA` (o salta a `EN APROBACIÓN` si marca "No requiere licencia")
* **Detalle Operativo:**
  1. Con el Itemplan en estado `DISEÑO`, la empresa colaboradora debe ingresar al módulo **“Gestión de obra”**, consultar el Itemplan y accionar el botón **“Gestión”** ubicado en la columna de acción.
  2. Ingresa a la esfera interactiva de **“Diseño”** para cargar las POs de Mano de Obra y Materiales necesarias para la ejecución técnica.
  3. Tras la carga, presiona el botón **“Aprobar”** para desplegar el modal de ejecución de diseño.
  4. En este modal se debe:
     - Marcar las entidades a las cuales se solicitará la licencia municipal o provincial (o marcar la casilla **NO REQUIERE LICENCIA**).
     - Cargar el archivo **“Expediente diseño”** en formato comprimido `.rar` (conteniendo metrados, planos de tendido, fotos de postes/cámaras y documentación técnica).
     - Indicar si el proyecto requiere el uso y despacho de materiales.
  5. Al aceptar, el sistema genera de forma automática la **PO de Diseño Complejidad Media** (configurada desde el mantenimiento de subproyectos) en estado `VALIDADO`:

  | CÓDIGO PARTIDA | PARTIDA | TIPO | BAREMO | PRECIARIO | CANTIDAD | TOTAL (S/) | ESTADO |
  | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **10001-3** | **DISEÑO COMPLEJIDAD MEDIA** | CELADOR | 24 | 24.04 | 1 | **576.96** | Validado |

  Si la obra requiere licencias, el Itemplan pasa al estado **`EN LICENCIA`**; de lo contrario, transiciona directamente a **`EN APROBACIÓN`**.

---

### 9.7 Ejecución de Entidades de Licencia
* **Objetivo:** Tramitar los permisos de despliegue ante las municipalidades y entidades competentes.
* **Entradas:** Diseño aprobado y entidades de fiscalización identificadas.
* **Actividades:** Registrar número de trámite, sustento documental y comprobantes de pago de tasas.
* **Salidas:** Licencias gestionadas con comprobantes de pago registrados.
* **Estado Resultante del Itemplan:** `EN APROBACIÓN`
* **Detalle Operativo:**
  *(Este paso se omite automáticamente si en el hito 9.6 se marcó "No requiere licencia").*  
  Estando en estado `EN LICENCIA`, la EECC debe:
  1. Acceder al botón de **“Gestión”** y dirigirse a la esfera de **“Licencia”**.
  2. Presionar el botón del icono de visualización (*“ojito”*) para clasificar el tipo de trámite de la PO de Licencia: **FUITT** o **Expediente Técnico**.
  3. Registrar la información detallada de la entidad (tipo de entidad, evidencia documental, ubicación geográfica y fechas límite).
  4. Una vez efectuado el abono de las tasas administrativas, adjuntar por cada entidad el comprobante o **voucher de pago**.
  5. Al completar los registros de pago, el Itemplan pasa inmediatamente al estado **`EN APROBACIÓN`**.

---

### 9.8 Atención Vale de Reserva (VR)
* **Objetivo:** Reservar y despachar los materiales de almacén vinculados al proyecto mayorista.
* **Entradas:** PO de Materiales con imputación contable asociada.
* **Actividades:** Asignar Vale de Reserva (VR) en SAP a la PO de materiales.
* **Salidas:** Vale de Reserva asignado y habilitado para retiro en almacén.
* **Estado Resultante del Itemplan:** `EN OBRA`
* **Detalle Operativo:**
  *(Este paso se omite si se marcó "No requiere material", pasando directo a `EN OBRA`).*  
  1. Con el Itemplan en estado `EN APROBACIÓN`, el sistema confirma que la PO de materiales tome la imputación `PEP1 - PEP2 - Grafo` configurada en la validación.
  2. El robot de automatización **ROBOTSAP** o un usuario responsable de Integratel asigna a la PO de materiales el **Vale de Reserva (VR)** oficial emitido desde SAP.
  3. Con el VR asignado, el Itemplan transiciona al estado **`EN OBRA`**, habilitando a la contrata para retirar materiales e iniciar los trabajos físicos de tendido y empalme.

---

### 9.9 Liquidación de la Obra
* **Objetivo:** Registrar la ejecución final de partidas, cargar evidencias de calidad y compilar el expediente de término.
* **Entradas:** Obra ejecutada en campo y enlaces construidos.
* **Actividades:** Liquidación manual de PO MO, liquidación porcentual al 100% y carga del expediente As-Built.
* **Salidas:** Obra pre-liquidada y expediente de término remitido a validación.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo (Proceso en 3 pasos secuenciales):**

  #### a) Liquidación de PO's manual
  La empresa colaboradora ingresa a la consola de **“Detalle Itemplan”**, abre el detalle de las POs de Mano de Obra y hace clic sobre el botón **“Liquidar PO MO”**. En esta vista, la contrata edita la cantidad real ejecutada de las partidas y/o liquida la PO de mano de obra.

  #### b) Liquidación (Gestión)
  La EECC ingresa al módulo de **“Gestión”**, accede a la esfera de **“Pre Liquidado”** y presiona el botón **“Porcentaje”**:
  - Declara y coloca las POs de mano de obra trabajadas al **100%**.
  - Carga de forma obligatoria las evidencias técnicas en formato PDF:
    1. **PRUEBAS REFLECTOMÉTRICAS (PDF)**
    2. **PERFIL (PDF)**
  - Hace clic sobre el botón **“Liquidar”** para confirmar la liquidación técnica de la obra.

  #### c) Carga de Expediente y Validación de 4 Puntos
  Para transicionar a la esfera de terminado, el sistema ejecuta de forma automática una auditoría interna de **4 Puntos de Control Obligatorios (`RN-FIJ-019`)**:
  1. **¿ESTACIONES LIQUIDADAS (100%)?:** Verifica que las áreas de trabajo estén al 100% (paso b).
  2. **¿SIN VALE RESERVA PENDIENTE?:** Valida que todos los materiales cuenten con su respectivo VR atendido.
  3. **¿TODAS PO MO LIQUIDADAS?:** Confirma que todas las órdenes de mano de obra hayan sido liquidadas (paso a).
  4. **¿PO MAT PENDIENTE DE ANULAR?:** Verifica que no existan solicitudes de anulación pendientes en materiales.

  Superada la validación de 4 puntos, la contrata ingresa a la esfera de **“Terminado”** en el módulo de Gestión y adjunta el **Expediente de Término de Obra** (planos As-Built, fotos de empalmes, pruebas OTDR y detalle final). Al guardar, el Itemplan transiciona al estado **`TERMINADO`** y se publica en la Bandeja de Validación de Obras.

---

### 9.10 Validación de la Obra
* **Objetivo:** Auditar la conformidad técnica, documental y de conectividad del expediente mayorista.
* **Entradas:** Expediente de término, montos liquidados y conformidad en SIROPE (**Estado 4: Conectividad y Potencia Óptica Conforme**, según `RN-FIJ-013`).
* **Actividades:** El gestor de Integratel audita las evidencias y aprueba o rechaza la obra.
* **Salidas:** Obra validada para terminación contable o devuelta a campo.
* **Estado Resultante del Itemplan:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza)
* **Detalle Operativo:**
  1. El gestor de Integratel ingresa al módulo **“Bandeja de Validación de Obras”**, donde consulta el Itemplan y descarga el archivo comprimido de evidencias desde el campo files en la columna **“Expe_Termino”**.
  2. Tras auditar los entregables y comprobar el Estado 4 en SIROPE, presiona el botón **“Editar”** para abrir el panel de control de liquidación.
  3. En este panel se visualiza el detalle de las áreas de mano de obra con sus montos acumulados:
     * **Aprobar (“Terminar obra”):** Si la liquidación es conforme, aprueba la obra. El Itemplan permanece en estado **`TERMINADO`**, continuando el flujo y disparando de forma automática las solicitudes de **EDICIÓN OC** (si aplica) y **CERTIFICACIÓN OC**.
     * **Rechazar (“Rechazar”):** Si detecta observaciones técnicas o discrepancias de metrado, devuelve el Itemplan al estado **`EN OBRA`**, obligando a la contratista a reliquidar en campo.

---

### 9.11 Generación de Solicitud Edición Orden de Compra
* **Objetivo:** Ajustar el valor de la Orden de Compra ante discrepancias entre la cotización inicial y la liquidación final.
* **Entradas:** Obra validada en estado `TERMINADO`, monto de Creación OC y monto de liquidación final.
* **Actividades:** Comparación automática de importes monetarios.
* **Salidas:** Solicitud de Edición OC en estado `PENDIENTE` (o ninguna si montos coinciden).
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema evalúa la variación de montos:
  $$\Delta_{\text{monto}} = |\text{Monto Liquidación Final} - \text{Monto Creación OC}|$$
  - Si $\Delta_{\text{monto}} > 0$: El sistema genera automáticamente una solicitud de orden de compra de tipo **EDICIÓN OC** en estado **`PENDIENTE`**.
  - Si $\Delta_{\text{monto}} = 0$: En caso no exista diferencia entre lo cotizado inicialmente y lo liquidado, la solicitud de **EDICIÓN OC no se genera**, avanzando directamente al circuito de certificación.

---

### 9.12 Generación de Solicitud Certificación Orden de Compra
* **Objetivo:** Iniciar formalmente el proceso de certificación presupuestal y suscripción de actas.
* **Entradas:** Obra validada en estado `TERMINADO`.
* **Actividades:** Generación automática de la solicitud de certificación en HubLean.
* **Salidas:** Solicitud de Certificación OC creada en estado `EN ESPERA DE ACTA`.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  De forma automática e inmediata a la validación de la obra (“Terminar obra”), el sistema genera una solicitud de orden de compra de tipo **CERTIFICACIÓN OC** en estado **`EN ESPERA DE ACTA`**.
  Esta solicitud gobernará el proceso de firmas digitales y cambiará de estado dependiendo de si se completa primero el acta digital, la atención de la edición de OC o ambos requisitos.

---

### 9.13 Atención de Solicitud Edición Orden de Compra
* **Objetivo:** Actualizar el valor financiero de la Orden de Compra en SAP ERP para igualar el monto liquidado.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** ROBOTOC o GETEC actualiza la OC en SAP y registra la atención masiva en HubLean.
* **Salidas:** OC actualizada en SAP y solicitud de edición en estado `ATENDIDO`.
* **Estado Resultante del Itemplan:** `TERMINADO`
* **Detalle Operativo:**
  1. ROBOTOC o GETEC descarga el “Reporte de Órdenes de Compra CAPEX/OPEX” de HubLean y filtra los casos pendientes de edición de OC.
  2. En SAP ERP se actualiza el monto de la orden de compra imputando las variaciones autorizadas.
  3. ROBOTOC o GETEC ingresa a HubLean, opción **“Atención Masiva de OC Capex/Opex”**, y carga el archivo de atención:
     $$\text{[cód. Solicitud – orden de compra – monto SAP]}$$
  4. La solicitud de edición OC cambia su estado a **`ATENDIDO`**.

---

### 9.14 Atención de Solicitud Certificación Orden de Compra
* **Objetivo:** Certificar la obra contablemente, registrar el acta suscrita y cerrar el ciclo del proyecto.
* **Entradas:** Solicitud de Certificación OC y firmas digitales de los 4 niveles jerárquicos.
* **Actividades:** Suscripción electrónica de firmas y registro de certificación contable en SAP ERP.
* **Salidas:** Acta con firmas electrónicas completas, código de certificación registrado y expediente cerrado.
* **Estado Resultante del Itemplan:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo (Fase a y Fase b):**

  #### a) Firma Digital
  Una vez generada la solicitud de certificación de OC, el primer paso es realizar el proceso de firmas digitales. Para ello, cada uno de los responsables configurados para el subproyecto debe validar el expediente en la **“Bandeja de Firmas Digitales”** respetando el orden secuencial estricto de **`RN-FIJ-020`**:
  $$\text{1. Jefe EECC} \prec \text{2. Supervisor Integratel} \prec \text{3. Jefe TDP} \prec \text{4. Gerente TDP}$$

  Una vez suscritas las cuatro firmas digitales:
  * **Pasa a `PENDIENTE DE EDICIÓN`:** Si la obra generó solicitud de Edición OC y esta aún no ha sido atendida en SAP.
  * **Pasa a `PENDIENTE`:** Si la solicitud de edición ya fue atendida en SAP (o la obra no requirió edición presupuestal).
  
  **Transición de Estado del Itemplan:** En el momento exacto en que la Solicitud de Certificación pasa al estado `PENDIENTE`, el Itemplan cambia automáticamente su estado a **`EN CERTIFICACIÓN`**.

  #### b) Asignación del código / número de certificación
  Estando la solicitud de certificación en estado **`PENDIENTE`** (con firmas completas y edición resuelta):
  1. GETEC o ROBOTOC procesa la certificación contable en SAP ERP y obtiene el código/número oficial de certificación.
  2. Ingresa a HubLean en la opción de **“Atención Masiva de OC Capex/Opex”** y carga el archivo:
     $$\text{[cód. Solicitud – código de certificación]}$$
  3. La solicitud de certificación de OC cambia su estado a **`ATENDIDO`**.
  4. Con esta confirmación final, el estado del Itemplan transiciona a **`CERTIFICADO`**, culminando formalmente la obra de Mayorista.

---

## 4. Matriz de Estados y Transiciones

### 4.1 Máquina de Estados del Itemplan

| # | Estado Origen | Evento Disparador | Estado Destino | Actor Responsable | Condición / Detalle de Transición |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Ninguno)* | Gestor guarda formulario en "Registro de Itemplan" | `PRE-REGISTRO` | Gestor Integratel | Genera código Itemplan (ej. `26-2382336667`). |
| **2** | `PRE-REGISTRO` | EECC remite cotización en "Registro Cotización Red" | `PRE-REGISTRO` | Contratista EECC | Monto MO, Monto MAT y archivo cargados. |
| **3** | `PRE-REGISTRO` | Gestor rechaza cotización | `CANCELADO` | Gestor Integratel | Cancela Itemplan y finaliza el flujo. |
| **4** | `PRE-REGISTRO` | Gestor aprueba cotización imputando PEP y Grafo | `PRE-REGISTRO` | Gestor Integratel | Cumple `RN-FIJ-015`; genera Solicitud Creación OC. |
| **5** | `PRE-REGISTRO` | ROBOTOC/GETEC atiende Creación de OC en SAP | `DISEÑO` | ROBOTOC / GETEC | Carga masiva con Cesta, OC y Monto SAP. |
| **6** | `DISEÑO` | EECC aprueba diseño con SIROPE Estado 3 | `EN LICENCIA` | Contratista EECC | Genera PO 10001-3 (salta si no requiere licencia). |
| **7** | `EN LICENCIA` | EECC carga FUITT/Expediente y voucher de pago | `EN APROBACIÓN` | Contratista EECC | Permisos tramitados con entidades. |
| **8** | `EN APROBACIÓN` | ROBOTSAP/Gestor asigna Vale de Reserva (VR) | `EN OBRA` | ROBOTSAP / Gestor | Despacho de materiales (salta si no requiere material).|
| **9** | `EN OBRA` | EECC liquida POs MO, 100% y carga Expe_Termino | `TERMINADO` | Contratista EECC | Supera validación de 4 puntos internos (`RN-FIJ-019`). |
| **10**| `TERMINADO` | Gestor rechaza liquidación en Bandeja Validación | `EN OBRA` | Gestor Integratel | EECC debe rectificar y reliquidar en campo. |
| **11**| `TERMINADO` | Gestor pulsa "Terminar obra" con SIROPE Estado 4 | `TERMINADO` | Gestor Integratel | Dispara solicitudes de Edición OC y Certificación OC.|
| **12**| `TERMINADO` | 4 Firmas Digitales suscritas y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Solicitud de Certificación pasa a estado `PENDIENTE`. |
| **13**| `EN CERTIFICACIÓN`| GETEC carga Código de Certificación SAP | `CERTIFICADO` | GETEC / SAP | Cierre contable y técnico definitivo de la obra. |

---

### 4.2 Ciclo de Vida de las Solicitudes de Orden de Compra (SOC)

```text
[Solicitud CREACIÓN OC]
PENDIENTE ──────────────> ATENDIDO (Vía Atención Masiva SAP: Cesta + OC + Monto)
                           │
                           └──> Transiciona Itemplan de PRE-REGISTRO a DISEÑO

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

1. **SAP ERP (Contabilidad / Estructura PEP y Grafo):**
   - Control presupuestal y de activos mediante asignación de PEP (Capex) / Combinatoria (Opex) y Grafo contable (`RN-FIJ-015`).
   - Creación, edición y certificación contable de Órdenes de Compra y Cestas.
2. **SIROPE (Sistema de Redes Ópticas y Planta Externa):**
   - Validación de **Estado 3 (Enlace Físico Construido)** previo a la aprobación de diseño (`RN-FIJ-013`).
   - Validación de **Estado 4 (Conectividad y Potencia Óptica Conforme)** previo a la terminación y validación final de la obra.
3. **ROBOTOC / ROBOTSAP / RPA HubLean:**
   - Descarga desatendida del Reporte de Órdenes de Compra CAPEX/OPEX.
   - Asignación de Vales de Reserva (VR) a la PO de materiales.
   - Procesamiento de archivos en el módulo `Atención Masiva de OC Capex/Opex`.
4. **Site Inventory / GIS de Red y MDF:**
   - Asignación geoespacial de central telefónica, MDF, jefatura y contratista a partir de coordenadas X e Y.
5. **AWS MSK (FastData Events):**
   - Tópicos de mensajería asíncrona de dominio:
     - `fija.mayorista.registrado`: Creación del Itemplan en `PRE-REGISTRO`.
     - `fija.mayorista.cotizado`: Registro de montos MO y MAT por la contrata.
     - `fija.mayorista.pep_asignado`: Imputación contable PEP/Grafo aprobada.
     - `fija.mayorista.oc_atendida`: Transición de estado a `DISEÑO`.
     - `fija.mayorista.diseno_aprobado`: Generación de PO `10001-3` y pase a `EN LICENCIA`.
     - `fija.mayorista.licencia_atendida`: Pase a `EN APROBACIÓN`.
     - `fija.mayorista.vr_atendido`: Asignación de VR y pase a `EN OBRA`.
     - `fija.mayorista.terminado`: Verificación de 4 puntos y expedición de término.
     - `fija.mayorista.firmado`: Suscripción jerárquica de 4 firmas digitales.
     - `fija.mayorista.certificado`: Cierre contable en SAP y estado `CERTIFICADO`.

---

## 6. Reglas de Negocio Vinculadas (`RN-XXX`)

Las transiciones y compuertas operativas de este flujo están estrictamente gobernadas por las siguientes reglas de negocio del catálogo oficial:

* **[`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md):** Transición Atómica de Estados. Bloquea saltos de estado no autorizados en el Itemplan.
* **[`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md):** Auditoría y Trazabilidad Transaccional. Registro en bitácora de cada validación, devolución, rechazo y carga masiva.
* **[`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md):** Integridad y Validación de Alta de Itemplan. Validación de duplicidad y campos obligatorios en el alta.
* **[`RN-FIJ-013`](../../../01_glosario/reglas_negocio/fija.md):** Protocolo Bidireccional y Validaciones SIROPE. Verificación obligatoria de **Estado 3** en diseño y **Estado 4** en validación de liquidación.
* **[`RN-FIJ-015`](../../../01_glosario/reglas_negocio/fija.md):** Asignación Mandatoria de PEP/Combinatoria y Grafo en Mayorista. Bloqueo mandatorio de generación de Solicitud de OC si no se imputan datos presupuestales y Grafo en la validación de cotización.
* **[`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md):** Los 4 Puntos de Control Obligatorios para Liquidar Obra. Validación de estaciones 100%, materiales con VR, POs MO liquidadas y sin solicitudes de anulación pendientes previo al paso a `TERMINADO`.
* **[`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md):** Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación. Orden inmutable de 4 niveles (`Jefe EECC` $\prec$ `Supervisor Integratel` $\prec$ `Jefe TDP` $\prec$ `Gerente TDP`).
