---
id: HU-PAN-009
title: Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-015
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-009`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Control de Costos**: Para consultar las estaciones técnicas configuradas en el Itemplan Hijo (Fibra Óptica), visualizando de forma paralela las Órdenes de Pedido asociadas, discriminando entre Materiales y Mano de Obra, y revisando el desglose valorizado de partidas y materiales baremados.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para revisar el estatus operativo, el historial de transiciones y el detalle de las órdenes de pedido correspondientes a las obras asignadas a su contrata.  
  - Como **Auditor Técnico / Supervisor de Obra**: Para fiscalizar la consistencia entre las partidas baremadas o materiales registrados en la orden de pedido frente al costo total valorizado, verificando la bitácora inmutable de transiciones históricas.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer de una interfaz modal interactiva que, al ser invocada desde la fila de un Itemplan Hijo en la bandeja principal de consulta mediante la acción "Ver Estaciones", permita visualizar la estación técnica (Fibra Óptica) y presente dos paneles paralelos diferenciados: uno para Órdenes de Pedido de Materiales y otro para Órdenes de Pedido de Mano de Obra; dentro de cada panel, presentar las órdenes en formato de tarjetas colapsables que expongan el código de la orden, la insignia de estado operativo, la Empresa Colaboradora responsable y el monto total en Soles; y que, mediante la acción "Ver Detalle", permita desplegar un modal secundario con dos pestañas de solo lectura: la pestaña "LOG PO" (con la cronología inmutable de estados: Estado, Fecha y Usuario registrador) y la pestaña "DETALLE" (con la tabla de partidas baremadas para Mano de Obra o la tabla de materiales para Materiales, calculando subtotales y total general en Soles), garantizando un entorno 100% de solo lectura sin botones de edición, cancelación ni recálculo.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Garantizar la transparencia técnico-económica y la auditoría rápida del presupuesto operativo asignado a cada obra hija, permitiendo desglosar los costos por tipo de recurso (materiales vs. mano de obra) y verificar la evolución histórica de cada orden de pedido sin riesgo de alteraciones accidentales en los datos contractuales.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Dentro del modelo de despliegue de telecomunicaciones de PangeaCo, cada obra hija representa la unidad elemental de trabajo en campo (ej. el cableado vertical y horizontal de un edificio residencial o comercial). Las intervenciones se agrupan en estaciones técnicas especializadas, siendo la estación principal la de Fibra Óptica. Bajo dicha estación se generan y ejecutan Órdenes de Pedido, las cuales constituyen la unidad presupuestaria y operativa del proyecto. Las órdenes de pedido se dividen estrictamente en dos naturalezas: Materiales, que cubren insumos físicos como cables drop, splitters y conectores; y Mano de Obra, que cubren actividades de instalación y tendido valorizadas mediante partidas baremadas (`Baremo * Preciario * Cantidad`). En el sistema actual, los gestores y supervisores necesitan inspeccionar rápidamente las órdenes de una obra para corroborar montos, estados de aprobación y partidas ejecutadas. En la migración a AWS, esta funcionalidad se traslada como un visor de auditoría rápida de solo lectura, erradicando por completo los flujos mutativos del sistema legacy (edición de cantidades, adición de partidas y cancelación de órdenes).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra ubicado en la Bandeja Principal de Consulta Server-Side de Itemplans Hijos (`HU-PAN-007`), habiendo aplicado filtros o localizado una obra específica. En la columna de "Acciones", localiza la fila deseada y hace clic sobre el botón de ícono de almacén con el tooltip **"Ver Estaciones"**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez revisadas las estaciones y desglosadas las órdenes de pedido, el usuario cierra las ventanas modales mediante los controles de cierre y puede continuar navegando en la bandeja principal, o bien pulsar **"Ingresar"** para consultar la Ficha Integral de Detalle de Obra y Mapa Georreferenciado (`HU-PAN-011`), o **"Evidencia"** para consultar y descargar los respaldos fotográficos de la obra (`HU-PAN-010`).
- **Premisa de Estado Operativo:**  
  La consulta de estaciones y órdenes de pedido está disponible para obras hijas en cualquier estado de su ciclo de vida (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`). Si una obra no registra órdenes de pedido generadas en la estación (por encontrarse en etapas tempranas como diseño preliminar), los paneles de Materiales y Mano de Obra se presentan en estado vacío con el mensaje informativo `MSG-PAN-011`. En caso de usuarios con perfil de Empresa Colaboradora, solo se visualizan las órdenes de pedido correspondientes a su razón social asignada (`RN-GLO-002`). Toda la navegación es estrictamente inmutable y de solo lectura (`RN-PAN-005`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Disparador: Botón "Ver Estaciones"** | Botón de ícono (Almacén) | **Sí** | Ubicado en la columna Acción de la bandeja principal. Al pulsarlo, abre la ventana modal de Estaciones de la obra hija seleccionada. | ✅ Dato entregado. |
| **Modal Estaciones: Título y Subtítulo** | Encabezado modal informativo | **Sí** | Muestra el texto "ESTACIONES" y debajo el código de la obra hija en formato "ItemPlan: {codigo_obra}". | ✅ Dato entregado. |
| **Modal Estaciones: Selector de Estación** | Pestaña / Botón de selección | **Sí** | Permite alternar entre las estaciones técnicas asociadas a la obra. Por defecto se presenta seleccionada la estación técnica principal (ej. Fibra Óptica "FO"). | ✅ Dato entregado. |
| **Modal Estaciones: Contenedor Materiales (MAT)** | Panel contenedor de tarjetas | **Sí** | Columna izquierda que agrupa la totalidad de Órdenes de Pedido de naturaleza Materiales vinculadas a la estación. | ✅ Dato entregado (`RN-PAN-015`). |
| **Modal Estaciones: Contenedor Mano de Obra (MO)** | Panel contenedor de tarjetas | **Sí** | Columna derecha que agrupa la totalidad de Órdenes de Pedido de naturaleza Mano de Obra vinculadas a la estación. | ✅ Dato entregado (`RN-PAN-015`). |
| **Tarjeta PO: Cabecera Colapsable** | Barra de título interactiva | **Sí** | Expone el código identificador de la orden y su estado operativo (ej. "2022-211300021 - Aprobado"), con fondo coloreado distintivo según el estado. Al hacer clic, expande o colapsa el cuerpo de la tarjeta. | ✅ Dato entregado. |
| **Tarjeta PO: Empresa Colaboradora** | Texto informativo (Etiqueta y valor) | **Sí** | Muestra la etiqueta "EECC :" y debajo la razón social de la contrata ejecutora asignada a la orden. | ✅ Dato entregado. |
| **Tarjeta PO: Estado Operativo** | Texto informativo (Etiqueta y valor) | **Sí** | Muestra la etiqueta "ESTADO :" y debajo el nombre del estado actual de la orden (ej. Registrado, Aprobado, Liquidado, Validado, Certificado, Cancelado). | ✅ Dato entregado. |
| **Tarjeta PO: Monto Total** | Texto numérico monetario | **Sí** | Muestra la etiqueta "MONTO :" y debajo el importe total valorizado en formato decimal con dos decimales (ej. "586.80"). | ✅ Dato entregado. |
| **Tarjeta PO: Botón "Ver Detalle"** | Botón secundario con ícono de ojo | **Sí** | Ubicado en el pie de la tarjeta de la orden. Al pulsarlo, abre la ventana modal secundaria de Detalle de PO para la orden seleccionada. | ✅ Dato entregado. |
| **Modal Estaciones: Estado Vacío** | Contenedor con mensaje informativo | No | Si la estación no registra órdenes de pedido en ninguna de sus áreas, muestra el mensaje oficial `MSG-PAN-011`. | ✅ Dato entregado. |
| **Modal Estaciones: Botón Cerrar ("X")** | Botón de ícono (Cerrar) | **Sí** | Ubicado en la esquina superior derecha del encabezado. Cierra el modal de estaciones retornando a la bandeja principal. | ✅ Dato entregado. |
| **Modal Detalle PO: Título y Subtítulo** | Encabezado modal informativo | **Sí** | Muestra el texto "DETALLE PO" y debajo el código de la orden de pedido en formato "PO: {codigo_po}". | ✅ Dato entregado. |
| **Modal Detalle PO: Pestaña "LOG PO"** | Selector de pestaña | **Sí** | Pestaña de navegación que despliega la tabla cronológica de transiciones de estado de la orden de pedido. | ✅ Dato entregado. |
| **Modal Detalle PO: Pestaña "DETALLE"** | Selector de pestaña | **Sí** | Pestaña de navegación que despliega la tabla de desglose valorizado de partidas o materiales de la orden de pedido. | ✅ Dato entregado. |
| **Pestaña Log PO: Columna ESTADO** | Texto / Insignia | **Sí** | Estado alcanzado por la orden de pedido en cada transición histórica (ej. Registrado, Validado, Certificado). | ✅ Dato entregado. |
| **Pestaña Log PO: Columna FECHA** | Texto de fecha y hora | **Sí** | Estampa cronológica exacta en la que se efectuó el cambio de estado de la orden (`YYYY-MM-DD HH:mm:ss`). | ✅ Dato entregado. |
| **Pestaña Log PO: Columna USUARIO** | Texto alfanumérico | **Sí** | Identificador o nombre del usuario que registró la transición de estado. | ✅ Dato entregado. |
| **Pestaña Detalle MO: Columna CÓDIGO** | Texto alfanumérico | **Sí** | Código identificador de la partida de mano de obra (ej. "PQT-0010"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MO: Columna PARTIDA** | Texto libre | **Sí** | Denominación descriptiva de la actividad de instalación o construcción (ej. "Cableado Edificios Timbrado"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MO: Columna BAREMO** | Valor numérico decimal | **Sí** | Factor multiplicador de esfuerzo técnico asignado a la partida (ej. "1.00"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MO: Columna PRECIO** | Valor numérico monetario | **Sí** | Preciario unitario contractual asignado a la partida en Soles (ej. "184.67"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MO: Columna CANTIDAD INICIAL** | Valor numérico decimal | **Sí** | Cantidad de unidades proyectadas al momento de generar la orden (ej. "2.00"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado. |
| **Pestaña Detalle MO: Columna CANTIDAD FINAL** | Valor numérico decimal | **Sí** | Cantidad de unidades efectivamente ejecutadas y reconocidas (ej. "2.00"). Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado. |
| **Pestaña Detalle MO: Columna TOTAL** | Valor numérico monetario | **Sí** | Subtotal valorizado de la partida calculado mediante la fórmula: `Baremo * Precio * Cantidad Final`. Solo aplica para órdenes de Mano de Obra (`MO`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MAT: Columna MATERIAL** | Texto alfanumérico | **Sí** | Código de catálogo o inventario del material (ej. "00010715"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MAT: Columna DESCRIPCIÓN** | Texto libre | **Sí** | Nombre descriptivo del insumo o componente físico (ej. "Cable Drop Fibra Optica 1 Hilo"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MAT: Columna UDM** | Texto alfanumérico corto | **Sí** | Unidad de medida del material (ej. "MTR", "UND", "PZA"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MAT: Columna PRECIO** | Valor numérico monetario | **Sí** | Costo unitario contractual del material en Soles (ej. "2.77"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pestaña Detalle MAT: Columna CANTIDAD INICIAL** | Valor numérico decimal | **Sí** | Cantidad solicitada en la generación inicial de la orden (ej. "40.00"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado. |
| **Pestaña Detalle MAT: Columna CANTIDAD FINAL** | Valor numérico decimal | **Sí** | Cantidad de unidades efectivamente consumidas y validadas (ej. "30.00"). Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado. |
| **Pestaña Detalle MAT: Columna TOTAL** | Valor numérico monetario | **Sí** | Subtotal valorizado del material calculado mediante la fórmula: `Precio * Cantidad Final`. Solo aplica para órdenes de Materiales (`MAT`). | ✅ Dato entregado (`RN-PAN-004`). |
| **Pie de Tabla Detalle: TOTAL GENERAL** | Texto numérico destacado | **Sí** | Muestra el rótulo "TOTAL: S/." y la sumatoria consolidada de los subtotales de la orden formateada con dos decimales. | ✅ Dato entregado. |
| **Modal Detalle PO: Botón Cerrar** | Botón secundario | **Sí** | Ubicado en el pie del modal y en la esquina superior derecha. Cierra la ventana de detalle de orden retornando al modal de estaciones. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> 1. **Acciones de Mutación de PO (Edición, Cancelación y Alta Manual):** Se excluyen terminantemente del alcance los botones de "Editar PO", "Cancelar PO", los hipervínculos para registrar PO manual y los botones para añadir o eliminar partidas baremadas presentes en el sistema legacy. Esta funcionalidad migra en modo estrictamente de solo lectura y auditoría.
> 2. **Transición Automática de Estados:** La apertura del modal de estaciones o del detalle de una orden es 100% idempotente y no genera modificaciones de estado en el repositorio histórico (`RN-PAN-005`).
> 3. **Gestión de Excesos y Vales de Reserva:** La visualización de la orden no incluye flujos de aprobación de solicitudes de exceso ni asignación de vales de reserva de materiales.
> 4. **Mantenimiento de Catálogos de Baremos o Precios:** La configuración de tarifas, precios contractuales y factores de baremo se gestiona en módulos maestros administrativos ajenos a esta consulta.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | La orden de pedido aporta el detalle y sustento operativo valorizado de la obra hija; la consolidación macro contractual y de órdenes de compra se gobierna a nivel de la Obra Madre. | ✅ Validado formalmente. |
| **`RN-PAN-004`** | **Valorización Diferenciada de PO por Área (`MAT` vs. `MO`)** | En el detalle de la orden de pedido, si el área es Mano de Obra (`MO`), el subtotal de cada ítem se calcula como `Baremo * Precio * Cantidad Final`; si el área es Materiales (`MAT`), el subtotal se calcula como `Precio * Cantidad Final`. El total general de la orden corresponde a la suma de dichos subtotales. | ✅ Validado formalmente. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | Toda apertura del modal de estaciones y del modal de detalle de orden de pedido debe ser 100% de solo lectura e idempotente. Queda terminantemente prohibido ejecutar actualizaciones secundarias o cambios de estado al consultar un registro. | ✅ Validado formalmente. |
| **`RN-PAN-015`** | **Trazabilidad y Consulta de Órdenes de Pedido en Estaciones** | La consulta de una estación técnica clasifica las órdenes en dos paneles paralelos (`MAT` y `MO`). Cada tarjeta expone código, estado, contrata y costo total, disponiendo de acceso al modal con dos pestañas de solo lectura: `LOG PO` (historial cronológico de estados) y `DETALLE` (desglose valorizado según `RN-PAN-004`). | ✅ Validado formalmente. |
| **`RN-GLO-001`** | **Estandarización de Grillas y Paginación** | Las tablas de detalle de partidas y log de estados presentan formato estandarizado, ordenamiento ascendente por fecha en la bitácora y formateo numérico monetario a dos decimales con separador de miles. | ✅ Validado formalmente. |
| **`RN-GLO-002`** | **Segregación Multitenant por Empresa Colaboradora (EECC)** | Los usuarios pertenecientes a una Empresa Colaboradora únicamente pueden visualizar las estaciones y órdenes de pedido de las obras asignadas a su contrata; los usuarios centrales (Gestor Pangea, Supervisión, Auditoría) acceden a la totalidad de obras. | ✅ Validado formalmente. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica para este requerimiento al tratarse de una funcionalidad de auditoría y consulta 100% de solo lectura (no existen mutaciones, guardados ni transacciones de inserción).  
- **Mensaje de Confirmación (Modal):** No aplica al no ejecutarse acciones destructivas ni cambios de estado.  
- **Mensajes de Error y Bloqueo:**  
  - `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*  
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*  
  - `MSG-PAN-011`: *"La estación seleccionada no cuenta con órdenes de pedido (PO) registradas en el repositorio histórico."*  
  - `MSG-PAN-012`: *"La orden de pedido seleccionada no registra transiciones de estado en su bitácora histórica (Log PO)."*  
  - `MSG-PAN-013`: *"La orden de pedido seleccionada no registra desglose de partidas ni materiales asociados."*  
- ⚠️ **Mensajes sugeridos faltantes:**  
  - Ninguno. Todos los escenarios de consulta, paneles sin registros, desgloses vacíos y errores de sesión se encuentran cubiertos por el catálogo oficial de mensajería del dominio.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal de Estaciones de Obra (Paneles Paralelos MAT y MO)
* **Archivo local:** [`assets/modal_estaciones_itemplan_gestion_obra_pangeaco.png`](assets/modal_estaciones_itemplan_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal desplegada al hacer clic en "Ver Estaciones" desde la grilla principal. Expone en el encabezado el código de la obra hija intervenida ("ItemPlan: 22-0000000000"), el selector lateral con la estación de Fibra Óptica seleccionada, y el contenedor principal dividido en dos paneles: a la izquierda el panel de Materiales y a la derecha el panel de Mano de Obra. Cada panel agrupa tarjetas colapsables de órdenes de pedido con su código, estado operativo formateado con color distintivo, empresa colaboradora y monto total en Soles, disponiendo del botón "Ver Detalle" para ingresar a la orden. En la solución To-Be se eliminan los botones legacy de edición, cancelación y enlaces de registro manual.  
* **Comportamiento esperado en el nuevo sistema:** Replicar la distribución en paneles paralelos de Materiales y Mano de Obra en componentes modernos de Angular 17+ (Angular Material Cards y Accordion), garantizando una experiencia visual limpia, responsive y estrictamente de solo lectura.

### Referencia Visual 02: Modal Detalle de PO - Pestaña Detalle de Partidas Baremadas
* **Archivo local:** [`assets/modal_detalle_po_gestion_obra_pangeaco.png`](assets/modal_detalle_po_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal secundaria abierta al presionar el botón "Ver Detalle" dentro de una tarjeta de orden de pedido. Muestra en la cabecera el código de la orden ("PO: 2022-211300008") y en el cuerpo dos pestañas: "LOG PO" y "DETALLE". En la captura se exhibe la pestaña "DETALLE" activa para una orden de Mano de Obra, conteniendo la tabla con las columnas: Código, Partida, Baremo, Precio, Cantidad Inicial, Cantidad Final y Total, junto con el indicador destacado de costo total al pie ("TOTAL: S/. 369.34").  
* **Comportamiento esperado en el nuevo sistema:** Implementar grilla de solo lectura en Angular que adapte automáticamente sus columnas según la naturaleza de la orden (partidas baremadas para Mano de Obra o materiales con unidad de medida para Materiales) conforme a `RN-PAN-004`, con formato numérico estándar a dos decimales.

### Referencia Visual 03: Modal Detalle de PO - Pestaña Log de Estados de PO
* **Archivo local:** [`assets/modal_detalle_log_po_gestion_obra_pangeaco.png`](assets/modal_detalle_log_po_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal secundaria mostrando activa la pestaña "LOG PO". Despliega la tabla cronológica de transiciones de estado de la orden de pedido con tres columnas: Estado (ej. Registrado, Aprobado), Fecha exacta del cambio y Usuario responsable del registro.  
* **Comportamiento esperado en el nuevo sistema:** Presentar la tabla de auditoría cronológica en orden ascendente con badges de estado y estampa temporal estandarizada, en modalidad inmutable.

### Referencia Visual 04: Disparador en Bandeja Principal de Consulta de Itemplan
* **Archivo local:** [`assets/listado_gestion_obra_pangeaco.png`](assets/listado_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Bandeja de consulta principal de obras hijas donde, dentro de la columna Acción de cada fila, se sitúa el botón de ícono de almacén ("Ver Estaciones") que desencadena la apertura del modal de estaciones para la obra seleccionada.  
* **Comportamiento esperado en el nuevo sistema:** Mantener el disparador accesible e intuitivo en la botonera de acciones por fila de la grilla de obras.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual:** `/dashboard/consulta`  
- **Jira / Requerimiento Origen:** `HL-PAN-002` (Historia Hija `HU-PAN-009`)  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 10: `HU-PAN-009`)  
- **Story Map de Épica:** `HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md)  
- **Figma / UX:** ⚠️ [FALTA AGREGAR / POR DEFINIR] *(Pendiente de prototipado To-Be en Figma por el equipo de diseño)*

