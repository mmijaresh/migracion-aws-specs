---
id: HU-FIJ-015
title: "Registro Individual de Itemplan Sin Restricción de Zona y Asignación Flexible de Contratista"
domain: fija
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-011
  - HU-FIJ-013
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-036
  - RN-FIJ-037
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
---

# HU-FIJ-015 — Registro Individual de Itemplan Sin Restricción de Zona y Asignación Flexible de Contratista

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Gestor de Obra / Gestor OO.PP** quiero registrar una obra de Red Fija en la modalidad sin restricción zonal, disponiendo del campo Empresa Colaboradora (EECC) habilitado como selector desplegable editable con la contrata natural sugerida pero permitiendo reasignación libre para balancear cargas operacionales y atender contingencias territoriales especiales.

---

## Sección 2: Especificación Funcional

### Comparativa: Modo Estándar vs Sin Restricción Zonal

| Atributo | Modo Estándar (`HU-FIJ-013`) | Modo Sin Restricción Zonal (`HU-FIJ-015`) |
| :--- | :--- | :--- |
| **Control EECC** | Bloqueado en solo lectura (fijado por Central) | **Selector desplegable editable (Dropdown)** |
| **Sugerencia Inicial**| Asignación forzada de la contrata natural | Contrata natural sugerida por defecto al posicionar pin |
| **Reasignación Libre**| No permitida | **Permite seleccionar cualquier EECC activa homologada** |
| **Exclusión EECC ID 11**| Deshabilitada (`disabled="disabled"`) | Deshabilitada obligatoriamente (`disabled="disabled"`) |
| **Trazabilidad** | Auditoría territorial estándar | Flag de auditoría `asignacion_sin_zona = true` |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles autorizados: GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-037` | Flexibilidad de EECC | Habilita selector de EECC sugiriendo la natural pero permitiendo reasignación |
| `RN-FIJ-035/036/038` | Integridad Operativa | Mantiene vigentes geocercado Perú, cascada Zonal/Jefatura y bifurcación inicial |

---

## Sección 4: Mensajería

- `MSG-FIJ-037`: "Atención: Registro en modalidad sin restricción zonal. La Empresa Colaboradora ha sido reasignada manualmente."
- `MSG-FIJ-037A`: "Asignación flexible confirmada: Obra asignada a la contratista {eecc_seleccionada} en lugar de la contrata natural {eecc_sugerida}."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-015 @smoke @happy_path
Escenario: Reasignación discrecional de EECC en modalidad sin restricción
  Dado que el gestor ingresa al formulario en modalidad "Sin Restricción de Zona"
  Y el mapa detecta la Central "LINCE" sugiriendo por defecto a "COBRA"
  Cuando el gestor abre el selector y elige a "LITEYCA"
  Entonces el sistema acepta la reasignación emitiendo MSG-FIJ-037A (RN-FIJ-037)
  Y permite formalizar la obra manteniendo la trazabilidad de asignación flexible
```
