---
id: HU-FIJ-008
title: "Especificación Funcional: Inspección y Trazabilidad de Subproyectos y Capacidad por Fase"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-008 — Especificación Funcional: Inspección y Trazabilidad de Subproyectos y Capacidad por Fase

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Mantenimiento de Proyectos → Modal "Ver Subproyectos por Fase"

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Planificador de Red Fija  
**Quiero** Consultar en una ventana modal dedicada la relación completa de subproyectos vinculados a un proyecto seleccionado, desglosados por fase anual junto con su volumen de obras planificadas y registradas  
**Para** Auditar el avance del consumo de cupos de obra por subproyecto y fase presupuestal sin salir del contexto de administración del proyecto.

---

## 2. Descripción del Requerimiento

### 2.1 Modal de Inspección "SUBPROYECTOS POR FASE"
- **Disparador:** Botón con icono de lupa ("Ver Subproyectos por Fase") en la grilla del Maestro de Proyectos (`HU-FIJ-007`).
- **Encabezado:** Muestra el nombre del Proyecto padre inspeccionado.
- **Buscador en Modal:** Filtro instantáneo por nombre o ID de subproyecto.
- **Tabla de Desglose de Fases:**

| Columna en Modal | Tipo de Dato | Comportamiento en Pantalla |
| :--- | :--- | :--- |
| **ID Subproyecto** | Numérico | Identificador del subproyecto |
| **Nombre Subproyecto** | Texto | Nombre descriptivo oficial |
| **Fase** | Año | Año de la fase (2017 a 2026+) |
| **Cantidad Planificada** | Entero | Límite o meta presupuestada de obras |
| **Cantidad Registrada** | Entero | Obras en curso activas (excluye anuladas). Destacada con alerta si agota el cupo (`RN-FIJ-023`) |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios autenticados con rol de consulta o administración de red fija |
| `RN-FIJ-001` | Validación Itemplan | El conteo registrado excluye obras anuladas o canceladas |
| `RN-FIJ-023` | Control Bloqueante de Cupos | Alerta visual en la celda si Cantidad Registrada >= Cantidad Planificada |
| `RN-FIJ-031` | Consistencia de Proyecto | Retorna exclusivamente subproyectos dependientes del proyecto consultado |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-INF-008` | Informativo | "No se encontraron subproyectos asociados al proyecto seleccionado." |
| `MSG-FIJ-ERR-008` | Error | "Error al recuperar el desglose de subproyectos y fases del proyecto. Intente nuevamente." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor pulsa Ver Subproyectos en grilla"]) --> OpenModal["Abre modal 'SUBPROYECTOS POR FASE' con nombre del proyecto"]
    OpenModal --> FetchData["Consulta subproyectos hijos y cupos por fase"]
    FetchData --> CheckEmpty{"¿Existen subproyectos vinculados?"}
    CheckEmpty -- "No" --> ShowEmpty["Muestra MSG-FIJ-INF-008: Sin subproyectos"]
    CheckEmpty -- "Sí" --> RenderTable["Muestra tabla con ID, Nombre, Fase, Planificada y Registrada"]
    RenderTable --> CheckSaturation{"¿Alguna fase con registrada >= planificada?"}
    CheckSaturation -- "Sí" --> HighlightRow["Destaca celda en rojo: advertencia cupo agotado (RN-FIJ-023)"]
    CheckSaturation -- "No" --> NormalView["Muestra valores en estado normal"]
    HighlightRow --> CloseAction["Gestor cierra modal tras auditoría"]
    NormalView --> CloseAction
    CloseAction --> End(["🔴 Retorno a la grilla de proyectos"])
    ShowEmpty --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-008 @smoke
Escenario: Apertura y consulta de subproyectos vinculados
  Dado que el gestor visualiza la grilla de proyectos
  Cuando presiona el icono de lupa del proyecto "PLANTA EXTERNA FO"
  Entonces se abre el modal "SUBPROYECTOS POR FASE"
  Y muestra la lista de subproyectos asociados con sus fases anuales y cantidades planificadas/registradas

@HU-FIJ-008 @validation
Escenario: Advertencia visual de fase saturada
  Dado el modal de subproyectos abierto para un proyecto
  Cuando el subproyecto "FTTH LIMA SUR" en la fase 2026 tiene 100 obras registradas sobre 100 planificadas
  Entonces el sistema resalta la celda con estilo de alerta indicando saturación de cupo (RN-FIJ-023)
```
