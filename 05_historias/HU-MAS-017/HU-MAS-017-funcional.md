---
id: HU-MAS-017
title: "Atención Masiva en Lote de Edición de Orden de Compra CAPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-012
successor_stories:
  - HU-MAS-014
applicable_business_rules:
  - RN-MAS-006
  - RN-MAS-008
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
status: Validado_Funcional
priority: High
target_audience:
  - Product Owner
  - Analistas Funcionales
  - Diseñadores UX/UI
  - QA Engineers
last_updated: 2026-11-19
---

# HU-MAS-017 -- Atención Masiva en Lote de Edición de Orden de Compra CAPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con facultades de control y conciliación presupuestal CAPEX en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial de edición de OC en formato Excel (3 columnas: Código de Solicitud, Orden de Compra y Costo SAP), cargar el archivo con las adendas contractuales conciliadas en SAP ERP, auditar en memoria los resultados de validación fila por fila (verificando existencia de la solicitud, unicidad de obra vinculada, ausencia de quiebres presupuestales y estado pendiente) y confirmar la persistencia atómica en lote.
* **Para:** Sincronizar masiva y atómicamente los ajustes económicos derivados de la liquidación técnica de obra con SAP ERP, actualizar el compromiso financiero definitivo de capital en HubLean, marcar la edición como atendida, y sincronizar automáticamente el estado de las solicitudes de certificación contable retenidas por adenda (`RN-MAS-008`), transitándolas a `PENDIENTE` si el acta cuenta con todas sus firmas digitales o a `EN ESPERA DE ACTA` si restan suscripciones, habilitando el posterior cierre y certificación en `HU-MAS-014`.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
Durante la ejecución y liquidación técnica de obras en Más Despliegue, es común que se originen discrepancias económicas entre el monto inicialmente comprometido en la creación de la OC y el costo real de obra liquidado. Toda adenda de incremento o decremento tramitada en SAP ERP requiere una conciliación formal en HubLean para actualizar el maestro de obras y desbloquear el circuito de certificación de pago.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título: "Atención Masiva de Edición de Orden de Compra CAPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria del archivo modelo de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`). Muestra spinner de descarga. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor de selección y subida del lote de edición. | Valida la presencia de archivo y extensión admitida antes de habilitar el botón de subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las adendas de edición. Dispara evento `onChange`. | Acepta exclusivamente extensiones `.xls` y `.xlsx`, con tamaño máximo de $10\text{ MB}$. En caso de error muestra alerta inline y limpia el control. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Transfiere el archivo al servidor para su análisis en memoria. Dispara evento `onClick`. | Se habilita únicamente con un archivo válido cargado. Muestra spinner "Analizando lote de edición..." y bloquea re-envíos concurrentes. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está validando las filas del archivo en memoria. | Se activa reactivamente durante la petición Ajax y se oculta al renderizar la grilla. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas de pre-validación del lote analizado. | Despliega 3 tarjetas reactivas: Total Registros (`lblTotalFilas`), Conformes (`lblFilasValidas` en verde) e Inconsistencias (`lblFilasObservadas` en rojo). |
| `tblPrevisualizacionEdicionOc` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, búsqueda rápida y filtro por estado (Todos, Válidos, Observados). |
| `lblColNumeroFila` | Columna Grilla | No (Display) | Muestra el índice correlativo de fila del archivo (1..N). | Numeración secuencial para facilitar la identificación visual del error. |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de solicitud extraído de la columna A (ej. `SOC-2026-000456`). | Renderiza el texto de la solicitud. |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Muestra el número de Orden de Compra de 10 dígitos extraído de la columna B. | Renderiza el valor de la OC vinculada al Itemplan. |
| `lblColCostoSap` | Columna Grilla | **Sí** | Muestra el nuevo monto contractual conciliado en SAP extraído de la columna C. | Renderiza el monto con dos decimales (ej. `18,500.00`). |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra "OK" en conformes o el mensaje oficial (ej. "Tiene una solicitud en quiebre", "SOLICITUD NO RECONOCIDA", "SOLICITUD ATENDIDA"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las filas válidas. Dispara evento `onClick`. | Habilitado únicamente si existen registros conformes (`lblFilasValidas > 0`). Si no hay registros válidos, permanece deshabilitado. Abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el formulario de carga. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el mensaje de confirmación indicando el total de solicitudes de edición conformes y el número de certificaciones que serán sincronizadas automáticamente. Bloquea el fondo. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa el bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-002` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Toda variación económica que afecte el monto de la orden de compra original requiere una solicitud de edición aprobada formalmente por GETEC antes de modificar el costo oficial de la obra en el maestro.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Cuando una obra cuenta con una solicitud de certificación contable paralela retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención de la edición desbloquea automáticamente la certificación:
  - Si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`): La certificación transita a `PENDIENTE` (`1`), habilitándola para que GETEC asigne el código contable en `HU-MAS-014`.
  - Si aún restan firmas digitales por suscribir (`idEstadoFirma != 5`): La certificación transita a `EN ESPERA DE ACTA` (`5`), permitiendo que el circuito de firmas continúe sin bloqueos.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los costos actualizados en la solicitud y en la obra.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Los cambios de costo y transiciones de estado quedan disponibles para consultas downstream en las consolas de gestión de obra y tableros presupuestales.

