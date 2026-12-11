---
id: HU-SIT-046
title: "Recepción, Designación de Sitio a Flujo Torrero o Contratista y Generación de Código de Seguimiento"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-045
  - HU-SIT-063
applicable_business_rules:
  - RN-SIT-019
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-005
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-06  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-046`  
  *(✅ Dato Entregado — perteneciente a la Épica Madre `HL-SIT-003`: Módulo de Búsqueda y Saneamiento B&S End-to-End, catalogada en el proceso macro `HL-140`).*
- **Título de la Historia:** Recepción, Designación de Sitio a Flujo Torrero o Contratista y Generación de Código de Seguimiento  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-BYS` y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 2: `Recepción y Designación de Sitio` $\rightarrow$ Formulario `Asignar Requerimiento de Alta`  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Gestor de Despliegue (`Designador`), Administrador (`Administrador`) y Operador de Despliegue Móvil (`DESPLIEGUE_MOVIL_CONTRATAS`) con permiso `Asignar Req. Alta`  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Recepcionar los Requerimientos de Alta seleccionados (de forma individual o por lote en la bandeja previa), definir el Flujo de Trabajo operativo (**Torrero** vs. **Contratista**), seleccionar el Tipo de Construcción (**Nuevo** / **Existente**) y la Construcción específica (**BTS** / **Coubicación Torrero**), designar la Empresa Colaboradora autorizada que cuente con Contrato Marco y Preciario vigente, y guardar la asignación para generar automáticamente el **Código de Seguimiento** (`CSA-...` o `CSR-...`), conmutar el estado del requerimiento a `Asignado`, registrar el hito inicial en la bitácora de auditoría y generar la notificación interna en el sistema para los usuarios de la empresa asignada para iniciar los trabajos de campo  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Canalizar formalmente los requerimientos de despliegue y reubicación hacia la empresa colaboradora competente, garantizar la cobertura contractual y tarifaria previa al inicio de actividades en campo, gobernar el enrutamiento de fases según el modelo de negocio (8 etapas para Torrero con Gestión de Proyecto vs. 7 etapas para Contratista sin Anteproyecto) y habilitar la trazabilidad cronológica e identificación unívoca del candidato mediante su Código de Seguimiento  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Etapa 2: Recepción y Designación de Sitio** dentro del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**. Representa la compuerta de asignación operativa donde la planificación teórica se convierte en una orden de trabajo de campo para una empresa externa:
  1. **Recepción desde la Bandeja Previa (`HU-SIT-045`):**
     - El usuario llega a esta pantalla tras haber seleccionado uno o múltiples Requerimientos de Alta en estado `Por asignar`, `Trunco en B&S` o `Trunco en Implementación` desde la bandeja de la Etapa 1 (`Gestión de Requerimiento de Alta`).
     - La selección puede originarse de forma individual (clic en la acción de asignación de una fila) o masiva (marcado de casillas `Checkbox` y pulsado del botón superior **`ASIGNAR SELECCIONADOS`**).
  2. **Configuración del Flujo Operativo y de la Empresa Colaboradora:**
     - El formulario presenta cuatro campos mandatorios que configuran la naturaleza del despliegue:
       - **Flujo (`workflow`):** Por defecto se inicializa en **`torrero`** (flujo regular de 8 etapas). El usuario puede conmutarlo a **`contratista`** (flujo directo de 7 etapas). Esta selección filtra de forma reactiva el listado de empresas colaboradoras disponibles.
       - **Tipo de construcción:** Define si la infraestructura física a desplegar es **`Nuevo`** (sitio nuevo desde cero) o **`Existente`** (infraestructura preexistente).
       - **Construcción:** Campo reactivo dependiente del tipo constructivo: si se eligió `Nuevo`, ofrece exclusivamente la modalidad **`BTS`**; si se eligió `Existente`, ofrece **`Coubicación Torrero`**. Este valor determina la abreviatura contractual (`TOR-NUEVO` vs. `TOR-COLO`).
       - **Razón Social de la Empresa:** Selector desplegable con búsqueda interactiva que lista las empresas colaboradoras vigentes catalogadas según el flujo seleccionado (empresas proveedoras de infraestructura para Torrero o empresas ejecutoras para Contratista, excluyendo cuentas internas).
  3. **Validación de Contrato Marco y Reglas de Persistencia:**
     - Al presionar **`GUARDAR`**, el sistema valida que la empresa colaboradora seleccionada cuente con un Contrato Marco registrado para la modalidad constructiva elegida y que dicho contrato se encuentre vigente (la fecha de fin del contrato marco debe ser igual o posterior a la fecha de creación del Requerimiento de Alta).
     - Si el contrato no está vigente o no existe, el sistema bloquea la transacción y notifica el error correspondiente.
  4. **Generación del Código de Seguimiento y Tratamiento de Nuevos Candidatos:**
     - Si la validación es exitosa, el sistema construye el **Código de Seguimiento** con la taxonomía oficial:
       - Prefijo: **`CSA`** para requerimientos de Plan de Obras, Regulatorio o Easy Macros; **`CSR`** para requerimientos originados por Reubicación.
       - Abreviatura constructiva: **`TOR-NUEVO`** (para BTS) o **`TOR-COLO`** (para Coubicación).
       - Periodo temporal: **`YYYY&mm`** (año y mes de la designación).
       - Identificador numérico del Requerimiento de Alta.
       - Correlativo de Candidato: Correlativo numérico incremental que inicia en **`1`**. Si el requerimiento provenía de un estado trunco previo (`Trunco en B&S` o `Trunco en Implementación`), el sistema detecta los seguimientos anteriores e incrementa el número a **`2`**, **`3`**, etc., permitiendo evaluar un nuevo emplazamiento sin perder el histórico del candidato fallido.
  5. **Transición de Estado, Bitácora y Notificación en el Sistema:**
     - El estado del Requerimiento de Alta conmuta a **`Asignado`**.
     - Se registra el primer movimiento en la bitácora de auditoría en la etapa **`Gestión Búsqueda`** con estado de validación **`Pendiente Validación`** (o por registrar).
     - Si el requerimiento ya contaba con un Código Único reservado en el inventario, su estado conmuta a **`asignado`**, garantizando que permanezca en situación **Inactivo** e **Inoperativo**.
     - El sistema registra una notificación interna en el módulo (campana de notificaciones) para todos los usuarios activos vinculados a la empresa colaboradora asignada con el mensaje *"Se ha asignado un código de seguimiento nuevo."*, habilitándoles el acceso al requerimiento en la Etapa 3. No se emiten correos electrónicos externos.
     - Se limpia el almacenamiento temporal del navegador y se muestra la notificación flotante de éxito con el Código de Seguimiento generado.

