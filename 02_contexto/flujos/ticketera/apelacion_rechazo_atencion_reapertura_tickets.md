# Flujo de Negocio: Apelación de Rechazo y Apelación de Atención con Reapertura de Ticket

> **Código de Flujo:** `FLUJO-TIC-SOP-APELACION`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-006`, `HU-TIC-001`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-005`, `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-19  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación transaccional de excepción y garantía de servicio correspondiente a la **Apelación de Rechazo y Apelación de Atención con Reapertura de Ticket** dentro del dominio **Ticketera**. Permite al **Solicitante (Gestor Operativo / Gestor de Obra / Gestor TDP)** reabrir de manera controlada un ticket que fue previamente desestimado en la etapa de triaje (`CERRADO`) o un ticket que fue dado por resuelto al finalizar la atención técnica (`ATENDIDO`) cuando persiste el incidente o existe disconformidad fundamentada con el resultado.

El proceso de apelación gobierna dos vías formales de reapertura regidas por la máquina de estados del dominio (`RN-TIC-007`):
1. **Apelación de Rechazo (`Apelar rechazo del Ticket`: `CERRADO` $\rightarrow$ `SOLICITADO`):** Mediante la ventana modal **`Apelar rechazo del Ticket`**, el solicitante impugna el rechazo aplicado sobre su ticket en estado `CERRADO`, ingresando obligatoriamente un **`Comentario*`** de sustento y pudiendo anexar opcionalmente un **`Archivo Adjunto`** de evidencia (`RN-TIC-012`). Al confirmar con **`Si, apelar`**, el ticket retorna al estado **`SOLICITADO`**, reingresando a la bandeja de triaje (`HU-TIC-004`).
2. **Apelación de Atención (`Apelar atención del Ticket`: `ATENDIDO` $\rightarrow$ `SOLICITADO`):** Mediante la ventana modal **`Apelar atención del Ticket`**, el solicitante impugna la conformidad de un ticket en estado `ATENDIDO` cuya solución no resolvió el problema reportado, ingresando obligatoriamente el **`Comentario*`** de sustento y opcionalmente un **`Archivo Adjunto`** (`RN-TIC-012`). Al confirmar con **`Si, apelar`**, el ticket retorna igualmente al estado **`SOLICITADO`** para una nueva evaluación por parte del equipo de soporte.

En ambas vías de apelación, el sistema valida la obligatoriedad del comentario (`MSG-TIC-007`), registra de forma automática e inmutable el retorno al estado `SOLICITADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`), asocia el comentario de proceso y el archivo adjunto al estado `SOLICITADO` (`RN-TIC-012`), y envía una notificación inmediata en el sistema a todos los usuarios con rol de **Analista de Tickets** incluyendo el motivo de la apelación (`RN-TIC-007`, `RN-TIC-013`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Solicitante (Gestor Operativo / Gestor de Obra / Gestor TDP)** | Humano (Operación / Impugnación) | Revisa el motivo de rechazo (`CERRADO`) o la solución aplicada (`ATENDIDO`) sobre su ticket y, en caso de discrepancia o persistencia del incidente, ejecuta la apelación registrando el comentario obligatorio de sustento y evidencia adjunta opcional. |
| **Analista de Tickets** | Humano (Triaje y Control / Destinatario) | Recibe la notificación inmediata en el sistema con el motivo de la apelación (`RN-TIC-007`, `RN-TIC-013`) y reevalúa el ticket reabierto en estado `SOLICITADO` dentro de la bandeja de triaje (`HU-TIC-004`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Verifica el estado actual del ticket (`CERRADO` o `ATENDIDO`) y el permiso de apelación del usuario (`RN-TIC-007`), exige el comentario obligatorio (`MSG-TIC-007`), retorna el ticket al estado `SOLICITADO`, persiste el comentario de proceso e inserta el movimiento inmutable en el Log de Movimientos (`RN-TIC-011`). |
| **Repositorio de Almacenamiento Cloud y Servicio de Notificaciones** | Sistemas Integrados | Almacena de manera segura el archivo adjunto opcional de sustento (hasta 50 MB, `RN-TIC-012`) vinculado al estado `SOLICITADO` y despacha la alerta de apelación a la bandeja de notificaciones de todos los Analistas de Tickets (`RN-TIC-007`, `RN-TIC-013`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario solicitante debe contar con una sesión autenticada activa y poseer el permiso específico de apelación de rechazo o apelación de atención provisto por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- El ticket a apelar debe existir en la **Bandeja Principal de Tickets (`HU-TIC-001`)** y encontrarse dentro del alcance de visibilidad del solicitante (`RN-TIC-010`).
- Para ejecutar **Apelar rechazo del Ticket**, el ticket debe encontrarse estrictamente en estado **`CERRADO`** (rechazado previamente en `HU-TIC-004`) y el usuario debe contar con permiso de apelación de rechazo (`RN-TIC-007`).
- Para ejecutar **Apelar atención del Ticket**, el ticket debe encontrarse estrictamente en estado **`ATENDIDO`** (cerrado/atendido previamente en `HU-TIC-005`) y el usuario debe contar con permiso de apelación de atención (`RN-TIC-007`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 — Apelación de Rechazo (`Apelar rechazo del Ticket`):** Clic sobre el ícono de acción rápida de apelación (signo de admiración verde) en una fila de la Bandeja Principal de Tickets (`HU-TIC-001`) cuyo estado sea **`CERRADO`**.
- **Disparador 2 — Apelación de Atención (`Apelar atención del Ticket`):** Clic sobre el ícono de acción rápida de apelación (signo de admiración verde) en una fila de la Bandeja Principal de Tickets (`HU-TIC-001`) cuyo estado sea **`ATENDIDO`**.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Solicitante Inicia Apelación en Bandeja Principal de Tickets"])
    end_reopened(["🔴 Fin: Ticket Reabierto en Estado SOLICITADO y Analistas Notificados"])
    end_cancel(["🔴 Fin: Apelación Cancelada / Transición Bloqueada"])
    end_abort(["🔴 Fin: Aborto Transaccional con Reversión Completa"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Solicitante / Gestor Operativo (Creador del Ticket)"]
            start_node --> dec_via{"¿Qué tipo de apelación<br>inicia desde la grilla?"}
            step_modal_rechazo["Completar modal Apelar rechazo del Ticket: ingresar Comentario* obligatorio, Archivo Adjunto opcional y pulsar: Si, apelar"]
            step_modal_atencion["Completar modal Apelar atención del Ticket: ingresar Comentario* obligatorio, Archivo Adjunto opcional y pulsar: Si, apelar"]
            step_corregir["Ingresar Comentario* obligatorio o reemplazar Archivo Adjunto que supere 50 MB / formato no permitido"]
        end

        subgraph S2 ["2. Sistema Central (Motor de Máquina de Estados y Validaciones RN-TIC-007)"]
            dec_via -- "1. Apelar Rechazo" --> dec_val_rec{"¿Ticket activo en estado<br>CERRADO y con permiso?<br>(RN-TIC-007)"}
            dec_val_rec -- "No" --> err_trans["Bloquear transición y mostrar alerta de estado o permiso inválido (MSG-TIC-006)"]
            dec_val_rec -- "Sí" --> step_modal_rechazo

            dec_via -- "2. Apelar Atención" --> dec_val_ate{"¿Ticket activo en estado<br>ATENDIDO y con permiso?<br>(RN-TIC-007)"}
            dec_val_ate -- "No" --> err_trans
            dec_val_ate -- "Sí" --> step_modal_atencion

            err_trans --> end_cancel

            step_modal_rechazo --> dec_conf_rec{"¿Confirma o Cancela?"}
            dec_conf_rec -- "Cancelar" --> end_cancel
            dec_conf_rec -- "Si, apelar" --> dec_val_comment{"¿Ingresó Comentario*<br>de sustento obligatorio?<br>(RN-TIC-007)"}

            step_modal_atencion --> dec_conf_ate{"¿Confirma o Cancela?"}
            dec_conf_ate -- "Cancelar" --> end_cancel
            dec_conf_ate -- "Si, apelar" --> dec_val_comment

            dec_val_comment -- "No (Vacío)" --> err_comment["Bloquear envío y exigir comentario obligatorio de sustento (MSG-TIC-007)"]
            err_comment --> step_corregir
            step_corregir --> dec_via

            dec_val_comment -- "Sí" --> dec_val_adj{"¿Archivo Adjunto opcional<br>cumple formato y <=50 MB?<br>(RN-TIC-012)"}
            dec_val_adj -- "No" --> err_adj["Bloquear carga y mostrar alerta de archivo inválido (MSG-TIC-005)"]
            err_adj --> step_corregir

            dec_val_adj -- "Sí" --> step_trans_solicitado["Retornar estado del ticket a SOLICITADO, rehabilitar edición y asociar Comentario de Proceso al estado SOLICITADO"]
        end

        subgraph S3 ["3. Almacenamiento Cloud, Log de Movimientos y Notificaciones a Analistas"]
            step_trans_solicitado --> step_cloud["Subir Archivo Adjunto opcional al almacenamiento cloud bajo estado SOLICITADO (RN-TIC-012)"]
            step_cloud --> dec_ok{"¿Persistencia y carga<br>exitosa?"}
            dec_ok -- "No (Fallo)" --> step_abort["Ejecutar ABORT_CLEANUP: eliminar archivo huérfano y revertir reapertura del ticket"]
            step_abort --> end_abort
            dec_ok -- "Sí" --> step_log["Insertar movimiento SOLICITADO en Log de Movimientos (RN-TIC-011)"]
            step_log --> step_notif["Notificar inmediatamente en sistema a todos los Analistas de Tickets con el motivo de apelación (RN-TIC-007 / RN-TIC-013, MSG-TIC-003)"]
            step_notif --> end_reopened
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Apelación de Rechazo de Ticket (`Apelar rechazo del Ticket`: `CERRADO` $\rightarrow$ `SOLICITADO`)
- **Actor Responsable:** Solicitante (Gestor Operativo) / Sistema Central / Servicio de Notificaciones.
- **Acción Operativa:**
  1. Cuando un ticket fue rechazado en el triaje (`HU-TIC-004`) y figura en la Bandeja Principal de Tickets (`HU-TIC-001`) con la insignia roja **`CERRADO`**, el solicitante revisa el motivo del rechazo en la Ficha Detallada (`HU-TIC-003`). Si cuenta con los elementos para subsanar o impugnar la decisión, presiona el ícono rápido de apelación (círculo verde con signo de admiración) en la fila del ticket.
  2. El sistema despliega la ventana modal **`Apelar rechazo del Ticket`** con el mensaje de advertencia *"¿Estás seguro que desea apelar el rechazo del ticket? Verifique bien la información por favor."* y los siguientes controles:
     - **`Comentario*`**: Área de texto multilínea obligatoria (con asterisco rojo) donde el solicitante fundamenta por qué el ticket debe ser reconsiderado.
     - **`Archivo Adjunto`**: Cargador de archivo opcional (*"Arrastra y suelta tus archivos o Examina"*), validado hasta **50 MB** según `RN-TIC-012`.
     - Botones **`Cancelar`** y **`Si, apelar`**.
  3. Al pulsar **`Si, apelar`**, el sistema valida que el campo **`Comentario*`** contenga texto (`RN-TIC-007`, `MSG-TIC-007`) y que el archivo adjunto opcional cumpla las reglas de formato y peso (`RN-TIC-012`, `MSG-TIC-005`).
  4. En una transacción atómica, el sistema:
     - Cambia el estado del ticket de `CERRADO` nuevamente a **`SOLICITADO`** (`RN-TIC-007`).
     - Registra el sustento ingresado como **Comentario de Proceso** en la sección `Comentarios en el proceso` vinculado al estado `SOLICITADO` y al usuario solicitante (`RN-TIC-012`).
     - Almacena el archivo adjunto (si fue cargado) en el repositorio cloud vinculado al estado `SOLICITADO` (`RN-TIC-012`).
     - Inserta automáticamente el movimiento hacia el estado `SOLICITADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
     - Envía una notificación inmediata en el sistema a todos los usuarios con rol **Analista de Tickets** informando que el ticket fue apelado e incluyendo el comentario del motivo (`RN-TIC-007`, `RN-TIC-013`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se presenta el mensaje `MSG-TIC-003`, la fila del ticket cambia su insignia de `CERRADO` a **`SOLICITADO`** y el ticket vuelve a estar disponible en la bandeja de triaje (`HU-TIC-004`) para que un Analista de Tickets lo apruebe o evalúe nuevamente.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Comentario Obligatorio Vacío)`: Si el solicitante pulsa `Si, apelar` sin escribir el sustento en `Comentario*` $\rightarrow$ El sistema bloquea el envío del modal y muestra `MSG-TIC-007`.
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: Se bloquea la carga con el mensaje `MSG-TIC-005`.
  - `FALLO(Estado Previo Distinto de CERRADO o Sin Permiso)`: Se bloquea la operación con `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Fila actualizada a estado `SOLICITADO`; en `Vista de Ticket` (`HU-TIC-003`) aparece el comentario y adjunto de la apelación.
  - *Analistas de Tickets:* Reciben alerta en su campana de notificaciones internas con el código del ticket y el motivo de la apelación.

