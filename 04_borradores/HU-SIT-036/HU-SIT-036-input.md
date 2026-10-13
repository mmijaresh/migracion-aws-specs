---
id: HU-SIT-036
title: Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"
epic: Gestión y Consultas de Celdas
domain: sites_inventory
bounded_context: sites_inventory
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
status: Draft
priority: Medium-High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el requerimiento funcional o verificada en la arquitectura operativa As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-036`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la exportación en streaming de reportes de celdas HU-SIT-035).*
- **Título de la Historia:** Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes".  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy).  
  *(✅ Identificado en el contexto operativo).*
- **Módulo Funcional:** Cell Inventory / Submódulo o Pestaña "Repositorio Reportes" (Ruta funcional: `/uniquecodes/reports-repository/` o `/cell-inventory/reports-repository/`).  
  *(✅ Módulo indicado en el borrador funcional).*
- **Rol de Usuario (Como):** Gestor de Despliegue Móvil (`DESPLIEGUE_MOVIL_GESTOR`), Controlador de Red (`PLANESTRATEGICA_CONTROLADOR`), Auditor de Telecomunicaciones / Sistemas o Administrador del Sistema.  
  *(✅ Roles identificados; ⚠️ El analista funcional debe confirmar si las empresas colaboradoras [EECC] o torreras tendrán visibilidad del repositorio o si el acceso queda estrictamente reservado para personal interno corporativo).*
- **Acción / Necesidad (Quiero):**  
  1. Que el sistema ejecute de manera desatendida, automática y programada a fin de mes un corte consolidado a nivel nacional (snapshot mensual) del "Reporte de Celdas" (41 columnas) y del "Reporte Geo" (58 columnas), almacenándolos en un repositorio de objetos en la nube (Object Storage / Amazon S3) bajo esquemas de estricta inmutabilidad.
  2. Que los usuarios puedan acceder a una vista dedicada denominada **"Repositorio Reportes"** para listar cronológicamente todos los cortes mensuales generados y descargarlos bajo demanda mediante URLs seguras prefirmadas de corta duración.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Disponer de trazabilidad y visibilidad histórica inmutable sobre cómo han evolucionado los parámetros de radiofrecuencia y emplazamiento celular a lo largo del tiempo (variaciones de azimuts, tilts mecánicos y eléctricos, potencias de transmisión, tecnologías, altas y bajas de sectores), eliminando la necesidad de realizar recálculos costosos sobre la base de datos transaccional operativa, garantizando conformidad ante auditorías corporativas y regulatorias (OSIPTEL / MTC) y evitando saturaciones en el servidor de aplicaciones mediante descargas directas desacopladas.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El inventario celular de Sites Inventory administra de forma dinámica más de 119,000 celdas activas a nivel nacional. La base de datos transaccional solo refleja el estado presente (fotografía en tiempo real) de la red, dado que las celdas sufren continuos cambios de configuración por planes de optimización de RF, expansiones de cobertura, modernización técnica (refarming) y contingencias operativas. Cuando los equipos de ingeniería, planificación estratégica o auditoría requieren contrastar la red actual frente a un periodo anterior específico o sustentar un requerimiento legal retrospectivo, no es viable reconstruir dicho estado recalculando tablas históricas en caliente. Se requiere capturar una foto mensual congelada, inalterable y disponible para descarga inmediata.

- **Flujo Operativo 1: Generación Desatendida de Fin de Mes (Batch / Scheduler) (✅ Entregado):**  
  1. **Disparador programado:** El último día calendario de cada mes a las 23:59:59 (hora local del sistema, zona horaria Perú - America/Lima), un cron job / Cloud Scheduler invoca de forma automática y desatendida el servicio backend de respaldo (`RN-SIT-179`).
  2. **Extracción consolidada nacional:** El servicio ejecuta la extracción completa sin filtros de la totalidad del inventario nacional para ambos reportes:
     - **Snapshot Reporte de Celdas:** 41 columnas técnicas, delimitadas por pleca (`|`), codificación UTF-8 sin BOM (`RN-SIT-174`).
     - **Snapshot Reporte Geo:** 58 columnas (atributos técnicos + geográficos + torre), delimitadas por pleca (`|`), codificación UTF-8 sin BOM (`RN-SIT-174`).
  3. **Carga en Almacenamiento Cloud:** Los archivos planos generados se depositan directamente en el bucket de almacenamiento de objetos en la nube bajo la estructura jerárquica: `s3://[bucket]/snapshots/cell-inventory/YYYY/MM/` con la nomenclatura estándar `report-cells-DD-MM-YYYY.csv` y `report-cells-geo-DD-MM-YYYY.csv` (`RN-SIT-180`).
  4. **Persistencia de Metadatos:** El sistema registra en la tabla de control de snapshots los atributos de la ejecución: periodo (`YYYY-MM`), tipo de reporte (`CELDAS` / `GEO`), nombre de archivo, ruta en storage, conteo exacto de registros, tamaño en bytes, hash criptográfico SHA-256 (`checksum_hash`), fecha/hora de ejecución y estado (`COMPLETADO`).
  5. **Disponibilidad y Resiliencia:** Si la carga concluye con éxito, los archivos quedan disponibles de inmediato en la vista "Repositorio Reportes". Si ocurre un fallo en el procesamiento o almacenamiento, el sistema activa hasta 3 reintentos con backoff exponencial (`RN-SIT-183`) y, de persistir el error, envía una alerta crítica al canal de observabilidad de soporte.

