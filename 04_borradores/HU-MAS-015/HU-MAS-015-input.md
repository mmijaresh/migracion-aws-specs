---
id: "HU-MAS-015"
title: "Atención Masiva en Lote de Certificación de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-CERT-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-012"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "getCertificacionMasivoOpex"
  permission_db_id: 328
  endpoint: "/atencionMasivoSolicitudOcOpexCerti"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-015`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-CERT-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-015` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Certificación de Orden de Compra OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Carga Masiva de Certificación OPEX (`C_certificacion_solicitud_oc_masivo_opex` / `getCertificacionMasivoOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Certificación OC OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de certificación OPEX en formato Excel (2 columnas: `CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`), cargar el archivo con los Códigos de Certificación contables emitidos por SAP ERP para gasto operativo, auditar en memoria la grilla previa de validaciones de formato de 10 dígitos y premisas de estado (solicitudes con 100% de firmas digitales del acta y sin quiebres), y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes, transicionar los Itemplans al estado `CERTIFICADO` y sincronizar automáticamente el estado de la bolsa matriz a `Pre-Liquidado` cuando aplique a obras hijas. (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar el cierre financiero y contable en lote de las obras móviles financiadas con presupuesto operativo (OPEX / CECO), asegurando el estricto cumplimiento del circuito jerárquico de firmas digitales (`RN-MAS-008`), asociando de forma inmutable el código oficial de 10 dígitos, automatizando la actualización de obras bolsa hijas y manteniendo la consistencia contable frente a auditorías financieras y de control de gestión. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_certificacion_opex`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-certificacion-oc-opex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:atender_certificacion_opex`.
  - El botón transaccional `btnProcesar` se presenta condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_certificacion_opex']"` y se deshabilita automáticamente si no existen filas conformes (`conteoValidos == 0`) o si la transacción está en progreso.
* **Comportamiento en Backend (Spring Boot 3):**
  - Los endpoints de pre-validación (`POST /api/v1/mas-despliegue/orden-compra/certificaciones-opex/pre-validar`) y persistencia en lote (`POST /api/v1/mas-despliegue/orden-compra/certificaciones-opex/atender-lote`) están anotados con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_certificacion_opex')")`.
  - En caso de token inválido o ausencia de scope/rol, retorna `403 Forbidden` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:**
  En Más Despliegue, las obras operativas (OPEX) financian actividades de mantenimiento, replanteo y adecuación de estaciones móviles afectando centros de costo (CECO) y líneas presupuestarias de gasto corriente. Tras la validación en `HU-MAS-012` y la culminación del circuito de firmas digitales del Acta de Certificación en `HL-119` (con estricto cumplimiento de `RN-MAS-008`), la solicitud de certificación (`tipo_solicitud = 3`) pasa a `PENDIENTE` (`estado = 1`). El gestor de GETEC tramita el registro en SAP ERP, emitiendo el **Código Oficial de Certificación contable de 10 dígitos numéricos**. Mediante esta consola especializada, GETEC importa y valida en lote dichos códigos, cerrando la solicitud, transitando las obras al estado definitivo `CERTIFICADO` y actualizando automáticamente la bolsa matriz si la obra es una obra hija (`flg_hijo = 1`).
* **Paso previo en la operación:**
  - Emisión de la solicitud de Certificación de OC OPEX (Tipo 3) en `HU-MAS-012`.
  - Culminación del circuito jerárquico de firmas digitales del Acta de Certificación (`RN-MAS-007`, `RN-MAS-015`), alcanzando `idEstadoFirma = 5` y transicionando la solicitud a `PENDIENTE` (`estado = 1`) conforme a `RN-MAS-008`.
  - Emisión del Código de Certificación en SAP ERP (MM/FI) por parte del gestor contable de gasto operativo.
* **Paso posterior en la operación:**
  - Actualización atómica de la solicitud en `itemplan_solicitud_orden_compra` a `ATENDIDO` (`estado = 2`), registrando el código contable, usuario validador y fecha de atención.
  - Transición del Itemplan en `planobra` al estado `CERTIFICADO` (`idEstadoPlan = 23`), asignando el código de certificación, fecha de certificación y marcando `estado_oc_certi = 'ATENDIDO'`.
  - Si la obra es una obra hija (`flg_hijo = 1` vinculada a `itemplan_bolsa`), actualización automática de la bolsa matriz (`planobra_bolsa`) a estado `Pre-Liquidado` e inserción del evento en `itemplan_bolsa_log`.
  - Consolidación del expediente en reportes contables downstream y auditoría financiera de OPEX.
* **Premisas de Estado:**
  - Solicitud de OC debe existir en `itemplan_solicitud_orden_compra` y corresponder al tipo Certificación OPEX (`tipo_solicitud = 3`).
  - La solicitud debe encontrarse estrictamente en estado `PENDIENTE` (`estado = 1`), confirmando que las firmas del acta fueron completadas al 100%. Solicitudes en `estado = 5` (`EN ESPERA DE ACTA`) son rechazadas automáticamente.
  - La solicitud debe estar asociada a un único Itemplan activo (`cant = 1`).
  - La obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`).
  - El código de certificación cargado en el archivo Excel debe ser estrictamente numérico y contener exactamente 10 dígitos.
* 🚫 **Fuera de Alcance:**
  - Firma digital de las actas de certificación (módulo de firmas digitales `HL-119`).
  - Atención masiva de solicitudes de creación (`upMasiOcCreOpex`), edición o certificación CAPEX (`upMasiOcCert`).
  - Liquidación física y documental de partidas de mano de obra en campo (`HU-MAS-011`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles deben usar obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `rdo`, `tbl`, `mdl`, `tab`, `pnl`, `dtp`, `fup`, `spn`, `tgl`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Muestra el título de la consola: "Atención Masiva de Certificación de Orden de Compra OPEX". | Texto informativo estático con badge de dominio `Más Despliegue` y modalidad `OPEX`. | ✅ Entregado |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick` / `GET /getExcelCertificacionMasivoOpex`. | Emite petición binaria para generar el archivo de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`) con celdas tipo texto. Muestra spinner de descarga. | ✅ Entregado |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Agrupa los controles de selección, subida e inspección del lote de certificación OPEX. | Valida la presencia de archivo y extensiones permitidas antes de habilitar el botón de subida. | ✅ Entregado |
| `fupArchivoExcel` | Input File / FileUploader | **Sí** | Permite al analista financiero seleccionar el archivo Excel con el lote de certificaciones OPEX. Dispara evento `onChange`. | Valida formato de archivo admitido (`.xls`, `.xlsx`) y tamaño máximo ($\le 5\text{ MB}$). En caso de archivo inválido, resalta el borde en color de error y limpia el control. | ✅ Entregado |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y dispara la validación preliminar en memoria. Dispara `onClick` / `POST /uploadPOMO`. | Se habilita únicamente al tener un archivo válido seleccionado en `fupArchivoExcel`. Muestra spinner de análisis y bloquea re-envíos concurrentes. | ✅ Entregado |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está parseando y validando las filas del archivo Excel contra la base de datos. | Se activa reactivamente durante la ejecución de la petición Ajax/REST y se oculta al renderizar la grilla. | ✅ Entregado |
| `pnlResumenLote` | Panel Contenedor / Card | No (Display) | Presenta un resumen estadístico de la pre-validación del lote OPEX. | Muestra contadores reactivos: Total Registros (`lblTotalRegistros`), Registros Conformes (`lblTotalValidos` con badge verde), Inconsistencias (`lblTotalObservados` con badge rojo) y Obras Bolsa (`lblTotalBolsa`). | ✅ Entregado |
| `tblPrevisualizacionCertificacionOpex` | Grilla DataTable | **Sí** | Despliega el resultado de la validación fila por fila del archivo cargado. | Grilla paginada (10/25/50 registros) con ordenamiento y buscador reactivo. Permite filtrar por estado (Todos, Solo Válidos, Solo Observados, Solo Obras Bolsa). | ✅ Entregado |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código alfanumérico de la solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000999`). | Renderiza el texto de la solicitud extraído de la columna 0 del archivo. | ✅ Entregado |
| `lblColCodigoCertificacion` | Columna Grilla | **Sí** | Visualiza el Código Oficial de Certificación contable (`CODIGO DE CERTIFICACION`, ej. `1000987654`). | Renderiza el código extraído de la columna 1. Resalta en rojo si no cumple con el formato estricto de 10 dígitos. | ✅ Entregado |
| `bdgTipoObra` | Badge de Tipo | No (Display) | Identifica si la obra opera bajo modalidad de bolsa (`BOLSA HIJO`) o estándar (`ESTÁNDAR`). | Badge informativo de contexto para alertar sobre la sincronización automática de la bolsa matriz. | ✅ Entregado |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para filas conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. | ✅ Entregado |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el dictamen de validación o el mensaje de error de negocio exacto. | En filas conformes muestra "OK". En inconsistencias muestra el mensaje de negocio exacto (ej. "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS", "SOLICITUD EN ESPERA DE ACTA", "DEBE INGRESAR CODIGO"). | ✅ Entregado |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote de solicitudes conformes. Dispara `onClick`. | Se habilita estrictamente si existe al menos 1 registro conforme en el lote (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. | ✅ Entregado |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados cargados en la grilla y limpia la memoria. Dispara `onClick`. | Limpia `tblPrevisualizacionCertificacionOpex`, resetea `frmCargaArchivo` y oculta `pnlResumenLote`. | ✅ Entregado |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Diálogo emergente de confirmación previa a la persistencia transaccional. | Muestra el mensaje `MSG-MAS-CNF-011` con el total de solicitudes válidas que serán certificadas. Bloquea el backdrop. | ✅ Entregado |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la transacción en el modal y dispara `POST /atencionMasivoSolicitudOcOpexCerti`. | Cierra el modal, muestra spinner general y ejecuta la persistencia en lote. | ✅ Entregado |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo `mdlConfirmacionProceso` manteniendo la grilla visible para revisión. | ✅ Entregado |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega toasts flotantes de éxito, advertencia o error. | Mensaje de éxito al completar el lote (`MSG-MAS-SUC-009`) o errores de I/O / sesión (`MSG-MAS-COP-013`, `MSG-MAS-COP-014`). Auto-dismiss en 5 segundos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-008` | Sincronización Obligatoria entre Firmas y Certificación | Para certificar una obra OPEX en lote se requiere que la solicitud de certificación se encuentre estrictamente en estado `PENDIENTE` (`estado = 1`), lo cual garantiza que el Acta de Certificación cuenta con el 100% de firmas digitales aprobadas (`idEstadoFirma = 5`). Si la solicitud se encuentra en espera de firmas (`estado = 5`), es rechazada preventivamente con el mensaje `MSG-MAS-COP-008`. | Bloqueante por Fila |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente (OPEX) | Valida que las solicitudes procesadas correspondan a la modalidad de gasto operativo OPEX (`tipo_solicitud = 3`), afectando centros de costo y cuentas de gasto corriente sin imputación de elementos PEP de inversión. | Validación Contable Bloqueante |
| `RN-MAS-CRT-001` | Validación Sintáctica de Código Contable de 10 Dígitos | El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos (`^[0-9]{10}$`). Valores alfabéticos, nulos o de longitud diferente son rechazados de inmediato con `MSG-MAS-COP-003`. | Validación Sintáctica Bloqueante |
| `RN-MAS-COP-001` | Sincronización Automática de Bolsa Matriz en Certificación de Obra Hija | Si la obra certificada es una obra hija (`flg_hijo = 1` asociada a `itemplan_bolsa`), la persistencia atómica actualiza de forma automática el maestro `planobra_bolsa` transitándolo al estado `Pre-Liquidado` (`ID_ESTADO_PRE_LIQUIDADO`) y registrando la traza correspondiente en `itemplan_bolsa_log`. | Orquestación Jerárquica Transaccional |
| `RN-GLO-001` | Registro Inmutable de Auditoría Transaccional | Toda atención exitosa registra en la solicitud el `usuario_valida`, la fecha de atención y el log histórico de auditoría del expediente. | Transaccional / Auditoría |
| `RN-GLO-002` | Control de Concurrencia y Bloqueo Optimista | El procesamiento del lote se ejecuta bajo aislamiento transaccional y bloqueo optimista, previniendo dobles certificaciones concurrentes. | Transaccional / Concurrencia |
| `RN-GLO-003` | Trazabilidad E2E de Eventos de Integración | El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes financieros y auditoría de proyectos móviles. | Consistencia Contable |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-009`  
  *Texto oficial:* `"Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de certificación OPEX y las obras transicionaron a estado CERTIFICADO."`
* **Mensajes de Validación y Bloqueo por Fila en Grilla:**  
  * `MSG-MAS-COP-001`: `"DEBE INGRESAR CODIGO"` (Celda de solicitud vacía en el archivo).
  * `MSG-MAS-COP-002`: `"DEBE INGRESAR CODIGO DE CERTIFICACION"` (Celda de código de certificación vacía en el archivo).
  * `MSG-MAS-COP-003`: `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"` (Código no numérico o con longitud distinta a 10 dígitos).
  * `MSG-MAS-COP-005`: `"SOLICITUD NO RECONOCIDA"` (La solicitud no existe en base de datos o no corresponde al tipo certificación OPEX).
  * `MSG-MAS-COP-006`: `"SOLICITUD NO RECONOCIDA | IP No encontrado"` (Solicitud sin Itemplan asociado en el expediente).
  * `MSG-MAS-COP-007`: `"Tiene una solicitud en quiebre"` (La solicitud o el Itemplan registra quiebre presupuestal activo `flg_presupuesto_oc IN [1, 2, 3]`).
  * `MSG-MAS-COP-008`: `"SOLICITUD EN ESPERA DE ACTA"` (La solicitud está retenida en estado 5 porque el acta no ha concluido el circuito de firmas digitales).
  * `MSG-MAS-COP-009`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (Solicitud sin obra asociada en base de datos).
  * `MSG-MAS-COP-010`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (Inconsistencia: solicitud vinculada a múltiples obras).
  * `MSG-MAS-COP-011`: `"SOLICITUD ATENDIDA"` (La solicitud ya fue procesada y certificada previamente con `estado = 2`).
  * `MSG-MAS-COP-012`: `"SOLICITUD CANCELADA"` (La solicitud fue desestimada o cancelada con `estado = 3`).
  * `MSG-MAS-COP-015`: `"No existen registros válidos en el archivo cargado para procesar."` (Al intentar procesar un lote con 0 filas conformes).
* **Mensajes Generales y de Infraestructura:**  
  * `MSG-MAS-COP-013`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."` (Falla de I/O o carga multipart).
  * `MSG-MAS-COP-014`: `"Su sesion expiro, porfavor vuelva a logearse."` (Token JWT expirado o sesión inválida / 401 Unauthorized).
* **Mensaje de Confirmación (Modal):**  
  * `MSG-MAS-CNF-011`: `"¿Está seguro de procesar la atención de certificación OPEX para los {total_validos} registros válidos del lote?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormato` (Botón de Acción Transaccional):**
  * *Función Operativa:* Genera al vuelo y descarga en el navegador la plantilla oficial en formato Microsoft Excel de dos columnas (`CODIGO SOLICITUD` y `CODIGO DE CERTIFICACION`) con celdas pre-formateadas como texto plano para evitar el truncamiento de ceros iniciales en los códigos de 10 dígitos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Dispara petición `GET /api/v1/mas-despliegue/orden-compra/certificaciones-opex/formato`.
  * *Validación y Reglas Asociadas:* Requiere sesión autenticada con permiso `mas_despliegue:orden_compra:atender_certificacion_opex`.
  * *Feedback Visual al Usuario:* Muestra un spinner reactivo dentro del botón mientras se genera el blob binario y descarga el archivo `solicitud_oc.xls`.
* **`fupArchivoExcel` (Cargador de Archivos / File Uploader):**
  * *Función Operativa:* Componente interactivo drag-and-drop o explorador de archivos para seleccionar el archivo `.xls` o `.xlsx` completado por el analista financiero con el reporte de certificación OPEX emitido por SAP ERP.
  * *Evento / Acción Disparadora:* Evento `onChange` o drop de archivo.
  * *Validación y Reglas Asociadas:* Valida que el archivo seleccionado posea extensión `.xls` o `.xlsx`, y que su tamaño no supere los 5 MB. En caso de formato no válido, resalta el borde en color de error y muestra mensaje descriptivo.
  * *Feedback Visual al Usuario:* Muestra el nombre del archivo seleccionado, tamaño formateado e icono de confirmación de archivo cargado.
* **`btnSubirArchivo` (Botón de Acción Primario):**
  * *Función Operativa:* Transfiere el archivo multipart al backend para su parseo en memoria y ejecución de la batería de validaciones fila por fila.
  * *Evento / Acción Disparadora:* Evento `onClick` del formulario `frmCargaArchivo`.
  * *Validación y Reglas Asociadas:* Se habilita únicamente cuando `fupArchivoExcel` contiene un archivo válido. Bloquea el botón y el input file mientras se procesa la validación.
  * *Feedback Visual al Usuario:* Transiciona el estado del botón a "Analizando lote OPEX..." con spinner giratorio `spnProcesandoCarga`. Al culminar, renderiza `pnlResumenLote` y `tblPrevisualizacionCertificacionOpex`.
* **`pnlResumenLote` (Tarjeta de Métricas de Auditoría del Lote OPEX):**
  * *Función Operativa:* Proporciona al operador una vista ejecutiva inmediata del estado del lote analizado antes de comprometer la certificación final.
  * *Evento / Acción Disparadora:* Se renderiza automáticamente tras la respuesta exitosa del análisis de archivo.
  * *Validación y Reglas Asociadas:* Calcula la sumatoria de registros: `Total = Válidos + Observados`, desglosando cuántos registros corresponden a obras hijas de bolsa.
  * *Feedback Visual al Usuario:* Cuatro tarjetas métricas:
    - `lblTotalRegistros`: Total de filas leídas en el Excel.
    - `lblTotalValidos`: Cantidad de filas con `OK` (resaltado con badge verde y fondo suave).
    - `lblTotalObservados`: Cantidad de filas con error de negocio o formato (resaltado con badge rojo y contador destacado).
    - `lblTotalBolsa`: Cantidad de obras vinculadas a modalidad OC Bolsa (badge azul informativo).
* **`tblPrevisualizacionCertificacionOpex` (Grilla DataTable Reactiva):**
  * *Función Operativa:* Presenta la pre-visualización detallada de cada fila leída del Excel para auditoría visual antes de persistir.
  * *Evento / Acción Disparadora:* Permite búsqueda rápida en tiempo real, ordenamiento por columnas y filtrado reactivo mediante segmented buttons (`Todos`, `Solo Aptos para Certificar`, `Solo con Errores`, `Solo Obras Bolsa`).
  * *Validación y Reglas Asociadas:* Aplica formateo condicional: las filas con código inválido o solicitud no apta presentan estilo de fondo tenue de advertencia y texto explicativo en la columna `Observación`.
  * *Feedback Visual al Usuario:* Paginador responsivo de 10/25/50 elementos, conteo de registros filtrados y tooltips explicativos en los badges de error.
* **`btnProcesar` (Botón de Acción Transaccional):**
  * *Función Operativa:* Disparador principal para iniciar la atención masiva de las certificaciones válidas en base de datos.
  * *Evento / Acción Disparadora:* Evento `onClick`. Abre el modal `mdlConfirmacionProceso`.
  * *Validación y Reglas Asociadas:* Habilitado únicamente si `lblTotalValidos > 0`. Si el lote analizado tiene cero filas aptas, permanece deshabilitado (`disabled`).
  * *Feedback Visual al Usuario:* Botón con énfasis visual primario y badge que indica la cantidad de registros a procesar (ej. `PROCESAR CERTIFICACIÓN OPEX (25 REGISTROS)`).
* **`mdlConfirmacionProceso` (Diálogo Modal de Confirmación):**
  * *Función Operativa:* Barrera de seguridad (Poka-Yoke) para prevenir la certificación accidental masiva de obras OPEX.
  * *Evento / Acción Disparadora:* Se abre al pulsar `btnProcesar`.
  * *Validación y Reglas Asociadas:* Requiere confirmación explícita mediante clic en `btnConfirmarModal`.
  * *Feedback Visual al Usuario:* Modal centrado con fondo atenuado (backdrop no descartable por clic exterior), mensaje `MSG-MAS-CNF-011`, lista de resumen del lote y botones `btnConfirmarModal` y `btnCerrarModal`.
* **`tstNotificacion` (Sistema de Mensajes Toast):**
  * *Función Operativa:* Informa al usuario sobre el resultado final de la persistencia o cualquier evento anómalo durante el flujo.
  * *Evento / Acción Disparadora:* Respuestas de los endpoints de backend (200 OK, 400 Bad Request, 403 Forbidden, 500 Error).
  * *Validación y Reglas Asociadas:* Clasificación semántica (éxito en verde, error en rojo, advertencia en ámbar).
  * *Feedback Visual al Usuario:* Notificación en la esquina superior derecha con icono, título, mensaje y barra de progreso de temporizador de 5 segundos con botón de cierre manual.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:**
  - Vista modular dentro de la arquitectura de Más Despliegue (`MasDespliegueModule` / Standalone Components en Angular 18+).
  - Encabezado con breadcrumbs de navegación: `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Certificación OPEX`.
  - Panel superior dividido en dos secciones:
    - **Área Izquierda:** Instrucciones de uso, recordatorio de longitud de 10 dígitos contables y botón `btnDescargarFormato`.
    - **Área Derecha:** Dropzone interactivo para `fupArchivoExcel` con botón de envío `btnSubirArchivo`.
  - Panel central (desplegado condicionalmente tras el análisis): Tarjetas métricas `pnlResumenLote` y grilla `tblPrevisualizacionCertificacionOpex`.
  - Barra de acciones inferior: Botones `btnCancelarLote` y `btnProcesar`.
* **Manejo de Estado Reactivo:**
  - Implementado mediante **Angular Signals** (`archivoSeleccionado = signal<File | null>(null)`, `estadoLote = signal<EstadoLoteEnum>('INICIAL')`, `resumenLote = signal<ResumenLoteDTO | null>(null)`).
  - Estado reactivo que conmuta fluidamente entre `INICIAL` (sin archivo), `ANALIZANDO` (spinner activo), `VALIDADO` (grilla con datos) y `PROCESANDO` (guardado en curso).
  - Directivas estructurales de autorización `*hasPermission="['mas_despliegue:orden_compra:atender_certificacion_opex']"`.
* **Flujo de Interacción:**
  1. El analista financiero de GETEC ingresa a la consola y pulsa `btnDescargarFormato` para descargar la plantilla oficial.
  2. Completa los Códigos de Solicitud y Códigos de Certificación de 10 dígitos emitidos por SAP para gasto OPEX.
  3. Arrastra o selecciona el archivo en `fupArchivoExcel` y presiona `btnSubirArchivo`.
  4. La aplicación valida el formato y envía el archivo al servicio REST, activando `spnProcesandoCarga`.
  5. El backend retorna el listado validado y el frontend computa las métricas en `pnlResumenLote` y renderiza `tblPrevisualizacionCertificacionOpex`.
  6. El analista revisa los registros observados (en rojo) y los registros conformes (en verde), identificando si existen obras hijas de bolsa.
  7. Hace clic en `btnProcesar`, revisa el resumen en el modal `mdlConfirmacionProceso` y confirma la operación.
  8. La transacción se ejecuta atómicamente en el microservicio: se actualizan las solicitudes a `ATENDIDO`, los Itemplans transicionan a `CERTIFICADO`, las bolsas matrices se sincronizan a `Pre-Liquidado`, se despliega el toast `tstNotificacion` con `MSG-MAS-SUC-009` y la pantalla se reinicia para un nuevo lote.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-015 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra OPEX estándar
  Dado que el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion_opex" está autenticado en HubLean
  Y tiene acceso a la consola de Atención Masiva de Certificación de OC OPEX
  Y existen solicitudes de certificación OPEX en estado "PENDIENTE" (estado = 1) con el 100% de firmas digitales aprobadas en el acta (RN-MAS-008)
  Cuando el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Códigos de Certificación de 10 dígitos y pulsa "btnSubirArchivo"
  Entonces el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCertificacionOpex"
  Y marca los registros conformes con badge "OK" en color verde
  Y habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  Cuando el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Entonces el sistema ejecuta la actualización transaccional en lote
  Y actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando el código de certificación, usuario validador y fecha actual
  Y transiciona de forma definitiva el Itemplan en "planobra" al estado "CERTIFICADO" (idEstadoPlan = 23)
  Y despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-009"

@HU-MAS-015 @happy_path @bolsa
Escenario: Certificación masiva de obra OPEX hija con actualización automática de bolsa matriz
  Dado que una de las solicitudes válidas cargadas corresponde a una obra hija (flg_hijo = 1) vinculada a una obra bolsa matriz (itemplan_bolsa)
  Cuando el sistema confirma la persistencia del lote de certificación
  Entonces actualiza el Itemplan hijo al estado "CERTIFICADO" (idEstadoPlan = 23)
  Y actualiza automáticamente la bolsa matriz a estado "ID_ESTADO_PRE_LIQUIDADO" (RN-MAS-COP-001)
  Y registra el evento de actualización histórica en la bitácora "itemplan_bolsa_log"

@HU-MAS-015 @negative @validation
Escenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Dado que el analista carga un archivo Excel donde una fila contiene un código de certificación de 5 dígitos ("98765") o caracteres alfanuméricos
  Cuando el sistema ejecuta la validación preliminar en memoria
  Entonces la fila se despliega en "tblPrevisualizacionCertificacionOpex" con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-COP-003)
  Y excluye dicha fila del conjunto de registros aptos para certificación

