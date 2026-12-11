---
id: "HU-MAS-010"
title: "Atención Masiva en Lote de Creación de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-CRE"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md"
parent_epic: "HL-115"
prerequisites:
  - "HU-MAS-009"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-016"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "upMasiOc"
  permission_db_id: 301
  endpoint: "/saPoMoOCMas"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-010`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-CRE`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-010` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Creación de Orden de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Actualización Masiva de Creación OC (`C_registro_oc_solicitud_masivo` / `upMasiOc`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Creación OC CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de creación de OC en formato Excel (4 columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las compras emitidas en SAP ERP, auditar en memoria la grilla previa de validaciones (tolerancia contable $\le \text{S/ } 1.00$ en PEN o exención en USD, unicidad de OC, ausencia de quiebres y estado pendiente), y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes, fijar la posición ordinal invariable `1` (`RN-MAS-016`), transicionar los Itemplans al estado `EN OBRA` y disparar las notificaciones asíncronas a Sites Inventory. (✅ Entregado)
* **Valor / Beneficio (Para):** Sincronizar masiva y atómicamente los compromisos financieros de SAP ERP en HubLean, evitar discrepancias cambiarias o de digitación, transicionar automáticamente las obras de `PDT. OC` a **`EN OBRA`**, aprobar las posiciones de compra de mano de obra y habilitar inmediatamente a las Empresas Colaboradoras (EECC) para la ejecución física y posterior liquidación en campo. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_creacion`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-creacion-oc-capex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:atender_creacion`.
  - El botón transaccional `btnProcesar` se presenta condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_creacion']"` y se deshabilita automáticamente si no existen filas conformes (`conteoValidos == 0`) o si la transacción está en progreso.
* **Comportamiento en Backend (Spring Boot 3):**
  - Los endpoints de pre-validación (`POST /api/v1/mas-despliegue/orden-compra/creaciones/pre-validar`) y persistencia en lote (`POST /api/v1/mas-despliegue/orden-compra/creaciones/atender-lote`) están anotados con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_creacion')")`.
  - En caso de token inválido o ausencia de scope/rol, retorna `403 Forbidden` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:**
  Tras la validación de cotización de una obra individual en Más Despliegue (`HU-MAS-009`), HubLean genera una solicitud de creación de Orden de Compra en estado `PENDIENTE` y el Itemplan queda en estado `PDT. OC`. Los operadores de GETEC tramitan las solicitudes en SAP ERP emitiendo los números de Cesta y Orden de Compra. Mediante este módulo, GETEC sincroniza masivamente las respuestas contables en HubLean para autorizar el inicio de trabajos en campo.
* **Paso previo en la operación:**
  - Aprobación de cotización y generación de la solicitud de creación de OC en `HU-MAS-009`, fijando el Itemplan en `PDT. OC`.
  - Emisión de la Cesta presupuestal y Orden de Compra en SAP ERP (módulo MM/FI).
* **Paso posterior en la operación:**
  - Actualización atómica de la solicitud en `solicitud_orden_compra` a `ATENDIDO` (`estado = 2`), registrando Cesta, OC, Costo SAP, usuario validador y fecha de atención.
  - Transición del Itemplan en `planobra` al estado **`EN OBRA`** (`idEstadoPlan = 3`), asignando OC, Cesta y marcando `estado_sol_oc = 'ATENDIDO'`.
  - Aprobación de la PTR de Mano de Obra (`ptr_planta_interna`) y habilitación de la Empresa Colaboradora (`ROLE_EECC`) para ejecutar los trabajos físicos en campo y posterior liquidación (`HU-MAS-011`).
  - Notificación asíncrona de eventos a Sites Inventory (`API_CODIGO_DESMONTAJE` o `API_MOVEMENT_SOL_BAJASITIO`) si la obra involucra desmontaje o baja de sitio.
