---
id: HU-FIJ-249
title: "Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-015
  - RN-FIJ-017
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
last_updated: 2026-11-11
---

# HU-FIJ-249 — Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) autorizado con Permiso DB ID 65 (perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149], scope `fija:ptr_pendiente_pin:read`).
* **Quiero:** Acceder a la bandeja de órdenes de Planta Interna en ejecución (`EN OBRA`), consultar y filtrar peticiones de trabajo mediante selectores superiores de Proyecto, Subproyecto autocompletable y/o código de Itemplan (eliminando el selector redundante de Tipo Planta), y visualizar una grilla paginada de 11 columnas operativas con cabecera `MDF/NODO` y el código de Itemplan en texto plano inmutable sin hipervínculos.
* **Para:** Monitorear con exactitud la cartera viva de órdenes en salas técnicas y centrales MDF, localizando de forma inmediata las PTRs asignadas y optimizando la interfaz mediante la eliminación de controles obsoletos y navegación accidental fuera del entorno de auditoría.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES` ([bandeja_ptr_interna_pendiente_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md)), Hito 9.5 (Atención de Solicitud OC y tránsito a `EN OBRA`) en el ciclo de vida de Planta Interna (`planta_interna.md`).
* **Dentro del Alcance:**
  * Control de acceso y perfilamiento RBAC/ABAC con scope OAuth2 `fija:ptr_pendiente_pin:read` y Permiso DB ID 65.
  * Inyección inmutable y transparente en el backend de `idTipoPlanta = 2` (Planta Interna), erradicando el control legacy redundante "TIPO PLANTA" de la interfaz To-Be (`RN-FIJ-015`).
  * Cabecera de filtros superiores acotada a 3 controles funcionales: Proyecto (`cboProyecto`), Subproyecto con autocompletado en caliente (`cboSubproyecto`) y búsqueda unívoca por código de obra (`txtItemplan`).
  * Barra de herramientas utilitarias: buscador reactivo en grilla con debounce de 300ms (`txtBuscadorRapido`), selector de paginación configurable fijado por defecto en 15 registros (`cboPaginacion`), botones de pantalla completa, impresión y descarga.
  * Grilla principal de solo lectura (`tblPtrsPendientesPin`) estructurada estrictamente en 11 columnas operativas: `ITEMPLAN` (en texto plano inmutable sin enlaces clickeables según `RN-FIJ-017`), `PTR`, `SUBPROYECTO`, `MDF/NODO` (central o nodo técnico de infraestructura), `ZONAL`, `EECC`, `FEC. EJEC.` (Fecha Prevista de Ejecución según `RN-FIJ-018`), `COSTO MAT`, `COSTO MO`, `TOTAL` (consistencia matemática según `RN-FIJ-019`) y `ESTADO` (subestado numérico interno `1` de la PTR activa en obras con estado `EN OBRA`).
* **Fuera del Alcance:**
  * La auditoría económica profunda de formulación de costos de partidas y control de desviaciones temporales (atendida en `HU-FIJ-250`).
  * Las capacidades avanzadas de exportación masiva asíncrona a Excel (.xlsx), CSV e impresión formateada (atendida en `HU-FIJ-251`).
  * Cualquier acción transaccional de mutación, edición de partidas, reconfiguración económica o alteración de estados sobre las órdenes.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Acceso reservado a los 5 perfiles técnicos autorizados con Permiso DB ID 65. Contratas EECC visualizan únicamente órdenes asignadas a su razón social (`custom:eecc_id`). | Seguridad / Bloqueante | `MSG-FIJ-742` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan estampa de acceso en bitácora sin mutar ningún registro en base de datos. | Auditoría Pasiva | — |
| `RN-FIJ-001` | Validación de Itemplan y Existencia Operativa | Las órdenes listadas deben estar asociadas a Itemplans válidos y registrados en el maestro de obras de Red Fija. | Integridad de Entidad | — |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las PTRs consultadas corresponden a intervenciones en centrales técnicas, salas MDF y nodos cerrados sin licencias municipales. | Dominio Operativo | — |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las órdenes pertenecen a Planta Interna (`idTipoPlanta = 2`). El selector legacy "TIPO PLANTA" queda formalmente deprecado y eliminado de la interfaz To-Be. | Optimización Arquitectural | — |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura. Queda prohibida la inclusión de hipervínculos navegables en Itemplan o botones de mutación en fila. | Poka-Yoke de Interfaz | — |
| `RN-FIJ-018` | Semántica Temporal de Fecha Prevista | La columna `FEC. EJEC.` refleja exclusivamente la fecha prevista de ejecución programada en cronograma, no la fecha de pase a obra. | Integridad Temporal | — |
| `RN-FIJ-019` | Consistencia Matemática de Costos | El monto total de cada orden debe satisfacer exactamente: TOTAL = COSTO MAT + COSTO MO. | Validación Matemática | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Perfil sin atribuciones de seguridad).
* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Expiración del token JWT de sesión activa).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Sesión caducada).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Búsqueda sin coincidencias).
* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Recuperación conforme de registros).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:ptr_pendiente_pin:read` (Permiso DB ID 65). Perfiles asignados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_CONTRATAS` (127), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`. Para usuarios de EECC se aplica filtro automático `eecc_id = claim.custom:eecc_id`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/pendientes/filtros`: Catálogo maestro de proyectos y subproyectos activos de Planta Interna para selectores de cabecera.
    * *Query Params:* Ninguno (retorna colecciones activas para PIN).
    * *Respuestas:* `200 OK` (Colecciones JSON `proyectos` y `subproyectos`), `401 Unauthorized` (`MSG-FIJ-741`), `403 Forbidden` (`MSG-FIJ-742`).
  * `GET /api/v1/fija/planta-interna/pendientes`: Consulta reactiva paginada de la grilla de órdenes de Planta Interna en ejecución.
    * *Query Params:* `idProyecto` (Integer, Opcional), `idSubproyecto` (Integer, Opcional), `itemplan` (String, Opcional, regex `^[0-9]{2}-[0-9]{10}$`), `filtroRapido` (String, Opcional), `page` (Integer, Default 0), `size` (Integer, Default 15), `sort` (String, Default `fechaEjecucion,desc`).
    * *Nota Arquitectural:* El microservicio inyecta obligatoriamente `idTipoPlanta = 2`, `idEstadoPlan = 3` (`EN OBRA` en `fija.planobra`) y `estadoPtr = 1` (PTR activa en `fija.ptr_planta_interna`) en la cláusula WHERE.
    * *Respuestas:* `200 OK` (Pageable JSON con 11 campos tipificados), `401 Unauthorized` (`MSG-FIJ-741`), `403 Forbidden` (`MSG-FIJ-742`), `500 Internal Server Error` (`MSG-FIJ-744`).
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora Serverless v2):**
  * `fija.planobra`: Maestro general de obras de Red Fija (`itemplan`, `id_subproyecto`, `id_central`, `id_zonal`, `id_empresa_colab`, `id_tipo_planta = 2`, `id_estado_plan = 3` [`EN OBRA`]).
  * `fija.ptr_planta_interna`: Cabecera de órdenes de Planta Interna (`codigo_ptr`, `itemplan`, `valor_material`, `valor_mo`, `total_ptr`, `fecha_prevista_ejecucion`, `estado_ptr = 1` [PTR activa]).
  * `fija.subproyecto`: Catálogo maestro de subproyectos técnicos PIN (`id_subproyecto`, `nombre_subproyecto`, `id_proyecto`).
  * `fija.proyecto`: Proyectos corporativos macro (`id_proyecto`, `nombre_proyecto`).
  * `fija.central`: Centrales y salas técnicas MDF (`id_central`, `codigo_central`, `nombre_central`, `denominacion_mdf_nodo`).
  * `fija.zonal`: Ámbitos geográficos operacionales (`id_zonal`, `nombre_zonal`).
  * `fija.empresa_colaboradora`: Razón social de contratas (`id_empresa_colab`, `nombre_eecc`, `ruc`).
  * `fija.log_consulta_pendientes`: Bitácora inmutable de auditoría pasiva de acceso (`id_log`, `usuario`, `fecha_consulta`, `filtros_aplicados`, `total_registros_retornados`).
* **Eventos Asíncronos (Amazon MSK / Apache Kafka):**
  * Operación estrictamente pasiva de consulta (`Read-Only`). No genera eventos de mutación de dominio. Se integra con AWS CloudWatch y OpenTelemetry para trazabilidad de latencias y volumen de consultas.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-249 @smoke @happy_path
Escenario: Consulta y filtrado de PTRs por Subproyecto con cabecera MDF/NODO y texto plano
  Dado que el usuario autenticado con scope "fija:ptr_pendiente_pin:read" accede a "/bandPendientes"
  Cuando selecciona el Subproyecto "OBRAS B2B CAPEX C.T."
  Entonces el microservicio backend consulta las órdenes activas inyectando automáticamente idTipoPlanta = 2
  Y la interfaz no renderiza ningún selector para "TIPO PLANTA"
  Y despliega la tabla "tblPtrsPendientesPin" estructurada en 11 columnas con paginación de 15 registros por vista
  Y la columna 4 presenta la cabecera oficial "MDF/NODO" mostrando identificadores como "CUYA-YAURI"
  Y la columna ITEMPLAN presenta el código en texto plano inmutable sin enlaces clickeables.

@HU-FIJ-249 @functional @data_verification
Escenario: Verificación de datos de producción y consistencia de montos
  Dado que la grilla carga la orden "2025-960600001" vinculada al Itemplan "25-5476731912"
  Entonces verifica que el Subproyecto sea "OBRAS B2B CAPEX C.T."
  Y el MDF/NODO corresponda a "CUYA-YAURI", la Zonal sea "CUZCO" y la EECC sea "LARI"
  Y la columna "FEC. EJEC." muestre "2025-11-03" como fecha prevista de ejecución
  Y el COSTO MAT sea "9,450.00" y el COSTO MO sea "30,041.60"
  Y el TOTAL compute exactamente "39,491.60" cumpliendo la regla RN-FIJ-019
  Y el ESTADO muestre el código numérico "1".

@HU-FIJ-249 @negative @security
Escenario: Bloqueo de acceso por omisión de Permiso DB 65
  Dado que un usuario sin el permiso DB 65 ni scope "fija:ptr_pendiente_pin:read" intenta ingresar a "/bandPendientes"
  Cuando el sistema evalúa sus credenciales
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y presenta la notificación de seguridad "MSG-FIJ-742".

@HU-FIJ-249 @alternative @itemplan_search
Escenario: Búsqueda unívoca por código de Itemplan
  Dado que el operador requiere auditar una obra específica
  Cuando ingresa en "txtItemplan" el código "25-5843130906"
  Entonces la grilla se filtra instantáneamente mostrando únicamente la PTR "2025-951300205"
  Y visualiza en MDF/NODO el valor "CA-CALLAO" y Zonal "LIMA OESTE".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR Rendimiento y SLA:** Latencia de consulta backend en endpoint `GET /api/v1/fija/planta-interna/pendientes` $< 300\text{ ms}$ en $p95$ para consultas con paginación de 15 registros sobre un universo de hasta 50,000 órdenes activas. Renderizado inicial en Angular 18+ $< 800\text{ ms}$.
* **NFR Concurrencia y Escalabilidad:** Capacidad para soportar 200 consultas simultáneas concurrentes de gestores y contratas mediante Amazon Aurora Serverless v2 Read Replicas sin degradación de rendimiento.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración en backend $\ge 85\%$ (`@WebMvcTest`, `@DataJpaTest`) y en frontend Angular $\ge 80\%$ (Jasmine/Karma).
* **DoR Checklist:** Requerimiento formalizado a partir del input homologado `HU-FIJ-249-input.md` y flujo oficial `FL-FIJ-RT-BANDPENDIENTES`, catálogo de 11 columnas y cabecera `MDF/NODO` validado con evidencia real de producción, reglas `RN-FIJ-015`, `RN-FIJ-017`, `RN-FIJ-018` y `RN-FIJ-019` alineadas, y eliminación del control legacy "TIPO PLANTA" aprobada.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas y en verde, análisis SonarQube con 0 vulnerabilidades bloqueantes, documentación OpenAPI 3.0 generada, visores HTML interactivos validados y suite documental completa formalizada en `05_historias/HU-FIJ-249/` con estado `Generated`.
