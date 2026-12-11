---
flow_id: FLUJO-FIJ-OBRA-PUBLICA
name: Flujo Oficial de Gestión de Obras de Obra Pública
domain: fija
bounded_context: obra_publica
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: APROBADO
jira_metadata:
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Obras Publicas"
  priority: "Major"
  labels: ["fija", "obras_publicas", "backend", "frontend"]
legacy_trace:
  route: "/getConsultaItemMadre"
  controller: "C_consulta_item_madre"
  method: "getConsultaItemMadre"
  permission_db_id: 285
  tables_read: ["planobra", "itemplan_madre"]
  views: ["v_consulta_item_madre"]
participants:
  - id: 130
    name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
  - id: 127
    name: "TERRITORIO_INGENIERIA_CONTRATAS"
  - id: 112
    name: "PLANESTRATEGICA_CONTROLADOR"
  - id: 148
    name: "TERRITORIO_PEX_SUPERVISOR"
  - id: 132
    name: "TERRITORIO_INGENIERIA_JEFE"
  - id: 128
    name: "TERRITORIO_GERENTE"
  - id: 103
    name: "PLANESTRATEGICA_RPA"
  - id: 149
    name: "TI_SOPORTE"
child_stories:
  - "HU-FIJ-001"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-013
  - RN-FIJ-018
  - RN-FIJ-019
  - RN-FIJ-020
---

# Flujo Oficial de Gestión de Obras de Obra Pública

> **Identificador del Flujo:** `FLUJO-FIJ-OBRA-PUBLICA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `obra_publica`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE OBRA PUBLICA (Versión 1.0 / 2.0)`  
> **Historias Vinculadas:** `HU-FIJ-001` (Alta y Gestión de Obras Raíz Fija)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar el ciclo de vida operacional, transaccional y presupuestal de las obras de **Obra Pública**, diseñadas para resolver interferencias de redes de telecomunicaciones, desvíos y reubicaciones de infraestructura motivadas por megaproyectos de transporte e infraestructura vial del Estado (Metro de Lima, ampliación de aeropuertos, pasos a desnivel, puentes y autopistas nacionales).

Este flujo opera bajo una **arquitectura desacoplada en dos códigos identificadores en paralelo (`RN-FIJ-018`)**:
1. **Itemplan Madre (`M-AA-MM-XXX`, ej: `M-26-06-045`):**
   - Actúa como el consolidor presupuestal macro del proyecto.
   - **Financia y liquida exclusivamente los diseños de alta ingeniería** de todos sus Itemplans Hijos vinculados (`11000-0`, `11001-9`, `11002-7`), consolidando el costo total de ingeniería para presentación ante el Estado (MTC / Concesionario).
   - Su ciclo transita por:
     REGISTRADO → DISEÑO → DISEÑO EJECUTADO → TERMINADO → EN CERTIFICACIÓN → CERTIFICADO
2. **Itemplans Hijos (`AA-XXXXXXXXXX`, ej: `26-6578233610`):**
   - Se crean a nivel de tramo físico o sector de obra una vez atendida la OC del Itemplan Madre.
   - Registran la cotización técnica del diseño de alta complejidad para ser validado por la Madre.
   - **Ejecutan y liquidan exclusivamente las obras físicas en campo (Mano de Obra y Materiales)**, sin duplicar los costos de diseño.
   - Su ciclo transita por:
     PRE-REGISTRO → DISEÑO → DISEÑO EJECUTADO → EN LICENCIA → EN APROBACIÓN → EN OBRA → TERMINADO → EN CERTIFICACIÓN → CERTIFICADO

*(Compuerta Bloqueante Clave: La emisión de Órdenes de Compra de Mano de Obra para los Itemplans Hijos requiere mandatoriamente que el Itemplan Madre se encuentre en estado `EN CERTIFICACIÓN` o `CERTIFICADO` y cuente con la **Factura de diseño cargada** en la opción Gestión de la Consulta de IP Madre).*

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Automatización RPA (ROBOTOC / ROBOTSAP)**, **Gestión Económica (GETEC)**, **Firmantes Digitales Autorizados (EECC y TDP)**, **Ministerio de Transportes y Comunicaciones (MTC)**, **Concesionarios Viales** y las plataformas tecnológicas **HubLean**, **Plan Obra 2.0**, **SIROPE** y **SAP ERP**.

### 1.3 Matriz de Gobernanza RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Etapa | Gestor Integratel | EECC Contratista | HubLean Core | ROBOTOC / GETEC | Firmantes Digitales | SIROPE / MTC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **11.1 Registro IP Madre** | **A / R** | I | **R** (Genera M-AA-MM-XXX) | I | I | I |
| **11.2 Habilitación Presupuestal Madre** | **A / R** (Asocia PEP1) | I | **R** (Crea Solicitud OC) | I | I | I |
| **11.3 Atención OC IP Madre** | I | I | **R** (Pasa a DISEÑO) | **A / R** (SAP / Atención Masiva) | I | I |
| **11.4 Registro IP Hijo** | **A / R** | I | **R** (Pasa a DISEÑO) | I | I | I |
| **11.5 Cotización IP Hijo (Partidas 11XXX)**| I | **A / R** | **R** (Genera PO Alta Complejidad) | I | I | **C** (Estado 3) |
| **11.6 Validación Obra IP Madre** | **A / R** (Aprueba diseños) | C | **R** (Pasa a TERMINADO) | I | I | I |
| **11.7 Solicitud Edición OC Madre** | I | I | **A / R** (Evalúa diferencias) | I | I | I |
| **11.8 Solicitud Certificación OC Madre** | I | I | **A / R** (Crea EN ESPERA DE ACTA) | I | I | I |
| **11.9 Atención Edición OC Madre** | I | I | **R** (Actualiza a ATENDIDO) | **A / R** (SAP) | I | I |
| **11.10 Certificación Madre + Carga Factura**| **A / R** (Carga Factura) | I | **R** (Pasa a CERTIFICADO) | **A / R** (Asigna Cód. Cert.)| **A / R** (4 Niveles) | I |
| **11.11 Solicitud Creación OC IP Hijo** | **A / R** (Excel masivo MO) | I | **R** (Crea Solicitud MO) | I | I | I |
| **11.12 Atención Creación OC IP Hijo** | I | I | **R** (Pasa a EN LICENCIA) | **A / R** (SAP / Atención Masiva) | I | I |
| **11.13 Ejecución Licencias IP Hijo** | I | **A / R** (FUITT/Voucher) | **R** (Pasa a EN APROBACIÓN) | I | I | I |
| **11.14 Atención Vale de Reserva IP Hijo** | **C / R** (Asocia Grafo/VR) | I | **R** (Pasa a EN OBRA) | **A / R** (ROBOTSAP) | I | I |
| **11.15 Liquidación Obra IP Hijo** | I | **A / R** (3 Pasos + 4 Ptos) | **R** (Pasa a TERMINADO) | I | I | I |
| **11.16 Validación Obra IP Hijo** | **A / R** | C | **R** (Dispara solicitudes OC) | I | I | **C** (Estado 4) |
| **11.17 Solicitud Edición OC IP Hijo** | I | I | **A / R** (Evalúa diferencias) | I | I | I |
| **11.18 Solicitud Certificación OC IP Hijo** | I | I | **A / R** (Crea EN ESPERA DE ACTA) | I | I | I |
| **11.19 Atención Edición OC IP Hijo** | I | I | **R** (Actualiza a ATENDIDO) | **A / R** (SAP) | I | I |
| **11.20 Certificación Final IP Hijo** | I | I | **R** (Pasa a CERTIFICADO) | **A / R** (Asigna Cód. Cert.)| **A / R** (4 Niveles) | I |

---

### 1.4 Matriz Integral de Roles RBAC y Permisos Oficiales (SSOT)

