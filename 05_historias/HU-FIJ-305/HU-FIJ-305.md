---
id: "HU-FIJ-305"
title: "Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO"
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
  - "RN-FIJ-002"
  - "RN-VAL-02"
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

# HU-FIJ-305 — Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-305-funcional.md](HU-FIJ-305-funcional.md) | [HU-FIJ-305-tecnica.md](HU-FIJ-305-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el control de aprobación (`btnAceptarCotizacion`) en la columna `ACCIONES`, confirmar el diálogo de advertencia irreversible (`"¿Está seguro de aprobar la Cotización?"` / `"Recuerde que una vez aceptada la cotización no se podrá revertir!"` mediante `btnConfirmarAceptar`), ejecutar la validación presupuestal automática para la fase actual (CAPEX vía `PEP`, saldo disponible, estaciones y `MO`/`MAT`; u OPEX vía `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y `MO`/`MAT`), bloquear la operación ante ausencia de PEP configurada (`MSG-FIJ-847`), cuenta OPEX sin monto disponible o saldo insuficiente (`MSG-FIJ-846`), y en caso conforme generar automáticamente la **solicitud de creación de Orden de Compra (`CREACION OC`, estado `PENDIENTE`) tomando exclusivamente `MONTO MO`** (excluyendo `MAT`), mostrando la confirmación estandarizada TO-BE con el código `ITEM PLAN` y retirando inmediatamente el registro de la grilla,
* **Para:** Asegurar control presupuestal estricto CAPEX/OPEX antes de comprometer gasto en SAP ERP y garantizar que toda solicitud de creación de Orden de Compra se emita exclusivamente por Mano de Obra (`MONTO MO`) conforme a la normativa financiera transversal de Red Fija.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso y ejecución del dictamen de aprobación exige sesión activa, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` (excluyendo perfiles EECC y auditoría SoD de solo lectura). Ante sesión expirada retornar `MSG-FIJ-841`; ante falta de permisos retornar `MSG-FIJ-842`.
* `RN-GLO-002` [Auditoría / Integridad]: Toda aprobación exitosa registra un evento inmutable `APROBACIÓN DE COTIZACIÓN` en `Historial de acciones` con el identificador del Gestor TDP, fecha/hora y código de solicitud OC generada, preservando exactamente `USUARIO ENVIO` y `FECHA ENVIO` originales de la EECC para propagación a `Consulta Cotización Red`.
* `RN-FIJ-001` [Transición / Negocio]: Solo cotizaciones vigentes en `VALIDAR COTIZACION` (origen `Pre Registro`, excluyendo proyecto `MAYORISTA`) admiten aprobación; confirmada la operación exitosa, el `ItemPlan` desaparece inmediatamente de la grilla y figura como `APROBADO` en `Consulta Cotización Red` (`HU-FIJ-039`).
* `RN-FIJ-002` [Bloqueante / Financiero]: Toda aprobación exige validación presupuestal previa en la fase actual:
  * **CAPEX:** Verifica configuración de `proyecto`, `subproyecto`, `fase actual`, `PEP`, estaciones habilitadas, tipo (`MO`/`MAT`) y saldo disponible (`MSG-FIJ-847` si no existe PEP configurada; `MSG-FIJ-846` si no cuenta con presupuesto suficiente).
  * **OPEX:** Verifica configuración activa y disponibilidad en `proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y tipo (`MO`/`MAT`) (`MSG-FIJ-846`: `"Cuenta OPEX sin MONTO DISPONIBLE"`).
