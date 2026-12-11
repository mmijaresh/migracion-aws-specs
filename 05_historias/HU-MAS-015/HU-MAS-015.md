---
id: HU-MAS-015
title: "Atención Masiva en Lote de Certificación de Orden de Compra OPEX"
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
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-015 -- Atención Masiva en Lote de Certificación de Orden de Compra OPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto operativo en Más Despliegue
* **Quiero:** Descargar la plantilla oficial de certificación OPEX en formato Excel (2 columnas: `CODIGO SOLICITUD` y `CODIGO DE CERTIFICACION`), cargar el archivo con los Códigos de Certificación emitidos por SAP ERP para centros de costo (CECO), auditar en memoria la grilla previa de validaciones (verificación de 10 dígitos numéricos, sustento con 100% de firmas del acta, ausencia de quiebres y unicidad de obra) y confirmar la persistencia atómica en lote
* **Para:** Consolidar el cierre financiero de las obras móviles con financiamiento OPEX, garantizando que ninguna obra sea certificada sin el respaldo íntegro de firmas digitales del Acta de Certificación (`RN-MAS-008`), transicionando los Itemplans al estado `CERTIFICADO`, sincronizando automáticamente el estado de las bolsas matrices a `Pre-Liquidado` cuando aplique a obras hijas (`RN-MAS-COP-001`) y manteniendo la trazabilidad requerida por auditoría de costos.

