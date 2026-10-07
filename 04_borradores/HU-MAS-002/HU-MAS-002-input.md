---
id: HU-MAS-002
title: Bandeja DataTable Móvil, Paginación, Filtros y Exportación Multiformato en Más Despliegue
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-001
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `mas_despliegue` (Más Despliegue / Subproyectos Móvil)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, catálogos pendientes o definiciones abiertas.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-002` ✅ [Dato Entregado]
- **Título de la Historia:** Bandeja DataTable Móvil, Paginación, Filtros y Exportación Multiformato en Más Despliegue ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Pestaña "MÓVIL" ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Visualizar, filtrar, paginar y exportar el catálogo completo de subproyectos móviles de Más Despliegue en una grilla interactiva reactiva. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Garantizar la consulta rápida y gobernada de las configuraciones operativas, SLAs, responsables técnicos y estados de cada subproyecto móvil. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el dominio Más Despliegue, los subproyectos del tipo Móvil poseen características específicas de parametrización técnica y asignación de responsables distintas a Fija. Esta bandeja consolida la totalidad de subproyectos activos e inactivos de telefonía móvil e infraestructura celular.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma HubLean, accede al menú lateral `Mantenimiento -> Subproyecto` y selecciona la pestaña o tab `MÓVIL`.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la grilla, el usuario puede exportar la información a diferentes formatos, visualizar la auditoría de cambios ("Ver Log"), editar la configuración técnica de un subproyecto activo o ejecutar transiciones de ciclo de vida (Inactivar / Reactivar).
- **Premisa de Estado Operativo (✅ Entregado):**  
  La grilla debe cargar por defecto todos los subproyectos del tab Móvil ordenados por Proyecto y Subproyecto. Los usuarios sin perfil administrativo tendrán denegado el acceso a esta vista (HTTP 403 Forbidden).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles Superiores y Paginador de Grilla
| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Selector de Paginación** | Dropdown | **Sí** | Permite alternar la cantidad de filas por página entre `10`, `25`, `50` o `Todos` (all). | ✅ [Dato Entregado] |
| **Buscador General Reactivo** | Input de texto | No | Filtro reactivo tipo `LIKE %term%` sobre columnas `Proyecto` y `Subproyecto` en tiempo real. | ✅ [Dato Entregado] |
| **Herramienta Copiar** | Botón de Acción | No | Copia al portapapeles del sistema operativo el dataset visible formateado en TSV/texto plano. | ✅ [Dato Entregado] |
| **Herramienta Imprimir** | Botón de Acción | No | Despliega el diálogo nativo de impresión del navegador con vista limpia de la grilla sin elementos UI. | ✅ [Dato Entregado] |
| **Herramienta CSV** | Botón de Acción | No | Descarga directa del dataset filtrado en formato delimitado por comas `.csv` (codificación UTF-8 con BOM). | ✅ [Dato Entregado] |
| **Herramienta Excel (.xlsx)**| Botón de Acción | No | Genera y descarga archivo binario `.xlsx` con tipado de celdas, estilos de cabecera y metadatos. | ✅ [Dato Entregado] |
| **Herramienta PDF** | Botón de Acción | No | Genera documento `.pdf` en orientación horizontal (Landscape) con tabla ajustada y numeración de página. | ✅ [Dato Entregado] |

### 3.2 Columnas de la Grilla (DataTable Móvil)
| Columna en Grilla | Tipo de Dato / Componente | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Nro** | Entero / Ordinal | **Sí** | Número secuencial autoincremental de fila según la posición en la vista paginada actual. | ✅ [Dato Entregado] |
| **Proyecto** | Texto (String) | **Sí** | Nombre del macro-proyecto padre de Más Despliegue al cual pertenece el subproyecto. | ✅ [Dato Entregado] |
| **Subproyecto** | Texto (String) | **Sí** | Nombre oficial y único del subproyecto móvil. | ✅ [Dato Entregado] |
| **Tipo de Planta** | Texto / Badge | **Sí** | Clasificación técnica de la planta (ej. Móvil de energía, Móvil transmisión, etc.). | ⚠️ **[PENDIENTE DEFINICIÓN EXHAUSTIVA DE CATÁLOGO]** |
| **Paquetizado** | Texto / Badge | **Sí** | Indicador de modalidad: `PAQUETIZADO` o `NO PAQUETIZADO`. Opera por defecto como `NO PAQUETIZADO`. | ✅ [Dato Entregado] |
| **Tiempo** | Texto / SLA | **Sí** | Plazo límite de SLA de ejecución configurado: `30 days`, `60 days` o `90 days`. | ✅ [Dato Entregado] |
| **Gerencia** | Texto (String) | **Sí** | Gerencia institucional asignada a la gestión del subproyecto. | ⚠️ **[PENDIENTE DEFINICIÓN DE CATÁLOGO DE GERENCIAS MÓVIL]** |
| **Promotor** | Texto (String) | **Sí** | Área promotora solicitante (ej. Tecnología, B2B, Mayorista). | ⚠️ **[PENDIENTE DEFINICIÓN DE CATÁLOGO PROMOTORES MÓVIL]** |
| **Supervisor** | Texto (String) | No | Nombre y apellidos del supervisor de Integratel (TDP) asignado al subproyecto. | ✅ [Dato Entregado] |
| **Jefe TDP** | Texto (String) | No | Nombre y apellidos de la Jefatura responsable de Integratel (TDP). | ✅ [Dato Entregado] |
| **Gerente** | Texto (String) | No | Nombre y apellidos del Gerente responsable de Integratel (TDP). | ✅ [Dato Entregado] |
| **Estado** | Badge | **Sí** | Badge de estado operativo: `ACTIVO` (verde) o `INACTIVO` (gris/rojo). | ✅ [Dato Entregado] |
| **Acciones** | Grupo de Botones | **Sí** | Controles contextuales según el estado del registro (detallado en HU-MAS-003). | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** La lógica de mutación de estados (Soft delete / Reactivación), el detalle del modal de auditoría "Ver Log" (se especifica en `HU-MAS-003`) y la edición de campos en el modal (se especifica en `HU-MAS-004` a `HU-MAS-007`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transversal** | Todos los registros del DataTable deben contar con metadatos de auditoría del sistema. | ✅ [Validado] |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Acceso restringido exclusivamente a usuarios con rol administrativo (`ROLE_ADMIN_DESPLIEGUE`). | ✅ [Validado] |
| **`RN-MAS-001`** | **Integridad de Datos en Despliegue** | La grilla debe validar la coherencia entre el proyecto padre y sus subproyectos hijos móviles. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Información:**
  - `MSG-MAS-018`: *"No se encontraron subproyectos móviles que coincidan con el criterio de búsqueda ingresado."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-019`: *"Error al exportar los datos al formato seleccionado. Por favor, reintente en unos momentos."*
  - `MSG-MAS-020`: *"Acceso denegado: Su usuario no cuenta con privilegios administrativos para visualizar el tab Móvil."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja DataTable Subproyectos Móvil en Sistema Legacy
