---
id: HU-MAS-018
title: "Atención Masiva en Lote de Edición de Orden de Compra OPEX"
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
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-018 -- Atención Masiva en Lote de Edición de Orden de Compra OPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) o Administrador de Despliegue (`ROLE_ADMIN_DESPLIEGUE`) con permisos de control presupuestal en Más Despliegue
* **Quiero:** Descargar la plantilla oficial de edición OPEX en formato Excel (3 columnas: `CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las adendas de gasto operativo aprobadas en SAP ERP (imputadas contra cuentas de gasto y CECO), auditar en memoria la grilla previa de validaciones (verificación de presencia de datos, existencia de la solicitud de tipo edición, ausencia de quiebres presupuestales, unicidad de Itemplan y estado pendiente), y confirmar la persistencia atómica en lote
* **Para:** Conciliar masiva y concurrentemente las variaciones presupuestales de gasto operativo (OPEX) derivadas de la liquidación final de obra frente a SAP ERP, actualizar el saldo contable imputado a centros de costo en HubLean (`planobra`), evitar desfases en la asignación de recursos y desbloquear de forma automática y consistente el circuito de certificación contable ([HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015.md)) mediante la regla `RN-MAS-008`, asegurando que las órdenes de compra operativas no se certifiquen con montos desactualizados.

## 2. Reglas de Negocio (RN)
* `RN-MAS-006` [Disparo Condicional de Solicitud de Edición de OC]: Toda variación económica que incremente o reduzca el monto de la orden de compra operativa original requiere una solicitud de edición atendida por GETEC antes de consolidar el costo definitivo en el maestro de obra (`planobra`).
* `RN-MAS-008` [Sincronización Obligatoria entre Edición de OC y Firmas para Habilitar Certificación]: Cuando una obra cuenta con una solicitud de certificación contable retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención formal de la edición desencadena automáticamente la sincronización de la certificación:
  - Si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`): La certificación transita a `PENDIENTE` (`1`), habilitándola para que GETEC asigne el código contable en [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015.md).
  - Si aún faltan firmas digitales por suscribir (`idEstadoFirma != 5`): La certificación transita a `EN ESPERA DE ACTA` (`5`), permitiendo que el circuito de firmas continúe sin bloqueos.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Toda atención masiva registra usuario validador (`idUsuario`), marca temporal y trazabilidad de los costos actualizados en la solicitud y en la obra.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: El procesamiento por lote se ejecuta bajo aislamiento transaccional (`READ_COMMITTED`) con bloqueo atómico de los registros involucrados, impidiendo dobles atenciones concurrentes.
