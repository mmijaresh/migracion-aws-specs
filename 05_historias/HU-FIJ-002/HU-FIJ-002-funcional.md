---
id: HU-FIJ-002
title: "Especificación Funcional: Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad de Cambios"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-021
  - RN-FIJ-022
  - RN-FIJ-025
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-002 — Especificación Funcional: Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija) → Ciclo de Vida y Auditoría

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Administrar los estados del ciclo de vida del subproyecto (inactivación lógica, reactivación), bloquear la edición en estado inactivo y consultar una bitácora detallada de modificaciones con vista comparativa antes/después  
**Para** Proteger el historial de obras pasadas asociadas al subproyecto, evitar desalineaciones operativas por cambios en subproyectos cerrados y disponer de evidencia auditable sobre quién y cuándo modificó los parámetros del sistema.

---

## 2. Descripción del Requerimiento

### 2.1 Matriz de Acciones por Estado del Subproyecto

| Acción | Elemento Visual | Estado ACTIVO | Estado INACTIVO | Comportamiento Funcional |
| :--- | :--- | :---: | :---: | :--- |
| **Ver Log** | Botón Ojo | Habilitado | Habilitado | Despliega modal con la cronología de cambios y comparativa delta |
| **Editar** | Botón Lápiz | Habilitado | **Oculto / Bloqueado** | Despliega formulario de edición. En inactivo se oculta para proteger integridad |
| **Inactivar** | Botón Tacho / Inactivar | Habilitado | No Aplica | Solicita confirmación `MSG-CNF-022`. Al confirmar pasa a INACTIVO sin borrar datos |
| **Reactivar** | Botón Switch / Reactivar | No Aplica | Habilitado | Solicita confirmación. Al confirmar restablece a ACTIVO y rehabilita edición |

### 2.2 Modal de Trazabilidad y Auditoría ("Ver Log")

Presenta la cronología de cambios en orden descendente con los siguientes datos:

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| **Fecha y Hora** | Fecha/Hora UTC | Momento exacto en que se efectuó el cambio |
| **Usuario Responsable** | Texto | Login y nombre del usuario que realizó la operación |
| **Acción Realizada** | Badge | `CREACIÓN` / `MODIFICACIÓN` / `INACTIVACIÓN` / `REACTIVACIÓN` |
| **Campo Modificado** | Texto | Parámetro funcional alterado (ej: *SLA de Ejecución*, *Complejidad*) |
| **Valor Anterior** | Texto | Snapshot del valor antes del cambio |
| **Valor Nuevo** | Texto | Snapshot del valor posterior al cambio |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control de Acceso RBAC | Solo usuarios autenticados con rol Gestor Integratel o Administrador Fija |
| `RN-FIJ-021` | Normalización de Texto | Sanitización y limpieza de espacios en blanco en nombres de subproyecto |
| `RN-FIJ-022` | Inactivación Lógica | La baja es exclusivamente lógica para preservar obras históricas; edición bloqueada |
| `RN-FIJ-025` | Auditoría Delta Inmutable | Cada cambio de estado o parámetro registra un evento auditado antes/después |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-CNF-022` | Confirmación | "¿Está seguro de inactivar el suproyecto? Asegurese de validar la información!!" |
| `MSG-SUC-022` | Éxito | "Se inactivó el subproyecto exitosamente." |
| `MSG-FIJ-021` | Error | "El nombre del subproyecto contiene caracteres inválidos o espacios redundantes. Aplique un formato válido." |
| `MSG-FIJ-022` | Error | "No se puede editar un subproyecto en estado INACTIVO. Debe reactivarlo previamente para modificar sus parámetros." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor selecciona acción sobre subproyecto"]) --> CheckAction{"¿Qué acción realiza?"}
    
    CheckAction -- "Ver Log" --> OpenLogModal["Abre modal con historial de auditoría delta"]
    OpenLogModal --> ViewDelta["Visualiza fecha, usuario, campo, valor anterior y nuevo"]
    ViewDelta --> End(["🔴 Fin de consulta"])

    CheckAction -- "Inactivar" --> CheckStatusActivo{"¿Estado actual ACTIVO?"}
    CheckStatusActivo -- "No" --> ShowErrInactive["MSG-FIJ-022: Estado no permite inactivación"]
    CheckStatusActivo -- "Sí" --> ShowConfirm["Muestra confirmación MSG-CNF-022"]
    ShowConfirm --> ConfirmDecision{"¿Usuario confirma?"}
    ConfirmDecision -- "No" --> CancelAction["Cancela operación"]
    ConfirmDecision -- "Sí" --> SetInactive["Cambia estado a INACTIVO de forma lógica"]
    SetInactive --> AuditLog["Registra evento en bitácora delta (RN-FIJ-025)"]
    AuditLog --> ShowSuccess["MSG-SUC-022: Subproyecto inactivado exitosamente"]
    ShowSuccess --> End

    CheckAction -- "Reactivar" --> ConfirmReactivar{"¿Confirma reactivación?"}
    ConfirmReactivar -- "Sí" --> SetActive["Cambia estado a ACTIVO y rehabilita edición"]
    SetActive --> AuditLog
    ConfirmReactivar -- "No" --> CancelAction
    
    CancelAction --> End
    ShowErrInactive --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-002 @happy_path
Escenario: Inactivación lógica de un subproyecto Fija
  Dado un subproyecto Fija en estado "ACTIVO"
  Cuando el gestor selecciona la acción "Inactivar"
  Y confirma el diálogo con el mensaje MSG-CNF-022
  Entonces el estado del subproyecto cambia a "INACTIVO"
  Y el botón "Editar" queda oculto o deshabilitado
  Y el sistema registra el evento en la bitácora de auditoría delta (RN-FIJ-025)

@HU-FIJ-002 @negative
Escenario: Bloqueo de edición directa en estado inactivo
  Dado un subproyecto Fija en estado "INACTIVO"
  Cuando un usuario intenta invocar la edición del registro
  Entonces el sistema rechaza la operación con MSG-FIJ-022
  Y exige la reactivación previa del subproyecto

@HU-FIJ-002 @audit
Escenario: Consulta de bitácora delta en modal de log
  Dado un subproyecto que ha tenido modificaciones previas
  Cuando el gestor presiona el botón "Ver Log"
  Entonces se despliega el modal de trazabilidad con la lista cronológica
  Y cada fila muestra fecha, usuario, acción, campo modificado, valor anterior y valor nuevo
```
