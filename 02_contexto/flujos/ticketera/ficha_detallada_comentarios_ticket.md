# Flujo de Negocio: Ficha Detallada de Ticket, Descarga de Adjuntos, Comentarios de Proceso y Chat Colaborativo con Menciones

> **Código de Flujo:** `FLUJO-TIC-SOP-DETALLE`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-003`, `HU-TIC-001`, `HU-TIC-002`, `HU-TIC-004`, `HU-TIC-005`, `HU-TIC-006`, `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-18  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación de extremo a extremo para la **Consulta de la Ficha Detallada del Ticket (`Vista de Ticket`)**, la **Descarga Segura de Archivos Adjuntos agrupados por estado**, la revisión de la **Bitácora de Comentarios en el Proceso** y la interacción en el **Chat Colaborativo con Menciones (`@usuario`) y Reacciones** dentro del dominio **Ticketera**. Permite a los usuarios solicitantes, analistas de tickets y especialistas de soporte inspeccionar toda la información consolidada de una incidencia o requerimiento y mantener una conversación trazable alrededor de su resolución.

El flujo contempla tres vías complementarias de acceso desde la **Bandeja Principal de Tickets** (`HU-TIC-001`) o desde las notificaciones internas del sistema:
1. **Ventana Modal de Vista Rápida (`Vista de Ticket`):** Desplegada al accionar el ícono de visualización rápida en la fila del ticket o la opción `Ver` del menú `+Acciones`.
2. **Pantalla Dedicada de Detalle Completo:** Accesible para consulta enfocada del expediente del ticket, validando previamente el alcance de visibilidad jurisdiccional o la autoría del solicitante (`RN-TIC-010`).
3. **Pantalla Focalizada de Comentarios (`Comentarios de ticket`):** Accesible desde la opción `Ver Comentarios` del menú `+Acciones`, centrada exclusivamente en la sección de *Comentarios en el proceso* y en el muro de *Chat Colaborativo*.

