---
id: HU-FIJ-007
title: "Especificación Funcional: Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable"
domain: fija
bounded_context: mantenimiento_proyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-030
  - RN-FIJ-031
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-007 — Especificación Funcional: Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Mantenimiento de Proyectos → Tab "PROYECTO"

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Administrar el catálogo maestro de proyectos de red fija mediante una grilla interactiva paginada a 15 filas, con herramientas de exportación multiformato y un formulario modal para registrar y editar proyectos asociando tipologías de central, rotulado de red, gerencias responsables y estado operativo  
**Para** Establecer la estructura organizativa y técnica de primer nivel que agrupa los subproyectos y gobierna las obras de telecomunicaciones a nivel nacional.

---

## 2. Descripción del Requerimiento

### 2.1 Bandeja Principal (DataTable)
- **Volumen y Paginación:** Paginación de **15 filas por página** sobre el catálogo maestro.
- **Herramientas de Exportación:** PDF, Excel (.xlsx), CSV, Copiar al portapapeles e Imprimir.
- **Buscador Reactivo:** Filtro dinámico en tiempo real sobre todas las columnas visibles.

### 2.2 Columnas de la Grilla

| # | Columna | Tipo UI | Descripción |
| :---: | :--- | :--- | :--- |
| 1 | **Proyecto** | Texto | Nombre oficial del proyecto padre |
| 2 | **Tipo Central** | Chips | Tipologías de central asociadas (`MDF`, `NODO`, `EBC`) |
| 3 | **Tipo Label** | Chips | Tipologías de rotulado topológico (`CENTRAL`, `TROBA`) |
| 4 | **Gerencia** | Chips | Gerencias institucionales asignadas |
| 5 | **Estado** | Badge | `ACTIVO` (verde) / `INACTIVO` (gris) |
| 6 | **Acciones** | Botones | **Editar** (Icono Lápiz) / **Ver Subproyectos por Fase** (Icono Lupa) |

### 2.3 Modal "NUEVO PROYECTO" / "EDITAR PROYECTO"

| Campo | Tipo Control | ¿Obligatorio? | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Input Text | Sí | Nombre del proyecto. Aplica `trim()` y control de unicidad (`RN-FIJ-030`). |
| **Tipo Central** | Selector Múltiple | Sí | Catálogo: `MDF`, `NODO`, `EBC` (`RN-FIJ-031`). |
| **Tipo Label** | Selector Múltiple | Sí | Catálogo: `CENTRAL`, `TROBA` (`RN-FIJ-031`). |
| **Gerencia** | Selector Múltiple | Sí | 10 gerencias de OO.PP. (Despliegue, PEX, Calidad Red, Tecnología, etc.). |
| **Estado** | Dropdown | Sí | `ACTIVO` o `INACTIVO`. |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios autenticados con rol Gestor Integratel o Administrador Fija |
| `RN-FIJ-030` | Normalización y Unicidad | Nombre no nulo, sin espacios redundantes, UTF-8 y único entre activos |
| `RN-FIJ-031` | Parametrización Infraestructura | Exige al menos 1 tipo de central, 1 tipo de label y 1 gerencia asignada |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-031` | Éxito | "Parámetros de proyecto guardados exitosamente: Tipos de Central, Tipos de Label y Gerencias asociadas actualizadas." |
| `MSG-FIJ-030` | Error | "El nombre del proyecto es obligatorio, debe ser único y contener caracteres válidos en codificación UTF-8." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Mantenimiento de Proyectos"]) --> ViewGrid["Visualiza grilla paginada a 15 filas con proyectos activos/inactivos"]
    ViewGrid --> ActionSelect{"¿Qué acción ejecuta?"}
    ActionSelect -- "Nuevo / Editar" --> OpenModal["Abre modal de configuración de proyecto"]
    ActionSelect -- "Ver Subproyectos" --> OpenSubproy["Redirige o abre visor de subproyectos (HU-FIJ-008)"]
    OpenModal --> FillData["Ingresa nombre, selecciona Centrales, Labels y Gerencias"]
    FillData --> ValidateRequired{"¿Completa Central, Label y Gerencia?"}
    ValidateRequired -- "No" --> ShowErrRequired["Bloquea guardado: RN-FIJ-031"]
    ValidateRequired -- "Sí" --> CheckUnicity{"¿Nombre es único?"}
    CheckUnicity -- "No" --> ShowErrDuplicate["MSG-FIJ-030: Nombre duplicado"]
    CheckUnicity -- "Sí" --> SaveProject["Guarda proyecto y emite MSG-FIJ-031"]
    SaveProject --> RefreshGrid["Actualiza grilla reactivamente"]
    RefreshGrid --> End(["🔴 Proyecto operativo en el sistema"])
    ShowErrRequired --> End
    ShowErrDuplicate --> End
    OpenSubproy --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-007 @smoke @happy_path
Escenario: Registro exitoso de nuevo proyecto con infraestructura completa
  Dado que el gestor accede a la bandeja de Proyectos Fija
  Cuando presiona "Nuevo Proyecto"
  Y completa el nombre "DESPLIEGUE FTTH REGIONES 2026"
  Y selecciona Tipo Central "MDF", Tipo Label "CENTRAL" y Gerencia "Despliegue y Modernización"
  Y guarda los cambios
  Entonces el sistema confirma con el mensaje MSG-FIJ-031 y el proyecto aparece en la grilla

@HU-FIJ-007 @validation @negative
Escenario: Rechazo de proyecto con nombre duplicado
  Dado que existe un proyecto activo llamado "PLANTA EXTERNA LIMA"
  Cuando el gestor intenta guardar un nuevo proyecto con ese mismo nombre
  Entonces el sistema cancela el guardado emitiendo la alerta MSG-FIJ-030 (RN-FIJ-030)
```
