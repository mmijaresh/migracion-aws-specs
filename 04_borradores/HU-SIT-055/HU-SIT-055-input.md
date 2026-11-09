---
id: HU-SIT-055
title: Registro Independiente de Suministro de Energía AC (Definitiva/Provisional) y Energía DC (Rectificadores y Baterías)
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
  - RN-SIT-265
  - RN-SIT-266
  - RN-SIT-267
  - RN-SIT-268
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

- **Código / ID de Historia:** `HU-SIT-055`  
  *(✅ Dato Entregado — correspondiente a la Fase 7.1 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` e inserta en el ciclo de vida tras `HU-SIT-053` y en paralelo concurrente con `HU-SIT-054`).*
- **Título de la Historia:** Registro Independiente de Suministro de Energía AC (Definitiva/Provisional) y Energía DC (Rectificadores y Baterías)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ENE` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 7: `Gestión de Energía` $\rightarrow$ Sub-pestaña `REGISTRO` $\rightarrow$ Columnas `AC` y `DC` $\rightarrow$ Paneles laterales independientes de atención (Panel de Registro de Energía AC y Panel de Registro de Energía DC)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Para Registro y Edición: Empresa Colaboradora (`Torrero` o `Contratista`) con permisos de `Registrar AC`, `Editar AC`, `Registrar DC` y `Editar DC`.  
  - Para Auditoría y Consulta: Rol `Planificador` con permisos para visualización del log histórico de acciones (`Ver Log AC` y `Ver Log DC`).  
  *(✅ Roles y permisos verificados en el catálogo de roles y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):**  
  1. Como **Empresa Colaboradora**: Acceder a la bandeja de `Gestión de Energía` en la sub-pestaña `REGISTRO`, filtrar y localizar el candidato asignado en macro-estado `Finalizado B&S` (o `En inicio de implementación`), e ingresar de manera desacoplada e independiente a los dos frentes de energización del sitio (`RN-SIT-265`):  
     - **Atender / Editar Energía AC:** Desplegar el panel lateral de Registro de Energía AC. Si el expediente fue previamente devuelto por Integratel, consultar el panel destacado de observaciones con los motivos de devolución. Completar la ficha técnica de suministro eléctrico comercial: seleccionar la `Propiedad de Suministro` (si es `Tercero`, seleccionar la clasificación jurídica y capturar los datos de contacto de los titulares; si no es tercero, seleccionar la `Titularidad` dependiente), empresa concesionaria distribuidora de electricidad, número de suministro, tarifa técnica de energía, identificación del local, potencia contratada, y seleccionar el `Tipo Energia AC`: si se marca **`Provisional`**, ingresar obligatoriamente la potencia entregada y la fecha tentativa de cierre comercial; si se marca **`Definitiva`**, omitir y desestimar dichos campos condicionales. Ingresar observaciones libres en `Comentario Energía`, adjuntar obligatoriamente el expediente sustentatorio `Reporte AC * (zip)` (.zip o .rar, máx. 20 MB) y guardar para transicionar el componente AC a estado **`Pendiente Validación`** y conmutar el macro-estado del requerimiento a **`En inicio de implementación`** (`RN-SIT-266`, `RN-SIT-268`).  
     - **Atender / Editar Energía DC:** Desplegar el panel lateral de Registro de Energía DC. Si el expediente fue previamente devuelto, consultar el panel destacado de observaciones. Completar la ficha técnica de los sistemas de fuerza continua y respaldo de energía: marca del rectificador, modelo, cantidad de rectificadores instalados, capacidad instalada en kW, capacidad máxima en kW, seleccionar el `Tipo Banco de Baterías` (`Ninguno`, `Litio`, `Plomo Ácido`), cantidad de bancos instalados y capacidad total en Amperios-hora (Ah). Adjuntar obligatoriamente el expediente sustentatorio `Reporte DC * (zip)` (.zip o .rar, máx. 20 MB) y guardar para transicionar el componente DC a estado **`Pendiente Validación`** y conmutar el macro-estado del requerimiento a **`En inicio de implementación`** (`RN-SIT-267`, `RN-SIT-268`).  
  2. Como **Planificador**: Desplegar el menú contextual de fila (`⋮`) y ejecutar las opciones `Ver Log AC` o `Ver Log DC` para auditar la traza cronológica de cambios de estado, fechas de atención y observaciones históricas registradas en cada frente (`RN-GLO-002`).  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Parametrizar con exactitud técnica y respaldo documental las capacidades de alimentación eléctrica comercial (AC) y respaldo de emergencia ininterrumpida (DC) instaladas en la estación celular, asegurando que las cuadrillas de telecomunicaciones cuenten con energía operativa certificada antes del encendido de equipos activos, previniendo penalidades de concesionarias eléctricas y garantizando la confiabilidad del servicio ante cortes de energía comercial.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 7.1: Registro Independiente de Suministro de Energía AC y Energía DC** del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_energia.md`](../../02_contexto/flujos/sites_inventory/gestion_energia.md) (`FLUJO-SIT-GES-ENE`):  
  1. **Handoff y Precondición Operativa:**  
     - El candidato de sitio completó satisfactoriamente la Etapa 5 de Gestión Administrativa en `HU-SIT-053`, donde el Asesor Legal de Integratel certificó los contratos y acuerdos de renta.  
     - Dicha aprobación promovió el requerimiento al macro-estado **`Finalizado B&S`** e instanció en paralelo y de forma desacoplada dos frentes de trabajo concurrentes:  
       a) **Gestión de Entrega de Obra (Etapa 6 / `HU-SIT-054`):** Certificación civil y física de la torre (Archivo LPE).  
       b) **Gestión de Energía (Etapa 7 / `HU-SIT-055`):** Parametrización y documentación técnica de suministro AC y rectificadores/baterías DC.  
  2. **Interacción en Sub-pestaña "REGISTRO" (Empresa Colaboradora):**  
     - La EECC asignada accede a la pestaña superior `GESTIÓN DE ENERGÍA` $\rightarrow$ sub-pestaña `REGISTRO` (pestaña activa en la barra superior).  
     - Dispone de filtros superiores por `Codigo Seguimiento`, `Nombre Estación`, `Estado AC` y `Estado DC`.  
     - En la grilla de resultados, cada candidato presenta dos columnas de atención independientes: **`AC`** y **`DC`**.  
     - Cada columna muestra una etiqueta de estado que refleja la situación del componente:  
       - `Por atender EECC` (aún no se han registrado datos).  
       - `Pendiente Validación` (enviado a Integratel para revisión).  
       - `Devuelto` (observado por Integratel, con edición reactivada).  
       - `Validado` (aprobado técnicamente).  
       - `Rechazado` (truncado o desestimado).  
     - Junto a la etiqueta de estado, se despliega el botón de acción:  
       - `Atender AC` o `Atender DC`: Si el componente no ha sido registrado.  
       - `Editar`: Si el componente fue devuelto con observaciones por Integratel.  
       - `Visualizar detalle`: Si el componente ya está validado o cerrado en modo de solo lectura.  
  3. **Panel Lateral de Energía AC:**  
     - Al pulsar `Atender AC` o `Editar`, se despliega el panel lateral.  
     - En la cabecera se resume la información del sitio: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA` y `ETAPA ALTA ACTUAL`.  
     - Si el componente se encuentra en estado `Devuelto`, se despliega en la parte superior el panel destacado de observaciones con el historial de no conformidades formuladas por Integratel.  
     - La sección `DATOS` contiene los campos de suministro:  
       - `Propiedad de Suministro`: Selector (`Propio`, `Torrero`, `OIMR`, `Tercero`, `Contratista`). Si es `Tercero`, despliega el selector `Clasificación Tercero` (`Persona Natural`, `Persona Jurídica`) y permite agregar dinámicamente $N$ contactos con Nombre, Apellido y Teléfono. Si es distinto de `Tercero`, despliega el selector dependiente `Titularidad`.  
       - `Empresa Suministro Electrico`: Selector de la empresa concesionaria (ENOSA, LUZ DEL SUR, ENEL, ELECTROCENTRO, etc.).  
       - `N° de Suministro`, `Tarifa` (ej. BT5B), `Local`, `Potencia Contratada`.  
       - `Tipo Energia AC`: Selector con dos opciones: `Provisional` o `Definitiva`.  
         * Si es `Provisional`: Se vuelven mandatorios los campos `Potencia Entregada AC *` y `Fecha tentativa de cierre AC *`.  
         * Si es `Definitiva`: Dichos campos condicionales quedan ocultos y se persisten automáticamente como nulos.  
       - `Reporte AC * (zip)`: Control de carga de archivo obligatorio en creación (formatos admitidos: `.zip`, `.rar`; tamaño máximo: **20 MB**). Permite descargar el archivo existente si se encuentra en edición.  
       - `Comentario Energía`: Observaciones técnicas libres.  
     - Al pulsar `Guardar`, el sistema persiste la información, conmuta el componente AC a **`Pendiente Validación`** y transiciona el macro-estado del requerimiento a **`En inicio de implementación`** (`RN-SIT-268`).  
  4. **Panel Lateral de Energía DC:**  
     - Al pulsar `Atender DC` o `Editar`, se despliega el panel lateral de fuerza continua.  
     - Muestra la cabecera contextual y el panel destacado de observaciones si fue devuelto.  
     - En la sección `DATOS`:  
       - `Marca` y `Modelo` del sistema de fuerza rectificador.  
       - `Rectificadores Instalados` (cantidad física operativa).  
       - `Capacidad instalada (kW)` y `Capacidad máxima (kW)` del sistema.  
       - `Tipo Banco de Baterías`: Selector desplegable con opciones (`Ninguno`, `Litio`, `Plomo Ácido`).  
       - `Bancos instalados` (cantidad) y `Capacidad total banco de baterías (Ah)`.  
       - `Reporte DC * (zip)`: Control de carga de archivo obligatorio en creación (formatos admitidos: `.zip`, `.rar`; tamaño máximo: **20 MB**).  
     - Al pulsar `Guardar`, persiste los datos, conmuta el componente DC a **`Pendiente Validación`** y asegura el macro-estado **`En inicio de implementación`** (`RN-SIT-268`).  
  5. **Política de Reversión y Ausencia de Rollback (Preservación As-Is):**  
     - En Gestión de Energía se mantiene el comportamiento del sistema legacy As-Is donde **no existe rollback administrativo** tras la validación de un expediente.  
     - Cualquier reemplazo o rectificación documental posterior a la aprobación se procesa exclusivamente a través de la funcionalidad transversal de **Rectificación Documentaria (`HU-SIT-062`)**.  

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-053` (Validación Legal de Saneamiento y Contratos), donde el Gestor Legal aprobó el expediente de saneamiento, promovió el candidato a `Finalizado B&S` e instanció en paralelo la Etapa 7 de Gestión de Energía.  
- **Paso posterior en la operación (✅ Entregado):**  
  - **Paso Posterior Inmediato:** `HU-SIT-056` (Validación Dual Independiente de Energía AC y DC y Compuerta Concurrente hacia Implementación), donde el Especialista de Energía de Integratel evalúa y dictamina cada frente técnico.  
  - **Paso Posterior Concurrente:** Una vez que tanto Energía AC y DC como Entrega de Obra (LPE / `HU-SIT-054`) alcanzan el estado `Validado`, el candidato es promovido a la Etapa 8: `HU-SIT-057` (Registro y Validación de Acta de Aceptación en Gestión de Implementación).  
  - **Camino de Retorno (Devuelto):** Si el Gestor de Energía observa alguno de los dos frentes, dicho componente retorna a la sub-pestaña `REGISTRO` para su subsanación por la EECC.  

- **Premisa de Estado Operativo:**  
  El requerimiento de alta debe encontrarse en macro-estado `Finalizado B&S` o `En inicio de implementación`, con la etapa activa en `Gestión de Energía`. En el inventario maestro de Códigos Únicos, la estación mantiene la situación de `Estado Global: INACTIVO` y `Operatividad Global: INOPERATIVO` conforme a `RN-SIT-002` y `RN-SIT-020`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Sub-pestaña REGISTRO** | Tab / Pestaña interactiva | **Sí** | Permite acceder a la consola de atención y registro de expedientes AC y DC para la EECC. | ✅ Dato entregado. |
| **Sub-pestaña VALIDACIÓN** | Tab / Pestaña interactiva | **Sí** | Permite acceder a la consola de evaluación técnica de energía para Integratel (gobernada en `HU-SIT-056`). | ✅ Dato entregado. |
| **Filtro: Codigo Seguimiento** | Campo de texto | No | Filtra por coincidencia parcial o exacta del código de seguimiento (ej. `CSA-TOR-COLO-...`). | ✅ Dato entregado. |
| **Filtro: Nombre Estación** | Campo de texto | No | Filtra por el nombre planificado de la estación (ej. `BALAAM`, `LIMA_BRISA`). | ✅ Dato entregado. |
| **Filtro: Estado AC** | Lista desplegable (Selector) | No | Filtra candidatos por estado de validación de Energía AC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`). | ✅ Dato entregado. |
| **Filtro: Estado DC** | Lista desplegable (Selector) | No | Filtra candidatos por estado de validación de Energía DC (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción principal | **Sí** | Ejecuta la consulta reactiva con los filtros digitados y reinicia la grilla a la página 1. | ✅ Dato entregado. |
| **Columna Tabla: Menú (⋮)** | Menú desplegable contextual | No | Despliega opciones según perfil. Para rol `Planificador`: muestra `Ver Log AC` y `Ver Log DC`. | ✅ Dato entregado. |
| **Columna Tabla: Cod. Seguimiento** | Texto (solo lectura) | No | Despliega el identificador alfanumérico de seguimiento asignado al candidato. | ✅ Dato entregado. |
| **Columna Tabla: Código Req. Alta** | Texto (solo lectura) | No | Código oficial de requerimiento de alta (ej. `REQ-ALTA-PLAN-YYYY&MM-ID`). | ✅ Dato entregado. |
| **Columna Tabla: Nombre de Estación** | Texto (solo lectura) | No | Nombre del nodo o estación planificada. | ✅ Dato entregado. |
| **Columna Tabla: Tipo de estación** | Texto / Etiqueta | No | Muestra la tipología de estación (ej. `EBC`, `HBTS`). | ✅ Dato entregado. |
| **Columna Tabla: Empresa responsable** | Texto (solo lectura) | No | Razón social de la Empresa Colaboradora asignada (Torrero o Contratista). | ✅ Dato entregado. |
| **Columna Tabla: Estado de req. alta** | Texto (solo lectura) | No | Macro-estado del requerimiento (ej. `Finalizado B&S`, `En inicio de implementación`). | ✅ Dato entregado. |
| **Columna Tabla: Fecha de Solicitud** | Texto plano (Fecha/Hora) | No | Muestra fecha y hora del primer registro de energía AC (`dd/MM/yyyy hh:mm a`) o un guion `-` si aún no ha sido registrado. | ✅ Dato entregado. |
| **Columna Tabla: AC** | Etiqueta de estado + Botón de acción | **Sí** | Muestra la etiqueta de estado de Energía AC junto con el botón de acción: `Atender AC` (si no hay registro), `Editar` (si está `Devuelto`), o `Visualizar detalle` (si está validado/cerrado). | ✅ Dato entregado. |
| **Columna Tabla: DC** | Etiqueta de estado + Botón de acción | **Sí** | Muestra la etiqueta de estado de Energía DC junto con el botón de acción: `Atender DC` (si no hay registro), `Editar` (si está `Devuelto`), o `Visualizar detalle` (si está validado/cerrado). | ✅ Dato entregado. |
| **Panel lateral AC: Cabecera Informativa** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`. | ✅ Dato entregado. |
| **Panel lateral AC: Panel OBSERVACIONES** | Panel destacado de advertencia | Condicional | Se despliega únicamente si el componente está en estado `Devuelto`. Muestra el texto de observaciones formuladas por Integratel. | ✅ Dato entregado. |
| **Panel lateral AC: Propiedad de Suministro** | Lista desplegable (Selector) | No | Permite seleccionar el tipo de propiedad de la acometida eléctrica desde el catálogo oficial: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Contratista`. Al seleccionar `Tercero`, habilita Clasificación Tercero y contactos; para las demás opciones, habilita el selector de Titularidad dependiente. | ✅ Dato entregado. |
| **Panel lateral AC: Titularidad** | Selector dependiente | Condicional | Se habilita si Propiedad de Suministro es distinto de `Tercero`. Carga las razones sociales asociadas al tipo seleccionado desde el catálogo de entidades. | ✅ Dato entregado. |
| **Panel lateral AC: Clasificación Tercero** | Lista desplegable (Selector) | Condicional | Se habilita únicamente si Propiedad de Suministro es `Tercero`. Opciones del catálogo de personas y entidades: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. | ✅ Dato entregado. |
| **Panel lateral AC: Contactos de Tercero** | Grilla interactiva editable | Condicional | Para `Persona Natural`, permite agregar dinámicamente contactos mediante botón de adición con campos: `Nombre`, `Apellido`, `Teléfono`, y botón de eliminación. | ✅ Dato entregado. |
| **Panel lateral AC: Empresa Suministro Electrico** | Selector desplegable con búsqueda | No | Permite seleccionar la empresa concesionaria distribuidora (ej. `ENOSA`, `LUZ DEL SUR`, `ENEL`, etc.). | ✅ Dato entregado. |
| **Panel lateral AC: N° de Suministro** | Campo de texto | No | Número identificador de la cuenta o medidor asignado por la concesionaria. Se mantiene como alfanumérico libre tal cual el sistema legacy, sin restricciones de longitud o formato numérico estricto. | ✅ Dato entregado y confirmado por el analista funcional. |
| **Panel lateral AC: Tarifa** | Selector desplegable con búsqueda | No | Tarifa de suministro eléctrico contratada del catálogo tarifario comercial (`BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A`). | ✅ Dato entregado. |
| **Panel lateral AC: Local** | Campo de texto | No | Identificación o código de local de la subestación / acometida. | ✅ Dato entregado. |
| **Panel lateral AC: Potencia Contratada** | Campo de texto | No | Potencia contratada en kW acordada con la concesionaria eléctrica. | ✅ Dato entregado. |
| **Panel lateral AC: Tipo Energia AC** | Lista desplegable (Selector) | No | Opciones: `Definitiva` o `Provisional`. Controla la visibilidad y obligatoriedad de campos condicionales. | ✅ Dato entregado. |
| **Panel lateral AC: Potencia Entregada AC \*** | Campo de texto | Condicional | **Obligatorio** si Tipo Energia AC = `Provisional`. Potencia efectiva suministrada durante la fase temporal. | ✅ Dato entregado. |
| **Panel lateral AC: Fecha tentativa de cierre AC \*** | Selector interactivo de fecha (Calendario) | Condicional | **Obligatorio** si Tipo Energia AC = `Provisional`. Fecha máxima estimada para la conversión a suministro definitivo. | ✅ Dato entregado. |
| **Panel lateral AC: Botón Descargar Reporte Existente** | Botón de descarga de archivo | Condicional | Visible si ya existe un archivo cargado previamente en el servidor. Permite descargar el archivo almacenado. | ✅ Dato entregado. |
| **Panel lateral AC: Control de carga de Reporte AC \* (zip)** | Control de carga de archivo (Uploader) | **Sí** (en creación) | Carga obligatoria del expediente sustentatorio (.zip o .rar, máx. **20 MB**). Texto de ayuda: *"Reporte AC / Contrato Suministro / Acta de Instalación Concesionaria"*. En edición es opcional para reemplazo. | ✅ Dato entregado. |
| **Panel lateral AC: Comentario Energía** | Campo de texto multilínea | No | Observaciones técnicas libres de la EECC respecto a la instalación de energía comercial. | ✅ Dato entregado. |
| **Panel lateral AC: Botón GUARDAR** | Botón de acción principal | **Sí** | Valida formulario, persiste datos, conmuta componente a `Pendiente Validación`, promueve macro-estado a `En inicio de implementación` y cierra el panel lateral. | ✅ Dato entregado. |
| **Panel lateral DC: Cabecera Informativa** | Panel informativo (4 tarjetas) | No | Presenta 4 tarjetas informativas: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`. | ✅ Dato entregado. |
| **Panel lateral DC: Panel OBSERVACIONES** | Panel destacado de advertencia | Condicional | Se despliega únicamente si el componente está en estado `Devuelto`. Muestra el texto de observaciones formuladas por Integratel. | ✅ Dato entregado. |
| **Panel lateral DC: Marca** | Campo de texto | No | Marca del bastidor o sistema rectificador de corriente continua instalado (ej. Emerson, Eltek, Huawei). | ✅ Dato entregado. |
| **Panel lateral DC: Modelo** | Campo de texto | No | Modelo comercial del rectificador de corriente continua. | ✅ Dato entregado. |
| **Panel lateral DC: Rectificadores Instalados** | Campo numérico | No | Cantidad de módulos rectificadores instalados físicamente en el bastidor (se mantiene como captura alfanumérica/numérica libre conforme al legacy). | ✅ Dato entregado. |
| **Panel lateral DC: Capacidad instalada (kW)** | Campo numérico | No | Capacidad de potencia continua actualmente instalada expresada en kilovatios (kW). | ✅ Dato entregado. |
| **Panel lateral DC: Capacidad máxima (kW)** | Campo numérico | No | Capacidad máxima de potencia continua admitida por el bastidor expresada en kilovatios (kW). | ✅ Dato entregado. |
| **Panel lateral DC: Tipo Banco de Baterías** | Lista desplegable (Selector) | No | Tipo de tecnología de respaldo acumulador: `Ninguno`, `Litio`, `Plomo Ácido`. | ✅ Dato entregado. |
| **Panel lateral DC: Bancos instalados** | Campo numérico | No | Cantidad de bancos de baterías instalados en el sitio. Se mantiene tal cual el legacy, sin bloqueos rígidos restrictivos en caso de seleccionar Ninguno. | ✅ Dato entregado y confirmado por el analista funcional. |
| **Panel lateral DC: Capacidad total banco de baterías (Ah)** | Campo numérico | No | Capacidad total acumulada de respaldo de baterías expresada en Amperios-hora (Ah). | ✅ Dato entregado. |
| **Panel lateral DC: Botón Descargar Reporte Existente** | Botón de descarga de archivo | Condicional | Visible si ya existe un archivo cargado previamente en el servidor. Permite descargar el archivo almacenado. | ✅ Dato entregado. |
| **Panel lateral DC: Control de carga de Reporte DC \* (zip)** | Control de carga de archivo (Uploader) | **Sí** (en creación) | Carga obligatoria del expediente sustentatorio (.zip o .rar, máx. **20 MB**). Texto de ayuda: *"Reporte DC / Contrato Suministro / Acta de Instalación Concesionaria"*. En edición es opcional para reemplazo. | ✅ Dato entregado. |
| **Panel lateral DC: Botón GUARDAR** | Botón de acción principal | **Sí** | Valida formulario, persiste datos, conmuta componente a `Pendiente Validación`, promueve macro-estado a `En inicio de implementación` y cierra el panel lateral. | ✅ Dato entregado. |
| **Diálogo modal: Ver Historial AC / Ver Historial DC** | Ventana modal / Diálogo | No | Abre ventana modal de historial que consulta el servicio de auditoría de energía, listando los eventos de trazabilidad y fechas. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> 1. La evaluación resolutiva de los expedientes por el Especialista de Energía de Integratel en la sub-pestaña `VALIDACIÓN` (Aprobar, Observar, Truncar) y la resolución de la compuerta concurrente AND hacia la Etapa 8 (`Gestión de Implementación`) corresponden exclusivamente a **`HU-SIT-056`**.  
> 2. El registro y validación de la Licencia/Acta de Entrega Física de Obra civil y montaje de torre (`LPE *`) corresponden a **`HU-SIT-054`**.  
> 3. La rectificación, actualización o sustitución de documentos sustentatorios una vez aprobados formalmente corresponde al módulo transversal de **Rectificación Documentaria (`HU-SIT-062`)**.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Máquina de Estados y Fases E2E de B&S** | El candidato debe encontrarse formalmente en la Etapa 7 (`Gestión de Energía`), habiendo completado previamente la Etapa 5 de Gestión Administrativa en `HU-SIT-053`. | ✅ Validado. |
| **`RN-SIT-022`** | **Doble Frente Concurrente entre Obra y Energía** | Gestión de Energía opera en paralelo e independiente de Gestión de Entrega de Obra (LPE), compartiendo el macro-estado `Finalizado B&S` hasta que se registre la información de energización. | ✅ Validado. |
| **`RN-SIT-265`** | **Registro Independiente y Desacoplado de Suministro AC y Respaldo DC** | La EECC puede registrar AC y DC en cualquier orden temporal. Cada frente gestiona su propio estado de validación (`Por atender EECC`, `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`). | ✅ Validado. |
| **`RN-SIT-266`** | **Parámetros de Suministro Eléctrico AC según Propiedad y Tipo de Energía** | Si la propiedad es `Tercero`, se exige clasificación de tercero y datos de contacto; si el tipo de energía es `Provisional`, son mandatorios `Potencia Entregada AC *` y `Fecha tentativa de cierre AC *` (la fecha tentativa se mantiene como referencia operativa sin bloqueos de prórroga automática, conforme al legacy); si es `Definitiva`, dichos campos quedan ocultos y nulos. El archivo `Reporte AC *` es obligatorio en creación (.zip/.rar, máx. 20 MB). | ✅ Validado y confirmado por el analista funcional. |
| **`RN-SIT-267`** | **Parámetros Técnicos de Energía DC, Rectificadores y Bancos de Baterías** | Captura de ficha técnica de rectificadores y baterías. Se preserva el comportamiento del legacy sin condicionar ni bloquear rígidamente la capacidad cuando se selecciona Tipo Banco = Ninguno. El archivo `Reporte DC *` es obligatorio en creación (.zip/.rar, máx. 20 MB). | ✅ Validado y confirmado por el analista funcional. |
| **`RN-SIT-268`** | **Transición Reactiva del Macro-Estado a "En inicio de implementación"** | Al guardarse exitosamente cualquiera de los dos formularios (AC o DC), el componente registrado pasa a `Pendiente Validación` y el macro-estado del requerimiento avanza automáticamente a `En inicio de implementación`. | ✅ Validado. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Acciones** | Cada guardado, observación previa o cambio de estado queda registrado en la bitácora de auditoría histórica consultable vía `Ver Log AC` y `Ver Log DC`. | ✅ Validado. |
| **`RN-GLO-004`** | **Validación de Formatos y Carga Segura de Archivos** | Los archivos adjuntos de reporte deben someterse a validación estricta de extensiones permitidas (`.zip`, `.rar`) y tamaño máximo no mayor a 20 MB (20,971,520 bytes). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SIT-SUC-018`  
  *Texto oficial:* *"Los datos se han guardado correctamente."*  
  *(Notificación Toast de confirmación tras el registro o actualización satisfactoria del formulario de Energía AC o Energía DC).*
- **Mensaje de Éxito en Descarga:** `MSG-SIT-SUC-019`  
  *Texto oficial:* *"Se descargo el archivo."*  
  *(Notificación Toast al descargar el archivo de reporte AC o DC preexistente).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-142`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Notificación Toast ante fallas de comunicación, demoras o errores no controlados en el servidor).*
  - `MSG-SIT-ERR-143`: *"Porfavor cargue/suba su archivo"*  
    *(Validación en interfaz al intentar presionar GUARDAR en modo creación sin adjuntar el archivo de Reporte AC o Reporte DC).*
  - `MSG-SIT-ERR-144`: *"Formato no soportado"*  
    *(Error al intentar adjuntar un archivo con extensión distinta de `.zip` o `.rar`).*
  - `MSG-SIT-ERR-145`: *"El tamaño del archivo es superior al permitido."*  
    *(Error al adjuntar un archivo con peso mayor a 20 MB).*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-146`: *"La potencia entregada y la fecha tentativa de cierre son obligatorias cuando el Tipo de Energía es Provisional."* (Recomendado para validación semántica anticipada en el cliente).
  - `MSG-SIT-INF-024`: *"Cargando datos de energía..."* (Recomendado para indicador de procesamiento durante la apertura del panel lateral).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Gestión de Energía — Sub-pestaña REGISTRO
* **Archivo local:** [`assets/gestion_energia_registro_listado_busqueda_saneamiento.png`](assets/gestion_energia_registro_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la bandeja operativa de `GESTIÓN DE ENERGÍA` en la sub-pestaña `REGISTRO`. Muestra la barra de filtros superiores (`Codigo Seguimiento`, `Nombre Estación`, `Estado AC`, `Estado DC`, botón `FILTRAR`), la leyenda de etiquetas de estado (`PENDIENTE VALIDACIÓN`, `VALIDADO`, `DEVUELTO`, `RECHAZADO`, `POR ATENDER EECC`), y la grilla de datos con columnas para Menú, Cod. Seguimiento, Código Req. Alta, Nombre de Estación, Tipo de estación, Empresa responsable, Estado de req. alta (ej. `Finalizado B&S`, `En inicio de implementación`), Fecha de Solicitud, y las columnas independientes de acción **`AC`** y **`DC`** con sus respectivas etiquetas de estado y botones de atención/edición.
* **Comportamiento esperado en el nuevo sistema:** Replicar la arquitectura de grilla responsiva, optimizando el renderizado de estados independientes para AC y DC con diseño limpio y accesible.

### Referencia Visual 02: Formulario Lateral Drawer — Registro de Energía AC
* **Archivo local:** [`assets/gestion_energia_formulario_ac_busqueda_saneamiento.png`](assets/gestion_energia_formulario_ac_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Panel lateral desplegado al presionar `Atender AC` o `Editar`. En la parte superior muestra el resumen informativo del sitio (`CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`). En la sección `DATOS`, presenta los controles de formulario: `Propiedad de Suministro` (ej. *Propio*), `Titularidad` (*INTEGRATEL PERU S.A.A.*), `Empresa Suministro Electrico` (*ELECTRONOROESTE S. A. – ENOSA*), `N° de Suministro`, `Tarifa` (*BT5B*), `Local`, `Potencia Contratada`, `Tipo Energia AC` (*Definitiva* vs. *Provisional*), control de carga `Reporte AC * (zip)` con texto de ayuda, `Comentario Energía`, y los botones de acción inferior (`GUARDAR` y cancelar/cerrar).
* **Comportamiento esperado en el nuevo sistema:** Implementar panel lateral modular con validación síncrona en cliente y reactividad dinámica según el tipo de energía y titularidad.

### Referencia Visual 03: Formulario Lateral Drawer — Registro de Energía DC
* **Archivo local:** [`assets/gestion_energia_formulario_dc_busqueda_saneamiento.png`](assets/gestion_energia_formulario_dc_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Panel lateral desplegado al presionar `Atender DC` o `Editar`. Muestra la cabecera contextual con los datos de seguimiento del sitio y la sección `DATOS` con los campos técnicos de corriente continua: `Marca`, `Modelo`, `Rectificadores Instalados`, `Capacidad instalada (kW)`, `Capacidad máxima (kW)`, selector de `Tipo Banco de Baterías` (*Ninguno, Litio, Plomo Ácido*), `Bancos instalados`, `Capacidad total banco de baterías (Ah)`, control de carga de archivo `Reporte (zip)` para el expediente técnico de fuerza y el botón de acción principal `GUARDAR`.
* **Comportamiento esperado en el nuevo sistema:** Conservar la disposición de campos técnicos y la validación de archivo comprimido, asegurando retroalimentación de carga con indicador de procesamiento para archivos de hasta 20 MB.

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si el equipo de UX/UI genera rediseños o variantes visuales en Figma.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `search-sanitation/energy`  
- **Jira / Ticket Origen:** `EPICA-HL-SIT-003 / HU-SIT-055`  
- **Flujo Oficial de Proceso:** [`02_contexto/flujos/sites_inventory/gestion_energia.md`](../../02_contexto/flujos/sites_inventory/gestion_energia.md) (`FLUJO-SIT-GES-ENE`)  
- **Macro-flujo E2E de Búsqueda y Saneamiento:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-022`, `RN-SIT-265`, `RN-SIT-266`, `RN-SIT-267`, `RN-SIT-268`)  
- **Catálogo Oficial de Términos y Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)  
- **Matriz Operacional de Procesos:** [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv) (`HL-140` / B&S Fase 7)  
- **Ficha Maestra de Descomposición de Épica:** `HL-SIT-003` (Búsqueda y Saneamiento de Sitios)