### 3.2 Mensajería Oficial del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-002`: `"Se procesaron satisfactoriamente {conteo} solicitudes de edición de OC CAPEX."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-DEV-001`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-DEV-002`: `"Tiene una solicitud en quiebre"`
  * `MSG-MAS-DEV-003`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-DEV-004`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
  * `MSG-MAS-DEV-005`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-DEV-006`: `"SOLICITUD CANCELADA"`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-DEV-007`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-DEV-008`: `"Su sesion expiro, porfavor vuelva a logearse."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación CAPEX"]
        start_node(["🟢 Inicio: Acceso a Consola Edición CAPEX"]) --> check_auth{"¿Usuario cuenta con rol ROLE_GETEC?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: Acceso denegado"]
        check_auth -- "Sí" --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> get_template["📥 Descarga de plantilla solicitud_oc.xls (3 columnas)"]
        get_template --> fill_excel["📝 Completar Solicitud, OC y Costo SAP"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        fill_excel --> select_file["📂 Cargar archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> parse_mem["⚙️ Parsear archivo en memoria y validar filas"]
    end

    subgraph S3 ["3. Validación de Negocio por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_sol_exists{"¿Solicitud existe en sistema?"}
        check_sol_exists -- "No" --> mark_err_sol["❌ Fila Observada: MSG-MAS-DEV-001 (No reconocida)"]
        check_sol_exists -- "Sí" --> check_quiebre{"¿Obra registra quiebre activo?"}
        check_quiebre -- "Sí" --> mark_err_quiebre["❌ Fila Observada: MSG-MAS-DEV-002 (En quiebre)"]
        check_quiebre -- "No" --> check_ip_count{"¿Tiene exactamente 1 obra vinculada?"}
        check_ip_count -- "No (0 obras)" --> mark_err_no_ip["❌ Fila Observada: MSG-MAS-DEV-003 (Sin Itemplan)"]
        check_ip_count -- "No (>1 obras)" --> mark_err_multi_ip["❌ Fila Observada: MSG-MAS-DEV-004 (Múltiples Itemplans)"]
        check_ip_count -- "Sí" --> check_status{"¿Solicitud en estado PENDIENTE?"}
        check_status -- "No" --> mark_err_status["❌ Fila Observada: MSG-MAS-DEV-005/006 (Atendida o Cancelada)"]
        check_status -- "Sí" --> mark_ok["✅ Fila Conforme: Dictamen OK (verde)"]
    end

    subgraph S4 ["4. Pre-visualización y Persistencia Atómica"]
        mark_err_sol --> render_grid["📊 Renderizar 'tblPrevisualizacionEdicionOc'"]
        mark_err_quiebre --> render_grid
        mark_err_no_ip --> render_grid
        mark_err_multi_ip --> render_grid
        mark_err_status --> render_grid
        mark_ok --> render_grid
        render_grid --> check_has_valid{"¿Existen filas válidas en el lote?"}
        check_has_valid -- "No" --> btn_disabled["⚠️ Botón 'btnProcesar' permanece deshabilitado"]
        check_has_valid -- "Sí" --> btn_enabled["✅ Habilitar 'btnProcesar' con conteo de registros"]
        btn_enabled --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> show_modal["📋 Abrir 'mdlConfirmacionProceso'"]
        show_modal --> confirm_modal{"¿Confirmar procesamiento?"}
        confirm_modal -- "No" --> close_modal["Cerrar diálogo y volver a grilla"]
        confirm_modal -- "Sí" --> execute_batch["💾 Ejecutar persistencia atómica por lote"]
        execute_batch --> update_records["📝 Actualizar solicitudes a ATENDIDO, obras con nuevo costo y bandera ATENDIDO"]
        update_records --> check_cert{"¿Obra tiene certificación retenida por adenda?"}
        check_cert -- "Sí y firmas completas" --> cert_to_pndte["🔄 Transitar certificación a PENDIENTE (RN-MAS-008)"]
        check_cert -- "Sí y firmas pendientes" --> cert_to_espera["🔄 Transitar certificación a EN ESPERA DE ACTA (RN-MAS-008)"]
        check_cert -- "No" --> show_success
        cert_to_pndte --> show_success
        cert_to_espera --> show_success(["🔴 Fin: Desplegar Toast MSG-MAS-SUC-002 y resetear consola"])
    end
```

