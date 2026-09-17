---
id: HU-FIJ-001
title: "Especificación Funcional: Bandeja de Gestión de Subproyectos Fija"
domain: fija
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-001 — Especificación Funcional: Bandeja de Gestión de Subproyectos Fija

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Consultar, filtrar de forma relacional (Proyecto → Subproyecto) y exportar en múltiples formatos el catálogo maestro de subproyectos de red fija  
**Para** Disponer de una visión centralizada y descargable de todas las tipologías de subproyectos que gobiernan la ejecución de obras de red fija.

---

## 2. Descripción del Requerimiento

### 2.1 Filtros de Cabecera

| Campo | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **Proyecto** | Selector relacional (1:N) | No | Al seleccionar un proyecto, la grilla y el selector de Subproyecto se acotan a los elementos vinculados |
| **Subproyecto** | Input búsqueda parcial | No | Búsqueda insensible a mayúsculas/minúsculas (ej: `FTTH` localiza `FTTH LIMA SUR`) |
| **Buscador Global** | Campo reactivo | No | Filtra en tiempo real sobre todas las columnas visibles |
| **Paginador** | Selector de densidad | Sí | Opciones: `10`, `25`, `50`, `Todos`. Por defecto: `10` |

### 2.2 Barra de Exportación (5 formatos)

| Botón | Formato | Comportamiento |
| :--- | :--- | :--- |
| **PDF** | `.pdf` | Con membrete institucional y filtros aplicados |
| **Excel** | `.xlsx` | Columnas formateadas para procesamiento financiero/operativo |
| **CSV** | `.csv` | Delimitado por comas, UTF-8 |
| **Portapapeles** | Buffer | Copia la vista actual en memoria |
| **Imprimir** | Navegador | Vista optimizada para impresión física o PDF |

### 2.3 Columnas de la Grilla Principal

| # | Columna | Tipo | Descripción |
| :---: | :--- | :--- | :--- |
| 1 | Nro | Ordinal | Secuencial de fila |
| 2 | Proyecto | Texto | Proyecto padre |
| 3 | Subproyecto | Texto | Nombre formal del subproyecto |
| 4 | Tipo Planta | Badge | `PLANTA INTERNA` / `PLANTA EXTERNA` / `AMBOS` |
| 5 | Paquetizado | Badge | `PAQUETIZADO` / `NO PAQUETIZADO` |
| 6 | Tiempo | Texto | SLA: `30 days` / `60 days` / `90 days` / `180 days` |
| 7 | Capa | Texto | Catálogo de 11 capas de red |
| 8 | Gerencia | Texto | Gerencia de OO.PP. responsable |
| 9 | Promotor | Texto | Catálogo de 10 promotores |
| 10 | Supervisor | Texto | Supervisor TDP asignado |
| 11 | Jefe TDP | Texto | Jefatura TDP |
| 12 | Gerente | Texto | Gerente TDP asignado |
| 13 | Estado | Badge | `ACTIVO` (verde) / `INACTIVO` (gris) |
| 14 | Acción | Botonera contextual | Ver Log · Editar · Inactivar / Reactivar |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control de Acceso RBAC | Solo Gestor Integratel y Administrador de Red Fija |
| `RN-GLO-006` | Estándar de Exportaciones | PDF, XLSX y CSV con formato y límites institucionales |
| `RN-FIJ-021` | Normalización de Búsqueda | Sanitización y normalización de caracteres en filtros |
| `RN-FIJ-022` | Visualización de Estados | Grilla discrimina visualmente ACTIVO e INACTIVO |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Mantenimiento Subproyectos Fija"]) --> SelectFilters["Aplica filtros: Proyecto, Subproyecto, Buscador Global"]
    SelectFilters --> GridRender["Grilla se actualiza reactivamente con resultados"]
    GridRender --> CheckResults{"¿Hay resultados?"}
    CheckResults -- "No" --> ShowEmpty["MSG-FIJ-INF-001: Sin resultados"]
    CheckResults -- "Sí" --> RowActions["Opciones por fila: Ver Log / Editar / Inactivar o Reactivar"]
    GridRender --> ExportAction{"¿Exporta?"}
    ExportAction -- "PDF" --> ExportPDF["Genera .pdf con membrete institucional"]
    ExportAction -- "Excel" --> ExportXLS["Genera .xlsx formateado"]
    ExportAction -- "CSV" --> ExportCSV["Genera .csv UTF-8"]
    ExportAction -- "Falla" --> ShowExportError["MSG-FIJ-ERR-001"]
    RowActions --> End(["🔴 Acción completada"])
    ExportPDF --> End
    ExportXLS --> End
    ExportCSV --> End
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-001 @smoke @happy_path
Escenario: Consulta y filtrado dinámico en cascada
  Dado que el gestor accede a Mantenimiento de Subproyectos Fija
  Cuando selecciona Proyecto "Planta Externa" y filtra por subproyecto "FTTH"
  Entonces la grilla muestra solo los subproyectos del proyecto seleccionado que contienen "FTTH"
  Y habilita paginación y exportación

@HU-FIJ-001 @happy_path
Escenario: Exportación en formato Excel
  Dado que la grilla muestra subproyectos filtrados
  Cuando el gestor presiona "Exportar Excel"
  Entonces el sistema descarga un .xlsx con todas las columnas visibles en formato institucional (RN-GLO-006)

@HU-FIJ-001 @negative
Escenario: Sin resultados al filtrar
  Dado que el gestor ingresa un texto sin coincidencias en el buscador global
  Entonces la grilla muestra el mensaje MSG-FIJ-INF-001 y deshabilita los botones de exportación
```
