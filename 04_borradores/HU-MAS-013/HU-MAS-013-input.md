---
id: "HU-MAS-013"
title: "Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-ANUL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-010"
applicable_business_rules:
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "upMasiOcAnul"
  permission_db_id: 301
  endpoint: "/saPoMoOCMasAnul"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-013`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-ANUL`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-013` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Carga Masiva de Anulación OC (`C_registro_oc_solicitud_masivo_anul` / `upMasiOcAnul`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Anulación OC CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de anulación en formato Excel (2 columnas: `CODIGO SOLICITUD`, `ORDEN COMPRA`), cargar el archivo con los expedientes desestimados comunicados por SAP ERP, auditar en memoria la grilla previa de validaciones de reglas de negocio y quiebres, y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes de anulación y regularizar el estado contractual de las obras móviles asociadas. (✅ Entregado)
* **Valor / Beneficio (Para):** Procesar de forma centralizada, ágil y atómica la baja formal de posiciones de compra canceladas en SAP, evitando discrepancias presupuestales en proyectos de inversión CAPEX, liberando los expedientes administrativos de las obras sin inducir estados inválidos (garantizando aislamiento de dominio sin transición a obra trunca), y registrando la auditoría transaccional requerida por los entes de control financiero. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_anulacion`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-anulacion-oc-capex` está resguardada por `canActivate: [PermissionGuard]` validando el scope `mas_despliegue:orden_compra:atender_anulacion`.
  - El botón transaccional `btnProcesar` se presenta condicionado a la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_anulacion']"` y se deshabilita automáticamente si no existen filas válidas (`conteoValidos == 0`) o si la transacción está en progreso.
