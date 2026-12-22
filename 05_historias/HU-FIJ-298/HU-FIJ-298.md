---
id: "HU-FIJ-298"
title: "Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
  - "HU-FIJ-297"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-018"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "AWS S3"
---

# HU-FIJ-298 — Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Documentos Relacionados:** [HU-FIJ-298-funcional.md](HU-FIJ-298-funcional.md) | [HU-FIJ-298-tecnica.md](HU-FIJ-298-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — perfiles oficiales autorizados `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Ejecutar desde la columna `ACCIÓN` de la bandeja `CONFIRMAR COTIZACIÓN` uno de los dos dictámenes excluyentes sobre un Sisego en estado `PDT CONFIRMACIÓN`: (1) **Confirmar / Aprobar** mediante el diálogo `"¿Está seguro de realizar esta acción?"` / `"Al aceptar se enviará la cotización a sisego web."` para remitir la cotización a **Web Smart** (`sisego web`) y actualizar el expediente a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`), o (2) **Rechazar** mediante el diálogo `"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."` ingresando una **`Observación`** obligatoria para ejecutar un **rollback** controlado hacia `PDT COTIZACIÓN` en la *Bandeja Cotización Individual* (`HU-FIJ-033`),
* **Para:** Asegurar que únicamente cotizaciones previamente auditadas y aprobadas por Integratel se transmitan a **Web Smart** con atomicidad transaccional, y permitir que toda cotización observada retorne ágilmente a la Empresa Colaboradora (EECC) con el sustento exacto sin truncar ni cancelar definitivamente el flujo de la obra.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Auditoría]: Exige sesión autenticada vigente y scope autorizado de Gestor TDP (`fija:cotizacion_sisego:validate` o `fija:admin:soporte`), registrando inmutablemente el usuario Gestor TDP, marca temporal y acción ejecutada. Ante sesión expirada retornar `MSG-FIJ-791`.
* `RN-GLO-002` [Seguridad / SoD — `SOD-FIJ-001`]: Exclusión mandatoria de perfiles de Empresas Colaboradoras (EECC). Operación restringida estrictamente a perfiles TDP (`custom:tipo_actor == "TDP"`). Todo intento de acceso no autorizado retorna bloqueo inmediato `MSG-FIJ-792` (`HTTP 403 Forbidden`).
* `RN-FIJ-001` [Transición]: Solo aplica sobre registros vigentes en `PDT CONFIRMACIÓN`. Confirmar transiciona el expediente a `PDT APROBACIÓN` con `BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación`, estampando `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`; rechazar ejecuta rollback `PDT CONFIRMACIÓN` → `PDT COTIZACIÓN` con `BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación` sin cancelar ni truncar la obra.
* `RN-FIJ-002` [Negocio / Bloqueante]: Constituye la compuerta obligatoria previa a **Web Smart**; ninguna cotización individual EECC se transmite hacia `sisego web` sin la confirmación vinculante del Gestor TDP en esta bandeja.
* `RN-FIJ-013` [Integración]: Al accionar `"Aceptar"` en `mdlConfirmarEnvioWebSmart`, el backend envía de forma síncrona la trama técnica y económica confirmada hacia la plataforma externa **Web Smart** (`sisego web`) y notifica `MSG-FIJ-796` al completarse exitosamente.
* `RN-FIJ-018` [Integridad / Bloqueante]: Garantiza atomicidad frente a la integración externa; si **Web Smart** responde con error (`4xx`/`5xx`) o tiempo de espera agotado (*timeout*), el backend ejecuta reversión transaccional inmediata preservando intacto el estado `PDT CONFIRMACIÓN` y notificando `MSG-FIJ-795`.
* `RN-FIJ-026` [Bloqueante / Auditoría]: En el diálogo de rechazo (`mdlRechazarCotizacion`) es obligatorio registrar texto válido (no vacío ni solo espacios) en el campo **`Observación`**; en caso contrario se bloquea el envío con `MSG-FIJ-794`. La observación confirmada se persiste y se expone junto con usuario y fecha del Gestor TDP en la columna `ACCIÓN` de `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`), notificando éxito con `MSG-FIJ-797`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC SoD Exclusivo TDP):**
  * Scopes requeridos: `SCOPE_fija:cotizacion_sisego:validate` (6 perfiles de negocio TDP) o `SCOPE_fija:admin:soporte` (`TI_SOPORTE`).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (identidad del Gestor TDP estampada en auditoría). Exclusión explícita de `EECC` (`SOD-FIJ-001` → HTTP `403` con `MSG-FIJ-792`).
