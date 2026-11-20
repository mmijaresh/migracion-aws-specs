---
id: HU-MAS-016
title: "Atención Masiva en Lote de Creación de Orden de Compra OPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-MAS-003
  - RN-MAS-010
  - RN-MAS-016
  - RN-MAS-024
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

# HU-MAS-016 -- Atención Masiva en Lote de Creación de Orden de Compra OPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con facultades de control y asignación presupuestal OPEX en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial de creación OPEX en formato Excel (de 4 columnas: Código de Solicitud, Cesta, Orden de Compra y Costo SAP), cargar el archivo con las compras reportadas por SAP ERP para gasto operativo, auditar en memoria la grilla previa de validaciones (verificando formato estricto de 10 dígitos numéricos en la OC, no duplicidad en el lote ni en obras existentes, ausencia de quiebres presupuestales y estado pendiente) y confirmar la persistencia atómica en lote.
* **Para:** Sincronizar masiva y concurrentemente los compromisos financieros de gasto operativo emitidos en SAP ERP con HubLean, garantizar la integridad contable imputando correctamente contra centros de costo operativos (CECO) y cuentas de gasto (`RN-MAS-010`), evitar colisiones de órdenes de compra duplicadas (`RN-MAS-024`), fijar la posición invariable `1` (`RN-MAS-016`), transicionar automáticamente las obras de `PDT. OC` a **`EN OBRA`**, aprobar las PTRs de planta interna y disparar las notificaciones asíncronas a Sites Inventory cuando aplique desmontaje o baja de sitio.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En Más Despliegue, las órdenes de compra operativas (OPEX) financian mantenimientos correctivos, adecuaciones y servicios auxiliares mediante centros de costo. La asignación masiva de órdenes de compra emitidas en SAP ERP requiere una consola batch que valide la unicidad de las OCs, la integridad de los costos y la ausencia de quiebres, permitiendo transicionar de forma segura las obras al estado `EN OBRA` para su ejecución física por las contratistas (EECC).

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título: "Atención Masiva de Creación de Orden de Compra OPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `OPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`formato_carga_sol_opex.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria del archivo modelo de 4 columnas (`CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`). Muestra spinner de descarga. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor de selección y subida del lote OPEX. | Valida la presencia de archivo y extensión admitida antes de habilitar el botón de subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las creaciones OPEX. Dispara evento `onChange`. | Acepta exclusivamente extensiones `.xls` y `.xlsx`, con tamaño máximo de $10\text{ MB}$. En caso de error muestra alerta inline y limpia el control. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Transfiere el archivo al servidor para su análisis en memoria. Dispara evento `onClick`. | Se habilita únicamente con un archivo válido cargado. Muestra spinner "Analizando lote OPEX..." y bloquea re-envíos concurrentes. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está validando las filas del archivo en memoria. | Se activa reactivamente durante la petición Ajax y se oculta al renderizar la grilla. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas de pre-validación del lote analizado. | Despliega 3 tarjetas reactivas: Total Registros (`lblTotalFilas`), Conformes (`lblFilasValidas` en verde) e Inconsistencias (`lblFilasObservadas` en rojo). |
| `tblPrevisualizacionCreacionOc` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, búsqueda rápida y filtro por estado (Todos, Válidos, Observados). |
| `lblColNumeroFila` | Columna Grilla | No (Display) | Muestra el índice correlativo de fila del archivo (1..N). | Numeración secuencial para facilitar la identificación visual del error. |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de solicitud extraído de la columna A (ej. `SOC-2026-000111`). | Renderiza el texto de la solicitud. |
| `lblColCesta` | Columna Grilla | **Sí** | Muestra el código de Cesta presupuestal extraído de la columna B. | Renderiza el identificador de cesta en SAP. |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Muestra el número de Orden de Compra de 10 dígitos extraído de la columna C. | Renderiza el valor de la OC. Resalta en rojo si no cumple la regla de 10 dígitos numéricos o si está duplicada. |
| `lblColCostoSap` | Columna Grilla | **Sí** | Muestra el importe económico asignado en SAP extraído de la columna D. | Renderiza el monto con dos decimales (ej. `15,400.00`). |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra "OK" en conformes o el mensaje oficial (ej. "LA OC DEBE TENER 10 DÍGITOS", "ORDEN DE COMPRA REPETIDA!!", "Tiene una solicitud en quiebre"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las filas válidas. Dispara evento `onClick`. | Habilitado únicamente si existen registros conformes (`lblFilasValidas > 0`). Si no hay registros válidos, permanece deshabilitado. Abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el formulario de carga. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el mensaje de confirmación indicando la cantidad de solicitudes conformes que transitarán a `ATENDIDO` y cuyas obras transitarán a `EN OBRA`. Bloquea el fondo. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa el bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-001` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Toda carga batch de creación exige estrictamente los cuatro atributos de sincronización con SAP ERP: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`.
* **`RN-MAS-010` (Tratamiento Presupuestario de Líneas OPEX y CECO):** Las órdenes de compra OPEX imputan fondos a bolsas presupuestales de gasto operativo y centros de costo de mantenimiento, sin validación de tolerancias de cotización web ni afectación a elementos PEP.
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra y órdenes de compra derivadas.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Carga Masiva):** La atención exige que la OC sea estrictamente numérica de 10 dígitos, que no se repita en el archivo, que no exista previamente en otro Itemplan, que la solicitud esté en estado `PENDIENTE` y que la obra no registre quiebres presupuestales activos. Al atenderse, la obra transita automáticamente a **`EN OBRA`** (`idEstadoPlan = 3`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los cambios de estado.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización asíncrona con Sites Inventory para actualizar el estado operativo de los elementos de red en desmontaje o baja de sitio al transitar la obra a `EN OBRA`.

### 3.2 Mensajería Oficial del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-001`: `"Se procesaron satisfactoriamente {conteo} solicitudes de creación de OC OPEX."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-OPX-001`: `"DEBE INGRESAR CODIGO"`
  * `MSG-MAS-OPX-002`: `"DEBE INGRESAR LA OC"`
  * `MSG-MAS-OPX-003`: `"DEBE INGRESAR EL COSTO SAP"`
  * `MSG-MAS-OPX-004`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-OPX-005`: `"SOLICITUD NO RECONOCIDA | IP No encontrado"`
  * `MSG-MAS-OPX-006`: `"Tiene una solicitud en quiebre"`
  * `MSG-MAS-OPX-007`: `"LA OC DEBE TENER 10 DÍGITOS"`
  * `MSG-MAS-OPX-008`: `"LA OC DEBE SER NUMERICA"`
  * `MSG-MAS-OPX-009`: `"ORDEN DE COMPRA REPETIDA!!"`
  * `MSG-MAS-OPX-010`: `"LA OC YA SE ENCUENTRA EN UN ITEMPLAN"`
  * `MSG-MAS-OPX-011`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-OPX-012`: `"SOLICITUD CANCELADA"`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-OPX-013`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-OPX-014`: `"Su sesion expiro, porfavor vuelva a logearse."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación OPEX"]
        start_node(["🟢 Inicio: Acceso a Consola Creación OPEX"]) --> check_auth{"¿Usuario cuenta con rol ROLE_GETEC?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: Acceso denegado"]
        check_auth -- "Sí" --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> get_template["📥 Descarga de plantilla formato_carga_sol_opex.xls (4 columnas)"]
        get_template --> fill_excel["📝 Completar Solicitud, Cesta, OC (10 dígitos) y Costo SAP"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        fill_excel --> select_file["📂 Cargar archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> parse_mem["⚙️ Parsear archivo en memoria y validar filas"]
    end

    subgraph S3 ["3. Validación de Negocio por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_empty{"¿Celdas Solicitud, OC y Costo presentes?"}
        check_empty -- "No" --> mark_err_empty["❌ Fila Observada: MSG-MAS-OPX-001/002/003 (Celdas vacías)"]
        check_empty -- "Sí" --> check_sol_exists{"¿Solicitud existe en sistema y pendiente?"}
        check_sol_exists -- "No" --> mark_err_sol["❌ Fila Observada: MSG-MAS-OPX-004/011/012 (No apta)"]
        check_sol_exists -- "Sí" --> check_quiebre{"¿Obra registra quiebre activo?"}
        check_quiebre -- "Sí" --> mark_err_quiebre["❌ Fila Observada: MSG-MAS-OPX-006 (En quiebre)"]
        check_quiebre -- "No" --> check_oc_len{"¿OC es numérica de exactamente 10 dígitos?"}
        check_oc_len -- "No" --> mark_err_oc["❌ Fila Observada: MSG-MAS-OPX-007/008 (Formato OC inválido)"]
        check_oc_len -- "Sí" --> check_dup_batch{"¿OC repetida en el mismo archivo?"}
        check_dup_batch -- "Sí" --> mark_err_batch["❌ Fila Observada: MSG-MAS-OPX-009 (Repetida en lote)"]
        check_dup_batch -- "No" --> check_dup_db{"¿OC asignada a otra obra en sistema?"}
        check_dup_db -- "Sí" --> mark_err_db["❌ Fila Observada: MSG-MAS-OPX-010 (Ya asignada en BD)"]
        check_dup_db -- "No" --> mark_ok["✅ Fila Conforme: Dictamen OK (verde)"]
    end

    subgraph S4 ["4. Pre-visualización y Persistencia Atómica"]
        mark_err_empty --> render_grid["📊 Renderizar 'tblPrevisualizacionCreacionOc'"]
        mark_err_sol --> render_grid
        mark_err_quiebre --> render_grid
        mark_err_oc --> render_grid
        mark_err_batch --> render_grid
        mark_err_db --> render_grid
        mark_ok --> render_grid
        render_grid --> check_has_valid{"¿Existen filas válidas en el lote?"}
        check_has_valid -- "No" --> btn_disabled["⚠️ Botón 'btnProcesar' permanece deshabilitado"]
        check_has_valid -- "Sí" --> btn_enabled["✅ Habilitar 'btnProcesar' con conteo de registros"]
        btn_enabled --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> show_modal["📋 Abrir 'mdlConfirmacionProceso'"]
        show_modal --> confirm_modal{"¿Confirmar procesamiento?"}
        confirm_modal -- "No" --> close_modal["Cerrar diálogo y volver a grilla"]
        confirm_modal -- "Sí" --> execute_batch["💾 Ejecutar persistencia atómica por lote"]
        execute_batch --> update_records["📝 Actualizar solicitudes a ATENDIDO, obras a EN OBRA y fijar posición 1"]
        update_records --> notify_sites["🚀 Notificar asíncronamente a Sites Inventory (si aplica)"]
        notify_sites --> show_success(["🔴 Fin: Desplegar Toast MSG-MAS-SUC-001 y resetear consola"])
    end
```

---

## 5. Prototipos y Estados de Interfaz To-Be (Angular 18+)

### 5.1 Arquitectura del Componente
* **Componente:** `AtencionMasivaCreacionOcOpexComponent` (Standalone Component).
* **Ruta:** `/mas-despliegue/administrativo/atencion-masiva-creacion-oc-opex`.
* **Guard:** `PermissionGuard` verificando scope `mas_despliegue:orden_compra:atender_creacion_opex`.
* **Gestión de Estado Reactivo (Angular Signals):**
  * `archivoSeleccionado = signal<File | null>(null)`: Archivo Excel cargado por el usuario.
  * `estadoLote = signal<'INICIAL' | 'ANALIZANDO' | 'VALIDADO' | 'PROCESANDO'>('INICIAL')`: Máquina de estados visual.
  * `resumenLote = signal<ResumenLoteCreacionOpexDTO | null>(null)`: Métricas (total, válidos, observados).
  * `filasPrevisualizacion = signal<FilaPrevisualizacionCreacionOpexDTO[]>([])`: Lista reactiva para la grilla.
  * `filtroSeleccionado = signal<'TODOS' | 'VALIDOS' | 'OBSERVADOS'>('TODOS')`: Filtro de grilla.

### 5.2 Estructura Visual To-Be
1. **Encabezado y Breadcrumbs:** Navegación jerárquica con badge identificador de dominio y tipo de presupuesto (`OPEX`).
2. **Panel de Gestión de Archivo (Split Layout):**
   * *Sección Izquierda:* Guía operativa, recordatorio de longitud de 10 dígitos en OC y botón de descarga de plantilla `btnDescargarFormato`.
   * *Sección Derecha:* Dropzone interactivo para `fupArchivoExcel` con soporte drag-and-drop y botón primario `btnSubirArchivo`.
3. **Panel de Resultados (Condicional):**
   * *Tarjetas Métricas:* Total registros leídos, registros conformes (verde) e inconsistencias bloqueantes (rojo).
   * *Grilla Interactiva:* Tabla paginada de 4 columnas de datos más dictamen, con buscador y filtros por estado.
4. **Barra de Acciones Inferior:** Botón secundario para descartar el lote `btnCancelarLote` y botón transaccional principal `btnProcesar` con badge reactivo que refleja la cantidad de registros conformes.

---

## 6. Escenarios Operativos y Casos de Uso Funcionales

* **Caso 1: Creación masiva conforme de lote OPEX (Happy Path):** El analista descarga la plantilla, ingresa 40 solicitudes con sus respectivas Cestas, OCs de 10 dígitos numéricos no duplicados y Costos SAP. Al subir el archivo, el sistema confirma que las 40 solicitudes están en estado PENDIENTE y sin quiebres. La grilla muestra 40 registros en verde (OK), el analista confirma en el modal y el sistema transiciona las 40 obras a `EN OBRA` fijando la posición `1` (`RN-MAS-016`).
* **Caso 2: Lote con colisión de OC duplicada en el archivo:** El archivo contiene dos filas con el mismo número de OC `"4500998877"`. El sistema valida la primera fila como conforme y marca la segunda fila en rojo con el mensaje `"ORDEN DE COMPRA REPETIDA!!"` (`MSG-MAS-OPX-009`), evitando la duplicidad en base de datos.
* **Caso 3: Rechazo por OC ya asignada en otra obra:** El analista ingresa una OC `"4500554433"` que ya fue asignada previamente a otra obra en el sistema. La validación contra el repositorio detecta la coincidencia y marca la fila con `"LA OC YA SE ENCUENTRA EN UN ITEMPLAN"` (`MSG-MAS-OPX-010`).

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-016 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de creación de Orden de Compra OPEX
  Dado que el analista financiero con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_creacion_opex" está autenticado en el sistema
  Y existen solicitudes de creación OPEX en estado "PENDIENTE" sin quiebres presupuestales activos
  Cuando el usuario sube un archivo Excel válido con Solicitud, Cesta, OC de 10 dígitos numéricos y Costo SAP
  Entonces el sistema procesa el archivo en memoria y renderiza la grilla "tblPrevisualizacionCreacionOc"
  Y visualiza el contador de registros válidos y habilita el botón "btnProcesar"
  Cuando el usuario pulsa "btnProcesar" y confirma la acción en "mdlConfirmacionProceso"
  Entonces las solicitudes transicionan a "ATENDIDO", las obras a "EN OBRA" fijando posición 1 (RN-MAS-016) y se muestra el toast "MSG-MAS-SUC-001"

@HU-MAS-016 @negative @validation
Escenario: Rechazo de fila por Orden de Compra con longitud distinta a 10 dígitos
  Dado que el archivo cargado contiene una fila con una Orden de Compra de 8 dígitos ("45001234")
  Cuando el sistema evalúa la fila
  Entonces la marca con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "LA OC DEBE TENER 10 DÍGITOS" (MSG-MAS-OPX-007)

@HU-MAS-016 @negative @validation
Escenario: Rechazo de fila por Orden de Compra con caracteres no numéricos
  Dado que una fila contiene una Orden de Compra con letras ("45001234AB")
  Cuando el sistema valida la celda en memoria
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "LA OC DEBE SER NUMERICA" (MSG-MAS-OPX-008)

@HU-MAS-016 @negative @validation
Escenario: Rechazo por Orden de Compra duplicada en el mismo archivo
  Dado que dos filas distintas contienen el mismo número de Orden de Compra ("4500998877")
  Cuando el sistema inspecciona las filas en memoria
  Entonces la segunda fila repetida se resalta con el mensaje "ORDEN DE COMPRA REPETIDA!!" (MSG-MAS-OPX-009)

@HU-MAS-016 @negative @business_rule
Escenario: Rechazo por Orden de Compra ya asignada a otra obra en el sistema
  Dado que una Orden de Compra ya se encuentra asignada a otra obra en el repositorio de obras
  Cuando el sistema ejecuta la verificación de unicidad
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" (MSG-MAS-OPX-010)

@HU-MAS-016 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes registra un quiebre presupuestal activo
  Cuando el sistema analiza la fila en la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-OPX-006)

