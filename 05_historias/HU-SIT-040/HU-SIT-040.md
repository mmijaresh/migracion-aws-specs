---
id: HU-SIT-040
title: "Visualización, Búsqueda y Navegación del Listado Maestro de Controladores"
epic: "Gestión de Catálogo Maestro de Controladores de Red Móvil"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-037
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-206
  - RN-SIT-207
  - RN-SIT-208
  - RN-SIT-209
  - RN-SIT-210
  - RN-SIT-211
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
---

# HU-SIT-040 -- Visualización, Búsqueda y Navegación del Listado Maestro de Controladores

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, ingeniero de radiofrecuencia (RF), planificador de red o administrador técnico de Sites Inventory que posea en su perfil al menos uno de los permisos oficiales: **`Editar controladores`** o **`Crear controladores`** (claims `sites:controllers:edit` o `sites:controllers:create`).
* **Quiero:** Visualizar el listado consolidado de controladores de red móvil registrados en el catálogo maestro (nodos BSC para 2G y RNC para 3G), realizar búsquedas por coincidencia parcial mediante el campo Nombre accionado por el botón FILTRAR, y navegar a través de una tabla paginada de 10 registros por vista con acceso contextual a la edición individual y botón directo para la creación de nuevos controladores.
* **Para:** Garantizar la disponibilidad, homologación y consulta rápida del catálogo nacional de nodos de control de radio, asegurando su correcta asignación técnica a celdas y sectores móviles en los flujos de creación individual y cargas masivas sin inconsistencias ni duplicidades.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-206` [Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)]:**
  - El acceso a la vista `/cell-inventory/controllers` exige obligatoriamente que el token JWT del usuario contenga el permiso `Editar controladores` (código legacy 118, claim `sites:controllers:edit`) o `Crear controladores` (código legacy 119, claim `sites:controllers:create`).
  - La vista no admite acceso a usuarios en modo consulta general o auditores externos si carecen de estos permisos; ante solicitudes sin autorización, el sistema deniega el acceso con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-144`.
  - El botón primario de cabecera `CREAR CONTROLADOR` solo se renderiza si el usuario posee `Crear controladores`. Si intenta forzar la acción por endpoint directo, el backend responde `HTTP 403` con `MSG-SIT-ERR-145`.
  - La opción `Editar controlador` dentro del popover de fila (`⋮`) solo se muestra habilitada si el usuario posee `Editar controladores`. Intento no autorizado responde `HTTP 403` con `MSG-SIT-ERR-146`.
* **`RN-SIT-207` [Criterio de Búsqueda y Filtrado Parcial de Controladores]:**
  - La búsqueda por campo `Nombre` opera por coincidencia parcial insensible a mayúsculas/minúsculas (`ILIKE '%' || TRIM(:nombre) || '%'`), permitiendo localizar equipos por código exacto (ej: `BSC05HLV`, `RNC21HTR`) o prefijos tecnológicos/regionales (ej: `BSC`, `RNC`, `HLV`, `HAR`, `HSI`).
  - El sistema ejecuta saneamiento automático de espacios marginales (`trim`). Si se ingresan caracteres no permitidos o patrones de inyección, se rechaza con `MSG-SIT-ERR-148`.
  - **Disparo Exclusivo por Botón:** La acción de búsqueda exige presionar obligatoriamente el botón `FILTRAR`; la pulsación de la tecla `Enter` en el input no dispara el filtrado.
  - Si el campo está vacío o solo contiene espacios al pulsar `FILTRAR`, se restaura el catálogo completo.
  - Cada filtrado reinicia la paginación a la página 1. Si no hay coincidencias, la grilla despliega el mensaje central `MSG-SIT-INF-021` (*"No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado."*) y muestra `Total 0`.
