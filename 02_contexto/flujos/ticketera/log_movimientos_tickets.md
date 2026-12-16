# Flujo de Negocio: Consulta y Exportación del Log de Movimientos de Tickets y Línea de Tiempo por Ticket

> **Código de Flujo:** `FLUJO-TIC-SOP-MOVIMIENTOS`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-002` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-008`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la consulta de trazabilidad funcional e inmutable de las transiciones de estado experimentadas por los tickets dentro del dominio **Ticketera**. Cubre dos vistas complementarias orientadas a la auditoría de negocio y seguimiento operativo (`HU-TIC-008`):

1. **Bandeja Global de Log de Movimientos:** Consola centralizada que expone el historial completo de cambios de estado de los tickets (`Ticket`, `Usuario`, `Estado`, `Fecha` y columna configurable `Fecha Ult. Actualización`), ordenada cronológicamente de forma descendente, con filtros de selección múltiple por `Ticket`, `Estado` y `Usuario`, paginación configurable y exportación masiva a Excel/CSV (total filtrada o por filas seleccionadas).
2. **Línea de Tiempo de Movimientos por Ticket Individual:** Vista dedicada accesible desde la acción *Ver Movimientos* de la Bandeja Principal de Tickets (`HU-TIC-001`), que presenta en orden cronológico descendente cada hito de transición del ticket seleccionado en tarjetas colapsables con el estado alcanzado, la fecha y hora exacta y el usuario ejecutor.

