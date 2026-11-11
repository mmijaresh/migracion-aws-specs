---
id: HU-SIT-051
title: Registro de Licencias Municipales, Ambientales y Declaración Jurada en Gestión Administrativa
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-048
  - HU-SIT-050
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-245
  - RN-SIT-246
  - RN-SIT-247
  - RN-SIT-248
  - RN-SIT-249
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

- **Código / ID de Historia:** `HU-SIT-051`  
  *(✅ Dato Entregado — correspondiente a la Fase 5.1 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` y correlativa a `HU-SIT-050` y `HU-SIT-052`).*
- **Título de la Historia:** Registro de Licencias Municipales, Ambientales y Declaración Jurada en Gestión Administrativa  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ADM` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 5: `Gestión Administrativa` $\rightarrow$ Sub-pestaña `REGISTRO` $\rightarrow$ Columna `Licencia` $\rightarrow$ Panel lateral de Atención y Carga Documental de Licencias  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Empresa Colaboradora (`Torrero` / `Contratista` con permisos `Registrar Licencia`, `Editar Licencia`, o rol `Administrador`)  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en la base de datos).*
- **Acción / Necesidad (Quiero):** Acceder a la bandeja de Gestión Administrativa dentro de la sub-pestaña `REGISTRO`, filtrar y localizar el candidato asignado cuyo expediente técnico previo haya sido certificado (aprobación de Anteproyecto en `HU-SIT-050` para Flujo Torrero o aprobación de Búsqueda en `HU-SIT-048` para Flujo Contratista), presionar el botón de acción en la columna `Licencia` para desplegar el formulario drawer lateral de atención, consultar la cabecera del candidato y el panel de observaciones previas en caso de devoluciones, adjuntar obligatoriamente los archivos sustentatorios de **FUIT** y **Declaración Jurada (D.J.)**, incorporar de forma facultativa los expedientes complementarios arqueológicos (PMA, CIRA, PEA), aeronáuticos (DGAC) y ambientales (Ficha EIA, IGA, EVAP, SEIA, DIA, ITS, PAMA) o municipales (Licencia Municipal, Uso de Derecho de Vías MTC), y presionar el botón **Guardar** para persistir el expediente en repositorio documental seguro, asegurar o generar automáticamente el Código Único definitivo del sitio (`RN-SIT-247`), conmutar de forma inmediata el estado de validación de la licencia a `Validado` (`RN-SIT-248`), y desbloquear la etapa de Renta y Contratos (`HU-SIT-052`)  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Garantizar la conformidad legal, municipal, ambiental y regulatoria de los nuevos emplazamientos conforme a la normativa peruana vigente (MTC, Gobiernos Locales, Mincul y Minam), asegurar la reserva y trazabilidad del Código Único definitivo previo a los desembolsos económicos de obra, y habilitar fluidamente la negociación y firma de contratos de arrendamiento predial evitando demoras por observaciones administrativas  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 5.1: Registro de Licencias Municipales, Ambientales y Declaración Jurada**, correspondiente a la Etapa 5 del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)** y detallada formalmente en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`):
  1. **Handoff y Procedencia Operativa:**
     - Para candidatos asignados al **Flujo Torrero**, la etapa se desbloquea tras la aprobación técnica del anteproyecto por parte de Integratel (`HU-SIT-050`, regla `RN-SIT-245`).
     - Para candidatos asignados al **Flujo Contratista**, se inicializa de forma inmediata tras la aprobación de la búsqueda RF (`HU-SIT-048`), omitiendo la etapa de anteproyecto.
  2. **Acceso a la Sub-pestaña "REGISTRO" y Barra de Filtros:**
     - El usuario de la Empresa Colaboradora accede a la pestaña superior `GESTIÓN ADMINISTRATIVA` y se posiciona en la sub-pestaña por defecto **`REGISTRO`** (seleccionada como activa).
     - La cabecera proporciona filtros de búsqueda multicriterio:
       - `Codigo Seguimiento`: Coincidencia por código unívoco (ej. `CSA-TOR-COLO-2026&10-321-3`, `CSA-TOR-NUEVO-2026&11-1133-1`).
       - `Nombre Estación`: Búsqueda por nombre planificado (ej. `HOTEL_PRINCIPE`, `AEROPUERTO_JPLANTA`).
       - `Etapa Alta`: Selector desplegable por etapa del requerimiento.
       - `Estado Contratos`: Selector por estado contractual (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`).
       - `Carga de Licencia`: Selector de estado de validación de licencias.
       - Botón `FILTRAR`: Ejecuta la consulta y refresca la tabla paginada.
  3. **Grilla Operativa y Columna "Licencia":**
     - Muestra las columnas informativas: `Menú` (`⋮`), `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC` / `HBTS`), `Empresa responsable`, `Estado de req. alta` (`En Proceso B&S`), `Etapa de alta` (`Gestion Administrativa`), `Licencia` y `Contratos`.
     - En la columna **`Licencia`**, el sistema presenta la interacción por candidato:
       - Si no cuenta con registro previo: Muestra el botón con icono de documento (Acción *"Registrar Licencia"*).
       - Si ya cuenta con registro y está en estado `Validado`: Muestra la etiqueta de estado `Validado` junto con el botón con icono de lápiz (Acción *"Editar Licencia"*), permitiendo complementar documentos.
       - Si el candidato está cerrado o rechazado (`Trunco en B&S`): Muestra la etiqueta de estado Rechazado junto con el botón con icono de ojo (Acción *"Visualizar detalle"* en modo solo lectura).
  4. **Panel Lateral Drawer de Atención:**
     - Al presionar el botón de la columna `Licencia`, se despliega un panel lateral drawer desde la derecha (`ATENDER`), compuesto por:
       - **Cabecera informativa:** Tres tarjetas de datos de solo lectura: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN`.
       - **Panel de Observaciones (Condicional):** Si el estado de validación previo fue devuelto/observado, se renderiza un panel destacado (`OBSERVACIONES`) listando el detalle de cada observación (`Observación N° {i}`) formulada por el analista de Integratel.
       - **Grupo 1 — ARQUEOLÓGICOS:** Controles de carga para `Archivo para PMA`, `Archivo para CIRA` y `Archivo para PEA`.
       - **Grupo 2 — AERONÁUTICO:** Control de carga para `Archivo para DGAC`.
       - **Grupo 3 — INSTRUMENTO AMBIENTAL:** Controles de carga para 8 archivos: `Ficha exoneración EIA`, `IGA complementaria`, `EVAP`, `SEIA semi desarrollado`, `SEIA desarrollado`, `DIA`, `ITS` y `PAMA`.
       - **Grupo 4 — OTROS:** Controles de carga para `FUIT *` (Obligatorio), `Licencia Municipal` (Opcional), `Declaración Jurada *` (Obligatorio) y `Uso de Derecho de Vías (MTC)` (Opcional).
  5. **Mecanismo de Guardado, Generación de Código Único y Transición (`RN-SIT-246`, `RN-SIT-247`, `RN-SIT-248`):**
     - Al presionar el botón **`GUARDAR`**:
       - El sistema valida en la interfaz y el backend que los archivos de `FUIT` y `Declaración Jurada` hayan sido adjuntados en extensiones válidas y con peso $\le$ 10 MB.
       - Si el requerimiento proviene de `Plan de Obras` o `Plan Regulatorio` y aún no tiene un Código Único formalizado en el inventario general, el sistema genera de forma automática el Código Único (`RN-SIT-247`), traslada las coordenadas y datos geográficos registrados en la búsqueda, y emite una notificación Toast banner: *"Codigo Unico: {codigo_unico}"*.
       - El estado de la licencia se actualiza inmediatamente a **`Validado`**, emitiendo la notificación Toast de éxito: *"Los datos se han guardado correctamente."*.
       - Se cierra el panel lateral y se desbloquea en la grilla la columna de **`Contratos`** para continuar con la Fase 5.2 (`HU-SIT-052`).

- **Paso previo en la operación (✅ Entregado):**  
  - Para Flujo Torrero: Aprobación técnica de Anteproyecto en Gestión de Proyecto (`HU-SIT-050`), la cual actualiza el movimiento e inicializa la etapa de Gestión Administrativa (`RN-SIT-245`).
  - Para Flujo Contratista: Aprobación de la búsqueda técnica y registro de celdas físicas (`HU-SIT-048`), que promueve directamente el candidato a Gestión Administrativa.
  
- **Paso posterior en la operación (✅ Entregado):**  
  - El usuario de la Empresa Colaboradora procede al registro de condiciones económicas, propietarios de renta y contratos de infraestructura, piso, servidumbre y suministro en `HU-SIT-052` (`Registro de Saneamiento Legal, Renta y Contratos`).
  - Posteriormente, el Gestor Legal de Integratel evalúa integralmente el expediente administrativo en la sub-pestaña `VALIDACIÓN` (`HU-SIT-053`).

- **Premisa de Estado Operativo:**  
  - El requerimiento de alta debe encontrarse en macro-estado **`En Proceso B&S`**.
  - El candidato debe contar con la etapa de Búsqueda validada y, si es Torrero, con Anteproyecto en estado `Validado`.
  - Si el candidato se encuentra en macro-estado `Trunco en B&S` o `Rechazado`, el formulario se apertura exclusivamente en modo de solo lectura, deshabilitando los campos de carga y el botón de guardado.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento (Cabecera)** | Campo de solo lectura | **Sí** | Muestra el código unívoco del candidato (ej. `CSA-TOR-COLO-2026&10-321-3`). No editable. | ✅ Dato entregado. |
| **Nombre de Estación (Cabecera)** | Campo de solo lectura | **Sí** | Muestra el nombre oficial de la estación planificada (ej. `HOTEL_PRINCIPE`). No editable. | ✅ Dato entregado. |
| **Estado Validación (Cabecera)** | Campo de solo lectura | No | Muestra el texto del estado de validación actual de la etapa. No editable. | ✅ Dato entregado. |
| **Panel de Observaciones Previas** | Panel destacado de observaciones | No | Se visualiza únicamente si el expediente fue devuelto. Lista el número de observación y el texto explicativo de Integratel. | ✅ Dato entregado. |
| **Archivo para PMA** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Plan de Monitoreo Arqueológico. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Si ya existe archivo, muestra botón de descarga. | ✅ Dato entregado. |
| **Archivo para CIRA** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Certificado de Inexistencia de Restos Arqueológicos. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para PEA** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Proyecto de Evaluación Arqueológica. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para DGAC** | Control de carga de archivo (Uploader) | No | Permite adjuntar la autorización de la Dirección General de Aeronáutica Civil. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para ficha exoneración EIA** | Control de carga de archivo (Uploader) | No | Permite adjuntar la Ficha de Exoneración del Estudio de Impacto Ambiental. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para IGA complementaria** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Instrumento de Gestión Ambiental Complementaria. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para EVAP** | Control de carga de archivo (Uploader) | No | Permite adjuntar la Evaluación Preliminar Ambiental. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para SEIA semi desarrollado**| Control de carga de archivo (Uploader) | No | Permite adjuntar el expediente del SEIA semi desarrollado. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para SEIA desarrollado** | Control de carga de archivo (Uploader) | No | Permite adjuntar el expediente del SEIA desarrollado integral. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para DIA** | Control de carga de archivo (Uploader) | No | Permite adjuntar la Declaración de Impacto Ambiental. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para ITS** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Informe Técnico Sustentatorio. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **Archivo para PAMA** | Control de carga de archivo (Uploader) | No | Permite adjuntar el Programa de Adecuación y Manejo Ambiental. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Botón de descarga si existe. | ✅ Dato entregado. |
| **FUIT \*** | Control de carga de archivo (Uploader) | **Sí** | Adjunta el Formulario Único de Trámite Municipal obligatorio. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Si está vacío al registrar, bloquea el envío. | ✅ Dato entregado. |
| **Licencia Municipal** | Control de carga de archivo (Uploader) | No | Permite adjuntar la resolución de Licencia de Edificación/Instalación Municipal otorgada. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. | ✅ Dato entregado. |
| **Declaración Jurada \*** | Control de carga de archivo (Uploader) | **Sí** | Adjunta la Declaración Jurada suscrita obligatoria. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. Dispara el motor de Código Único si aplica (`RN-SIT-247`). | ✅ Dato entregado. |
| **Uso de Derecho de Vías (MTC)** | Control de carga de archivo (Uploader) | No | Permite adjuntar la autorización de uso de vía pública o derecho de vía concedida por el MTC. Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Máx: **10 MB**. | ✅ Dato entregado. |
| **Botón Descargar Archivo** | Botón de acción con icono | No | Se presenta de forma condicional arriba de cada uploader si el campo ya cuenta con un archivo almacenado, permitiendo su descarga directa. | ✅ Dato entregado. |
| **Botón GUARDAR** | Botón de acción principal | **Sí** | Ejecuta la validación de campos obligatorios (`FUIT` y `Declaración Jurada`) y envía la solicitud. Muestra indicador de espera durante el procesamiento. | ✅ Dato entregado. |
| **Botón Cerrar ('X')** | Botón de cabecera | No | Cierra el panel lateral de atención sin guardar cambios pendientes. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> 1. El registro de las condiciones económicas de renta (preciario, tarifas por altura de torre/zona, piso, servidumbre de paso, suministro eléctrico), propietarios y contratos individuales/marco corresponde estrictamente a la siguiente historia (`HU-SIT-052`).
> 2. La evaluación, dictamen colegiado (Aprobar, Devolver con observaciones, Truncar) y rollback administrativo por parte del Gestor Legal de Integratel corresponde a `HU-SIT-053`.
> 3. La importación masiva en lote mediante plantillas Excel de licencias corresponde a `HU-SIT-061`.
> 4. La rectificación documental excepcional sobre expedientes ya validados corresponde a `HU-SIT-062`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Estructura y Trazabilidad del Código de Seguimiento** | El candidato debe contar con un código de seguimiento formalmente generado (`CSA-...` o `CSR-...`) derivado de la designación previa de sitio (`HU-SIT-046`). | ✅ Validado. |
| **`RN-SIT-245`** | **Promoción Automática hacia Etapa 5 (Gestión Administrativa)** | La Etapa de Gestión Administrativa queda habilitada tras la aprobación de Anteproyecto (`HU-SIT-050`) para Torreros o de Búsqueda (`HU-SIT-048`) para Contratistas. | ✅ Validado. |
| **`RN-SIT-246`** | **Carga Mandatoria de FUIT y Declaración Jurada en Licencias** | Para completar el registro inicial, es estrictamente obligatorio adjuntar los archivos de `FUIT *` y `Declaración Jurada *`. Si alguno falta, se bloquea el guardado. | ✅ Validado. |
| **`RN-SIT-247`** | **Generación y Aseguramiento del Código Único Definitivo ante D.J.** | Al cargarse la Declaración Jurada para orígenes `Plan de Obras` o `Plan Regulatorio`, el sistema genera automáticamente el Código Único en inventario si aún no existía, reservando su correlativo y emitiendo notificación en pantalla. | ✅ Validado. Confirmado por el analista funcional: Se preserva estrictamente el comportamiento del legacy As-Is; no requiere confirmaciones especiales ni pasos adicionales para Reubicación u otros orígenes. |
| **`RN-SIT-248`** | **Validación Inmediata y Habilitación de Renta y Contratos** | Al presionar `GUARDAR` con los documentos obligatorios válidos, la Licencia adquiere de forma directa e inmediata el estado `Validado`, habilitando el sub-módulo de Renta y Contratos (`HU-SIT-052`). | ✅ Validado. Confirmado por el analista funcional: Se mantiene la premisa oficial de validación inmediata automática sin compuerta manual de aprobación previa (la validación manual separada de licencias fue desestimada por definición del negocio). |
| **`RN-SIT-249`** | **Estándar de Formatos y Restricciones Documentales en Licencias** | Todos los controles de carga admiten exclusivamente extensiones `.pdf, .doc, .docx, .xls, .xlsx` con un tamaño máximo individual de **10 MB** (10,485,760 bytes). | ✅ Validado. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Observaciones** | Si la etapa fue devuelta previamente por el área legal, se preserva el rastro de la observación en la bitácora y se exhibe en el panel destacado del formulario. | ✅ Validado. |
| **`RN-GLO-004`** | **Validación de Carga Documental** | Se prohíbe la subida de ejecutables, scripts o archivos corruptos. El sistema renombra unívocamente cada archivo antes de persistirlo en el almacenamiento en la nube. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-051`: *"Los datos se han guardado correctamente."*  
    *(Notificación Toast de éxito emitida al persistir el formulario de licencias).*
  - `MSG-SIT-SUC-052`: Header: *"Codigo Unico"*, Body: *"{codigo_unico}"*  
    *(Notificación Toast tipo banner emitida cuando el sistema genera un nuevo Código Único tras adjuntar la Declaración Jurada).*
  - `MSG-SIT-SUC-053`: *"Se descargo el archivo."*  
    *(Notificación Toast de éxito emitida tras pulsar el botón de descarga de un archivo existente).*

