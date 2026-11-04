---
id: HU-SIT-036
title: "Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en Repositorio Reportes"
epic: "Gestión y Consulta Individual de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-035
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-174
  - RN-SIT-179
  - RN-SIT-180
  - RN-SIT-181
  - RN-SIT-182
  - RN-SIT-183
  - RN-SIT-184
status: Validado_Funcional
priority: Medium-High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  cloud_storage: Amazon S3 (Object Lock / WORM / SSE-KMS / Presigned URLs)
  batch_orchestration: Spring Batch 5.x / AWS EventBridge Scheduler
  event_broker: Apache Kafka MSK
---

# HU-SIT-036 -- Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, ingeniero de radiofrecuencia (RF), planificador de red o auditor de telecomunicaciones autenticado en Sites Inventory que posea en su perfil el permiso oficial **`Visualizar Repositorio Reportes`** (claim `sites:reports:repository:read`).
* **Quiero:**  
  1. Que el sistema ejecute de manera desatendida y automática a fin de mes un corte congelado a nivel nacional (snapshot mensual) del "Reporte de Celdas" (41 columnas) y del "Reporte Geo" (58 columnas), almacenándolos en un repositorio de objetos en la nube (Amazon S3) bajo estrictas políticas de inmutabilidad (WORM).  
  2. Poder acceder a una bandeja dedicada denominada **"Repositorio Reportes"** para consultar cronológicamente los cortes mensuales generados, filtrar por rango de fechas y descargarlos bajo demanda mediante enlaces seguros prefirmados de corta duración.
* **Para:** Disponer de trazabilidad y visibilidad histórica inalterable sobre cómo evolucionan los parámetros de radiofrecuencia y emplazamiento celular a lo largo del tiempo (cambios de azimuts, tilts mecánicos/eléctricos, potencias, tecnologías, altas y bajas de sectores), eliminando la necesidad de costosos recálculos sobre la base de datos transaccional operativa, garantizando conformidad ante fiscalizaciones regulatorias (OSIPTEL / MTC) y evitando sobrecargas de memoria en el servidor mediante descargas directas desacopladas.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-179` [Ejecución Automática Programada a Cierre de Mes (Snapshot Batch)]:**
  - El proceso batch se activa de manera desatendida el último día calendario de cada mes a las 23:59:59 (hora local de Perú, America/Lima).
  - La fecha de fin de mes se autocalcula dinámicamente considerando variaciones mensuales y años bisiestos (ej: 28 o 29 de febrero, 30 de abril, 31 de mayo).
  - Extrae la totalidad del inventario nacional sin filtros para ambos reportes:
    * **Snapshot Reporte de Celdas:** 41 columnas técnicas (`RN-SIT-174`).
    * **Snapshot Reporte Geo:** 58 columnas técnicas, territoriales y de infraestructura de soporte (`RN-SIT-174`).
  - Persiste los metadatos de control en base de datos (`periodo`, `tipo_reporte`, `nombre_archivo`, `ruta_storage`, `total_registros`, `tamano_bytes`, `checksum_hash`, `fecha_ejecucion`, `estado`).
* **`RN-SIT-180` [Inmutabilidad, Versionado y Protección WORM en Almacenamiento Cloud]:**
  - Los archivos planos generados se depositan en el repositorio de objetos bajo la estructura jerárquica: `s3://[bucket]/snapshots/cell-inventory/YYYY/MM/`.
  - Nombres determinísticos de archivo: `report-cells-DD-MM-YYYY.csv` y `report-cells-geo-DD-MM-YYYY.csv`.
  - El bucket cuenta con políticas WORM (*Write Once, Read Many*) mediante *Amazon S3 Object Lock* en modo cumplimiento (*Compliance*) y cifrado del lado del servidor SSE-KMS. Queda prohibida la sobreescritura, renombrado o eliminación de snapshots históricos por cualquier usuario o proceso.
  - Cada archivo genera un hash criptográfico SHA-256 (`checksum_hash`) verificado en vuelo para garantizar integridad y no repudio.
* **`RN-SIT-181` [Descarga Desacoplada y Segura mediante URLs Prefirmadas (Presigned URLs)]:**
  - Al presionar el botón `DESCARGAR` de una fila, el backend genera una URL prefirmada temporal (`S3 Presigned URL`) con una vigencia de 15 minutos (900 segundos).
  - La vigencia de 15 minutos ha sido validada y confirmada por el analista funcional como suficiente para garantizar descargas completas incluso en conexiones con ancho de banda limitado.
  - La transferencia de bytes se realiza directamente entre el cliente (navegador web) y Amazon S3, logrando cero consumo de memoria heap o procesamiento en el microservicio backend.
  - Se despliega el Toast flotante `MSG-SIT-SUC-013` al iniciar la descarga. Si el usuario intenta usar un enlace expirado (>15 min), el sistema emite `MSG-SIT-ERR-124`.