### PASO 2: Apelación de Atención de Ticket (`Apelar atención del Ticket`: `ATENDIDO` $\rightarrow$ `SOLICITADO`)
- **Actor Responsable:** Solicitante (Gestor Operativo) / Sistema Central / Servicio de Notificaciones.
- **Acción Operativa:**
  1. Cuando un ticket fue dado por concluido en la etapa de atención técnica (`HU-TIC-005`) y figura en la Bandeja Principal de Tickets (`HU-TIC-001`) con la insignia verde **`ATENDIDO`**, el solicitante verifica en su operación si el incidente o requerimiento quedó efectivamente resuelto. Si el problema persiste o la solución aplicada es incompleta, presiona el ícono rápido de apelación (círculo verde con signo de admiración) en la fila del ticket.
  2. El sistema abre la ventana modal **`Apelar atención del Ticket`** con el mensaje de confirmación *"¿Estás seguro que desea apelar la atención del ticket? Verifique bien la información por favor."* y los siguientes controles:
     - **`Comentario*`**: Área de texto multilínea obligatoria (con asterisco rojo) donde el solicitante detalla por qué la atención brindada no resolvió el caso.
     - **`Archivo Adjunto`**: Cargador de archivo opcional (*"Arrastra y suelta tus archivos o Examina"*), validado hasta **50 MB** según `RN-TIC-012`.
     - Botones **`Cancelar`** y **`Si, apelar`**.
  3. Al confirmar con **`Si, apelar`**, el sistema verifica que el campo **`Comentario*`** no esté vacío (`RN-TIC-007`, `MSG-TIC-007`) y que el archivo adjunto opcional sea válido (`RN-TIC-012`, `MSG-TIC-005`).
  4. En una transacción atómica, el sistema:
     - Cambia el estado del ticket de `ATENDIDO` nuevamente a **`SOLICITADO`** (`RN-TIC-007`), levantando el bloqueo de edición que pesaba sobre el estado `ATENDIDO` (`RN-TIC-006`).
     - Guarda el motivo como **Comentario de Proceso** vinculado al estado `SOLICITADO` (`RN-TIC-012`).
     - Sube el archivo adjunto opcional al almacenamiento cloud vinculado al estado `SOLICITADO` (`RN-TIC-012`).
     - Registra el movimiento hacia el estado `SOLICITADO` en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
     - Envía una notificación inmediata en el sistema a todos los usuarios con rol **Analista de Tickets** incluyendo el motivo de la apelación (`RN-TIC-007`, `RN-TIC-013`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** El modal se cierra, se muestra `MSG-TIC-003`, el ticket retorna a estado **`SOLICITADO`** en la bandeja principal y el equipo de Analistas de Tickets recibe la alerta para reingresarlo al flujo de triaje (`HU-TIC-004`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Comentario Obligatorio Vacío)`: El sistema impide confirmar el modal y presenta `MSG-TIC-007`.
  - `FALLO(Archivo Adjunto Inválido o > 50 MB)`: Se bloquea con `MSG-TIC-005`.
  - `FALLO(Estado Previo Distinto de ATENDIDO o Sin Permiso)`: Se bloquea con `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* El ticket pasa de `ATENDIDO` a `SOLICITADO` y su historial de movimientos refleja la reapertura.
  - *Analistas de Tickets:* Reciben notificación inmediata en la bandeja de notificaciones del sistema con el sustento de la apelación.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo Transaccional o de Almacenamiento Cloud)
