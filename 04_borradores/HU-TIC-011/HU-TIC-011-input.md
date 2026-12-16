---
id: HU-TIC-011
title: Mantenimiento Jerárquico de Paneles, Módulos y Submódulos con Asociación de SLA y Exportación
epic: HL-TIC-004
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-012
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-001
  - RN-TIC-004
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-12-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información verificada a partir del levantamiento, capturas As-Is y glosario del dominio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o inconsistencias funcionales que el analista debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-011`  
  *(✅ Identificado en la matriz del dominio `02_contexto/matrices/matriz_ticketera.csv` bajo la épica `HL-TIC-004`).*
- **Título de la Historia:** Mantenimiento Jerárquico de Paneles, Módulos y Submódulos con Asociación de SLA y Exportación  
  *(✅ Definido según catálogo oficial del dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas del módulo Gestión).*
- **Módulo Funcional:** Gestión — Administración de Catálogos Maestros (`Paneles`, `Modulos` y `Sub Modulos`)  
  *(✅ Identificado en el menú lateral y cabeceras de pantalla).*
- **Rol de Usuario (Como):** Administrador Funcional de Soporte  
  *(✅ Validado según matriz del dominio y flujo del proceso).*
- **Acción / Necesidad (Quiero):** Consultar, crear, editar, dar de baja lógica, restaurar y exportar de forma jerárquica los catálogos de Paneles (Nivel 1), Módulos (Nivel 2) y Submódulos (Nivel 3) asociando obligatoriamente a cada submódulo su Política de SLA correspondiente  
  *(✅ Elicitado desde pantallas As-Is y reglas del dominio).*
- **Valor / Beneficio (Para):** Mantener gobernada y actualizada la taxonomía de clasificación de tickets en cascada (*Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*), garantizar que cada submódulo cuente con su acuerdo de nivel de servicio (SLA) para la atención oportuna de incidencias/requerimientos y preservar la integridad de los tickets históricos mediante baja lógica  
  *(✅ Alineado al objetivo macro de `HL-TIC-004`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Todos los tickets del sistema requieren clasificarse en tres niveles jerárquicos obligatorios (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`) y contar con una Política de SLA asociada. Actualmente, el Administrador Funcional de Soporte administra estos tres catálogos desde pantallas separadas bajo el menú **Gestión** (`Paneles`, `Modulos` y `Sub Modulos`). En la versión actual, al editar un Submódulo el campo `Panel` no se precarga automáticamente y el campo `Modulo` muestra un identificador numérico en lugar del nombre, lo cual debe corregirse en la migración para asegurar una experiencia clara y sin errores.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador Funcional de Soporte inicia sesión con permisos de administración de catálogos (`HU-USR-001`), asegura que existan Políticas de SLA configuradas en el catálogo de SLA (`HU-TIC-012`) cuando vaya a gestionar Submódulos, y accede desde el menú lateral **Gestión** a **Paneles**, **Modulos** o **Sub Modulos**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez creados, actualizados o dados de baja los Paneles, Módulos o Submódulos, los cambios se reflejan de inmediato en los selectores en cascada del registro/edición de tickets (`HU-TIC-002`), en los filtros de la bandeja principal (`HU-TIC-001`) y en la configuración de reglas de visibilidad (`HU-TIC-009`).
- **Premisa de Estado Operativo:**  
  La creación de un **Módulo** requiere que exista al menos un **Panel** activo. La creación de un **Submódulo** requiere que exista al menos un **Panel** activo con **Módulos** asociados y al menos una **Política de SLA** vigente. La eliminación en los tres niveles opera mediante baja lógica para no afectar tickets existentes ni el historial de movimientos.
- **Flujo de Proceso Oficial:**  
  [Mantenimiento Jerárquico de Paneles, Módulos y Submódulos](../../02_contexto/flujos/ticketera/mantenimiento_paneles_modulos_submodulos.md)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla de Paneles** | Tabla paginada | No | Muestra las columnas `Id` y `Nombre`, casilla de selección por fila, acciones `Editar` y `Borrar`, paginación configurable (`10` por página) y botón de cabecera `Crear Paneles`. | ⚠️ Confirmar si se requiere buscador de texto en la grilla de Paneles y qué acciones masivas habilita la casilla de selección. |
