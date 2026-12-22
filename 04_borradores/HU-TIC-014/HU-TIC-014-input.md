---
id: HU-TIC-014
title: Bandeja de Consulta Histórica de Incident Board Antiguo (Obra 2.0) y Filtros Multicriterio
epic: HL-TIC-005 Consulta Histórica de Incident Board Antiguo (Legacy Support Board - Obra 2.0)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-015
  - RN-GLO-001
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

- **Código / ID de Historia:** `HU-TIC-014`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-005`: Consulta Histórica de Incident Board Antiguo).*
- **Título de la Historia:** Bandeja de Consulta Histórica de Incident Board Antiguo (`Obra 2.0`) y Filtros Multicriterio  
  *(✅ Título oficial validado en la Matriz del Dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board) — Módulo histórico de soporte de Obra 2.0  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Incident Board (Antiguo)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Analista de Tickets**: Para consultar y filtrar de forma centralizada los incidentes históricos registrados en el anterior tablero de soporte de Obra 2.0, analizar observaciones recurrentes y acceder al detalle o exportación del acervo histórico.  
  - Como **Gestor Operativo**: Para buscar antecedentes de observaciones asociadas a un `Itemplan` o `Itemplan Madre`, verificar las fechas de su ciclo de atención y consultar al responsable o gestor que las atendió.  
  *(✅ Roles verificados en el Story Map de la épica `HL-TIC-005` y en la Matriz del Dominio Ticketera).*
- **Acción / Necesidad (Quiero):** Visualizar y consultar en modalidad **100% de solo lectura** la bandeja paginada del histórico de Incident Board Antiguo (`8,245` incidentes históricos) con sus 17 columnas informativas, búsqueda rápida por texto, ordenamiento en columnas principales, un panel desplegable con 6 filtros multicriterio combinables y el acceso directo para ver el detalle de cada incidente o descargar el reporte consolidado.  
  *(✅ Elicitado a partir de las capturas reales de la bandeja histórica y las reglas verificadas del dominio).*
- **Valor / Beneficio (Para):** Preservar la trazabilidad operativa y de auditoría de todos los incidentes históricos generados en Obra 2.0 dentro de la nueva plataforma, garantizando su disponibilidad para consulta sin riesgo de alteración o eliminación accidental.  
  *(✅ Beneficio operativo y de gobernanza establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Antes de la implementación del nuevo módulo operativo de tickets (`HL-TIC-001`), las observaciones e incidencias de obra se gestionaban en el anterior tablero *Incident Board* de Obra 2.0. Al migrar hacia la nueva plataforma, es indispensable conservar accesible en modo **100% de solo lectura (`RN-TIC-015`)** todo ese histórico (`8,245` incidentes y sus `19,485` detalles de atención asociados). La bandeja **Incident Board (Antiguo)** expone este acervo mediante una grilla paginada de 17 columnas que abarca desde el `Código Observación`, `Itemplan` e `Itemplan Madre` hasta las fechas de ciclo de vida, participantes y clasificación de escalamiento técnico (`Estado Issue` y `Nivel Issue`), suprimiendo de forma definitiva cualquier botón o acción de creación, edición o eliminación.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión con credenciales corporativas válidas y permisos activos de consulta (`HU-USR-001`, `RN-GLO-002`), y selecciona en el menú lateral izquierdo la sección **Soporte** $\rightarrow$ opción **Incident Board (Antiguo)**.
- **Paso posterior en la operación (✅ Entregado):**  
  A partir de los registros localizados en la bandeja, el usuario puede:
  1. Hacer clic en la acción **Ver** de una fila para abrir la vista detallada en solo lectura del incidente histórico, visualizar su historial de interacciones y descargar sus adjuntos (`HU-TIC-015`).
  2. Hacer clic en el botón **Descargar detalle** en la cabecera de la grilla para exportar las 17 columnas de los registros históricos filtrados (`HU-TIC-016`).

- **Premisa de Estado Operativo:**  
  Todos los registros del repositorio histórico se exhiben en modalidad estricta de solo lectura (`RN-TIC-015`), independientemente del estado o nivel de escalamiento histórico en el que hayan quedado registrados al cierre de Obra 2.0. El listado se ordena por defecto por `Codigo Observación` de forma descendente (mostrando los registros históricos más recientes primero) y no permite crear, editar, asignar, cambiar de estado ni eliminar incidentes.

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/consulta_historica_incident_board.md`](../../02_contexto/flujos/ticketera/consulta_historica_incident_board.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón Cabecera: Descargar detalle** | Botón de acción secundario | No | Ubicado en la esquina superior derecha dentro de la tarjeta de la grilla; dispara la exportación tabular del histórico filtrado (`HU-TIC-016`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Buscador Rápido (`Buscar`)** | Campo de texto con ícono de lupa | No | Permite buscar por coincidencia textual dentro del listado histórico de incidentes. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar exactamente sobre qué columnas aplica la búsqueda rápida (ej. `Codigo Observación`, `Itemplan`, `Itemplan Madre`, `Solicitante`, `Responsable`, etc.). |
| **Botón Desplegable de Filtros (Ícono Embudo)** | Botón con insignia contadora (`0`, `1`, ...) | No | Muestra la cantidad de filtros activos y despliega el panel flotante **Filtros** con los 6 criterios de filtrado combinables. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Filtro 1: `Modulo`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según el módulo operativo registrado en Obra 2.0. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si debe mantenerse independiente del filtro `Panel` o comportarse en cascada dependiente `Panel -> Modulo`. |
| **Filtro 2: `Panel`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según la plataforma o panel de origen (ej. `BUCLE - PINT`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Filtro 3: `Estado`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según su estado registrado al cierre de Obra 2.0. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Filtro 4: `Estado Issue`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según la clasificación de estado de escalamiento técnico de segundo nivel. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Filtro 5: `Tipo Observación`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según la tipificación específica de la observación (ej. `02. PROBLEMA DE DATOS`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Filtro 6: `Coder Asignado`** | Lista desplegable (`Todos`) | No | Filtra los incidentes históricos según el responsable técnico / gestor asignado. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el panel de filtros figura como `Coder Asignado`, mientras que la columna 17 de la grilla se llama `Gestor Asignado`. Confirmar si se debe unificar la etiqueta a `Gestor Asignado` en la nueva interfaz. |
| **Acción en Panel de Filtros: Resetear los filtros** | Enlace de acción rápida | No | Ubicado en la esquina superior derecha del panel **Filtros**; limpia los 6 criterios seleccionados y restablece la consulta histórica completa. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_filtros_ticketera.png`). |
| **Acción por Fila: `Ver`** | Botón de texto con ícono de ojo | No aplica | Ubicado al inicio de cada fila; abre la ficha detallada de solo lectura del incidente histórico y su historial de interacciones (`HU-TIC-015`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 01: `Codigo Observación`** | Texto alfanumérico ordenable | Solo lectura | Identificador único histórico con formato `YYYYMMDD-NNNNNN` (ej. `20260107-000009`). La bandeja se ordena por defecto de forma descendente por esta columna. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 02: `Itemplan`** | Texto alfanumérico ordenable | Solo lectura | Código del Itemplan de obra asociado al incidente histórico (ej. `25-7665888387`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 03: `Itemplan Madre`** | Texto alfanumérico ordenable | Solo lectura | Código del Itemplan Madre asociado al incidente histórico (puede mostrarse vacío si no aplica). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 04: `Panel`** | Texto en mayúsculas | Solo lectura | Plataforma o panel de origen del incidente en Obra 2.0 (ej. `BUCLE - PINT`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 05: `Tipo`** | Texto en mayúsculas | Solo lectura | Naturaleza histórica del registro (ej. `REQUERIMIENTO`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 06: `Modulo`** | Texto descriptivo | Solo lectura | Módulo operativo de Obra 2.0 donde se originó la observación (ej. `4. EMISION ORDEN DE COMPRA`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 07: `Tipo Observación`** | Texto descriptivo | Solo lectura | Tipificación detallada de la observación registrada (ej. `02. PROBLEMA DE DATOS`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |
| **Grilla Columna 08: `Estado`** | Texto / etiqueta | Solo lectura | Estado histórico en el que se encuentra el incidente. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` No visible en la captura por el desplazamiento horizontal. Confirmar si se presentará como texto plano o insignia coloreada. |
| **Grilla Columna 09: `Fecha Solicitada`** | Fecha y hora | Solo lectura | Fecha y hora en que el solicitante registró el incidente histórico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato exacto de visualización (`DD/MM/AAAA HH:mm` vs `AAAA-MM-DD HH:mm:ss`) en zona horaria local. |
| **Grilla Columna 10: `Fecha Aprobada`** | Fecha y hora | Solo lectura | Fecha y hora en que se aprobó el incidente histórico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato exacto de visualización y representación cuando el registro no fue aprobado (vacío o guion). |
| **Grilla Columna 11: `Fecha Envio Soporte`** | Fecha y hora | Solo lectura | Fecha y hora en que el incidente histórico fue derivado a soporte técnico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato exacto de visualización y comportamiento cuando no tenga fecha registrada. |
| **Grilla Columna 12: `Fecha Cierre`** | Fecha y hora | Solo lectura | Fecha y hora en que se atendió o cerró el incidente histórico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato exacto de visualización y comportamiento cuando no tenga fecha registrada. |
| **Grilla Columna 13: `Solicitante`** | Texto descriptivo | Solo lectura | Nombre completo del usuario que registró la observación histórica. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` No visible en la captura por el desplazamiento horizontal. |
| **Grilla Columna 14: `Responsable`** | Texto descriptivo | Solo lectura | Nombre completo del usuario responsable asignado históricamente. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` No visible en la captura por el desplazamiento horizontal. |
| **Grilla Columna 15: `Estado Issue`** | Texto / etiqueta | Solo lectura | Estado de resolución del escalamiento técnico de segundo nivel. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se presentará como texto plano o insignia coloreada. |
| **Grilla Columna 16: `Nivel Issue`** | Texto / etiqueta | Solo lectura | Nivel de severidad del escalamiento técnico de segundo nivel. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se presentará como texto plano o insignia coloreada. |
| **Grilla Columna 17: `Gestor Asignado`** | Texto descriptivo | Solo lectura | Nombre del gestor asignado al incidente histórico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar equivalencia y homologación de nombre frente al filtro `Coder Asignado`. |
| **Paginación y Selector `por página`** | Controles de paginación e indicador | Solo lectura | Muestra *"Se muestran de 1 a 10 de 8,245 resultados"*, el selector `por página` (valor por defecto: `10`) y los botones numerados (`1` a `825`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_incident_board_listado_ticketera.png`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - **Creación, edición, asignación, cambio de estado o eliminación de incidentes antiguos**, así como generación de nuevos correlativos históricos (excluido permanentemente por inmutabilidad histórica, `RN-TIC-015`).
> - La **vista detallada del incidente histórico**, línea de tiempo de interacciones y descarga segura de archivos adjuntos desde almacenamiento cloud (cubierto en `HU-TIC-015`).
> - La **generación y descarga del archivo Excel/CSV** asociado al botón **Descargar detalle** (cubierto en `HU-TIC-016`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-015`** | **Inmutabilidad Estricta en la Consulta Histórica de Incident Board Antiguo (`Obra 2.0`)** | El módulo opera en modalidad **100% de Solo Lectura**, exponiendo los `8,245` incidentes históricos para búsqueda, filtrado multicriterio y navegación hacia el detalle (`HU-TIC-015`) y exportación (`HU-TIC-016`). Queda suprimida de forma definitiva cualquier opción de creación, edición o eliminación. | ⚠️ Confirmar si todos los roles con acceso al módulo (`Analista de Tickets` y `Gestor Operativo`) pueden visualizar el universo completo de `8,245` registros históricos o si existirá alguna restricción de visibilidad por usuario. |
| **`RN-GLO-001`** | **Consistencia e Integridad de Estados Operativos Históricos** | Los estados y fechas de ciclo de vida exhibidos en la grilla reflejan fielmente el estado histórico consolidado de cada incidente proveniente de Obra 2.0, sin permitir transiciones ni saltos de etapa. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso a la bandeja histórica exige sesión autenticada activa y posesión del permiso de consulta correspondiente, gestionado por el dominio transversal `usuarios`. | ⚠️ Confirmar exactamente qué perfiles corporativos tendrán habilitada la opción **Incident Board (Antiguo)** en el menú lateral. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de éxito de guardado ni creación por tratarse de una bandeja de consulta 100% de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación propio en `HU-TIC-014`).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."*
  - `MSG-TIC-012`: *"El módulo Incident Board (Antiguo) es un repositorio histórico de solo lectura; no se permite modificar ni eliminar registros."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir si se requiere un mensaje informativo fijo (banner superior) dentro de la pantalla advirtiendo al usuario que está consultando un repositorio histórico inmutable de Obra 2.0 (ej. *"Consulta histórica de solo lectura correspondiente a Incident Board de Obra 2.0."*).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Histórica `Incident Board (Antiguo)` — Listado Paginado y Primer Bloque de Columnas
* **Archivo local:** [`assets/soporte_incident_board_listado_ticketera.png`](assets/soporte_incident_board_listado_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla **Incident Boards > Listado** con el menú lateral izquierdo ubicado en **Soporte > Incident Board(Antiguo)**. En la parte superior derecha de la tarjeta de tabla se ubica el botón **Descargar detalle**, junto al campo de búsqueda **Buscar** y el ícono de **Filtros** con contador (`0`). No existen botones de creación, casillas de selección masiva ni opciones de eliminación. Cada fila cuenta a la izquierda con la acción **Ver** (ícono de ojo) seguida del primer bloque de 7 columnas visibles antes del desplazamiento horizontal: `Codigo Observación` (ordenado descendentemente desde `20260107-000009` hasta `20260105-000002`), `Itemplan`, `Itemplan Madre`, `Panel`, `Tipo`, `Modulo` y `Tipo Observación`. En la parte inferior se observa la barra de desplazamiento horizontal para acceder a las 10 columnas restantes y la paginación: *"Se muestran de 1 a 10 de 8,245 resultados"*, selector `por página` en `10` y páginas `1` a `825`.
* **Comportamiento esperado en el nuevo sistema:** Conservar la vista de solo lectura con las 17 columnas históricas, búsqueda, ordenamiento, paginación y los accesos a **Ver** (`HU-TIC-015`) y **Descargar detalle** (`HU-TIC-016`) dentro del estándar visual corporativo.

### Referencia Visual 02: Panel Desplegable de los 6 Filtros Multicriterio y Opción de Reseteo
* **Archivo local:** [`assets/soporte_incident_board_filtros_ticketera.png`](assets/soporte_incident_board_filtros_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel flotante **Filtros** desplegado al accionar el botón de embudo, con el enlace superior derecho **Resetear los filtros** y los 6 filtros desplegables inicializados en `Todos`: `Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación` y `Coder Asignado`.
* **Comportamiento esperado en el nuevo sistema:** Mantener los 6 filtros combinables y la acción **Resetear los filtros**, evaluando la homologación de la etiqueta `Coder Asignado` a `Gestor Asignado` y si se requieren filtros adicionales de fecha o nivel de escalamiento.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se define un rediseño para visualizar las 17 columnas de forma más compacta.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/ticket-legacy/gi-incidents`  
- **Jira / Ticket Origen:** `HL-TIC-005 / HU-TIC-014`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/consulta_historica_incident_board.md`](../../02_contexto/flujos/ticketera/consulta_historica_incident_board.md) (`FLUJO-TIC-SOP-HIST-INCIDENT-BOARD`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 14, `HU-TIC-014`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-015`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