Al cargar cualquiera de las vistas de detalle, el sistema presenta los **16 atributos informativos de cabecera y métricas de tiempo** (incluyendo el *Tiempo estimado de atención*, el *Tiempo dedicado para la atención* y el cálculo dinámico en línea del *Tiempo Transcurrido desde aprobación* según `RN-TIC-009`), lista los **Adjuntos** indicando el estado del ticket en el que fueron cargados y habilitando su apertura o descarga segura desde el almacenamiento cloud (`RN-TIC-012`), exhibe cronológicamente las tarjetas de **Comentarios en el proceso** generadas durante las transiciones del ciclo de vida (`HU-TIC-004`, `HU-TIC-005`, `HU-TIC-006`), y provee en la parte inferior el componente de **Muro de Comentarios Colaborativos**, donde los actores pueden redactar mensajes, etiquetar a otros operadores mediante `@usuario` —disparando una notificación inmediata al usuario mencionado según `RN-TIC-013`— y agregar reacciones.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Solicitante (Gestor de Obra / Gestor TDP)** | Humano (Operación) | Consulta la ficha detallada de sus tickets reportados (o aquellos dentro de su alcance), verifica tiempos y comentarios de proceso, descarga sustentos adjuntos y participa en el muro colaborativo respondiendo consultas o mencionando a especialistas/analistas. |
| **Analista de Tickets** | Humano (Triaje y Control) | Inspecciona la descripción completa, clasificación taxonómica, etiquetas, adjuntos y tiempos del ticket para fundamentar decisiones de triaje, seguimiento de SLA, observación o cierre, e interactúa en el muro de comentarios con menciones. |
| **Especialista de Soporte (Usuario Asignado)** | Humano (Resolución Técnica) | Revisa el detalle técnico del caso, descarga los archivos de evidencia del solicitante, verifica las observaciones de control de calidad en *Comentarios en el proceso* y solicita precisiones en el chat colaborativo mediante `@menciones`. |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Verifica el alcance de visibilidad (`RN-TIC-010`), consolida los datos generales y etiquetas, calcula el *Tiempo Transcurrido desde aprobación* (`RN-TIC-009`), organiza los adjuntos y comentarios de proceso por estado (`RN-TIC-012`) y procesa las publicaciones y reacciones del chat. |
| **Repositorio de Almacenamiento Cloud y Servicio de Notificaciones** | Sistemas Integrados | Suministra enlaces seguros de apertura/descarga para los archivos adjuntos (`RN-TIC-012`) y despacha notificaciones internas y por correo electrónico cuando un usuario es mencionado (`@usuario`) en un comentario colaborativo (`RN-TIC-013`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión autenticada activa y permisos vigentes de visualización de tickets (`HU-USR-001`, `RN-GLO-002`).
- El ticket a consultar debe existir en el sistema (creado previamente mediante `HU-TIC-002`) y encontrarse dentro del alcance de visibilidad del usuario autenticado: ya sea por ser el creador del ticket o por pertenecer a un módulo/submódulo autorizado en sus *Reglas de Visibilidad de Tickets* (`RN-TIC-010`, `HU-TIC-009`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Modal `Vista de Ticket`):** Clic sobre el ícono de vista rápida en la fila del ticket o selección de la opción **`Ver`** dentro del menú desplegable `+Acciones` en la Bandeja Principal de Tickets (`HU-TIC-001`).
- **Disparador 2 (Pantalla `Comentarios de ticket`):** Selección de la opción **`Ver Comentarios`** dentro del menú desplegable `+Acciones` en la Bandeja Principal de Tickets (`HU-TIC-001`).
- **Disparador 3 (Acceso desde Notificación):** Clic sobre el enlace de una notificación recibida en la campana interna (por creación, cambio de estado, apelación o mención `@usuario`), que dirige a la vista detallada del ticket.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Solicitud de Vista Detallada o Comentarios de Ticket"])
    end_close(["🔴 Fin: Consulta / Colaboración Concluida y Cierre de Vista"])
    end_deny(["🔴 Fin: Acceso Denegado por Fuera de Alcance de Visibilidad"])
    end_abort(["🔴 Fin: Aborto de Operación con Conservación de Vista"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Solicitante / Analista / Especialista)"]
            start_node --> dec_modo_vista{"¿Punto de entrada<br>seleccionado?"}
            step_revisar_ficha["Inspeccionar Ficha: 16 campos de cabecera, tiempos, etiquetas, adjuntos por estado y comentarios en el proceso"]
            step_revisar_solo_com["Inspeccionar vista focalizada: Comentarios en el proceso y muro de chat colaborativo"]
            dec_descargar{"¿Desea abrir o descargar<br>un archivo adjunto?"}
            step_clic_adjunto["Hacer clic sobre el enlace del archivo adjunto asociado a su estado"]
            dec_comentar{"¿Desea publicar comentario<br>colaborativo o reacción?"}
            step_redactar["Escribir en campo de comentario (con opción de mencionar @usuario) o seleccionar reacción y confirmar envío"]
            step_cerrar["Accionar botón Cerrar / X o retornar a la Bandeja Principal de Tickets"]
        end

        subgraph S2 ["2. Sistema Central (Control de Alcance, Cálculo de Tiempos y Renderizado)"]
            dec_modo_vista -- "Modal Ver / Vista Detallada" --> dec_visibilidad{"¿Ticket creado por el usuario<br>o dentro de sus Reglas de<br>Visibilidad? (RN-TIC-010)"}
            dec_modo_vista -- "Opción Ver Comentarios" --> dec_visibilidad
            dec_visibilidad -- "No (Acceso fuera de jurisdicción)" --> err_forbidden["Bloquear visualización del ticket y mostrar restricción de acceso"]
            err_forbidden --> end_deny

            dec_visibilidad -- "Sí (En Vista Completa / Modal)" --> step_cargar_datos["Cargar datos generales, taxonomía Panel-Módulo-Submódulo, SLA, Estado Actual y Etiquetas"]
            step_cargar_datos --> step_calc_tiempos["Recuperar Tiempo estimado y Tiempo dedicado, y calcular Tiempo Transcurrido desde aprobación (RN-TIC-009)"]
            step_calc_tiempos --> step_cargar_rel["Cargar lista de Adjuntos agrupados por Estado (RN-TIC-012), Comentarios en el proceso y Muro Colaborativo"]
            step_cargar_rel --> step_revisar_ficha

            dec_visibilidad -- "Sí (En Vista Comentarios de ticket)" --> step_cargar_com["Cargar tarjetas de Comentarios en el proceso (Fecha, Usuario, Estado, Comentario) y Muro Colaborativo"]
            step_cargar_com --> step_revisar_solo_com

            step_revisar_ficha --> dec_descargar
            dec_descargar -- "Sí" --> step_clic_adjunto
            dec_descargar -- "No" --> dec_comentar
            step_revisar_solo_com --> dec_comentar
        end

        subgraph S3 ["3. Almacenamiento Cloud y Servicio de Notificaciones"]
            step_clic_adjunto --> dec_archivo_ok{"¿Objeto disponible en<br>almacenamiento cloud?"}
            dec_archivo_ok -- "Sí" --> step_descarga_url["Generar enlace temporal seguro y abrir/descargar archivo adjunto (RN-TIC-012)"]
            dec_archivo_ok -- "No (Fallo)" --> err_storage["Notificar indisponibilidad temporal del archivo sin cerrar la ficha"]
            step_descarga_url --> dec_comentar
            err_storage --> dec_comentar

            dec_comentar -- "Sí" --> step_redactar
            step_redactar --> step_persist_com["Guardar comentario colaborativo o reacción en el muro del ticket"]
            step_persist_com --> dec_persist_ok{"¿Guardado exitoso?"}
            dec_persist_ok -- "No (Fallo)" --> step_abort["Ejecutar ABORT_CLEANUP: conservar texto en caja de comentario y alertar reintento"]
            step_abort --> end_abort

            dec_persist_ok -- "Sí" --> dec_tiene_mencion{"¿El comentario incluye<br>menciones @usuario?<br>(RN-TIC-013)"}
            dec_tiene_mencion -- "Sí" --> step_notif_mencion["Despachar notificación interna y correo (priorizando correo alternativo) a cada usuario mencionado"]
            dec_tiene_mencion -- "No" --> step_refrescar_muro["Refrescar en línea el muro de comentarios mostrando el nuevo mensaje o reacción"]
            step_notif_mencion --> step_refrescar_muro
            step_refrescar_muro --> step_cerrar

            dec_comentar -- "No" --> step_cerrar
            step_cerrar --> end_close
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Verificación de Alcance de Visibilidad (`RN-TIC-010`) y Apertura de la Vista Seleccionada
- **Actor Responsable:** Sistema Central / Módulo Transversal de Usuarios.
- **Acción Operativa:** Al solicitar el modal **`Vista de Ticket`**, la página de vista detallada o la pantalla **`Comentarios de ticket`**, el sistema verifica la sesión activa (`RN-GLO-002`) y comprueba que el usuario autenticado tenga autorización sobre el registro (`RN-TIC-010`):
  - Si el usuario tiene la restricción de visualizar únicamente sus propios tickets creados, el sistema valida que el usuario autenticado sea el **`Usuario Creación`** del ticket (corrigiendo el defecto del sistema anterior donde se bloqueaba la apertura en pestaña dedicada incluso al propio autor).
  - Si el usuario opera bajo *Reglas de Visibilidad de Tickets*, valida que el submódulo del ticket pertenezca a su alcance autorizado (o que sea el especialista asignado).
- **Tiempo Límite Estimado (Timeout):** 2 segundos.
- **Resultado en ÉXITO:** Se autoriza la lectura y se avanza al PASO 2.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Acceso Directo Fuera de Alcance)`: Si un usuario intenta acceder mediante ruta directa a un ticket ajeno fuera de su regla de visibilidad $\rightarrow$ El sistema deniega el acceso y redirige de forma segura a la Bandeja Principal de Tickets (`HU-TIC-001`).

### PASO 2: Presentación de Datos Generales, Métricas de Tiempo (`RN-TIC-009`), Adjuntos por Estado (`RN-TIC-012`) y Comentarios en el Proceso
- **Actor Responsable:** Sistema Central (Módulo Ticketera).
- **Acción Operativa:**
  1. **En Modal `Vista de Ticket` / Ficha Detallada Completa:** El sistema estructura la información en cuatro bloques verticales de solo lectura:
     - **Bloque A — Cabecera y Clasificación (Grilla de 2 columnas):** `Codigo` (`TYYYYMMDD-NNNNNN`), `Naturaleza` (`INCIDENCIA` / `REQUERIMIENTO`), `Panel`, `Modulo`, `Submodulo`, `SLA` (ej. `Nivel C`), `Titulo`, `Descripción`, `Fecha Creación` (`AAAA-MM-DD HH:mm:ss`), `Usuario Creación`, `Usuario Asignado` y `Estado Actual` (ej. `SOLICITADO`, `ATENDIDO`).
     - **Bloque B — Métricas de Tiempo y Etiquetas (Grilla de 2 columnas):** `Tiempo estimado de atencion` (registrado al iniciar soporte en `HU-TIC-005`), `Tiempo dedicado para la atencion` (registrado al terminar atención a revisión en `HU-TIC-005`), `Tiempo Transcurrido desde aprobación` (calculado dinámicamente conforme a `RN-TIC-009`) y `Etiquetas` asociadas al ticket.
     - **Bloque C — `Adjuntos` agrupados por Estado (`RN-TIC-012`):** Lista cada archivo adjunto cargado a lo largo del ciclo de vida del ticket mostrando su bloque con el campo **`Estado`** (el estado en el que se encontraba o al que transitó el ticket cuando se subió el archivo, ej. `SOLICITADO`, `SOPORTE`, `REVISION`) y debajo el enlace clicable con el nombre del archivo (ej. archivo `.xlsx` o `.png`). Si el ticket no posee adjuntos, la sección se muestra limpia sin bloques vacíos.
     - **Bloque D — `Comentarios en el proceso` (`RN-TIC-012`):** Lista en tarjetas apiladas los comentarios operativos capturados en los modales de cambio de estado (triaje, atención, observación, cierre o apelación). Cada tarjeta presenta en su fila superior tres columnas: **`Fecha`** (`AAAA-MM-DD HH:mm:ss`), **`Usuario`** (nombre completo del operador que ejecutó la transición) y **`Estado`** (estado alcanzado, ej. `ATENDIDO`, `REVISION`, `OBSERVADO`, `SOPORTE`, `ASIGNADO`), y en su fila inferior el **`Comentario`** registrado.
  2. **En Pantalla `Comentarios de ticket` (`+Acciones > Ver Comentarios`):** El sistema despliega una vista dedicada con miga de pan `Tickets > Ver` y título **`Comentarios de ticket`**, presentando directamente el bloque **`Comentarios en el proceso`** seguido en la parte inferior por el muro de chat colaborativo.
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** El usuario visualiza la totalidad del expediente del ticket y su trazabilidad de atención.

### PASO 3: Apertura o Descarga Segura de Archivos Adjuntos (`RN-TIC-012`)
- **Actor Responsable:** Usuario Operativo / Repositorio de Almacenamiento Cloud.
- **Acción Operativa:** Cuando el usuario hace clic sobre el enlace de cualquiera de los archivos listados en la sección **`Adjuntos`**, el sistema genera un enlace seguro de acceso al objeto en el repositorio cloud y abre o descarga el archivo en una nueva pestaña del navegador.
- **Tiempo Límite Estimado (Timeout):** 5 segundos para inicio de descarga.
- **Resultado en ÉXITO:** El usuario visualiza o descarga el archivo de sustento original conservando abierta la ficha del ticket.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Objeto No Disponible en Cloud)`: Si el archivo no responde o expiró el enlace temporal $\rightarrow$ El sistema muestra una alerta informativa sin cerrar el modal ni perder el contexto de la ficha.

### PASO 4: Interacción en el Muro de Chat Colaborativo, Menciones (`@usuario`) y Reacciones (`RN-TIC-012`, `RN-TIC-013`)
- **Actor Responsable:** Usuario Operativo / Sistema Central / Servicio de Notificaciones.
- **Acción Operativa:** En la sección inferior de la ficha (tanto en el modal `Vista de Ticket` como en la página `Comentarios de ticket`), el sistema presenta el componente de conversación colaborativa:
  1. Si aún no existen comentarios colaborativos, muestra el contenedor con el estado vacío informativo (*"Sin comentarios aún"* / `"No comments yet."`).
  2. El usuario dispone de la caja de entrada de texto (*"Escribe tu comentario..."* / `"Type your comment..."`) con soporte de autocompletado para mencionar a otros usuarios escribiendo `@` seguido del nombre del usuario (`@usuario`).
  3. Al publicar el comentario (o al reaccionar a un comentario existente del hilo):
     - El sistema persiste el comentario colaborativo vinculado al ticket y al autor con su fecha y hora.
     - Si el texto contiene una o más menciones `@usuario`, el sistema dispara automáticamente una notificación a cada usuario mencionado (`RN-TIC-013`), enviando correo electrónico a su dirección alternativa/operativa si tiene habilitada la recepción de correos o a su correo principal en caso contrario.
     - El hilo de conversación se actualiza en línea sin recargar toda la página.
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** El comentario colaborativo y sus menciones quedan publicados en el muro y los usuarios etiquetados son alertados.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo en Publicación de Comentario o Descarga)
- **Disparada por:** Error de red o fallo transitorio al intentar publicar un comentario colaborativo en el muro o al solicitar la descarga de un adjunto.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Revertir cualquier inserción incompleta del comentario colaborativo para evitar mensajes duplicados o truncos, y cancelar el envío de notificaciones de mención asociadas a dicho intento fallido.
  2. Preservar íntegramente el texto redactado por el usuario dentro de la caja de entrada de comentarios para que no pierda su mensaje y pueda reintentar el envío con un solo clic.
  3. Mantener abierta y estable la ventana modal `Vista de Ticket` o la página `Comentarios de ticket`, mostrando un aviso de error controlado.
