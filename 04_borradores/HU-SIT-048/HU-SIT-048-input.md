---
id: HU-SIT-048
title: "Validación de Gestión de Búsqueda, Generación Automática de Código Único y Registro de Celdas/Sectores Físicos"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-047
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-235
  - RN-SIT-236
  - RN-SIT-237
  - RN-SIT-238
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
  - RN-GLO-004
  - RN-GLO-005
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

- **Código / ID de Historia:** `HU-SIT-048`  
  *(✅ Dato Entregado — perteneciente a la Épica Madre `HL-SIT-003`: Módulo de Búsqueda y Saneamiento B&S End-to-End, catalogada en el proceso macro `HL-140`).*
- **Título de la Historia:** Validación de Gestión de Búsqueda, Generación Automática de Código Único y Registro de Celdas/Sectores Físicos  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-BYS` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 3: `Gestión de Búsqueda` $\rightarrow$ Sub-pestaña `VALIDACIÓN` $\rightarrow$ Menú Contextual de Acciones de Validación (`⋮`)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Especialista de Radiofrecuencia (RF) / Validador Integratel (`Validador RF`, `Administrador`) y Técnico de Empresa Colaboradora (`Torrero`, `Contratista`)  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Consultar en la sub-pestaña de Validación de Gestión de Búsqueda los requerimientos técnicos presentados por las empresas colaboradoras, inspeccionar la vista de detalle con los datos de ubicación, georreferenciación, torre y descarga del expediente técnico (`FVT/TSS`), someter la propuesta a evaluación técnica emitiendo una decisión formal entre **Aprobar (`Validado`)**, **Observar (`Devuelto`)** registrando el motivo técnico en bitácora para subsanación, o **Rechazar (`Trunco en B&S`)** capturando motivo y fecha de trunco; y al aprobarse la propuesta por primera vez, asegurar que el sistema genere automáticamente el **Código Único** en el inventario general (en estado Inactivo e Inoperativo) y habilitar la grilla de **Registro de Celdas y Sectores Físicos** (Azimuth, Altura de Antena, Tilt Mecánico, Tilt Eléctrico y Comentarios por cada Tecnología-Frecuencia con límite de 3 sectores), promoviendo finalmente el candidato a *Gestión de Proyecto* (si es Flujo Torrero) o a *Gestión Administrativa* (si es Flujo Contratista)  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Garantizar un riguroso control de calidad y viabilidad técnica de ingeniería sobre los nuevos emplazamientos celulares propuestos en campo, formalizar el nacimiento oficial e inequívoco del Código Único en el inventario general de infraestructura celular preservando todos los atributos de localización y estructura, modelar con fidelidad los sectores radiantes físicos que soportarán la cobertura móvil, y canalizar de forma automatizada el expediente hacia la fase de ingeniería de diseño o saneamiento legal según el tipo de contratación pactado  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 3.2: Validación de Gestión de Búsqueda, Nacimiento del Código Único y Registro de Celdas Físicas** dentro del ciclo de vida integral de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**. Constituye el hito técnico y de gobernanza más crítico de la prospección, pues certifica la idoneidad del sitio propuesto por la contrata y dispara la creación de la entidad física maestra en el inventario:
  1. **Acceso a la Sub-pestaña "VALIDACIÓN" y Filtros Operativos:**
     - El Especialista RF o Validador de Integratel accede a la pantalla de `GESTIÓN DE BÚSQUEDA` y selecciona la sub-pestaña **`VALIDACIÓN`** (destacada en color morado).
     - La bandeja lista todos los candidatos asignados en la Etapa 2 que cuenten con propuesta técnica registrada por la empresa colaboradora (`HU-SIT-047`).
     - La grilla permite filtrar por:
       - `Código Seguimiento`: Búsqueda textual parcial (ej. `CSR-TOR-COLO`).
       - `Nombre Estación`: Nombre planificado de la estación.
       - `Estado RF(TSS/FVT)`: Filtro por estado de validación (`PENDIENTE VALIDACIÓN` [id 1], `VALIDADO` [id 2], `DEVUELTO` [id 3], `RECHAZADO` [id 4], `POR ATENDER EECC` [id 5]).
     - La tabla despliega las columnas operativas: `Menú` (con opción *Ver Log* para Planificadores), `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable`, `Estado de req. alta`, `Usuario asignación`, `Fecha asignación` y la columna interactiva **`Estado RF(TSS/FVT)`**.
  2. **Columna Interactiva y Menú de Acciones de Validación (`Estado RF(TSS/FVT)`):**
     - La columna muestra un **Badge visual** con el estado de validación actual:
       - `Pendiente Validación` (color ámbar / id 1): Propuesta de campo enviada por la contrata pendiente de dictamen técnico.
       - `Validado` (color teal / id 2): Propuesta aprobada por el especialista RF.
       - `Devuelto` (color índigo / id 3): Propuesta observada con correcciones pendientes por la EECC.
       - `Rechazado` (color rojo / id 4): Candidato truncado definitivamente.
     - A la derecha del badge se ubica el icono de menú de tres puntos verticales (`⋮`). Al pulsarlo (para usuarios con permiso `Validar RF` o rol `Administrador`, y siempre que no esté en estado rechazado), se despliegan las siguientes opciones:
       - **`Ver detalle` (Opción 0):** Abre un Drawer lateral de solo lectura que consolida todos los datos técnicos cargados en `HU-SIT-047`:
         - *Cabecera:* Código de Seguimiento, Nombre de Estación y Estado de Validación.
         - *Observaciones Previas:* Si el candidato fue devuelto previamente, muestra el acordeón histórico de observaciones técnicas.
         - *Bloque Ubicación:* Dirección, Latitud, Longitud, Departamento, Provincia, Distrito, Centro Poblado, Código Ubigeo, Tipo de zona (Urbano/Rural), M.S.N.M. y Alrededor centro penitenciario (Sí/No).
         - *Bloque Torre:* Ubicación (Indoor/Outdoor), Clasificación (Greenfield/Rooftop/Móvil), Tipo de torre, Altura de torre, Altura de edificio, Mimetizado tipo y Mimetizado.
         - *Bloque Datos Complementarios:* Expediente de estudio de campo **`FVT/TSS`**, con botón interactivo para **descargar** el archivo adjunto para su revisión fuera de línea.
       - **`Aprobar` (Opción 2 / Form 5):** Habilitada **únicamente** cuando el estado de validación es `Pendiente Validación` (id 1).
         - Abre el modal de confirmación con la cabecera del sitio y la pregunta: *"¿Está seguro que desea aprobar?"*.
         - Al pulsar el botón primario `Aceptar`:
           - El estado de validación conmuta a **`Validado`** (id 2, badge teal).
           - **Disparo de Creación Automática de Código Único:** El sistema ejecuta el servicio `storeUniqueCode`, que consulta la numeración correlativa del departamento asignado y genera un nuevo registro en el maestro general de inventario de Códigos Únicos.
           - Parámetros de creación del Código Único: Estado de Sitio en **`Inactivo`** (`0`), Operatividad en **`Inoperativo`** (`0`) y origen/fuente **`busqueda-saneamiento`**. Todos los datos de georreferenciación, ubigeo, alturas y mimetizado se heredan automáticamente.
           - Emite notificación emergente (`Toast`) de éxito informando el nuevo código: *"Se Aprobó El TSS/FVT con código: {seguimiento_codigo} - Código Único: {codigo_unico}"*.
           - **Compuerta de Avance de Etapa:**
             - Si el requerimiento pertenece al **Flujo Torrero** (`workflow_id == 1`): habilita e inicializa automáticamente la Etapa 4: **`Gestión de Proyecto`** (`id_etapa_alta = 2`), quedando listo para la carga del Anteproyecto en `HU-SIT-049`.
             - Si pertenece al **Flujo Contratista** (`workflow_id == 2`): omite la etapa de anteproyecto y avanza directamente a la Etapa 5: **`Gestión Administrativa`** (`id_etapa_alta = 4`), quedando listo para la carga de Licencias en `HU-SIT-051`.
       - **`Observar` (Opción 3):** Habilitada mientras el estado de validación sea distinto de `Validado` (id 2).
         - Abre el modal/drawer con cabecera y el campo de texto obligatorio **`Observación *`** (`txtobservacion`).
         - Al pulsar `Registrar`:
           - Se guarda el motivo técnico en la bitácora histórica de observaciones (`observaciones_bs`) con fecha, hora y usuario evaluador.
           - El estado de validación conmuta a **`Devuelto`** (id 3, badge índigo).
           - El requerimiento retorna automáticamente a la sub-pestaña `REGISTRO` de la empresa colaboradora (`HU-SIT-047`), donde el técnico visualiza el acordeón de observaciones para ejecutar la subsanación de datos o del archivo FVT/TSS.
           - Notificación Toast: *"Se devolvió El TSS/FVT con código: {seguimiento_codigo}"*.
       - **`Truncar` (Opción 4):** Habilitada en Etapas 1 o 2 mientras el estado no sea rechazado.
         - Abre el modal/drawer con cabecera y los campos obligatorios **`Motivo de trunco *`** (`txtmotivotrunco`) y **`Fecha de trunco *`** (`fecha_trunco`).
         - Al pulsar `Registrar`:
           - Registra la fecha y argumento en la bitácora de trunco (`trunco_bs`).
           - Conmuta el estado de validación a **`Rechazado`** (id 4, badge rojo).
           - Conmuta el estado macro del requerimiento y del seguimiento a **`Trunco en B&S`** (`id_estado_reqalta = 7`).
           - Bloquea de forma definitiva cualquier modificación sobre este candidato en las etapas posteriores de B&S.
           - Notificación Toast: *"Se rechazó El TSS/FVT con código: {seguimiento_codigo}"*.
       - **`Registrar celdas` (Opción 6):** Opción accesible para gestionar el equipamiento radiante físico:
         - Abre el Drawer lateral **`REGISTRAR CELDAS`**.
         - Presenta una barra de pestañas (Tabs) con cada combinación de **Tecnología y Frecuencia** configurada en el requerimiento de alta (ej. `3G 850`, `4G 700`, `4G AWS`). Si alguna frecuencia posee portadoras específicas, la pestaña refleja la portadora (ej. `4G 700 (F1)`).
         - Dentro de cada pestaña se despliega una tabla con los sectores físicos registrados:
           - Columnas: `Sector físico` (1, 2, 3...), `Portadora` (si aplica), `Azimuth`, `Altura Antena`, `Tilt Mecánico`, `Tilt Eléctrico` y columna `Acciones` (`⋮` con opción *Editar*).
         - Encima de la tabla se presenta el botón primario azul **`+ Agregar`**:
           - **Regla de Límite de Sectores (RN-SIT-237):** Cada tecnología-frecuencia admite como máximo **3 sectores físicos**. Si la grilla ya cuenta con 3 sectores (`sector_fisico >= 3`), al pulsar `+ Agregar` el sistema bloquea la acción y emite un Toast de advertencia: *"Ya ingresó la cantidad máxima de sectores físicos."*.
           - Si la cantidad es menor a 3, se abre el formulario lateral secundario **`REGISTRAR / EDITAR CELDAS`**:
             - `Azimuth *`: Orientación horizontal en grados sexagesimales (0° a 360°).
             - `Altura Antena *`: Altura física de instalación sobre el nivel del suelo en metros.
             - `Tilt Mecánico *`: Inclinación mecánica del soporte en grados.
             - `Tilt Eléctrico *`: Inclinación radioeléctrica de fase en grados.
             - `Antena *` (Comentario): Modelo, fabricante o especificación técnica de la antena.
             - *Soporte Multi-Portadora:* Si la tecnología maneja portadoras múltiples (metas), el formulario renderiza dinámicamente un bloque de captura para cada portadora asociada al mismo sector físico.
             - Al pulsar `Registrar`: Valida los campos, persiste el sector físico numerado correlativamente (Sector 1, 2 o 3) y emite notificación: *"Se guardó"*.
       - **`Registrar frecuencias` (Opción 8):** Si por excepción el requerimiento original no tuviese configuradas tecnologías-frecuencias, permite habilitar la asociación antes del registro de celdas.

- **Paso previo en la operación (✅ Entregado):**  
  La Empresa Colaboradora completa y finaliza el registro de la propuesta técnica en campo (Dirección, Coordenadas, Ubigeo, Torre y carga del estudio `FVT/TSS`) en `HU-SIT-047`, situando el requerimiento en estado `En Proceso B&S` con validación `Pendiente Validación`.

- **Paso posterior en la operación (✅ Entregado):**  
  - Para **Flujo Torrero:** El Gestor de Proyecto de la empresa colaboradora accede a la Etapa 4 (`HU-SIT-049`) para registrar y cargar el expediente de Anteproyecto (Fotomontaje, Planos, Checklist y Póliza).
  - Para **Flujo Contratista:** La empresa colaboradora y el área legal acceden directamente a la Etapa 5 (`HU-SIT-051` y `HU-SIT-052`) para tramitar Licencias Municipales, Declaración Jurada y Condiciones de Renta y Contratos.

- **Premisa de Estado Operativo (✅ Entregado):**  
  - **Permisos de Autorización:** Las opciones de evaluación (*Aprobar*, *Observar*, *Truncar*) y administración de celdas exigen el permiso `Validar RF` (roles `Validador RF`, `Especialista RF` y `Administrador`).
  - **Condición de Entrada:** Solo pueden evaluarse candidatos que se encuentren en estado general `En Proceso B&S` con estado de validación RF en `Pendiente Validación` (id 1) o `Devuelto` (id 3).
  - **Inmutabilidad de Candidatos Truncos:** Requerimientos en estado `Trunco en B&S` quedan bloqueados para cualquier evaluación o edición posterior.
  - **Referencia al Flujo Oficial:** Todo el circuito operativo se encuentra modelado en `02_contexto/flujos/sites_inventory/validacion_gestion_busqueda.md` (`FLUJO-SIT-VAL-BUS`) y articulado en el flujo macro `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera / Submenú Etapas** | Barra de pestañas horizontales | No | Muestra las 8 etapas operativas de B&S. La tercera pestaña `GESTIÓN DE BÚSQUEDA` se visualiza activa y resaltada con fondo color magenta/morado. | ✅ Dato Entregado. |
