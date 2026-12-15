# Reglas de Negocio: Dominio Ticketera (RN-TIC)

> **Prefijo Oficial:** `RN-TIC-XXX`  
> **Bounded Context:** `ticketera`  
> **Alcance:** Reglas funcionales verificadas que gobiernan la creación, numeración, clasificación jerárquica, ciclo de estados, cálculo de tiempos, visibilidad, notificaciones, catálogos maestros y consulta histórica del antiguo *Incident Board*.

---

### `RN-TIC-001`: SLA de Primer Contacto y Asociación por Submódulo
* **Descripción:** Todo submódulo del catálogo de soporte debe tener asociada una Política de SLA vigente (con tiempos de respuesta y resolución en minutos). Al crearse un ticket, si el usuario creador no posee el permiso especial para seleccionar manualmente una política de SLA o no especifica una, el sistema asigna automáticamente por defecto la política base (`Nivel C`).
* **Tipo:** Nivel de servicio (SLA) y regla de valor por defecto.
* **Mensaje Asociado:** `MSG-TIC-001`.

### `RN-TIC-002`: Generación de Código Correlativo Diario de Ticket y Valores Iniciales de Apertura
* **Descripción:** Al registrarse un nuevo ticket, el sistema genera de forma automática e inmutable el código único con el formato `TYYYYMMDD-NNNNNN` (prefijo `T`, fecha del día en 8 dígitos, guion y correlativo diario de 6 dígitos con ceros a la izquierda, reiniciando en `000001` cada día calendario y contabilizando incluso registros dados de baja lógica para evitar colisiones). Asimismo, registra automáticamente al usuario autenticado como creador, asigna prioridad inicial `MEDIA`, departamento base y estado inicial `SOLICITADO` —salvo que el creador con permiso de asignación directa designe un especialista responsable en el mismo acto de creación, en cuyo caso el ticket nace directamente en estado `ASIGNADO`—.
* **Tipo:** Regla de identificación única e inicialización transaccional.
* **Mensaje Asociado:** `MSG-TIC-002`.

### `RN-TIC-003`: Restricción de Naturaleza de Ticket según Permiso del Creador
* **Descripción:** En el formulario de creación de tickets, la selección de la Naturaleza está condicionada a los permisos del usuario autenticado: si el usuario no cuenta con el permiso explícito para crear requerimientos, el selector restringe las opciones exclusivamente a la naturaleza `INCIDENCIA`.
* **Tipo:** Autorización funcional / Control de acceso.
* **Mensaje Asociado:** `MSG-TIC-004`.

### `RN-TIC-004`: Dependencia Jerárquica Estricta en Cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)
* **Descripción:** Tanto en el formulario de creación/edición de tickets como en el panel de filtros de la bandeja principal y en el configurador de reglas de visibilidad, los selectores de clasificación operan en cascada estricta: la selección de un `Panel` limpia y recarga únicamente los `Módulos` activos pertenecientes a dicho panel ordenados por su secuencia configurada, y la selección de un `Módulo` limpia y recarga únicamente los `Submódulos` pertenecientes a dicho módulo.
* **Tipo:** Integridad taxonómica y consistencia de interfaz.

### `RN-TIC-005`: Máquina de Estados de Triaje, Aprobación, Rechazo y Asignación
* **Descripción:** Las transiciones de triaje sobre un ticket activo están gobernadas por su estado actual y los permisos del operador:
  1. **Aprobar Ticket (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`):** Disponible de forma individual o masiva únicamente para tickets activos en estado `SOLICITADO` cuando el operador posee permiso de aprobación.
  2. **Rechazar Ticket (`SOLICITADO` $\rightarrow$ `CERRADO`):** Disponible únicamente para tickets activos en estado `SOLICITADO` cuando el operador posee permiso de rechazo, permitiendo registrar comentario de motivo y archivo adjunto de sustento.
  3. **Asignar Ticket (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`):** Disponible únicamente cuando el ticket se encuentra en estado `EN ATENCIÓN` y el operador posee permiso de asignación, exigiendo seleccionar obligatoriamente un usuario que cuente con el rol de especialista asignable, además de permitir comentario y archivo adjunto.
* **Tipo:** Máquina de estados y control de flujo operativo.
* **Mensaje Asociado:** `MSG-TIC-003`, `MSG-TIC-006`, `MSG-TIC-008`.

