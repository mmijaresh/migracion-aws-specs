---
id: HU-SIT-020
title: "Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas"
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
  - RN-SIT-119
  - RN-SIT-120
  - RN-SIT-121
  - RN-SIT-232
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

# HU-SIT-020 -- Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones de Red e Infraestructura Pasiva con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), el modelo homologado de cableado jumper (`Modelo Jumper`) y su extensión física (`Longitud Jumper`), validar la correspondencia contra el catálogo oficial y tolerancias técnicas en memoria, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Garantizar la actualización precisa del inventario de cableado coaxial/RF tras adecuaciones en torre, sustituciones o mantenimiento preventivo, evitando la modificación inadvertida de otros atributos de celda, asegurando la aplicación de la política de redondeo al entero más cercano ($\ge 0.5$ hacia arriba, $< 0.5$ hacia abajo), admitiendo distancias de hasta 9999.99 metros (As-Is) y sin detonar recálculos innecesarios de PIRE ni afectar potencias o modelos de antena.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-119` [Validación Estricta de Catálogo de Jumpers]: En operaciones masivas, el valor informado para `Modelo Jumper` debe existir de forma exacta y activa en el catálogo maestro de Modelos de Jumper. En caso contrario, se rechaza la fila con badge `ERROR` (`MSG-SIT-ERR-087`).
* `RN-SIT-120` [Validación de Unidad, Rango Máximo y Redondeo para Longitud de Jumper]:
  - **Unidad de Medida:** La magnitud está expresada en metros.
  - **Límite Máximo Permitido:** El sistema valida números positivos hasta un límite máximo técnico de `9999.99` metros (`RN-SIT-232`). No existen advertencias ni restricciones operativas por longitudes superiores a 30 metros. Valores mayores a 9999.99 conllevan al rechazo de la fila con `MSG-SIT-ERR-075`.
  - **Admisión de Decimales y Política de Redondeo:** Si en el archivo se ingresan valores con decimales, el sistema aplica redondeo numérico estándar hacia el entero más cercano: redondea hacia arriba si la parte decimal es mayor o igual a `0.5` (ejemplo: `3.5 m` -> `4 m`) y redondea hacia abajo si es menor a `0.5` (ejemplo: `3.2 m` -> `3 m`).
