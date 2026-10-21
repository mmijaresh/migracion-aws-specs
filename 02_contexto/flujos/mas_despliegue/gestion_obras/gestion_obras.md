---
flow_id: "FLUJO-MAS-GES-OBRAS-HUB"
name: "Flujo de Gestión de Obras: Hub Centralizador de Despliegue, Validación y Liquidación"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-001"
    - "HU-MAS-GES-002"
    - "HU-MAS-GES-003"
    - "HU-MAS-GES-004"
    - "HU-MAS-GES-005"
    - "HU-MAS-GES-006"
    - "HU-MAS-GES-007"
    - "HU-MAS-GES-008"
    - "HU-MAS-GES-009"
    - "HU-MAS-GES-010"
    - "HU-MAS-GES-011"
    - "HU-MAS-GES-012"
    - "HU-MAS-GES-013"
    - "HU-MAS-GES-014"
    - "HU-MAS-GES-015"
    - "HU-MAS-GES-016"
    - "HU-MAS-GES-017"
  antecessor_stories:
    - "HU-MAS-MNT-001"
    - "HU-MAS-ADM-001"
  successor_stories:
    - "HU-MAS-FIN-001"
legacy_trace:
  menu_name: "Gestión de Obras (+ Despliegues)"
  submenus:
    - name: "Gestion Integral"
      routes:
        - route: "getBandejaReembolsoLicenciaMovil"
          permission_db_id: 331
    - name: "Itemplan Grupal + Despliegues"
      routes:
        - route: "ItemplanBolsa/consulta"
          permission_db_id: 450
        - route: "ItemplanBolsa/registro"
          permission_db_id: 449
    - name: "Proceso + Despliegues"
      routes:
        - route: "getUpdCodigoUnico"
          permission_db_id: 333
        - route: "getAsocPartidaxSubProyecto"
          permission_db_id: 342
        - route: "getBandejaAprobPoEquipo"
          permission_db_id: 341
        - route: "bandejaRechazados"
          permission_db_id: 103
        - route: "bandejaValidacion"
          permission_db_id: 99
        - route: "getMantenimientoSbe"
          permission_db_id: 334
        - route: "pqt_consulta"
          permission_db_id: 201
        - route: "getConsultaMargenPep"
          permission_db_id: 335
        - route: "getQuiebresProveedor"
          permission_db_id: 336
        - route: "extrac"
          permission_db_id: 28
        - route: "getMantContrato"
          permission_db_id: 338
        - route: "regindPI"
          permission_db_id: 92
        - route: "reguEviIpMasDespliegue"
          permission_db_id: 332
    - name: "Transferencia + Despliegues"
      routes:
        - route: "sapfiv2"
          permission_db_id: 322
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-002"
  - "RN-MAS-004"
  - "RN-MAS-005"
  - "RN-MAS-006"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-012"
  - "RN-MAS-013"
  - "RN-MAS-018"
  - "RN-MAS-019"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Hub Centralizador de Despliegue, Validación y Liquidación

> **Identificador:** `FLUJO-MAS-GES-OBRAS-HUB`  
> **Propósito Operativo:** Consola centralizadora y macroflujo de gobierno para el ciclo integral de ejecución, validación técnica, certificación, liquidación y auditoría de obras en el dominio Más Despliegue. Este hub articula cuatro submenús operacionales (Gestión Integral, Itemplan Grupal, Proceso + Despliegues y Transferencia + Despliegues), integrando la gestión de expedientes individuales y grupales, la aprobación y rechazo de órdenes de compra (PO), el control de evidencias fotográficas en AWS S3, la actualización de catálogos SBE/contratos y la sincronización financiera con SAP ERP.  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  
> **Aplicación:** Plan Obra 2.1 / HubLean  

---

## 1. Objetivo y Alcance Funcional del Macroflujo

### 1.1 Propósito Operativo y Arquitectura de Módulos
El ciclo de gestión operativa de obras en Más Despliegue comprende la ejecución física en campo por las Empresas Colaboradoras (EECC), la supervisión de hitos técnicos, la validación de licencias municipales reembolsables, la emisión de órdenes de compra (PO) de mano de obra y suministro, y el cierre documental hacia SAP ERP.

