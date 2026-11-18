---
id: HU-MAS-010
title: "Especificación Funcional: Atención Masiva en Lote de Creación de Orden de Compra CAPEX"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-11-18
---

# HU-MAS-010 -- Especificación Funcional: Atención Masiva en Lote de Creación de Orden de Compra CAPEX

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y QA Testers.  
> **Macroproceso:** `HL-115: Gestión de Solicitudes y Órdenes de Compra CAPEX`  
> **Módulo:** Consola Administrativa → Orden de Compra → Atención Masiva → Creación CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-MAS-CRE`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md)

---

## 1. Declaración de la Historia

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto de capital en Más Despliegue  
* **Quiero:** Descargar la plantilla oficial en Excel de creación de Órdenes de Compra (OC), cargar el archivo completado con los datos emitidos por SAP ERP (Solicitud, Cesta, Orden de Compra de 10 dígitos y Costo SAP), pre-visualizar y auditar en pantalla la validación en memoria de cada fila (evaluando tolerancia de costo $\le \text{S/ } 1.00$ en PEN o exención en USD, unicidad de OC, ausencia de quiebres y estado pendiente), y confirmar la asignación masiva en lote  
* **Para:** Sincronizar de forma rápida y segura los compromisos financieros de SAP ERP en HubLean, evitar discrepancias de cálculo o digitación, fijar la posición ordinal invariable `1` (`RN-MAS-016`), transicionar automáticamente las obras de `PDT. OC` al estado operativo **`EN OBRA`** y habilitar a las Empresas Colaboradoras (EECC) para el despliegue físico y posterior liquidación.

---

## 2. Necesidad y Contexto Operativo de Negocio

### 2.1 Contexto y Cadena de Valor
En el modelo operativo de Más Despliegue (+Despliegue), una vez que la cotización de mano de obra de una obra móvil es aprobada (`HU-MAS-009`), el sistema genera automáticamente una solicitud de creación de Orden de Compra en estado `PENDIENTE` y la obra queda a la espera de fondos en estado `PDT. OC`.

El equipo de **GETEC (Gestión Económica / Finanzas)** gestiona de forma centralizada las compras en SAP ERP (módulos MM/FI), donde se generan las Cestas presupuestales y los números oficiales de Orden de Compra. Mediante esta sub-consola administrativa, el analista financiero no requiere atender obra por obra de manera manual: descarga la plantilla oficial, importa el reporte masivo de SAP y el sistema ejecuta de forma atómica todas las reglas de consistencia financiera.

```mermaid
flowchart LR
    A["Aprobación de Cotización<br>(Obra en PDT. OC)"] --> B["Tramitación en SAP ERP<br>(Emisión de Cesta y OC)"]
    B --> C["Carga Masiva Excel<br>(Consola /upMasiOc)"]
    C --> D["Pre-validación en Memoria<br>(Tolerancia S/ 1.00, Unicidad)"]
    D --> E["Confirmación de Lote<br>(Estado EN OBRA)"]
    E --> F["Ejecución Física Contrata<br>(Inicio Trabajos en Campo)"]
