---
id: HU-SIT-017
title: "Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas"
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
  - RN-SIT-108
  - RN-SIT-109
  - RN-SIT-110
  - RN-SIT-227
  - RN-SIT-228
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

# HU-SIT-017 -- Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones Móviles e Ingeniería de Red con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ligero conteniendo exclusivamente el identificador de celda (`Celda`) y los atributos de sector (`Sector Físico` y `Sector Lógico`), validar la consistencia numérica y las reglas de rango y preservación en memoria, y confirmar la actualización masiva de los registros conformes.
* **Para:** Agilizar las reconfiguraciones de sectorización en la red celular mediante una plantilla focalizada de 3 columnas, garantizando el aislamiento estricto de los demás parámetros de la estación (sin sobreescritura accidental ni recálculos innecesarios de radiofrecuencia), aplicando clamping automático a 255 ante valores desbordados, preservando los datos preexistentes ante el ingreso de cero o valores vacíos, y permitiendo la coexistencia de sectores homólogos en el mismo sitio bajo la permisividad As-Is.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-108` [Aislamiento Estricto de Atributos]: La operación de edición masiva segmentada afecta única y exclusivamente a los campos `Sector Físico` (`sector_fisico`) y `Sector Lógico` (`sector_logico`). Todos los demás atributos de la celda (azimuth, tilts, alturas, potencias, frecuencias, jumpers, antenas, modelos) permanecen inalterados y no se detonan recálculos automáticos de ingeniería de RF (haz, ganancia, PIRE).
* `RN-SIT-109` [Validación de Tipo Numérico]: Los campos `Sector Físico` y `Sector Lógico` exigen estrictamente valores numéricos enteros. Si en el archivo se informan caracteres alfabéticos, cadenas de texto, caracteres especiales o números decimales con punto/coma, la fila es rechazada con badge `ERROR` (`MSG-SIT-ERR-079`).
* `RN-SIT-110` [Restricción de Vaciado Condicionado para LTE]: Para celdas desplegadas con tecnología LTE (`tecnologia = 'LTE'`), el campo `Sector Lógico` es técnicamente mandatorio. El sistema prohíbe explícitamente vaciar o anular el sector lógico de una celda LTE (`MSG-SIT-ERR-080`).
* `RN-SIT-107` [Validación de Existencia de Celda]: El `Código de Celda` (`C00000000X`) es la clave principal mandataria de búsqueda. La celda debe existir activamente en la base de datos de inventario. Si el campo viene vacío o el identificador no existe, la fila es rechazada de inmediato (`MSG-SIT-ERR-078`).
* `RN-SIT-103` [Regla de No Alteración por Campo Vacío]: Si la columna `Sector Físico` o `Sector Lógico` se recibe en blanco o vacía en el archivo CSV, el sistema omite la actualización de dicho atributo y preserva intacto el valor preexistente en la base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila coinciden con los que la celda ya tiene asignados en base de datos (o si ambos campos vienen vacíos / en 0), la fila se marca como `SIN_CAMBIOS` y se omite de la persistencia transaccional sin generar escrituras redundantes.
* `RN-SIT-227` [Rango Numérico, Tratamiento de Cero y Clamping Máximo a 255]:
  1. El rango operativo válido para `Sector Físico` y `Sector Lógico` es de `1` a `255`.
  2. Si el usuario ingresa el valor `0`, el sistema **no cambia el valor original**, comportándose de forma análoga a un campo vacío u omitido (preservación del valor preexistente).
  3. Si el usuario ingresa un valor entero mayor a `255` (ejemplo: `2133`), el sistema aplica un tope o ajuste automático (*clamping*), persistiendo de forma automática el valor máximo permitido de `255`.
* `RN-SIT-228` [Política Permisiva de Duplicidad Intra-Sitio As-Is]: No existe validación restrictiva ni bloqueo por duplicidad de sectores dentro de un mismo sitio. El sistema permite de forma permisiva que múltiples celdas asociadas al mismo `Código Único` compartan el mismo sector físico o lógico.
* `RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]: La existencia de filas con badge `ERROR` no cancela la operación global. El usuario puede confirmar la importación y el sistema persistirá el 100% de las filas con badge `OK`.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada mediante este proceso masivo actualizará su atributo de auditoría con `origen = "carga masiva"`, registrando además el usuario autenticado y timestamp UTC.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere claims JWT con scope `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta Multipart CSV con parámetro `tipoOperacion = EDITAR_CELDAS_SECTORES`. Mapea las 3 columnas, verifica existencia de celda, valida enteros, aplica regla de valor `0` (preservación), clamping para valores $>255$ y regla LTE condicional. Retorna previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas `OK`, ejecuta sentencia `UPDATE celdas SET sector_físico = :sf, sector_logico = :sl, origen = 'carga masiva', usuario_modificacion = :usr, fecha_modificacion = NOW() WHERE codigo_celda = :cod`, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS_SECTORES` -> Genera y descarga dinámicamente la plantilla CSV con las 3 columnas: `Celda`, `Sector Físico`, `Sector Lógico`.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming de Excel/CSV con los registros observados y detalle del motivo de rechazo.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tabla principal: `celdas` (columnas `sector_fisico INT`, `sector_logico INT`, `origen VARCHAR(32)`).
  * Tabla de auditoría: `auditoria_celdas` (registra de forma desacoplada los cambios aplicados).
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS_SECTORES"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-017 @smoke @happy_path @actualizacion_sectores_exitosa
Scenario: Actualización masiva exitosa de sector físico y sector lógico
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona "Editar celdas: Sector Físico y Sector Lógico"
  When sube un archivo CSV con 10 filas conteniendo códigos de celda válidos (ej: "C000193382")
  And asigna "Sector Físico = 3" y "Sector Lógico = 12"
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el sector físico a 3 y el sector lógico a 12
  And los parámetros de radiofrecuencia (PIRE, Ganancia, Azimuth, Potencia) permanecen inalterados
  And se registra "origen = 'carga masiva'"
  And la grilla final muestra las celdas con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-017 @happy_path @clamping_maximo_255
