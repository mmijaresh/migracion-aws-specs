---
id: HU-MAS-010
title: "Atención Masiva en Lote de Creación de Orden de Compra CAPEX"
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
  - RN-MAS-016
  - RN-MAS-023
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

# HU-MAS-010 -- Atención Masiva en Lote de Creación de Orden de Compra CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Analista de Gestión Económica / Finanzas (`ROLE_GETEC`) con permisos de control de gasto de capital en Más Despliegue
* **Quiero:** Descargar la plantilla oficial de creación de OC en formato Excel (4 columnas: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`), cargar el archivo con las compras emitidas en SAP ERP, auditar en memoria la grilla de pre-validaciones (tolerancia contable $\le \text{S/ } 1.00$ en PEN o exención en USD, unicidad de OC, ausencia de quiebres y estado pendiente) y confirmar la persistencia atómica en lote
* **Para:** Sincronizar masiva y atómicamente los compromisos financieros de SAP ERP en HubLean, evitar discrepancias cambiarias o de digitación, transicionar automáticamente las obras de `PDT. OC` al estado **`EN OBRA`**, fijar la posición ordinal invariable `1` (`RN-MAS-016`), aprobar las posiciones de mano de obra y habilitar inmediatamente a las Empresas Colaboradoras (EECC) para la ejecución física en campo.

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Validación / Mandatoria]: Todo registro procesado en creación masiva debe aportar obligatoriamente los cuatro atributos clave: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` (10 dígitos) y `COSTO SAP` ($> 0$).
* `RN-MAS-016` [Regla de Negocio / Integración SAP]: La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra (`planobra.posicion = 1`) y sus registros de compra.
* `RN-MAS-023` [Integridad Financiera / Bloqueante]: La diferencia absoluta entre el costo unitario de mano de obra registrado en web y el costo reportado por SAP no debe superar S/ 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ PEN). Las solicitudes contratadas en moneda extranjera (`USD`) quedan automáticamente exentas de este control por fluctuación cambiaria.
* `RN-MAS-024` [Integridad Transaccional / Transición]: La Orden de Compra debe ser estrictamente única en el sistema (`existeItemplanConOC == 0`), la solicitud debe estar en estado `PENDIENTE` (`1`) y la obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc NOT IN [1, 2, 3]`). Al persistir, el Itemplan transita automáticamente a **`EN OBRA`** (`idEstadoPlan = 3`).
* `RN-GLO-001` [Auditoría Transaccional]: Registro mandatorio e inmutable de `usuario_valida`, timestamp de atención, IP y trazabilidad histórica del expediente.
* `RN-GLO-002` [Concurrencia y Aislamiento]: El procesamiento del lote se ejecuta bajo aislamiento transaccional y bloqueo optimista, previniendo dobles atenciones concurrentes sobre una misma solicitud.
* `RN-GLO-003` [Integración Externa Asíncrona]: Sincronización asíncrona mediante eventos Kafka y webhooks hacia Sites Inventory cuando la obra involucre desmontaje de elementos o baja de sitio al transitar a `EN OBRA`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_GETEC` o `ROLE_ADMIN_DESPLIEGUE` con Scope OAuth2/JWT `mas_despliegue:orden_compra:atender_creacion`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"` y `custom:tipo_presupuesto == "CAPEX"`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/creaciones/formato` → Descarga binaria del archivo Excel plantilla `solicitud_oc.xls` (200 OK).
  * `POST /api/v1/mas-despliegue/orden-compra/creaciones/pre-validar` → Carga de archivo Excel multipart/form-data (máximo 5 MB). Retorna DTO con resumen estadístico y detalle de filas validadas con observaciones de negocio (200 OK / 400 Bad Request / 422 Unprocessable Entity).
  * `POST /api/v1/mas-despliegue/orden-compra/creaciones/atender-lote` → Procesamiento transaccional `@Transactional` del lote de solicitudes válidas. Actualiza `solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualiza `planobra` a `idEstadoPlan = 3` (`EN OBRA`), fija `posicion = 1`, aprueba PTRs MO y publica eventos Kafka. Retorna `200 OK` con conteo de obras atendidas (`MSG-MAS-SUC-004`).
* **Modelo Relacional (DDL SQL):**
  * `solicitud_orden_compra`: Actualización de columnas `estado = 2`, `cesta`, `orden_compra` (10 dígitos), `costo_sap`, `usuario_valida`, `fecha_valida`.
  * `planobra`: Actualización de columnas `idEstadoPlan = 3`, `estado_sol_oc = 'ATENDIDO'`, `orden_compra`, `cesta`, `posicion = 1`.
  * `ptr_planta_interna`: Actualización a estado aprobado (`rangoPtr = 2`).
  * `log_seguimiento_sol_oc_rpa`: Inserción de registro de auditoría con tipo de acción `'ATENCION MASIVA CREACION'`.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.mas-despliegue.orden-compra.creacion-atendida.v1`
  * Evento: `pe.com.telefonica.mas.ordencompra.atendida` (CloudEvents 1.0 format).
  * Disparo de webhook a Sites Inventory si la obra cuenta con código de desmontaje o baja de sitio.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-010 @smoke @happy_path @moneda_nacional
