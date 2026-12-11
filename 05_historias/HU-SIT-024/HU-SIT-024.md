---
id: HU-SIT-024
title: "Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación"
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
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-131
  - RN-SIT-132
  - RN-SIT-133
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

# HU-SIT-024 -- Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV con los identificadores de celda (`Celda`) y el nuevo modelo de elemento radiante (`Modelo Antena`), validar en memoria la existencia de la celda y la pertenencia del modelo al catálogo maestro de antenas homologadas, y persistir los cambios confirmados en lote en el inventario.
* **Para:** Gestionar modernizaciones de infraestructura radiante (*antena swap*) de manera masiva y confiable, garantizando que los parámetros derivados de radiación (amplitud de haz, ganancia de antena) y la Potencia Efectiva Irradiada (`PIRE = Potencia + G. Ant. - P. Con`) se actualicen automáticamente en backend conforme a las fichas técnicas del nuevo fabricante, sin requerir discriminación por puertos en antenas multibanda ni emitir bloqueos por discrepancia de bandas de frecuencia.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-131` [Validación Estricta de Catálogo de Antenas]:
  - El valor informado en la columna `Modelo Antena` debe coincidir exactamente con un registro activo en el catálogo maestro de antenas homologadas.
  - Si el modelo no existe o se encuentra inactivo, la fila se clasifica con badge `ERROR` y se emite `MSG-SIT-ERR-094`.
* `RN-SIT-132` [Prohibición de Vaciado en Modelo de Antena]:
  - Toda celda debe mantener obligatoriamente un modelo radiante asignado.
  - Se prohíbe el envío explícito del literal `"null"` o vaciado. Si se recibe `"null"`, la fila se rechaza con badge `ERROR` y se emite `MSG-SIT-ERR-095`.
* `RN-SIT-133` [Recálculos Automáticos Derivados en Backend (Modelo Antena)]:
  - El cambio de modelo de antena dispara automáticamente en el backend la actualización de los parámetros de radiación vinculados: Ganancia de Antena (`G. Antena`), Amplitud de Haz Horizontal y Amplitud de Haz Vertical.
  - Recalcula de inmediato la Potencia Efectiva Irradiada bajo la fórmula de ingeniería: `PIRE = Potencia + G. Ant. - P. Con`.
  - **Definición As-Is 1 (Sin alertas de banda):** El sistema no emite alertas ni bloqueos si el rango de frecuencias de la nueva antena no cubre la banda actual de la celda; ejecuta el reemplazo directamente.
  - **Definición As-Is 2 (Sin discriminación por puerto):** En antenas multibanda o con múltiples puertos, no se valida ni exige identificador de puerto/sub-antena; el cambio impacta a nivel integral de la celda.
* `RN-SIT-107` [Validación de Existencia de Celda]:
  - El identificador `Celda` (`codigo_celda`) es la clave mandataria de correlación.
  - Debe existir activamente en la base de datos de inventario. Si no existe o viene en blanco, la fila es rechazada con badge `ERROR` y `MSG-SIT-ERR-078`.
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]:
  - Si la columna `Modelo Antena` viene en blanco en el CSV para una celda válida, el sistema omite su actualización y preserva intacto el modelo vigente en base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:
  - Si el modelo de antena informado coincide exactamente con el registrado en base de datos para dicha celda, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia y del recálculo redundante.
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
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_MODELO_ANTENA`. Parsea las 2 columnas (`Celda`, `Modelo Antena`), valida existencia de celda en inventario, valida modelo contra catálogo maestro de antenas, rechaza `"null"`, detecta deltas y precalcula en memoria la nueva ganancia y PIRE. Retorna previsualización con badges `OK` y `ERROR` (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre la tabla `celdas` actualizando `modelo_antena`, `ganancia_antena`, `amplitud_haz_h`, `amplitud_haz_v`, `pire` y `origen = 'carga masiva'` mediante JDBC Batching, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_MODELO_ANTENA` -> Genera y descarga dinámicamente la plantilla CSV oficial con las 2 columnas (`Celda`, `Modelo Antena`).
  * `GET /api/v1/celdas/importacion/catalogos/modelos-antena` -> Descarga el catálogo maestro de modelos de antena homologados en formato CSV.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas` (columnas `modelo_antena VARCHAR(64)`, `ganancia_antena NUMERIC(6,2)`, `amplitud_haz_h NUMERIC(6,2)`, `amplitud_haz_v NUMERIC(6,2)`, `pire NUMERIC(8,2)`, `origen VARCHAR(32)`), `catalogo_modelos_antena`, `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_MODELO_ANTENA"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-024 @smoke @happy_path @actualizacion_modelo_antena_recalculo_pire
Scenario: Actualización masiva exitosa de modelo de antena con recálculo automático de PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con:
    | modelo_antena      | Kathrein 742215 |
    | potencia           | 43.00           |
    | ganancia_antena    | 15.50           |
    | perdida_conector   | 2.50            |
    | pire               | 56.00           |
  And el modelo "Huawei ATR4518R6" existe activo en el catálogo maestro con:
    | ganancia_nominal   | 18.00           |
    | haz_horizontal     | 65.00           |
    | haz_vertical       | 6.50            |
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Modelo Antena"
  When sube un archivo CSV con la fila:
    | Celda       | Modelo Antena      |
    | C000193382 | Huawei ATR4518R6   |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "modelo_antena" a "Huawei ATR4518R6"
  And actualiza "ganancia_antena" a 18.00, "amplitud_haz_h" a 65.00 y "amplitud_haz_v" a 6.50
  And recalcula automáticamente el "pire" a 58.50 aplicando la fórmula "43.00 + 18.00 - 2.50" (RN-SIT-133)
  And se registra "origen = 'carga masiva'" en la tabla "celdas"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-024 @happy_path @tolerancia_cobertura_bandas
Scenario: Admisión directa de cambio de modelo de antena sin alerta por cobertura de banda
  Given la celda "C000193383" existe en inventario operando en banda "B7 (2600 MHz)"
  And el usuario carga un modelo "Andrew DB844H90E-XY" cuyo rango nominal en catálogo es "806-960 MHz"
  When ejecuta la validación en el Paso 2
  Then la fila es marcada con badge "OK" bajo la regla RN-SIT-133
  And el sistema no emite bloqueos ni advertencias de discrepancia de frecuencia (As-Is)
  And al confirmar en el Paso 3 se persiste exitosamente el nuevo modelo y se recalcula el PIRE

@HU-SIT-024 @happy_path @antena_multibanda_sin_puertos
Scenario: Procesamiento de modelo de antena multibanda sin requerimiento de sub-puerto
  Given la celda "C000193384" existe en base de datos
  And el modelo "CommScope RVV-65D-R4" es una antena multibanda con 8 puertos en el catálogo
  When el usuario carga en el archivo CSV la celda "C000193384" con dicho modelo sin especificar puerto
  And ejecuta la validación en el Paso 2 y confirma en el Paso 3
  Then la operación es procesada con éxito sin solicitar selector de puerto o sub-antena (RN-SIT-133)
  And los parámetros derivados de radiación se actualizan a nivel de la celda

@HU-SIT-024 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de modelo de antena existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "modelo_antena = Kathrein 80010677"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Modelo Antena" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "Kathrein 80010677" y el PIRE sin alteración en base de datos

@HU-SIT-024 @negative @modelo_no_en_catalogo
Scenario: Rechazo de fila ante modelo de antena no registrado en catálogo maestro
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Modelo Antena = MODELO-ANTENA-DESCONOCIDO-XYZ"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-094: Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: MODELO-ANTENA-DESCONOCIDO-XYZ"
  And la fila se excluye de la persistencia transaccional (RN-SIT-131)

@HU-SIT-024 @negative @prohibicion_vaciado_con_null
Scenario: Rechazo de fila ante intento de vaciado de modelo de antena mediante "null"
  Given la celda "C000193384" existe en base de datos
  When el usuario carga en el archivo CSV:
    | Celda       | Modelo Antena |
    | C000193384 | null          |
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-095: Modelo Antena: El campo es obligatorio para la celda y no admite valor nulo."
  And la fila no es persistida en base de datos (RN-SIT-132)

@HU-SIT-024 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Modelo Antena = Kathrein 742215"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario."
  And la fila se excluye de la persistencia transaccional (RN-SIT-107)
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización de modelo de antena y recálculo de PIRE en menos de 1.2 s en p95.
* **Integridad de Parámetros Electromagnéticos:** Garantía de que `PIRE` se recalcula de forma síncrona y atómica bajo `Potencia + Ganancia - Pérdida de Conector`.
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de negocio del catálogo de antenas y recálculo de radiación formalizadas (`RN-SIT-131`, `RN-SIT-132`, `RN-SIT-133`).
  - [x] Comportamientos As-Is (sin alertas por discrepancia de banda, sin discriminación de sub-puertos) aprobados por el analista funcional.
  - [x] Regla de prohibición de vaciado mediante "null" (`RN-SIT-132`) y preservación por blanco (`RN-SIT-103`) formalizadas.
  - [x] Plantilla base de 2 columnas definida (`Celda`, `Modelo Antena`) y acceso al modal de catálogo de antenas verificado.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración >= 85% en servicios de cálculo de balance de enlace y persistencia masiva.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
