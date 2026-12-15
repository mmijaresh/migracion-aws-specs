# Flujo de Negocio: Ejecución y Control de Atención Técnica — Iniciar Atención, Terminar Atención (a Revisión), Observar y Cerrar/Atender

> **Código de Flujo:** `FLUJO-TIC-SOP-ATENCION`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-005`, `HU-TIC-001`, `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-006`, `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-19  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación transaccional de extremo a extremo correspondiente a la etapa de **Ejecución y Control de Atención Técnica** dentro del dominio **Ticketera**. Permite al **Especialista de Soporte** asumir y resolver técnicamente los tickets de incidencia o requerimiento que le han sido asignados en estado `ASIGNADO` (ya sea desde la etapa de triaje en `HU-TIC-004` o por pre-asignación directa durante la creación del ticket en `HU-TIC-002`), registrando los tiempos operativos proyectados y reales, y permite al **Analista de Tickets** ejecutar el control de calidad sobre la atención concluida, pudiendo observarla para su subsanación o darla formalmente por atendida y cerrada.

El proceso de atención técnica y control de calidad gobierna cuatro operaciones transaccionales regidas por la máquina de estados del dominio (`RN-TIC-006`):
1. **Iniciar Atención Técnica (`Atender Ticket`: `ASIGNADO` $\rightarrow$ `SOPORTE`):** Mediante la ventana modal **`Atender Ticket`**, el especialista de soporte inicia formalmente el trabajo sobre un ticket en estado `ASIGNADO`, quedando ratificado como responsable del ticket y registrando el **`Tiempo estimado de atencion`** (en formato `HH:mm:ss`), además de poder ingresar un comentario de proceso y un archivo adjunto opcional (`RN-TIC-012`).
2. **Terminar Atención Técnica (`Terminar Atención Ticket`: `SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`):** Mediante la ventana modal **`Terminar Atención Ticket`**, el especialista de soporte reporta la culminación de la solución técnica (o el levantamiento de una observación previa), registrando el **`Tiempo dedicado para la atencion`** (en formato `HH:mm:ss`), un comentario de resolución y opcionalmente un archivo adjunto de evidencia (`RN-TIC-012`), tras lo cual el ticket pasa a estado `REVISIÓN`.
3. **Observar Atención (`Observar Ticket`: `REVISIÓN` $\rightarrow$ `OBSERVADO`):** Mediante la ventana modal **`Observar Ticket`**, el analista de tickets revisa un ticket que se encuentra en estado `REVISIÓN` y, si detecta datos incompletos o inconformidad en la solución, lo devuelve a estado `OBSERVADO` registrando el comentario de observación y un archivo adjunto opcional (`RN-TIC-012`), para que el especialista retome la atención y vuelva a ejecutar `Terminar Atención Ticket`.
4. **Cerrar / Dar por Atendido (`Cerrar Ticket`: `Cualquier estado activo distinto de SOLICITADO y ATENDIDO` $\rightarrow$ `ATENDIDO`):** Mediante la ventana modal **`Cerrar Ticket`**, el operador con permiso de cierre da por concluida satisfactoriamente la atención del ticket, registrando el comentario final y archivo adjunto opcional de cierre (`RN-TIC-012`), pasando el ticket al estado **`ATENDIDO`**, deteniendo el reloj del indicador **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`), bloqueando la edición del formulario general del ticket (`RN-TIC-006`) y notificando en el sistema y por correo electrónico al usuario solicitante (`RN-TIC-013`).

En todas las transiciones, el sistema asienta de manera automática e inmutable el cambio de estado en el **Log de Movimientos de Ticket** (`RN-TIC-011`) y vincula los comentarios de proceso y los archivos adjuntos al nuevo estado alcanzado (`RN-TIC-012`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Especialista de Soporte (Usuario Asignado)** | Humano (Resolución Técnica) | Inicia la atención del ticket en estado `ASIGNADO` registrando el tiempo estimado (`SOPORTE`), ejecuta la solución técnica o subsana observaciones (`OBSERVADO`) y culmina la atención registrando el tiempo dedicado (`REVISIÓN`). |
| **Analista de Tickets** | Humano (Control de Calidad y Cierre) | Evalúa la atención técnica de los tickets en estado `REVISIÓN`, pudiendo observarlos con sustento (`OBSERVADO`) o dar por atendido y cerrar el ticket (`ATENDIDO`). |
| **Solicitante (Gestor de Obra / Gestor TDP)** | Humano (Operación / Destinatario) | Recibe la notificación interna y por correo electrónico cuando su ticket alcanza el estado `ATENDIDO`, consulta los tiempos, comentarios y sustentos en la ficha detallada (`HU-TIC-003`) y, si persiste el incidente, puede presentar una apelación de atención (`HU-TIC-006`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Valida los permisos del operador y el estado previo del ticket (`RN-TIC-006`), persiste el tiempo estimado y el tiempo dedicado, actualiza el estado, bloquea la edición del ticket al llegar a `ATENDIDO`, detiene el cálculo del Tiempo Transcurrido (`RN-TIC-009`) e inserta el hito inmutable en el Log de Movimientos (`RN-TIC-011`). |
| **Repositorio de Almacenamiento Cloud y Servicio de Notificaciones** | Sistemas Integrados | Almacena de forma segura los archivos adjuntos cargados en los cuatro modales de atención y cierre (hasta 50 MB, `RN-TIC-012`) y despacha alertas en la campana interna y por correo electrónico (`RN-TIC-013`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario operador debe contar con una sesión autenticada activa y poseer el rol de **Especialista de Soporte** o **Analista de Tickets** con los permisos específicos de atención, culminación, observación o cierre provistos por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- El ticket a gestionar debe existir en la **Bandeja Principal de Tickets (`HU-TIC-001`)**, haber superado el triaje (`HU-TIC-004` o pre-asignación en `HU-TIC-002`) y encontrarse dentro del alcance de visibilidad del operador (`RN-TIC-010`).
- Para ejecutar **Atender Ticket**, el ticket debe encontrarse estrictamente en estado **`ASIGNADO`** (`RN-TIC-006`).
- Para ejecutar **Terminar Atención Ticket**, el ticket debe encontrarse estrictamente en estado **`SOPORTE`** o **`OBSERVADO`** (`RN-TIC-006`).
- Para ejecutar **Observar Ticket**, el ticket debe encontrarse estrictamente en estado **`REVISIÓN`** (`RN-TIC-006`).
- Para ejecutar **Cerrar Ticket (Dar por Atendido)**, el ticket debe estar activo en un estado posterior a `SOLICITADO` (regularmente `REVISIÓN`, o cualquier estado activo distinto de `SOLICITADO` y `ATENDIDO` según `RN-TIC-006`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 — Iniciar Atención (`Atender Ticket`):** Clic sobre el ícono de acción rápida de atención en una fila de la Bandeja Principal de Tickets (`HU-TIC-001`) cuyo estado sea `ASIGNADO`.
- **Disparador 2 — Culminar Atención (`Terminar Atención Ticket`):** Clic sobre el ícono de acción rápida de terminar atención en una fila de la Bandeja Principal de Tickets cuyo estado sea `SOPORTE` u `OBSERVADO`.
- **Disparador 3 — Observar Atención (`Observar Ticket`):** Clic sobre el ícono de acción rápida de observación en una fila de la Bandeja Principal de Tickets cuyo estado sea `REVISIÓN`.
- **Disparador 4 — Cerrar / Dar por Atendido (`Cerrar Ticket`):** Clic sobre el ícono de acción rápida de cierre en una fila de la Bandeja Principal de Tickets cuyo estado activo haya superado `SOLICITADO` y sea distinto de `ATENDIDO`.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Operador Inicia Acción de Atención o Control en Bandeja Principal"])
    end_soporte(["🔴 Fin: Ticket en Ejecución Técnica en Estado SOPORTE"])
    end_revision(["🔴 Fin: Atención Culminada Pendiente de QA en Estado REVISIÓN"])
    end_observado(["🔴 Fin: Ticket Devuelto por Control de Calidad en Estado OBSERVADO"])
    end_atendido(["🔴 Fin: Ticket Resuelto en Estado ATENDIDO, Edición Bloqueada y Solicitante Notificado"])
    end_cancel(["🔴 Fin: Acción Cancelada / Transición Bloqueada"])
    end_abort(["🔴 Fin: Aborto Transaccional con Reversión Completa"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Especialista de Soporte / Analista de Tickets (Operadores)"]
            start_node --> dec_accion{"¿Qué operación técnica o de QA<br>selecciona en la bandeja?"}
            step_modal_atender["Completar modal Atender Ticket: ingresar Tiempo estimado de atencion (HH:mm:ss), Comentario, Archivo Adjunto opcional y pulsar: Si, atenderlo"]
            step_modal_terminar["Completar modal Terminar Atención Ticket: ingresar Tiempo dedicado para la atencion (HH:mm:ss), Comentario, Archivo Adjunto opcional y pulsar: Si, terminarlo"]
            step_modal_observar["Completar modal Observar Ticket: ingresar Comentario de observación, Archivo Adjunto opcional y pulsar: Si, observarlo"]
            step_modal_cerrar["Completar modal Cerrar Ticket: ingresar Comentario de cierre/atención, Archivo Adjunto opcional y pulsar: Si, cerrarlo"]
            step_corregir["Corregir formato de tiempo o reemplazar archivo que supere 50 MB / formato no permitido"]
        end

        subgraph S2 ["2. Sistema Central (Motor de Máquina de Estados y Validaciones RN-TIC-006)"]
            dec_accion -- "1. Atender Ticket" --> dec_val_atender{"¿Ticket activo en estado<br>ASIGNADO y con permiso?<br>(RN-TIC-006)"}
            dec_val_atender -- "No" --> err_trans["Bloquear transición y mostrar alerta de estado o permiso inválido (MSG-TIC-006)"]
            dec_val_atender -- "Sí" --> step_modal_atender

            dec_accion -- "2. Terminar Atención" --> dec_val_terminar{"¿Ticket activo en SOPORTE<br>u OBSERVADO y con permiso?<br>(RN-TIC-006)"}
            dec_val_terminar -- "No" --> err_trans
            dec_val_terminar -- "Sí" --> step_modal_terminar

            dec_accion -- "3. Observar Ticket" --> dec_val_observar{"¿Ticket activo en estado<br>REVISIÓN y con permiso?<br>(RN-TIC-006)"}
            dec_val_observar -- "No" --> err_trans
            dec_val_observar -- "Sí" --> step_modal_observar

            dec_accion -- "4. Cerrar / Dar por Atendido" --> dec_val_cerrar{"¿Ticket activo distinto de<br>SOLICITADO/ATENDIDO y con permiso?<br>(RN-TIC-006)"}
            dec_val_cerrar -- "No" --> err_trans
            dec_val_cerrar -- "Sí" --> step_modal_cerrar

            err_trans --> end_cancel

            step_modal_atender --> dec_conf_atender{"¿Confirma o Cancela?"}
            dec_conf_atender -- "Cancelar" --> end_cancel
            dec_conf_atender -- "Si, atenderlo" --> dec_val_form_at{"¿Tiempo estimado y adjunto<br>(<=50 MB) válidos?<br>(RN-TIC-006 / RN-TIC-012)"}
            dec_val_form_at -- "No" --> err_val["Mostrar alerta de validación o archivo inválido (MSG-TIC-005)"]
            err_val --> step_corregir
            step_corregir --> dec_accion
            dec_val_form_at -- "Sí" --> step_trans_soporte["Asignar ejecutor como responsable, guardar Tiempo estimado de atención, cambiar a SOPORTE y asociar Comentario"]

            step_modal_terminar --> dec_conf_terminar{"¿Confirma o Cancela?"}
            dec_conf_terminar -- "Cancelar" --> end_cancel
            dec_conf_terminar -- "Si, terminarlo" --> dec_val_form_ter{"¿Tiempo dedicado y adjunto<br>(<=50 MB) válidos?<br>(RN-TIC-006 / RN-TIC-012)"}
            dec_val_form_ter -- "No" --> err_val
            dec_val_form_ter -- "Sí" --> step_trans_revision["Guardar Tiempo dedicado para la atención, cambiar estado a REVISIÓN y asociar Comentario"]

            step_modal_observar --> dec_conf_observar{"¿Confirma o Cancela?"}
            dec_conf_observar -- "Cancelar" --> end_cancel
            dec_conf_observar -- "Si, observarlo" --> dec_val_form_obs{"¿Datos y Archivo Adjunto<br>(<=50 MB) válidos?<br>(RN-TIC-012)"}
            dec_val_form_obs -- "No" --> err_val
            dec_val_form_obs -- "Sí" --> step_trans_observado["Cambiar estado a OBSERVADO y asociar Comentario de Proceso al estado OBSERVADO"]

            step_modal_cerrar --> dec_conf_cerrar{"¿Confirma o Cancela?"}
            dec_conf_cerrar -- "Cancelar" --> end_cancel
            dec_conf_cerrar -- "Si, cerrarlo" --> dec_val_form_cer{"¿Datos y Archivo Adjunto<br>(<=50 MB) válidos?<br>(RN-TIC-012)"}
            dec_val_form_cer -- "No" --> err_val
            dec_val_form_cer -- "Sí" --> step_trans_atendido["Cambiar estado a ATENDIDO, detener Tiempo Transcurrido (RN-TIC-009), bloquear edición (RN-TIC-006) y asociar Comentario"]
        end

        subgraph S3 ["3. Almacenamiento Cloud, Log de Movimientos y Notificaciones"]
            step_trans_soporte --> step_cloud_sop["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado SOPORTE (RN-TIC-012)"]
            step_cloud_sop --> dec_ok_sop{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_sop -- "No (Fallo)" --> step_abort["Ejecutar ABORT_CLEANUP: eliminar archivo huérfano y revertir cambio de estado y tiempos"]
            step_abort --> end_abort
            dec_ok_sop -- "Sí" --> step_log_sop["Insertar movimiento SOPORTE en Log de Movimientos (RN-TIC-011) y mostrar éxito (MSG-TIC-003)"]
            step_log_sop --> end_soporte

            step_trans_revision --> step_cloud_rev["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado REVISIÓN (RN-TIC-012)"]
            step_cloud_rev --> dec_ok_rev{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_rev -- "No (Fallo)" --> step_abort
            dec_ok_rev -- "Sí" --> step_log_rev["Insertar movimiento REVISIÓN en Log de Movimientos (RN-TIC-011) y mostrar éxito (MSG-TIC-003)"]
            step_log_rev --> end_revision

            step_trans_observado --> step_cloud_obs["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado OBSERVADO (RN-TIC-012)"]
            step_cloud_obs --> dec_ok_obs{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_obs -- "No (Fallo)" --> step_abort
            dec_ok_obs -- "Sí" --> step_log_obs["Insertar movimiento OBSERVADO en Log de Movimientos (RN-TIC-011) y mostrar éxito (MSG-TIC-003)"]
            step_log_obs --> end_observado

            step_trans_atendido --> step_cloud_ate["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado ATENDIDO (RN-TIC-012)"]
            step_cloud_ate --> dec_ok_ate{"¿Persistencia y carga<br>exitosa?"}
            dec_ok_ate -- "No (Fallo)" --> step_abort
            dec_ok_ate -- "Sí" --> step_log_ate["Insertar movimiento ATENDIDO en Log de Movimientos (RN-TIC-011)"]
            step_log_ate --> step_notif_ate["Notificar en sistema y por correo al Solicitante creador del ticket (RN-TIC-013, MSG-TIC-003)"]
            step_notif_ate --> end_atendido
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Iniciar Atención Técnica (`Atender Ticket`: `ASIGNADO` $\rightarrow$ `SOPORTE`)
- **Actor Responsable:** Especialista de Soporte / Sistema Central.
- **Acción Operativa:**
  1. Sobre una fila en estado **`ASIGNADO`** en la Bandeja Principal de Tickets (`HU-TIC-001`), el especialista de soporte presiona el botón rápido de atención. El sistema despliega la ventana modal **`Atender Ticket`** con el subtítulo *"¿Estás seguro que desea atender el ticket?"* y los siguientes controles:
     - **`Tiempo estimado de atencion`**: Selector de tiempo en formato `HH:mm:ss` (ej. `12:04:36`) donde el especialista proyecta la duración que demandará resolver el caso.
     - **`Comentario`**: Área de texto multilínea para detallar el diagnóstico inicial o inicio de actividades.
     - **`Archivo Adjunto`**: Cargador de archivo opcional (*"Arrastra y suelta tus archivos o Examina"*), validado hasta **50 MB** según `RN-TIC-012`.
     - Botones **`Cancelar`** y **`Si, atenderlo`**.
  2. Al confirmar con **`Si, atenderlo`**, el sistema ejecuta atómicamente:
     - Ratifica o asigna al usuario ejecutor como responsable (`Usuario asignado`) del ticket y actualiza su estado de `ASIGNADO` a **`SOPORTE`** (`RN-TIC-006`).
     - Guarda el **`Tiempo estimado de atención`** del ticket (`RN-TIC-006`, consultable en la Ficha Detallada `HU-TIC-003` y en el reporte exportable `HU-TIC-007`).
     - Registra el texto ingresado en `Comentario` (si no está vacío) dentro de **`Comentarios en el proceso`** vinculado al estado `SOPORTE` (`RN-TIC-012`).
     - Sube el archivo adjunto opcional al almacenamiento cloud vinculado al estado `SOPORTE` (`RN-TIC-012`).
     - Inserta el movimiento hacia `SOPORTE` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se presenta el mensaje `MSG-TIC-003`, la fila actualiza su insignia a `SOPORTE` y queda habilitada la acción de siguiente etapa (`Terminar Atención Ticket`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: El sistema bloquea el envío y muestra `MSG-TIC-005`.
  - `FALLO(Estado Previo Distinto de ASIGNADO o Sin Permiso)`: Se bloquea la transición con `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Fila en estado `SOPORTE`; en `Vista de Ticket` (`HU-TIC-003`) se visualiza el `Tiempo estimado de atención` registrado.