```

### 2.2 Premisas de Negocio
1. **Verificación de Existencia y Estado:** Cada registro del archivo debe corresponder a una solicitud existente en estado `PENDIENTE` asociada a una única obra en estado `PDT. OC`.
2. **Tolerancia Contable (`RN-MAS-023`):** Para obras en moneda nacional (`PEN`), la diferencia entre el costo registrado en web y el reportado por SAP no debe exceder S/ 1.00. Para obras pactadas en moneda extranjera (`USD`), no se aplica esta restricción para absorber variaciones cambiarias.
3. **Control de Quiebres Financieros (`RN-MAS-024`):** Ninguna solicitud con quiebre presupuestal activo puede ser atendida en lote.
4. **Garantía de Unicidad de OC (`RN-MAS-024`):** El número de Orden de Compra (de exactamente 10 dígitos) no debe estar registrado en ninguna otra obra del sistema.
5. **Transición Operativa Inmediata:** Al procesarse el lote, la obra transita directamente a **`EN OBRA`**, la posición se fija en `1` (`RN-MAS-016`) y se aprueban las posiciones de trabajo de mano de obra.

---

## 3. Matriz de Controles y Componentes de Pantalla

La interfaz sigue los lineamientos de arquitectura moderna en **Angular 18+** utilizando la convención estándar de nomenclatura Java/.NET:

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `lblTituloConsola` | Header / Título | No | Despliega el título: "Atención Masiva de Creación de Orden de Compra CAPEX". | Encabezado principal con badge visual de dominio `Más Despliegue` y modalidad `CAPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla oficial en Excel (`solicitud_oc.xls`). Dispara evento `onClick`. | Genera un archivo Excel preformateado de 4 columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`. Muestra spinner temporal. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor para la selección e importación del archivo Excel. | Valida en tiempo real que se haya seleccionado un archivo con extensión admitida (`.xls`, `.xlsx`) antes de habilitar la subida. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite arrastrar o examinar el archivo Excel del lote. Dispara evento `onChange`. | Restringe extensiones estrictamente a `.xls` y `.xlsx`, con tamaño máximo de $5\text{ MB}$. En caso de error, muestra mensaje y resalta el borde en rojo. |
| `btnSubirArchivo` | Botón Acción | **Sí** | Sube el archivo y ejecuta la validación preliminar en memoria. Dispara `onClick`. | Se habilita únicamente al contar con un archivo válido. Bloquea reenvíos y muestra el spinner `spnProcesandoCarga`. |
| `spnProcesandoCarga` | Indicador Progreso | No | Notifica que el sistema está parseando y validando las filas. | Spinner giratorio que se superpone a la sección durante el procesamiento. |
| `pnlResumenLote` | Panel / Cards | No | Muestra métricas ejecutivas de la pre-validación. | Tres contadores: Total Registros (`lblTotalRegistros`), Conformes (`lblTotalValidos` en verde) y Observados (`lblTotalObservados` en rojo). |
| `tblPrevisualizacionCreacionOc` | Grilla DataTable | **Sí** | Despliega el detalle fila por fila con el dictamen de validación. | Grilla interactiva con buscador rápido, paginación (10/25/50) y filtro por estado (`Todos`, `Solo Válidos`, `Solo Observados`). |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Visualiza el código de solicitud (`CODIGO SOLICITUD`, ej. `SOC-2026-000123`). | Renderiza el texto de la columna 0 del archivo Excel. |
| `lblColCesta` | Columna Grilla | **Sí** | Visualiza la Cesta presupuestal asignada en SAP (`CESTA`). | Renderiza el código alfanumérico de la columna 1. |
| `lblColOrdenCompra` | Columna Grilla | **Sí** | Visualiza el número de Orden de Compra (`ORDEN COMPRA`, 10 dígitos). | Renderiza el valor de la columna 2. Resalta en rojo si ya existe en otra obra (`RN-MAS-024`). |
| `lblColCostoSap` | Columna Grilla | **Sí** | Visualiza el monto de compra (`COSTO SAP`, ej. `12500.50`). | Renderiza el valor decimal de la columna 3. Resalta en rojo si excede la tolerancia de S/ 1.00 (`RN-MAS-023`). |
| `bdgEstadoFila` | Badge Estado | **Sí** | Distintivo visual del estado de la fila. | Badge verde `OK` para filas conformes; badge rojo `ERROR` para filas inconsistentes. |
| `lblColObservacion` | Columna Grilla | **Sí** | Muestra el resultado de validación o mensaje de error exacto. | Muestra "OK" o la causa específica del rechazo (ej. "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO"). |
| `btnProcesar` | Botón Transaccional | **Sí** | Abre el diálogo de confirmación y procesa el lote conforme. Dispara `onClick`. | Habilitado únicamente si existen filas válidas (`lblTotalValidos > 0`). Si el lote tiene 0 registros válidos, permanece deshabilitado. |
| `btnCancelarLote` | Botón Acción | No | Descarta los resultados en memoria y limpia la pantalla. Dispara `onClick`. | Resetea la grilla, oculta el panel de resumen y limpia el selector de archivos. |
| `mdlConfirmacionProceso` | Modal Emergente | **Sí** | Diálogo de seguridad Poka-Yoke antes de persistir. | Despliega el mensaje `MSG-MAS-CNF-004` con el número total de obras que pasarán a `EN OBRA`. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la atención en lote dentro del modal. | Cierra el diálogo e inicia la persistencia atómica en el sistema. |
| `btnCerrarModal` | Botón Acción | No | Cancela el modal de confirmación sin ejecutar cambios. | Cierra el diálogo manteniendo la grilla visible para revisión. |
| `tstNotificacion` | Toast Notificación | No | Despliega alertas flotantes de éxito o error. | Mensaje de éxito `MSG-MAS-SUC-004` con auto-cierre en 5 segundos o alertas de error de carga/sesión. |

### 3.3 Estructura Oficial de la Plantilla Excel (`solicitud_oc.xls`)
| Columna | Encabezado Oficial | Tipo de Dato | Formato / Longitud | Regla de Negocio / Validación |
|:---:|---|---|---|---|
| **A (0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000123`) | Debe existir en el sistema en estado `PENDIENTE` vinculada a una única obra. |
| **B (1)** | `CESTA` | Alfanumérico | Hasta 20 caracteres | Código de Cesta presupuestal asignado en SAP ERP. |
| **C (2)** | `ORDEN COMPRA` | Numérico / Texto | Exactamente 10 dígitos | Número de OC emitido en SAP. Debe ser único en el sistema (`RN-MAS-024`). |
| **D (3)** | `COSTO SAP` | Decimal | Formato decimal `12,2` (ej. `12500.50`) | Costo contractual de la OC. Se valida tolerancia $\le \text{S/ } 1.00$ respecto a web (`RN-MAS-023`). |

