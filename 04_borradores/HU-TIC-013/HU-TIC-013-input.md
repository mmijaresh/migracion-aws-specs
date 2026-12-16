---
id: HU-TIC-013
title: Mantenimiento de Catálogos Base: Naturalezas (Tipos), Prioridades y Departamentos
epic: HL-TIC-004
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-002
  - RN-TIC-003
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-12-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información verificada a partir del levantamiento, capturas reales de operación y glosario del dominio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada sin precisar o inconsistencias funcionales que el analista debe confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-013`  
  *(✅ Identificado en la matriz del dominio `02_contexto/matrices/matriz_ticketera.csv` bajo la épica `HL-TIC-004`).*
- **Título de la Historia:** Mantenimiento de Catálogos Base: Naturalezas (Tipos), Prioridades y Departamentos  
  *(✅ Definido según catálogo oficial del dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas del módulo Gestión).*
- **Módulo Funcional:** Gestión — Administración de Catálogos Base (`Tipos`, `Prioridades` y `Departamentos`)  
  *(✅ Identificado en el menú lateral y cabeceras de pantalla).*
- **Rol de Usuario (Como):** Administrador Funcional de Soporte  
  *(✅ Validado según matriz del dominio y flujo del proceso).*
- **Acción / Necesidad (Quiero):** Consultar, filtrar (incluyendo registros eliminados), crear, editar, dar de baja lógica y restaurar los catálogos maestros de Naturalezas (Tipos de Ticket), Prioridades y Departamentos de atención  
  *(✅ Elicitado desde pantallas reales del sistema actual y reglas del dominio).*
- **Valor / Beneficio (Para):** Mantener gobernados los valores base de tipificación, criticidad y área responsable utilizados al registrar y filtrar tickets, garantizando la disponibilidad de los valores iniciales obligatorios y preservando la integridad histórica mediante baja lógica  
  *(✅ Alineado al objetivo macro de `HL-TIC-004`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Todo ticket registrado en la plataforma requiere clasificarse por su Naturaleza o Tipo (por ejemplo, `INCIDENCIA` o `REQUERIMIENTO`), contar con un nivel de Prioridad (`MUY ALTA`, `ALTA`, `MEDIA`, `BAJA`, `MUY BAJA`) y estar asociado a un Departamento de atención (por ejemplo, `Sistemas`). Actualmente, el Administrador Funcional de Soporte administra estos tres catálogos independientes desde opciones dedicadas bajo el menú **Gestión** (`Tipos`, `Prioridades` y `Departamentos`), permitiendo consultar listados paginados, filtrar registros dados de baja lógica, crear nuevos elementos, editarlos y revertir bajas lógicas sin perder la referencia en tickets históricos.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador Funcional de Soporte inicia sesión con permisos de administración de catálogos (`HU-USR-001`) y navega desde el menú lateral **Gestión** hacia **Tipos**, **Prioridades** o **Departamentos**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez creados, editados, dados de baja lógica o restaurados los registros de cualquiera de los tres catálogos base, los valores vigentes se reflejan automáticamente en los selectores y valores iniciales del formulario de creación/edición de tickets (`HU-TIC-002`) y en los filtros de la bandeja principal (`HU-TIC-001`).
- **Premisa de Estado Operativo:**  
  Los valores base indispensables para la inicialización automática de nuevos tickets (naturalezas `INCIDENCIA` y `REQUERIMIENTO`, prioridad inicial `MEDIA` y departamento base `Sistemas`) deben permanecer activos para no afectar la apertura de tickets. Toda eliminación opera mediante baja lógica reversible.
- **Flujo de Proceso Oficial:**  
  [Mantenimiento de Catálogos Base (Naturalezas, Prioridades y Departamentos)](../../02_contexto/flujos/ticketera/mantenimiento_catalogos_base.md)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla de Tipos (Naturalezas)** | Tabla paginada | No | Muestra las columnas `Id` y `Nombre` (ej. `1 - INCIDENCIA`, `2 - REQUERIMIENTO`), casilla de selección por fila y en cabecera, acción `Editar` por fila, selector de registros `por página` (`10`) y botón de cabecera `Crear Tipos`. | ⚠️ Confirmar si se requiere buscador de texto en la grilla y qué acciones masivas habilita la casilla de selección. |
| **Grilla de Prioridades** | Tabla paginada | No | Muestra las columnas `Id` y `Nombre` (ej. `1 - MUY ALTA` hasta `5 - MUY BAJA`), casilla de selección por fila y en cabecera, acción `Editar` por fila, selector de registros `por página` (`10`) y botón de cabecera `Crear Prioridades`. | ⚠️ Confirmar si se requiere buscador de texto y si el orden de visualización en los selectores de tickets respeta el orden numérico o uno configurable. |
| **Grilla de Departamentos** | Tabla paginada | No | Muestra las columnas `Id`, `Nombre` y `Descripción` (ej. `1 - sistemas - Sistemas`), casilla de selección por fila y en cabecera, acción `Editar` por fila, selector de registros `por página` (`10`) y botón de cabecera `Crear Departamentos`. | ⚠️ Confirmar si se requiere buscador de texto por `Nombre` o `Descripción` y qué acciones masivas habilita la casilla de selección. |
| **Filtro de Registros (Icono Embudo)** | Panel de filtro | No | Disponible en la esquina superior derecha de las tres grillas con indicador numérico de filtros activos; permite alternar la visualización de registros activos y registros con baja lógica para consulta o restauración. | ✅ Dato entregado. |
| **Nombre (Tipos / Prioridades / Departamentos)** | Caja de texto | **Sí** | Campo principal de identificación visible en los formularios de creación y edición de los tres catálogos y en los selectores de tickets. | ⚠️ Precisar longitud máxima de caracteres y confirmar si se debe validar unicidad de nombre dentro de cada catálogo. |
| **Descripción (Departamentos)** | Caja / Área de texto | No | Campo presente en el catálogo de **Departamentos** para detallar el nombre legible o alcance del área organizacional. | ⚠️ Confirmar si en la migración el campo `Descripción` de Departamentos será opcional u obligatorio y su longitud máxima; confirmar también si `Tipos` y `Prioridades` requieren campo `Descripción` en formulario. |
| **Estado (Activo / Inactivo)** | Selector / Interruptor | No | Determina si el registro se encuentra habilitado para su selección en nuevos tickets. | ⚠️ Confirmar si el control de estado se expone explícitamente en el formulario de creación/edición de los tres catálogos o solo mediante baja lógica. |
| **Botones de Formulario (`Crear`, `Crear y crear otro`, `Guardar cambios`, `Cancelar`)** | Botones de acción | **Sí** | En creación: `Crear` guarda y regresa al listado; `Crear y crear otro` guarda, notifica y limpia el formulario para un nuevo registro; `Cancelar` descarta cambios. En edición: `Guardar cambios` actualiza y regresa al listado. | ✅ Dato entregado. |
| **Acción `Borrar` y `Restaurar` (Baja Lógica)** | Botón de acción y modal | No | Permite dar de baja lógica un registro desde la vista de edición (mediante modal de confirmación) y restaurarlo posteriormente desde el filtro de registros eliminados. | ⚠️ Confirmar si debe mostrarse el botón `Borrar` directamente en cada fila de las grillas y si se bloquea la baja lógica de los valores base (`INCIDENCIA`, `REQUERIMIENTO`, `MEDIA`, departamento base). |

> 🚫 **Fuera de Alcance para esta HU:** El mantenimiento de Paneles, Módulos y Submódulos (`HU-TIC-011`), el mantenimiento de Políticas de SLA y Estados de Ticket (`HU-TIC-012`), la administración de usuarios y permisos RBAC (`usuarios`), y los catálogos históricos congelados del antiguo Incident Board (`HL-TIC-005`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-002`** | **Valores Iniciales de Apertura de Ticket** | Al registrarse un nuevo ticket, el sistema inicializa automáticamente la prioridad `MEDIA` y el departamento base (`sistemas` / *Sistemas*) desde estos catálogos. | ⚠️ Confirmar cómo se identifica el departamento base cuando existan múltiples departamentos activos y qué ocurre si un administrador intenta desactivar o dar de baja la prioridad `MEDIA` o el departamento base. |
| **`RN-TIC-003`** | **Restricción de Naturaleza de Ticket según Permiso del Creador** | El catálogo `Tipos` alimenta el selector de Naturaleza del ticket (`INCIDENCIA` / `REQUERIMIENTO`), restringiendo la selección exclusivamente a `INCIDENCIA` cuando el usuario creador no posee permiso para crear requerimientos. | ⚠️ Confirmar si la creación de nuevas naturalezas distintas a `INCIDENCIA` y `REQUERIMIENTO` requiere permisos específicos adicionales o si estos dos registros son inmutables. |
| **`RN-GLO-001`** | **Trazabilidad e Integridad Histórica (Baja Lógica)** | La eliminación en `Tipos`, `Prioridades` y `Departamentos` se ejecuta mediante baja lógica para preservar la integridad referencial de los tickets activos e históricos que ya los referencian. | ⚠️ Confirmar si la restauración de un registro dado de baja lógica requiere confirmación modal previa. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | El acceso a las pantallas de `Tipos`, `Prioridades` y `Departamentos` y la ejecución de operaciones de mantenimiento exigen sesión autenticada y permiso vigente de Administrador Funcional de Soporte. | ⚠️ Confirmar los roles exactos autorizados además del Administrador Funcional de Soporte, si existieran. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir código oficial `MSG-TIC-XXX` para creación, actualización, baja lógica y restauración completada de Tipos, Prioridades y Departamentos.
- **Mensaje de Confirmación (Modal):**  
  - *Texto observado en el módulo Gestión (Modal Borrar):* *"¿Está segura/o de hacer esto?"*  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Asignar código oficial `MSG-TIC-XXX` y confirmar si se requiere advertencia diferenciada cuando el registro está siendo usado por tickets activos.
