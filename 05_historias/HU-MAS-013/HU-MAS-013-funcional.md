---
id: HU-MAS-013
title: "Especificación Funcional: Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: 2026-11-11
---

# HU-MAS-013 -- Especificación Funcional: Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y QA Testers.  
> **Macroproceso:** `HL-134: Gestión de Órdenes de Compra CAPEX`  
> **Módulo:** Consola Administrativa → Orden de Compra → Atención Masiva → Anulación CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-ANUL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md)

---

## 1. Declaración de la Historia

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto de capital en Más Despliegue  
* **Quiero:** Descargar la plantilla oficial en Excel de anulación de Órdenes de Compra (OC), cargar el archivo con los expedientes desestimados comunicados por SAP ERP (Código de Solicitud y Orden de Compra de 10 dígitos), auditar en memoria la grilla previa de validaciones (verificando estado pendiente, unicidad de obra vinculada y ausencia de quiebres presupuestales), y confirmar la asignación masiva en lote  
* **Para:** Procesar de forma centralizada la baja formal de posiciones de compra canceladas en SAP, evitando desfases contables en proyectos de inversión CAPEX, liberando los expedientes administrativos de las obras móviles sin inducir estados inválidos (garantizando aislamiento de dominio sin transición a obra trunca) y registrando la auditoría transaccional requerida.

---

## 2. Necesidad y Contexto Operativo de Negocio

### 2.1 Contexto y Cadena de Valor
Durante la ejecución de proyectos de despliegue móvil financiados bajo gasto de capital (CAPEX), ciertas posiciones de compra son canceladas o desestimadas administrativamente en SAP ERP debido a replanteos técnicos, cancelaciones contractuales o ajustes en campo.

Para regularizar estas bajas en el sistema HubLean, se generan solicitudes de anulación de posición de OC en estado `PENDIENTE`. A través de la sub-consola administrativa de anulación masiva, el analista financiero de GETEC no requiere tramitar cada expediente de forma unitaria: importa el lote de anulaciones confirmado por SAP ERP, el sistema valida en memoria la integridad de cada registro y regulariza atómicamente el expediente administrativo de la obra.

```mermaid
flowchart LR
    A["Desestimación en SAP ERP<br>(Baja de Posición de Compra)"] --> B["Solicitud de Anulación<br>(Estado PENDIENTE)"]
    B --> C["Carga Masiva Excel<br>(Consola /upMasiOcAnul)"]
    C --> D["Pre-validación en Memoria<br>(Estado, Obra Única, Sin Quiebres)"]
    D --> E["Confirmación de Lote<br>(Solicitud ATENDIDO)"]
    E --> F["Expediente Regularizado<br>(Aislamiento Móvil: Sin Obra Trunca)"]
```

### 2.2 Premisas de Negocio y Aislamiento de Dominio
1. **Verificación de Solicitud y Estado:** Cada fila del archivo debe corresponder a una solicitud de anulación existente en el sistema en estado `PENDIENTE` vinculada a una única obra activa.
2. **Control de Quiebres Financieros (`RN-MAS-024`):** Ninguna solicitud con quiebre presupuestal activo puede ser atendida en lote.
3. **Aislamiento de Dominio Móvil (`RN-MAS-DOM-001`):** A diferencia del dominio de Red Fija, en Más Despliegue la anulación de una posición de compra **NO transiciona la obra hacia el estado de "Obra Trunca"**. La obra preserva su ciclo de vida operativo y únicamente se regulariza el estado de anulación de compra en su expediente administrativo.
4. **Garantía Transaccional e Idempotencia:** Si una solicitud ya fue atendida o cancelada previamente, el sistema la rechaza preventivamente en la grilla para evitar duplicidad de transacciones.

---

## 3. Matriz de Controles y Componentes de Pantalla