---

## 4. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC):** Todo registro del archivo Excel debe aportar de forma obligatoria los cuatro campos: Código de Solicitud, Cesta, Orden de Compra y Costo SAP ($> 0$).
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** La atención de creación de OC fija siempre de forma invariable la posición ordinal `1` para el registro de la obra y sus órdenes de compra.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera):** Para solicitudes en moneda nacional (`PEN`), la diferencia absoluta entre el costo unitario de mano de obra en web y el costo SAP no debe superar S/ 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ PEN). Las solicitudes contratadas en dólares americanos (`USD`) quedan automáticamente exentas de este control.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Carga Masiva):** La Orden de Compra debe ser estrictamente única en el sistema, la solicitud debe encontrarse en estado `PENDIENTE` y la obra no debe registrar quiebres presupuestales activos. Al procesarse, la obra transita automáticamente al estado **`EN OBRA`**.
* **`RN-GLO-001` (Auditoría Transaccional Inmutable):** Toda atención exitosa registra el usuario que valida, fecha y hora del procesamiento, y la bitácora de auditoría histórica de la obra.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo):** El procesamiento del lote previene que dos usuarios atiendan concurrentemente la misma solicitud.
* **`RN-GLO-003` (Integración Asíncrona con Sites Inventory):** Sincronización automática con Sites Inventory cuando la obra involucre desmontaje de equipamiento o baja de sitio al transitar a `EN OBRA`.

---

## 5. Catálogo Oficial de Mensajería del Sistema

