---
id: HU-PAN-014
title: Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-013
  - HU-PAN-010
  - HU-PAN-012
applicable_business_rules:
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-020
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-13  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-014`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-003`: Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas).*
- **Título de la Historia:** Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las vistas del sistema actual).*
- **Módulo Funcional:** Gestión de Obra / Bandeja Validación de Obras  
  *(✅ Módulo indicado en la consola operativa de validación de obras).*
- **Rol de Usuario (Como):**  
  - Como **Validador Técnico / Gestor Pangea**: Para auditar en profundidad la composición física y económica de las obras en pre-liquidación técnica antes de su pase a liquidado definitivo, inspeccionando el desglose tabular de todas las partidas de mano de obra por orden de pedido con sus cantidades efectivas y no efectivas reconocidas, así como revisar las anotaciones u observaciones técnicas registradas en bandeja sobre el expediente.  
  - Como **Empresa Colaboradora (EECC)**: Para verificar la valorización de sus partidas ejecutadas de mano de obra asociadas a sus órdenes de pedido en la obra, constatando los volúmenes computados como efectivos y no efectivos, y consultando las razones u observaciones registradas por la supervisión técnica en bandeja, garantizando absoluta transparencia e inmutabilidad documental.  
  - Como **Auditor Técnico / Jefatura de Obra**: Para realizar la fiscalización integral de las cubicaciones ejecutadas, asegurando que las partidas baremadas coincidan con los términos contractuales y que las observaciones emitidas durante la revisión queden custodiadas sin riesgo de alteración o borrado accidental.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer de dos componentes modales especializados de auditoría técnica accesibles directamente desde las filas de la Bandeja de Validación de Obras (`HU-PAN-013`): primero, un modal de Detalle General de partidas que despliegue de forma paginada y estructurada la totalidad de partidas de Mano de Obra vinculadas a las órdenes de pedido vigentes de la obra, detallando para cada fila el número correlativo, código de obra, código de orden de pedido, código de partida, descripción formal de la actividad, factor de baremo técnico, precio unitario contractual, volumen planificado, volumen ejecutado efectivo real reconocido, volumen ejecutado no efectivo y el monto total valorizado en Soles; segundo, un modal de Observación de validación que despliegue en un contenedor de solo lectura el texto íntegro del comentario técnico registrado en bandeja sobre la obra, identificando en la cabecera el código de la obra auditada, o mostrando un mensaje informativo claro en caso de que no registre observaciones históricas; asegurando que ambas consultas operen bajo un esquema 100% de solo lectura e idempotente, y excluyendo de manera terminante cualquier botón o funcionalidad operativa legacy de edición de cotizaciones, modificación de partidas, alteración de cantidades o formulario de guardado y edición de observaciones.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Brindar una auditoría técnica precisa, transparente e inalterable sobre la ejecución física y económica de las obras pre-liquidadas, permitiendo a los validadores y contratistas conciliar las cubicaciones efectivas frente a las planificadas y comprender las observaciones de revisión sin permitir modificaciones no autorizadas ni escrituras secundarias en el repositorio histórico.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En los proyectos de infraestructura de telecomunicaciones de PangeaCo (despliegue de red FTTH y cableado de edificios), la fase de pre-liquidación técnica requiere una revisión minuciosa antes de autorizar la liquidación y el cierre definitivo de la obra. En esta etapa, el validador técnico y la empresa contratista necesitan auditar partida por partida los trabajos de mano de obra ejecutados en campo, diferenciando las unidades que fueron reconocidas efectivamente de aquellas no efectivas o no computables, y cruzando estos valores con el baremo y el precio pactado para certificar que el importe total de la orden de pedido corresponda a la realidad operativa. Asimismo, durante el circuito de revisión, los gestores suelen asentar observaciones técnicas en bandeja que sustentan hallazgos o salvedades sobre el expediente. En el sistema anterior (legacy), estas funciones estaban accesibles mediante botones en la grilla ("Ver detalle antes de validar" y "Observación"), pero convivían con controles operativos de mutación: el modal de detalle permitía invocar formularios de edición de cotizaciones ("ACTUALIZAR PARTIDAS") y el modal de observación incluía un botón activo de "Aceptar" para registrar o sobrescribir el texto. Para la migración al nuevo sistema, estos modales se transforman en consolas de auditoría histórica 100% de solo lectura e idempotentes, garantizando el acceso a las partidas efectivas y a las observaciones sin riesgos de alteración accidental ni efectos secundarios en los registros de la base de datos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario accede a la Bandeja de Validación de Obras (`HU-PAN-013`) desde el menú de navegación institucional o desde la consulta de Itemplans (`HU-PAN-007`). En la grilla tabular de validación, localiza la obra en estado pre-liquidado que desea auditar y pulsa el botón con ícono de ojo para abrir el modal de "Detalle General" de partidas, o el botón con ícono de nota para abrir el modal de "Observación".
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar el desglose de partidas y corroborar las cantidades efectivas/no efectivas o dar lectura a la observación técnica registrada, el usuario cierra el modal mediante el botón "Cerrar" o el control superior de cierre, regresando a la grilla de la bandeja para continuar con la auditoría de otras obras, descargar evidencias de pruebas o actas, o invocar los modales transversales de Evidencias de Campo (`HU-PAN-010`) y Bitácora de Situaciones (`HU-PAN-012`).
- **Premisa de Estado Operativo:**  
  Los modales de Detalle General y Observación están disponibles para las obras pre-liquidadas listadas en la Bandeja de Validación (`HU-PAN-013`). La consulta de partidas de mano de obra expone únicamente las órdenes de pedido vigentes, excluyendo órdenes canceladas o anuladas (`RN-PAN-006`). La visualización está estrictamente sujeta a la gobernanza multitenant por Empresa Colaboradora (`RN-GLO-002`), donde las contratas solo acceden a las partidas y observaciones de sus propias obras. Toda interacción en ambos modales es estrictamente de solo lectura (`RN-PAN-005`), garantizando cero mutaciones en el repositorio de datos.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_validacion_obras.md`](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera de Modal: "Detalle General"** | Título principal de ventana modal | **Sí** | Despliega el título centrado "Detalle General" junto al botón de cierre en la esquina superior derecha. | ✅ Dato entregado. |
| **Columna "Nro" (Detalle Partidas)** | Columna tabular / Correlativo numérico | **Sí** | Muestra el número secuencial ascendente (1, 2, 3...) de cada partida dentro de la tabla. | ✅ Dato entregado. |
| **Columna "Itemplan" (Detalle Partidas)** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código formal de 13 caracteres de la obra auditada (ej. `22-2130726983`). | ✅ Dato entregado. |
| **Columna "Código PO" (Detalle Partidas)** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código de la Orden de Pedido a la cual pertenece la partida (ej. `2022-211300233`). | ✅ Dato entregado. |
| **Columna "Código Partida" (Detalle Partidas)** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código técnico estandarizado de la partida (ej. `PQT-INTEGRAL-12`). | ✅ Dato entregado. |
| **Columna "Partida" (Detalle Partidas)** | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción formal de la actividad de mano de obra asignada (ej. `CABLEADO DE EDIFICIOS TIMBRADO`). | ✅ Dato entregado. |
| **Columna "Baremo" (Detalle Partidas)** | Columna tabular / Valor numérico decimal | **Sí** | Muestra el factor de baremo técnico pactado para la actividad (formato decimal con dos dígitos, ej. `1.00`). | ✅ Dato entregado. |
| **Columna "Precio" (Detalle Partidas)** | Columna tabular / Valor monetario decimal | **Sí** | Muestra el preciario unitario asignado a la partida según contrato (formato decimal, ej. `115.00`). | ✅ Dato entregado. |
| **Columna "Cantidad" (Detalle Partidas)** | Columna tabular / Valor numérico decimal | **Sí** | Muestra la cantidad final planificada o presupuestada para la partida (formato decimal con dos dígitos, ej. `15.00`). | ✅ Dato entregado. |
| **Columna "Cantidad Ejec. Efectiva" (Detalle Partidas)** | Columna tabular / Valor numérico decimal | **Sí** | Muestra el volumen ejecutado efectivo reconocido en obra. Prioriza la cantidad efectiva editada/ajustada si existe, o en su defecto la cantidad efectiva base registrada (`RN-PAN-020`). | ✅ Dato entregado. |
| **Columna "Cantidad Ejec. No Efectiva" (Detalle Partidas)** | Columna tabular / Valor numérico decimal | **Sí** | Muestra el volumen ejecutado reportado como no efectivo o no computable para liquidación (ej. `0.00`). | ✅ Dato entregado. |
| **Columna "Total" (Detalle Partidas)** | Columna tabular / Valor monetario en Soles | **Sí** | Muestra el importe total valorizado de la partida en Soles, calculado como `Baremo * Precio * Cantidad Final` redondeado a dos decimales (`RN-PAN-004`). | ✅ Dato entregado. |
| **Buscador y Paginador Interno de Partidas** | Controles de filtrado y navegación tabular | No | Permite buscar términos específicos dentro de la tabla de partidas y navegar entre bloques de registros en tablas extensas. | ✅ Dato entregado. |
| **Botón de Cierre de Modal (Detalle General)** | Botón secundario / Control de cierre | **Sí** | Permite cerrar la ventana modal de Detalle General y retornar a la vista de la bandeja sin alterar el estado. | ✅ Dato entregado. |
| **Estado Vacío de Partidas de Mano de Obra** | Contenedor centrado con mensaje de aviso | No | Se despliega en la tabla si la obra seleccionada no registra órdenes de pedido ni partidas de mano de obra (`MSG-PAN-021`). | ✅ Dato entregado. |
| **Cabecera de Modal: "OBSERVACIÓN"** | Título principal de ventana modal | **Sí** | Despliega el título "OBSERVACIÓN" acompañado de forma destacada por el código de la obra consultada (ej. `OBSERVACIÓN 22-2130726983`). | ✅ Dato entregado. |
| **Área de Texto: Descripción de Observación** | Área de texto (Textarea) de solo lectura | **Sí** | Expone el texto íntegro de la observación técnica registrada sobre la obra durante su revisión en bandeja. Presenta fondo inmutable y barra de desplazamiento vertical si el texto excede la capacidad visual. | ✅ Dato entregado. |
| **Estado Vacío de Observación de Validación** | Microtexto informativo en contenedor | No | Se despliega en el área de observación si la obra seleccionada no registra comentarios u observaciones históricas (`MSG-PAN-022`), informando que la obra no registra observaciones. | ✅ Dato entregado. |
| **Botón "Cerrar" (Modal Observación)** | Botón secundario | **Sí** | Permite cerrar la ventana modal de Observación y retornar a la bandeja de validación. | ✅ Dato entregado. |
| **Control de Acceso Multitenant por Contrata (EECC)** | Validación transparente de seguridad | **Sí** | Restringe la consulta de partidas y observaciones únicamente a las obras asignadas a la empresa colaboradora del usuario autenticado (`RN-GLO-002`). | ✅ Dato entregado. |
| **Inmutabilidad Estricta y Cero Efectos Secundarios** | Invariante de arquitectura de lectura | **Sí** | La consulta de partidas y la lectura de observaciones son 100% de solo lectura e idempotentes (`RN-PAN-005`), suprimiendo controles de edición y garantizando cero mutaciones en la base de datos. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botón "Aceptar" y acción operativa de guardado o modificación de observaciones en el modal de observación.
> - Campo de texto editable para redacción o modificación de observaciones técnicas de validación.
> - Botón "Editar Cotización" y ventana modal para actualizar partidas o cotizaciones de órdenes de pedido.
> - Controles interactivos para selección, modificación o reemplazo de kits de partidas de órdenes de pedido.
> - Edición interactiva de cantidades ejecutadas efectivas, no efectivas o finales en la grilla de partidas.
> - Casillas interactivas de verificación o controles de validación individual de partidas de mano de obra.
> - Botón "Validar Itemplan" y modal de confirmación para ejecutar el pase operativo de nivel de validación técnica.
> - Botón "Rechazar Itemplan", captura de motivo de quiebre y retroceso operativo de la obra a "En Obra".
> - Botón "Cargar Acta" y formulario de carga para subida de actas oficiales de obra.
> - Zona de arrastre de archivos y botón "Guardar" para adjuntar nuevas evidencias fotográficas o comprimidas.
> - Grilla principal de la Bandeja de Validación de Obras, especificada formalmente en la historia hermana `HU-PAN-013`.
> - Reutilización de modales transversales de Evidencias de Campo (`HU-PAN-010`), Bitácora de Situaciones (`HU-PAN-012`) y Estaciones/PO (`HU-PAN-009`).
> - Efectos secundarios de escritura o actualización silenciosa de registros en la base de datos durante la consulta.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-004`** | **Valorización Diferenciada de Orden de Pedido por Área (`MO`)** | En la consulta de partidas de Mano de Obra (`MO`), el sistema exhibe Partida, Baremo, Precio, Cantidad Final y Total valorizado calculado como `Baremo * Precio * Cantidad Final`. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La apertura de los modales de Detalle General y Observación es 100% de solo lectura e idempotente; bajo ninguna circunstancia debe disparar mutaciones de estado, registros de auditoría silenciosos ni escrituras en la base de datos. | ✅ Validado. |
| **`RN-PAN-006`** | **Consolidación de Costo Total en Validación Excluyendo POs Canceladas** | El desglose de partidas de mano de obra incluye únicamente aquellas órdenes de pedido vigentes del Itemplan, descartando de forma estricta las órdenes que se encuentren en estado cancelado o anulado. | ✅ Validado. |
| **`RN-PAN-020`** | **Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación de Obra** | Desglosa de forma consolidada las partidas de Mano de Obra (`MO`) con sus cantidades planificadas, efectivas reconocidas y no efectivas computadas, y expone el comentario u observación técnica de bandeja en modo de solo lectura, suprimiendo controles de edición de cotizaciones y formularios de guardado. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, la consulta se filtra automáticamente para exhibir únicamente las partidas y observaciones correspondientes a las obras asignadas a su empresa. Los roles centrales de supervisión y auditoría disponen de visibilidad integral. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica (los modales son interfaces de visualización y auditoría histórica de solo lectura que no efectúan transacciones de guardado ni mutaciones de datos).
- **Mensaje de Confirmación (Modal):** No aplica (operación de consulta y lectura directa sin efectos secundarios).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-021`: *"La obra seleccionada no registra órdenes de pedido ni partidas de mano de obra en el repositorio histórico."* (Estado vacío informativo cuando la obra consultada no presenta órdenes de mano de obra ni partidas asociadas).
  - `MSG-PAN-022`: *"La obra seleccionada no registra observaciones técnicas de validación en el repositorio histórico."* (Estado vacío informativo en el modal de observación cuando la obra no cuenta con anotaciones registradas en bandeja).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* (Denegación por control de seguridad multitenant por contrata o rol insuficiente).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* (Alerta por degradación de conectividad o demora en respuesta del servidor).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de visualización, estados vacíos y restricciones de seguridad.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Validación de Obras y Acceso a Modales de Auditoría As-Is
* **Archivo local:** [`assets/listado_bandeja_validacion_gestion_obra_pangeaco.png`](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la Bandeja de Validación de Obras del sistema legacy. En la columna "Acción", se identifican los botones correspondientes a los dos componentes de auditoría de esta historia: el botón con ícono de ojo ("Ver detalle antes de validar") que invoca el modal de Detalle General de Partidas por PO con cantidades efectivas y no efectivas, y el botón con ícono de nota/búsqueda ("Observación") que invoca el modal de lectura de observaciones técnicas registradas en bandeja. Asimismo, se aprecian las columnas operativas de Itemplan, Obra Madre, Subproyecto, EECC, Estado de Nivel y Monto Total consolidado.
* **Comportamiento esperado en el nuevo sistema:**  
  Replicar los accesos de apertura modal desde la fila de la grilla en la arquitectura To-Be, garantizando que ambos modales se desplieguen en modo 100% de solo lectura: el modal de Detalle General presentando la tabla de partidas con cantidades efectivas y no efectivas sin botones de edición de cotización, y el modal de Observación exhibiendo el comentario técnico registrado sin campos editables ni botón de "Aceptar".

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de los modales de Detalle General y Observación si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual:** `/dashboard/getValidacionObraInter`  
- **Jira / Ticket Origen:** `REQ-PAN-003 / HU-PAN-014`  
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial Vinculado:** [`02_contexto/flujos/pangeaco/consulta_validacion_obras.md`](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)  
- **Matriz de Dominio PangeaCo:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv)  
- **Catálogo de Glosario del Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md)  
- **Historia Pre-requisito (Bandeja de Validación):** [`04_borradores/HU-PAN-013/HU-PAN-013-input.md`](../HU-PAN-013/HU-PAN-013-input.md)  
- **Historia Pre-requisito (Evidencias de Campo):** [`04_borradores/HU-PAN-010/HU-PAN-010-input.md`](../HU-PAN-010/HU-PAN-010-input.md)  
- **Historia Pre-requisito (Bitácora de Situaciones):** [`04_borradores/HU-PAN-012/HU-PAN-012-input.md`](../HU-PAN-012/HU-PAN-012-input.md)  
