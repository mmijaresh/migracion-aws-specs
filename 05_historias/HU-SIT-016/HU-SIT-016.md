---
id: HU-SIT-016
title: "Carga Masiva: Edición y Actualización Integral de Celdas Existentes"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-106
  - RN-SIT-107
  - RN-SIT-225
  - RN-SIT-226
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

# HU-SIT-016 -- Carga Masiva: Edición y Actualización Integral de Celdas Existentes

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario de Operaciones Móviles e Ingeniería RF con permiso explícito `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo identificadores de celdas preexistentes (`Código de Celda`) y los parámetros que requieran modificación, validar su consistencia técnica y referencial en memoria, y confirmar la actualización masiva de los registros válidos.
* **Para:** Ejecutar el mantenimiento masivo y optimización de radiofrecuencia sobre el parque de celdas desplegadas, asegurando que los campos vacíos o con `"null"` preserven íntegros sus valores preexistentes (política de no vaciado), permitiendo la reasignación de estación física (`Código Único`), recalculando automáticamente los derivados electromagnéticos (PIRE, Ganancia y Haz) y omitiendo transacciones redundantes sin cambios.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-103` [Tratamiento de Datos / No Alteración por Campo Vacío]: Si una columna editable en el archivo CSV se recibe en blanco (vacía), el sistema no borra ni sobreescribe el valor preexistente en la base de datos; la operación omite selectivamente la actualización de ese atributo y preserva intacto el dato actual.
* `RN-SIT-104` [Tratamiento de Datos / Política de No Vaciado por "null"]: No existe mecanismo de vaciado o anulación de datos en la edición masiva. Si en el archivo CSV se ingresa el texto literal `"null"`, un campo en blanco o una cadena vacía, el motor omite el campo y preserva íntegro el valor original de la celda en base de datos.
* `RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]: Si los valores provistos en una fila coinciden exactamente con los datos ya registrados en la base de datos para dicha celda, el motor omite la sentencia `UPDATE` para esa entidad, contabilizándola en el balance de ejecución como omitida sin generar escrituras redundantes ni sobrecargar los logs.
* `RN-SIT-106` [Autocálculo / Disparadores de Recálculo de RF]: Si la edición modifica la `Banda Frecuencia`, el `Modelo Antena`, la `Potencia` o la `Pérdida Conector`, el backend dispara automáticamente el recálculo de la Potencia Efectiva Irradiada (PIRE) según la fórmula:  
  $$\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$$  
  así como la deducción paramétrica de Ganancia y Amplitud Beam a partir del catálogo de antenas (`RN-SIT-100`).
* `RN-SIT-107` [Bloqueante / Casuísticas de Rechazo Exclusivas de Edición]: Una fila de edición será rechazada (marcada con badge `ERROR` y excluida de persistencia) ante cualquiera de los siguientes fallos:
  1. Ausencia o inexistencia del `Código de Celda` en el inventario (`MSG-SIT-ERR-078`).
  2. Si se informa `Código Único`, que este no exista en el catálogo maestro de sitios (`MSG-SIT-ERR-077`).
  3. Valores fuera de los rangos numéricos estandarizados o incompatibles con catálogos oficiales.
* `RN-SIT-225` [Integridad Referencial / Reasignación de Sitio en Edición]: En la edición masiva (así como en la individual), se permite reasignar una celda a otra estación física. Si se informa un `Código Único` distinto al actual, el backend valida que dicho sitio exista activamente en el catálogo maestro de sitios y reasocia formalmente la celda al nuevo emplazamiento de infraestructura.
* `RN-SIT-226` [Desacoplamiento Funcional / Alcance de Reporte vs. Auditoría en Mantenimiento]: El reporte exportable del asistente en el Paso 3 se enfoca exclusivamente en el balance transaccional del lote (identificador, estado `ACTUALIZADO` o `ERROR` y motivos de rechazo). No incluye columnas comparativas históricas (*"Valor Anterior"* vs *"Valor Nuevo"*). La trazabilidad comparativa completa se encuentra desacoplada y se consulta a través del módulo especializado `MANTENIMIENTO > Seguimiento / Auditoría`.
* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Toda celda modificada mediante este proceso masivo actualizará su atributo de auditoría con `origen = "carga masiva"`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere scope OAuth2/JWT `sites:cells:edit` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Ingesta CSV con `tipoOperacion = EDITAR_CELDAS`. Comprueba existencia de `codigo_celda`, evalúa modificaciones no vacías, valida catálogos y rangos, recalcula derivadas de RF y retorna grilla de previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma el lote (`batchId`). Filtra filas en estado `OK`, ejecuta `UPDATE` selectivo sobre atributos informados mediante JDBC Batching, actualiza `origen = 'carga masiva'`, emite evento Kafka y retorna balance final (HTTP 200 OK, HTTP 404 Not Found, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/EDITAR_CELDAS` -> Descarga la plantilla CSV oficial para edición integral conteniendo `codigo_celda` como columna principal.
  * `GET /api/v1/celdas/importacion/errores/{batchId}` -> Descarga en streaming del reporte CSV con las filas observadas y motivos de error.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas`, `antenas_celda`, `lotes_carga_masiva`, `detalle_lote_celdas`.
  * Consulta de verificación de existencia: `SELECT c.* FROM celdas c WHERE c.codigo_celda = :codigoCelda;`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `com.telecom.sites.CellInventoryBatchProcessedEvent` con `operationType: "EDITAR_CELDAS"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-016 @smoke @happy_path @edicion_masiva_exitosa