Scenario: Atención masiva conforme de solicitudes de creación de Orden de Compra en moneda nacional
  Given el usuario con rol "ROLE_GETEC" y scope "mas_despliegue:orden_compra:atender_creacion" está autenticado en HubLean
  And tiene acceso a la consola de Atención Masiva de Creación de OC CAPEX
  And existen solicitudes de creación en estado "PENDIENTE" (estado = 1) asociadas a un Itemplan en estado "PDT. OC"
  When el analista selecciona un archivo Excel válido con Costo SAP dentro de la tolerancia de S/ 1.00 respecto al costo web y pulsa "btnSubirArchivo"
  Then el sistema procesa el archivo en memoria y despliega la grilla "tblPrevisualizacionCreacionOc"
  And marca los registros conformes con badge "OK" en color verde
  And habilita el botón "btnProcesar" mostrando el conteo de registros válidos
  When el usuario pulsa "btnProcesar" y confirma la operación en el diálogo modal "mdlConfirmacionProceso"
  Then el sistema ejecuta la actualización transaccional en lote
  And actualiza el estado de las solicitudes a "ATENDIDO" (estado = 2) vinculando Cesta, OC, Costo SAP, usuario validador y fecha actual
  And fija la posición de la orden en el valor ordinal 1 (RN-MAS-016)
  And transiciona de forma automática los Itemplans al estado "EN OBRA" (idEstadoPlan = 3)
  And aprueba las posiciones de trabajo de mano de obra asociadas
  And despliega la notificación toast "tstNotificacion" con el mensaje oficial "MSG-MAS-SUC-004"

@HU-MAS-010 @happy_path @moneda_extranjera
Scenario: Exención de tolerancia de costo para contratos en Dólares (USD)
  Given una solicitud de creación de OC pertenece a una obra contratada en moneda "USD"
  When el analista carga un archivo con un "COSTO SAP" que difiere del costo web registrado
  Then el sistema aplica automáticamente la exención de tolerancia por tipo de cambio flotante (RN-MAS-023)
  And valida la fila como apta mostrando badge "OK" en la columna Observación
  And permite su asignación y pase a "EN OBRA" sin bloqueos

@HU-MAS-010 @negative @validation
Scenario: Rechazo de fila por discrepancia superior a la tolerancia en moneda nacional
  Given una solicitud en moneda nacional ("PEN") presenta una diferencia absoluta mayor a S/ 1.00 entre el costo web y el Costo SAP
  When el sistema ejecuta la pre-validación en memoria
  Then la fila se despliega en "tblPrevisualizacionCreacionOc" con badge "ERROR" en color rojo
  And muestra en la columna Observación el mensaje "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO" (MSG-MAS-CRE-003)
  And excluye dicha fila del conjunto de registros aptos para asignación