---

## 5. Prototipos y Estados de Interfaz To-Be (Angular 18+)

### 5.1 Arquitectura del Componente
* **Componente:** `AtencionMasivaEdicionOcCapexComponent` (Standalone Component).
* **Ruta:** `/mas-despliegue/administrativo/atencion-masiva-edicion-oc-capex`.
* **Guard:** `PermissionGuard` verificando scope `mas_despliegue:orden_compra:atender_edicion_capex`.
* **Gestión de Estado Reactivo (Angular Signals):**
  * `archivoSeleccionado = signal<File | null>(null)`: Archivo Excel cargado por el usuario.
  * `estadoLote = signal<'INICIAL' | 'ANALIZANDO' | 'VALIDADO' | 'PROCESANDO'>('INICIAL')`: Máquina de estados visual.
  * `resumenLote = signal<ResumenLoteEdicionCapexDTO | null>(null)`: Métricas (total, válidos, observados).
  * `filasPrevisualizacion = signal<FilaPrevisualizacionEdicionCapexDTO[]>([])`: Lista reactiva para la grilla.
  * `filtroSeleccionado = signal<'TODOS' | 'VALIDOS' | 'OBSERVADOS'>('TODOS')`: Filtro de grilla.

### 5.2 Estructura Visual To-Be
1. **Encabezado y Breadcrumbs:** Navegación jerárquica con badge identificador de dominio y tipo de presupuesto (`CAPEX`).
2. **Panel de Gestión de Archivo (Split Layout):**
   * *Sección Izquierda:* Guía operativa, recordatorio de conciliación de adendas con SAP ERP y botón de descarga de plantilla `btnDescargarFormato`.
   * *Sección Derecha:* Dropzone interactivo para `fupArchivoExcel` con soporte drag-and-drop y botón primario `btnSubirArchivo`.
3. **Panel de Resultados (Condicional):**
   * *Tarjetas Métricas:* Total registros leídos, registros conformes (verde) e inconsistencias bloqueantes (rojo).
   * *Grilla Interactiva:* Tabla paginada de 3 columnas de datos más dictamen, con buscador y filtros por estado.
4. **Barra de Acciones Inferior:** Botón secundario para descartar el lote `btnCancelarLote` y botón transaccional principal `btnProcesar` con badge reactivo que refleja la cantidad de registros conformes.

---

## 6. Escenarios Operativos y Casos de Uso Funcionales

* **Caso 1: Atención conforme con desbloqueo de certificación (Happy Path):** El analista descarga la plantilla, ingresa 20 solicitudes de edición con sus respectivos costos SAP actualizados. Al subir el archivo, el sistema confirma que las 20 solicitudes están en estado PENDIENTE y sin quiebres. 10 de las obras tenían certificaciones retenidas por adenda con actas firmadas al 100%. Al confirmar, las solicitudes de edición transicionan a `ATENDIDO`, los costos se actualizan en las obras y las 10 certificaciones transicionan a `PENDIENTE` listas para recibir el código contable en `HU-MAS-014` (`RN-MAS-008`).
* **Caso 2: Atención de edición con certificación en espera de firmas:** Una obra tiene una solicitud de certificación retenida por adenda, pero el acta aún carece de alguna de las firmas jerárquicas requeridas. Al procesar la edición masiva, el sistema actualiza la edición y transiciona la certificación a `EN ESPERA DE ACTA` (`estado = 5`) en lugar de `PENDIENTE`.
* **Caso 3: Rechazo de fila por solicitud con quiebre presupuestal activo:** Una solicitud registra bandera de quiebre activo. El sistema bloquea la fila en la grilla previa con la observación `"Tiene una solicitud en quiebre"` (`MSG-MAS-DEV-002`) y la descuenta de las filas procesables.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-017 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de edición de Orden de Compra CAPEX
  Dado que el analista financiero con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_edicion_capex" está autenticado en el sistema
  Y existen solicitudes de edición CAPEX en estado "PENDIENTE" sin quiebres presupuestales activos
  Cuando el usuario sube un archivo Excel válido con Solicitud, OC y Costo SAP
  Entonces el sistema procesa el archivo en memoria y renderiza la grilla "tblPrevisualizacionEdicionOc"
  Y visualiza el contador de registros válidos y habilita el botón "btnProcesar"
  Cuando el usuario pulsa "btnProcesar" y confirma la acción en "mdlConfirmacionProceso"
  Entonces las solicitudes transicionan a "ATENDIDO", en las obras se actualiza el nuevo costo y se marca la edición atendida con "MSG-MAS-SUC-002"