### `RN-TIC-006`: Máquina de Estados de Atención Técnica, Revisión, Observación y Cierre Final
* **Descripción:** La fase de ejecución técnica y cierre de un ticket cumple las siguientes reglas de transición:
  1. **Atender Ticket (`ASIGNADO` $\rightarrow$ `SOPORTE`):** Disponible únicamente en estado `ASIGNADO` para operadores con permiso de atención. Asigna al usuario ejecutor como responsable del ticket, guarda el `Tiempo estimado de atención` y permite registrar comentario y adjunto.
  2. **Terminar Atención (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`):** Disponible cuando el ticket está en `SOPORTE` o fue `OBSERVADO`, guardando el `Tiempo dedicado para la atención`, comentario y archivo adjunto.
  3. **Observar Ticket (`REVISIÓN` $\rightarrow$ `OBSERVADO`):** Disponible únicamente cuando el ticket se encuentra en estado `REVISIÓN`, permitiendo devolverlo a soporte con comentario de observación y archivo adjunto.
  4. **Cerrar / Dar por Atendido (`Cualquier estado activo distinto de SOLICITADO y ATENDIDO` $\rightarrow$ `ATENDIDO`):** Disponible para operadores con permiso de cierre sobre tickets activos que ya superaron el estado `SOLICITADO` y aún no están en `ATENDIDO`, registrando comentario y archivo adjunto de cierre. La edición del formulario general del ticket queda bloqueada una vez alcanzado el estado `ATENDIDO`.
* **Tipo:** Máquina de estados y control de calidad de atención.
* **Mensaje Asociado:** `MSG-TIC-003`, `MSG-TIC-006`.

### `RN-TIC-007`: Regla de Apelación de Rechazo y Apelación de Atención (Reapertura Controlada)
* **Descripción:** El sistema habilita dos vías formales de reapertura bajo confirmación expresa y comentario obligatorio:
  1. **Apelar Rechazo (`CERRADO` $\rightarrow$ `SOLICITADO`):** Visible únicamente cuando el ticket está en estado `CERRADO` (rechazado) y el usuario posee el permiso de apelación de rechazo.
  2. **Apelar Atención (`ATENDIDO` $\rightarrow$ `SOLICITADO`):** Visible únicamente cuando el ticket está en estado `ATENDIDO` y el usuario posee el permiso de apelación de atención.
  En ambos casos, el sistema exige un comentario obligatorio de sustento, permite adjuntar evidencia documental, retorna el ticket al estado `SOLICITADO` y envía una notificación inmediata en el sistema a todos los usuarios con rol de Analista de Tickets incluyendo el motivo de la apelación.
* **Tipo:** Regla de excepción, reapertura y notificación.
* **Mensaje Asociado:** `MSG-TIC-007`.

### `RN-TIC-008`: Baja Lógica Restringida a Estado Solicitado y Sincronización de Estado Eliminado
* **Descripción:** La acción de eliminar (borrar) un ticket desde la bandeja solo está permitida cuando el ticket se encuentra en estado `SOLICITADO`. Al ejecutarse la baja lógica, el sistema conserva el registro histórico con marca de eliminación temporal y actualiza simultáneamente su estado operativo a `ELIMINADO`, permitiendo su trazabilidad en auditorías y métricas sin pérdida física de información.
* **Tipo:** Integridad de datos y baja lógica controlada.
* **Mensaje Asociado:** `MSG-TIC-008`.

### `RN-TIC-009`: Algoritmo de Cálculo de Tiempo Transcurrido desde Aprobación
* **Descripción:** El indicador `Tiempo Transcurrido` de un ticket se calcula a partir de su historial de movimientos de estado bajo la siguiente prelación:
  1. **Fecha de Inicio (`StartTime`):** Se toma la fecha y hora del movimiento en que el ticket pasó a estado `EN ATENCIÓN` (aprobado); si el ticket no pasó por dicho estado pero cuenta con movimiento en estado `ASIGNADO`, se toma la fecha y hora de su asignación.
  2. **Fecha de Corte (`EndTime`):** Si el ticket ya cuenta con un movimiento en estado `ATENDIDO`, el reloj se detiene en la fecha y hora de su último movimiento registrado; si aún no ha sido atendido, se calcula contra la fecha y hora actual del sistema.
* **Tipo:** Regla de cálculo de indicadores de gestión.

### `RN-TIC-010`: Filtrado de Visibilidad de Bandeja de Tickets por Creador y por Reglas de Alcance Jerárquico
* **Descripción:** La consulta de la bandeja principal de tickets aplica automáticamente el alcance de visibilidad del usuario autenticado combinando (mediante disyunción inclusiva cuando coexistan ambas condiciones):
  1. Si el usuario posee la restricción de visualizar únicamente sus propios tickets creados, se filtra por su identificador de usuario creador (y se restringe el acceso directo por URL a fichas ajenas).
  2. Si existen Reglas de Visibilidad activas que coincidan con el usuario, con alguno de sus roles o con alguno de sus permisos asignados, el sistema resuelve la lista de submódulos autorizados (incluyendo todos los submódulos hijos de los módulos autorizados) y filtra la bandeja por dichos submódulos. Si el usuario no tiene restricción de creador ni reglas de visibilidad específicas configuradas, visualiza el universo general según su rol de soporte.
* **Tipo:** Seguridad de datos / Alcance de visibilidad por jurisdicción.
* **Mensaje Asociado:** `MSG-TIC-010`.

### `RN-TIC-011`: Registro Automático e Inmutabilidad del Log de Movimientos de Estado
* **Descripción:** Cada vez que un ticket es creado o experimenta un cambio en su estado operativo, el sistema inserta de manera automática y atómica un registro en el Log de Movimientos asociando el ticket, el nuevo estado alcanzado, el usuario autenticado que ejecutó la acción y la estampa de tiempo. La bandeja y línea de tiempo de Log de Movimientos son estrictamente de solo lectura y exportación, quedando prohibida la creación, edición o eliminación manual de movimientos.
* **Tipo:** Trazabilidad e inmutabilidad de auditoría de negocio.

### `RN-TIC-012`: Validación de Archivos Adjuntos y Asociación por Estado del Ticket
* **Descripción:** Todo archivo cargado en la creación del ticket (máximo 5 archivos iniciales) o durante las acciones del ciclo de vida (rechazar, asignar, atender, terminar atención, observar, cerrar, apelar) se almacena en el repositorio de objetos cloud bajo el estado exacto en el que se encontraba o al que transitó el ticket y vinculado al usuario que lo subió. Solo se admiten archivos de imagen, comprimidos (`.zip`, `.rar`), documentos PDF y ofimática (Word, Excel, PowerPoint) con un peso máximo de 50 MB por archivo. Si no se adjunta archivo en una acción opcional, no se genera registro vacío de adjunto.
* **Tipo:** Gestión documental y validación de seguridad de archivos.
* **Mensaje Asociado:** `MSG-TIC-005`.

### `RN-TIC-013`: Regla de Notificaciones Internas y Despacho de Correo con Dirección Alternativa
* **Descripción:** El sistema notifica los hitos clave del ticket tanto en la bandeja de notificaciones internas de la aplicación como por correo electrónico:
  1. **Al crearse en estado `SOLICITADO`:** Notifica en sistema y por correo al equipo de usuarios con rol `Analista de Tickets`.
  2. **Al pasar a `ATENDIDO` o `CERRADO`:** Notifica en sistema y por correo al usuario creador del ticket.
  3. **Al ser `APELADO`:** Notifica en sistema al equipo de `Analista de Tickets`.
  4. **Al ser mencionado (`@usuario`) en un comentario:** Notifica al usuario mencionado.
  Para el envío de correos electrónicos, si el usuario destinatario o en copia tiene habilitada la opción de recepción de correos y configurada su dirección de correo secundaria/operativa, el despacho se dirige prioritariamente a dicha dirección secundaria; en caso contrario, utiliza su correo principal.
* **Tipo:** Comunicación operativa e integración de notificaciones.

### `RN-TIC-014`: Alcance de Métricas del Dashboard Operativo y Agrupación Temporal en Zona Horaria Local
* **Descripción:** En el Dashboard principal de Ticketera:
  1. Las tarjetas de indicadores (*Total Tickets*, *Rechazados*, *Atendidos* y sus respectivos conteos de los últimos 7 días) muestran cifras globales únicamente si el usuario cuenta con el permiso de visualización total del widget; de lo contrario, calculan las métricas exclusivamente sobre los tickets creados por el propio usuario autenticado.
  2. El gráfico comparativo de barras (*Tickets por estado actual*) agrupa las series por la zona horaria oficial de operación (`America/Lima`) según el filtro activo: por hora del día (`00:00` a `23:00`) para *Hoy*, por día de la semana (*Lunes* a *Domingo*) para *Última semana*, por día del mes (`1` a `28/31`) para *Último mes*, y por mes (`Enero` a `Diciembre`) para *Este año*.
* **Tipo:** Regla analítica y de visualización de indicadores.

### `RN-TIC-015`: Inmutabilidad Estricta en la Consulta Histórica de Incident Board Antiguo (`Obra 2.0`)
* **Descripción:** El módulo *Incident Board (Antiguo)* opera en el TO-BE bajo la regla de **Inmutabilidad Histórica Total (`100% Read-Only`)**. Debe exponer la totalidad de los incidentes históricos (`8,245` registros) y sus interacciones detalladas (`19,485` registros) para búsqueda, filtrado multicriterio, visualización de detalle, descarga segura de adjuntos desde almacenamiento cloud y exportación masiva a Excel/CSV, suprimiendo de forma definitiva cualquier botón o servicio de creación, edición o eliminación sobre las tablas históricas.
* **Tipo:** Invariante de arquitectura histórica Read-Only.
* **Mensaje Asociado:** `MSG-TIC-012`.

### `RN-TIC-016`: Preservación y Descarga Segura de Adjuntos del Histórico Incident Board
* **Descripción:** En la vista detallada de un incidente histórico del antiguo *Incident Board*, el sistema debe habilitar la descarga segura (mediante enlaces firmados temporales desde almacenamiento cloud AWS S3) tanto del `Adjunto Solicitante` y `Adjunto Respuesta` de la cabecera del incidente como de los archivos de evidencia asociados a cada registro de su historial de detalle, mostrando el control de descarga únicamente cuando exista archivo registrado.
* **Tipo:** Disponibilidad documental histórica y seguridad cloud.
* **Mensaje Asociado:** `MSG-TIC-013`.
