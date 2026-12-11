---
id: HU-MAS-016
title: "Atención Masiva en Lote de Creación de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-009
applicable_business_rules:
  - RN-MAS-003
  - RN-MAS-010
  - RN-MAS-016
  - RN-MAS-024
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

# HU-MAS-016 -- Atención Masiva en Lote de Creación de Orden de Compra OPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto operativo en Más Despliegue
* **Quiero:** Descargar la plantilla oficial de creación OPEX en formato Excel (4 columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las compras imputadas a gasto operativo (OPEX/CECO) emitidas en SAP ERP, auditar en memoria la grilla previa de validaciones (verificación de longitud y formato de 10 dígitos numéricos en OC, unicidad de OC en lote y en base de datos, ausencia de quiebres presupuestales y estado pendiente) y confirmar la persistencia atómica en lote
* **Para:** Sincronizar masiva y concurrentemente los compromisos financieros de gasto operativo emitidos en SAP ERP con HubLean, garantizar la integridad contable imputando correctamente contra centros de costo operativos (CECO) y cuentas de gasto (`RN-MAS-010`), evitar colisiones de órdenes de compra duplicadas (`RN-MAS-024`), fijar la posición invariable `1` (`RN-MAS-016`), transicionar automáticamente las obras de `PDT. OC` a **`EN OBRA`** (`idEstadoPlan = 3`), aprobar las PTRs de planta interna y disparar las notificaciones asíncronas a Sites Inventory cuando aplique desmontaje o baja de sitio.

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Datos Mandatorios para Atención de Creación de OC por GETEC]: Toda carga batch de creación exige estrictamente los cuatro atributos de sincronización con SAP ERP: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`. Si alguna celda está vacía, se rechaza la fila con `MSG-MAS-OPX-001`, `002` o `003`.
* `RN-MAS-010` [Tratamiento Presupuestario de Líneas OPEX y CECO]: Las órdenes de compra OPEX imputan fondos a bolsas presupuestales de gasto operativo y centros de costo (CECO) de mantenimiento, sin imputación de elementos PEP de inversión.
* `RN-MAS-016` [Forzado Invariable de Posición de Ítem: PO = 1]: La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra y órdenes de compra derivadas.
* `RN-MAS-024` [Unicidad de OC y Control de Quiebres en Carga Masiva]: La atención exige que la OC sea estrictamente numérica de 10 dígitos (`^[0-9]{10}$`), no duplicada en el archivo ni en base de datos, que la solicitud esté en estado `PENDIENTE` (`1`) y que la obra no registre quiebres presupuestales activos. Al atenderse, el Itemplan transita automáticamente a `EN OBRA` (`idEstadoPlan = 3`).
* `RN-GLO-001` [Auditoría Transaccional Inmutable]: Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los cambios de estado del Itemplan.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* `RN-GLO-003` [Hitos Documentales y Notificaciones de Integración]: Sincronización asíncrona con Sites Inventory para actualizar el estado operativo de los elementos de red en desmontaje o baja de sitio al transitar la obra a `EN OBRA`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_creacion_opex`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "OPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/opex/creacion/plantilla` → Descarga binaria del archivo Excel plantilla `formato_carga_sol_opex.xls` de 4 columnas preformateadas en texto (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/creacion/validar` → Carga multipart/form-data del archivo Excel ($\le 10\text{ MB}$), parseo en memoria y validación fila por fila. Retorna DTO con contadores (`totalFilas`, `filasValidas`, `filasObservadas`) y detalle de filas con dictamen (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/opex/creacion/procesar` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `itemplan_solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza en `planobra` el estado a `EN OBRA` (`idEstadoPlan = 3`), asocia OC, Cesta, Costo SAP, fija posición en `1`, aprueba PTRs de planta interna si aplica, notifica a Sites Inventory y publica eventos Kafka. Retorna `200 OK` con `MSG-MAS-SUC-001`.
* **Modelo Relacional (DDL SQL):**
  * `itemplan_solicitud_orden_compra`: Actualización masiva de `estado = 2`, `cesta = :cesta`, `orden_compra = :oc`, `costo_sap = :costo`, `usuario_valida = :userId`, `fecha_valida = CURRENT_TIMESTAMP` para `tipo_solicitud = 1`.
  * `planobra`: Actualización de `idEstadoPlan = 3` (`EN OBRA`), `estado_sol_oc = 'ATENDIDO'`, `orden_compra = :oc`, `cesta = :cesta`, `costo_sap = :costo`, `posicion = 1`.
  * `ptr_planta_interna`: Aprobación y actualización operativa de expedientes vinculados.
  * `log_seguimiento_sol_oc_rpa`: Inserción de trazabilidad y auditoría.
