---
id: HU-SIT-062
title: Rectificación Documentaria Controlada de Expedientes Validados por Código de Seguimiento
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-046
  - HU-SIT-047
  - HU-SIT-048
  - HU-SIT-049
  - HU-SIT-050
  - HU-SIT-051
  - HU-SIT-052
  - HU-SIT-053
  - HU-SIT-054
  - HU-SIT-055
  - HU-SIT-056
  - HU-SIT-057
  - HU-SIT-058
  - HU-SIT-059
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-004
  - RN-GLO-006
  - RN-SIT-005
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-021
  - RN-SIT-022
  - RN-SIT-023
  - RN-SIT-287
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-09  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-062`  
  *(✅ Dato Entregado — correspondiente al módulo de Rectificación Documentaria de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` como el canal de excepción para la sustitución controlada de expedientes aprobados sin reiniciar el ciclo de vida del candidato).*
- **Título de la Historia:** Rectificación Documentaria Controlada de Expedientes Validados por Código de Seguimiento  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-REC-DOC` y en la captura de pantalla de la vista de rectificación documentaria).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Submódulo: `RECTIFICACIÓN DE DOCUMENTOS`:  
  1. **Consola de Búsqueda y Contexto:** Campo de entrada para búsqueda unívoca por Código de Seguimiento, tarjeta informativa de lectura con los metadatos esenciales del candidato (*Código de seguimiento*, *Nombre de estación*, *Etapa actual*, *Estado del requerimiento*, *Fecha de creación* y *Fecha de Puesta en Servicio*), y aviso orientador de negocio.  
  2. **Paneles Dinámicos de Sustitución Documentaria:** Agrupadores temáticos organizados según el avance y aprobación formal de cada etapa (*Gestión de Búsqueda*, *Gestión de Proyecto*, *Gestión Administrativa*, *Gestión de Obra*, *Gestión de Energía* y *Gestión de Implementación*), habilitando selectores de archivo con enlace de descarga del documento previo exclusivamente para aquellos expedientes que figuren en estado `Validado`.  
  3. **Flujo de Confirmación y Persistencia:** Ventana de confirmación (*"¿Estás seguro que deseas rectificar los documentos?"*), actualización segura del expediente en el repositorio documental corporativo, conservación estricta del avance operativo del candidato y confirmación visual inmediata del resultado por cada documento sustituido.  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Como **Administrador del Sistema / Administrador de Búsqueda y Saneamiento**: Con facultades de gestión y supervisión general, para subsanar errores materiales, sustituir expedientes con firmas actualizadas o incorporar adendas documentales sobre candidatos de cualquier empresa colaboradora a nivel nacional.  
  - Como **Regularizador de Documentos B&S / Gestor de Despliegue Móvil**: Con autorización específica para regularización documental (*Regularizar documentos BYS*), para consultar expedientes aprobados bajo su ámbito operativo y sustituir documentos observados por auditorías externas o requerimientos regulatorios sin suspender la operación del sitio.  
  - Como **Usuario sin Permisos de Regularización**: Para recibir de forma inmediata el mensaje de acceso restringido (*"Usted no tiene permisos para ver esta sección."*) asegurando las políticas de control y seguridad funcional.  
  *(✅ Roles y permisos verificados en el catálogo corporativo).*
- **Acción / Necesidad (Quiero):**  
  1. Acceder a la sección `RECTIFICACIÓN DE DOCUMENTOS` desde el menú de Búsqueda y Saneamiento y visualizar la pantalla distribuida en dos áreas de trabajo (*Área Izquierda: Búsqueda y Datos de Seguimiento*, *Área Derecha: Formulario de Rectificación de Documentos*).  
  2. Digitar el **Código de Seguimiento** del candidato (ej: `CSA-TOR-COLO-2026&04-425-4` o `CSR-...`) en el campo de texto y presionar el botón **`BUSCAR`** para consultar el expediente en tiempo real.  
  3. Visualizar en el área izquierda la tarjeta consolidada `Datos del seguimiento` con los datos informativos de solo lectura (*Código de seguimiento*, *Nombre estación*, *Etapa Alta*, *Estado de req. alta*, *Fecha de creación* y *Fecha Puesta en Servicio*), junto al aviso informativo: *"Importante: Solo se muestran opciones de rectificación para documentos validados."*  
  4. En el área derecha, evaluar la situación operativa del candidato:  
     - Si el requerimiento se encuentra en estado `Trunco en B&S` o `Trunco en Implementación`, o si su etapa actual es `Gestión Búsqueda`, visualizar el mensaje de restricción: *"No hay acciones disponibles para la Etapa Alta actual."*  
     - Si el requerimiento se encuentra en etapas posteriores hábiles, visualizar exclusivamente las secciones y campos de aquellos documentos cuyo expediente figure formalmente como **`Validado`**:  
       - **Gestión de Búsqueda:** Campo `Documento RF` (formatos `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`, máx 5MB) y enlace interactivo `ARCHIVO SUBIDO 🔗` para descargar el documento vigente.  
       - **Gestión de Proyecto:** Campos `Archivo para Fotomontaje`, `Archivo de anteproyecto`, `Archivo checklist AP` y `Póliza de Seguro` (formatos admitidos, máx 5MB) con sus respectivos enlaces de descarga.  
       - **Gestión Administrativa:** Campos `Contrato individual`, `Contrato Tercero` (habilitado condicionalmente solo si el sitio corresponde a predio privado) y `Checklist Torrero` (máx 5MB) con sus enlaces de descarga.  
       - **Gestión de Obra:** Campo `LPE` (formatos `.xlsx, .xls, .pdf, .doc, .docx`, máx 5MB) y enlace de descarga.  
       - **Gestión de Energía:** Campos independientes `Reporte AC` y `Reporte DC` (formatos comprimidos `.zip, .rar`, máx 20MB) habilitados según la aprobación de cada suministro, con enlaces de descarga.  
       - **Gestión de Implementación / Acta Aceptación:** Campo `Acta Aceptación` (formatos `.xlsx, .xls, .pdf, .doc, .docx`, máx 5MB) y enlace de descarga.  
       - **Gestión de Implementación / Carta Inicio:** Campo `Carta de inicio` (formatos `.xlsx, .xls, .pdf, .doc, .docx`, máx 5MB) y enlace de descarga.  
  5. Seleccionar los archivos de reemplazo correspondientes desde el equipo local en los campos de carga que se requiera regularizar.  
  6. Presionar el botón principal **`GUARDAR`** para abrir la ventana de confirmación `Confirmar Envío` con la consulta: *"¿Estás seguro que deseas rectificar los documentos?"*.  
  7. Confirmar la operación en la ventana emergente para que el sistema actualice los archivos en el repositorio documental corporativo, conserve inalterable el avance del requerimiento y despliegue el mensaje de éxito (*"Datos cargados."*) junto al indicador verde (*"¡Se cargó correctamente!"*) bajo cada documento actualizado.  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Disponer de un procedimiento ágil, seguro y formal para actualizar documentación técnica, legal y regulatoria previamente aprobada (adendas contractuales, planos con sellos municipales actualizados o pólizas renovadas), sin requerir retrocesos operativos que invaliden aprobaciones ya concedidas, asegurando que las estaciones mantengan su continuidad operativa, su puesta en servicio y su reconocimiento legal sin reiniciar el ciclo de vida del sitio.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia representa el **Procedimiento Excepcional de Rectificación y Regularización Documentaria Post-Aprobación** dentro de la Épica **`HL-SIT-003` (HL-140)**, complementando los flujos de registro y validación de las Etapas 3 a 8 (`HU-SIT-047` a `HU-SIT-059`) y la consulta histórica de auditoría (`HU-SIT-060`):  
  1. **La Necesidad Operativa:**  
     Durante el ciclo de vida de búsqueda y saneamiento, los expedientes presentados por las empresas colaboradoras son evaluados por diferentes especialistas de Integratel (Ingeniería RF, Proyecto, Legal, Obra, Energía e Implementación). Posteriormente a la aprobación formal (`Validado`), surgen requerimientos legítimos de actualización documental (ej. renovación periódica de pólizas de seguro, suscripción de adendas contractuales notariales, rectificación de numeración de planos o requerimientos de fiscalización municipal).  
  2. **Preservación del Avance Operativo:**  
     Revertir administrativamente una etapa para cambiar un documento provocaría la anulación de aprobaciones intermedias, detendría frentes de obra paralelos y arriesgaría la vigencia de la Fecha de Puesta en Servicio (`P.E.S.`) y la operatividad de la estación en el inventario (`RN-SIT-023`).  
  3. **Mecanismo Quirúrgico de Rectificación:**  
     La rectificación documentaria permite sustituir los archivos sustentatorios **manteniendo estrictamente inalterable el flujo operativo**, la etapa actual del candidato y su condición activa en el inventario.  
  4. **Condición de Validación Previa (`RN-SIT-287`):**  
     Para garantizar la integridad del proceso, **únicamente se habilitan opciones de sustitución para aquellos documentos cuya etapa previa haya sido evaluada y aprobada con dictamen `Validado`**. Los expedientes pendientes de revisión o devueltos con observaciones deben gestionarse exclusivamente a través de sus formularios regulares de etapa.  
  5. **Vinculación con el Flujo de Procesos Oficial:**  
     El procedimiento operativo está modelado en el diagrama de proceso oficial [`02_contexto/flujos/sites_inventory/rectificacion_documentaria_bys.md`](../../02_contexto/flujos/sites_inventory/rectificacion_documentaria_bys.md) (`FLUJO-SIT-REC-DOC`) y articulado con el macro-flujo [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).

- **Paso previo en la operación (✅ Entregado):**  
  El candidato ha avanzado en el flujo de Búsqueda y Saneamiento y cuenta con al menos una etapa aprobada formalmente por los evaluadores de Integratel (Estudio RF, Anteproyecto, Saneamiento y Contratos, Licencia de Obra LPE, Suministro de Energía AC/DC, Acta de Aceptación o Carta de Inicio en estado `Validado`). El usuario autorizado accede ingresando el Código de Seguimiento asignado al sitio (`HU-SIT-046`).

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez confirmada la sustitución, los documentos rectificados quedan disponibles de inmediato en el repositorio institucional. Cualquier consulta posterior en la Ficha Consolidada de Histórico B&S (`HU-SIT-060`) o en las consultas de seguimiento descargará la versión más reciente del archivo, manteniéndose la fecha original de aprobación de la etapa sin alteraciones en el ciclo de vida del candidato.

- **Premisa de Estado Operativo:**  
  - **Inhabilitado para Sitios Truncos:** Si el candidato se encuentra en estado `Trunco en B&S` o `Trunco en Implementación`, el proceso de rectificación queda inhabilitado, mostrando el mensaje: *"No hay acciones disponibles para la Etapa Alta actual."*.  
  - **Inhabilitado para Gestión Búsqueda Inicial:** Si el candidato se encuentra en la etapa inicial `Gestión Búsqueda`, no se habilitan opciones de rectificación al tratarse de una fase preliminar sin aprobaciones consolidadas.  
  - **Invariante Operativa:** La rectificación documentaria **no modifica** el estado del requerimiento de alta, no altera la etapa alcanzada, no modifica la condición activa ni operativa del sitio en el inventario, ni revierte la Fecha de Puesta en Servicio registrada (`RN-SIT-287`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento (Búsqueda)** | Campo de texto con botón integrado | **Sí** | Permite ingresar el código unívoco de seguimiento del candidato (ej: `CSA-TOR-COLO-2026&04-425-4`). Admite confirmación mediante la tecla Enter o pulsando el botón BUSCAR. | ✅ Dato entregado. |
| **Botón BUSCAR** | Botón de acción con indicador de procesamiento | **Sí** | Ejecuta la búsqueda del expediente. Durante la búsqueda, se deshabilita temporalmente mostrando un indicador de procesamiento. Al localizar el expediente, despliega los datos del seguimiento en pantalla y emite la notificación (*"Datos cargados."*). Si no se localiza el código, emite el mensaje de error (*"No se pudo cargar los datos."*). | ✅ Dato entregado. |
| **Código de seguimiento (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega el código de seguimiento del candidato identificado (ej: `CSA-TOR-COLO-2026&04-425-4`). | ✅ Dato entregado. |
| **Nombre estación (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega el nombre oficial del nodo o estación asignado al candidato (ej: `JOB_ENCANTADA`). | ✅ Dato entregado. |
| **Etapa Alta (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega la denominación textual de la etapa operativa en la que se encuentra el candidato (ej: `Gestion Implementacion`, `Gestion Entrega de Obra`, `Gestion Administrativa`). | ✅ Dato entregado. |
| **Estado de req. alta (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega el estado general del requerimiento de alta (ej: `Finalizado Implementación`, `En Proceso de Implementación`, `Finalizado B&S`, `En Proceso B&S`). | ✅ Dato entregado. |
| **Fecha de creación (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega la fecha y hora de creación del seguimiento en formato estándar: `dd/MM/yyyy hh:mm:ss a` (ej: `08/04/2026 11:13:07 AM`). | ✅ Dato entregado. |
| **Fecha Puesta en Servicio (Tarjeta)** | Etiqueta de texto de solo lectura | No | Despliega la fecha de puesta en servicio en formato `dd/MM/yyyy` (ej: `21/07/2026`). Si el candidato aún no cuenta con fecha de puesta en servicio, despliega un guion (`-`). | ✅ Dato entregado. |
| **Aviso Informativo Contextual** | Aviso informativo en recuadro | No | Se despliega en el área izquierda tras una búsqueda exitosa con el texto: *"Importante: Solo se muestran opciones de rectificación para documentos validados."* | ✅ Dato entregado. |
| **Aviso de Restricción por Etapa/Estado** | Mensaje de restricción en recuadro | No | Se despliega en el área derecha cuando el candidato se encuentra en estado `Trunco en B&S`, `Trunco en Implementación` o en la etapa preliminar `Gestión Búsqueda`, indicando: *"No hay acciones disponibles para la Etapa Alta actual."* | ✅ Dato entregado. |
| **Documento RF** | Selector de archivo adjunto | No | Desplegado exclusivamente si la propuesta RF figura en estado `Validado`. Permite adjuntar el archivo de reemplazo del expediente de radiofrecuencia. Extensiones permitidas: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Tamaño máximo: **5 MB**. | ✅ Dato entregado. |
| **Descarga Documento RF Previo** | Enlace interactivo de descarga | No | Renderizado bajo el selector de RF con la etiqueta interactiva `ARCHIVO SUBIDO 🔗` cuando existe un documento previo registrado. Al pulsarse, descarga una copia del archivo vigente. | ✅ Dato entregado. |
| **Archivo para Fotomontaje** | Selector de archivo adjunto | No | Desplegado en la sección `Gestión de Proyecto` si Anteproyecto está `Validado`. Permite seleccionar la simulación visual/fotomontaje de reemplazo. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Fotomontaje Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el fotomontaje previamente aprobado. | ✅ Dato entregado. |
| **Archivo de anteproyecto** | Selector de archivo adjunto | No | Desplegado en `Gestión de Proyecto` si Anteproyecto está `Validado`. Permite adjuntar los planos de arquitectura y diseño estructural actualizados. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Anteproyecto Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar los planos de arquitectura vigentes. | ✅ Dato entregado. |
| **Archivo checklist AP** | Selector de archivo adjunto | No | Desplegado en `Gestión de Proyecto` si Anteproyecto está `Validado`. Permite adjuntar la lista de verificación de anteproyecto. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Checklist AP Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el checklist AP registrado. | ✅ Dato entregado. |
| **Póliza de Seguro** | Selector de archivo adjunto | No | Desplegado en `Gestión de Proyecto` si Anteproyecto está `Validado`. Permite adjuntar la póliza de seguro de responsabilidad civil renovada o subsanada. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Póliza de Seguro Previa** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar la póliza de seguro vigente. | ✅ Dato entregado. |
| **Contrato individual** | Selector de archivo adjunto | No | Desplegado en `Gestión Administrativa` si Saneamiento está `Validado`. Permite adjuntar el contrato individual de arrendamiento rectificado. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Contrato Individual Previo**| Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el contrato individual vigente. | ✅ Dato entregado. |
| **Contrato Tercero** | Selector de archivo adjunto | Condicional | Desplegado en `Gestión Administrativa` únicamente cuando Saneamiento está `Validado` **Y** la instalación corresponde a propiedad privada (no vía pública). Permite adjuntar contrato con terceros propietarios. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Contrato Tercero Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el contrato con terceros vigente. | ✅ Dato entregado. |
| **Checklist Torrero** | Selector de archivo adjunto | No | Desplegado en `Gestión Administrativa` si Saneamiento está `Validado`. Permite adjuntar la lista de chequeo legal/técnica del torrero. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Checklist Torrero Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el checklist torrero vigente (si cuenta con archivo registrado). | ✅ Dato entregado. |
| **LPE** | Selector de archivo adjunto | No | Desplegado en `Gestión de Obra` si Entrega de Obra está `Validado`. Permite adjuntar el documento de Licencia o Acta de Entrega de Obra (LPE) rectificado. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga LPE Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el documento LPE vigente. | ✅ Dato entregado. |
| **Reporte AC** | Selector de archivo adjunto | No | Desplegado en `Gestión de Energia` si Saneamiento está `Validado` y Energía AC está `Validado`. Permite adjuntar el expediente de suministro eléctrico alterno rectificado. Extensiones: `.zip, .rar`. Máx: **20 MB**. | ✅ Dato entregado. |
| **Descarga Reporte AC Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el reporte AC vigente. | ✅ Dato entregado. |
| **Reporte DC** | Selector de archivo adjunto | No | Desplegado en `Gestión de Energia` si Saneamiento está `Validado` y Energía DC está `Validado`. Permite adjuntar el expediente de corriente continua (rectificadores/baterías) rectificado. Extensiones: `.zip, .rar`. Máx: **20 MB**. | ✅ Dato entregado. |
| **Descarga Reporte DC Previo** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el reporte DC vigente. | ✅ Dato entregado. |
| **Acta Aceptación** | Selector de archivo adjunto | No | Desplegado en `Gestión de Implementación/Acta Aceptación` si el Acta figura como `Validado`. Permite adjuntar el acta de aceptación rectificada. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Acta Aceptación Previa** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar el acta de aceptación vigente. | ✅ Dato entregado. |
| **Carta de inicio** | Selector de archivo adjunto | No | Desplegado en `Gestión de Implementación/Carta Inicio` si la Carta de Inicio figura como `Validado`. Permite adjuntar la carta de inicio rectificada. Extensiones: `.xlsx, .xls, .pdf, .doc, .docx`. Máx: **5 MB**. | ✅ Dato entregado. |
| **Descarga Carta de Inicio Previa** | Enlace interactivo de descarga | No | Enlace `ARCHIVO SUBIDO 🔗` para descargar la carta de inicio vigente. | ✅ Dato entregado. |
| **Botón GUARDAR** | Botón de confirmación principal | **Sí** | Visible si la etapa no es Gestión Búsqueda. Al hacer clic, abre la ventana modal de confirmación `Confirmar Envío`. | ✅ Comportamiento As-Is confirmado: Permanece habilitado sin validación previa de selección obligatoria de archivos (se mantiene idéntico al sistema legacy). |
| **Modal: Diálogo Confirmar Envío** | Ventana modal de confirmación | **Sí** | Despliega el título *"Confirmar Envío"* y la pregunta *"¿Estás seguro que deseas rectificar los documentos?"*, con botones CANCELAR y CONFIRMAR. | ✅ Dato entregado. |
| **Feedback de Carga por Archivo** | Indicador visual de resultado | No | Se muestra inmediatamente debajo del selector de archivo tras guardar: en verde (*"¡Se cargó correctamente!"*) si el reemplazo fue exitoso, o en rojo (*"No se pudo cargar el archivo, reintente."*) si ocurrió un problema durante la carga. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - Modificación o alteración de datos alfanuméricos del candidato (coordenadas geográficas, direcciones, tipología de torre, propietarios de renta, montos de alquiler, suministros eléctricos o fechas pactadas), los cuales deben gestionarse a través de sus opciones de edición respectivas.  
> - Conmutación o cambio en el estado del requerimiento de alta o en el estado de aprobación formal de las etapas operativas.  
> - Rectificación de expedientes que se encuentren en estado `Pendiente Validación`, `Devuelto` o `Rechazado`, los cuales deben subsanarse mediante los formularios regulares de las etapas 3 a 8.  
> - Rectificación de licencias municipales específicas (FUIT, Declaración Jurada, DGAC, CIRA, DIA), las cuales se gestionan mediante la sección de Licencias en Gestión Administrativa (`HU-SIT-051`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas rigurosamente contra el catálogo central de `01_glosario/reglas_negocio/`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC)** | El usuario debe contar con credenciales de acceso activas y rol autorizado con permiso específico para regularización documental (*Regularizar documentos BYS*). Si no posee la autorización correspondiente, se restringe el acceso a la pantalla con un mensaje informativo. | ✅ Comportamiento As-Is confirmado: Acceso restringido exclusivamente a roles internos autorizados (*Administrador*, *Regularizador de documentos BYS*, *Gestor de Despliegue Móvil*). No se habilita modo de solo lectura para usuarios sin autorización. |
| **`RN-GLO-004`** | **Interacción Asíncrona / Integraciones** | La sustitución de documentos en el repositorio de expedientes garantiza la actualización íntegra del nuevo archivo y el retiro de la versión previa obsoleta, asegurando la consistencia documental sin interrumpir las operaciones en curso. | ✅ Validado. |
| **`RN-GLO-006`** | **Estándar de Archivos y Límites de Carga** | Los documentos generales (RF, planos, fotomontajes, contratos, LPE, actas) no deben superar **5 MB** y deben cumplir con las extensiones admitidas (`.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip`). Los reportes de energía AC y DC admiten archivos comprimidos (`.zip, .rar`) de hasta **20 MB**. | ✅ Validado. |
| **`RN-SIT-005`** | **Segregación de Visibilidad por Rol / Empresa** | La consulta de expedientes respeta la asignación del candidato: el usuario solo visualiza y gestiona información dentro de su ámbito de competencia corporativa. | ✅ Comportamiento As-Is confirmado: Las Empresas Colaboradoras externas no poseen acceso a este módulo; la rectificación post-aprobación es potestad exclusiva del personal interno de Integratel debidamente autorizado. |
| **`RN-SIT-019`** | **Estructura del Código de Seguimiento** | El parámetro de búsqueda debe corresponder a un código de seguimiento válido con nomenclatura oficial: prefijo `CSA` (Plan Móvil) o `CSR` (Reubicaciones), seguido del tipo de adquisición, año/mes, identificador y correlativo de candidato. | ✅ Validado. |
| **`RN-SIT-020`** | **Validación de Gestión de Búsqueda (RF)** | La sección de Búsqueda solo se habilita para rectificación si la propuesta RF previa fue aprobada formalmente con dictamen `Validado`. | ✅ Validado. |
| **`RN-SIT-021`** | **Condicionalidad de Contratos y Energía** | El documento `Contrato Tercero` se despliega únicamente si el sitio corresponde a predio privado (no vía pública). Los reportes AC y DC se despliegan de forma independiente según el estado `Validado` de cada suministro. | ✅ Validado. |
| **`RN-SIT-022`** | **Validación de Entrega de Obra (LPE)** | La sección de Obra solo se habilita para rectificación si el documento LPE previo fue dictaminado formalmente como `Validado`. | ✅ Validado. |
| **`RN-SIT-023`** | **Validación de Implementación y Puesta en Servicio** | Las secciones de Acta de Aceptación y Carta de Inicio se habilitan independientemente según su estado `Validado`. La rectificación no altera la Fecha de Puesta en Servicio ni la operatividad del sitio en el inventario. | ✅ Validado. |
| **`RN-SIT-287`** | **Rectificación Documentaria Controlada y Preservación de Estados** | 1) Exclusividad de reemplazo para documentos validados. 2) Invariabilidad absoluta del estado del requerimiento de alta y de las etapas operativas. 3) Bloqueo de rectificación en estados truncos o en la etapa preliminar Gestión Búsqueda. 4) Sustitución del archivo en el repositorio institucional conservando la fecha de validación original. | ✅ Comportamiento As-Is confirmado: No registra bitácora forense de archivo anterior; sustituye el archivo directamente en el repositorio conservando la fecha de validación y el estado original del expediente. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Notificación de Éxito al Buscar Expediente:** `MSG-SIT-SUC-024`  
  *Texto oficial (Mensaje emergente):* *"Datos cargados."*
- **Notificación de Éxito al Descargar Archivo Previo:** `MSG-SIT-SUC-025`  
  *Texto oficial (Mensaje emergente):* *"Se descargo el archivo."*
- **Notificación de Éxito al Guardar Rectificación:** `MSG-SIT-SUC-026`  
  *Texto oficial (Mensaje emergente):* *"Datos cargados."*
- **Indicador Visual de Éxito por Archivo (En Pantalla):** `MSG-SIT-SUC-027`  
  *Texto oficial (Aviso en verde):* *"¡Se cargó correctamente!"*
- **Mensaje de Confirmación (Ventana de Confirmación):** `MSG-SIT-CNF-003`  
  *Texto oficial:*  
  - *Encabezado:* *"Confirmar Envío"*  
  - *Cuerpo:* *"¿Estás seguro que deseas rectificar los documentos?"*  
  - *Acciones:* `[Cancelar]` / `[Confirmar]`
- **Mensajes de Error y Restricción:**
  - `MSG-SIT-ERR-036`: *"Usted no tiene permisos para ver esta sección."* (Acceso restringido por permisos de usuario).
  - `MSG-SIT-ERR-037`: *"No se pudo cargar los datos."* (Expediente no encontrado o error al consultar el código de seguimiento).
  - `MSG-SIT-ERR-038`: *"No hay acciones disponibles para la Etapa Alta actual."* (Restricción por estado trunco o etapa preliminar).
  - `MSG-SIT-ERR-039`: *"No se pudo cargar el archivo, reintente."* (Indicador visual de error ante fallo al procesar un documento).
  - `MSG-SIT-ERR-040`: *"Algo salió mal, por favor intente nuevamente."* (Error al descargar el archivo seleccionado).
  - `MSG-SIT-ERR-041`: *"Archivo no válido"* (Archivo con formato no admitido o con inconsistencias).
- **Mensajes adicionales considerados:**
  - `MSG-SIT-ERR-045`: Descartado conforme a la confirmación As-Is (el sistema legacy permite pulsar Guardar sin adjuntar archivos nuevos, procesando el formulario sin emitir bloqueo).
  - `MSG-SIT-ERR-046`: *"El archivo supera el límite máximo permitido de {limite_mb} MB."* (Validación de tamaño máximo permitido según `RN-GLO-006`).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Consola As-Is de Rectificación de Documentos en Búsqueda y Saneamiento
* **Archivo local:** [`assets/vista_rectificacion_documentos_busqueda_saneamiento.PNG`](assets/vista_rectificacion_documentos_busqueda_saneamiento.PNG)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la interfaz operativa del submódulo `Rectificación de documentos` en el sistema legacy HubLean:
  - **Barra Lateral Izquierda:** Menú de navegación con la sección `BÚSQUEDA & SANEAMIENTO` expandida y la opción `RECTIFICACIÓN DE DOCUMENTOS` activa.
  - **Área Izquierda (Búsqueda y Metadatos):**  
    - Control de entrada con el Código de Seguimiento ingresado: `CSA-TOR-COLO-2026&04-425-4` y botón primario azul `BUSCAR`.  
    - Tarjeta contenedora `Datos del seguimiento` mostrando: *Código de seguimiento* (`CSA-TOR-COLO-2026&04-425-4`), *Nombre estación* (`JOB_ENCANTADA`), *Etapa Alta* (`Gestion Implementacion`), *Estado de req. alta* (`Finalizado Implementación`), *Fecha de creación* (`08/04/2026 11:13:07 AM`) y *Fecha Puesta en Servicio* (`21/07/2026`).  
    - Aviso informativo en recuadro azul: *"Importante: Solo se muestran opciones de rectificación para documentos validados."*  
  - **Área Derecha (Formularios Temáticos por Etapa):**  
    - **Gestión de Búsqueda:** Control para `Documento RF` con selector de archivo, leyenda de formatos admitidos (5MB máx) y botón interactivo `ARCHIVO SUBIDO 🔗` para descarga del expediente previo.  
    - **Gestión de Proyecto:** Grilla de 2 columnas con los controles para `Archivo para Fotomontaje`, `Archivo de anteproyecto`, `Archivo checklist AP` y `Póliza de Seguro`, todos con indicador `ARCHIVO SUBIDO 🔗`.  
    - **Gestión Administrativa:** Controles para `Contrato individual` (`ARCHIVO SUBIDO 🔗`), `Contrato Tercero` (`ARCHIVO SUBIDO 🔗`) y `Checklist Torrero`.  
    - **Gestión de Obra:** Control para `LPE` con selector de archivo.  
* **Comportamiento esperado en el nuevo sistema:** Mantener la estructura de pantalla organizada en dos áreas funcionales, con retroalimentación clara del estado de carga y soporte ágil para adjuntar los archivos de reemplazo.

### Referencia Visual 02: Mockup To-Be Propuesto
* ✅ **[Comportamiento As-Is Confirmado]:** Se mantiene la descarga directa del archivo mediante el botón `ARCHIVO SUBIDO 🔗`, sin visor o previsualizador embebido en pantalla, preservando exactamente el comportamiento y la experiencia de usuario del sistema legacy.

---

## 7. Referencias Documentales y Trazabilidad

- **Diagrama de Proceso E2E Oficial:** [`02_contexto/flujos/sites_inventory/rectificacion_documentaria_bys.md`](../../02_contexto/flujos/sites_inventory/rectificacion_documentaria_bys.md) (`FLUJO-SIT-REC-DOC`).
- **Macro-Flujo de Búsqueda y Saneamiento:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).
- **Ficha Maestra de Descomposición de Épica:** Épica Madre `HL-SIT-003` (proceso macro `HL-140` en `02_contexto/matriz_procesos_operaciones.csv` y fila `HU-SIT-062` en `02_contexto/matrices/matriz_sites_inventory.csv`).
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-005`, `RN-SIT-019`, `RN-SIT-020`, `RN-SIT-021`, `RN-SIT-022`, `RN-SIT-023`, `RN-SIT-287`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-004`, `RN-GLO-006`).
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).
- **Historias de Usuario Relacionadas:**
  - `HU-SIT-046`: Recepción, Designación y Generación de Código de Seguimiento.
  - `HU-SIT-047` / `HU-SIT-048`: Registro y Validación de Gestión de Búsqueda (RF).
  - `HU-SIT-049` / `HU-SIT-050`: Registro y Validación de Anteproyecto (Gestión de Proyecto).
  - `HU-SIT-051` / `HU-SIT-052` / `HU-SIT-053`: Registro y Validación de Saneamiento y Contratos (Gestión Administrativa).
  - `HU-SIT-054`: Registro y Validación de Entrega de Obra (LPE).
  - `HU-SIT-055` / `HU-SIT-056`: Registro y Validación de Suministro de Energía AC/DC.
  - `HU-SIT-057` / `HU-SIT-058` / `HU-SIT-059`: Registro y Validación de Acta de Aceptación, Carta de Inicio y Fecha P.E.S.
  - `HU-SIT-060`: Bandeja Histórica de Seguimiento E2E y Ficha Consolidada.
- **URL Sistema Actual (Legacy):** `https://hublean.telefonica.com.pe/searchsanitation/document-rectification`
- **Jira / Requerimiento Origen:** `PROJ-SIT-BYS-RECT-062 / EPIC-HL-SIT-003`
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
