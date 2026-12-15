---
id: HU-PAN-010
title: Consulta y Descarga de Evidencias de Campo del Itemplan Hijo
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
  - RN-PAN-016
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

- **Código / ID de Historia:** `HU-PAN-010`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Consulta y Descarga de Evidencias de Campo del Itemplan Hijo  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Supervisor Técnico**: Para acceder y consultar la relación histórica de evidencias documentales y fotográficas registradas para una obra hija, verificando la trazabilidad de fechas de carga, actualización y validación técnica, y descargando de forma directa y segura los archivos custodiados en el almacenamiento cloud como sustento de liquidación o auditoría de campo.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para revisar el estado de validación técnica y descargar los archivos probatorios de las obras asignadas a su contrata, corroborando que los sustentos técnicos enviados se encuentren debidamente archivados.  
  - Como **Auditor Técnico / Control de Calidad**: Para fiscalizar los registros probatorios de culminación de trabajos en campo, cotejando el usuario que subió el archivo y el usuario que otorgó la conformidad técnica con sus respectivas marcas temporales.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer de una interfaz modal interactiva que, al ser invocada desde la fila de un Itemplan Hijo en la bandeja principal de consulta mediante la acción "Evidencia", permita consultar la tabla de evidencias de campo vinculadas a la obra, exponiendo el correlativo numérico, un botón de descarga directa hacia el archivo en almacenamiento cloud para formatos compatibles (documentos digitales, archivos comprimidos e imágenes), la fecha y hora de registro, la fecha y hora de última actualización, el nombre completo del usuario que cargó el archivo, el nombre completo del usuario que realizó la validación técnica y la fecha y hora de dicha validación; presentando un estado vacío informativo cuando la obra no registre archivos asociados, y garantizando un entorno 100% de solo lectura e idempotente sin controles de carga de archivos, sin botones de validación y sin acciones de edición o cancelación.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Proporcionar acceso ágil, seguro e inmutable a los sustentos documentales y fotográficos de las obras ejecutadas, agilizando los procesos de fiscalización y auditoría técnica de liquidación, eliminando dependencias manuales de solicitud de archivos y asegurando que las consultas no alteren la base de datos ni los archivos originales en la nube.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Dentro del ciclo de vida de un Itemplan Hijo en PangeaCo (especialmente durante las etapas de ejecución técnica en obra y pre-liquidación), las Empresas Colaboradoras y supervisores cargan al repositorio cloud archivos de evidencia que respaldan las actividades ejecutadas en campo (planos de replanteo, protocolos de pruebas de potencia, actas de recepción de campo, fotografías de cableado vertical/horizontal y reportes de certificación técnica). Estos archivos son posteriormente revisados y validados por el equipo de supervisión técnica de Pangea para respaldar la conformidad técnica requerida antes del cierre de liquidación. En la operación diaria, los gestores de obra, supervisores y auditores consultan con frecuencia estos documentos para verificar la calidad de los trabajos o atender requerimientos de fiscalización. En el sistema actual, esta consulta se realizaba mediante una ventana modal de evidencias que incluía mecanismos operativos de mutación (como zonas de carga de archivos y botones de validación). En la migración a AWS, la funcionalidad se traslada como un visor de auditoría y descarga 100% de solo lectura, erradicando por completo cualquier control de carga, edición o cambio de estado operativo.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra ubicado en la Bandeja Principal de Consulta Server-Side de Itemplans Hijos (`HU-PAN-007`), habiendo aplicado filtros o localizado una obra específica en la grilla tabular. En la columna de acciones de la fila correspondiente a la obra deseada, ubica y pulsa el botón con ícono de verificación de documento con el texto de ayuda contextual **"Evidencia"**.
- **Paso posterior en la operación (✅ Entregado):**  
  Al pulsar el botón de descarga en cualquiera de las filas de la tabla de evidencias, el navegador inicia la descarga directa del archivo conservando su formato original custodiado en el repositorio cloud. Una vez concluida la revisión o descarga, el usuario cierra el modal mediante el botón "Cerrar" o el control superior de cierre y regresa a la bandeja principal (`HU-PAN-007`), pudiendo continuar con la revisión de otras obras o consultar los modales complementarios de log de estados (`HU-PAN-008`), estaciones y órdenes de pedido (`HU-PAN-009`) o navegar hacia la ficha integral de detalle y mapa georreferenciado (`HU-PAN-011`).
