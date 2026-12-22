# Flujo de Negocio: Vista Detallada de Incidente Histórico, Historial de Interacciones y Descarga Segura de Adjuntos (Obra 2.0)

> **Código de Flujo:** `FLUJO-TIC-SOP-HIST-DETALLE-INCIDENTE`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-005` (según `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-015` (pre-requisito funcional: `HU-TIC-014`)  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-21  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la consulta detallada de extremo a extremo de un registro histórico del módulo **Incident Board (Antiguo)** perteneciente a Obra 2.0 dentro del dominio **Ticketera**. Su propósito es permitir a los analistas de tickets y gestores operativos inspeccionar en modalidad **100% de Solo Lectura (`RN-TIC-015`)** toda la información consolidada de un incidente histórico seleccionado desde la bandeja principal (`HU-TIC-014`), incluyendo:

1. **Cabecera del Incidente Histórico:** Participantes (`Solicitante`, `Responsable`, `Gestor Asignado`), fechas del ciclo de vida (`Fecha Solicitada`, `Fecha Aprobada`, `Fecha Envío Soporte`, `Fecha Cierre`), clasificación (`Panel`, `Tipo`, `Módulo`, `Tipo Observación`, `Estado`, `Estado Issue`, `Nivel Issue`), referencias de obra (`Código Observación`, `Itemplan`, `Itemplan Madre`), `Comentario` del solicitante, `Resultado Final` y `Motivo de Rechazo`.
2. **Historial de Interacciones (Detalles de Atención):** Línea cronológica en solo lectura de los movimientos y respuestas registrados sobre el incidente (provenientes del acervo histórico de `19,485` registros de detalle).
3. **Descarga Segura de Adjuntos Históricos (`RN-TIC-016`):** Acceso a descarga mediante enlaces temporales y seguros desde almacenamiento cloud para el **Adjunto Solicitante** (`5,843` archivos históricos), el **Adjunto Respuesta** (`309` archivos históricos) y las **Evidencias de Detalle** (`6,260` archivos históricos), mostrando el botón de descarga **únicamente cuando el archivo exista**.

Este flujo **no habilita creación, edición, respuesta, cambio de estado ni eliminación** de información ni de archivos adjuntos.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Analista de Tickets** | Humano (Consulta y Auditoría) | Abre la ficha detallada de un incidente histórico, revisa comentarios, resultado final, motivo de rechazo e historial de interacciones, y descarga sustentos documentales cuando existen. |
| **Gestor Operativo** | Humano (Operación y Seguimiento) | Verifica los antecedentes detallados y evidencias de observaciones históricas vinculadas a un `Itemplan` o `Itemplan Madre` en modalidad solo lectura. |
| **Sistema Central (Módulo Histórico de Ticketera)** | Sistema Automatizado | Garantiza la presentación inmutable (`RN-TIC-015`), consulta la cabecera y el historial de interacciones del incidente, condiciona la visibilidad de los botones de descarga y coordina el acceso seguro a los archivos. |
| **Repositorio Documental Cloud (AWS S3)** | Sistema Externo Integrado | Custodia los archivos históricos migrados de solicitud, respuesta y evidencias de detalle, generando enlaces temporales de descarga segura cuando el archivo existe y se encuentra disponible. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada activa y los permisos de consulta histórica (`HU-USR-001`, `RN-GLO-002`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión autenticada activa y permisos vigentes de consulta sobre el módulo histórico de Ticketera (`HU-USR-001`, `RN-GLO-002`).
- El usuario debe haber accedido previamente a la bandeja paginada de **Incident Board (Antiguo)** (`HU-TIC-014`) y seleccionado un incidente existente.
- Los registros históricos de incidentes, interacciones de detalle y sus archivos adjuntos deben encontrarse disponibles en el repositorio histórico y en el almacenamiento cloud.

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador Principal:** Clic en la acción **Ver** (ícono de ojo) en cualquier fila de la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`).
- **Punto de Entrada Funcional:** Menú lateral $\rightarrow$ **Soporte** $\rightarrow$ **Incident Board (Antiguo)** $\rightarrow$ Acción **Ver** en el registro deseado.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Acción Ver sobre Incidente Histórico"])
    end_ok(["🔴 Fin: Ficha Cerrada / Retorno a Bandeja Histórica"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])
    end_notfound(["🔴 Fin: Incidente Histórico No Encontrado"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Analista de Tickets / Gestor Operativo)"]
            start_node --> step_click_ver["Seleccionar acción Ver en fila de la bandeja histórica"]
            step_review["Revisar cabecera, comentario, resultado/rechazo e historial de interacciones"]
            dec_descargar{"¿Desea descargar un<br>adjunto disponible?"}
            step_click_descargar["Presionar botón Descargar en Adjunto Solicitante, Respuesta o Evidencia"]
            step_cerrar["Presionar botón Cerrar o ícono X de la vista"]
            step_cerrar --> end_ok
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Permisos)"]
            step_click_ver --> dec_auth{"¿Sesión activa y permiso<br>de consulta histórica?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Módulo Histórico de Solo Lectura)"]
            dec_auth -- "Sí" --> step_load["Cargar cabecera completa e historial de interacciones en modo solo lectura (RN-TIC-015)"]
            step_load --> dec_exists{"¿El incidente histórico<br>existe?"}
            dec_exists -- "No" --> err_notfound["Mostrar aviso de registro no encontrado (MSG-TIC-011)"]
            err_notfound --> end_notfound
            dec_exists -- "Sí" --> step_eval_adj["Evaluar existencia real de Adjunto Solicitante, Adjunto Respuesta y Evidencias (RN-TIC-016)"]
            step_eval_adj --> step_render["Renderizar modal Vista de Incident Board en solo lectura con botones Descargar solo si hay archivo"]
            step_render --> step_review
            step_review --> dec_descargar
            dec_descargar -- "No" --> step_cerrar
        end

        subgraph S4 ["4. Repositorio Documental Cloud (AWS S3)"]
            dec_descargar -- "Sí" --> step_click_descargar
            step_click_descargar --> step_presign["Solicitar enlace de descarga temporal y seguro"]
            step_presign --> dec_file_ok{"¿Archivo disponible en<br>almacenamiento cloud?"}
            dec_file_ok -- "Sí" --> step_download["Iniciar descarga segura del archivo en el navegador"]
            step_download --> step_review
            dec_file_ok -- "No" --> err_file["Mostrar aviso MSG-TIC-013 sin cerrar la ficha histórica"]
            err_file --> step_review
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Validación de Acceso y Apertura de la Ficha en Solo Lectura
- **Actor Responsable:** Usuario Operativo / Módulo Transversal de Usuarios / Sistema Central.
- **Acción Operativa:** Al presionar **Ver** sobre un registro de la bandeja histórica (`HU-TIC-014`), el sistema verifica la sesión y permisos de consulta (`RN-GLO-002`) y abre la ventana **Vista de Incident Board** en modo estrictamente de solo lectura (`RN-TIC-015`).
- **Resultado en ÉXITO:** Se bloquea cualquier posibilidad de edición o borrado y se inicia la carga de datos del incidente seleccionado.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Autorización)`: Sesión vencida o sin permiso de consulta $\rightarrow$ Bloqueo de acceso y redirección correspondiente.
  - `FALLO(Intento de Mutación)`: Cualquier intento de modificación o eliminación $\rightarrow$ Rechazado con `MSG-TIC-012`.

### PASO 2: Carga de Cabecera Completa e Historial de Interacciones
- **Actor Responsable:** Sistema Central.
- **Acción Operativa:** Recupera la información de cabecera del incidente histórico (`Solicitante`, `Responsable`, `Gestor Asignado`, `Fecha Solicitada`, `Fecha Aprobada`, `Fecha Envío Soporte`, `Fecha Cierre`, `Código Observación`, `Itemplan`, `Itemplan Madre`, `Panel`, `Tipo`, `Módulo`, `Tipo Observación`, `Estado`, `Estado Issue`, `Nivel Issue`, `Comentario`, `Resultado Final`, `Motivo de Rechazo`) junto con la lista cronológica de todas sus interacciones/respuestas históricas asociadas.
- **Resultado en ÉXITO:** Se renderiza la cabecera en campos de solo lectura y la sección de **Historial de Interacciones**. Si el incidente no posee interacciones registradas, se muestra un mensaje informativo discreto indicando ausencia de movimientos.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Registro Inexistente)`: Si el identificador solicitado no existe en el repositorio histórico $\rightarrow$ Se notifica al usuario (`MSG-TIC-011`) y se retorna a la bandeja.
  - `FALLO(Timeout / Error de Consulta)`: Se invoca `ABORT_CLEANUP` y se solicita reintentar la apertura.

