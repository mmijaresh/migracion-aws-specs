---
id: "HU-MAS-019"
title: "Transición Masiva en Lote de Solicitudes de Certificación a Pendiente CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-MAS-TOPENCERT"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-012"
successor_stories:
  - "HU-MAS-014" # Atención Masiva Certificación OC CAPEX (habilitación de solicitudes en cola)
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
legacy_reference:
  route: "upMasiOcToPenCert"
  permission_db_id: 301
  endpoint: "/saPoMoOCMasToPenCert"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-019`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-MAS-TOPENCERT`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-019` (✅ Entregado)
* **Título de la Historia:** Transición Masiva en Lote de Solicitudes de Certificación a Pendiente CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Sub-consola de Regularización Masiva de Actas a Pendiente (`C_registro_oc_solicitud_masivo_cert_to_pndte` / `upMasiOcToPenCert`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Regularización de Actas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista de Gestión Económica / Finanzas (`ROLE_GETEC` / `planestrategia_controlador`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla oficial en formato Excel (1 columna: `CODIGO SOLICITUD`), cargar el archivo con las solicitudes de Certificación de Orden de Compra CAPEX retenidas en estado `EN ESPERA DE ACTA` (`estado = 5`), auditar en memoria la grilla previa de validaciones (verificación de existencia en base de datos, unicidad de Itemplan asociado y estado inicial estricto en `5`), y confirmar la persistencia atómica en lote para transicionar dichas solicitudes al estado **`PENDIENTE`** (`estado = 1`), registrando la auditoría del usuario y fecha de desbloqueo. (✅ Entregado)
* **Valor / Beneficio (Para):** Desbloquear administrativamente y en bloque las solicitudes de certificación cuyas actas digitales han completado su circuito de suscripción o han recibido exención formal de firmas (`RN-MAS-008`), permitiendo que queden inmediatamente disponibles en la cola de trabajo de [HU-MAS-014](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-014/HU-MAS-014-input.md) para recibir el Código de Certificación contable de SAP ERP, evitando cuellos de botella operativos y garantizando la trazabilidad inmutable de la regularización. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
  - `ROLE_ADMIN_DESPLIEGUE` (Administrador de Más Despliegue con perfil de control)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra:transitar_actas_capex`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - La ruta `/mas-despliegue/administrativo/transicion-actas-oc-capex` está protegida por `canActivate: [PermissionGuard]` verificando el scope `mas_despliegue:orden_compra:transitar_actas_capex`.
  - El botón transaccional `btnProcesar` se presenta condicionado por la directiva estructural `*hasPermission="['mas_despliegue:orden_compra:transitar_actas_capex']"` y se deshabilita automáticamente si no existen filas conformes (`conteoValidos == 0`) o si la transacción está en progreso (`spnProcesandoCarga`).
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Los endpoints `/api/v1/mas-despliegue/orden-compra/capex/transicion-actas/validar` y `/api/v1/mas-despliegue/orden-compra/capex/transicion-actas/procesar` están protegidos mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra:transitar_actas_capex')")`.
  - Bloqueo transaccional de lectura con `@Transactional(isolation = Isolation.READ_COMMITTED)` para garantizar atomicidad y evitar colisiones concurrentes (`RN-GLO-002`).

---

## 2. Diagrama del Proceso de Negocio

