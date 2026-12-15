---
id: HU-PAN-012
title: Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-011
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-018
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

- **Código / ID de Historia:** `HU-PAN-012`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión de Obra / Detalle Consulta Individual  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Supervisor Técnico**: Para auditar de forma integral y cronológica las etapas operativas del ciclo de vida de una obra hija específica a través de sus pestañas dedicadas (`Licencia`, `En Obra`, `Liquidado` y `Terminado`), revisando la tramitación municipal por estación técnica, fiscalizando el historial completo de la bitácora de situaciones reportadas en campo con descarga de sus evidencias documentales y verificando el consolidado de partidas de cierre.  
  - Como **Especialista de Licencias / Gestor Municipal**: Para consultar la relación de expedientes tramitados ante entidades públicas o comunales por cada estación de la obra, verificando números de expediente, distritos, vigencias temporales, descargando sustentos oficiales y revisando los comprobantes de pago de tasas administrativas vinculados.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para revisar el estado de avance histórico reportado para sus obras adjudicadas, verificando la consistencia de los reportes de situaciones técnicas en campo y la trazabilidad de los expedientes de permisos sin riesgo de alteración documental.  
  - Como **Auditor Técnico / Control de Calidad**: Para fiscalizar los sustentos de liquidación, la coherencia cronológica de los eventos registrados por los supervisores en la bitácora y la inmutabilidad de los comprobantes y expedientes de licencias.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer en la sección inferior de la pantalla de Detalle Consulta Individual ("Gestionar Obra - Situación actual de la obra") de una consola modular de navegación estructurada en cuatro pestañas de solo lectura correspondientes al ciclo de vida de la obra (`Licencia`, `En Obra`, `Liquidado` y `Terminado`), que permita alternar fluidamente entre cada etapa, consultar en `Licencia` las sub-pestañas por estación técnica con sus tablas de expedientes y modal de comprobantes de pago, acceder en `En Obra` a la tabla de avance y al modal de "Bitácora de Situaciones" con la cronología inalterable de reportes y descarga directa de sus archivos de sustento desde almacenamiento cloud, revisar en `Liquidado` el estado de pre-liquidación y evidencias técnicas, y consultar en `Terminado` el consolidado de partidas ejecutadas y valorizadas por estación ancla; garantizando un entorno 100% idempotente, libre de efectos secundarios de escritura en la base de datos y excluyendo de manera terminante cualquier funcionalidad operativa de creación de expedientes, registro de entidades, carga de comprobantes, mutación de bitácoras, subida de archivos comprimidos o recálculo de órdenes de pedido.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Centralizar la trazabilidad documental, operativa y regulatoria de cada obra en una interfaz unificada de auditoría, erradicando la pérdida de visibilidad de expedientes municipales y reportes de campo, asegurando la inmutabilidad de los datos históricos para auditorías corporativas y eliminando las anomalías del sistema anterior donde la interacción con los detalles de obra provocaba mutaciones silenciosas y descontroladas en el repositorio de datos.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En los proyectos de infraestructura de telecomunicaciones de PangeaCo (redes FTTH y cableado de edificios), cada Itemplan Hijo atraviesa un ciclo de vida compuesto por hitos críticos: la gestión de permisos y licencias ante entidades gubernamentales o distritales (`Licencia`), la ejecución física de tendido y montaje en campo con registro de contingencias operativas (`En Obra`), la conformidad de pruebas técnicas y entrega de evidencias (`Liquidado`), y el cierre técnico final con consolidación de partidas ejecutadas (`Terminado`). En el sistema legacy, esta sección de gestión de obra presentaba estas etapas combinadas con controles operativos de mutación: botones para dar de alta expedientes, cargadores de archivos comprimidos, modales para registrar comprobantes de pago, formularios para reportar nuevas bitácoras con subida de archivos ZIP/RAR y disparadores para forzar la liquidación o aprobación de propuestas. Para el nuevo sistema en AWS, esta funcionalidad se desacopla y transforma en una consola ejecutiva de solo lectura, permitiendo consultar los expedientes por estación técnica, revisar los comprobantes cancelados, auditar el historial completo de la bitácora de situaciones con descarga de evidencias desde almacenamiento cloud y cotejar el consolidado de partidas de cierre, con absoluta inmutabilidad y cero efectos secundarios de escritura en base de datos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra posicionado en la pantalla de Detalle Consulta Individual (`HU-PAN-011`), habiendo navegado desde la Bandeja Principal de Consulta (`HU-PAN-007`) mediante la acción "Ingresar", y habiendo inspeccionado la Ficha Técnica con los datos maestros y el visor cartográfico georreferenciado en la parte superior de la página. A continuación, el usuario desciende hacia la sección inferior identificada como "Gestionar Obra - Situación actual de la obra".