* `RN-GLO-003` [Hitos Documentales y Notificaciones de Integración]: Sincronización de costos conciliados disponible para tableros de control y emisión de eventos de dominio en Apache Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_edicion_opex`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "OPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/opex/edicion/plantilla` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`) con celdas preformateadas en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/edicion/validar` → Carga `multipart/form-data` del archivo Excel ($\le 10\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con métricas de lote (`totalFilas`, `filasValidas`, `filasObservadas`) y detalle de filas con dictamen `"OK"` o códigos de error (`MSG-MAS-OPX-DEV-001` .. `MSG-MAS-OPX-DEV-010`).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/edicion/procesar` → Procesamiento transaccional `@Transactional` del lote de edición OPEX. Actualiza `solicitud_orden_compra` a estado `2` (`ATENDIDO`), actualiza en `planobra` el `costo_sap` y `estado_oc_dev = 'ATENDIDO'`, sincroniza certificaciones vinculadas (`RN-MAS-008`), registra auditoría y emite evento Kafka. Retorna `200 OK` con `MSG-MAS-SUC-005`.
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización masiva de `estado = 2`, `costo_sap = :costoSap`, `usuario_valida = :usuario`, `fecha_valida = CURRENT_TIMESTAMP` para `codigo_solicitud IN (...) AND estado = 1 AND tipo_solicitud = 2`.
  * `planobra`: Actualización de `costo_sap = :costoSap`, `estado_oc_dev = 'ATENDIDO'`, `solicitud_oc_dev = :codigoSolicitud` donde `itemplan = :itemplan`.
  * Sincronización de certificación: Actualización de `solicitud_orden_compra` a `estado = 1` (si firmas completas) o `estado = 5` (si firmas pendientes) para certificaciones en estado `4`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.edicion-atendida-opex.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.edicion_atendida_opex` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-018 @smoke @happy_path
Scenario: Atención masiva conforme de edición OPEX con desbloqueo de certificación completa
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_edicion_opex" está autenticado en HubLean
  And accede a la consola de Atención Masiva de Edición de OC OPEX
  And existen solicitudes de edición OPEX en estado "PENDIENTE" (estado = 1) vinculadas a un único Itemplan sin quiebres presupuestales
  And dicho Itemplan registra una solicitud de certificación retenida en estado "EN ESPERA DE EDICION" (estado = 4) con firmas completas (idEstadoFirma = 5)
  When el analista sube un archivo Excel válido con Código de Solicitud, Orden de Compra y Costo SAP y pulsa "btnSubirArchivo"
  Then el sistema valida las filas en memoria y despliega la grilla "tblPrevisualizacionEdicionOc" con badge "OK" en verde (#28a745)
  And habilita el botón "btnProcesar" mostrando el conteo de filas válidas en "lblFilasValidas"
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza las solicitudes de edición a "ATENDIDO" (estado = 2) y registra el nuevo Costo SAP en "planobra"
  And transiciona automáticamente la solicitud de certificación vinculada al estado "PENDIENTE" (estado = 1) (RN-MAS-008)
  And emite la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-005"
  And la solicitud de certificación queda habilitada de inmediato en HU-MAS-015

@HU-MAS-018 @business_rule @firmas_incompletas
Scenario: Atención de edición OPEX con certificación vinculada pendiente de firmas
  Given una solicitud de edición OPEX se encuentra en estado "PENDIENTE"
  And la solicitud de certificación vinculada en estado "4" aún no completa sus firmas digitales (idEstadoFirma != 5)
  When el analista procesa el lote de edición masiva
  Then la solicitud de edición se actualiza a "ATENDIDO" (estado = 2)
  And transiciona la solicitud de certificación al estado "EN ESPERA DE ACTA" (estado = 5) a la espera de las firmas digitales (RN-MAS-008)

@HU-MAS-018 @negative @validation
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionEdicionOc" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-OPX-DEV-006)
  And excluye dicha fila del conjunto de registros aptos para procesamiento

@HU-MAS-018 @negative @validation
Scenario: Rechazo de fila por campos obligatorios vacíos en el archivo
  Given una fila del archivo Excel carece del código de solicitud, de la orden de compra o del Costo SAP
  When el sistema parsea el archivo en memoria
  Then resalta la fila en color rojo indicando "DEBE INGRESAR CODIGO", "DEBE INGRESAR LA OC" o "DEBE INGRESAR EL COSTO SAP"

@HU-MAS-018 @negative @business_rule
Scenario: Rechazo de fila por solicitud previamente atendida o cancelada
  Given una solicitud de edición en el archivo ya cuenta con estado "ATENDIDO" (estado = 2) o "CANCELADO" (estado = 3)
  When el sistema evalúa la fila contra la base de datos
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-OPX-DEV-009) o "SOLICITUD CANCELADA" (MSG-MAS-OPX-DEV-010)

@HU-MAS-018 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el archivo cargado contiene únicamente filas con observaciones o errores (lblFilasValidas == 0)
  When finaliza el análisis preliminar en memoria
  Then el botón "btnProcesar" permanece deshabilitado
  And impide la apertura del modal de confirmación y el envío transaccional

@HU-MAS-018 @alternative @cancel
Scenario: Cancelación y descarte del lote pre-validado sin impacto en base de datos
  Given el analista visualiza la grilla de previsualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cancela en el diálogo modal
  Then el sistema limpia la memoria de la sesión y resetea la grilla y el formulario de carga
  And no realiza ninguna mutación en la base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote con sincronización de certificaciones $< 1.2\text{ s}$ para 500 registros.
* **Manejo de Errores y Seguridad:** Respeto estricto del estándar OAuth2 con Scope `mas_despliegue:orden_compra:atender_edicion_opex`. Validación de subida multipart con filtrado estricto de extensiones (`.xls`, `.xlsx`) y MIME-type Excel.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-006`, `RN-MAS-008`, `RN-GLO-001`, `RN-GLO-002`, `RN-GLO-003`), contratos OpenAPI formalizados y lógica de sincronización de actas verificada.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