- **Premisa de Estado Operativo:**  
  La acción modal de consulta de evidencias está disponible para todas las obras hijas que no se encuentren en estado de cancelación (`RN-PAN-016`). Si una obra no registra evidencias archivadas en el repositorio (por encontrarse en etapas preliminares como registro inicial o diseño), el modal se despliega exhibiendo un contenedor de estado vacío informativo con el mensaje oficial `MSG-PAN-014`. Por política de segregación multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora solo pueden acceder y descargar las evidencias de las obras asignadas a su contrata, mientras que los perfiles centrales y de auditoría tienen visibilidad nacional. La consulta y descarga es estrictamente idempotente y de solo lectura (`RN-PAN-005`), sin alterar estados en base de datos ni modificar los archivos originales.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Disparador: Botón "Evidencia"** | Botón de acción con ícono de verificación de documento | **Sí** | Ubicado en la columna Acción de la bandeja principal de consulta de obras hijas. Habilitado para obras en estados activos (no canceladas). Al pulsarlo, abre la ventana modal de evidencias de la obra seleccionada. | ✅ Dato entregado. |
| **Modal: Título "Evidencia"** | Encabezado modal informativo | **Sí** | Muestra el texto central "Evidencia" en la franja superior del modal. | ✅ Dato entregado. |
| **Modal: Subtítulo con Código de Itemplan** | Texto informativo en encabezado | **Sí** | Muestra debajo del título el código identificador de la obra hija consultada (ej. "25-5592500052"). | ✅ Dato entregado. |
| **Modal: Botón Cerrar Superior ("X")** | Botón de ícono (Cerrar) | **Sí** | Ubicado en la esquina superior derecha del encabezado. Cierra el modal y retorna el foco a la bandeja principal. | ✅ Dato entregado. |
| **Tabla Evidencias: Columna Correlativo ("#")** | Columna tabular / Texto numérico | **Sí** | Muestra el número secuencial correlativo de la evidencia (1, 2, 3...) dentro de la obra consultada. | ✅ Dato entregado. |
| **Tabla Evidencias: Botón "Descargar Evidencia"** | Botón de acción con ícono de descarga | **Sí** | Ubicado en la columna Descarga. Al hacer clic, transfiere el archivo de evidencia (.pdf, .zip, .rar o imagen) desde el repositorio cloud de manera directa al dispositivo del usuario a través de un canal seguro. | ✅ Dato entregado. |
| **Tabla Evidencias: Columna "Fecha de registro"** | Columna tabular / Texto de fecha y hora | **Sí** | Expone la estampa de tiempo cronológica exacta en la que se subió inicialmente el archivo (`YYYY-MM-DD HH:mm:ss`). | ✅ Dato entregado. |
| **Tabla Evidencias: Columna "Fecha de actualizacion"** | Columna tabular / Texto de fecha y hora | No | Expone la fecha y hora de la última modificación o actualización del registro (`YYYY-MM-DD HH:mm:ss`), o un guion descriptivo ('-') si no presenta modificaciones posteriores. | ✅ Dato entregado. |
| **Tabla Evidencias: Columna "Usuario"** | Columna tabular / Texto libre en mayúsculas | **Sí** | Muestra el nombre completo del usuario que realizó la carga de la evidencia (ej. "IVONNE NOELINA"). | ✅ Dato entregado. |
| **Tabla Evidencias: Columna "U. Validado"** | Columna tabular / Texto libre en mayúsculas | No | Muestra el nombre completo del supervisor o validador técnico que otorgó la conformidad de la evidencia, o un guion descriptivo ('-') si la evidencia aún no ha sido validada. | ✅ Dato entregado. |
| **Tabla Evidencias: Columna "F. Validado"** | Columna tabular / Texto de fecha y hora | No | Muestra la fecha y hora exacta en la que se validó técnicamente la evidencia (`YYYY-MM-DD HH:mm:ss`), o un guion descriptivo ('-') si permanece pendiente de validación. | ✅ Dato entregado. |
| **Modal: Estado Vacío Informativo** | Contenedor con mensaje de aviso | No | Si la obra no registra evidencias asociadas en el repositorio, la tabla se sustituye por un contenedor centrado con el mensaje oficial `MSG-PAN-014`. | ✅ Dato entregado. |
| **Modal: Botón "Cerrar" Inferior** | Botón secundario en el pie | **Sí** | Botón ubicado en el pie del modal que permite cerrar la ventana y regresar a la bandeja principal. | ✅ Dato entregado. |
| **Control de Acceso Multitenant (EECC)** | Validación transparente de seguridad | **Sí** | Valida de forma transparente que el usuario pertenezca a la contrata asignada a la obra antes de permitir la visualización y descarga de evidencias. En caso contrario, deniega la acción. | ✅ Dato entregado (`RN-GLO-002`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - Zona de carga o subida de nuevos archivos de evidencias (zona de arrastre / cargador de archivos excluido por alcance Read-Only).
> - Botones o mecanismos operativos para registrar nuevas imágenes o documentos probatorios.
> - Acción de validación técnica de evidencias (botón "Validar" legacy excluido).
> - Edición, reemplazo, renombramiento o alteración de archivos de evidencias previamente custodiados.
> - Eliminación lógica o física de archivos de evidencias del repositorio cloud.
> - Descarga masiva o empaquetado en lote de todas las evidencias de múltiples obras en un único archivo comprimido.
> - Consulta del historial de bitácora de situaciones de campo de la fase de obra (corresponde a la historia especializada `HU-PAN-012`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo Itemplan Hijo reporta su avance y evidencias hacia su Obra Madre rectora, conservando el vínculo de trazabilidad documental. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura del modal de evidencias y la descarga de archivos son 100% de solo lectura e idempotentes, garantizando cero modificaciones sobre la base de datos y cero efectos colaterales sobre los archivos originales en la nube. | ✅ Validado. |
| **`RN-PAN-016`** | **Consulta y Descarga Segura de Evidencias de Campo del Itemplan Hijo** | La consulta de evidencias de campo de una obra hija expone en modal dedicado la relación de archivos documentales y fotográficos vinculados, con metadatos de auditoría (correlativo, enlace seguro de descarga a almacenamiento cloud, fechas de registro y actualización, usuario emisor, usuario validador y fecha de validación). Si la obra no registra evidencias, se muestra un estado vacío informativo (`MSG-PAN-014`). La consulta excluye zonas de carga o arrastre de archivos, edición o validación de evidencias. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, únicamente puede consultar y descargar las evidencias de las obras asociadas a su empresa. Los roles centrales y de auditoría tienen visibilidad y descarga a nivel nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-PAN-007`: *"Iniciando descarga segura del documento..."* (Notificación flotante informativa al disparar la descarga directa del archivo).
- **Mensaje de Confirmación (Modal):** No aplica (la acción es una consulta y descarga directa de solo lectura que no altera el estado de la obra ni sus datos).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* (Notificación flotante de advertencia si el archivo no puede recuperarse desde el repositorio).
  - `MSG-PAN-014`: *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."* (Mensaje informativo en el contenedor central del modal cuando la obra no cuenta con archivos).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar o descargar las evidencias de esta obra."* (Denegación por control de seguridad multitenant).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* (Alerta por degradación de conectividad o demora en respuesta del servidor).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de visualización, descarga directa y bloqueo.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Disparador de Evidencias en Bandeja Principal de Consulta de Itemplan As-Is
* **Archivo local:** [`assets/listado_gestion_obra_pangeaco.png`](assets/listado_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`). En la columna de acciones ("ACCIÓN"), cada fila correspondiente a una obra hija activa presenta la botonera operativa donde se ubica el botón con ícono de verificación de documento ("Evidencia"). Al hacer clic sobre este control, se captura el identificador de la obra y se invoca la ventana modal de evidencias (`HU-PAN-010`).
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la ubicación del disparador en la columna de acciones de la bandeja tabular, preservando la coherencia visual con las acciones complementarias de detalle, log de estados y estaciones.

### Referencia Visual 02: Modal de Evidencias de Campo con Metadatos de Validación As-Is
* **Archivo local:** [`assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png`](assets/modal_evidencias_itemplan_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal de evidencias desplegada para una obra hija específica (ej. "25-5592500052"). Expone en la cabecera el título "Evidencia" con el código del Itemplan, y en el cuerpo una tabla con las columnas: "#" (correlativo), "Descarga" (botón de descarga con ícono), "Fecha de registro", "Fecha de actualizacion", "Usuario" (nombre del emisor), "U. Validado" (nombre del validador técnico) y "F. Validado" (fecha de validación). En el pie se ubica el botón "Cerrar". Nótese que en el sistema legacy se omitían los controles de carga cuando el plan no requería nueva documentación, alineándose exactamente con el alcance de solo lectura de esta historia.
* **Comportamiento esperado en el nuevo sistema:**  
  Reproducir la interfaz modal en Angular 17+ con diseño limpio y responsivo, garantizando que la acción de descarga transfiera el archivo de forma directa y segura desde el almacenamiento cloud, asegurando la presentación de guiones explicativos en los campos no informados y un estado vacío claro cuando no existan registros.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getConsulta`  
- **Jira / Ticket Origen:** `HL-PAN-002 / REQ-PAN-010`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 11, `HU-PAN-010`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  
