---
id: HU-MAS-018
title: "Atención Masiva en Lote de Edición de Orden de Compra OPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-012
successor_stories:
  - HU-MAS-015
applicable_business_rules:
  - RN-MAS-006
  - RN-MAS-008
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
status: Generated
priority: High
target_audience:
  - Product Owner
  - Analistas Funcionales
  - Diseñadores UX/UI
  - QA Engineers
last_updated: "2026-11-11"
---

# HU-MAS-018 -- Atención Masiva en Lote de Edición de Orden de Compra OPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) o Administrador de Despliegue (`ROLE_ADMIN_DESPLIEGUE`) con facultades de control presupuestal en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial en formato Excel (de 3 columnas: Código de Solicitud, Orden de Compra y Costo SAP), cargar el archivo con las adendas de costo operativo aprobadas en SAP ERP, pre-visualizar en memoria los resultados de validación fila por fila (verificando la presencia de datos, ausencia de quiebres presupuestales, existencia de la solicitud y unicidad de obra) y confirmar la persistencia atómica en lote.
* **Para:** Conciliar masivamente las variaciones presupuestales de gasto operativo (OPEX) derivadas de la liquidación final de obra frente a SAP ERP, actualizar el saldo contable imputado a centros de costo en el sistema, y desbloquear automáticamente el circuito de certificación contable retenido por adenda ([HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md)) según el estado de las firmas digitales (`RN-MAS-008`), asegurando que las obras operativas no se certifiquen con montos desactualizados.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En las intervenciones de mantenimiento y soporte de Más Despliegue financiadas mediante gasto operativo (**OPEX**), cuando una obra concluye y se valoriza la mano de obra final, suele generarse una diferencia económica respecto de la Orden de Compra original. Esta variación exige la emisión de una adenda en SAP ERP y la creación de una solicitud de Edición de OC en el sistema (`RN-MAS-006`).

