---
id: "HU-MAS-018"
title: "Atención Masiva en Lote de Edición de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-DEV-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-012"
successor_stories:
  - "HU-MAS-015" # Atención Masiva Certificación OC OPEX (desbloqueo de certificación retenida)
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "getEdicionMasivoOpex"
  permission_db_id: 328
  endpoint: "/atencionEdicionOpexMasivo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-018`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-DEV-OPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-018` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Edición de Orden de Compra OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Actualización Masiva de Edición OC OPEX (`C_edicion_solicitud_oc_masivo_opex` / `getEdicionMasivoOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Edición OC OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de edición OPEX en formato Excel (3 columnas: `CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las adendas de gasto operativo aprobadas en SAP ERP (imputadas contra cuentas de gasto y CECO), auditar en memoria la grilla previa de validaciones (verificación de presencia de datos, existencia de la solicitud de tipo edición, ausencia de quiebres presupuestales, unicidad de Itemplan y estado pendiente), y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes, actualizar el nuevo costo operativo oficial en el maestro de obras (`planobra`), marcar la bandera `estado_oc_dev = 'ATENDIDO'`, y sincronizar automáticamente el estado de las solicitudes de certificación contable retenidas por adenda (`RN-MAS-008`), transitándolas a `PENDIENTE` (`1`) si el acta cuenta con todas sus firmas digitales o a `EN ESPERA DE ACTA` (`5`) si aún restan suscripciones. (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar masiva y concurrentemente las variaciones presupuestales de gasto operativo (OPEX) derivadas de la liquidación final de obra frente a SAP ERP, actualizar el saldo contable imputado a centros de costo en HubLean, evitar desfases en la asignación de recursos y desbloquear de forma automática y consistente el circuito de certificación contable ([HU-MAS-015](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-015/HU-MAS-015-input.md)), asegurando que las órdenes de compra operativas no se certifiquen con montos desactualizados. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_edicion_opex`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-edicion-oc-opex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:atender_edicion_opex`.
  - El botón transaccional `btnProcesar` se presenta condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_edicion_opex']"` y se deshabilita automáticamente si no existen filas conformes (`conteoValidos == 0`) o si la transacción está en progreso (`spnProcesandoCarga`).
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Los endpoints `/api/v1/mas-despliegue/orden-compra/opex/edicion/validar` y `/api/v1/mas-despliegue/orden-compra/opex/edicion/procesar` están protegidos mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_edicion_opex')")`.
  - Bloqueo transaccional de lectura con `@Transactional(isolation = Isolation.READ_COMMITTED)` para garantizar atomicidad y evitar carreras concurrentes (`RN-GLO-002`).

---

## 2. Diagrama del Proceso de Negocio

