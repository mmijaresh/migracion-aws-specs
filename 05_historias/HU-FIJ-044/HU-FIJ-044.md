---
id: "HU-FIJ-044"
title: "Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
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

# HU-FIJ-044 — Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Documentos Relacionados:** [HU-FIJ-044-funcional.md](HU-FIJ-044-funcional.md) | [HU-FIJ-044-tecnica.md](HU-FIJ-044-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Consultar históricamente todas las cotizaciones de Sisegos en `CONSULTA SISEGO` mediante los **10 filtros literales** (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN` [`VALIDADO`/`RECHAZADO`], `ITEMPLAN`, `Fecha Inicio` y `Fecha Fin`) accionando `Consultar`, visualizar la grilla de **25 columnas** con las cabeceras TO-BE corregidas (`METROS TENDIDO AÉREO` y `METROS TENDIDO SUBTERRÁNEO`) y **sin el ícono AS-IS de lápiz de actualización de EECC**, y operar `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Auditar de extremo a extremo la evolución histórica de las cotizaciones de Sisegos desde su recepción desde Sisego Web / Web Smart hasta su aprobación final con generación de `ITEMPLAN`, asegurando el carácter 100% de solo lectura del módulo en TO-BE.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso exige sesión activa y scope autorizado (`fija:consulta_sisego:read` o `fija:admin:soporte` para TDP; `fija:eecc_consulta_sisego:read` para EECC). Toda la grilla histórica de 25 columnas es estrictamente de solo lectura. Ante sesión caducada retornar `MSG-FIJ-851`; sin autorización retornar `MSG-FIJ-852`.
* `RN-GLO-002` [Seguridad / TO-BE]: Depuración obligatoria TO-BE — se elimina definitivamente el ícono AS-IS de lápiz para actualizar EECC en la columna `ACCIÓN` y queda prohibido exponer cualquier endpoint de mutación o reasignación de EECC desde `CONSULTA SISEGO`.
* `RN-FIJ-001` [Integridad]: La columna `ITEMPLAN` permanece vacía mientras la cotización se encuentre en `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN` o `PDT APROBACIÓN`, poblándose únicamente al alcanzar `APROBADO` en Web Smart.
* `RN-FIJ-017` [Seguridad / ABAC]: En sesiones de Empresa Colaboradora (`custom:tipo_actor == "EECC"`), el sistema restringe obligatoriamente la consulta y exportación a los registros de su propia contrata (`custom:eecc_id`) manteniendo el selector `EECC` fijado en solo lectura.
* `RN-FIJ-019` [Integridad / TO-BE]: La grilla exhibe individualmente los 6 rubros económicos (`COSTO MAT.`, `COSTO MO`, `COSTO DISEÑO`, `COSTO EXP. SEIA`, `COSTO ADICIONAL RURAL`, `COSTO TOTAL`) y corrige las cabeceras ortográficas As-Is `"METREO TENDIDO AEREO"` / `"METREO TENDIDO SUBTERRANEO"` a **`"METROS TENDIDO AÉREO"`** y **`"METROS TENDIDO SUBTERRÁNEO"`** (así como las tildes en `USUARIO ENVÍO COTIZACIÓN` y `FECHA ENVÍO COTIZACIÓN`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_sisego:read` o `SCOPE_fija:admin:soporte` (TDP — 8 perfiles) y `SCOPE_fija:eecc_consulta_sisego:read` (EECC — 1 perfil).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (enforced obligatoriamente en servidor cuando `custom:tipo_actor == "EECC"`).
  * **Garantía Solo Lectura TO-BE (`RN-GLO-002`):** No se expone ningún endpoint `PUT`/`PATCH`/`POST` de actualización de EECC en el controlador de consulta histórica.
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/catalogos` — Carga de catálogos de filtros (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-sisego/consulta` — Consulta histórica multicriterio paginada de las 25 columnas (`200 OK`, `400` con `MSG-FIJ-854`, `401` con `MSG-FIJ-851`, `403` con `MSG-FIJ-852`).
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/export?format=XLSX|CSV` — Exportación tabular streaming UTF-8 sanitizada (`200 OK`, `400`, `403`, `500` con `MSG-FIJ-856`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_sisego`, `fija.planobra`, `fija.empresacolab`, `fija.subproyecto` (consultas `@Transactional(readOnly = true)` enrutadas a Amazon Aurora PostgreSQL Reader Endpoint).
* **Eventos Asíncronos (Amazon MSK):** No publica eventos de mutación; consulta proyecciones históricas alimentadas por `fija.websmart.sisego-solicitado.v1`, `fija.cotizacion.sisego-enviada.v1`, `fija.cotizacion.sisego-validada.v1` y `fija.websmart.sisego-respuesta.v1`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-044 @smoke @happy_path
Escenario: Consulta histórica con 10 filtros, 25 columnas corregidas y sin botón de editar EECC
  Dado que un Gestor TDP o usuario EECC con scope autorizado accede a "CONSULTA SISEGO"
  Cuando selecciona "APROBADOS" en "cboSituacion", "VALIDADO" en "cboStatusBandejaConfirmacion" y un rango válido en "dtpFechaInicio" / "dtpFechaFin" y pulsa "btnConsultar"
  Entonces "tblConsultaSisego" despliega 25 columnas paginadas en "15 Registros" por defecto
  Y presenta las cabeceras corregidas "METROS TENDIDO AÉREO" y "METROS TENDIDO SUBTERRÁNEO"
  Y en la columna "ACCIÓN" no renderiza ningún ícono de lápiz para actualizar EECC.

@HU-FIJ-044 @negative @validation
Escenario: Bloqueo de búsqueda cuando Fecha Inicio supera a Fecha Fin o consulta sin coincidencias
  Dado que el usuario ingresa en "dtpFechaInicio" una fecha mayor a "dtpFechaFin"
  Cuando acciona "btnConsultar"
  Entonces el sistema bloquea la consulta y muestra "MSG-FIJ-854": "La Fecha Inicio no puede ser mayor a la Fecha Fin."
  Y si los filtros válidos no arrojan registros muestra "MSG-FIJ-853".

@HU-FIJ-044 @negative @business_rule
Escenario: Aislamiento ABAC por EECC y rechazo de acceso sin scope autorizado
  Dado que un usuario EECC consulta "CONSULTA SISEGO"
  Entonces "cboEecc" permanece restringido a su propia empresa y solo visualiza sus cotizaciones
  Y un usuario sin scopes "fija:consulta_sisego:read" ni "fija:eecc_consulta_sisego:read" recibe HTTP 403 ("MSG-FIJ-852").

@HU-FIJ-044 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando el conjunto histórico consultado
  Dado que el usuario filtró localmente la tabla mediante "txtBuscarRegistros"
  Cuando limpia el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "45" registros
  Entonces la grilla restaura todos los registros obtenidos manteniendo la consola estrictamente en solo lectura.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta histórica paginada $< 300\text{ ms}$ en $p95$ sobre Aurora Reader Endpoint; exportación streaming `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$.
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` en backend contra IDOR; eliminación completa de endpoints de mutación de EECC; neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); respuestas de error RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-FIJ-044-input.md` contrastado con las 3 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-017`, `RN-FIJ-019` y mensajes `MSG-FIJ-851` a `MSG-FIJ-854`, `MSG-FIJ-856` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, ausencia verificada de edición de EECC en UI y API, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
