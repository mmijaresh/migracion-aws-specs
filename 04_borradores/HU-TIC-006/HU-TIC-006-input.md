---
id: HU-TIC-006
title: "Apelación de Rechazo y Apelación de Atención con Reapertura de Ticket"
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-004
  - HU-TIC-005
applicable_business_rules:
  - RN-TIC-007
  - RN-TIC-011
  - RN-TIC-012
  - RN-TIC-013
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

- **Código / ID de Historia:** `HU-TIC-006`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Apelación de Rechazo y Apelación de Atención con Reapertura de Ticket  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Acciones de Apelación en Bandeja Principal y Ventanas Modales `Apelar rechazo del Ticket` y `Apelar atención del Ticket`)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Solicitante / Gestor Operativo (Gestor de Obra / Gestor TDP)**: Para apelar con sustento obligatorio un ticket que fue rechazado en el triaje (`CERRADO`) o impugnar la conformidad de un ticket que fue dado por finalizado (`ATENDIDO`) cuando persiste el incidente o la solución fue insuficiente, logrando su reapertura formal al estado `SOLICITADO`.  
  - Como **Analista de Tickets**: Para recibir de forma inmediata en la bandeja de notificaciones del sistema la alerta de apelación junto con el comentario del motivo y reevaluar el ticket reabierto en estado `SOLICITADO` dentro del triaje.  
  *(✅ Roles principales verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Ejecutar desde la Bandeja Principal de Tickets las dos vías transaccionales de reapertura por apelación gobernadas por `RN-TIC-007`: 1) **Apelar rechazo del Ticket** (disponible cuando el ticket se encuentra en estado `CERRADO` y el usuario posee permiso de apelación de rechazo), y 2) **Apelar atención del Ticket** (disponible cuando el ticket se encuentra en estado `ATENDIDO` y el usuario posee permiso de apelación de atención); exigiendo en ambos modales el ingreso obligatorio de un **`Comentario*`** de sustento (`MSG-TIC-007`), permitiendo anexar opcionalmente un **`Archivo Adjunto`** de evidencia (`RN-TIC-012`), retornando el ticket al estado **`SOLICITADO`**, asentando el movimiento en el Log de Movimientos (`RN-TIC-011`) y enviando una notificación inmediata en el sistema a todos los usuarios con rol `Analista de Tickets` incluyendo el motivo de la apelación (`RN-TIC-007`, `RN-TIC-013`).  
  *(✅ Elicitado a partir de las capturas reales de la bandeja y ventana modal de apelación y de las reglas de negocio verificadas del dominio).*
