---
id: "HU-FIJ-037"
title: "Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-034"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
---

# HU-FIJ-037 — Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Documentos Relacionados:** [HU-FIJ-037-funcional.md](HU-FIJ-037-funcional.md) | [HU-FIJ-037-tecnica.md](HU-FIJ-037-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — perfiles exclusivos `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE` y `TI_SOPORTE`),
* **Quiero:** Ingresar de forma exclusiva como operador TDP a la consola `CONFIRMAR COTIZACIÓN`, visualizar automáticamente en la carga inicial los registros en estado `PDT CONFIRMACIÓN` sin necesidad de accionar `CONSULTAR`, refinar la búsqueda mediante los 3 filtros superiores (`SUB PROYECTO` con `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `EECC` con buscador y `JEFATURA` con buscador) accionando `CONSULTAR`, y operar la grilla paginada de 12 columnas con buscador rápido `"Buscar registros..."`, paginación configurable (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Centralizar, priorizar y auditar con segregación estricta de funciones (`SOD-FIJ-001`) la cola de cotizaciones individuales remitidas por las Empresas Colaboradoras antes de inspeccionar sus adjuntos o emitir el dictamen hacia Web Smart.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso exige sesión autenticada vigente y scope autorizado (`fija:cotizacion_sisego:validate` o `fija:admin:soporte`) con atributo `custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"`. Ante sesión caducada retornar `MSG-FIJ-791`; ante falta de permisos o acceso EECC retornar `MSG-FIJ-792`.
* `RN-GLO-002` [Seguridad / SoD (`SOD-FIJ-001`)]: Prohibición estricta de acceso y operación para cualquier perfil de Empresa Colaboradora (EECC), evitando conflictos de interés o auto-confirmación de cotizaciones propias.
* `RN-FIJ-001` [Negocio / UX]: Al ingresar a `CONFIRMAR COTIZACIÓN`, el sistema carga automáticamente toda la cola de expedientes en estado `PDT CONFIRMACIÓN` paginados en `15 Registros` sin exigir pulsar `CONSULTAR`, habilitando en la columna `ACCIÓN` los 4 controles operativos (`btnConfirmarAprobar`, `btnRechazar`, `btnDescargarZip`, `btnVerDetalle`). Si la búsqueda filtrada no arroja resultados, mostrar `MSG-FIJ-793`.
* `RN-FIJ-019` [Integridad Económica]: Las columnas `COSTO MAT`, `COSTO MO` y `TOTAL` exhiben fielmente los importes económicos consolidados desde la cotización individual (`HU-FIJ-034`), garantizando la exactitud matemática `TOTAL = COSTO MAT + COSTO MO` (ej. `5053 + 14338 = 19391`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC SoD):**
  * Scopes requeridos: `SCOPE_fija:cotizacion_sisego:validate` o `SCOPE_fija:admin:soporte` (7 perfiles exclusivos TDP — Permiso DB `187`, Padre `230`).
  * Claims evaluados: `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (bloqueo inmediato `403 Forbidden` / `MSG-FIJ-792` si `custom:tipo_actor == "EECC"`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/validacion/catalogos` — Carga de catálogos para los 3 filtros (`SUB PROYECTO`, `EECC`, `JEFATURA`) (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-sisego/validacion` — Consulta inicial automática y filtrada paginada de las 12 columnas en estado `PDT CONFIRMACIÓN` (`200 OK`, `400`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-sisego/validacion/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada (`200 OK`, `400`, `401`, `403`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_sisego`, `fija.empresacolab`, `fija.central_mdf` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint, con columna calculada/verificada `costo_total = costo_mat + costo_mo` e índice parcial `WHERE estado = 'PDT CONFIRMACIÓN'`).
* **Eventos Asíncronos (Amazon MSK):** Operación de lectura pura sin emisión de eventos de mutación; consulta la proyección actualizada por `fija.cotizacion.sisego-enviada.v1` (`HU-FIJ-034`) y depurada por `fija.cotizacion.sisego-validada.v1` (`HU-FIJ-298`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-037 @smoke @happy_path
Escenario: Carga inicial automática de registros PDT CONFIRMACIÓN y filtrado multicriterio para Gestor TDP
  Dado que un Gestor de Integratel (TDP) con rol "TERRITORIO_INGENIERIA_SISEGOS_GESTOR" y scope "fija:cotizacion_sisego:validate" accede a "CONFIRMAR COTIZACIÓN"
  Cuando finaliza la carga inicial de la pantalla sin presionar "btnConsultar"
  Entonces el sistema despliega automáticamente "tblConfirmarCotizacion" con exactamente 12 columnas mostrando los registros en estado "PDT CONFIRMACIÓN"
  Y "cboPaginacion" se encuentra inicializado en "15 Registros"
  Y cada fila exhibe en la columna "ACCIÓN" los 4 botones ("btnConfirmarAprobar", "btnRechazar", "btnDescargarZip", "btnVerDetalle")
  Y "TOTAL" coincide exactamente con la suma de "COSTO MAT" más "COSTO MO"
  Cuando selecciona "EMPRESAS" en "cboSubProyecto", "DOMINION" en "cboEecc" y "AREQUIPA" en "cboJefatura" y pulsa "btnConsultar"
  Entonces la grilla se actualiza con los registros coincidentes habilitando exportación a Excel y CSV.

@HU-FIJ-037 @negative @validation
Escenario: Consulta sin resultados coincidentes para la combinación de filtros ingresada
  Dado que el Gestor TDP se encuentra en "CONFIRMAR COTIZACIÓN"
  Cuando selecciona una combinación de "cboSubProyecto", "cboEecc" y "cboJefatura" sin cotizaciones pendientes y pulsa "btnConsultar"
  Entonces el sistema limpia el cuerpo de "tblConfirmarCotizacion"
  Y muestra el mensaje informativo "MSG-FIJ-793": "No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."

@HU-FIJ-037 @negative @business_rule
Escenario: Bloqueo estricto SoD (SOD-FIJ-001) ante intento de acceso por usuario de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado pertenece a una Empresa Colaboradora con atributo "custom:tipo_actor" igual a "EECC"
  Cuando intenta navegar a la bandeja "CONFIRMAR COTIZACIÓN" o consumir el endpoint de consulta
  Entonces el sistema rechaza el acceso con HTTP 403 Forbidden
  Y despliega el mensaje oficial "MSG-FIJ-792".

@HU-FIJ-037 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando la cola PDT CONFIRMACIÓN
  Dado que el Gestor TDP digitó "CL-487642" en "txtBuscarRegistros" acotando visualmente la grilla
  Cuando limpia el texto ingresado en "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
  Entonces la grilla restaura inmediatamente todos los registros obtenidos en la consulta vigente sin alterar ningún estado.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Carga inicial automática y consulta paginada $< 300\text{ ms}$ en $p95$ (Aurora Reader Endpoint con índice parcial); exportación `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$ en streaming.
* **Seguridad CoE:** Enforcing SoD en servidor (`custom:tipo_actor == "TDP"` + scope `fija:cotizacion_sisego:validate`), cabeceras HTTP de seguridad (`HSTS`, `CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: sameorigin`), neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`) y errores estándar RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con evidencia real (`assets/Filtros%20y%20grilla%20principal.png`), flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-019` y mensajes `MSG-FIJ-791` a `MSG-FIJ-793` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, prueba de bloqueo SoD EECC (HTTP 403) aprobada, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
