---
id: HU-TIC-003
title: Ficha Detallada de Ticket, Descarga de Adjuntos, Comentarios de Proceso y Chat Colaborativo con Menciones
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
  - HU-TIC-002
applicable_business_rules:
  - RN-TIC-009
  - RN-TIC-010
  - RN-TIC-012
  - RN-TIC-013
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-11-18  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-003`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Ficha Detallada de Ticket, Descarga de Adjuntos, Comentarios de Proceso y Chat Colaborativo con Menciones  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Modal `Vista de Ticket`, Vista Detallada de Ticket y Pantalla `Comentarios de ticket`)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Solicitante (Gestor de Obra / Gestor TDP)**: Para consultar la ficha integral de mis tickets reportados (o aquellos dentro de mi alcance), revisar sus tiempos de atención, descargar los archivos adjuntos, leer los comentarios registrados en cada etapa del proceso y conversar en el muro colaborativo mencionando con `@usuario` a los analistas o especialistas.  
  - Como **Analista de Tickets**: Para inspeccionar a fondo la descripción, clasificación taxonómica, política de SLA, etiquetas, tiempos, adjuntos por estado y bitácora de comentarios de un ticket antes de ejecutar acciones de triaje, observación o cierre, así como solicitar aclaraciones en el chat colaborativo.  
  - Como **Especialista de Soporte (Usuario Asignado)**: Para revisar los sustentos documentales cargados por el solicitante y las observaciones de control de calidad en cada estado del ticket, y mantener comunicación directa con el solicitante o el analista mediante comentarios colaborativos con menciones `@usuario` y reacciones.  
  *(✅ Roles verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Visualizar la **Ficha Detallada del Ticket** (tanto en ventana modal `Vista de Ticket` como en vista dedicada) con sus 16 atributos de cabecera y métricas de tiempo (`Tiempo estimado de atencion`, `Tiempo dedicado para la atencion` y `Tiempo Transcurrido desde aprobación`), abrir o descargar de forma segura los archivos de la sección **Adjuntos** identificados por el estado en que fueron subidos, consultar las tarjetas cronológicas de **Comentarios en el proceso** (tanto en la ficha completa como en la pantalla focalizada **Comentarios de ticket**) e interactuar en el muro de **Chat Colaborativo** publicando comentarios con menciones `@usuario` y reacciones.  
  *(✅ Elicitado a partir de las capturas reales del modal de vista, bitácora de comentarios de proceso y pantalla de comentarios).*
- **Valor / Beneficio (Para):** Centralizar en un expediente único y auditable toda la información descriptiva, documental, temporal y conversacional del ticket a lo largo de su ciclo de vida, facilitando la colaboración en línea entre solicitantes, analistas y especialistas con notificaciones automáticas por mención.  
  *(✅ Beneficio operativo y colaborativo establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez que un ticket ha sido registrado (`HU-TIC-002`) y aparece en la **Bandeja Principal de Tickets** (`HU-TIC-001`), los distintos actores operativos necesitan consultar su expediente completo sin alterar su estado. El sistema provee para ello la **Ficha Detallada del Ticket (`Vista de Ticket`)** y la vista focalizada **`Comentarios de ticket`**. En la ficha detallada se consolidan cuatro dimensiones clave del negocio:
  1. **Datos Generales, Taxonomía y Estado:** Código correlativo, Naturaleza, cascada *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*, política de SLA, Título, Descripción completa, Fecha y Usuario de Creación, Usuario Asignado, Estado Actual y Etiquetas.
  2. **Métricas de Tiempo de Atención:** Exhibe el `Tiempo estimado de atencion` (proyectado por soporte al iniciar atención), el `Tiempo dedicado para la atencion` (registrado al enviar a revisión) y el cálculo dinámico del `Tiempo Transcurrido desde aprobación` (`RN-TIC-009`).
  3. **Expediente de Adjuntos por Estado (`RN-TIC-012`):** Lista todos los archivos cargados en la creación o en las transiciones del ciclo de vida, indicando explícitamente el `Estado` del ticket al que corresponde cada archivo y permitiendo su apertura o descarga segura desde el almacenamiento cloud.
  4. **Doble Nivel de Comentarios (`RN-TIC-012` y `RN-TIC-013`):** Distingue claramente entre la bitácora estructurada de **`Comentarios en el proceso`** (tarjetas de solo lectura con `Fecha`, `Usuario`, `Estado` y `Comentario` capturadas durante las acciones de cambio de estado) y el muro inferior de **Chat Colaborativo**, donde los participantes escriben mensajes libres, reaccionan y etiquetan a otros usuarios mediante `@usuario` disparando notificaciones automáticas.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario autenticado se encuentra en la **Bandeja Principal de Tickets** (`HU-TIC-001`) —o accede desde el enlace de una notificación recibida en la campana interna— y sobre una fila dentro de su alcance de visibilidad (`RN-TIC-010`):
  - Para abrir la **Ficha Detallada Completa (`Vista de Ticket`)**: Hace clic en el ícono de vista rápida (ojo) de la fila o despliega el menú **`+Acciones`** y selecciona la opción **`Ver`**.
  - Para abrir la **Vista Focalizada de Comentarios (`Comentarios de ticket`)**: Despliega el menú **`+Acciones`** de la fila y selecciona la opción **`Ver Comentarios`**.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras consultar el expediente, descargar los archivos adjuntos o publicar un comentario colaborativo en el muro:
  1. Si el comentario publicado incluye una o más menciones `@usuario`, el sistema despacha de inmediato una notificación interna y un correo electrónico al usuario mencionado (priorizando su dirección de correo secundaria/operativa si tiene activa la recepción de correos, según `RN-TIC-013`).
  2. El usuario puede cerrar el modal mediante el botón **Cerrar** (o el ícono `X` superior derecho) o regresar desde la pantalla `Comentarios de ticket` hacia la **Bandeja Principal de Tickets** (`HU-TIC-001`) para ejecutar la acción transaccional que corresponda según su rol (`HU-TIC-004` Triaje, `HU-TIC-005` Atención Técnica, `HU-TIC-006` Apelación o `HU-TIC-007` Baja/Exportación).

- **Premisa de Estado Operativo:**  
  La consulta de la ficha detallada (`Vista de Ticket`), la pantalla `Comentarios de ticket`, la descarga de adjuntos y la publicación de mensajes o reacciones en el muro de chat colaborativo están disponibles para tickets en cualquier estado de su ciclo de vida (siempre que el ticket se encuentre dentro del alcance de visibilidad o autoría del usuario autenticado según `RN-TIC-010`) y **en ningún caso modifican el `Estado Actual` del ticket**.

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/ficha_detallada_comentarios_ticket.md`](../../02_contexto/flujos/ticketera/ficha_detallada_comentarios_ticket.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera: `Codigo`** | Texto informativo (Solo lectura) | No aplica | Muestra el código único correlativo diario del ticket con formato `TYYYYMMDD-NNNNNN` (ej. `T20261117-000006`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Naturaleza`** | Texto informativo (Solo lectura) | No aplica | Muestra la clasificación primaria del ticket (`INCIDENCIA` o `REQUERIMIENTO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Panel`** | Texto informativo (Solo lectura) | No aplica | Muestra el nombre del panel o plataforma de Nivel 1 al que pertenece el ticket (ej. `BUCLE - PEXT`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Modulo`** | Texto informativo (Solo lectura) | No aplica | Muestra el nombre del módulo o proceso de Nivel 2 asociado al ticket (ej. `CERTIFICACION OBRA`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Submodulo`** | Texto informativo (Solo lectura) | No aplica | Muestra el nombre del submódulo o casuística de Nivel 3 asociado al ticket (ej. `PROBLEMA CON WORKFLOW`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `SLA`** | Texto informativo (Solo lectura) | No aplica | Muestra la política de Acuerdo de Nivel de Servicio asignada al ticket (ej. `Nivel C`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Titulo`** | Texto informativo (Solo lectura) | No aplica | Muestra el resumen o título del ticket (ej. `MODIFICAR PO LICENCIA CON AUTORIZACION`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Descripción`** | Bloque de texto multilínea (Solo lectura) | No aplica | Muestra el detalle completo reportado en el ticket (ej. `Hola se requiere modificar las siguientes partidas en la PO licencia.`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Fecha Creación`** | Fecha y hora (Solo lectura, `AAAA-MM-DD HH:mm:ss`) | No aplica | Muestra la fecha y hora exacta en que fue creado el ticket (ej. `2026-11-17 14:43:52`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Usuario Creación`** | Texto informativo (Solo lectura) | No aplica | Muestra el nombre completo del usuario solicitante que registró el ticket (ej. `HECTOR HERBAS`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Usuario Asignado`** | Texto informativo (Solo lectura) | No aplica | Muestra el nombre completo del especialista de soporte asignado al ticket; se presenta en blanco si el ticket aún no tiene especialista asignado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Cabecera: `Estado Actual`** | Texto informativo (Solo lectura) | No aplica | Muestra la situación operativa vigente del ticket dentro de los 9 estados del dominio (ej. `SOLICITADO`, `ATENDIDO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Métrica: `Tiempo estimado de atencion`** | Texto informativo (Solo lectura) | No aplica | Muestra la duración estimada registrada por el especialista al iniciar la atención técnica del ticket (`ASIGNADO` $\rightarrow$ `SOPORTE` en `HU-TIC-005`). Permanece en blanco antes de dicha etapa. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Métrica: `Tiempo dedicado para la atencion`** | Texto informativo (Solo lectura) | No aplica | Muestra la duración real invertida registrada por el especialista al terminar la atención y pasar a revisión (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN` en `HU-TIC-005`). Permanece en blanco antes de dicha etapa. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Métrica: `Tiempo Transcurrido desde aprobación`** | Texto calculado dinámicamente (Solo lectura) | No aplica | Calcula y exhibe el lapso transcurrido desde que el ticket ingresó a `EN ATENCIÓN` (o desde `ASIGNADO` si nació asignado) hasta la fecha de su último movimiento si ya está `ATENDIDO`, o hasta la fecha y hora actual si continúa en curso (`RN-TIC-009`). Permanece en blanco mientras está en `SOLICITADO` sin aprobación previa. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png` y verificado con `RN-TIC-009`). |
| **Clasificación: `Etiquetas`** | Texto informativo / Lista de etiquetas (Solo lectura) | No aplica | Muestra las etiquetas de clasificación asociadas al ticket durante su creación o edición (`HU-TIC-002`); permanece en blanco si el ticket no tiene etiquetas. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Sección `Adjuntos` — Subcampo `Estado`** | Texto informativo por cada archivo adjunto | No aplica | Indica el estado del ticket en el cual fue cargado dicho archivo adjunto (ej. `SOLICITADO`, `SOPORTE`, `REVISION`), conforme a `RN-TIC-012`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png`). |
| **Sección `Adjuntos` — Enlace de Archivo Descargable** | Hipervínculo de descarga / apertura en nueva pestaña | No aplica | Muestra el identificador/nombre del archivo con su extensión (ej. `01M7NGK17ZWWYT6K03PCV52ZXF.xlsx`, `01M7NGK192APZKAFXWZ5RXN7BZ.png`) en color de enlace interactivo; al hacer clic abre o descarga el archivo de forma segura desde el almacenamiento cloud (`RN-TIC-012`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el sistema actual el enlace muestra el nombre generado en el repositorio (`01M7NGK...xlsx`). Confirmar si en el nuevo sistema se desea mostrar el nombre original del archivo subido por el usuario junto con la fecha y el autor de la carga. |
| **Sección `Comentarios en el proceso` — Tarjetas de Bitácora** | Lista de tarjetas informativas de 4 campos (`Fecha`, `Usuario`, `Estado`, `Comentario`) | No aplica | Presenta en orden cronológico descendente (del más reciente al más antiguo) los comentarios capturados durante las transiciones de estado del ticket (`HU-TIC-004`, `HU-TIC-005`, `HU-TIC-006`). Cada tarjeta exhibe: `Fecha` (`AAAA-MM-DD HH:mm:ss`), `Usuario` ejecutor (ej. `Andrew Ipanaque`), `Estado` alcanzado (ej. `ATENDIDO`, `REVISION`, `OBSERVADO`, `SOPORTE`, `ASIGNADO`) y el texto de `Comentario` (ej. `ticket atendido.`, `falto agregar datos.`, `atender`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En `assets/soporte_ticket_modal_vista_ticket_comentarios_movimiento_ticketera.png` se observan tarjetas donde el operador no escribió comentario en el modal y el campo `Comentario` aparece vacío. Confirmar que en el nuevo sistema solo se generen tarjetas en `Comentarios en el proceso` cuando exista texto de comentario, ya que el cambio de estado sin comentario ya queda registrado en `Ver Movimientos` (`HU-TIC-008`). |
| **Muro de Chat Colaborativo — Caja de Comentario y Menciones (`@usuario`)** | Editor de comentarios con autocompletado de menciones `@` y reacciones | **Sí** (al publicar un comentario en el muro) | Ubicado en la parte inferior tanto del modal `Vista de Ticket` como de la pantalla `Comentarios de ticket`. Muestra el placeholder de entrada (*"Escribe tu comentario..."* / `"Type your comment..."`) y el listado de mensajes colaborativos (o el estado vacío *"Sin comentarios aún"* / `"No comments yet."`). Permite mencionar usuarios con `@usuario` (disparando notificación según `RN-TIC-013`) y agregar reacciones. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar que las etiquetas del componente de comentarios colaborativos (`"Type your comment..."` y `"No comments yet."` visibles en inglés en las capturas actuales) se presenten traducidas al español en el nuevo sistema (*"Escribe tu comentario..."* y *"Aún no hay comentarios."*), y precisar si los comentarios publicados en el chat pueden editarse o eliminarse por su autor. |
| **Botón Inferior / Superior de Cierre (`Cerrar` / `X`)** | Botón de acción secundario | No | Cierra la ventana modal `Vista de Ticket` y devuelve al usuario a la Bandeja Principal de Tickets (`HU-TIC-001`). En la página dedicada `Comentarios de ticket`, la navegación se realiza mediante la miga de pan superior `Tickets > Ver` o el menú lateral. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_vista_ticket_ticketera.png` y `assets/soporte_ticket_vista_comentarios_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La consulta, paginación y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - Los formularios de **Crear Ticket** y **Editar Ticket**, así como la carga inicial de adjuntos y etiquetas (cubierto en `HU-TIC-002`).
> - Los modales transaccionales que originan cambios de estado y capturan comentarios de proceso: **Triaje — Aprobar, Rechazar y Asignar** (`HU-TIC-004`), **Atención Técnica — Atender, Terminar Atención, Observar y Cerrar** (`HU-TIC-005`) y **Apelación de Rechazo / Apelación de Atención** (`HU-TIC-006`).
> - La **Baja Lógica (`Borrar`)** y la **Exportación del Reporte de Tickets** (cubierto en `HU-TIC-007`).
> - La bandeja global y la pantalla dedicada de línea de tiempo del **Log de Movimientos de Ticket (`Ver Movimientos`)** (cubierto en `HU-TIC-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-009`** | **Algoritmo de Cálculo de Tiempo Transcurrido desde Aprobación** | El campo `Tiempo Transcurrido desde aprobación` exhibido en la ficha detallada del ticket se calcula tomando como fecha de inicio el movimiento en que el ticket pasó a `EN ATENCIÓN` (o a `ASIGNADO` si fue asignado directamente sin pasar por `EN ATENCIÓN`), y como fecha de corte la fecha y hora del último movimiento si el ticket ya cuenta con un movimiento en estado `ATENDIDO`, o la fecha y hora actual del sistema si continúa en atención. | ✅ Validado en el catálogo oficial de reglas y en la ficha `Vista de Ticket`. |
| **`RN-TIC-010`** | **Filtrado y Control de Visibilidad de Tickets por Creador y por Reglas de Alcance Jerárquico** | El acceso a la ficha detallada (`Vista de Ticket`) y a la pantalla `Comentarios de ticket` valida que el ticket pertenezca al alcance del usuario autenticado: si el usuario posee la restricción de visualizar únicamente sus propios tickets creados, el sistema debe permitirle abrir y consultar siempre los tickets donde él sea el `Usuario Creación` y bloquear el acceso directo a tickets de otros creadores; si opera bajo Reglas de Visibilidad, valida que el submódulo del ticket esté dentro de su alcance autorizado. | ✅ Validado (incluyendo la corrección del bloqueo que impedía al creador abrir la página dedicada de su propio ticket en el sistema anterior). |
| **`RN-TIC-012`** | **Asociación de Archivos Adjuntos y Comentarios de Proceso por Estado del Ticket** | Todo archivo adjunto cargado en la creación o en las transiciones del ciclo de vida se almacena y expone en la sección `Adjuntos` de la ficha detallada vinculado al `Estado` exacto en el que se encontraba o al que transitó el ticket, permitiendo su descarga segura desde almacenamiento cloud. Asimismo, distingue entre los `Comentarios en el proceso` (asociados a una transición de estado con `Fecha`, `Usuario`, `Estado` y `Comentario`) y los comentarios libres del muro colaborativo. | ⚠️ Confirmar si el muro de comentarios colaborativos debe bloquear nuevas publicaciones cuando el ticket se encuentre en estado `ATENDIDO`, `CERRADO` o `ELIMINADO`, o si debe mantenerse abierto para consultas posteriores. |
| **`RN-TIC-013`** | **Regla de Notificaciones Internas y Despacho de Correo en Menciones (`@usuario`)** | Cuando un usuario publica un comentario en el muro colaborativo del ticket incluyendo una mención (`@usuario`), el sistema envía automáticamente una notificación al usuario mencionado. Si el usuario destinatario tiene habilitada la recepción de correos y configurada su dirección de correo secundaria/operativa, el despacho por correo electrónico se dirige prioritariamente a dicha dirección secundaria; en caso contrario, utiliza su correo principal. | ✅ Validado en el catálogo oficial de reglas del dominio. |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | El `Estado Actual` mostrado en la cabecera de la ficha, así como los estados listados en cada bloque de `Adjuntos` y en cada tarjeta de `Comentarios en el proceso`, corresponden estrictamente a los estados oficiales de la máquina de estados del dominio. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Toda apertura de la ficha detallada, descarga de archivos adjuntos desde almacenamiento cloud y publicación o reacción en el muro de comentarios exige sesión autenticada activa y validación de permisos del usuario provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - Al publicar un comentario colaborativo en el muro del ticket, el mensaje se incorpora inmediatamente en el hilo de conversación y, si contiene una mención `@usuario`, dispara la notificación correspondiente al destinatario (`RN-TIC-013`).  
  *(La consulta de la ficha detallada y de `Comentarios en el proceso` es de lectura y no despliega alertas modales de éxito).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación intermedio para visualizar la ficha, descargar adjuntos o publicar un comentario en el muro colaborativo).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."* *(Aplicable cuando un usuario sin alcance intenta acceder por ruta directa a la ficha o comentarios de un ticket fuera de su visibilidad según `RN-TIC-010`).*
  - `MSG-TIC-013`: *"El archivo adjunto histórico solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* *(Aplicable de forma homóloga si un archivo adjunto del ticket no pudiera recuperarse temporalmente desde el almacenamiento cloud).*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Confirmar el texto en español que debe mostrarse como estado vacío del muro colaborativo cuando el ticket aún no tiene comentarios publicados (reemplazando el texto en inglés `"No comments yet."` por *"Aún no hay comentarios registrados en este ticket."*).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal `Vista de Ticket` — Datos Generales, Métricas de Tiempo, Adjuntos por Estado y Muro de Comentarios
* **Archivo local:** [`assets/soporte_ticket_modal_vista_ticket_ticketera.png`](assets/soporte_ticket_modal_vista_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Vista de Ticket`** abierta sobre un ticket en estado `SOLICITADO`. En la parte superior exhibe en una grilla de dos columnas los 16 atributos del ticket: `Codigo` (`T20261117-000006`), `Naturaleza` (`INCIDENCIA`), `Panel` (`BUCLE - PEXT`), `Modulo` (`CERTIFICACION OBRA`), `Submodulo` (`PROBLEMA CON WORKFLOW`), `SLA` (`Nivel C`), `Titulo` (`MODIFICAR PO LICENCIA CON AUTORIZACION`), `Descripción` (`Hola se requiere modificar las siguientes partidas en la PO licencia.`), `Fecha Creación` (`2026-11-17 14:43:52`), `Usuario Creación` (`HECTOR HERBAS`), `Usuario Asignado` (en blanco), `Estado Actual` (`SOLICITADO`), `Tiempo estimado de atencion` (en blanco), `Tiempo dedicado para la atencion` (en blanco), `Tiempo Transcurrido desde aprobación` (en blanco por estar aún en `SOLICITADO`) y `Etiquetas` (en blanco). Debajo se presenta la sección **`Adjuntos`**, donde cada archivo se agrupa mostrando la etiqueta **`Estado`** (`SOLICITADO`) y el enlace descargable en color turquesa (`01M7NGK17ZWWYT6K03PCV52ZXF.xlsx` y `01M7NGK192APZKAFXWZ5RXN7BZ.png`). Finalmente, muestra el encabezado **`Comentarios en el proceso`**, la caja de entrada del muro colaborativo (`"Type your comment..."`), el contenedor de mensajes (`"No comments yet."`) y el botón inferior **`Cerrar`**.
* **Comportamiento esperado en el nuevo sistema:** Conservar la vista consolidada de los 16 campos de cabecera y tiempos, la descarga segura de cada archivo adjunto asociado a su estado mediante enlaces temporales firmados desde almacenamiento cloud y el muro colaborativo inferior traducido íntegramente al español.

### Referencia Visual 02: Sección `Comentarios en el proceso` dentro del Modal `Vista de Ticket` con Historial de Transiciones
* **Archivo local:** [`assets/soporte_ticket_modal_vista_ticket_comentarios_movimiento_ticketera.png`](assets/soporte_ticket_modal_vista_ticket_comentarios_movimiento_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el desplazamiento inferior dentro del modal **`Vista de Ticket`** para un ticket que ya recorrió todo su flujo de atención hasta `ATENDIDO`. Bajo el título **`Comentarios en el proceso`** se listan 6 tarjetas cronológicas (ordenadas de la más reciente a la más antigua), cada una compuesta por tres columnas superiores (`Fecha`, `Usuario`, `Estado`) y la fila inferior `Comentario`:
  1. `2026-11-17 15:07:12` | `Andrew Ipanaque` | `ATENDIDO` | Comentario: `ticket atendido.`
  2. `2026-11-17 15:06:47` | `Andrew Ipanaque` | `REVISION` | Comentario: *(en blanco)*
  3. `2026-11-17 15:06:40` | `Andrew Ipanaque` | `OBSERVADO` | Comentario: `falto agregar datos.`
  4. `2026-11-17 15:05:47` | `Andrew Ipanaque` | `REVISION` | Comentario: *(en blanco)*
  5. `2026-11-17 15:05:04` | `Andrew Ipanaque` | `SOPORTE` | Comentario: *(en blanco)*
  6. `2026-11-17 15:04:02` | `Andrew Ipanaque` | `ASIGNADO` | Comentario: `atender`
  Debajo de las tarjetas de proceso se mantiene disponible la caja de comentarios colaborativos y el botón **`Cerrar`**.
* **Comportamiento esperado en el nuevo sistema:** Presentar las tarjetas de `Comentarios en el proceso` con su fecha, usuario, estado y comentario en orden cronológico descendente, evitando generar nuevas tarjetas vacías cuando el operador no ingrese texto de comentario en los modales de cambio de estado.

### Referencia Visual 03: Pantalla Dedicada `Comentarios de ticket` (`+Acciones > Ver Comentarios`)
* **Archivo local:** [`assets/soporte_ticket_vista_comentarios_ticketera.png`](assets/soporte_ticket_vista_comentarios_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla dedicada **`Comentarios de ticket`** (con miga de pan superior `Tickets > Ver`), a la cual se accede al seleccionar la opción **`Ver Comentarios`** desde el menú desplegable `+Acciones` de la Bandeja Principal de Tickets (`HU-TIC-001`). La vista presenta de forma focalizada y a ancho completo la sección **`Comentarios en el proceso`** con las tarjetas de `Fecha`, `Usuario`, `Estado` y `Comentario`, seguida en la parte inferior por el campo de texto del muro colaborativo para publicar comentarios con menciones `@usuario`.
* **Comportamiento esperado en el nuevo sistema:** Mantener el acceso directo desde `+Acciones > Ver Comentarios` hacia esta vista focalizada de conversación y bitácora de comentarios del ticket, sincronizada en tiempo real con los comentarios visibles dentro del modal `Vista de Ticket`.

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se define algún ajuste visual para diferenciar con mayor énfasis gráfico las tarjetas de `Comentarios en el proceso` respecto al hilo del `Chat Colaborativo`.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets` (Modal `Vista de Ticket`), `/panel/tickets/{record}/view-detailed` y `/panel/tickets/{record}/view-comments`  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-003`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/ficha_detallada_comentarios_ticket.md`](../../02_contexto/flujos/ticketera/ficha_detallada_comentarios_ticket.md) (`FLUJO-TIC-SOP-DETALLE`) y flujo de bandeja origen [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md) (`FLUJO-TIC-SOP-BANDEJA`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 3, `HU-TIC-003`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-009`, `RN-TIC-010`, `RN-TIC-012`, `RN-TIC-013`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
