---
id: HU-FIJ-005
title: "Especificación Funcional: Control de Capacidad y Cupos de Obra por Fase Anual"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-005 — Especificación Funcional: Control de Capacidad y Cupos de Obra por Fase Anual

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija) → Modal Configuración (Tabla: Cantidad de Itemplan por Fase)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Parametrizar la cuota planificada de obras para la fase anual activa (2026+), consultar el histórico inmutable de fases pasadas (2017 a 2025) y bloquear automáticamente la creación de nuevas obras cuando el conteo de obras registradas alcance el límite planificado  
**Para** Garantizar el cumplimiento estricto del presupuesto anual de obras asignado al subproyecto, impidiendo sobrecostos o creaciones descontroladas de proyectos de red fija.

---

## 2. Descripción del Requerimiento

### 2.1 Matriz de Fases Históricas y Fase Activa

| Fase Anual | Cantidad Planificada | Cantidad Registrada | Comportamiento en Interfaz |
| :---: | :---: | :---: | :--- |
| **2017 a 2025** | Valor histórico fijo | Conteo cerrado de obras | **Solo lectura:** Celdas protegidas para auditoría histórica inmutable |
| **2026 (Activa)** | **Campo editable** (entero >= 0) | **Conteo reactivo en tiempo real** | Permite actualizar el cupo anual. Excluye obras anuladas/canceladas. Bloquea si registrada >= planificada (`RN-FIJ-023`) |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios autenticados con rol de planificación o administración pueden alterar cupos |
| `RN-FIJ-001` | Validación de Itemplan | Contar con cupo disponible en la fase anual activa es requisito indispensable para registrar obra |
| `RN-FIJ-023` | Control Bloqueante de Cupos | Si la Cantidad Registrada alcanza la Cantidad Planificada, el sistema bloquea nuevas obras con `MSG-FIJ-023` |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-023` | Error / Bloqueo | "Cupo de Itemplan excedido para la fase {fase}. Cantidad registrada ({cant_reg}) ha alcanzado el límite planificado ({cant_plan})." |
| `MSG-FIJ-ERR-006` | Error | "La cantidad planificada no puede ser inferior a la cantidad de obras actualmente registradas ({cant_reg})." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Usuario intenta crear nueva Obra / Itemplan"]) --> CheckFase["Identifica fase anual activa del subproyecto"]
    CheckFase --> GetCounts["Consulta Cantidad Planificada vs Cantidad Registrada"]
    GetCounts --> CheckCupo{"¿Cantidad Registrada < Cantidad Planificada?"}
    CheckCupo -- "No (Cupo Agotado)" --> ShowBlockMsg["Bloquea creación con MSG-FIJ-023 (RN-FIJ-023)"]
    CheckCupo -- "Sí (Hay Cupo)" --> AllowCreation["Permite proceder con el registro de la obra"]
    AllowCreation --> IncCount["Incrementa contador de obras registradas (+1)"]
    IncCount --> End(["🔴 Obra formalizada en la fase activa"])
    ShowBlockMsg --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-005 @smoke
Escenario: Configuración de cupo anual para subproyecto Fija
  Dado que el gestor accede a la tabla de cupos por fase del subproyecto "FTTH LIMA SUR"
  Cuando ingresa 300 en "Cantidad Planificada" para la fase "2026"
  Y presiona "Guardar"
  Entonces el sistema valida que 300 >= cantidad registrada actual
  Y actualiza la cuota presupuestal permitiendo el ingreso de obras

@HU-FIJ-005 @negative
Escenario: Rechazo de intento de reducir cupo por debajo de lo ya registrado
  Dado un subproyecto con 85 obras ya registradas en la fase 2026
  Cuando el gestor intenta asignar una cantidad planificada de 80
  Entonces el sistema bloquea el cambio emitiendo el mensaje MSG-FIJ-ERR-006
```
