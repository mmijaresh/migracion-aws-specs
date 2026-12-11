---
id: HU-SIT-056
title: Validación Dual Independiente de Energía AC y DC y Compuerta Concurrente hacia Implementación
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-054
  - HU-SIT-055
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-022
  - RN-SIT-262
  - RN-SIT-269
  - RN-SIT-270
  - RN-SIT-271
  - RN-GLO-002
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

- **Código / ID de Historia:** `HU-SIT-056`  
  *(✅ Dato Entregado — correspondiente a la Fase 7.2 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` e inserta en el ciclo de vida tras `HU-SIT-055` y en sincronización concurrente con `HU-SIT-054`).*
- **Título de la Historia:** Validación Dual Independiente de Energía AC y DC y Compuerta Concurrente hacia Implementación  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ENE` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 7: `Gestión de Energía` $\rightarrow$ Sub-pestaña `VALIDACIÓN` $\rightarrow$ Columnas `Estado AC` y `Estado DC` $\rightarrow$ Diálogos modales y Paneles laterales de evaluación (Diálogo modal de Aprobación, Panel de Observación, Panel de Truncamiento, Panel de Detalle AC y Panel de Detalle DC)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Evaluación y Dictamen: Especialista / Supervisor de Energía Integratel con permisos de `Validar AC` y `Validar DC`.  
  - Para Auditoría y Consulta: Rol `Planificador` con permisos para visualización del log histórico de acciones (`Ver Log AC` y `Ver Log DC`).  
  *(✅ Roles y permisos verificados en el catálogo de roles y en la matriz de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Especialista de Energía Integratel**: Acceder a la consola de `Gestión de Energía` en la sub-pestaña `VALIDACIÓN`, consultar los candidatos que cuentan con expedientes técnicos de energía remitidos por las Empresas Colaboradoras (`Torrero` o `Contratista`), y evaluar de manera dual, asíncrona e independiente cada frente técnico (`RN-SIT-269`):  
     - **Inspección Previa (`Ver detalle`):** Desplegar el panel lateral de solo lectura (Panel de Detalle AC o Panel de Detalle DC) para revisar la cabecera contextual del sitio, el historial de observaciones previas si el expediente fue devuelto, la ficha técnica completa declarada (propiedad de suministro, concesionaria eléctrica, N° de suministro, tarifa técnica, local, potencia contratada, tipo de energía AC definitiva/provisional con potencia entregada y fecha tentativa de cierre, o características de los rectificadores y bancos de baterías DC) y descargar el archivo sustentatorio comprimido (`Reporte AC` o `Reporte DC`, formato .zip/.rar) para su auditoría técnica (`RN-SIT-271`).  
     - **Aprobar (`Validado`):** Desplegar el diálogo modal de confirmación `¿Esta seguro que desea aprobar?` y confirmar con el botón `Aceptar`. El sistema conmuta a estado **`Validado`** el componente evaluado (`Estado AC` o `Estado DC`) y ejecuta la compuerta lógica concurrente (`RN-SIT-270`):  
       * Si ambos frentes (AC y DC) alcanzan el estado `Validado`, la etapa general de `Gestión de Energía` queda satisfecha.  
       * Si en simultáneo la etapa de `Gestión de Entrega de Obra` (LPE / `HU-SIT-054`) ya se encuentra en estado `Validado`, el sistema promueve automáticamente el candidato a la Etapa 8: `Gestión de Implementación`, actualiza el macro-estado del requerimiento a **`En Proceso de Implementación`** y registra el avance en el inventario maestro de Códigos Únicos (`RN-SIT-270`, `RN-SIT-262`).  
       * Si la Entrega de Obra aún no ha sido aprobada, el candidato permanece en espera concurrente en macro-estado `Finalizado B&S` (o `En inicio de implementación`).  
     - **Observar (`Devuelto`):** Desplegar el panel lateral de observación con el campo obligatorio `Observación`. Al registrar el motivo de no conformidad, el sistema conmuta a estado **`Devuelto`** el componente observado, registra el evento en la bitácora de observaciones históricas y reactiva inmediatamente el formulario en la sub-pestaña `REGISTRO` para que la Empresa Colaboradora subsane las observaciones técnicas (`RN-SIT-269`).  
     - **Truncar (`Rechazado` / `Trunco en B&S`):** Desplegar el panel lateral de truncamiento con los campos obligatorios `Fecha Trunco` y `Motivo de trunco`. Al confirmar, el sistema conmuta a estado **`Rechazado`** ambos frentes de energía (AC y DC), transiciona el macro-estado del requerimiento a **`Trunco en B&S`**, propaga la cancelación en cascada hacia la Entrega de Obra (rechazando LPE si existiera) e interrumpe definitivamente el ciclo de vida del candidato en el inventario maestro (`RN-SIT-269`).  
  2. Como **Planificador**: Desplegar el menú contextual de fila (`⋮`) y ejecutar las opciones `Ver Log AC` o `Ver Log DC` para auditar la traza cronológica de cambios de estado, fechas de atención, identidades de usuario y observaciones históricas registradas en cada frente (`RN-GLO-002`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Certificar con rigor técnico y respaldo documental que las instalaciones de acometida eléctrica comercial (AC) y los sistemas de fuerza ininterrumpida y respaldo de baterías (DC) cumplen con las normas técnicas de Integratel y las exigencias de las empresas concesionarias de electricidad, asegurando una compuerta concurrente robusta y sincronizada con la obra civil (LPE) antes de autorizar el ingreso a la fase de implementación y encendido de la estación celular, evitando fallas de servicio, sobrecostos y riesgos operativos en campo.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 7.2: Validación Dual Independiente de Energía AC y DC y Compuerta Concurrente hacia Implementación** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_energia.md`](../../02_contexto/flujos/sites_inventory/gestion_energia.md) (`FLUJO-SIT-GES-ENE`):  
  1. **Handoff y Precondición Operativa:**  
     - El candidato completó la Etapa 5 de Gestión Administrativa (`HU-SIT-053`), alcanzando el macro-estado `Finalizado B&S`, lo que abrió concurrentemente dos frentes: Entrega de Obra (`HU-SIT-054`) y Gestión de Energía (`HU-SIT-055`).  
     - En `HU-SIT-055`, la Empresa Colaboradora (`Torrero` o `Contratista`) registró y remitió el expediente de Suministro Eléctrico AC y/o el expediente de Equipamiento de Fuerza DC, quedando en estado **`Pendiente Validación`** y conmutando el macro-estado del requerimiento a **`En inicio de implementación`**.  
  2. **Interacción en Sub-pestaña "VALIDACIÓN" (Especialista Integratel):**  
     - El Especialista de Energía accede a la consola `GESTIÓN DE ENERGÍA` $\rightarrow$ sub-pestaña `VALIDACIÓN`.  
     - La bandeja dispone de filtros superiores por `Codigo Seguimiento`, `Nombre Estación`, `Estado AC` y `Estado DC`.  
     - Cada candidato en la grilla presenta dos columnas de evaluación independientes: **`Estado AC`** y **`Estado DC`**.  
     - Cada columna muestra una etiqueta de estado:  
       - `Pendiente Validación` (en espera de evaluación).  
       - `Devuelto` (observado por Integratel, en subsanación en `REGISTRO`).  
       - `Validado` (aprobado técnicamente).  
       - `Rechazado` (truncado / inviable).  
     - Junto a la etiqueta de cada columna, el Especialista con permiso `Validar AC` o `Validar DC` dispone de un menú contextual (`⋮`) con las siguientes opciones según el estado:  
       - `Ver detalle`: Disponible siempre (abre el panel lateral de solo lectura con la ficha técnica y descarga del reporte .zip).  
       - `Aprobar`: Habilitado cuando el componente está en estado `Pendiente Validación`.  
       - `Observar`: Habilitado mientras el componente no esté `Validado`.  
       - `Truncar`: Habilitado mientras el componente no esté `Validado`.  
  3. **Diálogo Modal de Aprobación:**  
     - Al seleccionar `Aprobar`, se despliega el diálogo modal interactivo con cabecera contextual que muestra: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`.  
     - Muestra el texto de confirmación: `¿Esta seguro que desea aprobar?`.  
     - Al pulsar `Aceptar`, el sistema persiste la aprobación, conmuta el componente evaluado a **`Validado`** y emite la notificación: *"Se aprobó el AC con código: {seguimiento_codigo}"* (o DC).  
     - **Resolución de la Compuerta Concurrente AND (`RN-SIT-270`, `RN-SIT-262`):**  
       * El sistema evalúa si ambos componentes (AC y DC) están en estado `Validado`.  
       * Si ambos frentes de energía están validados, evalúa si la Etapa 6 de Entrega de Obra (LPE / `HU-SIT-054`) también está en estado `Validado`.  
       * Si **ambas etapas (Energía y Obra) están validadas**, el sistema promueve de inmediato el candidato a la Etapa 8: `Gestión de Implementación`, actualiza el macro-estado a **`En Proceso de Implementación`** y registra el estado en el inventario maestro de Códigos Únicos.  
       * Si Entrega de Obra aún no está validada, la etapa de Energía queda cerrada en `Validado`, pero el sitio permanece en espera sin avanzar a Implementación.  
  4. **Panel Lateral de Observación:**  
     - Al seleccionar `Observar`, se despliega el panel lateral con cabecera contextual.  
     - Contiene el campo obligatorio `Observación`, donde el especialista detalla los errores o faltantes técnicos del expediente.  
     - Al pulsar `Registrar`, conmuta el componente a **`Devuelto`**, guarda la observación en la bitácora histórica y emite: *"Se devolvió el AC con código: {seguimiento_codigo}"* (o DC).  
     - El componente devuelto queda inmediatamente habilitado en la sub-pestaña `REGISTRO` para que la EECC proceda con la subsanación.  
  5. **Panel Lateral de Truncamiento:**  
     - Al seleccionar `Truncar`, se despliega el panel lateral con cabecera contextual.  
     - Contiene los campos obligatorios: `Fecha Trunco` y `Motivo de trunco`.  
     - Al pulsar `Truncar`, el sistema conmuta a **`Rechazado`** ambos frentes de energía (AC y DC), cancela en cascada la Entrega de Obra (LPE) si existiera, actualiza el macro-estado del requerimiento a **`Trunco en B&S`**, registra la fecha de trunco en el inventario maestro de Códigos Únicos y emite: *"Se trunco con código: {seguimiento_codigo}"*.  
  6. **Panel Lateral de Detalle Técnico (Detalle AC y Detalle DC):**  
     - Al pulsar `Ver detalle`, se despliega el panel lateral de solo lectura con cabecera contextual, panel de observaciones previas (si el expediente estuvo devuelto), la grilla con todos los valores técnicos registrados por la EECC y el botón de descarga del archivo sustentatorio `Reporte de Energía` (.zip/.rar) para su inspección técnica.  

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-055` (Registro Independiente de Suministro de Energía AC y Energía DC), donde la Empresa Colaboradora cargó la información técnica y los reportes comprimidos (.zip) de los sistemas AC y/o DC, dejando los componentes en estado `Pendiente Validación`.  
- **Paso posterior en la operación (✅ Entregado):**  
  - **Paso Posterior Concurrente (Camino Exitoso):** Si tanto Energía (AC y DC) como Entrega de Obra (LPE / `HU-SIT-054`) alcanzan el estado `Validado`, el candidato es promovido a la Etapa 8: `HU-SIT-057` (Registro y Validación de Acta de Aceptación en Gestión de Implementación) en macro-estado `En Proceso de Implementación`.  
  - **Camino de Retorno (Observado / Devuelto):** Si el componente es observado, retorna a la sub-pestaña `REGISTRO` de `HU-SIT-055` para que la Empresa Colaboradora subsane las observaciones técnicas.  
  - **Camino de Excepción Definitivo (Truncado):** Si el componente es truncado, el candidato finaliza su ciclo de vida en `Trunco en B&S`.  

- **Premisa de Estado Operativo:**  
  El requerimiento de alta debe encontrarse en macro-estado `Finalizado B&S` o `En inicio de implementación`, con la etapa activa en `Gestión de Energía`. Al menos uno de los componentes (AC o DC) debe encontrarse en estado `Pendiente Validación` para ser dictaminado. En el inventario maestro de Códigos Únicos, la estación mantiene la situación de `Estado Global: INACTIVO` y `Operatividad Global: INOPERATIVO` conforme a `RN-SIT-019` y `RN-SIT-022`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Sub-pestaña REGISTRO** | Tab / Pestaña interactiva | **Sí** | Permite alternar hacia la consola de atención de la EECC (gobernada en `HU-SIT-055`). | ✅ Dato entregado. |
| **Sub-pestaña VALIDACIÓN** | Tab / Pestaña interactiva | **Sí** | Consola activa de evaluación para el Especialista de Energía Integratel. | ✅ Dato entregado. |
| **Filtro: Codigo Seguimiento** | Campo de texto | No | Filtra por coincidencia parcial o exacta del código de seguimiento (ej. `CSA-TOR-COLO-...`). | ✅ Dato entregado. |
| **Filtro: Nombre Estación** | Campo de texto | No | Filtra por el nombre planificado de la estación (ej. `BALAAM`, `LIMA_BRISA`). | ✅ Dato entregado. |
| **Filtro: Estado AC** | Lista desplegable (Selector) | No | Filtra candidatos por estado de validación de Energía AC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`). | ✅ Dato entregado. |
| **Filtro: Estado DC** | Lista desplegable (Selector) | No | Filtra candidatos por estado de validación de Energía DC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción principal | **Sí** | Ejecuta la consulta reactiva aplicando los criterios de búsqueda y reinicia la paginación a la página 1. | ✅ Dato entregado. |
| **Botón LIMPIAR** | Botón de acción secundaria | No | Restablece los campos de filtro a su valor por defecto y recarga la grilla completa. | ✅ Dato entregado. |
| **Columna Tabla: Menú (⋮)** | Menú desplegable contextual | No | Despliega opciones según perfil. Para rol `Planificador`: muestra `Ver Log AC` y `Ver Log DC`. | ✅ Dato entregado. |
| **Columna Tabla: Cod. Seguimiento** | Texto (solo lectura) | No | Despliega el identificador alfanumérico de seguimiento asignado al candidato. | ✅ Dato entregado. |
| **Columna Tabla: Código Req. Alta** | Texto (solo lectura) | No | Código oficial del requerimiento de alta (ej. `REQ-ALTA-PLAN-YYYY&MM-ID`). | ✅ Dato entregado. |
| **Columna Tabla: Nombre de Estación** | Texto (solo lectura) | No | Nombre del nodo o estación celular planificada. | ✅ Dato entregado. |
| **Columna Tabla: Tipo de estación** | Texto / Etiqueta | No | Tipología de estación (ej. `EBC`, `HBTS`). | ✅ Dato entregado. |
| **Columna Tabla: Empresa responsable** | Texto (solo lectura) | No | Razón social de la Empresa Colaboradora asignada (Torrero o Contratista). | ✅ Dato entregado. |
| **Columna Tabla: Estado de req. alta** | Texto (solo lectura) | No | Macro-estado del requerimiento (ej. `Finalizado B&S`, `En inicio de implementación`). | ✅ Dato entregado. |
| **Columna Tabla: Fecha de Solicitud** | Texto plano (Fecha/Hora) | No | Fecha y hora del primer registro de energía AC (`dd/MM/yyyy hh:mm a`) o un guion `-` si no ha sido registrado. | ✅ Dato entregado. |
| **Columna Tabla: Estado AC** | Etiqueta de estado + Menú contextual (⋮) | **Sí** | Muestra la etiqueta de estado de Energía AC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`). Si el usuario tiene permiso `Validar AC` y el estado no es `Rechazado`, muestra el botón de menú contextual (`⋮`) con las opciones: `Ver detalle`, `Aprobar` (si está `Pendiente Validación`), `Observar` (si no está `Validado`) y `Truncar` (si no está `Validado`). | ✅ Dato entregado. |
| **Columna Tabla: Estado DC** | Etiqueta de estado + Menú contextual (⋮) | **Sí** | Muestra la etiqueta de estado de Energía DC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`). Si el usuario tiene permiso `Validar DC` y el estado no es `Rechazado`, muestra el botón de menú contextual (`⋮`) con las opciones: `Ver detalle`, `Aprobar` (si está `Pendiente Validación`), `Observar` (si no está `Validado`) y `Truncar` (si no está `Validado`). | ✅ Dato entregado. |
| **Diálogo modal: APROBAR - Cabecera** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`. | ✅ Dato entregado. |
| **Diálogo modal: APROBAR - Pregunta** | Microtexto de confirmación | No | Muestra el texto central: `¿Esta seguro que desea aprobar?`. | ✅ Dato entregado. |
| **Diálogo modal: APROBAR - Botón Aceptar** | Botón de acción principal | **Sí** | Ejecuta la petición de aprobación del frente evaluado (AC o DC). Muestra indicador de procesamiento y se deshabilita mientras procesa. | ✅ Dato entregado. |
| **Panel lateral: OBSERVAR - Cabecera** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas del candidato en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral: OBSERVAR - Observación** | Campo de texto multilínea | **Sí** | Campo obligatorio para registrar el motivo de no conformidad técnica o faltante documental. Valida que no esté vacío. | ✅ Dato entregado. |
| **Panel lateral: OBSERVAR - Botón Registrar** | Botón de acción principal | **Sí** | Envía la observación, conmuta el componente a `Devuelto` y reactiva la edición en la sub-pestaña `REGISTRO`. Muestra indicador de procesamiento durante la petición. | ✅ Dato entregado. |
| **Panel lateral: TRUNCAR - Cabecera** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas del candidato en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral: TRUNCAR - Fecha Trunco** | Selector interactivo de fecha (Calendario) | **Sí** | Selector mandatorio para ingresar la fecha en que se determina la inviabilidad técnica de energización. | ✅ Dato entregado. |
| **Panel lateral: TRUNCAR - Motivo de trunco** | Campo de texto multilínea | **Sí** | Campo mandatorio para detallar la justificación técnica del truncamiento. | ✅ Dato entregado. |
| **Panel lateral: TRUNCAR - Botón Truncar** | Botón de acción principal | **Sí** | Ejecuta el truncamiento del candidato, conmutando los frentes de energía y el requerimiento a `Trunco en B&S`. Muestra indicador de procesamiento durante la petición. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Cabecera** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas del candidato en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Observaciones** | Panel destacado de advertencia | Condicional | Se despliega si el componente estuvo en estado `Devuelto`. Muestra la lista de observaciones históricas registradas por Integratel. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Propiedad Suministro** | Texto (solo lectura) | No | Muestra la tipología de propiedad de la acometida (`Propio`, `Tercero`, etc.). | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Titularidad** | Texto (solo lectura) | Condicional | Muestra la razón social del titular si la propiedad es distinta de `Tercero`. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Empresa Eléctrica** | Texto (solo lectura) | No | Muestra la razón social de la concesionaria eléctrica distribuidora. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: N° Suministro** | Texto (solo lectura) | No | Muestra el número de suministro comercial otorgado por la concesionaria. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Tarifa** | Texto (solo lectura) | No | Muestra la tarifa eléctrica técnica asignada (ej. BT5B). | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Local** | Texto (solo lectura) | No | Identificación del local o instalación eléctrica. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Potencia Contratada** | Texto (solo lectura) | No | Potencia contratada en kW. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Tipo de Energía** | Texto (solo lectura) | No | Indica si el suministro es `Provisional` o `Definitiva`. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Potencia Entregada** | Texto (solo lectura) | Condicional | Muestra la potencia entregada si el tipo de energía es `Provisional`. | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Fecha Tentativa Cierre** | Texto plano (Fecha) | Condicional | Muestra la fecha estimada de cierre comercial si el tipo de energía es `Provisional` (`dd/MM/yyyy`). | ✅ Dato entregado. |
| **Panel lateral Detalle AC: Botón Descargar Reporte** | Botón de descarga de archivo | Condicional | Enlace interactivo con icono de descarga para obtener el archivo `Reporte de Energía` (.zip/.rar) cargado por la EECC. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Cabecera** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas del candidato en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Observaciones** | Panel destacado de advertencia | Condicional | Se despliega si el componente estuvo en estado `Devuelto`. Muestra las observaciones históricas de Integratel. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Marca y Modelo** | Texto (solo lectura) | No | Marca y modelo del sistema de fuerza rectificador. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Rectificadores** | Texto (solo lectura) | No | Cantidad de rectificadores instalados físicamente. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Capacidad Instalada / Máxima** | Texto (solo lectura) | No | Muestra la capacidad instalada y la capacidad máxima en kW. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Tipo Banco Baterías** | Texto (solo lectura) | No | Tipo de banco (`Ninguno`, `Litio`, `Plomo Ácido`). | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Bancos Instalados** | Texto (solo lectura) | No | Cantidad de bancos de baterías instalados. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Capacidad Total (Ah)** | Texto (solo lectura) | No | Capacidad total de almacenamiento en Amperios-hora. | ✅ Dato entregado. |
| **Panel lateral Detalle DC: Botón Descargar Reporte** | Botón de descarga de archivo | Condicional | Enlace interactivo con icono de descarga para obtener el archivo `Reporte DC` (.zip/.rar) cargado por la EECC. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - **Edición directa de datos técnicos:** El Especialista de Energía no modifica campos técnicos (potencias, marcas, suministros) en la consola de validación; si existe una inconsistencia, debe dictaminar `Observar` para que la EECC corrija en la sub-pestaña `REGISTRO` (`HU-SIT-055`).  
> - **Reversión de Aprobación (Rollback Administrativo):** No existe acción de desvalidar o revertir un componente una vez dictaminado como `Validado`. Cualquier subsanación posterior a la aprobación se canaliza formalmente mediante la utilidad transversal de `Rectificación Documentaria` (`HU-SIT-062`).  
> - **Gestión de Entrega de Obra (LPE):** La evaluación técnica civil y estructural del archivo LPE corresponde al Gestor de Obra en `HU-SIT-054`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-269`** | **Dictamen Resolutivo Tripartito en Validación Dual Independiente de Energía AC y DC** | En la sub-pestaña `VALIDACIÓN`, el Especialista dispone de tres acciones independientes por frente: **1) Aprobar (`Validado`):** Despliega diálogo modal de confirmación, conmuta el componente a `Validado` y dispara verificación de compuerta concurrente. **2) Observar (`Devuelto`):** Exige campo `Observación` obligatorio, conmuta a `Devuelto` y reactiva edición en `REGISTRO`. **3) Truncar (`Rechazado`):** Exige `Fecha Trunco` y `Motivo de trunco` obligatorios, conmuta ambos frentes a `Rechazado`, cancela en cascada LPE y transiciona el requerimiento a `Trunco en B&S`. | ✅ Confirmado por el Analista Funcional: El truncamiento mantiene el comportamiento exacto As-Is del sistema legacy (apertura directa del panel lateral sin diálogo de advertencia previa, y propagación en cascada sobre Entrega de Obra e inventario maestro). |
| **`RN-SIT-270`** | **Compuerta Concurrente Dual de Energía y Habilitación hacia Implementación** | Para que la etapa de Gestión de Energía se considere satisfecha, se requiere que **ambos** componentes (**Energía AC** y **Energía DC**) se encuentren en estado `Validado`. Si además la Etapa 6 `Gestión de Entrega de Obra` (LPE / `HU-SIT-054`) se encuentra en estado `Validado`, el candidato avanza automáticamente a la Etapa 8: `Gestión de Implementación` en macro-estado `En Proceso de Implementación`. Si Entrega de Obra aún no está validada, Energía queda validada a la espera de la resolución de LPE. | ✅ Confirmado por el Analista Funcional: Se confirma la regla estricta de validación dual concurrente (ambos frentes AC y DC obligatorios en `Validado`) para la línea base To-Be, manteniendo la capacidad de habilitar excepciones administrativas mediante lista autorizada / configuración para solicitudes especiales aprobadas por Integratel. |
| **`RN-SIT-271`** | **Consulta de Detalle Técnico en Modo Solo Lectura para Validación de Energía** | La acción `Ver detalle` en las columnas `Estado AC` y `Estado DC` despliega el panel lateral en modo de solo lectura con la cabecera contextual, observaciones históricas si fue devuelto, la totalidad de campos técnicos declarados y el botón de descarga del archivo sustentatorio (.zip/.rar) para su verificación previa al dictamen. | ✅ Validado. |
| **`RN-SIT-262`** | **Compuerta Concurrente AND hacia Implementación (Sincronización Obra y Energía)** | Regla transversal de sincronización concurrente entre la Etapa 6 (Entrega de Obra - LPE) y la Etapa 7 (Gestión de Energía - AC y DC). Ninguna de las dos etapas puede promover unilateralmente el candidato a Implementación; ambas deben estar validadas concurrentemente. | ✅ Validado. |
| **`RN-SIT-022`** | **Habilitación y Liquidación de Renta por Hito Operativo** | Ningún desembolso de renta ni activación operativa puede ejecutarse mientras la etapa de energía no haya sido debidamente certificada y el sitio alcance la Puesta en Servicio (`P.E.S.`). | ✅ Validado. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Auditoría por Etapa** | Todo cambio de estado de validación (`Validado`, `Devuelto`, `Rechazado`), fecha de atención, identidad de usuario y motivo de observación o trunco se persiste en la bitácora histórica y se expone en las consultas de `Ver Log AC` y `Ver Log DC`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito - Aprobación de Energía AC:** `MSG-SUC-056A`  
  *Texto oficial:* *"Se aprobó el AC con código: {seguimiento_codigo}"*  
  *(Notificación toast informativa al confirmar la aprobación del componente AC).*
