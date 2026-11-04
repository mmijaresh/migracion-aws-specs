---
id: HU-SIT-035
title: "Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos"
epic: "Gestión y Consulta Individual de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-086
  - RN-SIT-088
  - RN-SIT-174
  - RN-SIT-175
  - RN-SIT-176
  - RN-SIT-177
  - RN-SIT-178
status: Validado_Funcional
priority: High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2 - Read-Replica)
  event_broker: Apache Kafka MSK
---

# HU-SIT-035 -- Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, planificador de red o ingeniero de radiofrecuencia (RF) autenticado en Sites Inventory que posea un rol o perfil con el permiso oficial `Visualizar celdas` (claim `sites:cells:read`).
* **Quiero:** Descargar de forma directa e independiente dos reportes masivos en formato CSV delimitados por pleca (`|`) —el "Reporte de Celdas" (41 columnas) y el "Reporte Geo" (58 columnas)— mediante botones de acción rápida ubicados en la barra superior de Cell Inventory, aplicando los filtros de búsqueda activos en la grilla (fijos o avanzados `⋮ MÁS`) o exportando la totalidad del inventario nacional (>119,000 celdas) si no existen criterios aplicados, con retroalimentación visual inmediata mediante un Toast flotante que indique *"Se está descargando"*.
* **Para:** Extraer de forma ágil datos técnicos, operativos y de emplazamiento geográfico de las celdas móviles para análisis offline, cálculos de balance de enlace en herramientas GIS, dimensionamiento de capacidad y soporte a auditorías técnicas, asegurando una transferencia fluida por streaming HTTP sin saturar la memoria RAM del servidor ni congelar el navegador web del usuario.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-005` [Seguridad y Segregación por Empresa - Bloqueante]:**
  - Los usuarios internos corporativos autorizados de Telefónica e Integratel acceden a la totalidad del inventario nacional de celdas.
  - Los contratistas, proveedores y empresas colaboradoras externas (`TORRERO`, `CONTRATISTA`) **carecen del permiso de exportación masiva** en la matriz de seguridad (`permisos_perfiles.md`), quedando restringida la descarga para prevenir filtraciones de información estratégica.
* **`RN-SIT-086` [Dinamismo y Persistencia de Filtros Avanzados (`⋮ MÁS`)]:**
  - En la carga inicial de cabecera solo se presentan visibles los filtros fijos: `Celda` y `Código Único` (con botón 'X' para borrado rápido).
  - Al pulsar el botón `[⋮ MÁS]`, se despliega un popover con 8 casillas de verificación: `Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)` y `Ordenar por`.
  - Las casillas marcadas acoplan sus respectivos campos a la barra de búsqueda y persisten sus valores durante la sesión hasta desmarcarlas o pulsar "LIMPIAR".
* **`RN-SIT-088` [Exportación Dual en Formato CSV (Celdas y Geo)]:**
  - Se habilitan dos botones de acción primarios independientes: `"REPORTE DE CELDAS"` y `"REPORTE GEO"`.
  - La extracción responde dinámicamente a los filtros activos en la grilla. Si no hay filtros, procesa el universo nacional total. Si no existen coincidencias, emite `MSG-SIT-INF-009`.
* **`RN-SIT-174` [Estándar de Formato, Delimitador y Codificación CSV]:**
  - Archivo plano `.csv` codificado en `UTF-8` sin BOM.
  - Separador de columnas obligatorio: pleca vertical (`|`). Prohibido comas o puntos y comas.
  - Campos de texto con espacios o caracteres especiales entre comillas dobles (`"..."`), escapando comillas internas (`""`).
  - Formato interno de campos tipo fecha obligatorio en estándar peruano `DD/MM/YYYY` (ej: `08/10/2026`) para consumo directo de usuarios.
  - Entrega directa por streaming HTTP sin compresión gzip adicional.
* **`RN-SIT-175` [Sensibilidad a Filtros Dinámicos y Alcance de Datos]:**
  - Si existen filtros activos tras pulsar "FILTRAR", el archivo CSV descargará exactamente las celdas coincidentes con dicho filtro (ej: 12 filas).
  - Si no existen filtros aplicados o se presiona "LIMPIAR", el reporte descarga la totalidad del inventario nacional (>119,000 registros).
  - Si la búsqueda arroja 0 registros, no se genera archivo y se notifica con `MSG-SIT-INF-009`: *"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."*.
* **`RN-SIT-176` [Generación y Descarga Continua en Streaming HTTP (Chunked Transfer)]:**
  - La transmisión se realiza mediante streaming continuo directo desde base de datos (`Chunked Transfer Encoding`) sin cargar el dataset completo en la memoria heap del servidor de aplicaciones.
  - Elimina caídas por `OutOfMemoryError` (OOM) en backend y timeouts de cliente (HTTP 504).
  - Si se produce una falla o desconexión en el canal de streaming, notifica con `MSG-SIT-ERR-122`: *"No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos."*.
* **`RN-SIT-177` [Segregación, Independencia y Nomenclatura Temporal]:**
  - Los botones operan de forma independiente y asíncrona sin bloquear la navegación de la grilla.
  - Al accionar un botón, se despliega de inmediato el Toast flotante `MSG-SIT-INF-014`: *"Se está descargando"* y se deshabilita el botón por 3 segundos para evitar clics redundantes.
  - Nombres determinísticos de archivo basados en la fecha del sistema (`DD-MM-YYYY`):
    * Reporte de Celdas: `reporte-celdas-DD-MM-YYYY.csv`.
    * Reporte Geo: `reporte-geo-DD-MM-YYYY.csv`.
* **`RN-SIT-178` [Control de Acceso y Autorización RBAC en Backend - Bloqueante]:**
  - Requiere que el usuario cuente en su token JWT con el permiso/acceso `Visualizar celdas` (`sites:cells:read`).
  - Si un usuario no autorizado intenta descargar o consumir el endpoint, se deniega la petición con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-123`: *"No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory."*.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2/JWT `sites:cells:read` (Permission ID: `Visualizar celdas`). Validación estricta contra usuarios de empresas colaboradoras externas (`EECC`).
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/celdas/reportes/celdas` (200 OK con Chunked Transfer Streaming, 400 Bad Request, 403 Forbidden).
    - Query Params: `celda`, `codigoUnico`, `nombreEstacion`, `nombreNodo`, `vendorEquipo`, `tecnologia`, `bandaFrecuencia`, `propietarioServicio`, `subtipoEbc`, `ordenarPor`.
    - Cabeceras de Respuesta: `Content-Type: text/csv; charset=UTF-8`, `Content-Disposition: attachment; filename="reporte-celdas-DD-MM-YYYY.csv"`, `Transfer-Encoding: chunked`.
  * `GET /api/v1/celdas/reportes/geo` (200 OK con Chunked Transfer Streaming, 400 Bad Request, 403 Forbidden).
    - Query Params: Idénticos al Reporte de Celdas.
    - Cabeceras de Respuesta: `Content-Type: text/csv; charset=UTF-8`, `Content-Disposition: attachment; filename="reporte-geo-DD-MM-YYYY.csv"`, `Transfer-Encoding: chunked`.
* **Manejo de Memoria y Streaming:** Implementación vía Spring MVC `StreamingResponseBody` o `ResponseBodyEmitter` consumiendo un cursor relacional JDBC / JPA (`java.util.stream.Stream<T>`) con fetch size configurado a 1,000 registros sobre la réplica de lectura de Aurora PostgreSQL.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-035 @smoke @happy_path
Scenario: Descarga exitosa del Reporte de Celdas total nacional sin filtros aplicados
  Given el usuario autenticado cuenta con el permiso "Visualizar celdas"
  And la grilla de Cell Inventory no tiene filtros activos mostrando 119879 registros totales
  When hace clic sobre el botón "REPORTE DE CELDAS"
  Then el sistema despliega inmediatamente el Toast informativo "Se está descargando" (MSG-SIT-INF-014)
  And el botón se deshabilita temporalmente durante 3 segundos
  And el navegador inicia la descarga por streaming del archivo "reporte-celdas-DD-MM-YYYY.csv"
  And la primera fila contiene exactamente los 41 encabezados oficiales separados por pleca "|"
  And las fechas internas de los registros cumplen el formato "DD/MM/YYYY"

@HU-SIT-035 @filters @stream
Scenario: Descarga del Reporte Geo acotado por filtros dinámicos activos
  Given el usuario aplica el filtro Código Único "PI00399" y pulsa "FILTRAR"
  And la grilla de celdas se actualiza mostrando 12 celdas coincidentes
  When el usuario hace clic sobre el botón "REPORTE GEO"
  Then el sistema emite el Toast "Se está descargando" (MSG-SIT-INF-014)
  And descarga el archivo "reporte-geo-DD-MM-YYYY.csv" con exactamente 12 filas de datos más la cabecera de 58 columnas
  And todos los registros corresponden al Código Único "PI00399"

@HU-SIT-035 @negative @empty
Scenario: Intento de descarga con filtros que arrojan cero registros coincidentes
  Given el usuario aplica un filtro de celda inexistente "C999999999" y pulsa "FILTRAR"
  And el contador de la grilla refleja "Total 0"
  When hace clic sobre el botón "REPORTE DE CELDAS" o "REPORTE GEO"
  Then el sistema no inicia ninguna descarga de archivo
  And despliega el mensaje informativo "No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-009)

@HU-SIT-035 @security @rbac
Scenario: Bloqueo de descarga para usuario sin permiso o contratista externo EECC
  Given un usuario de empresa colaboradora (EECC) o sin permiso "Visualizar celdas"
  When intenta invocar directamente el endpoint "GET /api/v1/celdas/reportes/celdas"
  Then el sistema deniega el acceso con código de estado HTTP 403 Forbidden
  And presenta el mensaje de error "No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory." (MSG-SIT-ERR-123)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_listado_celdas_botones_descarga_reportes.png` (Cabecera superior de Cell Inventory con botones primarios "REPORTE DE CELDAS" y "REPORTE GEO" y contador masivo >119,000).
* **Referencia Visual 02:** `assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png` (Grilla filtrada por Código Único con contador dinámico "Total 12" lista para exportación acotada).
* **Referencia Visual 03:** `assets/vista_listado_celdas_boton_mas_filtros_avanzados.png` (Menú popover vertical con las 8 casillas de filtros avanzados acoplables en cabecera).