### PASO 2: Terminar Atención Técnica (`Terminar Atención Ticket`: `SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`)
- **Actor Responsable:** Especialista de Soporte / Sistema Central.
- **Acción Operativa:**
  1. Una vez concluido el trabajo técnico sobre un ticket en estado **`SOPORTE`** —o tras haber subsanado las observaciones sobre un ticket en estado **`OBSERVADO`**—, el especialista acciona el botón rápido para culminar la atención. El sistema abre la ventana modal **`Terminar Atención Ticket`** con el subtítulo *"¿Estás seguro que desea terminar de atender el ticket?"* y los siguientes controles:
     - **`Tiempo dedicado para la atencion`**: Selector de tiempo en formato `HH:mm:ss` (ej. `00:30:00`) donde el especialista registra la duración real invertida en resolver el ticket.
     - **`Comentario`**: Área de texto multilínea para documentar la solución técnica aplicada.
     - **`Archivo Adjunto`**: Cargador de archivo opcional (*"Arrastra y suelta tus archivos o Examina"*), validado hasta **50 MB** según `RN-TIC-012`.
     - Botones **`Cancelar`** y **`Si, terminarlo`**.
  2. Al pulsar **`Si, terminarlo`**, el sistema ejecuta atómicamente:
     - El cambio de estado del ticket de `SOPORTE` (u `OBSERVADO`) a **`REVISIÓN`** (`RN-TIC-006`).
     - El guardado del **`Tiempo dedicado para la atención`** (`RN-TIC-006`, visible en `HU-TIC-003` y exportable en `HU-TIC-007`).
     - El registro del comentario (si no está vacío) en **`Comentarios en el proceso`** bajo el estado `REVISIÓN` (`RN-TIC-012`).
     - La subida del archivo adjunto opcional al almacenamiento cloud bajo el estado `REVISIÓN` (`RN-TIC-012`).
     - La inserción del hito `REVISIÓN` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se muestra `MSG-TIC-003`, la fila pasa a exhibir la insignia `REVISIÓN` y se habilitan para el Analista de Tickets las acciones de control de calidad (`Observar Ticket` y `Cerrar Ticket`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: Se bloquea la carga con `MSG-TIC-005`.
  - `FALLO(Ticket No Está en SOPORTE ni OBSERVADO)`: Se rechaza la transición con `MSG-TIC-006`.

### PASO 3: Observar Atención en Control de Calidad (`Observar Ticket`: `REVISIÓN` $\rightarrow$ `OBSERVADO`)
- **Actor Responsable:** Analista de Tickets / Sistema Central.
- **Acción Operativa:**
  1. Sobre un ticket que se encuentra en estado **`REVISIÓN`**, el analista verifica la solución y los sustentos en la ficha detallada (`HU-TIC-003`). Si identifica que la atención está incompleta o requiere ajustes, acciona el botón rápido de observación. El sistema despliega la ventana modal **`Observar Ticket`** con el subtítulo *"¿Estás seguro que desea observar el ticket?"*, el campo **`Comentario`** (ej. *"faltó agregar datos."*), el cargador **`Archivo Adjunto`** y los botones **`Cancelar`** y **`Si, observarlo`**.
  2. Al confirmar con **`Si, observarlo`**, el sistema ejecuta atómicamente:
     - El cambio de estado del ticket de `REVISIÓN` a **`OBSERVADO`** (`RN-TIC-006`).
     - El registro del comentario de observación en **`Comentarios en el proceso`** asociado al estado `OBSERVADO` (`RN-TIC-012`).
     - El almacenamiento del archivo adjunto opcional en cloud asociado al estado `OBSERVADO` (`RN-TIC-012`).
     - La inserción del movimiento `OBSERVADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se muestra `MSG-TIC-003` y el ticket queda en estado `OBSERVADO`, habilitando nuevamente para el especialista la acción **`Terminar Atención Ticket`** (Paso 2) una vez que subsane la observación.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: Se bloquea con `MSG-TIC-005`.
  - `FALLO(Estado Previo Distinto de REVISIÓN)`: Se bloquea con `MSG-TIC-006`.

### PASO 4: Cerrar / Dar por Atendido el Ticket (`Cerrar Ticket`: $\rightarrow$ `ATENDIDO`)
- **Actor Responsable:** Analista de Tickets (u operador autorizado) / Sistema Central / Servicio de Notificaciones.
- **Acción Operativa:**
  1. Cuando la atención técnica en estado `REVISIÓN` es conforme (o sobre cualquier ticket activo que ya superó el estado `SOLICITADO` y aún no se encuentra en `ATENDIDO`, según `RN-TIC-006`), el operador con permiso de cierre acciona el botón rápido de cierre. El sistema abre la ventana modal **`Cerrar Ticket`** con el subtítulo *"¿Estás seguro que desea cerrar el ticket?"*, el campo **`Comentario`** (ej. *"ticket atendido."*), el cargador **`Archivo Adjunto`** y los botones **`Cancelar`** y **`Si, cerrarlo`**.
  2. Al pulsar **`Si, cerrarlo`**, el sistema ejecuta atómicamente:
     - El cambio de estado del ticket a **`ATENDIDO`** (`RN-TIC-006`).
     - El bloqueo de la acción **`Editar`** del formulario general del ticket, volviendo inmutable su ficha base una vez alcanzado el estado `ATENDIDO` (`RN-TIC-006`).
     - La inserción del movimiento `ATENDIDO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`), cuya estampa de fecha y hora establece la **Fecha de Corte (`EndTime`)** que detiene el reloj del indicador **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`).
     - El guardado del comentario y del archivo adjunto opcional bajo el estado `ATENDIDO` (`RN-TIC-012`).
     - El despacho de la notificación interna en el sistema y el envío de correo electrónico al **Solicitante (`Usuario creación`)** informando que su ticket ha sido atendido (priorizando su dirección de correo secundaria/operativa si tiene activa la recepción de correos, según `RN-TIC-013`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se muestra `MSG-TIC-003`, la fila pasa a lucir la insignia verde `ATENDIDO` con su `Tiempo Transcurrido` congelado, se oculta la opción de editar el ticket y se habilita para el solicitante la acción de garantía **`Apelar atención del Ticket` (`HU-TIC-006`)**.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: Se bloquea con `MSG-TIC-005`.
  - `FALLO(Ticket en Estado SOLICITADO o Ya ATENDIDO)`: Se bloquea la transición con `MSG-TIC-006`.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo Transaccional o de Almacenamiento Cloud)
