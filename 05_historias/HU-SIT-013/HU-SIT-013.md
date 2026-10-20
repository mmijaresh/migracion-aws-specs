---
id: HU-SIT-013
title: "Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV"
epic: "Gestión y Consulta Individual de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-084
  - RN-SIT-085
  - RN-SIT-086
  - RN-SIT-087
  - RN-SIT-088
  - RN-SIT-089
  - RN-SIT-090
  - RN-SIT-091
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.3.x (Java 21 LTS)
  database: PostgreSQL Aurora 16
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
---

# HU-SIT-013 -- Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Usuario operativo, planificador de red o ingeniero de radiofrecuencia (RF) que posea la capacidad oficial `Visualizar celdas` (`RN-SIT-084`, con segregación territorial y de empresa según `RN-SIT-005`).
* **Quiero:** Visualizar masivamente el inventario celular en una grilla interactiva de 42 columnas técnicas paginada a 20 registros, aplicar filtros rápidos y avanzados bajo demanda (+ MÁS), ordenar los resultados por 6 criterios homologados (Sector Físico, Sector Lógico y Azimuth ASC/DESC), exportar de manera asíncrona reportes CSV independientes (técnico y geográfico), y acceder contextualmente a la edición técnica individual o al historial de auditoría de cada celda.
* **Para:** Realizar seguimiento operativo, fiscalización de parámetros de radiodifusión, conciliación de inventario con herramientas de RF/GIS y asegurar que las modificaciones sobre las celdas se ejecuten con estricto control de seguridad y trazabilidad inmutable.

---

## 2. Reglas de Negocio (RN)

* `RN-SIT-005` [Seguridad / Segregación]: Los gestores globales de Telefónica/Integratel tienen acceso irrestricto al inventario de celdas a nivel nacional. Los usuarios pertenecientes a Empresas Colaboradoras (EECC) o contratistas externos únicamente pueden visualizar u operar celdas montadas sobre sitios de su titularidad de infraestructura.
* `RN-SIT-084` [Seguridad / RBAC]: El acceso a la vista general de *Cell Inventory* exige el permiso explícito `Visualizar celdas` (scope `sites:cells:read`). Si el usuario carece de él, la opción en el sidebar no se renderiza y todo intento directo a la API se bloquea con HTTP 403 Forbidden (`MSG-SIT-ERR-069`).
* `RN-SIT-085` [Comportamiento / Rendimiento]: La consulta hacia el backend opera bajo demanda explícita. Los inputs de texto o selectores no recargan la grilla automáticamente; la búsqueda se dispara únicamente al pulsar el botón **"FILTRAR"** o presionar la tecla `Enter`. Si no hay coincidencias, limpia la grilla y emite `MSG-SIT-INF-009`.
* `RN-SIT-086` [UX / Persistencia]: Los filtros avanzados activados desde el menú desplegable **"+ MÁS"** (`Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario`, `Subtipo EBC`, `Ordenar por`) permanecen visibles y retienen sus valores en pantalla durante toda la sesión hasta ser desmarcados o pulsar "LIMPIAR".
* `RN-SIT-087` [Paginación y UI]: Grilla paginada en bloques fijos de 20 registros con contador numérico del total general coincidente y soporte de scroll horizontal continuo para las 42 columnas técnicas con congelamiento de cabecera.
* `RN-SIT-088` [Exportación Masiva Dual]: Exportación asíncrona mediante dos botones independientes en cabecera:
  1. **"REPORTE DE CELDAS":** Archivo CSV con las 42 columnas técnicas completas (`MSG-SIT-INF-010` / `MSG-SIT-SUC-006`).
  2. **"REPORTE GEO":** Archivo CSV acotado a atributos de geolocalización y coordenadas WGS84 (`MSG-SIT-INF-011` / `MSG-SIT-SUC-007`).
  Ambas descargas respetan estrictamente los filtros activos en pantalla; si no hay filtros, descargan el universo total autorizado.
