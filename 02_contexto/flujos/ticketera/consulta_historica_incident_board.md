# Flujo de Negocio: Bandeja de Consulta Histórica de Incident Board Antiguo (Obra 2.0)

> **Código de Flujo:** `FLUJO-TIC-SOP-HIST-INCIDENT-BOARD`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-005` (según `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-014`, `HU-TIC-015`, `HU-TIC-016`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-21  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación de extremo a extremo de la **Bandeja de Consulta Histórica de Incident Board Antiguo (Obra 2.0)** dentro del dominio **Ticketera**. Su objetivo principal es preservar y exponer en modalidad **100% de Solo Lectura** la totalidad del acervo histórico del anterior tablero de soporte e incidentes de Obra 2.0 (`8,245` incidentes históricos y `19,485` registros de detalle de atención asociados), permitiendo a los analistas de tickets y gestores operativos consultar antecedentes, auditar tiempos de ciclo de vida y localizar observaciones por código, Itemplan o Itemplan Madre.

A diferencia de la bandeja operativa activa (`FLUJO-TIC-SOP-BANDEJA`), este flujo garantiza la **inmutabilidad histórica estricta** (`RN-TIC-015`): no habilita creación, edición, asignación, cambio de estado ni eliminación de registros. Sobre el universo histórico, el operador cuenta con paginación, ordenamiento en columnas principales, búsqueda rápida por texto, un panel desplegable de **6 filtros multicriterio combinables** (`Módulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación` y `Coder Asignado` / `Gestor Asignado`), y dos puntos de transferencia controlados hacia las historias hermanas de la épica `HL-TIC-005`: la **vista detallada del incidente con su historial de interacciones y descarga de sustentos** (`HU-TIC-015`) y la **exportación masiva del reporte detallado** (`HU-TIC-016`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Analista de Tickets** | Humano (Consulta y Auditoría) | Consulta incidentes históricos de Obra 2.0, aplica filtros multicriterio para rastrear antecedentes por Itemplan, módulo o responsable, accede a la ficha detallada y descarga el reporte tabular. |
| **Gestor Operativo** | Humano (Operación y Seguimiento) | Verifica el historial de observaciones previas asociadas a un Itemplan o Itemplan Madre, revisa fechas de atención y cierre, y consulta evidencias históricas en modo solo lectura. |
| **Sistema Central (Módulo Histórico de Ticketera)** | Sistema Automatizado | Garantiza la consulta inmutable en solo lectura (`RN-TIC-015`), aplica búsqueda rápida y los 6 filtros multicriterio, y presenta la grilla paginada de 17 columnas sin exponer acciones de mutación. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada activa y los permisos de acceso al módulo de consulta histórica (`HU-USR-001`, `RN-GLO-002`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión autenticada activa y permisos vigentes de consulta sobre el módulo histórico de Ticketera, gestionados por el módulo transversal de usuarios (`HU-USR-001`, `RN-GLO-002`).
- El acervo histórico de incidentes, interacciones de detalle y catálogos asociados de Obra 2.0 debe encontrarse disponible en el repositorio histórico de solo lectura.

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador Principal:** Selección de la opción **Incident Board (Antiguo)** dentro del grupo de menú **Soporte** en el panel de navegación lateral.
- **Punto de Entrada Funcional:** Menú lateral de navegación $\rightarrow$ Sección **Soporte** $\rightarrow$ Opción **Incident Board (Antiguo)**.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Acceso a Incident Board Antiguo"])
    end_ok(["🔴 Fin: Consulta Completada / Derivación a Detalle o Exportación"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])
    end_abort(["🔴 Fin: Aborto de Consulta con Restablecimiento de Vista"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Analista de Tickets / Gestor Operativo)"]
            start_node --> step_nav["Seleccionar opción Incident Board Antiguo en menú Soporte"]
            step_interact["Interactuar con grilla: ordenamiento, búsqueda rápida o desplazamiento horizontal (17 columnas)"]
            dec_usar_filtros{"¿Desea aplicar o limpiar<br>filtros multicriterio?"}
            step_abrir_filtros["Desplegar panel Filtros: Módulo, Panel, Estado, Estado Issue, Tipo Observación y Coder Asignado"]
            dec_handoff{"¿Desea ver detalle o<br>exportar reporte?"}
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Permisos)"]
            step_nav --> dec_auth{"¿Sesión activa y permiso<br>de consulta histórica?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y redirigir a inicio"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Repositorio Histórico de Solo Lectura)"]
            dec_auth -- "Sí" --> step_enforce_ro["Aplicar política de inmutabilidad histórica (100% Solo Lectura - RN-TIC-015)"]
            step_enforce_ro --> step_ejecutar_consulta["Consultar incidentes históricos paginados ordenados por Código Observación descendente"]
            step_ejecutar_consulta --> dec_timeout{"¿Respuesta dentro del<br>tiempo límite?"}
            dec_timeout -- "No (Fallo / Timeout)" --> step_abort["Ejecutar ABORT_CLEANUP: liberar consulta y notificar reintento"]
            step_abort --> end_abort
            dec_timeout -- "Sí" --> dec_tiene_datos{"¿Existen incidentes que<br>cumplan los criterios?"}
            dec_tiene_datos -- "No" --> step_empty["Mostrar bandeja sin resultados (MSG-TIC-011)"]
            dec_tiene_datos -- "Sí" --> step_render["Presentar grilla paginada (17 columnas), acción Ver por fila y botón Descargar detalle"]
            step_empty --> dec_usar_filtros
            step_render --> dec_usar_filtros
            dec_usar_filtros -- "Sí (Filtrar / Resetear)" --> step_abrir_filtros
            step_abrir_filtros --> step_aplicar_filtros["Aplicar intersección de los 6 filtros o ejecutar Resetear los filtros"]
            step_aplicar_filtros --> step_ejecutar_consulta
            dec_usar_filtros -- "No" --> step_interact
            step_interact --> dec_handoff
            dec_handoff -- "Sí (Ver ficha de incidente)" --> step_to_detail["Transferir control a Vista Detallada de Incidente Histórico (HU-TIC-015)"]
            dec_handoff -- "Sí (Descargar detalle)" --> step_to_export["Transferir control a Exportación de Reporte Histórico (HU-TIC-016)"]
            dec_handoff -- "No (Finalizar consulta)" --> end_ok
            step_to_detail --> end_ok
            step_to_export --> end_ok
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Validación de Acceso y Aplicación de Inmutabilidad Histórica (`RN-TIC-015`)
- **Actor Responsable:** Módulo Transversal de Usuarios / Sistema Central.
- **Acción Operativa:** Al acceder a **Incident Board (Antiguo)**, el sistema valida la sesión autenticada (`RN-GLO-002`) y habilita la pantalla en modalidad estrictamente de solo lectura (`RN-TIC-015`), asegurando que no existan botones, menús ni acciones de creación, edición, selección masiva ni eliminación.
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** Se autoriza el ingreso en modo solo lectura y avanza al PASO 2.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Autorización)`: Usuario sin sesión válida o sin permiso de consulta histórica $\rightarrow$ Se bloquea el ingreso y se redirige al inicio de sesión.
  - `FALLO(Intento de Mutación)`: Cualquier intento no autorizado de crear, editar o eliminar registros históricos $\rightarrow$ Bloqueado con mensaje `MSG-TIC-012`.