* **Premisas de Estado:**
  - Solicitud de OC debe existir en base de datos y encontrarse estrictamente en estado `PENDIENTE` (`estado = 1`).
  - El Itemplan asociado debe encontrarse en estado `PDT. OC`.
  - La solicitud debe estar vinculada a un único Itemplan activo (`cant = 1`).
  - La obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`).
  - El número de Orden de Compra debe ser estrictamente único en el maestro de obras (`RN-MAS-024`).
* 🚫 **Fuera de Alcance:**
  - Generación de cotizaciones y aprobación de partidas de mano de obra (`HU-MAS-008`, `HU-MAS-009`).
  - Liquidación física en campo y carga de evidencias documentales (`HU-MAS-011`).
  - Atención masiva de solicitudes de edición (`upMasiOcDev`), certificación (`upMasiOcCert`) o anulación (`upMasiOcAnul`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles deben usar obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Muestra el título de la consola: "Atención Masiva de Creación de Orden de Compra CAPEX". | Texto informativo estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. | ✅ Entregado |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick` / `GET /exParMOOCMas`. | Emite petición binaria para generar el archivo de 4 columnas (`CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`). Muestra spinner de descarga. | ✅ Entregado |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Agrupa los controles de selección, subida e inspección del lote de creación. | Valida la presencia de archivo y extensiones permitidas antes de habilitar el botón de subida. | ✅ Entregado |