@HU-MAS-010 @negative @business_rule
Scenario: Bloqueo de fila por Orden de Compra duplicada en otro Itemplan
  Given el archivo Excel contiene un número de Orden de Compra que ya fue asignado previamente a otra obra en el sistema
  When el sistema ejecuta la verificación de unicidad (RN-MAS-024)
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" (MSG-MAS-CRE-004)
  And previene la asignación duplicada de la Orden de Compra

@HU-MAS-010 @negative @business_rule
Scenario: Rechazo de fila por solicitud con quiebre presupuestal activo
  Given una de las solicitudes cargadas en el archivo registra un quiebre presupuestal activo (flg_presupuesto_oc IN [1, 2, 3])
  When el sistema inspecciona la fila durante la pre-validación
  Then marca la fila con badge "ERROR" en color rojo
  And visualiza en la columna Observación el mensaje "Tiene una solicitud en quiebre" (MSG-MAS-CRE-002)
  And descuenta el registro del contador de filas procesables

@HU-MAS-010 @negative @validation
Scenario: Bloqueo de confirmación cuando el lote no contiene registros válidos
  Given el analista financiero sube un archivo donde el 100% de las filas presentan inconsistencias o formatos inválidos
  When finaliza el análisis preliminar en memoria
  Then el sistema muestra el contador de válidos en 0 (lblTotalValidos = 0)
  And mantiene deshabilitado el botón "btnProcesar"
  And si el usuario intenta forzar la acción, emite la alerta "No existen registros válidos en el archivo cargado para procesar." (MSG-MAS-CRE-011)

@HU-MAS-010 @alternative @cancel
Scenario: Descarte del lote validado sin persistir cambios
  Given el usuario visualiza la grilla de pre-visualización con registros válidos y observados
  When pulsa el botón "btnCancelarLote" o cierra el modal de confirmación
  Then el sistema descarta los datos temporales en memoria
  Y limpia la grilla "tblPrevisualizacionCreacionOc" y el formulario "frmCargaArchivo"
  Y no realiza ninguna mutación en las tablas de base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA Rendimiento:** 
  * Descarga de plantilla Excel $< 500\text{ ms}$ en $p95$.
  * Parseo y validación en memoria de lotes de hasta 500 filas $< 3\text{ s}$ en $p95$.
  * Persistencia transaccional atómica del lote $< 4\text{ s}$ en $p95$.
* **NFR Concurrencia y Resiliencia:** Soporte para ejecución concurrente con bloqueo a nivel de fila y aislamiento transaccional `READ_COMMITTED`. Mecanismo de reintentos exponenciales para el webhook de Sites Inventory.
* **NFR Seguridad y Gobernanza:** Autenticación JWT Bearer Token con cifrado TLS 1.3 en tránsito y validación estricta de extensiones (`.xls`, `.xlsx`) y MIME-types para prevenir inyección de ejecutables.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en backend (JUnit 5, Mockito, Testcontainers) y frontend (Karma/Jasmine).
* **DoR Checklist (Definition of Ready):**
  - [x] Reglas de negocio catalogadas en el SSOT del dominio (`RN-MAS-003`, `RN-MAS-016`, `RN-MAS-023`, `RN-MAS-024`).
  - [x] Mensajería oficial unificada y mapeada a códigos SSOT (`MSG-MAS-SUC-004`, `MSG-MAS-CRE-001..011`, `MSG-MAS-CNF-004`).
  - [x] Contratos OpenAPI y esquema relacional alineados a las directivas del arquetipo Target.
  - [x] Criterios BDD en Gherkin cubriendo casos Happy Path, moneda extranjera, errores de validación y cancelación.
* **DoD Checklist (Definition of Done):**
  - [x] Código implementado según arquetipo Spring Boot 3 y componentes reactivos en Angular 18+.
  - [x] Pruebas unitarias e integración en verde con cobertura $\ge 85\%$.
  - [x] SonarQube Quality Gate cumplido (0 vulnerabilidades, 0 code smells críticos, deuda técnica $< 5\%$).
  - [x] Eventos Kafka integrados con esquema CloudEvents validado en Schema Registry.
  - [x] Revisión por pares aprobada (Pull Request) y documentación sincronizada en repositorio Docs-as-Code.

