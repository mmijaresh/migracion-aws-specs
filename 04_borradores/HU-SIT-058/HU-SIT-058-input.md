---
id: HU-SIT-058
title: Registro de Carta de Inicio, Cálculo Automático de Inicio de Pago por Periodo de Gracia y Vinculación de Item Plan
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
  - mas_despliegue
prerequisites:
  - HU-SIT-057
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-022
  - RN-SIT-023
  - RN-SIT-274
  - RN-SIT-275
  - RN-SIT-277
  - RN-SIT-278
  - RN-SIT-279
  - RN-SIT-280
  - RN-SIT-281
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

- **Código / ID de Historia:** `HU-SIT-058`  
  *(✅ Dato Entregado — correspondiente a la Fase 8.2 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` e inserta en el ciclo de vida tras la aprobación obligatoria de `HU-SIT-057`).*
- **Título de la Historia:** Registro de Carta de Inicio, Cálculo Automático de Inicio de Pago por Periodo de Gracia y Vinculación de Item Plan  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-IMP`, en las capturas de pantalla de la bandeja y modal de registro, y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 8: `Gestión de Implementación` $\rightarrow$ Sub-pestaña: `REGISTRO DE CARTA DE INICIO` $\rightarrow$ Consola de atención de candidatos, panel lateral de registro y edición de Carta de Inicio y panel lateral de consulta de detalle.  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Registro y Edición: Empresa Colaboradora (`Torrero` o `Contratista`) con permisos de `Registrar Carta Inicio` y `Editar Carta Inicio`.  
  - Para Consulta de Detalle e Historial: Gestor de Implementación Integratel, Gestor de Obra o Empresa Colaboradora con permisos de consulta y visualización.  
  - Para Auditoría y Consulta de Log: Rol `Planificador` con permisos para visualización del log histórico de acciones (`Ver Log`).  
  *(✅ Roles y permisos verificados en el catálogo de roles y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Empresa Colaboradora**: Acceder a la bandeja de `Gestión de Implementación` en la sub-pestaña `REGISTRO DE CARTA DE INICIO`, consultar y filtrar la lista de candidatos que cuentan con su Acta de Aceptación previamente aprobada por Integratel (`RN-SIT-274`), y desplegar el panel lateral de atención:  
     - Si el expediente fue devuelto con observaciones por Integratel en la etapa de validación, consultar en la cabecera el panel destacado de observaciones con los motivos de devolución.  
     - Según la parametrización contractual de instalación de equipos definida en Saneamiento (`RN-SIT-278`):  
       * Si la opción de instalación de equipos por torrero está marcada (Torrero realiza la instalación), capturar obligatoriamente la `Fecha inicio de instalación` mediante el selector interactivo de fechas.  
       * Si la opción de instalación de equipos por torrero está desmarcada (Integratel / +Despliegue realiza la instalación), capturar obligatoriamente el código de `Item Plan` en formato numérico estandarizado `99-9999999999` (o autocompletarlo vía integración con `+Despliegue` si es instalación en Vía Pública).  
     - Seleccionar obligatoriamente el `Gestor de implementación` responsable asignado desde la lista desplegable de usuarios autorizados (`RN-SIT-277`).  
     - Adjuntar obligatoriamente el archivo sustentatorio `Carta de inicio` (formatos admitidos: `.pdf, .doc, .docx, .xls, .xlsx`, tamaño máximo: **10 MB**). Si se encuentra en modo edición, poder descargar el archivo previamente subido o reemplazarlo por un nuevo documento subsanado.  
     - Seleccionar la `Fecha Carta de Inicio` mediante el selector interactivo de fechas (`RN-SIT-277`).  
     - Capturar la cantidad de días pactados en `Periodo de gracia (Infraestructura)` y `Periodo de gracia (Piso)` (números enteros en días; si no aplica, ingresar `0`).  
     - Guardar la información para conmutar el expediente a estado **`Pendiente Validación`**, computar automáticamente las fechas de inicio de pago de renta predial sumando los días de gracia a la Fecha Carta de Inicio (`RN-SIT-279`), y actualizar el sitio en el inventario general a estado `Activo` pero `Inoperativo` (`RN-SIT-280`).  
  2. Como **Gestor de Implementación / Empresa Colaboradora**: Consultar la fila en la grilla y seleccionar la acción `Visualizar Detalle` para abrir el panel lateral en modo de solo lectura (`RN-SIT-281`), visualizando todos los datos registrados y descargando el archivo original de la Carta de Inicio.  
  3. Como **Planificador**: Desplegar el menú contextual de fila (`⋮`) y ejecutar la opción `Ver Log` para auditar la cronología de movimientos, fechas de atención, evaluadores y bitácora de observaciones históricas (`RN-GLO-002`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Certificar el hito contractual y formal de emisión de la Carta de Inicio de trabajos en la estación celular, vincular formalmente la obra de telecomunicaciones con el expediente de búsqueda y saneamiento (asegurando la trazabilidad con el `Item Plan` de `+Despliegue` o el cronograma de instalación del Torrero), calcular de manera transparente y automatizada las fechas de inicio de devengo de arrendamiento predial (evitando pagos indebidos durante los periodos de gracia acordados) y preparar la estación en el inventario como activo físico listo para su puesta en servicio operativa final.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 8.2: Registro de Carta de Inicio, Periodo de Gracia y Vinculación de Item Plan** de la etapa de **Gestión de Implementación** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`):  
  1. **Handoff y Precondición de Entrada (Candado Bloqueante):**  
     - El candidato de sitio se encuentra en el macro-estado **`En Proceso de Implementación`** y en la Etapa 8: **`Gestión de Implementación`**.  
     - Superó satisfactoriamente la Fase 8.1 en `HU-SIT-057`, contando con el **Acta de Aceptación formalmente en estado `Validado`**.  
     - La aprobación del Acta de Aceptación actúa como **candado operativo mandatorio y bloqueante** (`RN-SIT-274`). Mientras el Acta de Aceptación se encontraba en `Por atender EECC`, `Pendiente Validación` o `Devuelto`, la sub-pestaña y formulario de Carta de Inicio permanecían inaccesibles operativamente.  
  2. **Interacción en Sub-pestaña "REGISTRO DE CARTA DE INICIO" (Empresa Colaboradora):**  
     - La EECC asignada accede a `Gestión de Implementación` $\rightarrow$ sub-pestaña `REGISTRO DE CARTA DE INICIO`.  
     - Cuenta con filtros por `Codigo Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Carta Inicio` y `Fecha Puesta Servicio`.  
     - En la grilla, la columna `Carta de Inicio` presenta el indicador de estado de validación con texto explicativo:  
       * `Por atender EECC` (pendiente de atención inicial por la EECC).  
       * `Pendiente Validación` (expediente registrado y enviado a Integratel).  
       * `Devuelto` (expediente observado por Integratel, con edición reactivada).  
       * `Validado` (aprobado formalmente en la sub-etapa 8.3).  
       * `Rechazado` (truncado en implementación).  
     - Botón de acción contextual:  
       * `Registrar Carta de inicio`: Si el requerimiento no ha sido atendido inicialmente.  
       * `Editar`: Si fue devuelto con observaciones por Integratel.  
       * `Visualizar Detalle`: Si se encuentra en `Pendiente Validación` o `Validado` (modo informativo de solo lectura).  
  3. **Panel Lateral de Registro:**  
     - Presenta la cabecera contextual: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA` y `ETAPA ALTA ACTUAL`.  
     - Si el estado es `Devuelto`, despliega el panel destacado de observaciones con los motivos históricos de devolución.  
     - En el bloque `CARTA DE INICIO`:  
       * Evalúa la condición contractual pactada en Saneamiento (`RN-SIT-278`): si el Torrero instala equipos, despliega `Fecha inicio de instalación *`; si Integratel instala equipos, despliega `Item Plan *` (formato `99-9999999999`).  
       * Selector con búsqueda de `Gestor implementación *`.  
       * Control de carga de archivo `Archivo Carta de inicio (pdf,doc,docx,xls,xlsx) *` (máx. 10 MB). En edición, muestra botón de descarga y permite reemplazo.  
       * Selector interactivo de fecha `Fecha Carta de Inicio *`.  
       * Campos numéricos `Periodo de gracia (Infraestructura)` y `Periodo de gracia (Piso)` (en días, por defecto `0`).  
     - Al presionar `GUARDAR`:  
       * Persiste los datos en el sistema.  
       * Computa automáticamente `Fecha Inicio Pago Infraestructura = Fecha Carta de Inicio + Días Gracia Infraestructura` y `Fecha Inicio Pago Piso = Fecha Carta de Inicio + Días Gracia Piso` (`RN-SIT-279`).  
       * Conmuta la situación de la estación en el inventario general a situación de `Activo` e `Inoperativo` (`RN-SIT-280`).  
       * Conmuta el componente de Carta de Inicio a **`Pendiente Validación`** y emite `MSG-SIT-SUC-010`.  
  4. **Paso Posterior en la Operación:**  
     - El expediente queda disponible en la sub-pestaña `VALIDACIÓN CARTA INICIO` para que el Gestor de Implementación de Integratel ejecute la evaluación final en `HU-SIT-059` (pudiendo aprobar con registro obligatorio de la `Fecha P.E.S.`, observar o truncar).  
- **Paso previo en la operación (✅ Entregado):**  
  Aprobación formal (`Validado`) del Acta de Aceptación en la sub-etapa 8.1 (`HU-SIT-057`), la cual libera el candado operativo de gobernanza (`RN-SIT-274`).  
- **Paso posterior en la operación (✅ Entregado):**  
  Evaluación resolutiva en la sub-etapa 8.3 (`HU-SIT-059`): el Gestor de Implementación valida la Carta de Inicio e ingresa mandatoriamente la Fecha de Puesta en Servicio (`P.E.S.`), alcanzando el estado `Finalizado Implementación` y activando operativamente el sitio en inventario.  
- **Premisa de Estado Operativo:**  
  Solo se puede gestionar la Carta de Inicio si el requerimiento se encuentra en macro-estado `En Proceso de Implementación` y el Acta de Aceptación previa está en estado `Validado`. Al guardar la Carta de Inicio, la estación física se reconoce como `Activo` pero permanece estrictamente `Inoperativo` hasta el registro de la Fecha P.E.S. en la siguiente fase.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento (Filtro)** | Campo de texto | No | Filtrado por coincidencia parcial sobre el código unívoco del candidato (ej: `CSA-...`, `CSR-...`). | ✅ Dato entregado. |
| **Nombre Estación (Filtro)** | Campo de texto | No | Filtrado por coincidencia parcial sobre el nombre asignado al sitio/planning (ej: `SIMONI`). | ✅ Dato entregado. |
| **Etapa Alta (Filtro)** | Lista desplegable (Selector) | No | Filtra los requerimientos por la etapa actual del flujo de alta. | ✅ Dato entregado. |
| **Estado Carta Inicio (Filtro)** | Lista desplegable (Selector) | No | Filtra por el estado de validación de Carta de Inicio (`Por atender EECC`, `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`). | ✅ Dato entregado. |
| **Fecha Puesta Servicio (Filtro)** | Lista desplegable (Selector) | No | Filtra por la condición de carga de la fecha P.E.S. (`Pendiente Validación` vs. `Validado`). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción principal | No | Ejecuta la consulta asíncrona de candidatos aplicando los criterios seleccionados y reinicializa la paginación a la página 1. | ✅ Dato entregado. |
| **Botón Limpiar Filtro** | Botón de acción secundaria | No | Limpia todos los parámetros de búsqueda y refresca la tabla con la lista completa de candidatos. | ✅ Dato entregado. |
| **Menú Contextual (Fila)** | Menú desplegable contextual (⋮) | No | Si el usuario posee el rol `Planificador`, despliega la opción `Ver Log` para abrir el modal de auditoría histórica. | ✅ Dato entregado. |
| **Cod. Seguimiento (Columna)** | Texto (solo lectura) | No | Presenta el Código de Seguimiento unívoco del candidato (`CSA-...` o `CSR-...`). | ✅ Dato entregado. |
| **Código Req. Alta (Columna)** | Texto (solo lectura) | No | Presenta el código formal del requerimiento origen (`REQ-ALTA-...`). | ✅ Dato entregado. |
| **Nombre de Estación (Columna)** | Texto (solo lectura) | No | Presenta el nombre corporativo asignado a la estación celular. | ✅ Dato entregado. |
| **Tipo de estación (Columna)** | Texto (solo lectura) | No | Muestra la tipología de la estación (`EBC`, `HBTS`, etc.). | ✅ Dato entregado. |
| **Empresa responsable (Columna)** | Texto (solo lectura) | No | Razón social de la Empresa Colaboradora asignada (Torrero / Contratista). | ✅ Dato entregado. |
| **Estado de req. alta (Columna)** | Texto (solo lectura) | No | Macro-estado actual del requerimiento (`En Proceso de Implementación`). | ✅ Dato entregado. |
| **Etapa de alta (Columna)** | Texto (solo lectura) | No | Etapa vigente en el workflow (`Gestion Implementacion`). | ✅ Dato entregado. |
| **Indicador Estado Carta de Inicio** | Etiqueta de estado | No | Presenta el indicador de validación con texto explicativo: `Por atender EECC`, `Pendiente Validación`, `Devuelto`, `Validado`. | ✅ Dato entregado. |
| **Acción Carta de Inicio (Columna)** | Botón de acción | **Sí** | Si no está atendida, muestra opción `Registrar Carta de inicio`. Si fue observada, muestra `Editar`. Si está enviada o aprobada, muestra `Visualizar Detalle`. Abre el panel lateral correspondiente. | ✅ Dato entregado. |
| **Menú de fila: Truncar** | Menú desplegable contextual (⋮) | No | Disponible si el requerimiento está en etapa de Implementación. Abre el panel lateral para capturar fecha y motivo de trunco (`RN-SIT-275`). | ✅ Dato entregado. |
| **Panel lateral: Cabecera informativa** | Panel informativo (4 tarjetas) | No | Solo lectura. Despliega en la parte superior: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA` y `ETAPA ALTA ACTUAL`. | ✅ Dato entregado. |
| **Panel lateral: Panel de Observaciones** | Panel destacado de advertencia | No | Visible únicamente si el expediente se encuentra en estado `Devuelto`. Despliega los motivos históricos de devolución registrados por Integratel. | ✅ Dato entregado. |
| **Item Plan** | Campo de texto | Condicional | **Obligatorio si la opción de instalación por torrero está desmarcada** (Integratel instala). Formato y máscara estandarizada `99-9999999999`. Si la opción de instalación por torrero está marcada, el campo se oculta completamente (`RN-SIT-278`). | ✅ Validado y confirmado por el funcional: Se mantiene el comportamiento del legacy con ingreso manual y validación de formato (99-9999999999), autocompletando si la integración con +Despliegue responde, sin bloqueo duro ante fallas de integración. |
| **Fecha inicio de instalación** | Selector interactivo de fecha (Calendario) | Condicional | **Obligatorio si la opción de instalación por torrero está marcada** (Torrero instala). Permite seleccionar la fecha estimada de inicio de instalación. Si la opción de instalación por torrero está desmarcada, el campo se oculta completamente (`RN-SIT-278`). | ✅ Dato entregado. |
| **Gestor implementacióón** | Lista desplegable (Selector con búsqueda) | **Sí** | Selector interactivo con búsqueda y autocompletado. Consume el catálogo de gestores autorizados. Obligatorio. | ✅ Dato entregado. |
| **Descarga Archivo Previo** | Botón de descarga de archivo | No | Visible únicamente en modo edición si ya existe un archivo cargado previamente. Permite descargar el documento original para auditoría o verificación. | ✅ Dato entregado. |
| **Archivo Carta de inicio** | Control de carga de archivo (Uploader) | **Sí** | Carga obligatoria del documento de Carta de Inicio. Extensiones admitidas: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máximo: **10 MB** (`RN-GLO-004`). | ✅ Dato entregado. |
| **Fecha Carta de Inicio** | Selector interactivo de fecha (Calendario) | **Sí** | Selector mandatorio de la fecha formal de emisión de la Carta de Inicio. Sin restricción de fechas futuras/pasadas (conforme al legacy). | ✅ Dato entregado. |
| **Periodo de gracia (Infraestructura)** | Campo numérico | **Sí** | Cantidad de días calendario de gracia para el canon de Infraestructura. Por defecto `0`. Texto de ayuda: *"Cantidad en dias. En caso no tenga, colocar 0."*. Al guardar, computa la fecha de inicio de pago (`RN-SIT-279`). | ✅ Confirmado por el funcional: Se permite su edición tanto en registro inicial como en subsanación (modo Devuelto), idéntico al legacy. |
| **Periodo de gracia (Piso)** | Campo numérico | **Sí** | Cantidad de días calendario de gracia para el canon de Piso. Por defecto `0`. Texto de ayuda: *"Cantidad en dias. En caso no tenga, colocar 0."*. Al guardar, computa la fecha de inicio de pago (`RN-SIT-279`). | ✅ Confirmado por el funcional: Se permite su edición tanto en registro inicial como en subsanación (modo Devuelto), idéntico al legacy. |
| **Botón GUARDAR** | Botón de acción principal | **Sí** | Ejecuta validación integral de obligatoriedad y formatos. Al ser exitoso: computa fechas de pago de renta, actualiza inventario a Activo/Inoperativo, transiciona componente a `Pendiente Validación` y emite `MSG-SIT-SUC-010`. Muestra indicador de procesamiento durante la persistencia. | ✅ Dato entregado. |
| **Panel lateral de Detalle** | Panel informativo (solo lectura) | No | Despliega los atributos registrados en modo estrictamente solo lectura: `Item Plan` / `Fecha inicio de instalación`, nombre completo del `Gestor de implementación`, botón de descarga de la Carta de Inicio, `Fecha Carta de Inicio`, `Periodo de gracia (Infraestructura)`, `Periodo de gracia (Piso)` y `Fecha Puesta en Servicio` (si aplica). | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - La evaluación y validación de la Carta de Inicio, registro de la Fecha P.E.S., transición a `Finalizado Implementación` y captura del código financiero SAP Real State (IFRS16) corresponden a la historia `HU-SIT-059`.  
> - El registro y validación del Acta de Aceptación corresponden a la sub-etapa previa `HU-SIT-057`.  
> - La parametrización contractual de condiciones de renta (propietarios, importes y tipo de instalación) corresponde a la etapa de Saneamiento en `HU-SIT-052`.  
> - La creación y gestión operativa de órdenes de trabajo de obras en el dominio `+Despliegue` pertenece a su respectivo Bounded Context.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Ciclo de Vida E2E y Seguimiento de Requerimientos B&S** | Todo candidato en Fase 8 debe contar con su Código de Seguimiento unívoco generado en designación (`CSA-...` o `CSR-...`) y registrar trazabilidad completa en cada transición de etapa. | ✅ Validado. |
| **`RN-SIT-022`** | **Habilitación y Liquidación de Renta por Hito Operativo** | El área de Contratos y Gestión Predial no puede autorizar, liquidar ni ejecutar desembolsos de renta predial hasta que el candidato alcance el estado formal `Finalizado Implementación` con Acta de Aceptación, Carta de Inicio y Fecha P.E.S. registrada. | ✅ Validado. |
| **`RN-SIT-023`** | **Manejo de Estados Terminales y Truncados B&S** | Define la taxonomía de truncados: `Trunco en B&S` (Fases 1 a 6) versus `Trunco en Implementación` (Fases 7 y 8). | ✅ Validado. |
| **`RN-SIT-274`** | **Candado Bloqueante Obligatorio de Acta de Aceptación sobre Carta de Inicio** | La aprobación formal (`Validado`) del Acta de Aceptación en `HU-SIT-057` constituye un candado operativo mandatorio y bloqueante para habilitar la atención de Carta de Inicio. Mientras no esté aprobada, la opción permanece bloqueada e inaccesible operativamente para la EECC. | ✅ Validado y confirmado. |
| **`RN-SIT-275`** | **Truncamiento en Gestión de Implementación y Conmutación a "Trunco en Implementación"** | Si se dictamina el truncamiento desde el menú contextual, el requerimiento conmuta a `Trunco en Implementación`, exigiendo `Fecha Trunco *` y `Motivo de trunco *`. En el inventario de Códigos Únicos, el sitio se actualiza en situación de `Activo` e `Inoperativo` con su fecha de trunco registrada. | ✅ Validado. |
| **`RN-SIT-277`** | **Registro de Carta de Inicio, Asignación de Gestor y Carga Documentaria Sustentatoria** | La Empresa Colaboradora registra obligatoriamente: `Fecha Carta de Inicio`, `Gestor de implementación` y adjunta el archivo sustentatorio (`.pdf, .doc, .docx, .xls, .xlsx`, máx. 10 MB). Al pulsar GUARDAR, transiciona a `Pendiente Validación` y emite `MSG-SIT-SUC-010`. | ✅ Validado. |
| **`RN-SIT-278`** | **Condicionalidad Excluyente entre Fecha de Instalación (Torrero) y Código de Item Plan (+Despliegue)** | Según la condición de instalación por torrero pactada en Saneamiento: si está marcada (Torrero instala), oculta `Item Plan` y exige obligatoriamente `Fecha inicio de instalación`; si está desmarcada (Integratel instala), oculta `Fecha inicio de instalación` y exige obligatoriamente `Item Plan` con formato estricto `99-9999999999`. Si es Vía Pública, autocompleta desde `+Despliegue` si el servicio responde, sin bloqueo duro en caso contrario. | ✅ Validado y confirmado por el funcional: Se mantiene el comportamiento del legacy con ingreso manual libre validando el formato 99-9999999999, sin bloqueo duro ante fallas de sincronización con +Despliegue. |
| **`RN-SIT-279`** | **Cálculo Automático de Fechas de Inicio de Pago de Renta por Periodo de Gracia (Infraestructura y Piso)** | El sistema captura `Periodo de gracia (Infraestructura)` y `Periodo de gracia (Piso)` en días (por defecto `0`). Al guardar, calcula y persiste automáticamente las fechas oficiales de inicio de pago: `Fecha Inicio Pago = Fecha Carta de Inicio + Días de Gracia`. Si la gracia es 0, coincide con la Fecha Carta de Inicio. | ✅ Validado y confirmado por el funcional: Se permite su modificación tanto en registro inicial como en subsanación (modo Devuelto), recalculando automáticamente las fechas al guardar. |
| **`RN-SIT-280`** | **Transición de Estado de Sitio en Inventario a "Activo" e "Inoperativo" durante Implementación** | Al registrar satisfactoriamente la Carta de Inicio, el Código Único en el maestro de inventario conmuta a situación de `Activo` e `Inoperativo`, certificando la existencia física de la obra civil pero restringiendo la operación comercial hasta la Fecha P.E.S. en la fase 8.3. | ✅ Validado. |
| **`RN-SIT-281`** | **Consulta de Detalle de Carta de Inicio en Modo Solo Lectura y Descarga Documental** | La acción `Visualizar Detalle` despliega el panel lateral en modo de solo lectura con cabecera contextual, datos registrados formateados (`dd/MM/yyyy`) y enlace de descarga directa del documento original adjunto. | ✅ Validado. |
| **`RN-GLO-002`** | **Auditoría Transaccional e Historial de Bitácora por Etapa** | Toda acción de registro, edición, observación o trunco se registra en la bitácora transaccional con usuario, timestamp y valores modificados, consultable vía `Ver Log`. | ✅ Validado. |
| **`RN-GLO-004`** | **Gestión Documental, Extensiones Admitidas y Límites de Tamaño** | Los archivos adjuntos se restringen estrictamente a formatos `.pdf, .doc, .docx, .xls, .xlsx` con un tamaño máximo de **10 MB** (10,485,760 bytes). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-010`: *"Los datos se han guardado correctamente."*  
    *(Notificación toast informativa al registrar o editar satisfactoriamente la Carta de Inicio).*
  - `MSG-SIT-SUC-014`: *"Se descargo el archivo."*  
    *(Notificación toast informativa emitida al completar la descarga del documento adjunto).*
  - `MSG-SIT-SUC-013`: *"Se trunco con código: {seguimiento_codigo}"*  
    *(Notificación toast informativa emitida al confirmar el truncamiento en implementación desde el menú de fila).*
- **Mensaje de Confirmación (Modal):**
  - *(En el flujo de guardado directo de Carta de Inicio no aplica modal de confirmación: la acción es directa con feedback toast, idéntico a la UX del sistema legacy).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-020`: *"Por favor cargue/suba su archivo"*  
    *(Error de validación cuando el control de carga de archivo se encuentra vacío en modo registro).*
  - `MSG-SIT-ERR-026`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Error genérico ante fallas de comunicación con el servicio backend).*
  - `MSG-SIT-ERR-027`: *"Por favor ingrese una fecha de instalación"*  
    *(Error bloqueante emitido cuando la opción de instalación por torrero está marcada y no se ha seleccionado la fecha de inicio de instalación).*
  - `MSG-SIT-ERR-028`: *"Por favor ingrese el item plan"*  
    *(Error bloqueante emitido cuando la opción de instalación por torrero está desmarcada y el campo Item Plan se encuentra vacío).*
  - `MSG-SIT-ERR-029`: *"Porfavor ingrese un valor correcto, formato: 99-9999999999"*  
    *(Error de validación por formato o máscara incorrecta en el código de Item Plan).*
  - `MSG-SIT-ERR-030`: *"Por favor seleccione un gestor de implementación"* / *"El gestor de implementación es obligatorio"*  
    *(Error de validación cuando no se ha seleccionado un usuario responsable en el selector de gestores).*
  - `MSG-SIT-ERR-031`: *"La fecha de acta inicio es obligatoria"*  
    *(Error de validación cuando no se ha ingresado la fecha formal de la Carta de Inicio).*
  - `MSG-SIT-ERR-032`: *"El periodo de gracia es obligatorio"*  
    *(Error de validación cuando se eliminan los campos de periodo de gracia sin ingresar al menos `0`).*
  - `MSG-SIT-ERR-025`: *"El archivo supera el tamaño máximo permitido de 10 MB o el formato no es válido (.pdf, .doc, .docx, .xls, .xlsx)."*  
    *(Error de validación por violación de formato admitido o tamaño de archivo adjunto).*
- **Mensajes Informativos y Tooltips:**
  - `MSG-SIT-INF-024`: *"Cantidad en dias. En caso no tenga, colocar 0."*  
    *(Microtexto informativo contextual desplegado en el tooltip de los campos de periodo de gracia).*
- ⚠️ **Mensajes sugeridos faltantes / precisiones:**
  - *(Ninguno pendiente: Confirmado por el analista funcional que se mantiene el comportamiento permisivo del sistema legacy sin alertas bloqueantes adicionales por falta de integración completa con +Despliegue).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Listado - Registro de Carta de Inicio
* **Archivo local:** [`assets/gestion_implementacion_registro_carta_inicio_listado_busqueda_saneamiento.png`](assets/gestion_implementacion_registro_carta_inicio_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola operativa principal de `Gestión de Implementación` posicionada en la sub-pestaña `REGISTRO DE CARTA DE INICIO`. Se observan los filtros superiores (`Codigo Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Carta Inicio`, `Fecha Puesta Servicio` y botón `FILTRAR`). La grilla presenta las columnas `Menú` (`⋮`), `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable`, `Estado de req. alta`, `Etapa de alta` y `Carta de Inicio`. En la primera fila (`SIMONI`), la columna Carta de Inicio exhibe la acción de registro indicando que está pendiente de atención, mientras que las filas subsiguientes muestran la etiqueta de estado y la acción de visualización de detalle.  
* **Comportamiento esperado en el nuevo sistema:** Replicar la bandeja en la arquitectura SPA To-Be con paginación asíncrona, filtros reactivos, etiquetas de estado y accesibilidad web.

### Referencia Visual 02: Modal / Drawer de Formulario de Registro de Carta de Inicio
* **Archivo local:** [`assets/gestion_implementacion_modal_formulario_registro_carta_inicio_busqueda_saneamiento.png`](assets/gestion_implementacion_modal_formulario_registro_carta_inicio_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ilustra el panel lateral de registro para el candidato `SIMONI` (`CSA-TOR-COLO-2026&08-1098-1`). En la parte superior se observa la cabecera contextual de 4 tarjetas (`CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`). En el contenedor agrupador `CARTA DE INICIO` se aprecian los campos: `Item Plan` (campo de texto), `Gestor implementacióón` (selector con texto de ayuda *"Selecciona una opción"*), `Archivo Carta de inicio (pdf,doc,docx,xls,xlsx)` (control de carga con botón *"Seleccionar archivo"* y estado *"Ningún archivo seleccionado"*), `Fecha Carta de Inicio` (selector de fecha con texto de ayuda `DD/MM/YYYY`), `Periodo de gracia (Infraestructura)` (campo numérico con texto de ayuda *"Ingrese cantidad en días"* e icono de ayuda) y `Periodo de gracia (Piso)` (campo numérico con texto de ayuda *"Ingrese cantidad en días"* e icono de ayuda). En la esquina inferior derecha se ubica el botón de acción principal `GUARDAR`.  
* **Comportamiento esperado en el nuevo sistema:** Mantener la ergonomía del panel lateral en diseño responsivo y moderno, con validación reactiva de formularios y retroalimentación inmediata.

### Referencia Visual 03: Modal / Drawer de Visualización de Detalle de Carta de Inicio
* **Archivo local:** [`assets/gestion_implementacion_detalle_carta_inicio_busqueda_saneamiento.png`](assets/gestion_implementacion_detalle_carta_inicio_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Despliega la ficha de detalle en modo estrictamente solo lectura de la Carta de Inicio previamente registrada para un candidato. Presenta la cabecera contextual del sitio y el contenedor `CARTA DE INICIO` con los datos consolidados: `Item plan`, nombre del `Gestor de implementación`, botón de descarga de la Carta de Inicio, `Fecha Carta de Inicio` formateada en estándar local (`dd/MM/yyyy`), `Periodo de gracia (Infraestructura)`, `Periodo de gracia (Piso)` y la `Fecha Puesta en Servicio` si ya fue evaluada en la sub-etapa 8.3.  
* **Comportamiento esperado en el nuevo sistema:** Permitir la auditoría rápida sin riesgo de edición involuntaria, con enlace de descarga seguro para el documento adjunto.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** Plataforma Sites Inventory / Plan de Obras — Módulo Búsqueda y Saneamiento (`/search-sanitation/implementation/start-letter`).  
- **Jira / Épica Origen:** Macro-Proceso `HL-140` / Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios (Fase 8: Gestión de Implementación).  
- **Historia Predecesora Directa:** [`04_borradores/HU-SIT-057/HU-SIT-057-input.md`](../HU-SIT-057/HU-SIT-057-input.md) (Registro y Validación de Acta de Aceptación).  
- **Historia Sucesor Directa:** `HU-SIT-059` (Validación de Carta de Inicio, Registro Mandatorio de Fecha P.E.S. y Código Real State SAP).  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`).  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-022`, `RN-SIT-023`, `RN-SIT-274`, `RN-SIT-275`, `RN-SIT-277`, `RN-SIT-278`, `RN-SIT-279`, `RN-SIT-280`, `RN-SIT-281`).  
- **Catálogo Oficial de Dominio y Mensajería:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md).  
- **Catálogo de Roles y Permisos:** [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Términos Compartidos Cross-Domain:** [`01_glosario/terminos-compartidos.md`](../../01_glosario/terminos-compartidos.md) (`Itemplan`, `Jerarquía Madre/Hija`).  