* **`RN-SIT-182` [Política de Retención Histórica y Ciclo de Vida de Snapshots]:**
  - Los respaldos históricos se mantienen disponibles en la grilla activa durante un periodo mínimo de 36 meses (3 años).
  - Se aplican reglas de ciclo de vida en S3 (*S3 Lifecycle*): transición a almacenamiento de acceso infrecuente (*S3 Standard-IA*) a los 12 meses y archivo a *S3 Glacier Flexible Retrieval* a los 36 meses.
* **`RN-SIT-183` [Tolerancia a Fallos, Reintentos Exponenciales y Alertas de Observabilidad]:**
  - Si el proceso batch experimenta fallos durante la extracción de datos o la transferencia a S3, ejecuta hasta 3 reintentos con espaciado exponencial (5, 15 y 30 minutos).
  - Si los 3 reintentos fracasan, actualiza el estado del registro a `FALLIDO` con el detalle del error, emite un evento de alerta a Kafka y notifica al canal de soporte y observabilidad.
  - Un snapshot con estado `FALLIDO` no genera URL de descarga y despliega el mensaje `MSG-SIT-ERR-125`.
* **`RN-SIT-184` [Control de Acceso y Autorización RBAC a la Bandeja de Repositorio de Reportes]:**
  - El acceso a la vista "Repositorio Reportes" y la descarga de respaldos está restringido a usuarios autenticados cuyo perfil posea el permiso oficial **`Visualizar Repositorio Reportes`** (claim `sites:reports:repository:read`).
  - No existe discriminación por empresa (personal interno vs EECC/torreras): cualquier usuario cuyo rol tenga asignado este privilegio en la matriz RBAC podrá acceder.
  - Si un usuario sin este permiso intenta acceder a la ruta o consumir la API, el sistema bloquea con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-126`.
* **`RN-SIT-174` [Estándar de Formato, Delimitador y Codificación CSV]:**
  - Archivos de snapshot en formato `.csv` codificados en `UTF-8` sin BOM.
  - Separador obligatorio: pleca vertical (`|`).
  - Campos de texto entre comillas dobles (`"..."`), escapando comillas internas (`""`). Fechas formateadas como `DD/MM/YYYY`.
* **`RN-SIT-005` [Permisos de Acceso, Segregación y Confidencialidad por Empresa]:**
  - La visualización y descarga del repositorio histórico nacional se rige estrictamente por la presencia del permiso oficial `Visualizar Repositorio Reportes` en el perfil del usuario autenticado.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere claim OAuth2/JWT `sites:reports:repository:read` (Permission ID: `Visualizar Repositorio Reportes`). Validación a nivel de Spring Security `@PreAuthorize("hasAuthority('sites:reports:repository:read')")`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/reportes/repositorio` (200 OK, 400 Bad Request, 403 Forbidden).
    - Query Params: `fechaInicio` (LocalDate `YYYY-MM-DD`, opcional), `fechaFin` (LocalDate `YYYY-MM-DD`, opcional), `page` (int, default 0), `size` (int, default 10), `sort` (string, default `fechaEjecucion,desc`).
    - Valida que `fechaInicio <= fechaFin`; en caso contrario retorna HTTP 400 con `MSG-SIT-ERR-127`.
  * `GET /api/v1/reportes/repositorio/{idSnapshot}/descargar` (200 OK, 403 Forbidden, 404 Not Found, 409 Conflict).
    - Path Param: `idSnapshot` (UUID o Bigint).
    - Valida estado `COMPLETADO`. Si está en `FALLIDO` o no existe, retorna error con `MSG-SIT-ERR-125`.
    - Genera Presigned URL vía AWS S3 Java SDK v2 (`S3Presigner`) con TTL de 900 segundos (15 min) y `ResponseContentDisposition` configurada.
* **Orquestación Batch / S3:**
  - Microservicio: `ms-cell-inventory`.
  - Cron Trigger: AWS EventBridge Scheduler / Spring Scheduled `@Scheduled(cron = "59 59 23 L * ?")` en zona horaria `America/Lima`.
  - Extracción relacional vía cursor JDBC de lectura en Aurora PostgreSQL Serverless v2 con `fetchSize = 1000`.
  - Cálculo de hash SHA-256 en vuelo mediante `DigestOutputStream`.
  - Carga a S3 vía `S3Client.putObject` con metadatos y retención WORM habilitada.
* **Modelo de Datos (Persistencia Aurora PostgreSQL):**
  - Tabla de control: `tbl_control_snapshots_reportes` con columnas `id_snapshot` (PK), `periodo`, `tipo_reporte`, `nombre_archivo`, `ruta_storage`, `total_registros`, `tamano_bytes`, `checksum_hash`, `fecha_ejecucion`, `estado`, `error_detalle`, `created_at`.
