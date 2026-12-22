---
id: HU-TIC-016
title: Exportación de Reporte Detallado del Histórico de Incident Board Antiguo
epic: HL-TIC-005 Consulta Histórica de Incident Board Antiguo (Legacy Support Board - Obra 2.0)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-014
applicable_business_rules:
  - RN-TIC-015
  - RN-GLO-002
status: Draft
priority: Medium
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

- **Código / ID de Historia:** `HU-TIC-016`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-005`: Consulta Histórica de Incident Board Antiguo).*
- **Título de la Historia:** Exportación de Reporte Detallado del Histórico de Incident Board Antiguo  
  *(✅ Título oficial validado en la Matriz del Dominio).*
- **Sistema Origen (Legacy):** Ticketera (SP Board) — Módulo histórico de soporte de Obra 2.0  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Incident Board (Antiguo) — Exportación de Reporte  
  *(✅ Acción ubicada dentro de la bandeja de Incident Board Antiguo en la sección Soporte).*
- **Rol de Usuario (Como):**  
  - Como **Analista de Tickets**: Para exportar el consolidado de incidentes históricos filtrados y realizar análisis de tendencias, auditorías y cruces de información fuera de la plataforma.  
  - Como **Gestor Operativo**: Para descargar el listado de observaciones históricas asociadas a sus obras (`Itemplan` / `Itemplan Madre`), módulos o gestores asignados y compartir reportes de seguimiento.  
  *(✅ Roles verificados en el Story Map de la épica `HL-TIC-005` y en la Matriz del Dominio Ticketera).*
- **Acción / Necesidad (Quiero):** Ejecutar la acción **Descargar detalle** desde la bandeja histórica de **Incident Board (Antiguo)** para exportar en formato tabular (`Excel` / `CSV`) las **17 columnas oficiales** de los registros históricos que coincidan con la búsqueda rápida y los filtros multicriterio activos (hasta el universo completo de `8,245` incidentes).  
  *(✅ Elicitado a partir de la captura real de la bandeja histórica y el Story Map de la épica `HL-TIC-005`).*
- **Valor / Beneficio (Para):** Disponer de un mecanismo ágil, confiable y de solo lectura que permita extraer y auditar la información histórica de Obra 2.0 sin necesidad de realizar consultas manuales página por página ni poner en riesgo la integridad de los registros.  
  *(✅ Beneficio operativo y de gobernanza establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La bandeja histórica **Incident Board (Antiguo)** concentra `8,245` incidentes provenientes de Obra 2.0 distribuidos en `825` páginas (10 registros por página por defecto) con 17 columnas informativas. Para fines de auditoría, análisis de incidencias recurrentes y seguimiento de `Itemplan` / `Itemplan Madre`, los analistas de tickets y gestores operativos requieren descargar dicha información en un único archivo estructurado mediante el botón **Descargar detalle**, manteniendo intacta la condición de solo lectura del repositorio histórico (`RN-TIC-015`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión con credenciales válidas (`HU-USR-001`, `RN-GLO-002`), ingresa a **Soporte > Incident Board (Antiguo)** (`HU-TIC-014`) y, de forma opcional, aplica un texto en el buscador rápido y/o combina uno o más de los 6 filtros multicriterio (`Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación`, `Coder Asignado`) para acotar el conjunto de datos que desea exportar.
- **Paso posterior en la operación (✅ Entregado):**  
  El sistema valida permisos, extrae en modo de solo lectura los registros coincidentes con sus 17 columnas descriptivas y entrega el archivo tabular descargado en el equipo del usuario (o notifica su disponibilidad según la modalidad de entrega que se confirme). Tras la descarga, el usuario puede abrir el archivo para análisis o reportería externa mientras la bandeja histórica permanece inalterada.

- **Premisa de Estado Operativo:**  
  La exportación opera estrictamente sobre registros históricos congelados en modalidad **100% de solo lectura (`RN-TIC-015`)**. Independientemente del estado o nivel de escalamiento histórico de cada incidente, todos los registros que coincidan con los filtros vigentes son elegibles para exportación. No se permite importar, editar ni reingresar datos desde el archivo descargado.

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/exportacion_historico_incident_board.md`](../../02_contexto/flujos/ticketera/exportacion_historico_incident_board.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón `Descargar detalle`** | Botón de acción secundario (cabecera derecha de la grilla) | No (acción bajo demanda) | Dispara la exportación tabular de las 17 columnas oficiales de los incidentes históricos que cumplan la búsqueda rápida y los filtros activos (`1` a `8,245` registros). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si el usuario debe elegir entre formato **Excel** o **CSV**, o si se estandariza un único formato; y confirmar si la descarga será **directa** o **asíncrona vía notificaciones**. |
| **Criterio Aplicado: Buscador Rápido (`Buscar`)** | Contexto heredado de la bandeja (`HU-TIC-014`) | No | Si el usuario ingresó un texto de búsqueda antes de exportar, el archivo descargado incluye únicamente los registros coincidentes. | ✅ Dato heredado de `HU-TIC-014`. |
| **Criterio Aplicado: 6 Filtros Multicriterio (`Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación`, `Coder Asignado`)** | Contexto heredado de la bandeja (`HU-TIC-014`) | No | Si el usuario activó uno o más filtros, el archivo exportado respeta exactamente la intersección de dichos criterios; si todos están en `Todos`, exporta el universo completo (`8,245` registros). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si la etiqueta del filtro `Coder Asignado` se homologará a `Gestor Asignado` en concordancia con la columna 17 del reporte. |
| **Columna Exportada 01: `Codigo Observación`** | Columna tabular (texto) | Solo lectura | Identificador único histórico con formato `YYYYMMDD-NNNNNN`. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 02: `Itemplan`** | Columna tabular (texto) | Solo lectura | Código del Itemplan de obra asociado al incidente histórico. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 03: `Itemplan Madre`** | Columna tabular (texto) | Solo lectura | Código del Itemplan Madre asociado (vacío si no aplica). | ✅ `[Dato Entregado]`. |
| **Columna Exportada 04: `Panel`** | Columna tabular (texto descriptivo) | Solo lectura | Nombre legible del panel de origen en Obra 2.0 (sin códigos internos). | ✅ `[Dato Entregado]`. |
| **Columna Exportada 05: `Tipo`** | Columna tabular (texto descriptivo) | Solo lectura | Naturaleza histórica del registro (ej. `REQUERIMIENTO`). | ✅ `[Dato Entregado]`. |
| **Columna Exportada 06: `Modulo`** | Columna tabular (texto descriptivo) | Solo lectura | Nombre legible del módulo operativo de Obra 2.0. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 07: `Tipo Observación`** | Columna tabular (texto descriptivo) | Solo lectura | Descripción de la tipificación específica de la observación. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 08: `Estado`** | Columna tabular (texto descriptivo) | Solo lectura | Estado histórico consolidado al cierre de Obra 2.0. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 09: `Fecha Solicitada`** | Columna tabular (fecha y hora) | Solo lectura | Fecha y hora en que el solicitante registró el incidente histórico. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato de fecha y hora en el archivo exportado (`DD/MM/AAAA HH:mm` vs `AAAA-MM-DD HH:mm:ss`) en zona horaria local. |
| **Columna Exportada 10: `Fecha Aprobada`** | Columna tabular (fecha y hora) | Solo lectura | Fecha y hora de aprobación histórica (vacío si no aplica). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato de fecha y hora en el archivo exportado. |
| **Columna Exportada 11: `Fecha Envio Soporte`** | Columna tabular (fecha y hora) | Solo lectura | Fecha y hora de derivación a soporte técnico (vacío si no aplica). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato de fecha y hora en el archivo exportado. |
| **Columna Exportada 12: `Fecha Cierre`** | Columna tabular (fecha y hora) | Solo lectura | Fecha y hora de atención o cierre histórico (vacío si no aplica). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar formato de fecha y hora en el archivo exportado. |
| **Columna Exportada 13: `Solicitante`** | Columna tabular (texto) | Solo lectura | Nombre completo del usuario que registró la observación. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 14: `Responsable`** | Columna tabular (texto) | Solo lectura | Nombre completo del responsable asignado históricamente. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 15: `Estado Issue`** | Columna tabular (texto descriptivo) | Solo lectura | Estado de resolución del escalamiento técnico de segundo nivel. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 16: `Nivel Issue`** | Columna tabular (texto descriptivo) | Solo lectura | Nivel de severidad del escalamiento técnico de segundo nivel. | ✅ `[Dato Entregado]`. |
| **Columna Exportada 17: `Gestor Asignado`** | Columna tabular (texto) | Solo lectura | Nombre completo del gestor asignado al incidente histórico. | ✅ `[Dato Entregado]`. |

> 🚫 **Fuera de Alcance para esta HU:**
> - **Exportación de archivos adjuntos o empaquetado masivo en `.zip`** de sustentos de solicitud, respuesta o evidencias (la descarga individual de adjuntos se realiza desde la ficha detallada en `HU-TIC-015`).
> - **Exportación de las `19,485` filas del historial de interacciones** como una segunda hoja o archivo separado, salvo que el analista funcional lo incorpore explícitamente en refinamiento.
> - **Reimportación, creación, edición o eliminación masiva** de incidentes históricos (prohibido por inmutabilidad histórica, `RN-TIC-015`).
> - **Construcción y comportamiento de la grilla paginada y los filtros en pantalla** (cubierto en `HU-TIC-014`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-015`** | **Inmutabilidad Estricta en la Consulta Histórica de Incident Board Antiguo (`Obra 2.0`)** | La exportación masiva opera exclusivamente en modalidad **100% de Solo Lectura**, permitiendo descargar los hasta `8,245` registros históricos filtrados en formato Excel/CSV sin habilitar ninguna acción de creación, edición o eliminación sobre el repositorio histórico. | ⚠️ Confirmar si se debe restringir la exportación por perfil (permiso dedicado de exportación) o si todo rol autorizado a consultar `HU-TIC-014` puede exportar. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | La acción **Descargar detalle** exige sesión autenticada activa y permisos vigentes de acceso al módulo histórico de Ticketera, gestionados por el dominio transversal `usuarios`. | ⚠️ Confirmar qué perfiles corporativos exactos contarán con el permiso de exportación del histórico. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-TIC-009`  
  *Texto oficial:* *"Se completó la exportación del reporte de tickets. Puede descargar el archivo generado desde sus notificaciones."*
- **Mensaje de Confirmación (Modal):**  
  *(⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si se desea un modal previo de confirmación o selección de columnas/formato antes de iniciar la descarga, o si la exportación inicia directamente al presionar **Descargar detalle**).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-011`: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."*
  - `MSG-TIC-012`: *"El módulo Incident Board (Antiguo) es un repositorio histórico de solo lectura; no se permite modificar ni eliminar registros."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Confirmar si se debe crear un mensaje específico para exportación exitosa del **Incident Board (Antiguo)** en reemplazo o complemento de `MSG-TIC-009` (que hoy dice *"reporte de tickets"*), así como el mensaje de error ante timeout o fallo de generación de archivo.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Histórica `Incident Board (Antiguo)` con Botón `Descargar detalle`
* **Archivo local:** [`assets/soporte_incident_board_listado_ticketera.png`](assets/soporte_incident_board_listado_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla **Incident Boards > Listado** dentro de **Soporte > Incident Board(Antiguo)** con el botón **Descargar detalle** ubicado en la esquina superior derecha de la tarjeta de resultados. La tabla exhibe el universo histórico de `8,245` resultados paginados de 10 en 10 y las columnas base que se reflejan en el reporte exportado.
* **Comportamiento esperado en el nuevo sistema:** Mantener visible y accesible la acción **Descargar detalle** respetando la búsqueda y filtros activos, exportando las 17 columnas oficiales en formato tabular (`Excel` / `CSV`) dentro del estándar visual corporativo.

### Referencia Visual 02: Panel Desplegable de los 6 Filtros que Acotan el Reporte Exportado
* **Archivo local:** [`assets/soporte_incident_board_filtros_ticketera.png`](assets/soporte_incident_board_filtros_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel flotante **Filtros** con la opción **Resetear los filtros** y los 6 criterios desplegables (`Modulo`, `Panel`, `Estado`, `Estado Issue`, `Tipo Observación` y `Coder Asignado`) cuyos valores activos determinan el subconjunto exacto de registros que descargará el botón **Descargar detalle**.
* **Comportamiento esperado en el nuevo sistema:** Garantizar consistencia exacta entre los registros mostrados en la grilla según los filtros aplicados y las filas incluidas en el archivo exportado.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se define un modal de selección de formato (`Excel` / `CSV`), delimitador o estado de progreso de descarga.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/ticket-legacy/gi-incidents`  
- **Jira / Ticket Origen:** `HL-TIC-005 / HU-TIC-016`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/exportacion_historico_incident_board.md`](../../02_contexto/flujos/ticketera/exportacion_historico_incident_board.md) (`FLUJO-TIC-SOP-HIST-INCIDENT-EXPORT`).  
- **Flujo Relacionado (Bandeja Base):** [`02_contexto/flujos/ticketera/consulta_historica_incident_board.md`](../../02_contexto/flujos/ticketera/consulta_historica_incident_board.md) (`FLUJO-TIC-SOP-HIST-INCIDENT-BOARD`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 16, `HU-TIC-016`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-015`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`).