- **Mensajes de Error y Bloqueo:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir códigos `MSG-TIC-XXX` para: guardado sin `Nombre` obligatorio, nombre duplicado en el catálogo, intento de baja lógica de valores base protegidos (`INCIDENCIA`, `REQUERIMIENTO`, `MEDIA`, departamento base), o acceso sin permisos.
- ⚠️ **Mensajes sugeridos faltantes:**  
  - `MSG-TIC-017` (sugerido): *"El registro del catálogo ha sido guardado correctamente."*  
  - `MSG-TIC-018` (sugerido): *"No es posible dar de baja este valor porque es requerido por la configuración base de apertura de tickets."*  
  - `MSG-TIC-019` (sugerido): *"El registro ha sido restaurado correctamente."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Listado de Tipos / Naturalezas (As-Is)
* **Archivo local:** [`assets/soporte_gestion_tipos_listado_ticketera.png`](assets/soporte_gestion_tipos_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Tipos > Listado` bajo el menú `Gestión`, con botón `Crear Tipos`, icono de filtro con contador, columnas `Id` y `Nombre` (`1 - INCIDENCIA`, `2 - REQUERIMIENTO`), casillas de selección, acción `Editar` por fila y selector de paginación (`10` por página).
* **Comportamiento esperado en el nuevo sistema:** Mantener la bandeja paginada con filtro de registros eliminados, acciones por fila y formulario de creación/edición.

### Referencia Visual 02: Listado de Prioridades (As-Is)
* **Archivo local:** [`assets/soporte_gestion_prioridades_listado_ticketera.png`](assets/soporte_gestion_prioridades_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Prioridades > Listado` bajo el menú `Gestión`, con botón `Crear Prioridades`, icono de filtro con contador, columnas `Id` y `Nombre` (`1 - MUY ALTA`, `2 - ALTA`, `3 - MEDIA`, `4 - BAJA`, `5 - MUY BAJA`), casillas de selección, acción `Editar` por fila y selector de paginación (`10` por página).
* **Comportamiento esperado en el nuevo sistema:** Mantener la bandeja paginada con filtro de registros eliminados, acciones por fila y preservación de la prioridad inicial `MEDIA`.

### Referencia Visual 03: Listado de Departamentos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_departamentos_listado_ticketera.png`](assets/soporte_gestion_departamentos_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Departamentos > Listado` bajo el menú `Gestión`, con botón `Crear Departamentos`, icono de filtro con contador, columnas `Id`, `Nombre` y `Descripción` (`1 - sistemas - Sistemas`), casillas de selección, acción `Editar` por fila y selector de paginación (`10` por página).
* **Comportamiento esperado en el nuevo sistema:** Mantener la bandeja paginada con filtro de registros eliminados, acciones por fila y soporte para los campos `Nombre` y `Descripción`.

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/panel/management/types`, `/panel/management/priorities`, `/panel/management/departments`  
- **Jira / Ticket Origen:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [Mantenimiento de Catálogos Base](../../02_contexto/flujos/ticketera/mantenimiento_catalogos_base.md)  
- **Matriz del Dominio:** [Matriz Ticketera](../../02_contexto/matrices/matriz_ticketera.csv)  
- **Glosario y Reglas Oficiales:** [Glosario Ticketera](../../01_glosario/dominios/ticketera.md) y [Reglas de Negocio Ticketera](../../01_glosario/reglas_negocio/ticketera.md)