El flujo opera bajo el subproceso administrativo de gestión y atención masiva de adendas/edición de compras OPEX en Más Despliegue:

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola Edición OPEX"]) --> check_auth{"❓ ¿Scope atender_edicion_opex?"}
        check_auth -- "No" --> err_403["🔴 Error 403: Acceso Denegado"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola v_edicion_solicitud_oc_masivo_opex"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel de 3 columnas"]
        get_template --> fill_excel["📝 Completar datos: Solicitud, OC, Costo SAP"]
    end

    subgraph S2 ["2. Carga y Validación en Memoria"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_rows["⚙️ Parseo de celdas y validación por fila"]
        parse_rows --> check_row_rules{"❓ ¿Fila conforme a reglas?"}
        check_row_rules -- "Campos vacíos" --> mark_err_empty["❌ Error: DEBE INGRESAR CODIGO / OC / COSTO"]
        check_row_rules -- "No existe en BD" --> mark_err_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_row_rules -- "Quiebre activo" --> mark_err_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_row_rules -- "Sin Itemplan" --> mark_err_no_ip["❌ Error: SOLICITUD SIN ITMEPLAN ASOCIADO"]
        check_row_rules -- "Múltiples Itemplans" --> mark_err_multi_ip["❌ Error: SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"]
        check_row_rules -- "Ya atendida / cancelada" --> mark_err_status["❌ Error: SOLICITUD ATENDIDA / CANCELADA"]
        check_row_rules -- "Conforme" --> mark_ok["✅ Fila Aprobada (Badge OK Verde)"]
    end

    subgraph S3 ["3. Previsualización y Confirmación"]
        mark_err_empty --> render_grid["📊 Desplegar tblPrevisualizacionEdicionOc"]
        mark_err_not_found --> render_grid
        mark_err_quiebre --> render_grid
        mark_err_no_ip --> render_grid
        mark_err_multi_ip --> render_grid
        mark_err_status --> render_grid
        mark_ok --> render_grid
        render_grid --> update_summary["🔢 Actualizar pnlResumenLote (Válidos vs Observados)"]
        update_summary --> user_decision{"❓ ¿Existen registros válidos?"}
        user_decision -- "No (conteo = 0)" --> disable_btn["🚫 btnProcesar Deshabilitado"]
        user_decision -- "Sí" --> click_process["👆 Clic en btnProcesar"]
        click_process --> open_modal["💬 Abrir mdlConfirmacionProceso"]
        open_modal -- "Cancelar" --> close_modal["Cerrar modal"]
        open_modal -- "Confirmar" --> execute_batch["💾 Persistir Lote Atómico en Base de Datos"]
    end

    subgraph S4 ["4. Persistencia Atómica y Desbloqueo RN-MAS-008"]
        execute_batch --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, costo_sap, usuario)"]
        update_sol --> update_planobra["📝 Actualizar planobra (estado_oc_dev = ATENDIDO, costo_sap)"]
        update_planobra --> check_cert{"❓ ¿Tiene Certificación retenida (tipo = 3, estado = 4)?"}
        check_cert -- "Sí" --> eval_firmas{"❓ ¿Firmas completas (idEstadoFirma = 5)?"}
        eval_firmas -- "Sí" --> cert_to_pndte["🔄 Transitar Certificación a PENDIENTE (estado = 1)"]
        eval_firmas -- "No" --> cert_to_espera["🔄 Transitar Certificación a EN ESPERA DE ACTA (estado = 5)"]
        check_cert -- "No" --> show_toast["🔔 Mostrar tstNotificacion: Operación Exitosa"]
        cert_to_pndte --> show_toast
        cert_to_espera --> show_toast
        show_toast --> end_node(["🔴 Fin: Lote de Edición OPEX Procesado"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles Principales de la Consola
* **`lblTituloConsola`:**
  - **Tipo / Control:** Etiqueta tipográfica (`H1` / `H2`).
  - **Función Operativa:** Indica el título oficial de la pantalla: *"Atención Masiva de Edición de Orden de Compra OPEX"*, destacando el contexto de adendas presupuestales de gasto operativo.
  - **Comportamiento:** Solo lectura; muestra un badge secundario con el tipo de presupuesto: `bdgTipoPresupuesto` con el valor `OPEX`.
* **`btnDescargarFormato`:**
  - **Tipo / Control:** Botón de acción con icono de descarga (`btn btn-outline-primary`).
  - **Función Operativa:** Permite descargar el archivo modelo en formato Excel (`formato_carga_sol_opex_dev.xls` / `solicitud_oc.xls`) que contiene las 3 columnas obligatorias preconfiguradas.
  - **Disparador:** Clic de usuario; invoca el endpoint `GET /api/v1/mas-despliegue/orden-compra/opex/edicion/plantilla` transmitiendo el stream binario para guardado local.
  - **Comportamiento Reactivo:** Muestra indicador de progreso durante la descarga; disponible para usuarios con el scope `mas_despliegue:orden_compra:atender_edicion_opex`.
* **`frmCargaArchivo`:**
  - **Tipo / Control:** Contenedor de formulario reactivo (`FormGroup` en Angular 18+).
  - **Función Operativa:** Agrupa el selector de archivo y los botones de control para la validación previa.
* **`fupArchivoExcel`:**
  - **Tipo / Control:** Componente de selección y carga de archivo (`Input File` / Dropzone).
  - **Función Operativa:** Permite seleccionar o arrastrar el archivo Excel con las adendas de solicitudes de edición OPEX emitidas en SAP ERP.
  - **Validaciones en Caliente:** Solo admite extensiones `.xls` y `.xlsx`; valida un tamaño máximo de 10 MB. Si el archivo no cumple el formato, resalta el borde en rojo y emite alerta descriptiva.
* **`btnSubirArchivo`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-primary`).
  - **Función Operativa:** Envía el archivo seleccionado para ser procesado y validado en memoria por el backend.
  - **Disparador:** Clic de usuario; envía un `POST` con `multipart/form-data` al endpoint `/api/v1/mas-despliegue/orden-compra/opex/edicion/validar`.
  - **Comportamiento Reactivo:** Permanece deshabilitado si `fupArchivoExcel` está vacío; al activarse, deshabilita los demás controles y muestra `spnProcesandoCarga`.
* **`spnProcesandoCarga`:**
  - **Tipo / Control:** Indicador visual de progreso / Spinner overlay.
  - **Función Operativa:** Informa al analista que el archivo se encuentra en proceso de parsing, validación de reglas en memoria e inspección de certificaciones vinculadas.
* **`pnlResumenLote`:**
  - **Tipo / Control:** Tarjeta resumen con métricas clave del lote.
  - **Función Operativa:** Presenta tres contadores automáticos al finalizar el análisis:
    1. `lblTotalFilas`: Total de registros encontrados en el archivo.
    2. `lblFilasValidas`: Cantidad de solicitudes aptas para procesar (resaltado en verde `bdg-success`).
    3. `lblFilasObservadas`: Cantidad de registros con inconsistencias o bloqueos (resaltado en rojo `bdg-danger`).
* **`tblPrevisualizacionEdicionOc`:**
  - **Tipo / Control:** Grilla de datos paginada y filtrable (`DataTable` reactivo).
  - **Función Operativa:** Muestra el detalle analizado fila por fila, permitiendo al analista auditar las inconsistencias antes de impactar la base de datos.
  - **Columnas de la Grilla:**
    - `lblColNumeroFila`: Índice secuencial de fila en el archivo (1..N).
    - `lblColCodigoSolicitud`: Código identificador de la solicitud de edición (ej. `SOC-2026-000444`).
    - `lblColOrdenCompra`: Número de Orden de Compra asociada al Itemplan.
    - `lblColCostoSap`: Monto contractual actualizado reportado por SAP ERP imputado al CECO operativo (`12,2`).
    - `lblColObservacion`: Badge informativo:
      * Si es válida: `bdgEstadoOk` en verde (`#28a745`) con texto `"OK"`.
      * Si es inválida: `bdgEstadoError` en rojo (`#dc3545`) con fondo de fila resaltado en `#ffcece` y el mensaje de excepción específico (`MSG-MAS-OPX-DEV-001` .. `MSG-MAS-OPX-DEV-010`).
* **`btnProcesar`:**
  - **Tipo / Control:** Botón de acción transaccional (`btn btn-success`).
  - **Función Operativa:** Confirma el procesamiento masivo y persiste la atención de todos los registros válidos (`OK`) del lote analizado.
  - **Comportamiento Reactivo:** Se encuentra estrictamente **deshabilitado** mientras el conteo de registros válidos sea igual a cero (`lblFilasValidas == 0`). Al pulsarse, despliega el modal `mdlConfirmacionProceso`.
* **`btnCancelarLote`:**
  - **Tipo / Control:** Botón de acción secundario (`btn btn-outline-secondary`).
  - **Función Operativa:** Limpia la memoria de la sesión, oculta la grilla de previsualización y resetea el control `fupArchivoExcel` para permitir una nueva carga sin recargar la página.
* **`mdlConfirmacionProceso`:**
  - **Tipo / Control:** Ventana modal emergente de confirmación atómica.
  - **Función Operativa:** Solicita confirmación explícita al usuario mostrando el total de solicitudes de edición OPEX conformes que transitarán a `ATENDIDO` y el número de certificaciones que serán sincronizadas automáticamente (`RN-MAS-008`).
  - **Controles Internos:** `lblMensajeConfirmacion`, `btnConfirmarEjecucion` y `btnCerrarModal`.
* **`tstNotificacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast (Angular Material / SweetAlert2 To-Be).
  - **Función Operativa:** Presenta el mensaje final de la operación (éxito transaccional o detalle de fallos no recuperables).

### 3.2 Estructura del Archivo Excel de Carga (`formato_carga_sol_opex_dev.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000444`) | Obligatorio | Debe existir en `itemplan_solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Edición (`tipo_solicitud = 2`) vinculada a un único Itemplan (`cant = 1`). |
| **Columna B** | `ORDEN COMPRA` | Numérico / String | 10 a 12 dígitos | Obligatorio | Número de OC registrado previamente en la obra y emitido en la creación original. |
| **Columna C** | `COSTO SAP` | Decimal | `12,2` (ej. `14250.00`) | Obligatorio | Nuevo monto contractual de la orden de compra conciliado en SAP ERP imputado contra centros de costo operativos (CECO) (`RN-MAS-006`). |

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPX-DEV-001` | Celda A vacía en el archivo Excel | `tblPrevisualizacionEdicionOc` | Error Fila | "DEBE INGRESAR CODIGO" |
| `MSG-MAS-OPX-DEV-002` | Celda B vacía en el archivo Excel | `tblPrevisualizacionEdicionOc` | Error Fila | "DEBE INGRESAR LA OC" |
| `MSG-MAS-OPX-DEV-003` | Celda C vacía en el archivo Excel | `tblPrevisualizacionEdicionOc` | Error Fila | "DEBE INGRESAR EL COSTO SAP" |
| `MSG-MAS-OPX-DEV-004` | Solicitud no encontrada en base de datos o de tipo diferente a Edición | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD NO RECONOCIDA" |
| `MSG-MAS-OPX-DEV-005` | Solicitud sin Itemplan vinculado | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD NO RECONOCIDA \| IP No encontrado" |
| `MSG-MAS-OPX-DEV-006` | Solicitud con quiebre presupuestal activo (`flg_presupuesto_oc IN [1,2,3]`) | `tblPrevisualizacionEdicionOc` | Error Fila | "Tiene una solicitud en quiebre" |
| `MSG-MAS-OPX-DEV-007` | Solicitud que no registra ningún Itemplan asociado (`cant == 0`) | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| `MSG-MAS-OPX-DEV-008` | Solicitud vinculada a más de un Itemplan en base de datos (`cant > 1`) | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| `MSG-MAS-OPX-DEV-009` | Solicitud que ya fue atendida previamente (`estado = 2`) | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD ATENDIDA" |
| `MSG-MAS-OPX-DEV-010` | Solicitud cancelada administrativamente (`estado = 3`) | `tblPrevisualizacionEdicionOc` | Error Fila | "SOLICITUD CANCELADA" |
| `MSG-MAS-OPX-DEV-011` | Error en la carga del archivo multipart al servidor | `tstNotificacion` | Error General | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| `MSG-MAS-OPX-DEV-012` | Expiración o invalidez de la sesión/token JWT | `tstNotificacion` | Seguridad | "Su sesion expiro, porfavor vuelva a logearse." |
| `MSG-MAS-SUC-005` | Procesamiento y persistencia atómica exitosa del lote | `tstNotificacion` | Éxito | "Se procesaron satisfactoriamente {conteo} solicitudes de edición de OC OPEX." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Toda variación económica que incremente o reduzca el monto de la orden de compra operativa original (generada tras liquidación en `HU-MAS-012` cuando `Monto Liquidado != Monto Creación OC`) requiere una solicitud de edición atendida por GETEC antes de consolidar el costo definitivo en el maestro de obra.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Cuando una obra cuenta con una solicitud de certificación contable retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención formal de la edición desencadena automáticamente la sincronización de la certificación:
  - Si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`): La certificación transita a `PENDIENTE` (`1`), habilitándola para que GETEC asigne el código contable en [HU-MAS-015](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-015/HU-MAS-015-input.md).
  - Si aún faltan firmas digitales por suscribir (`idEstadoFirma != 5`): La certificación transita a `EN ESPERA DE ACTA` (`5`), permitiendo que el circuito de firmas continúe sin bloqueos.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador (`idUsuario`), timestamp y trazabilidad de los costos actualizados en la solicitud y en la obra.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización de costos conciliados disponible para tableros de control y liquidación presupuestaria OPEX.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Atención Conforme de Edición OPEX con Desbloqueo de Certificación Completa (Happy Path)
* **Dado que** el analista de GETEC cuenta con una solicitud de edición OPEX (`SOC-2026-000444`) en estado `PENDIENTE` (`estado = 1`), de tipo edición (`tipo_solicitud = 2`), vinculada a un único Itemplan `26-0110100060` sin quiebres presupuestales,
* **Y que** dicho Itemplan registra una solicitud de certificación contable retenida en estado `EN ESPERA DE EDICION` (`estado = 4`) con acta de certificación suscrita al 100% (`idEstadoFirma = 5`),
* **Cuando** el analista carga un archivo Excel con la solicitud, OC `"4500987654"` y Costo SAP `"14250.00"`,
* **Y** presiona `btnSubirArchivo`,
* **Entonces** el sistema valida la fila y la muestra en `tblPrevisualizacionEdicionOc` con badge `"OK"` en verde,
* **Y** al confirmar en `mdlConfirmacionProceso`, actualiza la solicitud de edición a `ATENDIDO` (`2`), actualiza en `planobra` el nuevo `costo_sap` y la bandera `estado_oc_dev = 'ATENDIDO'`,
* **Y** transita automáticamente la solicitud de certificación vinculada al estado `PENDIENTE` (`1`) (`RN-MAS-008`), emitiendo notificación `tstNotificacion` de éxito.

### Escenario 2: Atención de Edición OPEX con Certificación Vinculada en Espera de Firmas Digitales
* **Dado que** una solicitud de edición OPEX en estado `PENDIENTE` se encuentra vinculada a un Itemplan cuya solicitud de certificación contable está en estado `4` (`EN ESPERA DE EDICION`),
* **Pero** el acta aún carece de alguna de las firmas jerárquicas requeridas (`idEstadoFirma != 5`),
* **Cuando** el analista procesa y confirma la edición masiva mediante `btnProcesar`,
* **Entonces** el sistema actualiza la solicitud de edición a `ATENDIDO` (`2`), actualiza el costo en `planobra`,
* **Y** transita la solicitud de certificación al estado `EN ESPERA DE ACTA` (`estado = 5`) en lugar de `PENDIENTE`, a la espera de que los firmantes completen la suscripción digital.

### Escenario 3: Rechazo de Fila por Solicitud con Quiebre Presupuestal Activo
* **Dado que** una solicitud de edición en el archivo registra bandera de quiebre activo (`flg_presupuesto_oc = 2`),
* **Cuando** el analista valida el archivo mediante `btnSubirArchivo`,
* **Entonces** la fila se resalta en color rojo `#ffcece` en `tblPrevisualizacionEdicionOc` con la observación `"Tiene una solicitud en quiebre"` (`MSG-MAS-OPX-DEV-006`) y es excluida del lote a procesar.

### Escenario 4: Rechazo de Fila por Solicitud no Reconocida en Base de Datos
* **Dado que** una fila contiene un código de solicitud que no existe en el sistema (`"SOC-9999-000000"`),
* **Cuando** se parsea el archivo en memoria,
* **Entonces** la fila se marca con la observación `"SOLICITUD NO RECONOCIDA"` (`MSG-MAS-OPX-DEV-004`) e incrementa el contador `lblFilasObservadas`.

### Escenario 5: Rechazo de Fila por Solicitud Previamente Atendida o Cancelada
* **Dado que** una solicitud de edición en el archivo ya cuenta con estado `ATENDIDO` (`2`) o `CANCELADO` (`3`),
* **Cuando** se valida la consistencia del lote,
* **Entonces** el sistema resalta la fila con el mensaje `"SOLICITUD ATENDIDA"` (`MSG-MAS-OPX-DEV-009`) o `"SOLICITUD CANCELADA"` (`MSG-MAS-OPX-DEV-010`), protegiendo la inmutabilidad de la auditoría.

### Escenario 6: Rechazo por Inconsistencia de Vinculación a Itemplans (Huérfana o Múltiple)
* **Dado que** una solicitud de edición no registra ningún Itemplan asociado (`cant == 0`) o registra múltiples Itemplans vinculados (`cant > 1`),
* **Cuando** se ejecuta la validación del lote,
* **Entonces** el sistema marca la fila con `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (`MSG-MAS-OPX-DEV-007`) o `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (`MSG-MAS-OPX-DEV-008`).

### Escenario 7: Bloqueo de Persistencia al no Existir Registros Válidos en el Lote
* **Dado que** todas las filas del archivo Excel presentan observaciones o errores (`lblFilasValidas == 0`),
* **Cuando** finaliza el análisis preliminar en memoria,
* **Entonces** el botón `btnProcesar` permanece deshabilitado, impidiendo el disparo de la transacción atómica.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica independiente).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`lbl...`, `btn...`, `frm...`, `fup...`, `tbl...`, `pnl...`, `mdl...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra:atender_edicion_opex`) y claims ABAC.
- [x] Desacoplamiento y sincronización automática del circuito de certificación contable (`RN-MAS-008`).
- [x] Catálogo exhaustivo de mensajes de negocio (`MSG-MAS-OPX-DEV-001` .. `MSG-MAS-OPX-DEV-012` y `MSG-MAS-SUC-005`).
- [x] Trazabilidad estricta con el flujo de proceso origen (`FLUJO-MAS-ADM-OC-MAS-DEV-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
