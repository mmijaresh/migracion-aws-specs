---
id: HU-TIC-004
title: "Triaje de Tickets: Aprobación (Individual y Masiva), Rechazo Directo y Asignación a Especialista"
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
  - HU-TIC-002
applicable_business_rules:
  - RN-TIC-005
  - RN-TIC-009
  - RN-TIC-011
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

- **Código / ID de Historia:** `HU-TIC-004`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Triaje de Tickets: Aprobación (Individual y Masiva), Rechazo Directo y Asignación a Especialista  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Acciones de Triaje en Bandeja Principal y Ventanas Modales `Aprobar Ticket`, `Rechazar Ticket` y `Asignar Ticket`)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Analista de Tickets**: Para evaluar los tickets entrantes en estado `SOLICITADO` dentro de la bandeja principal, aprobarlos de manera individual o masiva por lote (pasando a `EN ATENCIÓN`), rechazar aquellos improcedentes o mal formulados con comentario y archivo de sustento (pasando a `CERRADO`), y asignar los tickets aprobados en estado `EN ATENCIÓN` a un especialista de soporte responsable (pasando a `ASIGNADO`).  
  *(✅ Rol principal verificado en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Ejecutar desde la Bandeja Principal de Tickets las operaciones transaccionales de triaje gobernadas por la máquina de estados del dominio (`RN-TIC-005`): 1) **Aprobar Ticket** en forma individual (mediante el modal de confirmación `Aprobar Ticket`) o en forma masiva (seleccionando las casillas de múltiples filas en estado `SOLICITADO`), transicionando a `EN ATENCIÓN`; 2) **Rechazar Ticket** (mediante el modal `Rechazar Ticket` con `Comentario` y `Archivo Adjunto` opcional), transicionando a `CERRADO` y notificando al solicitante; y 3) **Asignar Ticket** (mediante el modal `Asignar Ticket` con selección obligatoria de `Usuario*` especialista, `Comentario` y `Archivo Adjunto` opcional), transicionando de `EN ATENCIÓN` a `ASIGNADO` y registrando cada movimiento en la bitácora inmutable.  
  *(✅ Elicitado a partir de las capturas reales de los tres modales de triaje y de las reglas de negocio verificadas del dominio).*
- **Valor / Beneficio (Para):** Garantizar un filtro de control y clasificación temprana sobre la demanda de soporte operativo, iniciando de forma trazable el cómputo del tiempo transcurrido desde la aprobación, descartando oportunamente solicitudes improcedentes con notificación formal al creador y distribuyendo la carga aprobada hacia los especialistas de soporte idóneos.  
  *(✅ Beneficio operativo y de gobernanza establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez que un solicitante registra un nuevo ticket sin pre-asignación (`HU-TIC-002`) —o cuando reabre un ticket mediante una apelación de rechazo o de atención (`HU-TIC-006`)—, el registro ingresa a la **Bandeja Principal de Tickets (`HU-TIC-001`)** en estado **`SOLICITADO`**. En este punto interviene el **Analista de Tickets** para ejecutar el **Triaje de Tickets (`RN-TIC-005`)**:
  1. **Evaluación Inicial (`SOLICITADO`):** Tras revisar el resumen en la grilla o abrir la ficha detallada (`HU-TIC-003`), el analista decide si el ticket procede.
     - Si **procede**, puede aprobarlo individualmente mediante el modal **`Aprobar Ticket`** o seleccionar varios tickets en estado `SOLICITADO` mediante las casillas de la grilla para ejecutar la **Aprobación Masiva**. Con ello, el ticket pasa a estado **`EN ATENCIÓN`**, se asienta el movimiento en el **Log de Movimientos** (`RN-TIC-011`) y se activa el hito de inicio para el cálculo del **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`).
     - Si **no procede** (por duplicidad, falta de sustento o no corresponder a soporte), el analista abre el modal **`Rechazar Ticket`**, registra el comentario del motivo y opcionalmente adjunta un archivo de evidencia (`RN-TIC-012`), tras lo cual el ticket pasa directamente a estado **`CERRADO`** y el sistema notifica en la bandeja interna y por correo electrónico al usuario solicitante (`RN-TIC-013`).
  2. **Derivación Técnica (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`):** Sobre todo ticket que ya se encuentra en estado **`EN ATENCIÓN`**, el analista abre el modal **`Asignar Ticket`**, selecciona obligatoriamente en la lista desplegable **`Usuario*`** al especialista de soporte que asumirá el caso, agrega opcionalmente un comentario de instrucción y un archivo adjunto (`RN-TIC-012`), y confirma la operación, pasando el ticket a estado **`ASIGNADO`**.
