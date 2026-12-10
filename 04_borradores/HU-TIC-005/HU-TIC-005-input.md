---
id: HU-TIC-005
title: "Ejecución y Control de Atención Técnica: Iniciar Atención, Terminar Atención (a Revisión), Observar y Cerrar/Atender"
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-004
applicable_business_rules:
  - RN-TIC-006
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
> **Fecha de Traspaso:** 2026-11-19  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-005`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Ejecución y Control de Atención Técnica: Iniciar Atención, Terminar Atención (a Revisión), Observar y Cerrar/Atender  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Acciones de Atención Técnica y Control de Calidad en Bandeja Principal y Ventanas Modales `Atender Ticket`, `Terminar Atención Ticket`, `Observar Ticket` y `Cerrar Ticket`)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Especialista de Soporte (`Usuario asignado`)**: Para iniciar formalmente la atención técnica de los tickets que se encuentran en estado `ASIGNADO` registrando el `Tiempo estimado de atencion` (pasando a `SOPORTE`), y para culminar la atención técnica desde `SOPORTE` u `OBSERVADO` registrando el `Tiempo dedicado para la atencion`, comentario y evidencia adjunta (pasando a `REVISIÓN`).  
  - Como **Analista de Tickets**: Para evaluar el control de calidad de los tickets cuya atención fue culminada en estado `REVISIÓN`, pudiendo observarlos con comentario y archivo de sustento para que retornen a soporte (pasando a `OBSERVADO`), o darlos formalmente por atendidos y cerrados mediante la acción `Cerrar Ticket` (pasando a `ATENDIDO`, deteniendo el reloj de tiempo transcurrido y notificando al solicitante).  
  *(✅ Roles principales verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Ejecutar desde la Bandeja Principal de Tickets las cuatro operaciones transaccionales del ciclo de resolución técnica y control de calidad gobernadas por `RN-TIC-006`: 1) **Atender Ticket** (mediante el modal `Atender Ticket` con `Tiempo estimado de atencion` en formato `HH:mm:ss`, `Comentario` y `Archivo Adjunto` opcional), transicionando de `ASIGNADO` a `SOPORTE` y ratificando al ejecutor como responsable; 2) **Terminar Atención Ticket** (mediante el modal `Terminar Atención Ticket` con `Tiempo dedicado para la atencion` en formato `HH:mm:ss`, `Comentario` y `Archivo Adjunto` opcional), transicionando de `SOPORTE` u `OBSERVADO` a `REVISIÓN`; 3) **Observar Ticket** (mediante el modal `Observar Ticket` con `Comentario` y `Archivo Adjunto` opcional), transicionando de `REVISIÓN` a `OBSERVADO`; y 4) **Cerrar Ticket / Dar por Atendido** (mediante el modal `Cerrar Ticket` con `Comentario` y `Archivo Adjunto` opcional), transicionando el ticket activo a `ATENDIDO`, bloqueando su edición general, deteniendo el cómputo de `Tiempo Transcurrido` (`RN-TIC-009`), registrando cada hito en el Log de Movimientos (`RN-TIC-011`) y notificando al solicitante (`RN-TIC-013`).  
  *(✅ Elicitado a partir de las capturas reales de los cuatro modales de atención y cierre y de las reglas de negocio verificadas del dominio).*
- **Valor / Beneficio (Para):** Asegurar la trazabilidad completa de la ejecución técnica y de los tiempos estimados y dedicados por el equipo de soporte, incorporar un filtro formal de revisión y control de calidad antes de dar por resuelto un ticket y notificar oportunamente al usuario solicitante con las evidencias de la solución aplicada.  
  *(✅ Beneficio operativo y de calidad de servicio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez que un ticket ha sido derivado a un especialista de soporte durante el triaje (`HU-TIC-004`) —o pre-asignado directamente al momento de su creación (`HU-TIC-002`)—, el registro permanece en la **Bandeja Principal de Tickets (`HU-TIC-001`)** en estado **`ASIGNADO`**. A partir de ese momento se desarrolla el ciclo de **Atención Técnica y Control de Calidad (`RN-TIC-006`)**:
  1. **Inicio de Ejecución Técnica (`ASIGNADO` $\rightarrow$ `SOPORTE`):** El **Especialista de Soporte** localiza el ticket en estado `ASIGNADO` y acciona **`Atender Ticket`**. En la ventana modal ingresa el **`Tiempo estimado de atencion`** (`HH:mm:ss`), añade opcionalmente un comentario y un archivo adjunto (`RN-TIC-012`) y confirma con **`Si, atenderlo`**. El sistema asigna al usuario ejecutor como responsable del ticket, guarda el tiempo estimado y cambia el estado a **`SOPORTE`**.
  2. **Culminación de la Atención y Envío a Revisión (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`):** Al concluir la solución técnica (o tras subsanar una observación previa), el especialista acciona **`Terminar Atención Ticket`**. En la ventana modal registra el **`Tiempo dedicado para la atencion`** (`HH:mm:ss`), documenta la labor en **`Comentario`**, adjunta opcionalmente la evidencia (`RN-TIC-012`) y confirma con **`Si, terminarlo`**, pasando el ticket a estado **`REVISIÓN`**.
  3. **Control de Calidad — Observación (`REVISIÓN` $\rightarrow$ `OBSERVADO`):** El **Analista de Tickets** revisa la atención registrada en estado `REVISIÓN` (apoyándose en la Ficha Detallada `HU-TIC-003`). Si encuentra datos faltantes o inconformidad en la respuesta, abre el modal **`Observar Ticket`**, redacta el motivo (ej. *"falto agregar datos."*), adjunta opcionalmente evidencia y confirma con **`Si, observarlo`**. El ticket pasa a estado **`OBSERVADO`**, habilitando nuevamente para el especialista la acción **`Terminar Atención Ticket`**.
  4. **Cierre / Conformidad de Atención ($\rightarrow$ `ATENDIDO`):** Cuando la solución es conforme (o sobre cualquier ticket activo que ya superó el estado `SOLICITADO` y aún no está en `ATENDIDO`, según `RN-TIC-006`), el analista u operador autorizado abre el modal **`Cerrar Ticket`**, ingresa el comentario final (ej. *"ticket atendido."*) y un archivo adjunto opcional, y confirma con **`Si, cerrarlo`**. Con ello, el ticket alcanza el estado **`ATENDIDO`**, se detiene el reloj del indicador **Tiempo Transcurrido desde Aprobación** en la fecha y hora de este último movimiento (`RN-TIC-009`), se bloquea la edición del formulario general del ticket (`RN-TIC-006`) y se notifica en la bandeja interna y por correo electrónico al usuario solicitante (`RN-TIC-013`).
