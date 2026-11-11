---
id: HU-PAN-004
title: Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-007
status: Draft
priority: High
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

- **Código / ID de Historia:** `HU-PAN-004`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea (Administrador / Supervisor)**: Para auditar el circuito completo de aprobación y firmas de las actas de obra a nivel nacional, verificando qué responsables de la contrata, supervisión y gerencia suscribieron cada acta y en qué fechas exactas.  
  - Como **Jefatura de Obra / Gerencia**: Para fiscalizar la conformidad del circuito de firmas de actas de certificación antes de consolidar el cierre de las órdenes de compra asociadas.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para consultar y dar seguimiento al estado de atención de firmas de las actas correspondientes a las obras madre asignadas a su contrata.  
  - Como **Auditor de Procesos / Auditoría Externa**: Para revisar la legalidad, inmutabilidad y cumplimiento del flujo jerárquico de aprobaciones sin facultades de alteración operativa.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Desplegar desde la bandeja principal de obras madre una ventana modal interactiva e inmutable que exhiba la relación cronológica de todas las instancias del circuito de aprobación y firmas del acta de la Obra Madre seleccionada, identificando el código de solicitud asociado, el nombre completo del firmante, el estado de la firma en la cadena jerárquica y la fecha y hora de registro, contando con herramientas de búsqueda en tiempo real, selector de visibilidad de columnas, exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y paginación interna.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Garantizar la transparencia, trazabilidad forense y gobernanza del proceso de certificación de obras en AWS, certificando que toda acta cumpla estrictamente con la cadena de firmas multinivel requerida antes de comprometer fondos o liquidaciones contractuales, bajo una arquitectura 100% de solo lectura que previene adulteraciones.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de despliegue de telecomunicaciones de PangeaCo, la certificación económica de una Obra Madre requiere la emisión de un Acta de Obra Oficial y su aprobación secuencial a través de un circuito de firmas digitales multinivel compuesto por: 1) Empresa Colaboradora (EECC), 2) Jefatura de Obra, y 3) Gerencia. Para fines de auditoría técnica, financiera y contractual, supervisores y auditores necesitan consultar en cualquier momento la bitácora histórica de firmas asociadas a las solicitudes de orden de compra de la obra madre. En la migración a AWS, esta funcionalidad se concibe como una ventana modal desacoplada de solo lectura, permitiendo consultar el historial de atención de firmas sin riesgo alguno de alteración ni reapertura de procesos concluidos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los registros en la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`). En la grilla tabular, localiza la obra madre a auditar y presiona el botón de acción con icono de libro ("Ver log Aprobación de acta") ubicado en la columna de acciones de la fila correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la bitácora de firmas y exportar los datos si lo requiere, el usuario presiona el botón "Cerrar" (o el icono 'X' de cabecera) para retornar a la bandeja principal de obras madre (`HU-PAN-001`), o bien continúa con la auditoría de la misma obra madre abriendo otros modales de trazabilidad (desglose de hijas `HU-PAN-002`, log de estados `HU-PAN-003`, log de órdenes de compra `HU-PAN-005` o descarga del documento PDF del acta `HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  La consulta del log de aprobación de actas está disponible para cualquier obra madre que registre solicitudes de certificación en el sistema histórico. Si una obra madre aún no inicia el trámite de acta o carece de firmas, la ventana modal se abre exhibiendo un mensaje amigable de lista vacía (`MSG-PAN-008`). Por regla de segregación multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora solo visualizan las obras asignadas a su propia empresa, mientras que perfiles de gestión y auditoría gozan de visibilidad global.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Bandeja: Botón "Ver log Aprobación de acta"** | Botón de acción (ícono de libro) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`). Al pulsarlo, solicita los registros históricos y abre la ventana modal de log de aprobación de acta. | ✅ Dato entregado. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija "LOG APROBACIÓN DE ACTA" en tipografía destacada centrada. | ✅ Dato entregado. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo "ItemPlan: " seguido del código identificador de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-12-001`). | ✅ Dato entregado. |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la esquina superior derecha de la cabecera. Cierra el modal y regresa el foco a la bandeja principal de obras madre. | ✅ Dato entregado. |