* **`RN-SIT-208` [Paginación Estándar y Conteo Consolidado de Controladores]:**
  - Tamaño de página fijo en 10 registros (`pageSize = 10`), resuelto en base de datos mediante `LIMIT 10 OFFSET :offset` (donde `offset = (pagina - 1) * 10`).
  - El backend retorna la página solicitada junto con `totalCount` consolidado para calcular `totalPages` y renderizar la etiqueta informativa inferior (ej: `Total 181` en catálogo completo).
  - El botón de retroceso (`←`) se deshabilita en la página 1; el botón de avance (`→`) se deshabilita en la última página.
  - Durante la carga se despliega indicador skeleton/spinner (`MSG-SIT-INF-022`). Error de backend responde con `MSG-SIT-ERR-147`.
* **`RN-SIT-209` [Ordenamiento Predeterminado por Nombre de Controlador]:**
  - La consulta se ejecuta por defecto con ordenamiento alfabético ascendente determinista (`ORDER BY c.nombre ASC`).
  - La columna `Nombre` presenta encabezado estático; no realiza ordenamiento interactivo (sort) al hacer clic.
* **`RN-SIT-210` [Integridad de Catálogo y Consulta Exclusiva de Controladores Activos]:**
  - La consulta incluye obligatoriamente la cláusula de vigencia lógica activa (`WHERE c.estado = 'ACTIVO'`), excluyendo controladores descontinuados u obsoletos para evitar asignaciones erróneas en celdas.
* **`RN-SIT-211` [Comportamiento del Menú Contextual de Fila y Cierre Automático (Click-Outside)]:**
  - Al pulsar el botón `⋮` en la columna Acción, se despliega un popover flotante con la opción `Editar controlador` (ícono lápiz).
  - Clic en cualquier área fuera del popover o tecla `Escape` cierra el menú inmediatamente.
  - Exclusividad de menú: abrir el menú de otra fila cierra automáticamente el menú previo.
* **`RN-SIT-005` [Segregación de Datos y Multitenancy Compartido]:**
  - Los controladores representan nodos maestros compartidos en la red celular nacional para Telefónica e Integratel; su acceso se rige estrictamente por RBAC.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere autoridad `sites:controllers:edit` o `sites:controllers:create`. Validación en controlador mediante `@PreAuthorize("hasAnyAuthority('sites:controllers:edit', 'sites:controllers:create')")`.