| Disparador / Condición de Negocio | Código Mensaje | Tipo | Texto Literal en Pantalla |
|---|---|:---:|---|
| Asignación masiva exitosa | `MSG-MAS-SUC-004` | Éxito | "Se asignaron exitosamente las Órdenes de Compra a {total_atendidas} obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA." |
| Confirmación antes de procesar | `MSG-MAS-CNF-004` | Confirmación | "¿Está seguro de que desea asignar la Orden de Compra a las {total_obras} obras válidas procesadas?" |
| Solicitud no encontrada o no es creación | `MSG-MAS-CRE-001` | Error Fila | "SOLICITUD NO RECONOCIDA" |
| Solicitud u obra con quiebre presupuestal | `MSG-MAS-CRE-002` | Error Fila | "Tiene una solicitud en quiebre" |
| Discrepancia de costo $> \text{S/ } 1.00$ | `MSG-MAS-CRE-003` | Error Fila | "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO" |
| Orden de Compra ya existe en otra obra | `MSG-MAS-CRE-004` | Error Fila | "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" |
| Solicitud sin obra vinculada | `MSG-MAS-CRE-005` | Error Fila | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples obras vinculadas | `MSG-MAS-CRE-006` | Error Fila | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud ya atendida previamente | `MSG-MAS-CRE-007` | Error Fila | "SOLICITUD ATENDIDA" |
| Solicitud cancelada previamente | `MSG-MAS-CRE-008` | Error Fila | "SOLICITUD CANCELADA" |
| Falla al cargar archivo al servidor | `MSG-MAS-CRE-009` | Error Sistema | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Sesión de usuario expirada | `MSG-MAS-CRE-010` | Error Seguridad | "Su sesion expiro, porfavor vuelva a logearse." |
| Intento de procesar sin registros conformes | `MSG-MAS-CRE-011` | Advertencia | "No existen registros válidos en el archivo cargado para procesar." |

---

