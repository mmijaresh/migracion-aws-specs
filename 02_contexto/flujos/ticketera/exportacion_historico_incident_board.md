# Flujo de Negocio: Exportación de Reporte Detallado del Histórico de Incident Board Antiguo (Obra 2.0)

> **Código de Flujo:** `FLUJO-TIC-SOP-HIST-INCIDENT-EXPORT`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-005` (según `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-016` (con dependencia previa de `HU-TIC-014`)  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-21  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela la operación de extremo a extremo para la **Exportación de Reporte Detallado del Histórico de Incident Board Antiguo (Obra 2.0)** dentro del dominio **Ticketera**. Su propósito es permitir a los analistas de tickets y gestores operativos descargar en formato tabular (`Excel` / `CSV`) las **17 columnas oficiales** del acervo histórico (`8,245` incidentes como universo máximo sin filtros), respetando de forma estricta los criterios de búsqueda rápida y filtros multicriterio activos en la bandeja principal (`HU-TIC-014`).

El proceso opera bajo la invariante de **Inmutabilidad Histórica Total (`RN-TIC-015`)**: la exportación es una salida estrictamente de solo lectura que no altera, crea ni elimina registros del repositorio histórico, ni dispara procesos transaccionales ni notificaciones hacia solicitantes o responsables históricos.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Analista de Tickets** | Humano (Consulta y Reportes) | Aplica búsqueda o filtros en la bandeja histórica y acciona **Descargar detalle** para obtener el reporte consolidado de seguimiento y auditoría. |
| **Gestor Operativo** | Humano (Operación y Seguimiento) | Descarga el reporte filtrado de observaciones históricas de Obra 2.0 para análisis por Itemplan, Itemplan Madre, módulo o gestor asignado. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada activa y el permiso de consulta y exportación sobre el módulo histórico (`HU-USR-001`, `RN-GLO-002`). |
| **Sistema Central (Módulo Histórico de Ticketera)** | Sistema Automatizado | Verifica la inmutabilidad histórica (`RN-TIC-015`), recupera los registros filtrados en modalidad de solo lectura, genera el archivo con las 17 columnas oficiales y entrega la descarga al usuario. |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con sesión autenticada activa y permisos vigentes de consulta sobre **Incident Board (Antiguo)** (`HU-USR-001`, `RN-GLO-002`).
- El usuario debe encontrarse en la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`), ya sea sobre el universo completo de `8,245` incidentes o con una combinación activa de búsqueda rápida y/o filtros multicriterio.
- El repositorio histórico de solo lectura debe encontrarse disponible.

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador Principal:** Selección del botón **Descargar detalle** ubicado en la esquina superior derecha de la tarjeta de resultados dentro de la bandeja **Soporte > Incident Board (Antiguo)** (`HU-TIC-014`).

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Acción Descargar detalle"])
    end_ok(["🔴 Fin: Reporte Histórico Descargado"])
    end_empty(["🔴 Fin: Sin Registros para Exportar"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])
    end_abort(["🔴 Fin: Exportación Cancelada / Reintento Habilitado"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Analista de Tickets / Gestor Operativo)"]
            start_node --> step_click["Hacer clic en botón Descargar detalle desde la bandeja histórica"]
            step_save["Recibir y descargar el archivo generado en su equipo"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Permisos)"]
            step_click --> dec_auth{"¿Sesión activa y permiso<br>de consulta histórica?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y no generar archivo"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Repositorio Histórico de Solo Lectura)"]
            dec_auth -- "Sí" --> step_enforce_ro["Aplicar política de solo lectura histórica (RN-TIC-015) y capturar filtros activos"]
            step_enforce_ro --> step_count["Evaluar cantidad de incidentes históricos que cumplen los criterios"]
            step_count --> dec_has_rows{"¿Existen registros<br>coincidentes?"}
            dec_has_rows -- "No (0 registros)" --> step_no_data["Notificar ausencia de datos para exportar (MSG-TIC-011)"]
            step_no_data --> end_empty
            dec_has_rows -- "Sí (1 a 8,245 registros)" --> step_build["Extraer en modo lectura las 17 columnas oficiales con etiquetas descriptivas"]
            step_build --> dec_timeout{"¿Generación completada<br>dentro del tiempo límite?"}
            dec_timeout -- "No (Fallo / Timeout)" --> step_abort["Ejecutar ABORT_CLEANUP: liberar tarea y cancelar archivo parcial"]
            step_abort --> end_abort
            dec_timeout -- "Sí" --> step_deliver["Entregar archivo Excel o CSV al usuario (MSG-TIC-009)"]
            step_deliver --> step_save
            step_save --> end_ok
        end
    end
```

---

## 6. Árbol Detallado de Pasos, Bifurcaciones y Estados Observables

### PASO 1: Disparo de Exportación y Validación de Autorización
- **Actor Responsable:** Usuario Operativo / Módulo Transversal de Usuarios.
- **Acción Operativa:** Desde la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`), el usuario acciona **Descargar detalle**. El sistema verifica que la sesión continúe activa y que el usuario posea autorización de acceso al módulo histórico (`RN-GLO-002`).
- **Tiempo Límite Estimado (Timeout):** 3 segundos.
- **Resultado en ÉXITO:** Se captura el estado actual de la búsqueda rápida y los 6 filtros multicriterio (`Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación`, `Coder Asignado` / `Gestor Asignado`) y avanza al PASO 2.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Autorización)`: Sesión expirada o sin permisos $\rightarrow$ Se bloquea la solicitud sin generar archivo y se redirige al acceso.
- **Estados Observables:**
  - *Usuario en Pantalla:* El botón **Descargar detalle** muestra estado de procesamiento temporal para evitar solicitudes duplicadas accidentales.
  - *Estado del Objeto de Negocio:* Sin mutación alguna (`RN-TIC-015`).

### PASO 2: Evaluación de Universo Filtrado
- **Actor Responsable:** Sistema Central (Módulo Histórico de Ticketera).
- **Acción Operativa:** El sistema consulta en modo solo lectura los incidentes históricos que satisfacen la búsqueda y filtros vigentes, respetando el ordenamiento descendente por `Codigo Observación` (o el ordenamiento activo seleccionado en pantalla).
- **Tiempo Límite Estimado (Timeout):** 5 segundos.
- **Resultado en ÉXITO:** Identifica de 1 a `8,245` registros históricos y avanza al PASO 3.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Sin Coincidencias)`: La combinación de filtros produce `0` registros $\rightarrow$ Se cancela la generación de archivo vacío y se muestra el mensaje informativo `MSG-TIC-011`.

