---
id: HU-SIT-057
title: Registro y Validación de Acta de Aceptación en Gestión de Implementación
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-054
  - HU-SIT-056
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-022
  - RN-SIT-023
  - RN-SIT-272
  - RN-SIT-273
  - RN-SIT-274
  - RN-SIT-275
  - RN-SIT-276
  - RN-GLO-002
  - RN-GLO-004
status: Draft
priority: High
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

- **Código / ID de Historia:** `HU-SIT-057`  
  *(✅ Dato Entregado — correspondiente a la Fase 8.1 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` e inserta en el ciclo de vida tras la concurrencia de `HU-SIT-054` y `HU-SIT-056`).*
- **Título de la Historia:** Registro y Validación de Acta de Aceptación en Gestión de Implementación  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-IMP` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 8: `Gestión de Implementación` $\rightarrow$ Sub-pestañas: `REGISTRO DE ACTA DE ACEPTACIÓN` y `VALIDACIÓN DE ACTA DE ACEPTACIÓN` $\rightarrow$ Paneles laterales y Diálogos modales de atención y evaluación (Panel de Registro de Acta de Aceptación, Diálogo modal de Aprobación, Panel de Observación, Panel de Truncamiento y Panel de Detalle de Acta)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Registro y Edición: Empresa Colaboradora (`Torrero` o `Contratista`) con permisos de `Registrar Acta Aceptación` y `Editar Acta Aceptacion`.  
  - Para Evaluación y Validación: Gestor de Implementación de Integratel con permisos de `Validar Acta Aceptacion` (y `Validar Contratos` para truncar).  
  - Para Auditoría y Consulta: Rol `Planificador` con permisos para visualización del log histórico de acciones (`Ver Log`).  
  *(✅ Roles y permisos verificados en el catálogo de roles y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Empresa Colaboradora**: Acceder a la bandeja de `Gestión de Implementación` en la sub-pestaña `REGISTRO DE ACTA DE ACEPTACIÓN`, filtrar y localizar el candidato asignado en macro-estado `En Proceso de Implementación`, desplegar el panel lateral de atención:  
     - Si el expediente fue devuelto con observaciones por Integratel, consultar en la cabecera el panel destacado de observaciones con los motivos de devolución.  
     - Seleccionar la `Fecha Acta de Aceptación` mediante el selector interactivo de fechas (`RN-SIT-272`).  
     - Adjuntar obligatoriamente el expediente sustentatorio `Acta de Aceptación *` (formatos admitidos: `.pdf, .doc, .docx, .xls, .xlsx, .zip, .rar`, tamaño máximo: **10 MB**). Si se encuentra en modo edición, poder descargar el archivo previamente subido o reemplazarlo por un nuevo documento subsanado.  
     - Guardar la información para conmutar el expediente a estado **`Pendiente Validación`** e inhabilitar la edición temporalmente hasta el pronunciamiento de Integratel (`RN-SIT-272`).  
  2. Como **Gestor de Implementación Integratel**: Acceder a la sub-pestaña `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, filtrar los expedientes en estado `Pendiente Validación` y dictaminar una de tres resoluciones técnicas (`RN-SIT-273`):  
     - **Ver Detalle:** Inspeccionar en modo solo lectura la cabecera del sitio, la fecha registrada en formato local (`dd/MM/yyyy`) y descargar el archivo original adjunto (`RN-SIT-276`).  
     - **Aprobar:** Confirmar la aprobación en el diálogo modal de confirmación (*"¿Esta seguro que desea aprobar?"*) para transicionar el Acta de Aceptación a estado **`Validado`**, liberando de manera inmediata el candado bloqueante para que la Empresa Colaboradora pueda registrar la Carta de Inicio en la siguiente sub-etapa (`RN-SIT-274`).  
     - **Observar:** Abrir el panel lateral de observación, ingresar obligatoriamente el motivo descriptivo en `Observación *` y registrar para devolver el expediente a estado **`Devuelto`**, reactivando la edición de la EECC en la bandeja de registro con el panel de observaciones visible (`RN-SIT-273`).  
     - **Truncar:** Abrir el panel lateral de truncamiento, capturar obligatoriamente la `Fecha Trunco *` y el `Motivo de trunco *` para transicionar el requerimiento al estado terminal **`Trunco en Implementación`** (`RN-SIT-275`), preservando el Código Único en inventario como `Activo` pero `Inoperativo`.  
  3. Como **Planificador**: Desplegar el menú contextual de fila (`⋮`) y ejecutar la opción `Ver Log` para auditar la cronología de movimientos, fechas de atención, evaluadores y bitácora de observaciones históricas (`RN-GLO-002`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Certificar formal, técnica y documentalmente la culminación y conformidad de las obras civiles y adecuaciones estructurales de la estación celular, garantizando que el emplazamiento se encuentra en condiciones óptimas para el inicio de instalación y montaje de equipamiento de telecomunicaciones activo, liberando el candado operativo de gobernanza para la emisión de la Carta de Inicio y previniendo sobrecostos o reprocesos por obras no recepcionadas formalmente.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 8.1: Registro y Validación de Acta de Aceptación** de la etapa de **Gestión de Implementación** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`):  
  1. **Handoff y Precondición Concurrente de Entrada:**  
     - El candidato de sitio completó previamente la Etapa 6 de Entrega de Obra en `HU-SIT-054` con la validación formal del archivo LPE por parte del Gestor de Obra.  
     - Asimismo, completó la Etapa 7 de Gestión de Energía en `HU-SIT-055` y `HU-SIT-056` con la aprobación dual e independiente de los frentes de Energía AC (suministro comercial) y Energía DC (rectificadores y baterías).  
     - La concurrencia exitosa de ambas etapas (`RN-SIT-022`, `RN-SIT-270`) promovió automáticamente el requerimiento al macro-estado **`En Proceso de Implementación`** y aperturó la Etapa 8: **`Gestión de Implementación`**.  
  2. **Interacción en Sub-pestaña "REGISTRO DE ACTA DE ACEPTACIÓN" (Empresa Colaboradora):**  
     - La EECC asignada accede a `Gestión de Implementación` $\rightarrow$ sub-pestaña `REGISTRO DE ACTA DE ACEPTACIÓN`.  
     - Cuenta con filtros por `Cod. Seguimiento`, `Nombre de Estación`, `Etapa Alta` y `Estado Acta de Aceptación`.  
     - En la grilla, la columna `Acta de Aceptación` presenta la etiqueta de estado de validación:  
       * `Por atender EECC` (pendiente de registro inicial).  
       * `Pendiente Validación` (enviado a Integratel).  
       * `Devuelto` (observado por Integratel, con edición reactivada).  
       * `Validado` (aprobado formalmente).  
       * `Rechazado` (truncado en implementación).  
     - Botón de acción contextual:  
       * `Atender / Registrar`: Si el requerimiento no ha sido atendido.  
       * `Editar`: Si fue devuelto con observaciones por Integratel.  
       * `Visualizar detalle`: Si se encuentra en `Pendiente Validación` o `Validado` (modo solo lectura).  
  3. **Panel Lateral de Registro:**  
     - Presenta la cabecera contextual: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA` y `ETAPA ALTA ACTUAL`.  
     - Si el estado es `Devuelto`, despliega el panel destacado de observaciones con los motivos de devolución.  
     - En el bloque `ACTA DE ACEPTACIÓN`:  
       * Control de carga de archivo `Acta de Aceptación *`: Obligatorio en modo registro (formatos admitidos: `.pdf, .doc, .docx, .xls, .xlsx`, máx. 10 MB). En modo edición, muestra el botón de descarga del archivo cargado previamente y permite reemplazarlo.  
       * Selector de fecha `Fecha Acta de Aceptación *`: Selector mandatorio de fecha de emisión del acta.  
     - Al presionar `GUARDAR`, persiste los datos, conmuta el componente a **`Pendiente Validación`** y emite el mensaje `MSG-SIT-SUC-010`.  
  4. **Interacción en Sub-pestaña "VALIDACIÓN DE ACTA DE ACEPTACIÓN" (Gestor Integratel):**  
     - El Gestor de Implementación visualiza la grilla con etiqueta de estado que muestra la situación de la validación.  
     - Menú contextual de fila (`⋮`) con opciones:  
       * `Ver detalle`: Despliega el panel lateral de detalle de acta en solo lectura con fecha formateada (`dd/MM/yyyy`) y botón de descarga del archivo adjunto.  
       * `Aprobar` (disponible si estado es `Pendiente Validación`): Despliega diálogo modal de confirmación. Al aceptar, conmuta a **`Validado`** (`RN-SIT-273`), emite `MSG-SIT-SUC-011` y **libera el candado bloqueante** sobre la Carta de Inicio (`RN-SIT-274`).  
       * `Observar` (disponible si estado es distinto de `Validado`): Abre el panel lateral de observación, captura obligatoriamente la observación, conmuta a **`Devuelto`**, registra en bitácora y emite `MSG-SIT-SUC-012`.  
       * `Truncar` (disponible si está en etapa Implementación y distinto de `Validado`): Abre el panel lateral de truncamiento, captura obligatoriamente fecha y motivo de trunco, transiciona el requerimiento a **`Trunco en Implementación`** (`RN-SIT-275`) y emite `MSG-SIT-SUC-013`.  

- **Paso previo en la operación (✅ Entregado):**  
  Aprobación concurrente de Entrega de Obra (LPE) en `HU-SIT-054` y de los expedientes duales de Energía AC y DC en `HU-SIT-056`, promoviendo el requerimiento a `En Proceso de Implementación`.  
- **Paso posterior en la operación (✅ Entregado):**  
  Desbloqueo de la sub-etapa 8.2: Registro de Carta de Inicio (`HU-SIT-058`), donde la EECC registra la fecha de inicio, asigna el gestor responsable, calcula el inicio de pago de renta por periodo de gracia y vincula el código de `Item Plan`, seguido por la validación final con fecha P.E.S. en `HU-SIT-059`.  

- **Premisa de Estado Operativo:**  
  El requerimiento debe encontrarse en estado `En Proceso de Implementación` y en etapa activa `Gestión de Implementación`. En el inventario general, el Código Único permanece en situación de `Activo` e `Inoperativo` originado en Fase 3 (`busqueda-saneamiento`).  

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Pestaña Superior: IMPLEMENTACIÓN** | Pestaña / Tab de Navegación | **Sí** | Permite alternar entre las sub-etapas: `REGISTRO DE ACTA DE ACEPTACIÓN`, `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, `CARTA DE INICIO` y `CÓDIGO REAL STATE`. | ✅ Dato entregado. |
| **Sub-pestaña: REGISTRO DE ACTA DE ACEPTACIÓN** | Pestaña secundaria | **Sí** | Despliega la grilla de candidatos asignados a la EECC para la captura y edición del Acta de Aceptación. | ✅ Dato entregado. |
| **Sub-pestaña: VALIDACIÓN DE ACTA DE ACEPTACIÓN** | Pestaña secundaria | **Sí** | Despliega la consola de evaluación para el Gestor de Implementación de Integratel. | ✅ Dato entregado. |
| **Filtro: Cod. Seguimiento** | Campo de texto | No | Búsqueda parcial por el código de seguimiento del sitio (ej: `CSA-TOR-NUEVO-2026&11-1133-1`). | ✅ Dato entregado. |
| **Filtro: Nombre de Estación** | Campo de texto | No | Búsqueda parcial por el nombre de planificación / estación celular. | ✅ Dato entregado. |
| **Filtro: Etapa Alta** | Lista desplegable (Selector) | No | Filtrado por la etapa de alta activa del candidato (por defecto Etapa 5: `Gestión Implementación`). | ✅ Dato entregado. |
| **Filtro: Estado Acta de Aceptación** | Lista desplegable (Selector) | No | Filtra por el estado de validación: `Por atender EECC`, `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`. | ✅ Dato entregado. |
| **Botón BUSCAR** | Botón de acción secundaria | No | Ejecuta la consulta combinando los criterios ingresados en los filtros. | ✅ Dato entregado. |
| **Botón LIMPIAR** | Botón de acción secundaria | No | Restablece los filtros y recarga la grilla completa de candidatos. | ✅ Dato entregado. |
| **Columna Grilla: Menú (⋮)** | Menú desplegable contextual | No | Visible para rol `Planificador`. Despliega la opción `Ver Log` para consultar la bitácora histórica. | ✅ Dato entregado. |
| **Columna Grilla: Cod. Seguimiento** | Texto (solo lectura) | **Sí** | Código de seguimiento alfanumérico generado en designación (ej: `CSA-TOR-...`). | ✅ Dato entregado. |
| **Columna Grilla: Código Req. Alta** | Texto (solo lectura) | **Sí** | Identificador del requerimiento de alta original (ej: `REQ-ALTA-...`). | ✅ Dato entregado. |
| **Columna Grilla: Nombre de Estación** | Texto (solo lectura) | **Sí** | Nombre formal del nodo o estación celular. | ✅ Dato entregado. |
| **Columna Grilla: Tipo de estación** | Texto (solo lectura) | No | Clasificación técnica de la estación (ej: `Torre autosoportada`, `Monopolo`, `Rooftop`). | ✅ Dato entregado. |
| **Columna Grilla: Empresa responsable** | Texto (solo lectura) | **Sí** | Razón social de la Empresa Colaboradora (Torrero o Contratista) asignada. | ✅ Dato entregado. |
| **Columna Grilla: Estado de req. alta** | Texto (solo lectura) | **Sí** | Macro-estado del requerimiento (ej: `En Proceso de Implementación`). | ✅ Dato entregado. |
| **Columna Grilla: Etapa de alta** | Texto (solo lectura) | **Sí** | Etapa actual de avance del flujo (ej: `Gestion Implementacion`). | ✅ Dato entregado. |
| **Columna Grilla: Acta de Aceptación (Registro)** | Etiqueta de estado + Botón de acción | **Sí** | Muestra indicador de estado de validación y botón de acción: `Atender / Registrar`, `Editar` o `Visualizar detalle`. | ✅ Dato entregado. |
| **Columna Grilla: Estado Acta de Aceptación (Validación)** | Etiqueta de estado + Menú contextual (⋮) | **Sí** | Muestra etiqueta de estado (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`) y menú de opciones: `Ver detalle`, `Aprobar`, `Observar`, `Truncar`. | ✅ Dato entregado. |
| **Panel lateral: Cabecera - CODIGO SEGUIMIENTO** | Texto informativo (solo lectura) | **Sí** | Muestra el código de seguimiento del sitio seleccionado en modo solo lectura. | ✅ Dato entregado. |
| **Panel lateral: Cabecera - NOMBRE DE ESTACIÓN** | Texto informativo (solo lectura) | **Sí** | Muestra el nombre de estación en modo solo lectura. | ✅ Dato entregado. |
| **Panel lateral: Cabecera - ESTADO REQ. ALTA** | Texto informativo (solo lectura) | **Sí** | Muestra el macro-estado actual en modo solo lectura. | ✅ Dato entregado. |
| **Panel lateral: Cabecera - ETAPA ALTA ACTUAL** | Texto informativo (solo lectura) | **Sí** | Muestra la etapa activa en modo solo lectura. | ✅ Dato entregado. |
| **Panel lateral: Panel OBSERVACIONES** | Panel destacado de advertencia | No | Visible únicamente si el estado de validación es `Devuelto`. Despliega el texto de no conformidad formulado por Integratel para su subsanación. | ✅ Dato entregado. |
| **Panel lateral: Botón Descarga Archivo Previo** | Botón de descarga de archivo | No | Visible en modo edición o visualización si existe un archivo previamente cargado. Permite descargar el documento para auditoría. | ✅ Dato entregado. |
| **Panel lateral: Control de carga de Acta de Aceptación \*** | Control de carga de archivo (Uploader) | **Sí** | Mandatorio en registro. Formatos admitidos: `.pdf, .doc, .docx, .xls, .xlsx, .zip, .rar`. Tamaño máximo: **10 MB**. En edición permite descarga previa y reemplazo. | ✅ Dato entregado y confirmado (incluye soporte para .zip y .rar). |
| **Panel lateral: Selector Fecha Acta de Aceptación \*** | Selector interactivo de fecha (Calendario) | **Sí** | Selector interactivo de calendario. Bloquea el guardado si no se selecciona fecha. No impone restricciones de rango temporal (comportamiento idéntico al sistema legacy). | ✅ Dato entregado y confirmado (sin restricción temporal). |
| **Panel lateral: Botón GUARDAR** | Botón de acción principal | **Sí** | Valida obligatoriedad y formato. Persiste la información, conmuta a `Pendiente Validación`, cierra el panel lateral y recarga la grilla. | ✅ Dato entregado. |
| **Diálogo modal de Aprobación: Confirmación** | Ventana modal / Diálogo | **Sí** | Despliega el encabezado: *"¿Esta seguro que desea aprobar?"* con cabecera contextual del sitio. | ✅ Dato entregado. |
| **Diálogo modal de Aprobación: Botón Aceptar** | Botón de acción principal | **Sí** | Conmuta el estado a `Validado`, libera el candado bloqueante sobre Carta de Inicio y emite notificación toast de éxito. | ✅ Dato entregado. |
| **Panel lateral de Observación: Campo Observación \*** | Campo de texto multilínea | **Sí** | Campo obligatorio para registrar el motivo de devolución. Bloquea el registro si está vacío. Describe la no conformidad técnica. Capacidad máxima estandarizada: **hasta 1000 caracteres**. | ✅ Dato entregado y confirmado (máx. 1000 caracteres). |
| **Panel lateral de Observación: Botón Registrar** | Botón de acción principal | **Sí** | Conmuta el estado a `Devuelto`, registra en bitácora de observaciones y reactiva la edición a la EECC. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Selector Fecha Trunco \*** | Selector interactivo de fecha (Calendario) | **Sí** | Selector mandatorio de la fecha en que se dictamina la inviabilidad definitiva del candidato. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Campo Motivo de trunco \*** | Campo de texto multilínea | **Sí** | Campo mandatorio para detallar la causa insubsanable que motiva el cierre por truncamiento. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Botón Registrar** | Botón de acción principal | **Sí** | Conmuta a `Trunco en Implementación`, actualiza inventario y cierra el requerimiento de forma irreversible. | ✅ Dato entregado. |
| **Panel lateral Detalle: Fecha Acta de Aceptación** | Texto (solo lectura) | **Sí** | Visualización en modo solo lectura de la fecha en formato local `dd/MM/yyyy`. | ✅ Dato entregado. |
| **Panel lateral Detalle: Botón Descargar Acta** | Botón de descarga de archivo | **Sí** | Permite descargar el archivo original cargado para su revisión en modo solo lectura. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - El registro y captura de la Carta de Inicio, cálculo de periodo de gracia y vinculación de `Item Plan` pertenecen a la historia `HU-SIT-058`.  
> - La validación de la Carta de Inicio, captura mandatoria de Fecha P.E.S., pase a `Finalizado Implementación` y parametrización del código financiero SAP Real State (IFRS16) pertenecen a la historia `HU-SIT-059`.  
> - La edición de datos contractuales de renta, cánones y propietarios de saneamiento corresponden a la etapa administrativa previa (`HU-SIT-052`).  

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Ciclo de Vida E2E y Seguimiento de Requerimientos B&S** | Todo candidato en Fase 8 debe contar con su Código de Seguimiento unívoco generado en designación (`CSA-...` o `CSR-...`) y registrar trazabilidad completa en cada transición de etapa. | ✅ Validado. |
| **`RN-SIT-022`** | **Concurrencia de Entrega de Obra y Energía para Acceso a Implementación** | El acceso a la Etapa 8 (Gestión de Implementación) exige estrictamente que tanto Entrega de Obra (LPE) como Energía dual (AC y DC) se encuentren formalmente en estado `Validado`. | ✅ Validado. |
| **`RN-SIT-023`** | **Manejo de Estados Terminales y Truncados B&S** | Define la taxonomía de truncados: `Trunco en B&S` (Fases 1 a 6) versus `Trunco en Implementación` (Fases 7 y 8). | ✅ Validado. |
| **`RN-SIT-272`** | **Registro Mandatorio de Acta de Aceptación y Expediente Sustentatorio** | Exige la captura obligatoria de `Fecha Acta de Aceptación` (sin restricción de fechas futuras/pasadas, tal cual legacy) y la carga del archivo sustentatorio (`.pdf, .doc, .docx, .xls, .xlsx, .zip, .rar`, máx. 10 MB) en modo registro. Al guardar, conmuta automáticamente a `Pendiente Validación` y emite `MSG-SIT-SUC-010`. | ✅ Validado y confirmado (admite formatos .zip/.rar). |
| **`RN-SIT-273`** | **Dictamen Resolutivo Tripartito en Validación de Acta de Aceptación** | El Gestor de Implementación dispone de tres decisiones: **Aprobar** (transiciona a `Validado`), **Observar** (ingresa observación obligatoria de hasta 1000 caracteres, transiciona a `Devuelto` y reactiva edición con panel informativo) o **Truncar** (pasa a `Trunco en Implementación`). | ✅ Validado y confirmado (longitud máx. 1000 caracteres). |
| **`RN-SIT-274`** | **Candado Bloqueante Obligatorio de Acta de Aceptación sobre Carta de Inicio** | La aprobación formal (`Validado`) del Acta de Aceptación constituye un candado mandatorio y bloqueante para habilitar el registro de la Carta de Inicio (`HU-SIT-058`). Mientras no esté aprobada, Carta de Inicio permanece bloqueada e inaccesible operativamente tal cual opera hoy en día en el sistema legacy (sin alertas emergentes adicionales). | ✅ Validado y confirmado (comportamiento idéntico al legacy). |
| **`RN-SIT-275`** | **Truncamiento en Implementación y Conmutación a "Trunco en Implementación"** | Al dictaminar el truncamiento, el requerimiento pasa a `Trunco en Implementación`. En el inventario de Códigos Únicos, actualiza la fecha de trunco y preserva el sitio en situación de `Activo` e `Inoperativo`, preservando la experiencia legacy. | ✅ Validado. |
| **`RN-SIT-276`** | **Consulta de Detalle y Descarga de Expediente en Solo Lectura** | La acción `Ver detalle` en validación abre el panel lateral en modo de solo lectura con fecha en formato local `dd/MM/yyyy` y botón de descarga del archivo original. | ✅ Validado. |
| **`RN-GLO-002`** | **Auditoría Transaccional e Historial de Bitácora por Etapa** | Todo cambio de estado, registro, observación, aprobación o trunco debe persistirse en la bitácora de auditoría transaccional con usuario, fecha/hora y motivo, consultable vía `Ver Log`. | ✅ Validado. |
| **`RN-GLO-004`** | **Gestión Documental, Extensiones Admitidas y Límites de Tamaño** | Los archivos adjuntos deben restringirse a los tipos MIME autorizados (`.pdf, .doc, .docx, .xls, .xlsx, .zip, .rar`) con un tamaño máximo estricto de **10 MB** (10,485,760 bytes). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-010`: *"Los datos se han guardado correctamente."*  
    *(Notificación toast informativa al registrar o editar el Acta de Aceptación).*
  - `MSG-SIT-SUC-011`: *"Se aprobó el Acta de Aceptación con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa emitida al confirmar la aprobación técnica).*
  - `MSG-SIT-SUC-012`: *"Se devolvió el Acta de Aceptación con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa emitida al registrar la observación y devolver el expediente).*
  - `MSG-SIT-SUC-013`: *"Se trunco con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa emitida al confirmar el truncamiento en implementación).*
  - `MSG-SIT-SUC-014`: *"Se descargo el archivo."*  
    *(Notificación toast informativa emitida al completar la descarga del documento adjunto).*
- **Mensaje de Confirmación (Modal):**
  - `MSG-SIT-CNF-010`: *"¿Esta seguro que desea aprobar?"*  
    *(Diálogo modal interactivo con opciones "Aceptar" y "Cancelar" para evitar aprobaciones involuntarias).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-020`: *"Por favor cargue/suba su archivo"*  
    *(Error de validación cuando el control de carga de archivo se encuentra vacío en modo registro).*
  - `MSG-SIT-ERR-021`: *"Por favor, seleccione una fecha"*  
    *(Error de validación cuando el campo `Fecha Acta de Aceptación` se encuentra sin fecha seleccionada).*
  - `MSG-SIT-ERR-022`: *"La observación es obligatoria"*  
    *(Error bloqueante al intentar registrar una observación vacía o con solo espacios).*
  - `MSG-SIT-ERR-023`: *"Porfavor ingrese el motivo de trunco"*  
    *(Error bloqueante al intentar truncar sin ingresar el motivo descriptivo).*
  - `MSG-SIT-ERR-024`: *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*  
    *(Error bloqueante al intentar truncar sin seleccionar la fecha de corte).*
  - `MSG-SIT-ERR-025`: *"El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido (.pdf, .doc, .docx, .xls, .xlsx, .zip, .rar)."*  
    *(Error de validación por violación de formato admitido o peso de archivo).*
  - `MSG-SIT-ERR-026`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Error genérico ante fallas de comunicación con el servicio backend).*
- **Mensajes sugeridos faltantes / precisiones:**
  - *(Ninguno pendiente: Se confirmó expresamente mantener el comportamiento del sistema legacy sin alertas emergentes adicionales para el bloqueo de Carta de Inicio).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is de Registro de Acta de Aceptación en Sistema Legacy
* **Archivo local:** [`assets/gestion_implementacion_formulario_acta_aceptacion_busqueda_saneamiento.png`](assets/gestion_implementacion_formulario_acta_aceptacion_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  La captura ilustra el panel lateral desplegado al seleccionar la acción de registro/atención sobre un candidato en la sub-pestaña `REGISTRO DE ACTA DE ACEPTACIÓN`:  
  - En la parte superior se observa la cabecera contextual del candidato dividida en 4 tarjetas informativas: `CODIGO SEGUIMIENTO` (ej. `CSA-TOR-NUEVO-2026&11-1133-1`), `NOMBRE DE ESTACIÓN` (ej. `SM00484`), `ESTADO REQ. ALTA` (`En Proceso de Implementación`) y `ETAPA ALTA ACTUAL` (`Gestion Implementacion`).  
  - En el cuerpo principal se despliega el contenedor con borde `ACTA DE ACEPTACIÓN` compuesto por dos columnas:  
    1. Columna izquierda: Campo de control de carga `Acta de Aceptación (pdf,doc,docx,xls,xlsx)` mostrando el estado de archivo seleccionado y botón interactivo.  
    2. Columna derecha: Componente selector interactivo de fecha `Fecha Acta de Aceptación`.  
  - En la base del formulario se ubica el botón de acción principal `GUARDAR` alineado a la derecha.  
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma simplicidad visual y estructura, garantizando validación reactiva de obligatoriedad, retroalimentación inmediata mediante notificaciones toast y bloqueo del botón durante la persistencia.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de diseño en Figma si la célula de UX/UI define mejoras en la experiencia de usuario o rediseño de bandejas.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `searchsanitation/implementation`  
- **Jira / Épica Origen:** `EPICA-HL-SIT-003` (Ítem 16 de la descomposición: `HU-SIT-057`)  
- **Flujo de Proceso Oficial de Implementación:** [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`)  
- **Flujo Macro E2E de Búsqueda y Saneamiento:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
- **Glosario de Términos del Dominio Sites Inventory:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (Reglas `RN-SIT-272` a `RN-SIT-276`, `RN-SIT-019`, `RN-SIT-022`, `RN-SIT-023`)  
- **Catálogo de Roles y Usuarios:** [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) (Permisos `Registrar Acta Aceptación`, `Editar Acta Aceptacion`, `Validar Acta Aceptacion`)  
- **Ficha Maestra de Descomposición:** Épica `HL-SIT-003` (`HL-140` / Búsqueda y Saneamiento)  