## 6. Flujo Operativo y Navegación E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga de Formato Oficial"]
        start_node(["🟢 Inicio: Analista GETEC accede a la consola"]) --> click_download["👆 Clic en 'btnDescargarFormato'"]
        click_download --> download_xls["📥 Descarga de plantilla oficial 'solicitud_oc.xls'"]
    end

    subgraph S2 ["2. Carga e Inspección Preliminar"]
        download_xls --> fill_data["📝 Analista completa datos de SAP (Solicitud, Cesta, OC 10 dígitos, Costo SAP)"]
        fill_data --> select_file["📂 Selecciona archivo en 'fupArchivoExcel'"]
        select_file --> click_upload["👆 Clic en 'btnSubirArchivo'"]
        click_upload --> show_spinner["⏳ Activa spinner 'spnProcesandoCarga'"]
    end

    subgraph S3 ["3. Reglas de Validación por Fila"]
        show_spinner --> parse_rows{"❓ Por cada fila leída del Excel"}
        parse_rows --> check_sol{"❓ ¿Solicitud existe y es tipo creación?"}
        check_sol -- "No" --> err_not_found["❌ MSG-MAS-CRE-001: SOLICITUD NO RECONOCIDA"]
        check_sol -- "Sí" --> check_quiebre{"❓ ¿Registra quiebre presupuestal activo?"}
        check_quiebre -- "Sí" --> err_quiebre["❌ MSG-MAS-CRE-002: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_currency{"❓ ¿Moneda de la obra es USD?"}
        check_currency -- "Sí" --> skip_tolerance["✅ Exención de tolerancia cambiaria (RN-MAS-023)"]
        check_currency -- "No" --> check_tolerance{"❓ ¿Diferencia |Costo Web - Costo SAP| <= S/ 1.00?"}
        check_tolerance -- "No" --> err_cost["❌ MSG-MAS-CRE-003: LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO"]
        check_tolerance -- "Sí" --> check_unique_oc
        skip_tolerance --> check_unique_oc{"❓ ¿OC ya existe en otra obra del sistema?"}
        check_unique_oc -- "Sí" --> err_dup_oc["❌ MSG-MAS-CRE-004: LA OC YA SE ENCUENTRA EN UN ITEMPLAN"]
        check_unique_oc -- "No" --> check_status{"❓ ¿Solicitud en estado PENDIENTE?"}
        check_status -- "No" --> err_status["❌ MSG-MAS-CRE-007 / 008: Solicitud atendida o cancelada"]
        check_status -- "Sí" --> row_ok["✅ Fila Aprobada: Badge verde OK"]
    end

    subgraph S4 ["4. Pre-visualización y Confirmación"]
        err_not_found --> show_grid["📊 Renderiza 'tblPrevisualizacionCreacionOc' y 'pnlResumenLote'"]
        err_quiebre --> show_grid
        err_cost --> show_grid
        err_dup_oc --> show_grid
        err_status --> show_grid
        row_ok --> show_grid
        show_grid --> check_valid_count{"❓ ¿Existen filas conformes (lblTotalValidos > 0)?"}
        check_valid_count -- "No" --> lock_process["🔒 Botón 'btnProcesar' permanece deshabilitado"]
        check_valid_count -- "Sí" --> enable_process["🔓 Habilita 'btnProcesar' con total de válidos"]
        enable_process --> click_process["👆 Clic en 'btnProcesar'"]
        click_process --> open_modal["💬 Despliega diálogo modal 'mdlConfirmacionProceso'"]
        open_modal --> confirm_action{"❓ ¿Confirma en 'btnConfirmarModal'?"}
        confirm_action -- "No / Cerrar" --> keep_grid["Mantener grilla para revisión sin cambios"]
        confirm_action -- "Sí" --> execute_batch["⚙️ Procesamiento atómico del lote"]
        execute_batch --> update_records["📝 Actualiza solicitudes a ATENDIDO, obras a EN OBRA y fija posición 1"]
        update_records --> notify_external["🚀 Notifica eventos asíncronos a Sites Inventory si aplica"]
        notify_external --> show_toast["🎉 Despliega 'tstNotificacion' con MSG-MAS-SUC-004"]
        show_toast --> end_node(["🔴 Fin: Lote atendido exitosamente"])
    end
```

---

## 7. Prototipos y Experiencia de Usuario To-Be (Angular 18+)

### 7.1 Layout y Navegación
* **Estructura Modular:** Integrado en el módulo administrativo de Más Despliegue con componentes standalone y arquitectura basada en **Angular Signals**.
* **Breadcrumbs:** `Inicio > Módulo Administrativo > Orden de Compra > Atención Masiva > Creación CAPEX`.
* **Panel Superior (Carga):**
  * Columna Izquierda: Instrucciones claras, nota explicativa de la tolerancia contable $\le \text{S/ } 1.00$ y botón `btnDescargarFormato`.
  * Columna Derecha: Componente dropzone para arrastrar o explorar el archivo Excel (`fupArchivoExcel`) con botón `btnSubirArchivo`.
* **Panel Central (Auditoría):**
  * Tres tarjetas métricas (`pnlResumenLote`): Total Registros, Válidos (verde) y Observados (rojo).
  * Grilla reactiva `tblPrevisualizacionCreacionOc` con ordenamiento por cabeceras, paginador responsivo y segmented control para alternar entre `Todos`, `Solo Válidos` y `Solo Observados`.
* **Barra de Acciones Inferior:**
  * Botón secundario `btnCancelarLote` (descarte) y botón primario destacado `btnProcesar` mostrando la cantidad de registros aptos.

---

## 8. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-010 @smoke @happy_path @moneda_nacional
Escenario: Atención masiva conforme de solicitudes de creación de Orden de Compra en moneda nacional
  Dado que el analista financiero con rol "ROLE_GETEC" está autenticado en la consola de Atención Masiva de Creación OC
  Y existen obras en estado "PDT. OC" con solicitud de creación en estado "PENDIENTE"
  Cuando selecciona y sube un archivo Excel con solicitudes válidas y Costo SAP con diferencia menor a S/ 1.00 respecto a web
  Entonces el sistema procesa el archivo en memoria y despliega la grilla de pre-visualización
  Y marca cada fila válida con badge verde "OK"
  Y habilita el botón "btnProcesar" indicando el total de registros aptos
  Cuando el analista pulsa "btnProcesar" y confirma la operación en el diálogo modal
  Entonces el sistema ejecuta la atención del lote de forma atómica
  Y transiciona las solicitudes a estado "ATENDIDO" vinculando Cesta, OC (10 dígitos), Costo SAP, usuario y fecha
  Y fija la posición ordinal en el valor 1 (RN-MAS-016)
  Y transiciona automáticamente las obras asociadas al estado "EN OBRA"
  Y emite la notificación toast de éxito MSG-MAS-SUC-004

@HU-MAS-010 @happy_path @moneda_extranjera
Escenario: Exención de tolerancia de costo para contratos pactados en Dólares (USD)
  Dado que una solicitud de creación de OC pertenece a una obra contratada en moneda "USD"
  Cuando el analista carga un archivo donde el Costo SAP difiere del costo web registrado
  Entonces el sistema aplica automáticamente la exención de tolerancia por tipo de cambio (RN-MAS-023)
  Y califica la fila como válida con badge verde "OK"
  Y permite su asignación y pase a "EN OBRA" sin observaciones

@HU-MAS-010 @negative @validation
Escenario: Rechazo de fila por discrepancia superior a la tolerancia de S/ 1.00
  Dado que una solicitud en moneda nacional presenta una diferencia de costo entre web y SAP mayor a S/ 1.00
  Cuando el sistema ejecuta la pre-validación en memoria
  Entonces marca la fila con badge rojo "ERROR"
  Y muestra en la columna Observación el mensaje "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO" (MSG-MAS-CRE-003)
  Y excluye dicha fila del conjunto de registros aptos para asignación

@HU-MAS-010 @negative @business_rule
Escenario: Bloqueo de fila por Orden de Compra duplicada en otra obra
  Dado que el archivo contiene un número de Orden de Compra que ya fue asignado previamente a otra obra en el sistema
  Cuando el sistema ejecuta la verificación de unicidad (RN-MAS-024)
  Entonces marca la fila con badge rojo "ERROR"
  Y visualiza en la columna Observación el mensaje "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" (MSG-MAS-CRE-004)
  Y bloquea la asignación duplicada

@HU-MAS-010 @negative @business_rule
Escenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Dado que una solicitud cargada en el archivo registra un quiebre presupuestal activo
  Cuando el sistema inspecciona la fila durante la pre-validación
  Entonces marca la fila con badge rojo "ERROR"
  Y visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRE-002)

@HU-MAS-010 @negative @validation
Escenario: Bloqueo de procesamiento cuando el lote no contiene ningún registro válido
  Dado que el analista sube un archivo donde la totalidad de filas presentan observaciones
  Cuando finaliza la pre-validación en memoria
  Entonces el contador de registros válidos muestra 0
  Y el botón "btnProcesar" permanece deshabilitado
  Y si se intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar." (MSG-MAS-CRE-011)

@HU-MAS-010 @alternative @cancel
Escenario: Descarte del lote analizado sin guardar cambios
  Dado que el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  Cuando pulsa el botón "btnCancelarLote" o cancela el modal de confirmación
  Entonces el sistema descarta los datos temporales en memoria
  Y limpia la grilla y el selector de archivos sin alterar ninguna obra en el sistema
```

---

## 9. Evidencias Visuales y Referencias As-Is

* **Evidencia As-Is del Módulo Legacy:**
  ![Consola de Atención Masiva de Creación OC](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/assets/01_actualizacion_masiva_creacion_oc.png)
  *Referencia visual del formulario legacy `v_registro_oc_solicitud_masivo.php` (`/upMasiOc`), base funcional para el rediseño reactivo.*

---

## 10. Dependencias, Precondiciones y Quality Gates Funcionales

### 10.1 Dependencias del Ecosistema
* **Antecesores Inmediatos:**
  * `HU-MAS-009`: Aprobación de cotización de obra y generación de solicitud de creación de OC en estado `PENDIENTE`.
* **Sucesores Inmediatos:**
  * `HU-MAS-011`: Liquidación física de obra, ajuste de partidas PO MO y carga de evidencias en campo por la contrata.
  * `Sites Inventory`: Recepción de eventos de inicio de obra para sitios con desmontaje o baja.

### 10.2 Quality Gates de Aceptación Funcional (DoR / DoD)
- [x] Reglas de negocio catalogadas y validadas contra el SSOT (`RN-MAS-003`, `RN-MAS-016`, `RN-MAS-023`, `RN-MAS-024`).
- [x] Mensajería oficial unificada y catalogada en la matriz de respuestas (`MSG-MAS-SUC-004`, `MSG-MAS-CRE-001..011`, `MSG-MAS-CNF-004`).
- [x] Cero menciones a tablas, DDL o entidades SQL en este documento funcional.
- [x] Criterios de aceptación BDD redactados en formato Gherkin cubriendo casos Happy Path, moneda extranjera, errores y cancelación.
- [x] Evidencias visuales copiadas localmente a la carpeta `assets/` de la historia.