- **Mensaje de Éxito - Aprobación de Energía DC:** `MSG-SUC-056B`  
  *Texto oficial:* *"Se aprobó el DC con código: {seguimiento_codigo}"*  
  *(Notificación toast informativa al confirmar la aprobación del componente DC).*
- **Mensaje de Éxito - Observación / Devolución de Energía AC:** `MSG-SUC-056C`  
  *Texto oficial:* *"Se devolvió el AC con código: {seguimiento_codigo}"*  
  *(Notificación toast informativa al registrar observación técnica en AC).*
- **Mensaje de Éxito - Observación / Devolución de Energía DC:** `MSG-SUC-056D`  
  *Texto oficial:* *"Se devolvió el DC con código: {seguimiento_codigo}"*  
  *(Notificación toast informativa al registrar observación técnica en DC).*
- **Mensaje de Éxito - Truncamiento de Energía:** `MSG-SUC-056E`  
  *Texto oficial:* *"Se trunco con código: {seguimiento_codigo}"*  
  *(Notificación toast informativa al registrar fecha y motivo de trunco).*
- **Mensaje de Éxito - Descarga de Reporte:** `MSG-SUC-056F`  
  *Texto oficial:* *"Se descargo el archivo."*  
  *(Notificación toast informativa al descargar el reporte comprimido .zip/.rar desde el panel lateral de detalle).*