| **Grilla de Módulos** | Tabla paginada | No | Muestra las columnas `Id`, `Nombre` y `Servicio` (muestra el nombre del Panel padre, ej. `BUCLE - PEXT`), casilla de selección, acción `Editar` por fila, paginación y botón `Crear Modulos`. | ⚠️ Confirmar si la columna `Servicio` debe renombrarse a `Panel` para mantener uniformidad terminológica y si se requiere acción `Borrar` directa en fila. |
| **Grilla de Submódulos** | Tabla paginada | No | Muestra las columnas `Id`, `Nombre`, `Panel`, `Modulo` y `SLA`, casilla de selección, acciones `Editar` y `Borrar` por fila, paginación, buscador `Buscar`, filtro de registros y botones de cabecera `Crear Sub Modulos` y `Exportar Sub Modulos`. | ⚠️ Definir qué columnas exactas debe incluir el archivo generado por `Exportar Sub Modulos` y su formato (Excel/CSV). |
| **Filtro de Registros (Icono Embudo)** | Panel de filtro | No | Permite filtrar registros en las bandejas de Paneles, Módulos y Submódulos (incluyendo consulta de registros con baja lógica para visualización o restauración). | ⚠️ Confirmar si en Módulos y Submódulos se requieren filtros adicionales por `Panel` o `SLA` dentro del panel de filtro. |
| **Buscador (`Buscar`)** | Caja de texto | No | Disponible en la bandeja de Submódulos para filtrar el listado por coincidencia de texto. | ⚠️ Precisar si busca por `Nombre` de Submódulo, `Panel` y `Modulo`, o solo por `Nombre`. |
| **Nombre (Panel / Módulo / Submódulo)** | Caja de texto | **Sí** | Presente en los formularios de creación y edición de los tres niveles. Identifica el nombre visible del catálogo en los selectores de tickets. | ⚠️ Precisar longitud máxima de caracteres y si se valida unicidad de nombre dentro del mismo padre. |
| **Descripción (Módulo / Submódulo)** | Área de texto multilínea | No | Presente en los formularios de creación y edición de Módulos y Submódulos para detallar el alcance funcional del catálogo. | ⚠️ Precisar longitud máxima permitida. |
| **Panel\* (en Módulo y Submódulo)** | Lista desplegable (`Seleccione una opción`) | **Sí** | En Módulos asigna el Panel padre. En Submódulos selecciona el Panel para filtrar dinámicamente en cascada los Módulos disponibles (`RN-TIC-004`). Al editar un Submódulo, debe precargar correctamente el Panel al que pertenece su Módulo. | ✅ Dato entregado (corrección funcional respecto al comportamiento actual donde no se precargaba). |
| **Modulo\* (en Submódulo)** | Lista desplegable dependiente | **Sí** | Se habilita y recarga únicamente con los Módulos activos pertenecientes al `Panel` seleccionado (`RN-TIC-004`). Al editar un Submódulo, debe mostrar el nombre del Módulo (no su identificador numérico). | ✅ Dato entregado (corrección funcional respecto al comportamiento actual). |
| **SLA\* (en Submódulo)** | Lista desplegable | **Sí** | Permite asociar obligatoriamente una Política de SLA vigente (ej. `Nivel A`, `Nivel C`) al Submódulo (`RN-TIC-001`). | ✅ Dato entregado. |
| **Sección Relacionada `Modulo` (en Editar Submódulo)** | Sub-tabla embebida | No | En la vista de edición de Submódulos se visualiza una tabla inferior titulada `Modulo` con botón `Crear modulo` y acciones `Editar` / `Borrar`. | ⚠️ Confirmar con el funcional si esta sub-tabla en la edición de Submódulo debe mantenerse en el nuevo sistema o suprimirse por redundancia con la pantalla de Módulos. |
| **Botones de Formulario (`Crear`, `Crear y crear otro`, `Guardar cambios`, `Cancelar`)** | Botones de acción | **Sí** | En creación: `Crear` guarda y retorna al listado; `Crear y crear otro` guarda, notifica y limpia el formulario para un nuevo registro; `Cancelar` descarta cambios. En edición: `Guardar cambios` actualiza el registro y `Cancelar` retorna al listado. | ✅ Dato entregado. |
| **Botón `Borrar` y Modal de Confirmación** | Botón de acción y modal | No | Presente en filas (Paneles y Submódulos) y en la esquina superior derecha de las vistas de edición (Paneles, Módulos y Submódulos). Al pulsarse abre el modal `Borrar <Entidad>` con el mensaje `¿Está segura/o de hacer esto?` y botones `Cancelar` / `Borrar`. | ⚠️ Definir si se bloquea la baja lógica cuando un Panel tiene Módulos activos o un Módulo tiene Submódulos activos, o si se permite con advertencia. |