* **Comportamiento en Backend (Spring Boot 3):**
  - Los endpoints de validación y persistencia (`POST /api/v1/mas-despliegue/orden-compra/anulaciones/pre-validar` y `POST /api/v1/mas-despliegue/orden-compra/anulaciones/atender-lote`) están anotados con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_anulacion')")`.
  - En caso de token inválido o ausencia de scope/rol, retorna `403 Forbidden` con esquema estándar RFC 7807 (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:**
  En el ciclo de vida de obras financiadas con presupuesto de capital (CAPEX) en Más Despliegue, ciertas posiciones de compra son canceladas o desestimadas administrativamente en SAP ERP debido a replanteos técnicos, rescisiones o ajustes en campo. Para regularizar estas bajas, HubLean genera solicitudes de anulación (`tipo_solicitud = 4`) en estado `PENDIENTE`. La consola `/upMasiOcAnul` permite a GETEC procesar el reporte de bajas de SAP y cerrar masivamente las solicitudes, actualizando el estado de anulación en el expediente de la obra móvil sin afectar el estado operativo de la misma.
* **Paso previo en la operación:**
  - Generación previa de la solicitud de anulación de posición de OC en HubLean (solicitud tipo 4 en estado `PENDIENTE`), originada individualmente o masivamente desde la gestión de solicitudes CAPEX (`gestion_masiva_oc_capex.md` / `bandeja_orden_compra_capex.md`).
  - Tramitación y anulación de la posición en SAP ERP, generando la lista de Códigos de Solicitud y Órdenes de Compra liberadas.
* **Paso posterior en la operación:**
  - Actualización de la solicitud a `ATENDIDO` (`estado = 2`) con registro de usuario y fecha de atención.
  - Actualización del expediente en `planobra` fijando `estado_oc_anula_pos = 'ATENDIDO'` y vinculando `solicitud_oc_anula_pos`.
  - Consolidación del expediente liberado en reportes contables downstream y auditoría de proyectos móviles.
* **Premisas de Estado:**
  - Solicitud de OC debe existir en base de datos.
  - Tipo de solicitud debe corresponder a Anulación de Posición (`tipo_solicitud = 4`).
  - La solicitud debe estar estrictamente en estado `PENDIENTE` (`estado = 1`).
  - La solicitud debe estar vinculada a un único Itemplan activo (`cant = 1`).
  - El expediente no debe tener quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`).
* 🚫 **Fuera de Alcance:**
  - **Aislamiento Estricto de Dominio (Sin Obra Trunca):** No transiciona obras a "Obra Trunca" (concepto restringido a Red Fija).
  - Emisión o modificación de contratos marco o partidas unitarias de mano de obra.
  - Atención masiva de solicitudes de creación (`upMasiOc`), edición (`upMasiOcDev`) o certificación (`upMasiOcCert`), las cuales cuentan con sus sub-consolas dedicadas.
  - Generación inicial de la solicitud de anulación (cubierta en los módulos de gestión de solicitudes).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles deben usar obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Muestra el título de la consola: "Atención Masiva de Anulación de Orden de Compra CAPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. | ✅ Entregado |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick` / `GET /exParMOOCMasAnul`. | Emite petición binaria para generar el archivo de 2 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`). Muestra spinner de descarga. | ✅ Entregado |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Agrupa los controles de selección, subida e inspección del lote. | Valida la presencia de archivo y extensiones permitidas antes de habilitar el botón de subida. | ✅ Entregado |
| `fupArchivoExcel` | Input File / FileUploader | **Sí** | Permite al analista seleccionar el archivo Excel con el lote de anulaciones. Dispara evento `onChange`. | Valida formato de archivo admitido (`.xls`, `.xlsx`) y tamaño máximo ($\le 5\text{ MB}$). Si el archivo es inválido, muestra error inline y limpia el control. | ✅ Entregado |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y dispara la validación preliminar en memoria. Dispara `onClick` / `POST /upFiPoMoOCMasAnul`. | Se habilita únicamente al tener un archivo válido seleccionado en `fupArchivoExcel`. Muestra spinner de análisis y bloquea re-envíos concurrentes. | ✅ Entregado |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está parseando y validando las filas del archivo Excel contra la base de datos. | Se activa reactivamente durante la ejecución de la petición Ajax/REST y se oculta al renderizar la grilla. | ✅ Entregado |
| `pnlResumenLote` | Panel Contenedor / Card | No (Display) | Presenta un resumen estadístico de la pre-validación del lote. | Muestra contadores reactivos: Total Registros (`lblTotalRegistros`), Registros Conformes (`lblTotalValidos` con badge verde) e Inconsistencias (`lblTotalObservados` con badge rojo). | ✅ Entregado |
| `tblPrevisualizacionAnulacion` | Grilla DataTable | **Sí** | Despliega el resultado de la validación fila por fila del archivo cargado. | Grilla paginada (10/25/50 registros) con ordenamiento y buscador reactivo. Permite filtrar por estado (Todos, Solo Válidos, Solo Observados). | ✅ Entregado |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código alfanumérico de la solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000789`). | Renderiza el texto de la solicitud extraído de la columna 0 del archivo. | ✅ Entregado |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Visualiza el número de Orden de Compra (`ORDEN COMPRA`, ej. `4500918234`). | Renderiza el texto o valor numérico extraído de la columna 1 del archivo. | ✅ Entregado |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para filas conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. | ✅ Entregado |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el dictamen de validación o el mensaje de error de negocio exacto. | En filas conformes muestra "OK". En inconsistencias muestra el mensaje de negocio (ej. "SOLICITUD NO RECONOCIDA", "Tiene una solicitud en quiebre", "SOLICITUD ATENDIDA"). Resaltado con fondo suave rojizo. | ✅ Entregado |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote de solicitudes conformes. Dispara `onClick`. | Se habilita estrictamente si existe al menos 1 registro conforme en el lote (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. | ✅ Entregado |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados cargados en la grilla y limpia la memoria. Dispara `onClick`. | Limpia `tblPrevisualizacionAnulacion`, resetea `frmCargaArchivo` y oculta `pnlResumenLote`. | ✅ Entregado |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Diálogo emergente de confirmación previa a la persistencia transaccional. | Muestra el mensaje `MSG-MAS-CNF-009` con el total de solicitudes válidas que serán atendidas. Bloquea el backdrop. | ✅ Entregado |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la transacción en el modal y dispara `POST /saPoMoOCMasAnul`. | Cierra el modal, muestra spinner general y ejecuta la persistencia en lote. | ✅ Entregado |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo `mdlConfirmacionProceso` manteniendo la grilla visible para revisión. | ✅ Entregado |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega toasts flotantes de éxito, advertencia o error. | Mensaje de éxito al completar el lote (`MSG-MAS-SUC-007`) o errores de I/O / sesión (`MSG-MAS-ANL-007`, `MSG-MAS-ANL-008`). Auto-dismiss en 5 segundos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-024` | Unicidad y Control de Quiebres en Carga Masiva | La solicitud debe existir en `solicitud_orden_compra` con `tipo_solicitud = 4` (Anulación), encontrarse en estado `PENDIENTE` (`estado = 1`), estar vinculada a un único Itemplan activo (`cant = 1`) y no registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`). | Bloqueante por Fila |
| `RN-GLO-001` | Registro Inmutable de Auditoría Transaccional | Toda atención exitosa registra en la solicitud el `usuario_valida` (identificador o username del operador de GETEC), la `fecha_valida` (timestamp actual del servidor) y la vinculación en `planobra` (`solicitud_oc_anula_pos`). | Transaccional / Auditoría |
| `RN-GLO-002` | Control de Concurrencia y Bloqueo Optimista | El procesamiento del lote se ejecuta dentro de una transacción atómica con aislamiento y bloqueo optimista, previniendo dobles atenciones si la solicitud fue modificada concurrentemente. | Transaccional / Concurrencia |
| `RN-GLO-003` | Trazabilidad E2E de Eventos de Integración | Las bajas de posiciones quedan formalizadas para su consolidación en reportes contables downstream y sincronización con el módulo de auditoría de Más Despliegue. | Consistencia Contable |
| `RN-MAS-DOM-001` | Aislamiento Estricto de Dominio Móvil (Sin Obra Trunca) | En Más Despliegue, la atención de anulación de OC no transiciona las obras al estado de "Obra Trunca" (concepto restringido a Red Fija). La obra mantiene su estado operativo y solo actualiza `estado_oc_anula_pos = 'ATENDIDO'`. | Regla Arquitectónica Bounded Context |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-007`  
  *Texto oficial:* `"Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de anulación de Orden de Compra."`
* **Mensajes de Validación y Bloqueo por Fila en Grilla:**  
  * `MSG-MAS-ANL-001`: `"SOLICITUD NO RECONOCIDA"` (La solicitud no existe en base de datos o no corresponde al tipo anulación).
  * `MSG-MAS-ANL-002`: `"Tiene una solicitud en quiebre"` (La solicitud o el Itemplan registra quiebre presupuestal activo `flg_presupuesto_oc IN [1, 2, 3]`).
  * `MSG-MAS-ANL-003`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (La solicitud no tiene un Itemplan vinculado en el expediente).
  * `MSG-MAS-ANL-004`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (Inconsistencia: solicitud vinculada a múltiples obras).
  * `MSG-MAS-ANL-005`: `"SOLICITUD ATENDIDA"` (La solicitud ya fue procesada y atendida previamente con `estado = 2`).
  * `MSG-MAS-ANL-006`: `"SOLICITUD CANCELADA"` (La solicitud fue desestimada o cancelada con `estado = 3`).
  * `MSG-MAS-ANL-009`: `"No existen registros válidos en el archivo cargado para procesar."` (Al intentar procesar un lote con 0 filas conformes).
* **Mensajes Generales y de Infraestructura:**  
  * `MSG-MAS-ANL-007`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` (Error en lectura o transferencia del archivo temporal).
  * `MSG-MAS-ANL-008`: `"Su sesion expiro, porfavor vuelva a logearse."` (Token JWT expirado o sesión inválida / 401 Unauthorized).
