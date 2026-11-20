---
id: HU-MAS-015
title: "Atención Masiva en Lote de Certificación de Orden de Compra OPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-012
applicable_business_rules:
  - RN-MAS-008
  - RN-MAS-010
  - RN-MAS-CRT-001
  - RN-MAS-COP-001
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

# HU-MAS-015 -- Atención Masiva en Lote de Certificación de Orden de Compra OPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con atribuciones sobre el gasto operativo (OPEX) en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial en formato Excel (2 columnas: Código de Solicitud y Código de Certificación), cargar el archivo con los Códigos de Certificación contables emitidos por SAP ERP para centros de costo (CECO), auditar en memoria los resultados de validación fila por fila (verificando formato estricto de 10 dígitos numéricos, sustentación con el 100% de firmas digitales del acta, ausencia de quiebres presupuestales y unicidad de obra) y confirmar la persistencia atómica en lote.
* **Para:** Garantizar el cierre financiero y contable en lote de las obras móviles con financiamiento OPEX, asegurando que ninguna obra sea certificada sin el debido respaldo jerárquico de firmas en el Acta de Certificación (`RN-MAS-008`), transicionando los Itemplans al estado definitivo `CERTIFICADO`, sincronizando automáticamente las bolsas matrices a `Pre-Liquidado` cuando aplique a obras hijas (`RN-MAS-COP-001`) y preservando la trazabilidad exigida por control de gestión y auditoría.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En Más Despliegue, las obras operativas (OPEX) cubren adecuaciones, mantenimiento correctivo y preventivo afectando centros de costo y cuentas de gasto corriente. Una vez superada la validación de la obra en `HU-MAS-012` y suscritas las firmas del Acta de Certificación, la solicitud pasa a estado PENDIENTE. SAP ERP emite un Código Oficial de Certificación contable de exactamente 10 dígitos numéricos. Mediante esta consola especializada, GETEC procesa en lote dichos códigos, transiciona las obras a `CERTIFICADO` y automatiza la actualización de las obras bolsa asociadas.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título: "Atención Masiva de Certificación de Orden de Compra OPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `OPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria del archivo modelo de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`) preformateadas en texto. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor de selección y subida del lote OPEX. | Valida la presencia de archivo y extensión admitida antes de habilitar el botón de subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las certificaciones OPEX. Dispara evento `onChange`. | Acepta exclusivamente extensiones `.xls` y `.xlsx`, con tamaño máximo de $5\text{ MB}$. En caso de error muestra alerta inline y limpia el control. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Transfiere el archivo al servidor para su análisis en memoria. Dispara evento `onClick`. | Se habilita únicamente con un archivo válido cargado. Muestra spinner "Analizando lote OPEX..." y bloquea re-envíos concurrentes. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está validando las filas del archivo en memoria. | Se activa reactivamente durante la petición Ajax y se oculta al renderizar la grilla. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas de pre-validación del lote OPEX analizado. | Despliega 4 tarjetas reactivas: Total Registros (`lblTotalRegistros`), Conformes (`lblTotalValidos` en verde), Inconsistencias (`lblTotalObservados` en rojo) y Obras Bolsa (`lblTotalBolsa` en azul). |
| `tblPrevisualizacionCertificacionOpex` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, búsqueda rápida y filtro por estado (Todos, Válidos, Observados, Obras Bolsa). |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de solicitud extraído del archivo (ej. `SOC-2026-000999`). | Renderiza el texto de la columna 0. |
| `lblColCodigoCertificacion` | Columna Grilla | **Sí** | Muestra el Código Oficial de Certificación contable de 10 dígitos (ej. `1000987654`). | Renderiza el valor de la columna 1. Resalta en rojo si no cumple la regla de 10 dígitos numéricos. |
| `bdgTipoObra` | Badge de Tipo | No (Display) | Identifica si la obra opera bajo modalidad de bolsa (`BOLSA HIJO`) o estándar (`ESTÁNDAR`). | Badge informativo de contexto para alertar sobre la sincronización automática de la bolsa matriz. |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra "OK" en conformes o el mensaje oficial (ej. "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS", "SOLICITUD EN ESPERA DE ACTA", "Tiene una solicitud en quiebre"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las filas válidas. Dispara evento `onClick`. | Habilitado únicamente si existen registros conformes (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. Abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el formulario de carga. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el mensaje de confirmación `MSG-MAS-CNF-011` indicando la cantidad de registros válidos a procesar. Bloquea el fondo. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa el bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-009` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-008` (Sincronización Obligatoria entre Firmas y Certificación):** Para certificar una obra OPEX en lote se requiere que la solicitud de certificación se encuentre estrictamente en estado `PENDIENTE`, lo cual garantiza que el Acta de Certificación cuenta con el 100% de las firmas digitales suscritas y aprobadas. Si la solicitud se encuentra en espera de firmas (estado `EN ESPERA DE ACTA`), es rechazada preventivamente con el mensaje `MSG-MAS-COP-008`.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente - OPEX):** Valida que las solicitudes correspondan a gasto operativo (`tipo_solicitud = 3`), afectando centros de costo sin imputación a PEPs de inversión.
* **`RN-MAS-CRT-001` (Validación Sintáctica de Código Contable de 10 Dígitos):** El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos. Cualquier valor con letras, símbolos o longitud distinta a 10 dígitos es rechazado con `MSG-MAS-COP-003`.
* **`RN-MAS-COP-001` (Sincronización Automática de Bolsa Matriz):** Si la obra certificada es una obra hija vinculada a una bolsa matriz, la persistencia atómica actualiza automáticamente la bolsa matriz a estado `Pre-Liquidado` y registra la traza histórica.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención exitosa registra el usuario validador, fecha y hora de atención, código contable y trazabilidad histórica.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El procesamiento por lote se ejecuta bajo aislamiento transaccional para impedir dobles certificaciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes financieros y tableros analíticos.

### 3.2 Mensajería Oficial del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-009`: `"Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de certificación OPEX y las obras transicionaron a estado CERTIFICADO."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-COP-001`: `"DEBE INGRESAR CODIGO"`
  * `MSG-MAS-COP-002`: `"DEBE INGRESAR CODIGO DE CERTIFICACION"`
  * `MSG-MAS-COP-003`: `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"`
  * `MSG-MAS-COP-005`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-COP-006`: `"SOLICITUD NO RECONOCIDA | IP No encontrado"`
  * `MSG-MAS-COP-007`: `"Tiene una solicitud en quiebre"`
  * `MSG-MAS-COP-008`: `"SOLICITUD EN ESPERA DE ACTA"`
  * `MSG-MAS-COP-009`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-COP-010`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
  * `MSG-MAS-COP-011`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-COP-012`: `"SOLICITUD CANCELADA"`
  * `MSG-MAS-COP-015`: `"No existen registros válidos en el archivo cargado para procesar."`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-COP-013`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-COP-014`: `"Su sesion expiro, porfavor vuelva a logearse."`
* **Confirmación Transaccional:**
  * `MSG-MAS-CNF-011`: `"¿Está seguro de procesar la atención de certificación OPEX para los {total_validos} registros válidos del lote?"`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación OPEX"]
        start_node(["🟢 Inicio: Acceso a Consola de Certificación OPEX"]) --> check_auth{"¿Usuario cuenta con rol ROLE_GETEC?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: Acceso denegado"]
        check_auth -- "Sí" --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> get_template["📥 Descarga de solicitud_oc.xls (2 columnas)"]
        get_template --> fill_excel["📝 Completar Códigos de Solicitud y Certificación OPEX (10 dígitos)"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        fill_excel --> select_file["📂 Cargar archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> parse_mem["⚙️ Parsear archivo en memoria y validar filas"]
    end

    subgraph S3 ["3. Validación de Negocio por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_empty{"¿Celdas de Solicitud y Certificación presentes?"}
        check_empty -- "No" --> mark_err_empty["❌ Fila Observada: MSG-MAS-COP-001 o 002 (Celdas vacías)"]
        check_empty -- "Sí" --> check_code_len{"¿Código numérico de exactamente 10 dígitos?"}
        check_code_len -- "No" --> mark_err_code["❌ Fila Observada: MSG-MAS-COP-003 (Código inválido)"]
        check_code_len -- "Sí" --> check_sol_exists{"¿Solicitud existe en sistema?"}
        check_sol_exists -- "No" --> mark_err_sol["❌ Fila Observada: MSG-MAS-COP-005 (No reconocida)"]
        check_sol_exists -- "Sí" --> check_quiebre{"¿Obra registra quiebre activo?"}
        check_quiebre -- "Sí" --> mark_err_quiebre["❌ Fila Observada: MSG-MAS-COP-007 (En quiebre)"]
        check_quiebre -- "No" --> check_estado_sol{"¿Solicitud en PENDIENTE y con 1 obra vinculada?"}
        check_estado_sol -- "No (En Espera Acta)" --> mark_err_acta["❌ Fila Observada: MSG-MAS-COP-008 (Espera acta)"]
        check_estado_sol -- "No (Otro)" --> mark_err_estado["❌ Fila Observada: Solicitud atendida o cancelada"]
        check_estado_sol -- "Sí" --> mark_ok["✅ Fila Conforme: Dictamen OK"]
    end

    subgraph S4 ["4. Pre-visualización y Persistencia Atómica"]
        mark_err_empty --> render_grid["📊 Renderizar 'tblPrevisualizacionCertificacionOpex'"]
        mark_err_code --> render_grid
        mark_err_sol --> render_grid
        mark_err_quiebre --> render_grid
        mark_err_acta --> render_grid
        mark_err_estado --> render_grid
        mark_ok --> render_grid
        render_grid --> check_has_valid{"¿Existen filas válidas en el lote?"}
        check_has_valid -- "No" --> btn_disabled["⚠️ Botón 'btnProcesar' permanece deshabilitado"]
        check_has_valid -- "Sí" --> btn_enabled["✅ Habilitar 'btnProcesar' con conteo de registros"]
        btn_enabled --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> show_modal["📋 Abrir 'mdlConfirmacionProceso' con MSG-MAS-CNF-011"]
        show_modal --> confirm_modal{"¿Confirmar procesamiento?"}
        confirm_modal -- "No" --> close_modal["Cerrar diálogo y volver a grilla"]
        confirm_modal -- "Sí" --> execute_batch["💾 Ejecutar persistencia atómica por lote"]
        execute_batch --> update_records["📝 Actualizar solicitudes a ATENDIDO y obras a CERTIFICADO"]
        update_records --> check_is_bolsa{"¿Obra es hija de obra bolsa?"}
        check_is_bolsa -- "Sí" --> sync_bolsa["🔄 Actualizar bolsa matriz a Pre-Liquidado (RN-MAS-COP-001)"]
        check_is_bolsa -- "No" --> show_success
        sync_bolsa --> show_success(["🔴 Fin: Desplegar Toast MSG-MAS-SUC-009 y resetear formulario"])
    end
```

---

## 5. Prototipos y Estados de Interfaz To-Be (Angular 18+)

### 5.1 Arquitectura del Componente
* **Componente:** `AtencionMasivaCertificacionOcOpexComponent` (Standalone Component).
* **Ruta:** `/mas-despliegue/administrativo/atencion-masiva-certificacion-oc-opex`.
* **Guard:** `PermissionGuard` verificando scope `mas_despliegue:orden_compra:atender_certificacion_opex`.
* **Gestión de Estado Reactivo (Angular Signals):**
  * `archivoSeleccionado = signal<File | null>(null)`: Archivo Excel cargado por el usuario.
  * `estadoLote = signal<'INICIAL' | 'ANALIZANDO' | 'VALIDADO' | 'PROCESANDO'>('INICIAL')`: Máquina de estados visual.
  * `resumenLote = signal<ResumenLoteOpexDTO | null>(null)`: Totales (total, válidos, observados, bolsas).
  * `filasPrevisualizacion = signal<FilaPrevisualizacionOpexDTO[]>([])`: Lista reactiva para la grilla.
  * `filtroSeleccionado = signal<'TODOS' | 'VALIDOS' | 'OBSERVADOS' | 'BOLSA'>('TODOS')`: Filtro de grilla.

### 5.2 Estructura Visual To-Be
1. **Encabezado y Breadcrumbs:** Navegación jerárquica con badge identificador de dominio y tipo de presupuesto (`OPEX`).
2. **Panel de Gestión de Archivo (Split Layout):**
   * *Sección Izquierda:* Guía de usuario, requisitos de formato (código contable de exactamente 10 dígitos) y botón de descarga de plantilla `btnDescargarFormato`.
   * *Sección Derecha:* Dropzone interactivo para `fupArchivoExcel` con soporte drag-and-drop y botón primario `btnSubirArchivo`.
3. **Panel de Resultados (Condicional):**
   * *Tarjetas Métricas:* Total procesado, registros conformes (verde), inconsistencias (rojo) y obras bolsa vinculadas (azul).
   * *Grilla Interactiva:* Tabla con paginación, búsqueda instantánea y botones segmentados para alternar entre registros conformes, observados y obras bolsa.
4. **Barra de Acciones Inferior:** Botón secundario para descartar el lote `btnCancelarLote` y botón transaccional principal `btnProcesar` con badge reactivo que refleja la cantidad de registros conformes.

---

## 6. Escenarios Operativos y Casos de Uso Funcionales

* **Caso 1: Cierre financiero conforme de lote OPEX estándar:** El analista descarga la plantilla, ingresa 30 solicitudes con sus respectivos códigos de certificación de 10 dígitos emitidos por SAP ERP. Al subir el archivo, el sistema confirma que el 100% de las solicitudes están en estado PENDIENTE con actas firmadas y sin quiebres. La grilla muestra 30 registros en verde (OK), el analista confirma en el modal y el sistema transiciona las 30 obras a CERTIFICADO.
* **Caso 2: Certificación de obras hijas con actualización de bolsa matriz:** El lote contiene 15 solicitudes válidas, de las cuales 5 corresponden a obras hijas asociadas a una bolsa matriz. Al confirmarse el procesamiento, el sistema certifica las 15 obras y, para las 5 obras hijas, transiciona de forma automática la bolsa matriz al estado `Pre-Liquidado` asentando la traza en la bitácora (`RN-MAS-COP-001`).
* **Caso 3: Lote con observaciones por firmas incompletas y códigos inválidos:** El archivo contiene 25 registros, de los cuales 20 cumplen todos los requisitos y 5 corresponden a solicitudes retenidas en `EN ESPERA DE ACTA`. El sistema muestra 20 filas válidas y 5 observadas. El analista puede pulsar `btnProcesar` para certificar exclusivamente las 20 obras conformes.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-015 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra OPEX estándar
  Dado que el analista financiero con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion_opex" está autenticado en el sistema
  Y existen solicitudes de certificación OPEX en estado "PENDIENTE" con actas de certificación suscritas al 100% (RN-MAS-008)
  Cuando el usuario sube un archivo Excel válido con códigos de certificación de exactamente 10 dígitos
  Entonces el sistema procesa el archivo en memoria y renderiza la grilla "tblPrevisualizacionCertificacionOpex"
  Y visualiza el contador de registros válidos y habilita el botón "btnProcesar"
  Cuando el usuario pulsa "btnProcesar" y confirma la acción en "mdlConfirmacionProceso"
  Entonces las solicitudes transicionan a estado "ATENDIDO", las obras a "CERTIFICADO" y se muestra el toast con "MSG-MAS-SUC-009"

@HU-MAS-015 @happy_path @bolsa
Escenario: Certificación masiva de obra OPEX hija con actualización automática de bolsa matriz
  Dado que una de las solicitudes válidas cargadas corresponde a una obra hija vinculada a una obra bolsa matriz
  Cuando el sistema confirma la persistencia del lote de certificación
  Entonces actualiza la obra hija al estado "CERTIFICADO"
  Y actualiza automáticamente la bolsa matriz a estado "Pre-Liquidado" (RN-MAS-COP-001)
  Y registra el evento en la bitácora histórica de bolsa

@HU-MAS-015 @negative @validation
Escenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Dado que el archivo cargado contiene una fila con un código de certificación de 5 dígitos ("98765")
  Cuando el sistema evalúa la fila
  Entonces la marca con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-COP-003)