- **Paso previo en la operación (✅ Entregado):**  
  El **Analista de Tickets** autenticado (`RN-GLO-002`) visualiza la **Bandeja Principal de Tickets (`HU-TIC-001`)** —habiendo recibido previamente la alerta de creación (`HU-TIC-002`) o de apelación (`HU-TIC-006`), o filtrando la bandeja por los estados `SOLICITADO` y `EN ATENCIÓN`— y localiza el ticket o grupo de tickets sobre los cuales realizará el triaje.
- **Paso posterior en la operación (✅ Entregado):**  
  Dependiendo de la decisión tomada por el analista en el triaje:
  1. Si el ticket fue **Aprobado (`EN ATENCIÓN`)**: Queda habilitado inmediatamente en la misma bandeja para que el analista ejecute la acción **`Asignar Ticket`** (o, en casos de resolución inmediata en línea, el cierre en `HU-TIC-005`).
  2. Si el ticket fue **Asignado (`ASIGNADO`)**: Aparece en la bandeja del **Especialista de Soporte** designado (bajo el filtro *Solo mis asignados* en `HU-TIC-001`) para que inicie la **Atención Técnica (`Atender Ticket` en `HU-TIC-005`)**.
  3. Si el ticket fue **Rechazado (`CERRADO`)**: El solicitante recibe la notificación interna y por correo (`RN-TIC-013`), puede consultar el comentario y el archivo adjunto del rechazo en la **Ficha Detallada (`HU-TIC-003`)** y, si discrepa con la decisión, dispone de la acción **`Apelar rechazo del Ticket` (`HU-TIC-006`)** para reabrirlo a `SOLICITADO`.
  4. En todos los casos, el cambio de estado queda registrado de forma inmutable en el **Log de Movimientos de Ticket (`HU-TIC-008`)**.

