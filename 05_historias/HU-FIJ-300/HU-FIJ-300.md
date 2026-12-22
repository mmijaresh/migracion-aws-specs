---
id: "HU-FIJ-300"
title: "Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización"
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
  - "RN-COT-01"
  - "RN-COT-03"
  - "RN-COT-04"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
---

# HU-FIJ-300 — Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-300-funcional.md](HU-FIJ-300-funcional.md) | [HU-FIJ-300-tecnica.md](HU-FIJ-300-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`, tras la derivación en Etapa 2) o Gestor de Integratel (TDP — 14 perfiles autorizados, únicamente antes de derivar en Etapa 1),
* **Quiero:** Abrir desde la acción de edición de la columna `ACCIÓN` el modal titulado `Itemplan [CÓDIGO_ITEMPLAN]`, visualizar los importes `MONTO MO` y `MONTO MAT` jalados automáticamente en modo bloqueado desde las partidas registradas previamente en el ItemPlan (**regla obligatoria TO-BE** que elimina la digitación manual directa), adjuntar el archivo de evidencia mediante la zona Dropzone (con previsualización de tamaño y nombre, opción de remoción antes de guardar, sin caracteres especiales y tamaño máximo de `40 MB`) y pulsar `Guardar` para actualizar `MONTO MO`, `MONTO MAT` y `TOTAL` a 2 decimales, conmutar `SITUACIÓN.` a `CON EVIDENCIA`, habilitar el botón de envío en `ENVIAR` y registrar obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"`,
* **Para:** Garantizar que el 100% de las cotizaciones de Red Fija se sustenten en partidas valorizadas y evidencia documental íntegra, cerrando la brecha AS-IS de ausencia de trazabilidad histórica al guardar la cotización.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El guardado exige sesión activa, scope OAuth2 autorizado (`fija:eecc_registro_cotizacion_red:write` para EECC o `fija:registro_cotizacion_red:write` para TDP) y custodia vigente sobre el ItemPlan (Etapa 1 para TDP; Etapas 2 y 3 para EECC coincidente con `custom:eecc_id`). Ante sesión caducada retornar `MSG-GLO-001`; sin permisos o sin custodia retornar `MSG-GLO-002`.
* `RN-GLO-002` [Auditoría / TO-BE]: Al pulsar `Guardar` y pasar a `CON EVIDENCIA`, el backend registra obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"` (visible en `/reCoti` durante la Etapa 3 y de forma permanente en *Consulta Cotización Red*, `HU-FIJ-299`, una vez enviado y retirado de `/reCoti`).
* `RN-FIJ-001` [Transición]: Solo aplica a ItemPlans en estado `Pre Registro` bajo custodia del actor autenticado. Al guardar exitosamente conmuta `SITUACIÓN.` de `SIN EVIDENCIA` a `CON EVIDENCIA`, actualiza `MONTO MO`, `MONTO MAT` y `TOTAL` (2 decimales) y habilita el botón de envío en la columna `ENVIAR` sin transferir aún a *Validar Cotización Red* (`HU-FIJ-302`).
* `RN-COT-01` [Integridad]: Antes de registrar partidas en el ItemPlan, `MONTO MO` y `MONTO MAT` se inicializan bloqueados en `0.00`, impidiendo confirmar una cotización sin montos válidos (`TOTAL <= 0.00`, `MSG-FIJ-096`).
* `RN-COT-03` [Negocio / TO-BE]: **Cotización 100% obligatoria por partidas.** Se elimina definitivamente la digitación manual de `MONTO MO` y `MONTO MAT` para todos los subproyectos; el backend recalcula los importes exclusivamente desde las partidas vigentes registradas en el ItemPlan e ignora cualquier valor enviado manualmente desde el cliente.
* `RN-COT-04` [Validación / Bloqueante]: El archivo de evidencia cargado en Dropzone debe cumplir el patrón alfanumérico estricto `^[a-zA-Z0-9._-]+$` (sin espacios, tildes, eñes ni símbolos especiales, `MSG-FIJ-087`) y no superar `40 MB` (`MSG-FIJ-088`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:eecc_registro_cotizacion_red:write` (EECC — perfil `TERRITORIO_INGENIERIA_CONTRATAS`) o `SCOPE_fija:registro_cotizacion_red:write` / `SCOPE_fija:admin:soporte` (TDP — 14 perfiles).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`EECC` | `TDP`), `custom:eecc_id` (enforced en servidor contra la contrata asignada al ItemPlan para EECC) y titularidad de custodia por etapa (`ETAPA_1_TDP` vs. `ETAPA_2_EECC` / `ETAPA_3_EECC`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/{itemplan}/resumen-partidas` — Consulta los totales calculados (`montoMo`, `montoMat`, `total`) desde las partidas vigentes del ItemPlan y verifica custodia activa (`200 OK`, `401`, `403`, `404`).
  * `POST /api/v1/fija/cotizaciones-red/{itemplan}/cotizar` (`multipart/form-data`) — Recalcula montos desde partidas en servidor, valida nombre sanitizado y tamaño `<= 40 MB`, carga evidencia en S3, transiciona a `CON EVIDENCIA` y asienta el evento `COTIZADO` (`200 OK`, `400`, `401`, `403`, `404`, `409`, `413`, `500`).
  * `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia/descarga` — Emite URL prefirmada S3 de corta duración para visualizar el archivo adjunto en estado `CON EVIDENCIA` (`200 OK`, `403`, `404`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_red`, `fija.itemplan_partida_valorizada`, `fija.log_cotizacion_red`, `fija.outbox_eventos`.
* **Almacenamiento Documental (Amazon S3):** Bucket `telecom-fija-cotizaciones-{env}-us-east-1` con cifrado SSE-S3 y Block Public Access; clave `/cotizaciones-red/{anio}/{mes}/{itemplan}/{uuid}_{nombre_sanitizado}`.
* **Eventos Asíncronos (Amazon MSK):** Patrón *Transactional Outbox* hacia tópico `telecom.fija.cotizacion-red.eventos.v1` | Evento CloudEvents v1.0 `com.telecom.fija.cotizacion_red.cotizado` | DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-300 @smoke @happy_path
Escenario: Registro de cotización por partidas (TO-BE), carga Dropzone válida y asiento de evento COTIZADO
  Dado que la EECC registró las partidas en el ItemPlan "26-6127361412" (Etapa 2) y abre "mdlRegistrarCotizacion"
  Entonces "lblEncabezadoItemplan" muestra "Itemplan 26-6127361412" y "txtMontoMo" y "txtMontoMat" exhiben los montos calculados en modo bloqueado (sin digitación manual)
  Cuando carga en "fupEvidenciaDropzone" un archivo "cotizacion_26_6127361412.pdf" de 3.6 MB (con previsualización y opción "btnRemoverArchivoDropzone") y pulsa "btnGuardarCotizacion" ("Guardar")
  Entonces la fila permanece en Etapa 3 actualizando "MONTO MO", "MONTO MAT" y "TOTAL" a 2 decimales, cambia "SITUACIÓN." a "CON EVIDENCIA" y habilita el botón en la columna "ENVIAR"
  Y el sistema registra obligatoriamente el evento "COTIZADO" en la bitácora (visible en "/reCoti" mientras no se envíe, y en "Consulta Cotización Red" una vez enviado y retirado de "/reCoti").

@HU-FIJ-300 @negative @validation
Escenario: Bloqueo en Dropzone por caracteres especiales en nombre o tamaño superior a 40 MB
  Dado que la EECC tiene abierto "mdlRegistrarCotizacion"
  Cuando intenta subir el archivo "cotización_ñ_#.pdf" en "fupEvidenciaDropzone"
  Entonces el sistema rechaza la carga y muestra "MSG-FIJ-087"
  Cuando intenta subir un archivo "evidencia_grande.zip" de 45 MB
  Entonces el sistema rechaza la carga y muestra "MSG-FIJ-088".

@HU-FIJ-300 @negative @business_rule
Escenario: Prohibición de digitación manual de montos y bloqueo si el ItemPlan no tiene partidas cargadas
  Dado que un ItemPlan aún no cuenta con partidas registradas
  Cuando la EECC abre "mdlRegistrarCotizacion"
  Entonces "txtMontoMo" y "txtMontoMat" permanecen bloqueados en "0.00" sin permitir escritura manual
  Y al intentar guardar el sistema bloquea la operación con "MSG-FIJ-096" exigiendo montos válidos provenientes de partidas.

@HU-FIJ-300 @alternative @cancel
Escenario: Cierre del modal de registro sin guardar preservando estado SIN EVIDENCIA
  Dado que la EECC abrió "mdlRegistrarCotizacion" y seleccionó un archivo temporal en Dropzone
  Cuando acciona el control de cierre "X" ("btnCerrarModal") sin pulsar "Guardar"
  Entonces el modal se cierra sin subir el archivo ni modificar "SITUACIÓN" ("SIN EVIDENCIA").
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Consulta de resumen de partidas $< 250\text{ ms}$ en $p95$; carga de archivo de evidencia hasta `40 MB` hacia Amazon S3 + commit transaccional $< 5\text{ s}$ en $p95$ (streaming directo sin buffering completo en heap JVM).
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` y custodia por etapa en servidor; recálculo autoritativo de `MONTO MO` / `MONTO MAT` desde partidas (inmune a manipulación del payload); sanitización estricta de nombres (`^[a-zA-Z0-9._-]+$`) y verificación de tipo de contenido antes de persistir en S3 cifrado (SSE-S3); errores estandarizados en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-FIJ-300-input.md` contrastado con las 2 evidencias visuales reales (`Modal Cotización.png` y `Boton enviar cotización.png`), flujo `FL-FIJ-RT-RECOTI` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-COT-01`, `RN-COT-03`, `RN-COT-04` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-087`, `MSG-FIJ-088`, `MSG-FIJ-096`, `MSG-FIJ-097` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, verificación de rollback/limpieza S3 ante fallos transaccionales, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