### PASO 3: Evaluación Condicional de Adjuntos Históricos (`RN-TIC-016`)
- **Actor Responsable:** Sistema Central.
- **Acción Operativa:** Verifica si existen archivos registrados para:
  1. `Adjunto Solicitante` (cabecera del incidente).
  2. `Adjunto Respuesta` (cabecera del incidente).
  3. `Evidencia` de cada registro en el historial de interacciones.
- **Resultado en ÉXITO:** El botón **Descargar** se muestra **únicamente** cuando existe un archivo asociado. Si un campo no tiene archivo, se muestra una indicación de *"Sin archivo adjunto"* en lugar de un botón vacío o inactivo.

### PASO 4: Descarga Segura de Archivo Adjunto desde Almacenamiento Cloud
- **Actor Responsable:** Usuario Operativo / Repositorio Documental Cloud (AWS S3).
- **Acción Operativa:** Al presionar **Descargar** en cualquiera de los adjuntos visibles, el sistema solicita un enlace temporal y seguro de descarga para ese archivo específico e inicia la descarga en el navegador del usuario.
- **Resultado en ÉXITO:** El archivo histórico se descarga correctamente sin abandonar ni recargar la vista detallada.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Archivo No Disponible)`: Si el archivo no se encuentra temporalmente disponible en almacenamiento cloud o expira la solicitud $\rightarrow$ Se muestra el mensaje `MSG-TIC-013` y el usuario permanece en la ficha detallada para seguir consultando el resto de la información.

### PASO 5: Cierre de la Vista Detallada
- **Actor Responsable:** Usuario Operativo.
- **Acción Operativa:** Presiona el botón **Cerrar** o el ícono **X** en la esquina superior derecha.
- **Resultado en ÉXITO:** Se cierra la ventana **Vista de Incident Board** y el usuario regresa a la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`) conservando su página y filtros aplicados.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo)
- **Disparada por:** Error transitorio o tiempo límite excedido al cargar el detalle del incidente o al solicitar un enlace de descarga.
- **Acciones Secuenciales:**
  1. Cancelar la petición pendiente de lectura o generación de enlace temporal.
  2. Restablecer los controles de la interfaz (desactivar indicadores de carga).
  3. Mostrar aviso controlado al usuario (`MSG-TIC-013` en fallo de adjunto o aviso de reintento en fallo de carga) manteniendo la sesión intacta.

