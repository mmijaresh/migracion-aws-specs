# Flujo de Negocio: Triaje de Tickets — Aprobación (Individual y Masiva), Rechazo Directo y Asignación a Especialista

> **Código de Flujo:** `FLUJO-TIC-SOP-TRIAJE`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-004`, `HU-TIC-001`, `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-005`, `HU-TIC-006`, `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-18  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación transaccional de extremo a extremo correspondiente a la etapa de **Triaje de Tickets** dentro del dominio **Ticketera**. Permite al **Analista de Tickets** evaluar, clasificar operativamente y canalizar los tickets de incidencia o requerimiento que ingresan a la **Bandeja Principal de Tickets (`HU-TIC-001`)** en estado `SOLICITADO` (ya sea por creación reciente en `HU-TIC-002` o por reapertura producto de una apelación en `HU-TIC-006`), así como derivar los tickets aprobados en estado `EN ATENCIÓN` hacia el especialista de soporte responsable de su resolución técnica.

El proceso de triaje gobierna cuatro operaciones transaccionales regidas por la máquina de estados del dominio (`RN-TIC-005`):
1. **Aprobación Individual de Ticket (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`):** Mediante la ventana modal de confirmación **`Aprobar Ticket`**, el analista valida la procedencia de un ticket en estado `SOLICITADO` y autoriza su ingreso a la cola de atención, dando inicio al cómputo del indicador **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`).
2. **Aprobación Masiva de Tickets (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`):** Mediante las casillas de selección por fila de la bandeja principal (habilitadas exclusivamente para registros en estado `SOLICITADO`) y la acción grupal **`Aprobar`**, el analista aprueba simultáneamente un lote de tickets solicitados, optimizando la carga operativa en horas punta.
3. **Rechazo Directo de Ticket (`SOLICITADO` $\rightarrow$ `CERRADO`):** Mediante la ventana modal **`Rechazar Ticket`**, el analista desestima un ticket improcedente, duplicado o con datos inválidos que se encuentra en estado `SOLICITADO`, registrando un comentario de sustento y opcionalmente un archivo adjunto de evidencia (`RN-TIC-012`), tras lo cual el ticket pasa a estado `CERRADO` y se notifica en sistema y por correo electrónico al usuario solicitante (`RN-TIC-013`).
4. **Asignación de Ticket a Especialista (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`):** Mediante la ventana modal **`Asignar Ticket`**, el analista selecciona obligatoriamente a un **Especialista de Soporte (`Usuario`)** sobre un ticket que se encuentra en estado `EN ATENCIÓN`, pudiendo añadir un comentario de instrucción y un archivo adjunto (`RN-TIC-012`), con lo cual el ticket transita a estado `ASIGNADO` y queda listo para iniciar su ejecución técnica (`HU-TIC-005`).