@HU-MAS-017 @happy_path @desbloqueo_certificacion
Escenario: Sincronización automática de certificación retenida por adenda con firmas completas
  Dado que una solicitud de edición válida está vinculada a una obra con certificación retenida por adenda
  Y el acta de certificación cuenta con el 100% de firmas digitales aprobadas
  Cuando el sistema procesa la atención de la edición
  Entonces transiciona automáticamente la certificación al estado "PENDIENTE" (RN-MAS-008)
  Y habilita la solicitud para la asignación del código contable en HU-MAS-014

@HU-MAS-017 @happy_path @desbloqueo_certificacion
Escenario: Sincronización automática de certificación retenida con firmas pendientes
  Dado que una solicitud de edición válida está vinculada a una obra con certificación retenida
  Pero el acta de certificación aún no cuenta con la totalidad de firmas digitales suscritas
  Cuando se confirma la atención masiva de la edición
  Then transiciona automáticamente la solicitud de certificación al estado "EN ESPERA DE ACTA"

@HU-MAS-017 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes de edición cargadas registra un quiebre presupuestal activo
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-DEV-002)

@HU-MAS-017 @negative @validation
Escenario: Rechazo de fila por solicitud no reconocida en el sistema
  Dado que una fila contiene un código de solicitud inexistente en base de datos
  When el sistema analiza el archivo en memoria
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "SOLICITUD NO RECONOCIDA" (MSG-MAS-DEV-001)

@HU-MAS-017 @alternative @cancel
Escenario: Cancelación y descarte del lote sin persistir cambios
  Dado que el analista visualiza la grilla con los resultados del análisis
  Cuando pulsa el botón "btnCancelarLote"
  Entonces el sistema limpia los datos temporales en memoria, resetea el formulario y no efectúa mutaciones en base de datos
```

---

## 8. Evidencias Visuales y Referencias de Diseño

> **Lineamiento Arquitectural Docs-as-Code:** Conforme a las directivas vigentes, se omiten capturas de pantalla legacy para evitar inconsistencias estéticas. El comportamiento visual y responsivo se encuentra detallado exhaustivamente en las Secciones 2, 4 y 5 mediante especificaciones de componentes y diagramas nativos.

---

## 9. Dependencias, Precondiciones y Matriz de Impacto

* **Precondición Inmediata:** `HU-MAS-012` (Validación de Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición).
* **Dependencia Transversal:** Módulo de Seguridad y Usuarios (`usuarios`) para validación de scopes OAuth2 y RBAC.
* **Historias Sucesoras Habilitadas:** `HU-MAS-014` (Atención Masiva de Certificación de OC CAPEX), que recibe las solicitudes de certificación desbloqueadas por esta atención.
* **Sistemas Externos Integrados:** SAP ERP (emisor del nuevo monto contractual conciliado).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **Definition of Ready (DoR):**
  - [x] Reglas de negocio catalogadas en SSOT (`RN-MAS-006`, `RN-MAS-008`).
  - [x] Catálogo de mensajes de error unificado y desduplicado (`MSG-MAS-DEV-001..008`, `MSG-MAS-SUC-002`).
  - [x] Nombres de controles UI estandarizados según nomenclatura Java/.NET.
* **Definition of Done (DoD):**
  - [x] Especificación funcional revisada y aprobada por el Product Owner del dominio Más Despliegue.
  - [x] Escenarios BDD Gherkin automatizados en suite de pruebas de aceptación (incluyendo lógica de desbloqueo de certificación).
  - [x] Visor interactivo funcional generado y verificado.

