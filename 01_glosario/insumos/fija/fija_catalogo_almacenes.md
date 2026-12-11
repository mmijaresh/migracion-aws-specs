---
catalog_id: "CAT-FIJ-ALMACENES"
name: "Catálogo Maestro SSOT: Centros, Almacenes y Asignación por Jefatura y EECC (Red Fija)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "HubLean / Plan Obra 2.0 / Genesis"
version: "1.0.0"
status: "Oficial"
ssot_source: "fija_catalogo_almacenes.csv"
applicable_business_rules:
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-037"
  - "RN-FIJ-056"
dependent_flows:
  - "gestion_vr-bandeja_aprobacion.md"
  - "gestion_vr-bandeja_aprobacion_opex.md"
  - "gestion_vr-bandeja_pre_aprobacion.md"
  - "solicitud_vales_reserva.md"
---

# Catálogo Maestro de Almacenes - Planta Fija (`fija_catalogo_almacenes`)

> **Ubicación Oficial:** `01_glosario/insumos/fija/fija_catalogo_almacenes.md`  
> **Archivo de Datos Tabular:** [fija_catalogo_almacenes.csv](fija_catalogo_almacenes.csv) (159 combinaciones activas)  
> **Fuente de Verdad Universal (SSOT):** Catálogo maestro de centros logísticos, almacenes de aprovisionamiento, jefaturas territoriales y Empresas Colaboradoras (EE.CC.) homologadas en Planta Fija para la gestión de materiales y emisión de Vales de Reserva (VR).  
> **Reglas de Negocio Vinculadas:** [RN-FIJ-005](../../reglas_negocio/fija.md#rn-fij-005-verificación-y-reserva-presupuestal-de-materiales-para-vales-de-reserva-vr), [RN-FIJ-023](../../reglas_negocio/fija.md#rn-fij-023-control-bloqueante-de-cupos-de-obra-por-fase-anual), [RN-FIJ-037](../../reglas_negocio/fija.md#rn-fij-037-asignación-restricción-y-flexibilidad-de-empresa-colaboradora-eecc-por-zona-y-trazabilidad-geográfica)

---

## 1. Descripción General y Dimensionamiento

Este insumo contiene la relación maestra de centros logísticos, códigos de almacén, jefaturas territoriales y Empresas Colaboradoras (EE.CC.) asignadas en el sistema PlanObra para la gestión de materiales y generación de Vales de Reserva (VR) en Planta Fija.

### 1.1 Métricas Consolidadas

| Métrica / Dimensión | Valor Consolidado | Descripción de Gobernanza Logística |
| :--- | :---: | :--- |
| **Total de Registros / Combinaciones Activas** | **159** | Universo de combinaciones operativas Jefatura-EECC con almacén asignado. |
| **Centro Logístico Homologado** | **PR02** | Centro logístico único corporativo de Planta Fija nacional en SAP ERP. |
| **Códigos de Almacén Únicos** | **53** | Total de códigos alfanuméricos de almacén físico/virtual parametrizados. |
| **Jefaturas Territoriales Cubiertas** | **26** | Demarcaciones zonales y provinciales de gestión de obra en Planta Fija. |
| **Empresas Colaboradoras (EE.CC.)** | **13** | Contratistas homologadas con operaciones logísticas activas. |

---

### 1.2 Distribución por Empresa Colaboradora (EE.CC.)

| Empresa Colaboradora (`EECC`) | Asignaciones Activas | Participación (%) | Ámbitos Territoriales / Jefaturas Principales |
| :--- | :---: | :---: | :--- |
| **`LARI`** | 25 | 15.72% | Lima (Este, Norte, Oeste, Sur), Arequipa, Chiclayo, Huancayo, Huaraz, Trujillo |
| **`DOMINION`** | 24 | 15.09% | Lima (Este, Norte, Oeste, Sur), Arequipa, Cajamarca, Chiclayo, Cusco, Ica, Tacna |
| **`COMFICA`** | 23 | 14.47% | Lima (Este, Norte, Oeste, Sur), Arequipa, Cajamarca, Chiclayo, Cusco, Pucallpa |
| **`COBRA`** | 23 | 14.47% | Lima (Este, Norte, Oeste, Sur), Arequipa, Chiclayo, Cusco, Huancayo, Piura |
| **`LITEYCA`** | 22 | 13.84% | Lima (Este, Norte, Oeste, Sur), Arequipa, Chimbote, Huacho, Huaraz, Juliaca |
| **`TECHTRONIC`** | 9 | 5.66% | Lima (Este, Norte, Oeste, Sur), Cajamarca, Chiclayo, Piura, Tarapoto, Trujillo |
| **`EZENTIS`** | 9 | 5.66% | Lima (Este, Norte, Oeste, Sur), Arequipa, Cusco, Juliaca, Puno, Tacna |
| **`CAMPERU`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **`FIBERHOME`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **`HF TELECOM`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **`HUAWEI`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **`TOTALTEK`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **`YOFC`** | 4 | 2.52% | Lima Este, Lima Norte, Lima Oeste, Lima Sur |
| **TOTAL** | **159** | **100.0%** | **13 Contratistas Homologadas a Nivel Nacional** |

---

### 1.3 Distribución Territorial por Jefatura

| Jefatura Territorial | Asignaciones | EE.CC. con Almacén Habilitado |
| :--- | :---: | :--- |
| **Lima Este** | 13 | CAMPERU, COBRA, COMFICA, DOMINION, EZENTIS, FIBERHOME, HF TELECOM, HUAWEI, LARI, LITEYCA, TECHTRONIC, TOTALTEK, YOFC |
| **Lima Norte** | 13 | CAMPERU, COBRA, COMFICA, DOMINION, EZENTIS, FIBERHOME, HF TELECOM, HUAWEI, LARI, LITEYCA, TECHTRONIC, TOTALTEK, YOFC |
| **Lima Oeste** | 13 | CAMPERU, COBRA, COMFICA, DOMINION, EZENTIS, FIBERHOME, HF TELECOM, HUAWEI, LARI, LITEYCA, TECHTRONIC, TOTALTEK, YOFC |
| **Lima Sur** | 13 | CAMPERU, COBRA, COMFICA, DOMINION, EZENTIS, FIBERHOME, HF TELECOM, HUAWEI, LARI, LITEYCA, TECHTRONIC, TOTALTEK, YOFC |
| **Arequipa** | 6 | COBRA, COMFICA, DOMINION, EZENTIS, LARI, LITEYCA |
| **Cajamarca** | 6 | COBRA, COMFICA, DOMINION, LARI, LITEYCA, TECHTRONIC |
| **Chiclayo** | 6 | COBRA, COMFICA, DOMINION, LARI, LITEYCA, TECHTRONIC |
| **Cusco** | 6 | COBRA, COMFICA, DOMINION, EZENTIS, LARI, LITEYCA |
| **Juliaca** | 6 | COBRA, COMFICA, DOMINION, EZENTIS, LARI, LITEYCA |
| **Piura** | 6 | COBRA, COMFICA, DOMINION, LARI, LITEYCA, TECHTRONIC |
| **Tacna** | 6 | COBRA, COMFICA, DOMINION, EZENTIS, LARI, LITEYCA |
| **Trujillo** | 6 | COBRA, COMFICA, DOMINION, LARI, LITEYCA, TECHTRONIC |
| **Ayacucho** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Chimbote** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Huacho** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Huancayo** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Huanuco** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Huaraz** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Iquitos** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Pucallpa** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Tarma** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Tumbes** | 5 | COBRA, COMFICA, DOMINION, LARI, LITEYCA |
| **Tarapoto** | 3 | COBRA, LARI, TECHTRONIC |
| **Chincha** | 2 | DOMINION, LARI |
| **Ica** | 2 | DOMINION, LARI |
| **Puno** | 2 | COMFICA, EZENTIS |

---

## 2. Reglas de Negocio Asociadas

1. **Centro Logístico Único (`PR02`):** Todos los registros del catálogo operan de forma mandatoria bajo el código de centro `PR02` (Centro Logístico de Planta Fija nacional en SAP ERP). No se permite el uso de centros logísticos alternativos en obras de este dominio.
2. **Asignación Determinística de Almacén:** El código de almacén se determina por el cruce determinístico bidimensional entre la **Jefatura** territorial del ItemPlan y la **Empresa Colaboradora (EE.CC.)** asignada a la orden de trabajo (PTR/PO).
3. **Resolución en Generación y Liquidación de Vales de Reserva (VR):** Al generar o auditar órdenes de compra y vales de reserva de materiales en los módulos de aprobación (ej. `liquiOpex` o `liqui`), el sistema resuelve el almacén de despacho consultando este catálogo mediante la tupla `(CODIGO_CENTRO='PR02', JEFATURA, EECC)`.
4. **Integridad y Restricción de Despacho (`Poka-Yoke`):** Si una combinación de Jefatura y EE.CC. no cuenta con almacén parametrizado en este catálogo maestro, la emisión y aprobación del Vale de Reserva se bloquea de forma preventiva, notificando al usuario administrador para su respectiva parametrización.

---

## 3. Tabla Maestra de Almacenes por Jefatura y EE.CC.

| # | CODIGO CENTRO | CODIGO ALMACEN | JEFATURA | EE.CC. |
|---:|:---|:---|:---|:---|
| 1 | PR02 | AJ25 | Huanuco | LARI |
| 2 | PR02 | AL69 | Huancayo | LARI |
| 3 | PR02 | AL70 | TARMA | LARI |
| 4 | PR02 | AN49 | Chiclayo | COBRA |
| 5 | PR02 | AU50 | Piura | COBRA |
| 6 | PR02 | AU50 | Tumbes | COBRA |
| 7 | PR02 | AW14 | Tarapoto | COBRA |
| 8 | PR02 | BB25 | Huaraz | LITEYCA |
| 9 | PR02 | BB29 | Chimbote | LITEYCA |
| 10 | PR02 | BD11 | Arequipa | EZENTIS |
| 11 | PR02 | BD30 | Arequipa | DOMINION |
| 12 | PR02 | BD34 | Chimbote | LARI |
| 13 | PR02 | BE03 | Ayacucho | LARI |
| 14 | PR02 | BF04 | Cajamarca | COBRA |
| 15 | PR02 | BF08 | Cajamarca | COMFICA |
| 16 | PR02 | BF12 | Cajamarca | TECHTRONIC |
| 17 | PR02 | BH01 | CUSCO | COMFICA |
| 18 | PR02 | BH11 | CUSCO | EZENTIS |
| 19 | PR02 | BI01 | Ica | LARI |
| 20 | PR02 | BK12 | CHINCHA | LARI |
| 21 | PR02 | BK16 | Ayacucho | DOMINION |
| 22 | PR02 | BK16 | Ica | DOMINION |
| 23 | PR02 | BK20 | CHINCHA | DOMINION |
| 24 | PR02 | BL24 | Huancayo | DOMINION |
| 25 | PR02 | BM11 | Trujillo | COBRA |
| 26 | PR02 | BM26 | Huaraz | LARI |
| 27 | PR02 | BM32 | Trujillo | LARI |
| 28 | PR02 | BM36 | Trujillo | TECHTRONIC |
| 29 | PR02 | BN20 | Chiclayo | COMFICA |
| 30 | PR02 | BN24 | Chiclayo | TECHTRONIC |
| 31 | PR02 | BP12 | Lima Sur | LARI |
| 32 | PR02 | BP12 | Arequipa | LARI |
| 33 | PR02 | BP12 | Piura | LARI |
| 34 | PR02 | BP12 | Cajamarca | LARI |
| 35 | PR02 | BP12 | CUSCO | LARI |
| 36 | PR02 | BP12 | Tumbes | LARI |
| 37 | PR02 | BP12 | Lima Este | LARI |
| 38 | PR02 | BP12 | Juliaca | LARI |
| 39 | PR02 | BP12 | Lima Norte | LARI |
| 40 | PR02 | BP12 | Lima Oeste | LARI |
| 41 | PR02 | BP12 | Chiclayo | LARI |
| 42 | PR02 | BP12 | Tacna | LARI |
| 43 | PR02 | BP13 | Tacna | COBRA |
| 44 | PR02 | BP13 | Huaraz | COBRA |
| 45 | PR02 | BP13 | Huancayo | COBRA |
| 46 | PR02 | BP13 | Lima Sur | COBRA |
| 47 | PR02 | BP13 | Arequipa | COBRA |
| 48 | PR02 | BP13 | Ayacucho | COBRA |
| 49 | PR02 | BP13 | Chimbote | COBRA |
| 50 | PR02 | BP13 | Pucallpa | COBRA |
| 51 | PR02 | BP13 | TARMA | COBRA |
| 52 | PR02 | BP13 | CUSCO | COBRA |
| 53 | PR02 | BP13 | Lima Este | COBRA |
| 54 | PR02 | BP13 | Huacho | COBRA |
| 55 | PR02 | BP13 | Iquitos | COBRA |
| 56 | PR02 | BP13 | Juliaca | COBRA |
| 57 | PR02 | BP13 | Lima Norte | COBRA |
| 58 | PR02 | BP13 | Lima Oeste | COBRA |
| 59 | PR02 | BP13 | Huanuco | COBRA |
| 60 | PR02 | BP16 | Lima Este | EZENTIS |
| 61 | PR02 | BP16 | Lima Norte | EZENTIS |
| 62 | PR02 | BP16 | Lima Oeste | EZENTIS |
| 63 | PR02 | BP16 | Lima Sur | EZENTIS |
| 64 | PR02 | BP24 | Piura | DOMINION |
| 65 | PR02 | BP24 | Chimbote | DOMINION |
| 66 | PR02 | BP24 | Pucallpa | DOMINION |
| 67 | PR02 | BP24 | Cajamarca | DOMINION |
| 68 | PR02 | BP24 | TARMA | DOMINION |
| 69 | PR02 | BP24 | CUSCO | DOMINION |
| 70 | PR02 | BP24 | Tumbes | DOMINION |
| 71 | PR02 | BP24 | Lima Este | DOMINION |
| 72 | PR02 | BP24 | Huacho | DOMINION |
| 73 | PR02 | BP24 | Iquitos | DOMINION |
| 74 | PR02 | BP24 | Juliaca | DOMINION |
| 75 | PR02 | BP24 | Lima Norte | DOMINION |
| 76 | PR02 | BP24 | Lima Oeste | DOMINION |
| 77 | PR02 | BP24 | Huanuco | DOMINION |
| 78 | PR02 | BP24 | Chiclayo | DOMINION |
| 79 | PR02 | BP24 | Huaraz | DOMINION |
| 80 | PR02 | BP24 | Trujillo | DOMINION |
| 81 | PR02 | BP24 | Lima Sur | DOMINION |
| 82 | PR02 | BP80 | Huacho | LARI |
| 83 | PR02 | BP95 | Lima Este | CAMPERU |
| 84 | PR02 | BP95 | Lima Norte | CAMPERU |
| 85 | PR02 | BP95 | Lima Oeste | CAMPERU |
| 86 | PR02 | BP95 | Lima Sur | CAMPERU |
| 87 | PR02 | BPB4 | Pucallpa | COMFICA |
| 88 | PR02 | BPB4 | Lima Norte | COMFICA |
| 89 | PR02 | BPB4 | Lima Oeste | COMFICA |
| 90 | PR02 | BPB4 | TARMA | COMFICA |
| 91 | PR02 | BPB4 | Tumbes | COMFICA |
| 92 | PR02 | BPB4 | Huacho | COMFICA |
| 93 | PR02 | BPB4 | Iquitos | COMFICA |
| 94 | PR02 | BPB4 | Lima Sur | COMFICA |
| 95 | PR02 | BPB4 | Huanuco | COMFICA |
| 96 | PR02 | BPB4 | Tacna | COMFICA |
| 97 | PR02 | BPB4 | Huaraz | COMFICA |
| 98 | PR02 | BPB4 | Huancayo | COMFICA |
| 99 | PR02 | BPB4 | Arequipa | COMFICA |
| 100 | PR02 | BPB4 | Trujillo | COMFICA |
| 101 | PR02 | BPB4 | Lima Este | COMFICA |
| 102 | PR02 | BPB4 | Ayacucho | COMFICA |
| 103 | PR02 | BPB4 | Chimbote | COMFICA |
| 104 | PR02 | BPB7 | Lima Oeste | LITEYCA |
| 105 | PR02 | BPB7 | TARMA | LITEYCA |
| 106 | PR02 | BPB7 | Juliaca | LITEYCA |
| 107 | PR02 | BPB7 | Huacho | LITEYCA |
| 108 | PR02 | BPB7 | Iquitos | LITEYCA |
| 109 | PR02 | BPB7 | Lima Sur | LITEYCA |
| 110 | PR02 | BPB7 | Huanuco | LITEYCA |
| 111 | PR02 | BPB7 | Tacna | LITEYCA |
| 112 | PR02 | BPB7 | Chiclayo | LITEYCA |
| 113 | PR02 | BPB7 | Huancayo | LITEYCA |
| 114 | PR02 | BPB7 | Arequipa | LITEYCA |
| 115 | PR02 | BPB7 | Trujillo | LITEYCA |
| 116 | PR02 | BPB7 | Lima Este | LITEYCA |
| 117 | PR02 | BPB7 | Ayacucho | LITEYCA |
| 118 | PR02 | BPB7 | Pucallpa | LITEYCA |
| 119 | PR02 | BPB7 | CUSCO | LITEYCA |
| 120 | PR02 | BPB7 | Lima Norte | LITEYCA |
| 121 | PR02 | BPB7 | Cajamarca | LITEYCA |
| 122 | PR02 | BPC3 | Lima Este | FIBERHOME |
| 123 | PR02 | BPC3 | Lima Norte | FIBERHOME |
| 124 | PR02 | BPC3 | Lima Oeste | FIBERHOME |
| 125 | PR02 | BPC3 | Lima Sur | FIBERHOME |
| 126 | PR02 | BPC4 | Lima Norte | HUAWEI |
| 127 | PR02 | BPC4 | Lima Oeste | HUAWEI |
| 128 | PR02 | BPC4 | Lima Sur | HUAWEI |
| 129 | PR02 | BPC4 | Lima Este | HUAWEI |
| 130 | PR02 | BPC6 | Lima Sur | HF TELECOM |
| 131 | PR02 | BPC6 | Lima Este | HF TELECOM |
| 132 | PR02 | BPC6 | Lima Norte | HF TELECOM |
| 133 | PR02 | BPC6 | Lima Oeste | HF TELECOM |
| 134 | PR02 | BPF4 | Lima Este | YOFC |
| 135 | PR02 | BPF4 | Lima Norte | YOFC |
| 136 | PR02 | BPF4 | Lima Oeste | YOFC |
| 137 | PR02 | BPF4 | Lima Sur | YOFC |
| 138 | PR02 | BPG6 | Lima Este | TECHTRONIC |
| 139 | PR02 | BPG6 | Lima Norte | TECHTRONIC |
| 140 | PR02 | BPG6 | Lima Oeste | TECHTRONIC |
| 141 | PR02 | BPG6 | Lima Sur | TECHTRONIC |
| 142 | PR02 | BQ07 | Iquitos | LARI |
| 143 | PR02 | BU18 | Tumbes | LITEYCA |
| 144 | PR02 | BU18 | Piura | LITEYCA |
| 145 | PR02 | BU24 | Piura | COMFICA |
| 146 | PR02 | BU28 | Piura | TECHTRONIC |
| 147 | PR02 | BV03 | PUNO | COMFICA |
| 148 | PR02 | BV03 | Juliaca | COMFICA |
| 149 | PR02 | BV11 | PUNO | EZENTIS |
| 150 | PR02 | BV11 | Juliaca | EZENTIS |
| 151 | PR02 | BW11 | Tarapoto | LARI |
| 152 | PR02 | BW16 | Tarapoto | TECHTRONIC |
| 153 | PR02 | BX01 | Tacna | DOMINION |
| 154 | PR02 | BX09 | Tacna | EZENTIS |
| 155 | PR02 | BZ05 | Pucallpa | LARI |
| 156 | PR02 | TOTAL001 | Lima Sur | TOTALTEK |
| 157 | PR02 | TOTAL001 | Lima Este | TOTALTEK |
| 158 | PR02 | TOTAL001 | Lima Norte | TOTALTEK |
| 159 | PR02 | TOTAL001 | Lima Oeste | TOTALTEK |
