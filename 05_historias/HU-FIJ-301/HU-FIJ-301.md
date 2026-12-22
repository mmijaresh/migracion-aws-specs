---
id: "HU-FIJ-301"
title: "Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización"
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
  - "RN-FIJ-001"
  - "RN-COT-02"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
---

# HU-FIJ-301 — Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-301-funcional.md](HU-FIJ-301-funcional.md) | [HU-FIJ-301-tecnica.md](HU-FIJ-301-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 14 perfiles autorizados del módulo: `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Accionar de forma exclusiva como Gestor TDP el control `Enviar a EECC` en la columna `ENVIAR EECC` sobre un ItemPlan en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA` y aún no derivado), confirmar la operación en el diálogo `"Esta seguro de enviar la Cotizacion a la contrata?"` (`Si, enviar!` / `Cancel`) y recibir la confirmación `Operación Exitosa` (incorporando el código `ITEMPLAN` en el modelo TO-BE) para transferir la custodia de cotización a la Empresa Colaboradora (EECC) asignada,
* **Para:** Delegar formalmente la formulación presupuestal a la EECC asignada, bloqueando simultáneamente la edición directa para TDP (`ENVIAR` y `ACCIÓN` muestran `EECC` y desaparece el botón `ENVIAR EECC`), habilitando de inmediato la visibilidad y edición del expediente en la bandeja de la contrata y dejando constancia inmutable `ENVIO A EECC` en `"Historial de acciones"`.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: La acción `Enviar a EECC` es estrictamente exclusiva de los 14 perfiles TDP autorizados (`custom:tipo_actor == "TDP"` y scope `fija:registro_cotizacion_red:write` o `fija:admin:soporte`). Toda invocación con sesión expirada retorna `MSG-GLO-001` (`HTTP 401`) y cualquier intento desde un perfil EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) o sin privilegios se bloquea con `MSG-GLO-002` (`HTTP 403`).
* `RN-GLO-002` [Auditoría]: Cada derivación confirmada persiste de forma atómica e inmutable en `"Historial de acciones"` el evento `ENVIO A EECC` con la identidad del Gestor TDP autenticado, fecha/hora exacta y el comentario literal `"Se cambio la cotizacion a EECC."`.
* `RN-FIJ-001` [Transición / Bloqueante]: Solo se permite derivar un ItemPlan que exista en el sistema y permanezca en Etapa 1 (`ESTADO PLAN = Pre Registro`, `SITUACIÓN. = SIN EVIDENCIA`, no derivado previamente). Se bloquea cualquier intento de re-derivación sobre expedientes ya transferidos a EECC (Etapa 2/3/4), en estado `APROBADO` o fuera de `Pre Registro`, retornando `MSG-FIJ-001` (`HTTP 404` / `HTTP 409`).
* `RN-COT-02` [Transición / SoD]: Al confirmar `Si, enviar!`, la custodia pasa de Etapa 1 (TDP) a Etapa 2 (EECC): en la vista TDP desaparecen el control `Enviar a EECC` y el control de edición en `ACCIÓN`, ambas columnas `ENVIAR` y `ACCIÓN` muestran el texto literal `EECC`, y el expediente aparece inmediatamente habilitado en la vista de la EECC asignada para registrar su cotización por partidas y evidencia (`HU-FIJ-300`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scope requerido: `SCOPE_fija:registro_cotizacion_red:write` (o `SCOPE_fija:admin:soporte` para `TI_SOPORTE`).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` (exclusión mandatoria de `EECC`) y `sub` (identidad del Gestor TDP estampada en el asiento `ENVIO A EECC`).
* **Endpoints API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-red/{itemplan}/derivar-eecc` — Ejecuta la transferencia transaccional de custodia Etapa 1 → Etapa 2 (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.planobra`, `fija.cotizacion_red`, `fija.log_cotizacion_red`, `fija.outbox_eventos` y `fija.empresacolab` (transacción `@Transactional` sobre Aurora Writer con bloqueo pesimista `SELECT ... FOR UPDATE` y control optimista `version_lock`).
* **Eventos Asíncronos (Amazon MSK):** Patrón *Transactional Outbox* publicando en el tópico `telecom.fija.cotizacion-red.eventos.v1` el evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.derivada_eecc` (DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-301 @smoke @happy_path
Escenario: Derivación exitosa de ItemPlan a la EECC con confirmación estandarizada TO-BE
  Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" y "custom:tipo_actor" igual a "TDP" visualiza el ItemPlan "26-1384871482" en Etapa 1 ("Pre Registro" y "SIN EVIDENCIA")
  Cuando acciona "btnEnviarEecc" ("Enviar a EECC")
  Entonces se abre "dlgConfirmarDerivacionEecc" con el título "Esta seguro de enviar la Cotizacion a la contrata?" y subtítulo "Recuerde que luego tendra que esperar que la contrata cargue la informacion!"
  Cuando pulsa "btnConfirmarEnviarEecc" ("Si, enviar!")
  Entonces se muestra "dlgDerivacionExitosa" ("Operación Exitosa") incluyendo el código "26-1384871482" (TO-BE)
  Y al pulsar "btnOkDerivacion" ("OK") las columnas "ENVIAR" y "ACCIÓN" muestran texto "EECC", desaparece "btnEnviarEecc"
  Y el ItemPlan queda visible en la vista EECC registrando "ENVIO A EECC" ("Se cambio la cotizacion a EECC.") en el historial.

@HU-FIJ-301 @negative @validation
Escenario: Rechazo de derivación duplicada sobre un ItemPlan ya transferido a EECC
  Dado que el ItemPlan "26-1384871482" ya se encuentra en Etapa 2 bajo custodia EECC
  Cuando se intenta invocar nuevamente la derivación a EECC
  Entonces el backend rechaza la solicitud con HTTP 409 Conflict y "MSG-FIJ-001" manteniendo la custodia vigente sin duplicar registros en historial.

@HU-FIJ-301 @negative @business_rule
Escenario: Bloqueo de derivación a EECC ante intento de invocación por usuario EECC
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta invocar el endpoint de derivación a EECC
  Cuando el servidor valida el token OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-301 @alternative @cancel
Escenario: Cancelación del diálogo de derivación preservando la Etapa 1 para TDP
  Dado que el Gestor TDP abrió "dlgConfirmarDerivacionEecc" sobre "26-1384871482"
  Cuando pulsa "btnCancelarDerivacion" ("Cancel")
  Entonces el diálogo se cierra sin derivar el expediente
  Y el ItemPlan permanece en Etapa 1 con el control de edición en "ACCIÓN" y el botón "btnEnviarEecc" activos.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de la transacción `POST /derivar-eecc` $< 300\text{ ms}$ en $p95$ sobre Amazon Aurora PostgreSQL Writer; prevención de doble envío concurrente mediante bloqueo pesimista `SELECT ... FOR UPDATE` y control de doble clic en frontend.
* **Seguridad CoE:** Enforcing OAuth2 + ABAC (`custom:tipo_actor == "TDP"` y `custom:segmento == "FIJA"`) en servidor bloqueando cualquier invocación directa de usuarios EECC; errores estandarizados en RFC 7807 (`application/problem+json`); trazabilidad con `X-Correlation-Id` y `traceId`.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con las 2 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-RECOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-COT-02` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-001`, `MSG-FIJ-094`, `MSG-FIJ-095`, `MSG-FIJ-097` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, pruebas de concurrencia/idempotencia aprobadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