- **Mensaje de Confirmación (Modal de Aprobación):** `MSG-CNF-056`  
  *Texto oficial:* *"¿Esta seguro que desea aprobar?"*  
  *(Desplegado en el diálogo modal interactivo con opciones `Aceptar` y `Cancelar`).*
- **Mensajes de Error y Bloqueo:**  
  - `MSG-ERR-056A`: *"La observación es obligatoria"* (Validación en línea en panel lateral de observación al dejar el campo vacío).  
  - `MSG-ERR-056B`: *"Porfavor ingrese el motivo de trunco"* (Validación en línea en panel lateral de truncamiento).  
  - `MSG-ERR-056C`: *"La fecha trunco es obligatoria. Agregue una fecha, por favor."* (Validación en línea de fecha de trunco).  
  - `MSG-ERR-056D`: *"Algo salió mal, por favor intente nuevamente."* (Notificación toast de alerta ante error de conectividad o falla en el procesamiento).  
- **Comportamiento de Espera Concurrente (Confirmado por el Funcional):**  
  - Se mantiene la experiencia As-Is del sistema legacy sin desplegar mensajes de advertencia emergentes (`MSG-WRN-056`) ni banners adicionales de espera concurrente: el componente aprobado exhibe su etiqueta de estado (`Validado`) y la fila permanece en la bandeja a la espera de la certificación de los componentes restantes.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal de Formulario para Aprobar Búsqueda y Saneamiento