En todas las transiciones, el sistema asienta de manera automática e inmutable el cambio de estado en el **Log de Movimientos de Ticket** (`RN-TIC-011`), vincula los comentarios de proceso y los archivos adjuntos al nuevo estado alcanzado (`RN-TIC-012`) y despacha las notificaciones correspondientes (`RN-TIC-013`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Analista de Tickets** | Humano (Triaje y Control) | Evalúa los tickets en estado `SOLICITADO` dentro de la bandeja principal, ejecuta la aprobación individual o masiva (`EN ATENCIÓN`), rechaza con sustento aquellos improcedentes (`CERRADO`) y asigna los tickets aprobados a un especialista de soporte (`ASIGNADO`). |
| **Solicitante (Gestor de Obra / Gestor TDP)** | Humano (Operación / Destinatario) | Recibe la notificación interna y por correo electrónico cuando su ticket es rechazado (`CERRADO`) en el triaje, quedando habilitado para consultar el motivo en la ficha detallada (`HU-TIC-003`) o presentar una apelación de rechazo (`HU-TIC-006`). |
| **Especialista de Soporte (Usuario Asignado)** | Humano (Resolución Técnica) | Es seleccionado en el modal `Asignar Ticket` como responsable técnico del caso y recibe el ticket en estado `ASIGNADO` dentro de su bandeja de trabajo para iniciar la atención (`HU-TIC-005`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Valida los permisos del operador y el estado previo del ticket (`RN-TIC-005`), ejecuta la transición de estado individual o por lote, persiste el comentario de proceso, inserta el hito inmutable en el Log de Movimientos (`RN-TIC-011`) y activa el reloj de tiempo transcurrido (`RN-TIC-009`). |
| **Repositorio de Almacenamiento Cloud y Servicio de Notificaciones** | Sistemas Integrados | Almacena de forma segura los archivos adjuntos cargados en los modales de rechazo y asignación (hasta 50 MB, `RN-TIC-012`) y despacha alertas en la campana interna y por correo electrónico (`RN-TIC-013`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario operador debe contar con una sesión autenticada activa y poseer el rol de **Analista de Tickets** con los permisos específicos de triaje (aprobación, rechazo y asignación) provistos por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- El ticket (o conjunto de tickets) a gestionar debe existir en la **Bandeja Principal de Tickets (`HU-TIC-001`)** y encontrarse dentro del alcance de visibilidad del analista (`RN-TIC-010`).
- Para ejecutar **Aprobar Ticket** (individual o masivo) o **Rechazar Ticket**, el ticket debe encontrarse estrictamente en estado **`SOLICITADO`** (`RN-TIC-005`).
- Para ejecutar **Asignar Ticket**, el ticket debe encontrarse estrictamente en estado **`EN ATENCIÓN`** y deben existir usuarios activos con el rol de **Especialista de Soporte** habilitados para figurar en la lista desplegable `Usuario*` (`RN-TIC-005`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 — Aprobación Individual (`Aprobar Ticket`):** Clic sobre el ícono de acción rápida de aprobación en una fila de la Bandeja Principal de Tickets (`HU-TIC-001`) cuyo estado sea `SOLICITADO`.
- **Disparador 2 — Aprobación Masiva (`Aprobar` por lote):** Selección de una o varias casillas de verificación en filas con estado `SOLICITADO` en la Bandeja Principal de Tickets y clic en la acción grupal **`Aprobar`**.
- **Disparador 3 — Rechazo Directo (`Rechazar Ticket`):** Clic sobre el ícono de acción rápida de rechazo en una fila de la Bandeja Principal de Tickets cuyo estado sea `SOLICITADO`.
- **Disparador 4 — Asignación a Especialista (`Asignar Ticket`):** Clic sobre el ícono de acción rápida de asignación en una fila de la Bandeja Principal de Tickets cuyo estado sea `EN ATENCIÓN`.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Analista Inicia Acción de Triaje en Bandeja Principal"])
    end_approved(["🔴 Fin: Ticket(s) Aprobado(s) en Estado EN ATENCIÓN"])
    end_rejected(["🔴 Fin: Ticket Rechazado en Estado CERRADO y Solicitante Notificado"])
    end_assigned(["🔴 Fin: Ticket Asignado a Especialista en Estado ASIGNADO"])
    end_cancel(["🔴 Fin: Acción Cancelada / Transición Bloqueada"])
    end_abort(["🔴 Fin: Aborto Transaccional con Reversión Completa"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Analista de Tickets (Operador de Triaje)"]
            start_node --> dec_accion{"¿Qué operación de triaje<br>selecciona en la bandeja?"}
            step_modal_aprobar["Visualizar modal Aprobar Ticket y confirmar con botón: Si, aprobarlo"]
            step_lote_aprobar["Marcar casillas de tickets en estado SOLICITADO y confirmar acción masiva Aprobar"]
            step_modal_rechazar["Completar modal Rechazar Ticket: ingresar Comentario de motivo, Archivo Adjunto opcional y pulsar: Si, rechazarlo"]
            step_modal_asignar["Completar modal Asignar Ticket: seleccionar Usuario* (Especialista), Comentario opcional, Archivo Adjunto opcional y pulsar: Si, asignarlo"]
            step_corregir["Corregir campo obligatorio o reemplazar archivo que supere 50 MB / formato no permitido"]
        end

        subgraph S2 ["2. Sistema Central (Motor de Máquina de Estados y Validaciones RN-TIC-005)"]
            dec_accion -- "1. Aprobar Individual" --> dec_val_aprobar{"¿Ticket activo en estado<br>SOLICITADO y con permiso?<br>(RN-TIC-005)"}
            dec_val_aprobar -- "No" --> err_trans["Bloquear transición y mostrar alerta de estado o permiso inválido (MSG-TIC-006)"]
            dec_val_aprobar -- "Sí" --> step_modal_aprobar

            dec_accion -- "2. Aprobar Masivo" --> dec_val_lote{"¿Todos los tickets marcados<br>están en SOLICITADO?<br>(RN-TIC-005)"}
            dec_val_lote -- "No" --> err_lote["Bloquear selección/lote y mostrar restricción de estado SOLICITADO (MSG-TIC-008)"]
            dec_val_lote -- "Sí" --> step_lote_aprobar

            dec_accion -- "3. Rechazar Ticket" --> dec_val_rechazar{"¿Ticket activo en estado<br>SOLICITADO y con permiso?<br>(RN-TIC-005)"}
            dec_val_rechazar -- "No" --> err_trans
            dec_val_rechazar -- "Sí" --> step_modal_rechazar

            dec_accion -- "4. Asignar Ticket" --> dec_val_asignar{"¿Ticket activo en estado<br>EN ATENCIÓN y con permiso?<br>(RN-TIC-005)"}
            dec_val_asignar -- "No" --> err_trans
            dec_val_asignar -- "Sí" --> step_modal_asignar

            err_trans --> end_cancel
            err_lote --> end_cancel

            step_modal_aprobar --> dec_conf_aprobar{"¿Confirma o Cancela?"}
            dec_conf_aprobar -- "Cancelar" --> end_cancel
            dec_conf_aprobar -- "Si, aprobarlo" --> step_trans_atencion["Cambiar estado a EN ATENCIÓN e iniciar hito de Tiempo Transcurrido (RN-TIC-009)"]

            step_lote_aprobar --> dec_conf_lote{"¿Confirma aprobación<br>del lote?"}
            dec_conf_lote -- "Cancelar" --> end_cancel
            dec_conf_lote -- "Confirmar" --> step_trans_lote["Cambiar estado de todos los tickets seleccionados a EN ATENCIÓN en transacción controlada"]

            step_modal_rechazar --> dec_conf_rechazar{"¿Confirma o Cancela?"}
            dec_conf_rechazar -- "Cancelar" --> end_cancel
            dec_conf_rechazar -- "Si, rechazarlo" --> dec_val_adj_rec{"¿Datos y Archivo Adjunto<br>(<=50 MB) válidos?<br>(RN-TIC-012)"}
            dec_val_adj_rec -- "No" --> err_val["Mostrar alerta de validación o archivo inválido (MSG-TIC-005)"]
            err_val --> step_corregir
            step_corregir --> dec_accion
            dec_val_adj_rec -- "Sí" --> step_trans_cerrado["Cambiar estado a CERRADO y asociar Comentario de Proceso al estado CERRADO"]

            step_modal_asignar --> dec_conf_asignar{"¿Confirma o Cancela?"}
            dec_conf_asignar -- "Cancelar" --> end_cancel
            dec_conf_asignar -- "Si, asignarlo" --> dec_val_asig_form{"¿Seleccionó Usuario* especialista<br>y adjunto válido (<=50 MB)?<br>(RN-TIC-005 / RN-TIC-012)"}
            dec_val_asig_form -- "No" --> err_val
            dec_val_asig_form -- "Sí" --> step_trans_asignado["Actualizar Usuario Asignado, cambiar estado a ASIGNADO y asociar Comentario de Proceso"]
        end

        subgraph S3 ["3. Almacenamiento Cloud, Log de Movimientos y Notificaciones"]
            step_trans_atencion --> step_log_aprob["Insertar movimiento EN ATENCIÓN en Log de Movimientos (RN-TIC-011) y mostrar éxito (MSG-TIC-003)"]
            step_trans_lote --> step_log_lote["Insertar movimiento EN ATENCIÓN por cada ticket del lote en Log de Movimientos (RN-TIC-011, MSG-TIC-003)"]
            step_log_aprob --> end_approved
            step_log_lote --> end_approved

            step_trans_cerrado --> step_cloud_rec["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado CERRADO (RN-TIC-012)"]
            step_cloud_rec --> dec_ok_rec{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_rec -- "No (Fallo)" --> step_abort["Ejecutar ABORT_CLEANUP: eliminar archivo huérfano y revertir cambio de estado"]
            step_abort --> end_abort
            dec_ok_rec -- "Sí" --> step_log_rec["Insertar movimiento CERRADO en Log de Movimientos (RN-TIC-011)"]
            step_log_rec --> step_notif_rec["Notificar en sistema y por correo al Solicitante creador del ticket (RN-TIC-013, MSG-TIC-003)"]
            step_notif_rec --> end_rejected

            step_trans_asignado --> step_cloud_asig["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado ASIGNADO (RN-TIC-012)"]
            step_cloud_asig --> dec_ok_asig{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_asig -- "No (Fallo)" --> step_abort
            dec_ok_asig -- "Sí" --> step_log_asig["Insertar movimiento ASIGNADO en Log de Movimientos (RN-TIC-011, MSG-TIC-003)"]
            step_log_asig --> end_assigned
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Aprobación Individual y Aprobación Masiva de Tickets (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`)
- **Actor Responsable:** Analista de Tickets / Sistema Central.
- **Acción Operativa:**
  1. **Modalidad Individual (`Aprobar Ticket`):** Sobre una fila en estado `SOLICITADO` en la Bandeja Principal de Tickets (`HU-TIC-001`), el analista presiona la acción rápida de aprobación. El sistema despliega el modal de confirmación **`Aprobar Ticket`** con la pregunta *"¿Estás seguro que desea aprobar el ticket?"* y los botones **`Cancelar`** y **`Si, aprobarlo`**.
  2. **Modalidad Masiva (`Aprobar` por lote):** El analista marca las casillas de verificación de múltiples filas en estado `SOLICITADO` (las filas en cualquier otro estado tienen la casilla deshabilitada u oculta según `RN-TIC-005`) y ejecuta la acción masiva **`Aprobar`**.
  3. Al confirmar, el sistema verifica en servidor que cada ticket continúe activo en estado `SOLICITADO`, actualiza su estado a **`EN ATENCIÓN`** y registra de forma automática e inmutable el movimiento en el **Log de Movimientos de Ticket** (`RN-TIC-011`) con el usuario ejecutor y la fecha y hora exacta, la cual pasa a ser el hito de inicio (`StartTime`) para el cálculo del **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`).
- **Tiempo Límite Estimado (Timeout):** 3 segundos (individual) / 5 segundos (lote masivo).
- **Resultado en ÉXITO:** El ticket (o lote de tickets) cambia su insignia de estado en la grilla a `EN ATENCIÓN`, se presenta el mensaje de confirmación `MSG-TIC-003` y se habilita en la fila la acción de siguiente etapa (`Asignar Ticket`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Cambio Concurrente de Estado)`: Si otro analista aprobó, rechazó o dio de baja el ticket segundos antes de confirmar el modal $\rightarrow$ El sistema aborta la transición sobre el registro afectado, informa con `MSG-TIC-006` / `MSG-TIC-008` y refresca la grilla.
  - `FALLO(Sin Permiso de Aprobación)`: Si un usuario sin permiso intenta invocar la acción $\rightarrow$ Se bloquea la operación con `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Modal `Aprobar Ticket` cerrado, fila actualizada con insignia `EN ATENCIÓN` y reloj de `Tiempo Transcurrido` activo.
  - *Estado del Objeto de Negocio:* Transición de `SOLICITADO` a `EN ATENCIÓN`.
  - *Auditoría y Logs:* Nuevo registro en el Log de Movimientos con estado `EN ATENCIÓN`.

### PASO 2: Rechazo Directo de Ticket en Triaje (`SOLICITADO` $\rightarrow$ `CERRADO`)
- **Actor Responsable:** Analista de Tickets / Sistema Central / Servicio de Notificaciones.
- **Acción Operativa:**
  1. Sobre una fila en estado `SOLICITADO`, el analista acciona el botón rápido de rechazo. El sistema despliega la ventana modal **`Rechazar Ticket`** con el subtítulo *"¿Estás seguro que desea rechazar el ticket?"*, el área de texto **`Comentario`**, el cargador **`Archivo Adjunto`** (*"Arrastra y suelta tus archivos o Examina"*) y los botones **`Cancelar`** y **`Si, rechazarlo`**.
  2. Si el analista adjunta un archivo de sustento, el sistema valida que su tamaño no exceda los **50 MB** y que pertenezca a los formatos permitidos (Imágenes JPG/PNG/GIF, comprimidos ZIP/RAR, PDF, Word, Excel, PowerPoint, según `RN-TIC-012`).
  3. Al pulsar **`Si, rechazarlo`**, el sistema ejecuta atómicamente:
     - El cambio de estado del ticket de `SOLICITADO` a **`CERRADO`** (`RN-TIC-005`).
     - El registro del comentario como **Comentario de Proceso** asociado al estado `CERRADO` y al analista ejecutor (evitando crear registros de comentario en blanco si no se digitó texto, `RN-TIC-012`).
     - La subida del archivo adjunto (si fue cargado) al almacenamiento cloud asociado al estado `CERRADO` (`RN-TIC-012`).
     - La inserción del hito `CERRADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
     - El despacho de la notificación interna en el sistema y el envío de correo electrónico al **Solicitante (`Usuario creación`)** informando el cierre/rechazo del ticket (priorizando su dirección de correo secundaria/operativa si tiene activa la recepción de correos, según `RN-TIC-013`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos (hasta 30 segundos si incluye carga de archivo de hasta 50 MB).
- **Resultado en ÉXITO:** El modal se cierra, se muestra el mensaje `MSG-TIC-003`, la fila pasa a exhibir la insignia `CERRADO` y queda habilitada para el solicitante la acción de excepción `Apelar rechazo del Ticket` (`HU-TIC-006`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: El sistema bloquea el envío del modal y muestra `MSG-TIC-005`.
  - `FALLO(Estado Previo Distinto de SOLICITADO)`: Si el ticket ya no está en `SOLICITADO` $\rightarrow$ Rechaza la operación con `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Fila en estado `CERRADO`; al abrir `Vista de Ticket` (`HU-TIC-003`), el motivo y el adjunto del rechazo aparecen bajo el estado `CERRADO`.
  - *Solicitante Creador:* Recibe alerta en campana de notificaciones y correo electrónico.

### PASO 3: Asignación de Ticket a Especialista de Soporte (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`)
- **Actor Responsable:** Analista de Tickets / Sistema Central.
- **Acción Operativa:**
  1. Sobre un ticket que ya fue aprobado y se encuentra en estado **`EN ATENCIÓN`**, el analista presiona el ícono de acción rápida de asignación. El sistema abre la ventana modal **`Asignar Ticket`** con el subtítulo *"¿Estás seguro que desea asignar el ticket?"* y los siguientes controles:
     - **`Usuario*`** (lista desplegable obligatoria con placeholder *"Seleccione una opción"*, que lista únicamente a los usuarios activos que cuentan con el rol de especialista asignable, según `RN-TIC-005`).
     - **`Comentario`** (área de texto multilínea opcional para instrucciones o contexto de triaje).
     - **`Archivo Adjunto`** (cargador de archivos opcional *"Arrastra y suelta tus archivos o Examina"*, validado hasta 50 MB según `RN-TIC-012`).
     - Botones **`Cancelar`** y **`Si, asignarlo`**.
  2. Al confirmar con **`Si, asignarlo`**, el sistema valida que el campo obligatorio `Usuario*` haya sido seleccionado y que el archivo adjunto opcional cumpla las reglas documentales (`RN-TIC-012`).
  3. En una sola transacción, el sistema:
     - Asigna al especialista seleccionado en el atributo **`Usuario asignado`** del ticket y cambia su estado de `EN ATENCIÓN` a **`ASIGNADO`** (`RN-TIC-005`).
     - Guarda el texto ingresado en `Comentario` (si no está vacío) dentro de la bitácora de **Comentarios en el proceso** vinculado al estado `ASIGNADO` (`RN-TIC-012`).
     - Almacena el archivo adjunto (si se subió) en el repositorio cloud vinculado al estado `ASIGNADO` y al analista ejecutor (`RN-TIC-012`).
     - Registra automáticamente el movimiento hacia el estado `ASIGNADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** Se cierra la ventana modal, se muestra `MSG-TIC-003`, la columna `Usuario asignado` de la bandeja principal exhibe el nombre del especialista designado y la insignia de estado cambia a `ASIGNADO`, habilitando las acciones de **Atención Técnica (`HU-TIC-005`)**.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Especialista No Seleccionado)`: Si el analista pulsa `Si, asignarlo` dejando `Usuario*` vacío $\rightarrow$ El modal marca el campo obligatorio e impide continuar.
  - `FALLO(Archivo Adjunto Excede 50 MB o Formato No Autorizado)`: Se bloquea la carga con el mensaje `MSG-TIC-005`.
  - `FALLO(Ticket No Está EN ATENCIÓN)`: Si el ticket aún está en `SOLICITADO` o ya pasó a otro estado $\rightarrow$ Se bloquea con `MSG-TIC-006`.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo Transaccional o de Almacenamiento Cloud)
- **Disparada por:** Fallo al subir el archivo adjunto al repositorio cloud durante el rechazo o la asignación, error de base de datos al actualizar el estado o fallo intermedio durante la aprobación masiva por lote.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Eliminar del almacenamiento cloud cualquier archivo adjunto subido en la petición fallida de `Rechazar Ticket` o `Asignar Ticket`, evitando objetos huérfanos sin registro asociado.
  2. Revertir la actualización de estado (`EN ATENCIÓN`, `CERRADO` o `ASIGNADO`), la asignación de especialista, el comentario de proceso y el registro del Log de Movimientos, restaurando el ticket (o lote de tickets) a su estado previo consistente (`SOLICITADO` o `EN ATENCIÓN`).
  3. Conservar abiertos los datos ingresados por el analista en la ventana modal y presentar una alerta controlada para permitir el reintento.
- **Estado Observable Final:** El ticket mantiene su estado previo íntegro, sin movimientos duplicados ni archivos huérfanos en la nube.

---

## 7. Matriz de Estados y Transiciones de Negocio

| Operación de Triaje | Estado Previo Obligatorio | Acción / Botón de Confirmación | Estado Destino | Efectos Colaterales Verificados (Log, Comentarios, Adjuntos y Alertas) |
| :--- | :---: | :--- | :---: | :--- |
| **Aprobar Ticket (Individual)** | `SOLICITADO` | Modal `Aprobar Ticket` $\rightarrow$ Botón **`Si, aprobarlo`** | `EN ATENCIÓN` | Registra movimiento `EN ATENCIÓN` en Log de Movimientos (`RN-TIC-011`) e inicia el cálculo de `Tiempo Transcurrido desde Aprobación` (`RN-TIC-009`). |
| **Aprobar Tickets (Masivo por Lote)** | `SOLICITADO` *(en cada fila seleccionada)* | Selección de casillas en grilla $\rightarrow$ Acción grupal **`Aprobar`** | `EN ATENCIÓN` | Transiciona todos los tickets seleccionados del lote a `EN ATENCIÓN`, inserta un movimiento por ticket en el Log (`RN-TIC-011`) e inicia su `Tiempo Transcurrido` (`RN-TIC-009`). |
| **Rechazar Ticket** | `SOLICITADO` | Modal `Rechazar Ticket` $\rightarrow$ Botón **`Si, rechazarlo`** | `CERRADO` | Registra movimiento `CERRADO` (`RN-TIC-011`), guarda comentario de motivo y adjunto opcional bajo estado `CERRADO` (`RN-TIC-012`), y notifica en sistema y correo al Solicitante creador (`RN-TIC-013`). |
| **Asignar Ticket a Especialista** | `EN ATENCIÓN` | Modal `Asignar Ticket` (`Usuario*` obligatorio) $\rightarrow$ Botón **`Si, asignarlo`** | `ASIGNADO` | Actualiza `Usuario asignado`, registra movimiento `ASIGNADO` (`RN-TIC-011`) y guarda comentario e instrucciones adjuntas bajo estado `ASIGNADO` (`RN-TIC-012`). |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Elegibilidad para Aprobación Individual, Masiva y Rechazo - `RN-TIC-005`):**
  - **Condición Positiva:** El ticket está activo, su estado actual es estrictamente `SOLICITADO` y el usuario posee el permiso respectivo (`Aprobar` o `Rechazar`) $\rightarrow$ Se habilita la casilla de selección masiva y los iconos de aprobación y rechazo en la fila.
  - **Condición Negativa:** El ticket se encuentra en cualquier estado distinto de `SOLICITADO` $\rightarrow$ Se ocultan las acciones de aprobación/rechazo y la casilla de selección masiva; cualquier intento de ejecución devuelve `MSG-TIC-006` o `MSG-TIC-008`.
- **Compuerta D2 (Elegibilidad y Validación de Especialista en Asignación - `RN-TIC-005`):**
  - **Condición Positiva:** El ticket se encuentra estrictamente en estado `EN ATENCIÓN`, el operador posee permiso de asignación y selecciona un usuario válido con rol de especialista en el campo obligatorio `Usuario*` $\rightarrow$ Transiciona a `ASIGNADO`.
  - **Condición Negativa:** Si el ticket no está en `EN ATENCIÓN` o no se selecciona `Usuario*` $\rightarrow$ Se impide el envío del formulario o se rechaza con `MSG-TIC-006`.
- **Compuerta D3 (Validación de Archivos Adjuntos y Comentarios en Modales de Triaje - `RN-TIC-012`):**
  - **Condición Documental:** Todo archivo cargado en `Rechazar Ticket` o `Asignar Ticket` debe pesar como máximo **50 MB** y pertenecer a los formatos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint); en caso contrario, se bloquea con `MSG-TIC-005`.
  - **Condición de Limpieza de registros vacíos:** Si el operador no adjunta archivo, no se crea registro vacío de adjunto; si deja el comentario en blanco cuando es opcional, no se crea tarjeta vacía en `Comentarios en el proceso`.
- **Compuerta D4 (Notificación al Solicitante por Rechazo - `RN-TIC-013`):**
  - **Condición Operativa:** Al transicionar el ticket a `CERRADO` por rechazo, el sistema notifica en la bandeja interna y despacha correo electrónico al usuario creador, priorizando su dirección de correo secundaria/operativa si tiene habilitada la recepción de correos.

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Selección y Disparo desde Grilla** | Bandeja Principal de Tickets (`HU-TIC-001`) | Identificador del ticket (o lista de identificadores en aprobación masiva) y estado actual | Apertura del modal `Aprobar Ticket`, `Rechazar Ticket`, `Asignar Ticket` o confirmación por lote | `MSG-TIC-006` / `MSG-TIC-008` | Refrescar fila en la bandeja principal |
| **Consulta de Especialistas Asignables** | Módulo Transversal de Usuarios (`HU-USR-001`) | Filtro de usuarios activos con rol de Especialista de Soporte (`Usuario asignado`) | Lista de especialistas para el selector obligatorio `Usuario*` del modal `Asignar Ticket` | Lista vacía controlada | Impedir confirmación hasta seleccionar un especialista válido |
| **Almacenamiento de Sustento de Triaje** | Repositorio de Objetos Cloud (`RN-TIC-012`) | Archivo adjunto validado ($\le 50$ MB), identificador de ticket, estado destino (`CERRADO` o `ASIGNADO`) y usuario | Ruta de objeto almacenado y visible en `Vista de Ticket` (`HU-TIC-003`) | `MSG-TIC-005` | Ejecutar `ABORT_CLEANUP` y mantener abierto el modal |
| **Registro en Bitácora Inmutable** | Log de Movimientos de Ticket (`HU-TIC-008`, `RN-TIC-011`) | Identificador del ticket, nuevo estado (`EN ATENCIÓN`, `CERRADO` o `ASIGNADO`), usuario ejecutor y fecha/hora | Asiento inmutable en la línea de tiempo del ticket | Rollback transaccional | No confirmar cambio de estado si falla el registro en el log |
| **Handoff a Ejecución Técnica o Apelación** | Atención Técnica (`HU-TIC-005`) / Apelación de Rechazo (`HU-TIC-006`) | Ticket en estado `ASIGNADO` (para soporte) o en estado `CERRADO` (para apelación del solicitante) | Habilitación de acciones `Atender Ticket` (`HU-TIC-005`) o `Apelar rechazo` (`HU-TIC-006`) | No aplica | Actualización reactiva de botones de acción en la bandeja |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Archivo adjunto subido en modal `Rechazar Ticket` o `Asignar Ticket` | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Eliminación inmediata del objeto en almacenamiento cloud si la transacción de cambio de estado falla |
| Cambio de estado, Comentario de Proceso y Movimiento en Log | Paso 1 / Paso 2 / Paso 3 | `ABORT_CLEANUP` | Reversión atómica (rollback) en base de datos para conservar el estado previo del ticket o del lote seleccionado |
| Selección múltiple de filas en la Bandeja Principal | Paso 1 (Aprobación Masiva) | Confirmación exitosa / Cancelación | Limpieza de las casillas de verificación seleccionadas y refresco de las filas actualizadas a `EN ATENCIÓN` |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Aprobación Individual de Ticket Solicitado (RN-TIC-005)` | Analista hace clic en la acción `Aprobar Ticket` sobre una fila en estado `SOLICITADO` y pulsa **`Si, aprobarlo`**. | El ticket cambia a estado `EN ATENCIÓN`, se inserta el movimiento en el Log (`RN-TIC-011`), inicia el cómputo de `Tiempo Transcurrido` (`RN-TIC-009`) y se muestra `MSG-TIC-003`. | Estado `EN ATENCIÓN` visible en bandeja y movimiento registrado con fecha, hora y usuario. |
| `TC-02: Aprobación Masiva por Lote de Tickets Solicitados (RN-TIC-005)` | Analista selecciona las casillas de 3 tickets en estado `SOLICITADO` y ejecuta la acción grupal **`Aprobar`**. | Los 3 tickets cambian a estado `EN ATENCIÓN` de forma efectiva, registrando cada uno su movimiento en el Log de Movimientos y limpiando la selección. | Los 3 tickets quedan en `EN ATENCIÓN` (corrigiendo la acción masiva que en el sistema anterior no ejecutaba la actualización). |
| `TC-03: Rechazo Directo de Ticket con Comentario y Adjunto (RN-TIC-005 / RN-TIC-013)` | Analista abre `Rechazar Ticket` sobre un ticket `SOLICITADO`, ingresa comentario de motivo, adjunta un archivo PDF ($\le 50$ MB) y pulsa **`Si, rechazarlo`**. | El ticket pasa a `CERRADO`, el comentario y el archivo quedan asociados al estado `CERRADO` en `Vista de Ticket` (`HU-TIC-003`), se registra el movimiento (`RN-TIC-011`) y se notifica en sistema y correo al solicitante (`RN-TIC-013`). | Ticket en estado `CERRADO`, sustento visible en ficha detallada y notificación recibida por el solicitante. |
| `TC-04: Asignación de Ticket En Atención a Especialista (RN-TIC-005)` | Analista abre `Asignar Ticket` sobre un ticket `EN ATENCIÓN`, selecciona un especialista en `Usuario*`, escribe un comentario, adjunta un archivo y pulsa **`Si, asignarlo`**. | El ticket actualiza su columna `Usuario asignado`, pasa a estado `ASIGNADO`, guarda el comentario y adjunto bajo estado `ASIGNADO` y registra el movimiento en el Log. | Ticket en estado `ASIGNADO` con el nombre del especialista visible en la bandeja principal. |
| `TC-05: Bloqueo de Asignación sin Seleccionar Especialista o con Archivo > 50 MB (RN-TIC-005 / RN-TIC-012)` | Analista intenta confirmar `Asignar Ticket` dejando `Usuario*` sin seleccionar, o adjuntando un archivo de 60 MB. | El sistema impide el envío exigiendo seleccionar el campo obligatorio `Usuario*` o bloquea el archivo mostrando `MSG-TIC-005`. | El ticket permanece en `EN ATENCIÓN` hasta que se corrijan los datos del modal. |
| `TC-06: Bloqueo de Transición Inválida o Sin Permiso (RN-TIC-005)` | Usuario sin permiso de triaje o intento de aprobar/rechazar un ticket que ya no está en `SOLICITADO` (o asignar uno que no está en `EN ATENCIÓN`). | El sistema oculta la acción en la interfaz y rechaza cualquier petición con `MSG-TIC-006` o `MSG-TIC-008`. | Ningún ticket cambia de estado fuera de la secuencia oficial de la máquina de estados. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | La acción masiva **`Aprobar`** sobre múltiples filas seleccionadas en estado `SOLICITADO` debe ejecutar realmente la transición de cada ticket del lote a `EN ATENCIÓN` y registrar su respectivo movimiento en el log (`RN-TIC-005`, `RN-TIC-011`). | Verificado en la Bandeja Principal (`HU-TIC-001`) y en la matriz de verificación de reglas (`RN-TIC-005`), donde se detectó que el botón masivo existía en la interfaz origen pero tenía su acción vacía. | Si no se implementa la lógica transaccional del lote en el nuevo sistema, el botón de aprobación masiva sería inoperante. |
| S-2 | El límite máximo del `Archivo Adjunto` en los modales `Rechazar Ticket` y `Asignar Ticket` se unifica en **50 MB** conforme al estándar del dominio (`RN-TIC-012` y `MSG-TIC-005`). | Verificado en el catálogo oficial de reglas (`RN-TIC-012`) y glosario (`MSG-TIC-005`), corrigiendo la discrepancia del sistema origen que limitaba los modales de transición a ~5 MB. | Si se mantuviera un límite menor oculto en los modales, los analistas recibirían errores inesperados al adjuntar sustentos que sí son aceptados en la creación del ticket. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si en el modal **`Rechazar Ticket`** el campo **`Comentario`** debe pasar a ser **obligatorio** en el nuevo sistema (en la captura del sistema actual no presenta asterisco rojo y era opcional, pero para que el solicitante conozca el motivo del rechazo antes de decidir si apela en `HU-TIC-006` resulta recomendable exigir el motivo).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si al ejecutar **`Asignar Ticket`** (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`) el sistema también debe enviar una notificación interna en campana y/o correo electrónico al **Especialista de Soporte asignado**, además de las notificaciones ya contempladas en `RN-TIC-013`.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si cuando un ticket es **Rechazado (`CERRADO`)** en el triaje, además de la notificación por correo electrónico, debe enviarse siempre la alerta en la campana de notificaciones internas de la plataforma al usuario creador (`RN-TIC-013`).

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | 1.0.0 | Creación y modelado E2E del flujo oficial de Triaje de Tickets: Aprobación Individual y Masiva (`SOLICITADO` $\rightarrow$ `EN ATENCIÓN`), Rechazo Directo (`SOLICITADO` $\rightarrow$ `CERRADO`) y Asignación a Especialista (`EN ATENCIÓN` $\rightarrow$ `ASIGNADO`) para `HU-TIC-004`. | Workflow Architect (`pipeline-borradores`) |
