---
id: "HU-MAS-014"
title: "Atención Masiva en Lote de Certificación de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-CERT"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-012"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "upMasiOcCert"
  permission_db_id: 301
  endpoint: "/saPoMoOCMasCert"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-014`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-CERT`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-014` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Certificación de Orden de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Carga Masiva de Certificación OC (`C_registro_oc_solicitud_masivo_cert` / `upMasiOcCert`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Certificación OC CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de certificación en formato Excel (2 columnas: `CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`), cargar el archivo con los Códigos de Certificación emitidos por SAP ERP, validar sintácticamente en memoria la longitud exacta de 10 dígitos y las premisas de estado (solicitudes con 100% de firmas digitales suscritas y sin quiebres), y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes de certificación y transicionar los Itemplans al estado final `CERTIFICADO`. (✅ Entregado)
* **Valor / Beneficio (Para):** Consolidar el cierre financiero y contable masivo de las obras móviles con financiamiento CAPEX, garantizando que ninguna obra sea certificada sin el debido respaldo jerárquico de firmas digitales en el Acta de Certificación (`RN-MAS-008`), asociando de forma inmutable el código contable de 10 dígitos y habilitando la trazabilidad de liquidación requerida por el área de control financiero y auditoría externa. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_certificacion`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-certificacion-oc-capex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:atender_certificacion`.
  - El botón transaccional `btnProcesar` se encuentra condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_certificacion']"` y se deshabilita automáticamente si no existen filas válidas (`conteoValidos == 0`) o si la transacción está en progreso.
* **Comportamiento en Backend (Spring Boot 3):**
  - Los endpoints de pre-validación (`POST /api/v1/mas-despliegue/orden-compra/certificaciones/pre-validar`) y atención en lote (`POST /api/v1/mas-despliegue/orden-compra/certificaciones/atender-lote`) están anotados con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_certificacion')")`.
  - Si el token no cuenta con el scope autorizado, se deniega la petición retornando `403 Forbidden` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:**
  En Más Despliegue, una vez concluida la validación de la obra en `HU-MAS-012` y suscritas las firmas digitales del Acta de Certificación en `HL-119` (o resuelta la adenda de edición si hubo incremento de costo), la solicitud de certificación (`tipo_solicitud = 3`) pasa de `EN ESPERA DE ACTA` (`estado = 5`) a `PENDIENTE` (`estado = 1`). El equipo de GETEC tramita el registro en SAP ERP, el cual genera un **Código Oficial de Certificación contable de 10 dígitos numéricos**. Mediante esta consola especializada, GETEC importa y homologa en lote dichos códigos, cerrando la solicitud y transicionando las obras al estado definitivo `CERTIFICADO`.
* **Paso previo en la operación:**
  - Emisión de la solicitud de Certificación de OC (Tipo 3) en `HU-MAS-012`.
  - Culminación del circuito jerárquico de firmas digitales del Acta de Certificación (`RN-MAS-007`, `RN-MAS-015`), logrando `idEstadoFirma = 5` y transicionando la solicitud a `PENDIENTE` (`estado = 1`) conforme a `RN-MAS-008`.
  - Emisión del Código de Certificación en SAP ERP (MM/FI) por parte del gestor contable.
* **Paso posterior en la operación:**
  - Actualización atómica de la solicitud a `ATENDIDO` (`estado = 2`), registrando el código contable, usuario validador y fecha de atención.
  - Transición del Itemplan en `planobra` al estado `CERTIFICADO` (`idEstadoPlan = 23`), asignando el código de certificación, fecha de certificación y marcando `estado_oc_certi = 'ATENDIDO'`.
  - Consolidación de la obra certificada en los tableros analíticos gerenciales y reportería downstream de cierre contable.