Para garantizar la granularidad idónea requerida por la metodología ágil (Docs-as-Code e historias Jira de la Épica `HL-133`), la navegación se estructura en **17 flujos operacionales desacoplados**:

```text
Gestión de Obras (+ Despliegues)
│
├── 📂 Submenú 1: Gestión Integral
│   └── 🧾 1. Validación Reembolsos (/getBandejaReembolsoLicenciaMovil) ──> validacion_reembolsos.md
│
├── 📂 Submenú 2: Itemplan Grupal + Despliegues
│   ├── 🔍 2. Consulta IP Grupal (/ItemplanBolsa/consulta) ─────────────> consulta_ip_grupal.md
│   └── 📝 3. Registro IP Grupal (/ItemplanBolsa/registro) ─────────────> registro_ip_grupal.md
│
├── 📂 Submenú 3: Proceso + Despliegues
│   ├── 📍 4. Actualización de Sitios (/getUpdCodigoUnico) ─────────────> actualizacion_sitios.md
│   ├── 🔗 5. Asociación Partidas SBE (/getAsocPartidaxSubProyecto) ────> asociacion_partidas_sbe.md
│   ├── ✅ 6. Bandeja Aprobación PO Equipo (/getBandejaAprobPoEquipo) ──> bandeja_aprobacion_po_equipo.md
│   ├── 🚫 7. Bandeja PO Rechazadas (/bandejaRechazados) ───────────────> bandeja_po_rechazadas.md
│   ├── 🔍 8. Bandeja Validación (/bandejaValidacion) ───────────────────> bandeja_validacion.md
│   ├── 📥 9. Carga de Partidas SBE (/getMantenimientoSbe) ─────────────> carga_partidas_sbe.md
│   ├── 🖥️ 10. Consulta + Despliegues (/pqt_consulta) ───────────────────> consulta_mas_despliegue.md
│   ├── 📊 11. Consulta Margen Pep (/getConsultaMargenPep) ─────────────> consulta_margen_pep.md
│   ├── ⚠️ 12. Consulta Quiebres Proveedor (/getQuiebresProveedor) ─────> consulta_quiebres_proveedor.md
│   ├── 📦 13. Extractor (/extrac) ─────────────────────────────────────> extractor.md
│   ├── 📑 14. Mantenimiento Contrato & Partidas (/getMantContrato) ────> mantenimiento_contrato_partidas.md
│   ├── 🏗️ 15. Registro Obra (/regindPI) ───────────────────────────────> registro_obra.md
│   └── 📸 16. Regularización Evidencia (/reguEviIpMasDespliegue) ──────> regularizacion_evidencia.md
│
└── 📂 Submenú 4: Transferencia + Despliegues
    └── 🔄 17. Sap Fija (/sapfiv2) ─────────────────────────────────────> transferencia_sap_fija.md
```

---

### 1.2 Catálogo de Flujos Operacionales Desglosados

1. **VALIDACIÓN REEMBOLSOS ([`validacion_reembolsos.md`](validacion_reembolsos.md) - Permiso DB `331`):**  
   Control y liquidación de reembolsos por licencias municipales pagadas por la contrata en proyectos móviles/PI, habilitando la generación de OC OPEX asociada.
2. **CONSULTA IP GRUPAL ([`consulta_ip_grupal.md`](consulta_ip_grupal.md)):**  
   Bandeja ejecutiva de monitoreo de bolsas de obras (`itemplan_bolsa`), gestión de firmas digitales, auditoría de actas de certificación en PDF y seguimiento de obras hijas.
3. **REGISTRO IP GRUPAL ([`registro_ip_grupal.md`](registro_ip_grupal.md)):**  
   Alta integral de bolsa madre con imputación presupuestal OPEX, asignación de contrato marco padre y asociación atómica de Itemplans hijos.
