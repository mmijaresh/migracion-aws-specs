---
id: "HU-FIJ-042"
title: "Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-04"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "AWS S3"
---

# HU-FIJ-042 — Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-042-funcional.md](HU-FIJ-042-funcional.md) | [HU-FIJ-042-tecnica.md](HU-FIJ-042-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP) autorizado (`DESPLIEGUE_APAGADOS_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_VERTICAL_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `SEGOPE_SOD_ANALISTA`),
* **Quiero:** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACION` (con carga inicial automática de cotizaciones pendientes), filtrar las cotizaciones enviadas por las Empresas Colaboradoras mediante los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto` dependiente) accionando `Buscar`, visualizar la grilla de 14 columnas incorporando explícitamente los encabezados TO-BE **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14) junto con `USUARIO ENVIO` y `FECHA ENVIO` exactos de la EECC, y operar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries` / `Ningún dato disponible en esta tabla`, impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)`,
* **Para:** Centralizar, priorizar y auditar con segregación estricta de funciones (bloqueando todo acceso EECC) las cotizaciones de Red Fija pendientes de dictamen técnico-presupuestal, asegurando trazabilidad exacta del usuario y fecha de envío.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso a `VALIDAR COTIZACION` exige sesión activa, atributo `custom:tipo_actor == "TDP"` y scope autorizado (`fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit`). Todo perfil de Empresa Colaboradora (`EECC`) queda bloqueado inmediatamente con HTTP `403` (`MSG-FIJ-842`); una sesión caducada retorna HTTP `401` (`MSG-FIJ-841`).
* `RN-GLO-002` [Auditoría / Integridad]: La grilla exhibe de forma inmutable en `USUARIO ENVIO` y `FECHA ENVIO` (`DD/MM/YYYY`) la autoría exacta de la EECC remitente, manteniendo consistencia SSOT íntegra con `Historial de acciones` y con `Consulta Cotización Red`.
* `RN-FIJ-001` [Negocio / Ciclo de Vida]: La bandeja lista exclusivamente obras de Red Fija (excluyendo proyectos `MAYORISTA`) en estado `Pre Registro` cuya cotización fue enviada formalmente desde `REGISTRAR COTIZACION` (`HU-FIJ-302`) y permanece pendiente de dictamen. Cualquier expediente devuelto, aprobado o rechazado se retira de inmediato de esta vista.
* `RN-VAL-04` [Usabilidad / Estandarización TO-BE]: La grilla de 14 columnas normaliza explícitamente los encabezados TO-BE **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14) —ausentes en As-Is— y suprime el punto final de `FECHA ENVIO.` y `USUARIO ENVIO.`, garantizando claridad operativa y trazabilidad antes del dictamen.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC Exclusivo TDP):**
  * Scopes requeridos: `SCOPE_fija:validar_cotizacion_red:write`, `SCOPE_fija:admin:soporte` o `SCOPE_fija:sod_validar_cotizacion:audit` (17 perfiles TDP SSOT; 0 perfiles EECC).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (rechazo determinístico HTTP `403` si `custom:tipo_actor == "EECC"`).
  * Bandera derivada en DTO: `puedeDictaminar = hasAnyScope('fija:validar_cotizacion_red:write', 'fija:admin:soporte')` (oculta controles mutacionales de `ACCIONES` a perfiles de solo auditoría SoD).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/validacion/catalogos` — Carga de catálogos iniciales (`EECC`, `Proyectos` no mayoristas) (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` — Carga dependiente en cascada de subproyectos activos asociados al proyecto elegido (`200 OK`, `401`, `403`, `404`).
  * `GET /api/v1/fija/cotizaciones-red/validacion` — Carga inicial automática y consulta paginada de las 14 columnas (`200 OK`, `400`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-red/validacion/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada contra *Formula Injection* (`200 OK`, `400`, `401`, `403`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.planobra`, `fija.cotizacion_red`, `fija.log_cotizacion_red`, `fija.proyecto`, `fija.subproyecto`, `fija.empresacolab` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint).
* **Eventos Asíncronos (Amazon MSK):** Esta historia de consulta **no publica eventos de mutación**; consume/refleja el estado actualizado por `telecom.fija.cotizacion-red.enviada-validacion.v1` (`HU-FIJ-302`) y los dictámenes de retiro `telecom.fija.cotizacion-red.validada.v1` (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-042 @smoke @happy_path
Escenario: Carga inicial automática, cascada Proyecto -> SubProyecto y grilla de 14 columnas con encabezados TO-BE
  Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_red:write" accede a "VALIDAR COTIZACION"
  Entonces la grilla "tblValidarCotizacionRed" carga automáticamente las cotizaciones pendientes en "Pre Registro" paginadas en "15 Registros"
  Cuando selecciona un proyecto en "cboProyecto"
  Entonces "cboSubProyecto" lista dinámicamente únicamente los subproyectos asociados a ese proyecto
  Cuando pulsa "btnBuscar" ("Buscar")
  Entonces "tblValidarCotizacionRed" despliega exactamente 14 columnas incluyendo "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 14)
  Y muestra "USUARIO ENVIO" (EECC), "FECHA ENVIO" ("DD/MM/YYYY") y montos formateados ("MONTO TOTAL = MONTO MO + MONTO MAT") junto con impresión, Full Screen, Excel y CSV.

@HU-FIJ-042 @negative @validation
Escenario: Visualización de estado vacío cuando los filtros no arrojan coincidencias
  Dado que el Gestor TDP ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
  Entonces la grilla despliega el texto literal "Ningún dato disponible en esta tabla" y el pie en 0 registros.

@HU-FIJ-042 @negative @business_rule
Escenario: Bloqueo absoluto de acceso para usuarios de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
  Cuando intenta ingresar a "VALIDAR COTIZACION" o invocar el endpoint de consulta
  Entonces el sistema deniega el acceso con HTTP 403 Forbidden y despliega "MSG-FIJ-842".

@HU-FIJ-042 @alternative @cancel
Escenario: Limpieza del buscador rápido interno y cambio de paginación restaurando los registros pendientes
  Dado que el Gestor TDP filtró visualmente la tabla escribiendo en "txtBuscarRegistros"
  Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
  Entonces la tabla restaura inmediatamente todos los expedientes pendientes sin alterar su estado.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de carga inicial y consulta paginada $< 300\text{ ms}$ en $p95$ (Aurora Reader); cascada de subproyectos $< 150\text{ ms}$ en $p95$; exportación `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$ en streaming.
* **Seguridad CoE:** Enforcing ABAC estricto (`custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"`) en API Gateway y Spring Security; restricción SoD de controles de acción para `SEGOPE_SOD_ANALISTA`; neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); errores RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con la evidencia visual real (`assets/Filtros y grilla principal.png`), flujo `FL-FIJ-RT-VALCOTI` en estado `APROBADO`, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-VAL-04` y mensajes `MSG-FIJ-841`, `MSG-FIJ-842` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