- **Premisa de Estado Operativo:**  
  Las acciones de triaje están estrictamente condicionadas al estado actual del ticket y a los permisos del operador (`RN-TIC-005`):
  - **Aprobar Ticket (Individual y Masivo)** y **Rechazar Ticket** solo se muestran y permiten ejecutarse cuando el ticket está activo y su estado actual es exactamente **`SOLICITADO`**.
  - **Asignar Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo y su estado actual es exactamente **`EN ATENCIÓN`**.

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md`](../../02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla: Casilla de Selección por Fila y Acción Masiva `Aprobar`** | Casilla de verificación (Checkbox) + Botón de acción por lote | **Sí** (al menos 1 fila para acción masiva) | La casilla de selección en la Bandeja Principal (`HU-TIC-001`) solo se habilita en filas cuyo estado es `SOLICITADO` (`RN-TIC-005`, `MSG-TIC-008`). Al marcar una o varias filas y ejecutar la acción masiva `Aprobar`, todos los tickets seleccionados transitan en lote a `EN ATENCIÓN` y registran su movimiento en el log (`RN-TIC-011`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el sistema actual el botón de acción masiva `Aprobar` estaba visible al seleccionar filas pero no tenía conectada la ejecución en servidor. Confirmar que en el nuevo sistema la aprobación masiva muestre un diálogo de confirmación indicando la cantidad de tickets seleccionados antes de pasarlos a `EN ATENCIÓN`. |
| **Grilla: Disparador Rápido `Aprobar Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas con estado `SOLICITADO` cuando el usuario posee permiso de aprobación (`RN-TIC-005`). Al hacer clic, abre la ventana modal **`Aprobar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png` y `assets/soporte_ticket_modal_aprobar_ticket_ticketera.png`). |
| **Modal `Aprobar Ticket`: Mensaje de Confirmación** | Texto informativo de confirmación modal | Solo lectura | Muestra el título **`Aprobar Ticket`** con ícono superior de verificación y la pregunta de confirmación: *"Estas seguro que desea aprobar el ticket?"*. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_aprobar_ticket_ticketera.png`). |
| **Modal `Aprobar Ticket`: Botón `Si, aprobarlo`** | Botón de acción primario (Confirmación) | **Sí** (para confirmar aprobación) | Ejecuta la transición del ticket de `SOLICITADO` a **`EN ATENCIÓN`** (`RN-TIC-005`), inserta el registro en el Log de Movimientos (`RN-TIC-011`), inicia el cómputo de `Tiempo Transcurrido desde Aprobación` (`RN-TIC-009`), muestra `MSG-TIC-003` y refresca la fila en la bandeja. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_aprobar_ticket_ticketera.png`). |
| **Modal `Aprobar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Aprobar Ticket` sin realizar ningún cambio sobre el estado del ticket. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_aprobar_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Rechazar Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas con estado `SOLICITADO` cuando el usuario posee permiso de rechazo (`RN-TIC-005`). Al hacer clic, abre la ventana modal **`Rechazar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_listado_1_ticketera.png` y `assets/soporte_ticket_modal_rechazar_ticket_ticketera.png`). |
| **Modal `Rechazar Ticket`: `Comentario`** | Área de texto multilínea | No *(en captura actual)* | Permite al analista redactar el motivo o sustento por el cual se rechaza el ticket. Al confirmarse, se guarda en la bitácora de **`Comentarios en el proceso`** vinculado al estado `CERRADO` (`RN-TIC-012`, visible en `HU-TIC-003`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En la captura `assets/soporte_ticket_modal_rechazar_ticket_ticketera.png` el campo `Comentario` no lleva asterisco obligatorio. Confirmar con el funcional si al rechazar un ticket el `Comentario` debe ser **obligatorio** en el nuevo sistema (tal como sí lo es al apelar en `RN-TIC-007`) y que, si fuese opcional y se dejara vacío, no se inserte una tarjeta de comentario en blanco. |
| **Modal `Rechazar Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite anexar opcionalmente un archivo de evidencia del rechazo. Valida formatos autorizados (Imágenes JPG/PNG/GIF, ZIP, RAR, PDF, Word, Excel, PowerPoint) y un peso máximo de **50 MB** (`RN-TIC-012`), almacenándolo en cloud asociado al estado `CERRADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_rechazar_ticket_ticketera.png` y estandarizado con `RN-TIC-012` / `MSG-TIC-005`). |
| **Modal `Rechazar Ticket`: Botón `Si, rechazarlo`** | Botón de acción primario destructivo (Rojo) | **Sí** (para confirmar rechazo) | Ejecuta la transición del ticket de `SOLICITADO` a **`CERRADO`** (`RN-TIC-005`), guarda el comentario de proceso y el archivo adjunto en cloud bajo estado `CERRADO` (`RN-TIC-012`), registra el movimiento en el Log (`RN-TIC-011`) y notifica en sistema y por correo electrónico al solicitante creador (`RN-TIC-013`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_rechazar_ticket_ticketera.png`). |
| **Modal `Rechazar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra la ventana modal `Rechazar Ticket` descartando los datos ingresados y manteniendo el ticket en estado `SOLICITADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_rechazar_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Asignar Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas con estado `EN ATENCIÓN` cuando el usuario posee permiso de asignación (`RN-TIC-005`). Al hacer clic, abre la ventana modal **`Asignar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png` y verificado con `RN-TIC-005`). |
| **Modal `Asignar Ticket`: `Usuario*`** | Lista desplegable obligatoria (`Seleccione una opción`) | **Sí** | Lista exclusivamente a los usuarios activos que cuentan con el rol de especialista asignable (`Especialista de Soporte` / `Usuario asignado`, según `RN-TIC-005`). Define al responsable que atenderá técnicamente el ticket. | ✅ `[Dato Entregado]` (Visible con asterisco obligatorio en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png` y verificado con `RN-TIC-005`). |
| **Modal `Asignar Ticket`: `Comentario`** | Área de texto multilínea | No | Permite al analista ingresar indicaciones o contexto técnico al momento de derivar el ticket al especialista. Si contiene texto, se guarda como **Comentario de Proceso** asociado al estado `ASIGNADO` (`RN-TIC-012`, visible en `HU-TIC-003`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png`). |
| **Modal `Asignar Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite cargar opcionalmente un documento o imagen de apoyo para el especialista asignado (máximo **50 MB**, formatos autorizados según `RN-TIC-012`), quedando vinculado al estado `ASIGNADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png` y validado con `RN-TIC-012`). |
| **Modal `Asignar Ticket`: Botón `Si, asignarlo`** | Botón de acción primario (Confirmación) | **Sí** (para confirmar asignación) | Valida que se haya elegido un especialista en `Usuario*`, actualiza el responsable del ticket, cambia su estado de `EN ATENCIÓN` a **`ASIGNADO`** (`RN-TIC-005`), guarda el comentario y adjunto opcional bajo estado `ASIGNADO` (`RN-TIC-012`) e inserta el movimiento en el Log (`RN-TIC-011`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png`). |
| **Modal `Asignar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Asignar Ticket` sin modificar el estado ni el responsable del ticket. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_asignar_ticket_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La consulta, paginación y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - La **pre-asignación directa de especialista durante la creación del ticket** en el formulario `Crear Ticket` (cubierto en `HU-TIC-002`, bajo `RN-TIC-002`).
> - La visualización de la **Ficha Detallada del Ticket (`Vista de Ticket`)**, descarga de los adjuntos cargados y muro de comentarios colaborativos con menciones `@usuario` (cubierto en `HU-TIC-003`).
> - Los modales y transiciones posteriores de **Atención Técnica**: `Atender Ticket` (`ASIGNADO` $\rightarrow$ `SOPORTE`), `Terminar Atención` (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`), `Observar Ticket` (`REVISIÓN` $\rightarrow$ `OBSERVADO`) y `Cerrar Ticket` ($\rightarrow$ `ATENDIDO`) (cubierto en `HU-TIC-005`).
> - Los modales de **Apelación de Rechazo** (`CERRADO` $\rightarrow$ `SOLICITADO`) y **Apelación de Atención** (`ATENDIDO` $\rightarrow$ `SOLICITADO`) por parte del solicitante (cubierto en `HU-TIC-006`).
> - La **Baja Lógica (`Borrar`)** de tickets en estado `SOLICITADO` y la **Exportación de Tickets** (cubierto en `HU-TIC-007`).
> - La consulta de la bandeja global y línea de tiempo del **Log de Movimientos de Ticket** (cubierto en `HU-TIC-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-005`** | **Máquina de Estados de Triaje, Aprobación, Rechazo y Asignación** | Las transiciones de triaje sobre un ticket activo están gobernadas estrictamente por su estado actual y los permisos del operador: 1) **Aprobar Ticket (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`):** Disponible de forma individual o masiva únicamente para tickets activos en estado `SOLICITADO` cuando el operador posee permiso de aprobación; 2) **Rechazar Ticket (`SOLICITADO` $\rightarrow$ `CERRADO`):** Disponible únicamente para tickets activos en estado `SOLICITADO` cuando el operador posee permiso de rechazo, permitiendo registrar comentario de motivo y archivo adjunto de sustento; y 3) **Asignar Ticket (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`):** Disponible únicamente cuando el ticket se encuentra en estado `EN ATENCIÓN` y el operador posee permiso de asignación, exigiendo seleccionar obligatoriamente un usuario que cuente con el rol de especialista asignable, además de permitir comentario y archivo adjunto. | ⚠️ Confirmar si se requiere habilitar también una acción de **Reasignación de Especialista** desde un modal dedicado cuando el ticket ya se encuentre en estado `ASIGNADO` o `SOPORTE`, o si cualquier cambio posterior de especialista se realiza desde `Editar Ticket` (`HU-TIC-002`). |
| **`RN-TIC-009`** | **Activación del Reloj de Tiempo Transcurrido desde Aprobación** | Al aprobarse un ticket en el triaje (transición `SOLICITADO` $\rightarrow$ `EN ATENCIÓN`), la estampa de fecha y hora registrada en dicho movimiento se convierte automáticamente en la **Fecha de Inicio (`StartTime`)** para el cálculo dinámico del indicador `Tiempo Transcurrido` exhibido en la bandeja principal (`HU-TIC-001`), en la ficha detallada (`HU-TIC-003`) y en el reporte exportable (`HU-TIC-007`). | ✅ Validado en el catálogo oficial de reglas del dominio. |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Cada vez que el analista confirma la aprobación (individual o masiva a `EN ATENCIÓN`), el rechazo (`CERRADO`) o la asignación (`ASIGNADO`), el sistema inserta de manera automática y atómica un registro inmutable en el Log de Movimientos asociando el ticket, el nuevo estado alcanzado, el analista autenticado ejecutor y la estampa de fecha y hora exacta. | ✅ Validado. |
| **`RN-TIC-012`** | **Validación de Archivos Adjuntos y Asociación de Comentarios por Estado del Ticket** | Todo archivo adjunto cargado opcionalmente en los modales `Rechazar Ticket` o `Asignar Ticket` se valida para admitir únicamente Imágenes (`JPG`, `PNG`, `GIF`), comprimidos (`.zip`, `.rar`), documentos `PDF` y ofimática (`Word`, `Excel`, `PowerPoint`) con un peso máximo unificado de **50 MB** por archivo, almacenándose en el repositorio cloud bajo el nuevo estado alcanzado (`CERRADO` o `ASIGNADO`) y vinculado al usuario que lo subió. Si no se adjunta archivo, no se genera registro vacío de adjunto; asimismo, los comentarios capturados en dichos modales se registran como `Comentarios en el proceso` asociados al estado alcanzado (sin generar tarjetas vacías cuando el comentario opcional se deje en blanco). | ✅ Validado (corrigiendo en el nuevo sistema la discrepancia del límite de tamaño en modales y la creación de comentarios vacíos). |
| **`RN-TIC-013`** | **Regla de Notificaciones Internas y Despacho de Correo con Dirección Alternativa** | Cuando un ticket pasa al estado **`CERRADO`** producto de un rechazo en triaje, el sistema notifica tanto en la bandeja de notificaciones internas de la aplicación como por correo electrónico al usuario creador del ticket (`Solicitante`). Si el destinatario tiene habilitada la recepción de correos y configurada su dirección de correo secundaria/operativa, el envío se dirige prioritariamente a dicha dirección secundaria; en caso contrario, utiliza su correo principal. | ⚠️ Confirmar si además de notificar al solicitante cuando su ticket es rechazado (`CERRADO`), el sistema debe enviar también notificación interna y/o correo al **Especialista de Soporte** cuando se le deriva un ticket en el modal `Asignar Ticket` (`ASIGNADO`). |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | Ningún ticket puede saltar arbitrariamente las etapas de triaje definidas en la máquina de estados; toda transición valida en servidor la vigencia del estado previo (`SOLICITADO` o `EN ATENCIÓN`) antes de aplicar el cambio. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | La visualización de los botones de acción rápida en la bandeja y la ejecución en servidor de las operaciones de aprobar, rechazar y asignar exigen sesión autenticada activa y posesión de los permisos específicos del rol `Analista de Tickets` provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-TIC-003`: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*
- **Mensajes de Confirmación (Ventanas Modales):**  
  - **Modal `Aprobar Ticket`:** Título *"Aprobar Ticket"* — Texto: *"Estas seguro que desea aprobar el ticket?"* — Botones: **`Cancelar`** / **`Si, aprobarlo`**.  
  - **Modal `Rechazar Ticket`:** Título *"Rechazar Ticket"* — Texto: *"Estas seguro que desea rechazar el ticket?"* — Controles: `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, rechazarlo`**.  
  - **Modal `Asignar Ticket`:** Título *"Asignar Ticket"* — Texto: *"Estas seguro que desea asignar el ticket?"* — Controles: `Usuario*`, `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, asignarlo`**.
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-005`: *"El archivo adjunto excede el tamaño máximo permitido de 50 MB o su formato no se encuentra entre los tipos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint)."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
  - `MSG-TIC-008`: *"Únicamente los tickets que se encuentran en estado SOLICITADO pueden ser dados de baja o seleccionados para aprobación masiva."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir mensaje de validación específico cuando en el modal `Asignar Ticket` el analista intente confirmar sin haber seleccionado un especialista en el campo obligatorio `Usuario*` (ej. *"Debe seleccionar obligatoriamente un especialista de soporte en el campo Usuario para asignar el ticket."*), y mensaje de resumen para la aprobación masiva por lote (ej. *"Se aprobaron exitosamente {N} tickets seleccionados, pasando al estado EN ATENCIÓN."*).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Ventana Modal `Aprobar Ticket` (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`)
