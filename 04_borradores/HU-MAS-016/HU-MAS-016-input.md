---
id: "HU-MAS-016"
title: "Atención Masiva en Lote de Creación de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-CRE-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-009"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-016"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "getAtencionMasivoOpex"
  permission_db_id: 328
  endpoint: "/atencionMasivoSolicitudOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-016`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-CRE-OPEX`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-016` (✅ Entregado)
* **Título de la Historia:** Atención Masiva en Lote de Creación de Orden de Compra OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Atención Masiva de Solicitud de Creación OC OPEX (`C_atencion_solicitud_oc_masivo_opex` / `getAtencionMasivoOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Atención Masiva de Creación OC OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial de creación OPEX en formato Excel (4 columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las compras imputadas a gasto operativo (OPEX/CECO) emitidas en SAP ERP, auditar en memoria la grilla previa de validaciones (verificación de longitud y formato de 10 dígitos numéricos en OC, unicidad de OC en lote y en base de datos, ausencia de quiebres presupuestales y estado pendiente), y confirmar la persistencia atómica en lote para dar por atendidas las solicitudes, fijar la posición ordinal invariable `1` (`RN-MAS-016`), transicionar los Itemplans al estado `EN OBRA` y disparar las notificaciones asíncronas a Sites Inventory cuando aplique desmontaje o baja de sitio. (✅ Entregado)
* **Valor / Beneficio (Para):** Sincronizar masiva y concurrentemente los compromisos financieros de gasto operativo emitidos en SAP ERP con HubLean, garantizar la integridad contable imputando correctamente contra centros de costo operativos (CECO) y cuentas de gasto (`RN-MAS-010`), evitar colisiones de órdenes de compra duplicadas (`RN-MAS-024`), transicionar automáticamente las obras de `PDT. OC` a **`EN OBRA`**, aprobar las PTRs de planta interna y habilitar a las Empresas Colaboradoras (EECC) para la ejecución física y liquidación de los servicios. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:atender_creacion_opex`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/atencion-masiva-creacion-oc-opex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:atender_creacion_opex`.
  - El botón transaccional `btnProcesar` se presenta condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:atender_creacion_opex']"` y se deshabilita automáticamente si no existen filas conformes (`conteoValidos == 0`) o si la transacción está en progreso (`spnProcesandoCarga`).
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Los endpoints `/api/v1/mas-despliegue/orden-compra/opex/creacion/validar` y `/api/v1/mas-despliegue/orden-compra/opex/creacion/procesar` están protegidos mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:atender_creacion_opex')")`.
  - Bloqueo transaccional de lectura con `@Transactional(isolation = Isolation.READ_COMMITTED)` para garantizar atomicidad y evitar carreras concurrentes (`RN-GLO-002`).

---

## 2. Diagrama del Proceso de Negocio

El flujo opera bajo el subproceso administrativo de gestión y atención masiva de compras OPEX en Más Despliegue:

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola OPEX"]) --> check_auth{"❓ ¿Scope atender_creacion_opex?"}
        check_auth -- "No" --> err_403["🔴 Error 403: Acceso Denegado"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola de Creación Masiva OPEX"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel de 4 columnas"]
        get_template --> fill_excel["📝 Completar datos: Solicitud, Cesta, OC (10 dígitos), Costo SAP"]
    end

    subgraph S2 ["2. Carga y Validación en Memoria"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_rows["⚙️ Parseo de celdas y validación por fila"]
        parse_rows --> check_row_rules{"❓ ¿Fila conforme a reglas?"}
        check_row_rules -- "Campos vacíos" --> mark_err_empty["❌ Error: DEBE INGRESAR CODIGO / OC / COSTO"]
        check_row_rules -- "No existe / no pendiente" --> mark_err_status["❌ Error: Solicitud Atendida/Cancelada/No reconocida"]
        check_row_rules -- "Quiebre activo" --> mark_err_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_row_rules -- "OC != 10 dígitos numéricos" --> mark_err_format["❌ Error: LA OC DEBE TENER 10 DIGITOS NUMERICOS"]
        check_row_rules -- "OC repetida en lote" --> mark_err_batch["❌ Error: ORDEN DE COMPRA REPETIDA!!"]
        check_row_rules -- "OC existe en otro Itemplan" --> mark_err_db["❌ Error: LA OC YA SE ENCUENTRA EN UN ITEMPLAN"]
        check_row_rules -- "Conforme" --> mark_ok["✅ Fila Aprobada (Badge OK Verde)"]
    end

    subgraph S3 ["3. Previsualización y Confirmación"]
        mark_err_empty --> render_grid["📊 Desplegar tblPrevisualizacionCreacionOc"]
        mark_err_status --> render_grid
        mark_err_quiebre --> render_grid
        mark_err_format --> render_grid
        mark_err_batch --> render_grid
        mark_err_db --> render_grid
        mark_ok --> render_grid
        render_grid --> update_summary["🔢 Actualizar pnlResumenLote (Válidos vs Observados)"]
        update_summary --> user_decision{"❓ ¿Existen registros válidos?"}
        user_decision -- "No (conteo = 0)" --> disable_btn["🚫 btnProcesar Deshabilitado"]
        user_decision -- "Sí" --> click_process["👆 Clic en btnProcesar"]
        click_process --> open_modal["💬 Abrir mdlConfirmacionProceso"]
        open_modal -- "Cancelar" --> close_modal["Cerrar modal"]
        open_modal -- "Confirmar" --> execute_batch["💾 Persistir Lote Atómico en Base de Datos"]
    end

    subgraph S4 ["4. Persistencia Atómica y Notificaciones"]
        execute_batch --> update_db["📝 Actualizar Solicitudes (estado = 2), Obras (EN OBRA, idEstadoPlan = 3) y PO = 1"]
        update_db --> notify_sites["🚀 Notificar eventos asíncronos a Sites Inventory (si aplica)"]
        notify_sites --> show_toast["🔔 Mostrar tstNotificacion: Operación Exitosa"]
        show_toast --> end_node(["🔴 Fin: Lote OPEX Procesado"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles Principales de la Consola
* **`lblTituloConsola`:**
  - **Tipo / Control:** Etiqueta tipográfica (`H1` / `H2`).
  - **Función Operativa:** Indica el título oficial de la pantalla: *"Atención Masiva de Creación de Orden de Compra OPEX"*, destacando el contexto operativo de gasto y centro de costos.
  - **Comportamiento:** Solo lectura; muestra un badge secundario indicando el tipo de presupuesto: `bdgTipoPresupuesto` con el valor `OPEX`.
* **`btnDescargarFormato`:**
  - **Tipo / Control:** Botón de acción con icono de descarga (`btn btn-outline-primary`).
  - **Función Operativa:** Permite descargar el archivo modelo en formato Excel (`formato_carga_sol_opex.xls`) que contiene las 4 columnas obligatorias preconfiguradas.
  - **Disparador:** Clic de usuario; invoca el endpoint `GET /api/v1/mas-despliegue/orden-compra/opex/creacion/plantilla` transmitiendo el stream binario para guardado local.
  - **Comportamiento Reactivo:** Muestra spinner interactivo durante la descarga; disponible para usuarios con el scope `mas_despliegue:orden_compra:atender_creacion_opex`.
* **`frmCargaArchivo`:**
  - **Tipo / Control:** Contenedor de formulario reactivo (`FormGroup` en Angular 18+).
  - **Función Operativa:** Agrupa el control de archivo y los botones de acción inicial para validar la subida del archivo.
* **`fupArchivoExcel`:**
  - **Tipo / Control:** Componente de selección y carga de archivo (`Input File` / Dropzone).
  - **Función Operativa:** Permite seleccionar o arrastrar el archivo Excel con las 4 columnas de solicitudes a tramitar.
  - **Validaciones en Caliente:** Solo admite extensiones `.xls` y `.xlsx`; valida un tamaño máximo de 10 MB. Si el archivo no es válido, resalta el borde en rojo y emite mensaje de validación.
* **`btnSubirArchivo`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-primary`).
  - **Función Operativa:** Envía el archivo seleccionado para ser procesado y validado en memoria por el backend.
  - **Disparador:** Clic de usuario; envía un `POST` con `multipart/form-data` al endpoint `/api/v1/mas-despliegue/orden-compra/opex/creacion/validar`.
  - **Comportamiento Reactivo:** Permanece deshabilitado si `fupArchivoExcel` está vacío; al activarse, deshabilita los demás controles y muestra `spnProcesandoCarga`.
* **`spnProcesandoCarga`:**
  - **Tipo / Control:** Indicador visual de progreso / Spinner overlay.
  - **Función Operativa:** Informa al analista que el archivo se encuentra en proceso de parsing, validación de reglas en memoria y verificación de unicidad en base de datos.
* **`pnlResumenLote`:**
  - **Tipo / Control:** Tarjeta resumen con métricas clave del lote.
  - **Función Operativa:** Presenta tres contadores automáticos al finalizar el análisis:
    1. `lblTotalFilas`: Total de registros encontrados en el archivo.
    2. `lblFilasValidas`: Cantidad de solicitudes aptas para procesar (resaltado en verde `bdg-success`).
    3. `lblFilasObservadas`: Cantidad de registros con inconsistencias o bloqueos (resaltado en rojo `bdg-danger`).
* **`tblPrevisualizacionCreacionOc`:**
  - **Tipo / Control:** Grilla de datos paginada y filtrable (`DataTable` reactivo).
  - **Función Operativa:** Muestra el detalle analizado fila por fila, permitiendo al analista auditar las inconsistencias antes de impactar la base de datos.
  - **Columnas de la Grilla:**
    - `lblColNumeroFila`: Índice secuencial de fila en el archivo (1..N).
    - `lblColCodigoSolicitud`: Código identificador de la solicitud de creación (ej. `SOC-2026-000111`).
    - `lblColCesta`: Código alfanumérico de Cesta presupuestal asignada en SAP.
    - `lblColOrdenCompra`: Número de Orden de Compra (exactamente 10 dígitos numéricos).
    - `lblColCostoSap`: Monto asignado en SAP ERP imputado contra centros de costo operativos (`12,2`).
    - `lblColObservacion`: Badge informativo:
      * Si es válida: `bdgEstadoOk` en verde (`#28a745`) con texto `"OK"`.
      * Si es inválida: `bdgEstadoError` en rojo (`#dc3545`) con fondo de fila resaltado en `#ffcece` y el mensaje de excepción específico (`MSG-MAS-OPX-001` .. `MSG-MAS-OPX-012`).
* **`btnProcesar`:**
  - **Tipo / Control:** Botón de acción transaccional (`btn btn-success`).
  - **Función Operativa:** Confirma el procesamiento masivo y persiste la atención de todos los registros válidos (`OK`) del lote analizado.
  - **Comportamiento Reactivo:** Se encuentra estrictamente **deshabilitado** mientras el conteo de registros válidos sea igual a cero (`lblFilasValidas == 0`). Al pulsarse, despliega el modal `mdlConfirmacionProceso`.
* **`btnCancelarLote`:**
  - **Tipo / Control:** Botón de acción secundario (`btn btn-outline-secondary`).
  - **Función Operativa:** Limpia la memoria de la sesión, oculta la grilla de previsualización y resetea el control `fupArchivoExcel` para permitir una nueva carga sin recargar la página.
* **`mdlConfirmacionProceso`:**
  - **Tipo / Control:** Ventana modal emergente de confirmación atómica.
  - **Función Operativa:** Solicita confirmación explícita al usuario mostrando el total de solicitudes conformes que transitarán a `ATENDIDO` y cuyos Itemplans transitarán a `EN OBRA`.
  - **Controles Internos:** `lblMensajeConfirmacion`, `btnConfirmarEjecucion` y `btnCerrarModal`.
* **`tstNotificacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast (Angular Material / SweetAlert2 To-Be).
  - **Función Operativa:** Presenta el mensaje final de la operación (éxito transaccional o detalle de fallos no recuperables).

### 3.2 Estructura del Archivo Excel de Carga (`formato_carga_sol_opex.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000111`) | Obligatorio | Debe existir en `itemplan_solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Creación (`tipo_solicitud = 1`) vinculado a un único Itemplan (`cant = 1`). |
| **Columna B** | `CESTA` | Alfanumérico | Hasta 20 caracteres | Obligatorio | Código de Cesta presupuestal asignado en SAP ERP. |
| **Columna C** | `ORDEN COMPRA` | Numérico | Exactamente 10 dígitos | Obligatorio | Número de OC emitido en SAP. Debe ser numérico, no repetirse en el lote y no existir previamente en otro Itemplan (`RN-MAS-024`). |
| **Columna D** | `COSTO SAP` | Decimal | `12,2` (ej. `9800.00`) | Obligatorio | Monto total de la OC imputado contra cuentas de gasto operativo y CECO (`RN-MAS-010`). |

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPX-001` | Celda A vacía en el archivo Excel | `tblPrevisualizacionCreacionOc` | Error Fila | "DEBE INGRESAR CODIGO" |
| `MSG-MAS-OPX-002` | Celda C vacía en el archivo Excel | `tblPrevisualizacionCreacionOc` | Error Fila | "DEBE INGRESAR LA OC" |
| `MSG-MAS-OPX-003` | Celda D vacía en el archivo Excel | `tblPrevisualizacionCreacionOc` | Error Fila | "DEBE INGRESAR EL COSTO SAP" |
| `MSG-MAS-OPX-004` | Solicitud no encontrada en base de datos o de tipo diferente a Creación | `tblPrevisualizacionCreacionOc` | Error Fila | "SOLICITUD NO RECONOCIDA" |
| `MSG-MAS-OPX-005` | Solicitud sin Itemplan asociado | `tblPrevisualizacionCreacionOc` | Error Fila | "SOLICITUD NO RECONOCIDA \| IP No encontrado" |
| `MSG-MAS-OPX-006` | Solicitud con quiebre presupuestal activo (`flg_presupuesto_oc IN [1,2,3]`) | `tblPrevisualizacionCreacionOc` | Error Fila | "Tiene una solicitud en quiebre" |
| `MSG-MAS-OPX-007` | Longitud de OC diferente de 10 dígitos | `tblPrevisualizacionCreacionOc` | Error Fila | "LA OC DEBE TENER 10 DÍGITOS" |
| `MSG-MAS-OPX-008` | Caracteres no numéricos en la Orden de Compra | `tblPrevisualizacionCreacionOc` | Error Fila | "LA OC DEBE SER NUMERICA" |
| `MSG-MAS-OPX-009` | OC duplicada en dos o más filas dentro del mismo lote de carga | `tblPrevisualizacionCreacionOc` | Error Fila | "ORDEN DE COMPRA REPETIDA!!" |
| `MSG-MAS-OPX-010` | OC ya asignada a otro Itemplan en base de datos | `tblPrevisualizacionCreacionOc` | Error Fila | "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" |
| `MSG-MAS-OPX-011` | Solicitud que ya fue atendida previamente (`estado = 2`) | `tblPrevisualizacionCreacionOc` | Error Fila | "SOLICITUD ATENDIDA" |
| `MSG-MAS-OPX-012` | Solicitud cancelada administrativamente (`estado = 3`) | `tblPrevisualizacionCreacionOc` | Error Fila | "SOLICITUD CANCELADA" |
| `MSG-MAS-OPX-013` | Error en la carga del archivo multipart al servidor | `tstNotificacion` | Error General | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| `MSG-MAS-OPX-014` | Expiración o invalidez de la sesión/token JWT | `tstNotificacion` | Seguridad | "Su sesion expiro, porfavor vuelva a logearse." |
| `MSG-MAS-SUC-001` | Procesamiento y persistencia atómica exitosa del lote | `tstNotificacion` | Éxito | "Se procesaron satisfactoriamente {conteo} solicitudes de creación de OC OPEX." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Toda carga batch de creación exige estrictamente los cuatro atributos de sincronización con SAP ERP: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`.
* **`RN-MAS-010` (Tratamiento Presupuestario de Líneas OPEX y CECO):** Las órdenes de compra OPEX imputan fondos a bolsas presupuestales de gasto operativo y centros de costo (CECO) de mantenimiento. A diferencia del flujo CAPEX, no validan tolerancias de cotización web vs SAP sino que imputan directamente el valor presupuestal operativo asignado en SAP.
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra y órdenes de compra derivadas.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Carga Masiva):** La atención exige que la OC sea estrictamente única (10 dígitos numéricos), que la solicitud esté en estado `PENDIENTE` y que la obra no registre quiebres presupuestales activos. Al atenderse, el Itemplan transita automáticamente a **`EN OBRA`** (`idEstadoPlan = 3`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los cambios de estado del Itemplan.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización asíncrona con Sites Inventory para actualizar el estado operativo de los elementos de red en desmontaje o baja de sitio al transitar la obra a `EN OBRA`.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Atención Conforme de Creación Masiva OPEX (Happy Path)
* **Dado que** el analista de GETEC cuenta con una solicitud OPEX (`SOC-2026-000111`) en estado `PENDIENTE` (`estado = 1`), de tipo creación (`tipo_solicitud = 1`), vinculada al Itemplan `26-0110100001` sin quiebres presupuestales activos,
* **Cuando** carga un archivo Excel donde dicha solicitud tiene Cesta `"CST-9001"`, OC `"4500123456"` (10 dígitos numéricos no duplicados) y Costo SAP `"15400.00"`,
* **Y** pulsa el botón `btnSubirArchivo`,
* **Entonces** el sistema valida satisfactoriamente la fila, la muestra en `tblPrevisualizacionCreacionOc` con badge `"OK"` en verde,
* **Y** al presionar `btnProcesar` y confirmar en `mdlConfirmacionProceso`, actualiza la solicitud a `ATENDIDO` (`2`), actualiza en `planobra` el estado a `EN OBRA` (`idEstadoPlan = 3`), asocia la OC, Cesta y Costo SAP, fija la posición en `1` (`RN-MAS-016`) y muestra `tstNotificacion` de éxito.

### Escenario 2: Rechazo de Fila por Orden de Compra con Longitud Distinta a 10 Dígitos
* **Dado que** una fila del archivo Excel contiene una Orden de Compra de 8 dígitos (`"45001234"`),
* **Cuando** el analista procesa el archivo mediante `btnSubirArchivo`,
* **Entonces** el sistema resalta la fila en color rojo `#ffcece` en `tblPrevisualizacionCreacionOc`,
* **Y** asigna en `lblColObservacion` el mensaje `"LA OC DEBE TENER 10 DÍGITOS"` (`MSG-MAS-OPX-007`), excluyéndola del conjunto de registros aptos para persistencia.

### Escenario 3: Rechazo de Fila por Orden de Compra con Caracteres No Numéricos
* **Dado que** una fila del archivo Excel contiene una Orden de Compra con letras (`"45001234AB"`),
* **Cuando** se parsea el archivo en memoria,
* **Entonces** el sistema marca la fila como inválida con la observación `"LA OC DEBE SER NUMERICA"` (`MSG-MAS-OPX-008`) e incrementa el contador `lblFilasObservadas`.

### Escenario 4: Rechazo por Orden de Compra Duplicada en el Mismo Lote de Carga
* **Dado que** dos filas diferentes del archivo Excel contienen el mismo número de Orden de Compra (`"4500998877"`),
* **Cuando** el backend inspecciona secuencialmente las filas en memoria,
* **Entonces** la primera fila es evaluada normalmente, y la segunda fila repetida se marca en rojo con la observación `"ORDEN DE COMPRA REPETIDA!!"` (`MSG-MAS-OPX-009`).

### Escenario 5: Rechazo por Orden de Compra ya Asignada a Otro Itemplan en Base de Datos
* **Dado que** la Orden de Compra `"4500554433"` ya se encuentra asignada a un Itemplan existente en la tabla `planobra`,
* **Cuando** el analista intenta cargar dicha OC para una nueva solicitud OPEX,
* **Entonces** la validación de unicidad en base de datos (`existeItemplanConOC`) detecta la colisión,
* **Y** la fila se resalta con el mensaje `"LA OC YA SE ENCUENTRA EN UN ITEMPLAN"` (`MSG-MAS-OPX-010`).

### Escenario 6: Rechazo de Fila por Solicitud con Quiebre Presupuestal Activo
* **Dado que** la solicitud `SOC-2026-000222` registra una bandera de quiebre presupuestal activa (`flg_presupuesto_oc = 1`),
* **Cuando** se valida el archivo en la sub-consola OPEX,
* **Entonces** el sistema bloquea la fila con la observación `"Tiene una solicitud en quiebre"` (`MSG-MAS-OPX-006`).

### Escenario 7: Rechazo de Fila por Solicitud Previamente Atendida o Cancelada
* **Dado que** una solicitud de creación ya se encuentra en estado `ATENDIDO` (`estado = 2`) o `CANCELADO` (`estado = 3`),
* **Cuando** se carga en el archivo Excel,
* **Entonces** el sistema rechaza la fila con la observación `"SOLICITUD ATENDIDA"` (`MSG-MAS-OPX-011`) o `"SOLICITUD CANCELADA"` (`MSG-MAS-OPX-012`).

### Escenario 8: Bloqueo de Persistencia al no Existir Registros Válidos en el Lote
* **Dado que** todas las filas del archivo cargado presentan alguna observación o error de validación (`lblFilasValidas == 0`),
* **Cuando** finaliza el parsing y validación del archivo,
* **Entonces** el botón `btnProcesar` permanece deshabilitado, impidiendo el envío transaccional y protegiendo la base de datos contra actualizaciones vacías o erróneas.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica independiente).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`lbl...`, `btn...`, `frm...`, `fup...`, `tbl...`, `pnl...`, `mdl...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra:atender_creacion_opex`) y claims ABAC.
- [x] Catálogo exhaustivo de mensajes de negocio (`MSG-MAS-OPX-001` .. `MSG-MAS-OPX-014`).
- [x] Trazabilidad estricta con el flujo de proceso origen (`FLUJO-MAS-ADM-OC-MAS-CRE-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
