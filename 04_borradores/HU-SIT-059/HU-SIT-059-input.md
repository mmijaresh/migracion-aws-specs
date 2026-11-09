---
id: HU-SIT-059
title: Validación de Carta de Inicio, Registro Mandatorio de Fecha P.E.S. y Activación Operativa del Sitio (Módulo Real State SAP Inactivo)
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
  - sap_rpa
prerequisites:
  - HU-SIT-057
  - HU-SIT-058
applicable_business_rules:
  - RN-SIT-008
  - RN-SIT-020
  - RN-SIT-023
  - RN-SIT-274
  - RN-SIT-275
  - RN-SIT-281
  - RN-SIT-282
  - RN-SIT-283
  - RN-SIT-284
  - RN-SIT-285
  - RN-SIT-286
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
> - ⏸️ **[INACTIVO / PREMISA AS-IS]:** Funcionalidad existente en código legacy pero comentada o deshabilitada en la interfaz de usuario, sujeta a validación funcional previa.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-059`  
  *(✅ Dato Entregado — correspondiente a la Fase 8.3 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` e inserta en el ciclo de vida tras el registro formal de la Carta de Inicio en `HU-SIT-058`).*
- **Título de la Historia:** Validación de Carta de Inicio, Registro Mandatorio de Fecha P.E.S. y Activación Operativa del Sitio (Módulo Real State SAP Inactivo)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-IMP`, en las capturas de pantalla de la bandeja y modal de aprobación, y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 8: `Gestión de Implementación` $\rightarrow$ Sub-pestaña: `VALIDACIÓN CARTA INICIO` $\rightarrow$ Consola de validación de candidatos, Diálogo modal de confirmación y captura de P.E.S., Panel lateral (drawer) de observaciones, Panel lateral de truncamiento, Panel lateral de consulta en solo lectura, y Componente latente de código financiero SAP *(⏸️ Inactivo / Comentado en interfaz As-Is)*.  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Validación y Dictamen Resolutivo: Gestor de Implementación de Integratel con permisos de `Validar Carta Inicio` (y `Validar Contratos` para truncamiento definitivo).  
  - Para Gestión Financiera Inmobiliaria (⏸️ Rol Latente): Analista Financiero / Gestor Contratos SAP con permisos de `Registrar Codigo Real State` y `Editar Codigo Real State` *(inactivo en As-Is)*.  
  - Para Consulta y Auditoría de Trazabilidad: Rol `Planificador` con permisos para visualización del log histórico de acciones (`Ver Log`).  
  - Rol Receptor Operativo: Empresa Colaboradora (`Torrero` o `Contratista`), notificada ante devoluciones por observación para su correspondiente subsanación en `HU-SIT-058`.  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Gestor de Implementación de Integratel**: Acceder a la bandeja de `Gestión de Implementación` en la sub-pestaña `VALIDACIÓN CARTA INICIO`, filtrar y localizar candidatos que cuentan con Carta de Inicio registrada por la Empresa Colaboradora en estado `Pendiente Validación` (`RN-SIT-282`), consultar sus antecedentes y emitir un dictamen resolutivo técnico mediante el menú contextual de opciones (`⋮`):  
     - **Ver Detalle:** Desplegar el panel lateral drawer en modo solo lectura, inspeccionando los datos registrados en la etapa previa (`HU-SIT-058`): código de `Item Plan` o fecha de inicio de instalación, nombre del Gestor de Implementación asignado, fecha de Carta de Inicio, días de periodo de gracia pactados (Infraestructura y Piso), y descargar el expediente sustentatorio original de la Carta de Inicio (`RN-SIT-281`).  
     - **Aprobar:** Desplegar la ventana modal interactiva de aprobación, consultar la cabecera contextual (`Código Seguimiento`, `Nombre de Estación`, `Estado Validación`), confirmar la interrogante *"¿Esta seguro que desea aprobar?"* e ingresar **estrictamente de forma obligatoria** la **`Fecha Puesta en Servicio` (P.E.S.)** mediante el selector interactivo de fechas (`RN-SIT-284`). Al pulsar `Aceptar`, transicionar el requerimiento de alta al estado terminal **`Finalizado Implementación`**, actualizar el estado de validación a **`Validado`** (chip verde azulado), registrar la fecha P.E.S. oficial y conmutar el Código Único de la estación celular en el maestro de inventario a **`Activo`** (`1`) y **`Operativo`** (`1`), permitiendo que el sitio quede formalmente autorizado para irradiar señal y cursar tráfico comercial de telecomunicaciones.  
     - **Observar:** Desplegar el panel lateral drawer, capturar obligatoriamente el motivo técnico en `Observación *` y pulsar `Registrar` para conmutar el expediente al estado **`Devuelto`** (chip índigo / morado), registrando la incidencia en la bitácora de observaciones y reactivando la edición a la Empresa Colaboradora en la bandeja de registro con el panel de observaciones visible para su subsanación (`RN-SIT-283`).  
     - **Truncar:** Desplegar el panel lateral drawer, registrar obligatoriamente la `Fecha de trunco *` y el `Motivo de trunco *` para conmutar el requerimiento al estado terminal **`Trunco en Implementación`** (`RN-SIT-285`), preservando el Código Único en inventario como `Activo` pero `Inoperativo`.  
  2. Como **Planificador**: Desplegar el menú de auditoría (`Ver Log`) desde la columna izquierda de la tabla para inspeccionar la cronología completa de movimientos, transiciones de estado, evaluadores participantes y bitácora histórica de observaciones (`RN-GLO-002`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Certificar de forma concluyente, formal y auditable la entrega y puesta en operación comercial de la estación celular de telecomunicaciones mediante el registro mandatorio de la Fecha de Puesta en Servicio (P.E.S.), activando el emplazamiento en el inventario maestro nacional para permitir el tráfico activo de red, habilitar el inicio de devengo y pago regular de los contratos de arrendamiento predial pactados (evitando pagos retroactivos indebidos) y garantizar una transición operacional limpia sin dependencias bloqueantes no utilizadas en el frontend.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 8.3: Validación de Carta de Inicio, Fecha P.E.S. y Activación Operativa** de la etapa de **Gestión de Implementación** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`):  
  1. **Handoff y Precondición Concurrente de Entrada:**  
     - El candidato completó previamente la Fase 8.1 (`HU-SIT-057`) con la aprobación formal del Acta de Aceptación por parte de Integratel (`RN-SIT-274`).  
     - Posteriormente completó la Fase 8.2 (`HU-SIT-058`) con el registro formal de la Carta de Inicio por parte de la Empresa Colaboradora, la asignación del Gestor de Implementación, la captura de `Fecha Carta de Inicio`, la vinculación de `Item Plan` o fecha de instalación, la carga del archivo sustentatorio y el cálculo automático de las fechas de inicio de pago según los periodos de gracia pactados (`RN-SIT-279`).  
     - El guardado exitoso en `HU-SIT-058` conmutó el expediente a estado **`Pendiente Validación`** y actualizó el sitio en inventario a `Activo` pero `Inoperativo` (`RN-SIT-280`).  
  2. **Interacción en Sub-pestaña "VALIDACIÓN CARTA INICIO" (Gestor Integratel):**  
     - El Gestor de Implementación accede a `Gestión de Implementación` $\rightarrow$ sub-pestaña `VALIDACIÓN CARTA INICIO`.  
     - Dispone de filtros de cabecera: `Código Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Carta Inicio` y `Fecha Puesta Servicio`.  
     - En la grilla, el estado de validación se visualiza mediante un chip de color con valor textual (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`).  
     - En cada fila, el menú de acciones (`⋮`) presenta las opciones dinámicas según el estado actual del expediente.  
  3. **Modal de Aprobación y Captura Mandatoria de Fecha P.E.S.:**  
     - Si el evaluador selecciona `Aprobar` en un expediente `Pendiente Validación`, se despliega el modal interactivo.  
     - Muestra la cabecera contextual: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN`.  
     - Presenta el enunciado de confirmación *"¿Esta seguro que desea aprobar?"*.  
     - Exige de manera obligatoria el ingreso de la `Fecha Puesta en Servicio` (`RN-SIT-284`).  
     - Al confirmar, el sistema actualiza el requerimiento a **`Finalizado Implementación`**, transiciona la validación a **`Validado`** (chip teal), registra la fecha en la ficha de implementación y activa operativamente el sitio en inventario (`Estado Global = Activo`, `Operatividad Global = Operativo`).  
  4. **Panel Lateral (Drawer) de Observación:**  
     - Si el Gestor detecta inconsistencias documentales o técnicas, selecciona `Observar`.  
     - Abre el panel lateral derecho con la cabecera contextual y el campo de texto multilínea `Observacion *`.  
     - Al registrar, conmuta el estado a **`Devuelto`** (chip índigo / morado), registra la observación en la bitácora y reactiva la edición a la Empresa Colaboradora en la pestaña de registro (`HU-SIT-058`).  
  5. **Panel Lateral (Drawer) de Truncamiento:**  
     - Si el sitio no puede culminar su implementación o es desistido, el evaluador con permiso de contratos selecciona `Truncar`.  
     - Captura obligatoriamente `Fecha de trunco *` y `Motivo de trunco *`.  
     - Conmuta el requerimiento al estado terminal **`Trunco en Implementación`** (`RN-SIT-285`), preservando el Código Único en inventario como `Activo` pero `Inoperativo`.  

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-058`: Registro formal de Carta de Inicio, asignación de Gestor de Implementación, vinculación de `Item Plan` o fecha de instalación y cálculo automático de días de gracia predial por parte de la Empresa Colaboradora (`Torrero` o `Contratista`).  
- **Paso posterior en la operación (✅ Entregado):**  
  - Conmutación automática del Código Único a `Activo` y `Operativo` en el maestro de inventario (`HU-SIT-001` / Módulo de Códigos Únicos).  
  - Habilitación del devengo y liquidación de rentas en los módulos de arrendamiento predial de Sites Inventory y SAP FI/CO (`RN-SIT-022`).  
  - Auditoría y consulta consolidada en la bandeja histórica E2E de Búsqueda y Saneamiento (`HU-SIT-060`).  

- **Premisa de Estado Operativo General:**  
  Solo los candidatos en macro-estado `En Proceso de Implementación` (`id_estado_reqalta = 5`) con Acta de Aceptación previamente `Validada` (`RN-SIT-274`) y Carta de Inicio registrada en `Pendiente Validación` pueden ser objeto de evaluación resolutiva. La aprobación exige de manera infranqueable la captura de una `Fecha Puesta en Servicio` válida.

- ⏸️ **Premisa Crítica de Auditoría: Estado Inactivo del Módulo Real State SAP (IFRS16):**  
  > **Hallazgo Confirmado en Código As-Is:** En la interfaz legacy, la sub-pestaña de gestión de código inmobiliario Real State se encuentra actualmente **comentada / deshabilitada** en el código fuente de la barra de pestañas.  
  > En la interfaz real activa (ver captura `assets/gestion_implementacion_validacion_listado_carta_inicio_busqueda_saneamiento.png`), solo existen 4 sub-pestañas: `REGISTRO DE ACTA DE ACEPTACIÓN`, `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, `REGISTRO DE CARTA DE INICIO` y `VALIDACIÓN CARTA INICIO`.  
  > **Definición para la Migración To-Be:** El módulo de registro de Código Real State (`RN-SIT-286`) se clasifica como **INACTIVO / LATENTE**. El analista funcional validará con las áreas usuarias (Finanzas/Control Patrimonial) si existe una necesidad real de reactivar esta funcionalidad en una sub-pestaña o módulo separado; en caso contrario, se mantendrá inactivo/deshabilitado por defecto para el MVP de migración AWS.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1. Filtros de Búsqueda de Cabecera (Consola de Validación)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento** | Campo de texto alfanumérico | No | Permite filtrar por coincidencia parcial del código de seguimiento (ej: `CSA-TOR-COLO-2026&08-1098-1`). | ✅ Dato entregado. |
| **Nombre Estación** | Campo de texto alfanumérico | No | Permite filtrar por coincidencia parcial del nombre de planning de la estación (ej: `SIMONI`). | ✅ Dato entregado. |
| **Etapa Alta** | Lista desplegable de selección única | No | Permite filtrar por la etapa actual del requerimiento (ej: `Gestión Implementación`). | ✅ Dato entregado. |
| **Estado Carta Inicio** | Lista desplegable de selección única | No | Filtra por el estado de validación: `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`. | ✅ Dato entregado. |
| **Fecha Puesta Servicio** | Lista desplegable de selección única | No | Permite filtrar los registros según si cuentan o no con Fecha P.E.S. registrada (`Pendiente Validación` si es nula, o `Cargado` si ya posee valor). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón primario interactivo | No | Aplica los filtros seleccionados, recarga la grilla desde la página 1 y actualiza el contador total de registros. | ✅ Dato entregado. |

---

### 3.2. Grilla Principal de Candidatos (Consola de Validación de Carta de Inicio)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Menú / Ver Log** | Botón icono contextual | No | Visible para rol `Planificador`. Despliega menú flotante con opción `Ver Log` (icono de reloj) para abrir el diálogo de auditoría histórica. | ✅ Dato entregado. |
| **Código Seguimiento** | Texto en celda | **Sí** | Identificador unívoco del expediente de B&S (ej: `CSA-TOR-COLO-2026&08-1098-1`). | ✅ Dato entregado. |
| **Código Req. Alta** | Texto en celda | **Sí** | Identificador formal del requerimiento de alta asociado (ej: `REQ-ALTA-PLAN-2026&08-1098`). | ✅ Dato entregado. |
| **Nombre de Estación** | Texto en celda | **Sí** | Nombre oficial de planificación de la estación celular (ej: `SIMONI`). | ✅ Dato entregado. |
| **Tipo de estación** | Texto en celda | **Sí** | Tipología de emplazamiento (ej: `EBC`, `HBTS`). | ✅ Dato entregado. |
| **Empresa responsable** | Texto en celda | **Sí** | Razón social de la Empresa Colaboradora asignada (ej: `ANDEAN TELECOM PARTNER`). | ✅ Dato entregado. |
| **Estado de req. alta** | Texto en celda | **Sí** | Macro-estado operativo del requerimiento (ej: `En Proceso de Implementación`, `Finalizado Implementación`). | ✅ Dato entregado. |
| **Etapa de alta** | Texto en celda | **Sí** | Nombre de la etapa vigente (ej: `Gestion Implementacion`). | ✅ Dato entregado. |
| **Estado Carta Inicio** | Etiqueta visual de estado (Chip de color) | **Sí** | Muestra el estado de validación actual: `Pendiente Validación` (ámbar), `Validado` (teal / verde), `Devuelto` (índigo / morado), `Rechazado` (rojo). *(Nota: En interfaz legacy figura etiquetado como `Estado Acta de Aceptación`).* | ✅ Dato entregado. |
| **Menú de Opciones (`⋮`)** | Botón icono con menú desplegable | **Sí** | Despliega las acciones operativas según el perfil y estado de validación de la fila. | ✅ Dato entregado. |
| **Opción "Ver detalle"** | Ítem de menú interactivo | No | Abre el panel lateral drawer en modo solo lectura (`RN-SIT-281`). | ✅ Dato entregado. |
| **Opción "Aprobar"** | Ítem de menú interactivo | No | Visible exclusivamente si `Estado Validación = Pendiente Validación`. Abre el modal para capturar la P.E.S. y aprobar. | ✅ Dato entregado. |
| **Opción "Observar"** | Ítem de menú interactivo | No | Visible siempre que el estado no sea `Validado`. Abre el drawer lateral para devolver el expediente a la EECC con observaciones. | ✅ Dato entregado. |
| **Opción "Truncar"** | Ítem de menú interactivo | No | Visible para perfiles con permiso `Validar Contratos` si la etapa es `Gestión Implementación` y el estado no es `Validado`. Abre el drawer de truncamiento. | ✅ Dato entregado. |

---

### 3.3. Modal Formulario para Aprobar Carta de Inicio y Captura de P.E.S.

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento** | Bloque informativo de cabecera | **Sí** | Muestra el código de seguimiento del candidato en solo lectura con borde gris (ej: `CSA-TOR-COLO-2026&08-1098-1`). | ✅ Dato entregado. |
| **Nombre de Estación** | Bloque informativo de cabecera | **Sí** | Muestra el nombre de la estación celular en solo lectura con borde gris (ej: `SIMONI`). | ✅ Dato entregado. |
| **Estado Validación** | Bloque informativo de cabecera | **Sí** | Muestra el estado de validación previo (ej: `PENDIENTE VALIDACIÓN`). | ✅ Dato entregado. |
| **Enunciado de Pregunta** | Texto tipográfico destacado | No | Título destacado de advertencia: *"¿Esta seguro que desea aprobar?"*. | ✅ Dato entregado. |
| **Fecha Puesta en Servicio** | Selector interactivo de fecha (Calendario) | **Sí** | Selector mandatorio de fecha de puesta en servicio (P.E.S.) de la estación celular en formato `DD/MM/YYYY`. Conforme al estándar legacy As-Is confirmado, admite cualquier fecha válida sin restricción de fechas futuras ni bloqueo cronológico con Carta de Inicio. Si se envía vacío, bloquea con *"La fecha de puesta en servicio es obligatoria"*. | ✅ Confirmado As-Is por el Analista Funcional. |
| **Botón ACEPTAR** | Botón primario de envío | **Sí** | Valida el formulario, bloquea clics duplicados mediante indicador de procesamiento y envía la confirmación de aprobación. Emite toast `MSG-SIT-SUC-020`. | ✅ Dato entregado. |
| **Botón Cerrar (`✕`)** | Icono interactivo superior derecho | No | Cierra la ventana modal sin aplicar cambios ni alterar el estado del expediente. | ✅ Dato entregado. |

---

### 3.4. Panel Lateral (Drawer) de Devolución por Observaciones

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Contextual** | Bloque de datos informativos | **Sí** | Presenta `Código Seguimiento`, `Nombre de Estación` y `Estado Validación` del candidato evaluado. | ✅ Dato entregado. |
| **Observación** | Campo de texto multilínea | **Sí** | Campo mandatorio para detallar los motivos técnicos, contractuales o documentales de devolución. Placeholder: *"Escriba aqui la observacion"*. Si se envía vacío, bloquea con *"La observación es obligatoria"*. | ✅ Dato entregado. |
| **Botón Registrar** | Botón primario de envío | **Sí** | Registra la observación en bitácora, conmuta el estado a `Devuelto` (`3`), reactiva edición en la EECC y emite toast `MSG-SIT-SUC-021`. | ✅ Dato entregado. |

---

### 3.5. Panel Lateral (Drawer) de Truncamiento en Implementación

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Contextual** | Bloque de datos informativos | **Sí** | Presenta `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Estado Req. Alta` y `Etapa Alta Actual`. | ✅ Dato entregado. |
| **Fecha de trunco \*** | Selector interactivo de fecha (Calendario) | **Sí** | Fecha efectiva en la que se formaliza el trunco. Si falta, bloquea con *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*. | ✅ Dato entregado. |
| **Motivo de trunco \*** | Campo de texto multilínea | **Sí** | Justificación detallada del truncamiento de la obra en implementación. Si falta, bloquea con *"Porfavor ingrese el motivo de trunco"*. | ✅ Dato entregado. |
| **Botón GUARDAR** | Botón primario de envío | **Sí** | Conmuta el requerimiento a `Trunco en Implementación` (`8`), actualiza inventario a `Activo / Inoperativo` y emite toast `MSG-SIT-SUC-022`. | ✅ Dato entregado. |

---

### 3.6. Componente Latente de Código Real State SAP — ⏸️ INACTIVO EN AS-IS

> ⚠️ **Estado Operativo:** Este componente y sus vistas asociadas existen a nivel de código fuente legacy pero están **comentados y deshabilitados** en la barra de sub-pestañas del sistema actual. Se documenta con fines de trazabilidad arquitectónica y queda sujeto a validación funcional previa.

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Contextual** | Bloque de datos informativos | **Sí** | Presenta los datos de identificación de la estación celular evaluada. | ⏸️ Módulo inactivo en As-Is. |
| **Código IFRS16 / Real State** | Campo de texto alfanumérico | **Sí** | Identificador de contrato de arrendamiento en SAP Real State. Si se envía vacío, bloquea con *"Porfavor ingrese un codigo"*. No aplica máscara ni validación de formato conforme a definición legacy. | ⏸️ Módulo inactivo en As-Is. El analista funcional validará si se reactiva o descarta para To-Be. |
| **Botón GUARDAR** | Botón primario de envío | **Sí** | Persiste el código en la ficha de implementación y emite toast: *"Se registro el codigo: {codigo}"*. | ⏸️ Módulo inactivo en As-Is. |

---

> 🚫 **Fuera de Alcance para esta HU:**
> - Registro activo del código SAP Real State / IFRS16 mientras permanezca deshabilitado en frontend (sujeto a validación funcional).
> - Registro inicial o subsanación de la Carta de Inicio por la Empresa Colaboradora (alcance exclusivo de `HU-SIT-058`).
> - Carga o dictamen sobre el Acta de Aceptación de obra civil (alcance exclusivo de `HU-SIT-057`).
> - Gestión de contratos de arrendamiento y condiciones económicas de renta predial (alcance exclusivo de `HU-SIT-052`).
> - Emisión de órdenes de compra, pagos o desembolsos bancarios directos hacia arrendadores (procesados en sistemas financieros SAP FI/CO).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-282`** | **Precondición de Evaluación y Filtro de Candidatos** | Solo se listan y admiten evaluación los expedientes en macro-estado `En Proceso de Implementación` con Acta de Aceptación en `Validado` y Carta de Inicio registrada en `Pendiente Validación` o `Devuelto`. | ✅ Validado conforme a filtros SQL del backend y componentes de grilla. |
| **`RN-SIT-283`** | **Decisiones Resolutivas del Gestor de Implementación** | El Gestor dispone de acciones tripartitas: `Aprobar` (exige P.E.S. obligatoria), `Observar` (exige observación obligatoria, conmuta a `Devuelto` y reactiva edición en EECC), y `Truncar` (exige fecha y motivo de trunco, conmuta a `Trunco en Implementación`). | ✅ Validado en controlador y drawers de formulario. |
| **`RN-SIT-284`** | **Obligatoriedad de Fecha P.E.S. y Activación Operativa en Inventario** | En la acción `Aprobar`, el campo `Fecha Puesta en Servicio` es estrictamente obligatorio. Al confirmarse, el requerimiento pasa a `Finalizado Implementación` (`id_estado_reqalta = 6 / 7`), el estado de validación pasa a `Validado` (`2`), y el Código Único en inventario conmuta automáticamente a `Activo` (`1`) y `Operativo` (`1`), habilitando la liquidación de rentas prediales. | ✅ Confirmado por el Analista Funcional (Comportamiento As-Is Legacy): Se mantiene el comportamiento del sistema legacy, permitiendo capturar cualquier fecha válida mediante el selector sin restricción estricta de fechas futuras ni bloqueo de consistencia cronológica respecto a la Fecha Carta de Inicio. |
| **`RN-SIT-285`** | **Truncamiento en Validación de Carta de Inicio y Preservación de Inventario** | Al truncar en implementación, se capturan obligatoriamente `Fecha de trunco` y `Motivo de trunco`. El macro-estado pasa a `Trunco en Implementación` (`8`), pero el Código Único en inventario se preserva en `Activo` (`1`) e `Inoperativo` (`0`) con su fecha de trunco registrada. | ✅ Validado en reglas de negocio y transiciones transaccionales. |
| **`RN-SIT-286`** | **Registro y Gestión del Código Real State SAP (IFRS16)** | Permite la captura del identificador para asociar el sitio a la contabilidad internacional IFRS16 en SAP Real State. | ⏸️ **Premisa Inactiva As-Is:** La funcionalidad se encuentra comentada en el frontend legacy. Se mantiene catalogada como regla latente/inactiva. El analista funcional validará si se reactiva como sub-pestaña en To-Be o se descarta del MVP. |
| **`RN-SIT-008`** | **Hitos Operativos de Puesta en Servicio y Tráfico** | El inventario reconoce válidamente sitios en etapas previas sin fecha de tráfico ni fecha de puesta en servicio hasta que se alcanza formalmente esta etapa resolutiva. | ✅ Validado en reglas generales de inventario. |
| **`RN-SIT-020`** | **Comportamiento Reactivo y Derivación de Estados** | El estado `Finalizado Implementación` exige de forma obligatoria la fecha P.E.S. para que el sitio nazca o conmute como `Activo` y `Operativo` en el inventario maestro de estaciones. | ✅ Validado en reglas de alta de sitio. |
| **`RN-SIT-023`** | **Manejo de Rechazos y Estados de Truncado** | La interrupción durante Gestión de Implementación deriva formalmente en `Trunco en Implementación`, diferenciándose de `Trunco en B&S` (Fases 1 a 6). | ✅ Validado en catálogo de reglas de negocio. |
| **`RN-SIT-274`** | **Candado Bloqueante de Acta de Aceptación** | Ningún expediente puede evaluarse en Carta de Inicio sin que el Acta de Aceptación haya sido previamente certificada en estado `Validado`. | ✅ Validado en precondición SQL del backend. |
| **`RN-SIT-281`** | **Consulta de Detalle de Carta de Inicio en Solo Lectura** | La opción `Ver detalle` despliega el drawer con todos los datos contractuales, fechas calculadas y botón de descarga de la Carta de Inicio original. | ✅ Validado en especificación de consulta en solo lectura. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Auditoría Histórica** | Cada dictamen resolutivo (Aprobar, Observar, Truncar) o registro de código SAP se audita en las tablas de seguimiento y bitácora, consultables desde la opción `Ver Log`. | ✅ Validado en servicio de logs de auditoría. |
| **`RN-GLO-004`** | **Restricción de Tamaño Máximo de Expedientes Sustentatorios** | Toda descarga o consulta documental valida la integridad de archivos de hasta **10 MB**. | ✅ Validado en lineamientos transversales. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-020` (Aprobación con P.E.S.):  
    *Texto oficial:* *"Se aprobó la Carta de inicio con código: {seguimiento_codigo}"*
  - `MSG-SIT-SUC-021` (Devolución por Observación):  
    *Texto oficial:* *"Se devolvió la Carta de Inicio con código: {seguimiento_codigo}"*
  - `MSG-SIT-SUC-022` (Truncamiento en Implementación):  
    *Texto oficial:* *"Se trunco con código: {seguimiento_codigo}"*
  - `MSG-SIT-SUC-023` (Registro de Código Real State — Inactivo):  
    *Texto oficial:* *"Se registro el codigo: {codigo_ifr16}"*
  - `MSG-SIT-SUC-024` (Descarga de Documento):  
    *Texto oficial:* *"Se descargo el archivo."*

- **Mensajes de Confirmación (Modal):**
  - `MSG-SIT-CNF-020` (Confirmación de Aprobación):  
    *Texto oficial:* *"¿Esta seguro que desea aprobar?"*
  - `MSG-SIT-WRN-053` (Confirmación de Truncamiento):  
    *Texto oficial:* *"¿Está seguro que desea truncar el requerimiento en implementación? Esta acción cancelará las operaciones pendientes y preservará la infraestructura física existente en modo inoperativo."*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-030` (Omisión de Fecha P.E.S.):  
    *Texto oficial:* *"La fecha de puesta en servicio es obligatoria"*
  - `MSG-SIT-ERR-031` (Omisión de Fecha Trunco):  
    *Texto oficial:* *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*
  - `MSG-SIT-ERR-032` (Omisión de Motivo de Trunco):  
    *Texto oficial:* *"Porfavor ingrese el motivo de trunco"*
  - `MSG-SIT-ERR-033` (Omisión de Código Real State SAP — Inactivo):  
    *Texto oficial:* *"Porfavor ingrese un codigo"*
  - `MSG-SIT-ERR-005` (Error Genérico de Transacción):  
    *Texto oficial:* *"Algo salió mal, por favor intente nuevamente."*

- **Validaciones Descartadas por Alineación al Sistema Legacy (✅ Confirmado por el Analista Funcional):**
  - No se incorporan restricciones adicionales de fechas futuras ni de consistencia cronológica (Fecha P.E.S. vs Fecha Carta de Inicio), ni máscaras para el código SAP Real State, preservando estrictamente la flexibilidad operativa y comportamiento confirmado del sistema legacy.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja y Grilla de Validación de Carta de Inicio en Sistema Legacy
* **Archivo local:** [`assets/gestion_implementacion_validacion_listado_carta_inicio_busqueda_saneamiento.png`](assets/gestion_implementacion_validacion_listado_carta_inicio_busqueda_saneamiento.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola de trabajo en la pestaña `Gestión de Implementación`, sub-pestaña activa `VALIDACIÓN CARTA INICIO`:
  - Barra de sub-pestañas activas: `REGISTRO DE ACTA DE ACEPTACIÓN`, `VALIDACIÓN DE ACTA DE ACEPTACIÓN`, `REGISTRO DE CARTA DE INICIO`, `VALIDACIÓN CARTA INICIO` *(corroborando la ausencia de la pestaña de Real State)*.
  - Filtros de cabecera: `Codigo Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Carta Inicio`, `Fecha Puesta Servicio` y botón `FILTRAR`.
  - Tabla de resultados con 239 registros: columnas `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC`), `Empresa responsable` (`ANDEAN TELECOM PARTNER`), `Estado de req. alta` (`En Proceso de Implementación`, `Finalizado Implementación`), `Etapa de alta` (`Gestion Implementacion`), columna `Estado Acta de Aceptación` con chips semánticos (`PENDIENTE VALIDACIÓN` en ámbar, `VALIDADO` en verde azulado) y menú de opciones de fila (`⋮`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma consola de validación con filtros dinámicos, paginación reactiva, chips semánticos y menú contextual de opciones con permisos RBAC en Angular 17+.

---

### Referencia Visual 02: Modal Formulario para Aprobar Carta de Inicio y Captura de Fecha P.E.S.
* **Archivo local:** [`assets/gestion_implementacion_modal_aprobar_carta_inicio_busqueda_saneamiento.png`](assets/gestion_implementacion_modal_aprobar_carta_inicio_busqueda_saneamiento.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la ventana modal emergente de aprobación activada al seleccionar `Aprobar` sobre un candidato en estado `Pendiente Validación`:
  - Título superior: `APROBAR` con botón de cierre `✕`.
  - Bloque de cabecera contextual: `CODIGO SEGUIMIENTO` (`CSA-TOR-COLO-2026&08-1098-1`), `NOMBRE DE ESTACIÓN` (`SIMONI`), `ESTADO VALIDACIÓN` (borde rectangular gris en solo lectura).
  - Texto central de interrogación: `¿Esta seguro que desea aprobar?`.
  - Campo de entrada mandatorio: `Fecha Puesta en Servicio` con placeholder interactivo `DD/MM/YYYY` e icono de calendario.
  - Botón de confirmación inferior derecho: `ACEPTAR` con estilo primario fucsia / morado corporativo.
* **Comportamiento esperado en el nuevo sistema:** Replicar la ventana modal interactiva con validación estricta de obligatoriedad en `Fecha Puesta en Servicio`, prevención de doble clic con spinner de carga y confirmación de conmutación a `Activo / Operativo`.

---

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si el equipo de UX/UI genera rediseños en Figma para la consola de implementación.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `searchsanitation/implementation/validation` (Sites Inventory / Búsqueda y Saneamiento Legacy).  
- **Jira / Ticket Origen:** `REQ-BYS-IMP-059 / JIRA-SIT-059`  
- **Flujo Oficial de Proceso (Mermaid Nativo):** [`02_contexto/flujos/sites_inventory/gestion_implementacion.md`](../../02_contexto/flujos/sites_inventory/gestion_implementacion.md) (`FLUJO-SIT-GES-IMP`).  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-282` al `RN-SIT-286`, `RN-SIT-008`, `RN-SIT-020`, `RN-SIT-023`, `RN-SIT-274`, `RN-SIT-281`).  
- **Glosario de Términos y Roles del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Matriz de Procesos y Operaciones del Dominio:** [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) (Fila 60, Macro-proceso `HL-140`).  
- **Historias Relacionadas en el Ciclo de Vida:**  
  - `HU-SIT-057`: Registro y Validación de Acta de Aceptación en Gestión de Implementación (Fase 8.1 - Prerrequisito).  
  - `HU-SIT-058`: Registro de Carta de Inicio, Cálculo Automático de Inicio de Pago por Periodo de Gracia y Vinculación de Item Plan (Fase 8.2 - Prerrequisito).  
  - `HU-SIT-060`: Bandeja Histórica de Seguimiento E2E, Ficha Consolidada, Bitácora de Auditoría por Etapa y Exportación Excel (Fase 8.4 - Seguimiento).  
  - `HU-SIT-001`: Registro y Gestión de Códigos Únicos de Sitio en Inventario Maestro (Impacto en `estado_sitio = 1` y `operatividad_sitio = 1`).  