## 2. Reglas de Negocio (RN)
* `RN-MAS-008` [Sincronización Obligatoria entre Firmas y Certificación / Bloqueante por Fila]: Para certificar una obra OPEX en lote se requiere que la solicitud se encuentre estrictamente en estado `PENDIENTE` (`estado = 1`), confirmando que el Acta de Certificación cuenta con el 100% de firmas digitales suscritas (`idEstadoFirma = 5`). Si la solicitud se encuentra en espera de firmas (`estado = 5`), es rechazada preventivamente con `MSG-MAS-COP-008`.
* `RN-MAS-010` [Imputación Presupuestaria Condicional y Excluyente (OPEX)]: Valida que las solicitudes correspondan a gasto operativo (`tipo_solicitud = 3`), afectando centros de costo sin imputación a PEPs de inversión.
* `RN-MAS-CRT-001` [Validación Sintáctica de Código Contable de 10 Dígitos]: El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos (`^[0-9]{10}$`). Valores alfabéticos, nulos o de longitud diferente son rechazados con `MSG-MAS-COP-003`.
* `RN-MAS-COP-001` [Sincronización Automática de Bolsa Matriz]: Si la obra certificada es una obra hija (`flg_hijo = 1` asociada a `itemplan_bolsa`), la persistencia atómica actualiza automáticamente la bolsa matriz `planobra_bolsa` a estado `Pre-Liquidado` (`ID_ESTADO_PRE_LIQUIDADO`) y registra la traza en `itemplan_bolsa_log`.
* `RN-GLO-001` [Auditoría Transaccional Inmutable]: Toda atención exitosa registra en la solicitud el `usuario_valida`, la `fecha_valida` (timestamp actual) y el log histórico de auditoría.
* `RN-GLO-002` [Concurrencia y Aislamiento]: El procesamiento del lote se ejecuta bajo aislamiento transaccional (`READ_COMMITTED`) y bloqueo optimista, previniendo dobles certificaciones concurrentes.
* `RN-GLO-003` [Trazabilidad E2E de Eventos de Integración]: El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes financieros y eventos Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_certificacion_opex`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "OPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/certificaciones-opex/formato` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`) con celdas preformateadas en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/certificaciones-opex/pre-validar` → Carga multipart/form-data del archivo Excel ($\le 5\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con contadores (`totalRegistros`, `totalValidos`, `totalObservados`, `totalBolsa`) y detalle de filas con dictamen (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/certificaciones-opex/atender-lote` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `itemplan_solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza en `planobra` el estado a `CERTIFICADO` (`idEstadoPlan = 23`), asigna código de certificación de 10 dígitos, sincroniza `planobra_bolsa` a `Pre-Liquidado` si `flg_hijo = 1` y publica eventos Kafka. Retorna `200 OK` con `MSG-MAS-SUC-009`.
* **Modelo Relacional (DDL SQL):**
  * `itemplan_solicitud_orden_compra`: Actualización masiva de `estado = 2`, `codigo_certificacion = :codigo`, `usuario_valida = :userId`, `fecha_valida = CURRENT_TIMESTAMP` para `tipo_solicitud = 3`.
  * `planobra`: Actualización de `idEstadoPlan = 23` (`CERTIFICADO`), `codigo_certificacion = :codigo`, `fecha_certifica = CURRENT_TIMESTAMP`, `estado_oc_certi = 'ATENDIDO'`.
  * `planobra_bolsa`: Actualización de estado a `Pre-Liquidado` cuando la obra hija está asociada a una bolsa matriz.
  * `itemplan_bolsa_log` y `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad y auditoría.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.certificacion-opex-atendida.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.certificacion_opex_atendida` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-015 @smoke @happy_path
Scenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra OPEX
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion_opex" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Certificación de OC OPEX
  And existen solicitudes de certificación OPEX en estado "PENDIENTE" (estado = 1) con el 100% de firmas aprobadas en el acta (RN-MAS-008)
  When el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Códigos de Certificación de 10 dígitos y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCertificacionOpex"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando el código de certificación, usuario validador y fecha actual
  And transiciona de forma definitiva el Itemplan en "planobra" al estado "CERTIFICADO" (idEstadoPlan = 23)
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-009"

@HU-MAS-015 @happy_path @bolsa
Scenario: Certificación masiva de obra OPEX hija con actualización automática de bolsa matriz
  Given una de las solicitudes válidas cargadas corresponde a una obra hija (flg_hijo = 1) vinculada a una obra bolsa matriz (itemplan_bolsa)
  When el sistema confirma la persistencia del lote de certificación
  Then actualiza el Itemplan hijo al estado "CERTIFICADO" (idEstadoPlan = 23)
  And actualiza automáticamente la bolsa matriz a estado "ID_ESTADO_PRE_LIQUIDADO" (RN-MAS-COP-001)
  And registra el evento de actualización histórica en la bitácora "itemplan_bolsa_log"

@HU-MAS-015 @negative @validation
Scenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Given el analista carga un archivo Excel donde una fila contiene un código de certificación de 5 dígitos ("98765") o caracteres alfanuméricos
  When el sistema ejecuta la validación preliminar en memoria
  Then la fila se despliega en "tblPrevisualizacionCertificacionOpex" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-COP-003)
  And excluye dicha fila del conjunto de registros aptos para certificación

@HU-MAS-015 @negative @business_rule
Scenario: Rechazo de fila por solicitud retenida en espera de firmas de acta
  Given una de las solicitudes en el archivo se encuentra retenida en estado "EN ESPERA DE ACTA" (estado = 5) por firmas incompletas
  When el sistema evalúa la fila contra la base de datos aplicando la regla "RN-MAS-008"
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-COP-008)
  And bloquea la certificación de dicha obra hasta que concluya el circuito de firmas digitales

@HU-MAS-015 @negative @business_rule
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-COP-007)
  And descuenta el registro del contador de filas procesables

@HU-MAS-015 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  And mantiene deshabilitado el botón "btnProcesar"
  And si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar" (MSG-MAS-COP-015)

@HU-MAS-015 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  And limpia la grilla "tblPrevisualizacionCertificacionOpex" y el formulario "frmCargaArchivo"
  And no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote $< 1.5\text{ s}$ para 500 registros con sincronización de bolsas.
* **Seguridad y Control Presupuestal:** Scope OAuth2 `mas_despliegue:orden_compra:atender_certificacion_opex`. Aislamiento estricto de gasto OPEX (CECO) sin imputación de cuentas CAPEX (`RN-MAS-010`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-008`, `RN-MAS-010`, `RN-MAS-CRT-001`, `RN-MAS-COP-001`), contratos OpenAPI formalizados y modelo relacional validado con los lineamientos de arquitectura.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