* **Mensaje de Confirmación (Modal):**  
  * `MSG-MAS-CNF-009`: `"¿Está seguro de procesar la atención de anulación de Orden de Compra para los {total_validos} registros válidos del lote?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormato` (Botón de Acción Transaccional):**
  * *Función Operativa:* Genera al vuelo y descarga en el navegador la plantilla oficial en formato Microsoft Excel de dos columnas (`CODIGO SOLICITUD` y `ORDEN COMPRA`) con cabeceras formateadas y bloque de protección para evitar alteración de nombres de columnas.
  * *Evento / Acción Disparadora:* Evento `onClick`. Dispara petición `GET /api/v1/mas-despliegue/orden-compra/anulaciones/formato`.
  * *Validación y Reglas Asociadas:* No requiere parámetros de entrada. Requiere sesión autenticada con permiso `mas_despliegue:orden_compra:atender_anulacion`.
  * *Feedback Visual al Usuario:* Muestra un spinner reactivo dentro del botón mientras se genera el blob binario y dispara la descarga automática del archivo `solicitud_oc.xls`.
* **`fupArchivoExcel` (Cargador de Archivos / File Uploader):**
  * *Función Operativa:* Componente interactivo drag-and-drop o explorador de archivos para seleccionar el archivo `.xls` o `.xlsx` completado por el analista financiero con el reporte de SAP ERP.
  * *Evento / Acción Disparadora:* Evento `onChange` o drop de archivo.
  * *Validación y Reglas Asociadas:* Valida que el archivo seleccionado posea extensión `.xls` o `.xlsx`, y que su peso no supere los 5 MB. En caso de formato no válido, resalta el borde en color de error del design system y muestra mensaje de validación reactivo.
  * *Feedback Visual al Usuario:* Muestra el nombre del archivo seleccionado, peso formateado (ej. `34.5 KB`) e icono de confirmación de archivo cargado.
