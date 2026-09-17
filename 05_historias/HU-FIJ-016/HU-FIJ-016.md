---
id: HU-FIJ-016
title: "Registro Individual de Itemplan O&M: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M"
domain: fija
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-007
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-039
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
  - HU-FIJ-021
---

# HU-FIJ-016 — Registro Individual de Itemplan O&M: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Registrador de Averías / Gestor de Mantenimiento** quiero acceder al módulo de Registro de Itemplan O&M mediante la verificación del Permiso 405 en el árbol de seguridad de mi sesión, disponiendo de un catálogo de Proyectos cuya selección de Gerencias Institucionales se encuentre estrictamente delimitada a las 3 áreas autorizadas de mantenimiento de planta externa, para restringir el ingreso a personal autorizado de O&M y evitar la imputación de obras de averías o mantenimiento correctivo a gerencias de despliegue o proyectos masivos no correspondientes.

---

## Sección 2: Especificación Funcional

### 2.1 Verificación de Permiso RBAC 405 y Modo Mantenimiento
- **Evaluación de Permiso 405 (`RN-FIJ-039`):** Al navegar hacia la opción "Registro de Itemplan O&M", el sistema evalúa si el usuario autenticado posee asignado el Permiso 405 (`id_permiso = 405`) en su árbol de autorizaciones. Si no cuenta con el permiso, el ítem de menú no se visualiza y cualquier acceso directo a la vista es bloqueado redirigiendo con el mensaje `MSG-FIJ-039`.
- **Kill-Switch de Mantenimiento (`RN-FIJ-034`):** Antes de iniciar cualquier operación, el sistema verifica que el registro de Itemplan no se encuentre en ventana de mantenimiento técnico programado. Si el bloqueo está activo, se muestra la advertencia `MSG-FIJ-034` impidiendo la creación.

### 2.2 Delimitación Estricta de Gerencias Institucionales O&M
A diferencia del registro de obras de despliegue estándar que lista todas las gerencias de la compañía, el formulario de alta O&M restringe obligatoriamente el catálogo de Gerencias exclusivamente a las 3 áreas autorizadas:
1. **Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)**
2. **Gerencia de Territorio STC Lima**
3. **Gerencia de Planta Externa y Despliegue**

Las restantes gerencias corporativas (Ventas, Clientes B2B, Expansión Móvil, etc.) quedan omitidas del selector. Al seleccionar una de las 3 gerencias, el control dependiente de Proyectos filtra y despliega únicamente los proyectos vigentes asignados a dicha unidad operativa.

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control de Autenticación y RBAC | El usuario debe poseer sesión válida JWT y roles autorizados de operación. |
| `RN-FIJ-034` | Modo Mantenimiento de Registro | Si el registro está bloqueado temporalmente por migración o corte, impide la acción. |
| `RN-FIJ-039` | Restricción de Gerencias O&M y Permiso 405 | Exige Permiso 405 activo y limita la selección exclusivamente a PEX, STC Lima y Planta Externa/Despliegue. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-039`:** "Acceso denegado: El usuario no cuenta con el Permiso 405 de Gestión O&M para registrar obras de mantenimiento."
- **`MSG-FIJ-039A`:** "Filtro de Gerencia aplicado: Se presentan únicamente proyectos asignados a las Gerencias PEX, STC Lima o Planta Externa."
- **`MSG-FIJ-034`:** "El módulo de registro de obras se encuentra temporalmente deshabilitado por mantenimiento programado."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-016 @smoke @happy_path
Escenario: Acceso permitido a usuario autorizado con Permiso 405
  Dado que el usuario inicia sesión y cuenta con el Permiso 405 en su token de sesión
  Cuando ingresa a la opción "Registro de Itemplan O&M"
  Entonces el sistema autoriza la navegación y despliega el formulario de captura
  Y en el selector de Gerencias se presentan únicamente PEX, STC Lima y Planta Externa y Despliegue

@HU-FIJ-016 @security @negative
Escenario: Bloqueo de acceso a usuario sin Permiso 405
  Dado que el usuario inicia sesión sin el Permiso 405 asignado
  Cuando intenta acceder por URL directa a la pantalla de Registro de Itemplan O&M
  Entonces el sistema deniega el acceso mostrando el mensaje MSG-FIJ-039
  Y redirige la sesión hacia la consola principal de inicio
```
