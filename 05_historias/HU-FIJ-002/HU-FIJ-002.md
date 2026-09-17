---
id: HU-FIJ-002
title: "Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad de Cambios"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-021
  - RN-FIJ-022
  - RN-FIJ-025
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-002 — Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero administrar los estados del ciclo de vida del subproyecto (inactivación lógica, reactivación) y consultar la bitácora de modificaciones con vista antes/después para proteger la consistencia operativa de obras históricas y mantener evidencia auditable.

---

## Sección 2: Especificación Funcional

### Matriz de Acciones por Estado

| Estado | Acciones Disponibles | Restricciones |
| :--- | :--- | :--- |
| **ACTIVO** | Ver Log · Editar · Inactivar | Sin restricciones |
| **INACTIVO** | Ver Log · Reactivar | Editar bloqueado y oculto |

### Modal de Log de Auditoría

| Columna | Descripción |
| :--- | :--- |
| Fecha y Hora | Timestamp UTC completo |
| Usuario | Login del responsable |
| Acción | CREACION / EDICION / INACTIVACION / REACTIVACION |
| Campo Modificado | Nombre del atributo cambiado |
| Valor Anterior | Snapshot previo |
| Valor Nuevo | Snapshot posterior |

---

## Sección 3: Reglas de Negocio

| Código | Condición |
| :--- | :--- |
| `RN-FIJ-022` | Inactivación lógica: nunca eliminación física |
| `RN-FIJ-025` | Bitácora delta obligatoria en toda modificación |
| `RN-GLO-002` | Solo roles autorizados pueden inactivar/reactivar |

---

## Sección 4: Mensajería

- `MSG-FIJ-CNF-002`: "¿Confirma la inactivación del subproyecto {nombre}? Esta acción bloqueará su edición."
- `MSG-FIJ-CNF-003`: "¿Confirma la reactivación del subproyecto {nombre}?"
- `MSG-FIJ-SUC-002`: "El subproyecto ha sido {inactivado/reactivado} correctamente."
- `MSG-FIJ-ERR-003`: "No se puede editar un subproyecto en estado INACTIVO."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-002 @smoke
Escenario: Inactivación lógica con confirmación
  Dado un subproyecto en estado ACTIVO
  Cuando el gestor presiona Inactivar y confirma MSG-FIJ-CNF-002
  Entonces el estado cambia a INACTIVO y Editar queda bloqueado

@HU-FIJ-002 @negative
Escenario: Bloqueo de edición en estado INACTIVO
  Dado un subproyecto INACTIVO
  Cuando el gestor intenta editar
  Entonces el sistema rechaza con MSG-FIJ-ERR-003

@HU-FIJ-002 @audit
Escenario: Consulta de bitácora delta
  Dado que el gestor presiona Ver Log
  Entonces el modal muestra cronología con antes/después por campo modificado
```