* **Archivo local:** [`assets/soporte_ticket_modal_aprobar_ticket_ticketera.png`](assets/soporte_ticket_modal_aprobar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal centrada **`Aprobar Ticket`** superpuesta sobre la Bandeja Principal de Tickets al accionar el botón rápido de aprobación en una fila con estado `SOLICITADO`. El modal presenta un ícono circular superior de verificación en color turquesa, el encabezado **`Aprobar Ticket`**, el texto de confirmación *"Estas seguro que desea aprobar el ticket?"*, el botón de cierre **`X`** en la esquina superior derecha y dos botones de acción en la parte inferior: **`Cancelar`** (secundario, borde gris) y **`Si, aprobarlo`** (primario, fondo turquesa).
* **Comportamiento esperado en el nuevo sistema:** Mantener el modal de confirmación directa para la aprobación individual (corrigiendo la ortografía a *"¿Está seguro de que desea aprobar el ticket?"*) y replicar la misma transición hacia `EN ATENCIÓN` al confirmar la aprobación masiva por lote.

### Referencia Visual 02: Ventana Modal `Rechazar Ticket` (`SOLICITADO` $\rightarrow$ `CERRADO`)
* **Archivo local:** [`assets/soporte_ticket_modal_rechazar_ticket_ticketera.png`](assets/soporte_ticket_modal_rechazar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Rechazar Ticket`** desplegada desde una fila en estado `SOLICITADO`. Presenta en la parte superior un ícono circular naranja de documento con signo menos, el título **`Rechazar Ticket`**, el subtítulo *"Estas seguro que desea rechazar el ticket?"* y el botón **`X`** de cierre. En el cuerpo contiene dos campos de captura:
  1. **`Comentario`**: Área de texto multilínea para redactar el motivo del rechazo.
  2. **`Archivo Adjunto`**: Zona de carga de archivo con la leyenda *"Arrastra y suelta tus archivos o Examina"*.
  En el pie del modal se ubican los botones **`Cancelar`** y **`Si, rechazarlo`** (en color rojo destructivo).
* **Comportamiento esperado en el nuevo sistema:** Conservar la captura de comentario y archivo adjunto de hasta 50 MB almacenado en cloud bajo el estado `CERRADO` (`RN-TIC-012`), garantizando que al confirmar con **`Si, rechazarlo`** se registre el movimiento en el log (`RN-TIC-011`) y se envíe tanto la notificación interna en sistema como el correo electrónico al usuario solicitante (`RN-TIC-013`).

### Referencia Visual 03: Ventana Modal `Asignar Ticket` (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`)
* **Archivo local:** [`assets/soporte_ticket_modal_asignar_ticket_ticketera.png`](assets/soporte_ticket_modal_asignar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Asignar Ticket`** desplegada sobre un ticket que se encuentra en estado `EN ATENCIÓN`. Presenta un ícono circular turquesa de usuarios, el encabezado **`Asignar Ticket`**, el subtítulo *"Estas seguro que desea asignar el ticket?"* y tres controles en el formulario:
  1. **`Usuario*`**: Lista desplegable marcada como obligatoria con asterisco rojo y placeholder *"Seleccione una opción"*, donde se elige al especialista de soporte.
  2. **`Comentario`**: Área de texto multilínea opcional para instrucciones o notas de asignación.
  3. **`Archivo Adjunto`**: Zona de carga de archivo opcional (*"Arrastra y suelta tus archivos o Examina"*).
  En el pie del modal se muestran los botones **`Cancelar`** y **`Si, asignarlo`** (primario, fondo turquesa).
* **Comportamiento esperado en el nuevo sistema:** Mantener la obligatoriedad del selector `Usuario*` filtrado por usuarios con rol de especialista de soporte (`RN-TIC-005`), la asociación del comentario y archivo adjunto (hasta 50 MB) al estado `ASIGNADO` (`RN-TIC-012`) y el registro automático en el Log de Movimientos (`RN-TIC-011`).

### Referencia Visual 04: Bandeja Principal con Casillas de Selección Masiva Restringidas a Estado `SOLICITADO`
* **Archivo local:** [`assets/soporte_ticket_listado_1_ticketera.png`](assets/soporte_ticket_listado_1_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la Bandeja Principal de Tickets donde se aprecia que únicamente las filas en estado **`SOLICITADO`** (como los tickets `2244` y `2235`) exhiben la casilla de verificación a la izquierda y los iconos de acción rápida de triaje, mientras que las filas en estado `ATENDIDO` o `CERRADO` no presentan casilla de selección para aprobación masiva (`RN-TIC-005`, `MSG-TIC-008`).
* **Comportamiento esperado en el nuevo sistema:** Conservar la habilitación condicional de las casillas de selección exclusivamente para tickets en estado `SOLICITADO` y asegurar que la acción masiva `Aprobar` procese en servidor todo el lote seleccionado.

### Referencia Visual 05: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se define un diálogo de confirmación específico para el resumen de la **Aprobación Masiva por Lote**.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets` (Acciones modales de triaje en Bandeja Principal)  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-004`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md`](../../02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md) (`FLUJO-TIC-SOP-TRIAJE`) y flujo de bandeja origen [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md) (`FLUJO-TIC-SOP-BANDEJA`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 4, `HU-TIC-004`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-005`, `RN-TIC-009`, `RN-TIC-011`, `RN-TIC-012`, `RN-TIC-013`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
