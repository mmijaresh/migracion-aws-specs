---
id: HU-FIJ-007
title: "Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable"
domain: fija
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-030
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-007 — Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero administrar el catálogo maestro de proyectos de red fija mediante una grilla interactiva paginada a 15 filas, con exportación multiformato (PDF, Excel, CSV, Imprimir, Copiar) y un modal para registrar y editar proyectos asociando tipologías de central, rotulado de red, gerencias responsables y estado operativo para gobernar la estructura macro de telecomunicaciones a nivel nacional.

---

## Sección 2: Especificación Funcional

### Grilla Principal y Filtros (Paginación: 15 registros/página)

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| **Proyecto** | Texto | Nombre y denominación oficial del proyecto |
| **Tipo Central** | Chips | Tipologías asignadas (`MDF`, `NODO`, `EBC`) |
| **Tipo Label** | Chips | Tipologías topológicas (`CENTRAL`, `TROBA`) |
| **Gerencia** | Chips | Gerencias institucionales asignadas (de 10 gerencias oficiales) |
| **Estado** | Badge | `ACTIVO` / `INACTIVO` |
| **Acciones** | Botones | **Editar** (Icono Lápiz) / **Ver Subproyectos** (Icono Lupa) |

### Modal de Configuración de Proyecto

| Campo | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Input Text | Sí | Nombre obligatorio, único y sanitizado UTF-8 (`RN-FIJ-030`) |
| **Tipo Central** | Multiselect | Sí | Selección múltiple: `MDF`, `NODO`, `EBC` (`RN-FIJ-031`) |
| **Tipo Label** | Multiselect | Sí | Selección múltiple: `CENTRAL`, `TROBA` (`RN-FIJ-031`) |
| **Gerencia** | Multiselect | Sí | Selección de las 10 gerencias oficiales de OO.PP. |
| **Estado** | Select | Sí | `ACTIVO` / `INACTIVO` |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-FIJ-030` | Unicidad y Sanitización | Nombre obligatorio, trim en extremos, codificación UTF-8 pura y sin duplicidad |
| `RN-FIJ-031` | Parametrización Infraestructura | Requiere al menos 1 Tipo Central, 1 Tipo Label y 1 Gerencia asignada |
| `RN-GLO-002` | Control RBAC | Solo Gestor Integratel y Administrador de Red Fija pueden operar el maestro |

---

## Sección 4: Mensajería

- `MSG-FIJ-031`: "Parámetros de proyecto guardados exitosamente: Tipos de Central, Tipos de Label y Gerencias asociadas actualizadas."
- `MSG-FIJ-030`: "El nombre del proyecto es obligatorio, debe ser único y contener caracteres válidos en codificación UTF-8."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-007 @smoke
Escenario: Registro exitoso de nuevo proyecto de infraestructura
  Dado que el gestor abre el modal "Nuevo Proyecto"
  Cuando ingresa "EXPANSION FTTH 2026", selecciona Centrales ["MDF","NODO"], Labels ["CENTRAL"] y Gerencia ["Tecnología"]
  Y presiona "Guardar"
  Entonces el sistema valida la unicidad, persiste el proyecto y muestra MSG-FIJ-031 (RN-FIJ-031)

@HU-FIJ-007 @negative
Escenario: Rechazo de creación con nombre duplicado
  Dado que ya existe un proyecto registrado como "PROYECTO MAYORISTA"
  Cuando el gestor intenta registrar otro proyecto con el mismo nombre
  Entonces el sistema bloquea el guardado emitiendo el mensaje MSG-FIJ-030 (RN-FIJ-030)
```