- **Mensaje de Confirmación (Modal):** No aplica.  
  *(✅ Confirmado por el analista funcional: Se preserva fielmente el comportamiento del sistema legacy As-Is, realizando el guardado transaccional y la validación inmediata al hacer clic en `GUARDAR` sin interponer un modal de confirmación intermedio).*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-051`: *"Porfavor cargue/suba su archivo"*  
    *(Alerta de validación en campo emitida cuando no se adjunta el archivo obligatorio de FUIT o Declaración Jurada).*
  - `MSG-SIT-ERR-052`: *"Formato no soportado"*  
    *(Alerta en campo emitida cuando el archivo adjuntado no corresponde a extensiones .pdf, .doc, .docx, .xls o .xlsx).*
  - `MSG-SIT-ERR-053`: *"El archivo es muy grande"*  
    *(Alerta en campo emitida cuando el tamaño del archivo supera los 10 MB / 10,485,760 bytes).*
  - `MSG-SIT-ERR-054`: *"No puedes realizar esta accíon."*  
    *(Alerta de control emitida si se intenta registrar una acción cuando el expediente se encuentra en un estado bloqueante o no autorizado).*
  - `MSG-SIT-ERR-055`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Alerta Toast roja genérica emitida ante fallas transaccionales de servidor o errores no controlados de red).*

- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-056`: *"El candidato seleccionado no se encuentra en estado 'En Proceso B&S' o la etapa previa de Anteproyecto/Búsqueda no ha sido certificada."* (Recomendado para validación de precondiciones).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Gestión Administrativa - Sub-pestaña REGISTRO
* **Archivo local:** [`assets/gestion_administrativa_registro_listado_busqueda_saneamiento.png`](assets/gestion_administrativa_registro_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola principal de la etapa `GESTIÓN ADMINISTRATIVA` en la sub-pestaña `REGISTRO`. Se observan los filtros multicriterio superiores (`Codigo Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Contratos`, `Carga de Licencia` y botón `FILTRAR`), la leyenda de estados (`PENDIENTE VALIDACIÓN`, `VALIDADO`, `DEVUELTO`, `RECHAZADO`, `POR ATENDER EECC`), y la grilla de candidatos con las columnas de `Licencia` (mostrando iconos de lápiz para editar o documento para registrar) y `Contratos` (con punto indicador de estado).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma distribución de grilla con diseño reactivo, asegurando accesibilidad, ordenamiento por columnas y paginación fluida.

### Referencia Visual 02: Panel Lateral Drawer de Atención de Licencias - Cabecera, Arqueológicos y Aeronáutico
* **Archivo local:** [`assets/gestion_administrativa_formulario_licencia_1_busqueda_saneamiento.png`](assets/gestion_administrativa_formulario_licencia_1_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la mitad superior del panel lateral drawer `ATENDER`. Se aprecian las tarjetas informativas de la cabecera (`CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO VALIDACIÓN`), el bloque **`ARQUEOLÓGICOS`** con los controles de carga para PMA, CIRA y PEA, el bloque **`AERONÁUTICO`** con el control de carga para DGAC, y el inicio del bloque de **`INSTRUMENTO AMBIENTAL`**. Cada control uploader especifica claramente las extensiones permitidas (`.pdf, .doc, .docx, .xls, .xlsx`) y el tamaño límite de `10MB máx`.
* **Comportamiento esperado en el nuevo sistema:** Replicar la agrupación por paneles destacados con controles de carga interactivos y visualización de progreso.

### Referencia Visual 03: Panel Lateral Drawer de Atención de Licencias - Instrumento Ambiental, Otros y Botón Guardar
* **Archivo local:** [`assets/gestion_administrativa_formulario_licencia_2_busqueda_saneamiento.png`](assets/gestion_administrativa_formulario_licencia_2_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la mitad inferior del panel lateral drawer `ATENDER`. Detalla el bloque completo de **`INSTRUMENTO AMBIENTAL`** (8 controles de carga: Ficha EIA, IGA Complementaria, EVAP, SEIA semi desarrollado, SEIA desarrollado, DIA, ITS, PAMA) y el bloque **`OTROS`**, donde se destacan con asterisco los dos campos estrictamente obligatorios: **`FUIT *`** y **`Declaración Jurada *`**, junto con los controles de carga opcionales de `Licencia Municipal` y `Uso de Derecho de Vías (MTC)`. En la esquina inferior derecha se sitúa el botón principal **`GUARDAR`**.
* **Comportamiento esperado en el nuevo sistema:** Mantener la validación en tiempo real de los campos con asterisco obligatorio y deshabilitar el botón `GUARDAR` con indicador de espera mientras se transfieren los archivos.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `search-sanitation/administrative-management` (Ruta módulo B&S legacy).
- **Jira / Épica Origen:** `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios / Fase 5.1: Sub-módulo Licencias).
- **Macro-Proceso Operacional:** Proceso `HL-140` en `02_contexto/matriz_procesos_operaciones.csv`.
- **Flujo Oficial de Proceso Digitalizado:** [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`) y [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (Sección 2.3: Documentos Técnicos, Legales y Administrativos).
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-245`, `RN-SIT-246`, `RN-SIT-247`, `RN-SIT-248`, `RN-SIT-249`).
- **Catálogo Transversal de Reglas Globales:** [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-004`).
- **Catálogo de Roles y Actores RBAC:** [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) (Permisos `Registrar Licencia`, `Editar Licencia`, roles `Torrero`, `Contratista`, `Administrador`).
- **Plantilla Oficial Aplicada:** [`03_plantillas/template-input-brief-avanzado.md`](../../03_plantillas/template-input-brief-avanzado.md).

