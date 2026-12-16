---
id: HU-TIC-012
title: Mantenimiento de Políticas de SLA y Catálogo de Estados de Ticket
epic: HL-TIC-004
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-001
  - RN-TIC-005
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

- **Código / ID de Historia:** `HU-TIC-012`  
  *(✅ Identificado en la matriz del dominio `02_contexto/matrices/matriz_ticketera.csv` bajo la épica `HL-TIC-004`).*
- **Título de la Historia:** Mantenimiento de Políticas de SLA y Catálogo de Estados de Ticket  
  *(✅ Definido según catálogo oficial del dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas del módulo Gestión).*
- **Módulo Funcional:** Gestión — Administración de Catálogos Maestros (`Sla` y `Estados`)  
  *(✅ Identificado en el menú lateral y cabeceras de pantalla).*
- **Rol de Usuario (Como):** Administrador Funcional de Soporte  
  *(✅ Validado según matriz del dominio y flujo del proceso).*
- **Acción / Necesidad (Quiero):** Consultar, crear, editar, dar de baja lógica y restaurar las Políticas de SLA (Acuerdos de Nivel de Servicio con tiempos de respuesta y resolución en minutos) y el catálogo de Estados de Ticket (denominación, color de fondo y color de texto de su indicador visual)  
  *(✅ Elicitado desde pantallas As-Is y reglas del dominio).*
