---
id: HU-FIJ-020
title: "Especificación Funcional: Umbral Financiero, Quiebres SAP y Auditoría Zonal"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-043
  - RN-FIJ-044
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-020 — Especificación Funcional: Umbral Financiero, Quiebres SAP y Auditoría Zonal

## 1. Identificación y Actores

- **Código:** HU-FIJ-020
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Control Financiero y Quiebres
- **Actores:**
  - **Gestor Integratel / Registrador de Averías:** Usuario que gestiona la formalización de la obra de mantenimiento.
  - **Gestor de Quiebres Presupuestales:** Especialista financiero responsable de inyectar saldo o regularizar bolsas PEP en SAP.

---

## 2. Descripción de la Funcionalidad

El módulo de cierre financiero y auditoría para obras de Operaciones y Mantenimiento (O&M) establece dos mecanismos de gobernanza con el ERP corporativo (SAP):
1. **Filtro de Umbral Mínimo:** Evita la creación de Órdenes de Compra (OC) innecesarias en SAP para montos marginales (menores o iguales a S/ 30.00), descongestionando los procesos contables corporativos.
2. **Resiliencia Operativa ante Quiebres:** Cuando una bolsa presupuestal no cuenta con saldo en SAP, el sistema no interrumpe ni descarta la creación de la obra; el Itemplan se persiste con normalidad y se etiqueta en estado de `Quiebre Presupuestal` (Motivo 85). Esto permite que el personal técnico repare la infraestructura caída inmediatamente mientras el área financiera gestiona la ampliación de presupuesto.

---

## 3. Matriz de Comportamientos Financieros

| Escenario Evaluado | Importe de Mano de Obra | Disponibilidad en SAP | Resultado Transaccional | Estado / Marca Asignada |
| :--- | :---: | :---: | :--- | :--- |
| **Micro-intervención** | $\le$ S/ 30.00 | No consultada | Creación exitosa sin emisión a SAP | Estado estándar (`PRE-DISEÑO` / `EN OBRA`) |
| **Obra con Saldo SAP** | $>$ S/ 30.00 | Saldo disponible | Creación exitosa con emisión de OC en SAP | Estado estándar con solicitud de OC generada |
| **Obra sin Saldo SAP** | $>$ S/ 30.00 | Saldo insuficiente | Creación exitosa **sin rollback** | Marcada en **`Quiebre Presupuestal` (Motivo 85)** |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Transacción de Itemplan confirmada"]) --> CheckThreshold{"¿Mano de obra > S/ 30.00?<br>(RN-FIJ-043)"}
    
    CheckThreshold -- "No (<= S/ 30.00)" --> SkipSAP["Omite envío de solicitud a SAP y emite MSG-FIJ-043"]
    SkipSAP --> EndComplete(["🔴 Itemplan operativo sin trámite SAP"])
    
    CheckThreshold -- "Sí (> S/ 30.00)" --> CheckSAPBalance{"¿Existe saldo presupuestal en SAP?<br>(RN-FIJ-044)"}
    
    CheckSAPBalance -- "Sí (Saldo OK)" --> CreatePO["Genera POs y envía solicitud de OC a SAP"]
    CreatePO --> EndComplete
    
    CheckSAPBalance -- "No (Saldo Insuficiente)" --> SetQuiebre["Persiste Itemplan y marca 'Quiebre Presupuestal' (Motivo 85)"]
    SetQuiebre --> NotifyQuiebre["Emite alerta MSG-FIJ-044 al Gestor de Quiebres"]
    NotifyQuiebre --> EndQuiebre(["🔴 Itemplan en ejecución técnica con quiebre financiero"])
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control RBAC y Autenticación:** Valida que el usuario posea la identidad y autorizaciones operativas requeridas.
- **`RN-FIJ-043` - Umbral Mínimo Financiero de Emisión de Orden de Compra (> S/ 30.00):** Solo se solicita la creación de OC en SAP si el costo acumulado de mano de obra supera el umbral fijado de treinta soles.
- **`RN-FIJ-044` - Control de Quiebre Presupuestal SAP por Insuficiencia de Saldo sin Aborto Transaccional:** La insuficiencia de saldo presupuestal en SAP no cancela la creación del Itemplan en la base de datos; la obra se registra y se marca en estado de `Quiebre Presupuestal` bajo el motivo 85.

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-043`:** "Umbral económico: Importe de mano de obra (S/ {monto}) no supera el mínimo de S/ 30.00. Se omite emisión de solicitud de OC en SAP."
- **`MSG-FIJ-044`:** "Alerta presupuestal: Obra {itemplan} registrada correctamente en estado de Quiebre Presupuestal por falta de saldo en SAP (Motivo 85)."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-020
Característica: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal

  Escenario: Obras menores a S/ 30.00 no generan solicitud de OC en SAP
    Dado que el usuario formaliza un mantenimiento con costo de mano de obra de S/ 18.50
    Cuando el sistema evalúa la regla de umbral financiero
    Entonces se confirma la creación del Itemplan
    Y se bloquea el despacho de solicitud de OC hacia SAP emitiendo MSG-FIJ-043

  Escenario: Obra sin saldo en SAP se crea en estado de Quiebre Presupuestal
    Dado que el usuario formaliza una reparación de red troncal por S/ 1,200.00
    Cuando el conector SAP reporta saldo insuficiente en la bolsa PEP
    Entonces la obra se guarda exitosamente en el sistema sin revertir la transacción
    Y se asigna la marca de Quiebre Presupuestal (Motivo 85) enviando MSG-FIJ-044
```
