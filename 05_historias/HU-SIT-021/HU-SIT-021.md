---
id: HU-SIT-021
title: "Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE"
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
  - RN-SIT-122
  - RN-SIT-123
  - RN-SIT-124
  - RN-SIT-233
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

# HU-SIT-021 -- Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones de Red e Ingeniería de Radiofrecuencia con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero conteniendo exclusivamente el identificador de celda (`Celda`) y el valor de atenuación en decibeles (`Pérdida Conector`), validar que el valor numérico esté en rango (> 0 y hasta 999.99 dB) en memoria, y persistir los cambios confirmados de forma masiva desencadenando automáticamente el recálculo síncrono de la Potencia Efectiva Irradiada (PIRE).
* **Para:** Ajustar de forma expedita las pérdidas reales medidas en campo tras calibraciones o sustitución de conectores y jumpers, asegurando que la potencia irradiada calculada del sitio se mantenga fiel a la realidad técnica bajo la fórmula PIRE = Potencia + Ganancia de Antena - Pérdida de Conector, preservando los valores preexistentes cuando se informe 0, vacío o "null", y sin alterar inadvertidamente ningún otro atributo de la celda.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-122` [Validación de Rango y Preservación en Pérdida de Conector (As-Is)]:
  - **Rango Estricto de Actualización (> 0):** Para actualizar el valor en base de datos, el número ingresado debe ser estrictamente mayor a `0` (`> 0`) y menor o igual al límite máximo técnico de `999.99` dB (`RN-SIT-233`).
  - **Tratamiento de Cero, Vacío o "null":** Si en el archivo se registra `0`, se deja la columna en blanco o se incluye el literal `"null"`, el sistema asume que no se debe realizar ninguna modificación sobre la celda y preserva intacto el valor preexistente en la base de datos (`RN-SIT-103`, `RN-SIT-104`).
  - **Rechazo por Exceso de Rango:** Si el valor ingresado supera el límite de `999.99`, la fila es rechazada en la grilla de verificación con badge `ERROR` y el mensaje: *"Valor fuera de rango permitido: 999.99"* (`MSG-SIT-ERR-075` / `MSG-SIT-ERR-088`).
* `RN-SIT-123` [Impacto Obligatorio en Cálculos de Radiofrecuencia (Backend)]: La modificación del campo `Pérdida Conector` altera directamente la ecuación de balance de enlace. El sistema debe recalcular automáticamente el valor de la Potencia Efectiva Irradiada (`PIRE = Potencia + Ganancia de Antena - Pérdida de Conector`) y revalidar los parámetros derivados de amplitud de haz y ganancia de antena en `antenas_celda`.
* `RN-SIT-124` [Aislamiento Total en Pérdida de Conector]: La actualización masiva de la pérdida de conector está aislada operativamente. Ningún otro parámetro de la celda (potencia, azimut, tilts, modelo de antena, equipo, sectores, frecuencias) sufre modificaciones por esta transacción, más allá del recálculo derivado de PIRE definido en `RN-SIT-123`.
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en el inventario (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Columnas en blanco en el CSV no borran ni sobreescriben valores vigentes en BD.
* `RN-SIT-104` [Política de No Vaciado de Atributos por "null"]: El literal `"null"` no limpia el atributo; el backend preserva el valor original preexistente en base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si el valor de pérdida provisto coincide exactamente con el registrado en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional y del recálculo de PIRE.
* `RN-SIT-233` [Criterios de Actualización (>0), Límite Máximo y Preservación (As-Is)]: Confirma que únicamente valores numéricos decimales mayores a 0 y hasta 999.99 dB son persistidos; el valor 0 o "null" actúan como orden de no modificación; valores superiores a 999.99 conllevan rechazo.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: Errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito.
* `RN-SIT-096` [Validación de Formato de Datos]: Bloquea caracteres no numéricos o valores negativos (`MSG-SIT-ERR-089`).
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_PERDIDA_CONECTOR`. Parsea las 2 columnas (`Celda`, `Pérdida Conector`), valida existencia de celda en inventario, valida condición `> 0` y `<= 999.99`, trata ceros/"null" como preservación y detecta deltas. Retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre `antenas_celda` actualizando `perdida_conector` y recalculando síncronamente `pire = potencia + ganancia_antena - perdida_conector` mediante JDBC Batching, actualiza `origen = 'carga masiva'`, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_PERDIDA_CONECTOR` -> Genera y descarga dinámicamente la plantilla CSV con las 2 columnas del bloque.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla impactada: `antenas_celda` (`perdida_conector NUMERIC(5,2)`, `pire NUMERIC(6,2)`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_PERDIDA_CONECTOR"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-021 @smoke @happy_path @actualizacion_perdida_y_recalculo_pire
Scenario: Actualización masiva exitosa de pérdida de conector y recálculo síncrono de PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And la celda "C000193382" tiene "potencia = 43.00", "ganancia_antena = 18.00" y "perdida_conector = 3.00" (PIRE previo = 58.00 dBm)
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Pérdida Conector"
  When sube un archivo CSV con la fila:
    | Celda       | Pérdida Conector |
    | C000193382 | 1.50             |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "antenas_celda" la perdida_conector a 1.50 dB
  And recalcula automáticamente el PIRE a 59.50 dBm bajo la fórmula Potencia + Ganancia - Pérdida (RN-SIT-123)
  And los parámetros de Potencia, Ganancia, Tilts, Azimut y Frecuencias permanecen intactos (RN-SIT-124)
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-021 @happy_path @preservacion_por_valor_cero
Scenario: Preservación del valor original de pérdida ante registro de valor 0
  Given la celda "C000193383" tiene actualmente "perdida_conector = 2.50" y "pire = 58.50"
  When el usuario carga en el archivo CSV "Pérdida Conector = 0"
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila con badge "SIN_CAMBIOS" bajo las reglas RN-SIT-122 y RN-SIT-233
  And al ejecutar el Paso 3 preserva intacto el valor de 2.50 dB y no altera el PIRE

@HU-SIT-021 @happy_path @preservacion_por_token_null
Scenario: Preservación del valor original de pérdida ante registro de "null" o campo vacío
  Given la celda "C000193384" tiene actualmente "perdida_conector = 2.00"
  When el usuario carga en el archivo CSV "Pérdida Conector = null"
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila con badge "SIN_CAMBIOS" bajo las reglas RN-SIT-104 y RN-SIT-233
  And al ejecutar el Paso 3 preserva intacto el valor de 2.00 dB

@HU-SIT-021 @negative @rechazo_valor_supera_limite_maximo
Scenario: Rechazo de fila ante pérdida de conector mayor a 999.99 dB
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Pérdida Conector = 1200.50"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "Valor fuera de rango permitido: 999.99"
  And la fila se excluye de la persistencia transaccional y del recálculo de PIRE

@HU-SIT-021 @negative @rechazo_formato_no_numerico
Scenario: Rechazo de fila ante pérdida de conector alfabética
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Pérdida Conector = dos dB"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-089: Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: dos dB"
  And la fila se excluye de la persistencia transaccional
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con recálculo síncrono de PIRE y actualización en bloque en menos de $1.4\text{ s}$ en $p95$.
* **Precisión Numérica en RF:** El cálculo de PIRE se ejecuta con precisión matemática de punto flotante de alta precisión (`BigDecimal`, escala 2) garantizando convergencia determinística con el balance de enlace.
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de tolerancia As-Is (actualización > 0 y <= 999.99 dB, preservación ante 0/"null") formalizadas (`RN-SIT-122`, `RN-SIT-233`).
  - [x] Regla de recálculo obligatorio de PIRE formalizada (`RN-SIT-123`).
  - [x] Regla de aislamiento total de RF aprobada (`RN-SIT-124`).
  - [x] Plantilla base de 2 columnas definida.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de cálculo electromagnético y persistencia.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
