---
id: HU-FIJ-021
title: "Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio"
domain: fija
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-016
  - HU-FIJ-017
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-039
  - RN-FIJ-040
  - RN-FIJ-045
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
---

# HU-FIJ-021 — Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador O&M (Permiso 405)** quiero registrar una obra de mantenimiento en modalidad "Sin Restricción de Zona" (No Zonal), liberando el selector de Empresas Colaboradoras (EECC) para adjudicar la obra a cualquier contratista homologada a nivel nacional independientemente del Territorio o Central seleccionada, para posibilitar la atención de reparaciones críticas o reequilibrio de carga operacional mediante contratistas especializadas cuando la EECC territorial carezca de capacidad instalada inmediata.

---

## Sección 2: Especificación Funcional

### 2.1 Comparativa: Modo Territorial Estándar vs Modo No Zonal O&M (`RN-FIJ-045`)

| Atributo / Control | Modo Territorial Estándar (`HU-FIJ-017`) | Modo No Zonal O&M (`HU-FIJ-021`) |
| :--- | :--- | :--- |
| **Acceso Funcional** | Menú estándar Registro O&M | Opción especializada: *Registro O&M - Sin Restricción de Zona* |
| **Catálogo de Contratistas** | Filtrado obligatorio por el Territorio seleccionado | **Liberado:** Despliega el catálogo nacional completo de EECCs homologadas |
| **Sugerencia Territorial** | Fija la contrata del contrato marco zonal | Sugiere la EECC territorial pero permite **reasignación libre** |
| **Exclusión EECC ID 11** | Inhabilitada obligatoriamente | Inhabilitada obligatoriamente |
| **Trazabilidad Territorial** | Régimen de Asignación Zonal Estricta | **Régimen de Asignación Libre Territorial (No Zonal)** |

### 2.2 Preservación Rigurosa de Reglas de O&M
La modalidad No Zonal **únicamente** flexibiliza la selección geográfica de la contrata mantenedora; el resto del marco normativo se preserva en su totalidad:
- **Seguridad RBAC (`RN-FIJ-039`):** Exige Permiso 405 activo y restringe gerencias a PEX, STC Lima y Planta Externa/Despliegue.
- **Geocercado Perú (`RN-FIJ-035`):** Valida coordenadas dentro del territorio nacional.
- **Tipificación y Cotización (`RN-FIJ-041`):** Carga obligatoria de archivo PDF para Proyectos Especiales.
- **Pase a EN OBRA (`RN-FIJ-042`):** Salto desatendido a obra en subproyectos de restitución urgente.
- **Finanzas SAP (`RN-FIJ-043` / `RN-FIJ-044`):** Umbral > S/ 30.00 y persistencia sin rollback ante quiebre presupuestal SAP (Motivo 85).

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC y Autenticación | Exige credenciales autorizadas con Permiso 405. |
| `RN-FIJ-039` | Restricción de Gerencias O&M | Limita la selección exclusivamente a PEX, STC Lima y Planta Externa. |
| `RN-FIJ-045` | Liberación de Contratista No Zonal O&M | Desbloquea el selector de EECC a nivel nacional en modalidad No Zonal manteniendo la auditoría geográfica libre. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-045`:** "Modalidad No Zonal activada: Catálogo nacional de Empresas Colaboradoras liberado para asignación flexible O&M."
- **`MSG-FIJ-045A`:** "Auditoría geográfica registrada: Obra O&M {itemplan} persistida bajo régimen de asignación libre territorial."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-021 @smoke @happy_path
Escenario: Asignación libre de contratista nacional en modalidad No Zonal O&M
  Dado que el gestor con Permiso 405 accede al formulario O&M en modalidad "Sin Restricción de Zona"
  Y selecciona el Territorio "LIMA SUR" sugiriendo por defecto a la contrata local
  Cuando despliega el selector de EECC y elige una contratista con base en provincias
  Entonces el sistema acepta la selección emitiendo MSG-FIJ-045
  Y formaliza la obra persistiendo la marca de auditoría de asignación libre territorial

@HU-FIJ-021 @validation
Escenario: Preservación de cotización obligatoria en Proyecto Especial No Zonal
  Dado que el gestor registra una obra No Zonal tipificada como "Cortes y Robos de Fibra"
  Cuando intenta formalizar el alta sin adjuntar el archivo PDF de cotización
  Entonces el sistema detiene la transacción exigiendo el sustento documental (RN-FIJ-041)
```
