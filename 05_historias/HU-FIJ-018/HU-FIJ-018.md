---
id: HU-FIJ-018
title: "Registro Individual de Itemplan O&M: Motor de Tipificación Operativa O&M y Reglas de Cotización"
domain: fija
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
  - HU-FIJ-017
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-041
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-019
  - HU-FIJ-020
  - HU-FIJ-021
---

# HU-FIJ-018 — Registro Individual de Itemplan O&M: Motor de Tipificación Operativa O&M y Reglas de Cotización

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Registrador de Averías / Gestor de Mantenimiento** quiero clasificar automáticamente la obra registrada según la tipología del proyecto O&M en tres categorías (Proyectos Especiales por Siniestro/Daño, Rutas de Mantenimiento u Ordinarios OPEX) e imponer las reglas de cotización y carga de expedientes PDF correspondientes, para asegurar el adjunto obligatorio de sustentos económicos en siniestros y emergencias, y automatizar el cálculo tarifario en rutas preventivas sin exigir cotizaciones manuales innecesarias.

---

## Sección 2: Especificación Funcional

### 2.1 Categorías del Motor de Tipificación O&M
El sistema clasifica el requerimiento en una de 3 tipologías operativas:
1. **Proyectos Especiales (Cortes, Robos, Siniestros, Emergencias y Monetización):**
   - **Exigencia de Cotización:** Obligatoria.
   - **Carga de Archivo:** Adjunto de archivo `.pdf` con la cotización económica de la contrata es mandatorio y bloqueante.
   - **Tarifa MO:** Exige que el costo unitario de mano de obra sea mayor a cero.
2. **Rutas de Mantenimiento (Capex / Opex):**
   - **Exigencia de Cotización:** Exenta (no requiere cotización manual ni PDF).
   - **Entrada Operativa:** Requiere ingresar el campo numérico entero positivo `Cantidad de Rutas > 0`.
   - **Cálculo Automático:** Aplica la tarifa baremo de rutas (partida 23109-6) y liquida los costos de mano de obra y materiales estándar.
3. **Proyectos Ordinarios OPEX:**
   - **Exigencia de Cotización:** Exenta.
   - **Liquidación:** Imputa directamente el costo unitario base preconfigurado en el subproyecto.

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC y Autenticación | Valida permisos y sesión activa del usuario. |
| `RN-GLO-006` | Almacenamiento Seguro de Evidencias | Garantiza integridad y versionado en S3 para archivos de cotización PDF. |
| `RN-FIJ-041` | Motor de Tipificación O&M y Reglas de Cotización | Determina la exigencia de cotización PDF para Proyectos Especiales y el cálculo automático en Rutas. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-041`:** "Cotización requerida: Los Proyectos Especiales de O&M (Daños/Cortes/Robos) exigen adjuntar el archivo de cotización PDF."
- **`MSG-FIJ-041A`:** "Error de tarifa: El subproyecto de mantenimiento no cuenta con costo unitario de mano de obra válido."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-018 @smoke @happy_path
Escenario: Bloqueo de registro en Proyecto Especial sin archivo PDF
  Dado que el gestor selecciona un Proyecto Especial tipificado como "Cortes y Robos de Fibra"
  Cuando intenta formalizar el alta del Itemplan sin cargar el archivo de cotización
  Entonces el sistema detiene la transacción y emite el mensaje MSG-FIJ-041
  Y resalta en color de advertencia el componente uploader de cotización

@HU-FIJ-018 @calculation
Escenario: Registro exitoso y cálculo tarifario automático en Rutas de Mantenimiento
  Dado que el gestor elige un proyecto tipificado como "Rutas de Mantenimiento"
  Cuando ingresa el valor "5" en el campo Cantidad de Rutas
  Entonces el sistema confirma la obra sin solicitar archivo PDF de cotización
  Y efectúa el cálculo automático del importe de mano de obra y materiales de ruta
```