- **Flujo Operativo 2: Consulta y Descarga desde "Repositorio Reportes" (Interacción de Usuario) (✅ Entregado):**  
  1. **Navegación e ingreso:** El usuario autenticado accede a través del menú lateral izquierdo: Cell Inventory > **Repositorio Reportes** (`RN-SIT-184`).
  2. **Carga inicial:** La pantalla presenta la grilla con el historial de todos los cortes mensuales disponibles, ordenados cronológicamente de forma descendente (del periodo más reciente al más antiguo).
  3. **Filtrado por Rango de Fechas (Opcional):** El usuario puede especificar un rango de fechas en el selector calendario (ej: `2026-10-12 ~ 2026-10-24`) y presionar el botón `FILTRAR`.
  4. **Presentación de Resultados:** La grilla se actualiza mostrando las filas coincidentes con el detalle del periodo, tipo de reporte, tamaño, fecha de ejecución y el botón de acción `DESCARGAR`. Si la búsqueda no arroja registros, se despliega el mensaje informativo `MSG-SIT-INF-015`.
  5. **Acción de Descarga:** El usuario hace clic sobre el botón `DESCARGAR` de la fila correspondiente.
  6. **Generación de Enlace Seguro y Transferencia Desacoplada:** El backend valida los privilegios del usuario, genera una URL prefirmada segura de corta duración (Presigned URL con vigencia de 15 minutos) que apunta directamente al almacenamiento cloud (`RN-SIT-181`), emite la notificación Toast `MSG-SIT-SUC-013` y el navegador inicia la descarga del archivo CSV congelado sin sobrecargar la memoria ni los hilos del servidor transaccional.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y rol asignado.
  2. En el sidebar principal, selecciona "Cell Inventory" y hace clic en la opción o pestaña "Repositorio Reportes".

- **Paso posterior en la operación (✅ Entregado):**  
  - El usuario abre y procesa el archivo CSV histórico descargado en herramientas analíticas locales (Excel, Python, R, QGIS, ArcGIS).
  - El usuario anexa el reporte mensual como evidencia técnica inmutable en auditorías internas, revisiones de cumplimiento de calidad de servicio o requerimientos de fiscalización de OSIPTEL / MTC.