* **Archivo local:** [`assets/bandeja_subproyectos_movil.png`](assets/bandeja_subproyectos_movil.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Vista de grilla del módulo Mantenimiento Subproyecto con la pestaña "MÓVIL" activa, mostrando los 13 campos tabulares, selector de páginas, buscador general y botones de exportación (Copiar, Imprimir, CSV, Excel, PDF).
* **Comportamiento esperado en el nuevo sistema:** Mantener la distribución y capacidades analíticas bajo componentes modernos Angular 17+ con carga asíncrona optimizada.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Bandeja DataTable Móvil, Paginación y Exportación Multiformato

  @smoke @happy_path
  Escenario: Carga y visualización correcta del catálogo de subproyectos móviles
    Dado que un usuario administrativo accede al módulo "Mantenimiento Subproyecto"
    Cuando selecciona la pestaña "MÓVIL"
    Entonces el sistema renderiza la grilla con las 13 columnas operativas
    Y carga por defecto la paginación a 10 registros ordenados por Proyecto y Subproyecto

  @happy_path
  Escenario: Exportación exitosa del dataset filtrado a formato Excel
    Dado que el usuario aplica un filtro de texto en el buscador general por "5G"
    Cuando presiona el botón de acción "Excel (.xlsx)"
    Entonces el sistema genera y descarga un archivo .xlsx con las filas coincidentes y metadatos UTF-8
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#movil`
- **Jira / Ticket Origen:** `MAS-REQ-002`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