- **Estados Observables:**
  - *Usuario en Pantalla:* Encabezado **Incident Boards > Listado** sin controles de creación ni edición.
  - *Estado del Objeto de Negocio:* Sin mutación posible (repositorio histórico inmutable).

### PASO 2: Carga Paginada de la Grilla Histórica (17 Columnas)
- **Actor Responsable:** Sistema Central (Módulo Histórico de Ticketera).
- **Acción Operativa:** El sistema recupera el listado paginado de los `8,245` incidentes históricos de Obra 2.0 ordenados por defecto por `Codigo Observación` en orden descendente (`10` registros por página por defecto), junto con sus catálogos descriptivos (*Panel*, *Tipo*, *Módulo*, *Tipo Observación*, *Estado*, *Estado Issue*, *Nivel Issue*) y nombres de participantes (*Solicitante*, *Responsable*, *Gestor Asignado*).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** Se renderiza la grilla con sus 17 columnas, desplazamiento horizontal, acción **Ver** por fila, botón **Descargar detalle**, buscador rápido **Buscar**, selector de filtros con insignia contadora y controles de paginación (*"Se muestran de X a Y de Z resultados"*, selector `por página`).
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Sin Resultados)`: Ningún incidente histórico coincide con la búsqueda o filtros activos $\rightarrow$ Se muestra el estado vacío informativo con el mensaje `MSG-TIC-011`.
  - `FALLO(Timeout / Degradación)`: La consulta excede el tiempo límite $\rightarrow$ Se invoca `ABORT_CLEANUP` y se solicita reintentar o acotar los filtros.

### PASO 3: Búsqueda Rápida y Panel de 6 Filtros Multicriterio
- **Actor Responsable:** Usuario Operativo / Sistema Central.
- **Acción Operativa:** El usuario puede:
  1. Digitar texto libre en el buscador rápido (**Buscar**) para localizar coincidencias sobre los registros históricos.
  2. Desplegar el panel flotante **Filtros** (ícono de embudo con contador de filtros activos) y combinar hasta 6 criterios con valor inicial `Todos`: `Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación` y `Coder Asignado` (equivalente funcional de `Gestor Asignado`).
  3. Ejecutar la opción **Resetear los filtros** para limpiar todos los criterios y restituir la vista general.
- **Tiempo Límite Estimado (Timeout):** 3 segundos por recarga reactiva de filtro.
- **Resultado en ÉXITO:** La grilla y el contador de resultados se actualizan mostrando el número de filtros activos en el indicador del botón de filtros.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Sin Coincidencias)`: La intersección de filtros no retorna registros $\rightarrow$ Se presenta estado vacío (`MSG-TIC-011`) manteniendo visible el panel de filtros para reajustar o resetear.

