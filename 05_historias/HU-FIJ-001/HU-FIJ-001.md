---
id: HU-FIJ-001
title: "Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato"
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-021
  - RN-FIJ-022
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-001 — Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato

## Sección 1: Resumen Ejecutivo

| Atributo | Valor |
| :--- | :--- |
| **Dominio** | `fija` |
| **Bounded Context** | `mantenimiento_subproyectos` |
| **Módulo** | HubLean → Mantenimiento → Subproyecto (Fija) |
| **Prioridad** | High |
| **Dependencias** | HU-USR-001 |

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero consultar, filtrar y exportar el catálogo maestro de subproyectos de red fija con sus atributos de ingeniería, SLA y estado operativo para disponer de una visión centralizada y descargable de todas las tipologías que gobiernan la ejecución de obras.

---

## Sección 2: Especificación Funcional

### Filtros Principales

| Campo | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Dropdown relacional | No | Al seleccionar, acota grilla y filtro de subproyecto |
| **Subproyecto** | Input búsqueda parcial | No | Insensible a mayúsculas/minúsculas |
| **Buscador Global** | Campo reactivo | No | Filtra en tiempo real todas las columnas |
| **Paginador** | Selector densidad | Sí | Opciones: 10 / 25 / 50 / Todos. Defecto: 10 |

### Exportación (5 formatos)

`PDF` | `Excel (.xlsx)` | `CSV (UTF-8)` | `Portapapeles` | `Imprimir`

### Columnas de la Grilla

| # | Columna | Tipo | Descripción |
| :---: | :--- | :--- | :--- |
| 1 | Nro | Ordinal | Secuencial de orden |
| 2 | Proyecto | Texto | Proyecto padre |
| 3 | Subproyecto | Texto | Nombre formal |
| 4 | Tipo Planta | Badge | PLANTA INTERNA / PLANTA EXTERNA / AMBOS |
| 5 | Paquetizado | Badge | PAQUETIZADO / NO PAQUETIZADO |
| 6 | Tiempo (SLA) | Texto | 30 / 60 / 90 / 180 days |
| 7 | Capa | Texto | Catálogo de 11 capas de red |
| 8 | Gerencia | Texto | Gerencia OO.PP responsable |
| 9 | Promotor | Texto | Catálogo de 10 promotores |
| 10 | Supervisor | Texto | Supervisor TDP asignado |
| 11 | Jefe TDP | Texto | Jefatura TDP |
| 12 | Gerente | Texto | Gerente TDP |
| 13 | Estado | Badge | ACTIVO (verde) / INACTIVO (gris) |
| 14 | Acción | Botonera | Ver Log · Editar · Inactivar / Reactivar |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control de Acceso RBAC | Solo Gestor Integratel y Admin Red Fija tienen acceso |
| `RN-GLO-006` | Estándar de Exportaciones | PDF, XLSX y CSV con límites y formato institucional |
| `RN-FIJ-021` | Normalización de Búsqueda | Sanitización de caracteres en filtros |
| `RN-FIJ-022` | Inactivación Lógica | Grilla muestra y discrimina ACTIVO e INACTIVO |

---

## Sección 4: Mensajería

- `MSG-FIJ-INF-001`: "No se encontraron subproyectos que coincidan con los criterios de búsqueda."
- `MSG-FIJ-ERR-001`: "Error al generar el archivo de exportación. Intente nuevamente."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-001 @smoke @happy_path
Escenario: Consulta y filtrado dinámico de subproyectos
  Dado que el gestor accede a Mantenimiento de Subproyectos Fija
  Cuando selecciona Proyecto "Planta Externa" y filtra por estado "ACTIVO"
  Entonces la grilla muestra solo subproyectos del proyecto seleccionado en estado activo
  Y habilita paginación y exportación

@HU-FIJ-001 @happy_path
Escenario: Exportación a Excel
  Dado que la bandeja muestra subproyectos filtrados
  Cuando presiona "Exportar Excel"
  Entonces descarga un .xlsx con todas las columnas visibles (RN-GLO-006)
```