Scenario: Ajuste automático (clamping) a 255 para sectores mayores a 255
  Given la celda "C000193383" existe en inventario
  When el usuario carga en el archivo CSV "Sector Físico = 2133" y "Sector Lógico = 500"
  And ejecuta la validación y confirmación del lote
  Then el sistema aplica la regla RN-SIT-227 y ajusta automáticamente ambos valores a 255
  And persiste en base de datos "sector_fisico = 255" y "sector_logico = 255"
  And la fila se consolida con badge "ACTUALIZADO"

@HU-SIT-017 @happy_path @tratamiento_valor_cero
Scenario: Preservación de sector preexistente ante el ingreso de valor cero o campo vacío
  Given la celda "C000193384" tiene configurado "Sector Físico = 4" y "Sector Lógico = 8"
  When el usuario carga en el archivo "Sector Físico = 0" y deja la columna "Sector Lógico" en blanco
  And confirma la ejecución del lote
  Then el backend omite la modificación de ambos campos según RN-SIT-103 y RN-SIT-227
  And la celda conserva en base de datos "Sector Físico = 4" y "Sector Lógico = 8"
  And la fila se reporta como "SIN_CAMBIOS"

@HU-SIT-017 @happy_path @permisividad_sectores_intra_sitio
Scenario: Permisividad de asignación del mismo sector a múltiples celdas del mismo sitio
  Given el sitio "LI07185" contiene las celdas "C000193382" y "C000193385"
  And la celda "C000193382" ya cuenta con "Sector Físico = 1"
  When el usuario carga en el archivo masivo para la celda "C000193385" el valor "Sector Físico = 1"
  And ejecuta la validación en el Paso 2
  Then el sistema valida la fila con badge "OK" bajo la regla permisiva RN-SIT-228
  And permite persistir exitosamente el sector duplicado sin bloqueos de unicidad

@HU-SIT-017 @negative @rechazo_celda_inexistente
Scenario: Rechazo de fila por código de celda inexistente en inventario
  Given el usuario carga en el archivo la celda "C000999999" inexistente en inventario
  When se ejecuta la validación en el Paso 2
  Then asigna a la fila el badge visual "ERROR"
  And la columna de observaciones detalla "MSG-SIT-ERR-078: Celda no existe en el sistema."
  And la fila no es persistida en base de datos en el Paso 3

@HU-SIT-017 @negative @rechazo_valor_no_numerico
Scenario: Rechazo de fila por formato no entero o alfanumérico en sectores
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo "Sector Físico = ABC" o "Sector Físico = 2.5"
  When se ejecuta la validación en el Paso 2
  Then el backend marca la fila con badge "ERROR"
  And el detalle de error reporta "MSG-SIT-ERR-079: Valor inválido: Sector Físico debe ser un número entero."
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Procesamiento de hasta 1,000 registros de sectores en menos de $1.5\text{ s}$ en $p95$ gracias al bajo payload de 3 columnas y exclusión de recálculos de RF.
* **Aislamiento Funcional:** Cero mutaciones sobre las tablas de parámetros de antena (`antenas_celda`) o frecuencias (`frecuencias_celda`).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de rango [1..255], tratamiento de valor `0` y clamping máximo a 255 formalizadas (`RN-SIT-227`).
  - [x] Política permisiva As-Is de sectores duplicados intra-sitio formalizada (`RN-SIT-228`).
  - [x] Regla de aislamiento estricto de atributos de sector sin recálculo de RF aprobada (`RN-SIT-108`).
* **Criterios DoD (Definition of Done):**
  - [x] Cobertura de pruebas unitarias y de integración $\ge 85\%$ sobre el servicio de actualización de sectores.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
