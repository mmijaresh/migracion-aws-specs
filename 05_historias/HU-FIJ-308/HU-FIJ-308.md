---
id: "HU-FIJ-308"
title: "Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-043"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
---

# HU-FIJ-308 — Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md)  
> **Documentos Relacionados:** [HU-FIJ-308-funcional.md](HU-FIJ-308-funcional.md) | [HU-FIJ-308-tecnica.md](HU-FIJ-308-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — perfiles autorizados `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Abrir desde el botón `Aprobar cotización` de `VALIDAR COTIZACIÓN MAYORISTA` el modal adaptable **`APROBAR COTIZACION`** (To-Be: `APROBAR COTIZACIÓN`) que, sin ejecutar validación presupuestal automática a nivel de subproyecto, me permita imputar directamente al `ITEM PLAN`: (a) en obras **CAPEX** (`HL MAYORISTA CAPEX`), mediante ingreso manual de **`PEP2`** (`P-0000-00-0000-00000-000`) y **`GRAFO`** (`000000000000`) con tabla auxiliar **`LISTA DE PEPS`** (5 columnas), o (b) en obras **OPEX** (`HL MAYORISTA OPEX`), mediante ingreso manual o selección excluyente en **`LISTA DE COMBINATORIAS`** (8 columnas) donde marcar una fila autocompleta **`LÍNEA OPEX`**, **`CECO`**, **`CUENTA`** y **`AREA FUNCIONAL`** (y desmarcarla los limpia), confirmar el diálogo intermedio (`"Esta seguro de validar el itemplan?"` — `SI` / `NO`) y recibir la confirmación final estandarizada con el código `ITEM PLAN`,
* **Para:** Asociar explícitamente la estructura presupuestal CAPEX u OPEX requerida por el proyecto `MAYORISTA` al aprobar la cotización, retirar la obra de la bandeja de pendientes y disparar automáticamente la solicitud de creación de Orden de Compra (`CREACION OC`) considerando exclusivamente el importe de Mano de Obra (`MONTO MO`).

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: Exige sesión autenticada (`MSG-FIJ-841`), `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`) correspondiente a los 7 perfiles exclusivos TDP. Todo perfil EECC queda bloqueado con HTTP `403` y `MSG-FIJ-842`.
* `RN-GLO-002` [Auditoría]: Registra inmutablemente la aprobación y la imputación financiera asociada (`PEP 2`/`GRAFO` o `LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL`) conservando coherencia exacta con `FECHA ENVIO` y `USUARIO ENVIO` en `Historial de acciones` y `Consulta Cotización Red`.
* `RN-FIJ-002` [Negocio / Bloqueante]: A diferencia de `Validar Cotización Red` (`HU-FIJ-305`), no ejecuta validación presupuestal automática a nivel de subproyecto; exige completar directamente `PEP2` y `GRAFO` (CAPEX) o `LÍNEA OPEX`, `CECO`, `CUENTA` y `AREA FUNCIONAL` (OPEX) antes de continuar (`MSG-FIJ-844`).
* `RN-FIJ-016` [UX / Reactividad]: En modo OPEX, marcar la casilla de una fila en la columna `ACCIÓN` de `LISTA DE COMBINATORIAS` autocompleta los 4 campos superiores (`LÍNEA OPEX`, `CECO`, `CUENTA` y `AREA FUNCIONAL`); desmarcarla limpia los 4 campos dejándolos vacíos.
* `RN-FIJ-019` [Financiero]: Al aprobarse la cotización, la generación automática de solicitud de creación de Orden de Compra (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`) contabiliza **exclusivamente `MONTO MO`** (el componente `MAT` nunca se incluye en solicitudes de OC).
* `RN-FIJ-020` [Usabilidad / TO-BE]: El diálogo final tras confirmar `SI` en la validación intermedia estandariza el texto As-Is (`"Aviso"` / `"Se valido correctamente."`) para incluir explícitamente el código `ITEM PLAN` procesado (`MSG-FIJ-846`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:validar_cotizacion_mayorista:write` o `SCOPE_fija:admin:soporte`.
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (auditoría de aprobador).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/modal-aprobacion` — Determina la modalidad (`CAPEX` | `OPEX`) del subproyecto y retorna `LISTA DE PEPS` (5 columnas) o `LISTA DE COMBINATORIAS` activas (8 columnas) (`200 OK`, `401`, `403`, `404`, `500`).
  * `POST /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/aprobar` — Valida completitud CAPEX/OPEX (`400` `MSG-FIJ-844`), aplica control optimista `@Version` (`409`), persiste la imputación presupuestal y el log, encola evento Outbox para creación de OC solo por `MONTO MO` (`RN-FIJ-019`) y devuelve `MSG-FIJ-846` (`200 OK`, `400`, `401`, `403`, `404`, `409`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.planobra`, `fija.cotizacion_red`, `fija.cotizacion_mayorista_presupuesto` (imputación CAPEX/OPEX directa), `fija.sap_detalle` (`LISTA DE PEPS`), `fija.cuenta_opex_pep` (`LISTA DE COMBINATORIAS`), `fija.solicitud_oc` (solicitud `CREACION OC` por `monto_mo`), `fija.log_cotizacion_red` y `fija.outbox_event`.
* **Eventos Asíncronos (Amazon MSK / CloudEvents v1.0):** Publicación vía *Transactional Outbox* en `telecom.fija.cotizacion-mayorista.aprobada.v1` y `telecom.fija.oc.solicitud-creacion.v1` (DLT: `telecom.fija.cotizacion-mayorista.eventos.v1.dlt`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-308 @smoke @happy_path
Escenario: Aprobación CAPEX con ingreso manual de PEP2 y GRAFO y aprobación OPEX con autocompletado desde LISTA DE COMBINATORIAS
  Dado que un Gestor TDP acciona "btnAprobarCotizacion" sobre una obra MAYORISTA tipo CAPEX
  Entonces "mdlAprobarCotizacionMayorista" muestra "txtPep2" (placeholder "P-0000-00-0000-00000-000"), "txtGrafo" (placeholder "000000000000") y "tblListaPeps" con 5 columnas ("ITEMPLAN", "PEP2", "GRAFO", "ÁREA", "ACCIÓN")
  Cuando digita "PEP2" y "GRAFO", pulsa "btnAceptarAprobacion" ("Aceptar") y confirma "SI" en "dlgConfirmarValidacionMayorista" ("Esta seguro de validar el itemplan?")
  Entonces el sistema asocia directamente ambos valores al "ITEM PLAN" sin exigir validación automática por subproyecto, dispara la solicitud "CREACION OC" únicamente por "MONTO MO", muestra "dlgResultadoValidacionMayorista" ("MSG-FIJ-846" con código "ITEM PLAN" y botón "OK") y retira la fila de la grilla
  Y para una obra MAYORISTA tipo OPEX, al marcar la casilla "chkSeleccionarCombinatoria" de "tblListaCombinatorias" (8 columnas), se autocompletan "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
  Y al pulsar "Aceptar" y confirmar "SI" asocia la combinatoria OPEX al "ITEM PLAN" mostrando "MSG-FIJ-846".

@HU-FIJ-308 @negative @validation
Escenario: Bloqueo al pulsar Aceptar con datos presupuestales CAPEX u OPEX incompletos
  Dado que el Gestor TDP abrió "mdlAprobarCotizacionMayorista"
  Cuando deja vacío "txtPep2" o "txtGrafo" (en modo CAPEX) o alguno de los 4 campos OPEX (en modo OPEX) y pulsa "btnAceptarAprobacion"
  Entonces el sistema bloquea la confirmación y despliega "MSG-FIJ-844".

@HU-FIJ-308 @negative @business_rule
Escenario: Limpieza bidireccional al desmarcar una combinatoria OPEX y bloqueo de acceso EECC
  Dado que el Gestor TDP marcó una combinatoria en "tblListaCombinatorias" autocompletando "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
  Cuando vuelve a accionar "chkSeleccionarCombinatoria" para desmarcar dicha fila
  Entonces los 4 campos superiores vuelven a quedar vacíos automáticamente
  Y cualquier intento de un usuario EECC por invocar el endpoint de aprobación mayorista es rechazado con HTTP 403 ("MSG-FIJ-842").

@HU-FIJ-308 @alternative @cancel
Escenario: Cierre del modal APROBAR COTIZACION mediante X o cancelación con NO en diálogo intermedio preservando el expediente pendiente
  Dado que el Gestor TDP ingresó datos o marcó una combinatoria dentro de "mdlAprobarCotizacionMayorista"
  Cuando pulsa el control de cierre "X" ("btnCerrarAprobarModal") o pulsa "NO" ("btnCancelarNoValidar") en "dlgConfirmarValidacionMayorista"
  Entonces el sistema no asocia presupuesto ni aprueba el "ITEM PLAN", manteniéndolo pendiente en la grilla principal.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Carga de datos del modal (`GET .../modal-aprobacion`) `< 250 ms` en `p95` (Aurora Reader); transacción de aprobación directa + solicitud OC + Outbox (`POST .../aprobar`) `< 450 ms` en `p95` (Aurora Writer).
* **Seguridad CoE:** Enforcing exclusivo `custom:tipo_actor == "TDP"` en API Gateway y Spring Security; validación de formato y sanitización de campos `PEP2`, `GRAFO`, `CECO`, `CUENTA`, `AREA FUNCIONAL` y `LÍNEA OPEX`; bloqueo optimista `@Version` (`HTTP 409 Conflict`) ante doble aprobación concurrente; errores en formato RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend `>= 85%`.
* **DoR Checklist:** Borrador `HU-FIJ-308-input.md` contrastado con las 5 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-002`, `RN-FIJ-016`, `RN-FIJ-019`, `RN-FIJ-020` y mensajes `MSG-FIJ-841` a `MSG-FIJ-846` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, migraciones Flyway ejecutadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