* `RN-SIT-121` [Independencia de Parámetros de Radiofrecuencia (Jumpers)]: La modificación o actualización de las especificaciones del cableado jumper (modelo homologado y longitud física) no afecta los valores de potencia, tilts, frecuencias ni modelo de antena; por consiguiente, el sistema **no dispara recálculos automáticos** de PIRE, ancho de haz ni ganancia.
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en la base de datos de inventario (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Si la columna `Modelo Jumper` o `Longitud Jumper` se recibe en blanco en el CSV, el sistema omite la actualización de dicho atributo y preserva intacto el valor preexistente en la base de datos.
* `RN-SIT-104` [Política de No Vaciado de Atributos por "null"]: No se admite vaciar el modelo de jumper mediante el literal `"null"` o cadenas vacías; si se informa dicho token, el sistema lo descarta y preserva el valor preexistente en BD.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila (tras aplicar el redondeo a la longitud) coinciden exactamente con los que la antena ya tiene registrados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* `RN-SIT-232` [Unidad en Metros, Límite Máximo y Política de Redondeo (As-Is)]: Confirma que la longitud se mide en metros, admite hasta `9999.99` m sin emitir advertencias de distancia excesiva, y aplica redondeo estándar ($\ge 0.5$ arriba, $< 0.5$ abajo).
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: Errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito.
* `RN-SIT-096` [Validación de Formato de Datos]: Verifica tipos de datos correctos y bloquea caracteres especiales o valores negativos.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_JUMPERS`. Parsea las 3 columnas (`Celda`, `Modelo Jumper`, `Longitud Jumper`), valida existencia de celda en inventario, verifica modelo contra catálogo en memoria/Redis, valida rango numérico [0.00 .. 9999.99], aplica redondeo y detecta deltas. Retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre `antenas_celda` (`modelo_jumper`, `longitud_jumper`) mediante JDBC Batching, actualiza `origen = 'carga masiva'`, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_JUMPERS` -> Genera y descarga dinámicamente la plantilla CSV con las 3 columnas del bloque de jumpers.
  * `GET /api/v1/celdas/importacion/catalogos/modelos-jumper` -> Descarga el catálogo maestro oficial de modelos homologados de jumpers.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla impactada: `antenas_celda` (`modelo_jumper VARCHAR(64)`, `longitud_jumper INT`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_JUMPERS"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-020 @smoke @happy_path @actualizacion_jumpers_exitosa
Scenario: Actualización masiva exitosa de modelo y longitud de jumper
  Given el usuario autenticado cuenta con rol "OPERACIONES_RED" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona "Editar celdas: Modelo Jumper y Longitud Jumper"
  When sube un archivo CSV con filas válidas conteniendo códigos de celda existentes (ej: "C000193382")
  And asigna "Modelo Jumper = 1/2 Superflexible" (existente en catálogo) y "Longitud Jumper = 5"
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "antenas_celda" el modelo_jumper a "1/2 Superflexible" y longitud_jumper a 5
  And los valores de PIRE, Ganancia, Potencia y Tilts permanecen intactos sin recálculos (RN-SIT-121)
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra las celdas con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-020 @happy_path @redondeo_decimal_hacia_arriba
Scenario: Aplicación de redondeo hacia arriba para longitud de jumper con decimal mayor o igual a 0.5
  Given la celda "C000193383" existe en inventario
  When el usuario carga en el archivo CSV "Longitud Jumper = 3.5"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK"
  And redondea el valor a 4 metros según la regla RN-SIT-120 y RN-SIT-232
  And al confirmar en el Paso 3 se persiste "longitud_jumper = 4" en la base de datos

@HU-SIT-020 @happy_path @redondeo_decimal_hacia_abajo
Scenario: Aplicación de redondeo hacia abajo para longitud de jumper con decimal menor a 0.5
  Given la celda "C000193384" existe en inventario
  When el usuario carga en el archivo CSV "Longitud Jumper = 3.2"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK"
  And redondea el valor a 3 metros según la regla RN-SIT-120 y RN-SIT-232
  And al confirmar en el Paso 3 se persiste "longitud_jumper = 3" en la base de datos

@HU-SIT-020 @happy_path @permisividad_longitud_hasta_limite_maximo
Scenario: Aceptación de longitud superior a 30 metros hasta el límite máximo de 9999.99 metros
  Given la celda "C000193385" existe en inventario
  When el usuario carga en el archivo CSV "Longitud Jumper = 150.0"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" sin emitir advertencias de distancia (RN-SIT-232)
  And al confirmar se persiste "longitud_jumper = 150"

@HU-SIT-020 @negative @rechazo_modelo_jumper_invalido
Scenario: Rechazo de fila ante modelo de jumper que no existe en el catálogo maestro
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Modelo Jumper = Jumper Desconocido XYZ"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-087: Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: Jumper Desconocido XYZ"
  And la fila se excluye de la persistencia transaccional

@HU-SIT-020 @negative @rechazo_longitud_supera_limite_maximo
Scenario: Rechazo de fila ante longitud de jumper mayor a 9999.99 metros
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Longitud Jumper = 10000.50"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-075: Valor fuera de rango permitido: 9999.99"
  And la fila se excluye de la persistencia transaccional
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización en bloque en `antenas_celda` en menos de $1.2\text{ s}$ en $p95$.
* **Aislamiento Funcional:** Cero mutaciones sobre parámetros de radiofrecuencia (PIRE, haz, ganancia, potencia, conector, tilts, azimut).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de tolerancia As-Is (unidad en metros, redondeo $\ge 0.5$, límite 9999.99) formalizadas (`RN-SIT-120`, `RN-SIT-232`).
  - [x] Catálogo maestro de modelos de jumper homologados disponible.
  - [x] Regla de aislamiento sin recálculo de RF formalizada (`RN-SIT-121`).
  - [x] Plantilla base de 3 columnas definida.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización de jumpers.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