* `RN-VAL-02` [Transaccional / Financiero]: Superada la validación presupuestal, el sistema genera automáticamente la **Solicitud de Creación de OC (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`) tomando exclusivamente `MONTO MO`** (el componente `MAT` nunca se contabiliza en creación, anulación, certificación ni edición de OC). Exige `MONTO MO > 0.00` (`MSG-FIJ-843`) y ausencia de solicitud de creación de OC previa (`MSG-FIJ-844`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scope requerido: `SCOPE_fija:validar_cotizacion_red:write`.
  * Claims evaluados en servidor: `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (auditoría del Gestor TDP). Perfiles EECC y `SEGOPE_SOD_ANALISTA` (`audit`) son rechazados con HTTP `403 Forbidden` (`MSG-FIJ-842`).
* **Endpoint API (OpenAPI 3.0):**
  * `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/aprobar` — Aprobación atómica irreversible, validación CAPEX/OPEX y generación de solicitud `CREACION OC` por `MONTO MO` (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`).
* **Modelo Relacional (Amazon Aurora PostgreSQL 16.x):** Tablas impactadas `fija.cotizacion_red`, `fija.planobra`, `fija.subproyecto`, `fija.proyecto`, `fija.config_presupuesto_capex_pep`, `fija.bolsa_pep`, `fija.cuenta_opex_pex`, `fija.solicitud_orden_compra`, `fija.itemplan_x_solicitud_oc`, `fija.log_cotizacion_red`, `fija.outbox_eventos` (transacción ACID con bloqueo pesimista `SELECT ... FOR UPDATE`).
* **Eventos Asíncronos (Amazon MSK / Kafka + Transactional Outbox):**
  * Tópico `telecom.fija.cotizacion-red.aprobada.v1` | Evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.aprobada`.
  * Tópico `telecom.fija.solicitud-oc.creada.v1` | Evento CloudEvents v1.0 `com.telecom.fija.solicitud_oc.creada` (integración asíncrona GETEC / SAP ERP / ROBOTOC).
  * Tópico DLT: `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-305 @smoke @happy_path
Escenario: Aprobación exitosa con presupuesto CAPEX/OPEX disponible y Solicitud de Creación de OC exclusivamente por MONTO MO
  Dado que un Gestor TDP con scope "fija:validar_cotizacion_red:write" visualiza un ItemPlan en "VALIDAR COTIZACION" con "MONTO MO" igual a 200.00, "MONTO MAT" igual a 3,000.00 y presupuesto CAPEX u OPEX disponible para la fase actual
  Cuando acciona "btnAceptarCotizacion", revisa "¿Está seguro de aprobar la Cotización?" en "dlgConfirmarAprobacion" y pulsa "btnConfirmarAceptar" ("Sí, aceptar!")
  Entonces el sistema valida la disponibilidad presupuestal y genera automáticamente la Solicitud de Creación de OC ("CREACION OC", estado "PENDIENTE") exclusivamente por 200.00 excluyendo totalmente los 3,000.00 de MAT
  Y despliega "dlgOperacionExitosa" ("MSG-FIJ-848") indicando el código de ItemPlan, la aprobación y el código de solicitud de creación de OC generada (TO-BE)
  Y retira inmediatamente el ItemPlan de la grilla dejándolo en estado "APROBADO" en "Consulta Cotización Red" preservando "USUARIO ENVIO" y "FECHA ENVIO" de la EECC.

@HU-FIJ-305 @negative @validation
Escenario: Bloqueo de aprobación cuando MONTO MO es cero o ya existe una solicitud de creación de OC previa
  Dado que un ItemPlan presenta "MONTO MO" igual a 0.00
  Cuando el Gestor TDP confirma "Sí, aceptar!" en "dlgConfirmarAprobacion"
  Entonces el sistema rechaza la operación con HTTP 409 Conflict y muestra "MSG-FIJ-843" sin generar solicitud de OC
  Y si el ItemPlan ya cuenta con una solicitud de creación de OC previa, rechaza la operación con HTTP 409 Conflict y muestra "MSG-FIJ-844".

@HU-FIJ-305 @negative @business_rule
Escenario: Bloqueo presupuestal CAPEX sin PEP configurada u OPEX sin monto disponible en la fase actual
  Dado que un ItemPlan CAPEX pertenece a un subproyecto sin PEP configurada para la fase actual
  Cuando el Gestor TDP confirma "Sí, aceptar!" en "dlgConfirmarAprobacion"
  Entonces el sistema bloquea la aprobación y muestra "dlgErrorPresupuesto" con título "No se pudo aprobar la cotizacion!" y mensaje "No se encontró una pep configurada, verificar." ("MSG-FIJ-847")
  Y si corresponde a un subproyecto OPEX cuya cuenta carece de saldo disponible muestra "Cuenta OPEX sin MONTO DISPONIBLE" ("MSG-FIJ-846") manteniendo el registro intacto en la grilla.

@HU-FIJ-305 @negative @security
Escenario: Bloqueo de aprobación a usuarios EECC o perfiles TDP de solo lectura SoD
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" o un perfil TDP de solo auditoría sin scope "fija:validar_cotizacion_red:write" intenta invocar la aprobación
  Cuando el servidor evalúa el token OAuth2
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-FIJ-842" sin mutar la cotización ni el presupuesto.

@HU-FIJ-305 @alternative @cancel
Escenario: Cancelación del diálogo irreversible de aprobación sin validar presupuesto ni emitir OC
  Dado que el Gestor TDP abrió "dlgConfirmarAprobacion"
  Cuando pulsa "btnCancelarAprobacion" ("Cancel")
  Entonces el diálogo se cierra sin invocar validación presupuestal, sin aprobar la cotización, sin emitir solicitud de OC y manteniendo el ItemPlan en la grilla.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de la transacción atómica de aprobación y emisión de solicitud OC $< 500\text{ ms}$ en $p95$ bajo contención concurrente controlada por bloqueo pesimista (`FOR UPDATE`).
* **Resiliencia e Idempotencia Financiera:** Soporte de cabecera `Idempotency-Key` y restricción única parcial en base de datos para impedir doble emisión de `CREACION OC` o doble descuento de saldo PEP/OPEX ante reintentos de red.
* **Seguridad CoE:** Enforcing ABAC exclusivo TDP en servidor (`custom:tipo_actor == "TDP"` + scope `write`), errores estandarizados en RFC 7807 (`application/problem+json`), trazabilidad OpenTelemetry con `X-Correlation-Id` y logs JSON estructurados.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$, incluyendo pruebas de concurrencia presupuestal y aserción de exclusividad `MONTO MO` (`MAT` excluido).
* **DoR Checklist:** Borrador `HU-FIJ-305-input.md` contrastado con las 5 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-VALCOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-VAL-02` y mensajes `MSG-FIJ-841` a `MSG-FIJ-848` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, migraciones Flyway verificadas, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
