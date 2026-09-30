---
id: "HU-FIJ-072"
title: "HU - Consulta Dinámica de Perfiles y Árbol de Permisos"
epic: "HL-134"
domain: "fija"
bounded_context: "hublean"
parent_flow: "02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md"
parent_draft: null
child_drafts: []
sibling_stories: []
shared_dependencies:
  - "usuarios"
  - "auth_jwt"
prerequisites:
  - "Usuario autenticado con rol y permisos en HubLean"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-011"
status: "Draft"
priority: "High"
---

# Historia de Usuario: Consulta Dinámica de Perfiles y Árbol de Permisos

## 1. Declaración Funcional (INVEST)
**Como** Gestor de Operaciones / Usuario Autorizado de HubLean,  
**Quiero** acceder a la capacidad de consulta dinámica de perfiles y árbol de permisos (`HU-FIJ-072`),  
**Para** garantizar el control operacional, la trazabilidad transaccional y la validación de reglas de negocio en la plataforma Fija / HubLean.

---

## 2. Contexto Operativo y Flujo de Trabajo
* **Sistema Orquestador:** PlanObra 2.0 / HubLean  
* **Flujo Origen:** [`02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md`](../../02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md)  
* **Paso Previo:** Usuario autenticado en el sistema con permisos activos.  
* **Paso Posterior:** Registro auditado en base de datos `db_fija` y actualización de grilla UI.

---

## 3. Matriz Estructurada de Componentes UI y Campos

| Componente UI / Campo | Tipo de Control | Obligatoriedad | Descripción y Regla de Negocio |
| :--- | :--- | :---: | :--- |
| `cmbSistema` | Desplegable Select2 | Mandatorio | Selección de plataforma (`1 = FIJA` / `2 = +DESPLIEGUE`). |
| Grilla de Consulta | DataTables Responsivo | Lectura | Despliega registros filtrados por entidad y permisos RBAC. |
| Acciones de Control | Botones UI Controls | Opcional | Ejecuta operaciones transaccionales o apertura de modales. |

---

## 4. Reglas de Negocio Aplicables
* `RN-GLO-001`: Control de Acceso y Autorización RBAC.
* `RN-GLO-002`: Autenticación Mandatoria por Token JWT.
* `RN-FIJ-011`: Selección de Plataforma Objetivo Fija / +Despliegue.

---

## 5. Mensajería Oficial del Sistema
* `MSG-FIJ-001`: *"Operación ejecutada exitosamente en el módulo HubLean."*
* `MSG-FIJ-002`: *"Error de validación: Verifique los campos requeridos."*

---

## 6. Referencias Visuales y Auditoría de Brechas
* ✅ `[Dato Entregado]`: Especificación de flujo homologada 1:1 en `02_contexto/flujos/fija/hublean/administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md`.

---

## 7. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@smoke @happy_path
Escenario: Acceso exitoso a la consola de Consulta Dinámica de Perfiles y Árbol de Permisos
  Dado que el usuario autenticado cuenta con los permisos requeridos
  Cuando ingresa a la consola de consulta dinámica de perfiles y árbol de permisos
  Entonces el sistema despliega la interfaz funcional con la grilla de datos y controles activos

@validation
Escenario: Validación de selección de plataforma requerida
  Dado que el usuario intenta filtrar datos sin seleccionar la plataforma objetivo
  Cuando presiona el botón de búsqueda en la consola
  Entonces el sistema solicita mandatoriamente seleccionar el sistema Fija o +Despliegue

@negative
Escenario: Intento de acceso sin permisos suficientes
  Dado que un usuario sin rol autorizado intenta acceder a la funcionalidad
  Cuando invoca la ruta de consulta dinámica de perfiles y árbol de permisos
  Entonces el sistema deniega el acceso y registra el evento de auditoría
```