* `RN-SIT-089` [Navegación y Poka-Yoke]: La opción **"Editar celda"** en la columna contextual `Acción` (`⋮`) captura unívocamente el `codigo_celda` y abre el modal de edición (`HU-SIT-033`). **Control de Visibilidad RBAC (Poka-Yoke):** Si el usuario no cuenta con el permiso explícito `Editar celdas` (o rol `Editor Celdas`), la opción no se renderiza en la grilla. Esto corrige el defecto legacy donde el botón se mostraba y al guardar emitía el error confuso *"Algo salió mal, por favor intente nuevamente."*.
* `RN-SIT-090` [Auditoría / Trazabilidad]: La opción **"Ver Log"** abre la consola de bitácora cronológica (`HU-SIT-034`) filtrable por `Usuario` y `Fecha`, exponiendo deltas comparativos de valores antiguos vs nuevos. Si no hay registros, emite `MSG-SIT-INF-012`.
* `RN-SIT-091` [Comportamiento / Reset]: El botón **"LIMPIAR"** blanquea todos los campos de búsqueda y selectores, manteniendo desplegados los filtros de "+ MÁS" y recargando la tabla desde la página 1 con el universo completo autorizado.

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos:** Requiere scope OAuth2/JWT `sites:cells:read` para consulta/exportación y `sites:cells:write` para la acción de edición.
* **Microservicio Target:** `ms-cell-inventory` (Spring Boot 3.3.x / Java 21 LTS en Amazon ECS Fargate).
* **Endpoints API REST (OpenAPI 3.0):**
  * `GET /api/v1/celdas` -> Consulta paginada multicriterio con ordenamiento homologado y proyección de 42 columnas técnicas (HTTP 200 OK, HTTP 400 Bad Request, HTTP 403 Forbidden).
  * `GET /api/v1/celdas/exportar/tecnico` -> Generación streaming de archivo CSV con las 42 columnas técnicas completas respetando filtros activos (HTTP 200 OK, Content-Type: `text/csv; charset=UTF-8`).
  * `GET /api/v1/celdas/exportar/geo` -> Generación streaming de archivo CSV enfocado en coordenadas geográficas WGS84 (HTTP 200 OK, Content-Type: `text/csv; charset=UTF-8`).
* **Modelo de Datos y Vistas (PostgreSQL Aurora 16):**
  * Tablas impactadas: `celdas`, `sitios`, `modelo_antenas`, `equipos_celda`, `controladores`.
  * Vista optimizada: `v_inventario_celdas_completo` para consultas paginadas con índices B-Tree sobre `(codigo_celda, codigo_unico, sector_fisico, sector_logico, azimuth, tecnologia, banda_frecuencia)`.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `telecom.sites.cellinventory.eventos.v1`.
  * Evento: `com.telecom.sites.ReporteCeldasExportadoEvent` (registra métricas de exportación, total registros, tipo reporte, usuario y filtros).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-SIT-013 @smoke @happy_path @listado_base
Scenario: Consulta y carga inicial paginada del inventario de celdas
  Given el usuario autenticado con rol "OPERACIONES_RF" y permiso "Visualizar celdas" accede a la plataforma
  When navega hacia el módulo "Cell Inventory" desde el sidebar
  Then el sistema valida la autorización RBAC con status HTTP 200
  And presenta la grilla de celdas con paginación fija de 20 registros por página
  And muestra el contador total general de registros autorizados en el pie de página
  And expone visibles en cabecera los filtros fijos "Celda" y "Código Único"
  And la grilla cuenta con scroll horizontal para visualizar las 42 columnas técnicas

@HU-SIT-013 @happy_path @filtros_ordenamiento
Scenario: Filtrado multicriterio avanzado con ordenamiento homologado
  Given el usuario se encuentra en la vista de Cell Inventory
  When hace clic en el botón "+ MÁS" y marca los filtros "Tecnología", "Banda Frecuencia" y "Ordenar por"
  And selecciona Tecnología "LTE", Banda Frecuencia "700" y Ordenar por "Azimuth Ascendente"
  And hace clic en el botón primario "FILTRAR"
  Then el backend procesa la consulta aplicando los criterios seleccionados
  And la tabla recarga los resultados posicionándose en la página 1
  And las celdas listadas corresponden a tecnología LTE en banda 700 ordenadas de menor a mayor Azimuth

