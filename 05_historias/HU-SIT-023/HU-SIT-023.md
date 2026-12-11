---
id: HU-SIT-023
title: "Carga Masiva: Edición Segmentada de Código de Cruce en Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-095
  - RN-SIT-096
  - RN-SIT-099
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-129
  - RN-SIT-130
status: Validado_Funcional
priority: High
last_updated: 2026-10-28
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-023 -- Carga Masiva: Edición Segmentada de Código de Cruce en Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones de Red / Planificación de Red con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero con los identificadores de celda (`Celda`) y su correspondiente clave externa (`Codigo Cruce`), validar en memoria la existencia de la celda y la longitud máxima de texto permitida sin restricciones de formato ni unicidad, y persistir los cambios confirmados en lote en el inventario.
* **Para:** Garantizar la correlación y trazabilidad entre las celdas del inventario y los sistemas corporativos externos o legados (ERP, OSS, proyectos de despliegue) de manera ágil y masiva, admitiendo el vaciado explícito mediante `"null"`, preservando valores cuando la columna viene vacía y aislando por completo las variables de radiofrecuencia (cero recálculo de PIRE).

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-129` [Control Estricto de Longitud de Cadena y Permisividad de Formato (Código Cruce)]:
  - El campo `Codigo Cruce` admite una longitud máxima de **31 caracteres**.
  - Permite cualquier combinación de caracteres numéricos, alfabéticos, alfanuméricos, símbolos especiales y espacios sin restricción de formato estandarizado ni forzado de mayúsculas (As-Is).
  - No requiere unicidad: múltiples celdas (del mismo o de diferentes proyectos/sitios) pueden compartir idéntico código de cruce sin generar alertas ni bloqueos (`RN-SIT-130`).
  - Si una fila excede los 31 caracteres, se marca con badge `ERROR` y se emite `MSG-SIT-ERR-093`.
* `RN-SIT-130` [Independencia Funcional de Código de Cruce]:
  - La actualización, modificación o vaciado del código de cruce es puramente administrativa y referencial.
  - Cero impacto electromagnético: **no altera** potencias, ganancias de antena, tilts, azimut ni frecuencias, por lo que **no se recalcula** PIRE ni apertura de haz.
* `RN-SIT-107` [Validación de Existencia de Celda]:
  - El identificador `Celda` (`codigo_celda`) es la clave mandataria de correlación.
  - Debe existir activamente en la base de datos de inventario. Si no existe o viene en blanco, la fila es rechazada con badge `ERROR` y `MSG-SIT-ERR-078`.
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]:
  - Si la columna `Codigo Cruce` viene en blanco en el CSV para una celda existente, el sistema omite su actualización y preserva intacto el valor vigente en la base de datos.
* `RN-SIT-104` [Regla de Vaciado Explícito]:
  - Si el usuario informa el literal reservado `"null"` en la columna `Codigo Cruce`, el sistema limpia el atributo, estableciendo el campo `codigo_cruce` en `NULL` en base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:
  - Si el código de cruce informado coincide exactamente con el registrado en base de datos para dicha celda, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:
  - Los errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito tras la confirmación en el Paso 3.
* `RN-SIT-096` [Validación de Formato de Datos]:
  - Verifica la integridad del archivo CSV (codificación UTF-8, delimitación por comas, tamaño menor o igual a 10 MB).
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]:
  - Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scopes `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_CODIGO_CRUCE`. Parsea las 2 columnas (`Celda`, `Codigo Cruce`), valida existencia en inventario, valida longitud máxima `<= 31`, reconoce `"null"` para vaciado y detecta deltas. Retorna previsualización con badges `OK` y `ERROR` (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre la tabla `celdas` actualizando `codigo_cruce` y `origen = 'carga masiva'` mediante JDBC Batching, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_CODIGO_CRUCE` -> Genera y descarga dinámicamente la plantilla CSV oficial con las 2 columnas (`Celda`, `Codigo Cruce`).
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla impactada: `celdas` (columna `codigo_cruce VARCHAR(31)`, `origen VARCHAR(32)`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_CODIGO_CRUCE"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-023 @smoke @happy_path @actualizacion_codigo_cruce
Scenario: Actualización masiva exitosa de código de cruce con caracteres alfanuméricos y espacios
  Given el usuario autenticado cuenta con rol "PLANIFICADOR_RED" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con "codigo_cruce = CRUCE-OLD-01"
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Código de cruce"
  When sube un archivo CSV con la fila:
    | Celda       | Codigo Cruce         |
    | C000193382 | PRJ-2026/LIMA SUR #5 |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "codigo_cruce" a "PRJ-2026/LIMA SUR #5"
  And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-130)
  And se registra "origen = 'carga masiva'" en la tabla "celdas"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-023 @happy_path @no_unicidad_codigo_cruce
Scenario: Permisividad de código de cruce duplicado entre múltiples celdas
  Given las celdas "C000193382" y "C000193383" existen en el inventario
  When el usuario carga en el archivo CSV el mismo "Codigo Cruce = PROYECTO-COMPARTIDO-2026" para ambas celdas
  And ejecuta la validación en el Paso 2
  Then ambas filas son marcadas con badge "OK" bajo las reglas RN-SIT-129 y RN-SIT-130
  And el sistema no emite bloqueos ni alertas de duplicidad
  And al confirmar en el Paso 3 se persisten exitosamente ambas celdas con dicho código de cruce

@HU-SIT-023 @happy_path @vaciado_explicito_con_null
Scenario: Vaciado exitoso de código de cruce mediante el literal "null"
  Given la celda "C000193384" existe en base de datos con "codigo_cruce = ANTERIOR_99"
  When el usuario carga en el archivo CSV:
    | Celda       | Codigo Cruce |
    | C000193384 | null         |
  And ejecuta la validación en el Paso 2 y confirma en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "codigo_cruce" a NULL (RN-SIT-104)
  And la grilla final muestra el estado "ACTUALIZADO"

@HU-SIT-023 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de código de cruce existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "codigo_cruce = CRUCE_VIGENTE"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Codigo Cruce" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "CRUCE_VIGENTE" sin alteración en base de datos

@HU-SIT-023 @negative @longitud_excedida
Scenario: Rechazo de fila ante código de cruce superior a 31 caracteres
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Codigo Cruce = CADENA-EXTREMADAMENTE-LARGA-CON-MAS-DE-31-CARACTERES"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-093: Código Cruce: Longitud excedida (máx. 31 caracteres): CADENA-EXTREMADAMENTE-LARGA-CON-MAS-DE-31-CARACTERES"
  And la fila se excluye de la persistencia transaccional

@HU-SIT-023 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Codigo Cruce = CRUCE-VALIDO"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda: Identificador no encontrado en inventario: C999999999"
  And la fila se excluye de la persistencia transaccional
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización de código de cruce en bloque en menos de 1.0 s en p95.
* **Aislamiento Funcional:** Cero mutaciones sobre parámetros de radiofrecuencia (PIRE, haz, ganancia, potencia, conector, tilts, azimut).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de tolerancia As-Is (máximo 31 caracteres, no unicidad, libre formato) formalizadas (`RN-SIT-129`, `RN-SIT-130`).
  - [x] Regla de vaciado explícito mediante "null" formalizada (`RN-SIT-104`).
  - [x] Regla de preservación por campo vacío aprobada (`RN-SIT-103`).
  - [x] Plantilla base de 2 columnas definida (`Celda`, `Codigo Cruce`).
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración >= 85% en servicios de actualización de celdas.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
