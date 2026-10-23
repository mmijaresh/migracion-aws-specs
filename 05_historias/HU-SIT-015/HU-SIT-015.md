---
id: HU-SIT-015
title: "Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-099
  - RN-SIT-100
  - RN-SIT-101
  - RN-SIT-102
  - RN-SIT-222
  - RN-SIT-223
  - RN-SIT-224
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

# HU-SIT-015 -- Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario del equipo de Operaciones Móviles e Ingeniería RF con permiso explícito `Crear celdas`.
* **Quiero:** Cargar un archivo estructurado CSV con el inventario técnico de nuevas celdas celulares (26 columnas), verificar su consistencia sintáctica, compatibilidad tecnológica y correspondencia con catálogos maestros en una etapa de validación en memoria, y confirmar la creación masiva de los registros íntegros con derivación automática de parámetros de radiofrecuencia.
* **Para:** Agilizar el despliegue y puesta en marcha de estaciones base celulares sin necesidad de registrar celda por celda manualmente en la plataforma, garantizando que el sistema asigne el código secuencial correlativo oficial (`C00000000X`), inicialice el estado operativo en `"En servicio"` y calcule de forma automática la potencia efectiva irradiada (PIRE), ganancia y apertura de haz de antena.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-099` [Auditoría / Trazabilidad de Origen]: Todo registro de celda creado a través del flujo de Alta Masiva debe persistirse automáticamente en la base de datos con el atributo de trazabilidad `origen = "carga masiva"`.
* `RN-SIT-100` [Autocálculo / Ingeniería RF]: A partir de la frecuencia de servicio y el modelo de antena informado, el backend deduce automáticamente la Ganancia de Antena (dBi) y la Amplitud de Haz (grados). Adicionalmente, computa y persiste la Potencia Efectiva Irradiada (PIRE) según la fórmula:  
  $$\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$$
* `RN-SIT-101` [Algoritmo Heurístico / Aproximación]: Si el catálogo del modelo de antena no presenta coincidencia exacta con la frecuencia enviada para el cálculo de apertura y ganancia, el backend aplica aproximación por cercanía al valor paramétrico más próximo dentro de los límites válidos. De no existir correspondencia razonable, asigna valor nulo sin interrumpir la creación de la celda.
* `RN-SIT-102` [Bloqueante / Casuísticas de Rechazo por Fila]: Una fila de creación será rechazada (marcada con badge `ERROR` y omitida de persistencia) ante cualquiera de las siguientes condiciones concurrentes:
  1. Ausencia o inexistencia del `Código Único` en la base de datos de sitios (`MSG-SIT-ERR-077`).
  2. Incumplimiento de dependencias tecnológicas: Celdas **LTE** sin Sector Lógico (`MSG-SIT-ERR-080`), sin EUTRAN o sin eNodeB; Celdas **UMTS** sin Número de Portadora homologada (`MSG-SIT-ERR-083`) o sin CI/SAC; Celdas **GSM** sin CI/SAC.
  3. Inconsistencia o ausencia en cualquiera de los 9 catálogos vinculados (Banda Frecuencia, Número Portadora, Modelo Jumper, Modelo Antena, Tecnología, Controlador, Modelo Equipo, Subtipo EBC).
  4. Valores fuera de los rangos numéricos estandarizados (Tilts `[-999.99, 999.99]`, Azimuth `[0, 4294967295]`, Altura `[-999.99, 999.99]`, etc.) según `MSG-SIT-ERR-075` y `MSG-SIT-ERR-084`.
* `RN-SIT-222` [Identificador / Nomenclatura y Correlativo Global]: El código de celda **no** forma parte de la plantilla de carga masiva. El sistema genera para cada celda creada un identificador único correlativo bajo el formato oficial **`C00000000X`** (prefijo literal `C` en mayúscula seguido de 9 dígitos numéricos correlativos con ceros a la izquierda, iniciando históricamente desde `C000000001` hasta `C000193381`). La próxima celda a registrar en el sistema será unívocamente **`C000193382`**, con independencia del sitio o configuración técnica asociada.
* `RN-SIT-223` [Ciclo de Vida / Inicialización de Estado de Servicio]: El campo `Estado de Servicio` no forma parte de las columnas de la plantilla de importación. El motor transaccional inicializa y persiste automáticamente toda celda nueva en estado operativo **`"En servicio"`**. Si se requiere modificar dicho estado (ej: a `"Desmontado"` o `"Fuera de servicio"`), debe realizarse posteriormente desde la acción individual "Editar celda" (`HU-SIT-033`) o mediante el proceso masivo en la opción "Editar celdas: Estado Servicio y Fecha Creación" (`HU-SIT-022`).
* `RN-SIT-224` [Permisividad As-Is / Duplicidad de Configuración]: El sistema opera bajo política permisiva As-Is: se permite registrar celdas que compartan la misma combinación técnica de atributos (`Sector Físico`, `Banda Frecuencia`, `Tecnología` y `Código Único`). El motor de validación no emite advertencias, errores ni alertas de duplicidad para esta casuística, procediendo con la creación y asignación de un nuevo código correlativo independiente para cada registro válido.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos RBAC:** Requiere scope OAuth2/JWT `sites:cells:create` y `sites:cells:batch:write`.
* **Microservicio Responsable:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `POST /api/v1/celdas/importacion/validar` -> Procesa archivo CSV multipart con `tipoOperacion = CREAR_CELDAS`. Ejecuta parseo de las 26 columnas, valida existencia de `codigo_unico`, catálogos y rangos, computa PIRE y devuelve la grilla de previsualización (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `POST /api/v1/celdas/importacion/ejecutar` -> Confirma la persistencia del lote. Para cada fila en estado `OK`, genera la secuencia `C00000000X` (`RN-SIT-222`), asigna estado `"En servicio"` (`RN-SIT-223`), graba `origen = 'carga masiva'` (`RN-SIT-099`) y persiste en transacción atómica (HTTP 200 OK, HTTP 409 Conflict, HTTP 500 Internal Server Error).
  * `GET /api/v1/celdas/importacion/plantillas/CREAR_CELDAS` -> Descarga la plantilla CSV oficial con las 26 columnas de cabecera formateadas en UTF-8.
  * `GET /api/v1/celdas/importacion/catalogos/referencia` -> Descarga archivo Excel/ZIP con los 9 catálogos maestros requeridos para el alta.
* **Modelo de Datos y Persistencia (PostgreSQL Aurora 16):**
  * Secuencia global: `CREATE SEQUENCE IF NOT EXISTS seq_codigo_celda START WITH 193382 INCREMENT BY 1;`
  * Tablas impactadas: `celdas`, `antenas_celda`, `frecuencias_celda`, `equipos_celda`, `lotes_carga_masiva`, `detalle_lote_celdas`.
* **Broker de Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.batch.processed.v1`.
  * Evento: `com.telecom.sites.CellInventoryBatchProcessedEvent` con `operationType: "CREAR_CELDAS"`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-015 @smoke @happy_path @alta_masiva_exitosa
