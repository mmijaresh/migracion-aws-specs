---
id: HU-SIT-037
title: "Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas"
epic: "Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-186
  - RN-SIT-187
  - RN-SIT-188
  - RN-SIT-189
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-037 -- Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, ingeniero de radiofrecuencia (RF), planificador de red o auditor técnico autenticado en Sites Inventory que posea en su perfil el permiso oficial **`Visualizar Modelo Antenas`** (claim `sites:antenna-models:read`).
* **Quiero:**  
  1. Consultar, filtrar y explorar el catálogo maestro de modelos de antenas homologados mediante criterios dinámicos (Nombre del modelo, Proveedor de Antena y Tipo de Antena).  
  2. Visualizar en una ventana modal dedicada denominada "Tabla de frecuencias" el desglose técnico de rangos de frecuencia (cotas inferior y superior en MHz), anchos de haz vertical y horizontal (en grados) y ganancias directivas (mínima y máxima en dBi) asociadas a cada modelo.
* **Para:** Verificar las especificaciones de radiofrecuencia homologadas para las antenas desplegadas o proyectadas en la infraestructura móvil nacional, asegurando la consistencia de los parámetros técnicos empleados en el cálculo de ganancias, diagramas de radiación y reportes de cobertura ante el MTC, con una interfaz ágil, reactiva y desacoplada de bloqueos operativos.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-185` [Control de Acceso y Autorización RBAC al Catálogo de Modelos de Antenas]:**
  - El acceso a la vista de modelos de antenas y al modal de frecuencias técnicas está reservado a usuarios cuyo token JWT contenga el claim de permiso oficial `Visualizar Modelo Antenas` (`sites:antenna-models:read`).
  - La autorización se rige estrictamente por la presencia del permiso en la matriz RBAC, aplicando tanto a usuarios internos (Telefónica / Integratel) como a colaboradores externos de empresas contratistas (`EECC` o torreras) habilitados.
  - Los intentos de acceso sin este permiso se deniegan con código `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-128`.
* **`RN-SIT-186` [Criterio de Búsqueda y Filtrado Dinámico de Modelos de Antenas]:**
  - Los filtros de búsqueda disponibles en cabecera son opcionales:
    * `Nombre`: Búsqueda textual parcial o exacta (case-insensitive, trim).
    * `Proveedor Antena`: Catálogo de fabricantes homologados (25 proveedores).
    * `Tipo Antena`: Catálogo de tipologías estructurales (6 tipos).
  - La consulta combina los filtros activos mediante operador lógico `AND`.
  - La acción de filtrado **requiere obligatoriamente hacer clic sobre el botón "FILTRAR"**; la pulsación de la tecla `Enter` en el input de texto no acciona la búsqueda automáticamente.
  - Si no se suministran filtros, el sistema despliega el catálogo nacional completo (133 registros en carga inicial), distribuido en páginas de 10 registros y ordenado por fecha de creación descendente (`created_at DESC`).
  - Los encabezados de columna de la grilla (`Nombre`, `Proveedor`, `Tipo`, `Fecha Creación`) son estáticos y **no disponen de ordenamiento interactivo (sort)** al hacer clic sobre ellos.
  - Si la búsqueda no arroja resultados coincidentes, se despliega el mensaje informativo `MSG-SIT-INF-017`.
* **`RN-SIT-187` [Limpieza y Reseteo Selectivo de Filtros de Antenas]:**
  - Cada selector desplegable (`Proveedor Antena` y `Tipo Antena`) cuenta con un icono de borrado rápido (`X`) que permite anular la selección individualmente sin resetear los demás campos.
  - El input de texto "Nombre" permite borrado manual.
  - La limpieza de campos restablece el criterio pero no dispara la consulta de inmediato; el refresco de grilla se ejecuta al presionar "FILTRAR".
* **`RN-SIT-188` [Integridad Relacional y Consulta de Frecuencias Asociadas por Modelo]:**
  - La relación técnica entre un modelo de antena y sus rangos de frecuencia es de 1 a N (`tbl_modelo_antena_frecuencias`).
  - La acción "Ver Frecuencias" desde el menú contextual (`⋮`) consulta asíncronamente las frecuencias del modelo y despliega una ventana modal con fondo bloqueante (backdrop).
  - El modal presenta un título estándar estático: `"Tabla de frecuencias"` (sin interpolar el nombre del modelo).
  - El modal incluye paginación interna de 10 en 10 registros cuando un modelo tiene múltiples sub-bandas. Si no tiene frecuencias configuradas, emite `MSG-SIT-INF-020`.
  - La acción "CERRAR" del modal restituye el control a la grilla principal conservando intactos los filtros aplicados y la página actual.
* **`RN-SIT-189` [Formato, Tratamiento de Valores Nulos y Renderizado de Ganancia Mínima en Frecuencias]:**
  - Todos los parámetros numéricos de frecuencia (MHz), anchos de haz (grados) y ganancias (dBi) se presentan en formato decimal con exactamente dos dígitos (`0.00`).
  - Tratamiento de valor nulo: Si la `ganancia_minima_dbi` no está configurada o es nula en base de datos, el sistema renderiza obligatoriamente un **guion plano (`-`)** en lugar de `0.00`, `null` o espacio vacío.
  - Validación de consistencia: La frecuencia inferior debe ser estrictamente menor que la frecuencia superior (`frecuencia_inferior < frecuencia_superior`).
* **`RN-SIT-005` [Permisos de Acceso, Segregación y Confidencialidad por Empresa]:**
  - La visualización del catálogo técnico nacional se gobierna exclusivamente por el rol y permiso RBAC `Visualizar Modelo Antenas`, sin discriminación por empresa portante.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere claim OAuth2/JWT `sites:antenna-models:read` (Permission ID: `Visualizar Modelo Antenas`). Validación en Spring Security mediante `@PreAuthorize("hasAuthority('sites:antenna-models:read')")`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/antenas/modelos` (200 OK, 400 Bad Request, 403 Forbidden).
    - Query Params: `nombre` (string, opcional), `idProveedor` (integer, opcional), `idTipo` (integer, opcional), `page` (int, default 0), `size` (int, default 10).
    - Respuesta: `Page<ModeloAntenaResponseDto>` con ordenamiento por defecto `createdAt,desc`.
  * `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias` (200 OK, 403 Forbidden, 404 Not Found).
    - Path Param: `idModeloAntena` (Long).
    - Query Params: `page` (int, default 0), `size` (int, default 10).
    - Respuesta: `Page<ModeloAntenaFrecuenciaResponseDto>`.
  * `GET /api/v1/antenas/catalogos/proveedores` (200 OK): Lista de proveedores homologados activos para poblar el dropdown de cabecera.
  * `GET /api/v1/antenas/catalogos/tipos` (200 OK): Lista de tipos de antena homologados activos para poblar el dropdown de cabecera.