| `fupArchivoExcel` | Input File / FileUploader | **Sí** | Permite al analista financiero seleccionar el archivo Excel con el lote de compras. Dispara evento `onChange`. | Valida formato de archivo admitido (`.xls`, `.xlsx`) y tamaño máximo ($\le 5\text{ MB}$). En caso de archivo no válido, resalta el borde en color de error y limpia el control. | ✅ Entregado |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y dispara la validación preliminar en memoria. Dispara `onClick` / `POST /upFiPoMoOCMas`. | Se habilita únicamente al tener un archivo válido seleccionado en `fupArchivoExcel`. Muestra spinner de análisis y bloquea re-envíos concurrentes. | ✅ Entregado |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está parseando y validando las filas del archivo Excel contra la base de datos. | Se activa reactivamente durante la ejecución de la petición Ajax/REST y se oculta al renderizar la grilla. | ✅ Entregado |
| `pnlResumenLote` | Panel Contenedor / Card | No (Display) | Presenta un resumen estadístico de la pre-validación del lote de compras. | Muestra contadores reactivos: Total Registros (`lblTotalRegistros`), Registros Conformes (`lblTotalValidos` con badge verde) e Inconsistencias (`lblTotalObservados` con badge rojo). | ✅ Entregado |
| `tblPrevisualizacionCreacionOc` | Grilla DataTable | **Sí** | Despliega el resultado de la validación fila por fila del archivo cargado. | Grilla paginada (10/25/50 registros) con ordenamiento y buscador reactivo. Permite filtrar por estado (Todos, Solo Válidos, Solo Observados). | ✅ Entregado |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código alfanumérico de la solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000123`). | Renderiza el texto de la solicitud extraído de la columna 0 del archivo. | ✅ Entregado |
| `lblColCesta` | Columna Grilla | **Sí** | Visualiza el código de Cesta asignado en SAP (`CESTA`, ej. `CESTA-88412`). | Renderiza el texto extraído de la columna 1 del archivo. | ✅ Entregado |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Visualiza el número de Orden de Compra (`ORDEN COMPRA`, ej. `4500918234`). | Renderiza el número de OC extraído de la columna 2. Resalta en rojo si ya existe en otro Itemplan (`RN-MAS-024`). | ✅ Entregado |
| `lblColCostoSap` | Columna Grilla | **Sí** | Visualiza el monto de compra asignado en SAP (`COSTO SAP`, ej. `12500.50`). | Renderiza el decimal extraído de la columna 3. Resalta en rojo si supera la tolerancia $\le 1.00$ en PEN (`RN-MAS-023`). | ✅ Entregado |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para filas conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. | ✅ Entregado |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el dictamen de validación o el mensaje de error de negocio exacto. | En filas conformes muestra "OK". En inconsistencias muestra el mensaje de negocio exacto (ej. "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO", "LA OC YA SE ENCUENTRA EN UN ITEMPLAN"). | ✅ Entregado |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote de compras conformes. Dispara `onClick`. | Se habilita estrictamente si existe al menos 1 registro conforme en el lote (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. | ✅ Entregado |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados cargados en la grilla y limpia la memoria. Dispara `onClick`. | Limpia `tblPrevisualizacionCreacionOc`, resetea `frmCargaArchivo` y oculta `pnlResumenLote`. | ✅ Entregado |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Diálogo emergente de confirmación previa a la persistencia transaccional. | Muestra el mensaje `MSG-MAS-CNF-004` con el total de obras que transicionarán a `EN OBRA`. Bloquea el backdrop. | ✅ Entregado |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la transacción en el modal y dispara `POST /saPoMoOCMas`. | Cierra el modal, muestra spinner general y ejecuta la persistencia en lote. | ✅ Entregado |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo `mdlConfirmacionProceso` manteniendo la grilla visible para revisión. | ✅ Entregado |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega toasts flotantes de éxito, advertencia o error. | Mensaje de éxito al completar el lote (`MSG-MAS-SUC-004`) o errores de I/O / sesión (`MSG-MAS-CRE-009`, `MSG-MAS-CRE-010`). Auto-dismiss en 5 segundos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-003` | Datos Mandatorios para Atención de Creación de OC | Todo registro procesado en creación masiva debe aportar obligatoriamente los cuatro atributos clave: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP` ($> 0$). | Validación de Consistencia |
| `RN-MAS-016` | Forzado Invariable de Posición de Ítem (PO = 1) | La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra y sus órdenes de compra. | Regla de Negocio / Integración SAP |
| `RN-MAS-023` | Tolerancia de Costos y Exención de Moneda Extranjera | La diferencia absoluta entre el costo unitario de mano de obra registrado en web y el costo reportado por SAP no debe superar S/ 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ PEN). Las solicitudes contratadas en moneda extranjera (`USD`) quedan automáticamente exentas de este control. | Integridad Financiera Bloqueante |
| `RN-MAS-024` | Unicidad de OC y Control de Quiebres en Carga Masiva | La Orden de Compra debe ser estrictamente única en el sistema (`existeItemplanConOC == 0`), la solicitud debe estar en estado `PENDIENTE` (`1`) y la obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`). Al persistir, el Itemplan transita automáticamente a **`EN OBRA`** (`idEstadoPlan = 3`). | Integridad Transaccional / Transición |
| `RN-GLO-001` | Registro Inmutable de Auditoría Transaccional | Toda atención exitosa registra en la solicitud el `usuario_valida`, la fecha y hora de atención, y el log histórico de auditoría del expediente. | Transaccional / Auditoría |
| `RN-GLO-002` | Control de Concurrencia y Bloqueo Optimista | El procesamiento del lote se ejecuta bajo aislamiento transaccional y bloqueo optimista, previniendo dobles atenciones concurrentes. | Transaccional / Concurrencia |
| `RN-GLO-003` | Trazabilidad E2E y Notificaciones de Integración | Sincronización asíncrona mediante webhooks/eventos hacia Sites Inventory cuando la obra involucre desmontaje de elementos o baja de sitio al transitar a `EN OBRA`. | Integración Asíncrona Externa |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-004`  
  *Texto oficial:* `"Se asignaron exitosamente las Órdenes de Compra a {total_atendidas} obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA."`
* **Mensajes de Validación y Bloqueo por Fila en Grilla:**  
  * `MSG-MAS-CRE-001`: `"SOLICITUD NO RECONOCIDA"` (La solicitud no existe en base de datos o no corresponde al tipo creación).
  * `MSG-MAS-CRE-002`: `"Tiene una solicitud en quiebre"` (La solicitud o el Itemplan registra quiebre presupuestal activo `flg_presupuesto_oc IN [1, 2, 3]`).
  * `MSG-MAS-CRE-003`: `"LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO"` (Discrepancia absoluta $> 1.00$ entre costo web y Costo SAP en moneda nacional).
  * `MSG-MAS-CRE-004`: `"LA OC YA SE ENCUENTRA EN UN ITEMPLAN"` (El número de Orden de Compra ya está registrado en otra obra).
  * `MSG-MAS-CRE-005`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (Solicitud sin Itemplan vinculado en base de datos).
  * `MSG-MAS-CRE-006`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (Inconsistencia: solicitud vinculada a múltiples obras).
  * `MSG-MAS-CRE-007`: `"SOLICITUD ATENDIDA"` (La solicitud ya fue procesada previamente con `estado = 2`).
  * `MSG-MAS-CRE-008`: `"SOLICITUD CANCELADA"` (La solicitud fue desestimada o cancelada con `estado = 3`).
  * `MSG-MAS-CRE-011`: `"No existen registros válidos en el archivo cargado para procesar."` (Al intentar procesar un lote con 0 filas conformes).
* **Mensajes Generales y de Infraestructura:**  
  * `MSG-MAS-CRE-009`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` (Falla de I/O o carga multipart).
  * `MSG-MAS-CRE-010`: `"Su sesion expiro, porfavor vuelva a logearse."` (Token JWT expirado o sesión inválida / 401 Unauthorized).
