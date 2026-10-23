---
id: HU-SIT-018
title: "Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora"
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
  - RN-SIT-111
  - RN-SIT-112
  - RN-SIT-113
  - RN-SIT-114
  - RN-SIT-229
  - RN-SIT-230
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

# HU-SIT-018 -- Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones Móviles e Ingeniería RF con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), la `Banda Frecuencia` y/o el `Número Portadora`, validar su coincidencia contra los catálogos maestros oficiales en memoria, y persistir los cambios recalculando de forma automática los parámetros electromagnéticos derivados de radiofrecuencia.
* **Para:** Ejecutar campañas de refarming de espectro y reasignación de portadoras de forma masiva y ágil, reduciendo el riesgo de alteración accidental sobre el equipamiento físico o la sectorización lógica, asegurando que cualquier banda del catálogo pueda asignarse libremente sin restricciones de tecnología o modelo de antena según el comportamiento As-Is, y garantizando la obligatoriedad de portadora en celdas UMTS.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-111` [Validación Estricta de Catálogos Maestros]: Toda `Banda Frecuencia` y `Número Portadora` informada en el archivo debe existir y encontrarse en estado activo dentro de sus respectivos catálogos maestros de referencia. Si el valor ingresado no coincide con el catálogo, la fila es rechazada con badge `ERROR` (`MSG-SIT-ERR-081` para banda o `MSG-SIT-ERR-082` para portadora).
* `RN-SIT-112` [Dependencia Condicional Tecnológica para UMTS]: Para celdas desplegadas bajo tecnología UMTS (`tecnologia = 'UMTS'`), el campo `Número Portadora` es técnicamente mandatorio. Si la celda es UMTS y se intenta omitir o vaciar la portadora, el sistema rechaza la fila con `MSG-SIT-ERR-083`.
* `RN-SIT-113` [Recálculo Automático Derivado por Cambio de Banda]: La modificación del atributo `Banda Frecuencia` detona de forma síncrona el recálculo de ingeniería de radiofrecuencia: busca el nuevo patrón de radiación del modelo de antena para la nueva banda, deduciendo la Ganancia de Antena (dBi), Amplitud Beam horizontal/vertical (grados) y computando el nuevo valor de Potencia Efectiva Irradiada (PIRE):  
  $$\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$$
* `RN-SIT-114` [Aislamiento Estricto de Atributos]: Esta operación afecta exclusivamente a las columnas `banda_frecuencia` y `numero_portadora` en la tabla `celdas`, actualizando de forma derivada las columnas de radiación en `antenas_celda`. Todos los demás atributos (sectores, azimuth, tilts, alturas, modelos de equipo, códigos de cruce) permanecen intactos.
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en la base de datos de inventario (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Si la columna `Banda Frecuencia` o `Número Portadora` se recibe en blanco o vacía en el archivo CSV, el sistema omite la actualización de dicho atributo y preserva intacto el valor preexistente en la base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila coinciden con los que la celda ya tiene asignados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* `RN-SIT-229` [Independencia Operativa Banda vs. Modelo Antena As-Is]: El sistema no valida compatibilidad electromagnética entre la nueva banda asignada y el modelo de antena preexistente instalado en la celda. No existe bloqueo ni rechazo si la nueva banda cae fuera del rango teórico de la antena.
* `RN-SIT-230` [Universalidad de Bandas sin Restricción Tecnológica As-Is]: No existen bandas exclusivas por tecnología en el inventario; cualquier banda registrada en el catálogo maestro puede asociarse libremente a celdas `LTE`, `GSM`, `UMTS`, `CAMBIUM` o `NR`.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: Errores individuales en ciertas filas no cancelan la importación; las filas con badge `OK` se persisten con éxito.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_BANDA_PORTADORA`. Comprueba existencia de celda, valida presencia en catálogos maestros (`bandas_frecuencia`, `portadoras`), aplica regla condicional UMTS, ejecuta recálculo de PIRE/Ganancia en memoria y retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencia `UPDATE` sobre `celdas` y `antenas_celda` mediante JDBC Batching, actualiza `origen = 'carga masiva'`, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_BANDA_PORTADORA` -> Genera dinámicamente la plantilla CSV con las 3 columnas: `Celda`, `Banda Frecuencia`, `Número Portadora`.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas` (`banda_frecuencia`, `numero_portadora`, `origen`), `antenas_celda` (`ganancia_antena`, `amplitud_beam`, `pire`), `auditoria_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_BANDA_PORTADORA"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-018 @smoke @happy_path @actualizacion_banda_portadora_exitosa
Scenario: Actualización masiva exitosa de banda y portadora con recálculo de PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona "Editar celdas: Banda Frecuencia y Número Portadora"
  When sube un archivo CSV con 10 filas conteniendo códigos de celda válidos (ej: "C000193382")
  And asigna "Banda Frecuencia = 700" y "Número Portadora = 1"
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" la banda a 700 y la portadora a 1
  And recalcula automáticamente en "antenas_celda" la ganancia de antena, beam width y nuevo PIRE
  And los parámetros de sector, tilts y potencias de entrada permanecen intactos
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra las celdas con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-018 @happy_path @universalidad_banda_sin_restriccion_tecnologica
Scenario: Asignación libre de cualquier banda del catálogo a celdas de cualquier tecnología
  Given la celda "C000193383" tiene configurada la tecnología "GSM"
  When el usuario sube el archivo asignando la banda "700" (existente en catálogo maestro) a dicha celda
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" bajo la regla de universalidad RN-SIT-230
  And permite persistir válidamente la banda 700 en la celda GSM sin bloqueos de incompatibilidad

@HU-SIT-018 @happy_path @independencia_banda_antena
Scenario: Independencia operativa de banda frente al modelo de antena preexistente
  Given la celda "C000193384" posee un modelo de antena monocanal de 850 MHz
  When el usuario asigna la banda "1900" en el archivo de importación
  And ejecuta la validación y confirmación
  Then el sistema no bloquea la fila y aplica la regla permisiva RN-SIT-229
  And consolida la actualización con estado "ACTUALIZADO"

@HU-SIT-018 @negative @umts_portadora_obligatoria
Scenario: Rechazo de fila en celda UMTS ante portadora ausente o vacía
  Given la celda "C000193385" pertenece a la tecnología "UMTS"
  When el usuario carga en el archivo la celda informando "Banda Frecuencia = 850" y deja la portadora vacía
  And ejecuta la validación en el Paso 2
  Then el sistema marca la fila con badge "ERROR"
  And el detalle de error reporta "MSG-SIT-ERR-083: Portadora es obligatoria para celdas UMTS y no puede ser nula."
  And la fila no es persistida en el Paso 3

@HU-SIT-018 @negative @rechazo_banda_inexistente_catalogo
Scenario: Rechazo de fila ante banda de frecuencia no registrada en catálogo
  Given el usuario carga en el archivo una fila con "Banda Frecuencia = 9999" inexistente en catálogo
  When avanza a la validación en el Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-081: Banda de frecuencia no válida según catálogo maestro."
  And la fila se excluye de la persistencia transaccional
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Validación y recálculo electromagnético de 500 celdas en menos de $1.8\text{ s}$ en $p95$.
* **Consistencia de Cálculo:** Algoritmo determinístico para la interpolación de ganancia según modelo de antena en memoria.
* **Criterios DoR (Definition of Ready):**
  - [x] Regla de universalidad tecnológica de bandas formalizada (`RN-SIT-230`).
  - [x] Regla de independencia operativa banda vs. modelo de antena formalizada (`RN-SIT-229`).
  - [x] Restricción condicional de portadora para UMTS formalizada (`RN-SIT-112`).
  - [x] Catálogos maestros de Bandas y Portadoras sincronizados en caché.
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ en servicios de recálculo RF y actualización de banda.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
