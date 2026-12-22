---
id: "HU-FIJ-306"
title: "Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
  - "HU-FIJ-304"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-01"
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

# HU-FIJ-306 — Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-306-funcional.md](HU-FIJ-306-funcional.md) | [HU-FIJ-306-tecnica.md](HU-FIJ-306-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el control de devolución (`btnDevolverCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente el sustento en el modal `Motivo de devolución` (`"Ingrese el motivo de la devolución para continuar."`), confirmar con `Sí, devolver!` visualizando el indicador de espera `ESPERE POR FAVOR...` y el diálogo de confirmación `Operación Exitosa` (estandarizado en TO-BE con el código `ITEM PLAN` y la acción de devolución hacia `REGISTRAR COTIZACIÓN`) para ejecutar un rollback controlado hacia la Empresa Colaboradora (EECC),
* **Para:** Devolver ágilmente cotizaciones con observaciones técnicas o económicas subsanables sin cancelar la obra, dejando constancia auditable del motivo bajo estado `DEVUELTO` en el `Historial de acciones` de `Consulta Cotización Red` para que la EECC las corrija y reenvíe.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso y ejecución de la devolución exige sesión activa, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` (excluyendo perfiles EECC y auditoría SoD de solo lectura). Ante sesión expirada retornar `MSG-FIJ-841`; ante falta de permisos retornar `MSG-FIJ-842`.
* `RN-GLO-002` [Auditoría / Integridad]: Toda devolución exitosa registra un asiento inmutable `DEVOLUCION DE COTIZACION` con estado `DEVUELTO`, fecha/hora, identificador del Gestor TDP y motivo literal exacto visible en el `Historial de acciones` de `Consulta Cotización Red`, sin contaminar la regla TO-BE de autoría `USUARIO COTIZACION` cuando la EECC reenvíe la cotización subsanada.
* `RN-FIJ-001` [Transición / Rollback]: Solo expedientes pendientes en `VALIDAR COTIZACION` (origen `Pre Registro`, excluyendo `MAYORISTA`) admiten devolución. Confirmado el rollback, el `ItemPlan` desaparece inmediatamente de la grilla de `VALIDAR COTIZACION` y retorna a custodia operativa de la EECC en `REGISTRAR COTIZACIÓN` sin cancelar la obra ni alterar su estado `Pre Registro`.
* `RN-VAL-01` [Bloqueante / Validación]: Impide confirmar `Sí, devolver!` cuando el campo `txtMotivoDevolucion` está vacío o contiene únicamente espacios en blanco, desplegando obligatoriamente `MSG-FIJ-845` (`"Debe ingresar un motivo."`). El texto admite hasta 500 caracteres efectivos.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scope requerido: `SCOPE_fija:validar_cotizacion_red:write`.
  * Claims evaluados en servidor: `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP auditado en `DEVOLUCION DE COTIZACION`). Perfiles EECC y `SEGOPE_SOD_ANALISTA` (`audit`) son rechazados con HTTP `403 Forbidden` (`MSG-FIJ-842`).
* **Endpoint API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/devolver` — Rollback transaccional atómico de la cotización hacia `REGISTRAR COTIZACIÓN` con registro obligatorio de motivo (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16.x):** Tablas impactadas `fija.cotizacion_red`, `fija.planobra`, `fija.proyecto`, `fija.log_cotizacion_red`, `fija.outbox_eventos` (transacción ACID con bloqueo pesimista `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red`).
* **Eventos Asíncronos (Amazon MSK / Kafka + Transactional Outbox):**
  * Tópico `telecom.fija.cotizacion-red.devuelta.v1` | Evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.devuelta` (actualiza proyecciones de `REGISTRAR COTIZACIÓN` y `Consulta Cotización Red` con estado `DEVUELTO`).
  * Tópico DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-306 @smoke @happy_path
Escenario: Devolución exitosa como rollback a REGISTRAR COTIZACIÓN con registro DEVUELTO en historial
  Dado que un Gestor TDP con scope "fija:validar_cotizacion_red:write" visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
  Cuando acciona "btnDevolverCotizacion", ingresa un motivo válido en "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
  Entonces se muestra el indicador "ESPERE POR FAVOR..." y posteriormente "dlgDevolucionExitosa" ("Operación Exitosa") indicando el código de ItemPlan y la devolución hacia "REGISTRAR COTIZACIÓN" (TO-BE)
  Y al pulsar "OK" la fila desaparece de "VALIDAR COTIZACION", retorna a "REGISTRAR COTIZACIÓN" para subsanación de la EECC sin cancelar la obra y queda registrada como "DEVUELTO" con el motivo en "Historial de acciones" de "Consulta Cotización Red".

@HU-FIJ-306 @negative @validation
Escenario: Bloqueo de devolución cuando el motivo se deja vacío o con solo espacios
  Dado que el Gestor TDP abrió "mdlMotivoDevolucion"
  Cuando deja vacío o con espacios en blanco "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
  Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

@HU-FIJ-306 @negative @business_rule
Escenario: Bloqueo de devolución ante intento de invocación por usuario EECC o perfil sin permiso de escritura
  Dado que un usuario EECC o un perfil TDP de auditoría de solo lectura intenta invocar la devolución de validación
  Cuando el backend verifica "custom:tipo_actor" y el scope OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842" sin alterar la cotización.

@HU-FIJ-306 @alternative @cancel
Escenario: Cancelación del modal Motivo de devolución preservando el expediente en validación
  Dado que el Gestor TDP digitó un texto parcial en "txtMotivoDevolucion"
  Cuando pulsa "btnCancelarDevolucion" ("Cancel")
  Entonces el modal se cierra descartando el texto sin ejecutar rollback y mantiene la cotización pendiente en "VALIDAR COTIZACION".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de la transacción atómica de devolución $< 350\text{ ms}$ en $p95$ bajo contención concurrente controlada por bloqueo pesimista (`FOR UPDATE`).
* **Resiliencia e Idempotencia Operativa:** Soporte de cabecera `Idempotency-Key` y bloqueo de doble envío en frontend (`spnEsperePorFavor`) para evitar asientos duplicados en `Historial de acciones` ante reintentos de red.
* **Seguridad CoE:** Enforcing ABAC exclusivo TDP en servidor (`custom:tipo_actor == "TDP"` + scope `write`), sanitización UTF-8 del motivo contra inyección XSS/HTML, errores RFC 7807 (`application/problem+json`), trazabilidad OpenTelemetry con `X-Correlation-Id` y logs JSON estructurados.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$, incluyendo pruebas de concurrencia y preservación de autoría EECC al reenviar.
* **DoR Checklist:** Borrador `HU-FIJ-306-input.md` contrastado con las 2 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-VALCOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-VAL-01` y mensajes `MSG-FIJ-841`, `MSG-FIJ-842`, `MSG-FIJ-845`, `MSG-FIJ-848` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, migraciones Flyway verificadas, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
