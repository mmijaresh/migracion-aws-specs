---
id: HU-TIC-015
title: Vista Detallada de Incidente Histórico, Historial de Interacciones y Descarga de Adjuntos en S3
epic: HL-TIC-005 Consulta Histórica de Incident Board Antiguo (Legacy Support Board - Obra 2.0)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-014
applicable_business_rules:
  - RN-TIC-015
  - RN-TIC-016
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-12-21  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-015`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-005`: Consulta Histórica de Incident Board Antiguo).*
- **Título de la Historia:** Vista Detallada de Incidente Histórico, Historial de Interacciones y Descarga de Adjuntos en S3  
  *(✅ Título oficial validado en la Matriz del Dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board) — Módulo histórico de soporte de Obra 2.0  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Incident Board (Antiguo) / Vista de Incident Board  
  *(✅ Modal accesible desde la acción Ver de cada fila en la bandeja histórica).*
- **Rol de Usuario (Como):**  
  - Como **Analista de Tickets**: Para inspeccionar en detalle un incidente histórico seleccionado, revisar el comentario del solicitante, el resultado final o motivo de rechazo, la secuencia completa de interacciones históricas y descargar los archivos de sustento cuando existan.  
  - Como **Gestor Operativo**: Para consultar los antecedentes completos y evidencias documentales asociadas a una observación histórica vinculada a un `Itemplan` o `Itemplan Madre`, sin alterar el registro.  
  *(✅ Roles verificados en el Story Map de la épica `HL-TIC-005` y en la Matriz del Dominio Ticketera).*
- **Acción / Necesidad (Quiero):** Abrir una vista detallada en modalidad **100% de solo lectura** del incidente histórico seleccionado desde la bandeja, que muestre su cabecera completa (participantes, fechas, clasificación, comentario del solicitante, resultado final y motivo de rechazo), el historial cronológico de sus interacciones asociadas (acervo histórico de `19,485` registros de detalle) y los botones de descarga segura para los adjuntos de solicitud (`5,843`), respuesta (`309`) y evidencias de detalle (`6,260`), habilitando cada descarga únicamente cuando el archivo exista.  
  *(✅ Elicitado a partir de la captura real del modal actual y las brechas documentadas en la épica `HL-TIC-005` y reglas `RN-TIC-015` / `RN-TIC-016`).*
