---
id: HU-FIJ-013
title: "Interfaz de Captura de Registro Itemplan Fija: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan"
domain: fija
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-004
  - HU-FIJ-010
  - HU-FIJ-011
  - HU-FIJ-012
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-036
  - RN-FIJ-037
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
---

# HU-FIJ-013 — Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Gestor de Obra / Gestor OO.PP** quiero obtener automáticamente la Zonal, Jefatura territorial y Empresa Colaboradora (EECC) titular al seleccionar la Central, disponer del filtrado reactivo de contratas según el modo zonal y generar el Nombre del Plan estandarizado bajo la regla `{INDICADOR} - {CENTRAL}` para asegurar la gobernanza territorial, tarifaria y corporativa de la obra.

---

## Sección 2: Especificación Funcional

### Cascada Territorial y Nomenclatura

| Elemento | Tipo | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Central (MDF)** | Selector Reactivo | Su selección dispara la resolución territorial inmediata |
| **Zonal** | Solo Lectura | Valor unívoco e inmutable resuelto por la Central (ej. `LIMA`, `AREQUIPA`) |
| **Jefatura** | Atributo Sistema | `1` (Lima) o `2` (Provincia) según la Zonal asignada (`RN-FIJ-036`) |
| **EECC Titular** | Selector Dropdown | Preselecciona la contrata natural de la zona. Bloquea contrata ID 11 (`RN-FIJ-037`) |
| **Indicador (Código Sitio)**| Input Text | Identificador del sitio/nodo (ej: `5655`). Dispara nombre del plan |
| **Nombre del Plan** | Autocompletado | Fórmula: `"{INDICADOR} - {CENTRAL}"`. Permite adición de sufijos descriptivos |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles autorizados: GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-036` | Cascada Determina Zonal y Jefatura | La Central fija de forma inmutable la Zonal y Jefatura |
| `RN-FIJ-037` | Gobernanza y Restricción de EECC | Si `zona=false`, deshabilita EECC ID 11. Si `zona=true`, despliega solo contratas nacionales |

---

## Sección 4: Mensajería

- `MSG-FIJ-036`: "Cascada territorial actualizada: Central {central} asignada a Zonal {zonal} y Jefatura {jefatura}."
- `MSG-FIJ-037`: "Atencion: Subproyecto en modo zona restringida. Se listan unicamente Empresas Colaboradoras nacionales no zonales."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-013 @smoke @happy_path
Escenario: Resolución de Zonal y autocompletado de Nombre del Plan
  Dado que el gestor selecciona la Central "LINCE"
  Cuando el sistema resuelve la cascada territorial
  Entonces la Zonal queda fijada en modo solo lectura en "LIMA"
  Y al ingresar el Indicador "5655", el Nombre del Plan se completa con "5655 - LINCE" (RN-FIJ-036)

@HU-FIJ-013 @validation @negative
Escenario: Deshabilitación de EECC no autorizada en modo estándar
  Dado un subproyecto con modo estándar (zona = false)
  Cuando el gestor abre la lista de Empresas Colaboradoras
  Entonces la contrata de ID 11 se presenta deshabilitada sin opción de selección (RN-FIJ-037)
```
