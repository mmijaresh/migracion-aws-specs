---
id: HU-FIJ-011
title: "Especificación Funcional: Interfaz de Captura, Modo Mantenimiento, Cascada y Cupos Preventivos"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-011 — Especificación Funcional: Interfaz de Captura, Modo Mantenimiento y Cupos Preventivos

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Gestión Integratel → Registro Obra (Pestaña Principal)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Gestor de Obra / Gestor OO.PP  
**Quiero** Acceder al formulario de alta de Itemplan Fija con verificación previa de modo mantenimiento, seleccionar Proyecto y Subproyecto en cascada, visualizar en tiempo real el contexto de cupo disponible en la fase activa y recibir alerta preventiva si el cupo está saturado antes de avanzar en el flujo  
**Para** Evitar registros en módulos bloqueados por mantenimiento y prevenir el desbordamiento de cupos planificados por fase antes de consumir recursos del formulario completo.

---

## 2. Descripción del Requerimiento

### 2.1 Verificación de Modo Mantenimiento (Kill-Switch)
- Al acceder al módulo de Registro de Obras, el sistema comprueba el estado de mantenimiento operativo.
- Si el modo está **ACTIVO**: El formulario bloquea todos sus campos y presenta el mensaje bloqueante `MSG-FIJ-034`.
- Si el modo está **INACTIVO**: Se permite la captura regular.

### 2.2 Cascada Proyecto → Subproyecto y Cupos

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Selector Dropdown | Sí | Lista proyectos activos elegibles. Su selección dispara la carga de Subproyectos |
| **Subproyecto** | Selector Dependiente | Sí | Carga los subproyectos del proyecto padre y consulta el balance de cupos en la fase 2026 |
| **Panel de Cupo** | Badge Informativo | No | Muestra: `Planificado: X` / `Registrado: Y` / `Disponible: Z` |
| **Control Preventivo Cupo** | Validación UI | Bloqueante | Si `cantRegistrada >= cantPlanificada`, deshabilita el botón de avance con `MSG-FIJ-038A` (`RN-FIJ-038`) |
| **Fase** | Texto | Sí | Bloqueado en el año vigente (`2026`) |
| **Fecha de Inicio** | Selector Fecha | Sí | Fecha propuesta de inicio de trabajos |
| **Fecha Prevista** | Fecha Calculada | Sí | Proyección automática: `Fecha Inicio + SLA Días` del subproyecto (`MSG-FIJ-038B`) |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles autorizados: GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-034` | Modo Mantenimiento Kill-Switch | Bandera transversal que inhabilita el alta de obras |
| `RN-FIJ-038` | Cupo Preventivo y Proyección SLA | Bloquea avance si cupo registrado alcanza el planificado. Proyecta fecha prevista según SLA del subproyecto |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-034` | Alerta | "El modulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes." |
| `MSG-FIJ-038A` | Error / Bloqueante | "Cupo preventivo agotado: El subproyecto {subproyecto} no cuenta con capacidad planificada disponible en la fase {fase}. Cupo planificado: {cantPlanificada} / Cupo registrado: {cantRegistrada}." |
| `MSG-FIJ-038B` | Informativo | "Fecha prevista de ejecucion calculada automaticamente ({fecha_prevista}) en base al SLA de {dias} dias del subproyecto seleccionado." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Registro de Obra"]) --> CheckMaint{"¿Modo Mantenimiento activo?"}
    CheckMaint -- "SÍ" --> ShowMaintErr["Bloquea formulario: MSG-FIJ-034 (RN-FIJ-034)"]
    CheckMaint -- "NO" --> LoadForm["Carga selector de Proyecto y pre-carga año 2026"]
    LoadForm --> SelectProy["Gestor selecciona Proyecto"]
    SelectProy --> LoadSubproy["Carga cascada de Subproyectos activos"]
    LoadSubproy --> SelectSub["Gestor selecciona Subproyecto"]
    SelectSub --> FetchCupo["Consulta cupo presupuestal de la fase activa"]
    FetchCupo --> CheckCupo{"¿cantRegistrada >= cantPlanificada?"}
    CheckCupo -- "SÍ (Saturado)" --> ShowCupoErr["Bloquea botón de avance: MSG-FIJ-038A (RN-FIJ-038)"]
    CheckCupo -- "NO (Disponible)" --> EnableAdvance["Habilita botón de avance"]
    EnableAdvance --> SetStartDate["Gestor ingresa Fecha de Inicio"]
    SetStartDate --> CalcPrevista["Calcula Fecha Prevista = Inicio + SLA Días (MSG-FIJ-038B)"]
    CalcPrevista --> NextStep(["🔴 Pasa a Geolocalización (HU-FIJ-012)"])
    ShowMaintErr --> End(["🔴 Flujo interrumpido"])
    ShowCupoErr --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-011 @smoke @happy_path
Escenario: Selección de proyecto-subproyecto y proyección automática de SLA
  Dado que el gestor ingresa a Registro de Obra Fija con mantenimiento inactivo
  Cuando selecciona el Proyecto "Planta Externa FO" y el Subproyecto "FTTH LIMA SUR" (SLA 60 días)
  Y selecciona Fecha de Inicio "2026-10-01"
  Entonces el sistema habilita el botón de avance
  Y calcula la Fecha Prevista de Ejecución como "2026-11-30" notificando con MSG-FIJ-038B

@HU-FIJ-011 @validation @negative
Escenario: Bloqueo del formulario por Modo Mantenimiento
  Dado que la bandera de mantenimiento se encuentra activa en el sistema
  Cuando el gestor navega a Registro de Obra
  Entonces el formulario deshabilita todos sus controles
  Y presenta la alerta bloqueante MSG-FIJ-034 (RN-FIJ-034)
```