> 🚫 **Fuera de Alcance para esta HU:** El mantenimiento de Políticas de SLA y Estados de Ticket (`HU-TIC-012`), el mantenimiento de Naturalezas/Tipos, Prioridades y Departamentos (`HU-TIC-013`), la configuración de reglas de visibilidad de tickets por usuario (`HU-TIC-009`), la gestión de roles/permisos RBAC (`usuarios`), y los catálogos históricos congelados del antiguo Incident Board (`HL-TIC-005`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-001`** | **SLA de Primer Contacto y Asociación por Submódulo** | Todo submódulo del catálogo de soporte debe tener asociada obligatoriamente una Política de SLA vigente seleccionada al crearse o editarse. | ⚠️ Confirmar si al cambiar la Política de SLA de un submódulo aplica solo a tickets nuevos o también recalcula tickets abiertos. |
| **`RN-TIC-004`** | **Dependencia Jerárquica Estricta en Cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)** | Al crear o editar un submódulo, la selección de `Panel` limpia y recarga únicamente los `Módulos` activos pertenecientes a dicho panel; en edición, ambos selectores deben precargarse con sus nombres legibles. | ⚠️ Confirmar el criterio de ordenamiento de Paneles, Módulos y Submódulos en los selectores (orden configurado manualmente vs. alfabético). |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | El acceso a las pantallas de mantenimiento de Paneles, Módulos y Submódulos y la ejecución de altas, ediciones, bajas lógicas, restauraciones y exportaciones exigen sesión autenticada y permiso vigente de Administrador Funcional de Soporte. | ⚠️ Confirmar los roles exactos autorizados además del Administrador Funcional de Soporte, si existieran. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir código oficial `MSG-TIC-XXX` para creación, actualización, baja lógica, restauración y exportación completada de Paneles, Módulos y Submódulos.
- **Mensaje de Confirmación (Modal):**  
  - *Texto observado en sistema actual (Modal Borrar):* *"¿Está segura/o de hacer esto?"*  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Asignar código oficial `MSG-TIC-XXX` y confirmar si el texto debe precisar el impacto de la baja lógica sobre el catálogo jerárquico.
- **Mensajes de Error y Bloqueo:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir códigos `MSG-TIC-XXX` para: intento de guardado sin campos obligatorios (`Nombre`, `Panel`, `Módulo`, `SLA`), nombre duplicado, o intento de acceso sin permisos de administración.
- ⚠️ **Mensajes sugeridos faltantes:**  
  - `MSG-TIC-014` (sugerido): *"Catálogo actualizado correctamente."*  
  - `MSG-TIC-015` (sugerido): *"No es posible dar de baja el registro porque mantiene elementos hijos activos asociados."* (si aplica restricción referencial).  
  - `MSG-TIC-016` (sugerido): *"Se completó la exportación del catálogo de submódulos."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Listado de Paneles (As-Is)
* **Archivo local:** [`assets/soporte_gestion_paneles_listado_ticketera.png`](assets/soporte_gestion_paneles_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Paneles > Listado` bajo el menú `Gestión`, con botón `Crear Paneles`, icono de filtro, columnas `Id` y `Nombre`, acciones `Editar` y `Borrar` por fila, y selector de paginación.
* **Comportamiento esperado en el nuevo sistema:** Mantener la estructura de bandeja paginada con filtro de eliminados y acciones por fila.

### Referencia Visual 02: Crear Paneles (As-Is)
* **Archivo local:** [`assets/soporte_gestion_paneles_crear_panel_ticketera.png`](assets/soporte_gestion_paneles_crear_panel_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de alta de Panel con el campo `Nombre` y los botones `Crear`, `Crear y crear otro` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener el formulario simple de alta con soporte de creación continua (`Crear y crear otro`).

### Referencia Visual 03: Editar Paneles (As-Is)
* **Archivo local:** [`assets/soporte_gestion_paneles_editar_panel_ticketera.png`](assets/soporte_gestion_paneles_editar_panel_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de edición de Panel con el campo `Nombre`, botones `Guardar cambios` y `Cancelar`, y botón `Borrar` en la parte superior derecha.
* **Comportamiento esperado en el nuevo sistema:** Permitir editar el nombre del Panel y disparar la baja lógica con confirmación desde el botón `Borrar`.

### Referencia Visual 04: Modal de Confirmación de Borrado de Paneles (As-Is)
* **Archivo local:** [`assets/soporte_gestion_paneles_modal_borrar_panel_ticketera.png`](assets/soporte_gestion_paneles_modal_borrar_panel_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Modal de confirmación titulado `Borrar Paneles` con el texto `¿Está segura/o de hacer esto?` y botones `Cancelar` y `Borrar`.
* **Comportamiento esperado en el nuevo sistema:** Solicitar confirmación expresa antes de ejecutar la baja lógica en cualquiera de los tres niveles.

### Referencia Visual 05: Listado de Módulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_modulos_listado_ticketera.png`](assets/soporte_gestion_modulos_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Bandeja `Modulos > Listado` con botón `Crear Modulos`, icono de filtro, columnas `Id`, `Nombre` y `Servicio` (Panel asociado), acción `Editar` por fila y paginación.
* **Comportamiento esperado en el nuevo sistema:** Mostrar claramente el Panel padre asociado a cada Módulo y permitir su edición/baja lógica.

### Referencia Visual 06: Crear Módulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_modulos_crear_modulo_ticketera.png`](assets/soporte_gestion_modulos_crear_modulo_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de alta de Módulo con los campos `Nombre`, `Descripción` (multilínea), selector obligatorio `Panel*` y botones `Crear`, `Crear y crear otro` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Exigir la selección de `Panel*` y validar campos requeridos antes de guardar.

### Referencia Visual 07: Editar Módulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_modulos_editar_modulo_ticketera.png`](assets/soporte_gestion_modulos_editar_modulo_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de edición de Módulo con `Nombre`, `Descripción`, selector `Panel*` precargado, botones `Guardar cambios`, `Cancelar` y botón superior `Borrar`.
* **Comportamiento esperado en el nuevo sistema:** Permitir reasignar el Panel padre, modificar nombre/descripción o ejecutar baja lógica.

### Referencia Visual 08: Listado de Submódulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_submodulos_listado_submodulo_ticketera.png`](assets/soporte_gestion_submodulos_listado_submodulo_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Bandeja `Sub Modulos > Listado` con botones `Crear Sub Modulos` y `Exportar Sub Modulos`, caja `Buscar`, icono de filtro, columnas `Id`, `Nombre`, `Panel`, `Modulo`, `SLA`, acciones `Editar` y `Borrar` por fila, y paginación.
* **Comportamiento esperado en el nuevo sistema:** Conservar la búsqueda, filtrado, visualización de la jerarquía completa junto con su `SLA` y la exportación del catálogo.

### Referencia Visual 09: Crear Submódulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_submodulos_crear_submodulo_ticketera.png`](assets/soporte_gestion_submodulos_crear_submodulo_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de alta de Submódulo con `Nombre`, `Descripción`, selectores en cascada `Panel*` y `Modulo*`, selector obligatorio `SLA*` y botones `Crear`, `Crear y crear otro` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Aplicar cascada estricta `Panel` $\rightarrow$ `Módulo` (`RN-TIC-004`) y exigir `SLA*` (`RN-TIC-001`).

### Referencia Visual 10: Editar Submódulos (As-Is)
* **Archivo local:** [`assets/soporte_gestion_submodulos_editar_submodulo_ticketera.png`](assets/soporte_gestion_submodulos_editar_submodulo_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Formulario de edición de Submódulo donde se observa el defecto del sistema actual: `Panel*` aparece sin selección (`Seleccione una opción`) y `Modulo*` muestra el identificador numérico (`38`) en lugar del nombre, además de una sub-tabla inferior titulada `Modulo`.
* **Comportamiento esperado en el nuevo sistema:** Precargar correctamente el nombre del `Panel*` y del `Modulo*` asociados al Submódulo y definir con el funcional la permanencia o retiro de la sub-tabla inferior `Modulo`.

### Referencia Visual 11: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Adjuntar mockups To-Be si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/panel/management/services` (Paneles), `/panel/management/categories` (Módulos) y `/panel/management/sub-categories` (Submódulos)
- **Jira / Ticket Origen:** `HL-TIC-004` / `HU-TIC-011` (`⚠️ [FALTA AGREGAR / POR DEFINIR]` código de ticket Jira)
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`
- **Matriz del Dominio:** `02_contexto/matrices/matriz_ticketera.csv`
- **Flujo de Proceso Oficial:** `02_contexto/flujos/ticketera/mantenimiento_paneles_modulos_submodulos.md`
- **Glosario y Reglas de Negocio:** `01_glosario/dominios/ticketera.md` y `01_glosario/reglas_negocio/ticketera.md`
