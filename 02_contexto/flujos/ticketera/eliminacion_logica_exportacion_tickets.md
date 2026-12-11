# Flujo de Negocio: Eliminación Lógica de Ticket Solicitado y Exportación de Reporte de Tickets

> **Código de Flujo:** `FLUJO-TIC-SOP-BAJA-EXPORT`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-007`, `HU-TIC-001`, `HU-TIC-002`, `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-19  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela las dos operaciones complementarias de gobernanza y explotación de información de la **Bandeja Principal de Tickets (`HU-TIC-001`)** dentro del dominio **Ticketera**:

1. **Eliminación Lógica de Ticket en Estado Solicitado (`Borrar`: `SOLICITADO` $\rightarrow$ `ELIMINADO`):** Permite al **Solicitante** o al **Analista de Tickets** dar de baja de forma controlada un ticket que aún se encuentra en estado **`SOLICITADO`** (por ejemplo, cuando fue creado por error o de manera duplicada antes de ingresar al flujo de triaje y atención). Conforme a la regla **`RN-TIC-008`**, la acción **`Borrar`** dentro del menú desplegable **`+Acciones`** solo está permitida cuando el ticket se encuentra estrictamente en estado `SOLICITADO`. Al confirmarse en la ventana modal **`Borrar Ticket`**, el sistema conserva el registro histórico con marca de baja lógica temporal, actualiza simultáneamente su estado operativo a **`ELIMINADO`** y registra el hito en el **Log de Movimientos de Ticket** (`RN-TIC-011`), evitando cualquier pérdida física de información y preservando el correlativo diario (`RN-TIC-002`).
2. **Exportación de Reporte de Tickets (`Exportar Tickets` / Exportación por Selección):** Permite a los actores autorizados (**Solicitante**, **Analista de Tickets** y **Especialista de Soporte**) generar y descargar el reporte tabular de tickets (ya sea sobre el conjunto filtrado de la bandeja mediante el botón superior **`Exportar Tickets`** o sobre los registros seleccionados en la grilla), respetando el alcance de visibilidad del usuario autenticado (`RN-TIC-010`). El reporte exportado consolida **18 columnas oficiales de negocio**, incluyendo la clasificación taxonómica (*Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*), la política de SLA, los usuarios de creación y asignación, el `Tiempo estimado atención`, el `Tiempo final atención`, el cálculo dinámico del `Tiempo Transcurrido aprobación` (`RN-TIC-009`), las fechas de creación y última actualización, y las `Etiquetas` concatenadas por guion (`-`). Una vez concluida la generación del archivo, el sistema notifica al usuario para su descarga (`MSG-TIC-009`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Solicitante / Analista de Tickets** | Humano (Operación / Gobernanza) | Solicita la baja lógica (`+Acciones > Borrar`) de un ticket en estado `SOLICITADO` y confirma la operación en la ventana modal `Borrar Ticket`; asimismo, solicita la exportación del reporte de tickets. |
| **Especialista de Soporte** | Humano (Consulta / Reporte) | Ejecuta la exportación del reporte de tickets desde la Bandeja Principal de acuerdo con su alcance de visibilidad y filtros aplicados. |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Valida en la baja lógica que el ticket se encuentre estrictamente en estado `SOLICITADO` (`RN-TIC-008`, `MSG-TIC-008`), aplica la marca de eliminación temporal junto con el cambio de estado a `ELIMINADO` y registra el movimiento en el Log (`RN-TIC-011`). En la exportación, aplica los filtros activos y reglas de visibilidad (`RN-TIC-010`), calcula el tiempo transcurrido (`RN-TIC-009`), formatea las 18 columnas y disponibiliza el archivo notificando al usuario (`MSG-TIC-009`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión autenticada activa y poseer los permisos correspondientes a su rol dentro del dominio (`HU-USR-001`, `RN-GLO-002`).
- El usuario debe encontrarse en la **Bandeja Principal de Tickets (`HU-TIC-001`)**, la cual ya aplica el alcance de visibilidad por creador y/o reglas jerárquicas (`RN-TIC-010`).
- Para ejecutar la **Eliminación Lógica (`Borrar`)**, el ticket objetivo debe estar activo (no eliminado previamente) y encontrarse única y exclusivamente en estado **`SOLICITADO`** (`RN-TIC-008`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 — Eliminación Lógica de Ticket (`Borrar`):** Clic sobre el botón desplegable **`+Acciones`** en una fila con estado **`SOLICITADO`** y selección de la opción **`Borrar`** (ícono de papelera en color rojo).
- **Disparador 2 — Exportación General de Reporte (`Exportar Tickets`):** Clic sobre el botón **`Exportar Tickets`** ubicado en la esquina superior derecha de la tarjeta de la Bandeja Principal de Tickets (`HU-TIC-001`).
- **Disparador 3 — Exportación por Lote de Filas Seleccionadas:** Selección de una o varias casillas de verificación en la grilla y ejecución de la acción por lote de exportación.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Usuario Opera Baja Lógica o Exportación en Bandeja Principal de Tickets"])
    end_deleted(["🔴 Fin: Ticket Dado de Baja Lógica en Estado ELIMINADO y Movimiento Registrado"])
    end_exported(["🔴 Fin: Reporte de Tickets (18 Columnas) Generado y Descargado"])
    end_cancel(["🔴 Fin: Operación Cancelada / Acción Bloqueada por Regla de Negocio"])
    end_abort(["🔴 Fin: Aborto Transaccional con Reversión Completa"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Solicitante / Analista de Tickets / Especialista de Soporte"]
            start_node --> dec_op{"¿Qué operación ejecuta<br>en la Bandeja Principal?"}
            step_modal_delete["Revisar ventana modal Borrar Ticket: ¿Está segura/o de hacer esto? y pulsar botón: Borrar"]
            step_download["Recibir notificación de exportación completada (MSG-TIC-009) y descargar el archivo de reporte"]
        end

        subgraph S2 ["2. Sistema Central — Rama A: Eliminación Lógica Restringida (RN-TIC-008)"]
            dec_op -- "1. +Acciones > Borrar" --> dec_val_del{"¿Ticket activo en estado<br>SOLICITADO y con permiso?<br>(RN-TIC-008)"}
            dec_val_del -- "No (Otro estado / Sin permiso)" --> err_del["Bloquear baja lógica y mostrar mensaje de restricción a estado SOLICITADO (MSG-TIC-008 / MSG-TIC-006)"]
            err_del --> end_cancel

            dec_val_del -- "Sí (Estado SOLICITADO)" --> step_modal_delete
            step_modal_delete --> dec_conf_del{"¿Confirma o Cancela?"}
            dec_conf_del -- "Cancelar / Cerrar X" --> end_cancel
            dec_conf_del -- "Borrar" --> step_soft_delete["Aplicar marca de baja lógica temporal y actualizar simultáneamente estado a ELIMINADO (RN-TIC-008)"]
            step_soft_delete --> dec_del_ok{"¿Actualización y registro<br>en Log exitosos?"}
            dec_del_ok -- "No (Fallo)" --> step_abort_del["Ejecutar ABORT_CLEANUP: revertir marca de baja lógica y mantener estado SOLICITADO"]
            step_abort_del --> end_abort
            dec_del_ok -- "Sí" --> step_log_del["Insertar movimiento hacia estado ELIMINADO en Log de Movimientos (RN-TIC-011) y mostrar MSG-TIC-003"]
            step_log_del --> end_deleted
        end

        subgraph S3 ["3. Sistema Central — Rama B: Exportación de Reporte de 18 Columnas (RN-TIC-009 / RN-TIC-010)"]
            dec_op -- "2. Exportar Tickets (Total o Selección)" --> dec_val_exp{"¿Existen tickets dentro del<br>alcance de visibilidad y filtros?<br>(RN-TIC-010)"}
            dec_val_exp -- "No (0 registros)" --> err_empty["Informar que no existen registros para exportar con los criterios seleccionados (MSG-TIC-011)"]
            err_empty --> end_cancel

            dec_val_exp -- "Sí" --> step_build_exp["Construir reporte de 18 columnas: calcular Tiempo Transcurrido (RN-TIC-009), extraer Tiempos Estimado/Final y concatenar Etiquetas con guion (-)"]
            step_build_exp --> step_notif_exp["Generar archivo exportable, notificar finalización con conteo de filas exportadas (MSG-TIC-009) y habilitar descarga"]
            step_notif_exp --> step_download
            step_download --> end_exported
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Eliminación Lógica de Ticket en Estado Solicitado (`+Acciones > Borrar`: `SOLICITADO` $\rightarrow$ `ELIMINADO`)
- **Actor Responsable:** Solicitante / Analista de Tickets / Sistema Central.
- **Acción Operativa:**
  1. En la Bandeja Principal de Tickets (`HU-TIC-001`), el usuario ubica un ticket que se encuentra en estado **`SOLICITADO`** y despliega el menú **`+Acciones`** de dicha fila, seleccionando la opción **`Borrar`** (ícono de papelera roja).
  2. El sistema presenta la ventana modal de confirmación **`Borrar Ticket`** con un ícono circular superior de papelera roja, el título **`Borrar Ticket`**, la pregunta *"¿Está segura/o de hacer esto?"* y los botones **`Cancelar`** y **`Borrar`** (botón rojo destructivo).
  3. Al hacer clic en **`Borrar`**, el sistema verifica en servidor que el ticket continúe activo en estado **`SOLICITADO`** y que el usuario cuente con permiso de eliminación (`RN-TIC-008`, `RN-GLO-001`, `RN-GLO-002`).
  4. En una única transacción atómica, el sistema:
     - Registra la marca de baja lógica temporal sobre el ticket (conservando íntegramente el registro en la base de datos para auditoría y evitando reutilizar su código correlativo diario conforme a `RN-TIC-002`).
     - Actualiza simultáneamente el estado operativo del ticket de `SOLICITADO` a **`ELIMINADO`** (`RN-TIC-008`).
     - Inserta automáticamente el movimiento hacia el estado **`ELIMINADO`** en el **Log de Movimientos de Ticket** asociando al usuario ejecutor y la fecha/hora exacta (`RN-TIC-011`).
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** El modal `Borrar Ticket` se cierra, se muestra la notificación de éxito (`MSG-TIC-003`) y la fila del ticket se actualiza al estado **`ELIMINADO`** (quedando inhabilitadas las acciones de triaje, edición y nueva eliminación).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Ticket en Estado Distinto de SOLICITADO)`: Si el ticket ya fue aprobado (`EN ATENCIÓN`), asignado, atendido o cerrado (`CERRADO`) $\rightarrow$ La opción `Borrar` no se habilita y cualquier intento de baja lógica es rechazado con `MSG-TIC-008`.
  - `FALLO(Usuario sin Permiso de Eliminación)`: El sistema bloquea la operación y presenta `MSG-TIC-006`.
- **Estados Observables:**
  - *Usuario en Pantalla:* El ticket pasa a estado `ELIMINADO` sin posibilidad de ser aprobado ni editado.
  - *Auditoría Funcional:* El cambio a `ELIMINADO` queda asentado de manera inmutable en el Log de Movimientos (`HU-TIC-008`).

### PASO 2: Exportación del Reporte de Tickets (General o por Selección — 18 Columnas)
- **Actor Responsable:** Solicitante / Analista de Tickets / Especialista de Soporte / Sistema Central.
- **Acción Operativa:**
  1. Desde la Bandeja Principal de Tickets (`HU-TIC-001`), el usuario aplica opcionalmente los filtros multicriterio o el buscador rápido (o selecciona filas específicas en la grilla) y acciona el botón **`Exportar Tickets`** (o la acción de exportación por lote).
  2. El sistema consulta los tickets aplicando obligatoriamente el alcance de visibilidad del usuario autenticado (`RN-TIC-010`) y los criterios de filtrado o selección activos.
  3. Por cada ticket incluido en el reporte, el sistema estructura las **18 columnas oficiales**:
     1. **`id`**: Identificador numérico interno del ticket.
     2. **`Codigo`**: Código único correlativo diario (`TYYYYMMDD-NNNNNN`).
     3. **`Resumen`**: Título o resumen corto del ticket.
     4. **`Descripción`**: Detalle completo de la incidencia o requerimiento.
     5. **`Naturaleza`**: Tipo de ticket (`INCIDENCIA` o `REQUERIMIENTO`).
     6. **`Panel`**: Nombre del Panel (Nivel 1 de la jerarquía).
     7. **`Modulo`**: Nombre del Módulo (Nivel 2 de la jerarquía).
     8. **`Submodulo`**: Nombre del Submódulo (Nivel 3 de la jerarquía).
     9. **`SLA`**: Nombre de la Política de SLA asignada (ej. `Nivel C`).
     10. **`Estado Actual`**: Nombre del estado operativo vigente del ticket.
     11. **`Usuario Creación`**: Nombre completo del usuario solicitante creador.
     12. **`Usuario Asignado`**: Nombre completo del especialista asignado (o vacío si no tiene).
     13. **`Tiempo estimado atencion`**: Duración proyectada (`HH:mm:ss`) registrada al iniciar la atención técnica (o vacío si no se ha registrado).
     14. **`Tiempo final atencion`**: Duración real dedicada (`HH:mm:ss`) registrada al terminar la atención técnica (o vacío si no se ha registrado).
     15. **`Tiempo Transcurrido aprobacion`**: Tiempo calculado dinámicamente desde la aprobación (`EN ATENCIÓN`) o asignación (`ASIGNADO`) conforme al algoritmo oficial `RN-TIC-009`.
     16. **`Fecha de Creación`**: Estampa de fecha y hora de registro del ticket.
     17. **`Fecha Ult. Actualización`**: Estampa de fecha y hora de la última modificación del ticket.
     18. **`Etiquetas`**: Lista de etiquetas de clasificación asociadas al ticket concatenadas mediante guion (`-`, ej. `reiterativo-itemplan madre`), o vacío si no posee etiquetas.
  4. Al finalizar el procesamiento, el sistema presenta la notificación de exportación completada (`MSG-TIC-009`, indicando la cantidad de filas exportadas exitosamente y, si aplica, cuántas no se pudieron exportar) y habilita la descarga del archivo generado.
- **Tiempo Límite Estimado (Timeout):** 15 segundos (o ejecución asíncrona con aviso en campana de notificaciones para volúmenes masivos).
- **Resultado en ÉXITO:** El usuario descarga el archivo de reporte con las 18 columnas debidamente pobladas y alineadas con su alcance de visibilidad.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Sin Registros para Exportar)`: Si los filtros aplicados no arrojan ningún ticket dentro del alcance del usuario $\rightarrow$ Se informa con `MSG-TIC-011`.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo Transaccional en Baja Lógica)
- **Disparada por:** Error de persistencia al actualizar el estado a `ELIMINADO` o al insertar el movimiento en el Log de Movimientos durante la baja lógica.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Revertir atómicamente la marca de eliminación temporal y el cambio de estado a `ELIMINADO`, manteniendo el ticket íntegro en su estado **`SOLICITADO`**.
  2. Presentar alerta de error transaccional permitiendo al usuario reintentar la operación.
- **Estado Observable Final:** El ticket permanece activo en estado `SOLICITADO` sin desincronización entre su marca de baja lógica, su estado operativo y su historial de movimientos.

---

## 7. Matriz de Estados y Transiciones de Negocio

| Operación | Estado Previo Obligatorio | Acción / Botón de Confirmación | Estado Destino | Efectos Colaterales Verificados |
| :--- | :---: | :--- | :---: | :--- |
| **Borrar Ticket (Baja Lógica)** | `SOLICITADO` | Menú `+Acciones > Borrar` $\rightarrow$ Modal `Borrar Ticket` $\rightarrow$ Botón **`Borrar`** | `ELIMINADO` | Aplica marca de eliminación temporal (`RN-TIC-008`), sincroniza el estado operativo a `ELIMINADO` e inserta el movimiento hacia `ELIMINADO` en el Log de Movimientos (`RN-TIC-011`). |
| **Exportar Tickets (General o por Selección)** | Cualquier estado visible en bandeja | Botón **`Exportar Tickets`** o acción por lote **`Exportar`** | Sin cambio de estado (`Read-Only`) | Genera el archivo tabular de 18 columnas respetando `RN-TIC-010`, calcula `Tiempo Transcurrido aprobacion` (`RN-TIC-009`), formatea `Etiquetas` con `-` y notifica con `MSG-TIC-009`. |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Restricción Estricta de Baja Lógica al Estado `SOLICITADO` - `RN-TIC-008`):**
  - **Condición Positiva:** El ticket está activo y su estado actual es exactamente **`SOLICITADO`** $\rightarrow$ Se muestra la acción `Borrar` y se permite confirmar la baja lógica en el modal `Borrar Ticket`.
  - **Condición Negativa:** El ticket se encuentra en cualquier otro estado (`EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`) $\rightarrow$ Se oculta todo botón de borrado (tanto en los iconos rápidos de fila como en el menú `+Acciones` y en la vista de edición) y cualquier petición en servidor es rechazada con `MSG-TIC-008`.
- **Compuerta D2 (Sincronización Atómica entre Baja Lógica y Estado `ELIMINADO` - `RN-TIC-008`, `RN-TIC-011`):**
  - **Condición Operativa:** La baja lógica nunca elimina físicamente la fila de la base de datos; marca la baja temporal y cambia simultáneamente el estado del ticket a `ELIMINADO`, registrando dicho cambio en el Log de Movimientos (`RN-TIC-011`).
- **Compuerta D3 (Alcance y Estructura de las 18 Columnas de Exportación - `RN-TIC-009`, `RN-TIC-010`):**
  - **Condición Operativa:** La exportación aplica las mismas reglas de visibilidad de la bandeja (`RN-TIC-010`), calcula para cada fila el `Tiempo Transcurrido aprobacion` según `RN-TIC-009`, extrae los tiempos estimado y dedicado de atención (dejando celda vacía si son nulos) y concatena las etiquetas con guion (`-`).

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Acción de Baja Lógica desde Bandeja** | Bandeja Principal de Tickets (`HU-TIC-001`) | Identificador del ticket en estado `SOLICITADO` y usuario autenticado ejecutor | Actualización a estado `ELIMINADO` con marca de baja temporal | `MSG-TIC-008` / `MSG-TIC-006` | Refrescar fila en la bandeja principal |
| **Registro en Bitácora Inmutable** | Log de Movimientos de Ticket (`HU-TIC-008`, `RN-TIC-011`) | Identificador del ticket, estado `ELIMINADO`, usuario ejecutor y fecha/hora exacta | Registro inmutable en el historial de movimientos del ticket | Rollback transaccional (`ABORT_CLEANUP`) | No confirmar la baja lógica si falla el log |
| **Generación y Notificación de Reporte** | Motor de Exportación y Bandeja de Notificaciones (`RN-TIC-009`, `RN-TIC-010`) | Filtros activos o lista de IDs seleccionados y alcance de visibilidad del usuario | Archivo exportado con 18 columnas y notificación de descarga (`MSG-TIC-009`) | `MSG-TIC-011` | Informar ausencia de datos o reintentar exportación |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado / Modificado en el Flujo | Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Marca de baja lógica temporal y cambio de estado a `ELIMINADO` | Paso 1 | `ABORT_CLEANUP` | Rollback transaccional en base de datos para preservar el ticket en estado `SOLICITADO` si falla el asiento del movimiento |
| Archivo temporal de exportación fallida o incompleta | Paso 2 | Limpieza de motor de exportación | Descarte del archivo temporal fallido y notificación del conteo de filas procesadas |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Baja Lógica Exitosa de Ticket en Estado SOLICITADO (RN-TIC-008)` | Solicitante o Analista abre `+Acciones > Borrar` en un ticket con estado `SOLICITADO` y confirma pulsando **`Borrar`** en el modal `Borrar Ticket`. | El sistema aplica la marca de baja lógica, cambia el estado del ticket a `ELIMINADO`, registra el movimiento `ELIMINADO` en el Log (`RN-TIC-011`) y muestra `MSG-TIC-003`. | El ticket figura con estado `ELIMINADO`, conserva su código histórico y ya no permite acciones de triaje ni edición. |
| `TC-02: Bloqueo de Baja Lógica en Estados Distintos de SOLICITADO (RN-TIC-008)` | Usuario revisa filas en estado `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO` o `CERRADO`, o intenta invocar la baja por servicio. | No se muestra ningún ícono ni opción `Borrar` en dichas filas (ni en la pantalla de edición) y cualquier petición directa es rechazada con `MSG-TIC-008`. | Ningún ticket que haya superado o salido del estado `SOLICITADO` puede ser eliminado. |
| `TC-03: Cancelación de Modal Borrar Ticket` | Usuario abre el modal `Borrar Ticket` sobre una fila `SOLICITADO` y presiona **`Cancelar`** o el ícono **`X`**. | El modal se cierra sin ejecutar cambios sobre el ticket. | El ticket permanece activo en estado `SOLICITADO`. |
| `TC-04: Exportación General de Reporte de Tickets con 18 Columnas (RN-TIC-009, RN-TIC-010)` | Usuario aplica filtros en la Bandeja Principal y pulsa el botón **`Exportar Tickets`**. | El sistema genera el reporte incluyendo únicamente los tickets permitidos por su alcance de visibilidad (`RN-TIC-010`) con las 18 columnas oficiales, notifica con `MSG-TIC-009` y habilita la descarga. | El archivo descargado contiene las 18 columnas (`id`, `Codigo`, `Resumen`, `Descripción`, `Naturaleza`, `Panel`, `Modulo`, `Submodulo`, `SLA`, `Estado Actual`, `Usuario Creación`, `Usuario Asignado`, `Tiempo estimado atencion`, `Tiempo final atencion`, `Tiempo Transcurrido aprobacion`, `Fecha de Creación`, `Fecha Ult. Actualización`, `Etiquetas`). |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | Se suprime en el nuevo sistema la aparición errónea de botones de borrado en filas con estado `CERRADO` y dentro del formulario `Editar Ticket`, unificando la restricción `RN-TIC-008` para que la baja lógica solo exista cuando el estado sea estrictamente **`SOLICITADO`**, y eliminando cualquier opción de eliminación física definitiva. | Verificado en `RN-TIC-008`, `MSG-TIC-008`, matriz de trazabilidad (`HU-TIC-007`) y catálogo de reglas verificadas. | Si se dejara habilitado el borrado en edición o el borrado físico, se destruiría la trazabilidad de tickets ya atendidos o cerrados y se rompería la secuencia de auditoría. |
| S-2 | El reporte exportable mantiene las **18 columnas de negocio** verificadas en el exportador actual, incluyendo la concatenación de etiquetas separadas por guion (`-`) y el cálculo de `Tiempo Transcurrido aprobacion` (`RN-TIC-009`). | Verificado en la matriz de trazabilidad funcional-técnica (`HU-TIC-007`) y en el Story Map de la épica `HL-TIC-001`. | Si se omitieran columnas de tiempos o etiquetas en la exportación, los analistas perderían visibilidad para sus reportes de control de SLA. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si un **Solicitante** solo puede dar de baja lógica (`Borrar`) en estado `SOLICITADO` los tickets **creados por él mismo** (mientras que el `Analista de Tickets` puede dar de baja cualquier ticket en estado `SOLICITADO` dentro de su alcance), y si se requiere descartar definitivamente la acción de **Restaurar** tickets eliminados para que el estado `ELIMINADO` sea un estado final inmutable.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar el formato de archivo preferido para la descarga del reporte en **`Exportar Tickets`** en el nuevo sistema: si debe exportarse en formato **Excel (`.xlsx`)** y/o **CSV**, y si en el caso de CSV se debe utilizar coma/punto y coma estándar o mantener el delimitador de barra vertical (`|`) que utilizaba el sistema legado.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: En el sistema actual, las casillas de selección múltiple de la grilla solo están habilitadas para filas en estado `SOLICITADO` (pensadas para la aprobación masiva de `HU-TIC-004`). Confirmar si para **`Exportar Tickets`** basta con el botón superior **`Exportar Tickets`** (que exporta todos los registros que coinciden con los filtros activos de la bandeja) o si se requiere poder seleccionar filas de cualquier estado para exportación parcial.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-19 | 1.0.0 | Creación y modelado E2E del flujo oficial de Eliminación Lógica de Ticket Solicitado (`SOLICITADO` $\rightarrow$ `ELIMINADO`) y Exportación de Reporte de Tickets (18 columnas) para `HU-TIC-007`. | Workflow Architect (`pipeline-borradores`) |