---

## 7. Matriz de Estados y Transiciones de Negocio

No existen transiciones de estado en este flujo por tratarse de una consulta histórica **100% de Solo Lectura** (`RN-TIC-015`).

| Elemento Consultado | Naturaleza | Acciones Permitidas | Regla Aplicable |
| :--- | :--- | :--- | :--- |
| **Cabecera del Incidente Histórico** | Solo lectura inmutable | Visualización y descarga condicional de `Adjunto Solicitante` y `Adjunto Respuesta` | `RN-TIC-015`, `RN-TIC-016` |
| **Historial de Interacciones / Detalles** | Solo lectura inmutable | Visualización cronológica y descarga condicional de `Evidencia` por cada registro | `RN-TIC-015`, `RN-TIC-016` |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Inmutabilidad Histórica - `RN-TIC-015`):** Todos los campos se presentan deshabilitados / en solo lectura y no existen botones de guardado, edición ni eliminación.
- **Compuerta D2 (Visibilidad Condicional de Descarga - `RN-TIC-016`):** El botón **Descargar** se habilita exclusivamente cuando el incidente o el registro de detalle posee un archivo asociado.
- **Compuerta D3 (Disponibilidad del Archivo en Cloud):** Si el archivo existe registrado pero no está disponible temporalmente en almacenamiento cloud, se muestra `MSG-TIC-013` sin interrumpir la consulta de los demás datos.

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Origen o Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ingreso desde Bandeja Histórica** | Bandeja **Incident Board (Antiguo)** (`HU-TIC-014`) | Código de Observación seleccionado | Ficha detallada e historial de interacciones | `MSG-TIC-011` si no existe | Retornar a la bandeja |
| **Descarga de Adjunto Histórico** | Repositorio Documental Cloud (AWS S3) | Identificador del incidente o detalle y tipo de adjunto | Enlace temporal seguro de descarga | `MSG-TIC-013` | Mantener abierta la ficha para consultar otros datos o reintentar |

---

## 10. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Apertura en Solo Lectura` | Usuario hace clic en **Ver** en la bandeja histórica. | Se abre **Vista de Incident Board** con todos los campos en solo lectura y sin botones de edición o borrado. | Cumplimiento estricto de `RN-TIC-015`. |
| `TC-02: Visualización de Historial de Interacciones` | Incidente posee múltiples registros de detalle históricos. | Se listan cronológicamente todas las interacciones con fecha, usuario, observación y evidencia (si aplica). | Consistencia completa con el acervo histórico. |
| `TC-03: Descarga Condicional (Adjunto Existente vs Ausente)` | Incidente tiene `Adjunto Solicitante` pero no tiene `Adjunto Respuesta`. | Muestra botón **Descargar** únicamente en `Adjunto Solicitante` y muestra *"Sin archivo adjunto"* en `Adjunto Respuesta`. | Cumplimiento estricto de `RN-TIC-016`. |
| `TC-04: Archivo No Disponible en Cloud` | Usuario intenta descargar un archivo cuyo objeto no está disponible temporalmente. | Muestra `MSG-TIC-013` sin cerrar la ficha ni perder los datos visibles. | Manejo controlado de error. |
| `TC-05: Cierre y Retorno con Contexto` | Usuario pulsa **Cerrar** o **X**. | Regresa a la bandeja `HU-TIC-014` conservando filtros y página previa. | Continuidad de navegación. |

---

## 11. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si la vista de detalle se mantendrá como **ventana modal amplia** o pasará a ser un **panel lateral / página dedicada** para acomodar cómodamente la cabecera extendida y el historial de interacciones.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar el orden cronológico del historial de interacciones (más antiguo primero vs. más reciente primero).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si los adjuntos de imagen o PDF deben ofrecer **vista previa en pantalla** adicional al botón **Descargar**.

---

## 12. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-21 | 1.0.0 | Creación del flujo oficial E2E para la Vista Detallada de Incidente Histórico, Historial de Interacciones y Descarga Segura de Adjuntos en almacenamiento cloud (`RN-TIC-015`, `RN-TIC-016`) correspondiente a `HU-TIC-015`. | Workflow Architect (`pipeline-borradores`) |
