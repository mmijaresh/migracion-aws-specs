---
id: "HU-FIJ-039"
title: "Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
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

# HU-FIJ-039 — Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-BANDEJACOTIZACIONRED`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-039-funcional.md](HU-FIJ-039-funcional.md) | [HU-FIJ-039-tecnica.md](HU-FIJ-039-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) en consulta transversal, o Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`) en consulta acotada a su contrata,
* **Quiero:** Ingresar a la bandeja de solo lectura `BANDEJA CONSULTA COTIZACION DE RED` con carga inicial automática sobre el rango de fechas preestablecido (`FECHA INICIO` y `FECHA FIN`), aplicar los 7 filtros literales (incluyendo la cascada `PROYECTO` → `SUBPROYECTO` y las 6 opciones exactas de `SITUACIÓN`) mediante `CONSULTAR`, visualizar la grilla de 15 columnas garantizando la corrección TO-BE de **`USUARIO COTIZACION`** (exclusivamente el usuario EECC que envió la cotización), y operar el buscador `"Buscar registros..."`, paginación (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries`, impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Dar visibilidad y trazabilidad integral al ciclo de cotización de red de Planta Fija desde el envío a la EECC hasta su aprobación, devolución o cancelación, diferenciando con precisión `COTIZADO` de `PDT. VALIDAR` y garantizando la atribución exacta de autoría EECC sin riesgo de mutación operativa.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso dual de solo lectura exige sesión autenticada y scope vigente (`fija:consulta_cotizacion_red:read` o `fija:admin:soporte` para perfiles TDP; `fija:eecc_consulta_cotizacion_red:read` para EECC). En sesión caducada retornar `MSG-GLO-001`; sin permisos retornar `MSG-GLO-002`.
* `RN-GLO-002` [Auditoría / Integridad]: Preserva sin alteración la trazabilidad del ciclo de 6 situaciones reflejado en la grilla y en el historial cronológico (`HU-FIJ-299`).
* `RN-FIJ-001` [Negocio / Integridad]: Diferencia explícitamente el estado de cotización (`SITUACIÓN`: `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) respecto al estado operativo general (`ESTADO PLAN`). Separa `COTIZADO` (montos y evidencia registrados por EECC, aún sin envío a validación) de `PDT. VALIDAR` (enviado formalmente a *Validar Cotización Red*).
* `RN-FIJ-002` [Negocio]: En `PDT. COTIZAR` los montos muestran `0.00` o un monto referencial/flash heredado; desde `COTIZADO` en adelante muestran los importes registrados por la EECC (`> 0` o calculados por partidas).
* `RN-FIJ-017` [Seguridad / Bloqueante]: Carácter estrictamente no mutacional; prohíbe cotizar, enviar a validación, aprobar, devolver o rechazar desde esta consola.
* `RN-FIJ-018` [Corrección TO-BE / ABAC]: En sesión EECC (`custom:tipo_actor == "EECC"`) restringe la consulta a `custom:eecc_id`. En el modelo TO-BE, `USUARIO COTIZACION` y `FECHA COTIZACION` se registran exactamente al envío formal de la EECC a validación (`PDT. VALIDAR`) y muestran **exclusivamente al usuario EECC** del último envío efectivo (incluso tras devoluciones `DEVUELTO`), nunca al Gestor TDP; permanecen vacías en `PDT. COTIZAR` y `COTIZADO`.
* `RN-FIJ-019` [Integridad]: La columna `MONTO TOTAL` debe equivaler exactamente a la sumatoria `MONTO MO` + `MONTO MAT` (formato con separador de miles `,` y 2 decimales `.`).
* `RN-FIJ-020` [Validación / UX]: Al ingresar se dispara carga inicial automática por rango de fechas preestablecido (`FECHA INICIO` y `FECHA FIN` no futuras con `MSG-FIJ-065`, y `FECHA INICIO <= FECHA FIN` con `MSG-FIJ-066`). Al cambiar `PROYECTO`, se carga en cascada `SUBPROYECTO` (emitiendo `MSG-FIJ-070` ante fallo).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_cotizacion_red:read` o `SCOPE_fija:admin:soporte` (TDP — 9 perfiles SSOT) y `SCOPE_fija:eecc_consulta_cotizacion_red:read` (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (enforced en servidor para EECC contra IDOR).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/consulta/catalogos` — Catálogos iniciales (6 situaciones, EECC, proyectos y rango de fechas por defecto) (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` — Carga dependiente en cascada de subproyectos por proyecto (`200 OK`, `401`, `403`, `404`, `500` con `MSG-FIJ-070`).
  * `GET /api/v1/fija/cotizaciones-red/consulta` — Consulta paginada de 15 columnas (carga inicial automática y filtros) con resolución TO-BE de `usuarioCotizacion` y `fechaCotizacion` (`200 OK`, `400`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-red/consulta/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada contra *Formula Injection* (`200 OK`, `400`, `401`, `403`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_red`, `fija.log_cotizacion_red`, `fija.planobra`, `fija.proyecto`, `fija.subproyecto`, `fija.empresacolab` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint).