* **Premisas de Estado:**
  - Solicitud de OC debe existir en base de datos y corresponder al tipo Certificación (`tipo_solicitud = 3`).
  - La solicitud debe encontrarse estrictamente en estado `PENDIENTE` (`estado = 1`), confirmando que las firmas del acta fueron completadas al 100%. Solicitudes en `estado = 5` (`EN ESPERA DE ACTA`) son rechazadas automáticamente.
  - La solicitud debe estar asociada a un único Itemplan activo (`cant = 1`).
  - La obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`).
  - El código de certificación cargado en el archivo Excel debe ser estrictamente numérico y contener exactamente 10 dígitos.
* 🚫 **Fuera de Alcance:**
  - Firma digital de las actas de certificación (cubierta en el módulo de firmas digitales `HL-119`).
  - Atención masiva de solicitudes de creación (`upMasiOc`), edición (`upMasiOcDev`) o anulación (`upMasiOcAnul`).
  - Liquidación física y documental de partidas de mano de obra en campo (`HU-MAS-011`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles deben usar obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Muestra el título de la consola: "Atención Masiva de Certificación de Orden de Compra CAPEX". | Texto informativo estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. | ✅ Entregado |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick` / `GET /exParMOOCMasCert`. | Emite petición binaria para generar el archivo de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`). Muestra spinner de descarga. | ✅ Entregado |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Agrupa los controles de selección, subida e inspección del lote de certificación. | Valida la presencia de archivo y extensiones permitidas antes de habilitar el botón de subida. | ✅ Entregado |
| `fupArchivoExcel` | Input File / FileUploader | **Sí** | Permite al analista financiero seleccionar el archivo Excel con el lote de certificaciones. Dispara evento `onChange`. | Valida formato de archivo admitido (`.xls`, `.xlsx`) y tamaño máximo ($\le 5\text{ MB}$). Si el archivo es inválido, muestra error inline y limpia el control. | ✅ Entregado |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y dispara la validación preliminar en memoria. Dispara `onClick` / `POST /upFiPoMoOCMasCert`. | Se habilita únicamente al tener un archivo válido seleccionado en `fupArchivoExcel`. Muestra spinner de análisis y bloquea re-envíos concurrentes. | ✅ Entregado |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está parseando y validando las filas del archivo Excel contra la base de datos. | Se activa reactivamente durante la ejecución de la petición Ajax/REST y se oculta al renderizar la grilla. | ✅ Entregado |
| `pnlResumenLote` | Panel Contenedor / Card | No (Display) | Presenta un resumen estadístico de la pre-validación del lote. | Muestra contadores reactivos: Total Registros (`lblTotalRegistros`), Registros Conformes (`lblTotalValidos` con badge verde) e Inconsistencias (`lblTotalObservados` con badge rojo). | ✅ Entregado |
| `tblPrevisualizacionCertificacion` | Grilla DataTable | **Sí** | Despliega el resultado de la validación fila por fila del archivo cargado. | Grilla paginada (10/25/50 registros) con ordenamiento y buscador reactivo. Permite filtrar por estado (Todos, Solo Válidos, Solo Observados). | ✅ Entregado |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código alfanumérico de la solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000999`). | Renderiza el texto de la solicitud extraído de la columna 0 del archivo. | ✅ Entregado |
| `lblColCodigoCertificacion` | Columna Grilla | **Sí** | Visualiza el Código Oficial de Certificación contable (`CODIGO DE CERTIFICACION`, ej. `1000123456`). | Renderiza el código extraído de la columna 1. Resalta en rojo si no cumple con el formato estricto de 10 dígitos. | ✅ Entregado |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para filas conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. | ✅ Entregado |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el dictamen de validación o el mensaje de error de negocio exacto. | En filas conformes muestra "OK". En inconsistencias muestra el mensaje de negocio exacto (ej. "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS", "SOLICITUD EN ESPERA DE ACTA", "SOLICITUD NO RECONOCIDA"). | ✅ Entregado |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote de solicitudes conformes. Dispara `onClick`. | Se habilita estrictamente si existe al menos 1 registro conforme en el lote (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. | ✅ Entregado |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados cargados en la grilla y limpia la memoria. Dispara `onClick`. | Limpia `tblPrevisualizacionCertificacion`, resetea `frmCargaArchivo` y oculta `pnlResumenLote`. | ✅ Entregado |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Diálogo emergente de confirmación previa a la persistencia transaccional. | Muestra el mensaje `MSG-MAS-CNF-010` con el total de solicitudes válidas que serán certificadas. Bloquea el backdrop. | ✅ Entregado |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la transacción en el modal y dispara `POST /saPoMoOCMasCert`. | Cierra el modal, muestra spinner general y ejecuta la persistencia en lote. | ✅ Entregado |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo `mdlConfirmacionProceso` manteniendo la grilla visible para revisión. | ✅ Entregado |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega toasts flotantes de éxito, advertencia o error. | Mensaje de éxito al completar el lote (`MSG-MAS-SUC-008`) o errores de I/O / sesión (`MSG-MAS-CRT-009`, `MSG-MAS-CRT-010`). Auto-dismiss en 5 segundos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-008` | Sincronización Obligatoria entre Firmas y Certificación | Para certificar una obra en lote se requiere que la solicitud de certificación se encuentre estrictamente en estado `PENDIENTE` (`estado = 1`), lo cual garantiza que el Acta de Certificación cuenta con el 100% de firmas digitales aprobadas (`idEstadoFirma = 5`). Si la solicitud se encuentra en espera de firmas (`estado = 5`), es rechazada preventivamente con el mensaje `MSG-MAS-CRT-004`. | Bloqueante por Fila |
| `RN-MAS-CRT-001` | Validación Sintáctica de Código Contable de 10 Dígitos | El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos (`^[0-9]{10}$`). Valores alfabéticos, nulos o de longitud diferente son rechazados de inmediato. | Validación Sintáctica Bloqueante |
| `RN-MAS-CRT-002` | Transición Definitiva de Obra a CERTIFICADO | Al confirmarse la atención masiva, el sistema transiciona de forma atómica el Itemplan en `planobra` al estado final `CERTIFICADO` (`idEstadoPlan = 23`), registra el código contable de certificación, fija la fecha de certificación actual y actualiza la bandera `estado_oc_certi = 'ATENDIDO'`. | Transición Transaccional de Estado |
| `RN-GLO-001` | Registro Inmutable de Auditoría Transaccional | Toda atención exitosa registra en la solicitud el `usuario_valida`, la fecha de atención y el log histórico de auditoría del expediente. | Transaccional / Auditoría |
| `RN-GLO-002` | Control de Concurrencia y Bloqueo Optimista | El procesamiento del lote se ejecuta bajo aislamiento transaccional y bloqueo optimista, previniendo dobles certificaciones concurrentes. | Transaccional / Concurrencia |
| `RN-GLO-003` | Trazabilidad E2E de Eventos de Integración | El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes financieros y auditoría de proyectos móviles. | Consistencia Contable |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-008`  
  *Texto oficial:* `"Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de certificación y las obras transicionaron a estado CERTIFICADO."`
* **Mensajes de Validación y Bloqueo por Fila en Grilla:**  
  * `MSG-MAS-CRT-001`: `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"` (Código no numérico o con longitud distinta a 10 dígitos).
  * `MSG-MAS-CRT-002`: `"SOLICITUD NO RECONOCIDA"` (La solicitud no existe en base de datos o no corresponde al tipo certificación).
  * `MSG-MAS-CRT-003`: `"Tiene una solicitud en quiebre"` (La solicitud o el Itemplan registra quiebre presupuestal activo `flg_presupuesto_oc IN [1, 2, 3]`).
  * `MSG-MAS-CRT-004`: `"SOLICITUD EN ESPERA DE ACTA"` (La solicitud está retenida en estado 5 porque el acta no ha concluido el circuito de firmas digitales).
  * `MSG-MAS-CRT-005`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (La solicitud no tiene un Itemplan vinculado en el expediente).
  * `MSG-MAS-CRT-006`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (Inconsistencia: solicitud vinculada a múltiples obras).
  * `MSG-MAS-CRT-007`: `"SOLICITUD ATENDIDA"` (La solicitud ya fue procesada y certificada previamente con `estado = 2`).
  * `MSG-MAS-CRT-008`: `"SOLICITUD CANCELADA"` (La solicitud fue desestimada o cancelada con `estado = 3`).
  * `MSG-MAS-CRT-011`: `"No existen registros válidos en el archivo cargado para procesar."` (Al intentar procesar un lote con 0 filas conformes).
* **Mensajes Generales y de Infraestructura:**  
  * `MSG-MAS-CRT-009`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` (Falla de I/O o carga multipart).
  * `MSG-MAS-CRT-010`: `"Su sesion expiro, porfavor vuelva a logearse."` (Token JWT expirado o sesión inválida / 401 Unauthorized).
* **Mensaje de Confirmación (Modal):**  
  * `MSG-MAS-CNF-010`: `"¿Está seguro de procesar la atención de certificación para los {total_validos} registros válidos del lote?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormato` (Botón de Acción Transaccional):**
  * *Función Operativa:* Genera al vuelo y descarga en el navegador la plantilla oficial en formato Microsoft Excel de dos columnas (`CODIGO SOLICITUD` y `CODIGO DE CERTIFICACION`) con formato de celda de texto preestablecido para evitar pérdida de ceros a la izquierda en los códigos de 10 dígitos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Dispara petición `GET /api/v1/mas-despliegue/orden-compra/certificaciones/formato`.
  * *Validación y Reglas Asociadas:* Requiere sesión autenticada con permiso `mas_despliegue:orden_compra:atender_certificacion`.
  * *Feedback Visual al Usuario:* Muestra un spinner reactivo dentro del botón mientras se genera el blob binario y descarga el archivo `solicitud_oc.xls`.
* **`fupArchivoExcel` (Cargador de Archivos / File Uploader):**
  * *Función Operativa:* Componente interactivo drag-and-drop o explorador de archivos para seleccionar el archivo `.xls` o `.xlsx` completado por el analista financiero con el reporte de certificación emitido por SAP ERP.
  * *Evento / Acción Disparadora:* Evento `onChange` o drop de archivo.
  * *Validación y Reglas Asociadas:* Valida que el archivo seleccionado posea extensión `.xls` o `.xlsx`, y que su tamaño no supere los 5 MB. En caso de formato no válido, resalta el borde en color de error y muestra mensaje descriptivo.
  * *Feedback Visual al Usuario:* Muestra el nombre del archivo seleccionado, tamaño formateado e icono de confirmación de archivo cargado.
* **`btnSubirArchivo` (Botón de Acción Primario):**
  * *Función Operativa:* Transfiere el archivo multipart al backend para su parseo en memoria y ejecución de la batería de validaciones fila por fila.
  * *Evento / Acción Disparadora:* Evento `onClick` del formulario `frmCargaArchivo`.
  * *Validación y Reglas Asociadas:* Se habilita únicamente cuando `fupArchivoExcel` contiene un archivo válido. Bloquea el botón y el input file mientras se procesa la validación.
  * *Feedback Visual al Usuario:* Transiciona el estado del botón a "Analizando lote..." con spinner giratorio `spnProcesandoCarga`. Al culminar, renderiza `pnlResumenLote` y `tblPrevisualizacionCertificacion`.
* **`pnlResumenLote` (Tarjeta de Métricas de Auditoría del Lote):**
  * *Función Operativa:* Proporciona al operador una vista ejecutiva inmediata del estado del lote analizado antes de comprometer la certificación final.
  * *Evento / Acción Disparadora:* Se renderiza automáticamente tras la respuesta exitosa del análisis de archivo.
  * *Validación y Reglas Asociadas:* Calcula la sumatoria de registros: `Total = Válidos + Observados`.
  * *Feedback Visual al Usuario:* Tres tarjetas métricas:
    - `lblTotalRegistros`: Total de filas leídas en el Excel.
    - `lblTotalValidos`: Cantidad de filas con `OK` (resaltado con badge verde y fondo suave).
    - `lblTotalObservados`: Cantidad de filas con error de negocio o formato (resaltado con badge rojo y contador destacado).
* **`tblPrevisualizacionCertificacion` (Grilla DataTable Reactiva):**
  * *Función Operativa:* Presenta la pre-visualización detallada de cada fila leída del Excel para auditoría visual antes de persistir.
  * *Evento / Acción Disparadora:* Permite búsqueda rápida en tiempo real, ordenamiento por columnas y filtrado reactivo mediante segmented buttons (`Todos`, `Solo Aptos para Certificar`, `Solo con Errores`).
  * *Validación y Reglas Asociadas:* Aplica formateo condicional: las filas con código inválido o solicitud no apta presentan estilo de fondo tenue de advertencia y texto explicativo en la columna `Observación`.
  * *Feedback Visual al Usuario:* Paginador responsivo de 10/25/50 elementos, conteo de registros filtrados y tooltips explicativos en los badges de error.
* **`btnProcesar` (Botón de Acción Transaccional):**
  * *Función Operativa:* Disparador principal para iniciar la atención masiva de las certificaciones válidas en base de datos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Abre el modal `mdlConfirmacionProceso`.
  * *Validación y Reglas Asociadas:* Habilitado únicamente si `lblTotalValidos > 0`. Si el lote analizado tiene cero filas aptas, permanece deshabilitado (`disabled`).
  * *Feedback Visual al Usuario:* Botón con énfasis visual primario y badge que indica la cantidad de registros a procesar (ej. `PROCESAR CERTIFICACIÓN (38 REGISTROS)`).
* **`mdlConfirmacionProceso` (Diálogo Modal de Confirmación):**
  * *Función Operativa:* Barrera de seguridad (Poka-Yoke) para prevenir la certificación accidental masiva de obras móviles.
  * *Evento / Acción Disparadora:* Se abre al pulsar `btnProcesar`.
  * *Validación y Reglas Asociadas:* Requiere confirmación explícita mediante clic en `btnConfirmarModal`.
  * *Feedback Visual al Usuario:* Modal centrado con fondo atenuado (backdrop no descartable por clic exterior), mensaje `MSG-MAS-CNF-010`, lista de resumen del lote y botones `btnConfirmarModal` y `btnCerrarModal`.
* **`tstNotificacion` (Sistema de Mensajes Toast):**
  * *Función Operativa:* Informa al usuario sobre el resultado final de la persistencia o cualquier evento anómalo durante el flujo.
  * *Evento / Acción Disparadora:* Respuestas de los endpoints de backend (200 OK, 400 Bad Request, 403 Forbidden, 500 Error).
  * *Validación y Reglas Asociadas:* Clasificación semántica (éxito en verde, error en rojo, advertencia en ámbar).
  * *Feedback Visual al Usuario:* Notificación en la esquina superior derecha con icono, título, mensaje y barra de progreso de temporizador de 5 segundos con botón de cierre manual.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:**
  - Vista modular dentro de la arquitectura de Más Despliegue (`MasDespliegueModule` / Standalone Components en Angular 18+).
  - Encabezado con breadcrumbs de navegación: `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Certificación CAPEX`.
  - Panel superior dividido en dos secciones:
    - **Área Izquierda:** Instrucciones de uso, recordatorio de longitud de 10 dígitos contables y botón `btnDescargarFormato`.
    - **Área Derecha:** Dropzone interactivo para `fupArchivoExcel` con botón de envío `btnSubirArchivo`.
  - Panel central (desplegado condicionalmente tras el análisis): Tarjetas métricas `pnlResumenLote` y grilla `tblPrevisualizacionCertificacion`.
  - Barra de acciones inferior: Botones `btnCancelarLote` y `btnProcesar`.
* **Manejo de Estado Reactivo:**
  - Implementado mediante **Angular Signals** (`archivoSeleccionado = signal<File | null>(null)`, `estadoLote = signal<EstadoLoteEnum>('INICIAL')`, `resumenLote = signal<ResumenLoteDTO | null>(null)`).
  - Estado reactivo que conmuta fluidamente entre `INICIAL` (sin archivo), `ANALIZANDO` (spinner activo), `VALIDADO` (grilla con datos) y `PROCESANDO` (guardado en curso).
  - Directivas estructurales de autorización `*hasPermission="['mas_despliegue:orden_compra:atender_certificacion']"`.
* **Flujo de Interacción:**
  1. El analista financiero de GETEC ingresa a la consola y pulsa `btnDescargarFormato` para descargar la plantilla oficial.
  2. Completa los Códigos de Solicitud y Códigos de Certificación de 10 dígitos emitidos por SAP en el archivo Excel.
  3. Arrastra o selecciona el archivo en `fupArchivoExcel` y presiona `btnSubirArchivo`.
  4. La aplicación valida el formato y envía el archivo al servicio REST, activando `spnProcesandoCarga`.
  5. El backend retorna el listado validado y el frontend computa las métricas en `pnlResumenLote` y renderiza `tblPrevisualizacionCertificacion`.
  6. El analista revisa los registros observados (en rojo) y los registros conformes (en verde).
  7. Hace clic en `btnProcesar`, revisa el resumen en el modal `mdlConfirmacionProceso` y confirma la operación.
  8. La transacción se ejecuta atómicamente en el microservicio: se actualizan las solicitudes a `ATENDIDO`, los Itemplans transicionan a `CERTIFICADO`, se despliega el toast `tstNotificacion` con `MSG-MAS-SUC-008` y la pantalla se reinicia para un nuevo lote.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-014 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra CAPEX
  Dado que el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion" está autenticado en HubLean
  Y tiene acceso a la consola de Atención Masiva de Certificación de OC CAPEX
  Y existen solicitudes de certificación en estado "PENDIENTE" (estado = 1) con el 100% de firmas digitales aprobadas en el acta (RN-MAS-008)
  Cuando el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Códigos de Certificación de 10 dígitos y pulsa "btnSubirArchivo"
  Entonces el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCertificacion"
  Y marca los registros conformes con badge "OK" en color verde
  Y habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  Cuando el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Entonces el sistema ejecuta la actualización transaccional en lote
  Y actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando el código de certificación, usuario validador y fecha actual
  Y transiciona de forma definitiva el Itemplan en "planobra" al estado "CERTIFICADO" (idEstadoPlan = 23)
  Y despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-008"

@HU-MAS-014 @negative @validation
Escenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Dado que el analista carga un archivo Excel donde una fila contiene un código de certificación de 8 dígitos ("12345678") o con caracteres alfabéticos
  Cuando el sistema ejecuta la validación preliminar en memoria
  Entonces la fila se despliega en "tblPrevisualizacionCertificacion" con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-CRT-001)
  Y excluye dicha fila del conjunto de registros aptos para certificación

@HU-MAS-014 @negative @business_rule
Escenario: Rechazo de fila por solicitud retenida en espera de firmas de acta
  Dado que una de las solicitudes en el archivo se encuentra retenida en estado "EN ESPERA DE ACTA" (estado = 5) por firmas incompletas
  Cuando el sistema evalúa la fila contra la base de datos aplicando la regla "RN-MAS-008"
  Entonces marca la fila con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-CRT-004)
  Y bloquea la certificación de dicha obra hasta que concluya el circuito de firmas digitales

@HU-MAS-014 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRT-003)
  Y descuenta el registro del contador de filas procesables

@HU-MAS-014 @negative @validation
Escenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Dado que el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  Cuando finaliza el análisis preliminar en memoria
  Entonces el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  Y mantiene deshabilitado el botón "btnProcesar"
  Y si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar" (MSG-MAS-CRT-011)

@HU-MAS-014 @alternative @cancel
Escenario: Descarte del lote validado sin persistir cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionCertificacion" y el formulario "frmCargaArchivo"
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
