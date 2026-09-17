---
id: HU-FIJ-020
title: "Registro Individual de Itemplan O&M: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal"
domain: fija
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
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-021
---

# HU-FIJ-020 — Registro Individual de Itemplan O&M: Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Registrador de Averías / Gestor de Quiebres** quiero aplicar la regla de umbral mínimo financiero (> S/ 30.00) para la emisión de solicitudes de Orden de Compra en SAP, registrar las obras con insuficiencia de saldo presupuestal en estado de Quiebre Presupuestal sin abortar la transacción de alta y auditar la trazabilidad territorial de la asignación, para evitar la saturación del ERP SAP con solicitudes micro-económicas irrelevantes, garantizar la persistencia de obras de emergencia aun sin saldo presupuestal inmediato y asegurar la trazabilidad del régimen de asignación contractual.

---

## Sección 2: Especificación Funcional

### 2.1 Umbral Mínimo Financiero de Emisión de OC (`RN-FIJ-043`)
Para optimizar las transacciones hacia el ERP SAP, el sistema aplica un filtro de volumen monetario:
- **Costo de Mano de Obra $\le$ S/ 30.00:** Se crea el Itemplan pero se inhibe la llamada al conector SAP para solicitud de OC. Se emite el aviso informativo `MSG-FIJ-043`.
- **Costo de Mano de Obra $>$ S/ 30.00:** Se generan automáticamente las órdenes de compra (PO Materiales y PO Mano de Obra) y se envía la solicitud de creación de OC hacia SAP.

### 2.2 Gestión de Quiebres Presupuestales SAP (`RN-FIJ-044`)
- **Falta de Saldo sin Rollback:** Si durante la consulta de disponibilidad en la bolsa PEP de SAP se detecta insuficiencia de presupuesto, **la creación de la obra en base de datos NO se cancela**.
- **Marca de Quiebre:** El Itemplan se persiste con la marca de `Quiebre Presupuestal` (Motivo de quiebre 85), permitiendo que la cuadrilla técnica continúe con los trabajos de campo urgentes mientras el Gestor de Quiebres gestiona la ampliación de presupuesto.

### 2.3 Auditoría de Trazabilidad Territorial
Cada Itemplan O&M almacena en su registro histórico si fue constituido bajo régimen zonal estricto (ligado a la central telefónica) o bajo asignación flexible por territorio macro, asegurando el cumplimiento de los contratos marcos con las contratistas.

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC y Autenticación | Valida credenciales activas del usuario en sesión. |
| `RN-FIJ-043` | Umbral Mínimo Financiero (> S/ 30.00) | Solo emite solicitud de OC en SAP si el importe de mano de obra supera S/ 30.00. |
| `RN-FIJ-044` | Quiebre Presupuestal SAP sin Rollback | Persiste la obra y marca Quiebre Presupuestal (Motivo 85) ante falta de saldo SAP. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-043`:** "Umbral económico: Importe de mano de obra (S/ {monto}) no supera el mínimo de S/ 30.00. Se omite emisión de solicitud de OC en SAP."
- **`MSG-FIJ-044`:** "Alerta presupuestal: Obra {itemplan} registrada correctamente en estado de Quiebre Presupuestal por falta de saldo en SAP (Motivo 85)."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-020 @smoke @happy_path
Escenario: Omisión de solicitud OC para monto menor al umbral
  Dado que el gestor registra una intervención O&M con importe de mano de obra de S/ 20.00
  Cuando se formaliza el alta del Itemplan
  Entonces el sistema confirma la creación de la obra
  Y omite el envío de la solicitud de OC a SAP notificando el mensaje MSG-FIJ-043

@HU-FIJ-020 @financial @quiebre
Escenario: Registro exitoso en Quiebre Presupuestal ante saldo insuficiente SAP
  Dado que el gestor registra una obra urgente de reparación por S/ 850.00
  Cuando SAP devuelve respuesta de falta de saldo disponible en la bolsa PEP
  Entonces el sistema completa la creación del Itemplan en base de datos sin rollback
  Y marca la obra en estado de Quiebre Presupuestal (Motivo 85) emitiendo MSG-FIJ-044
```
