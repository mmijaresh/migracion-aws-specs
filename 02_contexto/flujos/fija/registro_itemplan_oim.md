---
flow_id: FLUJO-FIJ-REGISTRO-ITEMPLAN-OIM
name: "Flujo Oficial de Registro Individual de Itemplan O&M (OIM) y No Zonal"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor Integratel / Registrador Averías
  - HubLean (Sistema Orquestador)
  - Gestor de Quiebres
  - SAP ERP / RPA Materiales
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-039
  - RN-FIJ-040
  - RN-FIJ-041
  - RN-FIJ-042
  - RN-FIJ-043
  - RN-FIJ-044
  - RN-FIJ-045
related_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
  - HU-FIJ-021
---

# Flujo Oficial de Registro Individual de Itemplan O&M (OIM) y No Zonal

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-ITEMPLAN-OIM`  
> **Dominio de Negocio:** `fija` (Red Fija - Operaciones y Mantenimiento)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Historias de Usuario Asociadas:** `HU-FIJ-016` a `HU-FIJ-021`  
> **Fuente de Verdad:** Módulo de Registro Obra O&M (Plan Obra 2.0 / HubLean)  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la secuencia operativa y lógica de negocio desatendida para el **Alta de Itemplans de Operaciones y Mantenimiento (O&M)**, gobernando el control de accesos RBAC (Permiso 405), la selección restringida de Gerencias de mantenimiento, el motor de tipificación (Especiales por Siniestro, Rutas y Ordinarios OPEX), la máquina de estados con salto inmediato a `EN OBRA` ante restitución urgente de servicio, la validación del umbral mínimo financiero (> S/ 30.00), la gestión de quiebres presupuestales en SAP y la auditoría de trazabilidad territorial, contemplando la **arquitectura de doble modalidad de asignación de contratistas**:

- **Modalidad A (Estándar O&M - Asignación Territorial / `HU-FIJ-017`):** La selección del Territorio macro restringe el selector desplegable de EECCs a aquellas contratistas que poseen contrato marco de mantenimiento vigente en dicha jurisdicción.
- **Modalidad B (Flexibilidad O&M - Sin Restricción de Zona / No Zonal / `HU-FIJ-021`):** Se desbloquea el catálogo nacional completo de EECCs homologadas activas, permitiendo adjudicar la reparación a cualquier empresa colaboradora del país independientemente del Territorio.

### 1.2 Alcance
Aplica a los equipos de **Operaciones, Averías y Mantenimiento Planta Externa (PEX)** de Integratel bajo cualquiera de las dos modalidades autorizadas. Involucra los módulos de **HubLean O&M**, **SAP ERP / RPA**, **Site Inventory** y la bitácora de trazabilidad geográfica.

---

## 2. Diagrama de Proceso Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor O&M / Registrador Averías"]
        start_node(["🟢 Inicio: Accede a Registro Itemplan O&M"])
        act_sel_gerencia["🔽 Selección de Gerencia O&M\n(Restringido a PEX, STC Lima, Planta Externa RN-FIJ-039)"]
        act_sel_territorio["🗺️ Selección de Territorio Macro\n(Resuelve EECC mantenedora RN-FIJ-040)"]
        act_tipif["📋 Selección de Proyecto y Subproyecto\n(Determina Tipología O&M RN-FIJ-041)"]
        act_adjunto_pdf["📎 Carga de Cotización PDF\n(Obligatorio para Proyectos Especiales)"]
        act_rutas["🛣️ Ingreso Cantidad de Rutas\n(Obligatorio para Rutas Ordinarias)"]
        act_submit["✅ Confirmar y Guardar Itemplan O&M"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_permiso{"🔐 Permiso 405 activo?\n(RN-FIJ-039)"}
        blk_permiso["🔴 Acceso denegado: MSG-FIJ-039"]
        val_maint{"❓ Módulo en Mantenimiento?\n(RN-FIJ-034)"}
        blk_maint["🔴 Bloqueo Módulo: MSG-FIJ-034"]
        val_modo_no_zona{"❓ Modalidad No Zonal O&M?\n(RN-FIJ-045 / HU-FIJ-021)"}
        proc_eecc_noz_full["🔓 Carga Catálogo Nacional Completo EECC\n(Asignación Libre Territorial)"]
        proc_eecc_terr["⚙️ Consulta EECC por Territorio\n(Asignación Territorial Estricta)"]
        val_tech{"❓ Validación Tecnológica Coax/FO\n(RN-FIJ-040)"}
        val_tipif_type{"❓ Evalúa Tipología de Proyecto\n(RN-FIJ-041)"}
        val_pdf_check{"❓ Cotización PDF adjunta\ny costo MO > 0?"}
        blk_pdf["🔴 Bloqueo: MSG-FIJ-041\n(Exige PDF y Tarifa MO)"]
        val_rutas_check{"❓ Cantidad Rutas > 0?"}
        blk_rutas["🔴 Bloqueo: Requiere Cantidad Rutas"]
        proc_estado_init["⚙️ Evalúa Estado Inicial (RN-FIJ-042):\nPRE-REGISTRO o PRE-DISEÑO"]
        val_pase_auto{"❓ Subproyecto con Pase Automático?"}
        proc_salto_obra["⚡ Transición Inmediata a EN OBRA\n(Registro Log de Auditoría)"]
        proc_autoadj["⚙️ Auto-adjudicación por SLA"]
        proc_commit_db["🔒 Commit Inserción BD:\nCorrelativo YY-XXXXXXXXXX"]
        val_umbral{"❓ Costo MO > S/ 30.00?\n(RN-FIJ-043)"}
        proc_skip_oc["ℹ️ Omite Emisión OC en SAP\n(MSG-FIJ-043: Importe <= S/ 30)"]
        val_saldo_sap{"❓ Disponibilidad Presupuestal SAP"}
        proc_oc_ok["✅ Solicitud OC emitida en SAP"]
        proc_quiebre_sap["⚠️ Marca Quiebre Presupuestal SAP\n(Motivo Falta Saldo / RN-FIJ-044)"]
        proc_audit_zona["📝 Registra Log de Zona\n(Auditoría de Asignación Territorial)"]
        proc_ok["✅ Itemplan O&M Creado Exitosamente"]
    end

    start_node --> val_permiso
    val_permiso -->|"No"| blk_permiso
    val_permiso -->|"Sí"| val_maint
    val_maint -->|"Sí"| blk_maint
    val_maint -->|"No"| act_sel_gerencia
    act_sel_gerencia --> act_sel_territorio
    act_sel_territorio --> val_modo_no_zona
    val_modo_no_zona -->|"SÍ (No Zonal)"| proc_eecc_noz_full
    val_modo_no_zona -->|"NO (Territorial)"| proc_eecc_terr
    proc_eecc_noz_full --> act_tipif
    proc_eecc_terr --> act_tipif
    act_tipif --> val_tech
    val_tech --> val_tipif_type
    val_tipif_type -->|"Especiales (Daños/Robos)"| act_adjunto_pdf
    val_tipif_type -->|"Rutas (Capex/Opex)"| act_rutas
    val_tipif_type -->|"Ordinarios OPEX"| act_submit
    act_adjunto_pdf --> val_pdf_check
    val_pdf_check -->|"No"| blk_pdf
    val_pdf_check -->|"Sí"| act_submit
    act_rutas --> val_rutas_check
    val_rutas_check -->|"No"| blk_rutas
    val_rutas_check -->|"Sí"| act_submit
    act_submit --> proc_estado_init
    proc_estado_init --> val_pase_auto
    val_pase_auto -->|"Sí (Pase Auto)"| proc_salto_obra
    val_pase_auto -->|"No (Ordinario)"| proc_autoadj
    proc_salto_obra --> proc_commit_db
    proc_autoadj --> proc_commit_db
    proc_commit_db --> val_umbral
    val_umbral -->|"No (<= S/ 30)"| proc_skip_oc
    val_umbral -->|"Sí (> S/ 30)"| val_saldo_sap
    val_saldo_sap -->|"Saldo OK"| proc_oc_ok
    val_saldo_sap -->|"Sin Saldo SAP"| proc_quiebre_sap
    proc_skip_oc --> proc_audit_zona
    proc_oc_ok --> proc_audit_zona
    proc_quiebre_sap --> proc_audit_zona
    proc_audit_zona --> proc_ok
    proc_ok --> end_ok(["🔴 Fin: Alta O&M Concluida"])
```

---

## 3. Matriz de Comportamiento por Tipología O&M

| Tipología O&M | Clasificación de Negocio | Cotización Previa | Carga PDF | Pase Automático EN OBRA | Umbral OC > S/ 30 | Quiebre Saldo SAP |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Proyectos Especiales** (Cortes/Robos/Siniestros) | Obras de contingencia por daño o sinistro | **Requerida** | **Obligatorio** | Según subproyecto | Aplica | Aplica |
| **Rutas Ordinarias** (Capex / Opex) | Mantenimiento preventivo/correctivo por trazado | **Exenta** | Opcional | Según subproyecto | Aplica | Aplica |
| **Ordinarios OPEX** | Mantenimientos menores y gastos operativos | **Exenta** | Opcional | Según subproyecto | Aplica | Aplica |

---

## 4. Reglas de Negocio Vinculadas

* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) — Reglas `RN-FIJ-034`, `RN-FIJ-039` a `RN-FIJ-044`.
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) — Mensajes `MSG-FIJ-039` a `MSG-FIJ-044`.
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md) — `RN-GLO-002` (RBAC), `RN-GLO-006` (Archivos adjuntos).
