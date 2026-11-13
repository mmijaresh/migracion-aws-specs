---
id: HU-MAS-019
title: "Transición Masiva en Lote de Solicitudes de Certificación a Pendiente CAPEX - Especificación Funcional"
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

# HU-MAS-019 -- Transición Masiva en Lote de Solicitudes de Certificación a Pendiente CAPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) o Administrador de Despliegue (`ROLE_ADMIN_DESPLIEGUE`) con facultades de control y regularización administrativa en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial en formato Excel (de 1 columna: Código de Solicitud), cargar el archivo con las solicitudes de Certificación de Orden de Compra CAPEX retenidas en estado `EN ESPERA DE ACTA`, pre-visualizar en memoria los resultados de validación fila por fila (verificando la existencia de la solicitud, que cuente con exactamente una obra asociada y que no se encuentre en estados improcedentes) y confirmar la persistencia atómica en lote.
* **Para:** Desbloquear administrativamente y en bloque las solicitudes de certificación cuyas actas digitales han completado su circuito formal de firmas o han recibido exención administrativa (`RN-MAS-008`), transicionándolas al estado `PENDIENTE` para que queden inmediatamente disponibles en la cola de trabajo de [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014-funcional.md) para recibir el Código de Certificación contable de SAP ERP, evitando demoras operativas y garantizando una auditoría inmutable de la regularización.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En el flujo de obras de Más Despliegue con presupuesto de capital (CAPEX), cuando una obra concluye sus trabajos físicos y pasa a la etapa de liquidación, se emite un Acta de Certificación Digital que debe ser suscrita por los distintos niveles jerárquicos de la empresa (contratista, supervisor, gestor territorial). Mientras las firmas se encuentran en proceso de recolección, la solicitud de certificación permanece en el estado `EN ESPERA DE ACTA`.

Una vez que las firmas digitales son completadas o que se emite una subsanación formal por el área de control financiero (GETEC), estas solicitudes deben ser promovidas al estado `PENDIENTE`. Esta consola especializada proporciona al analista una herramienta masiva y segura para procesar en lote decenas o cientos de solicitudes simultáneamente mediante un archivo Excel, aplicando validaciones preventivas antes de consolidar el cambio de estado y habilitándolas de inmediato para la imputación contable en la historia [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014-funcional.md).

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título oficial: "Transición Masiva de Solicitudes de Certificación a Pendiente CAPEX". | Texto estático con badge de dominio `Más Despliegue` y presupuesto `CAPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria de la plantilla de 1 columna (`CODIGO SOLICITUD`) con celdas preformateadas en texto. Muestra spinner reactivo. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor para la selección y carga del archivo de lote. | Gestiona el estado de selección del archivo y desactiva el botón de carga si no hay archivo seleccionado. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las solicitudes. Dispara evento `onChange`. | Acepta extensiones `.xls` y `.xlsx`, con tamaño máximo de $10\text{ MB}$. En caso de formato inválido, resalta el contorno en rojo y emite alerta descriptiva. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Envía el archivo al servidor para su análisis preliminar en memoria. Dispara evento `onClick`. | Habilitado solo tras seleccionar un archivo válido. Bloquea re-envíos y activa `spnProcesandoCarga` durante el procesamiento. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa que el backend está validando las filas del archivo en memoria. | Overlay flotante con animación que previene interacciones mientras se completa la verificación. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas consolidadas del archivo analizado. | Despliega 3 tarjetas resumen: Total Filas (`lblTotalFilas`), Solicitudes Válidas (`lblFilasValidas` con badge verde) e Inconsistencias (`lblFilasObservadas` con badge rojo). |
| `tblPrevisualizacionTransicion` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, buscador rápido y filtro por dictamen (Todos, Solo Válidos, Solo Observados). |
| `lblColNumeroFila` | Columna Grilla | **Sí** | Muestra el índice secuencial de la fila en el archivo (1..N). | Identificador posicional para rápida referencia operativa. |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de la solicitud de certificación extraído del archivo (ej. `SOC-2026-000333`). | Renderiza el identificador de solicitud. |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `OK` para solicitudes conformes; badge rojo `ERROR` para filas con observaciones. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra `"OK"` en conformes o el mensaje oficial (ej. `"SOLICITUD NO RECONOCIDA"`, `"SOLICITUD PENDIENTE"`, `"SOLICITUD SE ENCUENTRA PDT DE EDICION"`). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las solicitudes válidas. Dispara evento `onClick`. | Se encuentra estrictamente deshabilitado si no existen filas válidas (`lblFilasValidas == 0`). Al pulsar, abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el control `fupArchivoExcel`. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el total de solicitudes válidas que transitarán de `EN ESPERA DE ACTA` a `PENDIENTE`. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-006` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