En concordancia con la regla de negocio **`RN-TIC-011`**, el registro de movimientos es generado de forma automática y atómica cada vez que se crea un ticket o cambia su estado operativo (`HL-TIC-001`). En la arquitectura objetivo (**TO-BE**), tanto la bandeja global como la línea de tiempo individual operan bajo **inmutabilidad absoluta (100% Solo Lectura)**, suprimiendo cualquier capacidad de creación, edición o eliminación manual heredada del sistema origen.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Analista de Tickets / Supervisor de Soporte** | Humano (Control y Auditoría) | Consulta la bandeja global de movimientos, aplica filtros múltiples por ticket, estado o usuario, inspecciona la línea de tiempo individual y exporta reportes de trazabilidad. |
| **Usuario Operativo (Solicitante / Especialista)** | Humano (Operación) | Consulta la línea de tiempo de movimientos de un ticket específico desde la Bandeja Principal de Tickets (`HU-TIC-001`) dentro de su alcance autorizado. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada, los roles activos y los permisos de acceso a la bandeja de movimientos o a la vista individual del ticket (`RN-GLO-002`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Garantiza la inmutabilidad del registro (`RN-TIC-011`), evalúa el alcance de visibilidad cuando corresponda (`RN-TIC-010`), aplica filtros múltiples y genera el archivo exportable (`MSG-TIC-009`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión activa y autenticada en la plataforma, con permisos vigentes resueltos por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- Deben existir tickets registrados y transiciones de estado almacenadas automáticamente en el Log de Movimientos por las operaciones de ciclo de vida (`HU-TIC-001` a `HU-TIC-007`).
- Para consultar la línea de tiempo individual de un ticket, el usuario debe tener visibilidad autorizada sobre dicho ticket en la Bandeja Principal (`HU-TIC-001`, `RN-TIC-010`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Bandeja Global):** Selección de la opción **Log Movimientos** dentro del grupo de menú **Soporte** en el panel de navegación lateral.
- **Disparador 2 (Línea de Tiempo Individual):** Selección de la acción **Ver Movimientos** sobre una fila específica en la Bandeja Principal de Tickets (`HU-TIC-001`).

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Solicitud de Consulta de Movimientos"])
    end_ok(["🔴 Fin: Consulta o Exportación Completada"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])
    end_empty(["🔴 Fin: Vista Sin Resultados con Opción de Limpieza"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Analista / Supervisor / Usuario Operativo"]
            start_node --> dec_origen{"¿Desde dónde accede<br>a los movimientos?"}
            dec_origen -- "Menú Soporte > Log Movimientos" --> step_open_global["Solicitar apertura de Bandeja Global de Log Movimientos"]
            dec_origen -- "Bandeja Principal > Ver Movimientos" --> step_open_ticket["Solicitar Línea de Tiempo de Movimientos del ticket"]

            step_interact_global["Revisar grilla paginada, personalizar columnas o seleccionar filas"]
            dec_filtro{"¿Desea filtrar por<br>Ticket, Estado o Usuario?"}
            step_aplicar_filtro["Seleccionar criterios múltiples en panel de Filtros o Resetear"]
            dec_exportar{"¿Desea exportar los<br>movimientos a archivo?"}
            step_export_trigger["Clic en Exportar Log Movimientos (total filtrado o selección)"]
            step_ver_timeline["Revisar tarjetas colapsables de la Línea de Tiempo del ticket"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Permisos)"]
            step_open_global --> dec_auth_global{"¿Sesión activa y permiso<br>para Log Movimientos?"}
            step_open_ticket --> dec_auth_ticket{"¿Sesión activa y acceso<br>autorizado al ticket?"}
            dec_auth_global -- "No" --> err_auth["Mostrar bloqueo de autorización y denegar acceso"]
            dec_auth_ticket -- "No" --> err_auth
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Módulo Ticketera - Solo Lectura)"]
            dec_auth_global -- "Sí" --> step_load_global["Cargar movimientos ordenados por Fecha descendente en modo Solo Lectura (RN-TIC-011)"]
            step_load_global --> step_interact_global
            step_interact_global --> dec_filtro
            dec_filtro -- "Sí" --> step_aplicar_filtro
            step_aplicar_filtro --> dec_resultados{"¿Existen registros que<br>coincidan con el filtro?"}
            dec_resultados -- "No" --> step_empty["Mostrar grilla vacía con mensaje MSG-TIC-011 y botón Resetear"]
            step_empty --> end_empty
            dec_resultados -- "Sí" --> step_interact_global
            dec_filtro -- "No" --> dec_exportar

            dec_exportar -- "No" --> end_ok
            dec_exportar -- "Sí" --> step_export_trigger
            step_export_trigger --> step_gen_export["Generar archivo Excel/CSV con movimientos y notificar descarga (MSG-TIC-009)"]
            step_gen_export --> end_ok

            dec_auth_ticket -- "Sí" --> step_eval_vis{"¿Ticket dentro del alcance<br>de visibilidad (RN-TIC-010)?"}
            step_eval_vis -- "No" --> err_auth
            step_eval_vis -- "Sí" --> step_load_timeline["Cargar historial del ticket ordenado del movimiento más reciente al más antiguo"]
            step_load_timeline --> step_ver_timeline
            step_ver_timeline --> end_ok
        end
    end
```

---

## 6. Paso a Paso Operativo del Proceso

1. **Acceso al Módulo:** El usuario ingresa desde el menú lateral **Soporte $\rightarrow$ Log Movimientos** (consulta global) o desde la acción **Ver Movimientos** de una fila en la Bandeja Principal de Tickets (`HU-TIC-001`).
2. **Validación de Seguridad y Alcance:** El Módulo Transversal de Usuarios verifica la sesión y permisos (`RN-GLO-002`). En la vista individual, el Sistema Central valida además que el ticket pertenezca al alcance de visibilidad del usuario (`RN-TIC-010`). Si no cumple, bloquea el acceso.
3. **Carga en Modo Solo Lectura (`RN-TIC-011`):**
   - **En Bandeja Global:** El sistema presenta la tabla paginada (10, 25, 50 o todos por página) ordenada por `Fecha` descendente, mostrando `Ticket`, `Usuario`, `Estado`, `Fecha` y la columna ocultable `Fecha Ult. Actualización`. No se muestran botones de creación, edición ni eliminación manual.
   - **En Línea de Tiempo Individual:** El sistema despliega las tarjetas colapsables con cada transición del ticket en orden cronológico descendente (Estado, Fecha y hora, Usuario ejecutor).
4. **Filtrado Multicriterio (Bandeja Global):** El operador puede desplegar el panel de filtros y combinar selecciones múltiples de `Ticket`, `Estado` y `Usuario`, visualizando el contador de filtros activos o limpiando criterios mediante `Resetear los filtros`. Si no hay coincidencias, se informa con `MSG-TIC-011`.
5. **Exportación de Trazabilidad:** Desde la cabecera de la tabla o mediante selección de filas con casillas de verificación, el usuario ejecuta **Exportar Log Movimientos** para generar un archivo Excel/CSV con los registros filtrados o seleccionados, recibiendo confirmación en notificaciones (`MSG-TIC-009`).

---

## 7. Matriz de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Inmutabilidad del Log - `RN-TIC-011`):**
  - El sistema garantiza que ninguna pantalla ni operación permita crear, editar o eliminar manualmente registros del Log de Movimientos. Toda inserción ocurre exclusivamente de forma automática cuando un ticket se crea o cambia de estado (`HL-TIC-001`).
- **Compuerta D2 (Validación de Alcance en Vista Individual - `RN-TIC-010`):**
  - Si un usuario con restricción de visibilidad intenta consultar la línea de tiempo de un ticket ajeno o fuera de sus submódulos autorizados, el sistema deniega el acceso.
- **Compuerta D3 (Alcance de Exportación):**
  - Si el usuario seleccionó filas específicas mediante las casillas de verificación, la exportación incluye únicamente dichas filas; si no hay selección activa, exporta el universo completo que coincide con los filtros vigentes en la bandeja.

---

## 8. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Validación de Identidad y Permisos** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión activa del usuario autenticado | Identificador de usuario, roles y permisos vigentes | Bloqueo de acceso por sesión o permiso inválido | Redirección controlada o mensaje de autorización |
| **Origen de Eventos de Movimiento** | Flujos de Ciclo de Vida (`HU-TIC-002`, `004`, `005`, `006`, `007`) | Código de ticket, nuevo estado alcanzado, usuario ejecutor y estampa temporal | Registro automático e inmutable en Log de Movimientos | Fallo atómico de transición si no se registra el movimiento | Reversión transaccional del cambio de estado |
| **Handoff desde Bandeja Principal** | Bandeja Principal de Tickets (`HU-TIC-001`) | Código del ticket seleccionado en la acción `Ver Movimientos` | Despliegue de la Línea de Tiempo cronológica descendente | Acceso denegado si el ticket está fuera de alcance | Retorno a la Bandeja Principal de Tickets |

---

## 9. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Consulta Global en Modo Solo Lectura` | Usuario autorizado ingresa a **Soporte > Log Movimientos**. | Carga la grilla ordenada por `Fecha` descendente con columnas `Ticket`, `Usuario`, `Estado`, `Fecha` y opción de mostrar `Fecha Ult. Actualización`, sin botones de crear/editar/borrar. | Inmutabilidad visual y funcional verificada (`RN-TIC-011`). |
| `TC-02: Filtrado Múltiple en Bandeja Global` | Usuario selecciona uno o varios valores en `Ticket`, `Estado` y `Usuario`. | La grilla filtra por intersección de los criterios, actualiza el contador de filtros activos y permite limpiar con `Resetear los filtros`. | Resultados exactos y contador sincronizado. |
| `TC-03: Consulta Sin Coincidencias` | Usuario aplica filtros sin registros coincidentes. | Muestra tabla vacía con `MSG-TIC-011` y mantiene activo `Resetear los filtros`. | Estado vacío limpio y recuperable. |
| `TC-04: Exportación Masiva y por Selección` | Usuario ejecuta `Exportar Log Movimientos` (con filas marcadas o sin selección). | Genera archivo Excel/CSV con los registros correspondientes y notifica al usuario (`MSG-TIC-009`). | Archivo descargable con datos íntegros. |
| `TC-05: Línea de Tiempo por Ticket Individual` | Usuario ejecuta `Ver Movimientos` desde la bandeja de tickets sobre un ticket autorizado. | Abre la vista `Movimientos de ticket` con tarjetas colapsables ordenadas del movimiento más reciente al más antiguo. | Secuencia cronológica exacta sin controles de edición. |

---

## 10. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-16 | 1.0.0 | Creación del flujo oficial de Consulta y Exportación del Log de Movimientos y Línea de Tiempo por Ticket (`HU-TIC-008`), corrigiendo el defecto legacy de creación manual mediante inmutabilidad estricta (`RN-TIC-011`). | Workflow Architect (`pipeline-borradores`) |
