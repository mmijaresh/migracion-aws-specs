---
id: "HU-FIJ-302"
title: "Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización"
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
  - "HU-FIJ-300"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-05"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "AWS S3"
---

# HU-FIJ-302 — Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-302-funcional.md](HU-FIJ-302-funcional.md) | [HU-FIJ-302-tecnica.md](HU-FIJ-302-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`) en custodia del expediente en Etapa 3 *(o Gestor de Integratel TDP únicamente en la excepción de Etapa 1 cuando cotizó directamente sin derivar a EECC)*,
* **Quiero:** Accionar desde la columna `ENVIAR` el control habilitado en Etapa 3 (`CON EVIDENCIA`), confirmar el despacho (`Sí, enviar`) para remitir formalmente la cotización al Gestor de Integratel (TDP) en el módulo `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto es `MAYORISTA`), retirar el ItemPlan de la bandeja `/reCoti` (pasando su seguimiento histórico exclusivamente a `Consulta Cotización Red`), registrar el evento `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora y propagar exactamente el **usuario EECC** y la **fecha** de envío hacia `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red` (y `USUARIO ENVIO` / `FECHA ENVIO` en la bandeja de validación),
* **Para:** Formalizar el cierre de la formulación económica de la EECC e iniciar la revisión vinculante en `Validar Cotización Red` asegurando trazabilidad íntegra y consistente de la autoría EECC en todo el ciclo de cotización, incluso ante reenvíos posteriores a devoluciones.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / ABAC]: El envío exige sesión activa (`MSG-GLO-001` ante expiración), scope autorizado (`fija:eecc_registro_cotizacion_red:write` para EECC o `fija:registro_cotizacion_red:write` para Gestor TDP solo en Etapa 1 sin derivación), `custom:segmento == "FIJA"` y validación estricta de coincidencia de `custom:eecc_id` con la contrata adjudicada del ItemPlan (`MSG-GLO-002` ante acceso cruzado o no autorizado).
* `RN-GLO-002` [Auditoría / TO-BE]: Al confirmar el envío, el sistema asienta de forma inmutable el movimiento `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora consultable desde `Consulta Cotización Red` (`HU-FIJ-299`) y propaga **exactamente el usuario autenticado EECC y la marca temporal del envío** hacia `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red`, actualizándolos fielmente en cada reenvío posterior a una devolución.
* `RN-FIJ-001` [Transición]: Ejecuta la transición atómica de Etapa 3 (`CON EVIDENCIA`) a Etapa 4 (`PDT. VALIDAR`), retirando inmediatamente el ItemPlan de la grilla de `/reCoti` para impedir ediciones posteriores y mostrando la confirmación oficial `MSG-FIJ-098` (incluyendo el código `ITEMPLAN` en TO-BE).
* `RN-FIJ-002` [Integración / SoD]: Transfiere la custodia vinculante de validación exclusivamente al Gestor TDP en `Validar Cotización Red` (`/valCoti`), o hacia `Validar Cotización Mayorista` cuando el proyecto asociado corresponde a `MAYORISTA`, preservando la segregación estricta de funciones entre formulación y validación.
* `RN-COT-05` [Bloqueante]: Bloquea preventivamente y en servidor el despacho cuando la cotización no se encuentra en `SITUACIÓN. == CON EVIDENCIA`, carece de archivo de evidencia persistido o registra `TOTAL <= 0.00`, retornando `MSG-FIJ-096`.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:eecc_registro_cotizacion_red:write` (EECC — perfil `TERRITORIO_INGENIERIA_CONTRATAS`) o `SCOPE_fija:registro_cotizacion_red:write` / `SCOPE_fija:admin:soporte` (TDP exclusivamente si la custodia sigue en Etapa 1 sin derivación).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`EECC` | `TDP`), `custom:eecc_id` (enforced en servidor contra `fija.cotizacion_red.id_empresa_colab`) y `sub` (autoría inmutable tomada exclusivamente del JWT, nunca del cuerpo de la solicitud).
* **Endpoints API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-red/{itemplan}/enviar-validacion` — Despacho transaccional Etapa 3 → Etapa 4, enrutamiento a bandeja destino (`VALIDAR_RED` o `VALIDAR_MAYORISTA`), asiento `ENVIO DE COTIZACION` y propagación de autoría (`200 OK`, `400`, `401`, `403`, `404`, `409`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Transacción ACID (`@Transactional` + `SELECT ... FOR UPDATE`) sobre `fija.cotizacion_red`, `fija.planobra`, `fija.proyecto`, `fija.log_cotizacion_red` y `fija.outbox_eventos`.
* **Eventos Asíncronos (Amazon MSK):** Patrón *Transactional Outbox* hacia tópico `telecom.fija.cotizacion-red.eventos.v1` | Evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.enviada_validacion` (con `usuarioCotizacion`, `fechaCotizacion`, `bandejaDestino`, `itemplan`) | DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-302 @smoke @happy_path
Escenario: Envío formal exitoso de la EECC a Validar Cotización Red con propagación exacta de autoría
  Dado que un usuario de la EECC visualiza el ItemPlan "26-1111313275" en Etapa 3 ("CON EVIDENCIA") con "TOTAL" mayor a 0.00
  Cuando pulsa "btnEnviarValidacion" en la columna "ENVIAR" y confirma "Sí, enviar" en "dlgConfirmarEnvioValidacion"
  Entonces el sistema muestra "MSG-FIJ-098" incluyendo el código "26-1111313275" y retira el ItemPlan de la bandeja "/reCoti" transfiriéndolo hacia "Validar Cotización Red"
  Y registra "ENVIO DE COTIZACION" ("Se envio la cotizacion para revision.") propagando exactamente el usuario EECC y fecha a "USUARIO COTIZACION" y "FECHA COTIZACION" en "Consulta Cotización Red" (donde queda disponible su historial).

