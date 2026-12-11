---
id: HU-FIJ-009
title: "Matriz y Parametrización de Actividades Operativas por Subproyecto"
domain: fija
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-028
  - RN-FIJ-032
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-009 — Matriz y Parametrización de Actividades Operativas por Subproyecto

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor de Ingeniería / Administrador de Red Fija** quiero consultar, filtrar y vincular actividades técnicas estandarizadas a cada subproyecto mediante un catálogo seleccionable y una grilla interactiva paginada a 15 filas para gobernar de forma granular qué tareas de campo están autorizadas para ejecutarse y liquidarse en cada subproyecto.

---

## Sección 2: Especificación Funcional

### Grilla de Actividades por Subproyecto (15 filas/página)

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| **Sub Proyecto** | Texto | Nombre del subproyecto asociado |
| **Actividad** | Texto | Denominación de la tarea técnica estandarizada |
| **Acción** | Botón | **Editar** (Icono Lápiz) para modificar o desvincular |

### Catálogo Inicial de Actividades Técnicas
1. Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m
2. Desmontaje de Rack Newton
3. Desmontaje de Gabinete Cerrado
4. Retiro de Jumper Óptico x SITE
5. APAGADO DE EQUIPOS
6. TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS)

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios de ingeniería o administración pueden gestionar la matriz |
| `RN-FIJ-028` | Esquema de Baremos | Las actividades asignadas rigen la liquidación y metrado de obras |
| `RN-FIJ-032` | Relación M:N Sin Duplicidad | Múltiples actividades por subproyecto sin permitir duplicar la misma tarea |

---

## Sección 4: Mensajería

- `MSG-FIJ-032`: "Actividad técnica asignada/actualizada correctamente para el subproyecto {subproyecto}."
- `MSG-FIJ-ERR-009`: "La actividad técnica seleccionada ya se encuentra asociada a este subproyecto."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-009 @smoke
Escenario: Vinculación exitosa de actividad a subproyecto
  Dado que el gestor ingresa a "ACTIVIDAD POR SUBPROYECTO"
  Cuando selecciona el subproyecto "ADECUACIONES MIGRACION URA SALAVERRY"
  Y vincula la actividad "Desmontaje de Rack Newton"
  Entonces el sistema confirma con MSG-FIJ-032 y actualiza la grilla

@HU-FIJ-009 @negative
Escenario: Bloqueo por intento de vincular actividad ya asignada
  Dado que "APAGADO DE EQUIPOS" ya está asignada al subproyecto
  Cuando el gestor intenta asociar nuevamente esa misma actividad
  Entonces el sistema cancela la operación y notifica duplicidad (RN-FIJ-032)
```