* **Broker de Mensajería (Kafka MSK):**
  - Tópico: `telecom.sites.cellinventory.snapshots.v1`. Eventos: `SnapshotGeneradoEvent` y `SnapshotFallidoEvent`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-036 @smoke @scheduler @happy_path
Scenario: Ejecución desatendida exitosa de fin de mes de los snapshots nacionales de Celdas y Geo
  Given el cron scheduler detecta el último día del mes a las 23:59:59 (hora Perú)
  When el servicio batch extrae la totalidad del inventario celular nacional de celdas y geo
  Then genera los archivos "report-cells-DD-MM-YYYY.csv" (41 columnas) y "report-cells-geo-DD-MM-YYYY.csv" (58 columnas)
  And los almacena en el bucket S3 bajo la ruta "snapshots/cell-inventory/YYYY/MM/" con bloqueo WORM
  And registra los metadatos en la tabla de control con estado "COMPLETADO" y su hash SHA-256
  And emite el evento Kafka "SnapshotGeneradoEvent"

@HU-SIT-036 @ui @query @happy_path
Scenario: Consulta y listado de respaldos históricos en la pantalla Repositorio Reportes
  Given el usuario autenticado cuenta con el permiso "Visualizar Repositorio Reportes"
  When ingresa al módulo Cell Inventory y selecciona la pestaña "Repositorio Reportes"
  Then el sistema presenta la grilla con los cortes mensuales disponibles ordenados descendentemente por fecha
  And cada fila muestra la Fecha de corte, Nombre de Archivo y el botón de acción "DESCARGAR"
  And el paginador permite alternar entre 10, 25 y 50 registros por página

@HU-SIT-036 @ui @filter
Scenario: Filtrado de respaldos históricos por rango de fechas
  Given el usuario se encuentra en la pantalla "Repositorio Reportes"
  When selecciona en el selector de fechas el rango "01/09/2026" al "31/10/2026" y pulsa "FILTRAR"
  Then la grilla se actualiza mostrando únicamente los respaldos ejecutados en dicho intervalo
  And si no existen coincidencias despliega el mensaje informativo "No se encontraron respaldos históricos que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-015)

@HU-SIT-036 @download @s3_presigned
Scenario: Descarga exitosa de un respaldo histórico mediante Presigned URL
  Given el usuario visualiza el snapshot "report-cells-30-09-2026.csv" en la grilla
  When hace clic sobre el botón "DESCARGAR"
  Then el sistema despliega el Toast de éxito "Iniciando descarga del respaldo correspondiente al periodo 2026-09..." (MSG-SIT-SUC-013)
  And el backend genera una S3 Presigned URL segura con vigencia de 15 minutos (900 segundos)
  And el navegador web inicia la descarga directa del archivo CSV desde Amazon S3 sin pasar por el heap del servidor
  And el archivo descargado conserva el delimitador "|" y codificación UTF-8 sin BOM

@HU-SIT-036 @negative @expired_url
Scenario: Intento de descarga con enlace expirado o reporte no disponible
  Given el usuario intenta descargar un enlace cuya vigencia de 15 minutos ya ha caducado
  When el navegador solicita el recurso a Amazon S3
  Then el sistema notifica el error "El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente." (MSG-SIT-ERR-124)

@HU-SIT-036 @negative @validation
Scenario: Validación de consistencia temporal en filtro por rango de fechas
  Given el usuario ingresa una fecha inicial "31/10/2026" superior a la fecha final "01/10/2026"
  When presiona el botón "FILTRAR"
  Then el sistema no ejecuta la consulta al backend
  And presenta la alerta de error "El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final." (MSG-SIT-ERR-127)

@HU-SIT-036 @security @rbac
Scenario: Bloqueo de acceso por carencia de permiso RBAC oficial
  Given un usuario cuyo perfil no posee asignado el permiso "Visualizar Repositorio Reportes"
  When intenta acceder a la ruta "/cell-inventory/reports-repository/" o consumir el endpoint del repositorio
  Then el sistema deniega el acceso con código HTTP 403 Forbidden
  And presenta el mensaje de error "No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos." (MSG-SIT-ERR-126)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_listado_repositorio_reportes.png` (Pantalla general "Repositorio Reportes" con breadcrumb, cabecera de filtro de fechas, grilla con botón DESCARGAR y paginador inferior).
* **Referencia Visual 02:** `assets/filtro_fecha_1_repositorio_reportes.png` (Selector de rango de fechas abierto desplegando calendario interactivo y visualización del rango seleccionado).
* **Referencia Visual 03:** `assets/filtro_fecha_2_repositorio_reportes.png` (Detalle de selección de fecha fin en datepicker interactivo para consulta acotada).

