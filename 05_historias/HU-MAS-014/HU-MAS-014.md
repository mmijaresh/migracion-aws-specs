---
id: HU-MAS-014
title: "Atención Masiva en Lote de Certificación de Orden de Compra CAPEX"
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
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  event_broker: Apache Kafka (Amazon MSK)
  file_processing: Apache POI (Excel XLS/XLSX)
---

# HU-MAS-014 -- Atención Masiva en Lote de Certificación de Orden de Compra CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de cierre financiero en Más Despliegue
* **Quiero:** Descargar la plantilla oficial en formato Excel (2 columnas: `CODIGO SOLICITUD` y `CODIGO DE CERTIFICACION`), cargar el archivo con los Códigos de Certificación contables emitidos por SAP ERP, auditar en memoria la grilla previa de validaciones (verificación de longitud estricta de 10 dígitos, sustentación con 100% de firmas digitales del acta, ausencia de quiebres y unicidad de obra) y confirmar la persistencia atómica en lote
* **Para:** Consolidar el cierre financiero y contable masivo de las obras móviles con financiamiento CAPEX, garantizando que ninguna obra sea certificada sin el debido respaldo jerárquico de firmas digitales en el Acta de Certificación (`RN-MAS-008`), transicionando los Itemplans al estado definitivo `CERTIFICADO` y asociando de forma inmutable el código contable de 10 dígitos para la reportería y auditoría downstream.

## 2. Reglas de Negocio (RN)
* `RN-MAS-008` [Sincronización Obligatoria entre Firmas y Certificación / Bloqueante por Fila]: Para certificar una obra en lote se requiere que la solicitud de certificación se encuentre estrictamente en estado `PENDIENTE` (`estado = 1`), lo cual garantiza que el Acta de Certificación cuenta con el 100% de firmas digitales suscritas y aprobadas (`idEstadoFirma = 5`). Si la solicitud se encuentra en espera de firmas (`estado = 5`), es rechazada preventivamente con el mensaje `MSG-MAS-CRT-004`.
* `RN-MAS-CRT-001` [Validación Sintáctica de Código Contable de 10 Dígitos]: El Código Oficial de Certificación debe ser estrictamente una cadena numérica de exactamente 10 dígitos (`^[0-9]{10}$`). Valores alfabéticos, nulos o de longitud diferente son rechazados de inmediato con `MSG-MAS-CRT-001`.
* `RN-MAS-CRT-002` [Transición Definitiva de Obra a CERTIFICADO]: Al confirmarse la atención masiva, el sistema transiciona de forma atómica el Itemplan en `planobra` al estado final `CERTIFICADO` (`idEstadoPlan = 23`), registra el código contable de certificación, fija la fecha de certificación actual y actualiza la bandera `estado_oc_certi = 'ATENDIDO'`.
* `RN-GLO-001` [Auditoría Transaccional Inmutable]: Toda atención exitosa registra en la solicitud el `usuario_valida`, la `fecha_valida` (timestamp actual) y el log histórico de auditoría del expediente.
* `RN-GLO-002` [Concurrencia y Aislamiento]: El procesamiento del lote se ejecuta bajo aislamiento transaccional (`READ_COMMITTED`) y bloqueo optimista, previniendo dobles certificaciones concurrentes.
* `RN-GLO-003` [Trazabilidad E2E de Eventos de Integración]: El estado `CERTIFICADO` y el código contable quedan formalizados para su consolidación en reportes contables y emisión de eventos asíncronos en Kafka.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_certificacion`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/certificaciones/formato` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`) con celdas preformateadas en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/certificaciones/pre-validar` → Carga multipart/form-data del archivo Excel ($\le 5\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con contadores (`totalRegistros`, `totalValidos`, `totalObservados`) y detalle de filas con dictamen y observaciones de error (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/certificaciones/atender-lote` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza en `planobra` el estado a `CERTIFICADO` (`idEstadoPlan = 23`), asigna el código contable de 10 dígitos y marca `estado_oc_certi = 'ATENDIDO'`, emitiendo eventos Kafka. Retorna `200 OK` con `MSG-MAS-SUC-008`.
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización masiva de `estado = 2`, `codigo_certificacion = :codigo`, `usuario_valida = :userId`, `fecha_valida = CURRENT_TIMESTAMP` para `tipo_solicitud = 3`.
  * `planobra`: Actualización de `idEstadoPlan = 23` (`CERTIFICADO`), `codigo_certificacion = :codigo`, `fecha_certifica = CURRENT_TIMESTAMP`, `estado_oc_certi = 'ATENDIDO'` donde `itemplan = :itemplan`.
  * `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad con `tipo_accion = 'ATENCION MASIVA CERTIFICACION'`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.certificacion-atendida.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.certificacion_atendida` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-014 @smoke @happy_path
Scenario: Atención masiva conforme de solicitudes de certificación de Orden de Compra CAPEX
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_certificacion" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Certificación de OC CAPEX
  And existen solicitudes de certificación en estado "PENDIENTE" (estado = 1) con el 100% de firmas digitales aprobadas en el acta (RN-MAS-008)
  When el analista selecciona un archivo Excel válido con los Códigos de Solicitud y Códigos de Certificación de 10 dígitos y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCertificacion"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando el código de certificación, usuario validador y fecha actual
  And transiciona de forma definitiva el Itemplan en "planobra" al estado "CERTIFICADO" (idEstadoPlan = 23)
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-008"

@HU-MAS-014 @negative @validation
Scenario: Rechazo de fila por código de certificación con longitud distinta a 10 dígitos
  Given el analista carga un archivo Excel donde una fila contiene un código de certificación de 8 dígitos ("12345678") o caracteres alfabéticos
  When el sistema ejecuta la validación preliminar en memoria
  Then la fila se despliega en "tblPrevisualizacionCertificacion" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" (MSG-MAS-CRT-001)
  And excluye dicha fila del conjunto de registros aptos para certificación

@HU-MAS-014 @negative @business_rule
Scenario: Rechazo de fila por solicitud retenida en espera de firmas de acta
  Given una de las solicitudes en el archivo se encuentra retenida en estado "EN ESPERA DE ACTA" (estado = 5) por firmas incompletas
  When el sistema evalúa la fila contra la base de datos aplicando la regla "RN-MAS-008"
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "SOLICITUD EN ESPERA DE ACTA" (MSG-MAS-CRT-004)
  And bloquea la certificación de dicha obra hasta que concluya el circuito de firmas digitales

@HU-MAS-014 @negative @business_rule
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRT-003)
  And descuenta el registro del contador de filas procesables

@HU-MAS-014 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  And mantiene deshabilitado el botón "btnProcesar"
  And si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar." (MSG-MAS-CRT-011)

@HU-MAS-014 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  And limpia la grilla "tblPrevisualizacionCertificacion" y el formulario "frmCargaArchivo"
  And no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote $< 1.5\text{ s}$ para 500 registros.
* **Manejo de Errores y Seguridad:** Respeto estricto del estándar OAuth2 con Scope `mas_despliegue:orden_compra:atender_certificacion`. Manejo de carga multipart blindada contra inyecciones y validación estricta de MIME-type Excel.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-008`, `RN-MAS-CRT-001`, `RN-MAS-CRT-002`), contratos OpenAPI formalizados y modelo relacional validado con los lineamientos de arquitectura.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