- **Paso posterior en la operación (✅ Entregado):**  
  Desde el contenedor inferior, el usuario alterna entre las 4 pestañas de ciclo de vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`). En `Licencia`, selecciona una estación técnica y descarga los documentos de sustento de expedientes o abre el modal de comprobantes de pago. En `En Obra`, pulsa el botón de "Bitácora de Situaciones" para abrir el modal con el histórico de contingencias y descargar archivos adjuntos de evidencia. En `Liquidado`, consulta el avance de pre-liquidación. En `Terminado`, revisa las partidas consolidadas por estación. Para retornar a la búsqueda general de obras, hace clic en el enlace "Consulta Obra" de la miga de pan superior.
- **Premisa de Estado Operativo:**  
  La navegación por las pestañas del ciclo de vida y la apertura del modal de bitácora de situaciones están habilitadas para todas las obras hijas existentes en el repositorio histórico, independientemente de su estado actual (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN OBRA`, `LIQUIDADO`, `TERMINADO` o `CERTIFICADO`). Por defecto, el sistema resalta inicialmente la pestaña correspondiente a la etapa en la que se encuentra la obra según su estado operativo (`RN-PAN-018`), pero mantiene habilitada la navegación libre hacia las demás pestañas para auditoría histórica. Si la obra o estación técnica no cuenta con registros en alguna de las pestañas, se expone un estado vacío informativo (`MSG-PAN-016` para licencias, `MSG-PAN-017` para bitácora de situaciones, `MSG-PAN-018` para comprobantes). La visualización está estrictamente restringida por la segregación multitenant (`RN-GLO-002`): un usuario de Empresa Colaboradora solo puede visualizar información de las obras asignadas a su empresa. La operación es 100% de solo lectura (`RN-PAN-005`), garantizando cero alteraciones de estado y cero escrituras en la base de datos.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera de Sección: "Gestionar Obra"** | Encabezado de bloque / Título descriptivo | **Sí** | Despliega la franja de título con ícono de estado y los textos "Gestionar Obra - Situación actual de la obra", albergando la botonera de navegación por pestañas. | ✅ Dato entregado. |