- **Valor / Beneficio (Para):** Brindar al usuario solicitante un mecanismo formal, trazable y controlado de garantía sobre el servicio de soporte, evitando la creación de tickets duplicados cuando un caso fue rechazado sin considerar información adicional o cuando una incidencia dada por atendida continúa presentándose en la operación.  
  *(✅ Beneficio operativo y de calidad de servicio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Dentro del ciclo de vida de un ticket en la **Bandeja Principal de Tickets (`HU-TIC-001`)**, existen dos situaciones finales en las que el usuario **Solicitante** puede discrepar con el dictamen del equipo de soporte:
  1. **Impugnación de un Ticket Rechazado en Triaje (`CERRADO` $\rightarrow$ `SOLICITADO`):** Cuando un Analista de Tickets rechaza un ticket entrante durante el triaje (`HU-TIC-004`), el ticket pasa a estado **`CERRADO`** y el solicitante es notificado (`RN-TIC-013`). Si el solicitante revisa el motivo del rechazo en la **Ficha Detallada (`HU-TIC-003`)** y cuenta con el sustento o la corrección necesaria para demostrar que el caso sí procede, acciona el botón rápido **`Apelar rechazo del Ticket`** (ícono circular verde con signo de admiración en la fila con estado `CERRADO`). En la ventana modal ingresa obligatoriamente el **`Comentario*`** detallando su descargo, adjunta opcionalmente un archivo de respaldo (`RN-TIC-012`) y confirma con **`Si, apelar`**.
  2. **Impugnación de un Ticket Dado por Resuelto (`ATENDIDO` $\rightarrow$ `SOLICITADO`):** Cuando un ticket culmina su ciclo técnico y es cerrado en estado **`ATENDIDO`** (`HU-TIC-005`), el solicitante recibe la notificación de atención (`RN-TIC-013`). Si al validar en su operación comprueba que la incidencia persiste o el requerimiento fue atendido de forma parcial o incorrecta, acciona el botón rápido **`Apelar atención del Ticket`** (ícono circular verde con signo de admiración en la fila con estado `ATENDIDO`). En la ventana modal registra obligatoriamente el **`Comentario*`** explicando por qué no está conforme con la atención, carga opcionalmente una captura o documento de prueba (`RN-TIC-012`) y confirma con **`Si, apelar`**.
  3. **Reapertura y Alerta Inmediata a Analistas (`RN-TIC-007`):** En ambos escenarios, al confirmarse la apelación, el ticket retorna automáticamente al estado **`SOLICITADO`**, el comentario y el archivo adjunto quedan registrados bajo dicho estado (`RN-TIC-012`), se inserta el nuevo hito en el **Log de Movimientos de Ticket** (`RN-TIC-011`) y el sistema despacha de inmediato una notificación interna a todos los usuarios con rol **Analista de Tickets** incluyendo el motivo de la apelación (`RN-TIC-007`, `RN-TIC-013`).
- **Paso previo en la operación (✅ Entregado):**  
  El **Solicitante** autenticado (`RN-GLO-002`) recibe la notificación de que su ticket pasó a estado **`CERRADO`** (rechazado en `HU-TIC-004`) o a estado **`ATENDIDO`** (resuelto en `HU-TIC-005`), consulta los comentarios y adjuntos del proceso en la **Ficha Detallada (`HU-TIC-003`)** y ubica el registro en la **Bandeja Principal de Tickets (`HU-TIC-001`)**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez confirmada la apelación:
  1. El ticket reaparece en estado **`SOLICITADO`** en la **Bandeja Principal de Tickets (`HU-TIC-001`)** (levantándose además el bloqueo de edición general que tenía cuando estaba en `ATENDIDO`).
  2. Todos los usuarios con rol **Analista de Tickets** visualizan en su campana de notificaciones internas la alerta del ticket apelado junto con el comentario de sustento (`RN-TIC-007`, `RN-TIC-013`), procediendo a realizar un nuevo **Triaje (`HU-TIC-004`)** para aprobarlo (`EN ATENCIÓN`) y reasignarlo a soporte, o rechazarlo nuevamente si la apelación no resulta procedente.
  3. El comentario obligatorio y el archivo adjunto opcional quedan visibles en la **Ficha Detallada (`HU-TIC-003`)** y el movimiento de retorno a `SOLICITADO` queda asentado de forma inmutable en el **Log de Movimientos de Ticket (`HU-TIC-008`)**.

- **Premisa de Estado Operativo:**  
  Las acciones de apelación están condicionadas estrictamente al estado actual del ticket y a los permisos del usuario solicitante (`RN-TIC-007`):
  - **Apelar rechazo del Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo en estado **`CERRADO`** y el usuario posee el permiso de apelación de rechazo.
  - **Apelar atención del Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo en estado **`ATENDIDO`** y el usuario posee el permiso de apelación de atención.
  - En ambos modales, el campo **`Comentario*`** es de ingreso estrictamente obligatorio (`RN-TIC-007`, `MSG-TIC-007`).

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/apelacion_rechazo_atencion_reapertura_tickets.md`](../../02_contexto/flujos/ticketera/apelacion_rechazo_atencion_reapertura_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla: Disparador Rápido `Apelar rechazo del Ticket` (Por Fila)** | Botón de ícono contextual en fila (círculo verde con signo de admiración `!`) | No aplica | Visible únicamente en filas con estado `CERRADO` cuando el usuario posee el permiso de apelación de rechazo (`RN-TIC-007`). Al hacer clic, despliega la ventana modal **`Apelar rechazo del Ticket`**. | ✅ `[Dato Entregado]` (Visible en las filas `2243` y `2235` con estado `CERRADO` en `assets/soporte_ticket_listado_menu_acciones_ticketera.png` y modal en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Apelar atención del Ticket` (Por Fila)** | Botón de ícono contextual en fila (círculo verde con signo de admiración `!`) | No aplica | Visible únicamente en filas con estado `ATENDIDO` cuando el usuario posee el permiso de apelación de atención (`RN-TIC-007`). Al hacer clic, despliega la ventana modal **`Apelar atención del Ticket`**. | ✅ `[Dato Entregado]` (Visible en las filas `2244` y `2238` con estado `ATENDIDO` en `assets/soporte_ticket_listado_menu_acciones_ticketera.png` y verificado con `RN-TIC-007`). |
| **Modal `Apelar rechazo del Ticket` / `Apelar atención del Ticket`: Encabezado y Mensaje de Advertencia** | Texto informativo de confirmación modal | Solo lectura | Muestra un ícono circular superior turquesa de portapapeles con verificación, el título **`Apelar rechazo del Ticket`** (para estado `CERRADO`) o **`Apelar atención del Ticket`** (para estado `ATENDIDO`), y el texto de confirmación en dos líneas: *"Estas seguro que desea apelar el rechazo del ticket? Verifique bien la informacion por favor."* (o *"Estas seguro que desea apelar la atencion del ticket? Verifique bien la informacion por favor."*). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png` y verificado con `RN-TIC-007`). |
| **Modal de Apelación: `Comentario*`** | Área de texto multilínea obligatoria | **Sí** | Campo obligatorio marcado con asterisco rojo (`*`). Exige al solicitante redactar el sustento detallado por el cual impugna el rechazo o la atención (`RN-TIC-007`, `MSG-TIC-007`). Al confirmarse, se guarda en la bitácora **`Comentarios en el proceso`** vinculado al nuevo estado `SOLICITADO` (`RN-TIC-012`, visible en `HU-TIC-003`) y su contenido se incluye en la notificación enviada a los Analistas de Tickets (`RN-TIC-007`). | ✅ `[Dato Entregado]` (Visible con asterisco rojo obligatorio en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png`). |
| **Modal de Apelación: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite anexar opcionalmente un archivo de evidencia que respalde la apelación. Valida formatos autorizados (Imágenes JPG/PNG/GIF, ZIP, RAR, PDF, Word, Excel, PowerPoint) y un peso máximo unificado de **50 MB** (`RN-TIC-012`, `MSG-TIC-005`), almacenándolo en cloud asociado al estado `SOLICITADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png` y estandarizado con `RN-TIC-012` / `MSG-TIC-005`). |
| **Modal de Apelación: Botón `Si, apelar`** | Botón de acción primario (Confirmación, fondo turquesa) | **Sí** (para confirmar apelación) | Valida que `Comentario*` no esté vacío (`MSG-TIC-007`) y que el adjunto opcional sea válido (`MSG-TIC-005`); retorna el estado del ticket de `CERRADO` o `ATENDIDO` a **`SOLICITADO`** (`RN-TIC-007`), guarda el comentario de proceso y el archivo adjunto en cloud bajo estado `SOLICITADO` (`RN-TIC-012`), inserta el movimiento en el Log (`RN-TIC-011`), envía notificación inmediata en sistema a todos los `Analista de Tickets` con el motivo (`RN-TIC-007`, `RN-TIC-013`) y muestra `MSG-TIC-003`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png`). |
| **Modal de Apelación: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra la ventana modal de apelación descartando los datos ingresados y manteniendo el ticket en su estado previo (`CERRADO` o `ATENDIDO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La consulta, paginación y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - El formulario de **Creación y Edición de Ticket** (cubierto en `HU-TIC-002`).
> - La visualización de la **Ficha Detallada del Ticket (`Vista de Ticket`)**, descarga de adjuntos y muro de comentarios colaborativos con menciones `@usuario` (cubierto en `HU-TIC-003`).
> - El **Triaje de Tickets** posterior a la reapertura (`Aprobar Ticket`, `Rechazar Ticket` y `Asignar Ticket` sobre el ticket que retornó a `SOLICITADO`, cubierto en `HU-TIC-004`).
> - Las acciones de **Atención Técnica y Cierre** (`Atender Ticket`, `Terminar Atención Ticket`, `Observar Ticket` y `Cerrar Ticket`, cubierto en `HU-TIC-005`).
> - La **Baja Lógica (`Borrar`)** de tickets en estado `SOLICITADO` y la **Exportación de Tickets** (cubierto en `HU-TIC-007`).
> - La consulta de la bandeja global y línea de tiempo del **Log de Movimientos de Ticket** (cubierto en `HU-TIC-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-007`** | **Regla de Apelación de Rechazo y Apelación de Atención (Reapertura Controlada)** | El sistema habilita dos vías formales de reapertura bajo confirmación expresa y comentario obligatorio: 1) **Apelar Rechazo (`CERRADO` $\rightarrow$ `SOLICITADO`):** Visible únicamente cuando el ticket está en estado `CERRADO` (rechazado) y el usuario posee el permiso de apelación de rechazo; y 2) **Apelar Atención (`ATENDIDO` $\rightarrow$ `SOLICITADO`):** Visible únicamente cuando el ticket está en estado `ATENDIDO` y el usuario posee el permiso de apelación de atención. En ambos casos, el sistema exige un comentario obligatorio de sustento (`MSG-TIC-007`), permite adjuntar evidencia documental, retorna el ticket al estado `SOLICITADO` y envía una notificación inmediata en el sistema a todos los usuarios con rol de Analista de Tickets incluyendo el motivo de la apelación. | ⚠️ Confirmar si al reabrir un ticket desde `ATENDIDO` a `SOLICITADO` mediante apelación de atención se debe limpiar o conservar el `Usuario asignado` (especialista previo), y si existe algún límite máximo de apelaciones permitidas por ticket o ventana de tiempo límite (ej. días posteriores al cierre/atención) para poder apelar. |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Cada vez que el solicitante confirma la apelación de rechazo o la apelación de atención, el sistema inserta de manera automática y atómica un registro inmutable en el Log de Movimientos asociando el ticket, el estado `SOLICITADO` alcanzado por reapertura, el usuario solicitante autenticado que ejecutó la acción y la estampa de fecha y hora exacta. | ✅ Validado. |
| **`RN-TIC-012`** | **Validación de Archivos Adjuntos y Asociación de Comentarios por Estado del Ticket** | Todo archivo adjunto cargado opcionalmente en los modales `Apelar rechazo del Ticket` o `Apelar atención del Ticket` se valida para admitir únicamente Imágenes (`JPG`, `PNG`, `GIF`), comprimidos (`.zip`, `.rar`), documentos `PDF` y ofimática (`Word`, `Excel`, `PowerPoint`) con un peso máximo unificado de **50 MB** por archivo, almacenándose en el repositorio cloud bajo el estado destino (`SOLICITADO`) y vinculado al usuario que lo subió. Si no se adjunta archivo, no se genera registro vacío de adjunto. El comentario obligatorio capturado se almacena como `Comentario de Proceso` asociado al estado `SOLICITADO`. | ✅ Validado (estandarizando en el nuevo sistema el límite de 50 MB en los modales de apelación conforme a `RN-TIC-012` y `MSG-TIC-005`). |
| **`RN-TIC-013`** | **Regla de Notificaciones Internas y Despacho de Correo con Dirección Alternativa** | Al ser **`APELADO`** un ticket (ya sea por apelación de rechazo o por apelación de atención), el sistema envía de forma inmediata una notificación en la bandeja interna de la aplicación a todos los usuarios con rol **`Analista de Tickets`**, incluyendo el código del ticket y el comentario con el motivo de la apelación. | ⚠️ Confirmar si además de la notificación interna en la campana del sistema a los `Analista de Tickets`, se desea que la apelación envíe también notificación por **correo electrónico** a los analistas (y al especialista que estuvo asignado cuando se trate de una apelación de atención). |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | Ningún ticket puede ser apelado si su estado actual en servidor no es estrictamente `CERRADO` (para apelación de rechazo) o `ATENDIDO` (para apelación de atención); toda transición verifica la vigencia del estado previo antes de retornar el registro a `SOLICITADO`. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | La visualización de los botones de acción rápida de apelación en la bandeja y la ejecución en servidor de ambas operaciones exigen sesión autenticada activa y posesión de los permisos específicos de apelación de rechazo y apelación de atención provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-TIC-003`: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*
- **Mensajes de Confirmación (Ventanas Modales):**  
  - **Modal `Apelar rechazo del Ticket`:** Título *"Apelar rechazo del Ticket"* — Texto: *"Estas seguro que desea apelar el rechazo del ticket? Verifique bien la informacion por favor."* — Controles: `Comentario*` (obligatorio), `Archivo Adjunto` (opcional) — Botones: **`Cancelar`** / **`Si, apelar`**.  
  - **Modal `Apelar atención del Ticket`:** Título *"Apelar atención del Ticket"* — Texto: *"Estas seguro que desea apelar la atencion del ticket? Verifique bien la informacion por favor."* — Controles: `Comentario*` (obligatorio), `Archivo Adjunto` (opcional) — Botones: **`Cancelar`** / **`Si, apelar`**.
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-005`: *"El archivo adjunto excede el tamaño máximo permitido de 50 MB o su formato no se encuentra entre los tipos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint)."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
  - `MSG-TIC-007`: *"Para apelar el rechazo o la atención del ticket es obligatorio ingresar un comentario detallado de sustento."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Confirmar el formato exacto del texto de la **notificación interna enviada a los Analistas de Tickets** al producirse una apelación (en el sistema actual se envía con el título *"Ticket {CODIGO} ha sido apelado"* y el cuerpo *"Motivo: {COMENTARIO}"*).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Ventana Modal `Apelar rechazo del Ticket` (`CERRADO` $\rightarrow$ `SOLICITADO`)