* **Mensaje de Confirmación (Modal):**  
  * `MSG-MAS-CNF-004`: `"¿Está seguro de que desea asignar la Orden de Compra a las {total_obras} obras válidas procesadas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormato` (Botón de Acción Transaccional):**
  * *Función Operativa:* Genera al vuelo y descarga en el navegador la plantilla oficial en formato Microsoft Excel de cuatro columnas (`CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`) con formato preestablecido.
  * *Evento / Acción Disparadora:* Evento `onClick`. Dispara petición `GET /api/v1/mas-despliegue/orden-compra/creaciones/formato`.
  * *Validación y Reglas Asociadas:* Requiere sesión autenticada con permiso `mas_despliegue:orden_compra:atender_creacion`.
  * *Feedback Visual al Usuario:* Muestra un spinner reactivo dentro del botón mientras se genera el blob binario y descarga el archivo `solicitud_oc.xls`.
* **`fupArchivoExcel` (Cargador de Archivos / File Uploader):**
  * *Función Operativa:* Componente interactivo drag-and-drop o explorador de archivos para seleccionar el archivo `.xls` o `.xlsx` completado por el analista financiero con el reporte de compras emitido por SAP ERP.
  * *Evento / Acción Disparadora:* Evento `onChange` o drop de archivo.
  * *Validación y Reglas Asociadas:* Valida que el archivo seleccionado posea extensión `.xls` o `.xlsx`, y que su tamaño no supere los 5 MB. En caso de formato no válido, resalta el borde en color de error y muestra mensaje descriptivo.
  * *Feedback Visual al Usuario:* Muestra el nombre del archivo seleccionado, tamaño formateado e icono de confirmación de archivo cargado.
* **`btnSubirArchivo` (Botón de Acción Primario):**
  * *Función Operativa:* Transfiere el archivo multipart al backend para su parseo en memoria y ejecución de la batería de validaciones fila por fila.
  * *Evento / Acción Disparadora:* Evento `onClick` del formulario `frmCargaArchivo`.
  * *Validación y Reglas Asociadas:* Se habilita únicamente cuando `fupArchivoExcel` contiene un archivo válido. Bloquea el botón y el input file mientras se procesa la validación.
  * *Feedback Visual al Usuario:* Transiciona el estado del botón a "Analizando lote..." con spinner giratorio `spnProcesandoCarga`. Al culminar, renderiza `pnlResumenLote` y `tblPrevisualizacionCreacionOc`.
* **`pnlResumenLote` (Tarjeta de Métricas de Auditoría del Lote):**
  * *Función Operativa:* Proporciona al operador una vista ejecutiva inmediata del estado del lote analizado antes de comprometer la asignación de compras.
  * *Evento / Acción Disparadora:* Se renderiza automáticamente tras la respuesta exitosa del análisis de archivo.
  * *Validación y Reglas Asociadas:* Calcula la sumatoria de registros: `Total = Válidos + Observados`.
  * *Feedback Visual al Usuario:* Tres tarjetas métricas:
    - `lblTotalRegistros`: Total de filas leídas en el Excel.
    - `lblTotalValidos`: Cantidad de filas con `OK` (resaltado con badge verde y fondo suave).
    - `lblTotalObservados`: Cantidad de filas con error de negocio o discrepancia de costo (resaltado con badge rojo y contador destacado).
* **`tblPrevisualizacionCreacionOc` (Grilla DataTable Reactiva):**
  * *Función Operativa:* Presenta la pre-visualización detallada de cada fila leída del Excel para auditoría visual antes de persistir.
  * *Evento / Acción Disparadora:* Permite búsqueda rápida en tiempo real, ordenamiento por columnas y filtrado reactivo mediante segmented buttons (`Todos`, `Solo Aptos para Procesar`, `Solo con Errores`).
  * *Validación y Reglas Asociadas:* Aplica formateo condicional: las filas con discrepancia de costo $> 1.00$ o solicitud no apta presentan estilo de fondo tenue de advertencia y texto explicativo en la columna `Observación`.
  * *Feedback Visual al Usuario:* Paginador responsivo de 10/25/50 elementos, conteo de registros filtrados y tooltips explicativos en los badges de error.
