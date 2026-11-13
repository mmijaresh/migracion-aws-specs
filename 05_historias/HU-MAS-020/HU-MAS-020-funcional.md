---
id: HU-MAS-020
title: "Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX - Especificación Funcional"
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
  - RN-MAS-008
  - RN-MAS-010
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

# HU-MAS-020 -- Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`), Soporte Técnico Nivel 2 (`ROLE_SOPORTE_N2`) o Administrador de Despliegue (`ROLE_ADMIN_DESPLIEGUE`) con facultades de control y regularización operativa en Más Despliegue.
* **Quiero:** Descargar la plantilla oficial en formato Excel (de 1 columna: Código de Solicitud), cargar el archivo con las solicitudes de Certificación de Orden de Compra OPEX retenidas en estado `EN ESPERA DE ACTA`, pre-visualizar en memoria los resultados de validación fila por fila (verificando la existencia de la solicitud, imputación a gasto operativo OPEX, que cuente con exactamente una obra asociada y que no se encuentre en estados improcedentes) y confirmar la persistencia atómica en lote.
* **Para:** Desbloquear administrativamente y en bloque las solicitudes de certificación OPEX cuyas actas de conformidad han completado su circuito formal de firmas o han recibido exención administrativa autorizada (`RN-MAS-008`), transicionándolas al estado `PENDIENTE` para que queden inmediatamente disponibles en la cola de trabajo de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md) para recibir el Código Oficial de Certificación contable de 10 dígitos, erradicando cuellos de botella operativos y desacoplando la dependencia de usuarios hardcodeados legacy (`RN-GLO-002`, `RN-MAS-010`).

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En las intervenciones de mantenimiento, desmontaje y soporte técnico sobre infraestructura de telecomunicaciones financiadas mediante gasto operativo (**OPEX**), la liquidación económica requiere la emisión y firma jerárquica del Acta de Conformidad de Servicio. Mientras las partes no concluyen la suscripción digital o subsanación de observaciones, el expediente permanece retenido preventivamente en el estado `EN ESPERA DE ACTA`.

