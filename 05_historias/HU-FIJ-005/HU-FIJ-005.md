---
id: HU-FIJ-005
title: "Control de Capacidad y Cupos de Obra por Fase Anual con Bloqueo Preventivo"
domain: fija
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-005 — Control de Capacidad y Cupos de Obra por Fase Anual con Bloqueo Preventivo

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero parametrizar la cuota planificada de obras para la fase anual activa (2026+), consultar el histórico inmutable de fases pasadas (2017 a 2025) y bloquear automáticamente la creación de nuevas obras cuando el conteo de obras registradas alcance el límite planificado para garantizar el cumplimiento estricto del presupuesto anual asignado al subproyecto.

---

## Sección 2: Especificación Funcional

### Matriz de Capacidad por Fase Anual

| Fase | Cantidad Planificada | Cantidad Registrada | Comportamiento Funcional |
| :---: | :---: | :---: | :--- |
| **2017 a 2025** | Valor histórico | Conteo consolidado | **Solo lectura:** Fases históricas cerradas e inmutables |
| **2026 (Activa)** | **Campo editable** (entero >= 0) | **Conteo reactivo en tiempo real** | Permite incrementar el cupo. Al alcanzar el límite, bloquea nuevas obras (`RN-FIJ-023`) |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-FIJ-001` | Validación de Itemplan | Contar con cupo disponible en la fase anual es condición obligatoria para registrar obra |
| `RN-FIJ-023` | Control Bloqueante de Cupos | Si Cantidad Registrada >= Cantidad Planificada para el año activo, bloquea creación con `MSG-FIJ-023` |
| `RN-GLO-002` | Control RBAC | Solo usuarios de planificación o administración pueden alterar cupos planificados |

---

## Sección 4: Mensajería

- `MSG-FIJ-023`: "Cupo de Itemplan excedido para la fase {fase}. Cantidad registrada ({cant_reg}) ha alcanzado el límite planificado ({cant_plan})."
- `MSG-FIJ-ERR-006`: "La cantidad planificada no puede ser inferior a la cantidad de obras actualmente registradas ({cant_reg})."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-005 @smoke
Escenario: Asignación de cupo anual para la fase activa
  Dado que el gestor asigna un cupo de 250 obras para la fase "2026"
  Cuando guarda los cambios
  Entonces el sistema registra el límite presupuestal de la fase y permite la creación de obras

@HU-FIJ-005 @negative
Escenario: Bloqueo de creación al agotarse el cupo disponible
  Dado un subproyecto con cupo planificado de 100 obras y 100 obras registradas en 2026
  Cuando un usuario intenta crear una nueva obra
  Entonces el sistema bloquea el alta y emite el mensaje MSG-FIJ-023 (RN-FIJ-023)
```