* **Endpoint API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/controladores` (200 OK, 400 Bad Request, 403 Forbidden, 500 Internal Server Error).
    - Query Parameters:
      - `nombre` (String, opcional, máx 50 caracteres, búsqueda parcial insensible a mayúsculas).
      - `page` (Integer, opcional, default 0, base cero).
      - `size` (Integer, opcional, default 10, fijo a 10 registros por página).
    - Response Body: `PageControladorResponseDto` con arreglo de registros (`idControlador`, `nombre`, `estado`, `createdAt`), `totalElements`, `totalPages`, `currentPage` y `pageSize`.
* **Persistencia en Base de Datos (Aurora PostgreSQL 16 Serverless v2):**
  - Consulta paginada sobre `cell_inventory.tbl_controladores` con filtrado por `LOWER(nombre) LIKE LOWER(:nombrePattern)` y `estado = 'ACTIVO'`.
  - Índice optimizado: `CREATE INDEX IF NOT EXISTS idx_controladores_nombre_lower ON cell_inventory.tbl_controladores (LOWER(nombre));`.
* **Event-Driven & Observabilidad:**
  - Endpoint de solo lectura; expone métricas Micrometer `@Timed(value = "sites.controllers.list", description = "Tiempo de consulta de catálogo de controladores")` para monitoreo en Amazon CloudWatch.
* **Comportamiento Frontend (Angular 17+):**
  - Grilla reactiva desacoplada con paginador numérico, totalizador en tiempo real y cierre automático de popovers contextuales mediante directiva `ClickOutsideDirective`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-040 @smoke @read @happy_path
Scenario: Carga inicial exitosa del catálogo de controladores con paginación determinista
  Given el usuario autenticado cuenta con el permiso oficial "Editar controladores" o "Crear controladores"
  When navega a la ruta "/cell-inventory/controllers"
  Then el sistema valida la autorización y consulta los controladores activos
  And renderiza la grilla mostrando los primeros 10 registros ordenados alfabéticamente de forma ascendente
  And la columna "Nombre" presenta encabezado estático sin ordenamiento sort
  And el paginador muestra las páginas disponibles y la etiqueta "Total 181"
  And el botón de retroceso "←" se encuentra deshabilitado por estar en la página 1

@HU-SIT-040 @filter @happy_path
Scenario: Búsqueda exitosa por coincidencia parcial de nombre presionando botón FILTRAR
  Given el usuario se encuentra en la bandeja principal de Controladores
  When ingresa el término "BSC" en el campo de texto Nombre
  And hace clic en el botón "FILTRAR"
  Then el backend filtra por coincidencia parcial insensible a mayúsculas
  And la grilla se actualiza mostrando únicamente controladores que contienen "BSC"
  And el paginador se reinicia automáticamente a la página 1
  And el totalizador actualiza su conteo reflejando la cantidad de coincidencias

@HU-SIT-040 @filter @enter_key @negative
Scenario: Pulsación de tecla Enter en el input no dispara la búsqueda automáticamente
  Given el usuario se encuentra en la bandeja de Controladores con el catálogo completo de 181 registros
  When ingresa el término "RNC21HTR" en el campo Nombre y presiona la tecla Enter
  Then el sistema no ejecuta la petición de filtrado al servidor
  And la grilla permanece mostrando los 10 registros originales sin alteraciones
  When hace clic sobre el botón "FILTRAR"
  Then el sistema ejecuta la búsqueda y presenta el controlador "RNC21HTR" con "Total 1"

@HU-SIT-040 @filter @empty_result
Scenario: Búsqueda sin coincidencias presenta mensaje informativo
  Given el usuario se encuentra en la bandeja de Controladores
  When ingresa el término "CONTROLADOR_INEXISTENTE_999" en el campo Nombre
  And hace clic en el botón "FILTRAR"
  Then el sistema reemplaza las filas de la tabla por el mensaje "No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado." (MSG-SIT-INF-021)
  And el paginador muestra "Total 0" y deshabilita la navegación de páginas

@HU-SIT-040 @filter @reset
Scenario: Restauración del catálogo completo al filtrar con campo vacío
  Given el usuario tiene un filtro activo que muestra resultados parciales
  When vacía el campo de texto Nombre
  And hace clic en el botón "FILTRAR"
  Then el sistema consulta el catálogo sin filtros de nombre
  And la grilla restaura los primeros 10 registros del catálogo consolidado
  And el totalizador vuelve a mostrar "Total 181" y el paginador se sitúa en la página 1

@HU-SIT-040 @ui @popover @click_outside
Scenario: Despliegue y cierre de menú contextual por clic externo
  Given el usuario se encuentra visualizando la grilla de controladores
  When hace clic en el botón "⋮" de la columna Acción de una fila
  Then se despliega el menú emergente mostrando la opción "Editar controlador" con ícono de lápiz
  When el usuario hace clic en cualquier área fuera del menú o presiona Escape
  Then el menú emergente se cierra de inmediato sin ejecutar ninguna acción

@HU-SIT-040 @security @rbac @negative
Scenario: Bloqueo de acceso a usuario sin permisos oficiales de controladores
  Given un usuario cuyo perfil no cuenta con "Editar controladores" ni "Crear controladores"
  When intenta acceder a la ruta "/cell-inventory/controllers" o consumir el endpoint "GET /api/v1/controladores"
  Then el sistema deniega el acceso con HTTP 403 Forbidden
  And presenta el mensaje "No cuenta con los permisos necesarios para acceder al catálogo de controladores." (MSG-SIT-ERR-144)
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/vista_listado_controladores.png` (Bandeja principal con breadcrumb `Inicio / Cell Inventory`, filtro Nombre, botón FILTRAR, botón fucsia CREAR CONTROLADOR, tabla de 10 registros y paginador `Total 181`).
* **Referencia Visual 02:** `assets/vista_listado_controladores_con_boton_acciones_desplegado.png` (Menú flotante popover desplegado en la columna Acción con la opción interactiva `Editar controlador` acompañada de ícono de lápiz).