@HU-SIT-013 @happy_path @exportacion_dual
Scenario: Exportación exitosa de celdas coincidentes a archivo CSV
  Given el usuario mantiene activo un filtro por Código Único "LI07185" con 6 celdas coincidentes
  When hace clic en el botón masivo "REPORTE DE CELDAS"
  Then el frontend emite de inmediato el toast informativo "MSG-SIT-INF-010"
  And el navegador descarga asíncronamente el archivo CSV conteniendo las 42 columnas técnicas de las 6 celdas
  And el sistema registra el evento de telemetría de exportación en Kafka

@HU-SIT-013 @security @poka_yoke_edicion
Scenario: Ocultamiento de la opción Editar Celda para usuarios sin permiso de mutación
  Given un usuario autenticado cuenta únicamente con el permiso "Visualizar celdas" y carece de "Editar celdas"
  When visualiza la grilla de celdas y pulsa el botón de opciones "Acción" (⋮) de una fila
  Then el menú contextual únicamente renderiza la opción "Ver Log"
  And la opción "Editar celda" no se muestra en el menú desplegable
  And si el usuario intenta invocar la API de edición directamente el backend deniega con HTTP 403 Forbidden

@HU-SIT-013 @validation @reset_filtros
Scenario: Limpieza completa de criterios mediante botón LIMPIAR
  Given el usuario tiene digitado el texto "C00019" en Celda y filtros avanzados activos
  When pulsa el botón secundario "LIMPIAR"
  Then todos los campos de texto y selectores se restablecen a su estado vacío
  And los filtros avanzados de "+ MÁS" permanecen visibles en cabecera en estado blanco
  And la tabla recarga automáticamente desde la página 1 con la totalidad de registros autorizados
```

---

## 5. Referencias Visuales y Trazabilidad

* **Referencia Visual 01:** Pantalla Inicial de Cell Inventory con filtros fijos `Celda`, `Código Único` y grilla paginada a 20 registros ([`assets/vista_listado_celdas_pantalla_inicial.png`](assets/vista_listado_celdas_pantalla_inicial.png)).
* **Referencia Visual 02:** Despliegue de filtros avanzados multicriterio desde el menú desplegable `+ MÁS` ([`assets/vista_listado_celdas_filtros_expandidos.png`](assets/vista_listado_celdas_filtros_expandidos.png)).
* **Referencia Visual 03:** Búsqueda rápida por Código Único con botón interactivo de borrado ('X') ([`assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png`](assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png)).
* **Referencia Visual 04:** Menú flotante de acciones contextuales por fila (`Acción` ⋮) ([`assets/vista_listado_celdas_menu_acciones.png`](assets/vista_listado_celdas_menu_acciones.png)).
* **Referencia Visual 05:** Desplazamiento horizontal de grilla tramo parámetros de radiofrecuencia ([`assets/vista_listado_celdas_vista_amplia_columnas_1.png`](assets/vista_listado_celdas_vista_amplia_columnas_1.png)).
* **Referencia Visual 06:** Desplazamiento horizontal de grilla tramo cableado, equipamiento y ubicación ([`assets/vista_listado_celdas_vista_amplia_columnas_2.png`](assets/vista_listado_celdas_vista_amplia_columnas_2.png)).
* **Referencia Visual 08:** Modal de edición individual de celdas (`HU-SIT-033`) ([`assets/modal_editar_celda_individualmente.png`](assets/modal_editar_celda_individualmente.png)).
* **Referencia Visual 09:** Consola de auditoría e historial cronológico de cambios (`HU-SIT-034`) ([`assets/log_auditoria_celda.png`](assets/log_auditoria_celda.png)).
* **Historias Hijas Relacionadas:** [`HU-SIT-033`](../HU-SIT-033/HU-SIT-033-input.md) (Edición Individual de Celda) y [`HU-SIT-034`](../HU-SIT-034/HU-SIT-034-input.md) (Log de Auditoría de Celda).