* **`btnProcesar` (Botón de Acción Transaccional):**
  * *Función Operativa:* Disparador principal para iniciar la atención masiva de las creaciones válidas en base de datos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Abre el modal `mdlConfirmacionProceso`.
  * *Validación y Reglas Asociadas:* Habilitado únicamente si `lblTotalValidos > 0`. Si el lote analizado tiene cero filas aptas, permanece deshabilitado (`disabled`).
  * *Feedback Visual al Usuario:* Botón con énfasis visual primario y badge que indica la cantidad de registros a procesar (ej. `ASIGNAR OC (42 REGISTROS)`).
* **`mdlConfirmacionProceso` (Diálogo Modal de Confirmación):**
  * *Función Operativa:* Barrera de seguridad (Poka-Yoke) para prevenir la asignación accidental masiva de órdenes de compra.
  * *Evento / Acción Disparadora:* Se abre al pulsar `btnProcesar`.
  * *Validación y Reglas Asociadas:* Requiere confirmación explícita mediante clic en `btnConfirmarModal`.
  * *Feedback Visual al Usuario:* Modal centrado con fondo atenuado (backdrop no descartable por clic exterior), mensaje `MSG-MAS-CNF-004`, lista de resumen del lote y botones `btnConfirmarModal` y `btnCerrarModal`.
* **`tstNotificacion` (Sistema de Mensajes Toast):**
  * *Función Operativa:* Informa al usuario sobre el resultado final de la persistencia o cualquier evento anómalo durante el flujo.
  * *Evento / Acción Disparadora:* Respuestas de los endpoints de backend (200 OK, 400 Bad Request, 403 Forbidden, 500 Error).
  * *Validación y Reglas Asociadas:* Clasificación semántica (éxito en verde, error en rojo, advertencia en ámbar).
  * *Feedback Visual al Usuario:* Notificación en la esquina superior derecha con icono, título, mensaje y barra de progreso de temporizador de 5 segundos con botón de cierre manual.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:**
  - Vista modular dentro de la arquitectura de Más Despliegue (`MasDespliegueModule` / Standalone Components en Angular 18+).
  - Encabezado con breadcrumbs de navegación: `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Creación CAPEX`.
  - Panel superior dividido en dos secciones:
    - **Área Izquierda:** Instrucciones de uso, recordatorio de tolerancia de costo $\le \text{S/ } 1.00$ y botón `btnDescargarFormato`.
    - **Área Derecha:** Dropzone interactivo para `fupArchivoExcel` con botón de envío `btnSubirArchivo`.
  - Panel central (desplegado condicionalmente tras el análisis): Tarjetas métricas `pnlResumenLote` y grilla `tblPrevisualizacionCreacionOc`.
  - Barra de acciones inferior: Botones `btnCancelarLote` y `btnProcesar`.
* **Manejo de Estado Reactivo:**
  - Implementado mediante **Angular Signals** (`archivoSeleccionado = signal<File | null>(null)`, `estadoLote = signal<EstadoLoteEnum>('INICIAL')`, `resumenLote = signal<ResumenLoteDTO | null>(null)`).
  - Estado reactivo que conmuta fluidamente entre `INICIAL` (sin archivo), `ANALIZANDO` (spinner activo), `VALIDADO` (grilla con datos) y `PROCESANDO` (guardado en curso).
  - Directivas estructurales de autorización `*hasPermission="['mas_despliegue:orden_compra:atender_creacion']"`.
* **Flujo de Interacción:**
  1. El analista financiero de GETEC ingresa a la consola y pulsa `btnDescargarFormato` para descargar la plantilla oficial.
  2. Completa los Códigos de Solicitud, Cestas, Órdenes de Compra y Costos SAP emitidos por SAP ERP.
  3. Arrastra o selecciona el archivo en `fupArchivoExcel` y presiona `btnSubirArchivo`.
  4. La aplicación valida el formato y envía el archivo al servicio REST, activando `spnProcesandoCarga`.
  5. El backend retorna el listado validado y el frontend computa las métricas en `pnlResumenLote` y renderiza `tblPrevisualizacionCreacionOc`.
  6. El analista revisa los registros observados (en rojo) y los registros conformes (en verde).
  7. Hace clic en `btnProcesar`, revisa el resumen en el modal `mdlConfirmacionProceso` y confirma la operación.
  8. La transacción se ejecuta atómicamente en el microservicio: se actualizan las solicitudes a `ATENDIDO`, los Itemplans transicionan a `EN OBRA`, se notifican eventos a Sites Inventory si aplica, se despliega el toast `tstNotificacion` con `MSG-MAS-SUC-004` y la pantalla se reinicia para un nuevo lote.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-010 @smoke @happy_path @moneda_nacional