- **Estado Observable Final:** Ficha detallada íntegra, sin comentarios corruptos y sin pérdida del texto digitado por el usuario.

---

## 7. Matriz de Estados y Transiciones de Negocio

La consulta de la **Ficha Detallada del Ticket**, la **Descarga de Adjuntos** y la publicación en el **Chat Colaborativo (`HU-TIC-003`)** son operaciones informativas y colaborativas que **no alteran ni mutan el `Estado Actual` del ticket**:

| Estado Actual del Ticket | Disponibilidad de `Vista de Ticket` y Descarga de Adjuntos | Visualización de `Comentarios en el proceso` | Interacción en Muro de Chat Colaborativo (`@menciones`) | Efecto sobre el `Estado Actual` del Ticket |
| :--- | :---: | :---: | :---: | :---: |
| **`SOLICITADO`** | Habilitada (Datos generales y adjuntos iniciales en estado `SOLICITADO`). | Muestra comentarios de apelaciones previas si el ticket fue reabierto. | Habilitada para aclaraciones tempranas entre solicitante y analistas. | **Sin cambio** (permanece en `SOLICITADO`). |
| **`EN ATENCIÓN` / `ASIGNADO`** | Habilitada (Muestra `Tiempo Transcurrido desde aprobación` en curso y especialista asignado). | Muestra el comentario de asignación registrado por el analista. | Habilitada para coordinación entre analista, especialista y solicitante. | **Sin cambio** (permanece en su estado activo). |
| **`SOPORTE` / `REVISIÓN` / `OBSERVADO`** | Habilitada (Muestra `Tiempo estimado`, `Tiempo dedicado`, `Tiempo Transcurrido` y adjuntos cargados en cada fase). | Muestra la bitácora acumulada de atención, envío a revisión y observaciones de calidad. | Habilitada para seguimiento técnico y respuesta a observaciones. | **Sin cambio** (permanece en su estado activo). |
| **`ATENDIDO` / `CERRADO`** | Habilitada (El `Tiempo Transcurrido` queda detenido en la fecha del último movimiento cuando está `ATENDIDO`). | Muestra el comentario final de atención o el motivo de rechazo en triaje. | Disponible para consulta del historial conversacional (o aclaraciones previas a una apelación). | **Sin cambio** (la reapertura solo ocurre vía `HU-TIC-006`). |
| **`ELIMINADO`** | Habilitada solo en modo auditoría/trazabilidad para perfiles autorizados. | Muestra el historial previo si existiera. | Solo lectura. | **Sin cambio** (permanece en `ELIMINADO`). |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Validación de Alcance y Autoría al Abrir la Ficha - `RN-TIC-010`):**
  - **Condición Positiva:** El usuario autenticado es el `Usuario Creación` del ticket, o es el `Usuario Asignado`, o el submódulo del ticket está comprendido en sus *Reglas de Visibilidad de Tickets* activas (o posee visibilidad global de soporte) $\rightarrow$ Se permite el acceso tanto al modal como a las páginas dedicadas de vista detallada y comentarios.
  - **Condición Negativa:** El ticket no pertenece al usuario ni a su jurisdicción de visibilidad $\rightarrow$ Se bloquea el acceso directo.