- **Valor / Beneficio (Para):** Asegurar la disponibilidad integral, trazable y segura del historial documental y de atención de Obra 2.0 en la nueva plataforma, eliminando dependencias hacia el servidor antiguo y previniendo descargas rotas o alteraciones sobre registros cerrados.  
  *(✅ Beneficio operativo y de preservación documental establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el sistema actual, al presionar la acción **Ver** sobre un registro de la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`), se abre el modal **Vista de Incident Board** mostrando únicamente 6 campos básicos (`Solicitante`, `Responsable`, `Fecha Solicitada`, `Fecha Aprobada`, `Comentario` y `Adjunto Solicitante`). Además, el botón **Descargar** se muestra aunque el incidente no tenga archivo adjunto, y no se exponen los `19,485` registros históricos de detalle de atención, el `Adjunto Respuesta`, el `Resultado Final` ni el `Motivo de Rechazo`. En la nueva plataforma se debe completar la vista detallada en modalidad **100% de solo lectura (`RN-TIC-015`)**, presentando la ficha íntegra, el historial de interacciones y la descarga segura mediante enlaces temporales desde almacenamiento cloud AWS S3 únicamente cuando cada archivo exista (`RN-TIC-016`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario con sesión autenticada y permisos de consulta (`HU-USR-001`, `RN-GLO-002`) se encuentra en la bandeja **Incident Board (Antiguo)** (`HU-TIC-014`) y hace clic en la acción **Ver** (ícono de ojo) ubicada al inicio de la fila del incidente que desea consultar.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la cabecera, el historial de interacciones y/o descargar los archivos adjuntos disponibles, el usuario presiona **Cerrar** (o el ícono **X**) y retorna a la bandeja **Incident Board (Antiguo)** conservando los filtros y la paginación que tenía aplicados.

- **Premisa de Estado Operativo:**  
  Todos los campos de la ficha y del historial de interacciones se muestran estrictamente en **solo lectura** (`RN-TIC-015`), independientemente del estado histórico del incidente. No existen acciones de edición, respuesta, cambio de estado, carga de nuevos archivos ni eliminación. Los controles de **Descargar** solo se presentan cuando existe un archivo registrado (`RN-TIC-016`).

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/vista_detalle_incidente_historico.md`](../../02_contexto/flujos/ticketera/vista_detalle_incidente_historico.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Título de Ventana: `Vista de Incident Board`** | Encabezado de modal / vista | Solo lectura | Identifica la ficha detallada de consulta histórica; incluye botón de cierre (`X`) en la esquina superior derecha. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se mantendrá como ventana modal amplia o pasará a ser una página dedicada / panel lateral. |
| **Código de Observación** | Texto informativo | Solo lectura | Identificador único histórico del incidente con formato `YYYYMMDD-NNNNNN`. (Mejora respecto al modal actual que no lo mostraba). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar su ubicación en la cabecera superior del detalle. |
| **Itemplan / Itemplan Madre** | Texto informativo | Solo lectura | Muestra los códigos de obra asociados al incidente histórico (dejando vacío o con guion si no aplica `Itemplan Madre`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se incluirá en la cabecera ampliada de la ficha. |
| **Clasificación (`Panel`, `Tipo`, `Módulo`, `Tipo Observación`, `Estado`, `Estado Issue`, `Nivel Issue`)** | Texto / Etiquetas | Solo lectura | Muestra la clasificación taxonómica y el estado histórico consolidado del incidente proveniente de Obra 2.0. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar cuáles de estos datos se mostrarán como texto plano y cuáles como insignia coloreada. |
| **Solicitante** | Campo de solo lectura | Solo lectura | Muestra el nombre completo del usuario que registró el incidente (ej. `ROGER PALZA`). En la captura actual se muestra como desplegable deshabilitado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |
| **Responsable** | Campo de solo lectura | Solo lectura | Muestra el nombre completo del usuario responsable histórico asignado (ej. `ROGER PALZA`). En la captura actual se muestra como desplegable deshabilitado. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |
| **Gestor Asignado** | Campo de solo lectura | Solo lectura | Muestra el nombre del gestor asignado históricamente al incidente. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se mostrará en la cabecera junto a `Solicitante` y `Responsable`. |
| **Fecha Solicitada** | Campo de fecha y hora (solo lectura) | Solo lectura | Muestra la fecha y hora de registro del incidente (ej. `2026-01-07 16:40:55`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |
| **Fecha Aprobada** | Campo de fecha y hora (solo lectura) | Solo lectura | Muestra la fecha y hora de aprobación del incidente histórico; se muestra vacía cuando no hubo aprobación. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |
| **Fecha Envío Soporte / Fecha Cierre** | Campos de fecha y hora (solo lectura) | Solo lectura | Muestra las fechas de derivación a soporte y de atención/cierre del incidente histórico cuando existan. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato de fecha unificado (`DD/MM/AAAA HH:mm` vs `AAAA-MM-DD HH:mm:ss`) en zona horaria local. |
| **Comentario** | Área de texto (solo lectura) | Solo lectura | Muestra la descripción o solicitud original ingresada por el solicitante (ej. *"Se requiere cambiar el nombre del IP a TSS Zamacola así como el local a Zamacola"*). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |
| **Resultado Final** | Área de texto (solo lectura) | Solo lectura | Muestra la resolución o resultado final registrado al atender el incidente histórico (si existe). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar su ubicación visual debajo de `Comentario` y qué texto mostrar cuando esté vacío. |
| **Motivo de Rechazo** | Área de texto (solo lectura) | Solo lectura | Muestra el motivo de rechazo registrado históricamente cuando el incidente haya sido rechazado. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se oculta automáticamente cuando no exista motivo de rechazo o se muestra vacío. |
| **Adjunto Solicitante — Botón `Descargar`** | Botón de acción secundario | Condicional | Permite descargar de forma segura desde almacenamiento cloud AWS S3 el archivo adjuntado por el solicitante (`5,843` registros históricos). **Solo debe mostrarse cuando exista archivo asociado (`RN-TIC-016`).** | ✅ `[Dato Entregado]` (Corrige el comportamiento actual donde el botón aparecía siempre aunque no existiera archivo). |
| **Adjunto Respuesta — Botón `Descargar`** | Botón de acción secundario | Condicional | Permite descargar de forma segura desde almacenamiento cloud AWS S3 el archivo adjunto de respuesta (`309` registros históricos). **Solo debe mostrarse cuando exista archivo asociado (`RN-TIC-016`).** | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se desea mostrar una leyenda *"Sin archivo adjunto"* cuando no exista archivo o simplemente ocultar el bloque. |
| **Sección: Historial de Interacciones (Detalles de Atención)** | Lista / Línea de tiempo o tabla en solo lectura | Solo lectura | Muestra cronológicamente todos los movimientos y respuestas históricas asociados al incidente (acervo de `19,485` registros de detalle). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar el orden de visualización (más antiguo primero vs. más reciente primero) y las columnas/datos exactos de cada interacción a exhibir. |
| **Evidencia por Interacción — Botón `Descargar`** | Botón de acción secundario por fila | Condicional | Permite descargar de forma segura desde almacenamiento cloud AWS S3 la evidencia adjunta a cada registro de detalle (`6,260` registros con evidencia). **Solo visible si esa interacción tiene archivo (`RN-TIC-016`).** | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se requerirá vista previa en línea para imágenes o documentos PDF además de la descarga directa. |
| **Botón `Cerrar`** | Botón secundario | No aplica | Cierra la ventana **Vista de Incident Board** y retorna a la bandeja histórica preservando el estado de búsqueda y filtros. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_modal_vista_detalle_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - **Edición, respuesta, adición de nuevos comentarios, carga de nuevos adjuntos o eliminación** de registros históricos o sus archivos (excluido por inmutabilidad histórica, `RN-TIC-015`).
> - La **bandeja paginada de 17 columnas y los 6 filtros multicriterio** (cubierto en `HU-TIC-014`).
> - La **exportación masiva en Excel/CSV** de los registros históricos (cubierto en `HU-TIC-016`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-015`** | **Inmutabilidad Estricta en la Consulta Histórica de Incident Board Antiguo (`Obra 2.0`)** | Tanto la cabecera del incidente histórico como su lista de interacciones se presentan exclusivamente en modo **100% de Solo Lectura**. Queda prohibida y suprimida cualquier acción de creación, edición o eliminación. | ✅ Validado en catálogo oficial. |
| **`RN-TIC-016`** | **Preservación y Descarga Segura de Adjuntos del Histórico Incident Board** | El sistema habilita la descarga segura mediante enlaces temporales desde almacenamiento cloud AWS S3 para `Adjunto Solicitante`, `Adjunto Respuesta` y las `Evidencias` de cada registro del historial de detalle, mostrando el botón de descarga **únicamente cuando exista un archivo registrado**. | ⚠️ Confirmar si se habilitará vista previa en pantalla para imágenes/PDF o únicamente descarga de archivo. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso a la ficha detallada y a la descarga de cualquier adjunto histórico requiere sesión autenticada activa y permisos de consulta vigentes gestionados por el dominio transversal `usuarios`. | ⚠️ Confirmar el tiempo de vigencia deseado para los enlaces temporales de descarga segura. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de éxito de guardado ni edición por tratarse de una vista 100% de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación; la descarga de archivos y el cierre de la vista se ejecutan directamente).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."* (aplicable si el registro histórico consultado no existe).
  - `MSG-TIC-012`: *"El módulo Incident Board (Antiguo) es un repositorio histórico de solo lectura; no se permite modificar ni eliminar registros."*
  - `MSG-TIC-013`: *"El archivo adjunto histórico solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir el texto exacto a mostrar cuando un incidente histórico no posea interacciones en su historial de detalle (ej. *"Este incidente histórico no registra interacciones de detalle adicionales."*).
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir el texto a mostrar en los bloques de adjunto cuando no exista archivo (ej. *"Sin archivo adjunto"* vs. ocultar la sección).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal Actual `Vista de Incident Board` en Sistema Legacy
* **Archivo local:** [`assets/soporte_incident_board_modal_vista_detalle_ticketera.png`](assets/soporte_incident_board_modal_vista_detalle_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el modal **Vista de Incident Board** abierto desde la acción **Ver** de una fila en la bandeja histórica. Se visualizan 4 campos superiores en solo lectura (`Solicitante`: `ROGER PALZA`, `Responsable`: `ROGER PALZA`, `Fecha Solicitada`: `2026-01-07 16:40:55`, `Fecha Aprobada`: vacío), el área de texto `Comentario` (*"Se requiere cambiar el nombre del IP a TSS Zamacola así como el local a Zamacola"*), la sección `Adjunto Solicitante` con su botón **Descargar** y el botón **Cerrar** en la parte inferior izquierda (además del ícono **X** en la esquina superior derecha). Se evidencia que el modal actual **no muestra** el historial de interacciones, ni el `Adjunto Respuesta`, ni el `Resultado Final` ni el `Motivo de Rechazo`.
* **Comportamiento esperado en el nuevo sistema:** Conservar la simplicidad en solo lectura de los datos visibles, incorporar la cabecera ampliada (`Código Observación`, `Itemplan`, `Itemplan Madre`, clasificación, `Resultado Final`, `Motivo de Rechazo`), agregar la sección **Historial de Interacciones** con sus evidencias, mostrar los botones **Descargar** únicamente cuando el archivo exista y servir las descargas mediante enlaces temporales seguros desde AWS S3 (`RN-TIC-016`).

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma que refleje la distribución de la cabecera ampliada, el historial de interacciones y los bloques condicionales de descarga.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/ticket-legacy/gi-incidents`  
- **Jira / Ticket Origen:** `HL-TIC-005 / HU-TIC-015`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/vista_detalle_incidente_historico.md`](../../02_contexto/flujos/ticketera/vista_detalle_incidente_historico.md) (`FLUJO-TIC-SOP-HIST-DETALLE-INCIDENTE`).  
- **Flujo Relacionado de Bandeja:** [`02_contexto/flujos/ticketera/consulta_historica_incident_board.md`](../../02_contexto/flujos/ticketera/consulta_historica_incident_board.md) (`FLUJO-TIC-SOP-HIST-INCIDENT-BOARD`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 15, `HU-TIC-015`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-015`, `RN-TIC-016`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`).
