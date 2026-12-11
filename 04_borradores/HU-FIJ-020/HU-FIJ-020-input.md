---
id: HU-FIJ-020
title: "Registro Individual de Itemplan O&M: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-043
  - RN-FIJ-044
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
---

# [INPUT BRIEF AVANZADO] HU-FIJ-020: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan OIM  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional de finanzas y auditoría O&M.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST target Spring Boot 3 pendiente de definición técnica.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-020` ✅ **[Dato Entregado]**
- **Título:** Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Finanzas y Auditoría O&M) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM -> Finanzas y Auditoría ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Registrador Averías / Gestor de Quiebres ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Aplicar la regla de umbral mínimo financiero (> S/ 30.00) para la emisión de solicitudes de Orden de Compra en SAP, registrar las obras con insuficiencia de saldo presupuestal en estado de Quiebre Presupuestal sin abortar la transacción de alta y auditar la trazabilidad territorial de la asignación ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Evitar la saturación del ERP SAP con solicitudes micro-económicas irrelevantes, garantizar la persistencia de obras de emergencia aun sin saldo presupuestal inmediato y asegurar la trazabilidad del régimen de asignación contractual ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** El alta de una obra O&M desencadena la generación post-registro de POs y Solicitudes de OC en SAP. Dos reglas financieras gobiernan el proceso: (1) obras con costo acumulado menor o igual a S/ 30.00 no emiten solicitud en el ERP; (2) si la bolsa PEP no cuenta con saldo disponible en SAP, la obra se crea exitosamente pero se marca en estado de `Quiebre Presupuestal` por falta de saldo para su destrabe por el Gestor de Quiebres.
- **Paso previo en la operación (✅ Entregado):** Asignación del estado inicial y transición desatendida a `EN OBRA` o auto-adjudicación (`HU-FIJ-019`).
- **Paso posterior en la operación (✅ Entregado):** Emisión del código de Itemplan, envío de evento asíncrono a Kafka MSK (`fija.registro.itemplan_creado`) y notificación final al gestor.
- **Premisa de Estado Operativo (✅ Entregado):** La falta de saldo en SAP no hace rollback de la transacción DB. La obra prevalece creada para permitir la intervención física inmediata en campo.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Umbral Mínimo Financiero de Emisión de OC (`RN-FIJ-043`)

| Condición de Costo MO | Importe Evaluado | Acción del Sistema | Estado Auditoría |
| :--- | :--- | :--- | :---: |
| **Menor o igual a S/ 30.00** | `montoMO <= 30.00` | Omite la generación de Solicitud de Creación de OC en SAP. La obra se crea sin trámite en el ERP. | ✅ **[Dato Entregado]** |
| **Mayor a S/ 30.00** | `montoMO > 30.00` | Procesa la generación de `PO MAT`, `PO MO` y dispara la solicitud de creación de OC (CAPEX u OPEX). | ✅ **[Dato Entregado]** |

### 3.2 Gestión de Quiebre Presupuestal SAP (`RN-FIJ-044`)

| Resultado Consulta Saldo SAP | Estado de la Transacción DB | Estado Operativo Asignado | Notificación / Alerta | Estado Auditoría |
| :--- | :--- | :--- | :--- | :---: |
| **Saldo Disponible OK** | Commit exitoso | Estado estándar (`PRE-REGISTRO`, `PRE-DISEÑO` o `EN OBRA`) | `MSG-FIJ-038`: Itemplan creado con solicitud de OC emitida. | ✅ **[Dato Entregado]** |
| **Saldo Insuficiente en Bolsa PEP** | **Commit exitoso (Sin Rollback)** | Obra creada con marca **`Quiebre Presupuestal`** | `MSG-FIJ-044`: "Obra registrada exitosamente pero marcada en Quiebre Presupuestal por falta de saldo SAP." | ✅ **[Dato Entregado]** |

### 3.3 Auditoría de Trazabilidad Territorial

| Registro de Log | Clasificación Territorial | Descripción Auditoría | Estado Auditoría |
| :--- | :---: | :--- | :---: |
| **Régimen Zonal Estricto** | `Asignación Zonal` | Creado bajo asignación territorial fija ligada a la Central. | ✅ **[Dato Entregado]** |
| **Asignación Libre / No Zonal** | `Asignación Libre` | Creado bajo modalidad sin restricción zonal o asignación por territorio macro. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-043` - Umbral Mínimo Financiero de Emisión de Orden de Compra (> S/ 30.00):** Las solicitudes de creación de Orden de Compra en SAP para obras O&M se generan únicamente si el importe acumulado de mano de obra supera el umbral de **S/ 30.00**. Importes iguales o menores se omiten del circuito ERP.
- **`RN-FIJ-044` - Control de Quiebre Presupuestal SAP por Insuficiencia de Saldo sin Aborto Transaccional:** Si la verificación de disponibilidad presupuestal en SAP reporta falta de saldo en la bolsa o PEP asignada, el sistema no aborta ni revierte la creación del Itemplan. La obra se persiste de forma exitosa y se registra en estado de `Quiebre Presupuestal` (`idMotivoQuiebre = 85`) para su destrabe por la célula de quiebres.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-043`:** "Umbral económico: Importe de mano de obra (S/ {monto}) no supera el mínimo de S/ 30.00. Se omite emisión de solicitud de OC en SAP."
- **`MSG-FIJ-044`:** "Alerta presupuestal: Obra {itemplan} registrada correctamente en estado de Quiebre Presupuestal por falta de saldo en SAP (Motivo 85)."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/itemplans/{itemplan}/quiebre-sap` | `POST` | Registra el motivo de quiebre presupuestal 85 cuando SAP notifica falta de saldo. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal

  Escenario: Omisión de solicitud OC por importe menor a S/ 30.00
    Dado que una obra O&M calcula un costo de mano de obra de S/ 25.00
    Cuando el sistema procesa la etapa de post-alta
    Entonces evalúa que el monto es menor o igual a S/ 30.00
    Y omite la llamada de emisión de OC a SAP notificando el mensaje MSG-FIJ-043

  Escenario: Registro exitoso en Quiebre Presupuestal ante falta de saldo SAP
    Dado que una obra O&M de emergencia calcula un costo de S/ 450.00
    Cuando SAP responde que la bolsa PEP no cuenta con saldo disponible
    Entonces el sistema mantiene la transacción de creación de la obra en BD (sin rollback)
    Y asigna la marca de Quiebre Presupuestal (idMotivoQuiebre = 85) notificando MSG-FIJ-044
```