- **Disparada por:** Fallo al subir el archivo adjunto de sustento al repositorio cloud durante la apelación de rechazo o de atención, o error de persistencia al actualizar el estado, el comentario o el log de movimientos.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Eliminar del almacenamiento cloud cualquier archivo adjunto subido en la petición fallida de `Apelar rechazo del Ticket` o `Apelar atención del Ticket`, evitando objetos huérfanos.
  2. Revertir el cambio de estado a `SOLICITADO`, el comentario de proceso y el registro del Log de Movimientos, conservando el ticket en su estado previo íntegro (`CERRADO` o `ATENDIDO`).
  3. Mantener abiertos los datos ingresados por el solicitante en la ventana modal y presentar una alerta controlada para permitir el reintento.
- **Estado Observable Final:** El ticket permanece en `CERRADO` o `ATENDIDO` sin movimientos ni notificaciones espurias.

---

## 7. Matriz de Estados y Transiciones de Negocio

| Operación de Apelación | Estado Previo Obligatorio | Acción / Botón de Confirmación | Estado Destino | Efectos Colaterales Verificados (Log, Comentarios, Adjuntos y Alertas) |
| :--- | :---: | :--- | :---: | :--- |
| **Apelar Rechazo del Ticket** | `CERRADO` | Modal `Apelar rechazo del Ticket` (`Comentario*` obligatorio) $\rightarrow$ Botón **`Si, apelar`** | `SOLICITADO` | Registra movimiento `SOLICITADO` en Log de Movimientos (`RN-TIC-011`), guarda comentario obligatorio y adjunto opcional bajo estado `SOLICITADO` (`RN-TIC-012`), y notifica en sistema a todos los Analistas de Tickets con el motivo (`RN-TIC-007`, `RN-TIC-013`). |
| **Apelar Atención del Ticket** | `ATENDIDO` | Modal `Apelar atención del Ticket` (`Comentario*` obligatorio) $\rightarrow$ Botón **`Si, apelar`** | `SOLICITADO` | Registra movimiento `SOLICITADO` en Log de Movimientos (`RN-TIC-011`), levanta el bloqueo de edición de `ATENDIDO`, guarda comentario obligatorio y adjunto opcional bajo estado `SOLICITADO` (`RN-TIC-012`), y notifica en sistema a todos los Analistas de Tickets con el motivo (`RN-TIC-007`, `RN-TIC-013`). |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Elegibilidad para Apelación de Rechazo vs. Apelación de Atención - `RN-TIC-007`):**
  - **Rama Apelación de Rechazo:** El botón `Apelar rechazo del Ticket` solo es visible y ejecutable cuando el ticket está activo en estado **`CERRADO`** y el usuario posee el permiso de apelación de rechazo.
  - **Rama Apelación de Atención:** El botón `Apelar atención del Ticket` solo es visible y ejecutable cuando el ticket está activo en estado **`ATENDIDO`** y el usuario posee el permiso de apelación de atención.
  - **Condición Negativa:** Si el ticket se encuentra en cualquier otro estado (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ELIMINADO`) o el usuario carece del permiso $\rightarrow$ Se oculta la acción y cualquier intento de ejecución devuelve `MSG-TIC-006`.
- **Compuerta D2 (Obligatoriedad Estricta del Comentario de Sustento - `RN-TIC-007`):**
  - **Condición Positiva:** El solicitante ingresa un comentario detallado no vacío en el campo `Comentario*` $\rightarrow$ Permite continuar con la reapertura.
  - **Condición Negativa:** El campo `Comentario*` se deja vacío o solo con espacios en blanco $\rightarrow$ El sistema bloquea la confirmación y presenta `MSG-TIC-007`.
- **Compuerta D3 (Validación de Archivo Adjunto Opcional en Apelación - `RN-TIC-012`):**
  - **Condición Documental:** Si el solicitante adjunta un archivo de evidencia, este debe pesar como máximo **50 MB** y pertenecer a los formatos autorizados (Imágenes JPG/PNG/GIF, comprimidos ZIP/RAR, PDF, Word, Excel, PowerPoint); en caso contrario, se bloquea con `MSG-TIC-005`. Si no adjunta archivo, no se crea registro vacío de adjunto.
- **Compuerta D4 (Notificación Inmediata a Analistas de Tickets - `RN-TIC-007`, `RN-TIC-013`):**
  - **Condición Operativa:** Al confirmarse cualquiera de las dos apelaciones, el sistema notifica inmediatamente en la bandeja interna del sistema a todos los usuarios con rol `Analista de Tickets`, incluyendo el código del ticket y el comentario con el motivo de la apelación.

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Recepción de Ticket Rechazado o Atendido** | Triaje (`HU-TIC-004`) / Atención Técnica (`HU-TIC-005`) | Ticket en estado `CERRADO` o `ATENDIDO` en la Bandeja Principal (`HU-TIC-001`) | Habilitación del ícono de acción rápida de apelación en la fila del ticket | `MSG-TIC-006` | Refrescar fila en la bandeja principal |
| **Almacenamiento de Evidencia de Apelación** | Repositorio de Objetos Cloud (`RN-TIC-012`) | Archivo adjunto validado ($\le 50$ MB), identificador de ticket, estado destino (`SOLICITADO`) y usuario solicitante | Ruta de objeto almacenado y descargable en `Vista de Ticket` (`HU-TIC-003`) | `MSG-TIC-005` | Ejecutar `ABORT_CLEANUP` y mantener abierto el modal |
| **Registro en Bitácora Inmutable** | Log de Movimientos de Ticket (`HU-TIC-008`, `RN-TIC-011`) | Identificador del ticket, nuevo estado (`SOLICITADO`), usuario solicitante ejecutor y fecha/hora exacta | Asiento inmutable de reapertura en la línea de tiempo del ticket | Rollback transaccional | No confirmar reapertura si falla el registro en el log |
| **Alerta al Equipo de Triaje y Reingreso** | Notificaciones (`RN-TIC-013`) y Triaje de Tickets (`HU-TIC-004`) | Notificación con código de ticket y motivo de apelación dirigida al rol `Analista de Tickets`; ticket en estado `SOLICITADO` | Visualización en campana de analistas y habilitación de acciones `Aprobar` / `Rechazar` en `HU-TIC-004` | Reintento controlado de notificación | El ticket ya figura en estado `SOLICITADO` en la bandeja de triaje |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Archivo adjunto subido en modal `Apelar rechazo` o `Apelar atención` | Paso 1 / Paso 2 | `ABORT_CLEANUP` | Eliminación inmediata del objeto en almacenamiento cloud si la transacción de reapertura falla |
| Cambio de estado a `SOLICITADO`, Comentario de Proceso y Movimiento en Log | Paso 1 / Paso 2 | `ABORT_CLEANUP` | Reversión atómica (rollback) en base de datos para conservar el estado previo (`CERRADO` o `ATENDIDO`) |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Apelación Exitosa de Ticket Rechazado (CERRADO -> SOLICITADO, RN-TIC-007)` | Solicitante hace clic en `Apelar rechazo del Ticket` sobre una fila en estado `CERRADO`, ingresa `Comentario*` obligatorio, adjunta evidencia PDF ($\le 50$ MB) y pulsa **`Si, apelar`**. | El ticket cambia su estado a `SOLICITADO`, guarda el comentario y adjunto bajo estado `SOLICITADO` (`RN-TIC-012`), registra el movimiento en el Log (`RN-TIC-011`), notifica en sistema a todos los Analistas de Tickets con el motivo (`RN-TIC-007`) y muestra `MSG-TIC-003`. | Ticket reabierto en `SOLICITADO`, sustento visible en `Vista de Ticket` (`HU-TIC-003`) y alerta recibida por los analistas. |
| `TC-02: Apelación Exitosa de Ticket Atendido (ATENDIDO -> SOLICITADO, RN-TIC-007)` | Solicitante hace clic en `Apelar atención del Ticket` sobre una fila en estado `ATENDIDO`, ingresa `Comentario*` obligatorio explicando que el incidente persiste y pulsa **`Si, apelar`**. | El ticket retorna a estado `SOLICITADO`, guarda el comentario de proceso, inserta el movimiento en el Log (`RN-TIC-011`) y envía notificación en sistema a los Analistas de Tickets (`RN-TIC-007`, `RN-TIC-013`). | Ticket reabierto en `SOLICITADO` y habilitado nuevamente para triaje (`HU-TIC-004`). |
| `TC-03: Bloqueo por Comentario Obligatorio Vacío al Apelar (RN-TIC-007)` | Solicitante abre `Apelar rechazo del Ticket` o `Apelar atención del Ticket` e intenta confirmar con **`Si, apelar`** dejando el campo `Comentario*` en blanco. | El sistema impide el envío del formulario, marca el campo obligatorio `Comentario*` y presenta el mensaje `MSG-TIC-007`. | El ticket permanece en su estado actual (`CERRADO` o `ATENDIDO`) sin generar movimiento. |
| `TC-04: Bloqueo por Archivo Adjunto > 50 MB o Formato No Autorizado (RN-TIC-012)` | Solicitante ingresa comentario válido pero adjunta un archivo que supera los 50 MB o de formato no permitido. | El sistema bloquea la carga del archivo y muestra `MSG-TIC-005`. | No se ejecuta la reapertura hasta corregir o retirar el archivo inválido. |
| `TC-05: Visibilidad Condicional y Bloqueo en Estados No Apelables (RN-TIC-007)` | Revisión de filas en estado `SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN` u `OBSERVADO`, o usuario sin permiso de apelación. | El ícono de apelación no se muestra en dichas filas y cualquier petición directa al servidor es rechazada con `MSG-TIC-006`. | Solo los tickets en estado `CERRADO` o `ATENDIDO` para usuarios autorizados permiten iniciar apelación. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | Tanto la apelación de rechazo (`CERRADO` $\rightarrow$ `SOLICITADO`) como la apelación de atención (`ATENDIDO` $\rightarrow$ `SOLICITADO`) retornan el ticket al estado inicial **`SOLICITADO`** para que pase nuevamente por la evaluación de los Analistas de Tickets (`RN-TIC-007`). | Verificado en el catálogo oficial de reglas (`RN-TIC-007`), en el glosario del dominio y en la matriz de trazabilidad funcional-técnica (`HU-TIC-006`). | Si una apelación de atención pasara directamente al especialista sin control del analista, se perdería la gobernanza del triaje y reasignación cuando el especialista original no esté disponible. |
| S-2 | El límite máximo del `Archivo Adjunto` opcional en ambos modales de apelación se unifica en **50 MB** conforme al estándar del dominio (`RN-TIC-012` y `MSG-TIC-005`). | Verificado en `RN-TIC-012` y `MSG-TIC-005`, corrigiendo la discrepancia del sistema origen donde los modales de estado tenían un tope menor (~5 MB). | Si se mantuviera un límite reducido en el modal de apelación, el solicitante no podría adjuntar videos cortos o documentos pesados que evidencien la persistencia de la falla. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional qué ocurre con el **`Usuario asignado` (Especialista de Soporte)** y con el cálculo del **`Tiempo Transcurrido desde Aprobación` (`RN-TIC-009`)** cuando un ticket que ya estuvo en `ATENDIDO` es reabierto a `SOLICITADO` mediante **`Apelar atención del Ticket`**: ¿debe conservarse o limpiarse el especialista asignado previo, y al volver a aprobarse en triaje el reloj de `Tiempo Transcurrido` debe calcularse desde la primera aprobación histórica o desde la nueva aprobación post-apelación?
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si al ejecutarse una apelación (`CERRADO` o `ATENDIDO` $\rightarrow$ `SOLICITADO`), además de la notificación interna en el sistema dirigida a todos los usuarios con rol **`Analista de Tickets`** (`RN-TIC-007`, `RN-TIC-013`), se requiere también enviarles alerta por **correo electrónico** (y si debe notificarse adicionalmente al especialista que atendió el ticket en el caso de apelación de atención).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si existe un límite máximo de veces que un mismo ticket puede ser apelado por el solicitante o si puede apelarse cada vez que vuelva a pasar a `CERRADO` o `ATENDIDO`.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-19 | 1.0.0 | Creación y modelado E2E del flujo oficial de Apelación de Rechazo (`CERRADO` $\rightarrow$ `SOLICITADO`) y Apelación de Atención (`ATENDIDO` $\rightarrow$ `SOLICITADO`) con Reapertura de Ticket para `HU-TIC-006`. | Workflow Architect (`pipeline-borradores`) |
