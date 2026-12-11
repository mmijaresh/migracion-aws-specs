---
id: HU-PAN-008
title: Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-014
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-11  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-008`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Control de Despliegue**: Para inspeccionar la línea de tiempo inmutable y la cronología completa de transiciones de estado experimentadas por cualquier obra hija (Itemplan) a nivel nacional, auditando qué usuario registró cada cambio, en qué fecha y hora exacta, y revisando los motivos o comentarios consignados.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para auditar el historial de estados de las obras hijas asignadas a su contrata, verificando cuándo ingresaron a obra, cuándo pasaron a liquidado, terminado o certificado, y corroborar las observaciones técnicas registradas por la supervisión ante eventuales devoluciones o reprocesos.  
  - Como **Auditor de Operaciones / Control Financiero**: Para fiscalizar la conformidad y el cumplimiento del ciclo de vida de la obra hija, validando la secuencia estricta de transiciones, la no existencia de saltos arbitrarios o no autorizados, y analizando los motivos de cancelación u observaciones críticas con fines de cumplimiento y rendición de cuentas, sin facultades de alteración operativa.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Disponer de una ventana modal interactiva e inmutable, disparada desde la columna de acciones de la bandeja principal de consulta de obras hijas, que exhiba en orden cronológico ascendente (desde el estado inicial REGISTRADO hasta el estado más reciente) la relación completa de transiciones de estado experimentadas por el Itemplan Hijo seleccionado, visualizando el estado alcanzado, la fecha y hora de registro, el nombre o identificador del usuario responsable, el motivo de la transición (estandarizado con un guion '-' cuando no aplique causal formal) y los comentarios u observaciones detalladas registradas, disponiendo de paginación ligera de 10 registros por página y un mecanismo de cierre rápido para retornar a la bandeja de origen sin perder el contexto ni los filtros de búsqueda aplicados.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Garantizar la total transparencia, gobernanza y trazabilidad forense del avance operativo de cada obra hija en AWS, asegurando evidencia inmutable del responsable y momento exacto de cada cambio operativo bajo una arquitectura 100% de solo lectura, previniendo manipulaciones indebidas y facilitando la resolución expedita de controversias contractuales o auditorías de certificación.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de despliegue de telecomunicaciones de PangeaCo, cada obra hija (`Itemplan`) representa una intervención técnica elemental en campo (ej. cableado de edificios o tendido de fibra óptica) que atraviesa un ciclo de vida compuesto por múltiples estados sucesivos (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO` o `CANCELADO`), admitiendo incluso retornos entre fases durante la revisión técnica (como observaciones en liquidación que devuelven la obra a ejecución en campo). Para fines de control de gestión, auditoría interna y fiscalización operativa con las contratas, es indispensable contar con una bitácora histórica e inalterable que registre cada evento de cambio de estado. En la migración a AWS, esta funcionalidad se concibe como una ventana modal desacoplada de solo lectura, que permite a los supervisores, contratas y auditores consultar en segundos la línea de tiempo histórica de cualquier obra hija, identificando con precisión cronológica al autor y las razones de cada transición sin riesgo alguno de alteración de registros pasados ni recargas innecesarias de la bandeja principal.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los resultados en la bandeja principal de Consulta de Itemplan (`HU-PAN-007`). En la grilla tabular, localiza la obra hija a auditar y presiona el botón de acción con ícono de lupa ("Ver Log") ubicado en la columna de acciones de la fila correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la línea de tiempo de transiciones, marcas temporales, usuarios y comentarios, el usuario presiona el botón "Cerrar" (o el ícono 'X' de cabecera) para cerrar la ventana modal y retornar a la bandeja principal de obras hijas (`HU-PAN-007`), manteniendo intactos la paginación y los filtros previamente configurados. Alternativamente, puede continuar la auditoría de la misma obra hija accediendo a los otros modales de acción rápida (Estaciones y Órdenes de Pedido `HU-PAN-009`, Evidencias de Campo `HU-PAN-010`) o navegar hacia la vista de Detalle Individual con mapa interactivo (`HU-PAN-011`).