* **Endpoints API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/confirmar` — Confirmación transaccional con transmisión síncrona hacia Web Smart y transición a `PDT APROBACIÓN` (`200 OK` con `MSG-FIJ-796`, `400`, `401`, `403`, `404`, `409`, `502`/`504` con `MSG-FIJ-795`, `500`).
  * `POST /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/rechazar` — Rollback controlado a `PDT COTIZACIÓN` exigiendo `observacion` obligatoria (`200 OK` con `MSG-FIJ-797`, `400` con `MSG-FIJ-794`, `401`, `403`, `404`, `409`, `500`).
* **Modelo Relacional (PostgreSQL Aurora Writer):** Tablas `fija.cotizacion_sisego` (bloqueo pesimista `SELECT ... FOR UPDATE` + control de concurrencia `version`), `fija.cotizacion_sisego_validacion_log` (bitácora inmutable de dictámenes y observaciones), `fija.cotizacion_sisego_websmart_log` (auditoría de tramas y respuestas de Web Smart en transacción `REQUIRES_NEW`) y `fija.outbox_eventos` (patrón *Transactional Outbox*).
* **Eventos Asíncronos (Amazon MSK):** Tópico `telecom.fija.cotizacion-sisego-validada.v1` (DLT `telecom.fija.cotizacion-sisego-validada.v1.dlt`) bajo **CloudEvents v1.0**, emitiendo `com.telecom.fija.cotizacion.sisego.confirmada` o `com.telecom.fija.cotizacion.sisego.rechazada`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-298 @smoke @happy_path
Escenario: Confirmación exitosa de cotización y envío síncrono hacia Web Smart
  Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en estado "PDT CONFIRMACIÓN"
  Cuando pulsa "btnConfirmarAprobar", visualiza "¿Está seguro de realizar esta acción?" y "Al aceptar se enviará la cotización a sisego web." y pulsa "btnAceptarConfirmacion" ("Aceptar")
  Entonces el backend transmite la cotización a Web Smart ("sisego web") exitosamente
  Y actualiza el estado a "PDT APROBACIÓN", marca "BAND. CONFIRMACIÓN" como "Aprobado en Bandeja de Confirmación" y actualiza "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN"
  Y despliega el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-796" y botón "OK", removiendo la fila de la grilla de "CONFIRMAR COTIZACIÓN".

@HU-FIJ-298 @happy_path @rollback
Escenario: Rechazo exitoso con observación obligatoria y rollback a PDT COTIZACIÓN
  Dado que el Gestor TDP pulsa "btnRechazar" sobre la cotización "CL-441180"
  Cuando visualiza el texto "Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."
  Y registra una observación válida en "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
  Entonces el sistema ejecuta rollback devolviendo la cotización a estado "PDT COTIZACIÓN" sin cancelar la obra
  Y actualiza "BAND. CONFIRMACIÓN" a "Rechazado en Bandeja de Confirmación" dejando visible usuario, fecha y observación para la EECC en "COTIZACIÓN INDIVIDUAL"
  Y muestra el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-797" y botón "OK", retirando la fila de la cola de confirmación.

@HU-FIJ-298 @negative @validation
Escenario: Bloqueo de rechazo cuando el campo Observación se encuentra vacío
  Dado que el Gestor TDP abrió "mdlRechazarCotizacion" sobre "CL-441180"
  Cuando deja vacío "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
  Entonces el sistema bloquea el envío y muestra el mensaje "MSG-FIJ-794"
  Y mantiene la cotización en estado "PDT CONFIRMACIÓN".

@HU-FIJ-298 @negative @business_rule
Escenario: Reversión transaccional (rollback local) cuando falla la comunicación con Web Smart
  Dado que el Gestor TDP confirma "btnAceptarConfirmacion" sobre "CL-441180"
  Cuando la plataforma externa Web Smart ("sisego web") responde con error o tiempo de espera agotado
  Entonces el backend revierte la transacción local preservando intacto el estado "PDT CONFIRMACIÓN"
  Y despliega "MSG-FIJ-795" sin remover el registro de la bandeja.

@HU-FIJ-298 @alternative @cancel
Escenario: Cierre de los modales de confirmación o rechazo preservando estado PDT CONFIRMACIÓN
  Dado que el Gestor TDP abrió "mdlConfirmarEnvioWebSmart" o "mdlRechazarCotizacion"
  Cuando presiona el botón "Cerrar" ("btnCerrarConfirmacion" o "btnCerrarRechazo")
  Entonces el modal se cierra sin enviar tramas ni registrar cambios en servidor
  Y el expediente permanece inalterado en estado "PDT CONFIRMACIÓN".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de rechazo/rollback local $< 300\text{ ms}$ en $p95$ (Aurora Writer); confirmación con invocación síncrona a **Web Smart** $< 3\text{ s}$ en $p95$ con *timeout* controlado de `10 s` y protección de *Circuit Breaker* (Resilience4j).
* **Seguridad y Resiliencia CoE:** Enforcing SoD exclusivo TDP (`SOD-FIJ-001`) en doble capa (Angular + Spring Security); protección contra dobles envíos mediante `Idempotency-Key` y bloqueo de fila `FOR UPDATE`; sanitización de `observacion` contra XSS; errores RFC 7807 (`application/problem+json`) y publicación garantizada vía *Transactional Outbox*.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$, incluyendo pruebas de fallo/timeout contra Web Smart (WireMock) validando rollback atómico.
* **DoR Checklist:** Borrador contrastado con las 4 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-013`, `RN-FIJ-018`, `RN-FIJ-026` y mensajes `MSG-FIJ-791`, `MSG-FIJ-792`, `MSG-FIJ-794`, `MSG-FIJ-795`, `MSG-FIJ-796`, `MSG-FIJ-797` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, pruebas de atomicidad ante caída de Web Smart y bloqueo SoD EECC exitosas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
