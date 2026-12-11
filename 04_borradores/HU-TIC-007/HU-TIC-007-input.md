---
id: HU-TIC-007
title: "Eliminación Lógica de Ticket Solicitado y Exportación de Reporte de Tickets"
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
applicable_business_rules:
  - RN-TIC-008
  - RN-TIC-009
  - RN-TIC-010
  - RN-TIC-011
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-11-19  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-007`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Eliminación Lógica de Ticket Solicitado y Exportación de Reporte de Tickets  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Acción de Baja Lógica `Borrar Ticket` en Menú `+Acciones` y Exportación de Reporte `Exportar Tickets` en Bandeja Principal)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Solicitante (Gestor de Obra / Gestor TDP)**: Para dar de baja lógica un ticket que registré por error o de manera duplicada mientras aún se encuentra en estado `SOLICITADO`, así como exportar el reporte de mis tickets para seguimiento operativo.  
  - Como **Analista de Tickets**: Para depurar mediante baja lógica tickets improcedentes que aún permanecen en estado `SOLICITADO` y exportar el reporte consolidado de 18 columnas (con tiempos estimados, tiempos dedicados, tiempo transcurrido desde aprobación y etiquetas) para control de niveles de servicio (SLA).  
  - Como **Especialista de Soporte (Usuario Asignado)**: Para exportar el reporte tabular de los tickets dentro de mi alcance de visibilidad y filtros aplicados en la bandeja principal.  
  *(✅ Roles verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Ejecutar desde la Bandeja Principal de Tickets dos capacidades operativas: 1) **Borrar Ticket (Baja Lógica)** restringida exclusivamente a tickets activos que se encuentren en estado **`SOLICITADO`** (`RN-TIC-008`, `MSG-TIC-008`), desplegando la ventana modal de confirmación **`Borrar Ticket`** (*"¿Está segura/o de hacer esto?"*) para aplicar la marca de eliminación temporal, sincronizar simultáneamente su estado operativo a **`ELIMINADO`** y registrar el movimiento en el **Log de Movimientos de Ticket** (`RN-TIC-011`); y 2) **Exportar Reporte de Tickets** (mediante el botón superior **`Exportar Tickets`** o por selección de filas en la grilla), generando un archivo descargable de **18 columnas** que respete el alcance de visibilidad (`RN-TIC-010`), incluya el cálculo de **`Tiempo Transcurrido aprobacion`** (`RN-TIC-009`), los tiempos estimado y final de atención y las **`Etiquetas`** concatenadas por guion (`-`), notificando al usuario al concluir (`MSG-TIC-009`).  
  *(✅ Elicitado a partir de las capturas reales de la bandeja y modal de borrado, y de las reglas de negocio verificadas del dominio).*
- **Valor / Beneficio (Para):** Asegurar una baja lógica controlada sin pérdida física de información ni alteración de la secuencia correlativa diaria cuando un ticket en estado inicial `SOLICITADO` debe ser descartado, y proveer a los equipos operativos y de gestión un reporte auditable y completo con las métricas de tiempos y clasificación taxonómica.  
  *(✅ Beneficio operativo, de integridad de datos y de reportería establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la operación diaria de la **Bandeja Principal de Tickets (`HU-TIC-001`)**, los usuarios requieren dos mecanismos de cierre administrativo y explotación de datos que complementan el flujo transaccional de soporte:
  1. **Baja Lógica Restringida a Estado `SOLICITADO` (`SOLICITADO` $\rightarrow$ `ELIMINADO`, `RN-TIC-008`):** Cuando un ticket acaba de ser registrado y aún permanece en estado **`SOLICITADO`** (antes de haber sido aprobado, rechazado o asignado en el triaje de `HU-TIC-004`), el solicitante o el analista puede requerir anularlo por haberse creado con datos erróneos o por duplicidad. Para ello, despliega el menú **`+Acciones`** de la fila en estado `SOLICITADO` y selecciona la opción **`Borrar`** (en color rojo con ícono de papelera), abriendo la ventana modal **`Borrar Ticket`**. Al confirmar con el botón **`Borrar`**, el sistema aplica la baja lógica conservando el registro histórico en la base de datos (para no generar saltos ni colisiones en el código correlativo diario `TYYYYMMDD-NNNNNN` según `RN-TIC-002`), actualiza su estado operativo a **`ELIMINADO`** (`RN-TIC-008`) y asienta la transición en el **Log de Movimientos de Ticket** (`RN-TIC-011`). Si el ticket ya superó el estado `SOLICITADO`, la opción `Borrar` no está disponible (`MSG-TIC-008`).
  2. **Exportación del Reporte de Tickets (`Exportar Tickets` — 18 Columnas):** En cualquier momento, el Solicitante, el Analista de Tickets o el Especialista de Soporte puede exportar la información de la bandeja accionando el botón **`Exportar Tickets`** ubicado en la cabecera superior derecha de la grilla (o ejecutando la acción de exportación por lote sobre filas seleccionadas). El motor de exportación respeta el alcance de visibilidad del usuario (`RN-TIC-010`) y los filtros activos de la bandeja, construyendo un reporte de **18 columnas** que incorpora los datos generales (`id`, `Codigo`, `Resumen`, `Descripción`, `Naturaleza`), la jerarquía de 3 niveles (`Panel`, `Modulo`, `Submodulo`), la política `SLA`, el `Estado Actual`, los usuarios (`Usuario Creación`, `Usuario Asignado`), las tres métricas de tiempo (`Tiempo estimado atencion`, `Tiempo final atencion` y `Tiempo Transcurrido aprobacion` calculado con `RN-TIC-009`), las fechas (`Fecha de Creación`, `Fecha Ult. Actualización`) y las `Etiquetas` separadas por guion (`-`). Al finalizar, notifica al usuario para descargar el archivo (`MSG-TIC-009`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario autenticado (`RN-GLO-002`) ingresa a la **Bandeja Principal de Tickets (`HU-TIC-001`)**, donde el sistema carga los tickets permitidos según sus reglas de visibilidad (`RN-TIC-010`) y los criterios de búsqueda o filtrado aplicados.
- **Paso posterior en la operación (✅ Entregado):**  
  1. **Tras la Baja Lógica (`Borrar`):** El ticket queda registrado con estado **`ELIMINADO`** y marca de baja temporal; su movimiento hacia `ELIMINADO` puede ser auditado en modo de solo lectura dentro del **Log de Movimientos de Ticket (`HU-TIC-008`)**, y el ticket ya no puede ser editado ni procesado en triaje (`HU-TIC-004`).
  2. **Tras la Exportación (`Exportar Tickets`):** El usuario recibe la notificación de finalización (`MSG-TIC-009`) con el conteo de filas exportadas y descarga el archivo tabular de 18 columnas para su análisis externo o control de gestión.

- **Premisa de Estado Operativo:**  
  - **Para la Eliminación Lógica (`Borrar`):** Es condición estricta e invariante que el ticket se encuentre activo y en estado **`SOLICITADO`** (`RN-TIC-008`). Queda prohibido mostrar o permitir la acción de borrado en estados posteriores (`EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`) o desde la pantalla de edición del ticket, así como cualquier eliminación física de registros.
  - **Para la Exportación (`Exportar Tickets`):** Es una operación de solo lectura (`Read-Only`) que no altera el estado de los tickets y respeta siempre el filtro jurisdiccional de visibilidad (`RN-TIC-010`).

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/eliminacion_logica_exportacion_tickets.md`](../../02_contexto/flujos/ticketera/eliminacion_logica_exportacion_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla: Opción `Borrar` en Menú Contextual `+Acciones`** | Opción de menú desplegable por fila (ícono de papelera y texto en rojo) | No aplica | Visible dentro del menú `+Acciones` únicamente cuando la fila corresponde a un ticket activo cuyo estado actual es **`SOLICITADO`** (`RN-TIC-008`, `MSG-TIC-008`). Al hacer clic, abre la ventana modal **`Borrar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_menu_acciones_ticketera.png` sobre el ticket `2240` en estado `SOLICITADO`, y verificado que en el nuevo sistema se oculta todo ícono de papelera en filas `CERRADO` y en el formulario `Editar Ticket`). |
| **Modal `Borrar Ticket`: Encabezado y Mensaje de Confirmación** | Texto informativo de confirmación modal | Solo lectura | Presenta en la parte superior un ícono circular rosa/rojo con una papelera, el botón **`X`** de cierre en la esquina superior derecha, el título **`Borrar Ticket`** y la pregunta de confirmación: *"¿Está segura/o de hacer esto?"*. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_borrar_ticket_ticketera.png`). |
| **Modal `Borrar Ticket`: Botón `Borrar`** | Botón de acción primario destructivo (Fondo rojo) | **Sí** (para confirmar baja lógica) | Valida en servidor que el ticket esté en estado `SOLICITADO` (`RN-TIC-008`), aplica la marca de baja lógica temporal, cambia simultáneamente el estado del ticket a **`ELIMINADO`**, inserta el movimiento hacia `ELIMINADO` en el Log de Movimientos (`RN-TIC-011`), muestra notificación de éxito (`MSG-TIC-003`) y refresca la bandeja. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si un usuario con rol `Solicitante` puede dar de baja lógica únicamente los tickets en estado `SOLICITADO` **que él mismo creó**, mientras que el `Analista de Tickets` puede dar de baja cualquier ticket en estado `SOLICITADO` dentro de su alcance. |
| **Modal `Borrar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre (Borde gris) | No | Cierra la ventana modal `Borrar Ticket` sin realizar ninguna modificación sobre el ticket, conservándolo activo en estado `SOLICITADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_borrar_ticket_ticketera.png`). |
| **Cabecera de Bandeja: Botón `Exportar Tickets`** | Botón de acción secundario en cabecera de grilla | No | Ubicado en la esquina superior derecha de la tarjeta del listado de tickets. Al pulsarlo, inicia la exportación de los tickets que cumplen con el alcance de visibilidad del usuario (`RN-TIC-010`) y los filtros activos en la bandeja (`HU-TIC-001`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png` y `assets/soporte_ticket_listado_menu_acciones_ticketera.png`). |
| **Grilla: Acción Masiva por Lote `Exportar` (Filas Seleccionadas)** | Acción dentro del menú de acciones por lote al marcar casillas de fila | **Sí** (al menos 1 fila seleccionada para exportar por lote) | Permite exportar exclusivamente el subconjunto de tickets cuyas casillas de verificación hayan sido marcadas por el usuario en la grilla, generando el mismo archivo de 18 columnas. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el sistema actual las casillas de selección de fila solo están habilitadas para tickets en estado `SOLICITADO` (por la aprobación masiva de `HU-TIC-004`). Confirmar si se requiere permitir seleccionar filas de cualquier estado para la exportación por selección o si basta con el botón general `Exportar Tickets` basado en los 8 filtros de la bandeja. |
| **Archivo Exportado — Columnas 01 a 05: Identificación y Detalle (`id`, `Codigo`, `Resumen`, `Descripción`, `Naturaleza`)** | Columnas de reporte tabular | Solo lectura | **1. `id`**: Identificador numérico interno del ticket.<br>**2. `Codigo`**: Código correlativo diario (`TYYYYMMDD-NNNNNN`).<br>**3. `Resumen`**: Título corto del ticket.<br>**4. `Descripción`**: Texto completo del detalle del ticket.<br>**5. `Naturaleza`**: `INCIDENCIA` o `REQUERIMIENTO`. | ✅ `[Dato Entregado]` (Columnas 1 a 5 verificadas en la estructura oficial de exportación del dominio). |
| **Archivo Exportado — Columnas 06 a 12: Taxonomía, SLA, Estado y Actores (`Panel`, `Modulo`, `Submodulo`, `SLA`, `Estado Actual`, `Usuario Creación`, `Usuario Asignado`)** | Columnas de reporte tabular | Solo lectura | **6. `Panel`**: Nivel 1 taxonómico.<br>**7. `Modulo`**: Nivel 2 taxonómico.<br>**8. `Submodulo`**: Nivel 3 taxonómico.<br>**9. `SLA`**: Política de SLA asociada (ej. `Nivel C`).<br>**10. `Estado Actual`**: Estado vigente del ticket.<br>**11. `Usuario Creación`**: Nombre del solicitante creador.<br>**12. `Usuario Asignado`**: Nombre del especialista asignado (o vacío si no tiene). | ✅ `[Dato Entregado]` (Columnas 6 a 12 verificadas en la estructura oficial de exportación del dominio). |
| **Archivo Exportado — Columnas 13 a 15: Métricas de Tiempo (`Tiempo estimado atencion`, `Tiempo final atencion`, `Tiempo Transcurrido aprobacion`)** | Columnas de reporte tabular calculadas / metadatos | Solo lectura | **13. `Tiempo estimado atencion`**: Valor `HH:mm:ss` registrado al iniciar soporte (o vacío si es nulo).<br>**14. `Tiempo final atencion`**: Valor `HH:mm:ss` dedicado registrado al terminar atención (o vacío si es nulo).<br>**15. `Tiempo Transcurrido aprobacion`**: Lapso calculado dinámicamente desde el movimiento `EN ATENCIÓN` (o `ASIGNADO`) hasta el último movimiento si está `ATENDIDO` o hasta la fecha/hora actual (`RN-TIC-009`). | ✅ `[Dato Entregado]` (Columnas 13 a 15 verificadas conforme a `RN-TIC-006` y `RN-TIC-009`). |
| **Archivo Exportado — Columnas 16 a 18: Fechas y Etiquetas (`Fecha de Creación`, `Fecha Ult. Actualización`, `Etiquetas`)** | Columnas de reporte tabular | Solo lectura | **16. `Fecha de Creación`**: Fecha y hora de registro del ticket.<br>**17. `Fecha Ult. Actualización`**: Fecha y hora de última modificación.<br>**18. `Etiquetas`**: Palabras clave asociadas al ticket concatenadas mediante guion (`-`, ej. `reiterativo-itemplan madre`), o vacío si no tiene etiquetas registradas. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si el archivo exportado en el nuevo sistema debe descargarse en formato **Excel (`.xlsx`)** y/o **CSV**, y si para CSV se mantiene el delimitador de barra vertical (`|`) usado en el sistema actual o separador estándar. |

> 🚫 **Fuera de Alcance para esta HU:**
> - La visualización de la grilla de 13 columnas, paginación, buscador rápido y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - La creación y edición de tickets, así como el registro de etiquetas durante el alta o edición (cubierto en `HU-TIC-002`).
> - La visualización de la **Ficha Detallada del Ticket**, descarga de archivos adjuntos y muro de comentarios con menciones (cubierto en `HU-TIC-003`).
> - Las acciones modales de **Triaje** (`Aprobar`, `Rechazar`, `Asignar` en `HU-TIC-004`), **Atención Técnica** (`Atender`, `Terminar Atención`, `Observar`, `Cerrar` en `HU-TIC-005`) y **Apelación** (`Apelar rechazo`, `Apelar atención` en `HU-TIC-006`).
> - La consulta y exportación del **Log de Movimientos de Tickets** (`HU-TIC-008`), la exportación del catálogo de **Submódulos** (`HU-TIC-011`) y la exportación histórica del **Incident Board Antiguo** (`HU-TIC-016`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-008`** | **Baja Lógica Restringida a Estado Solicitado y Sincronización de Estado Eliminado** | La acción de eliminar (`Borrar`) un ticket desde la bandeja solo está permitida cuando el ticket se encuentra estrictamente en estado **`SOLICITADO`**. Al ejecutarse la baja lógica, el sistema conserva el registro histórico con marca de eliminación temporal y actualiza simultáneamente su estado operativo a **`ELIMINADO`**, permitiendo su trazabilidad en auditorías y métricas sin pérdida física de información (y evitando colisiones en el correlativo diario `RN-TIC-002`). | ⚠️ Confirmar que en el nuevo sistema queda descartada cualquier opción de eliminación física definitiva o restauración manual de tickets eliminados, manteniéndose `ELIMINADO` como un estado terminal de baja lógica. |
| **`RN-TIC-009`** | **Algoritmo de Cálculo de Tiempo Transcurrido desde Aprobación** | En la columna 15 (`Tiempo Transcurrido aprobacion`) del reporte exportado, el sistema calcula el tiempo a partir del historial de movimientos del ticket tomando como **Fecha de Inicio** el movimiento de pase a `EN ATENCIÓN` (o a `ASIGNADO` si no pasó por `EN ATENCIÓN`), y como **Fecha de Corte** la fecha de su último movimiento si el ticket ya cuenta con estado `ATENDIDO`, o la fecha y hora del momento de exportación si aún continúa en curso. | ✅ Validado en el catálogo oficial de reglas del dominio. |
| **`RN-TIC-010`** | **Filtrado de Visibilidad de Bandeja de Tickets por Creador y por Reglas de Alcance Jerárquico** | La exportación de tickets (`Exportar Tickets`) aplica exactamente las mismas reglas de alcance de visibilidad que la bandeja principal (`HU-TIC-001`): un usuario con restricción de creador solo exporta sus propios tickets, y un usuario sujeto a Reglas de Visibilidad por Módulo/Submódulo solo exporta los tickets pertenecientes a su jurisdicción autorizada (combinados con los filtros activos en pantalla). | ✅ Validado. |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Al confirmarse la baja lógica de un ticket y cambiar su estado de `SOLICITADO` a **`ELIMINADO`**, el sistema inserta de forma automática y atómica el registro correspondiente en el Log de Movimientos asociando el ticket, el estado `ELIMINADO`, el usuario autenticado ejecutor y la estampa de fecha y hora exacta. | ✅ Validado. |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | El servidor valida que el estado previo del ticket sea estrictamente `SOLICITADO` antes de ejecutar la transición a `ELIMINADO`; si el ticket cambió de estado concurrentemente (por ejemplo, si un analista lo aprobó o rechazó instantes antes), bloquea la baja lógica con `MSG-TIC-008`. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Tanto la ejecución de la baja lógica (`Borrar`) como la generación del reporte (`Exportar Tickets`) exigen sesión autenticada activa y validación de los permisos asignados al rol del usuario desde el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**  
  - **En Baja Lógica (`Borrar Ticket`):** `MSG-TIC-003`: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*  
  - **En Exportación (`Exportar Tickets`):** `MSG-TIC-009`: *"Se completó la exportación del reporte de tickets. Puede descargar el archivo generado desde sus notificaciones."* *(En el sistema actual se detalla además el conteo: *"Se completó la exportación de los tickets y se exportaron {N} filas."*).*
- **Mensaje de Confirmación (Ventana Modal):**  
  - **Modal `Borrar Ticket`:** Título *"Borrar Ticket"* — Pregunta de confirmación: *"¿Está segura/o de hacer esto?"* — Botones: **`Cancelar`** / **`Borrar`**.
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-008`: *"Únicamente los tickets que se encuentran en estado SOLICITADO pueden ser dados de baja o seleccionados para aprobación masiva."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Confirmar si al confirmar la baja lógica en el modal `Borrar Ticket` se desea mostrar un mensaje específico de eliminación exitosa (ej. *"El ticket {CODIGO} ha sido dado de baja lógica y actualizado al estado ELIMINADO."*) o mantener el mensaje transaccional estándar `MSG-TIC-003`.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Ventana Modal de Confirmación `Borrar Ticket` (`SOLICITADO` $\rightarrow$ `ELIMINADO`)
* **Archivo local:** [`assets/soporte_ticket_modal_borrar_ticket_ticketera.png`](assets/soporte_ticket_modal_borrar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal centrada **`Borrar Ticket`** desplegada tras seleccionar la opción `Borrar` en un ticket con estado `SOLICITADO`. Presenta en la parte superior un ícono circular de fondo rosa suave con una papelera delineada en rojo, el botón **`X`** de cierre en la esquina superior derecha, el título **`Borrar Ticket`** en negrita y el texto de confirmación *"¿Está segura/o de hacer esto?"*. En la parte inferior contiene dos botones de igual ancho: **`Cancelar`** (secundario, fondo blanco con borde gris) a la izquierda y **`Borrar`** (primario destructivo, fondo rojo con texto blanco) a la derecha.
* **Comportamiento esperado en el nuevo sistema:** Mantener el modal de confirmación previa para evitar bajas accidentales, asegurando que al pulsar **`Borrar`** se ejecute de forma atómica la marca de baja lógica temporal, la actualización del estado del ticket a **`ELIMINADO`** (`RN-TIC-008`) y el registro en el Log de Movimientos (`RN-TIC-011`).

### Referencia Visual 02: Menú Contextual `+Acciones` con Opción `Borrar` en Fila `SOLICITADO` y Botón `Exportar Tickets`
* **Archivo local:** [`assets/soporte_ticket_listado_menu_acciones_ticketera.png`](assets/soporte_ticket_listado_menu_acciones_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la Bandeja Principal de Tickets donde se observan los dos disparadores principales de `HU-TIC-007`:
  1. En la esquina superior derecha del contenedor blanco de la tabla (encima del buscador `Buscar`), el botón **`Exportar Tickets`**.
  2. Sobre la fila del ticket `2240` (`T20261116-000008`, en estado **`SOLICITADO`**), el menú desplegable **`+Acciones`** abierto mostrando las opciones `Editar`, `Ver`, **`Borrar`** (resaltada en color rojo con ícono de papelera), `Ver Movimientos` y `Ver Comentarios`.
* **Comportamiento esperado en el nuevo sistema:** Conservar la opción **`Borrar`** dentro del menú `+Acciones` habilitada única y exclusivamente para tickets activos en estado **`SOLICITADO`** (`RN-TIC-008`), corrigiendo el defecto visual del sistema origen donde aparecía un ícono de papelera roja a la izquierda de las filas en estado `CERRADO` (`2243` y `2235`) y dentro del formulario `Editar Ticket`, de modo que ningún ticket fuera del estado `SOLICITADO` exhiba controles de eliminación.

### Referencia Visual 03: Bandeja Principal con Botón `Exportar Tickets` y Selección de Filas en Estado `SOLICITADO`
* **Archivo local:** [`assets/soporte_ticket_listado_1_ticketera.png`](assets/soporte_ticket_listado_1_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la vista general de la Bandeja Principal de Tickets con el botón **`Exportar Tickets`** en la cabecera de la grilla y las casillas de selección a la izquierda de cada fila en estado `SOLICITADO`, desde donde también se habilita la exportación de registros seleccionados con las 18 columnas del reporte.
* **Comportamiento esperado en el nuevo sistema:** Permitir la exportación ágil de las 18 columnas oficiales del reporte respetando los filtros aplicados y las reglas de visibilidad (`RN-TIC-010`), e informando al usuario mediante `MSG-TIC-009` cuando el archivo esté listo para descarga.

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se incorpora un selector de formato de descarga (`Excel .xlsx` vs. `CSV`) al presionar el botón `Exportar Tickets`.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets` (Acción `Borrar` en menú `+Acciones` y botón `Exportar Tickets` en Bandeja Principal)  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-007`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/eliminacion_logica_exportacion_tickets.md`](../../02_contexto/flujos/ticketera/eliminacion_logica_exportacion_tickets.md) (`FLUJO-TIC-SOP-BAJA-EXPORT`) y flujo de bandeja origen [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md) (`FLUJO-TIC-SOP-BANDEJA`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 7, `HU-TIC-007`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-008`, `RN-TIC-009`, `RN-TIC-010`, `RN-TIC-011`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