Históricamente en el aplicativo legacy, la regularización de estas actas requería la intervención forzada de un usuario estático configurado en código fuente (`'hub lean soporte 2'`), generando cuellos de botella y riesgos de indisponibilidad. En la arquitectura moderna, esta funcionalidad se concibe como una consola especializada y gobernada por roles RBAC (`ROLE_GETEC`, `ROLE_SOPORTE_N2`), permitiendo a los operadores procesar lotes masivos de solicitudes con análisis previo en memoria y transición inmediata a `PENDIENTE`, habilitándolas para la asignación del código contable en la historia [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md).

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloConsola` | Etiqueta / Header | No (Display) | Despliega el título oficial: "Transición Masiva de Solicitudes de Certificación a Pendiente OPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `OPEX`. |
| `btnDescargarFormato` | Botón Acción | **Sí** | Descarga la plantilla Excel oficial (`solicitud_oc.xls`). Dispara evento `onClick`. | Emite solicitud de descarga binaria de la plantilla de 1 columna (`CODIGO SOLICITUD`) con celdas preformateadas en texto. Muestra spinner reactivo. |
| `frmCargaArchivo` | Formulario Reactivo | **Sí** | Contenedor para la selección y carga del archivo de lote. | Gestiona el estado de selección del archivo y desactiva el botón de carga si no hay archivo seleccionado. |
| `fupArchivoExcel` | Input File / Dropzone | **Sí** | Permite seleccionar o arrastrar el archivo Excel con las solicitudes OPEX. Dispara evento `onChange`. | Acepta extensiones `.xls` y `.xlsx`, con tamaño máximo de $10\text{ MB}$. En caso de formato inválido, resalta el contorno en rojo y emite alerta descriptiva. |
| `btnSubirArchivo` | Botón Acción Primario | **Sí** | Envía el archivo al servidor para su análisis preliminar en memoria. Dispara evento `onClick`. | Habilitado solo tras seleccionar un archivo válido. Bloquea re-envíos y activa `spnProcesandoCarga` durante el procesamiento. |
| `spnProcesandoCarga` | Indicador de Progreso | No (Display) | Informa que el backend está validando las filas del archivo en memoria. | Overlay flotante con animación que previene interacciones mientras se completa la verificación. |
| `pnlResumenLote` | Panel Card | No (Display) | Presenta las métricas consolidadas del archivo analizado. | Despliega 3 tarjetas resumen: Total Filas (`lblTotalFilas`), Solicitudes Válidas (`lblFilasValidas` con badge verde) e Inconsistencias (`lblFilasObservadas` con badge rojo). |
| `tblPrevisualizacionTransicion` | Grilla DataTable | **Sí** | Despliega el resultado de validación fila por fila para auditoría previa. | Grilla interactiva paginada (10/25/50 registros) con ordenamiento, buscador rápido y filtro por dictamen (Todos, Solo Válidos, Solo Observados). |
| `lblColNumeroFila` | Columna Grilla | **Sí** | Muestra el índice secuencial de la fila en el archivo (1..N). | Identificador posicional para rápida referencia operativa. |
| `lblColCodigoSolicitud` | Columna Grilla | **Sí** | Muestra el código de la solicitud de certificación OPEX extraído del archivo (ej. `SOC-2026-000888`). | Renderiza el identificador de solicitud. |
| `bdgEstadoFila` | Badge de Estado | **Sí** | Indica visualmente si la fila es apta para procesamiento. | Badge verde `OK` para solicitudes conformes; badge rojo `ERROR` para filas con observaciones. |
| `lblColObservacion` | Columna Grilla | **Sí** | Visualiza el dictamen de validación o el mensaje de error de negocio exacto. | Muestra `"OK"` en conformes o el mensaje oficial (ej. `"SOLICITUD NO RECONOCIDA"`, `"SOLICITUD PENDIENTE"`, `"SOLICITUD SE ENCUENTRA PDT DE EDICION"`). |
| `btnProcesar` | Botón Transaccional | **Sí** | Inicia el procesamiento atómico de las solicitudes válidas. Dispara evento `onClick`. | Se encuentra estrictamente deshabilitado si no existen filas válidas (`lblFilasValidas == 0`). Al pulsar, abre `mdlConfirmacionProceso`. |
| `btnCancelarLote` | Botón Acción Secundario | No | Descarta los resultados en memoria y limpia la pantalla. Dispara evento `onClick`. | Limpia la grilla, oculta el panel de resumen y resetea el control `fupArchivoExcel`. |
| `mdlConfirmacionProceso` | Diálogo Modal | **Sí** | Ventana emergente de confirmación previa a la persistencia (Poka-Yoke). | Muestra el total de solicitudes válidas que transitarán de `EN ESPERA DE ACTA` a `PENDIENTE`. |
| `btnConfirmarModal` | Botón Acción | **Sí** | Confirma la persistencia en el modal. Dispara evento `onClick`. | Cierra el diálogo, activa bloqueo de pantalla y ejecuta la persistencia en lote. |
| `btnCerrarModal` | Botón Acción | No | Descarta el modal de confirmación sin ejecutar cambios. | Cierra el diálogo y retorna a la grilla de revisión. |
| `tstNotificacion` | Toast Notificación | No (Display) | Despliega notificaciones flotantes de éxito o error. | Muestra mensaje de éxito `MSG-MAS-SUC-007` o alertas de error de infraestructura/sesión. Auto-dismiss en 5 segundos. |

### 2.3 Estructura Oficial del Archivo Excel (`solicitud_oc.xls`)
| Posición | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Obligatoriedad | Regla de Negocio Vinculada |
|:---:|---|---|---|:---:|---|
| **Columna A** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000888`) | Obligatorio | La solicitud debe existir en el sistema en estado `EN ESPERA DE ACTA`, corresponder a certificación con presupuesto OPEX (`RN-MAS-010`) y estar asociada a exactamente una obra (`RN-MAS-008`). |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-008` (Sincronización de Actas y Certificación):** Toda solicitud de certificación de Orden de Compra OPEX en espera de acta requiere la confirmación formal de firmas digitales o subsanación administrativa para transitar al estado `PENDIENTE`, condición indispensable para que el analista de GETEC pueda imputar el código contable de certificación en [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md).
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Esta consola opera exclusivamente sobre solicitudes de gasto operativo (OPEX) imputadas a Centros de Costo (CECO), Cuentas Contables y Áreas Funcionales. Cualquier solicitud perteneciente a bolsa de inversión CAPEX es bloqueada o excluida del lote.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda transición masiva registra de forma inmutable el usuario que promovió la solicitud y la fecha y hora exacta del movimiento.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles transiciones concurrentes sobre el mismo expediente.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las solicitudes transitadas quedan inmediatamente disponibles en las vistas y filtros de estado `PENDIENTE` de la consola de certificación OPEX.

### 3.2 Catálogo Oficial de Mensajería del Sistema
* **Éxito:**
  * `MSG-MAS-SUC-007`: `"Se transicionaron satisfactoriamente {conteo} solicitudes de certificación OPEX al estado PENDIENTE."`
* **Validación y Bloqueo por Fila en Grilla:**
  * `MSG-MAS-TOP-001`: `"SOLICITUD NO RECONOCIDA"`
  * `MSG-MAS-TOP-002`: `"SOLICITUD SIN ITMEPLAN ASOCIADO"`
  * `MSG-MAS-TOP-003`: `"SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"`
  * `MSG-MAS-TOP-004`: `"SOLICITUD PENDIENTE"`
  * `MSG-MAS-TOP-005`: `"SOLICITUD ATENDIDA"`
  * `MSG-MAS-TOP-006`: `"SOLICITUD CANCELADA"`
  * `MSG-MAS-TOP-007`: `"SOLICITUD SE ENCUENTRA PDT DE EDICION"`
* **Errores de Infraestructura / Seguridad:**
  * `MSG-MAS-TOP-008`: `"Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador."`
  * `MSG-MAS-TOP-009`: `"Su sesion expiro, porfavor vuelva a logearse."`
  * `MSG-MAS-TOP-010`: `"Acceso denegado: se requiere rol de administrador de actas"`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Descarga y Preparación"]
        start_node(["🟢 Inicio: Acceso a Consola Transición Actas OPEX"]) --> check_auth{"¿Usuario cuenta con rol y scope autorizados?"}
        check_auth -- "No" --> denied["🔴 403 Forbidden: MSG-MAS-TOP-010"]
        check_auth -- "Sí" --> view_console["📋 Desplegar Consola de Transición de Actas OPEX"]
        view_console --> click_download["👆 Clic en btnDescargarFormato"]
        click_download --> get_template["📥 Descargar plantilla Excel (solicitud_oc.xls de 1 columna)"]
        get_template --> fill_excel["📝 Completar códigos de solicitud OPEX a regularizar"]
    end

    subgraph S2 ["2. Carga y Validación Preliminar"]
        fill_excel --> select_file["📂 Cargar archivo en fupArchivoExcel"]
        select_file --> click_upload["👆 Clic en btnSubirArchivo"]
        click_upload --> show_spn["⏳ Activar spnProcesandoCarga"]
        show_spn --> parse_mem["⚙️ Parsear celdas en memoria y validar reglas por fila"]
    end

    subgraph S3 ["3. Reglas de Validación por Fila"]
        parse_mem --> for_row{"Para cada fila del archivo"}
        for_row --> check_exists{"¿Solicitud existe en el sistema y es OPEX?"}
        check_exists -- "No" --> err_not_found["❌ Fila Observada: MSG-MAS-TOP-001 (No reconocida)"]
        check_exists -- "Sí" --> check_estado{"¿Estado de la solicitud?"}
        check_estado -- "Ya Pendiente" --> err_pndte["❌ Fila Observada: MSG-MAS-TOP-004 (Pendiente)"]
        check_estado -- "Ya Atendida" --> err_atendida["❌ Fila Observada: MSG-MAS-TOP-005 (Atendida)"]
        check_estado -- "Cancelada" --> err_cancel["❌ Fila Observada: MSG-MAS-TOP-006 (Cancelada)"]
        check_estado -- "Pdt Edición" --> err_edi["❌ Fila Observada: MSG-MAS-TOP-007 (Pdt Edición)"]
        check_estado -- "En Espera de Acta" --> check_obras{"¿Asociada a exactamente 1 obra?"}
        check_obras -- "0 Obras" --> err_cero["❌ Fila Observada: MSG-MAS-TOP-002 (Sin obra)"]
        check_obras -- "> 1 Obra" --> err_multi["❌ Fila Observada: MSG-MAS-TOP-003 (Múltiples obras)"]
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
        execute_batch --> update_records["📝 Actualizar solicitudes OPEX a PENDIENTE con auditoría"]
        update_records --> show_toast["🔔 Desplegar tstNotificacion: MSG-MAS-SUC-007"]
        show_toast --> enable_downstream["🚀 Solicitudes Disponibles en Cola de Certificación OPEX (HU-MAS-015)"]
        enable_downstream --> end_node(["🔴 Fin: Solicitudes OPEX Desbloqueadas"])
    end
```

