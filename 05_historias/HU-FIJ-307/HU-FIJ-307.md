---
id: "HU-FIJ-307"
title: "Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red"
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
  - "RN-VAL-03"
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

# HU-FIJ-307 — Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-307-funcional.md](HU-FIJ-307-funcional.md) | [HU-FIJ-307-tecnica.md](HU-FIJ-307-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el control de rechazo (`btnRechazarCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente el sustento en el modal `Motivo de rechazo` (`"Ingrese el motivo del rechazo para continuar."`), confirmar con `Sí, rechazar!` y visualizar el diálogo de confirmación `Operación Exitosa` (estandarizado en TO-BE con el código `ITEM PLAN` y la acción de rechazo ejecutada) para retirar definitivamente el expediente de `VALIDAR COTIZACION` y reflejarlo como rechazado (`CANCELAR COTIZACION` / `RECHAZO DE COTIZACION`) en el historial de `Consulta Cotización Red`,
* **Para:** Desestimar formalmente cotizaciones inviables por causas técnicas, económicas u operativas, registrando un sustento auditable inmutable del rechazo y saneando la cola pendiente de validación.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso y ejecución del rechazo exige sesión vigente, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` (excluyendo perfiles EECC y auditoría SoD de solo lectura). Ante sesión caducada retornar `MSG-FIJ-841`; ante falta de permisos retornar `MSG-FIJ-842`.
* `RN-GLO-002` [Auditoría / Integridad]: Todo rechazo exitoso asienta de forma inmutable en `Historial de acciones` el evento `RECHAZO DE COTIZACION`, fecha/hora, identificador del Gestor TDP y motivo literal exacto visibles en `Consulta Cotización Red`, conservando intactos `USUARIO ENVIO` y `FECHA ENVIO` de la Empresa Colaboradora remitente.
* `RN-FIJ-001` [Transición / Cierre Definitivo]: Solo expedientes pendientes en `VALIDAR COTIZACION` (origen `Pre Registro`, excluyendo `MAYORISTA`) admiten rechazo. Confirmada la acción, el `ItemPlan` se retira inmediatamente de la bandeja activa de validación y cierra definitivamente su trámite de cotización, reflejándose bajo situación `CANCELAR COTIZACION` en `Consulta Cotización Red` sin posibilidad de reactivación operativa.
* `RN-VAL-03` [Bloqueante / Validación]: Impide confirmar `Sí, rechazar!` cuando el campo `txtMotivoRechazo` está vacío o contiene únicamente espacios en blanco, desplegando obligatoriamente `MSG-FIJ-845` (`"Debe ingresar un motivo."`). El texto admite hasta 500 caracteres efectivos.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scope requerido: `SCOPE_fija:validar_cotizacion_red:write`.
  * Claims evaluados en servidor: `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP auditado en `RECHAZO DE COTIZACION`). Perfiles EECC y `SEGOPE_SOD_ANALISTA` (`audit`) son rechazados con HTTP `403 Forbidden` (`MSG-FIJ-842`).
* **Endpoint API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/rechazar` — Cierre transaccional definitivo de la cotización y cancelación del expediente con registro obligatorio de motivo (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16.x):** Tablas impactadas `fija.cotizacion_red`, `fija.planobra`, `fija.proyecto`, `fija.log_cotizacion_red`, `fija.outbox_eventos` (transacción ACID con bloqueo pesimista `SELECT ... FOR UPDATE` sobre `fija.cotizacion_red`).
* **Eventos Asíncronos (Amazon MSK / Kafka + Transactional Outbox):**
  * Tópico `telecom.fija.cotizacion-red.rechazada.v1` | Evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.rechazada` (sincroniza `Consulta Cotización Red` bajo situación `CANCELAR COTIZACION` / `RECHAZO DE COTIZACION` y archiva el expediente en cartera de obras).
  * Tópico DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-307 @smoke @happy_path
Escenario: Rechazo exitoso de cotización con motivo obligatorio y confirmación estandarizada TO-BE
  Dado que un Gestor TDP con scope "fija:validar_cotizacion_red:write" visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
  Cuando acciona "btnRechazarCotizacion", ingresa una justificación válida en "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
  Entonces se muestra "dlgRechazoExitoso" ("Operación Exitosa") indicando el código de ItemPlan y la acción de rechazo ejecutada (TO-BE)
  Y al pulsar "OK" el expediente se retira inmediatamente de "VALIDAR COTIZACION" y queda reflejado como rechazado ("CANCELAR COTIZACION" / "RECHAZO DE COTIZACION") con el motivo exacto en "Consulta Cotización Red".

@HU-FIJ-307 @negative @validation
Escenario: Bloqueo de rechazo cuando el campo de motivo se deja vacío o con solo espacios
  Dado que el Gestor TDP abrió "mdlMotivoRechazo"
  Cuando deja vacío o con solo espacios en blanco "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
  Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

@HU-FIJ-307 @negative @business_rule
Escenario: Bloqueo de rechazo ante intento de invocación por usuario EECC o perfil sin permiso de escritura
  Dado que un usuario EECC o un perfil TDP de auditoría de solo lectura intenta invocar el rechazo de validación
  Cuando el backend verifica "custom:tipo_actor" y el scope OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842" sin alterar la cotización.

@HU-FIJ-307 @alternative @cancel
Escenario: Cancelación del modal Motivo de rechazo preservando el expediente en validación
  Dado que el Gestor TDP digitó un texto parcial en "txtMotivoRechazo"
  Cuando pulsa "btnCancelarRechazo" ("Cancel")
  Entonces el modal se cierra descartando el texto sin rechazar la cotización y mantiene la fila pendiente en "VALIDAR COTIZACION".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de la transacción atómica de rechazo $< 350\text{ ms}$ en $p95$ bajo contención concurrente controlada por bloqueo pesimista (`FOR UPDATE`).
* **Resiliencia e Idempotencia Operativa:** Soporte de cabecera `Idempotency-Key` y bloqueo de doble envío en frontend (`spnProcesandoRechazo`) para prevenir asientos duplicados o errores de transición ante reintentos de red.
* **Seguridad CoE:** Enforcing ABAC exclusivo TDP en servidor (`custom:tipo_actor == "TDP"` + scope `write`), sanitización UTF-8 del motivo contra XSS/HTML injection, errores RFC 7807 (`application/problem+json`), trazabilidad OpenTelemetry con `X-Correlation-Id` y logs JSON estructurados.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$, incluyendo pruebas de concurrencia (rechazo vs. aprobación/devolución simultánea) y verificación de preservación de autoría EECC.
* **DoR Checklist:** Borrador `HU-FIJ-307-input.md` contrastado con las 2 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-VALCOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-VAL-03` y mensajes `MSG-FIJ-841`, `MSG-FIJ-842`, `MSG-FIJ-845`, `MSG-FIJ-848`, `MSG-FIJ-086` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, migraciones Flyway verificadas, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