### PASO 3: Construcción Tabular de las 17 Columnas Oficiales
- **Actor Responsable:** Sistema Central (Módulo Histórico de Ticketera).
- **Acción Operativa:** El sistema construye el archivo tabular incluyendo exactamente las **17 columnas visibles** en la bandeja histórica, traduciendo códigos internos a sus descripciones de negocio legibles:
  1. `Codigo Observación`
  2. `Itemplan`
  3. `Itemplan Madre`
  4. `Panel`
  5. `Tipo`
  6. `Modulo`
  7. `Tipo Observación`
  8. `Estado`
  9. `Fecha Solicitada`
  10. `Fecha Aprobada`
  11. `Fecha Envio Soporte`
  12. `Fecha Cierre`
  13. `Solicitante`
  14. `Responsable`
  15. `Estado Issue`
  16. `Nivel Issue`
  17. `Gestor Asignado`
- **Tiempo Límite Estimado (Timeout):** 30 segundos (para descarga directa) o ejecución asíncrona con notificación cuando el volumen lo requiera.
- **Resultado en ÉXITO:** Archivo generado de forma íntegra y consistente con los registros mostrados en la grilla.
- **Ramas de FALLO y Excepciones:**
  - `FALLO(Timeout / Error de Generación)`: Si la exportación falla o excede el tiempo límite, se ejecuta `ABORT_CLEANUP` y se solicita reintentar o acotar filtros.

