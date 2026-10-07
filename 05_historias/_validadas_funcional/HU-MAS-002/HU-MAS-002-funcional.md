---
id: HU-MAS-002
title: "Especificación Funcional: Bandeja DataTable Móvil, Paginación, Filtros y Exportación Multiformato"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-002 -- Especificación Funcional: Bandeja DataTable Móvil, Paginación, Filtros y Exportación

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Mantenimiento → Subproyecto → Pestaña MÓVIL  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Visualizar, filtrar, paginar y exportar el catálogo completo de subproyectos móviles en una grilla interactiva reactiva  
**Para** Garantizar la consulta rápida y gobernada de configuraciones operativas, SLAs, responsables técnicos y estados

---

## 2. Descripción del Requerimiento

### 2.1 Contexto operativo
Esta bandeja consolida la totalidad de subproyectos activos e inactivos de telefonía móvil e infraestructura celular de Más Despliegue. El acceso es exclusivo para perfiles administrativos.

### 2.2 Controles superiores de la grilla

| Control | Tipo | Comportamiento |
| :--- | :--- | :--- |
| **Selector de Paginación** | Dropdown | Alterna filas por página: 10, 25, 50 o Todos |
| **Buscador Reactivo** | Input de texto | Filtro LIKE `%term%` sobre Proyecto y Subproyecto en tiempo real |
| **Copiar** | Botón de acción | Copia el dataset visible al portapapeles en TSV |
| **Imprimir** | Botón de acción | Diálogo nativo del navegador con vista limpia |
| **CSV** | Botón de acción | Descarga del dataset filtrado en `.csv` UTF-8 con BOM |
| **Excel (.xlsx)** | Botón de acción | Genera `.xlsx` con estilos de cabecera y metadatos |
| **PDF** | Botón de acción | Genera `.pdf` en orientación landscape con numeración |

### 2.3 Columnas de la grilla DataTable Móvil

| # | Columna | Tipo | Obligatorio | Comportamiento |
| :--- | :--- | :--- | :---: | :--- |
| 1 | **Nro** | Ordinal | Sí | Número secuencial de fila por página |
| 2 | **Proyecto** | Texto | Sí | Nombre del macro-proyecto padre |
| 3 | **Subproyecto** | Texto | Sí | Nombre oficial del subproyecto móvil |
| 4 | **Tipo de Planta** | Badge | Sí | Clasificación técnica de la planta |
| 5 | **Paquetizado** | Badge | Sí | PAQUETIZADO / NO PAQUETIZADO (defecto: NO) |
| 6 | **Tiempo** | SLA | Sí | Plazo SLA: 30, 60 o 90 días |
| 7 | **Gerencia** | Texto | Sí | Gerencia institucional asignada |
| 8 | **Promotor** | Texto | Sí | Área promotora solicitante |
| 9 | **Supervisor** | Texto | No | Supervisor Integratel TDP |
| 10 | **Jefe TDP** | Texto | No | Jefatura responsable Integratel |
| 11 | **Gerente** | Texto | No | Gerente responsable de Integratel |
| 12 | **Estado** | Badge | Sí | ACTIVO (verde) / INACTIVO (gris) |
| 13 | **Acciones** | Botones | Sí | Contextuales por estado (→ HU-MAS-003) |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transversal | Todos los registros cuentan con metadatos de auditoría del sistema |
| `RN-GLO-002` | Control RBAC | Acceso solo para `ROLE_ADMIN_DESPLIEGUE`. Sin dicho perfil: HTTP 403 |
| `RN-MAS-001` | Integridad de Datos | Solo se listan subproyectos del dominio Más Despliegue |

---

## 4. Flujo Operativo

```mermaid
flowchart LR
    Start(["🟢 Usuario Admin accede al sistema"]) --> Nav["Navega a Mantenimiento → Subproyecto"]
    Nav --> Tab["Selecciona pestaña MÓVIL"]
    Tab --> Load["Sistema carga grilla con 13 columnas, paginación 10 por defecto"]
    Load --> Search{"¿Aplica filtros?"}
    Search -- "Sí" --> Filter["Filtra por texto reactivo en Proyecto/Subproyecto"]
    Search -- "No" --> Grid["Visualiza catálogo completo ordenado"]
    Filter --> Grid
    Grid --> Export{"¿Necesita exportar?"}
    Export -- "CSV" --> CSV["Descarga archivo .csv UTF-8 BOM"]
    Export -- "Excel" --> XLS["Descarga archivo .xlsx con metadatos"]
    Export -- "PDF" --> PDF["Genera PDF landscape con numeración"]
    Export -- "No" --> Actions["Accede a acciones por registro (→ HU-MAS-003)"]
    CSV --> End(["🔴 Fin"])
    XLS --> End
    PDF --> End
    Actions --> End
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-MAS-002 @smoke @happy_path
Escenario: Carga correcta del catálogo de subproyectos móviles
  Dado que un usuario administrativo accede al módulo "Mantenimiento Subproyecto"
  Cuando selecciona la pestaña "MÓVIL"
  Entonces el sistema renderiza la grilla con las 13 columnas operativas
  Y carga por defecto 10 registros ordenados por Proyecto y Subproyecto

@HU-MAS-002 @export
Escenario: Exportación a Excel del dataset filtrado
  Dado que el usuario aplica filtro "5G" en el buscador general
  Cuando presiona "Excel (.xlsx)"
  Entonces descarga el archivo .xlsx con las filas coincidentes y metadatos UTF-8

@HU-MAS-002 @security
Escenario: Acceso denegado a usuario sin perfil administrativo
  Dado un usuario sin rol ROLE_ADMIN_DESPLIEGUE
  Cuando intenta acceder al tab Móvil
  Entonces el sistema retorna HTTP 403 con el mensaje MSG-MAS-020
```

---

## 6. Mensajería del Sistema

- `MSG-MAS-018`: "No se encontraron subproyectos móviles que coincidan con el criterio de búsqueda."
- `MSG-MAS-019`: "Error al exportar los datos al formato seleccionado. Por favor reintente."
- `MSG-MAS-020`: "Acceso denegado: Su usuario no cuenta con privilegios administrativos para visualizar el tab Móvil."
