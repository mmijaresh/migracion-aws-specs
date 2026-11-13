---
id: HU-MAS-020
title: "Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX"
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
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-020 -- Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`), Soporte Técnico Nivel 2 (`ROLE_SOPORTE_N2`) o Administrador de Despliegue (`ROLE_ADMIN_DESPLIEGUE`) con facultades de control y regularización operativa en Más Despliegue
* **Quiero:** Descargar la plantilla oficial en formato Excel (1 columna: `CODIGO SOLICITUD`), cargar el archivo con las solicitudes de Certificación de Orden de Compra OPEX retenidas en estado `EN ESPERA DE ACTA` (`estado = 5`), auditar en memoria la grilla previa de validaciones (verificación de existencia en base de datos, financiamiento OPEX, unicidad de Itemplan asociado y estado inicial estricto en `5`), y confirmar la persistencia atómica en lote
* **Para:** Desbloquear administrativamente y en bloque las solicitudes de certificación OPEX cuyas actas de conformidad han completado su circuito de suscripción de firmas o han sido regularizadas administrativamente (`RN-MAS-008`), transicionándolas al estado `PENDIENTE` (`estado = 1`) y permitiendo que queden inmediatamente disponibles en la cola de trabajo de [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015.md) para recibir el Código Oficial de Certificación contable de SAP ERP, erradicando cuellos de botella operativos y desacoplando la dependencia de usuarios hardcodeados legacy (`RN-GLO-002`, `RN-MAS-010`).

## 2. Reglas de Negocio (RN)
* `RN-MAS-008` [Sincronización de Actas y Certificación / Bloqueante por Fila]: Toda solicitud de certificación de Orden de Compra OPEX en estado `EN ESPERA DE ACTA` (`estado = 5`) requiere la constatación de firmas digitales completadas o la regularización administrativa autorizada para transitar al estado `PENDIENTE` (`estado = 1`), condición indispensable para que GETEC pueda imputar el código contable de certificación en [HU-MAS-015](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-015/HU-MAS-015.md). Cualquier solicitud que ya se encuentre en `PENDIENTE` (`1`), `ATENDIDO` (`2`), `CANCELADO` (`3`) o `PDT DE EDICIÓN` (`4`) es rechazada con su mensaje tipificado (`MSG-MAS-TOP-004` a `MSG-MAS-TOP-007`).
* `RN-MAS-010` [Aislamiento Presupuestal OPEX]: Esta consola aplica exclusivamente sobre solicitudes asociadas a proyectos de gasto operativo (**OPEX**), verificando la imputación a Centros de Costo (CECO), Cuentas Contables y Áreas Funcionales, e inhibiendo la mezcla con órdenes de inversión de capital (CAPEX).
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Toda transición masiva persiste en la entidad de solicitud el usuario ejecutor (`usuario_to_pndte`), la marca temporal exacta de la transición (`fecha_to_pndte = CURRENT_TIMESTAMP`) y genera un registro de auditoría en la bitácora transaccional.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: El procesamiento por lote se ejecuta bajo aislamiento transaccional (`READ_COMMITTED`) con bloqueo atómico de los registros involucrados, impidiendo dobles transiciones concurrentes sobre una misma solicitud.
* `RN-GLO-003` [Trazabilidad E2E de Eventos de Integración]: Las solicitudes exitosamente promovidas al estado `PENDIENTE` quedan reflejadas en tiempo real para las consultas de la consola de certificación OPEX y emiten eventos de dominio en Apache Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC`, `ROLE_SOPORTE_N2` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:transitar_actas_opex`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "OPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/plantilla` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 1 columna (`CODIGO SOLICITUD`) con celda preformateada en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/validar` → Carga `multipart/form-data` del archivo Excel ($\le 10\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con métricas de lote (`totalFilas`, `filasValidas`, `filasObservadas`) y detalle de filas con dictamen `"OK"` o códigos de error (`MSG-MAS-TOP-001` .. `MSG-MAS-TOP-007`).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/transicion-actas/procesar` → Procesamiento transaccional `@Transactional` del lote de códigos de solicitud válidos. Actualiza `solicitud_orden_compra` a estado `1` (`PENDIENTE`), asigna `usuario_to_pndte` y `fecha_to_pndte`, registra auditoría y emite evento Kafka. Retorna `200 OK` con `MSG-MAS-SUC-007`.
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización masiva de `estado = 1`, `usuario_to_pndte = :usuario`, `fecha_to_pndte = CURRENT_TIMESTAMP` para `codigo_solicitud IN (...) AND estado = 5 AND tipo_solicitud = 3 AND tipo_presupuesto = 'OPEX'`.
  * `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad con `tipo_accion = 'TRANSICION_MASIVA_ACTAS_OPEX_A_PENDIENTE'`, registrando estado anterior `5` y estado nuevo `1`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.solicitud-transicionada-pendiente-opex.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.solicitud_transicionada_pendiente_opex` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-020 @smoke @happy_path
