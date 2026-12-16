---
id: HU-TIC-008
title: Consulta y Exportación del Log de Movimientos de Tickets y Línea de Tiempo por Ticket
epic: HL-TIC-002 - Trazabilidad de Movimientos y Reglas de Visibilidad de Tickets
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-011
  - RN-TIC-010
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-12-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador / fuentes verificadas.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-008`  
  *(✅ Identificado en la matriz del dominio y Story Map de la épica `HL-TIC-002`).*
- **Título de la Historia:** Consulta y Exportación del Log de Movimientos de Tickets y Línea de Tiempo por Ticket  
  *(✅ Definido en la matriz del dominio `ticketera`).*
- **Sistema Origen (Legacy):** SP Board (Módulo Soporte - Log Movimientos y Movimientos de Ticket)  
  *(✅ Identificado en el Story Map y capturas de pantalla reales).*
- **Módulo Funcional:** Soporte $\rightarrow$ Log Movimientos / Movimientos de ticket  
  *(✅ Módulo confirmado en menú lateral y migas de pan de las evidencias).*
- **Rol de Usuario (Como):** Analista de Tickets / Supervisor de Soporte (y Usuario Operativo autorizado en vista individual)  
  *(✅ Definido en la matriz del dominio y flujo oficial).*
- **Acción / Necesidad (Quiero):** Consultar en modo de solo lectura el historial global de cambios de estado de los tickets con filtros múltiples y exportación masiva, así como visualizar la línea de tiempo cronológica de movimientos de un ticket específico  
  *(✅ Extraído del Story Map y flujo oficial).*
- **Valor / Beneficio (Para):** Garantizar la trazabilidad funcional e inmutable de cada transición de estado en el ciclo de atención de tickets y facilitar la auditoría operativa sin riesgo de alteración manual de registros  
  *(✅ Alineado al objetivo macro de la épica `HL-TIC-002` y regla `RN-TIC-011`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Cada vez que un ticket es creado o cambia de estado durante su ciclo de atención (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`), el sistema registra automáticamente un movimiento con el código del ticket, el usuario ejecutor, el estado alcanzado y la fecha y hora exacta. Actualmente existen dos vistas para consultar esta bitácora: la bandeja global **Log Movimientos** (con filtros y exportación) y la vista **Movimientos de ticket** (línea de tiempo por ticket). Sin embargo, en el sistema origen la bandeja global exponía erróneamente el botón *Crear Log Movimientos*, lo cual rompe la inmutabilidad del historial y debe eliminarse en el nuevo sistema (`RN-TIC-011`).  
  *(Flujo oficial de referencia: [log_movimientos_tickets.md](../../02_contexto/flujos/ticketera/log_movimientos_tickets.md))*
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa autenticado al sistema y navega por el menú lateral **Soporte $\rightarrow$ Log Movimientos** para la consulta global, o bien accede desde la **Bandeja Principal de Tickets (`HU-TIC-001`)** seleccionando la acción **Ver Movimientos** en la fila de un ticket específico.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario analiza la secuencia cronológica de estados en pantalla o descarga el archivo Excel/CSV exportado para auditoría operativa y seguimiento de tiempos de atención.

