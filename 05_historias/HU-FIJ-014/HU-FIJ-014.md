---
id: HU-FIJ-014
title: "Interfaz de Captura de Registro Itemplan Fija: Formalizacion de Obra, Sustentos (40 MB), Codigo Itemplan y Bifurcacion de Estados Iniciales"
domain: fija
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-011
  - HU-FIJ-012
  - HU-FIJ-013
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
---

# HU-FIJ-014 — Formalización de Obra, Sustentos (40 MB), Código Itemplan y Bifurcación de Estados Iniciales

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Gestor de Obra / Gestor OO.PP** quiero formalizar el alta de la obra seleccionando Empresa Eléctrica y esquema tarifario, adjuntar el archivo de sustento (máx. 40 MB), emitir el código único `YY-XXXXXXXXXX` y bifurcar automáticamente el estado inicial según la tipología del subproyecto para completar el expediente de registro y rutear el flujo de vida de la obra sin demoras operativas.

---

## Sección 2: Especificación Funcional

### Atributos de Formalización y Archivo de Sustento

| Campo / Control | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **Empresa Eléctrica** | Dropdown | Sí | Concesionaria eléctrica reguladora (`ENEL`, `LUZ DEL SUR`, etc.) |
| **Requiere Cotización**| Selector binario | Sí | `SI` (cotización formal de MO y MAT) / `NO` (baremo estándar). Forzado `SI` en Transporte/Emergencias |
| **Archivo Sustento** | File Uploader | Sí | Expediente digitalizado. Límite estricto de **40 MB**. Si supera, bloquea con `MSG-FIJ-038C` |
| **Código Itemplan** | Algorítmico | Sí | Generación inmutable: `YY-XXXXXXXXXX` (ej. `26-3510900001`) |

### Motor de Bifurcación de Estados Iniciales (`RN-FIJ-038`)

| Tipología de Subproyecto | Estado Inicial Asignado | Efecto Operativo Automático |
| :--- | :--- | :--- |
| **PEXT / Mayorista / Edificios**| `PRE-REGISTRO` | Circuito estándar: requiere revisión de diseño previa |
| **Planta Interna (PIN)** | `PRE-DISEÑO` | Circuito directo en centrales sin licencias viales |
| **Rutas (con Ruta)** | `PDT. OC` | Autoliquidación de MO `23109-6` y 12 materiales básicos |
| **Emergencias** | `EN APROBACIÓN` / `EN OBRA` | Emisión inmediata de Vale de Reserva de materiales |
| **Obra Pública (OO.PP)** | `PRE-REGISTRO` (Madre) | Vinculación estricta a Itemplan Madre (partidas `11000-0`, etc.) |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles autorizados: GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-038` | Motor de Bifurcación de Estados | Ruteo automático hacia PRE-REGISTRO, PRE-DISEÑO, PDT. OC o EN OBRA |
| Restricción Sustento | Límite de Peso | Archivo de sustento no puede exceder los 40 MB |

---

## Sección 4: Mensajería

- `MSG-FIJ-038`: "Registro exitoso de Itemplan {itemplan}: Obra formalizada correctamente en estado inicial {estado_inicial}."
- `MSG-FIJ-038C`: "Error de formalizacion: El archivo de sustento adjunto ({nombre_archivo}) excede el limite maximo permitido de 40 MB."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-014 @smoke @happy_path
Escenario: Registro exitoso y bifurcación a PRE-DISEÑO para PIN
  Dado que el gestor formaliza una obra de Planta Interna adjuntando sustento de 15 MB
  Cuando presiona "Guardar e Iniciar Obra"
  Entonces el sistema genera el código único "26-XXXXXXXXXX"
  Y bifurca la obra automáticamente al estado "PRE-DISEÑO" (RN-FIJ-038)
  Y confirma con el mensaje MSG-FIJ-038

@HU-FIJ-014 @validation @negative
Escenario: Rechazo de archivo de sustento mayor a 40 MB
  Dado que el gestor intenta adjuntar un archivo de sustento de 45 MB
  Cuando el componente de carga procesa el archivo
  Entonces la interfaz bloquea el envío y muestra la alerta MSG-FIJ-038C
```