Paralelamente, para evitar que una obra sea certificada con un importe inferior o erróneo, cualquier solicitud de certificación contable que coincida con este trámite es retenida automáticamente en el estado `EN ESPERA DE EDICION`. Mediante esta consola especializada, el analista de GETEC importa en lote las adendas aprobadas en SAP, actualiza los nuevos montos en el maestro de obras y desencadena la sincronización automática de las certificaciones retenidas, promoviéndolas a `PENDIENTE` si el acta cuenta con todas sus firmas digitales o a `EN ESPERA DE ACTA` si aún faltan suscripciones.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título oficial: "Atención Masiva de Edición de Orden de Compra OPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `OPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria de la plantilla de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`). Muestra spinner reactivo. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor para la selección y subida del archivo de lote. | Gestiona el estado de selección del archivo y desactiva el botón de carga si no hay archivo seleccionado. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las adendas OPEX. Dispara evento `onChange`. | Acepta extensiones `.xls` y `.xlsx`, con tamaño máximo de $10\text{ MB}$. En caso de formato inválido, resalta el contorno en rojo y emite alerta descriptiva. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Envía el archivo al servidor para su análisis preliminar en memoria. Dispara evento `onClick`. | Habilitado solo tras seleccionar un archivo válido. Bloquea re-envíos y activa `spnProcesandoCarga` durante el procesamiento. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa que el backend está validando las filas del archivo en memoria. | Overlay flotante con animación que previene interacciones mientras se completa la verificación. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas consolidadas del archivo analizado. | Despliega 3 tarjetas resumen: Total Filas (`lblTotalFilas`), Solicitudes Válidas (`lblFilasValidas` con badge verde) e Inconsistencias (`lblFilasObservadas` con badge rojo). |
| `tblPrevisualizacionEdicionOc` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, buscador rápido y filtro por dictamen (Todos, Solo Válidos, Solo Observados). |
| `lblColNumeroFila` | Columna Grilla | **Sí** | Muestra el índice secuencial de la fila en el archivo (1..N). | Identificador posicional para rápida referencia operativa. |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de la solicitud de edición extraído del archivo (ej. `SOC-2026-000444`). | Renderiza el identificador de solicitud. |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Muestra el número de Orden de Compra asociada al expediente. | Renderiza el correlativo de compra. |
| `lblColCostoSap` | Columna Grilla | **Sí** | Muestra el nuevo monto contractual conciliado en SAP ERP (`S/`). | Monto formateado con 2 decimales y separadores de miles. |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `OK` para solicitudes conformes; badge rojo `ERROR` para filas con observaciones. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra `"OK"` en conformes o el mensaje oficial (ej. `"Tiene una solicitud en quiebre"`, `"SOLICITUD NO RECONOCIDA"`, `"DEBE INGRESAR EL COSTO SAP"`). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las solicitudes de edición válidas. Dispara evento `onClick`. | Se encuentra estrictamente deshabilitado si no existen filas válidas (`lblFilasValidas == 0`). Al pulsar, abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el control `fupArchivoExcel`. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el total de solicitudes de edición OPEX a atender y notifica el desbloqueo automático de certificaciones vinculadas (`RN-MAS-008`). |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-005` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

### 2.3 Estructura Oficial del Archivo Excel (`formato_carga_sol_opex_dev.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000444`) | Obligatorio | Debe existir en el sistema en estado `PENDIENTE`, corresponder a Edición OPEX (`tipo_solicitud = 2`) y estar asociada a una única obra (`RN-MAS-006`). |
| **Columna B** | `ORDEN COMPRA` | Numérico / String | 10 dígitos (ej. `4500987654`) | Obligatorio | Debe coincidir con la orden de compra registrada en la obra. |
| **Columna C** | `COSTO SAP` | Decimal | `12,2` (ej. `14250.00`) | Obligatorio | Nuevo monto económico total de la orden de compra aprobado en SAP ERP imputado contra centros de costo operativos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Toda variación económica que incremente o reduzca el monto de la orden de compra operativa original requiere una solicitud de edición atendida por GETEC antes de consolidar el costo definitivo en el maestro de obra.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Habilitar Certificación):** Cuando una obra cuenta con una solicitud de certificación contable retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención formal de la edición desencadena automáticamente la sincronización de la certificación:
  - Si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`): La certificación transita a `PENDIENTE` (`1`), habilitándola para que GETEC asigne el código contable en [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md).
  - Si aún faltan firmas digitales por suscribir (`idEstadoFirma != 5`): La certificación transita a `EN ESPERA DE ACTA` (`5`), permitiendo que el circuito de firmas continúe sin bloqueos.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, timestamp y trazabilidad de los costos actualizados en la solicitud y en la obra.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización de costos conciliados disponible para tableros de control y liquidación presupuestaria OPEX.

