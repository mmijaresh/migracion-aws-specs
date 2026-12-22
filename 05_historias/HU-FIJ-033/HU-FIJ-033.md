---
id: "HU-FIJ-033"
title: "Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 15+"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
---

# HU-FIJ-033 — Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md)  
> **Documentos Relacionados:** [HU-FIJ-033-funcional.md](HU-FIJ-033-funcional.md) | [HU-FIJ-033-tecnica.md](HU-FIJ-033-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`) como actor responsable principal, o Gestor de Integratel (TDP — `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TI_SOPORTE`) en rol de seguimiento,
* **Quiero:** Consultar y filtrar los estudios/proyectos Sisegos en la bandeja `COTIZACIÓN INDIVIDUAL` mediante los 5 filtros superiores literales (`SUB PROYECTO` limitado exclusivamente a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN` [`PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`], `EECC`, `JEFATURA` y `STATUS BANDEJA CONFIRMACIÓN`) accionando `CONSULTAR`, visualizar la grilla paginada de 19 columnas (`15 Filas` por defecto, `30`, `45`, `Todo`) con buscador rápido `"Buscar registros..."`, impresión, pantalla completa y exportación `.csv`/`.xlsx`, identificar acciones contextuales en la columna `ACCIÓN` (acceso al formulario de cotización individual en `PDT COTIZACIÓN`, ausencia de edición en `PDT CONFIRMACIÓN` / `PDT APROBACIÓN`, o detalle de usuario/fecha/observación ante rechazo interno) y monitorear el avance post-confirmación hacia `PDT APROBACIÓN` y Web Smart,
* **Para:** Gestionar oportunamente la cartera de Sisegos pendientes de cotización, auditar las observaciones de rechazo emitidas por el Gestor TDP en la *Bandeja Validación Cotización Sisegos* y dar trazabilidad integral hasta la aprobación externa con generación de ItemPlan.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Integridad]: El acceso exige sesión activa y scope autorizado (`fija:cotizacion_sisego:write` para EECC o `fija:cotizacion_sisego:read` para TDP). Los códigos `CODIGO` (`CL-XXXXXX`) y `SISEGO` son inmutables. En caso de sesión caducada retornar `MSG-FIJ-761`; sin permisos retornar `MSG-FIJ-762`.
* `RN-GLO-002` [Seguridad / SoD]: La EECC consulta exclusivamente sus registros asignados y accede al formulario de cotización únicamente en `PDT COTIZACIÓN`; el Gestor TDP accede en modo seguimiento, ejecutando el dictamen vinculante (confirmar o rechazar) únicamente en la *Bandeja Validación Cotización Sisegos* (`/getBandejaValidCotizacion`).
* `RN-FIJ-001` [Transición / Negocio]: La pantalla inicia mostrando únicamente el panel de 5 filtros sin precarga de tabla hasta accionar `CONSULTAR`. El control de edición (`btnEditarCotizacion`) aparece solo en `PDT COTIZACIÓN` (para EECC). En `PDT CONFIRMACIÓN` desaparece la edición y `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías hasta la atención del Gestor TDP. Tras confirmación TDP pasan a `Aprobado en Bandeja de Confirmación`, fecha/usuario poblados y estado `PDT APROBACIÓN` (admitiendo también registros procesados por `BANDEJA ROBOT` / `ROBOT COTIZACION`).
* `RN-FIJ-017` [Seguridad / Validación]: El filtro `SUB PROYECTO` admite exclusivamente 3 opciones (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`) y `SITUACIÓN` exactamente 3 (`PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`). En sesiones EECC (`custom:tipo_actor == "EECC"`), el backend impone `eeccId = custom:eecc_id` aislando estrictamente la cartera.
* `RN-FIJ-026` [Auditoría / Negocio]: Cuando una cotización fue rechazada en la *Bandeja Validación Cotización Sisegos*, `BAND. CONFIRMACIÓN` exhibe `Rechazado en Bandeja de Confirmación` y la columna `ACCIÓN` despliega el usuario, fecha y observación registrados por el Gestor TDP.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:cotizacion_sisego:write` (EECC — perfil `TERRITORIO_INGENIERIA_CONTRATAS`) o `SCOPE_fija:cotizacion_sisego:read` / `SCOPE_fija:admin:soporte` (TDP).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`EECC` | `TDP`), `custom:eecc_id` (enforced en servidor para EECC) y `custom:jefaturas_permitidas`.
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/individual/catalogos` — Carga de 5 catálogos de filtros (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-sisego/individual` — Consulta paginada de las 19 columnas (`200 OK`, `400`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-sisego/individual/{codigoCl}/resumen` — Inspección rápida informativa desde `CODIGO` / `SISEGO` (`200 OK`, `403`, `404`).
  * `GET /api/v1/fija/cotizaciones-sisego/individual/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada (`200 OK`, `400`, `403`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_sisego`, `fija.cotizacion_sisego_validacion_log`, `fija.empresacolab`, `fija.central_mdf` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint).
