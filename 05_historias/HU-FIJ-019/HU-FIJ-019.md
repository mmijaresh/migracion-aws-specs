---
id: HU-FIJ-019
title: "Registro Individual de Itemplan O&M: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación"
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
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-042
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-020
  - HU-FIJ-021
---

# HU-FIJ-019 — Registro Individual de Itemplan O&M: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Registrador de Averías / Gestor de Mantenimiento** quiero determinar automáticamente el estado inicial del Itemplan O&M y ejecutar la transición desatendida inmediata al estado `EN OBRA` para subproyectos de restitución urgente de servicio, o procesar la auto-adjudicación desatendida a la contrata para obras ordinarias sin cotización previo análisis de días de SLA, para garantizar la atención inmediata de caídas masivas de red y cortes de fibra sin cuellos de botella administrativos, permitiendo el despliegue inmediato de las cuadrillas técnicas a campo.

---

## Sección 2: Especificación Funcional

### 2.1 Bifurcación de la Máquina de Estados O&M (`RN-FIJ-042`)
A diferencia de las obras de despliegue regulares, el ciclo de vida de una obra O&M se bifurca de forma automática:
1. **Restitución Urgente de Servicio (Pase Automático Activo):**
   - El Itemplan nace en `PRE-DISEÑO` y en la misma transacción atómica transiciona de forma desatendida a **`EN OBRA`**.
   - Se genera de inmediato la orden de trabajo para cuadrillas de campo sin requerir aprobación de cotización previa.
2. **Proyectos Especiales con Cotización Previa:**
   - Nacen en estado **`PRE-REGISTRO`** esperando la revisión y aprobación formal del presupuesto cotizado por la contrata.
3. **Mantenimientos Ordinarios y Rutas sin Cotización:**
   - Nacen en estado **`PRE-DISEÑO`** y ejecutan el proceso de auto-adjudicación automática a la contrata asignada, computando los días de SLA contractuales configurados para el subproyecto.

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC y Autenticación | Valida credenciales activas del operador. |
| `RN-FIJ-042` | Máquina de Estados O&M y Pase Automático Desatendido a EN OBRA | Ejecuta salto automático a `EN OBRA` para subproyectos de restitución urgente y auto-adjudicación para obras sin cotización. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-042`:** "Pase automático ejecutado: El Itemplan {itemplan} ha sido derivado directamente a estado EN OBRA para la restitución del servicio."
- **`MSG-FIJ-042A`:** "Auto-adjudicación completada: Obra adjudicada a la contratista {eecc} en estado PRE-DISEÑO con SLA de {dias} días."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-019 @smoke @happy_path
Escenario: Salto desatendido a EN OBRA en corte urgente de fibra óptica
  Dado que el gestor registra una avería en un subproyecto con pase automático activo
  Cuando confirma la creación del Itemplan
  Entonces el sistema crea la obra e inmediatamente ejecuta la transición al estado "EN OBRA"
  Y emite el mensaje MSG-FIJ-042 habilitando el despacho de cuadrillas de campo

@HU-FIJ-019 @adjudication
Escenario: Auto-adjudicación inmediata en mantenimiento ordinario
  Dado que el subproyecto de mantenimiento no posee pase automático y está exento de cotización
  Cuando el sistema formaliza el Itemplan
  Entonces asigna el estado "PRE-DISEÑO" y efectúa la auto-adjudicación a la EECC resuelta
  Y computa el vencimiento del SLA notificando el mensaje MSG-FIJ-042A
```