- **Premisa de Estado Operativo:**  
  La consulta del log de estados está habilitada para cualquier obra hija histórica sin importar su estado operativo actual. Toda obra hija se audita bajo la premisa de vinculación unívoca a su Obra Madre rectora (`RN-PAN-001`). Por política de segregación multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora (`EECC`) solo pueden abrir y visualizar el historial de obras hijas asignadas a su propia contrata, mientras que los perfiles centrales de Pangea, supervisión y auditoría cuentan con visibilidad nacional completa. La operación es estrictamente de solo lectura e inmutable (`RN-PAN-005` y `RN-PAN-014`). Si por alguna inconsistencia histórica la obra no registrara eventos de transición en la bitácora, el modal se abre exhibiendo un mensaje informativo de lista vacía (`MSG-PAN-010`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Bandeja: Botón "Ver Log"** | Botón de acción (ícono de lupa) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-007`). Al pulsarlo, solicita los registros históricos y abre la ventana modal de log de estados de la obra hija seleccionada. | ✅ Dato entregado. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija "LOG DE ESTADOS" en tipografía destacada centrada en la barra superior. | ✅ Dato entregado. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo "ItemPlan: " seguido del código identificador de 13 caracteres de la Obra Hija consultada (ej. `ItemPlan: 22-2111100462`). | ✅ Dato entregado. |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la esquina superior derecha de la cabecera del modal. Cierra la ventana y devuelve el foco a la fila correspondiente de la bandeja principal. | ✅ Dato entregado. |
| **Grilla: Columna ESTADO** | Etiqueta informativa (Badge de color) | Solo lectura | Muestra la denominación textual del estado operativo alcanzado por la obra hija en cada evento histórico (ej. `REGISTRADO`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`), formateado con colores distintivos según la fase. | ✅ Dato entregado. |
| **Grilla: Columna FECHA** | Texto de fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta en que se registró la transición de estado en el sistema (ej. `2025-03-26 11:00:14`, `2025-03-27 14:30:35`). | ✅ Dato entregado. |
| **Grilla: Columna USUARIO** | Texto en mayúsculas | Solo lectura | Muestra el identificador o nombre de usuario del operador, supervisor o validador que efectuó o autorizó la transición de estado (ej. `LPARODI`, `IPORTOCARRERO2`, `DARIOU`, `SGRANDE`, `JVASQUEZ2`). | ✅ Dato entregado. |
| **Grilla: Columna MOTIVO** | Texto descriptivo | Solo lectura | Muestra el motivo o causal formal de la transición cuando aplique (ej. motivos de cancelación administrativa o causales de devolución). En el sistema legacy se presentaba vacía para transiciones regulares; en el nuevo sistema se estandariza mostrando un guion (`-`) cuando no aplique causal formal para mantener la uniformidad visual de la grilla. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Grilla: Columna COMENTARIO** | Texto descriptivo / Observaciones | Solo lectura | Exhibe el comentario, detalle u observación libre ingresada por el usuario durante la transición (ej. `"CERTIFICADO OC"`, `"cancelado por pedido."`, `"GENERACIÓN DE VR - PEDIDO CARLOS ALVAREZ"`). Si no se ingresó comentario, se visualiza un guion (`-`). | ✅ Dato entregado. |
| **Grilla: Ordenamiento Cronológico** | Mecanismo de presentación | Solo lectura | Las transiciones se presentan ordenadas cronológicamente de forma ascendente (desde el estado inicial `REGISTRADO` hasta el estado más reciente) para reflejar la evolución natural del ciclo de vida de la obra hija. | ✅ Dato entregado (`RN-PAN-014`). |
| **Grilla: Paginación Interna del Modal** | Controles de paginación tabular | No | Incorpora paginación ligera en la tabla del modal configurada a **10 registros por página**, incluyendo selector de página y controles de avance/retroceso para optimizar la visualización cuando existan múltiples transiciones y reprocesos históricos. | ✅ Dato entregado (`RN-GLO-001`). |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Ubicado en la barra inferior del modal. Cierra la ventana y devuelve el foco a la bandeja de consulta de origen. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Formulario o controles interactivos para forzar cambios manuales de estado de la obra hija.
> - Edición, modificación o eliminación de registros históricos de transiciones pasadas (el log es 100% inmutable).
> - Campos o modales para agregar comentarios, notas o bitácoras extemporáneas sobre transiciones ya concluidas.
> - Botón y modal de "Cancelar Itemplan" con carga de sustento en archivo comprimido y selección de motivo de anulación (funcionalidad transaccional legacy excluida por política de solo lectura).
> - Botón y acción de "Mandar a diseño" con actualización directa sobre el estado del plan (funcionalidad transaccional legacy excluida).
> - Contenido interno y comportamiento del modal de Estaciones y Detalle de PO (`HU-PAN-009`).
> - Contenido interno y descarga de archivos del modal de Evidencias de Campo (`HU-PAN-010`).
> - Navegación hacia la Ficha de Detalle Individual, mapa interactivo y pestañas de ciclo de vida (`HU-PAN-011` y `HU-PAN-012`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | El log de estados audita exclusivamente el ciclo de vida operativo de la entidad Obra Hija (`YY-XXXXXXXXXX`). La cabecera expone de forma inequívoca el código de la obra hija consultada y no mezcla eventos de obras madre ni de otros dominios. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura del modal de log de estados, la navegación por sus páginas y el cierre de la ventana son operaciones 100% de solo lectura e idempotentes. Queda terminantemente prohibida cualquier mutación o efecto secundario en base de datos al consultar el historial. | ✅ Validado. |
| **`RN-PAN-014`** | **Trazabilidad Cronológica de Transición de Estados del Itemplan Hijo** | El modal de Log de Estados del Itemplan Hijo presenta la cronología inalterable de transiciones de estado ordenadas de forma ascendente (desde el estado inicial `REGISTRADO` hasta el estado más reciente), exponiendo el estado alcanzado, la estampa temporal exacta, el usuario responsable, el motivo estandarizado (o guion '-' cuando no aplique causal formal) y los comentarios u observaciones registradas, con soporte de paginación ligera y sin permitir mutaciones ni efectos secundarios sobre la base de datos. | ✅ Validado. |
| **`RN-GLO-001`** | **Paginación y Carga Eficiente de Datos en Grillas Tabulares** | La grilla del modal implementa controles de paginación ligera a 10 registros por página para optimizar la visualización y usabilidad en obras con múltiples eventos y reprocesos históricos. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que el Itemplan Hijo pertenezca a su contrata antes de desplegar el log de estados. Los usuarios con perfiles de supervisión central (Gestor Pangea, Administrador, Auditoría) acceden al historial de cualquier obra hija a nivel nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación de guardado por ser una pantalla 100% de consulta y visualización de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica confirmaciones transaccionales en alcance de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-010`: *"El Itemplan seleccionado no registra transiciones de estado en la bitácora histórica."* (Mensaje informativo en el cuerpo del modal cuando la consulta de log no retorna registros).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal As-Is de Log de Estados del Itemplan Hijo
* **Archivo local:** [`assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png`](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la interfaz legacy en producción que exhibe la ventana modal "LOG DE ESTADOS" para el Itemplan Hijo consultado. Se visualiza la cabecera degradada con el título y código de obra (`ItemPlan: 22-2111100462`), el botón de cierre 'X', la tabla con 5 columnas estructuradas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`), los estados históricos listados con marcas de tiempo cronológicas (`REGISTRADO`, `EN OBRA`, `CANCELADO`), nombres de usuario en mayúsculas, columna de motivo y observaciones registradas, finalizando con el botón `Cerrar` al pie.
* **Comportamiento esperado en el nuevo sistema:**  
  Implementar el modal en Angular 17+ con diseño responsivo, controles de paginación ligera a **10 registros por página**, orden cronológico ascendente por defecto (desde el estado inicial `REGISTRADO` hasta el actual), estandarización de celdas sin motivo formal mediante un guion (`-`) e insignias de estado acordes al Design System corporativo, garantizando una visualización limpia e inmutable de la auditoría histórica.

### Referencia Visual 02: Bandeja Principal de Consulta de Itemplan y Disparador de Log de Estados
* **Archivo local:** [`assets/listado_gestion_obra_pangeaco.png`](assets/listado_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la bandeja principal de Consulta de Itemplan que muestra en la primera columna de la grilla tabular los botones de acción rápida, destacando el ícono de lupa ("Ver Log") utilizado como disparador para abrir la ventana modal de log de estados de la obra hija seleccionada.
* **Comportamiento esperado en el nuevo sistema:**  
  Conservar el disparador visual mediante un botón accesible e intuitivo en la columna de acciones de la bandeja de obras hijas.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockups To-Be en Figma que ilustren el diseño adaptativo del modal en Angular 17+ con los componentes oficiales del Design System corporativo y la línea de tiempo o grilla de auditoría.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/getConsulta`  
- **Jira / Ticket Origen:** `HL-PAN-002 / REQ-PAN-008`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 8, `HU-PAN-008`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  

