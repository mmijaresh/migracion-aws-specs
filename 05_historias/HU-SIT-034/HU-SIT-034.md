---
id: HU-SIT-034
title: "Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda"
epic: "Gestión y Consulta Individual de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-033
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-168
  - RN-SIT-169
  - RN-SIT-170
  - RN-SIT-171
  - RN-SIT-172
  - RN-SIT-173
status: Validado_Funcional
priority: High
last_updated: 2026-11-04
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16 (Serverless v2)
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-034 -- Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Auditor Técnico / Ingeniero de RF / Administrador de Red (usuario autenticado con rol operativo que posea el permiso explícito asignado `Visualizar Log Auditoria Cell` / scope `sites:cells:audit:read`).
* **Quiero:** Acceder a la vista detallada de auditoría histórica de una celda seleccionada desde el menú contextual de la grilla de celdas (`/cell-inventory/logdetails/:codigoCelda`), visualizando una línea de tiempo cronológica descendente de eventos con el cálculo diferencial (delta) entre valores anteriores y nuevos, aplicando filtros multicriterio por nombre exacto de usuario y fecha, paginación a nivel de servidor de 10 en 10 registros y opción de exportación a formatos CSV o Excel.
* **Para:** Auditar con exactitud qué usuario ejecutó cada mutación sobre los parámetros técnicos y de radiofrecuencia de la celda, en qué fecha/hora exacta se produjo, qué valores específicos fueron modificados, garantizar el principio de no repudio e inmutabilidad de la bitácora y deslindar responsabilidades operativas ante incidencias o discrepancias de cobertura en la red celular.

---

## 2. Reglas de Negocio (RN)

* **`RN-SIT-005` [Seguridad y Segregación por Empresa - Bloqueante]:**
  - Los usuarios internos corporativos autorizados de Telefónica e Integratel tienen acceso a la consulta de la bitácora de auditoría a nivel nacional.
  - Los contratistas, proveedores y empresas colaboradoras externas (`TORRERO`, `CONTRATISTA`) **carecen de forma absoluta del permiso de auditoría** en la matriz de seguridad (`permisos_perfiles.md`), quedando restringida su visualización sin importar la titularidad del sitio portante.
* **`RN-SIT-168` [Control de Acceso y Autorización RBAC en Backend - Bloqueante]:**
  - La opción "Ver Log" en la tabla de celdas y la ruta `/cell-inventory/logdetails/:codigoCelda` exigen el permiso `Visualizar Log Auditoria Cell` (`sites:cells:audit:read`).
  - Si el usuario carece de este permiso, la opción se oculta preventivamente en la interfaz y cualquier invocación directa a la API retorna `HTTP 403 Forbidden` con el mensaje `MSG-SIT-ERR-121`: *"No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas."*.
* **`RN-SIT-169` [Inmutabilidad de la Bitácora de Auditoría - Mandatorio]:**
  - Los registros y eventos de auditoría son de estricta solo lectura e inmutables (*Write-Once, Read-Only*).
  - Queda prohibida cualquier operación de modificación, edición, sobrescritura o eliminación de eventos históricos desde la interfaz de usuario o vía API. No se habilitan acciones de reversión automática directa (rollback).
* **`RN-SIT-170` [Ordenamiento Cronológico Descendente por Defecto]:**
  - Los eventos de auditoría se ordenan por defecto de forma cronológica descendente (el evento más reciente en primer lugar).
  - Cada entrada expone la fecha y hora con precisión de segundos (`DD/MM/YYYY HH:mm:ss`), el tipo de acción ejecutada (`creacion`, `actualizacion`, `eliminacion`) y el usuario responsable. En fallas de conectividad emite `MSG-SIT-ERR-119`.
* **`RN-SIT-171` [Cálculo y Visualización Delta en Eventos de Actualización]:**
  - En eventos clasificados como `actualizacion`, el sistema calcula y presenta exclusivamente el delta de aquellos parámetros técnicos modificados, exponiendo en paralelo las columnas "Valores antiguos" vs "Valores nuevos".
  - En eventos de tipo `creacion`, la columna "Valores antiguos" permanece vacía y la columna "Valores nuevos" detalla la totalidad de los atributos iniciales registrados.
  - En eventos de tipo `eliminacion`, la columna antigua presenta el último estado activo y la nueva indica el cese de servicio.
* **`RN-SIT-172` [Paginación Obligatoria a Nivel de Servidor]:**
  - La consulta de auditoría se pagina a nivel de servidor con bloques fijos de **10 eventos por página** para salvaguardar el rendimiento y optimizar el consumo de red.
  - La barra de navegación inferior permite avanzar (`>`), retroceder (`<`) y seleccionar números de página específicos preservando los filtros aplicados.