@HU-FIJ-302 @negative @validation
Escenario: Bloqueo de envío cuando la cotización carece de evidencia o presenta total en cero
  Dado que un ItemPlan permanece en "SIN EVIDENCIA" o con "TOTAL" igual a 0.00
  Cuando se intenta invocar el envío a validación
  Entonces el sistema bloquea la operación con HTTP 409 Conflict y retorna el mensaje "MSG-FIJ-096".

@HU-FIJ-302 @negative @business_rule
Escenario: Bloqueo de envío cruzado por un usuario perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta despachar a validación un ItemPlan asignado a otra empresa colaboradora
  Cuando el backend verifica "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-302 @alternative @cancel
Escenario: Cancelación del diálogo de envío preservando la Etapa 3 (CON EVIDENCIA)
  Dado que la EECC abrió "dlgConfirmarEnvioValidacion" sobre un ItemPlan en "CON EVIDENCIA"
  Cuando pulsa "btnCancelarEnvioVal" ("Cancel")
  Entonces el diálogo se cierra sin transferir el expediente a validación
  Y mantiene "SITUACIÓN" en "CON EVIDENCIA" con el botón de edición y envío aún disponibles.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta transaccional del endpoint `POST /enviar-validacion` $< 300\text{ ms}$ en $p95$ sobre Amazon Aurora PostgreSQL Writer; publicación Outbox hacia Amazon MSK $< 1\text{ s}$ garantizando sincronización inmediata con `Validar Cotización Red` y `Consulta Cotización Red`.
* **Seguridad CoE:** Enforcing estricto de `custom:eecc_id` y custodia por etapa en servidor contra ataques IDOR; obtención determinística del usuario autor exclusivamente desde el JWT (`sub` / nombre completo) impidiendo suplantación desde el payload; control de concurrencia pesimista (`SELECT ... FOR UPDATE` + `version_lock`); respuestas de error en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con la evidencia visual real (`assets/Boton enviar cotización.png`), flujo `FL-FIJ-RT-RECOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-05` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-096`, `MSG-FIJ-097`, `MSG-FIJ-098` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, pruebas de concurrencia e idempotencia aprobadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