4. **ACTUALIZACIÓN DE SITIOS ([`actualizacion_sitios.md`](actualizacion_sitios.md) - Permiso DB `333`):**  
   Carga masiva Excel para actualizar y validar códigos únicos de estación y sitios en obras activas, sincronizando contra la base técnica de Sites Inventory.
5. **ASOCIACIÓN PARTIDAS SBE ([`asociacion_partidas_sbe.md`](asociacion_partidas_sbe.md) - Permiso DB `342`):**  
   Parametrización por lote de partidas autorizadas por subproyecto, zona geográfica, empresa colaboradora y contrato marco padre.
6. **BANDEJA APROBACIÓN PO EQUIPO ([`bandeja_aprobacion_po_equipo.md`](bandeja_aprobacion_po_equipo.md) - Permiso DB `341`):**  
   Aprobación técnica de órdenes de compra de suministros y equipos vinculados a vales de reserva de materiales.
7. **BANDEJA PO RECHAZADAS ([`bandeja_po_rechazadas.md`](bandeja_po_rechazadas.md)):**  
   Gestión y auditoría de órdenes de compra (PO) de mano de obra rechazadas en liquidación o cotización, permitiendo su reformulación.
8. **BANDEJA VALIDACIÓN ([`bandeja_validacion.md`](bandeja_validacion.md)):**  
   Consola central de validación técnica de obras pre-liquidadas por la contrata, con revisión estricta de evidencias fotográficas para autorizar el paso a `TERMINADO`.
9. **CARGA DE PARTIDAS SBE ([`carga_partidas_sbe.md`](carga_partidas_sbe.md) - Permiso DB `334`):**  
   Importación masiva Excel de partidas y baremos SBE, controlando su integridad referencial contra los contratos marco vigentes.
10. **CONSULTA + DESPLIEGUES ([`consulta_mas_despliegue.md`](consulta_mas_despliegue.md)):**  
    Consola maestra de control, seguimiento de estados (`EN OBRA`, `PRE-LIQUIDADO`, `TERMINADO`), gestión de solicitudes de exceso y gobierno documental.
11. **CONSULTA MARGEN PEP ([`consulta_margen_pep.md`](consulta_margen_pep.md) - Permiso DB `335`):**  
    Consulta ejecutiva de disponibilidad financiera por PEPs móviles, estaciones y fases.
12. **CONSULTA QUIEBRES PROVEEDOR ([`consulta_quiebres_proveedor.md`](consulta_quiebres_proveedor.md) - Permiso DB `336`):**  
    Monitoreo de expedientes retenidos por quiebre presupuestal o falta de saldo en SAP por contratista.
13. **EXTRACTOR ([`extractor.md`](extractor.md)):**  
    Motor centralizado de extracción de datos masivos y reportería analítica operacional (movimientos, avances, órdenes de compra y partidas).
14. **MANTENIMIENTO CONTRATO & PARTIDAS ([`mantenimiento_contrato_partidas.md`](mantenimiento_contrato_partidas.md) - Permiso DB `338`):**  
    Consulta y desvinculación controlada de partidas asignadas a contratos marco SBE.
15. **REGISTRO OBRA ([`registro_obra.md`](registro_obra.md)):**  
    Alta unitaria de proyectos y obras de Planta Interna / Móvil, georreferenciación y cálculo de cronogramas.
16. **REGULARIZACIÓN EVIDENCIA ([`regularizacion_evidencia.md`](regularizacion_evidencia.md) - Permiso DB `332`):**  
    Carga masiva contingente y sincronización hacia AWS S3 de evidencias fotográficas obligatorias para el cierre de obras.
17. **TRANSFERENCIA SAP FIJA ([`transferencia_sap_fija.md`](transferencia_sap_fija.md) - Permiso DB `322`):**  
    Conciliación y reproceso de tramas de pedidos y órdenes de compra reportadas por SAP Fija v2.

---