* **`btnSubirArchivo` (Botón de Acción Primario):**
  * *Función Operativa:* Transfiere el archivo multipart al backend para su parseo en memoria y ejecución de la batería de validaciones fila por fila.
  * *Evento / Acción Disparadora:* Evento `onClick` del formulario `frmCargaArchivo`.
  * *Validación y Reglas Asociadas:* Se habilita únicamente cuando `fupArchivoExcel` contiene un archivo válido. Bloquea el botón y el input file mientras se procesa la validación.
  * *Feedback Visual al Usuario:* Transiciona el estado del botón a "Analizando lote..." con spinner giratorio `spnProcesandoCarga`. Al culminar, renderiza `pnlResumenLote` y `tblPrevisualizacionAnulacion`.
* **`pnlResumenLote` (Tarjeta de Métricas de Auditoría del Lote):**
  * *Función Operativa:* Proporciona al operador una vista ejecutiva inmediata del estado del lote analizado antes de comprometer la transacción.
  * *Evento / Acción Disparadora:* Se renderiza automáticamente tras la respuesta exitosa del análisis de archivo.
  * *Validación y Reglas Asociadas:* Calcula la sumatoria de registros: `Total = Válidos + Observados`.
  * *Feedback Visual al Usuario:* Tres tarjetas métricas:
    - `lblTotalRegistros`: Total de filas leídas en el Excel.
    - `lblTotalValidos`: Cantidad de filas con `OK` (resaltado con badge verde y fondo suave).
    - `lblTotalObservados`: Cantidad de filas con error de negocio (resaltado con badge rojo y contador destacado).
* **`tblPrevisualizacionAnulacion` (Grilla DataTable Reactiva):**
  * *Función Operativa:* Presenta la pre-visualización detallada de cada fila leída del Excel para auditoría visual antes de persistir.
  * *Evento / Acción Disparadora:* Permite búsqueda rápida en tiempo real, ordenamiento por columnas y filtrado reactivo mediante segmented buttons (`Todos`, `Solo Aptos para Procesar`, `Solo con Errores`).
  * *Validación y Reglas Asociadas:* Aplica formateo condicional: las filas con observación de error presentan estilo de fondo tenue de advertencia y texto explicativo en la columna `Observación`.
  * *Feedback Visual al Usuario:* Paginador responsivo de 10/25/50 elementos, conteo de registros filtrados y tooltips explicativos en los badges de error.