| **Barra de Pestañas de Ciclo de Vida** | Botonera de navegación por pestañas (Tabs) | **Sí** | Barra horizontal que expone las cuatro pestañas operativas: `Licencia`, `En Obra`, `Liquidado` y `Terminado`. El sistema selecciona por defecto la pestaña coincidente con el estado actual del plan (`RN-PAN-018`) y permite alternar entre ellas con un clic sin recargar la página. | ✅ Dato entregado. |
| **Pestaña Licencia: Sub-pestañas de Estación** | Navegación vertical / horizontal por estaciones | **Sí** | Muestra la relación de estaciones técnicas configuradas para la obra (ej. "Fibra Óptica FO"). Permite seleccionar una estación para visualizar sus expedientes tramitados. | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Nro"** | Columna tabular / Texto entero correlativo | **Sí** | Muestra el número correlativo de expediente registrado para la estación técnica consultada (ej. "1", "2"). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Entidad"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la entidad pública, municipal o reguladora ante la cual se realizó el trámite (ej. "MTC GESTION", "MD - Municipalidad Distrital", "PROVIAS"). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Expediente"** | Columna tabular / Enlace de descarga | **Sí** | Muestra el código formal del expediente administrativo (ej. "608-2022"). Si cuenta con archivo de sustento digital, expone ícono para su descarga directa desde almacenamiento cloud. Si no cuenta con archivo, muestra solo el texto. | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Tipo"** | Columna tabular / Texto descriptivo | No | Muestra la clasificación formal del trámite o tipo de documento (ej. "Carta de Inicio / Ordenanza", "Licencia Local / Municipal"). Si no está tipificado, muestra un guion ('-'). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Distrito"** | Columna tabular / Texto de jurisdicción | No | Muestra el distrito geográfico correspondiente a la demarcación del permiso (ej. "PUEBLO LIBRE", "SAN ISIDRO"). Si no está registrado, muestra un guion ('-'). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Fec. Inicio"** | Columna tabular / Texto de fecha | No | Muestra la fecha formal de inicio o presentación del expediente (`YYYY-MM-DD`). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Fec. Fin"** | Columna tabular / Texto de fecha | No | Muestra la fecha de vigencia o culminación del permiso municipal (`YYYY-MM-DD`). | ✅ Dato entregado. |
| **Pestaña Licencia: Tabla de Expedientes - Columna "Acción"** | Columna tabular / Botón de acción interactivo | **Sí** | Contiene el botón "Abrir Comprobante" (ícono de recibo/documento). Se activa cuando el expediente cuenta con comprobantes asociados, abriendo el sub-modal de detalle de comprobantes de pago. | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Cabecera** | Encabezado de modal / Título descriptivo | **Sí** | Despliega el título "Comprobantes de Pago de Licencia" acompañado del código de obra, estación y número de expediente consultado. | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "# Comprobante"** | Columna tabular / Código alfanumérico | **Sí** | Muestra el número formal del recibo o comprobante de pago emitido por la entidad (ej. "003-0338526"). | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "Fecha Emisión"** | Columna tabular / Texto de fecha | **Sí** | Expone la fecha de emisión del comprobante de pago (`YYYY-MM-DD`). | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "Monto"** | Columna tabular / Métrica monetaria en Soles | **Sí** | Muestra el monto pagado por concepto de tasa o derecho administrativo en formato monetario (ej. "S/. 5.50"). | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "Valida Comp."** | Columna tabular / Badge o indicador visual | **Sí** | Muestra el estado de validación técnica del comprobante (ej. insignia "Validado" o casilla inactiva de solo lectura). | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "Preliq. Admin."** | Columna tabular / Badge o indicador visual | **Sí** | Muestra si el comprobante cuenta con preliquidación administrativa registrada (ej. insignia "Preliquidado" o casilla inactiva de solo lectura). | ✅ Dato entregado. |
| **Sub-modal Comprobantes: Columna "Acción / Descarga"** | Columna tabular / Botón de descarga cloud | **Sí** | Expone el botón con ícono de descarga que permite obtener de forma directa el sustento digital del comprobante (PDF o archivo escaneado) alojado en AWS S3. | ✅ Dato entregado. |
| **Pestaña En Obra: Tabla de Resumen Operativo** | Tabla interactiva / Grilla de avance | **Sí** | Muestra la fila de resumen de avance físico de la obra con las columnas: `ACCIÓN`, `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EMPRESA COLABORADORA`, `ESTADO`. | ✅ Dato entregado. |
| **Pestaña En Obra: Botón "Bitácora de Situaciones"** | Botón de acción con ícono de capas | **Sí** | Ubicado en la columna `ACCIÓN` de la fila de la obra en la pestaña `En Obra`. Al hacer clic, abre el modal de consulta histórica "Bitácora de Situaciones". | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Cabecera** | Encabezado de modal / Título destacado | **Sí** | Despliega el título "Bitácora de Situaciones" con el código del Itemplan consultado y la insignia destacada de estado. | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "NRO"** | Columna tabular / Entero correlativo | **Sí** | Muestra el número de secuencia cronológica del registro reportado (ej. "1", "2"). | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "ITEMPLAN"** | Columna tabular / Código de obra | **Sí** | Muestra el identificador de la obra hija asociada al reporte. | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "DESCRIPCIÓN"** | Columna tabular / Texto descriptivo estandarizado | **Sí** | Muestra la denominación técnica de la contingencia o situación reportada según el catálogo oficial de situaciones (ej. "Sin Elemento de Red en Planta (Cto, Spliter)", "Cancelado por Comercial", "Cliente posterga visita", "Ductos internos del edificio Obstruidos", "Terminado con Potencia"). | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "COMENTARIO"** | Columna tabular / Texto descriptivo libre | No | Muestra las observaciones o detalles ampliados registrados por el gestor técnico en campo. Si no se registró comentario, expone un guion ('-'). | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "EVIDENCIA"** | Columna tabular / Enlace interactivo de descarga | **Sí** | Presenta el enlace "Descargar Evidencia" (con ícono representativo). Al pulsar sobre él, inicia la descarga segura del archivo comprimido o documento adjunto (`.zip`, `.rar`, `.pdf`) custodiado en AWS S3. Si la situación no incluyó archivo, expone "Sin archivo". | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "FECHA REGISTRO"** | Columna tabular / Estampa cronológica | **Sí** | Expone la fecha y hora exacta en la que se grabó la situación en la bitácora (`YYYY-MM-DD HH:mm:ss`). | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Columna "USUARIO REGISTRO"** | Columna tabular / Identificador de usuario | **Sí** | Expone el nombre completo o identificador del usuario que registró el evento en el sistema. | ✅ Dato entregado. |
| **Modal Bitácora de Situaciones: Botón "Cerrar"** | Botón secundario | **Sí** | Ubicado en la esquina superior y pie del modal. Cierra la ventana emergente y retorna a la pestaña `En Obra`. | ✅ Dato entregado. |
| **Pestaña Liquidado: Tabla de Resumen de Liquidación** | Tabla interactiva / Grilla de avance | **Sí** | Muestra la fila con el resumen de la obra en fase de liquidación (`ACCIÓN`, `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EMPRESA COLABORADORA`, `ESTADO`). En la columna `ACCIÓN` mantiene el acceso a la consulta de evidencias de campo de solo lectura (`HU-PAN-010`). | ✅ Dato entregado. |
| **Pestaña Terminado: Consolidado de Partidas por Estación** | Panel estructurado con sub-pestañas de estación | **Sí** | Expone las estaciones anclas vinculadas a la obra. Al seleccionar una estación, despliega la grilla consolidada de partidas ejecutadas y valorizadas para el cierre técnico. | ✅ Dato entregado. |
| **Pestaña Terminado: Métrica de Costo Total de PO** | Métrica monetaria destacada | **Sí** | Muestra el valor económico acumulado de las órdenes de pedido finalizadas en formato monetario destacado: "Costo Total Actual de la PO: S/. {monto}". | ✅ Dato entregado. |
| **Estados Vacíos Informativos por Pestaña** | Contenedor con mensaje de aviso | No | Si una obra o estación carece de registros en alguna pestaña o modal, se presenta un contenedor centrado con el mensaje oficial correspondiente (`MSG-PAN-016` para licencias, `MSG-PAN-017` para situaciones, `MSG-PAN-018` para comprobantes), sin alterar la estabilidad de la página. | ✅ Dato entregado. |
| **Control de Acceso Multitenant por Contrata (EECC)** | Validación transparente de seguridad | **Sí** | Valida de forma transparente que el usuario pertenezca a la Empresa Colaboradora asignada a la obra consultada (`RN-GLO-002`). Si el usuario no tiene autorización, se rechaza la consulta con mensaje de error (`MSG-ERR-001`). | ✅ Dato entregado. |
| **Inmutabilidad y Cero Efectos Secundarios** | Invariante de arquitectura de lectura | **Sí** | La navegación por las pestañas y la consulta de modales es estrictamente idempotente (`RN-PAN-005`), garantizando que la lectura no actualice silenciosamente el estado de la obra ni registre escrituras en la base de datos. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botón "Agregar Entidad" y formulario modal para vinculación de nuevos organismos o entidades de licencia.
> - Botón "Guardar Expediente" y campos de texto editables para registrar números de expediente, fechas de vigencia o cargador de sustento de expediente.
> - Botón "Eliminar Entidad" o acciones de supresión de expedientes de licencias.
> - Formulario o modal para registro de comprobantes de pago de licencias, campos de entrada de número, fecha y monto, y cargador de comprobantes.
> - Casillas de verificación interactivas para validación manual de comprobantes o preliquidación administrativa.
> - Sección o formulario de alta "REGISTRAR BITÁCORA" dentro del modal de situaciones, incluyendo selector de situación, caja de comentarios, zona de arrastre de archivos comprimidos (ZIP/RAR) y botón "ACEPTAR".
> - Botón operativo "Liquidar la Obra" presente en las tablas de avance legacy.
> - Modal de "Edición de PO", botón de radio "Agregar", adición de partidas y recálculo de costos de órdenes de pedido.
> - Botón "APROBAR PROPUESTA" y cargador de "Adjuntar Expediente" en la pestaña Terminado.
> - Enlace operativo hacia gestión de incidencias ("OBSERVAR").
> - Efecto secundario legacy de actualización silenciosa del estado de la obra a `TERMINADO` al consultar la pantalla.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo Itemplan Hijo consultado en detalle pertenece a una Obra Madre rectora, conservando el vínculo de trazabilidad técnica y presupuestaria. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La navegación por las pestañas de ciclo de vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`) y la apertura del modal de Bitácora de Situaciones son 100% idempotentes y de solo lectura; bajo ninguna circunstancia debe disparar cambios automáticos de estado en la base de datos ni escrituras secundarias. | ✅ Validado. |
| **`RN-PAN-018`** | **Consulta de Pestañas de Ciclo de Vida y Bitácora de Situaciones del Itemplan Hijo** | En la vista de Detalle Consulta Individual, la sección inferior expone la navegación por las cuatro pestañas del ciclo de vida (`Licencia` con expedientes y comprobantes por estación, `En Obra` con acceso al modal de Bitácora de Situaciones y descarga de sustentos en S3, `Liquidado` con resumen de liquidación y `Terminado` con consolidado de partidas y costo total). La selección inicial se resalta según el estado de la obra, manteniendo navegación libre para auditoría histórica. Se excluye toda acción operativa de mutación legacy. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, únicamente puede consultar los datos y reportes de ciclo de vida de las obras asignadas a su empresa. Los roles centrales de supervisión y auditoría tienen visibilidad nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica (la pantalla es una interfaz de visualización y auditoría histórica de solo lectura que no realiza transacciones de guardado ni mutaciones de datos).
- **Mensaje de Confirmación (Modal):** No aplica (operación de consulta y lectura directa sin efectos secundarios).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-016`: *"La obra seleccionada no registra expedientes de licencias municipales en el repositorio histórico."* (Estado vacío informativo cuando la estación no registra expedientes de licencias).
  - `MSG-PAN-017`: *"La obra seleccionada no registra situaciones reportadas en su bitácora de campo."* (Estado vacío informativo en el modal de Bitácora de Situaciones cuando la obra no tiene eventos registrados).
  - `MSG-PAN-018`: *"El expediente seleccionado no cuenta con comprobantes de pago de licencias registrados."* (Estado vacío informativo en el sub-modal de comprobantes de pago de licencias).
  - `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* (Notificación cuando un archivo adjunto de bitácora, expediente o comprobante no se ubica en el almacenamiento cloud).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* (Denegación por control de seguridad multitenant por contrata).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* (Alerta por degradación de conectividad o demora en respuesta del servidor).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de visualización, estados vacíos y restricciones de seguridad.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Sección de Pestañas de Ciclo de Vida ("Gestionar Obra - Situación actual de la obra") As-Is
* **Archivo local:** [`assets/detalle_consulta_individual_gestion_obra_pangeaco.png`](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la pantalla de Detalle Consulta Individual. En la sección inferior se expone el contenedor maestro "Gestionar Obra - Situación actual de la obra" con la barra de pestañas operativas (`Licencia`, `En Obra`, `Liquidado` y `Terminado`). Permite alternar entre las fases del ciclo de vida de la obra y acceder a los paneles de expedientes de licencias por estación, avance de obra con botón de bitácora de situaciones, resumen de liquidación y consolidado de partidas de culminación técnica.
* **Comportamiento esperado en el nuevo sistema:**  
  Reproducir la navegación fluida por pestañas con un diseño limpio y moderno en Angular 17+, resaltando la pestaña coincidente con el estado actual de la obra y permitiendo la auditoría libre entre pestañas en modo estrictamente de solo lectura, suprimiendo los botones y formularios de mutación legacy.

### Referencia Visual 02: Modal de Historial de Evidencias y Documentación de Obra As-Is
* **Archivo local:** [`assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png`](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Modal complementario de auditoría que ilustra el patrón visual estandarizado de visualización tabular con metadatos de registro, fecha, usuario y enlace seguro de descarga hacia el almacenamiento cloud (AWS S3), idéntico al comportamiento implementado en el modal de Bitácora de Situaciones y en la descarga de expedientes de licencias.
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener el mismo estándar de interacción para el modal de Bitácora de Situaciones y la tabla de expedientes: grilla tabular responsiva, formato de fechas estandarizado, enlace de descarga directa y manejo de estados vacíos cuando no existan archivos asociados.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be del nuevo sistema si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getDetalleConsulta`  
- **Jira / Ticket Origen:** `HL-PAN-002 / REQ-PAN-012`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 13, `HU-PAN-012`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)
