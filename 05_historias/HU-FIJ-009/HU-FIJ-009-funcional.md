---
id: HU-FIJ-009
title: "Especificación Funcional: Matriz y Parametrización de Actividades Operativas por Subproyecto"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-028
  - RN-FIJ-032
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-009 — Especificación Funcional: Matriz de Actividades por Subproyecto

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Mantenimiento de Proyectos → Tab "ACTIVIDAD POR SUBPROYECTO"

---

## 1. Declaración de la Historia

**Como** Gestor de Ingeniería / Administrador de Red Fija  
**Quiero** Consultar, filtrar y vincular actividades técnicas operativas estandarizadas a cada subproyecto mediante un catálogo seleccionable y una grilla interactiva paginada con capacidad de edición  
**Para** Gobernar de forma granular qué tareas técnicas y operativas de campo están autorizadas para ejecutarse y liquidarse en cada tipología de subproyecto.

---

## 2. Descripción del Requerimiento

### 2.1 Cabecera y Filtros
- **Selector de Subproyecto:** Permite filtrar las actividades asociadas a un subproyecto determinado.
- **Botón "NUEVA ACTIVIDAD":** Abre el modal de vinculación para el subproyecto activo.

### 2.2 Grilla DataTable (Paginación: 15 filas)

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| **Sub Proyecto** | Texto | Nombre descriptivo del subproyecto |
| **Actividad** | Texto | Nombre de la actividad técnica |
| **Acción** | Botonera | Botón Editar (Lápiz) para reasignar o modificar |

### 2.3 Catálogo de Actividades Técnicas Estandarizadas
1. `Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m`
2. `Desmontaje de Rack Newton`
3. `Desmontaje de Gabinete Cerrado`
4. `Retiro de Jumper Óptico x SITE`
5. `APAGADO DE EQUIPOS`
6. `TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS)`

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios de ingeniería o administración pueden gestionar actividades |
| `RN-FIJ-028` | Esquema de Baremos | Las actividades autorizadas rigen la cubicación y pago de contratistas |
| `RN-FIJ-032` | Relación M:N Sin Duplicidad | Se prohíbe asociar más de una vez la misma actividad a un mismo subproyecto |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-032` | Éxito | "Actividad técnica asignada/actualizada correctamente para el subproyecto {subproyecto}." |
| `MSG-FIJ-ERR-009` | Error | "La actividad técnica seleccionada ya se encuentra asociada a este subproyecto." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Actividad por Subproyecto"]) --> SelectSub["Selecciona subproyecto en filtro de cabecera"]
    SelectSub --> ViewTable["Grilla muestra actividades técnicas asociadas al subproyecto"]
    ViewTable --> ClickNew["Presiona botón 'NUEVA ACTIVIDAD'"]
    ClickNew --> OpenForm["Despliega formulario con catálogo de actividades"]
    OpenForm --> PickActivity["Selecciona actividad técnica del catálogo"]
    PickActivity --> CheckExists{"¿Actividad ya vinculada al subproyecto?"}
    CheckExists -- "Sí" --> ShowDupError["Rechaza con MSG-FIJ-ERR-009: Duplicidad (RN-FIJ-032)"]
    CheckExists -- "No" --> SaveRelation["Persiste relación y emite MSG-FIJ-032"]
    SaveRelation --> End(["🔴 Actividad vinculada y disponible para obras"])
    ShowDupError --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-009 @smoke @happy_path
Escenario: Vinculación exitosa de actividad técnica a un subproyecto
  Dado que el gestor selecciona el subproyecto "ADECUACIONES MIGRACION URA SALAVERRY"
  Cuando presiona "NUEVA ACTIVIDAD" y elige "Desmontaje de Rack Newton"
  Y guarda los cambios
  Entonces el sistema vincula la actividad emitiendo MSG-FIJ-032 (RN-FIJ-032)
  Y la grilla muestra la nueva relación en la tabla paginada a 15 filas

@HU-FIJ-009 @negative
Escenario: Rechazo de vinculación por actividad duplicada
  Dado que la actividad "APAGADO DE EQUIPOS" ya está asignada al subproyecto
  Cuando el gestor intenta vincularla nuevamente
  Entonces el sistema bloquea el guardado emitiendo la alerta de duplicidad MSG-FIJ-ERR-009
```
