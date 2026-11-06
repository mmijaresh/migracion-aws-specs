---
id: HU-SIT-049
title: "Registro de Expediente de Anteproyecto en Gestión de Proyecto (Exclusivo Flujo Torrero)"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-048
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-238
  - RN-SIT-239
  - RN-SIT-240
  - RN-SIT-241
  - RN-SIT-242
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

- **Código / ID de Historia:** `HU-SIT-049`  
  *(✅ Dato Entregado — correspondiente a la Fase 4.1 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el proceso macro `HL-140`).*
- **Título de la Historia:** Registro de Expediente de Anteproyecto en Gestión de Proyecto (Exclusivo Flujo Torrero)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-BYS` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 4: `Gestión de Proyecto` $\rightarrow$ Sub-pestaña `REGISTRO` $\rightarrow$ Formulario Lateral Drawer `ATENDER`  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Técnico / Diseñador de Empresa Colaboradora Torrero (`Torrero`, roles con permisos `Registrar Anteproyecto` y `Editar Anteproyecto`)  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Acceder a la bandeja de Gestión de Proyecto dentro de la sub-pestaña `REGISTRO`, filtrar y localizar los requerimientos asignados bajo la modalidad de flujo Torrero que hayan superado la validación de búsqueda y cuenten con sus celdas físicas registradas (`HU-SIT-048`), abrir el formulario lateral Drawer de atención para registrar o actualizar el expediente técnico de anteproyecto cargando de forma mandatoria el **Archivo de Anteproyecto** (planos de arquitectura y distribución) y el **Archivo Checklist AP** (lista de verificación de diseño suscrita), así como de forma complementaria el **Archivo para Fotomontaje** (simulación paisajística) y la **Póliza de Seguro** (cobertura de riesgos); validar formatos permitidos y tamaño máximo (10 MB), visualizar el historial de observaciones técnicas en caso el candidato haya sido devuelto previamente por Integratel para su subsanación, pulsar el botón primario **FINALIZAR** para remitir el expediente a revisión conmutando su estado a `Pendiente Validación` y bloqueando la edición concurrente, y contar con un modal de consulta de **Detalle** para inspeccionar y descargar directamente los archivos vigentes del expediente  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Garantizar la entrega formal, estructurada y verificable de la documentación arquitectónica y de ingeniería de las nuevas estaciones antes de iniciar los trámites de licencias municipales y saneamiento contractual, asegurar el cumplimiento estricto de las directrices constructivas corporativas de Telefónica / Integratel, y agilizar el circuito de subsanación de observaciones técnicas entre la empresa colaboradora y los evaluadores de planta externa  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 4.1: Registro de Expediente de Anteproyecto en Gestión de Proyecto**, la cual forma parte del ciclo de vida integral de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)** y cuya especificación detallada de proceso se encuentra en `02_contexto/flujos/sites_inventory/gestion_proyecto.md` (`FLUJO-SIT-GES-PROY`). Constituye el hito mandatorio de ingeniería de detalle y diseño arquitectónico para las empresas colaboradoras que operan bajo el **Flujo Torrero**:
  1. **Exclusividad Operativa de la Etapa para Flujo Torrero (`RN-SIT-239`):**
     - La etapa de `Gestión de Proyecto` aplica con carácter exclusivo a candidatos asignados bajo la modalidad o flujo **Torrero** (`workflow_id == 1`).
     - Los candidatos asignados a Contratistas (`workflow_id == 2`) omiten de forma automática esta etapa tras la aprobación de búsqueda en `HU-SIT-048` e ingresan directamente a la Etapa 5 (`Gestión Administrativa` en `HU-SIT-051`), por lo que no figuran en esta bandeja.
  2. **Acceso a la Sub-pestaña "REGISTRO" y Filtros de Búsqueda:**
     - El personal técnico de la Empresa Colaboradora Torrera accede al módulo `Busqueda & Saneamiento` y selecciona la pestaña superior `GESTIÓN DE PROYECTO` (Etapa 4 de 8, destacada en color rosa).
     - Por defecto se ubica en la sub-pestaña **`REGISTRO`** (destacada en color morado claro), la cual presenta una barra de filtros multicriterio:
       - `Codigo Seguimiento`: Búsqueda por coincidencia textual del código unívoco asignado (ej. `CSA-TOR-COLO-2026&10-539-6` o `CSR-TOR-NUEVO-...`).
       - `Nombre Estación`: Búsqueda por nombre planificado de la estación.
       - `Estado Anteproyecto`: Lista desplegable para filtrar por el estado de validación de la etapa (`Pendiente Validación` [id 1], `Validado` [id 2], `Devuelto` [id 3], `Rechazado` [id 4], `Por atender EECC` [id 5]).
       - Botón `FILTRAR`: Ejecuta la consulta síncrona/reactiva actualizando la grilla paginada.
  3. **Grilla Operativa de Proyectos y Leyenda de Estados:**
     - La grilla despliega las siguientes columnas informativas:
       - `Menú`: Icono de tres puntos (`⋮`) que ofrece acceso al log histórico de la estación.
       - `Código Seguimiento`: Identificador unívoco del candidato según taxonomía oficial (`RN-SIT-019`).
       - `Código Req. Alta`: Código de la solicitud de alta origen (ej. `REQ-ALTA-PLAN-...` o `REQ-ALTA-REUB-...`).
       - `Nombre de Estación`: Nombre oficial de la estación base celular.
       - `Tipo de estación`: Tipología de estación (`EBC` o `HBTS`).
       - `Empresa responsable`: Razón social de la contrata torrera asignada (ej. `ATC SITIOS DEL PERU S.R.L.`, `SITES DEL PERU S.A.C.`, `GLOBAL TOWER SITES PERÚ S.R.L.`, `SETELSAT CONSULTING S.A.C.`).
       - `Estado de req. alta`: Estado macro del requerimiento en B&S (`En Proceso B&S`, `Finalizado B&S`, etc.).
       - `Anteproyecto`: Indicador visual (círculo de color o icono de documento) que refleja el estado de avance documental.
       - `Columna de Acciones`: Botón interactivo con icono de lápiz / atención para abrir el Drawer lateral.
     - Encima de la grilla se ubica la barra de leyendas de estado con sus colores oficiales:
       - `PENDIENTE VALIDACIÓN`: Badge ámbar (id 1).
       - `VALIDADO`: Badge verde / teal (id 2).
       - `DEVUELTO`: Badge índigo / morado (id 3).
       - `RECHAZADO`: Badge rojo (id 4).
       - `POR ATENDER EECC`: Badge gris (id 5).
  4. **Formulario Lateral Drawer "ATENDER":**
     - Al pulsar el botón de acción sobre una fila editable, se despliega el Drawer lateral derecho con título **`ATENDER`** y botón de cierre (`✕`):
     - **Cabecera Informativa (SearchSanitationDetailsHeader1):**
       - Muestra en contenedores destacados enmarcados: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` (con su chip de color respectivo).
     - **Contenedor Reactivo "OBSERVACIONES" (`RN-SIT-242`):**
       - Si el candidato se encuentra en estado `Devuelto` (id 3), se renderiza de forma obligatoria en la parte superior el contenedor enmarcado **`OBSERVACIONES`**.
       - Despliega el listado cronológico de observaciones técnicas registradas por el Validador de Integratel (`Observación N° {i}` con su texto explicativo), permitiendo al técnico conocer con exactitud qué corregir en el expediente.
     - **Bloque de Carga de Archivos "DATOS":**
       - Contenedor enmarcado que agrupa los 4 componentes de carga documental:
         1. `Archivo para Fotomontaje`: Uploader opcional para simulación gráfica de impacto y mimetizado. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máx.: 10 MB. Si ya existe un archivo cargado, renderiza el botón de descarga directa para inspección.
         2. `Archivo de anteproyecto *`: Uploader **estrictamente obligatorio** en el registro inicial. Corresponde a los planos de arquitectura y diseño estructural. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máx.: 10 MB. Si ya existe un archivo cargado, renderiza el botón de descarga.
         3. `Archivo checklist AP *`: Uploader **estrictamente obligatorio** en el registro inicial. Lista de verificación formal de anteproyecto. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máx.: 10 MB. Si ya existe un archivo cargado, renderiza el botón de descarga.
         4. `Poliza de Seguro`: Uploader opcional para la póliza de seguro de riesgos / responsabilidad civil. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máx.: 10 MB. Si ya existe un archivo cargado, renderiza el botón de descarga.
  5. **Acción de Guardado y Transición de Estados (`RN-SIT-241`):**
     - Botón primario inferior derecho: **`FINALIZAR`** (color morado corporativo).
     - Al hacer clic, el cliente valida síncronamente que los archivos obligatorios (`Archivo de anteproyecto *` y `Archivo checklist AP *`) se encuentren adjuntos, que cumplan las extensiones autorizadas y no superen 10 MB.
     - Si la validación es satisfactoria, se muestra estado de carga (spinner), se envían los archivos mediante multipart/form-data y, tras confirmación del backend:
       - El estado de validación de la etapa conmuta inmediatamente a **`Pendiente Validación`** (`id_estado_validacion = 1`).
       - Se emite notificación Toast de confirmación: *"Los datos se han guardado correctamente."*.
       - Se emite notificación de sistema: *"Anteproyecto pendiente de validacion: Se registro la informacion de {seguimiento_codigo}"*.
       - El botón "FINALIZAR" queda inhabilitado (`disabled = true`) y el formulario se bloquea para impedir modificaciones concurrentes mientras dure la evaluación técnica en `HU-SIT-050`.
       - El Drawer lateral se cierra y la grilla de la sub-pestaña `REGISTRO` se actualiza automáticamente.
  6. **Modal de Consulta "DETALLE":**
     - Accesible desde el menú de opciones o la columna de estado para consultar el expediente vigente sin abrir el modo de edición.
     - Modal centrado titulado **`DETALLE`** con botón de cierre (`✕`):
       - Cabecera: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` (Chip de estado).
       - Si aplica: panel `OBSERVACIONES` con el historial registrado.
       - Sección **`DATOS PROYECTO`**: Grilla de 4 bloques que muestran el nombre del documento (`Archivo de Fotomontaje`, `Archivo de Anteproyecto`, `Archivo Checklist AP`, `Archivo Poliza de Seguro`) y, cuando un archivo está registrado, un botón interactivo en color celeste con icono de enlace **`ARCHIVO SUBIDO 🔗`** que permite la descarga inmediata del archivo físico. Si un archivo opcional no fue adjuntado, se visualiza en blanco sin botón.

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-048`: Aprobación técnica de la propuesta de Búsqueda RF en la Etapa 3 por el Especialista de Integratel, generación automática del Código Único en el inventario general y registro de sectores y celdas físicas para cada tecnología y frecuencia. Una vez concluido el registro de celdas, el sistema verifica que el requerimiento pertenece al Flujo Torrero (`workflow_id == 1`) y crea automáticamente el movimiento hacia la Etapa 4 (`Gestión de Proyecto`), habilitando el candidato en la sub-pestaña `REGISTRO` con estado inicial `Por atender EECC` (o pendiente de validación).

