---
id: HU-SIT-054
title: Registro y Validación de Entrega Física de Obra (Archivo LPE)
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-053
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-022
  - RN-SIT-260
  - RN-SIT-261
  - RN-SIT-262
  - RN-SIT-263
  - RN-GLO-002
  - RN-GLO-004
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-06  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-054`  
  *(✅ Dato Entregado — correspondiente a la Fase 6 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` y correlativa a `HU-SIT-053` y `HU-SIT-055`).*
- **Título de la Historia:** Registro y Validación de Entrega Física de Obra (Archivo LPE)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ENT-OBR` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 6: `Gestión de Entrega de Obra` $\rightarrow$ Sub-pestañas `REGISTRO` y `VALIDACIÓN` $\rightarrow$ Columna `LPE` / `Estado LPE` $\rightarrow$ Paneles laterales y Diálogos modales de carga y evaluación (Panel de Carga LPE, Panel de Detalle de Obra, Diálogo modal de Aprobación, Panel de Observación y Panel de Truncamiento)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Registro: Empresa Colaboradora (`Torrero` o `Contratista`) con permisos de `Registrar LPE` y `Editar LPE`.  
  - Para Validación: Gestor de Obra / Supervisor Técnico de Integratel con permiso de `Validar LPE`.  
  - Para Auditoría: Rol `Planificador` para visualización del log histórico de acciones.  
  *(✅ Roles y permisos verificados en el catálogo de roles y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Empresa Colaboradora**: Acceder a la bandeja de `Gestión de Entrega de Obra` en la sub-pestaña `REGISTRO`, filtrar y localizar el candidato asignado en macro-estado `Finalizado B&S`, desplegar el panel lateral de atención, consultar el panel destacado de observaciones previas si el expediente fue devuelto, adjuntar obligatoriamente el archivo sustentatorio de la Licencia/Acta de Entrega de Obra (`LPE *`) en formato `.pdf, .doc, .docx, .xls, .xlsx` (máx. 10 MB) y guardar para remitir el expediente a estado `Pendiente Validación` (`RN-SIT-260`).  
  2. Como **Gestor de Obra de Integratel**: Acceder a la sub-pestaña `VALIDACIÓN`, filtrar y localizar los candidatos en estado `Pendiente Validación`, consultar en modo de solo lectura el panel lateral de detalle con el enlace descargable del archivo cargado, evaluar la conformidad técnica de las obras civiles y montaje estructural ejecutados y emitir un dictamen formal seleccionando una de tres acciones resolutivas (`RN-SIT-261`):  
     - **Aprobar:** Desplegar el diálogo modal de confirmación (*"¿Esta seguro que desea aprobar?"*) para conmutar el estado del componente y movimiento de obra a **`Validado`**, y disparar la evaluación reactiva de la compuerta concurrente con Gestión de Energía (`RN-SIT-262`): si Energía ya se encuentra validada, promover automáticamente el candidato a la etapa de `Gestión de Implementación` en macro-estado **`En Proceso de Implementación`** y actualizar el inventario maestro; de lo contrario, mantener la obra validada a la espera de la resolución de energía.  
     - **Observar:** En caso de no conformidad técnica o documental, desplegar el panel lateral de devolución e ingresar mandatoriamente el motivo u observaciones técnicas para conmutar el estado a **`Devuelto`**, registrar en la bitácora histórica y reactivar inmediatamente la edición para la Empresa Colaboradora en la sub-pestaña `REGISTRO`.  
     - **Truncar:** En caso de inviabilidad constructiva sobrevenida, vicios ocultos de suelo o desistimiento de la obra, desplegar el panel lateral de trunco e ingresar obligatoriamente `Fecha Trunco` y `Motivo de trunco` para conmutar a **`Rechazado`**, transicionar el macro-estado a **`Trunco en B&S`**, propagar la cancelación en cascada hacia el frente concurrente de Energía y actualizar la fecha de trunco en el inventario maestro (`RN-SIT-263`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Certificar con rigor técnico y documental que la obra civil, cimentaciones, cerco perimétrico y montaje de la torre cumplen a cabalidad con las normas técnicas antes de permitir el ingreso de cuadrillas de telecomunicaciones e instalación de energía, evitando sobrecostos, paralizaciones operativas y garantizando una transición ordenada hacia la fase de implementación celular  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 6: Registro y Validación de Entrega Física de Obra (Archivo LPE)** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_entrega_obra.md`](../../02_contexto/flujos/sites_inventory/gestion_entrega_obra.md) (`FLUJO-SIT-GES-ENT-OBR`):  
  1. **Handoff y Precondición Operativa:**  
     - El candidato de sitio completó satisfactoriamente la Etapa 5 de Gestión Administrativa en `HU-SIT-053`, donde el Asesor Legal de Integratel certificó los acuerdos de renta, servidumbre y contratos legales.  
     - Dicha aprobación promovió el requerimiento al macro-estado **`Finalizado B&S`** e instanció en simultáneo y en paralelo dos frentes de trabajo totalmente independientes y desacoplados:  
       a) **Gestión de Entrega de Obra (Etapa 6 / `HU-SIT-054`):** Creación del movimiento operativo para formalizar la entrega de obra física civil.  
       b) **Gestión de Energía (Etapa 7 / `HU-SIT-055`):** Creación del movimiento operativo para el registro independiente de suministro eléctrico AC y rectificadores/baterías DC.  
  2. **Interacción en Sub-pestaña "REGISTRO" (Empresa Colaboradora):**  
     - La EECC asignada accede a `GESTIÓN DE ENTREGA DE OBRA` $\rightarrow$ `REGISTRO` (pestaña activa en la barra superior).  
     - Filtra su cartera por `Codigo Seguimiento`, `Nombre Estación` o `Estado LPE`.  
     - En la columna `LPE`, el sistema despliega el botón de acción:  
       - Icono de documento (`Atender LPE`): Si el candidato aún no cuenta con archivo cargado (estado inicial `Por atender EECC`).  
       - Icono de lápiz (`Editar`): Si el candidato fue devuelto con observaciones por Integratel.  
       - Icono de ojo (`Visualizar detalle`): Si el candidato ya está validado o cerrado.  
     - Al pulsar el botón, se abre el panel lateral de formulario de Entrega de Obra. Si el candidato está en estado `Devuelto`, se despliega en la parte superior el panel destacado de observaciones mostrando el historial ingresado por Integratel.  
     - En el control de carga de archivo (Uploader) con etiqueta `LPE * (pdf,doc,docx,xls,xlsx)`, adjunta el archivo sustentatorio y pulsa `Guardar`.  
     - El sistema persiste el archivo, conmuta el componente de entrega de obra y el movimiento a **`Pendiente Validación`** (etiqueta de estado en ámbar) y encola el expediente para el Gestor de Obra (`RN-SIT-260`).  
  3. **Interacción en Sub-pestaña "VALIDACIÓN" (Gestor de Obra Integratel):**  
     - El supervisor de obra accede a la sub-pestaña `VALIDACIÓN`.  
     - En la grilla, ubica el candidato con etiqueta `Pendiente Validación`.  
     - Despliega el menú contextual de fila (`⋮`) con tres opciones operativas:  
       - **`Ver detalle`:** Abre el panel lateral de solo lectura de detalle de entrega de obra, permitiendo descargar el archivo mediante el enlace interactivo `ARCHIVO SUBIDO` (manteniendo la UX del sistema As-Is sin visor embebido).  
       - **`Aprobar`:** Habilitado únicamente cuando el estado es `Pendiente Validación`. Abre el diálogo modal interactivo *"¿Esta seguro que desea aprobar?"*. Al confirmar, conmuta a **`Validado`** y evalúa la compuerta concurrente (`RN-SIT-262`).  
       - **`Observar`:** Habilitado siempre que el estado sea diferente de `Validado`. Abre el panel lateral de formulario de observación exigiendo el texto descriptivo de la observación. Conmuta a **`Devuelto`**, registra en la bitácora de auditoría y reactiva la edición en `REGISTRO` para la EECC (`RN-SIT-261`).  
       - **`Truncar`:** Habilitado cuando el estado es diferente de `Validado`. Abre directamente el panel lateral de truncamiento (manteniendo el comportamiento As-Is sin diálogo modal de advertencia previa) exigiendo `Fecha Trunco` y `Motivo de trunco`. Conmuta a **`Rechazado`**, transiciona el macro-estado a **`Trunco en B&S`**, propaga la cancelación en cascada a Energía y actualiza el inventario maestro (`RN-SIT-263`).  
  4. **Compuerta Lógica Concurrente AND hacia Implementación (`RN-SIT-262`):**  
     - Al aprobarse LPE, el sistema consulta si el movimiento paralelo de `Gestión de Energía` se encuentra certificado:  
       - **Regla To-Be Definida:** Exige mandatoriamente que **ambos** frentes de energía (**Energía AC** y **Energía DC**) alcancen el estado `Validado` para satisfacer la compuerta concurrente hacia `Gestión de Implementación` en macro-estado **`En Proceso de Implementación`**.  
       - **Premisa y Salvedad As-Is Documentada:** Actualmente en el sistema legacy As-Is existe la salvedad temporal que no exige obligatorio el formulario de Energía DC hasta diciembre de 2026 (bastando que el componente de Energía AC esté validado). Para la migración To-Be en AWS se establece la exigencia mandatoria de ambos frentes (AC y DC); si el negocio o stakeholders requieren mantener vigente dicha salvedad temporal en To-Be, deberá ser expresamente confirmado durante el refinamiento.  
       - **Si Energía aún NO está Validada:** Entrega de Obra se consolida como `Validado`, pero el requerimiento permanece en `Finalizado B&S` a la espera de que el Gestor de Energía apruebe ambos frentes en `HU-SIT-056`.  
  5. **Política de Reversión y Ausencia de Rollback (Preservación As-Is):**  
     - En Gestión de Entrega de Obra se mantiene el comportamiento del sistema legacy As-Is donde **no existe mecanismo de reversión administrativa directa** tras la validación.  
     - Toda corrección material, reemplazo documental o subsanación post-validación de LPE se canalizará exclusivamente mediante el módulo transversal de **Rectificación Documentaria (`HU-SIT-062`)**.  

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-053` (Validación Legal de Saneamiento y Contratos), donde el Gestor Legal aprobó el expediente contractual, promovió el candidato a `Finalizado B&S` y aperturó en paralelo la Etapa 6 de Entrega de Obra.  
- **Paso posterior en la operación (✅ Entregado):**  
  - **Camino de Éxito Concurrente (Obra Validada + Energía Validada):** Promoción a `HU-SIT-057` (Registro y Validación de Acta de Aceptación en Gestión de Implementación).  
  - **Camino de Espera Asíncrona (Obra Validada + Energía Pendiente):** Permanencia en espera hasta la resolución de `HU-SIT-056` (Validación Dual de Energía AC/DC).  
  - **Camino Alternativo (Devuelto / Observado):** Retorno a la sub-pestaña `REGISTRO` de la EECC para subsanación del archivo LPE.  
  - **Camino Terminal (Rechazado / Trunco):** Finalización irrevocable del candidato en estado `Trunco en B&S`.  

- **Premisa de Estado Operativo:**  
  El requerimiento de alta debe encontrarse en macro-estado `Finalizado B&S`, con etapa activa en `Gestión Entrega de Obra`. En el inventario de Códigos Únicos, el registro mantiene situación de `Inactivo` e `Inoperativo` conforme a `RN-SIT-020`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Sub-pestaña REGISTRO** | Tab / Pestaña interactiva | **Sí** | Permite acceder a la bandeja de registro y carga de LPE para la EECC. | ✅ Dato entregado. |
| **Sub-pestaña VALIDACIÓN** | Tab / Pestaña interactiva | **Sí** | Permite acceder a la consola de evaluación técnica de obra para Integratel. | ✅ Dato entregado. |
| **Filtro: Codigo Seguimiento** | Campo de texto | No | Permite filtrar por coincidencia parcial o exacta del código de seguimiento (ej. `CSA-TOR-COLO-...`). | ✅ Dato entregado. |
| **Filtro: Nombre Estación** | Campo de texto | No | Permite filtrar por el nombre planificado de la estación (ej. `BALAAM`, `LIMA_BRISA`). | ✅ Dato entregado. |
| **Filtro: Estado LPE** | Lista desplegable (Selector) | No | Permite filtrar candidatos por estado de validación (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción principal | **Sí** | Ejecuta la consulta reactiva con los filtros digitados y reinicia la grilla a la página 1. | ✅ Dato entregado. |
| **Menú Principal de Fila (`⋮`)** | Menú desplegable contextual | No | Despliega la opción `Ver Log` (solo visible si el usuario tiene rol `Planificador`). | ✅ Dato entregado. |
| **Columna Cod. Seguimiento** | Texto (solo lectura) | **Sí** | Muestra el código unívoco del candidato (ej. `CSA-TOR-NUEVO-2026&09-313-4`). | ✅ Dato entregado. |
| **Columna Código Req. Alta** | Texto (solo lectura) | **Sí** | Muestra el código formal del requerimiento origen (ej. `REQ-ALTA-PLAN-...`). | ✅ Dato entregado. |
| **Columna Nombre de Estación** | Texto (solo lectura) | **Sí** | Muestra el nombre de la estación asignada. | ✅ Dato entregado. |
| **Columna Tipo de estación** | Texto (solo lectura) | **Sí** | Muestra la tipología del sitio (`EBC` / `HBTS`). | ✅ Dato entregado. |
| **Columna Empresa responsable** | Texto (solo lectura) | **Sí** | Muestra la razón social de la Empresa Colaboradora (Torrero o Contratista) asignada. | ✅ Dato entregado. |
| **Columna Estado de req. alta** | Texto (solo lectura) | **Sí** | Muestra el macro-estado (`Finalizado B&S`, `En inicio de implementación`, `En Proceso de Implementación`). | ✅ Dato entregado. |
| **Columna LPE (en REGISTRO)** | Etiqueta de estado + Botón de acción | **Sí** | Muestra indicador de estado con texto explicativo y botón interactivo según perfil: Documento (`Atender LPE`), Lápiz (`Editar`) u Ojo (`Visualizar detalle`). | ✅ Dato entregado. |
| **Columna Estado LPE (en VALIDACIÓN)** | Etiqueta de estado + Menú contextual (`⋮`) | **Sí** | Muestra etiqueta de estado (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`) y menú contextual con opciones `Ver detalle`, `Aprobar`, `Observar` y `Truncar`. | ✅ Dato entregado. |
| **Panel lateral de Registro: Cabecera Informativa** | Panel informativo (3 tarjetas) | **Sí** | Muestra `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral de Registro: Panel OBSERVACIONES** | Panel destacado de advertencia | No | Visible solo si el expediente se encuentra en estado `Devuelto`. Muestra el historial cronológico y detalle de observaciones formuladas por Integratel. | ✅ Dato entregado. |
| **Panel lateral de Registro: Archivo LPE** | Control de carga de archivo (Uploader) | **Sí** | Formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máximo: **10 MB**. Etiqueta: `LPE * (pdf,doc,docx,xls,xlsx)`. | ✅ Dato entregado. |
| **Panel lateral de Registro: Botón Descargar Archivo** | Botón de descarga de archivo | No | Visible si ya existe un archivo previamente cargado. Permite descargar el LPE actual. | ✅ Dato entregado. |
| **Panel lateral de Registro: Botón Guardar** | Botón de acción principal | **Sí** | Envía el archivo para su persistencia, conmuta a `Pendiente Validación` y cierra el panel lateral. Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Panel lateral de Detalle: Bloque LPE** | Tarjeta informativa con enlace de descarga | No | Despliega el enlace descargable `ARCHIVO SUBIDO` para que el Gestor de Obra examine el documento (mantiene As-Is sin visor embebido). | ✅ Dato entregado. |
| **Diálogo modal de Aprobación: Texto de Confirmación** | Microtexto informativo | **Sí** | Muestra el encabezado: *"¿Esta seguro que desea aprobar?"*. | ✅ Dato entregado. |
| **Diálogo modal de Aprobación: Botón Aceptar** | Botón de acción principal | **Sí** | Conmuta el estado a `Validado`, evalúa compuerta concurrente (`RN-SIT-262`), emite notificación toast de éxito y refresca grilla. Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Panel lateral de Observación: Cabecera Informativa** | Panel informativo (3 tarjetas) | **Sí** | Muestra `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral de Observación: Campo de Observación** | Campo de texto multilínea | **Sí** | Campo obligatorio para describir la no conformidad técnica o documental que motiva la devolución (máx. 500 caracteres). | ✅ Dato entregado. |
| **Panel lateral de Observación: Botón Aceptar / Enviar** | Botón de acción principal | **Sí** | Conmuta el estado a `Devuelto`, persiste en bitácora histórica, reactiva edición en `REGISTRO` y emite notificación toast. Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Cabecera Informativa** | Panel informativo (3 tarjetas) | **Sí** | Muestra datos del candidato en modo de solo lectura. Se abre directamente sin diálogo modal previo (mantiene As-Is). | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Selector de Fecha de Trunco** | Selector interactivo de fecha (Calendario) | **Sí** | Fecha calendario obligatoria del trunco. No puede ser posterior a la fecha actual (`RN-SIT-261`). | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Campo Motivo de trunco** | Campo de texto multilínea | **Sí** | Justificación detallada obligatoria del desistimiento o inviabilidad constructiva (`RN-SIT-261`). | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Botón Aceptar / Enviar** | Botón de acción principal | **Sí** | Conmuta a `Rechazado`, macro-estado `Trunco en B&S`, cancela energía en cascada y actualiza inventario maestro (`RN-SIT-263`). Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Diálogo modal de Historial de Acciones (`Ver Log`)** | Ventana modal / Diálogo | No | Lista cronológica con fecha, usuario, etapa y observaciones formuladas a lo largo del flujo para el rol `Planificador`. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> 1. No incluye la carga ni validación de expedientes de energía (suministro AC ni rectificadores/baterías DC), los cuales se gestionan de forma concurrente e independiente en las historias `HU-SIT-055` y `HU-SIT-056`.  
> 2. No incluye la carga de Licencias Municipales, Declaración Jurada ni acuerdos de Renta y Contratos, aprobados previamente en `HU-SIT-051`, `HU-SIT-052` y `HU-SIT-053`.  
> 3. No incluye la conmutación del sitio a estado `Activo` ni `Operativo` en el inventario maestro; el sitio permanece `Inactivo` e `Inoperativo` hasta el registro mandatorio de la Fecha P.E.S. en la Etapa 8 (`HU-SIT-059`).  
> 4. No incluye la tramitación ni validación del Acta de Aceptación técnica, la cual se gestiona en la Etapa 8 (`HU-SIT-057`).  
> 5. No incluye mecanismo de Rollback Administrativo en Entrega de Obra (manteniendo el comportamiento As-Is donde no existe reversión transaccional directa); toda corrección o reemplazo documental post-validación de LPE se canalizará formalmente a través del módulo especializado de Rectificación Documentaria (`HU-SIT-062`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/sites_inventory.md` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Máquina de Estados del Requerimiento de Alta en B&S** | El requerimiento se encuentra en macro-estado `Finalizado B&S` y al satisfacer concurrentemente Entrega de Obra y Energía transiciona a `En Proceso de Implementación`, o a `Trunco en B&S` ante truncamiento. | ✅ Validado. |
| **`RN-SIT-022`** | **Compuerta Concurrente y Paralelismo de Obra y Energía** | La etapa de Entrega de Obra opera en paralelo desacoplado con Gestión de Energía, requiriendo que ambas culminen en estado `Validado` para permitir la promoción hacia Implementación. | ✅ Validado. |
| **`RN-SIT-260`** | **Carga Obligatoria y Formatos Permitidos del Expediente de Entrega de Obra (LPE)** | El archivo `LPE *` es estrictamente mandatorio, en formatos admitidos (`.pdf, .doc, .docx, .xls, .xlsx`) y tamaño máx. 10 MB. Al guardar, conmuta transaccionalmente el componente y movimiento de obra a `Pendiente Validación`. | ✅ Validado. |
| **`RN-SIT-261`** | **Dictamen Resolutivo Tripartito en Validación de Entrega de Obra (LPE)** | El Gestor de Obra puede dictaminar: `Aprobar` (conmuta a `Validado` y evalúa compuerta concurrente), `Observar` (conmuta a `Devuelto`, persiste en bitácora y reactiva edición en `REGISTRO`), o `Truncar` (abre directamente el panel lateral As-Is sin advertencia previa, conmuta a `Rechazado`, macro-estado `Trunco en B&S` y propaga en cascada). | ✅ Validado. |
| **`RN-SIT-262`** | **Compuerta Concurrente AND hacia Implementación (Sincronización Obra y Energía)** | Al validar LPE, el pase a `Gestión Implementación` y macro-estado `En Proceso de Implementación` exige mandatoriamente en To-Be que **ambos** frentes de energía (AC y DC) estén en `Validado`. Salvedad As-Is documentada: temporalmente en As-Is bastaba AC validado (hasta dic 2026); para To-Be se define la exigencia de ambos salvo confirmación en contra por el negocio. | ✅ Validado. |
| **`RN-SIT-263`** | **Truncamiento con Propagación en Cascada hacia Energía e Inventario** | Al dictaminar `Truncar` en obra civil (abriendo directamente el panel lateral sin modal previo, según comportamiento As-Is), el sistema cancela y rechaza en cascada los componentes de energía (AC y DC, junto con el movimiento de energía), conmuta a `Trunco en B&S`, persiste en bitácora y actualiza la fecha de trunco en el inventario físico. | ✅ Validado. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Auditoría en Operaciones Transaccionales** | Toda acción resolutiva (aprobación, devolución con observación o trunco) debe registrarse con usuario, fecha/hora y detalle en la bitácora de auditoría histórica. | ✅ Validado. |
| **`RN-GLO-004`** | **Validación y Almacenamiento Seguro de Archivos Sustentatorios** | Todos los archivos cargados deben validarse contra tipos MIME seguros, escanearse contra malware y persistirse en almacenamiento seguro de objetos en la nube con nombres sanitizados. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**  
  - `MSG-SIT-SUC-054A` (Guardado de Expediente por EECC):  
    *Texto oficial:* *"Los datos se han guardado correctamente."*  
    *(Notificación toast informativa).*  
  - `MSG-SIT-SUC-054B` (Aprobación de LPE por Integratel):  
    *Texto oficial:* *"Se Aprobo el LPE con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*  
  - `MSG-SIT-SUC-054C` (Devolución / Observación de LPE):  
    *Texto oficial:* *"Se devolvió el LPE con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*  
  - `MSG-SIT-SUC-054D` (Truncamiento de LPE):  
    *Texto oficial:* *"Se trunco con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*  
  - `MSG-SIT-SUC-054E` (Descarga de Archivo LPE):  
    *Texto oficial:* *"Se descargo el archivo."*  
    *(Notificación toast informativa).*  

- **Mensaje de Confirmación (Modal):**  
  - `MSG-SIT-CNF-054`: *"¿Esta seguro que desea aprobar?"*  
    *(Diálogo modal interactivo con opciones `Aceptar` y `Cancelar`).*  

- **Mensajes de Error y Bloqueo:**  
  - `MSG-SIT-ERR-080`: *"Por favor cargue/suba su archivo"*  
    *(Alerta de validación en campo emitida cuando se intenta guardar sin adjuntar el archivo LPE mandatorio).*  
  - `MSG-SIT-ERR-081`: *"La observación es obligatoria"*  
    *(Alerta emitida al intentar devolver el expediente con el campo de observación vacío).*  
  - `MSG-SIT-ERR-082`: *"Porfavor ingrese el motivo de trunco"*  
    *(Alerta emitida en el panel lateral de trunco al omitir la justificación).*  
  - `MSG-SIT-ERR-083`: *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*  
    *(Alerta emitida cuando no se selecciona la fecha calendario de trunco).*  
  - `MSG-SIT-ERR-084`: *"No puedes realizar esta acción."*  
    *(Alerta emitida cuando un usuario en modo solo lectura intenta ejecutar mutaciones).*  
  - `MSG-SIT-ERR-085`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Alerta emitida ante excepciones o fallas de comunicación).*  

- ⚠️ **Mensajes complementarios (Client-side):**  
  - `MSG-SIT-ERR-086`: *"El archivo supera el tamaño máximo permitido de 10 MB o el formato no es compatible (.pdf, .doc, .docx, .xls, .xlsx)."* (Validación en interfaz de carga de archivos).  

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Drawer de Carga LPE en Sistema Legacy
* **Archivo local:** [`assets/gestion_entrega_obra_formulario_registro_busqueda_saneamiento.png`](assets/gestion_entrega_obra_formulario_registro_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de atención en la sub-pestaña `REGISTRO`. En la cabecera se despliega la tarjeta informativa del candidato (`CODIGO SEGUIMIENTO: CSA-TOR-COLO-2026&08-1126-1`, `NOMBRE DE ESTACIÓN: CARRETERA_PAITA_2`, `ESTADO VALIDACIÓN: Pendiente Validación`). Debajo se observa el contenedor semántico `DATOS` con el campo interactivo de subida `LPE * (pdf,doc,docx,xls,xlsx)` y en la esquina inferior derecha el botón de acción principal `Guardar`.  
* **Comportamiento esperado en el nuevo sistema:** Mantener el panel lateral accesible con validación reactiva de tipos MIME y tamaño máximo $\le$ 10 MB, con indicador de procesamiento durante la subida a almacenamiento en la nube.

### Referencia Visual 02: Bandeja de Gestión de Entrega de Obra en Sub-pestaña REGISTRO
* **Archivo local:** [`assets/gestion_entrega_obra_registro_listado_busqueda_saneamiento.png`](assets/gestion_entrega_obra_registro_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola principal de `GESTIÓN DE ENTREGA DE OBRA` con la sub-pestaña `REGISTRO` seleccionada. En la parte superior se exhiben los filtros multicriterio (`Codigo Seguimiento`, `Nombre Estación`, `Estado LPE` y botón `FILTRAR`), la leyenda de estados (`PENDIENTE VALIDACIÓN`, `VALIDADO`, `DEVUELTO`, `RECHAZADO`, `POR ATENDER EECC`), y la tabla paginada con 8 columnas. En la columna `LPE` se aprecian los iconos de acción (para atender, para editar expedientes devueltos y para visualización), acompañados del indicador de estado con texto explicativo.  
* **Comportamiento esperado en el nuevo sistema:** Replicar la grilla reactiva con paginación optimizada, ordenamiento y persistencia de filtros en URL o estado local.

### Referencia Visual 03: Consola de Validación de Entrega de Obra en Sub-pestaña VALIDACIÓN
* **Archivo local:** [`assets/gestion_entrega_obra_validacion_listado_busqueda_saneamiento.png`](assets/gestion_entrega_obra_validacion_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola de evaluación técnica con la sub-pestaña `VALIDACIÓN` activa. La grilla presenta las columnas de seguimiento y en la columna final `Estado LPE` se renderizan las etiquetas de estado oficiales (`PENDIENTE VALIDACIÓN`, `VALIDADO`), acompañadas del botón de menú contextual (`⋮`) que despliega las opciones de evaluación (`Ver detalle`, `Aprobar`, `Observar`, `Truncar`).  
* **Comportamiento esperado en el nuevo sistema:** Mantener la segregación estricta de acciones por rol de seguridad (`Validar LPE`), garantizando que solo los supervisores autorizados visualicen los botones resolutivos.

### Referencia Visual 04: Vista de Detalle y Enlace de Descarga de Archivo Subido
* **Archivo local:** [`assets/gestion_administrativa_vista_detalle_busqueda_saneamiento.png`](assets/gestion_administrativa_vista_detalle_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de solo lectura de detalle de entrega de obra. Presenta la cabecera informativa del candidato y el contenedor de documentos con el enlace interactivo `ARCHIVO SUBIDO 🔗` que permite al Gestor de Obra descargar y revisar el archivo LPE entregado por la EECC (manteniendo el comportamiento As-Is sin visor embebido).  
* **Comportamiento esperado en el nuevo sistema:** Mantener la descarga directa y el botón `ARCHIVO SUBIDO` según el comportamiento del sistema legacy As-Is.

### Referencia Visual 05: Modal de Aprobación de Entrega de Obra
* **Archivo local:** [`assets/modal_formulario_aprobar_busqueda_saneamiento.png`](assets/modal_formulario_aprobar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el diálogo modal de confirmación con la pregunta resolutiva *"¿Esta seguro que desea aprobar?"* y el botón de acción principal `Aceptar`. Al pulsar, procesa la validación y evalúa la compuerta concurrente hacia implementación (`RN-SIT-262`).  
* **Comportamiento esperado en el nuevo sistema:** Diálogo modal accesible con control de foco, cierre con tecla Escape e indicador de procesamiento durante la confirmación.

### Referencia Visual 06: Drawer Lateral de Devolución y Registro de Observaciones
* **Archivo local:** [`assets/modal_formulario_observar_busqueda_saneamiento.png`](assets/modal_formulario_observar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de formulario de observación con la cabecera informativa del candidato, el campo obligatorio `Observación` y el botón `Aceptar` para conmutar a `Devuelto` y registrar en bitácora de auditoría.  
* **Comportamiento esperado en el nuevo sistema:** Validación en tiempo real del campo de texto multilínea con contador de caracteres (máx. 500) y obligatoriedad bloqueante.

### Referencia Visual 07: Drawer Lateral de Truncamiento de Obra
* **Archivo local:** [`assets/modal_formulario_truncar_busqueda_saneamiento.png`](assets/modal_formulario_truncar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de truncamiento con los campos obligatorios `Fecha Trunco` (selector de fecha sin fechas futuras) y `Motivo de trunco`, junto con el botón `Aceptar` para ejecutar el cierre y cancelación en cascada (abriendo directamente el panel lateral sin diálogo modal previo, conforme al comportamiento As-Is).  
* **Comportamiento esperado en el nuevo sistema:** Mantener la apertura directa del panel lateral de trunco tal como opera en el sistema legacy As-Is.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `searchsanitation/delivery-work` *(Bandeja oficial de Entrega de Obra)*  
- **Jira / Ticket Origen:** `REQ-BYS-F06-LPE` / `JIRA-SIT-054`  
- **Figma / UX:** `https://figma.com/file/sites-inventory-design-system/entrega-de-obra-lpe` *(Prototipo To-Be de interfaz)*  
- **Flujo de Proceso Oficial Versionado:** [`02_contexto/flujos/sites_inventory/gestion_entrega_obra.md`](../../02_contexto/flujos/sites_inventory/gestion_entrega_obra.md) (`FLUJO-SIT-GES-ENT-OBR`)  
- **Flujo Macro E2E de B&S:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
- **Glosario del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-022`, `RN-SIT-260`, `RN-SIT-261`, `RN-SIT-262`, `RN-SIT-263`)  
- **Catálogo de Reglas Globales:** [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-004`)  
- **Matriz Operacional del Dominio:** [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) (Fila 54: `HU-SIT-054`)  
- **Épica Madre Relacionada:** `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios — Fase 6: Entrega de Obra)  
- **Borrador Previo (Handoff Entrante):** [`04_borradores/HU-SIT-053/HU-SIT-053-input.md`](../HU-SIT-053/HU-SIT-053-input.md) (Validación Legal de Saneamiento y Contratos)  
- **Borrador Siguiente Concurrente:** `04_borradores/HU-SIT-055/HU-SIT-055-input.md` (Registro Independiente de Suministro de Energía AC y DC)