- **Paso previo en la operación (✅ Entregado):**  
  El Gestor de Despliegue o Administrador consulta la bandeja de la Etapa 1 en `HU-SIT-045` (`LISTADO DE REQUERIMIENTOS DE ALTA`), selecciona uno o varios requerimientos en estado `Por asignar`, `Trunco en B&S` o `Trunco en Implementación` y pulsa **`ASIGNAR SELECCIONADOS`** (o la acción de asignación directa por fila), transfiriendo el contexto hacia la pestaña **`RECEPCIÓN Y DESIGNACIÓN DE SITIO`**.

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez generado el Código de Seguimiento y emitida la notificación en el sistema, los usuarios técnicos de la empresa asignada ingresan a la Etapa 3 (**`Gestión de Búsqueda`**, cubierta en `HU-SIT-047`) para georreferenciar el candidato, registrar la propuesta técnica de radiofrecuencia (RF), definir la estructura de torre y cargar el expediente de estudio de campo (`FVT/TSS`).

- **Premisa de Estado Operativo (✅ Entregado):**  
  - **Permiso Mandatorio:** La acción de asignación exige contar con el permiso `Asignar Req. Alta` (asignado a roles `Designador`, `Administrador` y `DESPLIEGUE_MOVIL_CONTRATAS`). Si el usuario no cuenta con dicho rol/permiso, los controles del formulario y el botón de guardado permanecen deshabilitados.
  - **Elegibilidad de Registros:** Solo son aptos para designación los requerimientos en estado `Por asignar`, `Trunco en B&S` o `Trunco en Implementación`. Requerimientos en curso (`En Proceso B&S`, `En Proceso de Implementación`) o finalizados quedan excluidos de reasignación.
  - **Condición Contractual Previa:** Es condición obligatoria que la empresa asignada mantenga un Contrato Marco registrado para la modalidad constructiva con fecha de vencimiento posterior o igual a la creación del requerimiento.
  - **Referencia al Flujo Oficial:** Todo el circuito se encuentra formalizado en el diagrama de proceso oficial `02_contexto/flujos/sites_inventory/recepcion_y_designacion.md` (`FLUJO-SIT-REC-DES`) y en el flujo macro `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera / Submenú Etapas** | Barra de pestañas horizontales | No | Muestra las 8 etapas de B&S. La pestaña `RECEPCIÓN Y DESIGNACIÓN DE SITIO` se visualiza activa y resaltada con fondo color distintivo (magenta/morado). | ✅ Dato Entregado. |
| **Banner Subtítulo** | Banner estático | No | Texto centrado en barra superior: `"ASIGNAR REQUERIMIENTO DE ALTA"`. | ✅ Dato Entregado. |
| **Flujo \*** | Selector desplegable (Select) | **Sí** | Opciones: `torrero` (seleccionado por defecto) y `contratista`. Al conmutar entre opciones, recarga reactivamente el selector de `Razón Social de la Empresa *` filtrando las entidades según su tipología de proveedor. | ✅ Dato Entregado. |
| **Tipo de construcción \*** | Selector desplegable (Select) | **Sí** | Opciones: `Nuevo` (ID 1) y `Existente` (ID 2). Placeholder: `"Selecciona una opción"`. Al seleccionar un valor, limpia y recarga las opciones del selector dependiente `Construcción *`. | ✅ Dato Entregado. |
| **Construcción \*** | Selector dependiente (Select) | **Sí** | Opciones dependientes del `Tipo de construcción *`: Si es `Nuevo`, muestra únicamente `BTS` (ID 1); si es `Existente`, muestra únicamente `Coubicación Torrero` (ID 2). Placeholder: `"Selecciona una opción"`. Define la abreviatura del código de seguimiento (`TOR-NUEVO` vs. `TOR-COLO`). | ✅ Dato Entregado. |
| **Razón Social de la Empresa \*** | Selector desplegable con búsqueda interactiva (Searchable Select) | **Sí** | Ocupa el ancho completo (6 columnas en grid). Lista las empresas colaboradoras disponibles según el `Flujo *`: si es `torrero`, muestra razones sociales de empresas proveedoras de torres; si es `contratista`, muestra razones sociales de contratistas de despliegue. Excluye cuentas internas administrativas. Placeholder: `"Selecciona una opción"`. Permite filtrado por texto mientras se escribe. | ✅ Dato Entregado (Se mantiene estrictamente la Razón Social según comportamiento legacy As-Is). |
| **Botón GUARDAR** | Botón Primario (Submit con Spinner de carga) | **Sí** | Ubicado en la esquina inferior derecha. Permanece habilitado únicamente para usuarios con permiso `Asignar Req. Alta`. Al pulsar, ejecuta validaciones locales de obligatoriedad, envía la solicitud al backend, activa el estado de carga (`Spinner`) deshabilitando el botón temporalmente para prevenir doble submit, y tras la respuesta satisfactoria despliega una notificación flotante (`Toast`) con el Código de Seguimiento generado, reseteando los campos del formulario de forma directa sin diálogo modal previo. | ✅ Dato Entregado (Guardado directo idéntico a legacy As-Is). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La edición de los datos de planificación (Nombre de Estación, coordenadas probables, tecnologías, frecuencias y archivos sustentatorios adjuntos), cuya modificación corresponde exclusivamente a la bandeja de `HU-SIT-045`.
> - La carga de expedientes técnicos de búsqueda, coordenadas definitivas de campo, clasificación Greenfield/Rooftop y estudios FVT/TSS, los cuales forman parte de la Etapa 3 (`HU-SIT-047`).
> - La administración y mantenimiento de los Contratos Marco, tarifas de preciario y fechas de vigencia de las empresas colaboradoras, gestionadas en el submódulo de catálogos maestros (`HU-SIT-063`).
> - La asignación de presupuestos financieros, órdenes de compra (OC) o vinculación con proyectos de obra civil de otros dominios.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas contra el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md` y lineamientos globales)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Estructura Taxonómica del Código de Seguimiento** | El sistema debe generar el Código de Seguimiento de forma obligatoria y unívoca al completar la asignación, bajo la siguiente estructura canónica:<br>$$\text{[Prefijo]}-\text{[AbrevConst]}-\text{[Año\&Mes]}-\text{[ID\_ReqAlta]}-\text{[NroCandidato]}$$<br>Donde:<br>- **Prefijo:** `CSA` si el Requerimiento de Alta proviene de *Plan de Obras*, *Plan Regulatorio* o *Plan Easy Macros*; `CSR` si proviene de *Reubicación*.<br>- **AbrevConst:** `TOR-NUEVO` si la Construcción es `BTS` (Tipo de construcción `Nuevo`); `TOR-COLO` si la Construcción es `Coubicación Torrero` (Tipo de construcción `Existente`).<br>- **Año&Mes:** Formato `YYYY&mm` correspondiente a la fecha de ejecución de la designación (ej. `2026&11`).<br>- **ID_ReqAlta:** Identificador numérico correlativo del requerimiento de alta.<br>- **NroCandidato:** Dígito numérico correlativo (`1`, `2`, `3`...). Si es la primera asignación, toma el valor `1`. Si el requerimiento proviene de un truncamiento previo, toma el conteo de candidatos registrados + 1. | ✅ Validado con código y reglas de negocio. |
| **`RN-SIT-025`** | **Validación Mandatoria de Contrato Marco Vigente** | Antes de persistir la designación, el sistema debe consultar el catálogo de Contratos Marco (`HU-SIT-063`) para la Empresa Colaboradora y la modalidad de Construcción seleccionada. La asignación solo es permitida si existe un contrato marco registrado cuya fecha de fin de vigencia sea mayor o igual a la fecha de creación del Requerimiento de Alta. Si la fecha de fin de contrato es anterior a la fecha de creación del requerimiento, o no existe contrato registrado para dicha combinación, se bloquea la persistencia emitiendo el mensaje de error oficial: *"El contrato marco no esta vigente. Porfavor verifique!"*. | ✅ Validado (Regla estricta idéntica al legacy As-Is). |
| **`RN-SIT-026`** | **Segregación de Flujo de Trabajo (Workflow Torrero vs. Contratista)** | El campo `Flujo *` gobierna el circuito de etapas posteriores del candidato:<br>1. **Flujo Torrero:** Habilita las 8 etapas completas de B&S, exigiendo la elaboración y validación técnica del expediente de Anteproyecto (Fase 4: `Gestión de Proyecto`) antes de pasar a Licencias.<br>2. **Flujo Contratista:** Define un circuito abreviado de 7 etapas donde la Fase 4 (`Gestión de Proyecto`) es omitida automáticamente; al aprobarse la Fase 3 (`Gestión de Búsqueda` y celdas), el candidato avanza directamente a la Fase 5 (`Gestión Administrativa` / Licencias). | ✅ Validado en catálogo de flujos de trabajo y diagrama de proceso. |
| **`RN-SIT-027`** | **Transición de Estado y Disparo de Primera Etapa Operativa** | Al ejecutarse la asignación exitosa:<br>1. El estado del Requerimiento de Alta cambia de `Por asignar` (o `Trunco`) a **`Asignado`**.<br>2. Se crea un registro en el detalle de movimientos de alta vinculando la Etapa de Alta 1 (**`Gestión Búsqueda`**) y el Estado de Validación 1 (**`Pendiente Validación`** / Por registrar).<br>3. Si el requerimiento ya contaba con un Código Único reservado en inventario, su atributo de estado de requerimiento se sincroniza a `asignado` y se asegura que mantenga `Estado Global = Inactivo` y `Operatividad Global = Inoperativo`. | ✅ Validado. |
| **`RN-SIT-028`** | **Notificación Interna en el Sistema a Usuarios de la Empresa Asignada** | El sistema genera un registro de notificación interna en el módulo (campana de notificaciones) para todos los usuarios activos vinculados a la Empresa Colaboradora designada, con el mensaje oficial: *"Se ha asignado un código de seguimiento nuevo."*, el código de seguimiento asignado y el enlace directo al requerimiento para iniciar la Etapa 3. No se realiza envío de correos electrónicos externos. | ✅ Validado (Confirmado: notificación interna en base de datos/campana, sin envío de correos). |
| **`RN-SIT-029`** | **Soporte de Re-designación y Generación de Nuevos Candidatos post-Truncamiento** | Si un requerimiento fue asignado previamente y su candidato resultó inviable o rechazado en etapas intermedias (alcanzando el estado `Trunco en B&S` o `Trunco en Implementación`), el requerimiento se habilita nuevamente en la bandeja para ser re-designado a una nueva empresa o modalidad constructiva. En este escenario, el sistema conserva el registro histórico del candidato trunco y crea una nueva instancia de seguimiento con el siguiente correlativo de candidato (`-2`, `-3`...), reiniciando el flujo en la Etapa de Búsqueda. | ✅ Validado. |
| **`RN-GLO-001`** | **Auditoría Transaccional e Inmutabilidad de Asignación** | La asignación debe registrar de forma inmutable el identificador del usuario que realizó la designación (Usuario Designador), la marca temporal exacta (Fecha y Hora de Asignación) y la empresa colaboradora receptora. No se permite sobrescribir un seguimiento ya asignado si este se encuentra en curso de validación. | ✅ Validado. |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | La funcionalidad de recepción y designación está restringida exclusivamente a usuarios autenticados que cuenten con el permiso formal `Asignar Req. Alta` (roles `Administrador`, `Designador` y `DESPLIEGUE_MOVIL_CONTRATAS`). Para cualquier otro rol, el formulario se renderiza en modo deshabilitado (`disabledForm = true`). | ✅ Validado en frontend y backend. |
| **`RN-GLO-005`** | **Segregación de Visibilidad por Empresa Colaboradora** | Tras completarse la asignación, los usuarios de la Empresa Colaboradora seleccionada adquieren inmediatamente visibilidad sobre el requerimiento y su Código de Seguimiento en la pestaña de `Gestión de Búsqueda`. Usuarios de empresas externas competidoras no pueden visualizar ni acceder a la información de dicho candidato. | ✅ Validado en políticas de visibilidad (`visibleForUser`). |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**
  - `MSG-SUC-046`: *"Los datos se han guardado correctamente. {seguimiento_codigo}"*  
    *(Notificación flotante tipo Toast en color verde emitida tras la persistencia exitosa y generación del código de seguimiento).*