---

## 5. Casos de Uso y Escenarios Detallados

### 5.1 Caso de Uso Principal (Happy Path)
1. El analista de GETEC o Soporte N2 ingresa a la consola de regularización OPEX y descarga la plantilla oficial (`solicitud_oc.xls`).
2. Completa los códigos de solicitud de certificación de mantenimiento o soporte OPEX (por ejemplo `SOC-2026-000888`).
3. Selecciona el archivo en `fupArchivoExcel` y hace clic en `btnSubirArchivo`.
4. El sistema valida las solicitudes en memoria; todas cumplen las condiciones: existen, corresponden a gasto operativo OPEX, están en estado `EN ESPERA DE ACTA` y cuentan con exactamente una obra asociada.
5. La grilla muestra las filas con badge `OK` en verde y el panel de resumen indica el total de registros aptos.
6. El usuario pulsa `btnProcesar`, revisa el diálogo de confirmación y hace clic en `Confirmar`.
7. El sistema actualiza las solicitudes a estado `PENDIENTE`, registra el usuario y la fecha actual, y emite la notificación `MSG-MAS-SUC-007`.
8. Las solicitudes quedan inmediatamente disponibles en la consola de certificación OPEX de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md).

### 5.2 Casos de Excepción y Flujos Alternos
* **Solicitud que ya está Pendiente:** Si una solicitud ya se encuentra en `PENDIENTE`, se resalta en rojo con `MSG-MAS-TOP-004` para alertar al operador de que ya está lista para certificación.
* **Solicitud en Espera de Edición de OC OPEX:** Si la solicitud se encuentra retenida por adenda económica (`estado = 4`), se rechaza con `MSG-MAS-TOP-007` para preservar el flujo de adendas (`RN-MAS-006`).
* **Solicitud Atendida o Cancelada:** Si la solicitud ya fue atendida previamente (`estado = 2`) o cancelada (`estado = 3`), se rechaza con `MSG-MAS-TOP-005` o `MSG-MAS-TOP-006`.
* **Solicitud Huérfana o Multiobra:** Si una solicitud no tiene obra vinculada o tiene más de una obra, se rechaza con `MSG-MAS-TOP-002` o `MSG-MAS-TOP-003`.
* **Intento de Acceso sin Privilegios:** Si un usuario sin el rol o scope requerido intenta entrar a la consola, el sistema bloquea con código 403 Forbidden y mensaje `MSG-MAS-TOP-010`.