### 3.2 Catálogo Oficial de Mensajería del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-005`: `"Se procesaron satisfactoriamente {conteo} solicitudes de edición de OC OPEX."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-OPX-DEV-001`: `"DEBE INGRESAR CODIGO"`
  * `MSG-MAS-OPX-DEV-002`: `"DEBE INGRESAR LA OC"`
  * `MSG-MAS-OPX-DEV-003`: `"DEBE INGRESAR EL COSTO SAP"`
  * `MSG-MAS-OPX-DEV-004`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-OPX-DEV-005`: `"SOLICITUD NO RECONOCIDA \| IP No encontrado"`
  * `MSG-MAS-OPX-DEV-006`: `"Tiene una solicitud en quiebre"`
  * `MSG-MAS-OPX-DEV-007`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-OPX-DEV-008`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
  * `MSG-MAS-OPX-DEV-009`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-OPX-DEV-010`: `"SOLICITUD CANCELADA"`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-OPX-DEV-011`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-OPX-DEV-012`: `"Su sesion expiro, porfavor vuelva a logearse."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola Edición OPEX"]) --> check_auth{"¿Usuario cuenta con rol y scope autorizados?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden / Redirigir a Login"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola de Edición OPEX"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel (3 columnas)"]
        get_template --> fill_excel["📝 Completar datos: Solicitud, OC y Costo SAP"]
    end

    subgraph S2 ["2. Carga y Validación Preliminar"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_mem["⚙️ Parsear celdas en memoria y validar reglas por fila"]
    end

    subgraph S3 ["3. Reglas de Validación por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_empty{"¿Campos Solicitud, OC y Costo presentes?"}
        check_empty -- "No" --> err_empty["❌ MSG-MAS-OPX-DEV-001/002/003: Campo vacío"]
        check_empty -- "Sí" --> check_exists{"¿Solicitud existe y es tipo Edición OPEX?"}
        check_exists -- "No" --> err_not_found["❌ MSG-MAS-OPX-DEV-004: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"¿Obra registra quiebre activo?"}
        check_quiebre -- "Sí" --> err_quiebre["❌ MSG-MAS-OPX-DEV-006: Solicitud en quiebre"]
        check_quiebre -- "No" --> check_status{"¿Solicitud en PENDIENTE y con 1 obra vinculada?"}
        check_status -- "No" --> err_status["❌ Fila Observada: Solicitud Atendida, Cancelada o sin obra"]
        check_status -- "Sí" --> mark_ok["✅ Fila Conforme: Dictamen OK (Verde)"]
    end

    subgraph S4 ["4. Previsualización y Confirmación"]
        err_empty --> render_grid["📊 Desplegar tblPrevisualizacionEdicionOc"]
        err_not_found --> render_grid
        err_quiebre --> render_grid
        err_status --> render_grid
        mark_ok --> render_grid
        render_grid --> update_summary["🔢 Actualizar pnlResumenLote (Válidos vs Observados)"]
        update_summary --> check_valid{"¿Existen registros válidos?"}
        check_valid -- "No (conteo = 0)" --> disable_btn["🚫 btnProcesar Deshabilitado"]
        check_valid -- "Sí" --> click_proc["👆 Clic en btnProcesar"]
        click_proc --> open_modal["💬 Desplegar mdlConfirmacionProceso"]
        open_modal -- "Cancelar" --> close_modal["Cerrar diálogo modal"]
        open_modal -- "Confirmar" --> execute_batch["💾 Ejecutar Atención Atómica en Lote"]
    end

    subgraph S5 ["5. Persistencia y Desbloqueo RN-MAS-008"]
        execute_batch --> update_sol["📝 Actualizar solicitud de edición a ATENDIDO"]
        update_sol --> update_obra["📝 Actualizar nuevo Costo SAP en la obra"]
        update_obra --> check_cert{"¿Tiene solicitud de certificación retenida (estado 4)?"}
        check_cert -- "Sí" --> eval_firmas{"¿Acta con 100% de firmas suscritas?"}
        eval_firmas -- "Sí" --> cert_pndte["🔄 Transitar certificación a PENDIENTE (estado 1)"]
        eval_firmas -- "No" --> cert_espera["🔄 Transitar certificación a EN ESPERA DE ACTA (estado 5)"]
        check_cert -- "No" --> show_toast["🔔 Desplegar tstNotificacion: MSG-MAS-SUC-005"]
        cert_pndte --> show_toast
        cert_espera --> show_toast
        show_toast --> end_node(["🔴 Fin: Lote OPEX Procesado"])
    end
```

---

## 5. Casos de Uso y Escenarios Detallados

### 5.1 Caso de Uso Principal (Happy Path)
1. El analista financiero de GETEC ingresa a la consola de edición masiva OPEX y descarga la plantilla oficial (`solicitud_oc.xls`).
2. Completa los códigos de solicitud, números de OC y nuevos importes de Costo SAP autorizados para las obras móviles de gasto operativo.
3. Carga el archivo en `fupArchivoExcel` y pulsa `btnSubirArchivo`.
4. El sistema valida las filas en memoria; todas existen, están en estado `PENDIENTE`, pertenecen al ámbito OPEX y no tienen quiebres presupuestales.
5. La grilla muestra las filas con badge `OK` en verde y el panel de resumen totaliza los registros válidos.
6. El usuario pulsa `btnProcesar`, revisa el diálogo de confirmación y hace clic en `Confirmar`.
7. El sistema actualiza las solicitudes de edición a `ATENDIDO`, graba el nuevo Costo SAP en el maestro de obras y evalúa las certificaciones vinculadas.
8. Para las certificaciones cuyas actas ya cuentan con todas las firmas, las transiciona de inmediato a `PENDIENTE` (`1`), habilitándolas en la cola de trabajo de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md).

### 5.2 Casos de Excepción y Flujos Alternos
* **Certificación con Firmas Faltantes:** Si la obra cuenta con certificación retenida pero el acta aún carece de alguna firma digital, la certificación transita a `EN ESPERA DE ACTA` (`5`), permitiendo que el circuito de firmas continúe sin obstáculos técnicos.
* **Obra en Quiebre Activo:** Si una solicitud registra bandera de quiebre presupuestal, la fila se rechaza con `MSG-MAS-OPX-DEV-006` para exigir la subsanación en la bandeja de quiebres antes de modificar el costo.
* **Campos Incompletos:** Si alguna celda de solicitud, OC o Costo SAP está vacía, el sistema marca el error descriptivo y descuenta la fila del lote.
* **Lote 100% Observado:** Si ninguna fila supera las validaciones, el botón `btnProcesar` permanece deshabilitado.

---

## 6. Matriz de Trazabilidad e Integraciones Funcionales

| Elemento Origen | Elemento Destino | Tipo de Enlace | Propósito Operativo |
|---|---|:---:|---|
| Consola Legacy `/getEdicionMasivoOpex` | Consola Angular `/mas-despliegue/administrativo/atencion-masiva-edicion-oc-opex` | Migración To-Be | Modernización de la consola de edición masiva OPEX a Angular 18+. |
| Controlador Legacy `C_edicion_solicitud_oc_masivo_opex.php` | `ms-obras-mas-despliegue` | Backend Target | Desacoplamiento a microservicio Spring Boot 3 con eventos Kafka. |
| `HU-MAS-012` (Bandeja OC) | `HU-MAS-018` | Pre-requisito | Generación previa de la solicitud de edición de OC tras liquidación. |
| `HU-MAS-018` | `HU-MAS-015` (Certificación Masiva OPEX) | Sucesor Funcional | Desbloqueo automático de certificaciones retenidas hacia estado `PENDIENTE` para permitir la imputación del código contable. |

---

## 7. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-018 @smoke @happy_path
Scenario: Atención masiva conforme de edición OPEX con desbloqueo de certificación completa
  Given el analista de GETEC con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_edicion_opex" está autenticado en HubLean
  And existen solicitudes de edición OPEX en estado "PENDIENTE" vinculadas a una única obra sin quiebres presupuestales
  And la obra registra una solicitud de certificación retenida en estado "EN ESPERA DE EDICION" con acta firmada al 100%
  When el analista sube un archivo Excel con Código de Solicitud, Orden de Compra y Costo SAP y pulsa "btnSubirArchivo"
  Then el sistema valida las filas en memoria y despliega la grilla "tblPrevisualizacionEdicionOc" con badge "OK" en verde
  And habilita el botón "btnProcesar" mostrando el conteo de filas válidas en "lblFilasValidas"
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema actualiza las solicitudes de edición a "ATENDIDO" y actualiza el Costo SAP en la obra
  And transiciona automáticamente la solicitud de certificación vinculada al estado "PENDIENTE" (RN-MAS-008)
  And emite la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-005"
  And la solicitud de certificación queda habilitada de inmediato en HU-MAS-015

@HU-MAS-018 @business_rule @firmas_incompletas
Scenario: Atención de edición OPEX con certificación vinculada pendiente de firmas
  Given una solicitud de edición OPEX se encuentra en estado "PENDIENTE"
  And la solicitud de certificación vinculada aún no completa sus firmas digitales
  When el analista procesa el lote de edición masiva
  Then la solicitud de edición se actualiza a "ATENDIDO"
  And transiciona la solicitud de certificación al estado "EN ESPERA DE ACTA" a la espera de las firmas digitales (RN-MAS-008)

@HU-MAS-018 @negative @validation
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes en el archivo registra un quiebre presupuestal activo
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionEdicionOc" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-OPX-DEV-006)
  And excluye dicha fila del conjunto de registros aptos para procesamiento

@HU-MAS-018 @negative @validation
Scenario: Rechazo de fila por campos obligatorios vacíos en el archivo
  Given una fila del archivo Excel carece del código de solicitud, de la orden de compra o del Costo SAP
  When el sistema parsea el archivo en memoria
  Then resalta la fila en color rojo indicando el campo faltante

@HU-MAS-018 @negative @business_rule
Scenario: Rechazo de fila por solicitud previamente atendida o cancelada
  Given una solicitud de edición en el archivo ya cuenta con estado atendido o cancelado
  When el sistema evalúa la fila contra las reglas de negocio
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje correspondiente ("SOLICITUD ATENDIDA" o "SOLICITUD CANCELADA")

@HU-MAS-018 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el archivo cargado contiene únicamente filas con observaciones o errores
  When finaliza el análisis preliminar en memoria
  Then el botón "btnProcesar" permanece deshabilitado
  And impide la apertura del modal de confirmación y el envío transaccional

@HU-MAS-018 @alternative @cancel
Scenario: Cancelación y descarte del lote pre-validado sin impacto en el sistema
  Given el analista visualiza la grilla de previsualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cancela en el diálogo modal
  Then el sistema limpia la memoria de la sesión y resetea la grilla y el formulario de carga
  And no realiza ninguna modificación en los registros del sistema
```

---

## 8. Matriz de Permisos y Autorizaciones (RBAC / ABAC)

| Rol del Usuario | Permiso de Lectura | Permiso de Carga y Validación | Permiso de Procesamiento Masivo | Scope OAuth2 Requerido |
|---|:---:|:---:|:---:|---|
| **Analista GETEC (`ROLE_GETEC`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:atender_edicion_opex` |
| **Administrador Despliegue (`ROLE_ADMIN_DESPLIEGUE`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:atender_edicion_opex` |
| **Gestor Técnico Territorial (`ROLE_GESTOR_TERRITORIAL`)** | No | No | No | Ninguno |
| **Contratista / Supervisor (`ROLE_CONTRATISTA`)** | No | No | No | Ninguno |

---

## 9. Supuestos y Dependencias Funcionales

1. **Conciliación Previa en SAP:** Se asume que los importes de Costo SAP consignados en el archivo corresponden a las adendas oficiales emitidas en el ERP contable.
2. **Disponibilidad de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md):** Las solicitudes de certificación desbloqueadas a `PENDIENTE` en este proceso quedan disponibles inmediatamente para su certificación contable.
3. **Aislamiento Presupuestal OPEX:** Esta consola opera con exclusividad sobre solicitudes de edición imputadas a gasto operativo. Las ediciones CAPEX se atienden en [HU-MAS-017](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-017/HU-MAS-017-funcional.md).

---

## 10. Glosario Funcional y Referencias

* **Edición de Orden de Compra (OC):** Trámite administrativo para conciliar variaciones de costo surgidas en la liquidación de obra frente al monto originalmente emitido en la OC.
* **Costo SAP:** Monto contractual actualizado reportado por SAP ERP imputado contra centros de costo operativos (CECO).
* **En Espera de Edición (`estado = 4`):** Estado de una solicitud de certificación contable retenida preventivamente hasta que se apruebe la adenda económica de edición de la obra.
* **Sincronización de Certificación (`RN-MAS-008`):** Mecanismo automático que promueve la certificación contable retenida al estado `PENDIENTE` (`1`) o `EN ESPERA DE ACTA` (`5`) tras atender la edición.