| **Sub-pestañas de Gestión de Búsqueda** | Pestañas tipo pastilla (Pills) | No | Dos sub-pestañas: `REGISTRO` y `VALIDACIÓN`. En esta historia, la sub-pestaña `VALIDACIÓN` se encuentra activa y destacada en fondo morado. | ✅ Dato Entregado. |
| **Filtro: Código Seguimiento** | Input de texto con búsqueda | No | Campo de texto para filtrar la grilla por coincidencia parcial en el código de seguimiento (ej. `CSR-TOR-COLO-2026`). | ✅ Dato Entregado. |
| **Filtro: Nombre Estación** | Input de texto con búsqueda | No | Campo de texto para filtrar por coincidencia en el nombre planificado de la estación (ej. `MUELLE_PISCO`). | ✅ Dato Entregado. |
| **Filtro: Estado Validación Renta** | Selector desplegable (Select) | No | Filtro de estado de renta (herencia de la vista original, actualmente gestionada en Etapa Administrativa). | ✅ Dato Entregado. |
| **Filtro: Estado RF(TSS/FVT)** | Selector desplegable (Select) | No | Opciones: `PENDIENTE VALIDACIÓN` (id 1), `VALIDADO` (id 2), `DEVUELTO` (id 3), `RECHAZADO` (id 4), `POR ATENDER EECC` (id 5). | ✅ Dato Entregado. |
| **Botón FILTRAR** | Botón Secundario | No | Ubicado a la derecha de los filtros en tono púrpura. Ejecuta la consulta paginada al backend aplicando los criterios ingresados. | ✅ Dato Entregado. |
| **Botón LIMPIAR FILTROS** | Botón Secundario | No | Restablece los inputs y selectores a su estado inicial y recarga la grilla completa. | ✅ Dato Entregado. |
| **Grilla de Candidatos en Validación** | Tabla interactiva paginada | No | Columnas: `Menú`, `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable`, `Estado de req. alta`, `Usuario asignación`, `Fecha asignación` y `Estado RF(TSS/FVT)`. Paginación inferior estándar (10 registros por página). | ✅ Dato Entregado. |
| **Acción de Fila: Menú (⋮) Columna Menú** | Botón contextual | No | Despliega menú emergente con la acción `Ver Log` (accesible para el rol Planificador) para consultar la bitácora temporal de movimientos del requerimiento. | ✅ Dato Entregado. |
| **Columna: Estado RF(TSS/FVT) - Badge** | Badge indicador de estado | No | Solo lectura. Muestra el estado actual con colores semánticos: `Pendiente Validación` (ámbar), `Validado` (teal), `Devuelto` (índigo), `Rechazado` (rojo). | ✅ Dato Entregado. |
| **Columna: Estado RF(TSS/FVT) - Menú (⋮)** | Botón contextual de evaluación | **Sí** | Despliega el menú de acciones técnicas de evaluación: `Ver detalle`, `Registrar celdas`, `Registrar frecuencias` (si aplica), `Aprobar`, `Observar` y `Truncar`. | ✅ Dato Entregado. |
| **Menú Opción: Ver detalle** | Elemento de menú con icono ojo | No | Abre Drawer lateral en solo lectura con los datos consolidados de Ubicación, Coordenadas, Ubigeo, Penal, Torre, Alturas, Mimetizado y descarga de `FVT/TSS`. | ✅ Dato Entregado. |
| **Menú Opción: Aprobar** | Elemento de menú con icono check | **Sí** | Visible únicamente si `id_estado_validacion == 1` (`Pendiente Validación`). Abre modal interactivo de confirmación de aprobación. | ✅ Dato Entregado. |
| **Modal Aprobar: Título y Pregunta** | Encabezado modal con tipografía h3 | No | Despliega cabecera de seguimiento y pregunta confirmatoria: `¿Esta seguro que desea aprobar?`. | ✅ Dato Entregado. |
| **Modal Aprobar: Botón Aceptar** | Botón Primario (Submit) | **Sí** | Ejecuta la transacción de aprobación: cambia validación a `Validado`, genera Código Único en inventario (Inactivo/Inoperativo), promueve etapa según workflow y notifica éxito. | ✅ Dato Entregado. |
| **Menú Opción: Observar** | Elemento de menú con icono lupa | **Sí** | Visible mientras el estado de validación sea distinto de `Validado` (id 2). Abre formulario lateral Drawer para ingresar observaciones. | ✅ Dato Entregado. |
| **Modal Observar: Campo Observación \*** | Textarea alfanumérico multilínea | **Sí** | Campo de texto libre para detallar los motivos técnicos de observación y requerimientos de subsanación dirigidos a la contrata. Máx. 1000 caracteres. | ✅ Dato Entregado. |
| **Modal Observar: Botón Registrar** | Botón Primario (Submit) | **Sí** | Persiste la observación en bitácora, cambia estado a `Devuelto` (id 3), traslada el candidato a la contrata en `HU-SIT-047` y emite Toast verde. | ✅ Dato Entregado. |
| **Menú Opción: Truncar** | Elemento de menú con icono minus | **Sí** | Visible en Etapas 1 o 2 mientras no esté rechazado. Abre formulario modal/drawer para truncar el candidato. | ✅ Dato Entregado. |
| **Modal Truncar: Motivo de trunco \*** | Textarea alfanumérico multilínea | **Sí** | Argumentación técnica/administrativa obligatoria por la cual se rechaza y trunca el sitio propuesto. | ✅ Dato Entregado. |
| **Modal Truncar: Fecha de trunco \*** | Selector de fecha (Date Picker) | **Sí** | Fecha efectiva en que se decide el truncamiento del candidato. Obligatorio. | ✅ Dato Entregado. |
| **Modal Truncar: Botón Registrar** | Botón Primario (Submit) | **Sí** | Persiste fecha y motivo en `trunco_bs`, cambia validación a `Rechazado` (id 4), estado general a `Trunco en B&S` (id 7), bloquea el candidato y emite Toast. | ✅ Dato Entregado. |
| **Menú Opción: Registrar celdas** | Elemento de menú con icono celdas | No | Abre Drawer lateral con el catálogo de celdas estructurado por pestañas de Tecnología-Frecuencia. | ✅ Dato Entregado. |
| **Drawer Celdas: Pestañas de Tecnología** | Barra de Tabs horizontales dinámicas | No | Genera una pestaña por cada combinación asignada (ej. `3G 850`, `4G 700`, `4G AWS`). Al conmutar pestaña, recarga la tabla de sectores correspondiente. | ✅ Dato Entregado. |
| **Drawer Celdas: Tabla de Sectores Físicos** | Tabla interactiva | No | Columnas: `Sector fisico` (1, 2, 3), `Portadora` (visible si maneja portadoras), `Azimuth`, `Altura Antena`, `Tilt Mecanico`, `Tilt Electrico` y menú de `Acciones` (`⋮` con opción *Editar*). Solo se admite la edición de parámetros radiantes; no se contempla la eliminación individual de sectores físicos (As-Is). | ✅ Dato Entregado (Confirmado por Funcional). |
| **Drawer Celdas: Botón + Agregar** | Botón Primario con icono Plus | **Sí** | Permite registrar un nuevo sector físico. Si ya existen 3 sectores registrados en la tecnología, se bloquea y muestra mensaje de tope alcanzado. | ✅ Dato Entregado. |
| **Formulario Celdas: Azimuth \*** | Input numérico entero / decimal | **Sí** | Ángulo horizontal de radiación de la antena respecto al norte geográfico. Rango válido: **0° a 360°**. | ✅ Dato Entregado. |
| **Formulario Celdas: Altura Antena \*** | Input numérico decimal | **Sí** | Altura física del centro de radiación de la antena sobre el nivel del suelo expresada en metros (ej. `30.50`). | ✅ Dato Entregado. |
| **Formulario Celdas: Tilt Mecánico \*** | Input numérico decimal con signo | **Sí** | Ángulo de inclinación física del soporte o herraje de la antena expresado en grados (ej. `-2.0`, `0.0`, `5.0`). | ✅ Dato Entregado. |
| **Formulario Celdas: Tilt Eléctrico \*** | Input numérico decimal | **Sí** | Ángulo de inclinación del haz radioeléctrico (RET / manual) expresado en grados (ej. `2.0`, `4.5`). | ✅ Dato Entregado. |
| **Formulario Celdas: Antena (Comentario) \*** | Input de texto libre | **Sí** | Modelo comercial de antena, código de parte o especificación técnica complementaria (ej. `CommScope 4-Port 2.1m`). | ✅ Dato Entregado. |
| **Formulario Celdas: Portadoras Múltiples** | Filas dinámicas repetitivas | No | Si la frecuencia tiene portadoras (metas como F1, F2), genera una fila con los mismos parámetros para cada portadora asociada al mismo sector físico. | ✅ Dato Entregado. |
| **Formulario Celdas: Botón Registrar** | Botón Primario (Submit) | **Sí** | Valida restricciones, persiste el sector físico correlativo en el inventario y refresca la tabla emitiendo Toast: *"Se guardó"*. | ✅ Dato Entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Evaluación y validación de Renta y Contratos (manejada exclusivamente en `HU-SIT-053` dentro de Gestión Administrativa).
> - Edición o sustitución del archivo FVT/TSS (estudio de campo de la EECC en `HU-SIT-047` o mediante el módulo de rectificación documentaria en `HU-SIT-062`).
> - Re-designación o reasignación de empresa colaboradora (gestión de bandeja en `HU-SIT-046`).
> - Modificación de los parámetros maestros de frecuencias y tecnologías (gestionado en el maestro de antenas/controladores o en `HU-SIT-045`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Ciclo de Vida E2E de B&S** | La validación de Búsqueda RF conforma el hito de cierre de la Etapa 3 y condición indispensable para habilitar las etapas de Proyecto o Gestión Administrativa. | ✅ Validado. |
| **`RN-SIT-020`** | **Nacimiento Oficial de Código Único al Validar RF** | La aprobación de la propuesta RF (`Aprobar`) dispara automáticamente la creación del Código Único en el inventario general con estado `Inactivo` (0), operatividad `Inoperativo` (0) y fuente `busqueda-saneamiento`, copiando todos los datos consolidados de ubicación y torre. | ✅ Validado. |
| **`RN-SIT-235`** | **Matriz de Decisiones de Validación RF** | El Especialista RF puede emitir exclusivamente una de tres decisiones sobre la propuesta: 1) `Aprobar` (valida el candidato), 2) `Observar` (obliga a ingresar motivo y devuelve a EECC), o 3) `Truncar` (obliga a ingresar motivo y fecha de trunco, finalizando el sitio). | ✅ Validado. |
| **`RN-SIT-236`** | **Generación de Código Único Correlativo por Departamento** | El correlativo alfanumérico del Código Único se obtiene consumiendo la tabla de numeración del departamento geográfico donde se emplaza el candidato, incrementando el contador y asegurando unicidad global. Si el requerimiento proviene de una Reubicación (`HU-SIT-044`), se asocia el código pre-reservado con sufijo `_REEM`. Si la numeración departamental estuviese próxima a agotarse, no existe contingencia o alerta preventiva en el sistema (idéntico al legacy As-Is). | ✅ Validado (Confirmado por Funcional). |
| **`RN-SIT-237`** | **Estructuración y Límite de Sectores Físicos** | Cada Tecnología-Frecuencia admite como máximo **3 sectores físicos** correlativos (Sectores 1, 2 y 3). Si se intenta registrar un cuarto sector (`sector_fisico >= 3`), el sistema bloquea el guardado alertando al usuario. Los sectores creados únicamente pueden ser editados en sus parámetros radiantes; no se contempla la eliminación individual de sectores (As-Is). | ✅ Validado (Confirmado por Funcional). |
| **`RN-SIT-238`** | **Bifurcación Condicional de Etapa según Workflow** | Al aprobarse la propuesta RF: si el candidato pertenece al **Flujo Torrero** (`workflow_id == 1`) avanza a Etapa 4 (`Gestión de Proyecto`); si pertenece al **Flujo Contratista** (`workflow_id == 2`) avanza directamente a Etapa 5 (`Gestión Administrativa`). | ✅ Validado. |
| **`RN-GLO-001`** | **Unicidad Global de Identificadores** | Todo Código Único generado debe ser irrepetible en toda la base de datos de inventario y cumplir con el estándar de nomenclatura oficial. | ✅ Validado. |
| **`RN-GLO-002`** | **Bitácora Histórica de Observaciones y Trunco** | Toda acción de observación o truncamiento debe almacenar obligatoriamente el motivo, fecha, hora y usuario evaluador, siendo auditable en la bitácora transversal (`HU-SIT-060`). | ✅ Validado. |
| **`RN-GLO-003`** | **Trazabilidad y No Repudio de Validaciones** | El usuario autenticado que emite la aprobación, observación o truncamiento queda registrado de forma inmutable como autor de la transacción. | ✅ Validado. |
| **`RN-GLO-004`** | **Consulta y Descarga de Expediente Técnico FVT/TSS** | El archivo sustentatorio cargado por la contrata debe estar disponible para descarga inmediata desde el Drawer de detalle antes de emitir cualquier dictamen. | ✅ Validado. |
| **`RN-GLO-005`** | **Segregación de Permisos de Validación** | Las operaciones de evaluación técnica y gestión de celdas están restringidas estrictamente a usuarios que cuenten con el permiso `Validar RF` (Especialistas RF de Integratel y Administradores). | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SUC-020`: *"Se Aprobó El TSS/FVT con código: {seguimiento_codigo}"*
  - `MSG-SUC-021`: *"Código Único: {codigo_unico}"* (Toast emergente complementario tras la creación en inventario).
  - `MSG-SUC-022`: *"Se devolvió El TSS/FVT con código: {seguimiento_codigo}"* (emitido tras registrar observación técnica).
  - `MSG-SUC-023`: *"Se rechazó El TSS/FVT con código: {seguimiento_codigo}"* (emitido tras truncar el candidato).
  - `MSG-SUC-024`: *"Se guardó"* (emitido al registrar o actualizar exitosamente un sector físico de celda).
- **Mensajes de Confirmación (Modal):**
  - `MSG-CNF-020`: *"¿Está seguro que desea aprobar?"* (Modal interactivo previo a la aprobación de la propuesta RF y generación del Código Único).
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-020`: *"Algo salió mal, por favor intente nuevamente."* (Error genérico de comunicación con el backend).
  - `MSG-ERR-021`: *"La observación es obligatoria. Por favor ingrese el detalle técnico para devolver el expediente."*
  - `MSG-ERR-022`: *"El motivo de trunco es obligatorio. Por favor ingrese el motivo del rechazo."*
  - `MSG-ERR-023`: *"La fecha de trunco es obligatoria. Agregue una fecha, por favor."*
  - `MSG-ERR-024`: *"Ya ingresó la cantidad máxima de sectores físicos."* (Advertencia bloqueante al intentar registrar más de 3 sectores físicos en una tecnología).
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-ERR-045`: *"No fue posible generar el Código Único debido a que se agotó la numeración correlativa del departamento {departamento}."* (Recomendado para contingencia de numeración).
  - `MSG-ERR-046`: *"El valor del Azimuth debe estar comprendido entre 0° y 360°."* (Recomendado para validación reactiva en formulario de celdas).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Menú de Acciones de Validación en Bandeja As-Is
* **Archivo local:** [`assets/gestion_busqueda_validacion_acciones_busqueda_saneamiento.png`](assets/gestion_busqueda_validacion_acciones_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la grilla principal en la sub-pestaña `VALIDACIÓN` de `GESTIÓN DE BÚSQUEDA`. Muestra las columnas `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable`, `Estado de req. alta`, `Usuario asignación`, `Fecha asignación` y la columna `Estado RF(TSS/FVT)` con el badge en color ámbar `Pendiente Validación` y el menú contextual (`⋮`) desplegado mostrando las opciones: `Ver detalle`, `Registrar celdas`, `Aprobar`, `Observar` y `Truncar`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma disposición de columnas y menú de acciones reactivo en Angular 17+ / Material Tailwind.

### Referencia Visual 02: Modal de Confirmación de Aprobación de Búsqueda
* **Archivo local:** [`assets/modal_formulario_aprobar_busqueda_saneamiento.png`](assets/modal_formulario_aprobar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal o drawer que se despliega al seleccionar la opción `Aprobar`. Presenta la cabecera con `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN`, la pregunta central *"¿Está seguro que desea aprobar?"* y el botón primario de acción `Aceptar`.
* **Comportamiento esperado en el nuevo sistema:** Replicar el diálogo modal confirmatorio y encadenar la notificación de éxito con el Código Único generado.

### Referencia Visual 03: Formulario Modal de Observación / Devolución Técnica
* **Archivo local:** [`assets/modal_formulario_observar_busqueda_saneamiento.png`](assets/modal_formulario_observar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Formulario lateral que se despliega al seleccionar la opción `Observar`. Incluye la cabecera del candidato, el contenedor de campo de texto `Observación *` con placeholder *"Escriba aquí la observación"* y el botón primario `Registrar`.
* **Comportamiento esperado en el nuevo sistema:** Garantizar la obligatoriedad del texto de observación y registrar el rastro en la bitácora histórica.

### Referencia Visual 04: Formulario Modal de Rechazo / Truncamiento de Candidato
* **Archivo local:** [`assets/modal_formulario_truncar_busqueda_saneamiento.png`](assets/modal_formulario_truncar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Formulario lateral que se despliega al seleccionar la opción `Truncar`. Contiene la cabecera del candidato, el campo `Motivo de trunco *` (textarea libre), el control de fecha `Fecha de trunco *` (date picker) y el botón primario `Registrar`.
* **Comportamiento esperado en el nuevo sistema:** Validar obligatoriedad de ambos campos y aplicar la conmutación a estado `Trunco en B&S` bloqueando el candidato.

### Referencia Visual 05: Drawer Lateral de Vista de Detalle de Propuesta RF
* **Archivo local:** [`assets/modal_vista_detalle_gestion_busqueda_busqueda_saneamiento.png`](assets/modal_vista_detalle_gestion_busqueda_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Componente Drawer]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Drawer lateral "VISTA DE DETALLE" que se despliega al pulsar `Ver detalle`. Muestra la cabecera superior con `CODIGO SEGUIMIENTO` (ej. `CSA-TOR-COLO-2026&03-1024-1`), `NOMBRE DE ESTACIÓN` (`U_0295`) y `ESTADO VALIDACIÓN` (`PENDIENTE VALIDACIÓN` en badge ámbar). En el cuerpo renderiza en solo lectura:
  1. Bloque `UBICACION`: Dirección (`S/N PALMICHE - CAHUAPANAS`), Latitud (`-5.244`), Longitud (`-76.7822`), Departamento (`LORETO`), Provincia (`DATEM DEL MARAÑON`), Distrito (`CAHUAPANAS`), Centro Poblado (`PALMICHE`), Código Ubigeo (`1607020021`), Tipo de zona (`RURAL`), M.S.N.M (`165`) y el botón interactivo de Google Maps `Ver coordenadas 🗺️`.
  2. Bloque `TORRE`: Ubicación de torre (`OUTDOOR`), Clasificación de torre (`GREENFIELD`), Tipo de torre (`Autosoportada`), Altura de torre (`15 m`), Altura de edificio (`0 m`), Tipo de Mimetizado (`NO REQUIERE`) y Mimetizado (`NO APLICA`).
  3. Bloque `ARCHIVO SUBIDO 🔗`: Enlace interactivo para descargar el expediente técnico `FVT/TSS` cargado por la contrata.
* **Comportamiento esperado en el nuevo sistema:** Replicar la vista detallada en acordeones interactivos y permitir la descarga directa del expediente de prospección.

### Referencia Visual 06: Drawer de Registro de Celdas y Sectores Físicos por Tecnología
* **Archivo local:** [`assets/modal_formulario_registrar_celdas_gestion_busqueda_busqueda_saneamiento.png`](assets/modal_formulario_registrar_celdas_gestion_busqueda_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Componente Drawer]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Drawer lateral "REGISTRAR CELDAS" que se despliega al pulsar `Registrar celdas`. Cabecera con `CODIGO SEGUIMIENTO` (ej. `CSA-TOR-COLO-2026&10-539-6`), `NOMBRE DE ESTACIÓN` (`H_GOYENECHE`) y `ESTADO VALIDACIÓN` (`VALIDADO` en badge verde). Panel vertical izquierdo con pestañas dinámicas por Tecnología-Frecuencia (`GSM 850`, `GSM 1900`, `UMTS 850`, `LTE 2100 (L1)`, `LTE 1900 (L5)`, `LTE 700 (L2)`). Panel derecho con botón azul primario `+ AGREGAR` y grilla de sectores físicos con columnas `Sector fisico`, `Portadora`, `Azimuth`, `Altura Antena`, `Tilt Mecanico`, `Tilt Electrico`, `Acciones` (menú `⋮` con opción *Editar*), y barra de paginación inferior.
* **Comportamiento esperado en el nuevo sistema:** Conservar la navegación por pestañas, la edición exclusiva de parámetros radiantes y la validación de límite de 3 sectores físicos.

### Referencia Visual 07: Formulario de Registro / Edición de Sector Físico
* **Archivo local:** [`assets/modal_formulario_agregar_en_registrar_celdas_gestion_busqueda_busqueda_saneamiento.png`](assets/modal_formulario_agregar_en_registrar_celdas_gestion_busqueda_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Componente Drawer]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Sub-drawer modal "REGISTRAR" que se despliega al pulsar `+ AGREGAR` o `Editar`. Cabecera con la tecnología activa (ej. `GSM 850`). Formulario con campos de captura: `Azimuth *`, `Altura Antena *`, `Tilt Mecanico *`, `Tilt Electrico *` y `Antena *` (con placeholder *"Ingrese un comentario"*), finalizando con el botón primario morado `REGISTRAR` con estado de loading/spinner.
* **Comportamiento esperado en el nuevo sistema:** Formulario limpio con validación en tiempo real de rangos angulares (Azimuth 0°-360°), numéricos y edición exclusiva de parámetros.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH base Sistema Actual (As-Is):** `/search-sanitation/#!`  
- **Flujo de Proceso Oficial de la Historia:** `02_contexto/flujos/sites_inventory/validacion_gestion_busqueda.md` (`FLUJO-SIT-VAL-BUS`)  
- **Flujo Macro de Búsqueda y Saneamiento:** `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`)  
- **Flujo de Registro Técnico Previo (EECC):** `02_contexto/flujos/sites_inventory/gestion_busqueda.md` (`FLUJO-SIT-GES-BUS` $\rightarrow$ `HU-SIT-047`)  
- **Épica Descompositora Madre:** `HL-SIT-003` (Módulo de Búsqueda y Saneamiento B&S End-to-End, Proceso Macro `HL-140`)  
- **Glosario de Términos y Roles:** `01_glosario/dominios/sites_inventory.md` y `01_glosario/dominios/usuarios.md`  
- **Catálogo Oficial de Reglas de Negocio:** `01_glosario/reglas_negocio/sites_inventory.md` y `01_glosario/reglas_negocio/globales.md`  
- **Sesión de Grabación Chrome E2E:** Flujo E2E de Búsqueda y Saneamiento (`Flujo_busqueda_saneamiento_end_to_end_origen_alta_plandeobras_torrero`)