- **Paso posterior en la operación (✅ Entregado):**  
  `HU-SIT-050`: Evaluación y Validación Técnica de Anteproyecto en Gestión de Proyecto, donde el Gestor de Proyecto de Integratel accede a la sub-pestaña `VALIDACIÓN`, inspecciona el expediente técnico cargado y emite su dictamen:
  - Si **Aprueba (`Validado`)**: Promueve el candidato a la Etapa 5: `Gestión Administrativa` (`HU-SIT-051`), habilitando la gestión de Licencias Municipales, Ambientales y Declaración Jurada.
  - Si **Observa (`Devuelto`)**: Registra la justificación en bitácora, retornando el requerimiento a la sub-pestaña `REGISTRO` para su subsanación en esta historia (`HU-SIT-049`).
  - Si **Trunca (`Trunco en B&S`)**: Registra motivo y fecha de trunco, dando por finalizado el candidato de forma no exitosa.

- **Premisa de Estado Operativo:**  
  Un requerimiento de alta únicamente puede ser atendido o editado en el formulario de Anteproyecto si cumple concurrentemente:
  1. El requerimiento se encuentra en la Etapa 4: `Gestión de Proyecto`.
  2. Corresponde estrictamente al **Flujo Torrero** (`workflow_id == 1`).
  3. Está asignado a la Empresa Colaboradora Torrera del usuario en sesión (`visibleForUser`).
  4. Su estado de validación de anteproyecto es editable (`Por atender EECC` [id 5] o `Devuelto` [id 3]). Si ya se encuentra en `Pendiente Validación` [id 1], `Validado` [id 2] o `Rechazado` [id 4], los controles de edición y el botón de guardado permanecen bloqueados.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Búsqueda: Código Seguimiento** | Input de texto plano | No | Permite filtrar los registros de la grilla por coincidencia parcial del código de seguimiento (ej. `CSA-TOR-`). | ✅ Dato entregado. |