### PASO 4: Entrega y Descarga del Archivo
- **Actor Responsable:** Sistema Central / Usuario Operativo.
- **Acción Operativa:** El sistema entrega el archivo generado al navegador o a la bandeja de notificaciones internas según la modalidad confirmada (`MSG-TIC-009`), restableciendo la disponibilidad del botón **Descargar detalle**.
- **Resultado en ÉXITO:** El usuario dispone del archivo completo para consulta o análisis externo sin haber alterado el repositorio histórico.

---

### SUBRUTINA: `ABORT_CLEANUP` (Compensación ante Fallo)
- **Disparada por:** Timeout de generación, error de lectura del repositorio histórico o interrupción de la descarga.
- **Acciones Secuenciales de Reversión (LIFO):**
  1. Cancelar la tarea de exportación en curso y descartar cualquier archivo parcial o corrupto.
  2. Liberar el bloqueo visual del botón **Descargar detalle** en pantalla.
  3. Mostrar aviso controlado solicitando al usuario reintentar la operación o aplicar filtros para reducir el volumen.
- **Estado Observable Final:** Bandeja histórica operativa en solo lectura, lista para un nuevo intento sin archivos incompletos.

---

## 7. Matriz de Estados y Transiciones de Negocio

La exportación histórica no realiza transiciones de estado ni modificaciones sobre los incidentes (`RN-TIC-015`).

| Objeto Funcional | Operación Ejecutada | Estado Antes | Estado Después |
| :--- | :--- | :--- | :--- |
| **Conjunto de Incidentes Históricos Filtrados** | Lectura y exportación tabular | Histórico inmutable (`Solo Lectura`) | Histórico inmutable (`Solo Lectura`, sin cambios) |
| **Solicitud de Exportación** | Generación de archivo descargable | `En preparación` | `Completada` o `Cancelada por fallo` |

---

## 8. Catálogo de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Validación de Inmutabilidad Histórica - `RN-TIC-015`):**
  - El reporte se extrae exclusivamente en modalidad de solo lectura. No se permiten ediciones en línea ni cargas inversas desde Excel/CSV.
- **Compuerta D2 (Existencia de Datos Filtrados):**
  - Si el total de registros coincidentes es `> 0` $\rightarrow$ Generar archivo con las 17 columnas.
  - Si el total es `0` $\rightarrow$ Informar `MSG-TIC-011` y no descargar archivo vacío.

---

## 9. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Recepción de Filtros Activos** | Bandeja Histórica (`HU-TIC-014`) | Texto de búsqueda rápida, valores de los 6 filtros y criterio de ordenamiento | Universo de incidentes históricos coincidentes | `MSG-TIC-011` si no hay coincidencias | Permitir ajustar o resetear filtros |
| **Validación de Identidad y Permisos** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión activa del usuario autenticado | Confirmación de permiso de consulta/exportación | Bloqueo por sesión o permiso inválido | Redirección al inicio de sesión |
| **Entrega de Archivo** | Navegador / Notificaciones del Usuario | Archivo Excel o CSV con las 17 columnas | Descarga completada (`MSG-TIC-009`) | Aviso controlado de error de generación | Invocar `ABORT_CLEANUP` y habilitar reintento |

---

## 10. Inventario de Limpieza de Recursos (`ABORT_CLEANUP`)

| Recurso Creado en el Flujo | Creado en Paso | Revertido por | Método de Limpieza / Acción Compensatoria |
| :--- | :--- | :--- | :--- |
| Tarea de exportación en curso | Paso 2 / Paso 3 | `ABORT_CLEANUP` | Cancelación de la tarea y liberación de recursos de lectura |
| Archivo temporal parcial | Paso 3 | `ABORT_CLEANUP` | Descarte inmediato del archivo incompleto |
| Indicador de carga del botón **Descargar detalle** | Paso 1 | `ABORT_CLEANUP` | Restitución inmediata de la interactividad del botón |