- **Compuerta D2 (Cálculo de `Tiempo Transcurrido desde aprobación` en la Ficha - `RN-TIC-009`):**
  - **Hito de Inicio:** Fecha y hora del movimiento en que el ticket pasó a `EN ATENCIÓN` (o a `ASIGNADO` si fue asignado directamente sin pasar por `EN ATENCIÓN`). Si aún está en `SOLICITADO` sin movimientos posteriores, el campo se presenta vacío.
  - **Hito de Corte:** Fecha y hora del último movimiento si el ticket ya tiene un movimiento en estado `ATENDIDO`; en caso contrario, se calcula dinámicamente contra la fecha y hora actual del sistema.
- **Compuerta D3 (Distinción entre `Comentarios en el proceso` y `Chat Colaborativo` - `RN-TIC-012`):**
  - **Comentarios en el proceso:** Son registros de solo lectura generados exclusivamente al ejecutar acciones de transición de estado (`HU-TIC-004`, `HU-TIC-005`, `HU-TIC-006`), mostrando `Fecha`, `Usuario`, `Estado` alcanzado y `Comentario`. En el nuevo sistema solo se exhiben tarjetas cuando el operador registró un comentario o hito relevante, evitando tarjetas con comentario vacío.
  - **Chat Colaborativo:** Es el muro inferior de conversación libre donde cualquier actor con acceso al ticket puede publicar mensajes, mencionar usuarios con `@` y reaccionar sin cambiar el estado del ticket.
