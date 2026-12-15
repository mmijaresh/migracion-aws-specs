# Flujo de Negocio: Bandeja Principal de Tickets, Filtros Multicriterio y Alcance de Visibilidad

> **Código de Flujo:** `FLUJO-TIC-SOP-BANDEJA`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-001` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-001`, `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-005`, `HU-TIC-006`, `HU-TIC-007`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-11-18  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación de extremo a extremo de la **Bandeja Principal de Tickets**, que actúa como el punto de entrada y consola de control centralizada para la gestión operativa de incidencias y requerimientos dentro del dominio **Ticketera**. Permite a los usuarios solicitantes, analistas de tickets y especialistas de soporte consultar, localizar, filtrar, ordenar y supervisar el ciclo de vida de los tickets registrados sobre los distintos paneles operativos del ecosistema.

Al ingresar a la bandeja, el sistema evalúa automáticamente el perfil de acceso y las **Reglas de Visibilidad de Tickets** asociadas al usuario autenticado, su rol o sus permisos asignados (`RN-TIC-010`), acotando el universo de registros visibles a aquellos creados por el propio solicitante o pertenecientes a los módulos y submódulos bajo su jurisdicción operativa. Sobre dicho universo autorizado, el flujo provee paginación, búsqueda rápida de texto, personalización de columnas visibles, copiado rápido al portapapeles de código y título, cálculo dinámico del **Tiempo Transcurrido desde Aprobación** (`RN-TIC-009`) y un panel desplegable con **8 criterios de filtrado combinables** que incluye la selección jerárquica en cascada estricta de *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo* (`RN-TIC-004`).