La interfaz sigue los lineamientos del design system corporativo en **Angular 18+** utilizando la convención estándar de nomenclatura Java/.NET:

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `lblTituloConsola` | Header / Título | No | Despliega el título: "Atención Masiva de Anulación de Orden de Compra CAPEX". | Encabezado principal con badge de dominio `Más Despliegue` y modalidad `CAPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick`. | Genera un archivo Excel preformateado de 2 columnas: `CODIGO SOLICITUD` y `ORDEN COMPRA`. Muestra spinner temporal. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor para la selección e importación del archivo Excel. | Valida en tiempo real que se haya seleccionado un archivo con extensión admitida (`.xls`, `.xlsx`) antes de habilitar la subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite arrastrar o examinar el archivo Excel del lote. Dispara evento `onChange`. | Restringe extensiones estrictamente a `.xls` y `.xlsx`, con tamaño máximo de $5\text{ MB}$. En caso de error, muestra mensaje y resalta el borde en rojo. |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y ejecuta la validación preliminar en memoria. Dispara `onClick`. | Se habilita únicamente al contar con un archivo válido. Bloquea reenvíos y muestra el spinner `spnProcesandoCarga`. |
| `spnProcesandoCarga` | Indicador Progreso | No | Notifica que el sistema está parseando y validando las filas. | Spinner giratorio que se superpone a la sección durante el procesamiento. |
| `pnlResumenLote` | Panel / Cards | No | Muestra métricas ejecutivas de la pre-validación. | Tres contadores: Total Registros (`lblTotalRegistros`), Conformes (`lblTotalValidos` en verde) y Observados (`lblTotalObservados` en rojo). |
| `tblPrevisualizacionAnulacion` | Grilla DataTable | **Sí** | Despliega el detalle fila por fila con el dictamen de validación. | Grilla interactiva con buscador rápido, paginación (10/25/50) y filtro por estado (`Todos`, `Solo Válidos`, `Solo Observados`). |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código de solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000789`). | Renderiza el texto de la columna 0 del archivo Excel. |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Visualiza el número de Orden de Compra (`ORDEN COMPRA`, 10 dígitos). | Renderiza el valor de la columna 1. |
| `bdgEstadoFila` | Badge Estado | **Sí** | Distintivo visual del estado de la fila. | Badge verde `OK` para filas conformes; badge rojo `ERROR` para filas inconsistentes. |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el resultado de validación o mensaje de error exacto. | Muestra "OK" o la causa específica del rechazo (ej. "SOLICITUD NO RECONOCIDA", "Tiene una solicitud en quiebre", "SOLICITUD ATENDIDA"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote conforme. Dispara `onClick`. | Habilitado únicamente si existen filas válidas (`lblTotalValidos > 0`). Si el lote tiene 0 registros válidos, permanece deshabilitado. |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados en memoria y limpia la pantalla. Dispara `onClick`. | Resetea la grilla, oculta el panel de resumen y limpia el selector de archivos. |
| `mdlConfirmacionProceso` | Modal Emergente | **Sí** | Diálogo de seguridad Poka-Yoke antes de persistir. | Despliega el mensaje `MSG-MAS-CNF-009` con el número total de solicitudes válidas que serán atendidas. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la atención en lote dentro del modal. | Cierra el diálogo e inicia la persistencia atómica en el sistema. |
| `btnCerrarModal` | Botón Acción | No | Cancela el modal de confirmación sin ejecutar cambios. | Cierra el diálogo manteniendo la grilla visible para revisión. |
| `tstNotificacion` | Toast Notificación | No | Despliega alertas flotantes de éxito o error. | Mensaje de éxito `MSG-MAS-SUC-007` con auto-cierre en 5 segundos o alertas de error de carga/sesión. |

### 3.2 Estructura Oficial de la Plantilla Excel (`solicitud_oc.xls`)
| Columna | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Regla de Negocio / Validación |
|:---:|---|---|---|---|
| **A (0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000789`) | Debe existir en el sistema en estado `PENDIENTE` de tipo anulación. |
| **B (1)** | `ORDEN COMPRA` | Numérico / Texto | Exactamente 10 dígitos | Número de Orden de Compra cuya posición es desestimada. |

---