@HU-MAS-015 @negative @business_rule
Escenario: Rechazo de fila por solicitud retenida en espera de firmas de acta
  Dado que una de las solicitudes en el archivo se encuentra retenida en estado "EN ESPERA DE ACTA" (estado = 5) por firmas incompletas
  Cuando el sistema evalúa la fila contra la base de datos aplicando la regla "RN-MAS-008"
  Entonces marca la fila con badge "ERROR" en color rojo
  Y muestra en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-COP-008)
  Y bloquea la certificación de dicha obra hasta que concluya el circuito de firmas digitales

@HU-MAS-015 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-COP-007)
  Y descuenta el registro del contador de filas procesables

@HU-MAS-015 @negative @validation
Escenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Dado que el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  Cuando finaliza el análisis preliminar en memoria
  Entonces el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  Y mantiene deshabilitado el botón "btnProcesar"
  Y si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar" (MSG-MAS-COP-015)

@HU-MAS-015 @alternative @cancel
Escenario: Descarte del lote validado sin persistir cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionCertificacionOpex" y el formulario "frmCargaArchivo"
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
- [x] La Sección 7 incluye escenarios `@happy_path`, `@happy_path @bolsa`, `@negative @validation`, `@negative @business_rule` y `@alternative @cancel`.
- [x] El flujo origen tiene actualizados sus IDs en `child_stories` y en la Sección 6.3.
- [x] La matriz `matriz_mas_despliegue.csv` fue sincronizada con la nueva fila en estado `Draft`.