- **Premisa de Estado Operativo:**  
  Tanto la bandeja global **Log Movimientos** como la vista individual **Movimientos de ticket** operan estrictamente en modalidad **Solo Lectura (100% Inmutable)** (`RN-TIC-011`). No se permite crear, editar ni eliminar movimientos de forma manual bajo ningún perfil. Para acceder a la vista individual de un ticket, el usuario debe contar con permiso de visualización sobre dicho ticket según su alcance de visibilidad (`RN-TIC-010`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Casilla de Selección de Fila** *(Bandeja Global)* | Checkbox de selección individual y masiva | No | Permite seleccionar una, varias o todas las filas visibles de la grilla para acotar la exportación masiva. | ✅ Dato entregado. |
| **Ticket** *(Columna Bandeja Global)* | Texto / Solo lectura | **Sí** | Muestra el código correlativo único del ticket (ej. `T20261116-000012`). | ⚠️ Definir si al hacer clic en el código del ticket debe abrir su ficha detallada o copiar al portapapeles. |
| **Usuario** *(Columna Bandeja Global)* | Texto / Solo lectura | **Sí** | Muestra el nombre completo del usuario que ejecutó la creación o transición de estado del ticket. | ✅ Dato entregado. |
| **Estado** *(Columna Bandeja Global)* | Texto / Insignia de solo lectura | **Sí** | Muestra el estado operativo alcanzado por el ticket en el movimiento (ej. `SOLICITADO`, `EN ATENCIÓN`, `ATENDIDO`). | ✅ Dato entregado. |
| **Fecha** *(Columna Bandeja Global)* | Fecha y hora / Solo lectura (Ordenable) | **Sí** | Muestra la estampa de fecha y hora del movimiento (`YYYY-MM-DD HH:mm:ss`). Ordena la grilla por defecto en orden descendente (más reciente primero). | ✅ Dato entregado. |
| **Fecha Ult. Actualización** *(Columna Ocultable)* | Fecha y hora / Solo lectura (Selector de columnas) | No | Columna disponible en el selector de columnas configurables (oculta por defecto); muestra la fecha de última actualización del registro. | ✅ Dato entregado. |
| **Selector de Columnas** *(Bandeja Global)* | Botón desplegable con casillas | No | Permite mostrar u ocultar dinámicamente las columnas de la grilla (`Ticket`, `Usuario`, `Estado`, `Fecha`, `Fecha Ult. Actualización`). | ✅ Dato entregado. |
| **Filtro: Ticket** | Selector múltiple con búsqueda | No | Permite seleccionar uno o varios códigos de ticket para filtrar sus movimientos en la bandeja global. | ✅ Dato entregado. |
| **Filtro: Estado** | Selector múltiple | No | Permite seleccionar uno o varios estados del catálogo de estados de ticket para filtrar los movimientos. | ✅ Dato entregado. |
| **Filtro: Usuario** | Selector múltiple con búsqueda | No | Permite seleccionar uno o varios usuarios para consultar únicamente los movimientos ejecutados por ellos. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Precisar si se requiere además un filtro por rango de fechas (`Desde` / `Hasta`) en el panel de filtros. |
| **Botón Resetear los filtros** | Botón secundario / enlace de limpieza | No | Limpia todos los filtros activos en la bandeja global, reinicia el contador del ícono de filtro a `0` y recarga la grilla completa. | ✅ Dato entregado. |
| **Botón Exportar Log Movimientos** | Botón de acción en cabecera y selección | No | Exporta a Excel/CSV los registros seleccionados manualmente o, en ausencia de selección, todos los registros que cumplen con los filtros activos. Emite notificación de descarga (`MSG-TIC-009`). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar las columnas exactas del archivo exportado y si el delimitador CSV oficial seguirá siendo barra vertical o formato estándar Excel (`.xlsx`). |
| **Paginador de Grilla** | Selector de tamaño y navegación de páginas | **Sí** | Permite elegir cantidad de registros por página (`10` por defecto, `25`, `50`, etc.), muestra el rango visible y el total de resultados. | ✅ Dato entregado. |
| **Tarjetas de Línea de Tiempo** *(Vista Movimientos de ticket)* | Lista vertical de tarjetas colapsables (Solo lectura) | **Sí** | Presenta cada movimiento del ticket seleccionado ordenado del más reciente al más antiguo. Cada tarjeta muestra el ícono de reloj, el **Estado** alcanzado, la **Fecha y hora** (`YYYY-MM-DD HH:mm:ss`), el botón expandir/colapsar y el **Usuario** ejecutor. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar qué información adicional debe mostrarse al expandir la tarjeta o si en el nuevo sistema se mantiene el detalle básico de estado, fecha y usuario. |

> 🚫 **Fuera de Alcance para esta HU:** Se excluye expresamente la creación, edición o eliminación manual de registros en el Log de Movimientos (el botón *Crear Log Movimientos* del sistema origen queda eliminado por completo conforme a `RN-TIC-011`). Asimismo, se excluyen los logs técnicos de auditoría de infraestructura o accesos HTTP (delegados a telemetría cloud) y la visualización de comentarios de proceso (cubierta en `HU-TIC-003`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Todo movimiento se genera automáticamente al crear un ticket o cambiar su estado operativo. La bandeja global y la línea de tiempo individual son estrictamente de solo lectura y exportación; queda prohibida la creación, edición o eliminación manual. | ✅ Validado. Confirmada la supresión del botón de creación manual del sistema origen. |
| **`RN-TIC-010`** | **Filtrado de Visibilidad por Creador y por Reglas de Alcance Jerárquico** | El acceso a la línea de tiempo de un ticket específico desde la Bandeja Principal respeta el alcance de visibilidad del usuario autenticado (tickets propios o submódulos autorizados). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Precisar si la bandeja global **Log Movimientos** es exclusiva para roles de supervisión/análisis o si, al habilitarse a otros perfiles, también debe filtrar sus filas por alcance de visibilidad (`RN-TIC-010`). |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | El acceso a la bandeja global de movimientos, a la exportación y a la línea de tiempo por ticket exige sesión activa y permiso vigente asignado al rol del usuario. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar qué roles exactos del dominio (`Solicitante`, `Analista de Tickets`, `Especialista de Soporte`, `Supervisor`) tendrán permiso para ver la bandeja global y exportar el log. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-TIC-009`  
  *Texto oficial:* *"Se completó la exportación del reporte de tickets. Puede descargar el archivo generado desde sus notificaciones."*
- **Mensaje de Confirmación (Modal):**  
  *No aplica* (operaciones de consulta en solo lectura y exportación directa sin mutación de datos).
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."* (Aplicable al estado vacío de la bandeja global cuando los filtros no arrojan movimientos).
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."* (Aplicable si se intenta acceder sin autorización).
- ⚠️ **Mensajes sugeridos faltantes:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Evaluar si se requiere un mensaje específico en `MSG-TIC` para indicar *"No se encontraron movimientos para los filtros aplicados"* o si se reutiliza `MSG-TIC-011`.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Global As-Is en Sistema Legacy (Log Movimientos)
* **Archivo local:** [`assets/soporte_log_movimientos_listado_ticketera.png`](assets/soporte_log_movimientos_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el menú lateral **Soporte $\rightarrow$ Log Movimientos**, migas de pan `Log Movimientos > Listado`, botón **Exportar Log Movimientos**, ícono de filtros con contador, selector de columnas, grilla paginada con columnas `Ticket`, `Usuario`, `Estado` y `Fecha` (ordenada descendente), y paginador inferior. Incluye el botón *Crear Log Movimientos* que se suprime en el nuevo sistema por regla de inmutabilidad (`RN-TIC-011`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la grilla de solo lectura con sus 3 filtros múltiples (`Ticket`, `Estado`, `Usuario`), selector de columnas y exportación masiva, eliminando por completo cualquier botón de creación, edición o borrado manual.

### Referencia Visual 02: Línea de Tiempo de Movimientos por Ticket Individual (As-Is)
* **Archivo local:** [`assets/soporte_ticket_vista_movimientos_ticketera.png`](assets/soporte_ticket_vista_movimientos_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla `Movimientos de ticket` accesible desde la acción **Ver Movimientos** de un ticket, presentando tarjetas colapsables en orden cronológico descendente con el estado alcanzado, fecha y hora exacta y nombre del usuario que realizó cada transición.
* **Comportamiento esperado en el nuevo sistema:** Conservar la vista cronológica descendente en modo 100% solo lectura respetando las reglas de visibilidad del ticket (`RN-TIC-010`).

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/ticket/ticket-movements` (Bandeja Global) y `/panel/tickets/{record}/movements` (Línea de Tiempo por Ticket)
- **Jira / Ticket Origen:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/log_movimientos_tickets.md`](../../02_contexto/flujos/ticketera/log_movimientos_tickets.md)
- **Matriz del Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv)
- **Glosario y Reglas de Negocio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md)