- **Disparada por:** Fallo al subir el archivo adjunto al repositorio cloud en cualquiera de los cuatro modales (`Atender Ticket`, `Terminar Atención Ticket`, `Observar Ticket` o `Cerrar Ticket`) o error de persistencia al actualizar el estado, tiempos o log de movimientos.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Eliminar del almacenamiento cloud cualquier archivo adjunto subido durante la petición fallida, evitando objetos huérfanos.
  2. Revertir la actualización de estado (`SOPORTE`, `REVISIÓN`, `OBSERVADO` o `ATENDIDO`), el registro de `Tiempo estimado de atención` o `Tiempo dedicado para la atención`, el comentario de proceso y el asiento en el Log de Movimientos, restaurando el ticket a su estado previo íntegro.
  3. Mantener abiertos los datos ingresados por el operador en la ventana modal y presentar una alerta controlada para permitir el reintento.
- **Estado Observable Final:** El ticket conserva su estado y tiempos previos sin movimientos duplicados ni archivos huérfanos en la nube.

---

## 7. Matriz de Estados y Transiciones de Negocio

| Operación Técnica / Control de Calidad | Estado Previo Obligatorio | Acción / Botón de Confirmación | Estado Destino | Efectos Colaterales Verificados (Tiempos, Log, Comentarios, Adjuntos y Alertas) |
| :--- | :---: | :--- | :---: | :--- |
| **Iniciar Atención (`Atender Ticket`)** | `ASIGNADO` | Modal `Atender Ticket` (`Tiempo estimado de atencion`) $\rightarrow$ Botón **`Si, atenderlo`** | `SOPORTE` | Asigna al ejecutor como responsable, guarda `Tiempo estimado de atención`, registra movimiento `SOPORTE` (`RN-TIC-011`) y asocia comentario y adjunto opcional bajo estado `SOPORTE` (`RN-TIC-012`). |
| **Terminar Atención (`Terminar Atención Ticket`)** | `SOPORTE` u `OBSERVADO` | Modal `Terminar Atención Ticket` (`Tiempo dedicado para la atencion`) $\rightarrow$ Botón **`Si, terminarlo`** | `REVISIÓN` | Guarda `Tiempo dedicado para la atención`, registra movimiento `REVISIÓN` (`RN-TIC-011`) y asocia comentario y adjunto opcional bajo estado `REVISIÓN` (`RN-TIC-012`). |
| **Observar Atención (`Observar Ticket`)** | `REVISIÓN` | Modal `Observar Ticket` $\rightarrow$ Botón **`Si, observarlo`** | `OBSERVADO` | Registra movimiento `OBSERVADO` (`RN-TIC-011`), guarda comentario de observación y adjunto opcional bajo estado `OBSERVADO` (`RN-TIC-012`) y devuelve el ticket al ciclo de soporte. |
| **Cerrar / Dar por Atendido (`Cerrar Ticket`)** | Activo $\neq$ `SOLICITADO` y $\neq$ `ATENDIDO` *(regularmente `REVISIÓN`)* | Modal `Cerrar Ticket` $\rightarrow$ Botón **`Si, cerrarlo`** | `ATENDIDO` | Registra movimiento `ATENDIDO` (`RN-TIC-011`), detiene el reloj de `Tiempo Transcurrido` (`RN-TIC-009`), bloquea la edición del ticket (`RN-TIC-006`), guarda comentario y adjunto bajo estado `ATENDIDO` (`RN-TIC-012`) y notifica en sistema y correo al Solicitante (`RN-TIC-013`). |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Elegibilidad para Iniciar Atención y Registro de Tiempo Estimado - `RN-TIC-006`):**
  - **Condición Positiva:** El ticket está activo, su estado actual es estrictamente `ASIGNADO` y el operador posee permiso de atención $\rightarrow$ Se habilita el modal `Atender Ticket`, se guarda el `Tiempo estimado de atención` (`HH:mm:ss`), se asigna al ejecutor como responsable y el ticket pasa a `SOPORTE`.
  - **Condición Negativa:** El ticket no está en `ASIGNADO` o el usuario carece de permiso $\rightarrow$ Se oculta la acción y cualquier intento de ejecución devuelve `MSG-TIC-006`.
