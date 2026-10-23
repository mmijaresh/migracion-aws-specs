---
id: HU-SIT-022
title: "Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas"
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
  - RN-SIT-125
  - RN-SIT-126
  - RN-SIT-127
  - RN-SIT-128
  - RN-SIT-223
  - RN-SIT-234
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

# HU-SIT-022 -- Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones de Red y Control de Gestión de Inventario con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), el ciclo de vida operacional (`Estado Servicio`) y su fecha de puesta en marcha (`Fecha Creacion`), validar que el estado pertenezca al catálogo bivalente oficial y que la fecha posea formato cronológico válido en memoria, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Gestionar de forma ágil puestas en servicio comerciales y bajas lógicas de celdas en lote (provocando que las celdas en "Fuera de servicio" desaparezcan de la grilla principal), admitiendo fechas pasadas, presentes o futuras sin restricciones temporales (As-Is), prohibiendo el vaciado del estado de servicio y garantizando la total independencia de parámetros electromagnéticos (cero recálculo de PIRE).

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-125` [Catálogo Bivalente y Efecto de Baja por Estado "Fuera de Servicio" (As-Is)]:
  - El catálogo de estados de celda es bivalente y consta exclusivamente de dos estados oficiales: `"En servicio"` y `"Fuera de servicio"` (`RN-SIT-234`).
  - Al actualizarse una celda al estado `"Fuera de servicio"`, el sistema ejecuta la baja lógica del registro y este **desaparece de la grilla principal** de Cell Inventory. No existen estados intermedios ni servicios dependientes que requieran alertas.
  - Si se informa un valor distinto a estos dos estados, la fila es rechazada con `MSG-SIT-ERR-090`.
* `RN-SIT-126` [Validación Estructural y Permisividad de Fechas (As-Is)]: El campo `Fecha Creacion` (Fecha de Puesta en Servicio) debe cumplir con el formato estructurado `DD/MM/AAAA` y ser una fecha cronológicamente interpretable en el calendario. El sistema opera bajo una política temporal permisiva: no bloquea ni restringe fechas futuras ni pasadas, admitiendo cualquier fecha anterior, igual o posterior a la actual sin emitir advertencias (`RN-SIT-234`). Fechas inválidas conllevan rechazo con `MSG-SIT-ERR-091`.
* `RN-SIT-127` [Prohibición de Vaciado en Estado de Servicio]: Toda celda requiere obligatoriamente un estado de servicio. Está terminantemente prohibido el vaciado explícito mediante `"null"` o cadenas vacías; dicho intento es rechazado en la validación con `MSG-SIT-ERR-092`.
* `RN-SIT-128` [Independencia Operacional (Estado y Fecha)]: La actualización del estado de servicio y la fecha de creación/puesta en marcha es puramente administrativa; no altera potencias, ganancias de antena, tilts ni frecuencias, por lo que **no se recalcula** PIRE ni parámetros electromagnéticos.
* `RN-SIT-223` [Asignación Automática de Estado Inicial ("En servicio")]: Toda nueva celda registrada o creada en el sistema nace en estado `"En servicio"`.
* `RN-SIT-234` [Ciclo de Vida Bivalente y Fechas Operacionales (As-Is)]: Ratifica la bivalencia binaria de estados ("En servicio" y "Fuera de servicio") y la total permisividad de fechas pasadas, presentes y futuras sin flujos de activación programada.
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en la base de datos de inventario (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Si la columna `Fecha Creacion` o `Estado Servicio` se omite o viene en blanco en el CSV, el sistema omite su actualización y preserva intacto el valor vigente en base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila coinciden con los que la celda ya tiene asignados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: Errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_ESTADO_FECHA`. Parsea las 3 columnas (`Celda`, `Estado Servicio`, `Fecha Creacion`), valida existencia de celda en inventario, valida catálogo bivalente ("En servicio"/"Fuera de servicio"), parsea formato `DD/MM/AAAA` (admitiendo fechas futuras), bloquea intentos de vaciado mediante "null" y detecta deltas. Retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencias `UPDATE` en bloque sobre la tabla `celdas` actualizando `estado_servicio`, `fecha_puesta_servicio` y `origen = 'carga masiva'` mediante JDBC Batching, registra auditoría, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_ESTADO_FECHA` -> Genera y descarga dinámicamente la plantilla CSV con las 3 columnas del bloque.
  * `GET /api/v1/celdas/importacion/catalogos/estados-servicio` -> Descarga el catálogo maestro oficial bivalente de estados de servicio.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla impactada: `celdas` (`estado_servicio VARCHAR(32) NOT NULL`, `fecha_puesta_servicio DATE NOT NULL`, `origen VARCHAR(32)`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_ESTADO_FECHA"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-022 @smoke @happy_path @actualizacion_estado_servicio_y_fecha
Scenario: Actualización masiva exitosa de estado de servicio y fecha operacional
  Given el usuario autenticado cuenta con rol "CONTROL_GESTION" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con "estado_servicio = En servicio"
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Estado Servicio y Fecha Creación"
  When sube un archivo CSV con la fila:
    | Celda       | Estado Servicio   | Fecha Creacion |
    | C000193382 | Fuera de servicio | 15/11/2026     |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el estado_servicio a "Fuera de servicio" y fecha_puesta_servicio a "2026-11-15"
  And la celda queda marcada como baja lógica y desaparece de la grilla principal de Cell Inventory (RN-SIT-125)
  And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-128)
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-022 @happy_path @permisividad_fecha_futura
Scenario: Aceptación de fecha de puesta en servicio futura según política temporal permisiva As-Is
  Given la celda "C000193383" existe en inventario
  When el usuario carga en el archivo CSV "Fecha Creacion = 01/01/2028"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" bajo las reglas RN-SIT-126 y RN-SIT-234
  And no emite bloqueos ni advertencias de activación programada
  And al confirmar en el Paso 3 se persiste "fecha_puesta_servicio = 2028-01-01" en la base de datos

@HU-SIT-022 @happy_path @permisividad_fecha_pasada
Scenario: Aceptación de fecha de puesta en servicio pasada
  Given la celda "C000193384" existe en inventario
  When el usuario carga en el archivo CSV "Fecha Creacion = 12/03/2015"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" bajo la regla RN-SIT-126
  And al confirmar se persiste "fecha_puesta_servicio = 2015-03-12"

@HU-SIT-022 @negative @rechazo_estado_no_pertenece_a_catalogo_bivalente
Scenario: Rechazo de fila ante estado de servicio distinto a los dos oficiales
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Estado Servicio = Desmontada"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-090: Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: Desmontada"
  And la fila se excluye de la persistencia transaccional

@HU-SIT-022 @negative @rechazo_intento_de_vaciado_en_estado_servicio
Scenario: Rechazo de fila ante intento explícito de vaciar el estado de servicio con "null"
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Estado Servicio = null"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-092: Estado Servicio: No se permite vaciar el estado de servicio de la celda."
  And la fila se excluye de la persistencia transaccional

@HU-SIT-022 @negative @rechazo_fecha_invalida
Scenario: Rechazo de fila ante fecha cronológicamente inexistente o mal formateada
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Fecha Creacion = 32/13/2026"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-091: Fecha Creacion: Valor no permitido o fecha inválida: 32/13/2026 (Se espera formato DD/MM/AAAA)"
  And la fila se excluye de la persistencia transaccional
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 celdas con actualización de ciclo de vida en bloque en menos de $1.2\text{ s}$ en $p95$.
* **Aislamiento Funcional:** Cero mutaciones sobre parámetros de radiofrecuencia (PIRE, haz, ganancia, potencia, conector, tilts, azimut).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de tolerancia As-Is (catálogo bivalente, permisividad de fechas pasadas/futuras) formalizadas (`RN-SIT-125`, `RN-SIT-126`, `RN-SIT-234`).
  - [x] Regla de prohibición de vaciado de estado formalizada (`RN-SIT-127`).
  - [x] Regla de independencia de cálculos de RF aprobada (`RN-SIT-128`).
  - [x] Plantilla base de 3 columnas definida.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de actualización de celdas.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