## 4. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-024` (Unicidad y Control de Quiebres en Carga Masiva):** La atención de anulación exige que la solicitud exista con tipo anulación, se encuentre en estado `PENDIENTE`, esté asociada a una única obra y no registre quiebres presupuestales activos.
* **`RN-MAS-DOM-001` (Aislamiento Estricto de Dominio Móvil - Sin Obra Trunca):** En Más Despliegue, la atención de anulación de compra no deriva las obras al estado de Obra Trunca. La obra mantiene su estado operativo actual y únicamente regulariza la condición de anulación en su expediente administrativo.
* **`RN-GLO-001` (Auditoría Transaccional Inmutable):** Toda atención masiva registra usuario validador, fecha y hora de atención, y la trazabilidad del expediente.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El procesamiento del lote se ejecuta bajo aislamiento transaccional impidiendo dobles atenciones si la solicitud fue modificada concurrentemente.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las bajas de posiciones quedan formalizadas para su consolidación en reportes contables y sincronización con el módulo de auditoría de Más Despliegue.

---

## 5. Catálogo Oficial de Mensajería del Sistema

| Disparador / Condición de Negocio | Código Mensaje | Tipo | Texto Literal en Pantalla |
|---|---|:---:|---|
| Atención masiva exitosa | `MSG-MAS-SUC-007` | Éxito | "Operación exitosa: Se atendieron exitosamente {total_atendidas} solicitudes de anulación de Orden de Compra." |
| Confirmación antes de procesar | `MSG-MAS-CNF-009` | Confirmación | "¿Está seguro de procesar la atención de anulación de Orden de Compra para los {total_validos} registros válidos del lote?" |
| Solicitud no encontrada o no es anulación | `MSG-MAS-ANL-001` | Error Fila | "SOLICITUD NO RECONOCIDA" |
| Solicitud u obra con quiebre presupuestal | `MSG-MAS-ANL-002` | Error Fila | "Tiene una solicitud en quiebre" |
| Solicitud sin obra vinculada | `MSG-MAS-ANL-003` | Error Fila | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples obras vinculadas | `MSG-MAS-ANL-004` | Error Fila | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud de anulación ya atendida previamente | `MSG-MAS-ANL-005` | Error Fila | "SOLICITUD ATENDIDA" |
| Solicitud cancelada previamente | `MSG-MAS-ANL-006` | Error Fila | "SOLICITUD CANCELADA" |
| Falla al cargar archivo al servidor | `MSG-MAS-ANL-007` | Error Sistema | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Sesión de usuario expirada | `MSG-MAS-ANL-008` | Error Seguridad | "Su sesion expiro, porfavor vuelva a logearse." |
| Intento de procesar sin registros válidos | `MSG-MAS-ANL-009` | Advertencia | "No existen registros válidos en el archivo cargado para procesar." |

---