* **Integración y Eventos Asíncronos:**
  * Sites Inventory: Integración HTTP REST para notificación de desmontaje / baja de sitio (`/api/v1/sites-inventory/movimientos/desmontaje`).
  * Apache Kafka: Tópico `telecom.mas-despliegue.orden-compra.creacion-opex-atendida.v1` (CloudEvents 1.0 JSON).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-016 @smoke @happy_path
Scenario: Atención masiva conforme de solicitudes de creación de Orden de Compra OPEX
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_creacion_opex" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Creación de OC OPEX
  And existen solicitudes de creación OPEX en estado "PENDIENTE" (estado = 1) sin quiebres presupuestales activos
  When el analista selecciona un archivo Excel válido con 4 columnas (Solicitud, Cesta, OC de 10 dígitos, Costo SAP) y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCreacionOc"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando OC, Cesta, Costo SAP y posición 1 (RN-MAS-016)
  And transiciona de forma definitiva el Itemplan en "planobra" al estado "EN OBRA" (idEstadoPlan = 3)
  And dispara las notificaciones asíncronas a Sites Inventory para obras con desmontaje
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-001"

@HU-MAS-016 @negative @validation
Scenario: Rechazo de fila por Orden de Compra con longitud distinta a 10 dígitos
  Given el analista carga un archivo Excel donde una fila contiene una Orden de Compra de 8 dígitos ("45001234")
  When el sistema ejecuta la validación preliminar en memoria
  Then la fila se despliega en "tblPrevisualizacionCreacionOc" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "LA OC DEBE TENER 10 DÍGITOS" (MSG-MAS-OPX-007)
  And excluye dicha fila del conjunto de registros aptos para procesamiento

@HU-MAS-016 @negative @validation
Scenario: Rechazo de fila por Orden de Compra con caracteres no numéricos
  Given el archivo cargado contiene una fila donde la Orden de Compra incluye letras ("45001234AB")
  When el sistema valida la celda en memoria
  Then marca la fila con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "LA OC DEBE SER NUMERICA" (MSG-MAS-OPX-008)

@HU-MAS-016 @negative @validation
Scenario: Rechazo por Orden de Compra duplicada en el mismo lote de carga
  Given dos filas diferentes del archivo Excel contienen el mismo número de Orden de Compra ("4500998877")
  When el backend inspecciona secuencialmente las filas en memoria
  Then la primera fila es evaluada según sus reglas y la segunda fila repetida se marca en rojo con "ORDEN DE COMPRA REPETIDA!!" (MSG-MAS-OPX-009)

@HU-MAS-016 @negative @business_rule
Scenario: Rechazo por Orden de Compra ya asignada a otro Itemplan en base de datos
  Given una Orden de Compra en el archivo ya se encuentra asignada a otro Itemplan en la tabla "planobra"
  When el sistema realiza la verificación de unicidad en base de datos
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" (MSG-MAS-OPX-010)

@HU-MAS-016 @negative @business_rule
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes cargadas registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-OPX-006)
  And descuenta el registro del contador de filas procesables

@HU-MAS-016 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblFilasValidas = 0)
  And mantiene deshabilitado el botón "btnProcesar"

@HU-MAS-016 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  And limpia la grilla "tblPrevisualizacionCreacionOc" y el formulario "frmCargaArchivo"
  And no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend $< 400\text{ ms}$ en $p95$ para pre-validación de 200 filas. Persistencia transaccional de lote $< 1.5\text{ s}$ para 500 registros con aprobación de PTRs.
* **Seguridad y Control Presupuestal:** Scope OAuth2 `mas_despliegue:orden_compra:atender_creacion_opex`. Aislamiento estricto de gasto OPEX (CECO) sin imputación de elementos PEP (`RN-MAS-010`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-003`, `RN-MAS-010`, `RN-MAS-016`, `RN-MAS-024`), contratos OpenAPI formalizados y modelo relacional validado con los lineamientos de arquitectura.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed), PR aprobado por pares y visores interactivos HTML verificados.