Scenario: Actualización masiva de celdas preservando campos vacíos y recalculando PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And accede al asistente de Carga Masiva y selecciona la operación "Editar celdas"
  When sube un archivo CSV con 20 filas conteniendo códigos de celda válidos (ej: "C000192827")
  And el archivo actualiza únicamente "Potencia" y "Pérdida Conector", dejando las demás columnas en blanco
  And hace clic en "Siguiente" y valida la previsualización en el Paso 2
  And pulsa el botón "Confirmar" en el Paso 3
  Then el backend actualiza en base de datos las 20 celdas
  And recalcula automáticamente el valor de PIRE en base a la nueva potencia y pérdida
  And los atributos no informados (Azimuth, Tilts, Frecuencias) preservan exactamente sus valores preexistentes
  And se graba el atributo "origen = 'carga masiva'"
  And la grilla final muestra las celdas en estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-016 @happy_path @reasignacion_sitio
Scenario: Reasignación exitosa de sitio (Código Único) durante la edición masiva
  Given la celda "C000193001" se encuentra asociada al sitio "LI07185"
  When el usuario carga en el archivo de edición la celda "C000193001" con Código Único "AR00026" (sitio existente en catálogo)
  And ejecuta la validación y confirmación del lote
  Then el sistema valida la existencia de "AR00026" en la base de datos de sitios
  And actualiza la celda "C000193001" reasociándola al sitio "AR00026"
  And la fila se consolida con estado "ACTUALIZADO"

@HU-SIT-016 @validation @politica_no_vaciado_null
Scenario: Preservación de dato existente ante el envío de literal "null" o vacío
  Given la celda "C000193002" tiene configurado "Azimuth = 120" y "Nombre Nodo = NODO_SUR"
  When el usuario carga dicha celda enviando el texto literal "null" en Azimuth y espacio vacío en Nombre Nodo
  And ejecuta la confirmación de la importación
  Then el backend omite la actualización de ambos campos
  And la celda mantiene en base de datos "Azimuth = 120" y "Nombre Nodo = NODO_SUR"

@HU-SIT-016 @negative @rechazo_celda_inexistente
Scenario: Rechazo de fila por código de celda inexistente en base de datos
  Given el usuario carga en el archivo la celda "C999999999" que no existe en el inventario
  When el sistema ejecuta la validación en el Paso 2
  Then asigna a la fila el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario"
  And el registro es omitido de la persistencia en el Paso 3
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Actualización selectiva en bloque de 500 celdas con recálculo de PIRE en menos de $2.0\text{ s}$ en $p95$.
* **Eficiencia de Escritura:** Mecanismo de detección de cambios (dirty checking) en memoria para omitir sentencias SQL sobre entidades sin deltas (`RN-SIT-105`).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de preservación de campos vacíos y no vaciado por `"null"` aprobadas (`RN-SIT-103`, `RN-SIT-104`).
  - [x] Regla de reasignación de `Código Único` documentada (`RN-SIT-225`).
  - [x] Desacoplamiento de comparativa histórica de auditoría hacia el módulo de Mantenimiento acordada (`RN-SIT-226`).
* **Criterios DoD (Definition of Done):**
  - [x] Pruebas unitarias y de integración de actualización selectiva y recálculo de RF con cobertura $\ge 85\%$.
  - [x] 100% de escenarios BDD Gherkin validados.
  - [x] Visores interactivos HTML funcional y técnico generados con badges de estado `Generado`.
