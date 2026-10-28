---
id: HU-SIT-025
title: "Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas"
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
  - RN-SIT-134
  - RN-SIT-135
  - RN-SIT-136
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

# HU-SIT-025 -- Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones / Mantenimiento de Inventario con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV con los identificadores de celda (`Celda`) y el nuevo nombre descriptivo del nodo (`Nombre Nodo`), validar en memoria la existencia de la celda y el límite de longitud de texto permitido sin restricción de caracteres especiales ni forzado de mayúsculas, y persistir los cambios confirmados en lote en el inventario.
* **Para:** Estandarizar la nomenclatura de nodos tras renombraciones operativas, homogeneizaciones de red o traspasos de sitios sin alterar parámetros de radiofrecuencia (cero recálculo de PIRE) ni depender del nombre del sitio en Códigos Únicos, garantizando la trazabilidad histórica del nodo.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-134` [Control Estricto de Longitud y Formato Permisivo (Nombre Nodo)]:
  - El campo `Nombre Nodo` admite una longitud máxima de **127 caracteres**.
  - Permite cualquier combinación de texto libre: valores numéricos, alfabéticos, alfanuméricos, caracteres especiales (comillas, barras, guiones, símbolos) y espacios.
  - El sistema no fuerza mayúsculas ni restringe patrones tipográficos (As-Is).
  - No valida coincidencia contra el nombre oficial del sitio registrado en Códigos Únicos (es un campo descriptivo independiente).
  - Si una fila excede los 127 caracteres, se marca con badge `ERROR` y se emite `MSG-SIT-ERR-096`.
* `RN-SIT-135` [Prohibición de Vaciado en Nombre Nodo]:
  - Toda celda debe pertenecer o referenciar obligatoriamente a un nombre de nodo descriptivo.
  - Se prohíbe el envío explícito del literal `"null"` o vaciado. Si se recibe `"null"`, la fila se rechaza con badge `ERROR` y se emite `MSG-SIT-ERR-097`.
* `RN-SIT-136` [Aislamiento Técnico (Nombre Nodo)]:
  - La modificación de la nomenclatura del nodo es estrictamente administrativa y de clasificación.
  - Cero impacto electromagnético: **no altera** potencias, ganancias de antena, tilts, azimut, banda, tecnología ni frecuencias, por lo que **no se recalcula** PIRE ni apertura de haz.
* `RN-SIT-107` [Validación de Existencia de Celda]:
  - El identificador `Celda` (`codigo_celda`) es la clave mandataria de correlación.
  - Debe existir activamente en la base de datos de inventario. Si no existe o viene en blanco, la fila es rechazada con badge `ERROR` y `MSG-SIT-ERR-078`.
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]:
  - Si la columna `Nombre Nodo` viene en blanco en el CSV para una celda válida, el sistema omite su actualización y preserva intacto el valor vigente en la base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:
  - Si el nombre del nodo informado coincide exactamente con el registrado en base de datos para dicha celda, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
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
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_NOMBRE_NODO`. Parsea las 2 columnas (`Celda`, `Nombre Nodo`), valida existencia de celda en inventario, valida longitud máxima `<= 127`, rechaza `"null"`, detecta deltas y retorna previsualización con badges `OK` y `ERROR` (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre la tabla `celdas` actualizando `nombre_nodo` y `origen = 'carga masiva'` mediante JDBC Batching, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_NOMBRE_NODO` -> Genera y descarga dinámicamente la plantilla CSV oficial con las 2 columnas (`Celda`, `Nombre Nodo`).
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas` (columna `nombre_nodo VARCHAR(127)`, `origen VARCHAR(32)`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_NOMBRE_NODO"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-025 @smoke @happy_path @actualizacion_nombre_nodo
Scenario: Actualización masiva exitosa de nombre de nodo con texto libre, caracteres especiales y espacios
  Given el usuario autenticado cuenta con rol "OPERACIONES_RED" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con "nombre_nodo = NODO_ANTERIOR_01"
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Nombre Nodo"
  When sube un archivo CSV con la fila:
    | Celda       | Nombre Nodo                          |
    | C000193382 | NODO SUR / San Borja - Sector 2 (5G) |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "nombre_nodo" a "NODO SUR / San Borja - Sector 2 (5G)"
  And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-136)
  And se registra "origen = 'carga masiva'" en la tabla "celdas"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-025 @happy_path @independencia_codigos_unicos
Scenario: Permisividad de nombre de nodo sin exigir coincidencia con nombre de sitio
  Given la celda "C000193383" está asociada al sitio con nombre "ESTACION CENTRAL SUR" en Códigos Únicos
  When el usuario carga en el archivo CSV la celda "C000193383" con "Nombre Nodo = NODO_HIBRIDO_LIMA_NORTE"
  And ejecuta la validación en el Paso 2
  Then la fila es marcada con badge "OK" bajo las reglas RN-SIT-134 y RN-SIT-136
  And el sistema no emite bloqueos ni advertencias de discrepancia con el sitio
  And al confirmar en el Paso 3 se persiste exitosamente el nuevo nombre de nodo

@HU-SIT-025 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de nombre de nodo existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "nombre_nodo = NODO_ACTIVO_VIGENTE"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Nombre Nodo" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "NODO_ACTIVO_VIGENTE" sin alteración en base de datos

@HU-SIT-025 @negative @prohibicion_vaciado_con_null
Scenario: Rechazo de fila ante intento de vaciado de nombre de nodo mediante "null"
  Given la celda "C000193384" existe en base de datos
  When el usuario carga en el archivo CSV:
    | Celda       | Nombre Nodo |
    | C000193384 | null        |
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-097: Nombre Nodo: No se permite vaciar el nombre del nodo."
  And la fila no es persistida en base de datos (RN-SIT-135)

@HU-SIT-025 @negative @longitud_excedida
Scenario: Rechazo de fila ante nombre de nodo superior a 127 caracteres
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Nombre Nodo" con 128 caracteres
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-096: Nombre Nodo: Longitud excedida (máx. 127 caracteres): {valor}"
  And la fila se excluye de la persistencia transaccional (RN-SIT-134)

@HU-SIT-025 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Nombre Nodo = NODO_VALIDO"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario."
  And la fila se excluye de la persistencia transaccional (RN-SIT-107)
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización de nombre de nodo en menos de 1.0 s en p95.
* **Aislamiento Funcional:** Cero mutaciones sobre parámetros de radiofrecuencia (PIRE, haz, ganancia, potencia, conector, tilts, azimut).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de longitud máxima (127 caracteres) y formato permisivo formalizadas (`RN-SIT-134`).
  - [x] Regla de prohibición de vaciado mediante "null" (`RN-SIT-135`) y preservación por blanco (`RN-SIT-103`) formalizadas.
  - [x] Independencia confirmada frente a Códigos Únicos (`RN-SIT-136`).
  - [x] Plantilla base de 2 columnas definida (`Celda`, `Nombre Nodo`).
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración >= 85% en servicios de actualización masiva.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