Scenario: Transición masiva conforme de solicitudes OPEX en espera de acta a estado pendiente
  Given el usuario con rol "ROLE_GETEC" o "ROLE_SOPORTE_N2" y scope "mas_despliegue:orden_compra:transitar_actas_opex" está autenticado en HubLean
  And accede a la consola de Transición Masiva de Solicitudes a Pendiente OPEX
  And cuenta con solicitudes de certificación OPEX en estado "EN ESPERA DE ACTA" (estado = 5) asociadas a un único Itemplan (cant = 1)
  When el usuario sube un archivo Excel válido con los Códigos de Solicitud y pulsa "btnSubirArchivo"
  Then el sistema valida las filas en memoria y despliega la grilla "tblPrevisualizacionTransicion"
  And marca los registros conformes con badge "OK" en color verde (#28a745)
  And habilita el botón "btnProcesar" mostrando el conteo de filas válidas en "lblFilasValidas"
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "PENDIENTE" (estado = 1)
  And registra los campos "usuario_to_pndte" y "fecha_to_pndte" con la marca temporal actual
  And emite la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-007"
  And las solicitudes quedan habilitadas para su certificación masiva en HU-MAS-015

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por solicitud OPEX que ya se encuentra en estado pendiente
  Given una solicitud en el archivo ya cuenta con estado "PENDIENTE" (estado = 1)
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionTransicion" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD PENDIENTE" (MSG-MAS-TOP-004)
  And excluye dicha fila del conjunto de registros aptos para la transición

@HU-MAS-020 @negative @business_rule
Scenario: Rechazo de fila por solicitud OPEX en espera de adenda de edición de OC
  Given una solicitud en el archivo se encuentra en trámite de edición económica (estado = 4)
  When el sistema evalúa la fila contra la base de datos
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD SE ENCUENTRA PDT DE EDICION" (MSG-MAS-TOP-007)
  And bloquea la regularización directa para preservar el flujo de adendas de costo (RN-MAS-006)

@HU-MAS-020 @negative @business_rule
Scenario: Rechazo de fila por solicitud OPEX atendida previamente o cancelada
  Given una solicitud en el archivo registra estado "ATENDIDO" (estado = 2) o "CANCELADO" (estado = 3)
  When se procesa el análisis en memoria
  Then el sistema resalta la fila en color rojo con el mensaje "SOLICITUD ATENDIDA" (MSG-MAS-TOP-005) o "SOLICITUD CANCELADA" (MSG-MAS-TOP-006)
  And descuenta el registro del contador de filas procesables

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por código de solicitud inexistente en base de datos
  Given una fila contiene un código de solicitud que no existe en el sistema ("SOC-9999-000999")
  When el sistema ejecuta la búsqueda preliminar
  Then marca la fila con "SOLICITUD NO RECONOCIDA" (MSG-MAS-TOP-001) e incrementa el contador "lblFilasObservadas"

@HU-MAS-020 @negative @validation
Scenario: Rechazo de fila por solicitud OPEX con vinculación anómala de Itemplans
  Given una solicitud no registra ningún Itemplan asociado (cant == 0) o registra múltiples Itemplans vinculados (cant > 1)
  When se ejecuta la validación del lote
  Then el sistema marca la fila con "SOLICITUD SIN ITMEPLAN ASOCIADO" (MSG-MAS-TOP-002) o "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" (MSG-MAS-TOP-003)

@HU-MAS-020 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el archivo cargado contiene únicamente filas con observaciones o errores (lblFilasValidas == 0)
  When finaliza el análisis preliminar en memoria
  Then el botón "btnProcesar" permanece deshabilitado
  And impide la apertura del modal de confirmación y el envío transaccional

@HU-MAS-020 @security @rbac
Scenario: Denegación de acceso a la consola por falta de scope administrativo
  Given un usuario sin el scope "mas_despliegue:orden_compra:transitar_actas_opex" ni rol autorizado intenta ingresar a la consola
  When el interceptor de seguridad evalúa el token JWT
  Then bloquea el acceso con código HTTP 403 Forbidden
  And emite el mensaje "Acceso denegado: se requiere rol de administrador de actas" (MSG-MAS-TOP-010)

@HU-MAS-020 @alternative @cancel
Scenario: Cancelación y descarte del lote pre-validado sin impacto en base de datos
  Given el analista visualiza la grilla de previsualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cancela en el diálogo modal
  Then el sistema limpia la memoria de la sesión y resetea la grilla y el formulario de carga
  And no realiza ninguna mutación en la base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote $< 1.0\text{ s}$ para 500 registros.
* **Manejo de Errores y Seguridad:** Respeto estricto del estándar OAuth2 con Scope `mas_despliegue:orden_compra:transitar_actas_opex`. Validación de subida multipart con filtrado estricto de extensiones (`.xls`, `.xlsx`) y MIME-type Excel. Desacoplamiento definitivo de nombres de usuario hardcodeados legacy.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-008`, `RN-MAS-010`, `RN-GLO-001`, `RN-GLO-002`, `RN-GLO-003`), contratos OpenAPI formalizados y aislamiento estricto de Bounded Context.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