### 2.3 Estructura Oficial del Archivo Excel (`solicitud_oc.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000333`) | Obligatorio | La solicitud debe existir en el sistema en estado `EN ESPERA DE ACTA`, corresponder a certificación CAPEX y estar asociada a exactamente una obra (`RN-MAS-008`). |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-008` (Sincronización de Actas y Certificación):** Toda solicitud de certificación de Orden de Compra en espera de acta requiere la confirmación formal de firmas digitales o subsanación administrativa para transitar al estado `PENDIENTE`, condición indispensable para que el analista de GETEC pueda imputar el código contable de certificación en [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014-funcional.md).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda transición masiva registra de forma inmutable el usuario que promovió la solicitud y la fecha y hora exacta del movimiento.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles transiciones concurrentes sobre el mismo expediente.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las solicitudes transitadas quedan inmediatamente disponibles en las vistas y filtros de estado `PENDIENTE` de la consola de certificación CAPEX.

### 3.2 Catálogo Oficial de Mensajería del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-006`: `"Se transicionaron satisfactoriamente {conteo} solicitudes de certificación al estado PENDIENTE."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-TPC-001`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-TPC-002`: `"SOLICITUD PENDIENTE"`
  * `MSG-MAS-TPC-003`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-TPC-004`: `"SOLICITUD CANCELADA"`
  * `MSG-MAS-TPC-005`: `"SOLICITUD SE ENCUENTRA PDT DE EDICION"`
  * `MSG-MAS-TPC-006`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-TPC-007`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
