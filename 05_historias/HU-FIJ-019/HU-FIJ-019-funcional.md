---
id: HU-FIJ-019
title: "Especificación Funcional: Máquina de Estados O&M, Salto a EN OBRA y Auto-Adjudicación"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-042
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-019 — Especificación Funcional: Máquina de Estados O&M y Auto-Adjudicación

## 1. Identificación y Actores

- **Código:** HU-FIJ-019
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Máquina de Estados y Adjudicación
- **Actores:**
  - **Gestor Integratel / Registrador de Averías:** Usuario que da de alta el evento técnico en el sistema.
  - **Cuadrilla Técnica de Emergencias:** Personal técnico de la contrata que se despliega a campo para ejecutar la reparación física.

---

## 2. Descripción de la Funcionalidad

La máquina de estados del módulo O&M cuenta con mecanismos de aceleración operacional para evitar dilaciones en la atención de contingencias:
1. **Salto Directo a EN OBRA (Restitución Urgente):** Para averías críticas donde el subproyecto tiene configurado el pase automático a obra, el sistema omite las fases de espera administrativa e inserta el Itemplan directamente en estado `EN OBRA`. Esto habilita la intervención inmediata y el consumo de materiales de reserva sin esperar autorizaciones jerárquicas.
2. **Auto-Adjudicación Desatendida:** En mantenimientos ordinarios o rutas preventivas exentas de cotización, el sistema asigna el estado inicial `PRE-DISEÑO` y adjudica de inmediato la obra a la contratista seleccionada, calculando la fecha límite de atención en base al SLA contractual (días calendario configurados).

---

## 3. Matriz de Estados y Comportamientos

| Tipo de Intervención | Subproyecto con Pase Automático | Exigencia Cotización | Estado Asignado | Acción Transaccional Inmediata |
| :--- | :---: | :---: | :---: | :--- |
| **Restitución Urgente de Servicio** | **ACTIVO** | No aplica | **`EN OBRA`** | Transición desatendida automática a `EN OBRA` con habilitación de cuadrillas a campo. |
| **Proyecto Especial con Cotización** | INACTIVO | Obligatoria | **`PRE-REGISTRO`** | Queda en bandeja de validación económica de presupuesto. |
| **Mantenimiento Ordinario / Rutas** | INACTIVO | Exenta | **`PRE-DISEÑO`** | Ejecuta auto-adjudicación desatendida y fija fecha SLA según calendario del subproyecto. |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Alta confirmada de Itemplan O&M"]) --> CheckAutoPass{"¿Subproyecto tiene 'Pase Automático'?<br>(RN-FIJ-042)"}
    
    CheckAutoPass -- "Sí" --> ImmediateToWork["Crea Itemplan y transiciona desatendidamente a 'EN OBRA'"]
    ImmediateToWork --> NotifyWork["Emite MSG-FIJ-042: Obra lista para despliegue de cuadrilla"]
    NotifyWork --> EndSuccess(["🔴 Obra en ejecución técnica"])
    
    CheckAutoPass -- "No" --> CheckQuoteReq{"¿Exige Cotización Previa?"}
    CheckQuoteReq -- "Sí" --> SetPreRegistro["Asigna estado 'PRE-REGISTRO'"]
    SetPreRegistro --> WaitApproval["Queda en espera de evaluación y aprobación económica"]
    WaitApproval --> EndWait(["🔴 En circuito de aprobación"])
    
    CheckQuoteReq -- "No" --> SetPreDiseno["Asigna estado 'PRE-DISEÑO'"]
    SetPreDiseno --> AutoAdjudicate["Ejecuta auto-adjudicación a la EECC y calcula fecha SLA"]
    AutoAdjudicate --> NotifyAdjudication["Emite MSG-FIJ-042A: Obra auto-adjudicada"]
    NotifyAdjudication --> EndSuccess
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control RBAC y Autenticación:** Asegura la validez de la sesión operativa.
- **`RN-FIJ-042` - Máquina de Estados O&M y Pase Automático Desatendido a EN OBRA para Restitución de Servicio:** Determina el estado inicial según la tipología del subproyecto, ejecutando el salto desatendido a `EN OBRA` o la auto-adjudicación en `PRE-DISEÑO` con cálculo de SLA.

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-042`:** "Pase automático ejecutado: El Itemplan {itemplan} ha sido derivado directamente a estado EN OBRA para la restitución del servicio."
- **`MSG-FIJ-042A`:** "Auto-adjudicación completada: Obra adjudicada a la contratista {eecc} en estado PRE-DISEÑO con SLA de {dias} días."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-019
Característica: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación

  Escenario: Salto desatendido a EN OBRA ante rotura de cable troncal
    Dado que se ingresa un Itemplan en el subproyecto de restitución con pase automático
    Cuando el sistema procesa el alta de la obra
    Entonces transiciona automáticamente al estado "EN OBRA" sin intervención humana
    Y notifica el mensaje MSG-FIJ-042 registrando la bitácora de trazabilidad

  Escenario: Auto-adjudicación en PRE-DISEÑO para mantenimiento programado
    Dado que se ingresa un Itemplan en un subproyecto ordinario exento de cotización
    Cuando el sistema registra la obra
    Entonces asigna el estado "PRE-DISEÑO"
    Y ejecuta la auto-adjudicación a la empresa colaboradora computando el SLA
```