---

## 6. Matriz de Trazabilidad e Integraciones Funcionales

| Elemento Origen | Elemento Destino | Tipo de Enlace | Propósito Operativo |
|---|---|:---:|---|
| Consola Legacy `/getRegCertiMasivoPdtOpex` | Consola Angular `/mas-despliegue/administrativo/transicion-actas-oc-opex` | Migración To-Be | Modernización de la consola de regularización de actas OPEX a Angular 18+ desacoplada de usuario legacy. |
| `HU-MAS-012` (Bandeja OC) | `HU-MAS-020` | Pre-requisito | Generación previa de la solicitud de certificación OPEX en estado inicial. |
| `HU-MAS-020` | `HU-MAS-015` (Certificación Masiva OPEX) | Sucesor Funcional | Desbloqueo administrativo de solicitudes OPEX hacia `PENDIENTE` para permitir la imputación del código contable en HU-MAS-015. |
| Controlador Legacy `C_registro_oc_solicitud_masivo_cert_to_pndte.php` | `ms-obras-mas-despliegue` | Backend Target | Desacoplamiento de la lógica legacy a microservicio Spring Boot 3 con eventos Kafka. |

---

## 7. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-020 @smoke @happy_path
Scenario: Transición masiva conforme de solicitudes OPEX en espera de acta a estado pendiente
  Given el usuario con rol "ROLE_GETEC" o "ROLE_SOPORTE_N2" y scope "mas_despliegue:orden_compra:transitar_actas_opex" está autenticado en HubLean
  And tiene acceso a la consola de Transición Masiva de Solicitudes a Pendiente OPEX
  And existen solicitudes de certificación OPEX en estado "EN ESPERA DE ACTA" asociadas a una única obra
  When el usuario sube un archivo Excel con los códigos de solicitud y pulsa "btnSubirArchivo"
  Then el sistema valida las filas en memoria y despliega la grilla "tblPrevisualizacionTransicion"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de filas válidas en "lblFilasValidas"
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema transiciona las solicitudes OPEX al estado "PENDIENTE"
  And registra el usuario y la fecha actual de regularización
  And emite la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-007"
  And las solicitudes quedan habilitadas para su certificación masiva en HU-MAS-015

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por solicitud OPEX que ya se encuentra en estado pendiente
  Given una solicitud en el archivo ya cuenta con estado "PENDIENTE"
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionTransicion" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD PENDIENTE" (MSG-MAS-TOP-004)
  And excluye dicha fila del conjunto de registros aptos para la transición