---

## 11. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Exportación Completa Sin Filtros` | Usuario autorizado acciona **Descargar detalle** sin búsqueda ni filtros activos. | Genera archivo con los `8,245` registros históricos y las 17 columnas oficiales. | Conteo de filas y exactitud de encabezados coincidentes con la bandeja (`HU-TIC-014`). |
| `TC-02: Exportación Respetando Filtros Combinados` | Usuario aplica filtros en `Panel`, `Estado` y `Tipo Observación`, y acciona **Descargar detalle**. | Exporta únicamente los registros que cumplen todos los filtros activos. | El número de filas exportadas coincide exactamente con el total mostrado en la paginación. |
| `TC-03: Exportación con Búsqueda Sin Coincidencias` | Usuario ingresa un texto inexistente en **Buscar** y acciona **Descargar detalle**. | No genera un archivo vacío; muestra aviso informativo (`MSG-TIC-011`). | Mensaje claro y botón nuevamente disponible. |
| `TC-04: Integridad de Valores Descriptivos` | Usuario abre el archivo descargado y revisa columnas de catálogo y participantes. | Muestra descripciones legibles (`Panel`, `Tipo`, `Modulo`, `Tipo Observación`, `Estado`, `Estado Issue`, `Nivel Issue`, nombres de `Solicitante`, `Responsable` y `Gestor Asignado`). | Cero códigos internos numéricos sin traducir en las columnas de texto. |
| `TC-05: Inmutabilidad Histórica` | Tras completar la exportación, se verifica el estado de los registros históricos. | Ningún incidente histórico ni sus fechas o estados sufren alteraciones (`RN-TIC-015`). | Datos históricos intactos. |

---

## 12. Tabla de Supuestos Críticos y Riesgos

| # | Supuesto Asumido | Dónde fue Verificado | Riesgo si el Supuesto es Falso |
| :--- | :--- | :--- | :--- |
| S-1 | Las 17 columnas exportables coinciden exactamente con las 17 columnas de la grilla de `HU-TIC-014`. | Story Map `HL-TIC-005` y trazabilidad de la bandeja histórica. | Brecha funcional si el usuario requiere columnas adicionales de la ficha de detalle (ej. `Comentario`, `Resultado Final`, `Motivo de Rechazo`) o del historial de interacciones. |
| S-2 | El universo máximo histórico es de `8,245` incidentes de Obra 2.0 y permanece congelado. | Story Map `HL-TIC-005` y `RN-TIC-015`. | Si creciera el volumen significativamente antes del corte final, conviene garantizar exportación asíncrona desde el inicio. |

---

## 13. Preguntas Abiertas y Brechas Pendientes

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar el formato final de descarga requerido (`Excel .xlsx`, `CSV` con delimitador específico, o selección de ambos formatos).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si la descarga será **directa e inmediata** en el navegador o **asíncrona** con notificación interna para descargar el archivo (`MSG-TIC-009`).
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si además de las 17 columnas de la grilla se requiere incluir campos de texto del detalle (como `Comentario` del solicitante, `Resultado Final` o `Motivo de Rechazo`) o si el archivo debe mantenerse estrictamente en 17 columnas.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Confirmar si todos los usuarios con acceso a **Incident Board (Antiguo)** pueden exportar el reporte o si se requiere un permiso específico de exportación separado del permiso de consulta.

---

## 14. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-21 | 1.0.0 | Creación y modelado E2E del flujo oficial de Exportación de Reporte Detallado del Histórico de Incident Board Antiguo (`Obra 2.0`) con las 17 columnas oficiales e invariante de solo lectura (`RN-TIC-015`) para `HU-TIC-016`. | Workflow Architect (`pipeline-borradores`) |
