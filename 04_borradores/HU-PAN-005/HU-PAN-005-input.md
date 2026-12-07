---
id: HU-PAN-005
title: Historial de Solicitudes y Certificaciones de Órdenes de Compra
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-010
  - RN-GLO-002
  - RN-GLO-004
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra Madre)  
> **Fecha de Traspaso:** 2026-11-11  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-005`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Historial de Solicitudes y Certificaciones de Órdenes de Compra  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor Administrativo / Control Financiero**: Para consultar la bitácora cronológica, imputaciones presupuestarias y el estado de atención de las solicitudes de orden de compra asociadas a una Obra Madre a nivel nacional.  
  - Como **Jefatura de Obra / Gerencia**: Para fiscalizar los montos comprometidos, fechas de validación y códigos de certificación económica emitidos antes de proceder con el cierre de proyectos o liquidaciones contractuales.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para verificar el seguimiento y estatus de las solicitudes de orden de compra (creación, ampliación y certificación) correspondientes a las obras asignadas a su contrata.  
  - Como **Auditor Financiero / Auditoría Interna**: Para inspeccionar la inmutabilidad de los registros financieros, validando la correlación entre solicitudes, imputaciones contables (Centro de Costos, Cuenta Contable, Área Funcional) y los códigos de certificación registrados.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Desplegar desde la bandeja principal de obras madre una ventana modal interactiva e inmutable que exhiba la relación cronológica de todas las solicitudes de Orden de Compra emitidas para la Obra Madre seleccionada, detallando el código unívoco de solicitud, el tipo de transacción financiera (Creación, Edición, Certificación, Anulación), el estado de atención, las marcas temporales de registro y validación, la estructura de imputación contable (Centro de Costos, Cuenta Contable, Área Funcional), el monto económico valorizado y el código de certificación emitido por el sistema central, contando con herramientas de búsqueda en tiempo real, selector de visibilidad de columnas, exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y paginación interna.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Proporcionar máxima transparencia, gobernanza y trazabilidad forense al ciclo financiero y presupuestario de las obras en AWS, certificando los montos solicitados y los códigos de certificación asociados bajo una arquitectura 100% de solo lectura que previene alteraciones operativas accidentales y optimiza los tiempos de auditoría contable.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de PangeaCo, las Órdenes de Compra (OC) y sus certificaciones no se gestionan de manera fragmentada por cada obra hija, sino que se centralizan financieramente sobre la Obra Madre (`Itemplan Madre`, regla `RN-PAN-002`). A lo largo del ciclo de vida de una Obra Madre se generan diversas solicitudes de orden de compra: la solicitud inicial de creación para apartar el presupuesto contractual, solicitudes intermedias de edición para ajustes o partidas adicionales, y la solicitud final de certificación económica respaldada por el acta oficial de obra debidamente suscrita en el circuito multinivel. Los gestores administrativos, controladores financieros y auditores requieren consultar en todo momento el historial fidedigno de estas solicitudes, comprobando los importes liquidados, las imputaciones presupuestarias OPEX y los códigos de certificación devueltos. En la migración a AWS, esta funcionalidad se concibe como una ventana modal desacoplada de solo lectura, permitiendo auditar la bitácora financiera sin permitir mutaciones ni reaperturas de solicitudes ya procesadas.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los registros en la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`), habiendo aplicado opcionalmente filtros de búsqueda por obra, proyecto o subproyecto. En la grilla tabular, localiza la obra madre a consultar y presiona el botón de acción con icono de calculadora ("Ver log OC") ubicado en la columna de acciones de la fila correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la bitácora de solicitudes de orden de compra y realizar exportaciones si lo requiere, el usuario presiona el botón "Cerrar" (o el icono 'X' de cabecera) para retornar a la bandeja principal de obras madre (`HU-PAN-001`), o bien continúa con la auditoría de la misma obra madre abriendo otros modales de trazabilidad (desglose de hijas `HU-PAN-002`, log de estados `HU-PAN-003`, circuito de firmas de actas `HU-PAN-004` o descarga del documento PDF del acta oficial `HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  La consulta del historial de órdenes de compra está disponible para cualquier obra madre que registre solicitudes en el repositorio histórico. Si una obra madre aún no cuenta con solicitudes de orden de compra, la ventana modal se abre exhibiendo un mensaje amigable de lista vacía (`MSG-PAN-006`). Por regla de segregación multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora solo visualizan las obras y solicitudes asignadas a su propia empresa, mientras que perfiles de gestión central, control financiero y auditoría gozan de visibilidad nacional completa.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Bandeja: Botón "Ver log OC"** | Botón de acción (ícono de calculadora) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`). Al pulsarlo, recupera los registros históricos y abre la ventana modal de log de solicitudes de orden de compra. | ✅ Dato entregado. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija "LOG SOLICITUD OC" en tipografía destacada centrada. | ✅ Dato entregado. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo "ItemPlan: " seguido del código identificador de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-12-001`). | ✅ Dato entregado. |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la esquina superior derecha de la cabecera. Cierra el modal y regresa el foco a la bandeja principal de obras madre. | ✅ Dato entregado. |
| **Herramienta: Búsqueda Rápida en Modal** | Input de texto con lupa ("Buscar registros...") | No | Permite al usuario filtrar dinámicamente en tiempo real sobre los registros del historial de solicitudes visibles en la tabla del modal. | ✅ Dato entregado. |
| **Herramienta: Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente cualquiera de las 10 columnas de la tabla de solicitudes según preferencia del usuario. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un archivo PDF consolidado con los registros visibles de la auditoría de órdenes de compra. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo en formato Excel (XLSX) con la bitácora de solicitudes de orden de compra consultada. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo delimitado por comas (CSV) con el resultado tabular de solicitudes. | ✅ Dato entregado. |
| **Herramienta: Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas del historial de solicitudes para pegado rápido. | ✅ Dato entregado. |
| **Herramienta: Botón "Imprimir"** | Botón de acción | No | Abre el cuadro de diálogo nativo de impresión del navegador con el formato optimizado de la tabla de solicitudes. | ✅ Dato entregado. |
| **Grilla: Columna CÓDIGO** | Texto alfanumérico | Solo lectura | Muestra el código identificador unívoco de la solicitud de Orden de Compra (ej. `OP-2024-12-00001`, `OP-2024-12-00004`, `OP-2024-12-00005`). | ✅ Dato entregado. |
| **Grilla: Columna TIPO SOLICITUD** | Etiqueta informativa (Badge) | Solo lectura | Muestra la clasificación de la transacción: `CREACION`, `EDICION`, `CERTIFICACION` o `ANULACION`. | ✅ Dato entregado. |
| **Grilla: Columna ESTADO** | Etiqueta informativa (Badge) | Solo lectura | Exhibe el estado de tramitación de la solicitud (ej. `ATENDIDO`, `PENDIENTE`, `RECHAZADO`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA REGISTRO** | Texto de fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la fecha y hora exacta de creación o ingreso de la solicitud (ej. `2024-12-10 22:53:01`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA VALIDACIÓN** | Texto de fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la fecha y hora en que la solicitud fue atendida o validada en el sistema (ej. `2024-12-17 03:13:27`), o guion informativo si aún se encuentra en trámite. | ✅ Dato entregado. |
| **Grilla: Columna CECO** | Texto alfanumérico | Solo lectura | Muestra el código del Centro de Costos de imputación presupuestaria asignado a la obra (ej. `55005151`), o guion informativo si no aplica o es proyecto de inversión. | ✅ Dato entregado. |
| **Grilla: Columna CUENTA** | Texto alfanumérico | Solo lectura | Exhibe la cuenta contable de gasto asignada a la solicitud (ej. `6220104000`), o guion informativo si no registra valor. | ✅ Dato entregado. |
| **Grilla: Columna AREA FUNCIONAL** | Texto alfanumérico | Solo lectura | Muestra el identificador del Área Funcional de imputación presupuestaria (ej. `90030030`), o guion informativo si no registra valor. | ✅ Dato entregado. |
| **Grilla: Columna MONTO** | Valor numérico monetario | Solo lectura | Muestra el costo valorizado de la solicitud en moneda del contrato con formato de dos decimales (ej. `7,249.47`, `5,686.71`). | ✅ Dato entregado. |
| **Grilla: Columna CÓDIGO DE CERTIFICACIÓN** | Texto alfanumérico / numérico | Solo lectura | Exhibe el código de certificación oficial devuelto por el sistema contable corporativo para solicitudes de tipo `CERTIFICACION` atendidas (ej. `5044767364`), o guion si no corresponde. | ✅ Dato entregado. |
| **Grilla: Ordenamiento de Columnas** | Cabecera interactiva con flechas de ordenación | No | Permite ordenar la tabla por cualquiera de sus columnas de forma ascendente o descendente al pulsar sobre la cabecera correspondiente. | ✅ Dato entregado. |
| **Pie: Contador de Registros** | Texto informativo | Solo lectura | Muestra el resumen cuantitativo de filas (ej. "Mostrando 1 a 3 de 3 entradas"). | ✅ Dato entregado. |
| **Pie: Paginación Tabular** | Botones de paginación (`Anterior`, `1`, `Siguiente`) | No | Controles para navegar entre páginas cuando el listado de solicitudes supere el tamaño de página configurado. | ✅ Dato entregado. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Ubicado en la esquina inferior derecha. Cierra la ventana modal y retorna el foco a la bandeja de origen. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Formularios o acciones para generar nuevas solicitudes de orden de compra o certificaciones de obra madre (funcionalidad de mutación operativa legacy excluida).
> - Modificación o edición de solicitudes existentes, montos o partidas presupuestarias (funcionalidad transaccional legacy excluida).
> - Validación manual de costos de solicitudes de certificación de orden de compra (funcionalidad operativa excluida).
> - Procesos de anulación o cancelación de solicitudes de orden de compra.
> - Carga de archivos de actas o documentos de sustento escaneados.
> - Descarga del documento PDF del acta oficial (corresponde a la historia especializada `HU-PAN-006`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | Las solicitudes de orden de compra y las certificaciones financieras macro se consolidan sobre el Itemplan Madre. El modal exhibe la totalidad de solicitudes asociadas a la obra rectora. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura de la ventana modal, la consulta de solicitudes de orden de compra y las acciones de exportación son 100% de solo lectura e idempotentes, garantizando cero efectos secundarios sobre la base de datos histórica. | ✅ Validado. |
| **`RN-PAN-008`** | **Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa** | En las consultas de solicitudes de tipo `CERTIFICACION`, los registros expuestos corresponden a trámites que han completado el circuito de validación documental y firmas establecido para el acta de obra. | ✅ Validado. |
| **`RN-PAN-010`** | **Segregación Presupuestaria y Contable OPEX vs. CAPEX** | Las solicitudes de orden de compra para obras de presupuesto operativo (OPEX) exponen obligatoriamente las dimensiones de imputación (`Centro de Costos`, `Cuenta Contable`, `Área Funcional`), mientras que en proyectos de inversión (CAPEX) dichos campos se completan según la imputación asignada. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que la Obra Madre pertenezca a su contrata antes de permitir la consulta de sus solicitudes. Los perfiles de supervisión (Gestor Pangea, Administrador, Jefatura, Gerencia y Auditoría) tienen visibilidad nacional completa. | ✅ Validado. |
| **`RN-GLO-004`** | **Interacción Económica Asíncrona (SAP / RPA)** | Los códigos de certificación expuestos corresponden a transacciones contables consolidadas e integradas de forma asíncrona en el sistema histórico. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica formalmente para esta vista dado que se trata de una operación de consulta y auditoría de solo lectura; la recuperación exitosa se visualiza directamente en el renderizado de la tabla de solicitudes de orden de compra.
- **Mensaje de Confirmación (Modal):** No aplica (no existen acciones transaccionales ni modificaciones de datos en la vista).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el historial de órdenes de compra de esta obra."* (Control RBAC multitenant).
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-006`: *"La Obra Madre seleccionada no registra solicitudes de orden de compra ni certificaciones en el repositorio histórico."* (Presentación en panel informativo de lista vacía en el cuerpo del modal cuando no existan registros históricos).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal As-Is del Log de Solicitud de Órdenes de Compra
* **Archivo local:** [`assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png`](assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal desplegada al pulsar el botón con icono de calculadora en la columna de acciones de la bandeja de obras madre. Presenta cabecera con fondo azul oscuro conteniendo el título "LOG SOLICITUD OC" y el código de obra ("ItemPlan: M-EXT-24-12-001"). En el cuerpo incorpora barra de herramientas con caja de texto "Buscar registros...", menú "Visibilidad de Columna" y botones de exportación rápida ("PDF", "Excel", "CSV", "Copiar", "Imprimir"). La tabla contiene las columnas "CÓDIGO", "TIPO SOLICITUD", "ESTADO", "FECHA REGISTRO", "FECHA VALIDACIÓN", "CECO", "CUENTA", "AREA FUNCIONAL", "MONTO" y "CÓDIGO DE CERTIFICACIÓN", mostrando las tres solicitudes asociadas a la obra (`CREACION`, `EDICION`, `CERTIFICACION`) con sus importes económicos (`7,249.47`, `5,686.71`, `5,686.71`) y el código de certificación generado (`5044767364`). En el pie exhibe paginación, total de registros y botón "Cerrar".
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la misma estructura de información, herramientas de exportación y claridad tabular en el microfrontend Angular, asegurando tiempos de respuesta inmediatos y diseño responsivo.

### Referencia Visual 02: Disparador en Bandeja Principal de Consulta de Obras Madre
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista panorámica de la consola rectora de consulta de Obra Madre (`HU-PAN-001`). En la primera columna de la tabla ("ACCIÓN"), se identifica el botón con ícono de calculadora ("Ver log OC") que actúa como disparador para abrir la ventana modal de historial de solicitudes de orden de compra.
* **Comportamiento esperado en el nuevo sistema:**  
  Conservar el acceso directo mediante icono representativo en la botonera de acciones por cada fila de obra madre con tooltip explicativo.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getConsultaItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-001 / REQ-PAN-005`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 6, `HU-PAN-005`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  