## 6. Flujo Operativo y Navegación E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga de Formato Oficial"]
        start_node(["🟢 Inicio: Analista GETEC accede a la consola"]) --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> download_xls["📥 Descarga de plantilla oficial 'solicitud_oc.xls' (2 columnas)"]
    end

    subgraph S2 ["2. Carga e Inspección Preliminar"]
        download_xls --> fill_data["📝 Analista completa datos de SAP (Código Solicitud, Orden Compra 10 dígitos)"]
        fill_data --> select_file["📂 Selecciona archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> show_spinner["⏳ Activa spinner 'spnProcesandoCarga'"]
    end

    subgraph S3 ["3. Reglas de Validación por Fila"]
        show_spinner --> parse_rows{"❓ Por cada fila leída del Excel"}
        parse_rows --> check_sol{"❓ ¿Solicitud existe y es tipo anulación?"}
        check_sol -- "No" --> err_not_found["❌ MSG-MAS-ANL-001: SOLICITUD NO RECONOCIDA"]
        check_sol -- "Sí" --> check_quiebre{"❓ ¿Registra quiebre presupuestal activo?"}
        check_quiebre -- "Sí" --> err_quiebre["❌ MSG-MAS-ANL-002: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_unique_obra{"❓ ¿Vinculada a un único Itemplan activo?"}
        check_unique_obra -- "No" --> err_link["❌ MSG-MAS-ANL-003 / 004: Sin Itemplan o más de 1"]
        check_unique_obra -- "Sí" --> check_status{"❓ ¿Solicitud en estado PENDIENTE?"}
        check_status -- "No" --> err_status["❌ MSG-MAS-ANL-005 / 006: Atendida o Cancelada"]
        check_status -- "Sí" --> row_ok["✅ Fila Aprobada: Badge verde OK"]
    end

    subgraph S4 ["4. Pre-visualización y Confirmación"]
        err_not_found --> show_grid["📊 Renderiza 'tblPrevisualizacionAnulacion' y 'pnlResumenLote'"]
        err_quiebre --> show_grid
        err_link --> show_grid
        err_status --> show_grid
        row_ok --> show_grid
        show_grid --> check_valid_count{"❓ ¿Existen filas válidas (lblTotalValidos > 0)?"}
        check_valid_count -- "No" --> lock_process["🔒 Botón 'btnProcesar' permanece deshabilitado"]
        check_valid_count -- "Sí" --> enable_process["🔓 Habilita 'btnProcesar' con total de válidos"]
        enable_process --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> open_modal["💬 Despliega diálogo modal 'mdlConfirmacionProceso'"]
        open_modal --> confirm_action{"❓ ¿Confirma en 'btnConfirmarModal'?"}
        confirm_action -- "No / Cerrar" --> keep_grid["Mantener grilla para revisión sin cambios"]
        confirm_action -- "Sí" --> execute_batch["⚙️ Procesamiento atómico del lote"]
        execute_batch --> update_records["📝 Actualiza solicitudes a ATENDIDO y regulariza expediente sin obra trunca"]
        update_records --> show_toast["🎉 Despliega 'tstNotificacion' con MSG-MAS-SUC-007"]
        show_toast --> end_node(["🔴 Fin: Lote de anulación atendido con éxito"])
    end
```

---

## 7. Prototipos y Experiencia de Usuario To-Be (Angular 18+)

### 7.1 Layout y Navegación
* **Estructura Modular:** Integrado en el módulo administrativo de Más Despliegue con componentes standalone y arquitectura basada en **Angular Signals**.
* **Breadcrumbs:** `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Anulación CAPEX`.
* **Panel Superior (Carga):**
  * Columna Izquierda: Instrucciones breves de uso y botón `btnDescargarFormato` para descargar la plantilla de 2 columnas.
  * Columna Derecha: Dropzone interactivo para arrastrar o examinar el archivo Excel (`fupArchivoExcel`) con botón `btnSubirArchivo`.
* **Panel Central (Auditoría):**
  * Tres tarjetas métricas (`pnlResumenLote`): Total Registros, Válidos (verde) y Observados (rojo).
  * Grilla reactiva `tblPrevisualizacionAnulacion` con paginación responsiva, ordenamiento y segmented control para alternar entre `Todos`, `Solo Válidos` y `Solo Observados`.
* **Barra de Acciones Inferior:**
  * Botón secundario `btnCancelarLote` (descarte) y botón primario `btnProcesar` mostrando la cantidad de registros conformes.

---

## 8. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-013 @smoke @happy_path
Escenario: Atención masiva conforme de solicitudes de anulación de Orden de Compra CAPEX
  Dado que el analista financiero con rol "ROLE_GETEC" está autenticado en la consola de Atención Masiva de Anulación OC
  Y existen solicitudes de anulación en estado "PENDIENTE" vinculadas a una única obra y sin quiebres presupuestales
  Cuando selecciona y sube un archivo Excel válido con los Códigos de Solicitud y Órdenes de Compra
  Entonces el sistema procesa el archivo en memoria y despliega la grilla de pre-visualización
  Y marca cada fila conforme con badge verde "OK"
  Y habilita el botón "btnProcesar" indicando la cantidad de registros válidos
  Cuando el analista pulsa "btnProcesar" y confirma la operación en el diálogo modal
  Entonces el sistema ejecuta la atención transaccional en lote
  Y actualiza las solicitudes a estado "ATENDIDO" con el usuario validador y fecha actual
  Y regulariza el expediente de la obra sin transicionar al estado de Obra Trunca (RN-MAS-DOM-001)
  Y emite la notificación toast de éxito MSG-MAS-SUC-007

@HU-MAS-013 @negative @validation
Escenario: Rechazo de fila en grilla por solicitud inexistente en el sistema
  Dado que el analista carga un archivo Excel donde una fila contiene un código de solicitud que no existe
  Cuando el sistema ejecuta la pre-validación en memoria
  Entonces la fila se resalta con badge rojo "ERROR"
  Y muestra en la columna Observación el mensaje "SOLICITUD NO RECONOCIDA" (MSG-MAS-ANL-001)
  Y excluye dicha fila del conjunto de registros aptos para persistencia

@HU-MAS-013 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una de las solicitudes cargadas registra un quiebre presupuestal activo
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge rojo "ERROR"
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-ANL-002)
  Y descuenta el registro del contador de filas procesables

@HU-MAS-013 @negative @business_rule
Escenario: Rechazo de fila por solicitud de anulación ya atendida previamente
  Dado que una solicitud de anulación ya fue procesada y atendida con anterioridad
  Cuando el sistema evalúa la fila contra la base de datos
  Entonces marca la fila con badge rojo "ERROR"
  Y muestra en la columna Observación el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-ANL-005)
  Y no permite su reprocesamiento en el lote

@HU-MAS-013 @negative @validation
Escenario: Bloqueo de procesamiento cuando el lote no contiene ningún registro válido
  Dado que el analista sube un archivo donde la totalidad de filas presentan observaciones
  Cuando finaliza el análisis en memoria
  Entonces el contador de válidos muestra 0
  Y el botón "btnProcesar" permanece deshabilitado
  Y si se intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar." (MSG-MAS-ANL-009)

@HU-MAS-013 @alternative @cancel
Escenario: Descarte del lote analizado sin guardar cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla y el selector de archivos sin alterar ningún registro en el sistema
```

---

## 9. Evidencias Visuales y Referencias As-Is

* **Consola Legacy de Origen:**
  * Ruta funcional: `/upMasiOcAnul` (`controllers/cf_certificacion/C_registro_oc_solicitud_masivo_anul.php` y vista `v_registro_oc_solicitud_masivo_anul.php`).
  * Estructura funcional: Sub-consola gemela de `/upMasiOc` adaptada a la importación y atención de bajas contractuales de 2 columnas (`CODIGO SOLICITUD` y `ORDEN COMPRA`).
  * En la arquitectura Target To-Be, se implementa bajo componentes modernos en Angular 18+ eliminando dependencias de scripts PHP legacy.

---

## 10. Dependencias, Precondiciones y Quality Gates Funcionales

### 10.1 Dependencias del Ecosistema
* **Antecesores Inmediatos:**
  * `HU-MAS-010`: Atención masiva de creación de OC (generación original de compromisos de compra).
  * `HU-MAS-021` / `HU-MAS-053`: Consolas de gestión de solicitudes donde se solicita la anulación de la posición.
* **Sucesores Inmediatos:**
  * Reportes contables downstream y auditoría de liquidación financiera de proyectos móviles.

### 10.2 Quality Gates de Aceptación Funcional (DoR / DoD)
- [x] Reglas de negocio catalogadas y validadas contra el SSOT (`RN-MAS-024`, `RN-MAS-DOM-001`, `RN-GLO-001..003`).
- [x] Mensajería oficial unificada y catalogada en la matriz de respuestas (`MSG-MAS-SUC-007`, `MSG-MAS-ANL-001..009`, `MSG-MAS-CNF-009`).
- [x] Cero menciones a tablas, DDL o entidades SQL en este documento funcional.
- [x] Criterios de aceptación BDD redactados en formato Gherkin cubriendo casos Happy Path, errores de validación y cancelación.