* **`RN-SIT-173` [Filtrado Multicriterio Combinado y Acumulativo]:**
  - Se proporcionan dos filtros opcionales e independientes:
    1. `Usuario`: Búsqueda por coincidencia de texto exacto del usuario (sin autocompletado reactivo).
    2. `Fecha`: Selector calendario en formato `DD/MM/YYYY`. Valida sintaxis de calendario sin bloquear fechas futuras.
  - Cada filtro dispone de un botón individual `(X)` para limpiar su contenido.
  - Al presionar `FILTRAR` sin parámetros, se recarga el historial completo. Si la fecha es inválida emite `MSG-SIT-ERR-120`. Si no hay coincidencias emite `MSG-SIT-INF-013`.
  - Se habilita la exportación a archivos CSV/Excel del historial consultado mediante streaming HTTP.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2/JWT `sites:cells:audit:read` (Permission ID: `Visualizar Log Auditoria Cell`). Validación estricta contra tokens de empresas colaboradoras (EECC).
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/celdas/{codigoCelda}/auditoria` (200 OK paginado, 400 Bad Request, 403 Forbidden, 404 Not Found).
    - Query Params: `usuario` (opcional, string), `fecha` (opcional, string DD/MM/YYYY), `page` (default 0), `size` (fijo 10).
  * `GET /api/v1/celdas/{codigoCelda}/auditoria/exportar` (200 OK con `Content-Disposition: attachment; filename="auditoria_celda_...csv"`).
    - Query Params: `usuario` (opcional), `fecha` (opcional), `formato` (`csv` | `xlsx`).
* **Modelo Relacional (DDL SQL):** Tabla `auditoria_celdas` (PostgreSQL 16) con columnas `id_auditoria`, `codigo_celda`, `usuario_modificador`, `tipo_evento`, `valores_anteriores` (JSONB), `valores_nuevos` (JSONB), `fecha_modificacion`.
* **Eventos Asíncronos:** Consumo y sincronización con el tópico `telecom.sites.cellinventory.eventos.v1` ante eventos `CeldaActualizadaEvent` o cargas masivas.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-034 @smoke @happy_path
Scenario: Consulta exitosa del log de auditoría con orden cronológico descendente y paginación
  Given el usuario autenticado cuenta con el permiso "Visualizar Log Auditoria Cell"
  And la celda con código "C000193381" existe en el inventario con 25 eventos históricos
  When el usuario accede a la vista "/cell-inventory/logdetails/C000193381"
  Then el sistema despliega el título "LOG CELDA: C000193381"
  And renderiza los primeros 10 eventos de auditoría ordenados del más reciente al más antiguo
  And cada tarjeta expone la fecha en formato "DD/MM/YYYY HH:mm:ss", la acción y el usuario responsable
  And el paginador inferior indica 3 páginas disponibles con la página 1 activa

@HU-SIT-034 @filter @delta
Scenario: Filtrado por usuario exacto y visualización de cambios diferenciales (delta)
  Given el usuario se encuentra en la pantalla de log de la celda "C000193381"
  When ingresa el usuario exacto "operador_rf_integratel" en el campo "Usuario"
  And presiona el botón "FILTRAR"
  Then el sistema realiza la consulta y presenta únicamente los eventos efectuados por dicho usuario
  And en eventos de tipo "actualizacion" muestra únicamente los atributos modificados en "Valores antiguos" vs "Valores nuevos"

@HU-SIT-034 @negative @validation
Scenario: Rechazo por formato de fecha inválido en el selector de filtro
  Given el usuario se encuentra en la pantalla de log de la celda "C000193381"
  When ingresa un formato de fecha incorrecto "2026-15-32" en el campo "Fecha"
  And presiona el botón "FILTRAR"
  Then el sistema bloquea la consulta hacia el backend
  And despliega el mensaje de error "El formato de la fecha seleccionada no es válido." (MSG-SIT-ERR-120)

@HU-SIT-034 @security @rbac
Scenario: Bloqueo de acceso a usuario sin permiso o contratista externo EECC
  Given un usuario de empresa colaboradora (EECC) con rol "TORRERO" o sin permiso "Visualizar Log Auditoria Cell"
  When intenta acceder a la ruta "/cell-inventory/logdetails/C000193381" o consumir la API de auditoría
  Then el sistema deniega el acceso con código HTTP 403 Forbidden
  And presenta el mensaje de error "No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas." (MSG-SIT-ERR-121)

@HU-SIT-034 @export @csv
Scenario: Exportación exitosa del historial de auditoría a archivo CSV
  Given el usuario visualiza el log de la celda "C000193381" con un filtro de fecha aplicado
  When presiona el botón "EXPORTAR" y selecciona formato "CSV"
  Then el sistema genera y descarga un archivo "auditoria_celda_C000193381_YYYYMMDD.csv" con la totalidad de registros coincidentes
```

---

## 5. Evidencias Visuales y Referencias

* **Referencia Visual 01:** `assets/boton_acciones_celda_ver_log_auditoria.png` (Menú contextual de fila en grilla de celdas con opción "Ver Log").
* **Referencia Visual 02:** `assets/log_auditoria_celda_1.png` (Cabecera, barra de filtros y comparativa delta de valores antiguos vs nuevos en actualización).
* **Referencia Visual 03:** `assets/log_auditoria_celda_2.png` (Detalle de evento de creación con valores completos y barra de paginación inferior de 10 en 10).