* **`btnProcesar` (Botón de Acción Transaccional):**
  * *Función Operativa:* Disparador principal para iniciar la atención masiva de las solicitudes válidas en base de datos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Abre el modal `mdlConfirmacionProceso`.
  * *Validación y Reglas Asociadas:* Habilitado únicamente si `lblTotalValidos > 0`. Si el lote analizado tiene cero filas aptas, permanece deshabilitado (`disabled`).
  * *Feedback Visual al Usuario:* Botón con énfasis visual primario y badge que indica la cantidad de registros a procesar (ej. `PROCESAR (45 REGISTROS)`).
* **`mdlConfirmacionProceso` (Diálogo Modal de Confirmación):**
  * *Función Operativa:* Barrera de seguridad (Poka-Yoke) para prevenir ejecuciones accidentales masivas sobre la base de datos de órdenes de compra.
  * *Evento / Acción Disparadora:* Se abre al pulsar `btnProcesar`.
  * *Validación y Reglas Asociadas:* Requiere confirmación explícita mediante clic en `btnConfirmarModal`.
  * *Feedback Visual al Usuario:* Modal centrado con fondo atenuado (backdrop no descartable por clic exterior), mensaje `MSG-MAS-CNF-009`, lista de resumen del lote y botones `btnConfirmarModal` y `btnCerrarModal`.
* **`tstNotificacion` (Sistema de Mensajes Toast):**
  * *Función Operativa:* Informa al usuario sobre el resultado final de la persistencia o cualquier evento anómalo durante el flujo.
  * *Evento / Acción Disparadora:* Respuestas de los endpoints de backend (200 OK, 400 Bad Request, 403 Forbidden, 500 Error).
  * *Validación y Reglas Asociadas:* Clasificación semántica (éxito en verde, error en rojo, advertencia en ámbar).
  * *Feedback Visual al Usuario:* Notificación en la esquina superior derecha con icono, título, mensaje y barra de progreso de temporizador de 5 segundos con botón de cierre manual.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:**
  - Vista modular dentro de la arquitectura de Más Despliegue (`MasDespliegueModule` / Standalone Components en Angular 18+).
  - Encabezado con breadcrumbs de navegación: `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Anulación CAPEX`.
  - Panel superior dividido en dos secciones:
    - **Área Izquierda:** Instrucciones breves de uso y botón `btnDescargarFormato` para obtener la plantilla modelo.
    - **Área Derecha:** Dropzone interactivo para `fupArchivoExcel` con botón de envío `btnSubirArchivo`.
  - Panel central (desplegado condicionalmente tras el análisis): Tarjetas métricas `pnlResumenLote` y grilla `tblPrevisualizacionAnulacion`.
  - Barra de acciones inferior: Botones `btnCancelarLote` y `btnProcesar`.
* **Manejo de Estado Reactivo:**
  - Implementado mediante **Angular Signals** (`archivoSeleccionado = signal<File | null>(null)`, `estadoLote = signal<EstadoLoteEnum>('INICIAL')`, `resumenLote = signal<ResumenLoteDTO | null>(null)`).
  - Estado reactivo que conmuta fluidamente entre `INICIAL` (sin archivo), `ANALIZANDO` (spinner activo), `VALIDADO` (grilla con datos) y `PROCESANDO` (guardado en curso).
  - Directivas estructurales de autorización `*hasPermission="['mas_despliegue:orden_compra:atender_anulacion']"`.