Finalmente, desde cada fila de la grilla o desde la cabecera de la consola, el flujo habilita los puntos de transferencia controlados hacia las operaciones transaccionales y colaborativas de las historias hermanas de la épica `HL-TIC-001` (creación y edición de tickets, vista detallada y muro de comentarios, triaje de aprobación/rechazo/asignación, ejecución técnica de soporte, apelaciones de rechazo o atención, baja lógica en estado solicitado y exportación de reportes).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Solicitante (Gestor Operativo / Gestor TDP)** | Humano (Operación) | Consulta el estado y tiempo transcurrido de sus tickets reportados, aplica filtros de búsqueda y accede al detalle o acciones permitidas según el estado del ticket. |
| **Analista de Tickets** | Humano (Triaje y Control) | Supervisa la bandeja global o jurisdiccional de tickets, filtra por naturaleza, estado, acuerdo de nivel de servicio (SLA) o rango de fechas, e inicia acciones de triaje, observación o cierre. |
| **Especialista de Soporte (Usuario Asignado)** | Humano (Resolución Técnica) | Filtra la bandeja activando la opción *Solo mis asignados* o por clasificación taxonómica para priorizar y gestionar los tickets derivados a su bandeja de atención. |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Aplica las reglas de visibilidad (`RN-TIC-010`), resuelve la cascada jerárquica de filtros (`RN-TIC-004`), calcula el tiempo transcurrido desde aprobación (`RN-TIC-009`) y retorna la grilla paginada. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Provee la sesión autenticada, roles activos y permisos del operador (`RN-GLO-002`) para determinar el alcance de visibilidad y las acciones habilitadas por fila. |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión activa y autenticada en la plataforma, con sus roles y permisos vigentes resueltos por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- Deben encontrarse registrados y vigentes los catálogos maestros de soporte: jerarquía de *Paneles*, *Módulos* y *Submódulos* (`HU-TIC-011`), *Políticas de SLA* y *Catálogo de Estados de Ticket* (`HU-TIC-012`), así como *Naturalezas (Tipos)* (`HU-TIC-013`).
- En caso de que el usuario esté sujeto a segmentación jurisdiccional, sus reglas deben estar registradas y activas en el configurador de *Reglas de Visibilidad de Tickets* (`HU-TIC-009`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador Principal:** Selección de la opción **Ticket** dentro del grupo de menú **Soporte** en el panel de navegación lateral, o redirección automática posterior al registro de un nuevo ticket.
- **Punto de Entrada Funcional:** Menú lateral de navegación $\rightarrow$ Sección **Soporte** $\rightarrow$ Opción **Ticket** (Bandeja Principal de Tickets).

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Acceso a Bandeja Principal de Tickets"])
    end_ok(["🔴 Fin: Consulta Completada / Derivación a Acción de Ciclo de Vida"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])
    end_abort(["🔴 Fin: Aborto de Consulta con Restablecimiento de Vista"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Solicitante / Analista / Especialista)"]
            start_node --> step_nav["Seleccionar opción Ticket en menú Soporte"]
            step_interact["Interactuar con grilla: búsqueda rápida, ordenamiento, columnas o copiar código/título"]
            dec_usar_filtros{"¿Desea aplicar o limpiar<br>filtros multicriterio?"}
            step_abrir_filtros["Desplegar panel de Filtros y seleccionar criterios (Cascada Panel-Módulo-Submódulo, Naturaleza, Estado, SLA, Usuarios, Solo mis asignados, Fechas)"]
            step_copiar["Clic en Código o Título del ticket para copiar al portapapeles"]
            dec_handoff{"¿Desea ejecutar acción<br>sobre un ticket o bandeja?"}
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Permisos)"]
            step_nav --> dec_auth{"¿Sesión activa y permiso<br>de acceso a Bandeja?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y redirigir a inicio"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Motor de Visibilidad, Filtros y Cálculo de Tiempos)"]
            dec_auth -- "Sí" --> dec_alcance{"¿Usuario restringido a<br>solo sus tickets creados?"}
            dec_alcance -- "Sí" --> step_filtro_propio["Acotar consulta a tickets creados por el usuario autenticado"]
            dec_alcance -- "No" --> step_eval_reglas["Evaluar Reglas de Visibilidad activas por usuario, rol y permiso (RN-TIC-010)"]
            step_filtro_propio --> step_eval_reglas
            step_eval_reglas --> step_resolver_submod["Resolver submódulos autorizados o alcance general de soporte"]
            step_resolver_submod --> step_ejecutar_consulta["Consultar tickets paginados ordenados por Id descendente"]
            step_ejecutar_consulta --> dec_timeout{"¿Respuesta dentro del<br>tiempo límite?"}
            dec_timeout -- "No (Fallo / Timeout)" --> step_abort["Ejecutar ABORT_CLEANUP: liberar consulta y notificar reintento"]
            step_abort --> end_abort
            dec_timeout -- "Sí" --> dec_tiene_datos{"¿Existen tickets que<br>cumplan los criterios?"}
            dec_tiene_datos -- "No" --> step_empty["Mostrar bandeja sin resultados (MSG-TIC-011)"]
            dec_tiene_datos -- "Sí" --> step_calc_tiempo["Calcular Tiempo Transcurrido desde Aprobación por fila (RN-TIC-009) y renderizar insignias de Estado"]
            step_calc_tiempo --> step_render["Presentar grilla paginada (13 columnas) y acciones habilitadas según estado y rol"]
            step_empty --> dec_usar_filtros
            step_render --> dec_usar_filtros
            dec_usar_filtros -- "Sí (Filtrar / Resetear)" --> step_abrir_filtros
            step_abrir_filtros --> step_cascada["Aplicar dependencia jerárquica Panel -> Módulo -> Submódulo (RN-TIC-004) y validar rango de fechas"]
            step_cascada --> step_ejecutar_consulta
            dec_usar_filtros -- "No" --> step_interact
            step_interact --> step_copiar
            step_copiar --> dec_handoff
            dec_handoff -- "Sí (Crear, Ver, Triaje, Atender, Apelar, Borrar, Exportar)" --> step_handoff["Transferir control al flujo o modal especializado (HU-TIC-002 a HU-TIC-007)"]
            dec_handoff -- "No (Finalizar consulta)" --> end_ok
            step_handoff --> end_ok
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Validación de Acceso y Determinación Automática del Alcance de Visibilidad (`RN-TIC-010`)
- **Actor Responsable:** Sistema Central / Módulo Transversal de Usuarios.
- **Acción Operativa:** Al acceder a la Bandeja Principal de Tickets, el sistema verifica la sesión activa (`RN-GLO-002`) y determina el filtro de seguridad de datos aplicable al usuario autenticado combinando: (a) si cuenta con la restricción de visualizar únicamente sus propios tickets creados, y (b) si existen Reglas de Visibilidad activas asociadas a su usuario, a cualquiera de sus roles o a sus permisos sobre módulos o submódulos específicos.
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** Se construye el predicado de alcance autorizado y se avanza al PASO 2.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Autorización)`: Usuario sin sesión válida o sin permiso de lectura de bandeja $\rightarrow$ Se bloquea el acceso y se redirige a la pantalla de inicio de sesión.
  - `FALLO(Regla sin Submódulos Activos)`: Usuario con regla de visibilidad cuyo módulo no posee submódulos activos ni tickets propios $\rightarrow$ Retorna bandeja vacía controlada con mensaje `MSG-TIC-011`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Indicador de carga inicial de la consola **Tickets > Listado**.
  - *Supervisor en Consola:* Transparencia total; cada operador solo visualiza su ámbito jurisdiccional asignado.
  - *Estado del Objeto de Negocio:* Sin mutación (operación 100% de lectura sobre los tickets).
  - *Auditoría y Logs:* Registro de acceso de sesión conforme a políticas de seguridad.

### PASO 2: Carga Paginada de la Grilla, Cálculo de Tiempo Transcurrido (`RN-TIC-009`) y Renderizado de 13 Columnas
- **Actor Responsable:** Sistema Central (Módulo Ticketera).
- **Acción Operativa:** El sistema recupera el listado paginado de tickets ordenados por defecto por identificador (`Id`) en orden descendente (10 registros por página por defecto), resuelve la clasificación taxonómica (*Panel*, *Módulo*, *Submódulo*), el color de la insignia de *Estado*, el conteo de *Adjuntos* y ejecuta el cálculo dinámico del *Tiempo Transcurrido* a partir de la bitácora de movimientos de estado del ticket (`RN-TIC-009`).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** Se renderiza la grilla con sus 13 columnas, controles de paginación, buscador rápido, selector de columnas y botones de acción contextuales por fila. Pasa a PASO 3.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Sin Resultados)`: Ningún ticket coincide con el alcance o criterio activo $\rightarrow$ Presenta estado vacío con mensaje `MSG-TIC-011`.
  - `FALLO(Timeout / Degradación)`: La consulta supera el umbral de espera $\rightarrow$ Reintento automático con retroceso exponencial; si persiste, invoca `ABORT_CLEANUP` y notifica al usuario para acotar sus filtros.
  - `FALLO(Ticket sin Movimiento de Aprobación ni Asignación)`: El ticket se encuentra aún en estado `SOLICITADO` o `CERRADO` sin haber pasado por `EN ATENCIÓN` ni `ASIGNADO` $\rightarrow$ La columna *Tiempo Transcurrido* se muestra vacía o sin cómputo activo, sin provocar error de cálculo.