- **Paso previo en la operación (✅ Entregado):**  
  El **Especialista de Soporte** o el **Analista de Tickets** autenticado (`RN-GLO-002`) accede a la **Bandeja Principal de Tickets (`HU-TIC-001`)** —filtrando por *Solo mis asignados* o por los estados `ASIGNADO`, `SOPORTE`, `REVISIÓN` u `OBSERVADO`— luego de que el ticket fue asignado en el triaje (`HU-TIC-004`) o creado con especialista asignado (`HU-TIC-002`).
- **Paso posterior en la operación (✅ Entregado):**  
  Dependiendo de la transición ejecutada:
  1. Si el ticket pasó a **`SOPORTE`**, **`REVISIÓN`** u **`OBSERVADO`**: Continúa dentro del ciclo operativo de esta misma historia hasta alcanzar su resolución definitiva, mientras los tiempos (`Tiempo estimado`, `Tiempo dedicado` y `Tiempo Transcurrido`), comentarios de proceso y adjuntos por estado se actualizan en tiempo real en la **Ficha Detallada (`HU-TIC-003`)**.
  2. Si el ticket fue cerrado / dado por atendido (**`ATENDIDO`**): El **Solicitante** recibe la notificación interna y por correo electrónico (`RN-TIC-013`), consulta el detalle de la solución en `HU-TIC-003` y, en caso de disconformidad o persistencia del incidente, dispone del botón **`Apelar atención del Ticket` (`HU-TIC-006`)** para reabrir el caso a `SOLICITADO`.
  3. Cada cambio de estado queda asentado de manera automática e inmutable en el **Log de Movimientos de Ticket (`HU-TIC-008`)**.

