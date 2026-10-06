---
id: HU-SIT-001
title: Consulta y Listado de Códigos Únicos en Inventario de Sitios
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
  - empresas
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-007
  - RN-SIT-008
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-SIT-001 -- Consulta y Listado de Códigos Únicos en Inventario de Sitios

> **Control de Cambios (Ajuste Post-Observación):** Se homologa la declaración de rol de usuario en Sección 1 conforme a los roles operativos del sistema (`Operaciones`, `Administrador`, `Implementador`, `Contratista (EECC)`) y la capacidad habilitante `"Visualizar Codigo Unico"` según `RN-SIT-005`. Resto de secciones preservadas íntegramente.

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario autenticado con rol `Operaciones`, `Administrador`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"` (con segregación de visibilidad por titularidad según `RN-SIT-005`)
* **Quiero:** Consultar, filtrar dinámicamente y listar los sitios del inventario de infraestructura mediante criterios operativos y administrativos, visualizando sus estados de operatividad y exportando los resultados
* **Para:** Conocer la situación física y técnica de los sitios, verificar su operatividad y disponer de la información requerida para la planificación de obras e intervenciones con datos segregados por empresa

## 2. Reglas de Negocio (RN)
* `RN-SIT-002` [Validación]: Situación de un código único. Todo registro cuenta con `Estado Global` (`Activo` o `Inactivo`) y `Operatividad Global` (`Operativo` o `Inoperativo`). Son estados independientes que pueden coexistir válidamente (`Activo/Operativo`, `Activo/Inoperativo` por mantenimiento o suspensión, `Inactivo/Inoperativo` por desmantelamiento).
* `RN-SIT-005` [Bloqueante / Seguridad]: Segregación y confidencialidad del inventario por empresa. Los usuarios gestores de Integratel con perfil global acceden al universo completo de sitios, mientras que usuarios de empresas colaboradoras, contratistas o proveedores externos únicamente visualizan aquellos sitios donde su empresa figure como propietaria de infraestructura.
* `RN-SIT-006` [Validación]: Identificación unívoca de Código Único y Nombre de Estación. Cada registro devuelto en la grilla corresponde a una estación irrepetible bajo la nomenclatura corporativa nacional.
* `RN-SIT-007` [Validación]: Independencia entre Estado Administrativo y Operatividad. El filtrado y visualización reconoce que un sitio puede estar activo administrativamente y permanecer inoperativo técnicamente por trabajos de campo o suspensión temporal.
* `RN-SIT-008` [Validación]: Hitos operativos de puesta en servicio y tráfico. El inventario reconoce válidamente estaciones que aún no cuentan con fecha de tráfico o fecha de puesta en servicio (P.E.S.). Los filtros admiten la búsqueda explícita de registros con fechas no registradas mediante las banderas de nulos correspondientes.
* `RN-GLO-002` [Seguridad]: Prerrequisito de autenticación JWT y rol activo para el consumo de servicios de consulta y exportación.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol `ROLE_SITE_INVENTORY_VIEWER`, `ROLE_SITE_INVENTORY_ADMIN` o `ROLE_CONTRATISTA` / Scopes OAuth2/JWT `sites_inventory:sites:read` y `sites_inventory:sites:export`. Extracción del `companyId` del token JWT para aplicación de la cláusula de seguridad `RN-SIT-005`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/sitios` (Query params: `codigoUnico`, `nombreEstacion`, `tipoEstacion`, `fechaTrafico`, `fechaTraficoNulos`, `renta`, `estadoGlobal`, `operatividadGlobal`, `disolucionContractual`, `propietarioServicio`, `fechaPes`, `fechaPesNulos`, `page`, `size`, `sort`) -> `200 OK` (Paginado Spring Data), `400 Bad Request` (`MSG-ERR-012`), `500 Internal Server Error` (`MSG-SIT-ERR-002`).
  * `GET /api/v1/sitios/exportar/excel` (Mismos criterios de filtrado) -> `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`), `400 Bad Request`, `500 Internal Server Error`.
  * `GET /api/v1/sitios/exportar/csv` (Mismos criterios de filtrado) -> `200 OK` (`text/csv; charset=UTF-8`), `400 Bad Request`, `500 Internal Server Error`.
* **Modelo Relacional (DDL SQL):**
  * Tablas consultadas: `sitios` (`id`, `codigo_unico`, `tipo_estacion`, `nombre_estacion`, `estado_global`, `operatividad_global`, `estado_req_alta`, `renta_tipo`, `fecha_trafico`, `fecha_pes`, `disolucion_contractual`, `propietario_empresa_id`, `fecha_creacion`), `empresas` (`id`, `ruc`, `razon_social`, `es_propietario`).
  * Índices relacionales: Índice único `idx_sitios_codigo_unico` en `codigo_unico`, índice btree `idx_sitios_nombre` en `LOWER(nombre_estacion)`, índice compuesto `idx_sitios_filtros_compuestos` en `(estado_global, operatividad_global, propietario_empresa_id)`.
* **Eventos Asíncronos / Observabilidad:**
  * Operación síncrona de consulta sin emisión de eventos transaccionales de mutación.
  * Registro de métricas Micrometer para tiempos de búsqueda (`sites.query.latency`) y exportaciones (`sites.export.count`). Trazabilidad distribuida mediante `X-Correlation-Id`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-SIT-001 @smoke @happy_path
Scenario: Consulta y listado general de sitios con vista de filtros inicial
  Given el usuario con rol "ROLE_SITE_INVENTORY_VIEWER" y perfil corporativo está autenticado
  When accede al módulo "Códigos Únicos" y envía la solicitud de consulta con paginación por defecto de 10 registros
  Then el sistema retorna el código de respuesta HTTP 200 OK
  And devuelve el listado ordenado de sitios con los campos "Código Único", "Tipo de estación", "Nombre de Estación", "Estado global", "Operatividad global" y "Estado Req. Alta"
  And la respuesta incluye los metadatos de paginación con total de registros y número total de páginas

@HU-SIT-001 @smoke @happy_path
Scenario: Búsqueda combinada con bandera de fecha de tráfico no registrada
  Given el usuario se encuentra en la pantalla de Códigos Únicos con los filtros expandidos
  When selecciona el tipo de estación "HBTS" y marca la casilla "Fecha Tráfico (Nulos)"
  And presiona la acción de filtrar
  Then el sistema ejecuta la consulta aplicando la condición de fecha de tráfico no registrada
  And retorna únicamente estaciones del tipo "HBTS" cuya fecha de tráfico sea nula
  And deshabilita el selector de fecha específica en el formulario

@HU-SIT-001 @security @happy_path
Scenario: Segregación de inventario por empresa para contratista externo
  Given un usuario perteneciente a la empresa contratista "EECC_NORTE" con rol "ROLE_CONTRATISTA" está autenticado
  When realiza una consulta de sitios sin ingresar filtros adicionales
  Then el backend intercepta el identificador de empresa del token de seguridad
  And restringe el resultado exclusivamente a las estaciones donde el propietario de infraestructura coincide con su empresa
  And no visualiza estaciones pertenecientes a otras contratistas u operadores no autorizados

@HU-SIT-001 @validation @negative
Scenario: Búsqueda sin coincidencias en el inventario
  Given el usuario ingresa en el filtro de búsqueda el código único "XX99999" inexistente
  When presiona la acción de filtrar
  Then el backend retorna HTTP 200 OK con una lista de elementos vacía
  And la interfaz despliega el mensaje informativo "MSG-SIT-INF-001"
  And la tabla muestra el indicador de cero registros encontrados

@HU-SIT-001 @export @happy_path
Scenario: Exportación exitosa de resultados a formato Excel
  Given el usuario tiene resultados visibles en la grilla tras aplicar un filtro operativo
  When hace clic en la acción de exportar a Excel
  Then el sistema notifica con el mensaje informativo "MSG-SIT-INF-002"
  And genera y descarga el archivo con formato ".xlsx" conteniendo la totalidad de los registros que cumplen el criterio

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend en consulta paginada $< 300\text{ ms}$ en $p95$ para grillas de 10 registros sobre un universo de hasta 50,000 registros indexados. Generación y descarga de exportaciones $< 3\text{ s}$ para datasets de hasta 10,000 filas.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Reglas `RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-007` y `RN-SIT-008` validadas en glosario; catálogo de mensajes `MSG-SIT` confirmado; contratos OpenAPI y esquema DDL definidos; capturas visuales de referencia inspeccionadas.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas en verde; verificación de seguridad por claims de JWT confirmada; análisis estático SonarQube sin fallos bloqueantes; PR aprobado y desplegado en ambiente de Staging.