- **Estados Observables:**
  - *Usuario en Pantalla:* Visualiza la tabla con las columnas `Id`, `Codigo`, `Naturaleza`, `Estado` (insignia con color dinámico), `Titulo`, `Fecha creación`, `Usuario creación`, `Usuario asignado`, `Panel`, `Modulo`, `Submodulo`, `Adjuntos` (ocultable por defecto) y `Tiempo Transcurrido`, junto con el contador *"Se muestran de X a Y de Z resultados"*.
  - *Supervisor en Consola:* Visualiza en tiempo real el tiempo transcurrido de cada ticket para control de acuerdos de nivel de servicio (SLA).
  - *Estado del Objeto de Negocio:* Tickets inalterados en sus respectivos estados (`SOLICITADO`, `EN ATENCIÓN`, `ASIGNADO`, `SOPORTE`, `REVISIÓN`, `OBSERVADO`, `ATENDIDO`, `CERRADO`, `ELIMINADO`).
  - *Auditoría y Logs:* Consulta ejecutada en modo lectura.

### PASO 3: Aplicación de Búsqueda Rápida y Panel de 8 Filtros Multicriterio con Cascada Estricta (`RN-TIC-004`)
- **Actor Responsable:** Usuario Operativo / Sistema Central.
- **Acción Operativa:** El usuario puede:
  1. Digitar texto libre en el buscador rápido (`Buscar`) para filtrar por `Codigo`, `Naturaleza`, `Titulo`, `Usuario creación`, `Panel`, `Modulo` o `Submodulo`.
  2. Abrir el panel desplegable **Filtros** (identificado con ícono de embudo y contador de filtros activos) y combinar hasta 8 criterios:
     - **Cascada taxonómica (`RN-TIC-004`):** `Panel` $\rightarrow$ `Modulo` $\rightarrow$ `Submodulo`. Al elegir un `Panel`, se limpian y recargan únicamente los `Módulos` activos de dicho panel; al elegir un `Modulo`, se limpian y recargan únicamente sus `Submódulos` activos.
     - **Clasificación y Nivel de Servicio:** `Naturaleza`, `Estado` y `Sla`.
     - **Responsables:** `Usuario Asignado`, `Usuario Creación` y casilla de verificación `Solo mis asignados` (que acota los tickets donde el usuario autenticado es el especialista asignado).
     - **Rango Temporal:** Fecha de creación `Desde` y `Hasta` (inicializado por defecto con la fecha actual del día).
  3. Presionar la opción **Resetear los filtros** para limpiar todos los criterios y restituir la vista base.
