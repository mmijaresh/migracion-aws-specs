---
id: HU-FIJ-008
title: "Inspección y Trazabilidad de Subproyectos y Capacidad por Fase asociados a Proyecto"
domain: fija
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-007
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-008 — Inspección y Trazabilidad de Subproyectos y Capacidad por Fase asociados a Proyecto

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Planificador de Red Fija** quiero consultar en una ventana modal dedicada la relación completa de subproyectos vinculados a un proyecto seleccionado, desglosados por fase anual junto con su volumen de obras planificadas y registradas para auditar el balance y avance del consumo de cupos de obra sin salir del contexto de administración del proyecto matriz.

---

## Sección 2: Especificación Funcional

### Modal "SUBPROYECTOS POR FASE"

| Columna | Tipo | Comportamiento en Interfaz |
| :--- | :--- | :--- |
| **ID Subproyecto** | Numérico | Identificador único del subproyecto hijo |
| **Nombre Subproyecto** | Texto | Nombre descriptivo oficial |
| **Fase** | Año | Año de la fase presupuestal (2017 a 2026+) |
| **Cantidad Planificada** | Entero | Cupo total presupuestado para la fase |
| **Cantidad Registrada** | Entero | Conteo en tiempo real de obras activas (excluye anuladas). Destacado en rojo si registrada >= planificada |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios autenticados con rol de consulta o administración de red fija |
| `RN-FIJ-001` | Validación Itemplan | Contabiliza únicamente obras en ejecución activas, omitiendo anuladas/canceladas |
| `RN-FIJ-023` | Control de Cupos | Alerta visual de saturación si `cantidad_registrada >= cantidad_planificada` |
| `RN-FIJ-031` | Consistencia Jerárquica | Filtra estrictamente los subproyectos pertenecientes al proyecto matriz seleccionado |

---

## Sección 4: Mensajería

- `MSG-FIJ-INF-008`: "No se encontraron subproyectos asociados al proyecto seleccionado."
- `MSG-FIJ-ERR-008`: "Error al recuperar el desglose de subproyectos y fases del proyecto. Intente nuevamente."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-008 @smoke
Escenario: Consulta de subproyectos y fases desde la grilla de proyectos
  Dado que el gestor se encuentra en la grilla de proyectos Fija
  Cuando presiona el icono "Ver Subproyectos" del proyecto "PLANTA EXTERNA FO"
  Entonces el sistema despliega el modal listando los subproyectos hijos
  Y muestra el balance de Cantidad Planificada vs Registrada por fase anual

@HU-FIJ-008 @happy_path
Escenario: Detección visual de cupo saturado
  Dado el modal de subproyectos abierto para un proyecto
  Cuando un subproyecto en la fase 2026 tiene cantidad registrada igual o superior a la planificada
  Entonces la fila se resalta visualmente en color de alerta advirtiendo cupo saturado (RN-FIJ-023)
```
