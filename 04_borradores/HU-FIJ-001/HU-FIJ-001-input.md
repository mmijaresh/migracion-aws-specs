---
id: HU-FIJ-001
title: Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-FIJ-021
  - RN-FIJ-022
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-001` ✅ **[Dato Entregado]**
- **Título de la Historia:** Bandeja de Gestión de Subproyectos, Filtros Relacionales y Exportación Multiformato ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Consultar, filtrar de manera relacional (Proyecto a Subproyecto) y exportar en múltiples formatos (PDF, Excel, CSV, Portapapeles, Impresión) el catálogo maestro de subproyectos de red fija con sus atributos de ingeniería, SLA, asignación organizativa y estado operativo ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Disponer de una visión centralizada y descargable de todas las tipologías de subproyectos que gobiernan la ejecución física, financiera y documental de las obras de red fija ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El catálogo maestro de subproyectos centraliza los parámetros de despliegue para todos los subprocesos de red fija. Los gestores requieren localizar subproyectos mediante filtros en cascada (Proyecto -> Subproyecto), ejecutar búsquedas rápidas por coincidencia de texto y generar reportes para comités de planificación y seguimiento.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario con sesión activa y permisos autorizados accede a la opción `Mantenimiento de Subproyectos` en el menú de gestión.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la bandeja, el usuario puede descargar reportes consolidados o seleccionar acciones por fila: consultar el historial de auditoría (`HU-FIJ-002`), abrir el configurador técnico (`HU-FIJ-003`, `HU-FIJ-004`, `HU-FIJ-005`, `HU-FIJ-006`) o alternar el estado operativo del subproyecto.
- **Premisa de Estado Operativo (✅ Entregado):**  
  La bandeja presenta todos los subproyectos registrados, diferenciando claramente aquellos en estado `ACTIVO` e `INACTIVO` mediante indicadores visuales.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros Principales de Cabecera

| Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Proyecto** | Dropdown / Selector relacional (1:N) | No | Lista desplegable con todos los proyectos disponibles. Al seleccionar un proyecto, la grilla y el filtro de subproyectos se acotan automáticamente a los elementos vinculados a dicho proyecto. | ✅ **[Dato Entregado]** |
| **Subproyecto** | Input de texto / Búsqueda asistida | No | Permite búsqueda por texto parcial, insensible a mayúsculas y minúsculas (ej: `"FTTH"` localiza `"FTTH LIMA SUR"`). | ✅ **[Dato Entregado]** |
| **Buscador Global** | Campo de búsqueda reactiva | No | Filtra en tiempo real sobre todas las columnas visibles de la tabla según el texto ingresado. | ✅ **[Dato Entregado]** |
| **Paginador** | Selector de densidad de visualización | **Sí** | Opciones: `10`, `25`, `50`, `Todos`. Por defecto inicializa en `10` elementos por página. | ✅ **[Dato Entregado]** |

### 3.2 Barra de Herramientas de Exportación

| Botón de Exportación | Formato de Salida | ¿Obligatorio? | Comportamiento Funcional | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Exportar PDF** | Documento `.pdf` | **Sí** | Genera un archivo PDF con membrete institucional, filtros aplicados y estructura tabular formateada. | ✅ **[Dato Entregado]** |
| **Exportar Excel** | Archivo `.xlsx` | **Sí** | Descarga una hoja de cálculo con columnas formateadas para procesamiento financiero y operativo. | ✅ **[Dato Entregado]** |
| **Exportar CSV** | Archivo `.csv` | **Sí** | Descarga archivo delimitado por comas con compatibilidad internacional de caracteres (UTF-8). | ✅ **[Dato Entregado]** |
| **Copiar al Portapapeles** | Buffer de texto | **Sí** | Copia la vista actual en memoria para pegado rápido en herramientas ofimáticas. | ✅ **[Dato Entregado]** |
| **Imprimir** | Diálogo de impresión del navegador | **Sí** | Despliega vista optimizada para salida física o guardado en PDF de navegador. | ✅ **[Dato Entregado]** |

### 3.3 Columnas de la Tabla Principal de Gestión

| Nro | Nombre de Columna | Tipo de Visualización | Descripción Funcional | Estado / Auditoría |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Nro** | Número ordinal | Secuencial de orden en la vista actual. | ✅ **[Dato Entregado]** |
| 2 | **Proyecto** | Texto | Nombre del Proyecto padre al que pertenece el subproyecto. | ✅ **[Dato Entregado]** |
| 3 | **Subproyecto** | Texto | Denominación formal del subproyecto. | ✅ **[Dato Entregado]** |
| 4 | **Tipo Planta** | Etiqueta (`PLANTA INTERNA`, `PLANTA EXTERNA`, `AMBOS`) | Tipología de infraestructura física donde aplica el subproyecto. | ✅ **[Dato Entregado]** |
| 5 | **Paquetizado** | Etiqueta (`PAQUETIZADO`, `NO PAQUETIZADO`) | Indica si el subproyecto gestiona órdenes de obra empaquetadas. | ✅ **[Dato Entregado]** |
| 6 | **Tiempo** | Texto con unidad (`30 days`, `60 days`, `90 days`, `180 days`) | Plazo de ejecución objetivo (SLA). | ✅ **[Dato Entregado]** |
| 7 | **Capa** | Texto (Catálogo de 11 Capas) | Segmento de red de telecomunicaciones asignado. | ✅ **[Dato Entregado]** |
| 8 | **Gerencia** | Texto | Gerencia de Operaciones responsable del proyecto. | ✅ **[Dato Entregado]** |
| 9 | **Promotor** | Texto (Catálogo de 10 Promotores) | Unidad de negocio o dirección promotora. | ✅ **[Dato Entregado]** |
| 10 | **Supervisor** | Texto | Supervisor TDP asignado al subproyecto. | ✅ **[Dato Entregado]** |
| 11 | **Jefe TDP** | Texto | Jefatura TDP responsable. | ✅ **[Dato Entregado]** |
| 12 | **Gerente** | Texto | Gerente TDP asignado. | ✅ **[Dato Entregado]** |
| 13 | **Estado** | Badge (`ACTIVO` / `INACTIVO`) | Distintivo visual: Verde para `ACTIVO`, Gris/Rojo para `INACTIVO`. | ✅ **[Dato Entregado]** |
| 14 | **Acción** | Botonera de acciones | Acciones contextuales: Ver Log, Editar, Inactivar / Reactivar. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo los roles autorizados (Gestor Integratel, Administrador de Red Fija) tienen acceso a la bandeja y opciones de descarga. | ✅ **[Dato Entregado]** |
| **`RN-GLO-006`** | **Estándar de Archivos y Exportaciones** | Los reportes generados en PDF, Excel (.xlsx) y CSV cumplen con los formatos y límites estandarizados. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-021`** | **Normalización, Sanitización y Validación de Texto** | Los criterios de búsqueda y filtros aplican normalización y sanitización de caracteres. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-022`** | **Inactivación Lógica y Bloqueo de Edición** | La bandeja visualiza y discrimina subproyectos en estado ACTIVO e INACTIVO. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Mensaje Informativo (Sin Resultados):** `MSG-FIJ-INF-001`  
  *Texto oficial:* `"No se encontraron subproyectos que coincidan con los criterios de búsqueda ingresados."`
- **Mensaje de Error (Falla en Exportación):** `MSG-FIJ-ERR-001`  
  *Texto oficial:* `"Ocurrió un inconveniente al generar el archivo de exportación. Intente nuevamente o refine los filtros seleccionados."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-001/assets/`
- **Descripción de Pantalla:** Vista principal tabular con filtros superiores en cascada, barra de exportadores, paginación y columna de acciones por fila.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si la exportación masiva con más de 5,000 registros requiere notificación por correo electrónico con enlace de descarga.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Bandeja de Mantenimiento de Subproyectos Fija y Filtros Avanzados

  @smoke @happy_path
  Escenario: Consulta y filtrado dinámico de subproyectos de Red Fija
    Dado que un gestor de Fija accede a la bandeja de Mantenimiento de Subproyectos
    Cuando selecciona el Proyecto "Planta Externa" y filtra por estado "ACTIVO"
    Entonces el sistema renderiza la grilla con los subproyectos coincidentes
    Y habilita las opciones de paginación y exportación de datos

  @happy_path
  Escenario: Exportación de resultados a formato Excel
    Dado que la bandeja muestra los subproyectos filtrados
    Cuando el gestor presiona el botón "Exportar Excel"
    Entonces el sistema genera un reporte .xlsx con la totalidad de columnas visibles
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 150 (`HU-FIJ-001`)
- **Jira / Requerimiento:** `REQ-FIJ-001 / HU-FIJ-001`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