### 1.3 Matriz RACI Consolidada del Macroflujo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Submódulo Operacional | Administrador Despliegue | Supervisor Técnico (TDP) | Empresa Colaboradora (EECC) | Gestor Financiero / Control | AWS S3 / SAP ERP |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Validación Reembolsos** | **A / R** | C | **R** (Sustenta Gasto) | **A** (Valida Reembolso) | **S** (OC OPEX SAP) |
| **2. Consulta IP Grupal** | **A / R** | C | I | C | **S** (PDF Firmado) |
| **3. Registro IP Grupal** | **A / R** | C | I | **A** (Imputación OPEX) | **S** (Contrato SAP) |
| **4. Actualización Sitios** | **A / R** | C | I | I | **S** (Sites Inventory) |
| **5. Asociación Partidas SBE** | **A / R** | C | I | C | **S** (Contrato Marco) |
| **6. Aprobación PO Equipo** | **A / R** | **A / R** | I | C | **S** (Vales Reserva SAP) |
| **7. PO Rechazadas** | **A / R** | **A** (Audita) | **R** (Corrige) | I | **S** (Trazabilidad) |
| **8. Bandeja Validación** | C | **A / R** (Aprueba) | **R** (Liquida/Fotos) | I | **S** (AWS S3 Fotos) |
| **9. Carga Partidas SBE** | **A / R** | C | I | C | **S** (Maestro Tarifario) |
| **10. Consulta Despliegues** | **A / R** | **A / R** | **R** (Monitorea) | C | **S** (Core HubLean) |
| **11. Consulta Margen PEP** | C | C | I | **A / R** | **S** (Saldos SAP MM/PS) |
| **12. Quiebres Proveedor** | C | C | **R** (Monitorea) | **A / R** | **S** (Solped SAP) |
| **13. Extractor** | **A / R** | I | I | **A / R** | **S** (Export CSV/XLSX) |
| **14. Mant. Contrato & Part.**| **A / R** | C | I | C | **S** (Contratos SAP) |
| **15. Registro Obra** | **A / R** | C | I | C | **S** (Core PlanObra) |
| **16. Regularización Evidencias**| **A / R** | C | **R** (Sube Lote) | I | **S** (AWS S3 Bucket) |
| **17. Transferencia SAP Fija** | **A / R** | I | I | **A / R** | **S** (Tramas SAP RFC) |

---

