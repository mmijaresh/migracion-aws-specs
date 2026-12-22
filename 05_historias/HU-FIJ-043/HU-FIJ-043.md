---
id: "HU-FIJ-043"
title: "Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-020"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "Amazon S3 (SSE-S3)"
---

# HU-FIJ-043 — Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md)  
> **Documentos Relacionados:** [HU-FIJ-043-funcional.md](HU-FIJ-043-funcional.md) | [HU-FIJ-043-tecnica.md](HU-FIJ-043-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — perfiles autorizados `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACIÓN MAYORISTA`, cargar directamente la grilla de 15 columnas **sin panel superior de filtros** listando exclusivamente todas las obras pendientes del proyecto `MAYORISTA` (subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`, incorporando la columna `DURACIÓN` y los encabezados TO-BE `EVIDENCIA` en Columna 1 y `ACCIONES` en Columna 15), operar el buscador `"Buscar registros..."`, selector `15 Registros`, impresión, pantalla completa y exportación, descargar en `.zip` las evidencias adjuntas y ejecutar las acciones heredadas de devolución (rollback a `REGISTRAR COTIZACIÓN`) y rechazo con comentario obligatorio homologado con `Validar Cotización Red` y confirmaciones estandarizadas incluyendo el código `ITEM PLAN`,
* **Para:** Centralizar de forma dedicada y expedita todas las cotizaciones de obras del proyecto `MAYORISTA` con segregación exclusiva TDP, corrigiendo la brecha AS-IS de devolución/rechazo sin sustento y manteniendo coherencia de interfaz y trazabilidad unificada de `FECHA ENVIO` y `USUARIO ENVIO` respecto a `Validar Cotización Red`, `Historial de acciones` y `Consulta Cotización Red`.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: Exige sesión activa (`MSG-FIJ-841`), `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`) correspondiente a los 7 perfiles exclusivos TDP. Todo perfil de Empresa Colaboradora (EECC) queda bloqueado con HTTP `403` y mensaje `MSG-FIJ-842`.
* `RN-GLO-002` [Auditoría]: Garantiza coincidencia exacta de `FECHA ENVIO` y `USUARIO ENVIO` con `Historial de acciones` y `Consulta Cotización Red`, y registra inmutablemente cada dictamen de devolución o rechazo con usuario, fecha y motivo.
* `RN-FIJ-001` [Negocio / Enrutamiento]: Todas las cotizaciones enviadas desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) cuyo proyecto sea `MAYORISTA` (subproyectos CAPEX y OPEX en `ESTADO PLAN = Pre Registro`) cargan directamente en la grilla sin panel superior de filtros ni botón `BUSCAR`.
* `RN-FIJ-015` [Usabilidad / TO-BE]: Incorpora los encabezados literales `EVIDENCIA` (Columna 1, descarga `.zip`) y `ACCIONES` (Columna 15, botones Devolver, Aprobar y Rechazar) alineados con `Validar Cotización Red`, normalizando también los encabezados sin punto final (`FECHA ENVIO`, `USUARIO ENVIO`).
* `RN-FIJ-017` [Transición / TO-BE]: Homologa los flujos de Devolución y Rechazo con `Validar Cotización Red` (`HU-FIJ-306` y `HU-FIJ-307`), corrigiendo la brecha AS-IS (diálogos simples sin campo de texto y botón erróneo `"Si, rechazar!"` en devolución): exige comentario obligatorio en `txtMotivo` (`"Motivo de devolución"` con botón **`Sí, devolver!`** y rollback a `REGISTRAR COTIZACIÓN`; `"Motivo de rechazo"` con botón **`Sí, rechazar!`** y retiro definitivo), bloqueando confirmación vacía con `MSG-FIJ-845` y persistiendo el motivo en `Historial de acciones`.
* `RN-FIJ-018` [Integridad]: Garantiza que `MONTO TOTAL` equivale exactamente a `MONTO MO` + `MONTO MAT` con formato de miles `,` y 2 decimales `.` (ej. `20,089.00` + `11,195.00` = `31,284.00`).
* `RN-FIJ-020` [Usabilidad / TO-BE]: Todo mensaje final tras devolver o rechazar incluye explícitamente el código `ITEMPLAN` procesado y la acción ejecutada (`MSG-FIJ-847`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:validar_cotizacion_mayorista:write` o `SCOPE_fija:admin:soporte`.
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (exclusión mandatoria de `EECC`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-mayorista/validacion` — Carga directa paginada de 15 columnas para `PROYECTO = MAYORISTA` (`200 OK`, `400`, `401`, `403`, `500`).
  * `GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/evidencia-zip` — Descarga autenticada / Presigned URL S3 de evidencia `.zip` (`200 OK`, `401`, `403`, `404`, `500`).
  * `GET /api/v1/fija/cotizaciones-mayorista/validacion/export?format=XLSX|CSV` — Exportación streaming UTF-8 sanitizada de registros `MAYORISTA` filtrados (`200 OK`, `400`, `401`, `403`, `500`).
  * `POST /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/devolver` — Devolución con `motivo` obligatorio y rollback a `REGISTRAR COTIZACIÓN` (`200 OK`, `400`, `401`, `403`, `404`, `409`, `500`).
  * `POST /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/rechazar` — Rechazo con `motivo` obligatorio y retiro de bandeja (`200 OK`, `400`, `401`, `403`, `404`, `409`, `500`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.planobra`, `fija.cotizacion_red` (incluyendo `duracion_dias` y columna generada `monto_total`), `fija.log_cotizacion_red`, `fija.proyecto` (`flg_mayorista = TRUE`), `fija.subproyecto` (`tipo_presupuesto` CAPEX/OPEX), `fija.empresacolab` y `fija.outbox_event`.
* **Eventos Asíncronos (Amazon MSK / CloudEvents v1.0):** Publicación vía *Transactional Outbox* en `telecom.fija.cotizacion-mayorista.devuelta.v1` y `telecom.fija.cotizacion-mayorista.rechazada.v1` (DLT: `telecom.fija.cotizacion-mayorista.eventos.v1.dlt`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-043 @smoke @happy_path
Escenario: Carga directa de grilla de 15 columnas sin panel de filtros listando exclusivamente obras MAYORISTA
  Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_mayorista:write" ingresa a "VALIDAR COTIZACIÓN MAYORISTA"
  Entonces la vista carga directamente "tblValidarCotizacionMayorista" sin mostrar panel superior de filtros ni botón "BUSCAR"
  Y presenta exactamente 15 columnas incluyendo "DURACIÓN" (Columna 6) y los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 15) paginadas en "15 Registros"
  Y todas las filas corresponden a "PROYECTO" igual a "MAYORISTA" ("HL MAYORISTA CAPEX" y "HL MAYORISTA OPEX") con "FECHA ENVIO" y "USUARIO ENVIO" consistentes con el historial.

@HU-FIJ-043 @negative @validation
Escenario: Homologación TO-BE de comentario obligatorio tanto en devolución como en rechazo
  Dado que el Gestor TDP acciona "btnDevolverCotizacion" ("Motivo de devolución") o "btnRechazarCotizacion" ("Motivo de rechazo")
  Cuando deja vacío el campo de comentario obligatorio ("txtMotivo") y pulsa "Sí, devolver!" o "Sí, rechazar!"
  Entonces el sistema bloquea la operación y muestra "MSG-FIJ-845": "Debe ingresar un motivo."
  Y al ingresar un comentario válido y confirmar, persiste el sustento en "Historial de acciones" y muestra "MSG-FIJ-847" con el código "ITEM PLAN".

@HU-FIJ-043 @negative @business_rule
Escenario: Bloqueo absoluto de acceso para perfiles de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
  Cuando intenta acceder a "VALIDAR COTIZACIÓN MAYORISTA" o invocar su endpoint
  Entonces el sistema deniega el acceso con HTTP 403 Forbidden y despliega "MSG-FIJ-842".

@HU-FIJ-043 @alternative @cancel
Escenario: Cancelación de devolución/rechazo o limpieza del buscador preservando la grilla MAYORISTA
  Dado que el Gestor TDP abrió el modal de devolución o filtró localmente con "txtBuscarRegistros"
  Cuando cancela el modal o borra el texto de "txtBuscarRegistros"
  Entonces el sistema preserva sin alteraciones todos los registros pendientes de "MAYORISTA".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Carga directa paginada de la grilla `< 300 ms` en `p95` (Aurora Reader); descarga de evidencia `.zip` vía S3 Presigned URL `< 500 ms` para emisión; dictámenes transaccionales de devolución/rechazo `< 400 ms` en `p95` (Aurora Writer + Outbox).
* **Seguridad CoE:** Enforcing estricto de `custom:tipo_actor == "TDP"` en API Gateway y Spring Security; bloqueo contra *CSV/Excel Formula Injection* (`=`, `+`, `-`, `@`); sanitización de texto en `motivo` contra XSS; control de concurrencia optimista ante doble dictamen (`HTTP 409 Conflict`); errores en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend `>= 85%`.
* **DoR Checklist:** Borrador `HU-FIJ-043-input.md` contrastado con las 3 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-020` y mensajes `MSG-FIJ-841` a `MSG-FIJ-847` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, migraciones Flyway ejecutadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