| **Búsqueda: Nombre Estación** | Input de texto plano | No | Permite filtrar por texto coincidente en el nombre planificado de la estación base. | ✅ Dato entregado. |
| **Selector: Estado Anteproyecto** | Select desplegable | No | Permite filtrar por estado de validación: *Pendiente Validación, Validado, Devuelto, Rechazado, Por atender EECC*. | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón secundario / acción | No | Ejecuta la consulta síncrona/reactiva aplicando los filtros combinados sobre la grilla. | ✅ Dato entregado. |
| **Columna Acciones: Botón Atender** | Botón icono (Lápiz) en grilla | **Sí** | Despliega el Drawer lateral `ATENDER` cargando la información técnica del candidato seleccionado. | ✅ Dato entregado. |
| **Cabecera: Código Seguimiento** | Label / Contenedor solo lectura | **Sí** | Muestra el código de seguimiento del candidato (ej. `CSR-TOR-NUEVO-2026&10-702-2`). Solo lectura. | ✅ Dato entregado. |
| **Cabecera: Nombre de Estación** | Label / Contenedor solo lectura | **Sí** | Muestra el nombre asignado a la estación (ej. `TITA_REEM`, `H_GOYENECHE`). Solo lectura. | ✅ Dato entregado. |
| **Cabecera: Estado Validación** | Chip / Badge visual | **Sí** | Muestra el estado actual con su color distintivo (Ámbar, Verde, Índigo, Rojo, Gris). Solo lectura. | ✅ Dato entregado. |
| **Panel OBSERVACIONES** | Contenedor enmarcado / Alerta | Condicional | Se visualiza **únicamente** si el estado de validación es `Devuelto` (id 3). Lista las observaciones registradas por Integratel. | ✅ Dato entregado. |
| **Archivo para Fotomontaje** | Uploader de Archivo / Input File | No | Permite adjuntar la simulación de impacto visual y mimetizado. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx. 10 MB. Muestra botón de descarga si ya existe archivo. | ✅ Dato entregado: Se mantiene estrictamente opcional tal cual el legacy As-Is. |
| **Archivo de anteproyecto \*** | Uploader de Archivo / Input File | **Sí** | **Obligatorio en registro inicial.** Carga de planos de arquitectura y distribución de anteproyecto. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx. 10 MB. Muestra botón de descarga si ya existe archivo. | ✅ Dato entregado y validado en Yup y backend. |
| **Archivo checklist AP \*** | Uploader de Archivo / Input File | **Sí** | **Obligatorio en registro inicial.** Carga de la lista de verificación de anteproyecto suscrita. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx. 10 MB. Muestra botón de descarga si ya existe archivo. | ✅ Dato entregado y validado en Yup y backend. |
| **Poliza de Seguro** | Uploader de Archivo / Input File | No | Permite adjuntar la póliza de seguro de riesgos / responsabilidad civil. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx. 10 MB. Muestra botón de descarga si ya existe archivo. | ✅ Dato entregado: Se mantiene estrictamente opcional tal cual el legacy As-Is. |
| **Botones de Descarga en Formulario** | Botón icono (Descarga) | No | Si el archivo ya se encuentra cargado, permite descargarlo directamente en una pestaña nueva para su verificación. | ✅ Dato entregado. |
| **Botón FINALIZAR** | Botón Primario (Submit) | **Sí** | Ejecuta la validación de archivos, envía el payload multipart directamente (sin modal de confirmación intermedia, tal cual el legacy As-Is), conmuta el estado a `Pendiente Validación`, bloquea el formulario y emite Toast. | ✅ Dato entregado. |
| **Modal DETALLE (Vista de Consulta)** | Modal emergente de lectura | No | Permite visualizar la cabecera, observaciones y botones `ARCHIVO SUBIDO 🔗` para descargar cualquier entregable vigente. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - La evaluación técnica, aprobación, formulación de observaciones y rechazo/trunco del anteproyecto (alcance exclusivo del Gestor de Proyecto de Integratel en `HU-SIT-050`).  
> - La tramitación, carga y revisión de licencias municipales, ambientales y declaraciones juradas (alcance de la Etapa 5: Gestión Administrativa en `HU-SIT-051`).  
> - La gestión de requerimientos pertenecientes al Flujo Contratista (los cuales omiten estructuralmente la Etapa 4 según `RN-SIT-239`).  
> - El motor de importación o carga masiva de expedientes de anteproyecto mediante plantillas Excel (alcance de `HU-SIT-061`).  
> - La rectificación documental excepcional posterior a la aprobación definitiva del anteproyecto (alcance de `HU-SIT-062`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Estructura del Código de Seguimiento** | Todo candidato asociado al flujo Torrero cuenta con un código de seguimiento unívoco con taxonomía `[Prefijo]-[Modalidad]-[Año&Mes]-[ID]-[Candidato]` (ej. `CSA-TOR-COLO-...`, `CSR-TOR-NUEVO-...`). | ✅ Validado. |
| **`RN-SIT-020`** | **Comportamiento Reactivo por Estado de Req. Alta** | El requerimiento se mantiene en macro-estado `En Proceso B&S`, con el Código Único creado en estado Inactivo e Inoperativo en el maestro de inventario. | ✅ Validado. |
| **`RN-SIT-238`** | **Compuerta de Promoción según Workflow** | La Etapa 4: Gestión de Proyecto se habilita e inicializa automáticamente tras aprobar la búsqueda RF únicamente cuando `workflow_id == 1` (Flujo Torrero). | ✅ Validado. |
| **`RN-SIT-239`** | **Exclusividad de Etapa para Flujo Torrero** | Los candidatos asignados a Contratistas (`workflow_id == 2`) omiten la etapa de anteproyecto y avanzan directo a Licencias (`HU-SIT-051`). La bandeja de Gestión de Proyecto filtra y excluye candidatos que no pertenezcan a empresas torreras. | ✅ Validado. |
| **`RN-SIT-240`** | **Composición del Expediente de Anteproyecto y Obligatoriedad** | El registro inicial exige de forma obligatoria adjuntar `Archivo de anteproyecto *` y `Archivo checklist AP *`. Los archivos `Archivo para Fotomontaje` y `Poliza de Seguro` son opcionales. Todos deben cumplir: formatos `.pdf, .doc, .docx, .xls, .xlsx` y tamaño máx. de 10 MB (10,485,760 bytes). De incumplirse, el sistema bloquea el guardado emitiendo `MSG-SIT-ERR-020`, `MSG-SIT-ERR-021` o `MSG-SIT-ERR-022`. | ✅ Validado: Se confirmó que Fotomontaje y Póliza de Seguro se mantienen estrictamente opcionales tal cual el legacy As-Is. |
| **`RN-SIT-241`** | **Transición a Pendiente Validación y Bloqueo de Reenvío** | Al pulsar "FINALIZAR", los archivos se transfieren al repositorio seguro, el estado conmuta a `Pendiente Validación` (id 1, ámbar), el botón "FINALIZAR" se deshabilita y se emite notificación Toast. No se permiten reenvíos ni ediciones hasta que Integratel dictamine en `HU-SIT-050`. | ✅ Validado. |
| **`RN-SIT-242`** | **Subsanación Reactiva de Expediente Observado** | Si el anteproyecto es devuelto (`Devuelto` / id 3, índigo), el formulario en `REGISTRO` se reactiva para la EECC, muestra el panel destacado de `OBSERVACIONES` con el historial registrado y permite sustituir los archivos observados para remitirlos nuevamente a revisión. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | La invocación a los servicios de guardado y consulta exige token JWT válido con roles que contengan permisos `Registrar Anteproyecto` y `Editar Anteproyecto`. Las contratas solo operan sitios asignados a su titularidad (`visibleForUser`). | ✅ Validado. |
| **`RN-GLO-004`** | **Estándar de Archivos y Límites de Carga** | Ningún archivo puede superar los 10 MB ni contener extensiones ejecutables o no autorizadas por el CoE de Seguridad. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SIT-SUC-020`  
  *Texto oficial:* *"Los datos se han guardado correctamente."*  
  *(Notificación Toast en color verde emitida tras persistir con éxito los archivos del anteproyecto).*
- **Notificación Emergente de Sistema (ToastNotify):**  
  *Texto oficial:* *"Anteproyecto pendiente de validación: Se registró la información de {seguimiento_codigo}"*  
  *(Notificación contextual persistente que confirma la transición exitosa de estado de la etapa).*
- **Notificación de Descarga Exitosa:**  
  *Texto oficial:* *"Se descargó el archivo."*  
  *(Emitida al hacer clic sobre los enlaces de descarga en el formulario o modal de detalle).*
- **Mensaje de Confirmación (Modal):** No Aplica  
  *(✅ Confirmado por el analista funcional: La acción de guardado se ejecuta directamente al pulsar el botón "FINALIZAR" sin modal de confirmación intermedia, preservando exactamente el comportamiento operativo del sistema legacy As-Is).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-020`: *"Por favor cargue/suba su archivo."*  
    *(Emitido bajo los controles obligatorios `Archivo de anteproyecto *` o `Archivo checklist AP *` cuando se intenta enviar el formulario sin haber adjuntado el documento).*
  - `MSG-SIT-ERR-021`: *"Formato no soportado. Formatos admitidos: .pdf, .doc, .docx, .xls, .xlsx."*  
    *(Emitido de forma reactiva si el usuario selecciona un archivo con extensión no autorizada).*
  - `MSG-SIT-ERR-022`: *"El archivo es muy grande. El tamaño máximo permitido es 10 MB."*  
    *(Emitido si cualquiera de los archivos adjuntos supera los 10,485,760 bytes).*
  - `MSG-SIT-ERR-005`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Mensaje Toast genérico de control ante fallas de conectividad o error inesperado de servidor).*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-045`: *"El requerimiento {seguimiento_codigo} ya se encuentra en estado Pendiente Validación y no admite modificaciones hasta que concluya la revisión."*  
    *(Recomendado para proteger el backend ante intentos de edición concurrente).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is de Registro / Atención de Anteproyecto (Drawer Lateral)
* **Archivo local:** [`assets/gestion_proyecto_formulario_registro_busqueda_saneamiento.png`](assets/gestion_proyecto_formulario_registro_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el Drawer lateral derecho **`ATENDER`** desplegado sobre la grilla de proyectos. En la parte superior exhibe la cabecera con tres cajas enmarcadas: `CODIGO SEGUIMIENTO` (`CSR-TOR-NUEVO-2026&10-702-2`), `NOMBRE DE ESTACIÓN` (`TITA_REEM`) y `ESTADO VALIDACIÓN` (caja de estado). Debajo se ubica la sección **`DATOS`** con los cuatro controles de carga documental: `Archivo para Fotomontaje`, `Archivo de anteproyecto *` (con asterisco de obligatoriedad), `Archivo checklist AP *` (con asterisco de obligatoriedad) y `Poliza de Seguro`, cada uno indicando `[Seleccionar archivo] Ningún archivo seleccionado (.pdf, .doc, .docx, .xls, .xlsx) (10MB máx)`. En la esquina inferior derecha se visualiza el botón primario morado **`FINALIZAR`**.
* **Comportamiento esperado en el nuevo sistema:** Mantener la experiencia limpia en Angular 17+, integrando validación reactiva de archivos en línea, indicadores de progreso de carga y previsualización de documentos.

### Referencia Visual 02: Bandeja de Gestión de Proyecto (Grilla de Sub-pestaña REGISTRO)
* **Archivo local:** [`assets/gestion_proyecto_listado_registro_busqueda_saneamiento.png`](assets/gestion_proyecto_listado_registro_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla principal de `GESTIÓN DE PROYECTO` con el paso 4 resaltado en el stepper horizontal superior. Presenta las dos sub-pestañas: `REGISTRO` (activa en morado) y `VALIDACIÓN`. Debajo se ubican los campos de filtro (`Codigo Seguimiento`, `Nombre Estación`, `Estado Anteproyecto` y botón `FILTRAR`), la barra de leyenda de estados (`PENDIENTE VALIDACIÓN`, `VALIDADO`, `DEVUELTO`, `RECHAZADO`, `POR ATENDER EECC`), y la tabla paginada con las columnas `Menú`, `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC`), `Empresa responsable`, `Estado de req. alta` (`En Proceso B&S`), indicador de `Anteproyecto` y el botón de atención (lápiz).
* **Comportamiento esperado en el nuevo sistema:** Implementar grilla reactiva con ordenamiento por columnas, paginación server-side optimizada y filtrado asíncrono sin refresco de página.

### Referencia Visual 03: Modal de Vista de Detalle de Anteproyecto
* **Archivo local:** [`assets/gestion_proyecto_modal_detalle_busqueda_saneamiento.png`](assets/gestion_proyecto_modal_detalle_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la vista de consulta en modal centrado titulado **`DETALLE`**. En la cabecera presenta el `CODIGO SEGUIMIENTO` (`CSA-TOR-COLO-2026&10-539-6`), `NOMBRE DE ESTACIÓN` (`H_GOYENECHE`) y `ESTADO VALIDACIÓN` con el chip verde `VALIDADO`. Debajo se despliega el contenedor **`DATOS PROYECTO`** con los cuatro entregables: `Archivo de Fotomontaje`, `Archivo de Anteproyecto`, `Archivo Checklist AP` (todos mostrando el enlace interactivo celeste **`ARCHIVO SUBIDO 🔗`** para su descarga) y `Archivo Poliza de Seguro` (sin archivo / en blanco).
* **Comportamiento esperado en el nuevo sistema:** Mantener el modal accesible en modo de solo lectura para todos los actores autorizados, garantizando la descarga segura de archivos mediante URLs firmadas temporales (S3 presigned URLs).

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (si aplica):** `https://hub-lean.telefonica.com.pe/sites-inventory/searchsanitation/project-management`  
- **Jira / Ticket Origen:** `REQ-BYS-049 / JIRA-SIT-049`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo Oficial de Proceso Asociado:** [`02_contexto/flujos/sites_inventory/gestion_proyecto.md`](../../02_contexto/flujos/sites_inventory/gestion_proyecto.md) (`FLUJO-SIT-GES-PROY`) y flujo macro [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).  
- **Glosario y Reglas de Negocio Oficiales:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md).  
- **Épica Madre de Descomposición:** Ficha Maestra de Descomposición `HL-SIT-003` (proceso macro `HL-140` en `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_sites_inventory.csv`).