- **Premisa de Estado Operativo y Seguridad (✅ Entregado):**  
  - Los archivos almacenados en la nube están protegidos bajo políticas WORM (*Write Once, Read Many*) y bloqueo de objetos (*Object Lock*), garantizando que ningún usuario o proceso pueda sobreescribir ni eliminar los snapshots históricos (`RN-SIT-180`).
  - La descarga mediante Presigned URLs descarga directamente desde el bucket de almacenamiento en la nube, garantizando cero consumo de memoria RAM (`heap`) del servidor de aplicaciones (`RN-SIT-181`).
  - Se aplica control de acceso granular mediante roles RBAC (`RN-SIT-184`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera y Filtros ("Repositorio Reportes")

| Control / Elemento | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional en Pantalla | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Acceso en Navegación** | Enlace Sidebar / Pestaña | **Sí** | Acceso directo desde el menú lateral izquierdo o mediante pestaña secundaria en Cell Inventory (`/cell-inventory/reports-repository/`). | ✅ [Dato Entregado]. |
| **Selector de Rango de Fechas** | Date Range Picker (Input Dual) | No | Permite seleccionar un intervalo temporal de fechas calendario (ej: `2026-10-12 ~ 2026-10-24`). Formato visual `DD/MM/YYYY`. Valida que la fecha inicial no supere a la final (`MSG-SIT-ERR-127`). | ✅ [Dato Entregado]. ⚠️ Definir si por defecto muestra el año en curso o los últimos 12 meses preseleccionados. |
| **Botón FILTRAR / BUSCAR** | Botón Secundario | No | Consulta en base de datos los snapshots cuyos metadatos coinciden con el rango de fechas ingresado y refresca la grilla de resultados. | ✅ [Dato Entregado]. |
| **Botón LIMPIAR** | Botón Secundario (Outline) | No | Blanquea el selector de fechas y restablece la grilla al historial completo disponible (`RN-SIT-182`). | ✅ [Dato Entregado]. |
| **Contador de Registros** | Microtexto informativo | N/A | Informa la cantidad de respaldos listados (ej: *"Total 24 respaldos disponibles"*). | ✅ [Dato Entregado]. |

---

### 3.2 Grilla de Respaldos Históricos (Catálogo de Snapshots)

| Columna / Elemento | Tipo de Dato / Control | Formato / Visualización | Comportamiento Funcional | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| **Fecha** | Texto | `DD/MM/YYYY hh:mm A` (ej: `30/09/2026 11:12 PM`) | Identifica la fecha de corte del snapshot. | ✅ [Dato Entregado]. |
| **Nombre de Archivo** | Texto monospaciado | `report-cells-DD-MM-YYYY.csv`<br>`report-cells-geo-DD-MM-YYYY.csv` | Nombre unívoco y determinístico del archivo CSV almacenado en el repositorio cloud (`RN-SIT-180`). | ✅ [Dato Entregado]. |
| **Total Registros** | Numérico con separador | Entero formateado (ej: `119,879`) | Conteo exacto de filas exportadas al cierre del periodo evaluado. | ✅ [Dato Entregado]. |
| **Tamaño Archivo** | Numérico formateado | `KB` / `MB` (ej: `48.2 MB`) | Peso real del archivo en almacenamiento de objetos. | ✅ [Dato Entregado]. |
| **Checksum (Hash)** | Texto truncado + Tooltip | `SHA-256` (primeros 8 caracteres con opción de copiar) | Certificado de integridad criptográfica del snapshot para auditoría. | ✅ [Dato Entregado]. ⚠️ El funcional debe validar si se muestra icono de copiado al portapapeles. |
| **Fecha de Ejecución** | Timestamp | `DD/MM/YYYY HH:mm:ss` (ej: `31/10/2026 23:59:59`) | Momento exacto en que finalizó la generación y carga en Cloud. | ✅ [Dato Entregado]. |
| **Estado** | Badge | `COMPLETADO` (Verde) / `FALLIDO` (Rojo) | Indica la disponibilidad del archivo. Si está en `FALLIDO`, el botón de descarga se desactiva. | ✅ [Dato Entregado]. |
| **Acciones / DESCARGAR** | Botón de Acción por Fila | Botón con icono de descarga (`📥 DESCARGAR`) | Al hacer clic, solicita al microservicio una Presigned URL temporal y detona la descarga en el navegador (`RN-SIT-181`). | ✅ [Dato Entregado]. |

---

### 3.3 Estructura de Metadatos del Respaldo (Tabla de Control en BD)

| Campo de Metadato | Tipo de Dato | ¿Nullable? | Descripción Funcional y de Arquitectura | Estado de Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| `id_snapshot` | UUID / Bigserial | No | Identificador unívoco del registro de ejecución de respaldo. | ✅ [Dato Entregado]. |
| `periodo` | Varchar(7) | No | Formato canónico `YYYY-MM` que representa el corte contable/operativo. | ✅ [Dato Entregado]. |
| `tipo_reporte` | Varchar(10) | No | Valor restringido: `CELDAS` o `GEO`. | ✅ [Dato Entregado]. |
| `nombre_archivo` | Varchar(255) | No | Nombre estandarizado del archivo generado. | ✅ [Dato Entregado]. |
| `ruta_storage` | Varchar(500) | No | URI absoluta en el Object Storage (ej: `s3://bucket-inventory/snapshots/...`). | ✅ [Dato Entregado]. |
| `total_registros` | Integer | No | Cantidad de celdas consolidadas en el corte. | ✅ [Dato Entregado]. |
| `tamano_bytes` | Bigint | No | Peso exacto del archivo en bytes. | ✅ [Dato Entregado]. |
| `checksum_hash` | Varchar(64) | No | Hash SHA-256 para verificación de inmutabilidad y no repudio. | ✅ [Dato Entregado]. |
| `fecha_ejecucion` | Timestamp | No | Marca temporal de culminación del proceso batch. | ✅ [Dato Entregado]. |
| `estado` | Varchar(20) | No | Estado operativo del respaldo: `COMPLETADO` o `FALLIDO`. | ✅ [Dato Entregado]. |

---

### 3.4 Estructura Jerárquica en Almacenamiento Cloud (S3)

```text
s3://[bucket-name]/snapshots/cell-inventory/
│
├── 2026/
│   ├── 09/
│   │   ├── report-cells-30-09-2026.csv
│   │   └── report-cells-geo-30-09-2026.csv
│   └── 10/
│       ├── report-cells-31-10-2026.csv
│       └── report-cells-geo-31-10-2026.csv
```

> 🚫 **Fuera de Alcance para esta HU:**  
> - La edición manual, modificación de contenido o eliminación de snapshots desde la interfaz web (bloqueado por diseño y política de inmutabilidad WORM).  
> - La ejecución manual de snapshots bajo demanda desde la pantalla (el proceso es estrictamente batch programado a cierre de mes; las descargas ad-hoc de la red viva se realizan desde la vista de celdas en `HU-SIT-035`).  
> - La visualización interactiva de los 119,000 registros históricos dentro de la grilla de la web (la pantalla es un catálogo de metadatos y punto de descarga de archivos planos).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeo hacia las reglas oficiales registradas en el catálogo `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-179`** | **Ejecución Automática Programada a Cierre de Mes (Snapshot Batch)** | El proceso se ejecuta desatendido el último día del mes a las 23:59:59 (hora Perú). Genera snapshots de Celdas (41 col) y Geo (58 col) a nivel nacional y registra metadatos en BD. *(Homologa RN-SNAP-001).* | ✅ [Dato Entregado]. ⚠️ Confirmar si ante años bisiestos la fecha de febrero se autocalcula dinámicamente (28 o 29). |
| **`RN-SIT-180`** | **Inmutabilidad, Versionado y Protección WORM en Almacenamiento Cloud** | Los archivos se alojan en la ruta jerárquica `snapshots/cell-inventory/YYYY/MM/` con Object Lock y Checksum SHA-256. Prohibida modificación o eliminación. *(Homologa RN-SNAP-002).* | ✅ [Dato Entregado]. |
| **`RN-SIT-181`** | **Descarga Desacoplada y Segura mediante URLs Prefirmadas (Presigned URLs)** | Al presionar DESCARGAR se genera una URL prefirmada de 15 minutos. La descarga ocurre directo desde Cloud Storage sin saturar el heap del servidor. Emite Toast `MSG-SIT-SUC-013`. *(Homologa RN-SNAP-003).* | ✅ [Dato Entregado]. ⚠️ Validar si la duración del enlace (15 min) es suficiente para conexiones con ancho de banda limitado. |
| **`RN-SIT-182`** | **Política de Retención Histórica y Ciclo de Vida de Snapshots** | Disponibilidad activa en la grilla durante mínimo 36 meses (3 años). Transición a storage de acceso infrecuente a los 12 meses y archivo a los 36 meses. *(Homologa RN-SNAP-004).* | ✅ [Dato Entregado]. |
| **`RN-SIT-183`** | **Tolerancia a Fallos, Reintentos Exponenciales y Alertas de Observabilidad** | Ante caídas, reintenta hasta 3 veces con backoff exponencial (5, 15, 30 min). Si fracasa, marca estado `FALLIDO` y emite alerta crítica a soporte. *(Homologa RN-SNAP-005).* | ✅ [Dato Entregado]. |
| **`RN-SIT-184`** | **Control de Acceso y Autorización RBAC a la Bandeja de Repositorio de Reportes** | Acceso restringido a roles autorizados con claim específico. Intento no autorizado responde `HTTP 403 Forbidden` y mensaje `MSG-SIT-ERR-126`. | ✅ [Dato Entregado]. |
| **`RN-SIT-174`** | **Delimitador, Codificación y Formato de Salida para Reportes CSV** | Los snapshots heredan el formato estándar: UTF-8 sin BOM, pleca vertical (`\|`) como separador y quoting con comillas dobles. | ✅ [Dato Entregado]. |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | Segregación por empresa para la visualización del inventario histórico. | ✅ [Dato Entregado]. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeo hacia los códigos oficiales registrados en el catálogo `01_glosario/dominios/sites_inventory.md`)*

