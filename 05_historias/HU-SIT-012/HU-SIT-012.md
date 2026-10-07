---
id: HU-SIT-012
title: "Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)"
epic: "Gestión y Consulta Individual de Códigos Únicos"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-REP-003
  - RN-REP-004
  - RN-SIT-005
  - RN-SIT-078
  - RN-SIT-079
  - RN-SIT-080
  - RN-SIT-081
  - RN-SIT-082
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-012 -- Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Visualizador Repositorio Reportes CU, Operaciones, Planning, Administrador, Contratista EECC) con capacidades oficiales según matriz RBAC. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Visualizador Repositorio Reportes CU`, `Operaciones`, `Planning`, `Administrador` o `Contratista (EECC)` que cuente con la capacidad oficial `Visualizar Codigo Unico` o `Visualizar Repositorio Reportes` (`RN-SIT-078`, con segregación de alcance según `RN-SIT-005`).
* **Quiero:** Descargar en un solo clic el inventario completo o filtrado de códigos únicos en formato de libro Excel (`.xlsx`) estructurado en dos hojas relacionales sincronizadas ("Resumen" y "Propietarios"), o en formato plano CSV comprimido en un contenedor ZIP (`.zip`) con dos archivos homólogos.
* **Para:** Realizar análisis posterior offline, conciliar inventario físico y contractual, elaborar reportes ejecutivos o regulatorios, e interoperar con herramientas externas de manera ágil sin saturar la red ni experimentar caídas de memoria en el servidor o navegador.

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Seguridad]: Toda invocación al servicio de exportación exige token JWT válido y rol con permisos en Sites Inventory. Auditoría inmutable de transacciones.
* `RN-REP-003` [Seguridad / Visibilidad]: Contratistas y empresas externas colaboradoras (EECC) solo pueden exportar sitios vinculados a su asignación o propiedad.
* `RN-REP-004` [Arquitectura / Rendimiento]: La extracción masiva debe consumir modelos de lectura o vistas optimizadas, prohibiendo queries con bloqueos a tablas transaccionales.
* `RN-SIT-005` [Seguridad]: Segregación de inventario visible y exportable según la empresa de pertenencia institucional del usuario autenticado.
* `RN-SIT-078` [Seguridad / RBAC]: Requiere el permiso específico `Visualizar Codigo Unico` o `Exportar Codigo Unico`. Si el usuario carece de él, los botones de exportación se ocultan o rechazan la petición con HTTP 403 (`MSG-SIT-ERR-009`).
* `RN-SIT-079` [Integridad Relacional]: Tanto en Excel como en los CSVs comprimidos, se mantiene consistencia biunívoca 1:1 fila por fila entre el bloque "Resumen" (45 columnas) y el bloque "Propietarios" (48 columnas), vinculados por el campo clave `Codigo Unico` con ordenamiento determinístico idéntico.
* `RN-SIT-080` [Comportamiento Funcional]: Si no hay filtros aplicados, exporta la totalidad del inventario (~17,920 registros autorizados). Si hay filtros aplicados, exporta única y exclusivamente el subconjunto coincidente. Si el set es vacío, notifica con `MSG-SIT-INF-001`.
* `RN-SIT-081` [Empaquetamiento ZIP]: La opción "Descargar CSV" empaqueta obligatoriamente en un contenedor `.zip` exactamente dos archivos CSV: `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`. Al situar el cursor, expone tooltip `MSG-SIT-INF-008`.
* `RN-SIT-082` [Streaming y Resiliencia]: Extracción mediante streaming con cursores JDBC y buffer temporal para procesar grandes volúmenes sin `OutOfMemoryError`. Feedback inmediato en UI con Toast `MSG-SIT-INF-002`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere scope JWT `sites:uniquecodes:read` o `sites:uniquecodes:export`.
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/sitios/exportar/excel` -> Generación y streaming binario de libro de cálculo `.xlsx` con hojas "Resumen" y "Propietarios" mediante Apache POI `SXSSFWorkbook` (Streaming XLSX con buffer en disco). (200 OK: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
  * `GET /api/v1/sitios/exportar/csv` -> Generación y streaming binario de archivo comprimido `.zip` con 2 archivos CSV mediante `ZipOutputStream` y `CSVPrinter` (Apache Commons CSV). (200 OK: `application/zip`).
* **Vistas de Lectura y Persistencia (Aurora PostgreSQL DDL):**
  * `v_reporte_codigos_unicos_resumen`: Vista de 45 columnas que desnormaliza atributos técnicos, estructurales, operacionales y geográficos del sitio.
  * `v_reporte_codigos_unicos_propietarios`: Vista de 48 columnas que consolida información de contratos de torre, predios, subarriendos, servidumbres y suministros eléctricos.
  * Ambas vistas consumen índices btree sobre `codigo_unico`, `tipo_estacion_id`, `estado_global_id`, `operatividad_global_id` y `fecha_trafico`.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.uniquecodes.eventos.v1`.
  * Evento: `com.telecom.sites.ReporteCodigosUnicosGeneradoEvent` (registra métricas de exportación masiva, total de filas, formato, filtros aplicados y usuario ejecutor).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-012 @smoke @happy_path @excel
Scenario: Exportación exitosa de inventario completo en formato Excel (.xlsx) con dos hojas relacionales
  Given el usuario "calvarado" con rol "GESTOR_OPERACIONES_SITES" y permiso "Exportar Codigo Unico" tiene sesión activa
  And se encuentra en la grilla principal del módulo de Códigos Únicos "/uniquecodes"
  And la grilla visualiza 17,920 sitios registrados sin filtros aplicados
  When el usuario hace clic en el botón primario "EXCEL"
  Then el frontend emite de inmediato la notificación Toast informativa "MSG-SIT-INF-002"
  And el backend procesa la consulta mediante streaming sin sobrecargar la memoria heap
  And el navegador inicia la descarga del archivo "reporte-codigos-unicos-{timestamp}.xlsx"
  And el archivo descargado contiene exactamente dos hojas: "Resumen" (45 columnas) y "Propietarios" (48 columnas)
  And ambas hojas contienen exactamente 17,920 registros ordenados idénticamente por "Codigo Unico"

@HU-SIT-012 @smoke @happy_path @csv_zip
Scenario: Exportación exitosa de inventario filtrado en formato CSV comprimido (.zip)
  Given el usuario "calvarado" ha filtrado la grilla por Tipo de Estación "EBC" y Estado "Activo"
  And la grilla muestra un subconjunto delimitado de 3,492 registros coincidentes
  When el usuario pulsa el botón de opciones adicionales ("•••")
  Then el sistema despliega el menú contextual con la opción "Descargar CSV"
  When el usuario sitúa el cursor sobre "Descargar CSV"
  Then se visualiza el tooltip informativo oficial "MSG-SIT-INF-008"
  When el usuario hace clic en la opción "Descargar CSV"
  Then el frontend emite la notificación Toast "MSG-SIT-INF-002"
  And el navegador descarga el archivo comprimido "reporte-codigos-unicos-csv-{timestamp}.zip"
  And al descomprimir el archivo se obtienen exactamente dos archivos: "reporte-codigos-unicos-resumen.csv" y "reporte-codigos-unicos-propietarios.csv"
  And ambos archivos contienen exactamente 3,492 registros correspondientes a los filtros aplicados

@HU-SIT-012 @validation @empty_results
Scenario: Intento de exportación con filtros que arrojan cero registros
  Given el usuario aplica un filtro de búsqueda con fecha futura que no contiene sitios
  And la grilla indica 0 registros encontrados
  When el usuario hace clic en el botón "EXCEL" o en "Descargar CSV"
  Then el sistema no genera ningún archivo de descarga
  And emite la notificación informativa "No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-001)

@HU-SIT-012 @security @rbac_denied
Scenario: Intento de exportación sin permisos operativos
  Given un usuario autenticado carece del permiso "Visualizar Codigo Unico" y de "Exportar Codigo Unico"
  When accede a la ruta "/uniquecodes"
  Then los botones "EXCEL" y "•••" no se renderizan en la interfaz
  And si intenta invocar directamente el endpoint de exportación
  Then el backend rechaza la petición con código HTTP 403 Forbidden y mensaje "MSG-SIT-ERR-009"
```

## 5. Referencias Visuales y Trazabilidad
* **Referencia Visual 01:** Grilla principal con botón primario `EXCEL` y botón de opciones adicionales (`•••`) exhibiendo el catálogo completo de 17,920 sitios ([`assets/descarga_reportes_codigos_unicos_1.png`](assets/descarga_reportes_codigos_unicos_1.png)).
* **Referencia Visual 02:** Despliegue de menú contextual con la opción "Descargar CSV" y activación del tooltip oficial `MSG-SIT-INF-008` ([`assets/descarga_reportes_codigos_unicos_2.png`](assets/descarga_reportes_codigos_unicos_2.png)).
* **Referencia Visual 03:** Grilla con filtros activos delimitando el universo a 3,492 registros coincidentes para exportación ([`assets/descarga_reportes_codigos_unicos_3.png`](assets/descarga_reportes_codigos_unicos_3.png)).
* **Archivos de Respaldo:** Libro Excel de referencia ([`assets/reporte-codigos-unicos-ejemplo.xlsx`](assets/reporte-codigos-unicos-ejemplo.xlsx)) y CSVs homólogos de prueba ([`assets/reporte-codigos-unicos-csv/`](assets/reporte-codigos-unicos-csv/)).