Escenario: Atención masiva conforme de solicitudes de creación de Orden de Compra en moneda nacional
  Dado que el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_creacion" está autenticado en HubLean
  Y tiene acceso a la consola de Atención Masiva de Creación de OC CAPEX
  Y existen solicitudes de creación en estado "PENDIENTE" (estado = 1) asociadas a un Itemplan en estado "PDT. OC"
  Cuando el analista selecciona un archivo Excel válido con Costo SAP dentro de la tolerancia de S/ 1.00 respecto al costo web y pulsa "btnSubirArchivo"
  Entonces el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCreacionOc"
  Y marca los registros conformes con badge "OK" en color verde
  Y habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  Cuando el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Entonces el sistema ejecuta la actualización transaccional en lote
  Y actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando Cesta, OC, Costo SAP, usuario validador y fecha actual
  Y fija la posición de la orden en el valor ordinal 1 (RN-MAS-016)
  Y transiciona de forma automática los Itemplans al estado "EN OBRA" (idEstadoPlan = 3)
  Y aprueba las posiciones de trabajo de mano de obra asociadas
  Y despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-004"

@HU-MAS-010 @happy_path @moneda_extranjera
Escenario: Exención de tolerancia de costo para contratos en Dólares (USD)
  Dado que una solicitud de creación de OC pertenece a una obra contratada en moneda "USD"
  Cuando el analista carga un archivo con un "COSTO SAP" que difiere del costo web registrado
  Entonces el sistema aplica automáticamente la exención de tolerancia por tipo de cambio flotante (RN-MAS-023)
  Y valida la fila como apta mostrando badge "OK" en la columna Observación
  Y permite su asignación y pase a "EN OBRA" sin bloqueos

@HU-MAS-010 @negative @validation
Escenario: Rechazo de fila por discrepancia superior a la tolerancia en moneda nacional
  Dado que una solicitud en moneda nacional ("PEN") presenta una diferencia absoluta mayor a S/ 1.00 entre el costo web y el Costo SAP
  Cuando el sistema ejecuta la pre-validación en memoria
  Entonces la fila se despliega en "tblPrevisualizacionCreacionOc" con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO" (MSG-MAS-CRE-003)
  Y excluye dicha fila del conjunto de registros aptos para asignación

@HU-MAS-010 @negative @business_rule
Escenario: Bloqueo de fila por Orden de Compra duplicada en otro Itemplan
  Dado que el archivo Excel contiene un número de Orden de Compra que ya fue asignado previamente a otra obra en el sistema
  Cuando el sistema ejecuta la verificación de unicidad (RN-MAS-024)
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" (MSG-MAS-CRE-004)
  Y previene la asignación duplicada de la Orden de Compra

@HU-MAS-010 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRE-002)
  Y descuenta el registro del contador de filas procesables

@HU-MAS-010 @negative @validation
Escenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Dado que el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  Cuando finaliza el análisis preliminar en memoria
  Entonces el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  Y mantiene deshabilitado el botón "btnProcesar"
  Y si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar" (MSG-MAS-CRE-011)

@HU-MAS-010 @alternative @cancel
Escenario: Descarte del lote validado sin persistir cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionCreacionOc" y el formulario "frmCargaArchivo"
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
- [x] La Sección 7 incluye escenarios `@happy_path @moneda_nacional`, `@happy_path @moneda_extranjera`, `@negative @validation`, `@negative @business_rule` y `@alternative @cancel`.
- [x] El flujo origen tiene actualizados sus IDs en `child_stories` y en la Sección 6.3.
- [x] La matriz `matriz_mas_despliegue.csv` fue sincronizada con la fila correspondiente en estado `Draft`.
