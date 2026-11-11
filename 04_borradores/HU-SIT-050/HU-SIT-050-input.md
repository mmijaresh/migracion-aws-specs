---
id: HU-SIT-050
title: "Evaluación y Validación Técnica de Anteproyecto en Gestión de Proyecto"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-049
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-238
  - RN-SIT-239
  - RN-SIT-243
  - RN-SIT-244
  - RN-SIT-245
  - RN-GLO-002
  - RN-GLO-003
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

- **Código / ID de Historia:** `HU-SIT-050`  
  *(✅ Dato Entregado — correspondiente a la Fase 4.2 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el proceso macro `HL-140` y correlativa a `HU-SIT-049`).*
- **Título de la Historia:** Evaluación y Validación Técnica de Anteproyecto en Gestión de Proyecto  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-PROY` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 4: `Gestión de Proyecto` $\rightarrow$ Sub-pestaña `VALIDACIÓN` $\rightarrow$ Grilla de Proyectos y Paneles Laterales de Dictamen (`Aprobar`, `Observar`, `Truncar` y `Ver detalle`)  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Gestor de Proyecto / Evaluador Técnico de Planta Externa Integratel (`Gestor de Proyecto`, roles con permisos `Validar Anteproyecto`, `Designador` y `Administrador`)  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Acceder a la bandeja de Gestión de Proyecto dentro de la sub-pestaña `VALIDACIÓN`, consultar y filtrar la lista de candidatos asignados al Flujo Torrero cuyo expediente técnico de anteproyecto haya sido registrado por la empresa colaboradora (`HU-SIT-049`), abrir el modal de `Ver detalle` para inspeccionar y descargar los archivos técnicos vigentes (planos de arquitectura, checklist AP, fotomontaje y póliza), y evaluar el expediente mediante un menú de acciones contextuales con tres dictámenes posibles: **Aprobar** el anteproyecto con confirmación en modal para certificar la viabilidad de diseño y promover automáticamente el candidato hacia la Etapa 5 (`Gestión Administrativa`), **Observar** el anteproyecto registrando de forma obligatoria el motivo técnico para devolverlo a subsanación por la contrata torrera en la sub-pestaña `REGISTRO`, o **Truncar** el candidato registrando obligatoriamente la fecha y motivo de trunco para rechazarlo definitivamente pasando su macro-estado a `Trunco en B&S`  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Garantizar el cumplimiento riguroso de los estándares constructivos y de ingeniería de Telefónica / Integratel antes de iniciar gestiones municipales y contractuales, formalizar el circuito de control de calidad documental mediante decisiones auditables y trazables, y evitar sobrecostos o retrasos por expedientes defectuosos en etapas avanzadas de obra y licenciamiento  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 4.2: Evaluación y Validación Técnica de Anteproyecto en Gestión de Proyecto**, la cual culmina la Etapa 4 del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)** según se detalla en el flujo oficial `02_contexto/flujos/sites_inventory/gestion_proyecto.md` (`FLUJO-SIT-GES-PROY`). Representa la compuerta de aseguramiento de calidad técnica para los candidatos del **Flujo Torrero**:
  1. **Exclusividad para Flujo Torrero (`RN-SIT-239`):**
     - La bandeja de Gestión de Proyecto opera exclusivamente para candidatos bajo la modalidad Torrero. Los candidatos asignados a Contratistas omiten esta etapa y avanzan directamente a Licencias tras aprobar la búsqueda RF.
  2. **Acceso a la Sub-pestaña "VALIDACIÓN" y Filtros de Búsqueda:**
     - El evaluador técnico de Integratel selecciona la pestaña superior `GESTIÓN DE PROYECTO` y hace clic en la sub-pestaña **`VALIDACIÓN`** (seleccionada como activa).
     - La barra superior de filtros multicriterio permite refinar los registros por:
       - `Codigo Seguimiento`: Coincidencia parcial del código unívoco (ej. `CSA-TOR-COLO-2026&10-539-6` o `CSR-TOR-NUEVO-2026&10-702-2`).
       - `Nombre Estación`: Búsqueda por coincidencia en el nombre planificado de la estación (ej. `H_GOYENECHE`, `TITA_REEM`).
       - `Estado Anteproyecto`: Selector desplegable que permite filtrar por el estado de validación de la etapa (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`, `Por atender EECC`).
       - Botón `FILTRAR`: Ejecuta la consulta síncrona/reactiva actualizando la grilla paginada.
  3. **Grilla de Validación y Columnas Informativas:**
     - `Menú`: Botón de tres puntos (`⋮`) que contiene la opción **Ver Log**, la cual abre el diálogo modal de historial de acciones y auditoría para usuarios autorizados (Rol `Planificador` o `Administrador`).
     - `Código Seguimiento`: Identificador unívoco del candidato según la nomenclatura oficial (`RN-SIT-019`).
     - `Código Req. Alta`: Código de solicitud de alta origen (ej. `REQ-ALTA-PLAN-202511&13-539` o `REQ-ALTA-REUB-...`).
     - `Nombre de Estación`: Nombre oficial de la estación base celular.
     - `Tipo de estación`: Tipología de estación (`EBC` o `HBTS`).
     - `Empresa responsable`: Razón social de la contrata torrera responsable (ej. `SETELSAT CONSULTING S.A.C`, `SITES DEL PERU S.A.C`, `GLOBAL TOWER SITES PERÚ S.R.L.`, `ANDEAN TELECOM PARTNER`).
     - `Estado de req. alta`: Estado macro del requerimiento en B&S (`En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`).
     - `Estado Anteproyecto`: Columna combinada que muestra la etiqueta de estado de validación y, a su derecha, el botón de menú contextual (`⋮`) con las acciones habilitadas para el evaluador:
       - Etiqueta `VALIDADO`
       - Etiqueta `RECHAZADO`
       - Etiqueta `PENDIENTE VALIDACIÓN`
       - Etiqueta `DEVUELTO`
       - Etiqueta `POR ATENDER EECC`
  4. **Inspección Previa del Expediente (Acción "Ver detalle"):**
     - Al hacer clic en `Ver detalle`, se despliega el Panel lateral de consulta **`DETALLE`**, donde el evaluador revisa la cabecera del candidato, las observaciones previas si existieran, y el panel agrupador **`DATOS PROYECTO`** con botones de descarga directa (`ARCHIVO SUBIDO 🔗`) para los cuatro documentos del expediente: Archivo para Fotomontaje, Archivo de Anteproyecto, Archivo Checklist AP y Póliza de Seguro.
  5. **Compuertas de Dictamen Técnico (`RN-SIT-243` y `RN-SIT-244`):**
     - Desde el menú contextual de la columna `Estado Anteproyecto`, el evaluador puede accionar:
       - **Acción 1 — Aprobar:**
         - Habilitada **únicamente** cuando el candidato se encuentra en estado `Pendiente Validación`.
         - Abre el Diálogo modal de confirmación **`APROBAR`**, mostrando la cabecera del sitio y el mensaje de confirmación: *"¿Esta seguro que desea aprobar?"*.
         - Al pulsar el botón **Aceptar**, el sistema registra la aprobación, conmuta el estado de la etapa a **`Validado`**, actualiza el movimiento de seguimiento, promueve de forma automática el candidato hacia la Etapa 5 (`Gestión Administrativa` / `HU-SIT-051`), y emite la notificación Toast de éxito: *"Se Aprobo el anteproyecto con codigo: {seguimiento_codigo}"*.
       - **Acción 2 — Observar:**
         - Habilitada siempre que el estado de validación sea diferente de `Validado`.
         - Abre el Panel lateral **`OBSERVAR`**, mostrando la cabecera del sitio y el campo obligatorio `Observación` (con texto de ayuda *"Escriba aqui la observacion"*).
         - Al pulsar el botón **Registrar**, el sistema registra la observación en la bitácora histórica, conmuta el estado de validación a **`Devuelto`**, reactiva el formulario de atención en la sub-pestaña `REGISTRO` para que la contrata torrera pueda subsanar el expediente (`HU-SIT-049`), y emite la notificación Toast de éxito: *"Se devolvio el Anteproyecto con codigo: {seguimiento_codigo}"*.
         - ✅ **Confirmado por el analista funcional:** El evaluador de Integratel puede continuar registrando observaciones adicionales o complementarias sobre la misma versión del anteproyecto sin que la contrata torrera haya remitido obligatoriamente una nueva versión subsanada.
         - ✅ **Confirmado por el analista funcional:** La notificación de devolución/observación opera de forma reactiva y directa sobre la grilla en bandeja (tal cual el comportamiento del legacy As-Is), sin despacho de correos electrónicos externos a la empresa colaboradora.
       - **Acción 3 — Truncar:**
         - Habilitada cuando el estado de validación es diferente de `Validado` o aún no cuenta con validación posterior. Oculta si ya se encuentra en `Rechazado`.
         - Abre el Panel lateral **`TRUNCAR / RECHAZAR`**, mostrando la cabecera del sitio y los campos obligatorios: `Fecha Trunco` (selector interactivo de fecha) y `Motivo de trunco` (área de texto descriptivo con texto de ayuda *"Escriba aqui el Motivo de trunco"*).
         - ✅ **Confirmado por el analista funcional:** La selección de la `Fecha Trunco` es de rango temporal completamente libre (admite fechas pasadas o futuras según el criterio del gestor, preservando exactamente el comportamiento operativo del sistema legacy As-Is).
         - Al pulsar el botón **Registrar**, el sistema persiste la justificación en la bitácora de truncos, conmuta el estado de validación a **`Rechazado`**, cambia el macro-estado del requerimiento de alta a **`Trunco en B&S`**, desactiva operativamente el candidato y emite la notificación Toast de éxito: *"Se rechazo el anteproyecto con codigo: {seguimiento_codigo}"*.

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-049`: Registro del Expediente de Anteproyecto en Gestión de Proyecto, donde la Empresa Colaboradora Torrera completa la carga de los planos de anteproyecto y checklist AP suscrita en la sub-pestaña `REGISTRO` y pulsa "FINALIZAR", conmutando el estado a `Pendiente Validación` y habilitando el candidato para su revisión en esta historia (`HU-SIT-050`).

- **Paso posterior en la operación (✅ Entregado):**  
  - **En caso de Aprobación (`Validado`):** `HU-SIT-051`: Registro de Licencias Municipales, Ambientales y Declaración Jurada en Gestión Administrativa (Etapa 5 de B&S).
  - **En caso de Observación (`Devuelto`):** Retorna a `HU-SIT-049` en la sub-pestaña `REGISTRO` con el panel destacado de observaciones para que la contrata sustituya los archivos observados y vuelva a remitirlos a evaluación.
  - **En caso de Truncamiento (`Rechazado`):** El candidato finaliza su ciclo de vida en B&S de forma no exitosa (`Trunco en B&S`). El requerimiento queda habilitado para una eventual re-designación en `HU-SIT-046` si corresponde.

- **Premisa de Estado Operativo:**  
  Un requerimiento únicamente puede ser evaluado en la bandeja de Validación de Anteproyecto si cumple concurrentemente:
  1. El requerimiento se encuentra en la Etapa 4: `Gestión de Proyecto`.
  2. Corresponde estrictamente al **Flujo Torrero**.
  3. El usuario en sesión posee roles con permisos autorizados (`Validar Anteproyecto`, `Designador` o `Administrador`).
  4. Los candidatos con estado `Rechazado` tienen bloqueada cualquier acción posterior y ocultan el menú de opciones.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Búsqueda: Código Seguimiento** | Campo de texto | No | Permite filtrar por coincidencia parcial del código de seguimiento (ej. `CSA-TOR-COLO-`). | ✅ Dato entregado. |
| **Búsqueda: Nombre Estación** | Campo de texto | No | Permite filtrar por coincidencia textual en el nombre planificado de la estación base celular. | ✅ Dato entregado. |
| **Selector: Estado Anteproyecto** | Lista desplegable (Selector) | No | Permite filtrar por el estado de validación: *Pendiente Validación, Validado, Devuelto, Rechazado, Por atender EECC*. | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción principal | No | Ejecuta la consulta combinada aplicando los filtros sobre la grilla paginada. | ✅ Dato entregado. |
| **Columna Menú (⋮): Opción Ver Log** | Menú contextual desplegable | No | Disponible para usuarios con perfil Planificador o Administrador. Abre el diálogo modal con la bitácora de auditoría histórica del candidato. | ✅ Dato entregado. |
| **Columna Código Seguimiento** | Campo de solo lectura | **Sí** | Despliega el identificador unívoco asignado al candidato en el flujo B&S. | ✅ Dato entregado. |
| **Columna Código Req. Alta** | Campo de solo lectura | **Sí** | Despliega el código de la solicitud de alta origen vinculada al candidato. | ✅ Dato entregado. |
| **Columna Nombre de Estación** | Campo de solo lectura | **Sí** | Despliega el nombre oficial planificado de la estación base. | ✅ Dato entregado. |
| **Columna Tipo de estación** | Campo de solo lectura | **Sí** | Muestra la tipología de la estación (ej. `EBC`). | ✅ Dato entregado. |
| **Columna Empresa responsable** | Campo de solo lectura | **Sí** | Muestra la razón social de la contrata torrera responsable del candidato. | ✅ Dato entregado. |
| **Columna Estado de req. alta** | Campo de solo lectura | **Sí** | Despliega el macro-estado del requerimiento (`En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`). | ✅ Dato entregado. |
| **Etiqueta Estado Anteproyecto** | Etiqueta de estado | **Sí** | Muestra el estado actual de la etapa (Validado, Rechazado, Pendiente Validación, Devuelto, Por atender EECC). | ✅ Dato entregado. |
| **Menú contextual de Acciones (⋮)** | Botón de menú desplegable | **Sí** | Menú de 3 puntos ubicado al lado derecho de la etiqueta de estado. Despliega las acciones operativas según el estado del candidato. | ✅ Dato entregado. |
| **Opción: Ver detalle** | Elemento de menú contextual | **Sí** | Abre el panel lateral drawer de consulta `DETALLE` con vista de solo lectura y enlaces de descarga directa para todos los archivos del expediente. | ✅ Dato entregado. |
| **Opción: Aprobar** | Elemento de menú contextual | Condicional | Visible **únicamente** cuando el estado de validación es `Pendiente Validación`. Abre el diálogo modal de confirmación de aprobación. | ✅ Dato entregado. |
| **Modal Aprobar: Mensaje de confirmación** | Texto informativo de confirmación | **Sí** | Muestra la pregunta de confirmación: *"¿Esta seguro que desea aprobar?"* junto a la cabecera con los datos del sitio. | ✅ Dato entregado. |
| **Modal Aprobar: Botón Aceptar** | Botón de acción principal | **Sí** | Ejecuta la transacción de aprobación, conmuta el estado a `Validado`, promueve el candidato a Gestión Administrativa, emite Toast y refresca la grilla. | ✅ Dato entregado. |
| **Opción: Observar** | Elemento de menú contextual | Condicional | Visible siempre que el estado de validación no sea `Validado` ni `Rechazado`. Abre el panel lateral drawer de formulación de observaciones. Permite al evaluador continuar formulando observaciones adicionales sobre la misma versión del expediente sin requerir reenvío previo de la contrata. | ✅ Dato entregado y confirmado por el analista funcional. |
| **Panel Observar: Campo Observación** | Área de texto | **Sí** | Campo para ingresar la justificación técnica de devolución (con texto de ayuda *"Escriba aqui la observacion"*). Obligatorio. | ✅ Dato entregado y validado en la interfaz y servicio backend. |
| **Panel Observar: Botón Registrar** | Botón de acción principal | **Sí** | Persiste la observación en bitácora, conmuta el estado a `Devuelto`, reactiva el candidato en la sub-pestaña REGISTRO para la EECC y emite Toast reactivo en bandeja (sin correo saliente). | ✅ Dato entregado y confirmado por el analista funcional. |
| **Opción: Truncar** | Elemento de menú contextual | Condicional | Visible si el estado no es `Validado` ni `Rechazado`. Abre el panel lateral drawer de truncamiento de anteproyecto. | ✅ Dato entregado. |
| **Panel Truncar: Fecha Trunco** | Selector interactivo de fecha | **Sí** | Campo para seleccionar la fecha oficial del truncamiento. Obligatorio. La selección de fecha es libre (admite fechas pasadas o futuras tal cual el legacy As-Is). | ✅ Dato entregado y confirmado por el analista funcional. |
| **Panel Truncar: Motivo de trunco** | Área de texto | **Sí** | Campo para ingresar el motivo detallado de inviabilidad (con texto de ayuda *"Escriba aqui el Motivo de trunco"*). Obligatorio. | ✅ Dato entregado y validado en la interfaz y servicio backend. |
| **Panel Truncar: Botón Registrar** | Botón de acción principal | **Sí** | Persiste el trunco en bitácora, conmuta el estado a `Rechazado`, pasa el requerimiento a `Trunco en B&S` y emite Toast. | ✅ Dato entregado. |
| **Control de Paginación** | Barra de navegación de páginas | **Sí** | Muestra controles anterior/siguiente, número de página actual y total de registros (ej. `Página 1 de 64 de un total de 639`). | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - El registro y carga física inicial de los documentos del anteproyecto por parte de la empresa colaboradora torrera (alcance cubierto en `HU-SIT-049`).  
> - La tramitación, carga y revisión de licencias municipales, ambientales y declaraciones juradas (alcance de la Etapa 5: Gestión Administrativa en `HU-SIT-051`).  
> - La gestión y validación de requerimientos pertenecientes al Flujo Contratista (los cuales omiten estructuralmente la Etapa 4 de Anteproyecto según `RN-SIT-239`).  
> - La rectificación documental excepcional posterior a la aprobación definitiva del anteproyecto (alcance de `HU-SIT-062`).  
> - La re-designación o asignación de un nuevo candidato tras un truncamiento (alcance de `HU-SIT-046`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Estructura del Código de Seguimiento** | Todo candidato evaluado cuenta con un código de seguimiento unívoco con taxonomía `[Prefijo]-[Modalidad]-[Año&Mes]-[ID]-[Candidato]` (ej. `CSA-TOR-COLO-...`, `CSR-TOR-NUEVO-...`). | ✅ Validado. |
| **`RN-SIT-238`** | **Compuerta de Promoción según Workflow** | La Etapa 4: Gestión de Proyecto aplica exclusivamente para requerimientos asignados bajo la modalidad Flujo Torrero. | ✅ Validado. |
| **`RN-SIT-239`** | **Exclusividad de Etapa para Flujo Torrero** | Los candidatos de empresas contratistas omiten esta etapa y no son listados en la bandeja de validación de proyectos. | ✅ Validado. |
| **`RN-SIT-243`** | **Evaluación Técnica de Anteproyecto y Dictámenes Operativos** | El Gestor de Proyecto de Integratel dispone de 3 decisiones operativas en la sub-pestaña `VALIDACIÓN`: **1) Aprobar (`Validado`):** Valida el diseño técnico y promueve el candidato a Gestión Administrativa; **2) Observar (`Devuelto`):** Exige motivo de observación y reactiva el formulario en REGISTRO para la EECC, permitiendo ingresar observaciones sucesivas sobre la misma versión del anteproyecto; **3) Truncar (`Rechazado`):** Exige motivo y fecha de trunco (con selección de fecha libre), conmutando el requerimiento a `Trunco en B&S`. Las notificaciones operan de forma reactiva en bandeja sin envío de correo electrónico. | ✅ Validado y confirmado por el analista funcional. |
| **`RN-SIT-244`** | **Matriz de Disponibilidad de Acciones según Estado de Validación** | Las acciones del menú contextual de cada fila se habilitan según el estado actual: `Ver detalle` siempre activo; `Aprobar` únicamente en `Pendiente Validación`; `Observar` en estados distintos de `Validado`, permitiendo re-observar aun sin nueva versión enviada; `Truncar` en estados distintos de `Validado`. Si el candidato ya está `Rechazado`, el menú se oculta impidiendo acciones adicionales. | ✅ Validado y confirmado por el analista funcional. |
| **`RN-SIT-245`** | **Promoción Automática hacia Etapa 5 (Gestión Administrativa)** | Al registrarse la aprobación del anteproyecto, el sistema genera automáticamente el avance de etapa hacia Gestión Administrativa, habilitando de inmediato el acceso a la sub-pestaña de Licencias (`HU-SIT-051`). | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Autorización RBAC** | La ejecución de los dictámenes de aprobación, observación o truncamiento exige credenciales válidas con roles que posean el permiso `Validar Anteproyecto`, perfil `Designador` o `Administrador`. | ✅ Validado. |
| **`RN-GLO-003`** | **Trazabilidad y Bitácora de Auditoría** | Toda acción de dictamen registra el usuario en sesión, fecha y hora, tipo de validación (`ValidaAnteproyecto`) y detalle explicativo en la bitácora de observaciones o bitácora de truncos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito de Aprobación:** `MSG-SIT-SUC-021`  
  *Texto oficial:* *"Se Aprobo el anteproyecto con codigo: {seguimiento_codigo}"*  
  *(Notificación Toast de éxito emitida tras confirmar la aprobación técnica del expediente).*
- **Mensaje de Éxito de Devolución (Observación):** `MSG-SIT-SUC-022`  
  *Texto oficial:* *"Se devolvio el Anteproyecto con codigo: {seguimiento_codigo}"*  
  *(Notificación Toast de éxito emitida tras registrar la observación y devolver el expediente a la EECC).*
- **Mensaje de Éxito de Truncamiento (Rechazo):** `MSG-SIT-SUC-023`  
  *Texto oficial:* *"Se rechazo el anteproyecto con codigo: {seguimiento_codigo}"*  
  *(Notificación Toast de éxito emitida tras registrar el truncamiento y conmutar el estado a Trunco en B&S).*
- **Mensaje de Confirmación (Modal):**  
  *Texto oficial:* *"¿Esta seguro que desea aprobar?"*  
  *(Pregunta modal mostrada en el Diálogo `APROBAR` previa a la confirmación de la aprobación técnica).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-025`: *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*  
    *(Emitido en el Panel `TRUNCAR / RECHAZAR` si se intenta guardar sin haber seleccionado la fecha de trunco).*
  - `MSG-SIT-ERR-026`: *"Porfavor ingrese el motivo de trunco"*  
    *(Emitido en el Panel `TRUNCAR / RECHAZAR` si el campo de motivo de trunco se encuentra vacío).*
  - `MSG-SIT-ERR-027`: *"Por favor ingrese la observación técnica."*  
    *(Emitido en el Panel `OBSERVAR` si se intenta registrar la devolución con el campo de texto vacío).*
  - `MSG-SIT-ERR-005`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Mensaje Toast genérico emitido ante fallas de red, timeout o errores internos del servidor).*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-046`: *"El candidato {seguimiento_codigo} no se encuentra en estado Pendiente Validación y no puede ser aprobado directamente."*  
    *(Recomendado para proteger el backend frente a concurrencia si otro usuario modificó el estado paralelamente).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Gestión de Proyecto (Grilla de Sub-pestaña VALIDACIÓN)
* **Archivo local:** [`assets/listado_validacion_gestion_proyecto_busqueda_saneamiento.png`](assets/listado_validacion_gestion_proyecto_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla principal de `GESTIÓN DE PROYECTO` con el paso 4 destacado en el indicador de etapas superior. Presenta las dos sub-pestañas operativas: `REGISTRO` y `VALIDACIÓN` (esta última seleccionada como activa). Debajo se ubica la barra de filtros multicriterio (`Codigo Seguimiento`, `Nombre Estación`, `Estado Anteproyecto` y botón `FILTRAR`), seguida de la grilla paginada con las columnas `Menú` (⋮), `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC`), `Empresa responsable`, `Estado de req. alta` (`En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`) y la columna `Estado Anteproyecto` exhibiendo las etiquetas de estado (`VALIDADO` y `RECHAZADO`) con el botón de menú contextual (`⋮`) contiguo. En la parte inferior se aprecia el paginador (`Página 1 de 64 de un total de 639`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma estructura informativa en la interfaz web, integrando paginación reactiva, ordenamiento por columnas y filtros combinados asíncronos.

### Referencia Visual 02: Diálogo Modal de Confirmación de Aprobación de Anteproyecto
* **Archivo local:** [`assets/modal_formulario_aprobar_busqueda_saneamiento.png`](assets/modal_formulario_aprobar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el diálogo modal de confirmación `APROBAR`. En la cabecera presenta el contenedor enmarcado con el código de seguimiento, nombre de estación y estado de validación. Debajo exhibe la pregunta de confirmación formal en tipografía destacada: *"¿Esta seguro que desea aprobar?"*, y el botón principal **`Aceptar`** con estado de carga (indicador de espera) durante el procesamiento.
* **Comportamiento esperado en el nuevo sistema:** Implementar diálogo modal de confirmación con doble verificación accesible y confirmación mediante atajos de teclado (`Enter` / `Esc`).

### Referencia Visual 03: Panel Lateral de Devolución con Observaciones Técnicas
* **Archivo local:** [`assets/modal_formulario_observar_busqueda_saneamiento.png`](assets/modal_formulario_observar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral drawer `OBSERVAR`. Presenta la cabecera con los datos informativos del sitio y el bloque de captura con el campo etiquetado **`Observacion`**, con el texto de ayuda *"Escriba aqui la observacion"*. En la sección inferior se visualiza el botón principal **`Registrar`**.
* **Comportamiento esperado en el nuevo sistema:** Incluir contador interactivo de caracteres (máx. 500 caracteres), validación reactiva de texto requerido y tipografía legible.

### Referencia Visual 04: Panel Lateral de Truncamiento y Rechazo Definitivo
* **Archivo local:** [`assets/modal_formulario_truncar_busqueda_saneamiento.png`](assets/modal_formulario_truncar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral drawer `TRUNCAR / RECHAZAR`. Exhibe la cabecera con el código y nombre del candidato, seguido del campo de selección de fecha **`Fecha Trunco`** (calendario desplegable) y el campo de texto multilínea **`Motivo de trunco`** (con texto de ayuda *"Escriba aqui el Motivo de trunco"*). En la parte inferior se ubica el botón principal **`Registrar`**.
* **Comportamiento esperado en el nuevo sistema:** Mantener el selector de fecha con selección temporal libre tal cual el sistema legacy As-Is, validando el ingreso obligatorio de la fecha y de la justificación técnica de trunco.

### Referencia Visual 05: Modal de Consulta y Descarga de Expediente (Vista DETALLE)
* **Archivo local:** [`assets/gestion_proyecto_modal_detalle_busqueda_saneamiento.png`](assets/gestion_proyecto_modal_detalle_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el diálogo modal centrado `DETALLE` accesible desde la opción `Ver detalle`. Presenta la cabecera con código de seguimiento, nombre de estación y etiqueta de estado. En la sección inferior despliega el contenedor **`DATOS PROYECTO`** con los cuatro entregables técnicos y sus enlaces de descarga directa **`ARCHIVO SUBIDO 🔗`** para descargar el Fotomontaje, los Planos de Anteproyecto, el Checklist AP y la Póliza de Seguro.
* **Comportamiento esperado en el nuevo sistema:** Visor de documentos integrado para previsualización inmediata en navegador sin forzar la descarga de archivos `.pdf`.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `searchsanitation/project-management`  
- **Jira / Ticket Origen:** `REQ-BYS-050 / JIRA-SIT-050`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo Oficial de Proceso Asociado:** [`02_contexto/flujos/sites_inventory/gestion_proyecto.md`](../../02_contexto/flujos/sites_inventory/gestion_proyecto.md) (`FLUJO-SIT-GES-PROY`) y flujo macro [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).  
- **Glosario y Reglas de Negocio Oficiales:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md).  
- **Épica Madre de Descomposición:** Ficha Maestra de Descomposición `HL-SIT-003` (proceso macro `HL-140` en `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_sites_inventory.csv`).