### PASO 4: Transferencia (Handoff) a Ficha Detallada o Exportación Masiva
- **Actor Responsable:** Usuario Operativo.
- **Acción Operativa:** Sobre los resultados consultados, el usuario puede:
  - Hacer clic en la acción **Ver** (ícono de ojo) ubicada al inicio de cada fila para abrir la ficha detallada del incidente histórico, su historial de interacciones y la descarga segura de adjuntos (`HU-TIC-015`).
  - Hacer clic en el botón **Descargar detalle** en la cabecera de la tarjeta para exportar en Excel/CSV las 17 columnas de los registros históricos filtrados (`HU-TIC-016`).
- **Resultado en ÉXITO:** El sistema transfiere el control al modal o flujo especializado correspondiente, manteniendo intacto el modo de solo lectura.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo)
- **Disparada por:** Exceso de tiempo límite (timeout) en la consulta paginada o error transitorio de conectividad con el repositorio histórico.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Cancelar la petición de consulta en curso y liberar los recursos de lectura.
  2. Restablecer la interactividad de la grilla y del panel de filtros (desactivar indicadores de carga bloqueantes).
  3. Presentar aviso controlado indicando al usuario que reintente la consulta o ajuste sus filtros.
- **Estado Observable Final:** La pantalla permanece operativa y en solo lectura, sin pérdida de sesión.

---

## 7. Matriz de Estados y Transiciones de Negocio

En la bandeja histórica **Incident Board (Antiguo)** no existen transiciones de estado ni mutaciones (`RN-TIC-015`). Todos los registros históricos se encuentran congelados en su estado final o registrado al cierre de Obra 2.0:

| Entidad Principal | Naturaleza en Bandeja | Acciones Habilitadas por Fila | Historia Destino del Handoff |
| :--- | :--- | :--- | :--- |
| **Incidente Histórico (Obra 2.0)** | Solo lectura inmutable (cualquiera sea su `Estado` o `Estado Issue` histórico) | `Ver` (consulta de cabecera, historial de interacciones y adjuntos) | `HU-TIC-015` |
| **Listado Filtrado de Incidentes Históricos** | Solo lectura inmutable | `Descargar detalle` (exportación tabular de 17 columnas) | `HU-TIC-016` |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Validación de Inmutabilidad Histórica - `RN-TIC-015`):**
  - Todo acceso a la bandeja suprime controles de creación, edición, asignación o eliminación. Cualquier solicitud de mutación es rechazada con `MSG-TIC-012`.