Conforme al catálogo maestro de seguridad [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el ciclo de vida de Obras Públicas está gobernado por la siguiente asignación de permisos de base de datos y perfiles técnicos activos:

| Hito del Proceso E2E | Módulo / Ruta Técnica | Permiso DB | Perfil Técnico Responsable | Scope JWT Requerido |
| :--- | :--- | :---: | :--- | :---: |
| **11.1 Registro IP Madre** | `/banIMadre` | `285` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (130) | `fija:op:gestor` |
| **11.2 Habilitación Presupuestal** | `/banSolHabPre` | `406` | `PLANESTRATEGICA_CONTROLADOR` (112) | `fija:plan:control` |
| **11.3 Atención OC Madre** | `/createOC` / `/upMasiOcMen` | `295` / `310` | `PLANESTRATEGICA_RPA` (103) / `PLANESTRATEGICA_CONTROLADOR` (112) | `fija:bot:rpa` |
| **11.4 Registro IP Hijo** | `/getRegItemOp` | `284` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (130) | `fija:op:gestor` |
| **11.4 Registro Hijo (Sin Zona)** | `/getRegItemOp?zona=true` | `423` | `DESPLIEGUE_SOPORTE` (106) / `TI_SOPORTE` (149) | `fija:admin:soporte` |
| **11.5 Cotización IP Hijo (Partidas 11XXX)** | `pqt_consulta` / `detalleObra` | `29` | `TERRITORIO_INGENIERIA_CONTRATAS` (127) | `fija:eecc:operador` |
| **11.6 Validación Obra IP Madre** | `/banIMadreVali` | `299` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (130) | `fija:op:gestor` |
| **11.6.B Subsanación Observaciones** | `/banIMadreObs` | `300` | `TERRITORIO_INGENIERIA_CONTRATAS` (127) | `fija:eecc:operador` |
| **11.7 Consulta y Facturación** | `/getGestionObraPublica` | `450` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (130) | `fija:op:gestor` |
| **11.8 Análisis Económico** | `/getAnalisisEconomico` | `449` | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (130) | `fija:op:gestor` |
| **11.10 Certificación y Firmas** | `getBandejaPdtActa` / `getBandejaPdtActaOpex` | `346` / `347` | `TERRITORIO_INGENIERIA_CONTRATAS` (127) -> `TERRITORIO_PEX_SUPERVISOR` (148) -> `TERRITORIO_INGENIERIA_JEFE` (132) -> `TERRITORIO_GERENTE` (128) | `fija:firmas:actas` |
| **11.15 Liquidación PO MO** | `#!` (`Liquidar PO MO`) | `451` | `TERRITORIO_INGENIERIA_CONTRATAS` (127) | `fija:eecc:operador` |

---

## 2. Diagramas de Proceso (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Negocio Desacoplado End-to-End (Flowchart Nativo)

```mermaid
flowchart TD
    subgraph sub_madre ["🔵 Fase Macro: Ciclo del Itemplan Madre (Financiamiento de Diseño)"]
        start_madre(["🟢 11.1 Inicio: Nueva Obra Pública Macro"])
        act_reg_madre["📋 11.1 Registro en 'Bandeja Registro IP Madre'<br>• Proyecto, Subproyecto, Prioridad, Carta<br>• CUI, Nombre, Coordenadas, Empresa EECC"]
        st_madre_reg["🏷️ Estado IP Madre: REGISTRADO<br>(Código ej: M-26-06-045)"]
        act_hab_pres["📋 11.2 'Bandeja Habilitación Presupuestal'<br>• Asocia PEP1 + Comentario"]
        sol_oc_madre["📋 11.2 Solicitud Creación OC Madre<br>(Código ej: OP-2026-06-00001 | PENDIENTE)"]
        act_rpa_oc_madre["📋 11.3 ROBOTOC/GETEC: Creación OC Diseño en SAP<br>• Atención Masiva (Cesta, OC, Monto SAP)"]
        st_madre_diseno["🏷️ Estado IP Madre: DISEÑO<br>(Habilita Registro de IP Hijos)"]
        
        act_val_madre["📋 11.6 'Bandeja de Validación de IP Madre'<br>• Análisis Económico<br>• 'Ver Itemplan Hijos': Aprueba/Rechaza Diseños"]
        st_madre_dis_ejec["🏷️ Estado IP Madre: DISEÑO EJECUTADO"]
        st_madre_term["🏷️ Estado IP Madre: TERMINADO"]
        gw_dif_madre{"❓ 11.7 ¿Monto Creación OC<br>≠ Monto Liquidación?"}
        sol_edit_madre["📋 11.7 Solicitud EDICIÓN OC Madre<br>(Estado: PENDIENTE)"]
        act_rpa_edit_madre["📋 11.9 ROBOTOC/GETEC: Atiende Edición SAP"]
        sol_cert_madre["📋 11.8 Solicitud CERTIFICACIÓN OC Madre<br>(Estado: EN ESPERA DE ACTA)"]
        act_firmas_madre["📋 11.10a Circuito Firmas Digitales Madre:<br>1. Jefe EECC → 2. Supervisor → 3. Jefe TDP → 4. Gerente TDP"]
        gw_sync_madre{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_madre_en_cert["🏷️ Estado IP Madre: EN CERTIFICACIÓN"]
        act_getec_cert_madre["📋 11.10b GETEC: Asigna Cód. Certificación SAP"]
        st_madre_cert["🏷️ Estado IP Madre: CERTIFICADO"]
        act_carga_factura["📋 11.10 Gestor Carga Factura de Diseño<br>(En Consulta de IP Madre → Opción Gestión)"]
    end

    subgraph sub_hijo ["🟢 Fase Ejecución: Ciclo de Itemplans Hijos (Tramos 1..N)"]
        start_hijo(["🟢 11.4 Habilitación: Registro IP Hijo"])
        act_reg_hijo["📋 11.4 Formulario 'Registro Itemplan OP'<br>• Selecciona IP Madre M-XX-XX-XXX<br>• Indicador, Coordenadas, Fechas, Central"]
        st_hijo_prereg["🏷️ Estado IP Hijo: PRE-REGISTRO<br>(Envía automáticamente a DISEÑO)"]
        st_hijo_diseno["🏷️ Estado IP Hijo: DISEÑO"]
        act_cot_hijo["📋 11.5 'Gestión de obra' (Esfera Diseño) + SIROPE Estado 3:<br>• Carga PO MO y MAT, Modal de Licencias/Materiales<br>• Expediente Diseño .rar"]
        calc_alta_comp["⚙️ 11.5 Cálculo PO Diseño Alta Complejidad:<br>• 11000-0 (1..1000 pts | 0.15)<br>• 11001-9 (> 1000 pts | 0.13)<br>• 11002-7 (Obra Civil Canalizador | 0.08)"]
        st_hijo_dis_ejec["🏷️ Estado IP Hijo: DISEÑO EJECUTADO"]
        
        act_sol_oc_hijo["📋 11.11 'Gestión Masiva de Orden Compra CAPEX'<br>• Carga Excel: Hijo, PEP1, Monto SAP (Solo MO)"]
        act_rpa_oc_hijo["📋 11.12 ROBOTOC/GETEC: Atiende OC Obra en SAP<br>(Atención Masiva Cesta, OC, Monto SAP)"]
        st_hijo_licencia["🏷️ Estado IP Hijo: EN LICENCIA"]
        act_lic_hijo["📋 11.13 Esfera 'Licencia': FUITT/Expediente + Vouchers"]
        st_hijo_aprob["🏷️ Estado IP Hijo: EN APROBACIÓN"]
        act_vr_hijo["📋 11.14 'Subproyecto-pep-grafo' + Asignación VR"]
        st_hijo_obra["🏷️ Estado IP Hijo: EN OBRA"]
        
        act_liq_hijo["📋 11.15 Liquidación en 3 Pasos:<br>a. Liquidar PO MO manual<br>b. Pre Liquidado 100% + Reflectometría/Perfil<br>c. Validación 4 Puntos + Expediente Término"]
        st_hijo_term["🏷️ Estado IP Hijo: TERMINADO"]
        act_val_hijo["📋 11.16 'Bandeja de Validación de Obras' + SIROPE Estado 4:<br>• Revisión Expe_Termino y montos MO"]
        gw_val_hijo{"❓ ¿Aprobar Obra?"}
        
        gw_dif_hijo{"❓ 11.17 ¿Monto Creación OC<br>≠ Monto Liquidación?"}
        sol_edit_hijo["📋 11.17 Solicitud EDICIÓN OC Hijo"]
        act_rpa_edit_hijo["📋 11.19 ROBOTOC/GETEC: Atiende Edición SAP"]
        sol_cert_hijo["📋 11.18 Solicitud CERTIFICACIÓN OC Hijo"]
        act_firmas_hijo["📋 11.20a Circuito 4 Firmas Digitales Hijo"]
        gw_sync_hijo{"❓ ¿4 Firmas OK + Edición Atendida?"}
        st_hijo_en_cert["🏷️ Estado IP Hijo: EN CERTIFICACIÓN"]
        act_getec_cert_hijo["📋 11.20b GETEC: Asigna Cód. Certificación SAP"]
        st_hijo_cert["🏷️ Estado IP Hijo: CERTIFICADO"]
        end_op(["🔴 Fin: Tramo de Obra Pública Certificado"])
    end

    %% Enlaces Ciclo Madre
    start_madre --> act_reg_madre
    act_reg_madre --> st_madre_reg
    st_madre_reg --> act_hab_pres
    act_hab_pres --> sol_oc_madre
    sol_oc_madre --> act_rpa_oc_madre
    act_rpa_oc_madre --> st_madre_diseno

    %% Habilitación de Hijos tras OC de Madre
    st_madre_diseno ==>|"Habilita Registro de Hijos"| start_hijo
    start_hijo --> act_reg_hijo
    act_reg_hijo --> st_hijo_prereg
    st_hijo_prereg --> st_hijo_diseno
    st_hijo_diseno --> act_cot_hijo
    act_cot_hijo --> calc_alta_comp
    calc_alta_comp --> st_hijo_dis_ejec

    %% Remisión de Diseños de Hijos hacia la Madre para Validación
    st_hijo_dis_ejec ==>|"Diseños Listos para Validación Consolidada"| act_val_madre
    act_val_madre --> st_madre_dis_ejec
    st_madre_dis_ejec --> st_madre_term
    st_madre_term --> gw_dif_madre
    st_madre_term --> sol_cert_madre

    gw_dif_madre -->|"SI (Hay diferencia)"| sol_edit_madre
    gw_dif_madre -->|"NO (Sin diferencia)"| gw_sync_madre
    sol_edit_madre --> act_rpa_edit_madre
    act_rpa_edit_madre --> gw_sync_madre

    sol_cert_madre --> act_firmas_madre
    act_firmas_madre --> gw_sync_madre
    gw_sync_madre --> st_madre_en_cert
    st_madre_en_cert --> act_getec_cert_madre
    act_getec_cert_madre --> st_madre_cert
    st_madre_cert --> act_carga_factura

    %% Compuerta Bloqueante: Carga de Factura en Madre habilita Creación OC Obra en Hijos
    act_carga_factura ==>|"Factura Cargada habilita Emisión OC MO"| act_sol_oc_hijo
    act_sol_oc_hijo --> act_rpa_oc_hijo
    act_rpa_oc_hijo --> st_hijo_licencia
    st_hijo_licencia --> act_lic_hijo
    act_lic_hijo --> st_hijo_aprob
    st_hijo_aprob --> act_vr_hijo
    act_vr_hijo --> st_hijo_obra
    st_hijo_obra --> act_liq_hijo
    act_liq_hijo --> st_hijo_term
    st_hijo_term --> act_val_hijo
    act_val_hijo --> gw_val_hijo

    gw_val_hijo -->|"Rechazar"| st_hijo_obra
    gw_val_hijo -->|"Aprobar (Terminar obra)"| gw_dif_hijo
    gw_val_hijo -->|"Aprobar (Terminar obra)"| sol_cert_hijo

    gw_dif_hijo -->|"SI"| sol_edit_hijo
    gw_dif_hijo -->|"NO"| gw_sync_hijo
    sol_edit_hijo --> act_rpa_edit_hijo
    act_rpa_edit_hijo --> gw_sync_hijo

    sol_cert_hijo --> act_firmas_hijo
    act_firmas_hijo --> gw_sync_hijo
    gw_sync_hijo --> st_hijo_en_cert
    st_hijo_en_cert --> act_getec_cert_hijo
    act_getec_cert_hijo --> st_hijo_cert
    st_hijo_cert --> end_op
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
    participant SIR as SIROPE (Red Óptica)
    participant RPA as ROBOTOC / ROBOTSAP / GETEC
    participant SAP as SAP ERP
    actor Firm as Firmantes Digitales

    Note over Gestor,Core: 11.1 - 11.3 Registro y Atención OC IP Madre (Diseño Macro)
    Gestor->>UI: 1. Ingresa a "Bandeja Registro IP Madre", completa datos y carta
    UI->>Core: 2. POST /api/v1/obras/madre -> Genera IP Madre (ej: M-26-06-045) en REGISTRADO
    Gestor->>UI: 3. "Bandeja Habilitación Presupuestal": Asocia PEP1 y comentario
    UI->>Core: 4. Genera Solicitud Creación OC (ej: OP-2026-06-00001) en PENDIENTE
    RPA->>SAP: 5. ROBOTOC crea OC y Cesta de Diseño en SAP
    RPA->>UI: 6. Carga archivo en "Atención Masiva" (Solicitud, Cesta, OC, Monto SAP)
    UI->>Core: 7. Solicitud pasa a ATENDIDO -> IP Madre transiciona a DISEÑO

    Note over Gestor,EECC: 11.4 - 11.5 Registro y Cotización de Diseño en IP Hijo
    Gestor->>UI: 8. "Registro Itemplan OP": Crea IP Hijo (ej: 26-6578233610) vinculado a IP Madre
    UI->>Core: 9. IP Hijo nace en PRE-REGISTRO y se envía automáticamente a DISEÑO
    SIR-->>Core: 10. Valida SIROPE Estado 3 (Enlace Físico Construido)
    EECC->>UI: 11. "Gestión de obra" -> Esfera Diseño: Sube PO MO/MAT + Expediente .rar
    Core->>Core: 12. Calcula PO Diseño Alta Complejidad (Partidas 11000-0, 11001-9, 11002-7)
    Core-->>UI: 13. IP Hijo pasa a DISEÑO EJECUTADO

    Note over Gestor,Firm: 11.6 - 11.10 Validación, Edición, Certificación de Madre y Carga de Factura
    Gestor->>UI: 14. "Bandeja Validación IP Madre": Análisis económico y "Ver Itemplan Hijos"
    Gestor->>UI: 15. Aprueba individualmente diseños de los hijos
    UI->>Core: 16. IP Madre pasa a DISEÑO EJECUTADO y luego a TERMINADO
    Core->>Core: 17. Evalúa Edición OC Madre (si difiere monto) y crea Solicitud Certificación
    Firm->>UI: 18. Circuito de 4 Firmas Digitales en Madre (Jefe EECC -> Supervisor -> Jefe TDP -> Gerente TDP)
    RPA->>UI: 19. GETEC asigna Cód. Certificación SAP -> IP Madre pasa a CERTIFICADO
    Gestor->>UI: 20. "Consulta IP Madre" -> Opción Gestión: Carga Factura de Diseño

    Note over Gestor,Core: 11.11 - 11.14 Emisión OC MO, Licencias y Vale de Reserva en IP Hijo
    Gestor->>UI: 21. "Gestión Masiva Orden Compra CAPEX": Carga Excel (Hijo, PEP1, Monto MO)
    UI->>Core: 22. Genera Solicitud Creación OC Hijo (Solo MO, sin costo de diseño)
    RPA->>SAP: 23. ROBOTOC crea OC de Obra en SAP y registra Atención Masiva
    UI->>Core: 24. IP Hijo transiciona a EN LICENCIA
    EECC->>UI: 25. Esfera "Licencia": Carga FUITT/Expediente + vouchers -> Pasa a EN APROBACIÓN
    RPA->>UI: 26. Asocia Grafo y ROBOTSAP asigna Vale de Reserva (VR) -> Pasa a EN OBRA

    Note over EECC,Firm: 11.15 - 11.20 Liquidación, Validación con SIROPE 4 y Certificación de IP Hijo
    EECC->>UI: 27. Liquidar PO MO manual + Pre Liquidado 100% (Reflectometría/Perfil PDF)
    Core->>Core: 28. Valida 4 puntos internos y EECC adjunta Expediente de Término
    UI->>Core: 29. IP Hijo pasa a TERMINADO
    SIR-->>Core: 30. Valida SIROPE Estado 4 (Conectividad y Potencia Óptica Conforme)
    Gestor->>UI: 31. "Bandeja Validación de Obras": Valida Expe_Termino -> Clic "Terminar obra"
    Core->>Core: 32. Genera Solicitud Edición (si aplica) y Certificación OC en EN ESPERA DE ACTA
    Firm->>UI: 33. Circuito de 4 Firmas Digitales en Hijo
    RPA->>UI: 34. GETEC asigna Código de Certificación SAP -> IP Hijo pasa a CERTIFICADO
    Core-->>UI: 35. Confirma cierre total del tramo de Obra Pública
```

---

## 3. Procedimiento Detallado por Etapas (Secciones 11.1 a 11.20)

### 11.1 Registro de Obra IP Madre
* **Objetivo:** Registrar una nueva obra pública macro que agrupará a los distintos tramos (Itemplans Hijos).
* **Entradas:** Proyecto, subproyecto, coordenadas geoespaciales, prioridad y carta de interferencia/MTC.
* **Actividades:** Registrar datos en formulario, adjuntar carta de sustento y guardar.
* **Salidas:** Código Itemplan Madre creado (ejemplo: `M-26-06-045`).
* **Estado Resultante del Itemplan Madre:** `REGISTRADO`
* **Detalle Operativo:**
  El inicio de una obra comienza con el registro del código “Itemplan Madre” por parte de un usuario de Integratel. Este Itemplan sirve para hacer el pago de todos los diseños de sus Itemplan Hijos con la finalidad de entregar el costo total del diseño de toda la obra, pero gestionar la ejecución de la obra en diferentes Itemplan Hijo.
  Para el registro de obras de Obra Pública es necesario que el gestor (Integratel) ingrese al módulo **“Bandeja de Registro IP Madre”** para registrar el Itemplan que agrupará a los Itemplan “Hijos”. Dentro se tendrá que completar un formulario con los siguientes campos:

  | Campo de Entrada | Tipo de Control UI | Obligatoriedad | Regla / Origen de Datos |
  | :--- | :--- | :---: | :--- |
  | **PROYECTO** | Menú desplegable | Obligatorio | Catálogo maestro de proyectos (`OBRA PÚBLICA`). |
  | **SUBPROYECTO** | Menú desplegable | Obligatorio | Subproyecto marco de interferencia vial o metro. |
  | **NOMBRE** | Texto libre | Obligatorio | Denominación del megaproyecto público. |
  | **MONTO** | Campo numérico | Obligatorio | Monto estimado de solicitud creación OC de diseño macro. |
  | **PRIORIDAD** | Menú desplegable | Obligatorio | Clasificación de urgencia (`ALTA`, `MEDIA`, `BAJA`). |
  | **SUBIR CARTA** | Carga de archivo | Obligatorio | Carta oficial remitida por MTC, ATU o concesionario vial. |
  | **UBICACIÓN COORDENADAS X Y** | Mapa interactivo / Entrada | Obligatorio | Delimitación del trazo general del proyecto. |
  | **EMPRESA COLABORADORA** | Menú desplegable | Obligatorio | Contratista designada para la consultoría de ingeniería. |
  | **DEPARTAMENTO** | Campo automático | Obligatorio | Determinado automáticamente según coordenadas. |
  | **PROVINCIA** | Campo automático | Obligatorio | Determinado automáticamente según coordenadas. |
  | **DISTRITO** | Campo automático | Obligatorio | Determinado automáticamente según coordenadas. |
  | **FEC. RECEPCIÓN** | Selector de fecha | Obligatorio | Fecha de ingreso formal de la carta de interferencia. |
  | **NOMBRE CLIENTE** | Texto libre | Obligatorio | Nombre de la entidad pública solicitante o consorcio. |
  | **NÚMERO DE CARTA** | Texto libre | Obligatorio | Código o correlativo de la carta externa. |
  | **FASE** | Campo automático | Obligatorio | Año en curso (ejemplo: `2026`). |
  | **CUI** | Texto libre | Obligatorio | Código Único de Inversiones del proyecto del Estado. |

  Una vez completado el formulario, el gestor guarda los datos y acepta la creación del Itemplan Madre. Se genera el código Itemplan Madre (ejemplo `M-26-06-045`) en estado **`REGISTRADO`**.

---

### 11.2 Generación de Solicitud Creación Orden de Compra IP Madre
* **Objetivo:** Asociar el financiamiento y solicitar la creación de la Orden de Compra macro de diseño.
* **Entradas:** Habilitación presupuestal y código PEP1 asignado.
* **Actividades:** El gestor asocia la PEP1 y HubLean genera automáticamente la solicitud de OC.
* **Salidas:** Solicitud de Creación OC en estado `PENDIENTE` (ejemplo: `OP-2026-06-00001`).
* **Estado Resultante del Itemplan Madre:** `REGISTRADO`
* **Detalle Operativo:**
  Se debe asociar el presupuesto al Itemplan Madre. El gestor (Integratel) ingresa al módulo **“Bandeja de Habilitación Presupuestal”** para consultar el Itemplan Madre, registra un comentario de sustento y asocia el elemento `PEP1`.
  Una vez asociado, el sistema (HubLean) genera automáticamente un código de solicitud de creación de Orden de Compra (ejemplo `OP-2026-06-00001`) en estado **`PENDIENTE`**.

---

### 11.3 Atención de Solicitud Orden de Compra IP Madre
* **Objetivo:** Crear la Orden de Compra de diseño en SAP ERP y habilitar el alta de los Itemplans Hijos.
* **Entradas:** Solicitud de Creación OC del IP Madre en estado `PENDIENTE`.
* **Actividades:** ROBOTOC o GETEC crea la OC en SAP y carga la atención masiva en HubLean.
* **Salidas:** OC SAP creada, Cesta asignada y solicitud en estado `ATENDIDO`.
* **Estado Resultante del Itemplan Madre:** `DISEÑO`
* **Detalle Operativo:**
  1. El proceso inicia cuando ROBOTOC o GETEC ingresa a HubLean y descarga el **“Reporte de Órdenes de Compra CAPEX”**, filtrando los casos pendientes de creación de OC de Obra Pública.
  2. En SAP ERP se procesa la creación de la orden de compra y cesta presupuestal de diseño.
  3. ROBOTOC o GETEC ingresa a HubLean, opción **“Atención Masiva de OC Capex/Opex”**, y carga el archivo:
     [cód. Solicitud – cesta – orden de compra – monto SAP]
  4. La solicitud de creación OC cambia su estado a **`ATENDIDO`**.
  5. Con esta confirmación, el Itemplan Madre pasa al estado **`DISEÑO`**, hito indispensable que desbloquea y habilita el registro de los Itemplan Hijos.

---

### 11.4 Registro de Obra IP Hijo
* **Objetivo:** Registrar un Itemplan Hijo asignado a un tramo físico específico e hijo del IP Madre.
* **Entradas:** Proyecto, subproyecto, IP Madre activo, coordenadas geoespaciales y sustento.
* **Actividades:** Completar formulario en "Registro Itemplan OP" y guardar.
* **Salidas:** Código Itemplan Hijo creado (ejemplo: `26-6578233610`).
* **Estado Resultante del Itemplan Hijo:** `PRE-REGISTRO` (se envía automáticamente a `DISEÑO`)
* **Detalle Operativo:**
  El gestor de Integratel puede registrar los Itemplans Hijos únicamente tras la atención de la OC del IP Madre. Para ello, ingresa al módulo **“Registro Itemplan OP”** y completa los siguientes campos:

  | Campo de Entrada | Tipo de Control UI | Obligatoriedad | Regla / Origen de Datos |
  | :--- | :--- | :---: | :--- |
  | **PROYECTO** | Menú desplegable | Obligatorio | Proyecto asociado (`OBRA PÚBLICA`). |
  | **SUBPROYECTO** | Menú desplegable | Obligatorio | Subproyecto del tramo. |
  | **ITEMPLAN MADRE** | Menú desplegable | Obligatorio | Selector de códigos IP Madre con OC atendida (`M-AA-MM-XXX`). |
  | **UBICACIÓN COORDENADAS X Y** | Mapa / Entrada | Obligatorio | Posicionamiento del tramo físico en el visor GIS. |
  | **CENTRAL** | Menú desplegable | Obligatorio | Central / MDF asignado según la ubicación geográfica. |
  | **JEFATURA** | Campo automático | Obligatorio | Toma valor territorial del MDF. |
  | **ZONAL** | Campo automático | Obligatorio | Toma valor zonal del MDF. |
  | **EMPRESA COLABORADORA** | Menú desplegable | Obligatorio | Toma valor asociado al MDF / tramo. |
  | **COORDENADAS X** | Campo de visualización | Obligatorio | Longitud del tramo. |
  | **COORDENADAS Y** | Campo de visualización | Obligatorio | Latitud del tramo. |
  | **EMPRESA ELÉCTRICA** | Menú desplegable | Obligatorio | Concesionaria eléctrica para apoyos. |
  | **INDICADOR (CÓDIGO ÚNICO)** | Texto libre | Obligatorio | Identificador del tramo o subtramo. |
  | **NOMBRE DEL PLAN** | Texto libre | Obligatorio | Nombre descriptivo del sector intervenido. |
  | **FECHA DE INICIO** | Selector de fecha | Obligatorio | Fecha de inicio prevista para ingeniería. |
  | **FECHA PREV. EJECUCIÓN** | Selector de fecha | Obligatorio | Fecha estimada de término del tramo. |
  | **FASE** | Campo automático | Obligatorio | Año en curso (ejemplo: `2026`). |

  Una vez completado el formulario, el gestor guarda los datos y acepta la creación. Se genera el código Itemplan Hijo (ejemplo `26-6578233610`) en estado **`PRE-REGISTRO`** y el sistema lo envía automáticamente al estado **`DISEÑO`**.

---

### 11.5 Cotización de la Obra IP Hijo (Cálculo de Diseño Alta Complejidad)
* **Objetivo:** Cargar cubicaciones técnicas y calcular automáticamente la PO de Diseño de Alta Complejidad.
* **Entradas:** Itemplan Hijo en estado `DISEÑO` y validación en SIROPE (**Estado 3: Enlace Físico Construido**, según `RN-FIJ-013`).
* **Actividades:** Cargar POs MO/MAT, expediente `.rar`, modal de licencias y procesar cálculo de partidas 11XXX.
* **Salidas:** PO de Diseño Complejidad Alta generada en estado `REGISTRADO`.
* **Estado Resultante del Itemplan Hijo:** `DISEÑO EJECUTADO`
* **Detalle Operativo y Motor de Partidas:**
  1. La empresa colaboradora consulta el Itemplan Hijo en el módulo **“Gestión de obra”** y acciona el botón **“Gestión”** en la columna de acción.
  2. Ingresa a la esfera de **“Diseño”** para cargar las POs de Mano de Obra y Materiales del tramo.
  3. Acciona el botón **“Aprobar”** para desplegar el modal de ejecución de diseño, donde debe:
     - Marcar las entidades para licencias (o marcar **NO REQUIERE LICENCIA**).
     - Cargar el **Expediente diseño** en formato comprimido `.rar` (metrados, planos de desvío, fotos de calicatas y memorias descriptivas).
     - Indicar si el tramo requiere materiales.
  4. Al aceptar, el motor de reglas calcula de forma automática la **PO de Diseño Complejidad Alta** empleando el baremo oficial:

  | CÓDIGO PARTIDA | PARTIDA | BAREMO BASE | CONDICIÓN DE CÁLCULO Y LÍMITES |
  | :---: | :--- | :---: | :--- |
  | **11000-0** | **PROYECTO DE 1 A 1000 PUNTOS** | **0.15** | Absorbe los primeros 1,000 puntos calculados. |
  | **11001-9** | **PROYECTO > 1000 PUNTOS** | **0.13** | Absorbe todo el excedente que supere los 1,000 puntos. |
  | **11002-7** | **PROYECTO ESPECÍFICO DE OBRA CIVIL** | **0.08** | Absorbe el 100% de puntos de canalización y obra civil. |

  #### Reglas Matemáticas y Exclusiones del Cálculo:
  * El cálculo se basa en la sumatoria de puntos:
    *Puntos = Σ (Baremo × Cantidad)*
    de cada partida de las estaciones `FO` y `FO_OC`.
  * **Obra Civil (`11002-7`):** Utiliza exclusivamente las partidas de tipo `CANALIZADOR`.
  * **Ingeniería de Red (`11000-0` / `11001-9`):** Utiliza partidas tipo `CELADOR`. Las partidas tipo `EMPALMADOR` y `EMPALMADOR_FO` son asimiladas normativamente como `CELADOR`.
  * **Partidas Excluidas de la Sumatoria:** Las siguientes partidas **no se toman en cuenta** en el cálculo:
    21004-8, 21001-3, 69900-4, 69901-2, 36900-4, 36901-2
  * **Criterio de Alta Complejidad (> 1,000 puntos):** Si el puntaje total de red supera los 1,000 puntos, la partida `11000-0` toma exactamente 1,000 puntos y el saldo remanente se asigna a la partida `11001-9`. La partida `11002-7` toma siempre la totalidad de sus puntos propios.
  * **Tipología de Red:**
    - Si la PO diseño es de **Fibra Óptica**, se consideran las familias: `MO_FO`, `MO_FO_OC`, `MO_MULTI`, `MO_ALIM`, `MO_DIST`.
    - Si es de **Coaxial**, se consideran: `MO_COAX`, `MO_COAX_OC`.

  Concluida la generación de la PO de diseño, el Itemplan Hijo transiciona al estado **`DISEÑO EJECUTADO`**.

---

### 11.6 Validación de la Obra IP Madre
* **Objetivo:** Validar de forma integral y centralizada los diseños de todos los Itemplans Hijos vinculados.
* **Entradas:** Expedientes de diseño de los hijos en estado `DISEÑO EJECUTADO`.
* **Actividades:** El gestor audita el análisis económico y aprueba/rechaza individualmente en "Ver Itemplan Hijos".
* **Salidas:** Diseños de hijos validados consolidando el presupuesto de la Madre.
* **Estado Resultante del Itemplan Madre:** `DISEÑO EJECUTADO` y transiciona seguidamente a `TERMINADO`
* **Detalle Operativo:**
  1. El gestor de Integratel ingresa al módulo **“Bandeja de Validación de IP Madre”**, consulta el Itemplan Madre y examina el detalle consolidado del monto de diseño desde la opción **“Análisis económico”**.
  2. Hace clic en el botón **“Ver Itemplan Hijos”**, abriendo el panel de control disgregado por tramo.
  3. En esta ventana, el gestor puede registrar comentarios y **aprobar o rechazar de manera individual** tanto el componente de **DISEÑO** como el de **OPERACIÓN** de cada hijo.
  4. *Regla de Rechazo:* En caso se rechace el diseño de un hijo específico, dicho monto no se tomará en cuenta para las solicitudes de OC de la Madre.
  5. Una vez validados los tramos, el Itemplan Madre pasa al estado **`DISEÑO EJECUTADO`** y seguidamente transiciona a **`TERMINADO`**.

---

### 11.7 Generación de Solicitud Edición Orden de Compra IP Madre
* **Objetivo:** Gestionar discrepancias económicas entre la OC inicial estimada y la liquidación real consolidada de diseños.
* **Entradas:** IP Madre en `TERMINADO`, monto Creación OC inicial y sumatoria liquidada de diseños de los hijos.
* **Actividades:** Comparación automática de importes.
* **Salidas:** Solicitud de Edición OC en estado `PENDIENTE` (o ninguna si montos coinciden).
* **Estado Resultante del Itemplan Madre:** `TERMINADO`
* **Detalle Operativo:**
  Una vez validada la obra en su totalidad, el sistema compara:
  *Δ_madre = |Monto Liquidación Diseños Hijos - Monto Creación OC Madre|*
  Si $\Delta_{\text{madre}} > 0$, genera automáticamente una solicitud de tipo **EDICIÓN OC** en estado **`PENDIENTE`**. Si no existe diferencia monetaria, la solicitud no se genera.

---

### 11.8 Generación de Solicitud Certificación Orden de Compra IP Madre
* **Objetivo:** Iniciar la certificación contable del paquete consolidado de diseño del IP Madre.
* **Entradas:** IP Madre validado en `TERMINADO`.
* **Actividades:** Generación automática de solicitud de certificación.
* **Salidas:** Solicitud de Certificación OC creada en estado `EN ESPERA DE ACTA`.
* **Estado Resultante del Itemplan Madre:** `TERMINADO`
* **Detalle Operativo:**
  De forma inmediata a la validación, HubLean emite la solicitud de orden de compra de tipo **CERTIFICACIÓN OC** para el IP Madre en estado **`EN ESPERA DE ACTA`**, iniciando el circuito de firmas digitales.

---

### 11.9 Atención de Solicitud Edición Orden de Compra IP Madre
* **Objetivo:** Ajustar el valor de la OC de diseño macro en SAP ERP según la liquidación consolidada.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** ROBOTOC/GETEC actualiza SAP y registra la atención masiva en HubLean.
* **Salidas:** OC actualizada en SAP y solicitud de edición en estado `ATENDIDO`.
* **Estado Resultante del Itemplan Madre:** `TERMINADO`
* **Detalle Operativo:**
  ROBOTOC o GETEC descarga el reporte CAPEX, actualiza el valor de la orden de compra en SAP ERP, ingresa a la opción **“Atención Masiva de OC Capex/Opex”** y carga el archivo estructurado. La solicitud de edición OC cambia a estado **`ATENDIDO`**.

---

### 11.10 Atención de Solicitud Certificación IP Madre y Carga Mandatoria de Factura
* **Objetivo:** Certificar los diseños del IP Madre y cargar la factura que desbloquea la ejecución de los hijos.
* **Entradas:** Solicitud de Certificación OC, 4 firmas digitales y factura comercial de la consultora.
* **Actividades:** Circuito de firmas digitales, certificación contable en SAP y carga de Factura en Consulta de IP Madre.
* **Salidas:** IP Madre en `CERTIFICADO` y Factura de diseño cargada en el sistema.
* **Estado Resultante del Itemplan Madre:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo (Fase a, Fase b y Carga de Factura):**

  #### a) Firma Digital del IP Madre
  Los firmantes autorizados validan el acta en la **“Bandeja de Firmas Digitales”** respetando el orden secuencial estricto de **`RN-FIJ-020`**:
  **1. Jefe EECC** → **2. Supervisor Integratel** → **3. Jefe TDP** → **4. Gerente TDP**
  Al estampar las 4 firmas, la solicitud pasa a `PENDIENTE DE EDICIÓN` (si resta atender la edición en SAP) o a `PENDIENTE` (si la edición ya fue atendida o no existió). Al transicionar a `PENDIENTE`, el IP Madre pasa al estado **`EN CERTIFICACIÓN`**.

  #### b) Asignación del Código de Certificación
  Con la solicitud en estado `PENDIENTE`, GETEC registra la certificación contable en SAP ERP, accede a **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el código de certificación. La solicitud pasa a **`ATENDIDO`** y el IP Madre transiciona al estado **`CERTIFICADO`**.

  #### ⚠️ Compuerta Bloqueante Clave: Carga de Factura de Diseño
  Ya encontrándose el IP Madre en los estados **`EN CERTIFICACIÓN`** o **`CERTIFICADO`**, el gestor de Integratel debe ingresar al módulo **“Consulta de IP Madre”**, acceder a la opción **“Gestión”** y realizar la **Carga de la Factura de Diseño**.
  Sin esta factura cargada, el sistema bloquea estrictamente la emisión de órdenes de compra de obra para cualquiera de los Itemplans Hijos vinculados.

---

### 11.11 Generación de Solicitud Creación Orden de Compra IP Hijo
* **Objetivo:** Solicitar la OC de ejecución física de obra civil y tendido para el Itemplan Hijo.
* **Entradas:** Factura de diseño cargada en el IP Madre y formato de carga masiva en Excel.
* **Actividades:** El gestor genera la solicitud de OC mediante carga masiva manual.
* **Salidas:** Solicitud de Creación OC generada (exclusiva para Mano de Obra).
* **Estado Resultante del Itemplan Hijo:** `DISEÑO EJECUTADO`
* **Detalle Operativo:**
  El gestor (Integratel) ingresa al módulo **“Gestión Masiva de Orden Compra CAPEX”** y descarga la plantilla en Excel. En dicho archivo completa los datos requeridos:
  [Itemplan Hijo – PEP1 – Monto SAP]
  *Regla Contable de Desacoplamiento (`RN-FIJ-018`):* Esta solicitud **toma exclusivamente el monto de Mano de Obra (MO) de los trabajos físicos**, sin incluir el costo de Diseño (puesto que este ya fue financiado, auditado y pagado en el IP Madre). El Itemplan Hijo permanece en estado **`DISEÑO EJECUTADO`**.

---

### 11.12 Atención de Solicitud Orden de Compra IP Hijo
* **Objetivo:** Crear la Orden de Compra de obra en SAP ERP y habilitar la fase de licencias del tramo.
* **Entradas:** Solicitud de Creación OC del hijo en estado `PENDIENTE`.
* **Actividades:** ROBOTOC/GETEC crea la OC en SAP y carga la atención masiva.
* **Salidas:** OC SAP creada y solicitud en estado `ATENDIDO`.
* **Estado Resultante del Itemplan Hijo:** `EN LICENCIA`
* **Detalle Operativo:**
  ROBOTOC o GETEC descarga el reporte CAPEX, tramita la OC en SAP ERP y carga el detalle en **“Atención Masiva de OC Capex/Opex”**. La solicitud pasa a **`ATENDIDO`**. Consumada la atención, el sistema envía automáticamente el Itemplan Hijo al siguiente estado: **`EN LICENCIA`**.

---

### 11.13 Ejecución de Entidades de Licencia IP Hijo
* **Objetivo:** Gestionar permisos municipales o de vía específicos para el tramo físico en ejecución.
* **Entradas:** OC de obra atendida y entidades identificadas en el tramo.
* **Actividades:** Registrar FUITT o Expediente técnico, datos de entidad y vouchers de pago.
* **Salidas:** Permisos tramitados con comprobantes de pago registrados.
* **Estado Resultante del Itemplan Hijo:** `EN APROBACIÓN`
* **Detalle Operativo:**
  *(Se omite si se marcó "No requiere licencia", saltando a `EN APROBACIÓN`).*  
  La EECC ingresa a **“Gestión”** $\rightarrow$ esfera **“Licencia”**, presiona el botón del *“ojito”* para marcar si la PO de Licencia es **FUITT** o **Expediente Técnico**, registra los datos de la entidad fiscalizadora y carga el voucher de pago de tasas. Al completar los pagos, el Itemplan Hijo transiciona a **`EN APROBACIÓN`**.

---

### 11.14 Atención Vale de Reserva IP Hijo
* **Objetivo:** Asociar el Grafo contable y despachar los materiales de planta externa requeridos en el tramo.
* **Entradas:** PO de Materiales del Itemplan Hijo.
* **Actividades:** Asociar Grafo en subproyecto-pep-grafo y asignar Vale de Reserva (VR) en SAP.
* **Salidas:** VR asignado habilitando el retiro físico en almacén.
* **Estado Resultante del Itemplan Hijo:** `EN OBRA`
* **Detalle Operativo:**
  *(Se omite si se marcó "No requiere material", saltando a `EN OBRA`).*  
  1. El gestor de Integratel asocia el código de Grafo a la PO de materiales a través de la opción **“Subproyecto-pep-grafo”** (a nivel de PEP, Sisego o Itemplan).
  2. Con la imputación `PEP1 - PEP2 - Grafo` configurada, ROBOTSAP o un gestor autorizado asigna el **Vale de Reserva (VR)** oficial emitido desde SAP.
  3. El Itemplan Hijo pasa al estado **`EN OBRA`**, habilitando el inicio de los trabajos físicos en vía pública.

---

### 11.15 Liquidación de la Obra IP Hijo
* **Objetivo:** Liquidar partidas de mano de obra en campo, certificar metrados al 100% y compilar el expediente As-Built.
* **Entradas:** Obra ejecutada físicamente en el tramo.
* **Actividades:** Liquidación manual en Detalle Itemplan, porcentaje 100% con evidencias PDF y control de 4 puntos.
* **Salidas:** Expediente de término de obra cargado y tramo pre-liquidado.
* **Estado Resultante del Itemplan Hijo:** `TERMINADO`
* **Detalle Operativo (Proceso en 3 pasos secuenciales):**

  #### a) Liquidación de PO's manual
  La EECC ingresa a la consola **“Detalle Itemplan”**, abre el desglose de las POs de Mano de Obra y hace clic en **“Liquidar PO MO”** para editar las cantidades reales ejecutadas y/o liquidar la orden.

  #### b) Liquidación (Gestión)
  La EECC ingresa al módulo de **“Gestión”**, esfera de **“Pre Liquidado”**, presiona **“Porcentaje”**, declara las POs de mano de obra al **100%** y carga obligatoriamente:
  1. **PRUEBAS REFLECTOMÉTRICAS (PDF)**
  2. **PERFIL (PDF)**
  Presiona **“Liquidar”** para confirmar el cierre técnico.

  #### c) Carga de Expediente y Validación de 4 Puntos (`RN-FIJ-019`)
  El sistema valida internamente los 4 puntos de control:
  1. ¿Estaciones liquidadas al 100%? (paso b).
  2. ¿Sin Vale de Reserva pendiente? (materiales con VR despachado).
  3. ¿Todas las POs de Mano de Obra liquidadas? (paso a).
  4. ¿Sin solicitudes de anulación pendientes en PO MAT?
  Superados los 4 puntos, la EECC accede a la esfera de **“Terminado”** y adjunta el **Expediente de Término de Obra** (planos As-Built, fotos de ductos/cámaras y protocolos). El Itemplan Hijo transiciona al estado **`TERMINADO`**.

---

### 11.16 Validación de la Obra IP Hijo
* **Objetivo:** Validar la calidad física, documental y de potencia óptica del tramo concluido.
* **Entradas:** Expediente de término, montos liquidados y conformidad en SIROPE (**Estado 4: Conectividad y Potencia Conforme**, según `RN-FIJ-013`).
* **Actividades:** El gestor audita el expediente y decide Aprobar o Rechazar el tramo.
* **Salidas:** Tramo validado para certificación o devuelto a campo.
* **Estado Resultante del Itemplan Hijo:** `TERMINADO` (si aprueba) / `EN OBRA` (si rechaza)
* **Detalle Operativo:**
  El gestor ingresa a la **“Bandeja de Validación de Obras”**, descarga el archivo comprimido desde el campo files en la columna **“Expe_Termino”**, valida el Estado 4 en SIROPE y presiona el botón **“Editar”**:
  * **Aprobar (“Terminar obra”):** Aprueba el tramo. El Itemplan Hijo permanece en **`TERMINADO`**, continuando el flujo y generando automáticamente las solicitudes de **EDICIÓN OC** (si aplica) y **CERTIFICACIÓN OC**.
  * **Rechazar (“Rechazar”):** Devuelve el Itemplan Hijo a **`EN OBRA`** para subsanación física y reliquidación en campo.

---

### 11.17 Generación de Solicitud Edición Orden de Compra IP Hijo
* **Objetivo:** Ajustar el valor de la OC de obra ante diferencias entre el presupuesto inicial y la liquidación de campo.
* **Entradas:** Itemplan Hijo validado en `TERMINADO`, monto Creación OC y monto final liquidado.
* **Actividades:** Comparación automática de importes.
* **Salidas:** Solicitud de Edición OC en estado `PENDIENTE` (o ninguna si importes coinciden).
* **Estado Resultante del Itemplan Hijo:** `TERMINADO`
* **Detalle Operativo:**
  Si $\text{Monto Creación OC} \neq \text{Monto Liquidación Final}$, el sistema genera de forma automática una solicitud de orden de compra de tipo **EDICIÓN OC** en estado **`PENDIENTE`**. Si no existe variación, no se genera.

---

### 11.18 Generación de Solicitud Certificación Orden de Compra IP Hijo
* **Objetivo:** Iniciar la certificación contable definitiva del tramo físico de obra pública.
* **Entradas:** Itemplan Hijo validado en `TERMINADO`.
* **Actividades:** Generación automática de solicitud de certificación.
* **Salidas:** Solicitud de Certificación OC creada en estado `EN ESPERA DE ACTA`.
* **Estado Resultante del Itemplan Hijo:** `TERMINADO`
* **Detalle Operativo:**
  HubLean genera automáticamente la solicitud de orden de compra de tipo **CERTIFICACIÓN OC** en estado **`EN ESPERA DE ACTA`**, habilitando la suscripción de actas de obra civil.

---

### 11.19 Atención de Solicitud Edición Orden de Compra IP Hijo
* **Objetivo:** Actualizar en SAP ERP el importe final de la Orden de Compra del tramo ejecutado.
* **Entradas:** Solicitud de Edición OC en estado `PENDIENTE`.
* **Actividades:** ROBOTOC o GETEC actualiza SAP y registra la atención masiva en HubLean.
* **Salidas:** OC actualizada en SAP y solicitud en estado `ATENDIDO`.
* **Estado Resultante del Itemplan Hijo:** `TERMINADO`
* **Detalle Operativo:**
  ROBOTOC o GETEC descarga el reporte CAPEX, actualiza la OC en SAP ERP y registra el detalle en **“Atención Masiva de OC Capex/Opex”**. La solicitud de edición OC cambia su estado a **`ATENDIDO`**.

---

### 11.20 Atención de Solicitud Certificación Orden de Compra IP Hijo
* **Objetivo:** Certificar contablemente el tramo, registrar firmas electrónicas y cerrar el expediente del Itemplan Hijo.
* **Entradas:** Solicitud de Certificación OC y firmas electrónicas completas.
* **Actividades:** Circuito de firmas digitales y registro de certificación contable en SAP ERP.
* **Salidas:** Acta suscrita, código de certificación asignado y expediente cerrado.
* **Estado Resultante del Itemplan Hijo:** `EN CERTIFICACIÓN` $\longrightarrow$ `CERTIFICADO`
* **Detalle Operativo (Fase a y Fase b):**

  #### a) Firma Digital del Itemplan Hijo
  Los responsables configurados suscriben el acta en la **“Bandeja de Firmas Digitales”** respetando estrictamente el orden secuencial de **`RN-FIJ-020`**:
  **1. Jefe EECC** → **2. Supervisor Integratel** → **3. Jefe TDP** → **4. Gerente TDP**
  Al completar las 4 firmas, la solicitud pasa a `PENDIENTE DE EDICIÓN` (si resta atender la edición) o a `PENDIENTE` (si la edición ya fue atendida). En este último caso, el Itemplan Hijo cambia automáticamente a **`EN CERTIFICACIÓN`**.

  #### b) Asignación del Código / Número de Certificación
  Estando la solicitud en `PENDIENTE`, GETEC registra la certificación contable en SAP ERP, ingresa a **“Atención Masiva de OC Capex/Opex”** y carga el archivo con el código de certificación. La solicitud cambia su estado a **`ATENDIDO`**.
  Con esta última acción, el estado del Itemplan Hijo transiciona definitivamente a **`CERTIFICADO`**, culminando con éxito la ejecución física, documental y contable del tramo de Obra Pública.

---

## 4. Matriz de Estados y Transiciones Desacopladas

### 4.1 Máquina de Estados del Itemplan Madre (Financiamiento de Diseño)

| # | Estado Origen | Evento Disparador | Estado Destino | Actor Responsable | Condición / Detalle de Transición |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Ninguno)* | Gestor registra formulario en "Bandeja Registro IP Madre" | `REGISTRADO` | Gestor Integratel | Genera código `M-AA-MM-XXX` (ej. `M-26-06-045`). |
| **2** | `REGISTRADO` | Gestor asocia PEP1 en "Bandeja Habilitación Presupuestal" | `REGISTRADO` | Gestor Integratel | Genera Solicitud Creación OC Madre en `PENDIENTE`. |
| **3** | `REGISTRADO` | ROBOTOC/GETEC atiende OC Diseño en SAP ERP | `DISEÑO` | ROBOTOC / GETEC | Carga masiva (Cesta/OC/Monto). **Habilita alta de hijos**. |
| **4** | `DISEÑO` | Gestor aprueba diseños de hijos en Bandeja Validación | `DISEÑO EJECUTADO` | Gestor Integratel | Valida análisis económico consolidado. |
| **5** | `DISEÑO EJECUTADO`| HubLean consolida liquidación de ingeniería | `TERMINADO` | HubLean Core | Dispara solicitudes de Edición y Certificación Madre. |
| **6** | `TERMINADO` | 4 Firmas Digitales suscritas y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Solicitud Certificación pasa a `PENDIENTE`. |
| **7** | `EN CERTIFICACIÓN`| GETEC carga Código de Certificación SAP | `CERTIFICADO` | GETEC / SAP ERP | Culmina ciclo de ingeniería de la Madre. |
| **8** | `CERTIFICADO` | Gestor carga Factura en "Consulta IP Madre" | `CERTIFICADO` | Gestor Integratel | **Desbloquea emisión de OC de obra para los Hijos**. |

---

### 4.2 Máquina de Estados del Itemplan Hijo (Tramos Físicos de Obra)

| # | Estado Origen | Evento Disparador | Estado Destino | Actor Responsable | Condición / Detalle de Transición |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *(Ninguno)* | Gestor registra hijo en "Registro Itemplan OP" con Madre | `PRE-REGISTRO` | Gestor Integratel | Requiere que el IP Madre tenga OC atendida. |
| **2** | `PRE-REGISTRO` | Sistema procesa alta inicial | `DISEÑO` | HubLean Core | Transición inmediata desatendida. |
| **3** | `DISEÑO` | EECC cotiza en "Gestión de obra" con SIROPE Estado 3 | `DISEÑO EJECUTADO` | Contratista EECC | Calcula PO Diseño Alta Complejidad (`11000/1/2`). |
| **4** | `DISEÑO EJECUTADO`| Factura cargada en Madre + Gestor carga Excel OC MO | `DISEÑO EJECUTADO` | Gestor Integratel | Emite Solicitud Creación OC exclusiva de MO. |
| **5** | `DISEÑO EJECUTADO`| ROBOTOC/GETEC atiende OC Obra en SAP ERP | `EN LICENCIA` | ROBOTOC / GETEC | Carga masiva con Cesta y OC de Mano de Obra. |
| **6** | `EN LICENCIA` | EECC carga FUITT/Expediente y voucher de pago | `EN APROBACIÓN` | Contratista EECC | Tramitación de licencias (salta si no requiere). |
| **7** | `EN APROBACIÓN` | Gestor asocia Grafo y ROBOTSAP asigna VR | `EN OBRA` | Gestor / ROBOTSAP | Materiales despachados (salta si no requiere). |
| **8** | `EN OBRA` | EECC liquida POs MO, 100% y carga Expe_Termino | `TERMINADO` | Contratista EECC | Supera auditoría interna de 4 puntos (`RN-FIJ-019`). |
| **9** | `TERMINADO` | Gestor rechaza liquidación en Bandeja Validación | `EN OBRA` | Gestor Integratel | EECC debe rectificar y reliquidar en campo. |
| **10**| `TERMINADO` | Gestor pulsa "Terminar obra" con SIROPE Estado 4 | `TERMINADO` | Gestor Integratel | Dispara solicitudes de Edición y Certificación Hijo.|
| **11**| `TERMINADO` | 4 Firmas Digitales suscritas y Edición OC atendida | `EN CERTIFICACIÓN` | Firmantes / HubLean | Solicitud Certificación pasa a `PENDIENTE`. |
| **12**| `EN CERTIFICACIÓN`| GETEC carga Código de Certificación SAP | `CERTIFICADO` | GETEC / SAP ERP | Cierre definitivo del tramo de obra pública. |

---

## 5. Procedimiento Oficial de Clonación de IP Hijo (`Cartilla OO.PP`)

### 5.1 Objetivo y Condiciones
Permite a los Gestores TDP de Obras Públicas disgregar un `Itemplan Hijo` en dos cuando se requiere particionar los trabajos en curso en un determinado tramo físico:
- **Condición de Estado Operativo:** La opción **"Clonar IP"** está disponible únicamente mientras el IP Hijo se encuentra entre los estados **`Diseño`** u **`Obras`**.

### 5.2 Parámetros de la Encuesta de Clonación
1. **`¿REQUIERE DE OT DE SIROPE?`**:
   - **Marcado:** El IP Hijo mantiene la validación de la OT SIROPE en Datos Permanentes para continuar su flujo.
   - **Desmarcado:** No requiere dicha validación.
   - *Regla:* Todo `IP CLON` nace con su propia OT SIROPE generada automáticamente.
2. **`¿SOLO OBRA CIVIL?`**:
   - **Marcado:** En el IP Hijo se ejecutan únicamente los trabajos de Obra Civil (`PO MO OC`), conservando sus POs. Las demás POs de las estaciones trabajadas que no contengan obra civil migran al **`IP CLON`**.
   - **Selección Manual:** Permite desmarcar POs específicas para derivarlas al `IP CLON` mientras las seleccionadas permanecen en el Hijo original.

### 5.3 Consulta y Trazabilidad de Clonación
En la grilla del módulo `Gestión Obra`, el sistema identifica la relación mediante:
- Campo **`ITEM CLONADO`**: Permite buscar el IP clon mediante el código del IP Hijo.
- Columna **`CLON`**: Indicador booleano de obra clonada.
- Columna **`IP CLONADO`**: Muestra el código de origen desde el cual se originó la partición.

---

## 6. Puntos de Integración Asíncrona y Sistemas Externos

1. **Ministerio de Transportes y Comunicaciones (MTC) / Concesionarios Viales / ATU:**
   - Recepción de cartas de interferencia y aprobación de expedientes técnicos consolidados.
2. **SAP ERP (Estructura Presupuestal Desacoplada):**
   - Imputación diferenciada: Itemplan Madre financia exclusivamente Capex de Diseño; Itemplans Hijos financian Capex de Mano de Obra y Materiales (`RN-FIJ-018`).
   - Atención masiva de Órdenes de Compra de Creación, Edición y Certificación.
3. **SIROPE (Sistema de Redes Ópticas y Planta Externa):**
   - Validación de **Estado 3 (Enlace Físico Construido)** previo a la cotización de diseño del hijo (`RN-FIJ-013`).
   - Validación de **Estado 4 (Conectividad y Potencia Óptica Conforme)** previo a la validación final de liquidación.
4. **ROBOTOC / ROBOTSAP / RPA HubLean:**
   - Descarga desatendida del Reporte de Órdenes de Compra CAPEX.
   - Asignación automatizada de Vales de Reserva (VR).
   - Procesamiento masivo de atenciones de OC Capex/Opex.
5. **AWS MSK (FastData Events):**
   - Tópicos de eventos corporativos:
     - `fija.obra_publica.madre_registrada`: Notifica alta del IP Madre en `REGISTRADO`.
     - `fija.obra_publica.madre_oc_atendida`: Desbloquea alta de hijos en `DISEÑO`.
     - `fija.obra_publica.hijo_registrado`: Notifica tramo hijo creado.
     - `fija.obra_publica.diseno_calculado`: Emisión de partidas `11000-0`, `11001-9`, `11002-7`.
     - `fija.obra_publica.madre_certificada`: Notifica certificación consolidada de diseño.
     - `fija.obra_publica.factura_cargada`: Habilita emisión de OCs de obra física.
     - `fija.obra_publica.hijo_liquidado`: Notifica cumplimiento de 4 puntos y término.
     - `fija.obra_publica.hijo_certificado`: Notifica cierre contable definitivo del tramo.

---

## 7. Reglas de Negocio Vinculadas (`RN-XXX`)

Las transiciones y compuertas operativas de este flujo están estrictamente gobernadas por las siguientes reglas de negocio del catálogo oficial:

* **[`RN-GLO-001`](../../../01_glosario/reglas_negocio/globales.md):** Transición Atómica de Estados. Bloquea saltos no autorizados en los ciclos de IP Madre e IP Hijo.
* **[`RN-GLO-002`](../../../01_glosario/reglas_negocio/globales.md):** Auditoría y Trazabilidad Transaccional. Registro en bitácora de habilitación presupuestal, carga masiva y facturas.
* **[`RN-FIJ-001`](../../../01_glosario/reglas_negocio/fija.md):** Integridad y Validación de Alta de Itemplan. Validación de CUI, coordenadas y duplicidad.
* **[`RN-FIJ-013`](../../../01_glosario/reglas_negocio/fija.md):** Protocolo Bidireccional y Validaciones SIROPE. Verificación obligatoria de **Estado 3** en diseño y **Estado 4** en validación de liquidación.
* **[`RN-FIJ-018`](../../../01_glosario/reglas_negocio/fija.md):** Desacoplamiento de Diseño y Obra en Obra Pública. El Itemplan Madre financia y tramita exclusivamente las partidas de diseño de alta ingeniería (`11000-0`, `11001-9`, `11002-7`); los Itemplans Hijos ejecutan y liquidan las partidas físicas de obra civil y materiales.
* **[`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md):** Los 4 Puntos de Control Obligatorios para Liquidar Obra. Validación interna de estaciones 100%, materiales con VR, POs MO liquidadas y sin solicitudes de anulación pendientes previo al paso a `TERMINADO`.
* **[`RN-FIJ-020`](../../../01_glosario/reglas_negocio/fija.md):** Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación. Orden secuencial inmutable de 4 niveles (`Jefe EECC` $\prec$ `Supervisor Integratel` $\prec$ `Jefe TDP` $\prec$ `Gerente TDP`).

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-14 | Analista de Procesos | Levantamiento inicial de especificación y flujo de obras públicas madre. |
| `2.0.0` | 2026-11-03 | Antigravity AI / CoE | Estandarización a 8 secciones canónicas Docs-as-Code y gobernanza Poka-Yoke. |
