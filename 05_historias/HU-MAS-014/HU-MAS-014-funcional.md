---
id: HU-MAS-014
title: "Atención Masiva en Lote de Certificación de Orden de Compra CAPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-012
applicable_business_rules:
  - RN-MAS-008
  - RN-MAS-CRT-001
  - RN-MAS-CRT-002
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

# HU-MAS-014 -- Atención Masiva en Lote de Certificación de Orden de Compra CAPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con facultades de control y cierre contable en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial en formato Excel (de 2 columnas: Código de Solicitud y Código Oficial de Certificación), cargar el archivo completado con los códigos contables de 10 dígitos emitidos por SAP ERP, pre-visualizar en memoria los resultados de validación fila por fila (verificando longitud estricta de 10 dígitos, sustentación con firmas digitales completas del acta, ausencia de quiebres presupuestales y unicidad de obra) y confirmar la persistencia atómica en lote.
* **Para:** Consolidar el cierre financiero de las obras móviles con financiamiento de capital (CAPEX), garantizando que ninguna obra sea certificada sin el respaldo íntegro de firmas del Acta de Certificación (`RN-MAS-008`), transicionando las obras al estado definitivo `CERTIFICADO` e imputando de forma inmutable el código contable de 10 dígitos para fines de auditoría y liquidación económica downstream.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En el flujo operativo de Más Despliegue, una vez validada la obra y suscritas las firmas digitales del Acta de Certificación, la solicitud pasa a estado PENDIENTE. El área financiera de GETEC gestiona el registro ante SAP ERP, el cual genera un Código Oficial de Certificación contable de exactamente 10 dígitos numéricos. Mediante esta consola especializada, el operador importa masivamente los códigos emitidos, cierra las solicitudes y transiciona las obras de forma atómica a `CERTIFICADO`.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título: "Atención Masiva de Certificación de Orden de Compra CAPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria del archivo modelo de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`). Muestra spinner mientras se genera el archivo. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor de selección y subida del lote. | Valida la presencia de archivo y extensión admitida antes de habilitar el botón de subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las certificaciones. Dispara evento `onChange`. | Acepta exclusivamente extensiones `.xls` y `.xlsx`, con tamaño máximo de $5\text{ MB}$. En caso de error muestra alerta inline y resetea el control. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Transfiere el archivo al servidor para su análisis en memoria. Dispara evento `onClick`. | Se habilita únicamente con un archivo válido cargado. Muestra spinner "Analizando lote..." y bloquea re-envíos concurrentes. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa al usuario que el backend está validando las filas del archivo en memoria. | Se activa reactivamente durante la petición Ajax y se oculta al renderizar la grilla. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas de pre-validación del lote analizado. | Despliega 3 tarjetas reactivas: Total Registros (`lblTotalRegistros`), Registros Conformes (`lblTotalValidos` con badge verde) e Inconsistencias (`lblTotalObservados` con badge rojo). |
| `tblPrevisualizacionCertificacion` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, búsqueda rápida y filtro por estado (Todos, Solo Válidos, Solo Observados). |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de solicitud extraído del archivo (ej. `SOC-2026-000999`). | Renderiza el texto de la columna 0. |
| `lblColCodigoCertificacion` | Columna Grilla | **Sí** | Muestra el Código Oficial de Certificación contable de 10 dígitos (ej. `1000123456`). | Renderiza el valor de la columna 1. Resalta en rojo si no cumple la regla de 10 dígitos numéricos. |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `APROBADO / OK` para conformes; badge rojo `RECHAZADO / ERROR` para inconsistencias. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra "OK" en conformes o el mensaje oficial (ej. "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS", "SOLICITUD EN ESPERA DE ACTA", "Tiene una solicitud en quiebre"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las filas válidas. Dispara evento `onClick`. | Habilitado únicamente si existen registros conformes (`lblTotalValidos > 0`). Si no hay registros válidos, permanece deshabilitado. Abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el formulario de carga. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el mensaje de confirmación `MSG-MAS-CNF-010` indicando la cantidad de registros válidos a procesar. Bloquea el fondo. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa el bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-008` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-008` (Sincronización Obligatoria entre Firmas y Certificación):** Para certificar una obra en lote se requiere que la solicitud de certificación se encuentre en estado `PENDIENTE`, lo cual garantiza que el Acta de Certificación cuenta con el 100% de las firmas digitales suscritas y aprobadas. Si la solicitud se encuentra en espera de firmas (estado `EN ESPERA DE ACTA`), es rechazada preventivamente con el mensaje `MSG-MAS-CRT-004`.
* **`RN-MAS-CRT-001` (Validación Sintáctica de Código Contable de 10 Dígitos):** El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos. Cualquier valor con letras, símbolos o longitud distinta a 10 dígitos es rechazado con `MSG-MAS-CRT-001`.
* **`RN-MAS-CRT-002` (Transición Definitiva de Obra a CERTIFICADO):** Al confirmarse la atención masiva, el sistema transiciona de forma atómica la obra al estado final `CERTIFICADO`, registra el código contable de certificación, fija la fecha de certificación actual y marca la certificación como atendida.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención exitosa registra el usuario validador, fecha y hora de atención, código contable y trazabilidad histórica.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El procesamiento por lote se ejecuta bajo aislamiento transaccional para impedir dobles certificaciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes financieros y tableros analíticos.

### 3.2 Mensajería Oficial del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-008`: `"Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de certificación y las obras transicionaron a estado CERTIFICADO."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-CRT-001`: `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"`
  * `MSG-MAS-CRT-002`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-CRT-003`: `"Tiene una solicitud en quiebre"`
  * `MSG-MAS-CRT-004`: `"SOLICITUD EN ESPERA DE ACTA"`
  * `MSG-MAS-CRT-005`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-CRT-006`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
  * `MSG-MAS-CRT-007`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-CRT-008`: `"SOLICITUD CANCELADA"`
  * `MSG-MAS-CRT-011`: `"No existen registros válidos en el archivo cargado para procesar."`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-CRT-009`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-CRT-010`: `"Su sesion expiro, porfavor vuelva a logearse."`
* **Confirmación Transaccional:**
  * `MSG-MAS-CNF-010`: `"¿Está seguro de procesar la atención de certificación para los {total_validos} registros válidos del lote?"`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola de Certificación"]) --> check_auth{"¿Usuario cuenta con rol ROLE_GETEC?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: Acceso denegado"]
        check_auth -- "Sí" --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> get_template["📥 Descarga de solicitud_oc.xls (2 columnas)"]
        get_template --> fill_excel["📝 Completar Códigos de Solicitud y Certificación (10 dígitos)"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        fill_excel --> select_file["📂 Cargar archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> parse_mem["⚙️ Parsear archivo en memoria y validar filas"]
    end

    subgraph S3 ["3. Validación de Negocio por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_code_len{"¿Código numérico de exactamente 10 dígitos?"}
        check_code_len -- "No" --> mark_err_code["❌ Fila Observada: MSG-MAS-CRT-001 (Código inválido)"]
        check_code_len -- "Sí" --> check_sol_exists{"¿Solicitud existe en sistema?"}
        check_sol_exists -- "No" --> mark_err_sol["❌ Fila Observada: MSG-MAS-CRT-002 (No reconocida)"]
        check_sol_exists -- "Sí" --> check_quiebre{"¿Obra registra quiebre activo?"}
        check_quiebre -- "Sí" --> mark_err_quiebre["❌ Fila Observada: MSG-MAS-CRT-003 (En quiebre)"]
        check_quiebre -- "No" --> check_estado_sol{"¿Solicitud en PENDIENTE y con 1 obra vinculada?"}
        check_estado_sol -- "No (En Espera Acta)" --> mark_err_acta["❌ Fila Observada: MSG-MAS-CRT-004 (Espera acta)"]
        check_estado_sol -- "No (Otro)" --> mark_err_estado["❌ Fila Observada: Solicitud atendida o cancelada"]
        check_estado_sol -- "Sí" --> mark_ok["✅ Fila Conforme: Dictamen OK"]
    end

    subgraph S4 ["4. Pre-visualización y Persistencia Atómica"]
        mark_err_code --> render_grid["📊 Renderizar 'tblPrevisualizacionCertificacion'"]
        mark_err_sol --> render_grid
        mark_err_quiebre --> render_grid
        mark_err_acta --> render_grid
        mark_err_estado --> render_grid
        mark_ok --> render_grid
        render_grid --> check_has_valid{"¿Existen filas válidas en el lote?"}
        check_has_valid -- "No" --> btn_disabled["⚠️ Botón 'btnProcesar' permanece deshabilitado"]
        check_has_valid -- "Sí" --> btn_enabled["✅ Habilitar 'btnProcesar' con conteo de registros"]
        btn_enabled --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> show_modal["📋 Abrir 'mdlConfirmacionProceso' con MSG-MAS-CNF-010"]
        show_modal --> confirm_modal{"¿Confirmar procesamiento?"}
        confirm_modal -- "No" --> close_modal["Cerrar diálogo y volver a grilla"]
        confirm_modal -- "Sí" --> execute_batch["💾 Ejecutar persistencia atómica por lote"]
        execute_batch --> update_records["📝 Actualizar solicitudes a ATENDIDO y obras a CERTIFICADO"]
        update_records --> show_success(["🔴 Fin: Desplegar Toast MSG-MAS-SUC-008 y resetear formulario"])
    end
```

---

## 5. Prototipos y Estados de Interfaz To-Be (Angular 18+)

### 5.1 Arquitectura del Componente
* **Componente:** `AtencionMasivaCertificacionOcComponent` (Standalone Component).
* **Ruta:** `/mas-despliegue/administrativo/atencion-masiva-certificacion-oc-capex`.
* **Guard:** `PermissionGuard` verificando scope `mas_despliegue:orden_compra:atender_certificacion`.
* **Gestión de Estado Reactivo (Angular Signals):**
  * `archivoSeleccionado = signal<File | null>(null)`: Archivo Excel cargado por el usuario.
  * `estadoLote = signal<'INICIAL' | 'ANALIZANDO' | 'VALIDADO' | 'PROCESANDO'>('INICIAL')`: Máquina de estados visual.
  * `resumenLote = signal<ResumenLoteDTO | null>(null)`: Totales (total, válidos, observados).
  * `filasPrevisualizacion = signal<FilaPrevisualizacionDTO[]>([])`: Lista reactiva para la grilla.
  * `filtroSeleccionado = signal<'TODOS' | 'VALIDOS' | 'OBSERVADOS'>('TODOS')`: Filtro de grilla.

### 5.2 Estructura Visual To-Be
1. **Encabezado y Breadcrumbs:** Navegación jerárquica con badge identificador de dominio y tipo de presupuesto (CAPEX).
2. **Panel de Gestión de Archivo (Split Layout):**
   * *Sección Izquierda:* Guía de usuario, requisitos de formato (código contable de exactamente 10 dígitos) y botón de acción para descarga de plantilla `btnDescargarFormato`.
   * *Sección Derecha:* Dropzone interactivo para `fupArchivoExcel` con soporte drag-and-drop y botón primario `btnSubirArchivo`.
3. **Panel de Resultados (Condicional):**
   * *Tarjetas Métricas:* Total procesado, registros conformes (resaltados en verde) e inconsistencias (resaltadas en rojo).
   * *Grilla Interactiva:* Tabla con paginación, búsqueda instantánea y botones segmentados para alternar entre registros conformes y observados.
4. **Barra de Acciones Inferior:** Botón secundario para descartar el lote `btnCancelarLote` y botón transaccional principal `btnProcesar` con badge reactivo que refleja la cantidad de registros conformes.

---

## 6. Escenarios Operativos y Casos de Uso Funcionales

* **Caso 1: Cierre financiero conforme de lote masivo:** El analista descarga la plantilla, ingresa 50 solicitudes con sus respectivos códigos de certificación de 10 dígitos emitidos por SAP ERP. Al subir el archivo, el sistema confirma que el 100% de las solicitudes están en estado PENDIENTE con actas firmadas y sin quiebres. La grilla muestra 50 registros en verde (OK), el analista confirma en el modal y el sistema transiciona las 50 obras a CERTIFICADO.
* **Caso 2: Lote mixto con observaciones por firmas incompletas y códigos inválidos:** El archivo contiene 40 registros, de los cuales 30 cumplen todos los requisitos, 5 tienen códigos de 8 dígitos y 5 corresponden a solicitudes con firmas de acta incompletas (EN ESPERA DE ACTA). El sistema muestra 30 filas válidas y 10 observadas con sus mensajes respectivos. El analista puede pulsar `btnProcesar` para certificar exclusivamente las 30 obras válidas, descartando las observadas para regularización posterior.
* **Caso 3: Bloqueo total por lote sin registros válidos:** El analista sube por error un archivo con códigos alfabéticos o solicitudes inexistentes. El sistema evalúa el lote, asigna contador de válidos en 0 y mantiene el botón `btnProcesar` bloqueado, evitando cualquier impacto en la base de datos.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-014 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra CAPEX
  Dado que el analista financiero con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion" está autenticado en el sistema
  Y existen solicitudes de certificación en estado "PENDIENTE" con actas de certificación suscritas al 100% (RN-MAS-008)
  Cuando el usuario sube un archivo Excel válido con códigos de certificación de exactamente 10 dígitos
  Entonces el sistema procesa el archivo en memoria y renderiza la grilla "tblPrevisualizacionCertificacion"
  Y visualiza el contador de registros válidos y habilita el botón "btnProcesar"
  Cuando el usuario pulsa "btnProcesar" y confirma la acción en "mdlConfirmacionProceso"
  Entonces las solicitudes transicionan a estado "ATENDIDO", las obras a "CERTIFICADO" y se muestra el toast con "MSG-MAS-SUC-008"

@HU-MAS-014 @negative @validation
Escenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Dado que el archivo cargado contiene una fila con un código de certificación de 9 dígitos ("123456789")
  Cuando el sistema evalúa la fila
  Entonces la marca con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-CRT-001)