* **Eventos Asíncronos (Amazon MSK):** No publica eventos de mutación; consulta proyecciones alimentadas por `fija.cotizacion.sisego-enviada.v1`, `fija.cotizacion.sisego-validada.v1` y `fija.websmart.sisego-respuesta.v1`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-033 @smoke @happy_path
Escenario: Consulta multicriterio en COTIZACIÓN INDIVIDUAL con 5 filtros y grilla de 19 columnas
  Dado que un usuario EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" accede a "COTIZACIÓN INDIVIDUAL"
  Entonces visualiza inicialmente únicamente los 5 filtros superiores y el botón "CONSULTAR" sin tabla precargada
  Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion" y pulsa "CONSULTAR" ("btnConsultar")
  Entonces el sistema despliega "tblCotizacionIndividual" con las 19 columnas exactas y "cboPaginacion" en "15 Filas"
  Y muestra únicamente registros asignados a su empresa colaboradora con "COSTO MAT" y "COSTO MO" en 0 y el control de edición ("btnEditarCotizacion") habilitado en "ACCIÓN".

@HU-FIJ-033 @happy_path @tracking
Escenario: Seguimiento post-confirmación del Gestor TDP y visualización de rechazo interno
  Dado que un Sisego fue confirmado por el Gestor TDP en la Bandeja Validación Cotización Sisegos
  Cuando el usuario consulta dicho registro en "COTIZACIÓN INDIVIDUAL"
  Entonces "BAND. CONFIRMACIÓN" muestra "Aprobado en Bandeja de Confirmación", "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN" figuran actualizadas y "ESTADO" muestra "PDT APROBACIÓN" sin botón de edición
  Y para un registro rechazado en dicha bandeja, "BAND. CONFIRMACIÓN" muestra "Rechazado en Bandeja de Confirmación" y "ACCIÓN" exhibe usuario, fecha y observación del Gestor TDP.

@HU-FIJ-033 @negative @validation
Escenario: Consulta sin coincidencias y restricción de opciones cerradas en filtros
  Dado que el usuario accede a "COTIZACIÓN INDIVIDUAL"
  Entonces "cboSubProyecto" presenta exclusivamente "EMPRESAS", "NEGOCIO" y "MAYORISTA" y "cboSituacion" presenta exclusivamente "PDT COTIZACIÓN", "PDT APROBACIÓN" y "PDT CONFIRMACIÓN"
  Cuando ejecuta una combinación sin resultados y acciona "btnConsultar"
  Entonces el sistema limpia "tblCotizacionIndividual" y despliega el mensaje "MSG-FIJ-763".

@HU-FIJ-033 @negative @security
Escenario: Bloqueo de acceso sin scope autorizado o intento de consulta cruzada EECC
  Dado que un usuario autenticado carece de los scopes "fija:cotizacion_sisego:write" y "fija:cotizacion_sisego:read"
  Cuando intenta acceder a la bandeja o invocar el endpoint de consulta
  Entonces el sistema rechaza la operación con HTTP 403 Forbidden y despliega "MSG-FIJ-762".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta paginada $< 300\text{ ms}$ en $p95$ (Aurora Reader); exportación `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$ en streaming.
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` en servidor contra ataques IDOR; neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); errores en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con las 3 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-017`, `RN-FIJ-026` y mensajes `MSG-FIJ-761` a `MSG-FIJ-763` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
