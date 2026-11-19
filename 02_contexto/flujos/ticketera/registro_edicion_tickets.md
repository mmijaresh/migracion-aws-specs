# Flujo de Negocio: Registro y Edición de Ticket (Incidencia / Requerimiento), Asignación de SLA, Etiquetas y Adjuntos

> **Código de Flujo:** `FLUJO-TIC-SOP-REGISTRO`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-002`, `HU-TIC-001`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-011`, `HU-TIC-012`, `HU-TIC-013`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-18  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación transaccional de extremo a extremo para el **Registro (`Crear Ticket`) y la Edición (`Editar Ticket`)** de incidencias operativas y requerimientos funcionales dentro del dominio **Ticketera**. Permite a los solicitantes, analistas de tickets y especialistas de soporte registrar formalmente casos de atención sobre cualquiera de los paneles del ecosistema de obras y despliegue, así como actualizar la información descriptiva, taxonómica, de clasificación y documental mientras el ticket se mantenga dentro de un estado editable.

Durante el registro de un nuevo ticket, el flujo gobierna la disponibilidad del selector de **Naturaleza** según los permisos del creador (`RN-TIC-003`), aplica la selección jerárquica en cascada estricta de **Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo** (`RN-TIC-004`), asigna o hereda la **Política de Acuerdo de Nivel de Servicio (SLA)** con valor base por defecto `Nivel C` (`RN-TIC-001`), permite ingresar el **Título** (hasta 90 caracteres), la **Descripción** detallada, las **Etiquetas de Clasificación** y la carga de hasta **5 archivos adjuntos iniciales** validados en formato y tamaño máximo de 50 MB (`RN-TIC-012`). Al confirmar la creación, el sistema genera de manera automática e inmutable el **Código Correlativo Diario** con formato `TYYYYMMDD-NNNNNN` (`RN-TIC-002`), establece el estado inicial (`SOLICITADO`, o directamente `ASIGNADO` si un operador autorizado designa un especialista responsable en el acto de creación), asienta el primer hito en el **Log de Movimientos de Ticket** (`RN-TIC-011`) y despacha las notificaciones internas y por correo electrónico al equipo de analistas (`RN-TIC-013`).

