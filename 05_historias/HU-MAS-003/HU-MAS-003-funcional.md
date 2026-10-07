---
id: HU-MAS-003
title: "Especificación Funcional: Ciclo de Vida Móvil, Soft Delete, Reactivación y Auditoría"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-003 -- Especificación Funcional: Ciclo de Vida Móvil, Soft Delete, Reactivación y Auditoría

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Mantenimiento → Subproyecto → Pestaña MÓVIL → Acciones por registro  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Inactivar lógicamente subproyectos móviles obsoletos, reactivarlos cuando sea necesario y consultar la traza histórica de cambios en el modal de log  
**Para** Prevenir eliminación física accidental, mantener la inmutabilidad de datos históricos y auditar en tiempo real quién modificó cada parámetro.

---

## 2. Descripción del Requerimiento

### 2.1 Principio de Inmutabilidad
Los subproyectos móviles están vinculados a obras históricas y órdenes de compra en ejecución. Está **estrictamente prohibido** el borrado físico (`DELETE`) en base de datos. El mecanismo de *soft delete* inhabilita el subproyecto para nuevas asignaciones preservando la integridad referencial histórica.

### 2.2 Matriz de Acciones por Estado

| Estado | Acción | Tipo de Control | Comportamiento |
| :--- | :--- | :--- | :--- |
| **ACTIVO** | **Ver Log** | Botón icono | Abre modal con cronología de movimientos delta del subproyecto |
| **ACTIVO** | **Editar** | Botón primario | Abre modal de configuración (Tabs 1, 2 y 3) en modo edición |
| **ACTIVO** | **Inactivar** | Botón de peligro | Abre confirmación `MSG-MAS-CNF-003`. Al confirmar, Estado → `INACTIVO` |
| **INACTIVO** | **Ver Log** | Botón icono | Abre modal de auditoría para consulta de trazabilidad |
| **INACTIVO** | **Reactivar** | Botón de éxito | Abre confirmación `MSG-MAS-CNF-004`. Al confirmar, Estado → `ACTIVO` |
| **INACTIVO** | **Editar** | Deshabilitado/Oculto | Bloqueado completamente. Requiere reactivación previa obligatoria |

### 2.3 Campos del Modal de Auditoría ("Ver Log")

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| **Fecha y Hora** | Timestamp ISO 8601 | Momento exacto del cambio: `DD/MM/YYYY HH:mm:ss` |
| **Usuario Responsable** | Texto (email/username) | Identificador del usuario autenticado que ejecutó la acción |
| **Acción Realizada** | Badge | CREACIÓN / EDICIÓN / INACTIVACIÓN / REACTIVACIÓN |
| **Campo Modificado** | Texto | Nombre del atributo que sufrió variación |
| **Valor Anterior** | Texto | Valor previo antes de la mutación |
| **Valor Nuevo** | Texto | Nuevo valor persistido |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición Funcional |
| :--- | :--- | :--- |
| `RN-GLO-001` | Inmutabilidad y Auditoría | DELETE físico prohibido; toda mutación genera registro delta |
| `RN-GLO-002` | Permisos RBAC | Solo `ROLE_ADMIN_DESPLIEGUE` puede inactivar o reactivar |
| `RN-GLO-006` | Consistencia Transaccional | Obras ya registradas continúan su flujo; no se permiten nuevos Itemplans sobre subproyecto inactivo |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Admin visualiza bandeja DataTable"]) --> IdentifyRecord["Identifica registro en columna Acciones"]
    IdentifyRecord --> CheckStatus{"Estado del registro"}
    CheckStatus -- "ACTIVO" --> ActiveActions["Botones: Ver Log / Editar / Inactivar"]
    CheckStatus -- "INACTIVO" --> InactiveActions["Botones: Ver Log / Reactivar (Editar deshabilitado)"]
    ActiveActions -- "Ver Log" --> OpenLog["Abre modal de auditoría delta"]
    ActiveActions -- "Editar" --> OpenEdit["Abre modal de configuración (HU-MAS-004 a 007)"]
    ActiveActions -- "Inactivar" --> ConfirmInact{"Confirmación MSG-MAS-CNF-003"}
    ConfirmInact -- "Sí" --> SetInactive["Estado = INACTIVO, registra evento en bitácora"]
    ConfirmInact -- "No" --> End(["🔴 Operación cancelada"])
    SetInactive --> End
    InactiveActions -- "Ver Log" --> OpenLog
    InactiveActions -- "Reactivar" --> ConfirmReact{"Confirmación MSG-MAS-CNF-004"}
    ConfirmReact -- "Sí" --> SetActive["Estado = ACTIVO, registra evento en bitácora"]
    ConfirmReact -- "No" --> End
    SetActive --> End
    OpenLog --> End
    OpenEdit --> End
```

---

## 5. Mensajería del Sistema

- `MSG-MAS-CNF-003`: "¿Está seguro de inactivar el subproyecto {nombre}? No estará disponible para nuevas obras."
- `MSG-MAS-CNF-004`: "¿Está seguro de reactivar el subproyecto {nombre}? Volverá a estar habilitado."
- `MSG-MAS-SUC-003`: "El subproyecto {nombre} ha sido inactivado exitosamente."
- `MSG-MAS-SUC-004`: "El subproyecto {nombre} ha sido reactivado exitosamente."
- `MSG-MAS-ERR-003`: "No se puede editar un subproyecto en estado INACTIVO. Debe reactivarlo previamente."

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-MAS-003 @happy_path
Escenario: Inactivación lógica de un subproyecto móvil activo
  Dado un subproyecto móvil en estado "ACTIVO" en la grilla
  Cuando el usuario presiona "Inactivar" y confirma en MSG-MAS-CNF-003
  Entonces el subproyecto pasa a estado "INACTIVO"
  Y el botón "Editar" queda deshabilitado hasta su reactivación
  Y se registra el evento en la bitácora delta de auditoría

@HU-MAS-003 @negative
Escenario: Bloqueo de edición sobre registro inactivo
  Dado un subproyecto en estado "INACTIVO"
  Cuando el usuario intenta invocar la edición
  Entonces el sistema rechaza la acción con el mensaje MSG-MAS-ERR-003
```