* **Archivo local:** [`assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png`](assets/soporte_ticket_modal_apelar_rechazo_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal centrada **`Apelar rechazo del Ticket`** desplegada al accionar el botón rápido de apelación sobre una fila en estado `CERRADO` de la Bandeja Principal de Tickets. El modal presenta en la parte superior un ícono circular turquesa de portapapeles con marca de verificación, el botón de cierre **`X`** en la esquina superior derecha, el título **`Apelar rechazo del Ticket`** y el texto de confirmación en dos líneas: *"Estas seguro que desea apelar el rechazo del ticket? Verifique bien la informacion por favor."*. En el cuerpo del formulario contiene dos controles:
  1. **`Comentario*`**: Área de texto multilínea marcada explícitamente con asterisco rojo obligatorio (`*`) y borde de enfoque turquesa, donde el solicitante debe fundamentar la apelación.
  2. **`Archivo Adjunto`**: Zona de carga de archivo opcional con la leyenda *"Arrastra y suelta tus archivos o Examina"*.
  En el pie del modal se ubican los botones **`Cancelar`** (secundario, borde gris) y **`Si, apelar`** (primario, fondo turquesa).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma estructura modal tanto para **`Apelar rechazo del Ticket`** (desde estado `CERRADO`) como para **`Apelar atención del Ticket`** (desde estado `ATENDIDO`), exigiendo siempre el campo obligatorio `Comentario*` (`RN-TIC-007`, `MSG-TIC-007`), validando el `Archivo Adjunto` opcional hasta 50 MB (`RN-TIC-012`, `MSG-TIC-005`), retornando el ticket a `SOLICITADO`, registrando el movimiento en el Log (`RN-TIC-011`) y notificando de inmediato en el sistema a todos los `Analista de Tickets` con el motivo ingresado (`RN-TIC-007`, `RN-TIC-013`).

### Referencia Visual 02: Bandeja Principal con Ícono de Acción Rápida de Apelación en Filas `ATENDIDO` y `CERRADO`
* **Archivo local:** [`assets/soporte_ticket_listado_menu_acciones_ticketera.png`](assets/soporte_ticket_listado_menu_acciones_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la Bandeja Principal de Tickets donde se observa la visibilidad condicional del disparador rápido de apelación (ícono circular verde con signo de admiración `!` situado a la izquierda del ícono de ojo de vista rápida):
  - En las filas con estado **`ATENDIDO`** (tickets `2244` y `2238`, insignia verde), se muestra el ícono verde **`!`** correspondiente a **`Apelar atención del Ticket`** (y no se muestra casilla de selección ni ícono de borrado).
  - En las filas con estado **`CERRADO`** (tickets `2243` y `2235`, insignia roja), se muestra el ícono verde **`!`** correspondiente a **`Apelar rechazo del Ticket`**.
  - En las filas con estado **`SOLICITADO`** (tickets `2242`, `2241`, `2240`, `2239`, `2237`, `2236`), no aparece el ícono de apelación, mostrándose únicamente los iconos de triaje (aprobar/rechazar) y vista rápida.
* **Comportamiento esperado en el nuevo sistema:** Conservar la habilitación condicional del botón de apelación exclusivamente en filas con estado `CERRADO` (`Apelar rechazo del Ticket`) o `ATENDIDO` (`Apelar atención del Ticket`) para los usuarios autorizados (`RN-TIC-007`), asegurando además que en las filas con estado `CERRADO` no se muestre ningún ícono de eliminación lógica dado que la baja lógica está restringida únicamente al estado `SOLICITADO` (`RN-TIC-008`).

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se requiere diferenciar visualmente el ícono o etiqueta entre `Apelar rechazo del Ticket` y `Apelar atención del Ticket` en la grilla principal.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets` (Acciones modales de apelación de rechazo y apelación de atención en Bandeja Principal)  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-006`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/apelacion_rechazo_atencion_reapertura_tickets.md`](../../02_contexto/flujos/ticketera/apelacion_rechazo_atencion_reapertura_tickets.md) (`FLUJO-TIC-SOP-APELACION`), flujo de triaje [`02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md`](../../02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md) (`FLUJO-TIC-SOP-TRIAJE`) y flujo de atención técnica [`02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md`](../../02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md) (`FLUJO-TIC-SOP-ATENCION`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 6, `HU-TIC-006`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-007`, `RN-TIC-011`, `RN-TIC-012`, `RN-TIC-013`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