* **Archivo local:** [`assets/modal_formulario_aprobar_busqueda_saneamiento.png`](assets/modal_formulario_aprobar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del diálogo modal interactivo de aprobación. Muestra en la parte superior el panel de cabecera contextual con 4 tarjetas informativas (`CODIGO SEGUIMIENTO: CSA-TOR-COLO-0824-0004`, `NOMBRE DE ESTACIÓN: BALAAM`, `ESTADO REQ. ALTA: Finalizado B&S`, `ETAPA ALTA ACTUAL: GESTION_ENERGIA`), seguido de la interrogante central `¿Esta seguro que desea aprobar?` y el botón de acción principal `Aceptar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma experiencia limpia y accesible de diálogo modal conforme al comportamiento del sistema legacy As-Is.

### Referencia Visual 02: Modal de Formulario para Observar Búsqueda y Saneamiento
* **Archivo local:** [`assets/modal_formulario_observar_busqueda_saneamiento.png`](assets/modal_formulario_observar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral de formulario para registrar observaciones técnicas. Muestra la cabecera contextual del candidato y el contenedor de formulario con el campo de texto multilínea `Observación *` con texto de ayuda `Escriba aqui la observacion`, finalizando con el botón de acción principal `Registrar`.
* **Comportamiento esperado en el nuevo sistema:** Replicar el componente con validación síncrona en cliente impidiendo el envío en blanco y emitiendo la notificación toast correspondiente.

### Referencia Visual 03: Modal de Formulario para Truncar Búsqueda y Saneamiento
* **Archivo local:** [`assets/modal_formulario_truncar_busqueda_saneamiento.png`](assets/modal_formulario_truncar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral de truncamiento definitivo. Muestra la cabecera informativa del sitio y la sección de campos obligatorios: selector interactivo de calendario `Fecha Trunco *` y campo de texto `Motivo de trunco *` con texto de ayuda `Escriba aqui el Motivo de trunco`, finalizando con el botón de acción `Truncar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener el comportamiento exacto As-Is del sistema legacy (apertura directa del panel lateral para capturar fecha y motivo de trunco, procesando el rechazo en cascada sin ventanas emergentes previas de confirmación).

### Referencia Visual 04: Formulario y Ficha Técnica de Energía AC
* **Archivo local:** [`assets/gestion_energia_formulario_ac_busqueda_saneamiento.png`](assets/gestion_energia_formulario_ac_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral de atención y detalle de Energía AC. Exhibe las propiedades de suministro eléctrico comercial, campos condicionales de energía provisional/definitiva, panel destacado de observaciones previas y control de carga/descarga del Reporte AC (.zip).
* **Comportamiento esperado en el nuevo sistema:** Preservar la consulta en modo solo lectura para el supervisor previo a la emisión de su dictamen.

### Referencia Visual 05: Formulario y Ficha Técnica de Energía DC
* **Archivo local:** [`assets/gestion_energia_formulario_dc_busqueda_saneamiento.png`](assets/gestion_energia_formulario_dc_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura del panel lateral de atención y detalle de Energía DC. Exhibe los datos técnicos de rectificadores, capacidades instaladas/máximas (kW), tipo y cantidad de bancos de baterías (Ah) y control de carga/descarga del Reporte DC (.zip).
* **Comportamiento esperado en el nuevo sistema:** Preservar la consulta en modo solo lectura para el supervisor previo a la emisión de su dictamen.

### Referencia Visual 06: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de diseño en Figma si el equipo UX/UI propone mejoras visuales en la distribución de la consola de validación dual.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `search-sanitation/energy`  
- **Jira / Ticket Origen:** `REQ-BYS-ENE-056 / JIRA-SIT-56`  
- **Ficha Maestra de Descomposición de Épica:** Épica Madre `HL-SIT-003` (Búsqueda y Saneamiento)  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/gestion_energia.md`](../../02_contexto/flujos/sites_inventory/gestion_energia.md) (`FLUJO-SIT-GES-ENE`)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-269`, `RN-SIT-270`, `RN-SIT-271`, `RN-SIT-262`, `RN-SIT-022`)  
- **Glosario de Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)  
- **Catálogo de Usuarios y Roles:** [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md)  
- **Historias de Usuario Precedentes y Concurrentes:**  
  - `HU-SIT-054` (Registro y Validación de Entrega Física de Obra - LPE)  
  - `HU-SIT-055` (Registro Independiente de Suministro de Energía AC y Energía DC)  
- **Historia de Usuario Subsecuente:**  
  - `HU-SIT-057` (Registro y Validación de Acta de Aceptación en Gestión de Implementación)  