@HU-MAS-016 @alternative @cancel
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

* **Precondición Inmediata:** `HU-MAS-009` (Registro y Creación de Solicitud de Orden de Compra OPEX).
* **Dependencia Transversal:** Módulo de Seguridad y Usuarios (`usuarios`) para validación de scopes OAuth2 y RBAC.
* **Sistemas Externos Integrados:** SAP ERP (emisor del número de Orden de Compra y Cesta contable) y Sites Inventory (notificaciones asíncronas de desmontaje / baja de sitio al transitar a `EN OBRA`).
* **Módulos Downstream Impactados:** Ejecución de Obra por Contratistas (EECC), Bandeja de Liquidación de Obra (`HU-MAS-011`) y Aprobación de PTRs de Planta Interna.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **Definition of Ready (DoR):**
  - [x] Reglas de negocio catalogadas en SSOT (`RN-MAS-003`, `RN-MAS-010`, `RN-MAS-016`, `RN-MAS-024`).
  - [x] Catálogo de mensajes de error unificado y desduplicado (`MSG-MAS-OPX-001..014`, `MSG-MAS-SUC-001`).
  - [x] Nombres de controles UI estandarizados según nomenclatura Java/.NET.
* **Definition of Done (DoD):**
  - [x] Especificación funcional revisada y aprobada por el Product Owner del dominio Más Despliegue.
  - [x] Escenarios BDD Gherkin automatizados en suite de pruebas de aceptación.
  - [x] Visor interactivo funcional generado y verificado.