- **Compuerta D4 (Despacho de Notificación por Mención `@usuario` - `RN-TIC-013`):**
  - **Condición Positiva:** Si el comentario colaborativo publicado incluye al menos una mención `@usuario` válida $\rightarrow$ El sistema notifica al usuario mencionado en el sistema y por correo electrónico (dirigido prioritariamente a su correo secundario/operativo si tiene activa la recepción de correos, o a su correo principal en su defecto).

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Relacionado | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Apertura desde Bandeja Principal** | Bandeja Principal de Tickets (`HU-TIC-001`, `FLUJO-TIC-SOP-BANDEJA`) | Identificador del ticket y modo de vista (`Ver` modal/detalle o `Ver Comentarios`) | Renderizado del modal `Vista de Ticket` o de la página `Comentarios de ticket` | Bloqueo si el ticket está fuera de alcance (`RN-TIC-010`) | Retornar a la bandeja principal mostrando aviso de permiso |
| **Lectura de Sustentos y Tiempos Registrados** | Flujos de Creación/Edición (`HU-TIC-002`), Triaje (`HU-TIC-004`), Atención (`HU-TIC-005`) y Apelación (`HU-TIC-006`) | Identificador del ticket | Datos generales, `Tiempo estimado`, `Tiempo dedicado`, `Etiquetas`, lista de `Adjuntos` por estado y `Comentarios en el proceso` | Campos opcionales vacíos si aún no se registran | Mostrar campos sin valor en blanco sin error visual |
| **Descarga de Archivo Adjunto** | Repositorio de Objetos Cloud (`RN-TIC-012`) | Ruta del archivo adjunto asociado al ticket y estado | Enlace temporal firmado para visualización o descarga en navegador | Alerta de archivo no disponible temporalmente | Mantener abierta la ficha del ticket permitiendo reintentar |
| **Notificación por Mención `@usuario`** | Servicio de Notificaciones Internas y Correo (`RN-TIC-013`) | Identificador del ticket, código, autor del comentario, texto y usuario(s) mencionado(s) | Alerta en campana interna y correo enviado al destinatario mencionado | Encolamiento de reintento asíncrono de notificación | Confirmar publicación del comentario en el muro sin bloquear al autor |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Borrador de comentario colaborativo en caja de texto | Paso 4 | `ABORT_CLEANUP` | Se conserva en la interfaz del cliente para reintento sin insertar registro parcial en base de datos |
| Notificación pendiente por mención `@usuario` en transacción fallida | Paso 4 | `ABORT_CLEANUP` | Cancelación del despacho de notificación si el comentario no llegó a persistirse |
| Ventana modal `Vista de Ticket` activa | Paso 2 | Botón `Cerrar` / Icono `X` | Cierre limpio del contenedor modal liberando referencias en memoria y retornando el foco a la grilla (`HU-TIC-001`) |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Visualización Integral en Modal Vista de Ticket` | Usuario hace clic en el ícono de vista o en `+Acciones > Ver` sobre un ticket de la bandeja. | Se abre el modal `Vista de Ticket` mostrando los 16 campos de cabecera y tiempos (`Codigo`, `Naturaleza`, `Panel`, `Modulo`, `Submodulo`, `SLA`, `Titulo`, `Descripción`, `Fecha Creación`, `Usuario Creación`, `Usuario Asignado`, `Estado Actual`, `Tiempo estimado`, `Tiempo dedicado`, `Tiempo Transcurrido desde aprobación`, `Etiquetas`), la sección `Adjuntos`, `Comentarios en el proceso`, el muro colaborativo y el botón `Cerrar`. | Todos los campos coinciden con el registro del ticket y sus movimientos. |
| `TC-02: Descarga de Archivos Adjuntos Agrupados por Estado (RN-TIC-012)` | Usuario visualiza un ticket con adjuntos cargados en `SOLICITADO` y en etapas posteriores, y hace clic sobre el nombre de un archivo (`.xlsx`, `.png`, `.pdf`). | Cada adjunto muestra explícitamente el `Estado` en el que fue subido y al hacer clic sobre su enlace se abre o descarga de forma segura desde el almacenamiento cloud. | Apertura/descarga exitosa del archivo íntegro sin abandonar ni romper la ficha del ticket. |
| `TC-03: Bitácora de Comentarios en el Proceso y Pantalla Comentarios de ticket` | Usuario accede a `Vista de Ticket` o a `+Acciones > Ver Comentarios` en un ticket que transitó por `ASIGNADO`, `SOPORTE`, `REVISION`, `OBSERVADO` y `ATENDIDO`. | La sección `Comentarios en el proceso` lista las tarjetas cronológicas mostrando en cada una `Fecha`, `Usuario`, `Estado` alcanzado y `Comentario`. | Trazabilidad completa de los comentarios de transición de estado en orden cronológico descendente. |
| `TC-04: Publicación de Comentario Colaborativo con Mención @usuario (RN-TIC-012 / RN-TIC-013)` | Usuario escribe un mensaje en la caja de comentarios etiquetando a otro operador con `@usuario` y lo publica. | El comentario aparece inmediatamente en el muro colaborativo del ticket y el usuario mencionado recibe la notificación interna y por correo electrónico (en su correo alternativo si lo tiene activo). | Comentario persistido en el hilo y notificación entregada al usuario mencionado. |
| `TC-05: Control de Alcance de Visibilidad para Creador y Jurisdicción (RN-TIC-010)` | Un solicitante con restricción de ver solo sus tickets abre la vista detallada de su propio ticket vs. intenta abrir por ruta directa un ticket ajeno. | Permite abrir sin errores la vista detallada y de comentarios de su propio ticket, y bloquea con mensaje de autorización cualquier intento de abrir un ticket ajeno fuera de su alcance. | Acceso garantizado al propio creador y bloqueo efectivo de tickets ajenos. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | En el sistema anterior, al abrir la página dedicada de vista de ticket para un usuario con permiso de ver solo sus propios tickets, un defecto de programación bloqueaba la pantalla incluso si el usuario era el creador del ticket. En el nuevo sistema se corrige para permitir siempre al creador ver la ficha completa de sus propios tickets (`RN-TIC-010`). | Verificado en el análisis forense del sistema origen y catálogo de reglas (`RN-TIC-010`). | Si se replicara el bloqueo defectuoso del legado, los solicitantes no podrían abrir enlaces directos a sus propios tickets desde correos o notificaciones. |
| S-2 | En la sección `Comentarios en el proceso`, el sistema anterior creaba tarjetas con el campo `Comentario` vacío cuando el operador no escribía texto opcional en los modales de cambio de estado. En el nuevo sistema se evita insertar registros vacíos en los nuevos movimientos, preservando los históricos migrados. | Verificado en la captura `soporte_ticket_modal_vista_ticket_comentarios_movimiento_ticketera.png` y regla `RN-TIC-006`. | Ruido visual en la bitácora de comentarios de proceso si se siguen generando tarjetas vacías cuando ya existe el Log de Movimientos (`HU-TIC-008`) para registrar cambios de estado sin comentario. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si en la sección **`Adjuntos`** de la ficha detallada, además de mostrar el nombre del archivo almacenado y el `Estado` en que fue subido, se desea mostrar el nombre original del archivo subido por el usuario, su fecha/hora de carga y el nombre del usuario que lo adjuntó.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si el muro de **Chat Colaborativo** debe permanecer abierto para nuevos comentarios cuando el ticket ya se encuentra en estado `ATENDIDO` o `CERRADO`, o si en dichos estados finales el muro debe pasar a modo solo lectura (exigiendo que cualquier reapertura se canalice formalmente mediante `Apelar atención` o `Apelar rechazo` en `HU-TIC-006`).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si en la sección **`Comentarios en el proceso`** se deben ocultar las tarjetas históricas que no tienen texto en el campo `Comentario` (dejando esa trazabilidad exclusivamente en `Ver Movimientos` de `HU-TIC-008`) o si se deben seguir mostrando todas las tarjetas históricas tal como en la captura actual.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | 1.0.0 | Creación y modelado E2E del flujo oficial de Ficha Detallada de Ticket, Descarga de Adjuntos por Estado (`RN-TIC-012`), Cálculo de Tiempos (`RN-TIC-009`), Comentarios en el Proceso y Chat Colaborativo con Menciones `@usuario` (`RN-TIC-013`) para `HU-TIC-003`. | Workflow Architect (`pipeline-borradores`) |