* **Modelo de Datos (Persistencia PostgreSQL Aurora 16 Serverless v2):**
  - `tbl_modelo_antenas`: `id_modelo_antena` (PK), `nombre` (VARCHAR 100 UNIQUE), `id_proveedor_antena` (FK), `id_tipo_antena` (FK), `created_at`, `updated_at`.
  - `tbl_modelo_antena_frecuencias`: `id_frecuencia` (PK), `id_modelo_antena` (FK), `frecuencia_inferior` (NUMERIC 7,2), `frecuencia_superior` (NUMERIC 7,2), `ancho_haz_vertical` (NUMERIC 5,2), `ancho_haz_horizontal` (NUMERIC 7,2), `ganancia_minima_dbi` (NUMERIC 5,2 NULL), `ganancia_maxima_dbi` (NUMERIC 5,2), `created_at`.
* **Manejo de UI (Angular 17+):**
  - Filtro reactivo sin debounce automático en input; disparo exclusivo al accionar el botón `FILTRAR`.
  - Modal secundario con `@if` o `MatDialog` desacoplado, conservando el estado del componente padre.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-037 @smoke @ui @happy_path
Scenario: Carga inicial de la bandeja de Modelos de Antena sin filtros aplicados
  Given el usuario autenticado cuenta con el permiso "Visualizar Modelo Antenas"
  When navega a la ruta "/cell-inventory/antenna-models"
  Then el sistema presenta la grilla con 133 registros de modelos de antena ordenados por fecha de creación descendente
  And la paginación refleja "Página 1 de 14" y "de un total de 133"
  And los encabezados de columna "Nombre", "Proveedor", "Tipo" y "Fecha Creación" son estáticos sin interacción de sort
  And los selectores "Proveedor Antena" y "Tipo Antena" se encuentran en estado inicial sin selección

