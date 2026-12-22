---
id: "HU-FIJ-303"
title: "Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "AWS S3"
---

# HU-FIJ-303 — Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) | **Subflujo:** [`FL-FIJ-SUB-040-05`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md)  
> **Documentos Relacionados:** [HU-FIJ-303-funcional.md](HU-FIJ-303-funcional.md) | [HU-FIJ-303-tecnica.md](HU-FIJ-303-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 14 perfiles SSOT del módulo `REGISTRAR COTIZACION`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde la acción de historial de la columna `HISTORIAL` de `REGISTRAR COTIZACION` el modal de solo lectura titulado **`Historial de acciones`** con control de cierre `X` y sus **4 columnas exactas** (`FECHA` en formato 24h `dd/mm/aaaa hh:mm:ss`, `USUARIO`, `ACCION` / `ACCIÓN` y `COMENTARIO`), homologado con `Consulta Cotización Red` (`HU-FIJ-299`) e incorporando el nuevo evento TO-BE **`COTIZADO`** generado al guardar la cotización (`HU-FIJ-300`),
* **Para:** Auditar directamente desde la consola de registro la secuencia cronológica de derivaciones (`ENVIO A EECC`), actualizaciones de montos (`ACTUALIZACION DE MONTO`), guardados de cotización (`COTIZADO` en TO-BE) y motivos de devolución mientras el ItemPlan permanece vigente en `/reCoti`.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / ABAC]: El acceso exige token JWT válido con scope autorizado del módulo (`fija:registro_cotizacion_red:write` o `fija:admin:soporte` para TDP; `fija:eecc_registro_cotizacion_red:write` para EECC). Para usuarios EECC el servidor valida estrictamente que el ItemPlan consultado pertenezca a `custom:eecc_id`. Ante sesión expirada retornar `MSG-GLO-001` (`401`); ante falta de privilegios o intento cruzado retornar `MSG-GLO-002` (`403`).
* `RN-GLO-002` [Auditoría / TO-BE]: Expone de forma inmutable y solo lectura todos los eventos cronológicos del ciclo mientras el ItemPlan permanece en `/reCoti` (`ACTUALIZACION DE MONTO`, `ENVIO A EECC`, `COTIZADO` al guardar en Etapa 3, `DEVOLUCION DE COTIZACION` y `APROBACION DE COTIZACION`), ordenados descendentemente en formato 24h `dd/mm/aaaa hh:mm:ss` y homologados con `Consulta Cotización Red` (`HU-FIJ-299`, donde se auditan también `ENVIO DE COTIZACION` y los movimientos posteriores tras salir la obra de `/reCoti`). Ante error de comunicación al consultar la bitácora notificar `MSG-FIJ-076`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos en `/reCoti`: `SCOPE_fija:registro_cotizacion_red:write`, `SCOPE_fija:admin:soporte` (TDP — 14 perfiles) o `SCOPE_fija:eecc_registro_cotizacion_red:write` (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`). El endpoint compartido admite también los scopes de lectura de `Consulta Cotización Red` (`HU-FIJ-299`).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (enforced en servidor contra `fija.cotizacion_red.id_empresa_colab` para usuarios EECC).
* **Endpoint API (OpenAPI 3.0 — Homologado con `HU-FIJ-299`):**
  * `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` — Consulta inmutable cronológica descendente de las 4 columnas (`fecha`, `usuario`, `accion`, `comentario`) sobre Aurora PostgreSQL Reader (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_red`, `fija.log_cotizacion_red` (incluyendo evento `COTIZADO` TO-BE en el catálogo `CHECK`), `fija.planobra` y `fija.empresacolab`, con índice compuesto `idx_log_cot_red_itemplan_fecha_desc (itemplan, fecha_accion DESC, id_log DESC)` bajo `@Transactional(readOnly = true)`.
* **Eventos Asíncronos (Amazon MSK):** Operación 100% de solo lectura; **no publica eventos de mutación**. Consulta el historial alimentado por las transacciones y eventos `telecom.fija.cotizacion-red.eventos.v1` (`com.telecom.fija.cotizacion_red.cotizado`, derivación `ENVIO A EECC`, `ACTUALIZACION DE MONTO` y dictámenes de validación).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-303 @smoke @happy_path
Escenario: Visualización exitosa del modal Historial de acciones con sus 4 columnas homologadas
  Dado que un Gestor TDP o usuario EECC visualiza un ItemPlan vigente en "REGISTRAR COTIZACION"
  Cuando pulsa "btnVerHistorial" en la columna "HISTORIAL"
  Entonces se abre "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X"
  Y despliega "tblHistorialAcciones" con las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
  Y muestra los eventos vigentes ("ACTUALIZACION DE MONTO", "ENVIO A EECC" y "COTIZADO" en TO-BE) ordenados descendentemente en formato 24h "dd/mm/aaaa hh:mm:ss".

@HU-FIJ-303 @negative @validation
Escenario: Notificación controlada ante error de comunicación al recuperar el historial
  Dado que ocurre un error técnico al consultar la bitácora del ItemPlan
  Cuando el usuario pulsa "btnVerHistorial"
  Entonces el sistema notifica "MSG-FIJ-076": "No se pudo obtener el historial." sin bloquear la grilla principal.

@HU-FIJ-303 @negative @business_rule
Escenario: Bloqueo de consulta de historial de un ItemPlan asignado a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el historial de un ItemPlan perteneciente a otra contrata
  Cuando el servidor evalúa el claim "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-303 @alternative @cancel
Escenario: Cierre del modal Historial de acciones preservando la grilla de registro
  Dado que el usuario tiene abierto "mdlHistorialAcciones"
  Cuando pulsa el control "X" ("btnCerrarHistorial")
  Entonces el modal se cierra sin ejecutar cambios en servidor y mantiene intactos los filtros activos de la grilla.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` $< 250\text{ ms}$ en $p95$ ejecutado sobre Aurora PostgreSQL Reader Endpoint.
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` en servidor previniendo lectura cruzada (IDOR) sobre `{itemplan}`; validación estricta de formato de `itemplan`; errores normalizados en RFC 7807 (`application/problem+json`); modal Angular `MatDialog` compartido con `HU-FIJ-299` sin mutación de estado.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-FIJ-303-input.md` contrastado con evidencia real (`assets/Historial de acciones.png`), flujo `FL-FIJ-RT-RECOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-076` validados contra SSOT.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI homologado con `HU-FIJ-299`, pruebas ABAC anti-IDOR aprobadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
