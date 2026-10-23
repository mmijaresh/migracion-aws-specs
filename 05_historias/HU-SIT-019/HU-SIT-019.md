---
id: HU-SIT-019
title: "Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas"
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
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-115
  - RN-SIT-116
  - RN-SIT-117
  - RN-SIT-118
  - RN-SIT-231
  - RN-SIT-099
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

# HU-SIT-019 -- Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones de Red e Ingeniería de Radiofrecuencia con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), los identificadores de red (`EUTRAN`, `Cell ID / CI-SAC`) y los parámetros físicos de instalación y apuntamiento de la antena (`Tilt Mecánico`, `Tilt Eléctrico`, `Altura Antena`, `Azimuth`), validar sus tolerancias técnicas y rangos numéricos en memoria, y persistir los cambios confirmados de forma masiva.
* **Para:** Agilizar las tareas masivas de optimización de cobertura (RF tuning), auditorías posdespliegue y correcciones de tilt/azimut en torre sin arriesgar alteraciones colaterales en modelos de equipamiento, bandas de frecuencia ni sectores, operando bajo las tolerancias técnicas As-Is (tilts y altura hasta 999.99, azimut e identificadores lógicos hasta 999999999 sin restricción 360°) y sin detonar recálculos innecesarios de PIRE.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-115` [Reglas de Rango Estricto para Parámetros Físicos y Lógicos]: Los parámetros informados deben cumplir con los rangos numéricos admitidos por el sistema legado:
  - `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena`: admiten valores decimales que no superen `999.99` (`RN-SIT-231`).
  - `EUTRAN`, `Cell ID / CI-SAC` y `Azimuth`: admiten valores enteros positivos hasta un valor máximo de `999999999` (`RN-SIT-231`).
* `RN-SIT-116` [Validación de Tipos Numéricos en Parámetros Físicos]: Los campos `EUTRAN`, `Cell ID` y `Azimuth` exigen estrictamente números enteros sin decimales ni caracteres alfabéticos. Los campos `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena` admiten valores numéricos enteros o decimales con punto (`.`). Cualquier formato incompatible rechaza la fila con `MSG-SIT-ERR-084` o `MSG-SIT-ERR-085`.
* `RN-SIT-117` [Consistencia de Vaciado Condicionado por Tecnología]:
  - Para celdas `LTE`, el campo `EUTRAN` no puede quedar nulo o vacío (`MSG-SIT-ERR-086`).
  - Para celdas `GSM` y `UMTS`, el campo `Cell ID / CI-SAC` es requerido y no puede anularse.
  - Los campos no informados (en blanco) retienen intacto su valor original preexistente en la base de datos (`RN-SIT-103`).
* `RN-SIT-118` [Independencia de Cálculos RF en Edición Física]: La modificación exclusiva de identificadores lógicos, tilts, altura y azimut no altera las variables de potencia radiada, banda ni patrón de radiación del modelo de antena; por consiguiente, el sistema **no dispara recálculos** de Potencia Efectiva Irradiada (PIRE), ganancia ni ancho de haz.
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en la base de datos de inventario (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Si alguna columna del bloque se recibe en blanco en el CSV, el sistema omite la actualización de dicho atributo y preserva intacto el valor preexistente en la base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila coinciden con los que la celda y su antena ya tienen asignados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* `RN-SIT-231` [Tolerancias Técnicas y Límites Máximos As-Is]:
  - No aplican límites acotados sugeridos de RF (como [-15° a +15°] para tilts); el sistema valida exclusivamente que el valor no supere `999.99`.
  - Para el campo `Azimuth`, no se impone la restricción de ángulo geográfico convencional de `[0° a 360°]`; valida cualquier número entero hasta `999999999`.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: Errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_RADIO_FISICO`. Parsea las 7 columnas, valida existencia de celda, rangos [999.99 y 999999999], reglas de tipo entero/decimal y obligatoriedad tecnológica (EUTRAN en LTE, Cell ID en GSM/UMTS). Retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` coordinadas sobre `celdas` (eutran, ci_sac) y `antenas_celda` (tilt_mecanico, tilt_electrico, altura_antena, azimuth) mediante JDBC Batching, actualiza `origen = 'carga masiva'`, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_RADIO_FISICO` -> Genera y descarga dinámicamente la plantilla CSV con las 7 columnas del bloque.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas` (`eutran BIGINT`, `ci_sac INT`, `origen VARCHAR(32)`), `antenas_celda` (`tilt_mecanico NUMERIC(5,2)`, `tilt_electrico NUMERIC(5,2)`, `altura_antena NUMERIC(5,2)`, `azimuth BIGINT`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_RADIO_FISICO"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-019 @smoke @happy_path @actualizacion_parametros_fisicos_exitosa
Scenario: Actualización masiva exitosa de parámetros físicos y de radio
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"
  When sube un archivo CSV con 10 filas conteniendo códigos de celda válidos (ej: "C000193382")
  And asigna "Tilt Mecánico = 2.5", "Tilt Eléctrico = 4.0", "Altura Antena = 32.5", "Azimuth = 180", "EUTRAN = 1234567" y "Cell ID = 12"
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el EUTRAN y Cell ID
  And actualiza en "antenas_celda" los tilts, altura y azimut
  And los valores de PIRE, Ganancia y Potencia permanecen intactos sin recálculos colaterales
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra las celdas con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-019 @happy_path @tolerancia_azimuth_superior_360
Scenario: Permisividad de Azimuth superior a 360 grados según regla As-Is
  Given la celda "C000193383" existe en inventario
  When el usuario carga en el archivo CSV un valor de "Azimuth = 720" (menor a 999999999)
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" bajo la regla RN-SIT-231
  And permite persistir en base de datos "azimuth = 720" sin bloquearse por ángulo geográfico

@HU-SIT-019 @happy_path @tolerancia_tilts_hasta_limite
Scenario: Aceptación de tilts decimales dentro del rango técnico hasta 999.99
  Given la celda "C000193384" existe en base de datos
  When el usuario carga "Tilt Mecánico = 45.0" y "Tilt Eléctrico = 25.5"
  And valida el archivo en el Paso 2
  Then la fila es aprobada con badge "OK" bajo la regla RN-SIT-231 sin restringirse al rango típico [-15°, +15°]
  And consolida la actualización con estado "ACTUALIZADO"

@HU-SIT-019 @negative @rechazo_tilt_fuera_de_rango
Scenario: Rechazo de fila ante tilt superior a 999.99
  Given la celda "C000193385" existe en base de datos
  When el usuario carga en el archivo "Tilt Mecánico = 1200.50"
  And valida el archivo en el Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "Valor fuera de rango permitido: máximo 999.99"
  And la fila se excluye de la persistencia transaccional

@HU-SIT-019 @negative @rechazo_eutran_fuera_de_limite
Scenario: Rechazo de fila ante EUTRAN mayor a 999999999
  When el usuario carga en el archivo la celda "C000193382" con "EUTRAN = 1000000000"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el motivo de rechazo detalla "Valor fuera de rango permitido: máximo 999999999"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización en bloque en `celdas` y `antenas_celda` en menos de $1.6\text{ s}$ en $p95$.
* **Aislamiento Funcional:** Cero mutaciones sobre parámetros de radiofrecuencia (PIRE, haz, ganancia, potencia, conector).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de tolerancia As-Is (tilts/altura hasta 999.99, azimut/identificadores hasta 999999999) formalizadas (`RN-SIT-231`).
  - [x] Regla de independencia de cálculos de RF formalizada (`RN-SIT-118`).
  - [x] Plantilla base de 7 columnas definida.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización física.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