- **Mensaje de Confirmación (Modal):**
  - *(No aplica. La acción de guardado opera de forma directa con feedback inmediato mediante Toast de éxito, idéntico al comportamiento legacy As-Is).*
- **Notificación Interna en el Sistema:**
  - `MSG-NOT-046`: *"Se ha asignado un código de seguimiento nuevo."*  
    *(Mensaje registrado en la campana de notificaciones del sistema para alertar a los usuarios de la empresa asignada).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-046A`: *"El contrato marco no esta vigente. Porfavor verifique!"*  
    *(Bloqueo emitido cuando la empresa colaboradora seleccionada no cuenta con contrato marco activo para la modalidad de construcción).*
  - `MSG-ERR-046B`: *"Porfavor primero seleccione un req. de alta"*  
    *(Alerta emitida si el usuario intenta enviar el formulario sin haber seleccionado previamente ningún requerimiento en la bandeja).*
  - `MSG-ERR-046C`: *"No existe el requerimiento de alta."*  
    *(Error cuando el identificador transferido no corresponde a un requerimiento registrado en el sistema).*
  - `MSG-ERR-046D`: *"No existe la empresa seleccionada."*  
    *(Error cuando el identificador de empresa no se encuentra en el catálogo maestro).*
  - `MSG-ERR-046E`: *"El tipo de construcción  es obligatorio"*  
    *(Validación de formulario cuando el campo tipo de construcción no ha sido seleccionado).*
  - `MSG-ERR-046F`: *"La construcción es obligatoria"*  
    *(Validación de formulario cuando el campo construcción dependiente no ha sido seleccionado).*
  - `MSG-ERR-046G`: *"La razón social de la empresa es obligatoria"*  
    *(Validación de formulario cuando el campo de empresa asignada se encuentra vacío).*
  - `MSG-ERR-046H`: *"Ocurrio un error inesperado, porfavor intente de nuevo. Si el problema persiste, contacte a soporte"* / *"Algo salió mal, por favor intente nuevamente."*  
    *(Mensaje de excepción general ante fallas de conectividad o errores transaccionales no controlados).*
- ⚠️ **Mensajes sugeridos faltantes:**
  - *(No aplica. Se mantiene el catálogo y comportamiento estricto del sistema legacy).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is de Recepción y Designación de Sitio
* **Archivo local:** [`assets/recepcion_desginacion_req_alta_busqueda_saneamiento.png`](assets/recepcion_desginacion_req_alta_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla principal del módulo `BÚSQUEDA & SANEAMIENTO` en el sistema legacy:
  - En la parte superior se observa la barra de navegación por pestañas con las 8 etapas operativas de B&S, destacando activa en color magenta/morado la segunda pestaña: **`RECEPCIÓN Y DESIGNACIÓN DE SITIO`**.
  - Debajo figura el contenedor central con el subtítulo **`ASIGNAR REQUERIMIENTO DE ALTA`**.
  - En el primer bloque de campos se disponen en fila:
    1. Selector **`Flujo *`** con la opción `torrero` preseleccionada.
    2. Selector **`Tipo de construcción *`** con el placeholder `"Selecciona una opción"`.
    3. Selector dependiente **`Construcción *`** con el placeholder `"Selecciona una opción"`.
  - En el segundo bloque de ancho completo se ubica:
    4. Selector interactivo **`Razón Social de la Empresa *`** con el placeholder `"Selecciona una opción"`.
  - En la esquina inferior derecha se sitúa el botón primario **`GUARDAR`** en tono púrpura corporativo.
* **Comportamiento esperado en el nuevo sistema:** Mantener la distribución simplificada de controles utilizando componentes UI de Angular 17+ (Material Design / Tailwind), incorporando validación reactiva en línea, micro-interacciones de carga (Spinner en botón) y pre-consulta asíncrona del estado del Contrato Marco para alertar visualmente al usuario antes de que pulse el botón Guardar.

### Referencia Visual 02: Bandeja de Selección Previa de Requerimientos de Alta
* **Archivo local:** [`assets/listado_req_alta_busqueda_saneamiento.png`](assets/listado_req_alta_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Paso Previo Operativo]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la sub-pestaña `LISTADO DE REQUERIMIENTOS DE ALTA` de la Etapa 1 (`HU-SIT-045`), evidenciando las casillas de verificación (`Checkbox`) en la grilla y el botón de acción superior **`ASIGNAR SELECCIONADOS`**, mecanismo mediante el cual el Designador marca los requerimientos en estado `Por asignar` o `Trunco` y los transfiere a este formulario de designación.  
* **Comportamiento esperado en el nuevo sistema:** Garantizar la compatibilidad fluida entre la selección múltiple en grilla y la apertura modal o navegación hacia el formulario de designación, mostrando en el formulario una ficha resumen de los requerimientos que están siendo asignados en el lote actual.

---

## 7. Referencias Documentales y Trazabilidad

- **Flujo Oficial de Proceso Digitalizado:**  
  - Flujo específico de la etapa: `02_contexto/flujos/sites_inventory/recepcion_y_designacion.md` (`FLUJO-SIT-REC-DES`).  
  - Flujo macro E2E de Búsqueda y Saneamiento: `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`).
- **Glosario y Lenguaje Ubicuo (DDD):**  
  - Términos del Dominio Sites Inventory: `01_glosario/dominios/sites_inventory.md` (`Código de Seguimiento`, `CSA`, `CSR`, `TOR-COLO`, `TOR-NUEVO`, `Torrero`, `Contratista`, `Candidato`).  
  - Catálogo de Actores y Permisos RBAC: `01_glosario/dominios/usuarios.md` (Roles: `Designador`, `Administrador`, `DESPLIEGUE_MOVIL_CONTRATAS`; Permiso: `Asignar Req. Alta`).
- **Catálogo Oficial de Reglas de Negocio:**  
  - Reglas del Dominio Sites Inventory: `01_glosario/reglas_negocio/sites_inventory.md` (`RN-SIT-019`, `RN-SIT-025`, `RN-SIT-026`, `RN-SIT-027`, `RN-SIT-028`, `RN-SIT-029`).  
  - Reglas Transversales: `01_glosario/reglas_negocio/globales.md` (`RN-GLO-001`, `RN-GLO-002`, `RN-GLO-005`).
- **Épica Madre y Matriz Operacional:**  
  - Épica Madre: `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios).  
  - Macro-proceso SSOT: `HL-140` en `02_contexto/matriz_procesos_operaciones.csv`.  
  - Matriz del Dominio: Fila 46 (`HU-SIT-046`) en `02_contexto/matrices/matriz_sites_inventory.csv`.
- **Dependencias Funcionales Directas:**  
  - Pre-requisito 1: `HU-SIT-043` / `HU-SIT-044` (Creación individual de Requerimientos de Alta).  
  - Pre-requisito 2: `HU-SIT-045` (Bandeja de Gestión de Requerimientos de Alta y selección por lote).  
  - Pre-requisito 3: `HU-SIT-063` (Mantenimiento de Catálogos Maestros de B&S, Contratos Marco y Preciarios).  
  - Continuación: `HU-SIT-047` (Registro de Gestión de Búsqueda y propuesta técnica de campo).
- **Entorno Web Legacy Origen:**  
  - PATH Base: `search-sanitation/` (Sección: `/search-sanitation/` $\rightarrow$ Pestaña 2: `RECEPCIÓN Y DESIGNACIÓN DE SITIO`).