* **Flujo de Interacción:**
  1. El analista financiero de GETEC ingresa a la consola y pulsa `btnDescargarFormato` para descargar la plantilla oficial en caso de requerirla.
  2. Completa o copia los datos de su reporte de SAP (`CODIGO SOLICITUD` y `ORDEN COMPRA`) en el archivo Excel.
  3. Arrastra o selecciona el archivo en `fupArchivoExcel` y presiona `btnSubirArchivo`.
  4. La aplicación valida el formato y envía el archivo al servicio REST, activando `spnProcesandoCarga`.
  5. El backend retorna el listado validado y el frontend computa las métricas en `pnlResumenLote` y renderiza `tblPrevisualizacionAnulacion`.
  6. El analista revisa los registros observados (en rojo) y los registros conformes (en verde).
  7. Hace clic en `btnProcesar`, revisa el resumen en el modal `mdlConfirmacionProceso` y confirma la operación.
  8. La transacción se ejecuta atómicamente en el microservicio; se despliega el toast `tstNotificacion` con `MSG-MAS-SUC-007` y la grilla se reinicia automáticamente, quedando la pantalla lista para un nuevo lote.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-013 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de anulación de Orden de Compra CAPEX
  Dado que el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_anulacion" está autenticado en HubLean
  Y tiene acceso a la consola de Atención Masiva de Anulación de OC CAPEX
  Y existen solicitudes de anulación de OC en estado "PENDIENTE" (estado = 1) asociadas a un único Itemplan y sin quiebres presupuestales
  Cuando el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Órdenes de Compra y pulsa "btnSubirArchivo"
  Entonces el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionAnulacion"
  Y marca los registros conformes con badge "OK" en color verde
  Y habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  Cuando el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Entonces el sistema ejecuta la actualización transaccional en lote
  Y actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) con el usuario validador y fecha actual
  Y actualiza en el expediente de la obra el campo "estado_oc_anula_pos = 'ATENDIDO'" y vincula la solicitud
  Y no transiciona la obra al estado de Obra Trunca preservando el modelo de Más Despliegue
  Y despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-007"

@HU-MAS-013 @negative @validation
Escenario: Rechazo de fila en grilla por solicitud no existente o inválida
  Dado que el usuario carga un archivo Excel donde una fila contiene un código de solicitud que no existe en la base de datos
  Cuando el sistema ejecuta la validación preliminar en memoria
  Entonces la fila se despliega en "tblPrevisualizacionAnulacion" con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje literal "SOLICITUD NO RECONOCIDA" (MSG-MAS-ANL-001)
  Y excluye dicha fila del conjunto de registros aptos para persistencia transaccional

@HU-MAS-013 @negative @business_rule
Escenario: Rechazo de fila en grilla por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes cargadas en el archivo registra un quiebre presupuestal no resuelto (flg_presupuesto_oc IN [1, 2, 3])
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-ANL-002)
  Y descuenta el registro del contador de filas procesables

@HU-MAS-013 @negative @business_rule
Escenario: Rechazo de fila por solicitud de anulación previamente atendida o cancelada
  Dado que una de las solicitudes en el archivo ya fue atendida previamente (estado = 2) o se encuentra cancelada (estado = 3)
  Cuando el sistema evalúa la fila contra la base de datos
  Entonces marca la fila con estado "ERROR"
  Y muestra en la columna Observación el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-ANL-005) o "SOLICITUD CANCELADA" (MSG-MAS-ANL-006) según corresponda
  Y no permite su reprocesamiento en el lote

@HU-MAS-013 @negative @validation
Escenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Dado que el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o errores
  Cuando finaliza el análisis preliminar en memoria
  Entonces el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  Y mantiene deshabilitado el botón "btnProcesar"
  Y si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar" (MSG-MAS-ANL-009)

@HU-MAS-013 @alternative @cancel
Escenario: Descarte del lote validado sin persistir cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionAnulacion" y el formulario "frmCargaArchivo"
  Y no realiza ninguna mutación en las tablas de base de datos
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio (`ROLE_GETEC`).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen tiene actualizados sus IDs en `child_stories` y en la Sección 6.3.
- [x] La matriz `matriz_mas_despliegue.csv` fue sincronizada con la nueva fila en estado `Draft`.