En la modalidad de **Edición**, el flujo verifica como condición de entrada que el ticket no haya alcanzado el estado `ATENDIDO` (`RN-TIC-006`) y que el operador tenga alcance de visibilidad sobre el registro (`RN-TIC-010`), permitiendo actualizar sus atributos, gestionar etiquetas o anexar nuevos sustentos documentales asociados al estado vigente del ticket.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Solicitante (Gestor de Obra / Gestor TDP)** | Humano (Operación) | Registra tickets de naturaleza `INCIDENCIA` (y `REQUERIMIENTO` si cuenta con permiso expreso), clasifica el problema en la cascada *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*, redacta el título y descripción, adjunta sustentos y edita sus tickets antes de que pasen a `ATENDIDO`. |
| **Analista de Tickets** | Humano (Triaje y Control) | Crea o edita tickets con capacidad adicional de definir manualmente la política de `SLA`, pre-asignar directamente un `Usuario Asignado` (iniciando el ticket en estado `ASIGNADO`) y clasificar el registro mediante `Etiquetas`. |
| **Especialista de Soporte (Usuario Asignado)** | Humano (Resolución Técnica) | Accede a la edición de los tickets bajo su asignación o alcance para complementar información o adjuntos mientras el ticket no se encuentre en estado `ATENDIDO`. |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Ejecuta la cascada taxonómica (`RN-TIC-004`), valida permisos de naturaleza (`RN-TIC-003`), genera el código correlativo diario `TYYYYMMDD-NNNNNN` (`RN-TIC-002`), determina el SLA (`RN-TIC-001`), registra el movimiento de estado (`RN-TIC-011`) y orquesta las notificaciones (`RN-TIC-013`). |
| **Repositorio de Almacenamiento Cloud y Servicio de Notificaciones** | Sistemas Integrados | Almacena de forma segura los archivos adjuntos validados hasta 50 MB asociados al estado del ticket (`RN-TIC-012`) y despacha alertas en campana interna y correo electrónico (`RN-TIC-013`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión autenticada activa y permisos vigentes de creación o edición de tickets provistos por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- Deben existir y encontrarse activos los catálogos maestros de soporte: *Paneles*, *Módulos* y *Submódulos* con su relación jerárquica (`HU-TIC-011`), *Políticas de SLA* y *Estados de Ticket* (`HU-TIC-012`), así como *Naturalezas*, *Prioridades* y *Departamentos* (`HU-TIC-013`).
- Para el flujo de **Edición**, el ticket seleccionado debe existir en la bandeja (`HU-TIC-001`), encontrarse dentro del alcance de visibilidad del operador (`RN-TIC-010`) y su estado actual debe ser distinto de `ATENDIDO` (`RN-TIC-006`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador de Creación (`Crear Ticket`):** Clic en el botón primario **Crear Ticket** ubicado en la cabecera de la Bandeja Principal de Tickets (`HU-TIC-001`) o desde el acceso rápido del Escritorio (`HU-TIC-010`).
- **Disparador de Edición (`Editar Ticket`):** Selección de la opción **Editar** dentro del menú desplegable `+Acciones` de una fila en la Bandeja Principal de Tickets (`HU-TIC-001`).

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Solicitud de Creación o Edición de Ticket"])
    end_created(["🔴 Fin: Ticket Registrado, Numerado y Notificado"])
    end_updated(["🔴 Fin: Ticket Actualizado Correctamente"])
    end_cancel(["🔴 Fin: Operación Cancelada / Acceso Bloqueado"])
    end_abort(["🔴 Fin: Aborto Transaccional con Reversión de Archivos"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Solicitante / Analista / Especialista)"]
            start_node --> dec_modo{"¿Modo de operación<br>seleccionado?"}
            step_form_alta["Completar formulario Crear Ticket: Naturaleza, Cascada Panel-Módulo-Submódulo, Título (máx. 90), Descripción, Etiquetas y Adjuntos (máx. 5)"]
            step_campos_analista["Opcional según permiso: Seleccionar Política SLA y/o Usuario Asignado"]
            step_form_edit["Modificar campos permitidos en Editar Ticket, etiquetas o bloques de archivos adjuntos"]
            dec_accion_guardar{"¿Acción de envío<br>seleccionada?"}
            step_corregir["Corregir campos obligatorios o reemplazar archivos que excedan 50 MB / formato inválido"]
        end

        subgraph S2 ["2. Sistema Central (Validaciones, Reglas de Negocio y Numeración)"]
            dec_modo -- "Crear Ticket" --> dec_perm_req{"¿Posee permiso para<br>crear Requerimientos?<br>(RN-TIC-003)"}
            dec_perm_req -- "Sí" --> step_hab_ambos["Habilitar opciones INCIDENCIA y REQUERIMIENTO en Naturaleza"]
            dec_perm_req -- "No" --> step_solo_inc["Restringir selector Naturaleza únicamente a INCIDENCIA (MSG-TIC-004)"]
            step_hab_ambos --> step_form_alta
            step_solo_inc --> step_form_alta
            step_form_alta --> step_cascada["Ejecutar recarga reactiva en cascada: Panel -> Módulo -> Submódulo (RN-TIC-004)"]
            step_cascada --> step_campos_analista
            step_campos_analista --> dec_accion_guardar

            dec_modo -- "Editar Ticket" --> dec_editable{"¿Ticket en alcance y estado<br>distinto de ATENDIDO?<br>(RN-TIC-006 / RN-TIC-010)"}
            dec_editable -- "No (Ya está ATENDIDO o sin permiso)" --> err_bloqueo["Bloquear edición y mostrar mensaje de restricción (MSG-TIC-006)"]
            err_bloqueo --> end_cancel
            dec_editable -- "Sí" --> step_precarga["Hidratar formulario con datos actuales, cascada Panel-Módulo-Submódulo, etiquetas y adjuntos existentes"]
            step_precarga --> step_form_edit
            step_form_edit --> dec_accion_guardar

            dec_accion_guardar -- "Cancelar" --> end_cancel
            dec_accion_guardar -- "Crear / Crear y crear otro / Guardar cambios" --> dec_val_form{"¿Campos obligatorios completos<br>y adjuntos válidos (<=50 MB)?<br>(RN-TIC-012)"}
            dec_val_form -- "No" --> err_val["Mostrar alerta de campos requeridos o archivo inválido (MSG-TIC-005)"]
            err_val --> step_corregir
            step_corregir --> dec_accion_guardar

            dec_val_form -- "Sí (En Creación)" --> step_gen_code["Generar código correlativo diario TYYYYMMDD-NNNNNN, Prioridad MEDIA y Departamento base (RN-TIC-002)"]
            step_gen_code --> step_res_sla["Resolver Política SLA seleccionada o asignar por defecto Nivel C / heredada del Submódulo (RN-TIC-001)"]
            step_res_sla --> dec_asignado_ini{"¿Se seleccionó Usuario<br>Asignado al crear?<br>(RN-TIC-002)"}
            dec_asignado_ini -- "Sí" --> step_est_asig["Establecer estado inicial ASIGNADO"]
            dec_asignado_ini -- "No" --> step_est_sol["Establecer estado inicial SOLICITADO"]
        end

        subgraph S3 ["3. Almacenamiento Cloud y Servicio de Notificaciones"]
            step_est_asig --> step_upload["Subir archivos adjuntos al almacenamiento cloud vinculando estado del ticket y usuario (RN-TIC-012)"]
            step_est_sol --> step_upload
            dec_val_form -- "Sí (En Edición)" --> step_upload_edit["Sincronizar cambios del ticket, etiquetas y nuevos adjuntos en almacenamiento cloud"]
            step_upload --> dec_persist_ok{"¿Persistencia y carga<br>exitosa?"}
            step_upload_edit --> dec_persist_edit_ok{"¿Actualización<br>exitosa?"}
            dec_persist_ok -- "No (Fallo)" --> step_abort["Ejecutar ABORT_CLEANUP: eliminar archivos huérfanos y revertir transacción"]
            dec_persist_edit_ok -- "No (Fallo)" --> step_abort
            step_abort --> end_abort

            dec_persist_ok -- "Sí" --> step_log_mov["Registrar movimiento inicial en Log de Movimientos (RN-TIC-011)"]
            step_log_mov --> step_notif["Despachar notificación interna y correo a Analistas de Tickets con preferencia de correo alternativo (RN-TIC-013, MSG-TIC-002)"]
            step_notif --> dec_crear_otro{"¿Eligió Crear y<br>crear otro?"}
            dec_crear_otro -- "Sí" --> step_limpiar["Limpiar formulario para nuevo registro manteniendo sesión"]
            step_limpiar --> step_form_alta
            dec_crear_otro -- "No" --> end_created

            dec_persist_edit_ok -- "Sí" --> step_ok_edit["Confirmar actualización (MSG-TIC-003) y si cambió el estado registrar en Log de Movimientos"]
            step_ok_edit --> end_updated
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Apertura del Formulario (`Crear Ticket` o `Editar Ticket`) y Control de Permisos Iniciales
- **Actor Responsable:** Solicitante / Analista de Tickets / Especialista de Soporte y Sistema Central.
- **Acción Operativa:**
  1. **En Creación:** El sistema verifica los permisos del usuario autenticado (`RN-GLO-002`). Si el usuario no posee el permiso específico para registrar requerimientos (`RN-TIC-003`), el campo `Naturaleza` restringe sus opciones exclusivamente a `INCIDENCIA`. Asimismo, evalúa si el usuario posee permisos para visualizar/editar los selectores de `SLA` y `Usuario Asignado`.
  2. **En Edición:** El sistema verifica que el ticket pertenezca al ámbito de visibilidad del usuario (`RN-TIC-010`) y que su estado actual no sea `ATENDIDO` (`RN-TIC-006`). Si es válido, pre-carga los valores actuales del ticket, incluyendo la jerarquía *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo* a partir del submódulo registrado, las etiquetas de clasificación y la lista de archivos adjuntos existentes.
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** Se despliega la pantalla **Tickets > Crear** o **Tickets > Editar** con sus controles interactivos listos para captura.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Intento de Editar Ticket ATENDIDO)`: Si el ticket ya se encuentra en estado `ATENDIDO` $\rightarrow$ El sistema oculta la acción `Editar` en bandeja y, ante cualquier intento de acceso directo, rechaza la operación con el mensaje `MSG-TIC-006`.
  - `FALLO(Intento de Crear Requerimiento sin Permiso)`: Si un usuario sin permiso intenta enviar naturaleza `REQUERIMIENTO` $\rightarrow$ El sistema rechaza la operación mostrando `MSG-TIC-004`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Formulario estructurado en dos columnas para los campos principales (`Naturaleza`, `Panel`, `Modulo`, `Submodulo`, `SLA`, `Usuario Asignado`, `Titulo`, `Descripción`), seguidos de `Etiquetas`, el bloque repetidor de `Archivos adjuntos` y la barra inferior de botones de acción.

### PASO 2: Clasificación Taxonómica en Cascada (`RN-TIC-004`), Captura de Datos y Carga de Adjuntos (`RN-TIC-012`)
- **Actor Responsable:** Usuario Operativo / Sistema Central.
- **Acción Operativa:**
  1. **Selección en Cascada (`RN-TIC-004`):** El usuario selecciona un `Panel` obligatorio; el sistema limpia inmediatamente `Modulo` y `Submodulo` y carga únicamente los módulos activos pertenecientes a dicho panel en su orden configurado. Al seleccionar el `Modulo` obligatorio, el sistema limpia y carga únicamente los submódulos activos asociados.
  2. **Datos Descriptivos:** El usuario ingresa el `Titulo` obligatorio (resumen breve con un máximo de 90 caracteres) y la `Descripción` obligatoria (detalle de la incidencia o requerimiento incluyendo código de obra `ITEMPLAN`, código de solicitud, orden de compra, entre otros).
  3. **Clasificación Opcional:** Si corresponde, agrega `Etiquetas` presionando la tecla *Enter* tras cada término (ej. *"reiterativo"*, *"itemplan madre"*), y los perfiles autorizados seleccionan la política de `SLA` y/o el `Usuario Asignado`.
  4. **Gestión de Archivos Adjuntos (`RN-TIC-012`):** Mediante el botón **Agregar archivos**, el usuario puede incorporar bloques de carga (hasta un máximo de 5 archivos en la creación) con controles para reordenar, contraer/expandir o eliminar cada bloque. Cada archivo es validado para asegurar que pertenezca a los formatos permitidos (Imágenes JPG/PNG/GIF, comprimidos ZIP/RAR, PDF, Word, Excel, PowerPoint) y no supere el peso máximo de **50 MB**.
- **Tiempo Límite Estimado (Timeout):** 2 segundos para recarga de selectores en cascada; hasta 30 segundos para pre-carga de archivos de hasta 50 MB.
- **Resultado en ÉXITO:** Formulario validado y listo para confirmación transaccional.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo Excede 50 MB o Extensión No Autorizada)`: El cargador bloquea el archivo e informa con `MSG-TIC-005`.
  - `FALLO(Título Supera 90 Caracteres o Campos Vacíos)`: El formulario señala visualmente el campo observado e impide el envío hasta su corrección.

### PASO 3: Numeración Correlativa (`RN-TIC-002`), Persistencia Atómica, Log de Movimientos (`RN-TIC-011`) y Notificación (`RN-TIC-013`)
- **Actor Responsable:** Sistema Central / Almacenamiento Cloud / Servicio de Notificaciones.
- **Acción Operativa:** Al presionar **Crear**, **Crear y crear otro** (en alta) o **Guardar cambios** (en edición):
  1. **En Creación:**
     - Calcula y asigna de forma atómica el `Codigo` único correlativo del día bajo la máscara `TYYYYMMDD-NNNNNN` (reiniciando en `000001` cada día calendario y considerando incluso tickets dados de baja lógica para evitar colisiones, según `RN-TIC-002`).
     - Asigna automáticamente al usuario autenticado como `Usuario creación`, fija la prioridad inicial en `MEDIA` y el departamento base (`RN-TIC-002`).
     - Determina la política de `SLA`: si no fue especificada manualmente, asigna la política del submódulo o la política base por defecto `Nivel C` (`RN-TIC-001`).
     - Determina el estado inicial: si se seleccionó un `Usuario Asignado`, el ticket nace directamente en estado `ASIGNADO`; en caso contrario, nace en estado `SOLICITADO` (`RN-TIC-002`).
     - Almacena las `Etiquetas` y sube los archivos adjuntos al almacenamiento cloud vinculándolos al ticket, al usuario ejecutor y al estado inicial del ticket (`RN-TIC-012`).
     - Inserta automáticamente el registro inicial en el **Log de Movimientos de Ticket** (`RN-TIC-011`).
     - Envía la notificación en sistema y por correo electrónico a todos los usuarios con rol `Analista de Tickets` (priorizando su correo alternativo si tienen activada la recepción de correos, según `RN-TIC-013`).
  2. **En Edición:**
     - Actualiza los datos modificados del ticket, sincroniza la lista de `Etiquetas` y persiste los nuevos archivos adjuntos bajo el estado actual del ticket (`RN-TIC-012`).
     - Si durante la edición se produjo un cambio de estado, registra el movimiento correspondiente en el **Log de Movimientos** (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:**
  - En **Crear**: Muestra `MSG-TIC-002` y redirige a la Bandeja Principal de Tickets (`HU-TIC-001`).
  - En **Crear y crear otro**: Muestra `MSG-TIC-002` y limpia el formulario en la misma pantalla para un nuevo registro inmediato.
  - En **Guardar cambios**: Muestra `MSG-TIC-003` y actualiza la vista.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo Transaccional o de Almacenamiento Cloud)
- **Disparada por:** Error de conectividad con el repositorio de objetos cloud durante la subida de los archivos adjuntos, fallo de persistencia o colisión de concurrencia.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Eliminar del almacenamiento cloud cualquier archivo adjunto parcial que se haya alcanzado a transferir durante la petición fallida, evitando objetos huérfanos.
  2. Revertir íntegramente la transacción de creación o edición del ticket, sus etiquetas y su movimiento de estado para no dejar códigos correlativos truncos ni tickets incompletos.
  3. Mantener intactos los datos digitados por el usuario en el formulario en pantalla y presentar un mensaje de error controlado para que pueda reintentar el guardado sin perder su redacción.
- **Estado Observable Final:** Cero tickets huérfanos en base de datos, cero archivos sin vínculo en la nube y formulario preservado en pantalla.

---

## 7. Matriz de Estados y Transiciones de Negocio

| Operación Ejecutada | Estado Previo del Ticket | Condición de Transición | Estado Destino del Ticket | Efecto en Log de Movimientos y Notificaciones |
| :--- | :---: | :--- | :---: | :--- |
| **Crear Ticket (Flujo Estándar)** | *(Inexistente)* | No se especifica `Usuario Asignado` en el formulario de creación (`RN-TIC-002`). | `SOLICITADO` | Registra movimiento inicial en `SOLICITADO` (`RN-TIC-011`) y notifica en sistema y correo a `Analista de Tickets` (`RN-TIC-013`). |
| **Crear Ticket con Asignación Directa** | *(Inexistente)* | Un usuario con permiso selecciona un `Usuario Asignado` en el mismo acto de creación (`RN-TIC-002`). | `ASIGNADO` | Registra movimiento inicial en `ASIGNADO` (`RN-TIC-011`) y asocia los adjuntos iniciales a dicho estado (`RN-TIC-012`). |
| **Editar Ticket Activo** | `SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `CERRADO` | El ticket no se encuentra en estado `ATENDIDO` (`RN-TIC-006`). | *(Conserva su estado actual)* | Actualiza datos, etiquetas y adjuntos vinculados al estado actual. Solo inserta en Log de Movimientos si hubo cambio de estado. |
| **Intento de Editar Ticket Finalizado** | `ATENDIDO` | El ticket ya alcanzó el estado `ATENDIDO` (`RN-TIC-006`). | `ATENDIDO` *(Bloqueado)* | Operación rechazada (`MSG-TIC-006`); en estado `ATENDIDO` solo se permite consulta (`HU-TIC-003`) o apelación de atención (`HU-TIC-006`). |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Restricción de Naturaleza según Permiso - `RN-TIC-003`):**
  - **Condición Positiva:** El usuario autenticado posee el permiso para registrar requerimientos $\rightarrow$ El selector `Naturaleza` exhibe `INCIDENCIA` y `REQUERIMIENTO`.
  - **Condición Negativa:** El usuario no posee dicho permiso $\rightarrow$ El selector `Naturaleza` ofrece únicamente `INCIDENCIA` y el sistema bloquea cualquier envío de tipo requerimiento (`MSG-TIC-004`).
- **Compuerta D2 (Cascada Taxonómica Estricta - `RN-TIC-004`):**
  - **Condición Operativa:** La selección de `Panel` filtra los `Módulos` activos ordenados por secuencia y limpia `Modulo`/`Submodulo`; la selección de `Modulo` filtra los `Submódulos` activos y limpia `Submodulo`.
- **Compuerta D3 (Resolución de Política SLA - `RN-TIC-001`):**
  - **Condición Operativa:** Si el usuario con permiso seleccionó manualmente una política en el campo `SLA`, se conserva; si no tiene permiso o lo dejó sin selección, se asigna la política asociada al submódulo o la política por defecto `Nivel C`.
- **Compuerta D4 (Estado Inicial según Pre-asignación - `RN-TIC-002`):**
  - **Condición Con Especialista:** Si se envía `Usuario Asignado` al crear $\rightarrow$ El ticket nace en estado `ASIGNADO`.
  - **Condición Sin Especialista:** Si `Usuario Asignado` queda vacío $\rightarrow$ El ticket nace en estado `SOLICITADO`.
- **Compuerta D5 (Validación Documental de Adjuntos - `RN-TIC-012`):**
  - **Condición Operativa:** Máximo 5 archivos en la creación, peso máximo de 50 MB por archivo y formatos restringidos a Imágenes, ZIP, RAR, PDF, Word, Excel y PowerPoint (`MSG-TIC-005`).

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Consulta de Catálogos en Cascada** | Administración de Catálogos Maestros (`HU-TIC-011`, `HU-TIC-012`, `HU-TIC-013`) | Identificador de `Panel` o `Modulo` seleccionado y permisos del usuario | Listas activas de Naturalezas, Paneles, Módulos, Submódulos y Políticas SLA | Alerta de catálogo sin opciones activas | Limpiar selectores hijos dependientes (`RN-TIC-004`) |
| **Carga de Archivos de Sustento** | Repositorio de Objetos Cloud (`RN-TIC-012`) | Archivo binario validado ($\le 50$ MB), código/identificador de ticket, estado actual y usuario | Ruta segura del objeto almacenado y confirmación de integridad | `MSG-TIC-005` o error de almacenamiento | Ejecutar `ABORT_CLEANUP` y conservar datos del formulario |
| **Asiento en Bitácora de Estados** | Log de Movimientos de Ticket (`HU-TIC-008`, `RN-TIC-011`) | Identificador del ticket, estado inicial o nuevo estado y usuario ejecutor | Registro inmutable de movimiento con fecha y hora exacta | Reversión transaccional atómica | No confirmar creación si falla el registro del movimiento |
| **Despacho de Alertas de Apertura** | Servicio de Notificaciones Internas y Correo (`RN-TIC-013`) | Código del ticket creado, título, creador y lista de usuarios con rol `Analista de Tickets` | Notificación en campana de aplicación y envío de correo (usando correo secundario si aplica) | Registro en cola de reintento de notificaciones | Confirmar creación del ticket y reintentar envío asíncrono de correo |
| **Retorno a Consola Operativa** | Bandeja Principal de Tickets (`HU-TIC-001`) | Confirmación `MSG-TIC-002` / `MSG-TIC-003` | Grilla actualizada mostrando el nuevo ticket en la primera fila (`Id` descendente) | No aplica | Redirección estándar a la bandeja principal |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Archivos subidos temporalmente al almacenamiento cloud | Paso 3 | `ABORT_CLEANUP` | Eliminación inmediata de los objetos subidos en la transacción fallida para evitar archivos huérfanos en el bucket |
| Registro de Ticket, Etiquetas y Movimiento inicial | Paso 3 | `ABORT_CLEANUP` | Rollback transaccional completo en base de datos para garantizar atomicidad |
| Selecciones hijas de Módulo y Submódulo ante cambio de Panel | Paso 2 | Compuerta `RN-TIC-004` | Reinicio automático de los selectores dependientes a su estado vacío (`Seleccione una opción`) |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Creación Exitosa de Ticket en Estado SOLICITADO (RN-TIC-002)` | Solicitante completa `Naturaleza`, cascada `Panel` $\rightarrow$ `Modulo` $\rightarrow$ `Submodulo`, `Titulo` ($\le 90$ caracteres) y `Descripción`, sin `Usuario Asignado`, y pulsa **Crear**. | El sistema genera código `TYYYYMMDD-NNNNNN`, asigna estado `SOLICITADO`, prioridad `MEDIA`, SLA por defecto (`RN-TIC-001`), crea el movimiento en el log (`RN-TIC-011`) y notifica a los analistas (`RN-TIC-013`). | Se muestra `MSG-TIC-002` y el ticket aparece primero en la bandeja (`HU-TIC-001`). |
| `TC-02: Creación con Pre-asignación Directa a Especialista (RN-TIC-002)` | Analista de Tickets completa el formulario de creación seleccionando además un `Usuario Asignado` y una política de `SLA`. | El ticket se crea directamente en estado `ASIGNADO` con el especialista y SLA elegidos, registrando el movimiento inicial en `ASIGNADO`. | El ticket nace en estado `ASIGNADO` sin requerir paso previo por `SOLICITADO`. |
| `TC-03: Restricción de Naturaleza según Permiso del Creador (RN-TIC-003)` | Usuario sin permiso de creación de requerimientos abre **Crear Ticket**. | El selector `Naturaleza` muestra únicamente la opción `INCIDENCIA` y el backend rechaza cualquier intento de registrar `REQUERIMIENTO` con `MSG-TIC-004`. | Imposibilidad de crear requerimientos sin el permiso explícito. |
| `TC-04: Selección Reactiva en Cascada Panel -> Módulo -> Submódulo (RN-TIC-004)` | Usuario selecciona un `Panel` (`BUCLE - PEXT`), elige un `Modulo` (`CERTIFICACION OBRA`) y un `Submodulo` (`PROBLEMA CON WORKFLOW`), y luego cambia el `Panel`. | Al cambiar el `Panel`, los campos `Modulo` y `Submodulo` se limpian automáticamente y recargan solo las opciones activas del nuevo panel. | Integridad taxonómica garantizada tanto en creación como en edición. |
| `TC-05: Carga de Hasta 5 Archivos Adjuntos y Límite de 50 MB (RN-TIC-012)` | Usuario agrega archivos adjuntos en creación o edición probando formatos válidos ($\le 50$ MB) y un archivo no permitido o mayor a 50 MB. | Permite agregar hasta 5 bloques en creación y bloquea archivos que superen 50 MB o tengan extensión no permitida mostrando `MSG-TIC-005`. | Archivos válidos almacenados en cloud asociados al estado actual del ticket y al usuario. |
| `TC-06: Edición de Ticket Activo vs. Bloqueo en Estado ATENDIDO (RN-TIC-006)` | Usuario edita un ticket en estado `SOLICITADO` o `SOPORTE` vs. intenta editar un ticket en estado `ATENDIDO`. | En estados activos distintos de `ATENDIDO` guarda los cambios (`MSG-TIC-003`); cuando el ticket está en `ATENDIDO`, la edición se encuentra bloqueada (`MSG-TIC-006`). | Inmutabilidad del formulario de edición una vez que el ticket fue dado por `ATENDIDO`. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | La generación del código correlativo diario `TYYYYMMDD-NNNNNN` (`RN-TIC-002`) debe ejecutarse de forma atómica y con restricción de unicidad para impedir códigos duplicados cuando dos usuarios creen tickets en el mismo segundo. | Verificado en el análisis técnico del dominio y regla `RN-TIC-002`. | Colisión de códigos de ticket bajo concurrencia si no se serializa el correlativo diario. |
| S-2 | Cuando el usuario no selecciona manualmente un `SLA` al crear el ticket, el sistema debe heredar primero la política de SLA configurada en el `Submódulo` seleccionado y usar `Nivel C` como valor por defecto de respaldo (`RN-TIC-001`). | Verificado en el catálogo de reglas (`RN-TIC-001`) y mantenimiento de submódulos (`HU-TIC-011`). | Si se ignora el SLA del submódulo y se fija siempre `Nivel C`, se perdería la diferenciación operativa configurada en el catálogo maestro de submódulos. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si en el nuevo sistema la política de `SLA` debe asignarse automáticamente heredando la configurada en el `Submódulo` seleccionado (`HU-TIC-011`) y usando `Nivel C` únicamente como respaldo cuando el submódulo no tenga SLA o el usuario no elija uno manualmente (`RN-TIC-001`).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si en la pantalla **Editar Ticket** el botón superior derecho **Borrar** debe mostrarse exclusivamente cuando el ticket se encuentre en estado `SOLICITADO` (alineado con la regla `RN-TIC-008` de la bandeja principal) y ocultarse en cualquier otro estado, eliminando además cualquier opción de borrado físico.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si durante la **Edición** de un ticket los archivos adjuntos previamente cargados deben ser inmutables (solo lectura/descarga, permitiendo únicamente anexar nuevos archivos) o si el creador puede eliminar un adjunto mientras el ticket siga en `SOLICITADO`.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | 1.0.0 | Creación y modelado E2E del flujo oficial de Registro y Edición de Ticket, numeración correlativa (`RN-TIC-002`), cascada taxonómica (`RN-TIC-004`), SLA (`RN-TIC-001`), adjuntos (`RN-TIC-012`) y notificaciones (`RN-TIC-013`) para `HU-TIC-002`. | Workflow Architect (`pipeline-borradores`) |