| **Herramienta: Búsqueda Rápida en Modal** | Input de texto con lupa ("Buscar registros...") | No | Permite al usuario filtrar dinámicamente en tiempo real sobre los registros del historial de firmas visibles en la tabla del modal. | ✅ Dato entregado. |
| **Herramienta: Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente columnas específicas de la tabla de firmas según preferencia del usuario. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un archivo PDF consolidado con los registros visibles de la auditoría de firmas. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo en formato Excel (XLSX) con la bitácora de firmas consultada. | ✅ Dato entregado. |
| **Herramienta: Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo delimitado por comas (CSV) con el resultado tabular de firmas. | ✅ Dato entregado. |
| **Herramienta: Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas del historial de firmas para pegado rápido. | ✅ Dato entregado. |
| **Herramienta: Botón "Imprimir"** | Botón de acción | No | Abre el cuadro de diálogo nativo de impresión del navegador con el formato optimizado de la tabla de firmas. | ✅ Dato entregado. |
| **Grilla: Columna ITEMPLAN** | Texto alfanumérico | Solo lectura | Muestra el código de la Obra Madre asociada a la firma (ej. `M-EXT-24-12-001`). | ✅ Dato entregado. |
| **Grilla: Columna CÓDIGO** | Texto alfanumérico | Solo lectura | Exhibe el código identificador de la solicitud de Orden de Compra o certificación a la cual se encuentra vinculada el acta (ej. `OP-2024-12-00005`, `OP-2025-03-00002`). | ✅ Dato entregado. |
| **Grilla: Columna NOMBRE** | Texto en mayúsculas | Solo lectura | Muestra el nombre y apellidos completos del firmante o responsable que atendió la etapa (ej. `LUIS TACZA`, `HAROLD LOPEZ`, `SAMUEL MARTEL`, `ALONSO CORNELIO FUENTES`). | ✅ Dato entregado. |
| **Grilla: Columna ESTADO** | Etiqueta informativa (Badge) | Solo lectura | Muestra la denominación textual de la etapa o estado de firma alcanzado en el circuito multinivel (ej. `PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA** | Texto de fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta en que se registró la atención o firma en el sistema (ej. `2024-12-26 11:14:57`, `2024-12-24 13:24:04`). | ✅ Dato entregado. |
| **Grilla: Ordenamiento de Columnas** | Cabecera interactiva con flechas de ordenación | No | Permite ordenar la tabla por cualquiera de sus columnas de forma ascendente o descendente al pulsar sobre la cabecera. | ✅ Dato entregado. |
| **Pie: Contador de Registros** | Texto informativo | Solo lectura | Muestra el resumen cuantitativo de filas (ej. "Mostrando 1 de 4 de un total de 4 registros"). | ✅ Dato entregado. |
| **Pie: Paginación Tabular** | Botones de paginación (`<`, `1`, `>`) | No | Controles para navegar entre páginas cuando el listado de firmas supere el tamaño de página configurado. | ✅ Dato entregado. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Ubicado en la esquina inferior derecha. Cierra la ventana modal y retorna el foco a la bandeja de origen. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Formulario o controles para registrar nuevas firmas digitales o emitir aprobaciones de actas (el modal es 100% de solo lectura y auditoría histórica).
> - Carga de archivos de actas físicas o documentos escaneados (funcionalidad transaccional legacy excluida).
> - Validación manual de costos o aprobación de solicitudes de certificación de orden de compra desde este modal.
> - Descarga del documento PDF del acta oficial (corresponde a la historia especializada `HU-PAN-006`).
> - Modificación o anulación de firmas registradas en el historial.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | La formalización y suscripción de actas de certificación se centraliza a nivel de la Obra Madre (`Itemplan Madre`). El modal exhibe el código rector y la solicitud de certificación macro correspondiente. | ✅ Validado. |
| **`RN-PAN-003`** | **Aprobación Multinivel para Acta IP Madre** | Las actas del Itemplan Madre exigen y exhiben en su bitácora la cadena secuencial de aprobaciones multinivel (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`) con sus respectivas estampas de tiempo y usuarios firmantes. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura de la ventana modal, la consulta de registros de firmas y las acciones de exportación son 100% de solo lectura e idempotentes, garantizando cero efectos secundarios sobre la base de datos histórica. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que la Obra Madre pertenezca a su contrata antes de permitir la consulta de sus firmas. Los perfiles de supervisión (Gestor Pangea, Administrador, Jefatura, Gerencia y Auditoría) tienen visibilidad nacional completa. | ✅ Validado. |
| **`RN-GLO-005`** | **Circuito Universal Jerárquico de Firmas Digitales** | La bitácora debe reflejar la cronología de firmas cumpliendo el orden de jerarquía establecido sin omisión de instancias previas para las actas que culminaron su ciclo. | ✅ Validado. |
| **`RN-GLO-007`** | **Matriz Estándar de Estados de Firma y Trazabilidad** | El ciclo de vida de la firma registrado expone los estados oficiales (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`) con estampas de tiempo ascendentes por nivel atendido. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica formalmente para esta vista dado que se trata de una operación de consulta y auditoría de solo lectura; la recuperación exitosa se visualiza directamente en el renderizado de la tabla de firmas.
- **Mensaje de Confirmación (Modal):** No aplica (no existen acciones transaccionales ni modificaciones de datos en la vista).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-003`: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar la trazabilidad de actas de esta obra."* (Control RBAC multitenant).
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-008`: *"La Obra Madre seleccionada no registra solicitudes de certificación ni eventos en el circuito de aprobación de actas."* (Presentación en panel informativo de lista vacía en el cuerpo del modal cuando no existan registros históricos).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal As-Is del Log de Aprobación de Acta
* **Archivo local:** [`assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png`](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal desplegada al pulsar el botón con icono de libro en la columna de acciones de la bandeja de obras madre. Presenta cabecera con fondo azul oscuro conteniendo el título "LOG APROBACIÓN DE ACTA" y el código de obra ("ItemPlan: M-EXT-24-12-001"). En el cuerpo incorpora barra de herramientas con caja de texto "Buscar registros...", menú "Visibilidad de Columna" y botones de exportación rápida ("PDF", "Excel", "CSV", "Copiar", "Imprimir"). La tabla contiene las columnas "ITEMPLAN", "CÓDIGO", "NOMBRE", "ESTADO" y "FECHA", mostrando los cuatro hitos del circuito (`PENDIENTE EECC` por Samuel Martel, `ATENDIDO EECC` por Harold Lopez, `ATENDIDO JEFE OBRA` y `ATENDIDO GERENTE` por Luis Tacza) con sus fechas y horas. En el pie exhibe paginación, total de registros y botón "Cerrar".
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la misma estructura de información, herramientas de exportación y claridad tabular en el microfrontend Angular, asegurando tiempos de respuesta inmediatos y diseño responsivo.

### Referencia Visual 02: Disparador en Bandeja Principal de Consulta de Obras Madre
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista panorámica de la consola rectora de consulta de Obra Madre (`HU-PAN-001`). En la primera columna de la tabla ("ACCIÓN"), se identifica el botón con ícono de libro ("Ver log Aprobación de acta") que actúa como disparador para abrir la ventana modal de trazabilidad de firmas.
* **Comportamiento esperado en el nuevo sistema:**  
  Conservar el acceso directo mediante icono representativo en la botonera de acciones por cada fila de obra madre con tooltip explicativo.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getConsultaItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-001 / REQ-PAN-004`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 5, `HU-PAN-004`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  

