---
id: HU-FIJ-015
title: "Especificación Funcional: Registro de Itemplan Sin Restricción de Zona y Asignación Flexible"
domain: fija
bounded_context: gestion_obras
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
---

# HU-FIJ-015 — Especificación Funcional: Registro Sin Restricción de Zona y Asignación Flexible

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Plan de Obras → Despliegue Fija → Registro Obra (Modalidad "Sin Restricción de Zona")

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Gestor de Obra / Gestor OO.PP  
**Quiero** Registrar una obra de Red Fija en la modalidad sin restricción zonal, disponiendo del campo Empresa Colaboradora (EECC) habilitado como selector desplegable editable (dropdown) en lugar de una etiqueta bloqueada de solo lectura, con la contrata natural sugerida por defecto al posicionar el pin en el mapa y la facultad de reasignar libremente la contratista ejecutante  
**Para** Permitir la adjudicación discrecional y flexible de obras a empresas colaboradoras no naturales de la zona geográfica, facilitando el balanceo de carga de trabajo operacional y la atención prioritaria de obras especiales o contingencias territoriales.

---

## 2. Descripción del Requerimiento

### 2.1 Selector Flexible de Empresa Colaboradora (EECC)
- **Sugerencia Automática:** Al colocar el marcador en el mapa, el sistema detecta la Central y sugiere la contrata natural de la zona.
- **Modo Editable:** A diferencia del flujo estándar, el control de EECC se inicializa habilitado como dropdown interactivo.
- **Reasignación Libre:** El gestor puede seleccionar cualquier otra contratista homologada activa en el sistema.
- **Inhabilitación de ID 11:** La opción de contratista con ID 11 (`NO ASIGNADA / RESTRINGIDA`) permanece obligatoriamente bloqueada (`disabled="disabled"`).
- **Validación de Firmantes:** Se verifica que la contratista seleccionada cuente con firmantes autorizados en el padrón (`HU-FIJ-010`).

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-037` | Flexibilidad de EECC | Habilita selector de EECC sugiriendo la natural pero permitiendo reasignación |
| `RN-FIJ-035/036/038` | Integridad Operativa | Valida Bounding Box Perú, cascada Zonal/Jefatura y bifurcación automática |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-037` | Alerta | "Atención: Registro en modalidad sin restricción zonal. La Empresa Colaboradora ha sido reasignada manualmente." |
| `MSG-FIJ-037A` | Informativo | "Asignación flexible confirmada: Obra asignada a la contratista {eecc_seleccionada} en lugar de la contrata natural {eecc_sugerida}." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Registro 'Sin Restricción de Zona'"]) --> MapLocate["Ubica pin en mapa y detecta Central telefónica"]
    MapLocate --> ResolveTerritory["Resuelve Zonal y Jefatura en modo inmutable (RN-FIJ-036)"]
    ResolveTerritory --> SuggestNaturalEECC["Sugiere contrata natural de la zona en dropdown editable"]
    SuggestNaturalEECC --> UserChoice{"¿Gestor mantiene o reasigna EECC?"}
    UserChoice -- "Mantiene natural" --> ProceedFormalize["Acepta sugerencia de la contrata natural"]
    UserChoice -- "Reasigna EECC" --> PickOtherEECC["Selecciona otra EECC homologada activa (RN-FIJ-037)"]
    PickOtherEECC --> NotifyReassign["Emite aviso informativo MSG-FIJ-037A"]
    NotifyReassign --> ProceedFormalize
    ProceedFormalize --> SubmitObra["Formaliza y bifurca estado inicial con flag sin restricción (RN-FIJ-038)"]
    SubmitObra --> End(["🔴 Itemplan creado con asignación flexible"])
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-015 @smoke @happy_path
Escenario: Inicialización de EECC con sugerencia natural y cambio libre
  Dado que el gestor ingresa al formulario en modalidad "Sin Restricción de Zona"
  Cuando el mapa detecta la Central "LINCE"
  Entonces el selector de EECC se inicializa habilitado mostrando por defecto "COBRA"
  Cuando el gestor cambia la selección a "COMFICA"
  Entonces el sistema acepta la reasignación emitiendo el mensaje MSG-FIJ-037A (RN-FIJ-037)

@HU-FIJ-015 @validation @negative
Escenario: Bloqueo inmutable de EECC ID 11
  Dado el selector desplegable de EECC en modo sin restricción
  Cuando el gestor busca la opción de ID 11 "NO ASIGNADA"
  Entonces comprueba que el elemento está deshabilitado y bloqueado para selección
```