- **Valor / Beneficio (Para):** Gobernar los compromisos de tiempo de atención de cada submódulo de soporte (`RN-TIC-001`), parametrizar efectivamente los tiempos objetivo que hoy permanecen vacíos en el sistema actual y mantener estandarizada la identidad visual de los 9 estados del ciclo de vida del ticket (`RN-TIC-005`) en bandejas, historial de movimientos y dashboard  
  *(✅ Alineado al objetivo macro de `HL-TIC-004`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El dominio Ticketera requiere parametrizar dos catálogos maestros fundamentales para su operación: las **Políticas de SLA** (por ejemplo *Nivel A*, *Nivel B*, *Nivel C*) que definen los tiempos objetivo de respuesta y resolución asociados a cada submódulo, y los **Estados de Ticket** (*SOLICITADO*, *ASIGNADO*, *EN ATENCION*, *CERRADO*, *SOPORTE*, *ATENDIDO*, *REVISION*, *OBSERVADO* y *ELIMINADO*) que definen tanto la nomenclatura como los colores de fondo y texto de las etiquetas visuales mostradas en la bandeja principal, la línea de tiempo y el gráfico del dashboard. En el sistema actual, la grilla de Políticas de SLA muestra las columnas `Tiempo de respuesta` y `Tiempo de resolucion` vacías debido a falta de parametrización previa, por lo que la migración debe asegurar la captura y visualización clara de estos tiempos en minutos.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador Funcional de Soporte inicia sesión con permisos de administración de catálogos (`HU-USR-001`) y accede desde el menú lateral **Gestión** a las opciones **Sla** o **Estados**.
- **Paso posterior en la operación (✅ Entregado):**  
  Las Políticas de SLA creadas o actualizadas quedan disponibles de inmediato para asociarse a los Submódulos (`HU-TIC-011`) y a los tickets al momento de su registro (`HU-TIC-002`). Asimismo, los cambios en la denominación o colores de los Estados se reflejan automáticamente en los indicadores visuales de la bandeja principal (`HU-TIC-001`), el log de movimientos (`HU-TIC-008`) y el gráfico comparativo del dashboard (`HU-TIC-010`).
- **Premisa de Estado Operativo:**  
  El acceso y modificación de ambos catálogos está restringido exclusivamente a usuarios con sesión activa y permiso de Administrador Funcional de Soporte (`RN-GLO-002`). La eliminación de registros en ambos catálogos debe operar mediante baja lógica (con opción de consulta y restauración desde el filtro de eliminados) para no romper la integridad de tickets históricos, movimientos ni submódulos asociados. Adicionalmente, los 9 estados base del ciclo de vida (`RN-TIC-005`) y la política de SLA por defecto (`Nivel C`, `RN-TIC-001`) son esenciales para la operación continua del flujo de atención.
- **Flujo de Proceso Oficial:**  
  [Mantenimiento de Políticas de SLA y Catálogo de Estados de Ticket](../../02_contexto/flujos/ticketera/mantenimiento_sla_estados.md)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla de Políticas de SLA (`Slas`)** | Tabla paginada | No | Muestra las columnas `Id`, `Nombre`, `Tiempo de respuesta` y `Tiempo de resolucion`, casilla de selección por fila, acciones `Editar` y `Borrar` por fila, paginación configurable (`10` por página) y botón de cabecera `Crear Sla`. | ⚠️ Confirmar si se requiere buscador de texto en la grilla, acciones masivas mediante la casilla de selección y si las columnas de tiempo deben mostrar la unidad explícita (ej. `min`). |
| **Grilla de Estados (`Estados`)** | Tabla paginada | No | Muestra las columnas `Id` y `Nombre`, casilla de selección por fila, acción `Editar` por fila, paginación configurable (`10` por página) y botón de cabecera `Crear Estados`. | ⚠️ Confirmar si en la grilla de Estados debe mostrarse una columna de vista previa del indicador visual (etiqueta con color de fondo y texto) y si se habilita acción `Borrar` directa en fila. |
| **Filtro de Registros (Icono Embudo)** | Panel de filtro | No | Disponible en las bandejas de `Slas` y `Estados` (con contador de filtros activos) para filtrar registros, incluyendo la consulta de registros con baja lógica para su visualización o restauración. | ⚠️ Confirmar qué otros criterios de filtro (si aplica) se requieren además del filtro de registros eliminados. |
| **Nombre (en SLA)** | Caja de texto | **Sí** | Identifica el nombre de la Política de SLA (ej. `Nivel A`, `Nivel B`, `Nivel C`). | ⚠️ Precisar longitud máxima de caracteres y si se valida unicidad de nombre. |
| **Tiempo de respuesta (en SLA)** | Campo numérico (minutos) | **Sí** | Define el tiempo máximo objetivo de primer contacto o respuesta expresado en minutos (`RN-TIC-001`). | ⚠️ Definir rango mínimo y máximo permitido (ej. entero mayor a `0`) y si puede quedar vacío/opcional o debe ser estrictamente obligatorio. |
| **Tiempo de resolución (en SLA)** | Campo numérico (minutos) | **Sí** | Define el tiempo máximo objetivo para resolver o dar por atendido el ticket expresado en minutos. | ⚠️ Confirmar si se debe validar que el `Tiempo de resolución` sea mayor o igual al `Tiempo de respuesta`. |
| **Nombre (en Estados)** | Caja de texto | **Sí** | Identifica el nombre visible del estado operativo del ticket (ej. `SOLICITADO`, `EN ATENCION`). En la captura As-Is no muestra asterisco visual, pero funcionalmente es requerido. | ⚠️ Precisar longitud máxima, si debe normalizarse automáticamente a mayúsculas y si se bloquea la edición del nombre en los 9 estados base del ciclo de vida. |
| **Color de fondo\* (en Estados)** | Selector de color / Texto hexadecimal | **Sí** | Selector visual con valor hexadecimal (por defecto `#ffffff` en creación; ej. `#aadeff` en edición) que define el color de fondo de la etiqueta del estado. | ✅ Dato entregado (confirmar si se valida contraste mínimo respecto al color de texto). |
| **Color de texto\* (en Estados)** | Selector de color / Texto hexadecimal | **Sí** | Selector visual con muestra circular y valor hexadecimal (por defecto `#000000` en creación; ej. `#0066a6` en edición) que define el color de la tipografía de la etiqueta del estado. | ✅ Dato entregado. |
| **Botones de Formulario (`Crear`, `Crear y crear otro`, `Guardar cambios`, `Cancelar`)** | Botones de acción | **Sí** | En creación: `Crear` guarda y retorna al listado; `Crear y crear otro` guarda, notifica y limpia el formulario para un nuevo registro; `Cancelar` descarta cambios. En edición: `Guardar cambios` actualiza el registro y `Cancelar` retorna al listado. | ✅ Dato entregado. |
| **Botón `Borrar` y Modal de Confirmación** | Botón de acción y modal | No | Presente por fila en `Slas` y en la esquina superior derecha de la pantalla de edición de `Estados` (y `Slas`). Al pulsarse solicita confirmación antes de ejecutar la baja lógica. | ⚠️ Confirmar si debe bloquearse la baja lógica de la política de SLA por defecto (`Nivel C`), de una política asociada a submódulos activos, o de cualquiera de los 9 estados base del ciclo de vida (`RN-TIC-005`). |

> 🚫 **Fuera de Alcance para esta HU:** El mantenimiento jerárquico de Paneles, Módulos y Submódulos y la asignación de SLA por submódulo (`HU-TIC-011`), el mantenimiento de Naturalezas/Tipos, Prioridades y Departamentos (`HU-TIC-013`), la configuración de reglas de visibilidad (`HU-TIC-009`), el cálculo automático de alertas o semáforos de vencimiento de SLA sobre tickets en curso (si no está definido en `HL-TIC-001`), y los catálogos históricos congelados del antiguo Incident Board (`HL-TIC-005`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-001`** | **SLA de Primer Contacto y Asociación por Submódulo** | Las Políticas de SLA definidas en este catálogo (con tiempos de respuesta y resolución en minutos) se asocian a cada submódulo (`HU-TIC-011`). Si al crearse un ticket no se especifica política, el sistema asigna por defecto la política base (`Nivel C`). | ⚠️ Confirmar los valores oficiales en minutos de `Tiempo de respuesta` y `Tiempo de resolución` para `Nivel A`, `Nivel B` y `Nivel C`, y si `Nivel C` debe protegerse contra eliminación. |
| **`RN-TIC-005`** | **Máquina de Estados de Triaje, Aprobación, Rechazo y Asignación** | Los 9 estados oficiales del ciclo de vida del ticket (`SOLICITADO`, `ASIGNADO`, `EN ATENCION`, `CERRADO`, `SOPORTE`, `ATENDIDO`, `REVISION`, `OBSERVADO`, `ELIMINADO`) gobiernan las transiciones operativas del sistema. | ⚠️ Confirmar si el catálogo de Estados debe restringir la creación/eliminación de nuevos estados en producción o permitir únicamente editar los colores visuales de los 9 estados existentes. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | El acceso a las pantallas de mantenimiento de `Sla` y `Estados` y la ejecución de altas, ediciones, bajas lógicas y restauraciones exigen sesión autenticada y permiso vigente de Administrador Funcional de Soporte. | ⚠️ Confirmar si algún otro rol (ej. Supervisor de Soporte) puede consultar en solo lectura estos catálogos. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir código oficial `MSG-TIC-XXX` para creación, actualización, baja lógica y restauración de Políticas de SLA y Estados de Ticket.
- **Mensaje de Confirmación (Modal):**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Confirmar el texto y código oficial `MSG-TIC-XXX` del modal de confirmación de baja lógica para SLA y Estados (en el sistema actual se observa *"¿Está segura/o de hacer esto?"*).
- **Mensajes de Error y Bloqueo:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir códigos `MSG-TIC-XXX` para: intento de guardado sin campos obligatorios (`Nombre`, tiempos de SLA o colores), tiempos negativos o inválidos, intento de eliminación de un estado base del ciclo de vida o de una política de SLA en uso, e intento de acceso sin permisos de administración.
- ⚠️ **Mensajes sugeridos faltantes:**  
  - `MSG-TIC-014` (sugerido): *"Catálogo actualizado correctamente."*  
  - `MSG-TIC-017` (sugerido): *"No es posible dar de baja esta Política de SLA porque es la política por defecto o se encuentra asignada a submódulos activos."*  
  - `MSG-TIC-018` (sugerido): *"No es posible eliminar un estado operativo base del ciclo de vida del ticket."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Listado de Políticas de SLA (As-Is)
* **Archivo local:** [`assets/soporte_gestion_sla_listado_ticketera.png`](assets/soporte_gestion_sla_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Slas > Listado` bajo el menú `Gestión > Sla`, con botón `Crear Sla`, icono de filtro con contador `0`, columnas `Id`, `Nombre`, `Tiempo de respuesta` y `Tiempo de resolucion`, acciones `Editar` y `Borrar` por fila, y selector de paginación. Se visualizan los 3 registros actuales (`Nivel C`, `Nivel B`, `Nivel A`) con las columnas de tiempo vacías.
* **Comportamiento esperado en el nuevo sistema:** Mantener la estructura de bandeja paginada con filtro de eliminados y asegurar la visualización numérica de los tiempos parametrizados en minutos.

### Referencia Visual 02: Listado de Estados de Ticket (As-Is)
* **Archivo local:** [`assets/soporte_gestion_estados_listado_ticketera.png`](assets/soporte_gestion_estados_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la bandeja `Estados > Listado` bajo el menú `Gestión > Estados`, con botón `Crear Estados`, icono de filtro con contador `0`, columnas `Id` y `Nombre`, acción `Editar` por fila y los 9 estados oficiales del ciclo de vida (`1` a `9`: `SOLICITADO`, `ASIGNADO`, `EN ATENCION`, `CERRADO`, `SOPORTE`, `ATENDIDO`, `REVISION`, `OBSERVADO`, `ELIMINADO`).
* **Comportamiento esperado en el nuevo sistema:** Mantener el listado paginado y evaluar la inclusión de una vista previa de la etiqueta con sus colores configurados.

### Referencia Visual 03: Formulario de Creación de Estado (As-Is)
* **Archivo local:** [`assets/soporte_gestion_estados_crear_estado_ticketera.png`](assets/soporte_gestion_estados_crear_estado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la pantalla `Estados > Crear` con el campo `Nombre`, selector `Color de fondo*` (`#ffffff` por defecto), selector `Color de texto*` (`#000000` por defecto con muestra circular) y los botones `Crear`, `Crear y crear otro` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Replicar el formulario con validación explícita de obligatoriedad en `Nombre` y selección hexadecimal/visual de colores.

### Referencia Visual 04: Formulario de Edición de Estado (As-Is)
* **Archivo local:** [`assets/soporte_gestion_estados_editar_estado_ticketera.png`](assets/soporte_gestion_estados_editar_estado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la pantalla `Estados > Editar` para el estado `SOLICITADO`, con el botón `Borrar` en la esquina superior derecha, `Nombre` precargado, `Color de fondo*` (`#aadeff`), `Color de texto*` (`#0066a6`) y botones `Guardar cambios` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la precarga de datos y colores, protegiendo la integridad de los estados base del ciclo de vida.

### Referencia Visual 05: Formulario de Creación/Edición de SLA (As-Is) y Mockups To-Be
* ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** No se cuenta con captura de pantalla As-Is del formulario de creación/edición de `Sla` ni con mockups To-Be en Figma. Adjuntar si se requiere precisar diseño específico en Angular.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Políticas de SLA):** `/panel/management/sla-policies`
- **Path Sistema Actual (Estados de Ticket):** `/panel/management/states`
- **Jira / Ticket Origen:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/mantenimiento_sla_estados.md`](../../02_contexto/flujos/ticketera/mantenimiento_sla_estados.md)
- **Matriz de Procesos del Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv)
- **Glosario y Reglas del Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md)