- **Mensaje de Éxito / Feedback de Descarga:**
  - `MSG-SIT-SUC-013`: *"Iniciando descarga del respaldo correspondiente al periodo {periodo}..."*  
    *(Notificación Toast inmediata al solicitar la descarga de un respaldo en Repositorio Reportes. Homologa `MSG-SUC-020`).*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-124`: *"El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente."*  
    *(Notificación de error cuando la URL prefirmada ha superado su tiempo de vida de 15 minutos. Homologa `MSG-ERR-020`).*
  - `MSG-SIT-ERR-125`: *"El reporte solicitado se encuentra en proceso de sincronización o no está disponible."*  
    *(Notificación cuando el snapshot no fue generado, se encuentra en ejecución o presenta estado FALLIDO en la tabla de control. Homologa `MSG-ERR-021`).*
  - `MSG-SIT-ERR-126`: *"No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos."*  
    *(Control de acceso y autorización RBAC denegado para consultar o descargar desde Repositorio Reportes).*
  - `MSG-SIT-ERR-127`: *"El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final."*  
    *(Validación de consistencia cronológica en el selector de filtro por fechas).*

- **Mensajes Informativos:**
  - `MSG-SIT-INF-015`: *"No se encontraron respaldos históricos que coincidan con los criterios de búsqueda seleccionados."*  
    *(Visualización en el cuerpo de la grilla cuando la búsqueda por rango de fechas no arroja cortes mensuales).*
  - `MSG-SIT-INF-016`: *"Generando enlace seguro de descarga..."*  
    *(Feedback visual / spinner en botón de fila mientras se negocia la Presigned URL en backend).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pantalla "Repositorio Reportes"
* **Archivo local:** [`assets/vista_listado_repositorio_reportes.png`](assets/vista_listado_repositorio_reportes.png)
* **Tipo de Referencia:** `[UI]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Bandeja dentro del módulo Cell Inventory que expone:  
  1. Breadcrumb: *Sites Inventory > Cell Inventory > Repositorio Reportes*.  
  2. Cabecera con selector de rango de fechas y boton `FILTRAR`.  
  3. Grilla de datos limpia con columnas: Fecha y nombre del archivo que contiene botón interactivo `DESCARGAR`.  
  4. Paginador inferior con selector de registros por página (10, 25, 50).

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual:** `/cell-inventory/repository-reports/`  
- **Dependencias Funcionales Directas:**  
  - `HU-SIT-035`: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos (define la estructura formal de las 41 columnas de Celdas y 58 columnas Geo).  
  - `HU-SIT-001` / `HU-SIT-013`: Consulta y catálogo maestro de sitios y celdas.  
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal en backlog por el PO)*. 
- **Figma / UX:** En proceso de homologación con el Design System Corporativo (Angular 17+ / PrimeNG).
