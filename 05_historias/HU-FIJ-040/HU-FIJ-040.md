---
id: "HU-FIJ-040"
title: "Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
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

# HU-FIJ-040 — Consulta de Vista Dual con 4 Filtros, Grilla de 16 Columnas y Exportación en Registrar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-040-funcional.md](HU-FIJ-040-funcional.md) | [HU-FIJ-040-tecnica.md](HU-FIJ-040-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 14 perfiles autorizados: `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Acceder sobre la misma ruta compartida de `REGISTRAR COTIZACIÓN` bajo arquitectura de **vista dual dinámica (TDP vs. EECC)**, filtrar los expedientes en `Pre Registro` mediante los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto`) accionando `Buscar`, visualizar las 16 columnas exactas adaptando dinámicamente la visibilidad de filas y de los controles en `ENVIAR`, `ACCIÓN` y `ENVIAR EECC` según el perfil autenticado y la etapa (1 a 4, incluyendo registros ya `APROBADO`), y operar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)`,
* **Para:** Supervisar y gestionar sobre una única consola unificada la cartera de ItemPlan pendientes de cotización de red, respetando la segregación de custodia entre Integratel y la Empresa Colaboradora en cada etapa del flujo.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: Acceso sobre ruta compartida para los 14 perfiles TDP (`fija:registro_cotizacion_red:write` o `fija:admin:soporte`) y el perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS` con `fija:eecc_registro_cotizacion_red:write`), adaptando visibilidad y controles según `custom:tipo_actor` y aislando la cartera de EECC por `custom:eecc_id`. Ante sesión caducada retornar `MSG-GLO-001`; ante falta de privilegios retornar `MSG-GLO-002`.
* `RN-GLO-002` [Auditoría]: Habilita acceso permanente al historial de movimientos (`HU-FIJ-303`) desde la columna `HISTORIAL` en todas las etapas para ambos perfiles.
* `RN-FIJ-001` [Negocio / Visibilidad]: Solo ingresan obras en `ESTADO PLAN = Pre Registro`. La Etapa 1 (`SIN EVIDENCIA` sin derivar) es invisible para EECC; la Etapa 4 (`PENDIENTE DE APROBACIÓN`) desaparece de la grilla de vista TDP al viajar automáticamente hacia *Validar Cotización Red* (`/valCoti`), permaneciendo consultable para la EECC. Los registros en `Pre Registro` con situación `APROBADO` exhiben acceso a evidencia en `ENVIAR`, `ACCIÓN` vacía, `HISTORIAL` habilitado y `ENVIAR EECC` vacía.
* `RN-FIJ-002` [Seguridad / SoD]: En `REGISTRAR COTIZACIÓN`, el Gestor TDP puede visualizar registros `CON EVIDENCIA` y descargar el archivo adjunto, pero **nunca** puede aprobar, devolver ni rechazar cotizaciones desde esta consola (la validación corresponde exclusivamente a *Validar Cotización Red*).
* `RN-COT-01` [Integridad]: Todo expediente nuevo inicia en `SITUACIÓN. = SIN EVIDENCIA`, pudiendo presentar `MONTO MO`, `MONTO MAT` y `TOTAL` inicialmente vacíos, en `0.00` o con un `MONTO MO` referencial heredado del subproyecto (ej. `1,500.00`, `1,140.00`); al cotizarse cumple estrictamente `TOTAL = MONTO MO + MONTO MAT`.
* `RN-COT-02` [Seguridad / Transición]: El control `ENVIAR EECC` (`btnEnviarEecc`) es exclusivo del Gestor TDP únicamente en Etapa 1 (no derivado). Tras derivar a la contrata (Etapa 2), TDP visualiza el texto literal `EECC` en `ENVIAR` y `ACCIÓN` (sin edición) y el botón desaparece; en vista EECC la columna `ENVIAR EECC` mantiene su encabezado con todas sus celdas vacías.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:registro_cotizacion_red:write` / `SCOPE_fija:admin:soporte` (TDP — 14 perfiles) o `SCOPE_fija:eecc_registro_cotizacion_red:write` (EECC — perfil `TERRITORIO_INGENIERIA_CONTRATAS`).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (obligatorio e impuesto en servidor cuando `custom:tipo_actor == "EECC"`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/registro/catalogos` — Carga de catálogos de filtros (`EECC`, `Proyecto` y `SubProyecto` en cascada) (`200 OK`, `401`, `403`).
  * `GET /api/v1/fija/cotizaciones-red/registro` — Consulta dual paginada de las 16 columnas con visibilidad por etapa y banderas derivadas (`200 OK`, `400`, `401`, `403`, `500`).
  * `GET /api/v1/fija/cotizaciones-red/registro/{itemplan}/evidencia` — Emisión de URL prefirmada S3 de descarga segura para evidencias en `CON EVIDENCIA`, `PENDIENTE DE APROBACIÓN` o `APROBADO` (`200 OK`, `401`, `403`, `404`).
  * `GET /api/v1/fija/cotizaciones-red/registro/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada respetando las reglas de visibilidad dual (`200 OK`, `400`, `401`, `403`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.planobra`, `fija.cotizacion_red`, `fija.log_cotizacion_red`, `fija.proyecto`, `fija.subproyecto`, `fija.empresacolab` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint).
* **Eventos Asíncronos (Amazon MSK):** Esta historia de consulta no publica eventos de mutación; refleja proyecciones alimentadas por `telecom.fija.cotizacion-red.derivada-eecc.v1` (`HU-FIJ-301`), `telecom.fija.cotizacion-red.registrada.v1` (`HU-FIJ-300`), `telecom.fija.cotizacion-red.enviada-validacion.v1` (`HU-FIJ-302`) y `telecom.fija.cotizacion-red.validada.v1`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-040 @smoke @happy_path
Escenario: Consulta de vista dual sobre la misma ruta mostrando 16 columnas y controles diferenciados por rol
  Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" ingresa a "REGISTRAR COTIZACIÓN"
  Cuando aplica los filtros "txtItemplan", "cboEecc", "cboProyecto" o "cboSubProyecto" y pulsa "btnBuscar" ("Buscar")
  Entonces el sistema despliega "tblRegistroCotizacionRed" con exactamente 16 columnas y "cboPaginacion" en "15 Registros"
  Y en Etapa 1 ("SIN EVIDENCIA" sin derivar) muestra "ENVIAR" vacía, control de edición en "ACCIÓN" y botón "Enviar a EECC" en "ENVIAR EECC"
  Y en la vista de un usuario EECC dicho ItemPlan de Etapa 1 no aparece listado hasta ser derivado.

@HU-FIJ-040 @negative @validation
Escenario: Consulta con filtro ItemPlan inexistente y preservación de barra utilitaria
  Dado que el usuario ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
  Entonces la grilla se limpia mostrando 0 registros en el contador de pie
  Y mantiene operativos los 4 filtros superiores para una nueva consulta.

@HU-FIJ-040 @negative @business_rule
Escenario: Visibilidad post-derivación (Etapa 2), prohibición de validación TDP en Etapa 3 y retiro en Etapa 4
  Dado que un ItemPlan fue derivado a la EECC (Etapa 2)
  Entonces en vista TDP las columnas "ENVIAR" y "ACCIÓN" muestran texto "EECC" (sin control de edición) y desaparece el botón de "ENVIAR EECC"
  Y en vista EECC aparece el registro con edición habilitada en "ACCIÓN" y todas las celdas de "ENVIAR EECC" vacías
  Y cuando pasa a Etapa 4 ("PENDIENTE DE APROBACIÓN"), el registro desaparece de la grilla de vista TDP al viajar a "Validar Cotización Red".

@HU-FIJ-040 @alternative @cancel
Escenario: Limpieza del buscador rápido interno y cambio de paginación sin mutar expedientes
  Dado que el usuario filtró localmente la grilla con "txtBuscarRegistros"
  Cuando borra el texto ingresado o cambia "cboPaginacion" a "30" registros
  Entonces la tabla restaura inmediatamente el total de registros obtenidos sin ejecutar escrituras en servidor.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta paginada $< 300\text{ ms}$ en $p95$ (Aurora PostgreSQL Reader); exportación `.xlsx`/`.csv` de hasta 10,000 filas $< 4\text{ s}$ en streaming.
* **Seguridad CoE:** Enforcing ABAC de `custom:tipo_actor` y `custom:eecc_id` en backend contra IDOR; neutralización contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); descarga de evidencias mediante Presigned URL S3 de corta duración (TTL $\le 5\text{ min}$); errores en formato RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con las 5 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-RECOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-01`, `RN-COT-02` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-097` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
