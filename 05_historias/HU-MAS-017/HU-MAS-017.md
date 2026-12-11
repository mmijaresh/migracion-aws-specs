---
id: HU-MAS-017
title: "Atención Masiva en Lote de Edición de Orden de Compra CAPEX"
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
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-017 -- Atención Masiva en Lote de Edición de Orden de Compra CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control presupuestal CAPEX en Más Despliegue
* **Quiero:** Descargar la plantilla oficial de edición de OC en formato Excel (3 columnas: `CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las adendas contractuales aprobadas en SAP ERP, auditar en memoria la grilla previa de validaciones (existencia de la solicitud, unicidad de obra vinculada, ausencia de quiebres y estado pendiente) y confirmar la persistencia atómica en lote
* **Para:** Sincronizar masiva y atómicamente los ajustes económicos generados tras la liquidación técnica de obra con SAP ERP, actualizar el compromiso de inversión de capital en HubLean (`costo_sap`), marcar `estado_oc_dev = 'ATENDIDO'`, y sincronizar automáticamente el estado de las solicitudes de certificación contable retenidas por adenda (`RN-MAS-008`), transitándolas a `PENDIENTE` (`1`) si el acta cuenta con todas sus firmas digitales o a `EN ESPERA DE ACTA` (`5`) si aún restan suscripciones, habilitando el posterior cierre y certificación en `HU-MAS-014`.

## 2. Reglas de Negocio (RN)
* `RN-MAS-006` [Disparo Condicional de Solicitud de Edición de OC / Adenda]: Toda variación económica que incremente o reduzca el monto de la orden de compra original requiere una solicitud de edición atendida formalmente por GETEC antes de consolidar el nuevo costo oficial en el maestro de obra (`planobra`).
* `RN-MAS-008` [Sincronización Obligatoria entre Edición de OC y Firmas para Certificar]: Cuando una obra cuenta con una solicitud de certificación contable paralela retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención de la edición desencadena automáticamente la sincronización de la certificación:
  - Si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`): La certificación transita a `PENDIENTE` (`1`), habilitándola para que GETEC asigne el código contable en `HU-MAS-014`.
  - Si aún faltan firmas digitales por suscribir (`idEstadoFirma != 5`): La certificación transita a `EN ESPERA DE ACTA` (`5`).
* `RN-GLO-001` [Auditoría Transaccional Inmutable]: Toda atención masiva registra usuario validador (`idUsuario`), timestamp actual y trazabilidad de los costos actualizados en la solicitud y en la obra.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* `RN-GLO-003` [Trazabilidad E2E de Eventos de Integración]: Los cambios de costo y transiciones de estado quedan disponibles para consultas downstream en las consolas de gestión de obra y eventos Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_edicion_capex`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/edicion/plantilla` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`) preformateadas en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/capex/edicion/validar` → Carga multipart/form-data del archivo Excel ($\le 10\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con contadores (`totalFilas`, `filasValidas`, `filasObservadas`) y detalle de filas con dictamen (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/capex/edicion/procesar` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza en `planobra` el `costo_sap` y la bandera `estado_oc_dev = 'ATENDIDO'`, sincroniza certificaciones retenidas conforme a `RN-MAS-008` y publica eventos Kafka. Retorna `200 OK` con `MSG-MAS-SUC-002`.
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización masiva de `estado = 2`, `costo_sap = :costo`, `usuario_valida = :userId`, `fecha_valida = CURRENT_TIMESTAMP` para `tipo_solicitud = 2`.
  * `planobra`: Actualización de `costo_sap = :costo`, `estado_oc_dev = 'ATENDIDO'`, `solicitud_oc_dev = :codigoSolicitud`.
  * `solicitud_orden_compra` (certificación vinculada): Actualización condicional a `estado = 1` (si firmas completas) o `estado = 5` (si firmas incompletas) para `tipo_solicitud = 3 AND estado = 4`.
  * `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad con `tipo_accion = 'ATENCION MASIVA EDICION CAPEX'`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.edicion-capex-atendida.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.edicion_capex_atendida` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-017 @smoke @happy_path
Scenario: Atención masiva conforme de solicitudes de edición de Orden de Compra CAPEX
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_edicion_capex" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Edición de OC CAPEX
  And existen solicitudes de edición CAPEX en estado "PENDIENTE" (estado = 1) sin quiebres presupuestales activos
  When el analista selecciona un archivo Excel válido con 3 columnas (Solicitud, OC, Costo SAP) y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionEdicionOc"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) y en "planobra" marca "estado_oc_dev = ATENDIDO" y actualiza "costo_sap"
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-002"

@HU-MAS-017 @happy_path @desbloqueo_certificacion
Scenario: Sincronización automática de certificación retenida por adenda con firmas completas
  Given una solicitud de edición válida vinculada a un Itemplan que registra una certificación en estado "EN ESPERA DE EDICION" (estado = 4)
  And el acta de certificación cuenta con el 100% de firmas digitales aprobadas (idEstadoFirma = 5)
  When el sistema procesa la atención de la edición
  Then transiciona automáticamente la solicitud de certificación al estado "PENDIENTE" (estado = 1) (RN-MAS-008)
  And habilita dicha solicitud para la asignación del código contable en HU-MAS-014

@HU-MAS-017 @happy_path @desbloqueo_certificacion
Scenario: Sincronización automática de certificación retenida con firmas pendientes
  Given una solicitud de edición válida vinculada a un Itemplan con certificación en estado "4"
  But el acta de certificación aún no cuenta con la totalidad de firmas digitales suscritas (idEstadoFirma != 5)
  When se confirma la atención masiva de la edición
  Then transiciona automáticamente la solicitud de certificación al estado "EN ESPERA DE ACTA" (estado = 5)

@HU-MAS-017 @negative @business_rule
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes de edición cargadas registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-DEV-002)
  And descuenta el registro del contador de filas procesables

@HU-MAS-017 @negative @validation
Scenario: Rechazo de fila por solicitud no reconocida en base de datos
  Given una fila contiene un código de solicitud que no existe en el sistema ("SOC-9999-000000")
  When el sistema analiza el archivo en memoria
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "SOLICITUD NO RECONOCIDA" (MSG-MAS-DEV-001)

@HU-MAS-017 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblFilasValidas = 0)
  And mantiene deshabilitado el botón "btnProcesar"

@HU-MAS-017 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  And limpia la grilla "tblPrevisualizacionEdicionOc" y el formulario "frmCargaArchivo"
  And no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote $< 1.5\text{ s}$ para 500 registros con sincronización en cascada de certificaciones.
* **Seguridad y Control Presupuestal:** Scope OAuth2 `mas_despliegue:orden_compra:atender_edicion_capex`. Aislamiento estricto de gasto de capital CAPEX y trazabilidad inmutable de adendas.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-006`, `RN-MAS-008`), contratos OpenAPI formalizados y modelo relacional validado con los lineamientos de arquitectura.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