Scenario: Creación masiva exitosa de celdas con correlativo C00000000X y estado En Servicio
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Crear Celda"
  And accede al asistente de Carga Masiva y selecciona la operación "Crear celdas"
  When sube un archivo CSV con 50 registros válidos asociados al Código Único "LI07185"
  And el archivo no incluye las columnas "Código de Celda" ni "Estado de Servicio"
  And hace clic en "Siguiente" y valida la previsualización en el Paso 2
  And pulsa el botón "Confirmar" en el Paso 3
  Then el backend persiste atómicamente las 50 celdas en base de datos
  And a cada celda se le asigna el código correlativo secuencial bajo formato "C00000000X" (iniciando en C000193382)
  And todas las celdas creadas se inicializan automáticamente con estado "En servicio"
  And se registra el valor "carga masiva" en el atributo de auditoría "origen"
  And los campos "PIRE", "Ganancia Antena" y "Amplitud Beam" quedan calculados y persistidos
  And la interfaz muestra el estado "CREADO" para los 50 registros y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-015 @happy_path @permisividad_duplicidad
Scenario: Registro permisivo de celdas con configuración idéntica (As-Is)
  Given el sitio "LI07185" ya cuenta con una celda activa con Sector Físico 1, Banda 700 y Tecnología LTE
  When el usuario carga una nueva celda en el archivo con los mismos valores de Sector 1, Banda 700, LTE y Código Único "LI07185"
  And ejecuta la validación en el Paso 2
  Then el motor de validación asigna el badge "OK" a la fila
  And no emite ninguna advertencia ni bloqueo por duplicidad técnica
  And al confirmar en el Paso 3, se crea la nueva celda con un código correlativo independiente

@HU-SIT-015 @negative @rechazo_dependencia_lte
Scenario: Rechazo de fila por omisión de Sector Lógico en tecnología LTE
  Given el usuario procesa un archivo donde la fila 8 corresponde a tecnología "LTE" con Sector Lógico en blanco
  When el sistema ejecuta la validación en el Paso 2
  Then asigna a la fila 8 el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-080: Sector Lógico es mandatorio para celdas con tecnología LTE"
  And la celda no es persistida en el Paso 3
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento Transaccional (NFR SLA):** Persistencia en bloque de 500 celdas con derivación de PIRE y generación correlativa en menos de $2.5\text{ s}$ en $p95$.
* **Integridad Secuencial:** Generación de secuencias correlativas de celda libres de colisiones concurrentes mediante secuencia nativa de PostgreSQL (`seq_codigo_celda`).
* **Criterios DoR (Definition of Ready):**
  - [x] Reglas de negocio catalogadas (`RN-SIT-099` a `RN-SIT-102`, `RN-SIT-222` a `RN-SIT-224`).
  - [x] Matriz de 26 columnas de la plantilla formalizada sin ambigüedades.
  - [x] Regla de nomenclatura correlativa `C00000000X` e inicialización en `"En servicio"` homologadas por el analista funcional.
* **Criterios DoD (Definition of Done):**
  - [x] Pruebas unitarias de cálculo de PIRE y generación de correlativo validadas con cobertura $\ge 85\%$.
  - [x] Escenarios BDD Gherkin cubiertos al 100%.
  - [x] Visores interactivos HTML funcional y técnico generados con badges de estado `Generado`.
