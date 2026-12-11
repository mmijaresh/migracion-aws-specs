---
id: HU-MAS-013
title: "Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-010
applicable_business_rules:
  - RN-MAS-024
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
  - RN-MAS-DOM-001
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-013 -- Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto de capital en Más Despliegue
* **Quiero:** Descargar la plantilla oficial en Excel (2 columnas: `CODIGO SOLICITUD` y `ORDEN COMPRA`), cargar el archivo con los expedientes desestimados comunicados por SAP ERP, auditar en memoria la grilla previa de validaciones (verificación de estado pendiente, unicidad de obra vinculada y ausencia de quiebres) y confirmar la persistencia atómica en lote
* **Para:** Procesar de forma centralizada la baja formal de posiciones de compra canceladas en SAP, evitando discrepancias presupuestales en proyectos de inversión CAPEX, liberando los expedientes administrativos de las obras móviles sin inducir estados inválidos (garantizando aislamiento de dominio sin transición a obra trunca) y registrando la auditoría transaccional requerida.

## 2. Reglas de Negocio (RN)
* `RN-MAS-024` [Integridad Transaccional / Bloqueante por Fila]: La solicitud debe existir en el sistema con `tipo_solicitud = 4` (Anulación), encontrarse en estado `PENDIENTE` (`estado = 1`), estar vinculada a un único Itemplan activo (`cant = 1`) y no registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`). Caso contrario, se rechaza la fila en la grilla previa con su mensaje específico (`MSG-MAS-ANL-001..006`).
* `RN-MAS-DOM-001` [Aislamiento Estricto de Dominio / Arquitectura]: En Más Despliegue, la atención de anulación de OC no transiciona las obras al estado de "Obra Trunca" (concepto restringido al dominio Fija). La obra mantiene su estado operativo y regulariza su expediente asentando `estado_oc_anula_pos = 'ATENDIDO'`.
* `RN-GLO-001` [Auditoría Transaccional Inmutable]: Toda atención exitosa registra en la solicitud el `usuario_valida`, la `fecha_valida` (timestamp actual) y la vinculación en el maestro de obra (`solicitud_oc_anula_pos`).
* `RN-GLO-002` [Concurrencia y Aislamiento]: El procesamiento del lote se ejecuta dentro de una transacción atómica con aislamiento `READ_COMMITTED` y bloqueo optimista, previniendo dobles atenciones concurrentes.
* `RN-GLO-003` [Trazabilidad E2E de Eventos de Integración]: Las bajas de posiciones quedan formalizadas para su consolidación en reportes contables downstream y emisión de eventos asíncronos en Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_anulacion`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/anulaciones/formato` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 2 columnas (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/anulaciones/pre-validar` → Carga multipart/form-data del archivo Excel ($\le 5\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con contadores (`totalRegistros`, `totalValidos`, `totalObservados`) y detalle de filas con dictamen (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/anulaciones/atender-lote` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza en `planobra` el campo `estado_oc_anula_pos = 'ATENDIDO'` vinculando `solicitud_oc_anula_pos`, registra auditoría y publica eventos Kafka. Retorna `200 OK` con `MSG-MAS-SUC-007`.
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización masiva de `estado = 2`, `usuario_valida`, `fecha_valida` para `tipo_solicitud = 4`.
  * `planobra`: Actualización de `estado_oc_anula_pos = 'ATENDIDO'` y `solicitud_oc_anula_pos = :codigoSolicitud`.
  * `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad con `tipo_accion = 'ATENCION MASIVA ANULACION'`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.anulacion-atendida.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.anulacion_atendida` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-013 @smoke @happy_path
Scenario: Atención masiva conforme de solicitudes de anulación de Orden de Compra CAPEX
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_anulacion" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Anulación de OC CAPEX
  And existen solicitudes de anulación de OC en estado "PENDIENTE" (estado = 1) asociadas a un único Itemplan y sin quiebres presupuestales
  When el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Órdenes de Compra y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionAnulacion"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) con el usuario validador y fecha actual
  And actualiza en el expediente de la obra el campo "estado_oc_anula_pos = 'ATENDIDO'" y vincula la solicitud
  And no transiciona la obra al estado de Obra Trunca preservando el modelo de Más Despliegue (RN-MAS-DOM-001)
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-007"

@HU-MAS-013 @negative @validation
Scenario: Rechazo de fila en grilla por solicitud no existente o inválida
  Given el usuario carga un archivo Excel donde una fila contiene un código de solicitud que no existe en la base de datos
  When el sistema ejecuta la validación preliminar en memoria
  Then la fila se despliega en "tblPrevisualizacionAnulacion" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje literal "SOLICITUD NO RECONOCIDA" (MSG-MAS-ANL-001)
  And excluye dicha fila del conjunto de registros aptos para persistencia transaccional

@HU-MAS-013 @negative @business_rule
Scenario: Rechazo de fila en grilla por solicitud con quiebre presupuestal activo
  Given una de las solicitudes cargadas en el archivo registra un quiebre presupuestal no resuelto (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-ANL-002)
  And descuenta el registro del contador de filas procesables

@HU-MAS-013 @negative @business_rule
Scenario: Rechazo de fila por solicitud de anulación previamente atendida o cancelada
  Given una de las solicitudes en el archivo ya fue atendida previamente (estado = 2) o se encuentra cancelada (estado = 3)
  When el sistema evalúa la fila contra la base de datos
  Then marca la fila con estado "ERROR"
  And muestra en la columna Observación el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-ANL-005) o "SOLICITUD CANCELADA" (MSG-MAS-ANL-006) según corresponda
  And no permite su reprocesamiento en el lote

@HU-MAS-013 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o errores
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  And mantiene deshabilitado el botón "btnProcesar"
  And si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar." (MSG-MAS-ANL-009)

@HU-MAS-013 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionAnulacion" y el formulario "frmCargaArchivo"
  Y no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA Rendimiento:** 
  * Descarga de plantilla Excel $< 400\text{ ms}$ en $p95$.
  * Parseo y validación en memoria de lotes de hasta 500 filas $< 2.5\text{ s}$ en $p95$.
  * Persistencia transaccional atómica del lote $< 3\text{ s}$ en $p95$.
* **NFR Concurrencia y Aislamiento:** Bloqueo a nivel de fila y aislamiento `READ_COMMITTED` con reintentos automáticos ante contención transaccional.
* **NFR Seguridad:** Token JWT con cifrado TLS 1.3 y sanitización estricta de extensiones (`.xls`, `.xlsx`).
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en backend y frontend.
* **DoR Checklist (Definition of Ready):**
  - [x] Reglas de negocio catalogadas en el SSOT (`RN-MAS-024`, `RN-MAS-DOM-001`, `RN-GLO-001..003`).
  - [x] Catálogo de mensajes unificado (`MSG-MAS-SUC-007`, `MSG-MAS-ANL-001..009`, `MSG-MAS-CNF-009`).
  - [x] Contratos OpenAPI y esquema DDL validados contra el arquetipo Spring Boot 3.
  - [x] Criterios BDD en Gherkin cubriendo casos Happy Path, rechazo por quiebre, estado y cancelación.
* **DoD Checklist (Definition of Done):**
  - [x] Componentes Angular 18+ implementados con signals reactivos y control de permisos.
  - [x] Servicio Spring Boot 3 con transaccionalidad atómica y pruebas unitarias con Testcontainers.
  - [x] SonarQube Quality Gate Passed (0 bugs, 0 vulnerabilidades, deuda técnica $< 5\%$).
  - [x] Eventos Kafka formalizados y documentación sincronizada en repositorio Docs-as-Code.