- **Compuerta D2 (Elegibilidad para Terminar Atención desde Soporte u Observado - `RN-TIC-006`):**
  - **Condición Positiva:** El ticket se encuentra en estado `SOPORTE` o `OBSERVADO` y el operador posee permiso para culminar atención $\rightarrow$ Se habilita el modal `Terminar Atención Ticket`, se guarda el `Tiempo dedicado para la atención` (`HH:mm:ss`) y el ticket pasa a `REVISIÓN`.
  - **Condición Negativa:** El ticket está en otro estado $\rightarrow$ Se bloquea con `MSG-TIC-006`.
- **Compuerta D3 (Control de Calidad: Observar vs. Cerrar/Dar por Atendido - `RN-TIC-006`, `RN-TIC-009`):**
  - **Rama Observación:** Si el ticket está en `REVISIÓN` y el analista ejecuta `Observar Ticket` $\rightarrow$ Pasa a `OBSERVADO` y retorna a la bandeja del especialista para subsanación.
  - **Rama Cierre / Atención Final:** Si el operador con permiso de cierre ejecuta `Cerrar Ticket` sobre un ticket activo que ya superó `SOLICITADO` y aún no está en `ATENDIDO` $\rightarrow$ Pasa a `ATENDIDO`, detiene el cálculo de `Tiempo Transcurrido desde Aprobación` (`RN-TIC-009`) y bloquea la edición del formulario general del ticket (`RN-TIC-006`).