El flujo opera bajo el subproceso administrativo de desbloqueo y regularización masiva de actas de certificación CAPEX en Más Despliegue:

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola Transición Actas"]) --> check_auth{"❓ ¿Scope transitar_actas_capex?"}
        check_auth -- "No" --> err_403["🔴 Error 403: Acceso Denegado"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola v_registro_oc_solicitud_masivo_cert_to_pndte"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel de 1 columna"]
        get_template --> fill_excel["📝 Completar códigos de solicitud a regularizar"]
    end

    subgraph S2 ["2. Carga y Validación en Memoria"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_rows["⚙️ Parseo de celdas y validación por fila"]
        parse_rows --> check_row_rules{"❓ ¿Fila conforme a reglas?"}
        check_row_rules -- "No existe en BD" --> mark_err_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_row_rules -- "estado = 1 (Ya Pendiente)" --> mark_err_pndte["❌ Error: SOLICITUD PENDIENTE"]
        check_row_rules -- "estado = 2 (Ya Atendida)" --> mark_err_atendida["❌ Error: SOLICITUD ATENDIDA"]
        check_row_rules -- "estado = 3 (Cancelada)" --> mark_err_cancel["❌ Error: SOLICITUD CANCELADA"]
        check_row_rules -- "estado = 4 (Pdt Edición)" --> mark_err_edi["❌ Error: SOLICITUD SE ENCUENTRA PDT DE EDICION"]
        check_row_rules -- "cant != 1 (Sin/Multi IP)" --> mark_err_cant["❌ Error: Solicitud sin o con más de 1 Itemplan"]
        check_row_rules -- "estado = 5 y cant = 1" --> mark_ok["✅ Fila Aprobada (Badge OK Verde)"]
    end

    subgraph S3 ["3. Previsualización y Confirmación"]
        mark_err_not_found --> render_grid["📊 Desplegar tblPrevisualizacionTransicion"]
        mark_err_pndte --> render_grid
        mark_err_atendida --> render_grid
        mark_err_cancel --> render_grid
        mark_err_edi --> render_grid
        mark_err_cant --> render_grid
        mark_ok --> render_grid
        render_grid --> update_summary["🔢 Actualizar pnlResumenLote (Válidos vs Observados)"]
        update_summary --> user_decision{"❓ ¿Existen registros válidos?"}
        user_decision -- "No (conteo = 0)" --> disable_btn["🚫 btnProcesar Deshabilitado"]
        user_decision -- "Sí" --> click_process["👆 Clic en btnProcesar"]
        click_process --> open_modal["💬 Abrir mdlConfirmacionProceso"]
        open_modal -- "Cancelar" --> close_modal["Cerrar modal"]
        open_modal -- "Confirmar" --> execute_batch["💾 Persistir Lote Atómico en Base de Datos"]
    end

    subgraph S4 ["4. Persistencia Atómica y Habilitación Downstream"]
        execute_batch --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 1, usuario_to_pndte, fecha_to_pndte)"]
        update_sol --> show_toast["🔔 Mostrar tstNotificacion: Operación Exitosa"]
        show_toast --> enable_cert["🚀 Solicitudes Habilitadas para Certificación Masiva (HU-MAS-014)"]
        enable_cert --> end_node(["🔴 Fin: Solicitudes en Estado PENDIENTE"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles Principales de la Consola
* **`lblTituloConsola`:**
  - **Tipo / Control:** Etiqueta tipográfica (`H1` / `H2`).
  - **Función Operativa:** Indica el título oficial de la pantalla: *"Transición Masiva de Solicitudes de Certificación a Pendiente CAPEX"*, destacando el contexto de regularización de actas.
  - **Comportamiento:** Solo lectura; muestra un badge secundario con el tipo de presupuesto: `bdgTipoPresupuesto` con el valor `CAPEX`.
* **`btnDescargarFormato`:**
  - **Tipo / Control:** Botón de acción con icono de descarga (`btn btn-outline-primary`).
  - **Función Operativa:** Permite descargar el archivo modelo en formato Excel (`solicitud_oc.xls`) que contiene la columna obligatoria preconfigurada (`CODIGO SOLICITUD`).
  - **Disparador:** Clic de usuario; invoca el endpoint `GET /api/v1/mas-despliegue/orden-compra/capex/transicion-actas/plantilla` transmitiendo el stream binario para guardado local.
  - **Comportamiento Reactivo:** Muestra indicador de progreso durante la descarga; disponible para usuarios con el scope `mas_despliegue:orden_compra:transitar_actas_capex`.
* **`frmCargaArchivo`:**
  - **Tipo / Control:** Contenedor de formulario reactivo (`FormGroup` en Angular 18+).
  - **Función Operativa:** Agrupa el selector de archivo y los botones de control para la validación previa.
* **`fupArchivoExcel`:**
  - **Tipo / Control:** Componente de selección y carga de archivo (`Input File` / Dropzone).
  - **Función Operativa:** Permite seleccionar o arrastrar el archivo Excel con los códigos de solicitud a regularizar.
  - **Validaciones en Caliente:** Solo admite extensiones `.xls` y `.xlsx`; valida un tamaño máximo de 10 MB. Si el archivo no cumple el formato, resalta el borde en rojo y emite alerta descriptiva.
* **`btnSubirArchivo`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-primary`).
  - **Función Operativa:** Envía el archivo seleccionado para ser procesado y validado en memoria por el backend.
  - **Disparador:** Clic de usuario; envía un `POST` con `multipart/form-data` al endpoint `/api/v1/mas-despliegue/orden-compra/capex/transicion-actas/validar`.
  - **Comportamiento Reactivo:** Permanece deshabilitado si `fupArchivoExcel` está vacío; al activarse, deshabilita los demás controles y muestra `spnProcesandoCarga`.
* **`spnProcesandoCarga`:**
  - **Tipo / Control:** Indicador visual de progreso / Spinner overlay.
  - **Función Operativa:** Informa al analista que el archivo se encuentra en proceso de parsing y verificación de estado en base de datos.
* **`pnlResumenLote`:**
  - **Tipo / Control:** Tarjeta resumen con métricas clave del lote.
  - **Función Operativa:** Presenta tres contadores automáticos al finalizar el análisis:
    1. `lblTotalFilas`: Total de registros encontrados en el archivo.
    2. `lblFilasValidas`: Cantidad de solicitudes aptas para transicionar (resaltado en verde `bdg-success`).
    3. `lblFilasObservadas`: Cantidad de registros con inconsistencias o bloqueos (resaltado en rojo `bdg-danger`).
* **`tblPrevisualizacionTransicion`:**
  - **Tipo / Control:** Grilla de datos paginada y filtrable (`DataTable` reactivo).
  - **Función Operativa:** Muestra el detalle analizado fila por fila, permitiendo al analista auditar las inconsistencias antes de impactar la base de datos.
  - **Columnas de la Grilla:**
    - `lblColNumeroFila`: Índice secuencial de fila en el archivo (1..N).
    - `lblColCodigoSolicitud`: Código identificador de la solicitud de certificación (ej. `SOC-2026-000333`).
    - `lblColObservacion`: Badge informativo:
      * Si es válida: `bdgEstadoOk` en verde (`#28a745`) con texto `"OK"`.
      * Si es inválida: `bdgEstadoError` en rojo (`#dc3545`) con fondo de fila resaltado en `#ffcece` y el mensaje de excepción específico (`MSG-MAS-TPC-001` .. `MSG-MAS-TPC-007`).
* **`btnProcesar`:**
  - **Tipo / Control:** Botón de acción transaccional (`btn btn-success`).
  - **Función Operativa:** Confirma el procesamiento masivo y persiste la transición de todos los registros válidos (`OK`) al estado `PENDIENTE` (`1`).
  - **Comportamiento Reactivo:** Se encuentra estrictamente **deshabilitado** mientras el conteo de registros válidos sea igual a cero (`lblFilasValidas == 0`). Al pulsarse, despliega el modal `mdlConfirmacionProceso`.
* **`btnCancelarLote`:**
  - **Tipo / Control:** Botón de acción secundario (`btn btn-outline-secondary`).
  - **Función Operativa:** Limpia la memoria de la sesión, oculta la grilla de previsualización y resetea el control `fupArchivoExcel` para permitir una nueva carga sin recargar la página.
* **`mdlConfirmacionProceso`:**
  - **Tipo / Control:** Ventana modal emergente de confirmación atómica.
  - **Función Operativa:** Solicita confirmación explícita al usuario mostrando el total de solicitudes conformes que transitarán de `EN ESPERA DE ACTA` (`5`) a `PENDIENTE` (`1`).
  - **Controles Internos:** `lblMensajeConfirmacion`, `btnConfirmarEjecucion` y `btnCerrarModal`.
* **`tstNotificacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast (Angular Material / SweetAlert2 To-Be).
  - **Función Operativa:** Presenta el mensaje final de la operación (éxito transaccional o detalle de fallos no recuperables).

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000333`) | Obligatorio | Debe existir en `solicitud_orden_compra` en estado `EN ESPERA DE ACTA` (`5`) de tipo Certificación (`tipo_solicitud = 3`) vinculada a un único Itemplan (`cant = 1`). |

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-TPC-001` | Solicitud no encontrada en base de datos | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD NO RECONOCIDA" |
| `MSG-MAS-TPC-002` | Solicitud que ya se encuentra en estado `PENDIENTE` (`estado = 1`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD PENDIENTE" |
| `MSG-MAS-TPC-003` | Solicitud que ya fue atendida previamente (`estado = 2`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD ATENDIDA" |
| `MSG-MAS-TPC-004` | Solicitud cancelada administrativamente (`estado = 3`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD CANCELADA" |
| `MSG-MAS-TPC-005` | Solicitud en espera de adenda de edición de OC (`estado = 4`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD SE ENCUENTRA PDT DE EDICION" |
| `MSG-MAS-TPC-006` | Solicitud que no registra ningún Itemplan asociado (`cant == 0`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| `MSG-MAS-TPC-007` | Solicitud vinculada a más de un Itemplan en base de datos (`cant > 1`) | `tblPrevisualizacionTransicion` | Error Fila | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| `MSG-MAS-TPC-008` | Error en la carga del archivo multipart al servidor | `tstNotificacion` | Error General | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| `MSG-MAS-TPC-009` | Expiración o invalidez de la sesión/token JWT | `tstNotificacion` | Seguridad | "Su sesion expiro, porfavor vuelva a logearse." |
| `MSG-MAS-SUC-006` | Transición atómica exitosa del lote | `tstNotificacion` | Éxito | "Se transicionaron satisfactoriamente {conteo} solicitudes de certificación al estado PENDIENTE." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización de Actas y Certificación):** Toda solicitud de certificación de OC en espera de acta (`estado = 5`) requiere la confirmación formal de firmas digitales o subsanación administrativa para transitar al estado `PENDIENTE` (`estado = 1`), condición indispensable para que GETEC pueda imputar el código contable de certificación en [HU-MAS-014](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-014/HU-MAS-014-input.md).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda transición masiva registra el usuario que promovió la solicitud (`usuario_to_pndte`) y la fecha exacta del movimiento (`fecha_to_pndte`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles transiciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las solicitudes transitadas quedan disponibles en tiempo real en los filtros de estado `PENDIENTE` de la consola de certificación CAPEX.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Transición Conforme de Solicitud en Espera de Acta a Pendiente (Happy Path)
* **Dado que** el analista de GETEC cuenta con una solicitud de certificación CAPEX (`SOC-2026-000333`) en estado `EN ESPERA DE ACTA` (`estado = 5`), vinculada a un único Itemplan `26-0110100070`,
* **Cuando** carga un archivo Excel con dicho código de solicitud y pulsa `btnSubirArchivo`,
* **Entonces** el sistema valida la fila y la muestra en `tblPrevisualizacionTransicion` con badge `"OK"` en verde,
* **Y** al confirmar en `mdlConfirmacionProceso`, actualiza la solicitud al estado `PENDIENTE` (`estado = 1`),
* **Y** registra en la solicitud los campos `usuario_to_pndte` y `fecha_to_pndte` con la marca temporal actual,
* **Y** emite la notificación `tstNotificacion` confirmando que la solicitud se encuentra disponible para su certificación en HU-MAS-014.

### Escenario 2: Rechazo por Solicitud que ya se Encuentra en Estado Pendiente
* **Dado que** una solicitud de certificación ya se encuentra en estado `PENDIENTE` (`estado = 1`),
* **Cuando** el analista la incluye en el archivo de carga para regularización de actas,
* **Entonces** el sistema resalta la fila en color rojo `#ffcece` en `tblPrevisualizacionTransicion` con la observación `"SOLICITUD PENDIENTE"` (`MSG-MAS-TPC-002`) y la excluye de la transición.

### Escenario 3: Rechazo por Solicitud en Espera de Edición de OC
* **Dado que** una solicitud de certificación se encuentra retenida por adenda económica en trámite (`estado = 4`),
* **Cuando** se valida la fila en esta consola,
* **Entonces** el sistema rechaza la fila con la observación `"SOLICITUD SE ENCUENTRA PDT DE EDICION"` (`MSG-MAS-TPC-005`), impidiendo el bypass del circuito de adendas.

### Escenario 4: Rechazo por Solicitud Previamente Atendida o Cancelada
* **Dado que** una solicitud de certificación en el archivo ya cuenta con estado `ATENDIDO` (`estado = 2`) o `CANCELADO` (`estado = 3`),
* **Cuando** se procesa el análisis en memoria,
* **Entonces** el sistema resalta la fila con el mensaje `"SOLICITUD ATENDIDA"` (`MSG-MAS-TPC-003`) o `"SOLICITUD CANCELADA"` (`MSG-MAS-TPC-004`).

### Escenario 5: Rechazo por Solicitud no Reconocida en Base de Datos
* **Dado que** una fila contiene un código de solicitud que no existe en el sistema (`"SOC-9999-000999"`),
* **Cuando** se parsea el archivo en memoria,
* **Entonces** la fila se marca con la observación `"SOLICITUD NO RECONOCIDA"` (`MSG-MAS-TPC-001`) e incrementa el contador `lblFilasObservadas`.

### Escenario 6: Rechazo por Inconsistencia de Vinculación a Itemplans (Huérfana o Múltiple)
* **Dado que** una solicitud de certificación no registra ningún Itemplan asociado (`cant == 0`) o registra múltiples Itemplans vinculados (`cant > 1`),
* **Cuando** se ejecuta la validación del lote,
* **Entonces** el sistema marca la fila con `"SOLICITUD SIN ITMEPLAN ASOCIADO"` (`MSG-MAS-TPC-006`) o `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"` (`MSG-MAS-TPC-007`).

### Escenario 7: Bloqueo de Persistencia al no Existir Registros Válidos en el Lote
* **Dado que** todas las filas del archivo Excel presentan observaciones o errores (`lblFilasValidas == 0`),
* **Cuando** finaliza el análisis preliminar en memoria,
* **Entonces** el botón `btnProcesar` permanece deshabilitado, impidiendo el disparo de la transacción atómica.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica independiente).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`lbl...`, `btn...`, `frm...`, `fup...`, `tbl...`, `pnl...`, `mdl...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra:transitar_actas_capex`) y claims ABAC.
- [x] Regularización atómica de solicitudes hacia estado `PENDIENTE` (`1`) para habilitar [HU-MAS-014](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/04_borradores/HU-MAS-014/HU-MAS-014-input.md).
- [x] Catálogo exhaustivo de mensajes de negocio (`MSG-MAS-TPC-001` .. `MSG-MAS-TPC-009` y `MSG-MAS-SUC-006`).
- [x] Trazabilidad estricta con el flujo de proceso origen (`FLUJO-MAS-ADM-OC-MAS-TOPENCERT`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