* **Errores de Infraestructura / Sesión:**
  * `MSG-MAS-TPC-008`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-TPC-009`: `"Su sesion expiro, porfavor vuelva a logearse."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola Transición Actas"]) --> check_auth{"¿Usuario cuenta con rol y scope autorizados?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: Acceso Denegado"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola de Transición de Actas"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel (solicitud_oc.xls de 1 columna)"]
        get_template --> fill_excel["📝 Completar códigos de solicitud a regularizar"]
    end

    subgraph S2 ["2. Carga y Validación Preliminar"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_mem["⚙️ Parsear celdas en memoria y validar reglas por fila"]
    end

    subgraph S3 ["3. Reglas de Validación por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_exists{"¿Solicitud existe en el sistema?"}
        check_exists -- "No" --> err_not_found["❌ Fila Observada: MSG-MAS-TPC-001 (No reconocida)"]
        check_exists -- "Sí" --> check_estado{"¿Estado de la solicitud?"}
        check_estado -- "Ya Pendiente" --> err_pndte["❌ Fila Observada: MSG-MAS-TPC-002 (Pendiente)"]
        check_estado -- "Ya Atendida" --> err_atendida["❌ Fila Observada: MSG-MAS-TPC-003 (Atendida)"]
        check_estado -- "Cancelada" --> err_cancel["❌ Fila Observada: MSG-MAS-TPC-004 (Cancelada)"]
        check_estado -- "Pdt Edición" --> err_edi["❌ Fila Observada: MSG-MAS-TPC-005 (Pdt Edición)"]
        check_estado -- "En Espera de Acta" --> check_obras{"¿Asociada a exactamente 1 obra?"}
        check_obras -- "0 Obras" --> err_cero["❌ Fila Observada: MSG-MAS-TPC-006 (Sin obra)"]
        check_obras -- "> 1 Obra" --> err_multi["❌ Fila Observada: MSG-MAS-TPC-007 (Múltiples obras)"]
        check_obras -- "1 Obra" --> mark_ok["✅ Fila Conforme: Dictamen OK (Verde)"]
    end

    subgraph S4 ["4. Previsualización y Confirmación"]
        err_not_found --> render_grid["📊 Desplegar tblPrevisualizacionTransicion"]
        err_pndte --> render_grid
        err_atendida --> render_grid
        err_cancel --> render_grid
        err_edi --> render_grid
        err_cero --> render_grid
        err_multi --> render_grid
        mark_ok --> render_grid
        render_grid --> update_summary["🔢 Actualizar pnlResumenLote (Válidos vs Observados)"]
        update_summary --> check_valid{"¿Existen registros válidos?"}
        check_valid -- "No (conteo = 0)" --> disable_btn["🚫 btnProcesar Deshabilitado"]
        check_valid -- "Sí" --> click_proc["👆 Clic en btnProcesar"]
        click_proc --> open_modal["💬 Desplegar mdlConfirmacionProceso"]
        open_modal -- "Cancelar" --> close_modal["Cerrar diálogo modal"]
        open_modal -- "Confirmar" --> execute_batch["💾 Ejecutar Transición Atómica en Lote"]
    end

    subgraph S5 ["5. Finalización y Habilitación"]
        execute_batch --> update_records["📝 Actualizar solicitudes a PENDIENTE con auditoría"]
        update_records --> show_toast["🔔 Desplegar tstNotificacion: MSG-MAS-SUC-006"]
        show_toast --> enable_downstream["🚀 Solicitudes Disponibles en Cola de Certificación (HU-MAS-014)"]
        enable_downstream --> end_node(["🔴 Fin: Solicitudes Desbloqueadas"])
    end
```

---

## 5. Casos de Uso y Escenarios Detallados

### 5.1 Caso de Uso Principal (Happy Path)
1. El analista de GETEC ingresa a la consola y descarga la plantilla oficial (`solicitud_oc.xls`).
2. Abre la plantilla en Excel y completa los códigos de solicitud de certificación (por ejemplo `SOC-2026-000333`).
3. Selecciona el archivo en `fupArchivoExcel` y hace clic en `btnSubirArchivo`.
4. El sistema valida las solicitudes en memoria; todas cumplen las condiciones: existen, están en estado `EN ESPERA DE ACTA` y corresponden a una única obra.
5. La grilla muestra las filas con badge `OK` en verde y el panel de resumen indica el total de registros aptos.
6. El usuario pulsa `btnProcesar`, revisa el diálogo de confirmación y hace clic en `Confirmar`.
7. El sistema actualiza las solicitudes a estado `PENDIENTE`, registra el usuario y la fecha actual, y emite la notificación `MSG-MAS-SUC-006`.
8. Las solicitudes quedan inmediatamente disponibles en la consola de certificación de [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014-funcional.md).

### 5.2 Casos de Excepción y Flujos Alternos
* **Solicitud que ya está Pendiente:** Si una solicitud ya se encuentra en `PENDIENTE`, se resalta en rojo con `MSG-MAS-TPC-002` para evitar dobles transiciones y alertar al operador de que ya puede ser certificada.
* **Solicitud en Espera de Edición de OC:** Si la solicitud se encuentra retenida por adenda económica (`estado = 4`), se rechaza con `MSG-MAS-TPC-005` para preservar el flujo de aprobación de adendas (`RN-MAS-006`).
* **Solicitud Atendida o Cancelada:** Si la solicitud ya fue atendida previamente (`estado = 2`) o cancelada (`estado = 3`), se rechaza con `MSG-MAS-TPC-003` o `MSG-MAS-TPC-004`.
* **Solicitud Huérfana o Multiobra:** Si una solicitud no tiene obra vinculada o tiene más de una obra, se rechaza con `MSG-MAS-TPC-006` o `MSG-MAS-TPC-007` para exigir la regularización de la integridad referencial.
* **Lote 100% Inválido:** Si ninguna fila supera las validaciones, el botón `btnProcesar` permanece deshabilitado, imposibilitando cualquier modificación accidental.

---

## 6. Matriz de Trazabilidad e Integraciones Funcionales

| Elemento Origen | Elemento Destino | Tipo de Enlace | Propósito Operativo |
|---|---|:---:|---|
| Consola Legacy `/upMasiOcToPenCert` | Consola Angular `/mas-despliegue/administrativo/transicion-actas-oc-capex` | Migración To-Be | Modernización de la consola de regularización de actas a estándar Angular 18+. |
| `HU-MAS-012` (Bandeja OC CAPEX) | `HU-MAS-019` | Pre-requisito | Generación previa de la solicitud de certificación en estado inicial. |
| `HU-MAS-019` | `HU-MAS-014` (Certificación Masiva CAPEX) | Sucesor Funcional | Desbloqueo administrativo de solicitudes hacia `PENDIENTE` para permitir la imputación del código contable en HU-MAS-014. |
| Controlador Legacy `C_registro_oc_solicitud_masivo_cert_to_pndte.php` | `ms-obras-mas-despliegue` | Backend Target | Desacoplamiento de la lógica legacy a microservicio Spring Boot 3 con eventos Kafka. |

---

## 7. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-019 @smoke @happy_path
Scenario: Transición masiva conforme de solicitudes en espera de acta a estado pendiente
  Given el analista de GETEC con rol "ROLE_GETEC" tiene acceso a la consola de Transición Masiva de Solicitudes a Pendiente CAPEX
  And existen solicitudes de certificación en estado "EN ESPERA DE ACTA" asociadas a una única obra
  When el analista sube un archivo Excel con los códigos de solicitud y pulsa "btnSubirArchivo"
  Then el sistema valida las filas en memoria y despliega la grilla "tblPrevisualizacionTransicion"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de filas válidas en "lblFilasValidas"
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema transiciona las solicitudes al estado "PENDIENTE"
  And registra el usuario y la fecha actual de regularización
  And emite la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-006"
  And las solicitudes quedan habilitadas para su certificación masiva en HU-MAS-014

@HU-MAS-019 @negative @validation
Scenario: Rechazo de fila por solicitud que ya se encuentra en estado pendiente
  Given una solicitud en el archivo ya cuenta con estado "PENDIENTE"
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionTransicion" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD PENDIENTE" (MSG-MAS-TPC-002)
  And excluye dicha fila del conjunto de registros aptos para la transición

@HU-MAS-019 @negative @business_rule
Scenario: Rechazo de fila por solicitud en espera de adenda de edición de OC
  Given una solicitud en el archivo se encuentra en trámite de edición económica (estado 4)
  When el sistema evalúa la fila contra las reglas de negocio
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD SE ENCUENTRA PDT DE EDICION" (MSG-MAS-TPC-005)

@HU-MAS-019 @negative @business_rule
Scenario: Rechazo de fila por solicitud atendida previamente o cancelada
  Given una solicitud en el archivo registra estado atendido o cancelado
  When se procesa el análisis en memoria
  Then el sistema resalta la fila en color rojo con el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-TPC-003) o "SOLICITUD CANCELADA" (MSG-MAS-TPC-004)

@HU-MAS-019 @negative @validation
Scenario: Rechazo de fila por código de solicitud inexistente en el sistema
  Given una fila contiene un código de solicitud que no existe en el sistema ("SOC-9999-000999")
  When el sistema ejecuta la búsqueda preliminar
  Then marca la fila con "SOLICITUD NO RECONOCIDA" (MSG-MAS-TPC-001) e incrementa el contador "lblFilasObservadas"

@HU-MAS-019 @negative @validation
Scenario: Rechazo de fila por solicitud con vinculación anómala de obras
  Given una solicitud no registra ninguna obra asociada o registra múltiples obras vinculadas
  When se ejecuta la validación del lote
  Then el sistema marca la fila con "SOLICITUD SIN ITMEPLAN ASOCIADO" (MSG-MAS-TPC-006) o "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" (MSG-MAS-TPC-007)

@HU-MAS-019 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el archivo cargado contiene únicamente filas con observaciones o errores
  When finaliza el análisis preliminar en memoria
  Then el botón "btnProcesar" permanece deshabilitado
  And impide la confirmación y el envío transaccional

@HU-MAS-019 @alternative @cancel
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
| **Analista GETEC (`ROLE_GETEC`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:transitar_actas_capex` |
| **Administrador Despliegue (`ROLE_ADMIN_DESPLIEGUE`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:transitar_actas_capex` |
| **Gestor Técnico Territorial (`ROLE_GESTOR_TERRITORIAL`)** | No | No | No | Ninguno |
| **Contratista / Supervisor (`ROLE_CONTRATISTA`)** | No | No | No | Ninguno |

---

## 9. Supuestos y Dependencias Funcionales

1. **Circuito de Firmas Digitales:** Se asume que las solicitudes incluidas en el archivo cuentan con el sustento documental de firmas completas en el Acta de Certificación Digital o disponen de autorización formal de exención emitida por GETEC (`RN-MAS-008`).
2. **Disponibilidad de [HU-MAS-014](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-014/HU-MAS-014-funcional.md):** Las solicitudes transitadas a `PENDIENTE` en esta historia son consumidas inmediatamente por la consola de atención masiva de certificación CAPEX para el cierre contable.
3. **Aislamiento Presupuestal:** Esta consola opera exclusivamente sobre solicitudes de tipo Certificación con financiamiento CAPEX. Las certificaciones OPEX cuentan con su propio circuito y controles diferenciados.

---

## 10. Glosario Funcional y Referencias

* **Acta de Certificación:** Documento digital formal que certifica la ejecución física conforme de los trabajos de una obra móvil y que requiere firmas jerárquicas para su validez.
* **En Espera de Acta (`estado = 5`):** Estado de una solicitud de certificación en el cual la obra ha culminado técnicamente pero se encuentra retenida a la espera de la firma de todas las partes.
* **Pendiente (`estado = 1`):** Estado de una solicitud de certificación en el cual las actas se encuentran regularizadas y el expediente está listo para recibir el código contable de SAP ERP.
* **Código de Solicitud:** Identificador alfanumérico único del expediente de solicitud de certificación (ej. `SOC-2026-000333`).
* **GETEC:** Gerencia de Gestión Económica y Finanzas, responsable de la imputación contable y cierre de órdenes de compra.