- **Premisa de Estado Operativo:**  
  Las cuatro acciones de esta historia están condicionadas estrictamente al estado actual del ticket y a los permisos del operador (`RN-TIC-006`):
  - **Atender Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo en estado **`ASIGNADO`**.
  - **Terminar Atención Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo en estado **`SOPORTE`** o **`OBSERVADO`**.
  - **Observar Ticket** solo se muestra y permite ejecutarse cuando el ticket está activo en estado **`REVISIÓN`**.
  - **Cerrar Ticket (Dar por Atendido)** solo se muestra y permite ejecutarse cuando el ticket está activo en un estado que ya superó **`SOLICITADO`** y aún no es **`ATENDIDO`**; una vez alcanzado el estado **`ATENDIDO`**, la edición del formulario general del ticket queda bloqueada (`RN-TIC-006`).

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md`](../../02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Grilla: Disparador Rápido `Atender Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas con estado `ASIGNADO` cuando el usuario posee permiso de atención (`RN-TIC-006`). Al hacer clic, despliega la ventana modal **`Atender Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_atender_ticket_ticketera.png` y verificado con `RN-TIC-006`). |
| **Modal `Atender Ticket`: `Tiempo estimado de atencion`** | Campo selector de tiempo (`HH:mm:ss` con ícono de reloj) | No *(en captura actual)* | Permite al especialista registrar la duración proyectada de atención en formato horas, minutos y segundos (ej. `12:04:36`). Se guarda como metadato de tiempo del ticket (`RN-TIC-006`), visible en la sección `Tiempos` de la Ficha Detallada (`HU-TIC-003`) y en la exportación (`HU-TIC-007`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En la captura `assets/soporte_ticket_modal_atender_ticket_ticketera.png` no muestra asterisco obligatorio. Confirmar con el funcional si `Tiempo estimado de atencion` debe ser **obligatorio** al iniciar la atención y que su selector exprese una duración (`HH:mm:ss`) en lugar de una hora del día. |
| **Modal `Atender Ticket`: `Comentario`** | Área de texto multilínea | No | Permite registrar notas de inicio de diagnóstico o actividades. Si contiene texto, se guarda en **`Comentarios en el proceso`** vinculado al estado `SOPORTE` (`RN-TIC-012`, visible en `HU-TIC-003`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_atender_ticket_ticketera.png`). |
| **Modal `Atender Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite anexar opcionalmente un archivo al iniciar la atención. Valida formatos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint) y un peso máximo de **50 MB** (`RN-TIC-012`), almacenándolo en cloud asociado al estado `SOPORTE`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_atender_ticket_ticketera.png` y estandarizado con `RN-TIC-012` / `MSG-TIC-005`). |
| **Modal `Atender Ticket`: Botón `Si, atenderlo`** | Botón de acción primario (Confirmación) | **Sí** (para confirmar inicio de atención) | Asigna al usuario ejecutor como responsable (`Usuario asignado`) del ticket, guarda el `Tiempo estimado de atencion`, cambia el estado de `ASIGNADO` a **`SOPORTE`** (`RN-TIC-006`), persiste el comentario y adjunto bajo estado `SOPORTE` (`RN-TIC-012`), inserta el movimiento en el Log (`RN-TIC-011`) y muestra `MSG-TIC-003`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_atender_ticket_ticketera.png`). |
| **Modal `Atender Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Atender Ticket` sin modificar el estado ni los tiempos del ticket. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_atender_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Terminar Atención Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas cuyo estado es `SOPORTE` u `OBSERVADO` cuando el usuario posee permiso para terminar atención (`RN-TIC-006`). Al hacer clic, abre la ventana modal **`Terminar Atención Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png` y verificado con `RN-TIC-006`). |
| **Modal `Terminar Atención Ticket`: `Tiempo dedicado para la atencion`** | Campo selector de tiempo (`HH:mm:ss` con ícono de reloj) | No *(en captura actual)* | Permite al especialista registrar la duración real invertida en la atención (ej. `00:30:00`). Se guarda como metadato del ticket (`RN-TIC-006`), visible en la sección `Tiempos` de `Vista de Ticket` (`HU-TIC-003`) y en el reporte exportable (`HU-TIC-007`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar con el funcional si `Tiempo dedicado para la atencion` debe ser **obligatorio** al culminar la atención y si, cuando un ticket reingresa desde `OBSERVADO`, el nuevo tiempo registrado reemplaza o se suma al tiempo dedicado anterior. |
| **Modal `Terminar Atención Ticket`: `Comentario`** | Área de texto multilínea | No | Permite detallar la solución técnica ejecutada o el levantamiento de observaciones. Si contiene texto, se guarda en **`Comentarios en el proceso`** vinculado al estado `REVISIÓN` (`RN-TIC-012`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png`). |
| **Modal `Terminar Atención Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite adjuntar opcionalmente evidencia de la solución técnica (máximo **50 MB**, formatos autorizados según `RN-TIC-012`), quedando almacenado en cloud bajo el estado `REVISIÓN`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png` y validado con `RN-TIC-012`). |
| **Modal `Terminar Atención Ticket`: Botón `Si, terminarlo`** | Botón de acción primario (Confirmación) | **Sí** (para confirmar paso a revisión) | Guarda el `Tiempo dedicado para la atencion`, cambia el estado del ticket de `SOPORTE` u `OBSERVADO` a **`REVISIÓN`** (`RN-TIC-006`), persiste el comentario y adjunto bajo estado `REVISIÓN` (`RN-TIC-012`), registra el movimiento en el Log (`RN-TIC-011`) y muestra `MSG-TIC-003`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png`). |
| **Modal `Terminar Atención Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Terminar Atención Ticket` manteniendo el ticket en su estado previo (`SOPORTE` u `OBSERVADO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Observar Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible únicamente en filas con estado `REVISIÓN` cuando el usuario posee permiso de observación (`RN-TIC-006`). Al hacer clic, despliega la ventana modal **`Observar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_observar_ticket_ticketera.png` y verificado con `RN-TIC-006`). |
| **Modal `Observar Ticket`: `Comentario`** | Área de texto multilínea | No *(en captura actual)* | Permite al analista especificar las observaciones o datos faltantes detectados en la revisión (ej. *"falto agregar datos."*). Se guarda en **`Comentarios en el proceso`** vinculado al estado `OBSERVADO` (`RN-TIC-012`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En la captura `assets/soporte_ticket_modal_observar_ticket_ticketera.png` el campo `Comentario` no tiene asterisco obligatorio. Confirmar con el funcional si al observar un ticket el `Comentario` debe ser **obligatorio** para que el especialista conozca qué debe corregir. |
| **Modal `Observar Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite cargar opcionalmente una captura o documento que evidencie la observación (máximo **50 MB**, formatos autorizados según `RN-TIC-012`), vinculado al estado `OBSERVADO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_observar_ticket_ticketera.png` y validado con `RN-TIC-012`). |
| **Modal `Observar Ticket`: Botón `Si, observarlo`** | Botón de acción primario (Confirmación) | **Sí** (para confirmar observación) | Ejecuta la transición del ticket de `REVISIÓN` a **`OBSERVADO`** (`RN-TIC-006`), guarda el comentario y el archivo adjunto en cloud bajo estado `OBSERVADO` (`RN-TIC-012`), registra el movimiento en el Log (`RN-TIC-011`) y muestra `MSG-TIC-003`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_observar_ticket_ticketera.png`). |
| **Modal `Observar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Observar Ticket` conservando el ticket en estado `REVISIÓN`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_observar_ticket_ticketera.png`). |
| **Grilla: Disparador Rápido `Cerrar Ticket` (Por Fila)** | Botón de ícono contextual en fila | No aplica | Visible en filas activas cuyo estado ya superó `SOLICITADO` y aún no es `ATENDIDO` cuando el operador posee permiso de cierre (`RN-TIC-006`). Al hacer clic, abre la ventana modal **`Cerrar Ticket`**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_cerrar_ticket_ticketera.png` y verificado con `RN-TIC-006`). |
| **Modal `Cerrar Ticket`: `Comentario`** | Área de texto multilínea | No | Permite ingresar la nota final de cierre y conformidad de atención (ej. *"ticket atendido."*). Si contiene texto, se guarda en **`Comentarios en el proceso`** vinculado al estado `ATENDIDO` (`RN-TIC-012`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_cerrar_ticket_ticketera.png`). |
| **Modal `Cerrar Ticket`: `Archivo Adjunto`** | Cargador de archivo (*"Arrastra y suelta tus archivos o Examina"*) | No | Permite anexar opcionalmente el sustento final de cierre (máximo **50 MB**, formatos autorizados según `RN-TIC-012`), almacenándolo en cloud bajo el estado `ATENDIDO`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_cerrar_ticket_ticketera.png` y validado con `RN-TIC-012`). |
| **Modal `Cerrar Ticket`: Botón `Si, cerrarlo`** | Botón de acción primario (Rojo) | **Sí** (para confirmar cierre / atención) | Cambia el estado del ticket a **`ATENDIDO`** (`RN-TIC-006`), bloquea la opción `Editar` del formulario general del ticket (`RN-TIC-006`), detiene el reloj de `Tiempo Transcurrido` (`RN-TIC-009`), guarda el comentario y adjunto bajo estado `ATENDIDO` (`RN-TIC-012`), inserta el movimiento en el Log (`RN-TIC-011`) y notifica en sistema y por correo al solicitante (`RN-TIC-013`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_cerrar_ticket_ticketera.png`). |
| **Modal `Cerrar Ticket`: Botón `Cancelar` / Ícono `X`** | Botón secundario de cierre | No | Cierra el modal `Cerrar Ticket` sin modificar el estado del ticket. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_modal_cerrar_ticket_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La consulta, paginación y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - El formulario de **Creación y Edición general del Ticket** (cubierto en `HU-TIC-002`; esta historia solo aplica el bloqueo de edición una vez alcanzado el estado `ATENDIDO` según `RN-TIC-006`).
> - La visualización de la **Ficha Detallada del Ticket (`Vista de Ticket`)**, descarga de adjuntos y muro de comentarios colaborativos con menciones `@usuario` (cubierto en `HU-TIC-003`).
> - Las acciones previas de **Triaje**: `Aprobar Ticket` (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`), `Rechazar Ticket` (`SOLICITADO` $\rightarrow$ `CERRADO`) y `Asignar Ticket` (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`) (cubierto en `HU-TIC-004`).
> - La **Apelación de Rechazo** (`CERRADO` $\rightarrow$ `SOLICITADO`) y la **Apelación de Atención** (`ATENDIDO` $\rightarrow$ `SOLICITADO`) por parte del solicitante (cubierto en `HU-TIC-006`).
> - La **Baja Lógica (`Borrar`)** en estado `SOLICITADO` y la **Exportación de Tickets** (cubierto en `HU-TIC-007`).
> - La consulta de la bandeja global y línea de tiempo del **Log de Movimientos de Ticket** (cubierto en `HU-TIC-008`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-006`** | **Máquina de Estados de Atención Técnica, Revisión, Observación y Cierre Final** | La fase de ejecución técnica y cierre de un ticket cumple las siguientes reglas de transición: 1) **Atender Ticket (`ASIGNADO` $\rightarrow$ `SOPORTE`):** Disponible únicamente en estado `ASIGNADO` para operadores con permiso de atención; asigna al usuario ejecutor como responsable del ticket, guarda el `Tiempo estimado de atención` y permite registrar comentario y adjunto; 2) **Terminar Atención (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`):** Disponible cuando el ticket está en `SOPORTE` o fue `OBSERVADO`, guardando el `Tiempo dedicado para la atención`, comentario y archivo adjunto; 3) **Observar Ticket (`REVISIÓN` $\rightarrow$ `OBSERVADO`):** Disponible únicamente cuando el ticket se encuentra en estado `REVISIÓN`, permitiendo devolverlo a soporte con comentario de observación y archivo adjunto; y 4) **Cerrar / Dar por Atendido (`Cualquier estado activo distinto de SOLICITADO y ATENDIDO` $\rightarrow$ `ATENDIDO`):** Disponible para operadores con permiso de cierre sobre tickets activos que ya superaron el estado `SOLICITADO` y aún no están en `ATENDIDO`, registrando comentario y archivo adjunto de cierre y bloqueando la edición del formulario general del ticket una vez alcanzado el estado `ATENDIDO`. | ⚠️ Confirmar si los campos `Tiempo estimado de atencion` y `Tiempo dedicado para la atencion` deben ser obligatorios en sus respectivos modales, y si la acción `Cerrar Ticket` tampoco debe mostrarse cuando el ticket se encuentra en estado `CERRADO` (rechazado en triaje) o `ELIMINADO`. |
| **`RN-TIC-009`** | **Detención del Reloj de Tiempo Transcurrido al Alcanzar Estado Atendido** | Cuando el ticket alcanza el estado **`ATENDIDO`** mediante la acción `Cerrar Ticket`, el indicador `Tiempo Transcurrido` detiene su cómputo tomando como **Fecha de Corte (`EndTime`)** la fecha y hora exacta de su último movimiento registrado, calculando la diferencia contra la fecha en que ingresó a `EN ATENCIÓN` (o `ASIGNADO` si fue asignado directamente). Mientras el ticket se encuentre en `SOPORTE`, `REVISIÓN` u `OBSERVADO`, el reloj continúa calculándose dinámicamente contra la fecha y hora actual. | ✅ Validado en el catálogo oficial de reglas del dominio. |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Cada vez que el operador confirma cualquiera de los cuatro modales (`SOPORTE`, `REVISIÓN`, `OBSERVADO` o `ATENDIDO`), el sistema inserta de manera automática y atómica un registro inmutable en el Log de Movimientos asociando el ticket, el nuevo estado alcanzado, el usuario autenticado ejecutor y la estampa de fecha y hora exacta. | ✅ Validado. |
| **`RN-TIC-012`** | **Validación de Archivos Adjuntos y Asociación de Comentarios por Estado del Ticket** | Todo archivo adjunto cargado opcionalmente en los modales `Atender Ticket`, `Terminar Atención Ticket`, `Observar Ticket` o `Cerrar Ticket` se valida para admitir únicamente Imágenes (`JPG`, `PNG`, `GIF`), comprimidos (`.zip`, `.rar`), documentos `PDF` y ofimática (`Word`, `Excel`, `PowerPoint`) con un peso máximo unificado de **50 MB** por archivo, almacenándose en el repositorio cloud bajo el nuevo estado alcanzado (`SOPORTE`, `REVISIÓN`, `OBSERVADO` o `ATENDIDO`) y vinculado al usuario que lo subió. Si no se adjunta archivo, no se genera registro vacío de adjunto; asimismo, los comentarios capturados se registran como `Comentarios en el proceso` asociados al estado alcanzado, evitando insertar tarjetas de comentario vacías cuando el campo se deje en blanco. | ✅ Validado (corrigiendo en el nuevo sistema la discrepancia del límite de tamaño en modales y la inserción de comentarios vacíos detectada en el sistema origen). |
| **`RN-TIC-013`** | **Regla de Notificaciones Internas y Despacho de Correo con Dirección Alternativa** | Al pasar un ticket al estado **`ATENDIDO`** (mediante el modal `Cerrar Ticket`), el sistema notifica tanto en la bandeja de notificaciones internas de la aplicación como por correo electrónico al usuario creador del ticket (`Solicitante`). Si el destinatario tiene habilitada la opción de recepción de correos y configurada su dirección de correo secundaria/operativa, el despacho se dirige prioritariamente a dicha dirección secundaria; en caso contrario, utiliza su correo principal. | ⚠️ Confirmar si cuando el ticket pasa a estado **`OBSERVADO`** (`Observar Ticket`) se debe notificar en campana interna y/o por correo al **Especialista de Soporte asignado** y/o al usuario creador del ticket. |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | Ningún ticket puede ejecutar transiciones fuera de los estados previos autorizados en la máquina de estados (`RN-TIC-006`); toda operación valida en servidor la vigencia del estado previo antes de aplicar el cambio. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | La visualización de los botones de acción rápida en la bandeja y la ejecución en servidor de las operaciones de atender, terminar atención, observar y cerrar exigen sesión autenticada activa y posesión de los permisos específicos correspondientes a `Especialista de Soporte` o `Analista de Tickets` provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-TIC-003`: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*
- **Mensajes de Confirmación (Ventanas Modales):**  
  - **Modal `Atender Ticket`:** Título *"Atender Ticket"* — Texto: *"Estas seguro que desea atender el ticket?"* — Controles: `Tiempo estimado de atencion`, `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, atenderlo`**.  
  - **Modal `Terminar Atención Ticket`:** Título *"Terminar Atención Ticket"* — Texto: *"Estas seguro que desea terminar de atender el ticket?"* — Controles: `Tiempo dedicado para la atencion`, `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, terminarlo`**.  
  - **Modal `Observar Ticket`:** Título *"Observar Ticket"* — Texto: *"Estas seguro que desea observar el ticket?"* — Controles: `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, observarlo`**.  
  - **Modal `Cerrar Ticket`:** Título *"Cerrar Ticket"* — Texto: *"Estas seguro que desea cerrar el ticket?"* — Controles: `Comentario`, `Archivo Adjunto` — Botones: **`Cancelar`** / **`Si, cerrarlo`**.
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-005`: *"El archivo adjunto excede el tamaño máximo permitido de 50 MB o su formato no se encuentra entre los tipos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint)."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir mensaje de validación específico si se establece la obligatoriedad del formato de tiempo (`HH:mm:ss`) para `Tiempo estimado de atencion` y `Tiempo dedicado para la atencion`, o del campo `Comentario` al ejecutar `Observar Ticket`.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Ventana Modal `Atender Ticket` (`ASIGNADO` $\rightarrow$ `SOPORTE`)
* **Archivo local:** [`assets/soporte_ticket_modal_atender_ticket_ticketera.png`](assets/soporte_ticket_modal_atender_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal centrada **`Atender Ticket`** superpuesta sobre una fila en estado `ASIGNADO` de la Bandeja Principal de Tickets. Presenta un ícono circular superior con una llave inglesa sobre fondo turquesa claro, el título **`Atender Ticket`**, el subtítulo *"Estas seguro que desea atender el ticket?"*, el botón **`X`** de cierre y tres controles de formulario:
  1. **`Tiempo estimado de atencion`**: Campo de tiempo con valor `12:04:36` e ícono de reloj a la derecha.
  2. **`Comentario`**: Área de texto multilínea para observaciones de inicio de atención.
  3. **`Archivo Adjunto`**: Zona de carga de archivo con la leyenda *"Arrastra y suelta tus archivos o Examina"*.
  En el pie del modal se ubican los botones **`Cancelar`** y **`Si, atenderlo`** (primario).
* **Comportamiento esperado en el nuevo sistema:** Mantener la captura del `Tiempo estimado de atención` (`HH:mm:ss`), la ratificación del usuario ejecutor como responsable del ticket, el cambio de estado a `SOPORTE` (`RN-TIC-006`), la asociación del comentario y adjunto (hasta 50 MB) al estado `SOPORTE` (`RN-TIC-012`) y el registro en el Log de Movimientos (`RN-TIC-011`).

### Referencia Visual 02: Ventana Modal `Terminar Atención Ticket` (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`)
* **Archivo local:** [`assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png`](assets/soporte_ticket_modal_terminar_atencion_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Terminar Atención Ticket`** desplegada sobre un ticket en estado `SOPORTE` (u `OBSERVADO`). Presenta en la parte superior un ícono circular con un cohete, el encabezado **`Terminar Atención Ticket`**, el subtítulo *"Estas seguro que desea terminar de atender el ticket?"* y tres campos:
  1. **`Tiempo dedicado para la atencion`**: Selector de tiempo en formato `HH:mm:ss` (mostrando `00:30:00`) con ícono de reloj.
  2. **`Comentario`**: Área de texto multilínea para detallar la solución aplicada.
  3. **`Archivo Adjunto`**: Zona de carga de archivo (*"Arrastra y suelta tus archivos o Examina"*).
  En la parte inferior presenta los botones **`Cancelar`** y **`Si, terminarlo`**.
* **Comportamiento esperado en el nuevo sistema:** Conservar el registro del `Tiempo dedicado para la atención` (`HH:mm:ss`), la transición de `SOPORTE` u `OBSERVADO` hacia `REVISIÓN` (`RN-TIC-006`), la asociación del comentario y adjunto (hasta 50 MB) al estado `REVISIÓN` (`RN-TIC-012`) y el registro automático en el Log de Movimientos (`RN-TIC-011`).

### Referencia Visual 03: Ventana Modal `Observar Ticket` (`REVISIÓN` $\rightarrow$ `OBSERVADO`)
* **Archivo local:** [`assets/soporte_ticket_modal_observar_ticket_ticketera.png`](assets/soporte_ticket_modal_observar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Observar Ticket`** desplegada desde una fila que se encuentra en estado `REVISIÓN`. Presenta un ícono circular superior de exclamación, el título **`Observar Ticket`**, el subtítulo *"Estas seguro que desea observar el ticket?"* y dos controles de captura:
  1. **`Comentario`**: Área de texto multilínea con el texto de ejemplo *"falto agregar datos."*.
  2. **`Archivo Adjunto`**: Zona de carga de archivo (*"Arrastra y suelta tus archivos o Examina"*).
  En el pie del modal se muestran los botones **`Cancelar`** y **`Si, observarlo`**.
* **Comportamiento esperado en el nuevo sistema:** Mantener la transición de `REVISIÓN` a `OBSERVADO` (`RN-TIC-006`), almacenando el comentario y el archivo adjunto (hasta 50 MB) bajo el estado `OBSERVADO` (`RN-TIC-012`), registrando el movimiento en el Log (`RN-TIC-011`) y devolviendo el ticket al ciclo de soporte para que el especialista pueda volver a ejecutar `Terminar Atención Ticket`.

### Referencia Visual 04: Ventana Modal `Cerrar Ticket` ($\rightarrow$ `ATENDIDO`)
* **Archivo local:** [`assets/soporte_ticket_modal_cerrar_ticket_ticketera.png`](assets/soporte_ticket_modal_cerrar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal **`Cerrar Ticket`** desplegada sobre un ticket en estado `REVISIÓN`. Presenta en la parte superior un ícono circular naranja de caja de archivo, el encabezado **`Cerrar Ticket`**, el subtítulo *"Estas seguro que desea cerrar el ticket?"* y dos controles:
  1. **`Comentario`**: Área de texto multilínea con el texto *"ticket atendido."*.
  2. **`Archivo Adjunto`**: Zona de carga de archivo (*"Arrastra y suelta tus archivos o Examina"*).
  En el pie del modal se ubican los botones **`Cancelar`** y **`Si, cerrarlo`** (primario en color rojo).
* **Comportamiento esperado en el nuevo sistema:** Mantener la transición del ticket al estado **`ATENDIDO`** (`RN-TIC-006`), garantizando que al confirmar con **`Si, cerrarlo`** se detenga el cómputo de `Tiempo Transcurrido desde Aprobación` (`RN-TIC-009`), se bloquee la edición del formulario general del ticket (`RN-TIC-006`), se guarden el comentario y el archivo adjunto (hasta 50 MB) bajo el estado `ATENDIDO` (`RN-TIC-012`), se registre el movimiento en el Log (`RN-TIC-011`) y se notifique en sistema y por correo electrónico al solicitante creador (`RN-TIC-013`).

### Referencia Visual 05: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se rediseña el selector de duración (`HH:mm:ss`) para los campos `Tiempo estimado de atencion` y `Tiempo dedicado para la atencion`.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets` (Acciones modales de atención técnica, observación y cierre en Bandeja Principal)  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-005`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md`](../../02_contexto/flujos/ticketera/ejecucion_control_atencion_tecnica_tickets.md) (`FLUJO-TIC-SOP-ATENCION`) y flujo predecesor de triaje [`02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md`](../../02_contexto/flujos/ticketera/triaje_aprobacion_rechazo_asignacion_tickets.md) (`FLUJO-TIC-SOP-TRIAJE`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 5, `HU-TIC-005`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-006`, `RN-TIC-009`, `RN-TIC-011`, `RN-TIC-012`, `RN-TIC-013`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