- **Compuerta D4 (Validación de Archivos Adjuntos y Limpieza de Comentarios Vacíos - `RN-TIC-012`):**
  - **Condición Documental:** Todo archivo cargado en cualquiera de los 4 modales debe pesar como máximo **50 MB** y pertenecer a los formatos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint); en caso contrario, se bloquea con `MSG-TIC-005`.
  - **Condición de Limpieza:** Si no se adjunta archivo, no se crea registro vacío de adjunto; si el comentario es opcional y se deja en blanco, no se inserta una tarjeta vacía en `Comentarios en el proceso`.
- **Compuerta D5 (Notificación al Solicitante al Alcanzar Estado Atendido - `RN-TIC-013`):**
  - **Condición Operativa:** Al transicionar el ticket a `ATENDIDO`, el sistema notifica en la bandeja interna y despacha correo electrónico al usuario creador (`Solicitante`), priorizando su dirección de correo secundaria/operativa si tiene habilitada la recepción de correos.

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Recepción de Ticket Asignado** | Triaje (`HU-TIC-004`) / Creación con Pre-asignación (`HU-TIC-002`) | Ticket en estado `ASIGNADO` con especialista responsable en Bandeja Principal (`HU-TIC-001`) | Habilitación del botón rápido `Atender Ticket` en la fila | `MSG-TIC-006` | Refrescar fila en la bandeja principal |
| **Persistencia de Tiempos Operativos** | Ficha Detallada (`HU-TIC-003`) y Exportación (`HU-TIC-007`) | `Tiempo estimado de atención` (`HH:mm:ss`), `Tiempo dedicado para la atención` (`HH:mm:ss`) y corte de `Tiempo Transcurrido` (`RN-TIC-009`) | Visualización inmediata en sección `Tiempos` de `Vista de Ticket` y en columnas del reporte exportable | Error de validación de formato de hora | Mantener abierto el modal indicando el formato requerido |
| **Almacenamiento de Evidencias por Estado** | Repositorio de Objetos Cloud (`RN-TIC-012`) | Archivo adjunto validado ($\le 50$ MB), identificador de ticket, estado destino (`SOPORTE`, `REVISIÓN`, `OBSERVADO` o `ATENDIDO`) y usuario | Ruta de objeto almacenado y descargable en `Vista de Ticket` (`HU-TIC-003`) | `MSG-TIC-005` | Ejecutar `ABORT_CLEANUP` y mantener abierto el modal |
| **Registro en Bitácora Inmutable** | Log de Movimientos de Ticket (`HU-TIC-008`, `RN-TIC-011`) | Identificador del ticket, nuevo estado alcanzado, usuario ejecutor y fecha/hora exacta | Asiento inmutable en la línea de tiempo del ticket | Rollback transaccional | No confirmar cambio de estado si falla el registro en el log |
| **Handoff a Conformidad o Apelación del Solicitante** | Apelación de Atención (`HU-TIC-006`) | Ticket en estado `ATENDIDO` y notificación enviada al Solicitante (`RN-TIC-013`) | Habilitación de la acción `Apelar atención del Ticket` si el solicitante discrepa con la solución | No aplica | Actualización reactiva de acciones en la bandeja del solicitante |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Archivo adjunto subido en modal `Atender`, `Terminar Atención`, `Observar` o `Cerrar Ticket` | Paso 1 / Paso 2 / Paso 3 / Paso 4 | `ABORT_CLEANUP` | Eliminación inmediata del objeto en almacenamiento cloud si la transacción de cambio de estado falla |
| Registro o actualización de `Tiempo estimado de atención` y `Tiempo dedicado para la atención` | Paso 1 / Paso 2 | `ABORT_CLEANUP` | Reversión atómica (rollback) en base de datos para conservar los metadatos de tiempo previos |
| Cambio de estado, Comentario de Proceso y Movimiento en Log | Paso 1 / Paso 2 / Paso 3 / Paso 4 | `ABORT_CLEANUP` | Reversión atómica (rollback) en base de datos para restaurar el estado previo del ticket |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Iniciar Atención Técnica con Tiempo Estimado (RN-TIC-006)` | Especialista hace clic en `Atender Ticket` sobre una fila en estado `ASIGNADO`, ingresa `Tiempo estimado de atencion` (`01:30:00`), comentario y pulsa **`Si, atenderlo`**. | El ticket cambia a estado `SOPORTE`, ratifica al ejecutor como `Usuario asignado`, guarda el tiempo estimado, registra el movimiento en el Log (`RN-TIC-011`) y muestra `MSG-TIC-003`. | Estado `SOPORTE` en bandeja y `Tiempo estimado de atención` visible en `Vista de Ticket` (`HU-TIC-003`). |
| `TC-02: Terminar Atención Técnica y Enviar a Revisión con Tiempo Dedicado (RN-TIC-006)` | Especialista abre `Terminar Atención Ticket` sobre una fila en estado `SOPORTE` (u `OBSERVADO`), ingresa `Tiempo dedicado para la atencion` (`00:45:00`), comentario, adjunta evidencia PDF ($\le 50$ MB) y pulsa **`Si, terminarlo`**. | El ticket pasa a estado `REVISIÓN`, guarda el tiempo dedicado, almacena el comentario y adjunto bajo estado `REVISIÓN` (`RN-TIC-012`) e inserta el movimiento en el Log (`RN-TIC-011`). | Estado `REVISIÓN` en bandeja; tiempo dedicado, comentario y adjunto visibles en `Vista de Ticket`. |
| `TC-03: Observar Atención desde Revisión y Reingreso por Soporte (RN-TIC-006)` | Analista abre `Observar Ticket` sobre un ticket en estado `REVISIÓN`, ingresa comentario de observación y pulsa **`Si, observarlo`**. | El ticket cambia a estado `OBSERVADO`, registra el comentario y movimiento bajo `OBSERVADO` y vuelve a habilitar la acción `Terminar Atención Ticket` para el especialista. | Ticket en estado `OBSERVADO` con comentario visible en `Comentarios en el proceso`. |
| `TC-04: Cerrar / Dar por Atendido Ticket, Detener Tiempo Transcurrido y Notificar (RN-TIC-006 / RN-TIC-009 / RN-TIC-013)` | Analista abre `Cerrar Ticket` sobre un ticket en estado `REVISIÓN`, ingresa comentario de cierre, adjunta evidencia y pulsa **`Si, cerrarlo`**. | El ticket pasa a estado `ATENDIDO`, detiene el reloj de `Tiempo Transcurrido` en la fecha del movimiento (`RN-TIC-009`), bloquea la opción `Editar` del ticket (`RN-TIC-006`), registra el movimiento (`RN-TIC-011`) y notifica en sistema y correo al solicitante (`RN-TIC-013`). | Ticket en estado `ATENDIDO`, edición bloqueada, tiempo transcurrido congelado y notificación recibida por el solicitante. |
| `TC-05: Bloqueo de Archivo Adjunto > 50 MB o Formato No Permitido (RN-TIC-012)` | Operador intenta adjuntar en cualquiera de los 4 modales un archivo ejecutable o un archivo que supera los 50 MB. | El sistema rechaza la carga del archivo y presenta el mensaje `MSG-TIC-005` sin cambiar el estado del ticket. | El ticket conserva su estado actual hasta que se reemplace o retire el archivo inválido. |
| `TC-06: Bloqueo de Transición Fuera de Secuencia o Sin Permiso (RN-TIC-006)` | Intento de ejecutar `Atender Ticket` sobre un ticket que no está en `ASIGNADO`, `Observar Ticket` fuera de `REVISIÓN` o `Cerrar Ticket` sobre un ticket en `SOLICITADO`. | El sistema oculta la acción en la grilla y bloquea cualquier petición directa con `MSG-TIC-006`. | Ningún ticket transiciona fuera de las reglas de `RN-TIC-006`. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | Cuando el operador deja el campo `Comentario` en blanco en cualquiera de los modales donde es opcional, el nuevo sistema **no** debe crear una tarjeta vacía en la sección `Comentarios en el proceso`. | Verificado en la matriz de reglas de negocio (`RN-TIC-006` y `RN-TIC-012`), donde se identificó que el sistema origen insertaba filas de comentario vacías cuando no se digitaba texto. | Si se insertaran registros vacíos, la ficha detallada (`HU-TIC-003`) mostraría tarjetas de comentario en blanco sin contenido útil. |
| S-2 | El límite máximo del `Archivo Adjunto` en los cuatro modales (`Atender`, `Terminar Atención`, `Observar` y `Cerrar Ticket`) se estandariza en **50 MB** conforme a `RN-TIC-012` y `MSG-TIC-005`. | Verificado en el catálogo oficial de reglas (`RN-TIC-012`) y glosario (`MSG-TIC-005`), corrigiendo la discrepancia del sistema origen que limitaba los modales de estado a ~5 MB. | Si se mantuviera un tope menor en los modales, los especialistas no podrían adjuntar evidencias pesadas de resolución técnica. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si los campos **`Tiempo estimado de atencion`** (en el modal `Atender Ticket`) y **`Tiempo dedicado para la atencion`** (en el modal `Terminar Atención Ticket`), así como el campo **`Comentario`** en el modal **`Observar Ticket`**, deben ser **obligatorios** en el nuevo sistema (en las capturas del sistema actual no exhiben asterisco rojo de obligatoriedad, pero resultan indispensables para las métricas de tiempos y para que el especialista conozca qué debe subsanar al ser observado).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si cuando un ticket es devuelto a estado **`OBSERVADO`** (`Observar Ticket`), el sistema debe enviar automáticamente una notificación interna en campana y/o correo electrónico al **Especialista de Soporte asignado** (además de o en lugar del solicitante creador según `RN-TIC-013`).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si la acción **`Cerrar Ticket`** (que transiciona el ticket a estado **`ATENDIDO`**) debe restringirse en la operación regular únicamente a tickets en estado **`REVISIÓN`** (o desde `EN ATENCIÓN` / `SOPORTE` para cierres rápidos de analista), manteniendo la regla de que nunca puede ejecutarse sobre tickets en `SOLICITADO`, `CERRADO` o ya `ATENDIDO` (`RN-TIC-006`).

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-19 | 1.0.0 | Creación y modelado E2E del flujo oficial de Ejecución y Control de Atención Técnica: Iniciar Atención (`ASIGNADO` $\rightarrow$ `SOPORTE`), Terminar Atención (`SOPORTE` u `OBSERVADO` $\rightarrow$ `REVISIÓN`), Observar (`REVISIÓN` $\rightarrow$ `OBSERVADO`) y Cerrar/Dar por Atendido ($\rightarrow$ `ATENDIDO`) para `HU-TIC-005`. | Workflow Architect (`pipeline-borradores`) |