@HU-SIT-037 @ui @filter
Scenario: Filtrado combinado de modelos por Proveedor y Tipo de Antena
  Given el usuario se encuentra en la pantalla "Modelo Antenas"
  When selecciona el proveedor "HUAWEI" y el tipo "SECTORIAL X/Y/Z"
  And hace clic sobre el botón "FILTRAR"
  Then el sistema ejecuta la consulta combinando ambos criterios con operador "AND"
  And la grilla se actualiza mostrando exactamente 18 registros coincidentes
  And el paginador recalcula "Página 1 de 2" y el totalizador muestra "de un total de 18"
  And cada selector muestra el icono "X" habilitado para borrado individual

@HU-SIT-037 @ui @filter @empty
Scenario: Búsqueda de modelo sin coincidencias en catálogo
  Given el usuario ingresa en el campo Nombre el texto "MODELO_INEXISTENTE_999"
  When hace clic en el botón "FILTRAR"
  Then el sistema no muestra filas en la grilla
  And despliega en el cuerpo de la tabla el mensaje informativo "No se encontraron modelos de antena que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-017)

@HU-SIT-037 @modal @frequencies @happy_path
Scenario: Consulta y apertura exitosa de la Tabla de Frecuencias de un modelo
  Given que la grilla muestra el modelo "AAU5356"
  When el usuario hace clic sobre el botón de tres puntos "⋮" en la columna Acción
  And selecciona la opción "Ver Frecuencias"
  Then el sistema despliega la ventana modal con título estático "Tabla de frecuencias"
  And la tabla muestra las columnas "Frecuencia Inferior", "Frecuencia Superior", "Ancho Haz Vertical", "Ancho Haz Horizontal", "Ganancia Minima dBi" y "Ganancia Máxima dBi"
  And los valores numéricos presentan dos decimales
  And si la ganancia mínima es nula se renderiza con un guion plano "-"
  And al presionar el botón "CERRAR" el modal se cierra y la grilla principal conserva sus filtros intactos

@HU-SIT-037 @security @rbac @negative
Scenario: Bloqueo de acceso por carencia del permiso oficial
  Given un usuario cuyo perfil no dispone del permiso "Visualizar Modelo Antenas"
  When intenta acceder a la ruta "/cell-inventory/antenna-models" o consumir el endpoint de modelos
  Then el sistema bloquea la navegación y responde con código HTTP 403 Forbidden
  And presenta el mensaje de error "No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas." (MSG-SIT-ERR-128)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_modelo_antenas.png` (Bandeja principal completa de "Modelo Antenas" con breadcrumb, cabecera de filtros, grilla de 133 registros y paginador).
* **Referencia Visual 02:** `assets/vista__con_filtros_modelo_antenas.png` (Grilla filtrada por Proveedor `HUAWEI` y Tipo `SECTORIAL X/Y/Z` con 18 resultados y totalizador dinámico).
* **Referencia Visual 03:** `assets/vista_con_menu_acciones_modelo_antenas.png` (Despliegue del menú de tres puntos `⋮` con opciones "Editar modelo antena" y "Ver Frecuencias").
* **Referencia Visual 04:** `assets/vista_con_modal_detalle_frecuencias_modelo_antenas.png` (Ventana modal "Tabla de frecuencias" con cotas de frecuencia, haces, ganancias y botón "CERRAR").