* **Eventos Asíncronos (Amazon MSK):** No publica eventos de mutación; consume/proyecta eventos `fija.cotizacion-red.enviada-validacion.v1` y `fija.cotizacion-red.dictaminada.v1` garantizando inmutabilidad de la autoría EECC en `usuario_cotizacion_eecc` y `fecha_cotizacion_eecc`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-039 @smoke @happy_path
Escenario: Carga inicial automática, cascada PROYECTO -> SUBPROYECTO y grilla de 15 columnas
  Dado que un Gestor TDP o usuario EECC autenticado con scope autorizado ingresa a "BANDEJA CONSULTA COTIZACION DE RED"
  Entonces el sistema carga automáticamente "tblConsultaCotizacionRed" con las 15 columnas exactas para el rango "dtpFechaInicio" y "dtpFechaFin" predeterminado sin pulsar "btnConsultar"
  Cuando selecciona un proyecto en "cboProyecto"
  Entonces "cboSubProyecto" filtra dinámicamente los subproyectos correspondientes a ese proyecto
  Cuando selecciona "PDT. VALIDAR" en "cboSituacion" y pulsa "btnConsultar"
  Entonces la grilla se actualiza paginada en "15 Registros" por defecto mostrando el pie "Showing X to Y of Z entries" y controles de impresión, pantalla completa, Excel y CSV.

@HU-FIJ-039 @happy_path @to_be_fix
Escenario: Corrección TO-BE de USUARIO COTIZACION tras envío inicial y reenvío posterior a devolución
  Dado que un Gestor TDP derivó un ItemPlan a la EECC y posteriormente ejecutó una devolución ("DEVUELTO")
  Cuando un usuario de la EECC vuelve a enviar formalmente la cotización a validación ("PDT. VALIDAR")
  Entonces en "tblConsultaCotizacionRed" la columna "USUARIO COTIZACION" muestra exclusivamente el nombre del usuario de la EECC que ejecutó el envío y nunca al Gestor TDP
  Y "FECHA COTIZACION" refleja la fecha exacta de dicho envío formal.

@HU-FIJ-039 @negative @validation
Escenario: Bloqueo de consulta por rango de fechas inconsistente o fecha futura
  Dado que el usuario ingresa en "dtpFechaInicio" una fecha posterior a "dtpFechaFin"
  Cuando acciona "btnConsultar"
  Entonces el sistema bloquea la petición y muestra el mensaje "MSG-FIJ-066": "La fecha inicio no puede ser mayor a la fecha fin."
  Cuando ingresa una fecha futura en "dtpFechaFin"
  Entonces el sistema emite la advertencia "MSG-FIJ-065": "No se permiten fechas futuras."

@HU-FIJ-039 @negative @business_rule
Escenario: Aislamiento ABAC por Empresa Colaboradora y distinción entre PDT. COTIZAR y COTIZADO
  Dado que un usuario EECC consulta la bandeja
  Entonces "cboEmpresaColaboradora" queda fijado a su propia empresa y solo visualiza sus expedientes
  Y para una fila en "PDT. COTIZAR" la columna "ACCIONES" oculta "btnVerEvidencia" y deja vacías "USUARIO COTIZACION" y "FECHA COTIZACION"
  Y para una fila en "COTIZADO" la columna "ACCIONES" habilita "btnVerEvidencia" aunque aún no haya sido enviada a validación.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta paginada y carga inicial $< 300\text{ ms}$ en $p95$ sobre Aurora Reader; cascada `PROYECTO` → `SUBPROYECTO` $< 150\text{ ms}$ en $p95$; exportación `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$ en streaming.
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` en servidor contra IDOR; neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); manejo de errores bajo RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con las 2 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-BANDEJACOTIZACIONRED` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-065`, `MSG-FIJ-066`, `MSG-FIJ-068`, `MSG-FIJ-070`, `MSG-FIJ-077` verificados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde (incluyendo verificación de corrección TO-BE de `USUARIO COTIZACION`), contrato OpenAPI validado, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