@HU-MAS-020 @negative @business_rule
Scenario: Rechazo de fila por solicitud OPEX en espera de adenda de edición de OC
  Given una solicitud en el archivo se encuentra en trámite de edición económica (estado 4)
  When el sistema evalúa la fila contra las reglas de negocio
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD SE ENCUENTRA PDT DE EDICION" (MSG-MAS-TOP-007)

@HU-MAS-020 @negative @business_rule
Scenario: Rechazo de fila por solicitud OPEX atendida previamente o cancelada
  Given una solicitud en el archivo registra estado atendido o cancelado
  When se procesa el análisis en memoria
  Then el sistema resalta la fila en color rojo con el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-TOP-005) o "SOLICITUD CANCELADA" (MSG-MAS-TOP-006)

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por código de solicitud inexistente en el sistema
  Given una fila contiene un código de solicitud que no existe en el sistema ("SOC-9999-000999")
  When el sistema ejecuta la búsqueda preliminar
  Then marca la fila con "SOLICITUD NO RECONOCIDA" (MSG-MAS-TOP-001) e incrementa el contador "lblFilasObservadas"

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por solicitud OPEX con vinculación anómala de obras
  Given una solicitud no registra ninguna obra asociada o registra múltiples obras vinculadas
  When se ejecuta la validación del lote
  Then el sistema marca la fila con "SOLICITUD SIN ITMEPLAN ASOCIADO" (MSG-MAS-TOP-002) o "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" (MSG-MAS-TOP-003)

@HU-MAS-020 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el archivo cargado contiene únicamente filas con observaciones o errores
  When finaliza el análisis preliminar en memoria
  Then el botón "btnProcesar" permanece deshabilitado
  And impide la confirmación y el envío transaccional

@HU-MAS-020 @security @rbac
Scenario: Denegación de acceso a la consola por falta de scope administrativo
  Given un usuario sin el scope "mas_despliegue:orden_compra:transitar_actas_opex" ni rol autorizado intenta ingresar a la consola
  When el interceptor de seguridad evalúa el token JWT
  Then bloquea el acceso con código HTTP 403 Forbidden
  And emite el mensaje "Acceso denegado: se requiere rol de administrador de actas" (MSG-MAS-TOP-010)

@HU-MAS-020 @alternative @cancel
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
| **Analista GETEC (`ROLE_GETEC`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:transitar_actas_opex` |
| **Soporte Técnico N2 (`ROLE_SOPORTE_N2`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:transitar_actas_opex` |
| **Administrador Despliegue (`ROLE_ADMIN_DESPLIEGUE`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra:transitar_actas_opex` |
| **Gestor Técnico Territorial (`ROLE_GESTOR_TERRITORIAL`)** | No | No | No | Ninguno |
| **Contratista / Supervisor (`ROLE_CONTRATISTA`)** | No | No | No | Ninguno |

---

## 9. Supuestos y Dependencias Funcionales

1. **Circuito de Firmas Digitales en OPEX:** Se asume que las solicitudes incluidas en el archivo cuentan con el sustento documental de firmas completadas en el Acta de Conformidad Digital o disponen de autorización formal de exención emitida por GETEC o Soporte Nivel 2 (`RN-MAS-008`).
2. **Disponibilidad de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015-funcional.md):** Las solicitudes transitadas a `PENDIENTE` en esta historia son consumidas inmediatamente por la consola de atención masiva de certificación OPEX para el cierre contable.
3. **Aislamiento Presupuestal OPEX:** Esta consola opera exclusivamente sobre solicitudes de tipo Certificación con presupuesto operativo (OPEX). Las certificaciones CAPEX cuentan con su propio circuito en [HU-MAS-019](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-019/HU-MAS-019-funcional.md).

---

## 10. Glosario Funcional y Referencias

* **Acta de Conformidad OPEX:** Documento digital formal que certifica la ejecución conforme de los servicios de mantenimiento o soporte y que requiere firmas jerárquicas para su validez.
* **En Espera de Acta (`estado = 5`):** Estado de una solicitud de certificación en el cual el servicio ha culminado técnicamente pero se encuentra retenido a la espera de la firma de todas las partes.
* **Pendiente (`estado = 1`):** Estado de una solicitud de certificación en el cual las actas se encuentran regularizadas y el expediente está listo para recibir el código contable de SAP ERP.
* **Código de Solicitud:** Identificador alfanumérico único del expediente de solicitud de certificación OPEX (ej. `SOC-2026-000888`).
* **Soporte Nivel 2:** Rol de soporte administrativo especializado con facultades delegadas para la regularización de inconsistencias de actas en Más Despliegue.