- **Compuerta D2 (Evaluación de Coincidencias de Búsqueda y Filtros):**
  - Si existen registros que satisfagan la búsqueda y la intersección de los 6 filtros activos $\rightarrow$ Presenta la página correspondiente de la grilla de 17 columnas.
  - Si no existen coincidencias $\rightarrow$ Presenta el estado vacío informativo (`MSG-TIC-011`).

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Validación de Identidad y Permisos** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión activa del usuario autenticado | Identificador, roles y permiso de consulta histórica | Bloqueo de acceso por sesión o permiso inválido | Redirección a autenticación corporativa |
| **Apertura de Detalle Histórico** | Vista Detallada de Incidente Histórico (`HU-TIC-015`) | Código de Observación seleccionado | Ficha en solo lectura, historial de interacciones y enlaces de descarga | `MSG-TIC-013` si un adjunto no está disponible | Permitir visualizar el resto de la ficha histórica |
| **Exportación Masiva** | Exportación de Reporte Histórico (`HU-TIC-016`) | Criterios de búsqueda y filtros activos | Archivo descargable Excel/CSV con las 17 columnas | Aviso de error de exportación | Permitir reintentar la descarga o acotar filtros |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

Dado que el flujo es estrictamente de lectura, no persiste cambios ni registros temporales transaccionales:

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Petición de consulta paginada en curso | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Cancelación de la petición y liberación de recursos de lectura |
| Indicador de carga visual en tabla o filtros | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Restitución inmediata de controles en pantalla |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Carga Inicial Read-Only y Paginación` | Usuario autorizado ingresa a **Soporte > Incident Board (Antiguo)**. | Carga la grilla paginada (10 registros por página) ordenada por `Codigo Observación` descendente, mostrando `8,245` resultados totales y sin botones de crear, editar o borrar. | Visualización correcta y ausencia total de controles de mutación (`RN-TIC-015`). |
| `TC-02: Visualización Completa de 17 Columnas` | Usuario recorre la tabla horizontalmente. | Visualiza las 17 columnas oficiales desde `Codigo Observación` hasta `Gestor Asignado`. | Las 17 columnas muestran datos históricos consistentes. |
| `TC-03: Filtrado Combinado con 6 Filtros y Reseteo` | Usuario abre **Filtros**, combina valores en `Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación` y `Coder Asignado`; luego pulsa **Resetear los filtros**. | El contador del botón embudo refleja la cantidad de filtros activos, la grilla muestra solo coincidencias y al resetear vuelve al total histórico. | Exactitud en el filtrado y limpieza completa al resetear. |
| `TC-04: Búsqueda Rápida Sin Coincidencias` | Usuario ingresa un texto inexistente en **Buscar**. | La grilla muestra el estado vacío informativo (`MSG-TIC-011`) sin errores. | Mensaje limpio y posibilidad de limpiar la búsqueda. |
| `TC-05: Handoff a Detalle (HU-TIC-015) y Exportación (HU-TIC-016)` | Usuario pulsa **Ver** en una fila o **Descargar detalle** en la cabecera. | Abre la vista detallada correspondiente al incidente elegido o dispara la descarga del reporte filtrado. | Transferencia correcta en ambos disparadores. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | El universo histórico de Incident Board Antiguo permanece congelado en `8,245` incidentes de Obra 2.0 y no recibirá nuevos registros. | Story Map `HL-TIC-005` y catálogo de reglas (`RN-TIC-015`). | Si aún existieran ingresos tardíos de Obra 2.0 antes del corte definitivo, se requerirá una carga incremental final de reconciliación. |
| S-2 | En el sistema origen, la etiqueta del sexto filtro dice `Coder Asignado` mientras que la columna 17 de la grilla dice `Gestor Asignado`; se asume que ambos representan al mismo actor hasta confirmación funcional. | Captura real del panel de filtros y trazabilidad de la bandeja. | Confusión del usuario final si ambos conceptos difirieran o se mantuvieran etiquetas inconsistentes. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si en la nueva pantalla se debe estandarizar el nombre del filtro `Coder Asignado` a `Gestor Asignado` para coincidir con la columna 17 de la grilla.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si los filtros `Panel` y `Modulo` deben operar de manera independiente (como en el sistema anterior) o en cascada dependiente `Panel -> Módulo`.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si se requiere agregar filtros adicionales no presentes en el panel actual (como `Rango de Fechas`, `Tipo` o `Nivel Issue`).

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-21 | 1.0.0 | Creación y modelado E2E del flujo oficial de Bandeja de Consulta Histórica de Incident Board Antiguo (`Obra 2.0`), 17 columnas, 6 filtros multicriterio e inmutabilidad `Read-Only` (`RN-TIC-015`) para `HU-TIC-014`. | Workflow Architect (`pipeline-borradores`) |