@HU-MAS-014 @negative @business_rule
Escenario: Rechazo de fila por solicitud en espera de firmas digitales de acta
  Dado que una de las solicitudes se encuentra en estado "EN ESPERA DE ACTA" por firmas pendientes en el acta
  Cuando el sistema ejecuta la validación aplicando la regla "RN-MAS-008"
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-CRT-004)

@HU-MAS-014 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes registra un quiebre presupuestal activo
  Cuando el sistema analiza la fila en la pre-validación
  Entonces marca la fila con badge "ERROR" en color rojo
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRT-003)

@HU-MAS-014 @negative @validation
Escenario: Bloqueo de procesamiento para lotes sin registros aptos
  Dado que el archivo cargado posee el 100% de filas con inconsistencias
  Cuando culmina el análisis preliminar
  Entonces el contador de válidos se visualiza en 0 y el botón "btnProcesar" permanece deshabilitado

@HU-MAS-014 @alternative @cancel
Escenario: Cancelación y descarte del lote sin persistir cambios
  Dado que el analista visualiza la grilla con los resultados del análisis
  Cuando pulsa el botón "btnCancelarLote"
  Entonces el sistema limpia los datos temporales en memoria, resetea el formulario y no efectúa cambios en las obras
```

---

## 8. Evidencias Visuales y Referencias de Diseño

> **Lineamiento Arquitectural Docs-as-Code:** Conforme a las directivas vigentes, se omiten capturas de pantalla legacy para evitar contaminación estética con interfaces obsoletas. El comportamiento visual y responsivo se encuentra detallado exhaustivamente en las Secciones 2, 4 y 5 mediante especificaciones de componentes y diagramas nativos.

---

## 9. Dependencias, Precondiciones y Matriz de Impacto

* **Precondición Inmediata:** `HU-MAS-012` (Validación y Creación de Solicitud de Certificación de Orden de Compra CAPEX).
* **Dependencia Transversal:** Módulo de Firmas Digitales de Actas de Certificación (`HL-119` / `RN-MAS-007` / `RN-MAS-015`), garantizando la suscripción íntegra jerárquica de firmas antes de permitir la atención en lote (`RN-MAS-008`).
* **Sistemas Externos Integrados:** SAP ERP (emisor del Código Oficial de Certificación contable de 10 dígitos).
* **Módulos Downstream Impactados:** Tableros de Control de Obras y Liquidación Financiera (reconocen el estado `CERTIFICADO` y el código contable para el cierre contable anual).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **Definition of Ready (DoR):**
  - [x] Reglas de negocio catalogadas en SSOT (`RN-MAS-008`, `RN-MAS-CRT-001`, `RN-MAS-CRT-002`).
  - [x] Catálogo de mensajes de error unificado y desduplicado (`MSG-MAS-CRT-001..011`, `MSG-MAS-SUC-008`).
  - [x] Nombres de controles UI estandarizados según nomenclatura Java/.NET.
* **Definition of Done (DoD):**
  - [x] Especificación funcional revisada y aprobada por el Product Owner del dominio Más Despliegue.
  - [x] Escenarios BDD Gherkin automatizados en suite de pruebas de aceptación.
  - [x] Visor interactivo funcional generado y verificado.