- **Tiempo Límite Estimado (Timeout):** 3 segundos por recarga reactiva de filtro.
- **Resultado en ÉXITO:** La grilla y el contador de resultados se actualizan dinámicamente mostrando el número de filtros activos en el indicador del botón de filtros.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Cambio de Panel o Módulo Padre)`: Si el usuario cambia el `Panel` teniendo previamente seleccionado un `Modulo` y `Submodulo`, el sistema limpia automáticamente las selecciones hijas para impedir combinaciones huérfanas o incongruentes (`RN-TIC-004`).
  - `FALLO(Rango de Fechas Sin Coincidencias o Invertido)`: Si la fecha `Desde` es posterior a la fecha `Hasta` o no existen registros en el intervalo $\rightarrow$ La grilla muestra el estado vacío informativo (`MSG-TIC-011`) permitiendo reajustar o resetear los filtros.
  - `FALLO(Concurrencia en Cambio de Estado)`: Si otro operador cambia el estado o asignación de un ticket mientras el usuario visualiza la página actual $\rightarrow$ Al aplicar un filtro, paginar o refrescar, la grilla sincroniza el estado más reciente desde el repositorio central.
- **Estados Observables:**
  - *Usuario en Pantalla:* Panel desplegable de filtros con selectores reactivos, insignia numérica de filtros aplicados sobre el ícono de embudo y actualización inmediata de las filas de la tabla.
  - *Supervisor en Consola:* Capacidad de segmentar cuellos de botella por panel, módulo, submódulo, política de SLA, estado o especialista asignado.
  - *Estado del Objeto de Negocio:* Sin mutación de datos.
  - *Auditoría y Logs:* Sin generación de movimientos de estado.

### PASO 4: Interacción con Utilidades de Grilla y Transferencia (Handoff) a Acciones del Ciclo de Vida
- **Actor Responsable:** Usuario Operativo.
- **Acción Operativa:** Sobre los resultados en pantalla, el usuario puede:
  - Hacer clic sobre el valor de la columna `Codigo` o `Titulo` para copiarlo instantáneamente al portapapeles (mostrando el aviso flotante *"Codigo copiado"* o *"Titulo copiado"*).
  - Mostrar u ocultar columnas opcionales (como `Adjuntos`) mediante el selector de columnas de la barra superior.
  - Ordenar ascendente o descendentemente por las columnas `Id`, `Codigo` o `Fecha creación`.
  - Disparar acciones de cabecera (`Crear Ticket`, `Exportar Tickets`), acciones masivas (casillas de selección para `Aprobar` o `Exportar` en tickets `SOLICITADO`), iconos de acción rápida en la fila o el menú desplegable `+Acciones` (`Editar`, `Ver`, `Borrar`, `Ver Movimientos`, `Ver Comentarios`), cuya visibilidad se evalúa fila por fila según el estado del ticket y los permisos del operador.
- **Resultado en ÉXITO:** El sistema copia el dato solicitado o transfiere el control al formulario/modal correspondiente de las historias `HU-TIC-002` a `HU-TIC-008`.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo)
- **Disparada por:** Exceso de tiempo límite (timeout) en la consulta paginada, caída transitoria de conectividad o error al resolver catálogos dependientes del panel de filtros.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Cancelar la petición de consulta en curso y liberar los cursores o recursos de lectura en memoria.
  2. Restablecer el estado de los controles de filtrado en la interfaz (desactivar indicadores de bloqueo o carga infinita) conservando la última vista estable o permitiendo ejecutar **Resetear los filtros**.
  3. Presentar notificación de alerta controlada indicando al usuario que reintente la consulta o acote el rango de fechas.
- **Estado Observable Final:** La pantalla permanece operativa y desbloqueada, sin pérdida de sesión ni corrupción del estado de los filtros del usuario.

---

## 7. Matriz de Estados y Transiciones de Negocio

En la **Bandeja Principal de Tickets (`HU-TIC-001`)**, los 9 estados del ciclo de vida del ticket se visualizan mediante insignias de color configurables (`HU-TIC-012`) y determinan qué acciones contextuales se habilitan en cada fila para su transferencia hacia las historias transaccionales:

| Entidad Principal | Estado Observable en Bandeja | Significado Operativo en la Grilla | Acciones Habilitadas en la Fila (según permiso RBAC) | Historia Destino del Handoff |
| :--- | :--- | :--- | :--- | :--- |
| **Ticket** | `SOLICITADO` | Ticket recién creado o reabierto por apelación, pendiente de evaluación en triaje. | Selección masiva (`Aprobar`), `Aprobar Ticket`, `Rechazar Ticket`, `Editar`, `Ver`, `Borrar`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-007`, `HU-TIC-008` |
| **Ticket** | `EN ATENCIÓN` | Ticket aprobado en triaje, pendiente de asignación a un especialista de soporte. Inicia cómputo de *Tiempo Transcurrido*. | `Asignar Ticket`, `Cerrar Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-004`, `HU-TIC-005`, `HU-TIC-008` |
| **Ticket** | `ASIGNADO` | Ticket derivado a un especialista de soporte responsable. Inicia cómputo de *Tiempo Transcurrido* si fue asignado directamente al crearse. | `Atender Ticket`, `Cerrar Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-005`, `HU-TIC-008` |
| **Ticket** | `SOPORTE` | Ticket en ejecución técnica activa con *Tiempo estimado de atención* registrado. | `Terminar Atención Ticket`, `Cerrar Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-005`, `HU-TIC-008` |
| **Ticket** | `REVISIÓN` | Atención técnica concluida con *Tiempo dedicado* registrado, pendiente de validación de calidad. | `Observar Ticket`, `Cerrar Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-005`, `HU-TIC-008` |
| **Ticket** | `OBSERVADO` | Atención técnica devuelta por control de calidad para corrección por soporte. | `Terminar Atención Ticket`, `Cerrar Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-005`, `HU-TIC-008` |
| **Ticket** | `ATENDIDO` | Ticket resuelto satisfactoriamente. Detiene el reloj de *Tiempo Transcurrido* en su último movimiento y bloquea la opción `Editar`. | `Apelar atención del Ticket`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-003`, `HU-TIC-006`, `HU-TIC-008` |
| **Ticket** | `CERRADO` | Ticket rechazado o desestimado en la etapa de triaje. | `Apelar rechazo del Ticket`, `Editar`, `Ver`, `Ver Movimientos`, `Ver Comentarios`. | `HU-TIC-002`, `HU-TIC-003`, `HU-TIC-006`, `HU-TIC-008` |
| **Ticket** | `ELIMINADO` | Ticket dado de baja lógica desde el estado `SOLICITADO`. | Visible solo para fines de trazabilidad/auditoría cuando se incluyen registros dados de baja, sin acciones de mutación ni cierre. | `HU-TIC-003`, `HU-TIC-007`, `HU-TIC-008` |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Evaluación de Alcance de Visibilidad - `RN-TIC-010`):**
  - **Condición A (Restricción por Creador):** Si el usuario posee la restricción de visualizar solo sus tickets creados $\rightarrow$ Se filtra la bandeja por el usuario creador autenticado.
  - **Condición B (Reglas de Visibilidad Jerárquicas):** Si existen reglas activas en el configurador de visibilidad que coincidan con el usuario, sus roles o sus permisos $\rightarrow$ Se resuelve el conjunto de submódulos permitidos (incluyendo todos los submódulos hijos de los módulos autorizados) y se aplica a la consulta (combinado en disyunción inclusiva si también aplica la Condición A).
  - **Condición C (Visibilidad General de Soporte):** Si el usuario no tiene restricción de creador ni reglas de visibilidad acotadas $\rightarrow$ Visualiza el listado general de tickets de acuerdo con su rol operativo.
- **Compuerta D2 (Cascada Taxonómica en Panel de Filtros - `RN-TIC-004`):**
  - **Condición Positiva:** Al seleccionar un `Panel`, el selector `Modulo` carga exclusivamente los módulos activos asociados a dicho panel ordenados por secuencia; al seleccionar un `Modulo`, el selector `Submodulo` carga exclusivamente los submódulos activos asociados.
  - **Condición de Limpieza:** Si se desmarca o cambia el `Panel`, los selectores `Modulo` y `Submodulo` se reinician a `Todos`; si se cambia el `Modulo`, el selector `Submodulo` se reinicia a `Todos`.
- **Compuerta D3 (Cálculo de Tiempo Transcurrido desde Aprobación - `RN-TIC-009`):**
  - **Hito de Inicio:** Toma la fecha y hora del movimiento en que el ticket ingresó a `EN ATENCIÓN`; si no existe dicho movimiento pero el ticket tiene movimiento en `ASIGNADO`, toma la fecha y hora de `ASIGNADO`. Si no posee ninguno de los dos, no aplica cálculo.
  - **Hito de Corte:** Si el ticket posee un movimiento en estado `ATENDIDO`, calcula la diferencia hasta la fecha y hora del último movimiento registrado del ticket; en caso contrario, calcula la diferencia dinámica hasta la fecha y hora actual del sistema.
- **Compuerta D4 (Habilitación de Casilla de Selección Masiva - `RN-TIC-005` / `RN-TIC-008`):**
  - **Condición Positiva:** La casilla de selección para aprobación por lote en la grilla evalúa que el ticket se encuentre estrictamente en estado `SOLICITADO` (`MSG-TIC-008`).

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Validación de Identidad y Permisos** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión activa del usuario autenticado | Identificador de usuario, lista de roles y permisos activos | Bloqueo de acceso por sesión inválida | Redirección controlada a autenticación corporativa |
| **Resolución de Reglas de Visibilidad** | Módulo de Reglas de Visibilidad (`HU-TIC-009`) | Identificador de usuario, roles y permisos | Lista de identificadores de submódulos autorizados | `MSG-TIC-011` (Sin coincidencias si no hay alcance) | Presentar bandeja vacía sin caída del sistema |
| **Navegación a Creación / Edición** | Flujo de Registro y Edición (`HU-TIC-002`) | Acción `Crear Ticket` o identificador del ticket a `Editar` (si estado $\neq$ `ATENDIDO`) | Apertura de formulario de alta o edición con catálogos activos | `MSG-TIC-006` (Si el ticket ya pasó a `ATENDIDO`) | Ocultar/bloquear edición en estado `ATENDIDO` y refrescar fila |
| **Apertura de Vista Detallada y Comentarios** | Flujo de Ficha Detallada y Chat (`HU-TIC-003`) | Identificador del ticket seleccionado en `Ver` o `Ver Comentarios` | Modal de vista rápida o pantalla detallada y muro de comentarios | Acceso restringido si el ticket no pertenece al alcance (`RN-TIC-010`) | Bloquear acceso directo a tickets fuera de jurisdicción |
| **Disparo de Acciones de Ciclo de Vida** | Flujos de Triaje, Atención, Apelación, Baja y Exportación (`HU-TIC-004` a `HU-TIC-008`) | Identificador del ticket (o lote seleccionado) y acción elegida | Apertura del modal transaccional o generación asíncrona de reporte | `MSG-TIC-006` / `MSG-TIC-008` | Refrescar estado actual del ticket en la grilla |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

Dado que la Bandeja Principal de Tickets (`HU-TIC-001`) es un flujo de consulta, filtrado y orquestación de lectura, no genera registros transaccionales persistentes a medio construir; sin embargo, gestiona los siguientes recursos de sesión e interfaz en caso de aborto:

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Petición de consulta paginada en curso | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Cancelación de petición activa y liberación de memoria de consulta |
| Estado de bloqueo visual (indicador de carga de tabla) | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Restitución inmediata de la interactividad de la grilla y del panel de filtros |
| Combinación de filtros dependientes inconsistente | Paso 3 | Compuerta `RN-TIC-004` / Botón `Resetear los filtros` | Limpieza en cascada de `Modulo` y `Submodulo` o restablecimiento total de los 8 filtros |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Carga Inicial y Ordenamiento por Defecto` | Usuario autenticado accede a **Soporte > Ticket**. | El sistema carga la bandeja paginada (10 registros por página) ordenada por `Id` descendente, mostrando las columnas oficiales y el contador total. | Grilla visible con insignias de estado coloreadas y paginación funcional. |
| `TC-02: Alcance de Visibilidad por Creador y Reglas (RN-TIC-010)` | Usuario con restricción de solo propios o con Reglas de Visibilidad por Módulo/Submódulo ingresa a la bandeja. | La consulta filtra automáticamente los registros mostrando únicamente los tickets creados por el usuario o pertenecientes a los submódulos autorizados. | Ningún ticket fuera de la jurisdicción del usuario aparece en la grilla. |
| `TC-03: Cascada Estricta en Filtros Panel -> Módulo -> Submódulo (RN-TIC-004)` | Usuario abre **Filtros**, selecciona un `Panel` (ej. `+DESPLIEGUE`), luego un `Modulo` y posteriormente cambia el `Panel`. | Al elegir el `Panel`, solo se listan sus módulos activos; al cambiar el `Panel`, los selectores `Modulo` y `Submodulo` se limpian automáticamente. | Cero combinaciones huérfanas entre Panel, Módulo y Submódulo. |
| `TC-04: Combinación de los 8 Filtros y Resetear` | Usuario filtra por `Naturaleza`, `Estado`, `Sla`, `Usuario Asignado`, `Usuario Creación`, marca `Solo mis asignados` y define rango `Desde` / `Hasta`; luego pulsa `Resetear los filtros`. | La grilla acota los resultados según la intersección de criterios, actualiza el contador del ícono de filtro y, al resetear, restituye la consulta base. | Resultados exactos según filtros y limpieza completa al resetear. |
| `TC-05: Cálculo de Tiempo Transcurrido desde Aprobación (RN-TIC-009)` | Visualización de tickets en estado `SOLICITADO`, `EN ATENCIÓN`/`ASIGNADO` (en curso) y `ATENDIDO` (finalizado). | En `SOLICITADO` no registra tiempo; en tickets en curso calcula desde el movimiento `EN ATENCIÓN` (o `ASIGNADO`) hasta el momento actual; en `ATENDIDO` detiene el cálculo en la fecha de su último movimiento. | Valores de columna `Tiempo Transcurrido` consistentes con el historial de movimientos. |
| `TC-06: Búsqueda Rápida, Copiado al Portapapeles y Columnas Ocultables` | Usuario busca por código o título en `Buscar`, hace clic en el `Codigo` o `Titulo` de una fila y activa la columna `Adjuntos`. | La tabla filtra por coincidencia textual, muestra el aviso *"Codigo copiado"* / *"Titulo copiado"* al hacer clic y despliega la columna `Adjuntos` con el conteo de archivos. | Copiado efectivo en portapapeles y visualización dinámica de la columna `Adjuntos`. |
| `TC-07: Consulta Sin Coincidencias (Empty State)` | Usuario aplica una combinación de filtros o texto de búsqueda que no arroja ningún ticket. | El sistema presenta la estructura de la tabla sin filas e informa con el mensaje `MSG-TIC-011`, manteniendo disponible el panel de filtros para reajustar. | Visualización limpia sin errores y opción `Resetear los filtros` operativa. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | El cálculo de `Tiempo Transcurrido` (`RN-TIC-009`) debe optimizarse en la consulta paginada del nuevo sistema para evitar calcular fila por fila en memoria sobre miles de movimientos. | Verificado en el análisis forense del sistema origen y catálogo de reglas (`RN-TIC-009`). | Degradación en tiempos de respuesta al paginar o exportar volúmenes altos de tickets si no se pre-calculan las estampas de inicio y último movimiento. |
| S-2 | El filtro de fecha `Hasta` se pre-carga por defecto con la fecha del día actual al abrir el panel de filtros, pero no excluye tickets si el usuario limpia el campo. | Verificado en captura real del panel de filtros (`Hasta: 17/11/2026`). | Si un reloj desincronizado del cliente envía una fecha futura o pasada errónea, podría ocultar tickets recién creados en otra zona horaria si no se usa la zona horaria oficial (`America/Lima`). |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar con el equipo funcional si en el nuevo sistema los tickets dados de baja lógica (estado `ELIMINADO`) deben permanecer visibles por defecto en la bandeja principal para todos los roles (como ocurría en el sistema origen al consultar registros con baja lógica incluida) o si deben excluirse por defecto y mostrarse únicamente cuando se seleccione explícitamente el estado `ELIMINADO` en el filtro `Estado`.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si los selectores de `Usuario Asignado` y `Usuario Creación` dentro del panel de filtros deben listar la totalidad de usuarios registrados o acotarse únicamente a usuarios activos con rol de especialista asignable y usuarios dentro del alcance de visibilidad respectivamente.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | 1.0.0 | Creación y modelado E2E del flujo oficial de Bandeja Principal de Tickets, 8 filtros multicriterio, cálculo de tiempo transcurrido (`RN-TIC-009`) y reglas de visibilidad (`RN-TIC-010`) para `HU-TIC-001`. | Workflow Architect (`pipeline-borradores`) |
