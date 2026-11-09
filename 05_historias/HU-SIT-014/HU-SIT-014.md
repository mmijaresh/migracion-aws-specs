---
id: HU-SIT-014
title: "Motor Transaccional y Asistente Base de Importación Masiva Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-092
  - RN-SIT-093
  - RN-SIT-094
  - RN-SIT-095
  - RN-SIT-096
  - RN-SIT-097
  - RN-SIT-098
  - RN-SIT-099
  - RN-SIT-100
status: Validado_Funcional
priority: High
last_updated: 2026-10-23
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-014 -- Motor Transaccional y Asistente Base de Importación Masiva Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario con permisos RBAC granulares (Administrador de Soporte, Ingeniero de Radiofrecuencia o Gestor de Operaciones Móviles).
* **Quiero:** Acceder a un asistente guiado (Wizard) de 3 pasos que me permita ejecutar de manera segura operaciones masivas en lote (altas, bajas y actualizaciones técnicas) utilizando plantillas CSV estructuradas, con un motor de validación transaccional en memoria y persistencia parcial con tolerancia a fallos.
* **Para:** Agilizar la actualización de grandes volúmenes de parámetros de red y celdas sin bloquear el sistema operativo, garantizando que únicamente los registros íntegros sean persistidos en base de datos y disponiendo de reportes exportables de rechazos para corregir las filas observadas.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-092` [Bloqueante / Validación Estructural]: En el Paso 1, el archivo cargado debe ser obligatoriamente formato CSV delimitado por comas, contar con la fila de encabezados correspondiente para el mapeo y no exceder un tamaño máximo de 10 MB (10,485,760 bytes). Si se excede el peso o está corrupto, se emite `MSG-SIT-ERR-073`; si carece de cabeceras o el formato es incorrecto, se emite `MSG-SIT-ERR-074`.
* `RN-SIT-093` [Seguridad / RBAC Reactivo]: El selector "Tipo de importación" ofrece hasta 18 operaciones de lote según las capacidades RBAC del usuario autenticado:
  - `Crear Celda`: Habilita la operación "Crear celdas" (`HU-SIT-015`).
  - `Crear Frecuencia`: Habilita la operación "Crear frecuencias".
  - `Eliminar Celda`: Habilita la operación "Eliminar celdas" (`HU-SIT-022`).
  - `Editar Celda`: Habilita las 15 operaciones de actualización técnica (sectores, bandas, eNodeB, antenas, tilts, jumpers, etc., `HU-SIT-016` a `HU-SIT-021`).
  Si el usuario carece del permiso respectivo, la opción no se renderiza en la lista desplegable (ocultamiento dinámico sin mensajes disruptivos).
* `RN-SIT-094` [Bloqueante / Integridad Referencial]: Todo registro procesado exige la preexistencia de un identificador base en base de datos:
  - Operaciones de Alta (Crear): Requiere obligatoriamente un `Código Único` preexistente en el inventario de sitios. Si no existe, se marca la fila con `MSG-SIT-ERR-077`.
  - Operaciones de Edición y Baja: Requiere obligatoriamente un `Código de Celda` preexistente en el inventario de celdas. Si no existe, se marca la fila con `MSG-SIT-ERR-077` o `MSG-SIT-ERR-078`.
* `RN-SIT-095` [Core Engine / Tolerancia a Fallos y Procesamiento Parcial]: El procesamiento en lote se rige por un principio estricto de no bloqueo:
  1. En el Paso 2 (Mapeo y Validación), el backend procesa el archivo íntegro en memoria sin alterar la base de datos, asignando a cada fila un badge visual "OK" o "ERROR".
  2. El botón "Confirmar" permanece habilitado en todo momento, permitiendo al usuario avanzar al Paso 3 incluso si existen filas rechazadas.
  3. En el Paso 3, el motor ejecuta la persistencia atómica en base de datos únicamente de los registros en estado "OK", omitiendo de manera segura las filas erróneas para su descarga en un archivo CSV/Excel de observaciones.
* `RN-SIT-096` [Validación / Rangos Numéricos y Longitudes]: Los datos del lote se validan tipológicamente contra límites establecidos:
  - Rangos numéricos: Tilts mecánicos y eléctricos `[-999.99, 999.99]`; Altura de antena `[-999.99, 999.99]`; Azimuth `[0, 4294967295]`; Longitud de jumper `[0, 65535]`; Pérdida de conector y Potencia `[-999.99, 999.99]`. Si se excede, se marca con `MSG-SIT-ERR-075` o `MSG-SIT-ERR-084`.
  - Límites de longitud: Código de cruce `< 32`; Nombre de nodo `< 128`; ARFCN `<= 200`. Si se excede, se marca con `MSG-SIT-ERR-076` o `MSG-SIT-ERR-093`.
* `RN-SIT-097` [Validación Condicional Tecnológica]: La completitud de datos está condicionada al estándar de tecnología declarado:
  - **LTE:** Requiere obligatoriamente Sector Lógico, EUTRAN, eNodeB y rango de banda LTE (`MSG-SIT-ERR-080`).
  - **UMTS:** Requiere obligatoriamente Número de Portadora válida en catálogo y CI/SAC (`MSG-SIT-ERR-083`).
  - **GSM:** Requiere obligatoriamente CI/SAC.
* `RN-SIT-098` [Autocálculo de Derivados de RF]: Tras la validación estructural exitosa y previo a la persistencia, el backend deduce automáticamente:
  1. **PIRE (Potencia Efectiva Irradiada):** Calculada como `Potencia + Ganancia Antena - Pérdida Conector` (`RN-SIT-100`).
  2. **Amplitud Beam y Ganancia de Antena:** Deducción paramétrica a partir del modelo de antena y frecuencia.
  3. **Aproximación Heurística:** Si no hay coincidencia exacta de frecuencia en el modelo de antena, se aplica aproximación al valor paramétrico más cercano del catálogo (`RN-SIT-101`).
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Todo registro de celda creado o actualizado mediante este flujo debe persistirse automáticamente con el atributo de trazabilidad `origen = "carga masiva"`.
* `RN-SIT-100` [Cálculos Automáticos de Ingeniería RF]: La relación entre frecuencia y modelo de antena define la apertura de haz y ganancia. El backend calcula y persiste automáticamente el valor de PIRE.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere scope OAuth2/JWT `sites:cells:batch:write` para ejecutar operaciones masivas y `sites:cells:read` para descargar plantillas y reportes.
* **Microservicio Target:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta de archivo CSV multipart y tipo de operación. Ejecuta parseo y validación en memoria, retornando el resumen de lote (`okCount`, `errorCount`) y la grilla de previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirmación de ejecución del lote validado (`batchId`). Persiste en transacción atómica únicamente las filas OK, omite los registros erróneos, emite eventos Kafka y retorna el balance de ejecución (HTTP 200 OK, HTTP 409 Conflict, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/{tipoOperacion}` -> Descarga de la plantilla oficial formateada en CSV para la operación seleccionada (HTTP 200 OK, Content-Type: `text/csv; charset=UTF-8`).
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Generación streaming del archivo CSV con el detalle de filas rechazadas y causas de error para descarga del usuario (HTTP 200 OK, Content-Type: `text/csv`).
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas de control de lotes: `lotes_carga_masiva`, `detalle_lote_celdas`.
  * Tablas operativas actualizadas: `celdas`, `frecuencias_celda`, `antenas_celda`, `equipos_celda`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `com.telecom.sites.CellInventoryBatchProcessedEvent` (contiene `batchId`, `operationType`, `totalRecords`, `successRecords`, `failedRecords`, `executedBy`, `timestamp`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-014 @smoke @happy_path @wizard_flujo_completo
Scenario: Procesamiento exitoso de lote masivo con persistencia parcial y tolerancia a fallos
  Given el usuario autenticado con rol "ADMINISTRADOR_SOPORTE" accede al módulo "Carga Masiva Celdas"
  When selecciona la operación "Crear celdas" en el selector "Tipo de Importación"
  And sube un archivo CSV válido de 2.5 MB conteniendo 100 registros (95 registros íntegros y 5 con errores)
  And hace clic en el botón primario "Siguiente"
  Then el sistema procesa el lote en memoria sin persistir en base de datos
  And renderiza la grilla de previsualización con 95 badges "OK" y 5 badges "ERROR"
  And el botón "Confirmar" permanece completamente habilitado
  When el usuario hace clic en "Confirmar"
  Then el backend persiste atómicamente en base de datos únicamente los 95 registros válidos con origen "carga masiva"
  And omite de forma segura los 5 registros rechazados sin abortar el lote
  And presenta la pantalla de resumen con tarjetas KPI: Total 100, Éxitos 95, Errores 5
  And habilita el botón "Exportar Errores" para descargar el CSV de observaciones
  And emite el evento de auditoría en Kafka y despliega el mensaje "MSG-SIT-SUC-011"

@HU-SIT-014 @negative @validation_archivo_invalido
Scenario: Rechazo de archivo que excede el límite máximo de 10 MB
  Given el usuario se encuentra en el Paso 1 del Asistente de Carga Masiva
  When arrastra un archivo CSV con un peso de 14.2 MB
  Then el sistema bloquea inmediatamente la carga en frontend
  And no habilita el botón "Siguiente"
  And despliega el mensaje de error "MSG-SIT-ERR-073"

@HU-SIT-014 @negative @validation_cabecera_faltante
Scenario: Rechazo de archivo CSV sin fila de encabezados obligatoria
  Given el usuario carga un archivo CSV de 500 KB sin fila de cabeceras técnicas
  When hace clic en "Siguiente"
  Then el backend detecta la ausencia de cabeceras mapeables
  And detiene el avance al Paso 2
  And despliega el mensaje de error "MSG-SIT-ERR-074"

@HU-SIT-014 @security @rbac_denegacion_silenciosa
Scenario: Ocultamiento reactivo de operaciones masivas no autorizadas
  Given un usuario autenticado cuenta únicamente con el permiso "Crear Celda" y carece de "Eliminar Celda" y "Editar Celda"
  When despliega el selector "Tipo de Importación" en el Paso 1
  Then el menú únicamente lista la opción "Crear celdas"
  And las 15 opciones de edición técnica y la opción de eliminación no se renderizan en la interfaz
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y Capacidad (NFR SLA):**
  - Validación en memoria de un lote de 1,000 filas en menos de $1.5\text{ s}$ en $p95$.
  - Inserción y actualización atómica en base de datos de 1,000 filas en menos de $3\text{ s}$.
  - Carga y validación multipart de archivos hasta 10 MB en menos de $2\text{ s}$.
* **Resiliencia y Concurrencia:** Procesamiento en streaming con cursores JDBC y particionamiento transaccional en bloques de 100 registros para evitar sobrecarga del pool de conexiones HikariCP.
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de validación numérica, condicionales y autocálculos homologadas (`RN-SIT-092` a `RN-SIT-100`).
  - [x] Contratos OpenAPI y esquema DDL de persistencia definidos en la especificación técnica.
  - [x] Catálogo de mensajes de error y éxito homologados en `01_glosario/dominios/sites_inventory.md`.
* **Criterios DoD (Definition of Done):**
  - [x] Especificación funcional y técnica aprobadas con diagramas nativos Mermaid sin errores de sintaxis.
  - [x] Pruebas unitarias y de integración con cobertura $\ge 85\%$.
  - [x] Visores HTML interactivos generados con renderizado nativo Mermaid y badges de estado `Generado`.