@HU-MAS-015 @negative @business_rule
Escenario: Rechazo de fila por solicitud en espera de firmas digitales de acta
  Dado que una de las solicitudes se encuentra en estado "EN ESPERA DE ACTA" por firmas pendientes en el acta
  Cuando el sistema ejecuta la validación aplicando la regla "RN-MAS-008"
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-COP-008)

@HU-MAS-015 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes registra un quiebre presupuestal activo
  Cuando el sistema analiza la fila en la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-COP-007)

@HU-MAS-015 @negative @validation
Escenario: Bloqueo de procesamiento para lotes sin registros aptos
  Dado que el archivo cargado posee el 100% de filas con inconsistencias
  Cuando culmina el análisis preliminar
  Entonces el contador de válidos se visualiza en 0 y el botón "btnProcesar" permanece deshabilitado

@HU-MAS-015 @alternative @cancel
Escenario: Cancelación y descarte del lote sin persistir cambios
  Dado que el analista visualiza la grilla con los resultados del análisis
  Cuando pulsa el botón "btnCancelarLote"
  Entonces el sistema limpia los datos temporales en memoria, resetea el formulario y no efectúa cambios en las obras
```

---

## 8. Evidencias Visuales y Referencias de Diseño

> **Lineamiento Arquitectural Docs-as-Code:** Conforme a las directivas vigentes, se omiten capturas de pantalla legacy para evitar inconsistencias estéticas. El comportamiento visual y responsivo se encuentra detallado exhaustivamente en las Secciones 2, 4 y 5 mediante especificaciones de componentes y diagramas nativos.

---

## 9. Dependencias, Precondiciones y Matriz de Impacto

* **Precondición Inmediata:** `HU-MAS-012` (Validación y Creación de Solicitud de Certificación de Orden de Compra).
* **Dependencia Transversal:** Módulo de Firmas Digitales de Actas de Certificación (`HL-119` / `RN-MAS-007` / `RN-MAS-015`), garantizando la suscripción íntegra jerárquica de firmas antes de permitir la atención en lote (`RN-MAS-008`).
* **Sistemas Externos Integrados:** SAP ERP (emisor del Código Oficial de Certificación contable de 10 dígitos para CECO).
* **Módulos Downstream Impactados:** Módulo de Gestión de Bolsas (`planobra_bolsa`), Tableros de Control de Obras y Liquidación Financiera.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **Definition of Ready (DoR):**
  - [x] Reglas de negocio catalogadas en SSOT (`RN-MAS-008`, `RN-MAS-010`, `RN-MAS-CRT-001`, `RN-MAS-COP-001`).
  - [x] Catálogo de mensajes de error unificado y desduplicado (`MSG-MAS-COP-001..015`, `MSG-MAS-SUC-009`).
  - [x] Nombres de controles UI estandarizados según nomenclatura Java/.NET.
* **Definition of Done (DoD):**
  - [x] Especificación funcional revisada y aprobada por el Product Owner del dominio Más Despliegue.
  - [x] Escenarios BDD Gherkin automatizados en suite de pruebas de aceptación (incluyendo escenario bolsa).
  - [x] Visor interactivo funcional generado y verificado.