## 2. Diagrama de Navegación Operativa Macro (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Consola de Navegación: Gestión de Obras (+ Despliegues)"]
        start_hub(["🟢 Acceso al Menú Principal"]) --> check_session{"❓ ¿Sesión Activa y Token JWT Válido?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> menu_choice{"📂 Seleccionar Submenú"}
    end

    subgraph S2 ["2. Submenús Especializados"]
        menu_choice -- "Gestión Integral" --> m1["🧾 1. Validación Reembolsos (/getBandejaReembolsoLicenciaMovil)"]
        
        menu_choice -- "Itemplan Grupal + Despliegues" --> m2_hub{"Itemplan Grupal"}
        m2_hub --> m2_cons["🔍 2. Consulta IP Grupal (/ItemplanBolsa/consulta)"]
        m2_hub --> m2_reg["📝 3. Registro IP Grupal (/ItemplanBolsa/registro)"]

        menu_choice -- "Proceso + Despliegues" --> m3_hub{"Proceso + Despliegues"}
        m3_hub --> m3_upd["📍 4. Actualización Sitios (/getUpdCodigoUnico)"]
        m3_hub --> m3_asoc["🔗 5. Asociación Partidas SBE (/getAsocPartidaxSubProyecto)"]
        m3_hub --> m3_aprob_eq["✅ 6. Aprobación PO Equipo (/getBandejaAprobPoEquipo)"]
        m3_hub --> m3_rech["🚫 7. Bandeja PO Rechazadas (/bandejaRechazados)"]
        m3_hub --> m3_val["🔍 8. Bandeja Validación (/bandejaValidacion)"]
        m3_hub --> m3_carga_sbe["📥 9. Carga de Partidas SBE (/getMantenimientoSbe)"]
        m3_hub --> m3_cons_core["🖥️ 10. Consulta + Despliegues (/pqt_consulta)"]
        m3_hub --> m3_margen["📊 11. Consulta Margen Pep (/getConsultaMargenPep)"]
        m3_hub --> m3_quiebre["⚠️ 12. Quiebres Proveedor (/getQuiebresProveedor)"]
        m3_hub --> m3_extrac["📦 13. Extractor (/extrac)"]
        m3_hub --> m3_contrato["📑 14. Mant. Contrato & Partidas (/getMantContrato)"]
        m3_hub --> m3_reg_obra["🏗️ 15. Registro Obra (/regindPI)"]
        m3_hub --> m3_regu_evi["📸 16. Regularización Evidencia (/reguEviIpMasDespliegue)"]

        menu_choice -- "Transferencia + Despliegues" --> m4["🔄 17. Sap Fija (/sapfiv2)"]
    end

    subgraph S3 ["3. Interoperabilidad con Servicios Target"]
        m1 --> sap_service["💼 SAP MM / PS: Generación Solped & OC"]
        m2_cons --> cert_service["📄 Generador de Actas y Firmas Digitales"]
        m3_val --> s3_service["☁️ AWS S3: Custodia Inmutable de Evidencias Fotográficas"]
        m3_regu_evi --> s3_service
        m3_cons_core --> core_db[(Aurora PostgreSQL - DB)]
        m4 --> sap_service
    end
```

---

## 3. Matriz de Trazabilidad e Integración con Jira (Épica HL-133)

| ID Historia | Código de Flujo | Nombre del Flujo Operacional | Ruta Legacy / Endpoint | Permiso DB (SSOT) | Padre DB | Archivo Detallado |
|---|---|---|---|:---:|:---:|---|
| **HU-MAS-GES-001** | `FLUJO-MAS-GES-REEMBOLSO-LICENCIA` | Validación de Reembolsos de Licencias | `/getBandejaReembolsoLicenciaMovil` | `331` | `54` / `237` | [`validacion_reembolsos.md`](validacion_reembolsos.md) |
| **HU-MAS-GES-002** | `FLUJO-MAS-GES-CONSULTA-IP-GRUPAL` | Consulta y Monitoreo de Itemplan Grupal | `/ItemplanBolsa/consulta` | `450` | `448` | [`consulta_ip_grupal.md`](consulta_ip_grupal.md) |
| **HU-MAS-GES-003** | `FLUJO-MAS-GES-REGISTRO-IP-GRUPAL` | Registro y Alta de Itemplan Grupal Bolsa | `/ItemplanBolsa/registro` | `449` | `448` | [`registro_ip_grupal.md`](registro_ip_grupal.md) |
| **HU-MAS-GES-004** | `FLUJO-MAS-GES-UPD-SITIOS` | Actualización Masiva de Código Único de Sitios | `/getUpdCodigoUnico` | `333` | `54` | [`actualizacion_sitios.md`](actualizacion_sitios.md) |
| **HU-MAS-GES-005** | `FLUJO-MAS-GES-ASOC-PARTIDAS-SBE` | Asociación de Partidas SBE por Subproyecto | `/getAsocPartidaxSubProyecto` | `342` | `54` | [`asociacion_partidas_sbe.md`](asociacion_partidas_sbe.md) |
| **HU-MAS-GES-006** | `FLUJO-MAS-GES-APROB-PO-EQUIPO` | Bandeja de Aprobación de PO de Equipo | `/getBandejaAprobPoEquipo` | `341` | `54` | [`bandeja_aprobacion_po_equipo.md`](bandeja_aprobacion_po_equipo.md) |
| **HU-MAS-GES-007** | `FLUJO-MAS-GES-PO-RECHAZADAS` | Gestión y Monitoreo de PO Rechazadas | `/bandejaRechazados` | `103` | `54` | [`bandeja_po_rechazadas.md`](bandeja_po_rechazadas.md) |
| **HU-MAS-GES-008** | `FLUJO-MAS-GES-BANDEJA-VALIDACION` | Bandeja de Validación Técnica de Obras | `/bandejaValidacion` | `99` | `54` | [`bandeja_validacion.md`](bandeja_validacion.md) |
| **HU-MAS-GES-009** | `FLUJO-MAS-GES-CARGA-PARTIDAS-SBE` | Carga e Importación de Partidas SBE | `/getMantenimientoSbe` | `334` | `54` | [`carga_partidas_sbe.md`](carga_partidas_sbe.md) |
| **HU-MAS-GES-010** | `FLUJO-MAS-GES-CONSULTA-DESPLIEGUE`| Consola Central de Consulta + Despliegues | `/pqt_consulta` | `201` | `54` | [`consulta_mas_despliegue.md`](consulta_mas_despliegue.md) |
| **HU-MAS-GES-011** | `FLUJO-MAS-GES-CONSULTA-MARGEN-PEP`| Consulta Financiera de Margen PEP Móvil | `/getConsultaMargenPep` | `335` | `54` | [`consulta_margen_pep.md`](consulta_margen_pep.md) |
| **HU-MAS-GES-012** | `FLUJO-MAS-GES-QUIEBRES-PROVEEDOR` | Consulta de Quiebres Presupuestales Proveedor| `/getQuiebresProveedor` | `336` | `54` | [`consulta_quiebres_proveedor.md`](consulta_quiebres_proveedor.md) |
| **HU-MAS-GES-013** | `FLUJO-MAS-GES-EXTRACTOR` | Extractor Analítico Masivo Transaccional | `/extrac` | `28` | `54` | [`extractor.md`](extractor.md) |
| **HU-MAS-GES-014** | `FLUJO-MAS-GES-MANT-CONTRATO` | Mantenimiento de Contratos y Partidas SBE | `/getMantContrato` | `338` | `54` | [`mantenimiento_contrato_partidas.md`](mantenimiento_contrato_partidas.md) |
| **HU-MAS-GES-015** | `FLUJO-MAS-GES-REG-OBRA` | Registro Individual de Obra Planta Interna | `/regindPI` | `92` | `54` | [`registro_obra.md`](registro_obra.md) |
| **HU-MAS-GES-016** | `FLUJO-MAS-GES-REGU-EVIDENCIA` | Regularización Masiva de Evidencias S3 | `/reguEviIpMasDespliegue` | `332` | `54` | [`regularizacion_evidencia.md`](regularizacion_evidencia.md) |
| **HU-MAS-GES-017** | `FLUJO-MAS-GES-TRANSF-SAP-FIJA` | Transferencia y Conciliación SAP Fija v2 | `/sapfiv2` | `322` | `321` | [`transferencia_sap_fija.md`](transferencia_sap_fija.md) |

---

## 4. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad y Campos Obligatorios):** Todo Itemplan registrado debe contar con subproyecto, empresa colaboradora, central/estación y fecha prevista de finalización.
* **`RN-MAS-004` (Custodia de Evidencias en Liquidación):** La transición de una obra al estado `TERMINADO` exige de manera mandatoria la validación técnica de evidencias fotográficas cargadas en AWS S3.
* **`RN-MAS-005` (Rechazo de Liquidación):** En caso de inconsistencia técnica o documental en campo, el supervisor técnico rechaza la obra indicando el motivo formal, regresándola a revisión.
* **`RN-MAS-011` (Gobierno de Itemplan Grupal Bolsa):** Toda obra hija asociada a una bolsa madre hereda el contrato marco, la imputación OPEX y la EECC del expediente padre.
* **`RN-MAS-018` (Unicidad de PO de Mano de Obra Activa):** Ninguna obra puede contar con más de una PO de MO activa en estado emitido o en validación sin haber resuelto las anteriores.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La emisión de órdenes de compra se sujeta estrictamente a la disponibilidad presupuestal en SAP MM/PS y la vigencia del contrato marco de la contrata.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda transacción de aprobación, rechazo, anulación o modificación de obra se registra con timestamp y usuario de sesión.
* **`RN-GLO-002` (RBAC):** La visibilidad de datos y capacidad de validación técnica están estrictamente restringidas según el rol y la zona geográfica asignada.
